# OpenAgentHub Demo

This page gives a quick tour of the examples included in OpenAgentHub.

The output below is illustrative. Actual AI responses and API results can vary depending on the model, available data, and service availability.

## 1. Simple Python Agent

Run:

```bash
python examples/simple-agent.py
```

Example output:

```text
Agent received task: calculate: 10 add 5
Agent result: 15.0
Agent received task: calculate: 8 multiply 4
Agent result: 32.0
```

This small example shows how an application can route a task to a simple calculator function.

## 2. Tool-Using Local AI Assistant

First install Ollama and download the model:

```bash
ollama pull qwen2.5:7b
```

Then run:

```bash
python examples/ollama_agent.py
```

The assistant can request a calculator tool. Python performs the calculation and returns the result to the model.

## 3. AI Task Planner

Run:

```bash
python examples/task_planner.py
```

Enter a goal when prompted. The local model returns a structured list of suggested steps. The program validates the response and displays the plan for you to review.

## 4. AI Research Assistant

With Ollama running and `qwen2.5:7b` installed, run:

```bash
python examples/research_assistant.py
```

Enter a research question. The application searches Wikipedia, retrieves a small number of page introductions, and asks the local model to summarize the retrieved text. It then displays links to the pages.

This is a lightweight learning example, not a comprehensive research or fact-checking system. Review the original sources.

## 5. Python API Example

Run:

```bash
python examples/api_integration.py
```

This example makes a read-only request to the JSONPlaceholder demo API and validates the returned JSON.

## Run the Automated Tests

From the repository root, run:

```bash
python -m unittest discover -s tests -v
```

The test suite checks selected validation and helper functions without requiring live API requests or a running Ollama model.

## Requirements at a Glance

| Example | Python | Ollama | Internet |
| --- | --- | --- | --- |
| Simple Python Agent | Yes | No | No |
| Tool-Using AI Assistant | Yes | Yes | No for local model calls |
| AI Task Planner | Yes | Yes | No for local model calls |
| AI Research Assistant | Yes | Yes | Yes |
| Python API Example | Yes | No | Yes |

## Important Notes

- Install Python before running the examples.
- Ollama examples require Ollama to be installed, running, and supplied with the model specified in their guide.
- API examples depend on their public services being available.
- Model responses can be inaccurate. Review outputs and source material before relying on them.
