# Build Your First AI Agent with Python

This hands-on tutorial explains how to build a small agent from the ground up. You do not need an AI API key, a paid subscription, or an external framework.

The example is intentionally simple: it receives a task, decides whether to use a calculator tool, and returns the result. It demonstrates the basic structure of an agent, not a language-model-powered assistant.

## What You Will Build

The agent will understand tasks written in this format:

```text
calculate: 10 add 5
```

It will recognize the `calculate:` instruction, pass the calculation to a tool, and return the result.

## Requirements

- Python 3
- A copy of the OpenAgentHub repository
- A terminal or command prompt

No additional Python packages are required.

## Step 1: Get the Project

If you have Git installed, clone the repository:

```bash
git clone https://github.com/diversfn/openagenthub.git
cd openagenthub
```

Or download the repository as a ZIP file from GitHub and open the extracted folder.

## Step 2: Create a Calculator Tool

An agent can use tools to do work that should not be handled by text generation alone. Our first tool will perform basic arithmetic.

Create a file named `my_first_agent.py` in the project folder and add:

```python
def calculator(expression):
    operations = {
        "add": lambda a, b: a + b,
        "subtract": lambda a, b: a - b,
        "multiply": lambda a, b: a * b,
    }

    parts = expression.split()

    if len(parts) != 3:
        return "Please use: number operation number"

    try:
        a = float(parts[0])
        operation = parts[1].lower()
        b = float(parts[2])
    except ValueError:
        return "Invalid numbers."

    if operation not in operations:
        return "Supported operations: add, subtract, multiply."

    return operations[operation](a, b)
```

The function separates the input into two numbers and an operation. It checks the input before performing the calculation.

## Step 3: Give the Agent a Decision

The agent needs a simple rule for deciding when to use its tool. Add this function below the calculator:

```python
def simple_agent(task):
    print(f"Agent received task: {task}")

    if task.startswith("calculate:"):
        expression = task.replace("calculate:", "", 1).strip()
        result = calculator(expression)
        print(f"Agent result: {result}")
        return result

    response = "I don't have a tool for that task yet."
    print(f"Agent response: {response}")
    return response
```

This is the agent's decision step. If the task begins with `calculate:`, it selects the calculator. Otherwise, it explains that it does not have a suitable tool.

## Step 4: Run the Agent

Add this code at the bottom of the file:

```python
if __name__ == "__main__":
    simple_agent("calculate: 10 add 5")
    simple_agent("calculate: 8 multiply 4")
    simple_agent("tell me a joke")
```

Run the program from the project folder:

```bash
python my_first_agent.py
```

On some systems, use `python3` instead of `python`.

Expected output:

```text
Agent received task: calculate: 10 add 5
Agent result: 15.0
Agent received task: calculate: 8 multiply 4
Agent result: 32.0
Agent received task: tell me a joke
Agent response: I don't have a tool for that task yet.
```

## Step 5: Understand the Agent's Parts

| Part | Responsibility |
|---|---|
| Task | Describes what the user wants done. |
| Decision logic | Checks whether the task matches a supported action. |
| Tool | Performs the calculation. |
| Result | Returns the tool's output to the user. |

This is a basic agent pattern: receive a task, select an available capability, use it, and return the result.

## Step 6: Try Your Own Tasks

Change the examples in the final section of your file. Use the supported format:

- `calculate: 12 add 3`
- `calculate: 9 subtract 4`
- `calculate: 6 multiply 7`

Try an unsupported operation or malformed input and observe how the program responds.

## Important Limitations

This starter project uses fixed Python rules to select a tool. It does not use a large language model to interpret open-ended instructions, and it cannot perform tasks beyond the behavior you program into it.

The calculator is intentionally limited to three operations. Do not connect an early learning project to sensitive accounts or allow it to take external actions without careful testing and human approval.

## Where to Go Next

After understanding this example, explore:

- [Running Your First Agent](running-your-first-agent.md) for the repository's original demonstration.
- [Running the Ollama AI Assistant](running-the-ollama-agent.md) for a local language-model-powered example.
- [Understanding AI Agent Architectures](agent-architectures.md) to learn how models, tools, memory, and orchestration fit together.

---

**OpenAgentHub | Practical AI Agent Education**
