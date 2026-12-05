
"""
OpenAgentHub - Simple AI Agent Example

A beginner-friendly demonstration of an agent
that can choose and use simple tools.
"""

def calculator(expression):
    """Safely demonstrate a simple calculator tool."""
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


def simple_agent(task):
    """Choose a tool based on the user's task."""

    print(f"Agent received task: {task}")

    if task.startswith("calculate:"):
        expression = task.replace("calculate:", "", 1).strip()
        result = calculator(expression)
        print(f"Agent result: {result}")
        return result

    response = "I don't have a tool for that task yet."
    print(f"Agent response: {response}")
    return response


if __name__ == "__main__":
    simple_agent("calculate: 10 add 5")
    simple_agent("calculate: 8 multiply 4")
