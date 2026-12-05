import json
import urllib.error
import urllib.request

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "qwen2.5:7b"

SYSTEM_PROMPT = """
You are a task-planning assistant.
Turn the user's goal into a short, practical sequence of steps.
Return a JSON object with one key named "steps".
The value must be a list of short strings in the order they should be completed.
Do not include actions that require spending money, sharing private information,
or making external changes. Only propose a plan; do not claim to perform tasks.
"""


def request_plan(goal):
    """Ask the local model to turn a goal into a structured plan."""

    payload = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": goal}
        ],
        "format": "json",
        "stream": False
    }

    request = urllib.request.Request(
        OLLAMA_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"}
    )

    try:
        with urllib.request.urlopen(request, timeout=120) as response:
            result = json.loads(response.read().decode("utf-8"))
            return result["message"]["content"]

    except urllib.error.URLError:
        raise RuntimeError(
            "Could not connect to Ollama. Make sure Ollama is running."
        ) from None
    except TimeoutError:
        raise RuntimeError("The model took too long to respond.") from None
    except (KeyError, json.JSONDecodeError):
        raise RuntimeError("Ollama returned an unexpected response.") from None


def validate_plan(raw_plan):
    """Parse the model response and check that it contains usable steps."""

    try:
        plan = json.loads(raw_plan)
    except (TypeError, json.JSONDecodeError):
        raise ValueError("The model did not return valid JSON.") from None

    if not isinstance(plan, dict):
        raise ValueError("The plan must be a JSON object.")

    steps = plan.get("steps")

    if not isinstance(steps, list) or not steps:
        raise ValueError("The plan must contain a non-empty list of steps.")

    if len(steps) > 10:
        raise ValueError("The plan cannot contain more than 10 steps.")

    if not all(isinstance(step, str) and step.strip() for step in steps):
        raise ValueError("Every step must be a non-empty string.")

    return [step.strip() for step in steps]


def main():
    print("OpenAgentHub Task Planner")
    print("Describe a goal and the AI will suggest a step-by-step plan.")
    print("This example proposes steps; it does not carry them out.")
    print("Type 'exit' to quit.\n")

    while True:
        goal = input("Your goal: ").strip()

        if goal.lower() == "exit":
            print("Goodbye!")
            break

        if not goal:
            continue

        try:
            raw_plan = request_plan(goal)
            steps = validate_plan(raw_plan)
        except (RuntimeError, ValueError) as error:
            print(f"\nCould not create a plan: {error}\n")
            continue

        print("\nSuggested plan:")
        for number, step in enumerate(steps, start=1):
            print(f"{number}. {step}")

        print("\nReview the steps and adjust them to fit your situation.\n")


if __name__ == "__main__":
    main()
