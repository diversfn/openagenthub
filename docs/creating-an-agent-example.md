# Creating an Agent Example

This guide shows contributors how to start a small Python agent example using the OpenAgentHub starter template.

The template uses a fixed list of registered tools. It is designed to be easy to understand and test. It does not execute arbitrary Python, shell commands, or network requests.

## 1. Copy the Template

Start from:

`examples/templates/agent_template.py`

Copy it to a new file in the `examples/` directory and give the file a descriptive name. For example:

```text
examples/my_text_agent.py
```

Keep the original template unchanged so future contributors have a clean starting point.

## 2. Understand the Starter

The template has three important parts:

- **Tool functions:** `count_words()` counts words and `count_characters()` counts characters.
- **Tool registry:** `TOOLS` lists the functions the agent is allowed to select.
- **Agent function:** `run_agent()` reads a command, finds the matching registered tool, and returns its result.

Try the template from the repository root:

```bash
python examples/templates/agent_template.py
```

Enter:

```text
count_words: AI agents can use tools
```

The example should return:

```text
count_words result: 5
```

You can also enter:

```text
count_characters: hello
```

The example should return:

```text
count_characters result: 5
```

Type `exit` to close the program.

## 3. Add a Tool

Create a small function that accepts text and returns a result. For example, this tool counts characters:

```python
def count_characters(text: str) -> str:
    """Return the number of characters in the supplied text."""
    return str(len(text))
```

Register it in the `TOOLS` dictionary:

```python
TOOLS = {
    "count_words": count_words,
    "count_characters": count_characters,
}
```

You can now enter `count_characters: hello` when the program runs.

Use descriptive tool names and keep each tool focused on one task. The template's command interface requires non-empty input; the function itself returns `"0"` for an empty string.

## 4. Add Tests

Add tests for the normal result and important edge cases. At minimum, check:

- A valid tool command.
- An unknown tool name.
- Missing or blank input.
- Empty text behavior for tools that support it.
- Any invalid input your new tool can receive.

OpenAgentHub uses Python's built-in `unittest` framework. Run the complete test suite from the repository root:

```bash
python -m unittest discover -s tests -v
```

Tests should not depend on a live API, account login, or a running local model unless the example specifically requires it. For network and model behavior, mock external calls so tests remain repeatable.

## 5. Document the Example

When submitting a new example, include a short guide that explains:

1. What the example does.
2. Which Python version or external tools it requires.
3. How to install or configure requirements.
4. The exact command to run it.
5. A representative sample of its output.
6. Known limitations and safety considerations.

Only describe output that you have actually observed. Clearly label illustrative output when it has not been run.

## 6. Keep Tool Use Safe

- Register only the tools required for the example.
- Do not use `eval()` or execute user input as Python or shell commands.
- Do not include real passwords, API keys, or private data.
- Ask for human confirmation before adding tools that change files, send messages, spend money, or modify external accounts.
- Prefer read-only examples for beginner projects.

## 7. Submit Your Contribution

Before opening a pull request:

1. Check for an existing issue related to your idea.
2. Make a focused change on your own branch.
3. Run the automated tests.
4. Update the README or relevant documentation.
5. Explain what you changed and which tests you ran in your pull request.

Read the [Contributing Guidelines](../CONTRIBUTING.md) for the full process.

---

**OpenAgentHub | Practical AI Agent Education**
