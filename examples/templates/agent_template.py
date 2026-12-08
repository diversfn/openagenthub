"""
OpenAgentHub beginner agent template.

Copy this file when starting a new example. Add small, clearly named
tools to TOOLS and keep tool selection explicit and predictable.
"""

def count_words(text: str) -> str:
    """Example tool: return the number of words in the supplied text."""
    return str(len(text.split()))


def count_characters(text: str) -> str:
    """Example tool: return the number of characters in the supplied text."""
    return str(len(text))


# Register only tools that this example is allowed to run.
# A tool receives text and returns a text result.
TOOLS = {
    "count_words": count_words,
    "count_characters": count_characters,
}


def run_agent(task: str) -> str:
    """Choose a registered tool from a command such as 'count_words: hello'."""
    if not isinstance(task, str) or not task.strip():
        return "Please enter a task."

    tool_name, separator, tool_input = task.partition(":")
    if not separator:
        return "Use this format: tool_name: your input"

    tool_name = tool_name.strip().lower()
    tool_input = tool_input.strip()

    tool = TOOLS.get(tool_name)
    if tool is None:
        available = ", ".join(sorted(TOOLS))
        return f"Unknown tool. Available tools: {available}"

    if not tool_input:
        return "Please provide input after the tool name."

    try:
        result = tool(tool_input)
    except ValueError as error:
        return f"Tool could not process the input: {error}"

    return f"{tool_name} result: {result}"


def main() -> None:
    """Run a small interactive demo."""
    print("OpenAgentHub agent template")
    print("Try: count_words: AI agents can use tools")
    print("Or:  count_characters: hello")
    print("Type 'exit' to quit.")

    while True:
        try:
            task = input("\nTask: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if task.lower() == "exit":
            print("Goodbye!")
            break

        print(run_agent(task))


if __name__ == "__main__":
    main()
