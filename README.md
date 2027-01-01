# OpenAgentHub

[![Python Code Check](https://github.com/diversfn/openagenthub/actions/workflows/python-check.yml/badge.svg)](https://github.com/diversfn/openagenthub/actions/workflows/python-check.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)


OpenAgentHub is an open-source project focused on helping beginners understand AI agents and practical AI development.

The goal is to provide simple explanations, practical Python examples, and guides for people getting started with artificial intelligence.

## What You'll Find Here

- Beginner-friendly AI and machine learning guides
- Explanations of large language models (LLMs)
- Introduction to retrieval-augmented generation (RAG)
- Python examples of AI assistants and tool-using agents
- A tool-using agent powered by Claude, a hosted model (no local model needed)
- Optional guides for running local AI models with Ollama
- Beginner examples of connecting Python applications to APIs
- A local AI research assistant that retrieves public information and summarizes it

## Quick Start

Clone the repository:

```bash
git clone https://github.com/diversfn/openagenthub.git
cd openagenthub
```

Run the basic Python example (Python required):

```bash
python examples/simple-agent.py
```

To try the hosted AI agent, set an [Anthropic API key](docs/running-the-claude-agent.md) and run:

```bash
python examples/claude_agent.py
```

Optional: to try the local AI examples instead, install [Ollama](https://ollama.com/download), download the model, and run an example:

```bash
ollama pull qwen2.5:7b
python examples/ollama_agent.py
```

The task planner and research assistant use the same local model. The research assistant also needs an internet connection to access Wikipedia.

To use the memory and planning building blocks in your own code, install the package:

```bash
pip install .
```

See [Using the OpenAgentHub Package](docs/using-the-package.md) for examples.

See the [Project Demo](docs/project-demo.md) for a walkthrough of all examples, requirements, and sample output.

## Documentation

Explore the guides:

- [What Are AI Agents?](docs/what-are-ai-agents.md)
- [Build Your First AI Agent with Python](docs/build-your-first-agent.md)
- [Creating an Agent Example](docs/creating-an-agent-example.md)
- [Understanding AI Agent Architectures](docs/agent-architectures.md)
- [Understanding AI Agent Memory](docs/agent-memory.md)
- [AI Agent Planning and Reasoning](docs/agent-planning-and-reasoning.md)
- [How Large Language Models Work](docs/how-large-language-models-work.md)
- [What Is Retrieval-Augmented Generation (RAG)?](docs/what-is-retrieval-augmented-generation.md)
- [AI Agent vs. Chatbot](docs/ai-agent-vs-chatbot.md)
- [Python API Integration: First Steps](docs/python-api-integration.md)
- [Using the OpenAgentHub Package](docs/using-the-package.md)
- [Running the Research Assistant](docs/running-the-research-assistant.md)
- [Running Your First Agent](docs/running-your-first-agent.md)
- [Running the Claude Tool-Using Agent](docs/running-the-claude-agent.md)
- [Running the Ollama AI Assistant](docs/running-the-ollama-agent.md)
- [Running the AI Task Planner](docs/running-the-task-planner.md)

## Examples

- [Simple Python Agent](examples/simple-agent.py)
- [Claude-Powered Tool-Using AI Agent](examples/claude_agent.py)
- [Ollama-Powered Tool-Using AI Agent](examples/ollama_agent.py)
- [Ollama-Powered Task Planner](examples/task_planner.py)
- [Python API Integration Example](examples/api_integration.py)
- [Ollama-Powered Research Assistant](examples/research_assistant.py)
- [Reusable Beginner Agent Template](examples/templates/agent_template.py)

## Tests

Run the automated test suite from the repository root:

```bash
python -m unittest discover -s tests -v
```

The tests validate selected code behavior without requiring live API calls or a running local model.

GitHub Actions also checks Python syntax and runs the test suite on Python 3.11, 3.12, 3.13, and 3.14.

The test suite also checks that local file links in this README point to existing project files.

## Community Standards

- [Code of Conduct](CODE_OF_CONDUCT.md)
- [Security Policy](SECURITY.md)

## Contributing

Contributions are welcome! Start with our [Contributing Guidelines](CONTRIBUTING.md) or browse currently open [good first issues](https://github.com/diversfn/openagenthub/labels/good%20first%20issue).

## Project Roadmap

See [ROADMAP.md](ROADMAP.md) for planned features and project progress.

## Project Goals

OpenAgentHub aims to make AI development easier to understand through practical examples, beginner-friendly resources, and open-source collaboration.

**Project status:** Early development.
