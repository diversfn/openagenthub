"""A calculator agent that uses Claude through the Anthropic Messages API.

This mirrors examples/ollama_agent.py, but talks to a hosted model instead
of a local one. It uses only the Python standard library.

Setup:
    1. Create an API key at https://console.anthropic.com/
    2. Set it as an environment variable (never paste it into code):
         macOS/Linux:  export ANTHROPIC_API_KEY="your-key"
         Windows:      $env:ANTHROPIC_API_KEY = "your-key"
    3. Run:  python examples/claude_agent.py
"""

import json
import os
import urllib.error
import urllib.request

try:
    from examples.ollama_agent import calculate
except ImportError:  # Running as "python examples/claude_agent.py"
    from ollama_agent import calculate

API_URL = "https://api.anthropic.com/v1/messages"
API_VERSION = "2023-06-01"
MODEL = os.environ.get("CLAUDE_MODEL", "claude-sonnet-5-5")
MAX_TOKENS = 1024
MAX_TOOL_ROUNDS = 3

SYSTEM_PROMPT = (
    "You are a helpful AI assistant. Give clear and useful answers. "
    "When a user asks you to calculate a mathematical expression, use the "
    "calculate tool instead of doing the arithmetic yourself."
)

# Claude's tool format: name, description and a JSON Schema for the input.
TOOLS = [
    {
        "name": "calculate",
        "description": "Safely calculate a basic arithmetic expression.",
        "input_schema": {
            "type": "object",
            "properties": {
                "expression": {
                    "type": "string",
                    "description": "An arithmetic expression such as (12 + 8) * 3.",
                }
            },
            "required": ["expression"],
        },
    }
]


def run_tool(name, tool_input):
    """Run a tool requested by the model."""

    if name == "calculate":
        return calculate(tool_input.get("expression"))

    return "Error: unknown tool."


def error_response(text):
    """Shape an error like a normal reply so the loop can end cleanly."""

    return {"content": [{"type": "text", "text": text}], "stop_reason": "error"}


def chat_with_model(messages):
    """Send the conversation and tool list to Claude and return its reply."""

    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        return error_response("Set the ANTHROPIC_API_KEY environment variable first.")

    payload = {
        "model": MODEL,
        "max_tokens": MAX_TOKENS,
        "system": SYSTEM_PROMPT,
        "tools": TOOLS,
        "messages": messages,
    }

    request = urllib.request.Request(
        API_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "content-type": "application/json",
            "x-api-key": api_key,
            "anthropic-version": API_VERSION,
        },
    )

    try:
        with urllib.request.urlopen(request, timeout=120) as response:
            return json.loads(response.read().decode("utf-8"))

    except urllib.error.HTTPError as error:
        return error_response(f"The API returned an error (HTTP {error.code}).")

    except urllib.error.URLError:
        return error_response("Could not connect to the Anthropic API.")

    except TimeoutError:
        return error_response("The model took too long to respond.")

    except json.JSONDecodeError:
        return error_response("Could not understand the response from the API.")


def text_from(content):
    """Join the text blocks of a reply."""

    return "".join(block.get("text", "") for block in content if block.get("type") == "text")


def get_assistant_response(messages):
    """Let Claude request tools, run them, and return its final answer."""

    for _ in range(MAX_TOOL_ROUNDS):
        reply = chat_with_model(messages)
        content = reply.get("content", [])
        if not isinstance(content, list):
            return "Could not understand the response from the API."

        tool_uses = [block for block in content if block.get("type") == "tool_use"]

        if reply.get("stop_reason") == "error":
            return text_from(content)

        # Claude's reply (including any tool requests) goes back into the history.
        messages.append({"role": "assistant", "content": content})

        if not tool_uses:
            return text_from(content)

        # Every tool_use block must be answered by a tool_result with the same id.
        results = []
        for block in tool_uses:
            tool_input = block.get("input", {})
            if isinstance(tool_input, dict):
                result = run_tool(block.get("name", ""), tool_input)
            else:
                result = "Error: tool input must be an object."
            results.append({
                "type": "tool_result",
                "tool_use_id": block.get("id", ""),
                "content": str(result),
            })

        messages.append({"role": "user", "content": results})

    return "I reached the tool-use limit for this message. Please try a simpler request."


def main():
    print("OpenAgentHub Claude Assistant")
    print("You can ask it to calculate expressions.")
    print("Type 'exit' to quit or 'clear' to reset the conversation.\n")

    messages = []

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() == "exit":
            print("Goodbye!")
            break

        if user_input.lower() == "clear":
            messages = []
            print("Conversation history cleared.\n")
            continue

        if not user_input:
            continue

        messages.append({"role": "user", "content": user_input})
        response = get_assistant_response(messages)
        print(f"\nAssistant: {response}\n")


if __name__ == "__main__":
    main()
