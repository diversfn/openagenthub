# Running the Claude Tool-Using Agent

## Introduction

This guide explains how to run `examples/claude_agent.py`, a tool-using AI assistant powered by Claude, Anthropic's hosted language model.

It works like the [Ollama agent](running-the-ollama-agent.md), but the model runs in the cloud, so you don't need a powerful computer or a local model download. The code uses only the Python standard library.

## How It Works

1. Your message is sent to the Anthropic Messages API together with a list of tools.
2. If Claude decides it needs the calculator, its reply contains a `tool_use` block with an `id`, the tool `name` and an `input` object.
3. The Python program runs the tool locally and sends back a `tool_result` block with the same `id`.
4. Claude uses the result to write its final answer.

The loop stops after three tool rounds, so a confused model can't loop forever.

The calculator is the same safe one used by the Ollama agent. It parses the expression with Python's `ast` module and never calls `eval()`.

## 1. Get an API Key

Create an account and an API key at https://console.anthropic.com/.

API usage is billed by Anthropic per token. A short calculator conversation costs a small fraction of a cent, but check current pricing before you start.

**Keep your key secret.** Never paste it into code, commit it, or share it in an issue.

## 2. Set the Key as an Environment Variable

macOS or Linux:

```bash
export ANTHROPIC_API_KEY="your-key"
```

Windows (PowerShell):

```powershell
$env:ANTHROPIC_API_KEY = "your-key"
```

This sets the key only for the current terminal window.

## 3. Run the Agent

From the repository root:

```bash
python examples/claude_agent.py
```

Example session:

```text
You: What is (12 + 8) * 3?

Assistant: (12 + 8) * 3 = 60.
```

Type `clear` to reset the conversation or `exit` to quit.

## Choosing a Model

The example uses `claude-sonnet-5-5` by default. To try another model, set `CLAUDE_MODEL`:

```bash
export CLAUDE_MODEL="claude-haiku-5-5"
```

## Troubleshooting

| Message | Fix |
|---|---|
| `Set the ANTHROPIC_API_KEY environment variable first.` | Set the key in the same terminal you run the example from. |
| `The API returned an error (HTTP 401).` | The key is wrong or was revoked. |
| `The API returned an error (HTTP 404).` | The model name in `CLAUDE_MODEL` doesn't exist. |
| `Could not connect to the Anthropic API.` | Check your internet connection or proxy. |

## Tests

`tests/test_claude_agent.py` covers the tool loop and the HTTP request with mocks, so it needs no API key and makes no network calls:

```bash
python -m unittest tests.test_claude_agent -v
```
