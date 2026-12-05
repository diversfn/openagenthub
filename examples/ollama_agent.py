import ast
import json
import operator
import urllib.error
import urllib.request

# Ollama configuration
OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "qwen2.5:7b"

SYSTEM_PROMPT = (
    "You are a helpful AI assistant. Give clear and useful answers. "
    "When a user asks you to calculate a mathematical expression, use the "
    "calculate tool instead of doing the arithmetic yourself."
)

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "calculate",
            "description": "Safely calculate a basic arithmetic expression.",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string",
                        "description": "An arithmetic expression such as (12 + 8) * 3."
                    }
                },
                "required": ["expression"]
            }
        }
    }
]

# Only these arithmetic operations are allowed.
OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}


def evaluate_expression(node):
    """Evaluate a math expression without using eval()."""

    if isinstance(node, ast.Constant) and type(node.value) in (int, float):
        return node.value

    if isinstance(node, ast.BinOp) and type(node.op) in OPERATORS:
        left = evaluate_expression(node.left)
        right = evaluate_expression(node.right)

        if isinstance(node.op, ast.Pow) and abs(right) > 10:
            raise ValueError("Exponents must be between -10 and 10.")

        result = OPERATORS[type(node.op)](left, right)

        if abs(result) > 1e100:
            raise ValueError("The result is too large.")

        return result

    if isinstance(node, ast.UnaryOp) and type(node.op) in OPERATORS:
        return OPERATORS[type(node.op)](evaluate_expression(node.operand))

    raise ValueError("Only basic arithmetic is supported.")


def calculate(expression):
    """Safely calculate an arithmetic expression."""

    if not isinstance(expression, str) or not expression.strip():
        return "Please provide a math expression."

    if len(expression) > 100:
        return "The expression is too long."

    try:
        tree = ast.parse(expression, mode="eval")
        result = evaluate_expression(tree.body)
        return str(result)

    except (SyntaxError, ValueError, TypeError, ZeroDivisionError, OverflowError):
        return "I could not calculate that. Use numbers and basic arithmetic operators only."


def run_tool(name, arguments):
    """Run a tool requested by the model."""

    if name == "calculate":
        return calculate(arguments.get("expression"))

    return "Error: unknown tool."


def chat_with_model(messages):
    """Send conversation history and available tools to Ollama."""

    payload = {
        "model": MODEL,
        "messages": messages,
        "tools": TOOLS,
        "stream": False
    }

    request = urllib.request.Request(
        OLLAMA_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"}
    )

    try:
        with urllib.request.urlopen(request, timeout=120) as response:
            return json.loads(response.read().decode("utf-8"))["message"]

    except urllib.error.URLError:
        return {"content": "Could not connect to Ollama. Make sure Ollama is running."}

    except TimeoutError:
        return {"content": "The model took too long to respond."}

    except (KeyError, json.JSONDecodeError):
        return {"content": "Could not understand the response from Ollama."}


def get_assistant_response(messages):
    """Let the model request tools, run them, and return its final answer."""

    for _ in range(3):
        assistant_message = chat_with_model(messages)
        messages.append(assistant_message)

        tool_calls = assistant_message.get("tool_calls", [])

        if not tool_calls:
            return assistant_message.get("content", "")

        for tool_call in tool_calls:
            function = tool_call.get("function", {})
            tool_name = function.get("name", "")
            arguments = function.get("arguments", {})

            if not isinstance(arguments, dict):
                result = "Error: tool arguments must be an object."
            else:
                result = run_tool(tool_name, arguments)

            messages.append({
                "role": "tool",
                "tool_name": tool_name,
                "content": str(result)
            })

    return "I reached the tool-use limit for this message. Please try a simpler request."


def main():
    print("OpenAgentHub Local AI Assistant")
    print("You can ask it to calculate expressions.")
    print("Type 'exit' to quit or 'clear' to reset the conversation.\n")

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() == "exit":
            print("Goodbye!")
            break

        if user_input.lower() == "clear":
            messages = [{"role": "system", "content": SYSTEM_PROMPT}]
            print("Conversation history cleared.\n")
            continue

        if not user_input:
            continue

        messages.append({
            "role": "user",
            "content": user_input
        })

        response = get_assistant_response(messages)
        print(f"\nAssistant: {response}\n")


if __name__ == "__main__":
    main()
