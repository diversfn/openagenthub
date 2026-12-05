# Contributing to OpenAgentHub

Thank you for your interest in contributing to OpenAgentHub!

OpenAgentHub is an open-source educational project focused on making AI agents, automation, and AI development easier to understand.

We welcome thoughtful contributions from developers, students, researchers, and beginners.

## Ways to Contribute

You can help by:

- Improving existing documentation.
- Correcting spelling or technical errors.
- Adding beginner-friendly tutorials.
- Creating practical Python examples.
- Improving automated tests.
- Suggesting useful AI agent resources.
- Improving project organization.

## Good First Issues

New to the project? Start with an open issue labeled **good first issue**.

A few current opportunities are:

- [Handle malformed responses in the research assistant](https://github.com/diversfn/openagenthub/issues/2)
- [Add offline tests for research assistant request errors](https://github.com/diversfn/openagenthub/issues/3)
- [Write a beginner guide to running and adding tests](https://github.com/diversfn/openagenthub/issues/4)
- [Add a second beginner tool to the reusable agent template](https://github.com/diversfn/openagenthub/issues/5)

Before starting work, read the issue and check that it is still open. Leave a comment describing what you plan to do so other contributors know the issue is being worked on. For larger changes, ask a question in the issue before spending time on an implementation.

## Getting Started

1. Fork this repository on GitHub.
2. Clone your fork to your computer.
3. Create a branch for your change.
4. Make a focused improvement related to an issue or explain the problem your change solves.
5. Run the relevant checks and tests.
6. Commit your changes and push your branch to your fork.
7. Open a pull request against the `main` branch of this repository.

Example commands after forking:

```bash
git clone https://github.com/YOUR-USERNAME/openagenthub.git
cd openagenthub
git switch -c improve-documentation
```

Replace `YOUR-USERNAME` with your GitHub username. Use a branch name that describes your own change.

## Running Tests

For a step-by-step explanation of how to run the test suite and add a test, see the [beginner testing guide](docs/running-tests.md).

From the repository root, run:

```bash
python -m unittest discover -s tests -v
```

The test suite is designed to run without a live API request or a running Ollama model. Some example programs themselves do require internet access or Ollama; check their individual guides before running them.

## Contribution Guidelines

Please make sure contributions:

- Are relevant to AI agents or AI development.
- Provide accurate and useful information.
- Include clear explanations.
- Avoid unnecessary complexity.
- Respect existing open-source licenses.
- Do not include passwords, API keys, or other private credentials.
- Add or update tests when changing code behavior.

## Reporting Issues

If you discover an error or have an idea for improvement, open a GitHub issue.

Explain the problem or suggestion clearly. Include steps to reproduce bugs, the expected behavior, and what happened instead. Do not post private information or secrets in an issue.

## Creating a New Agent Example

Use the [agent example starter template](examples/templates/agent_template.py) and follow the [Creating an Agent Example guide](docs/creating-an-agent-example.md) when adding a new Python example.

New examples should explain their requirements, include tests for important behavior, avoid executing arbitrary user input, and clearly document any external services they use.

## Pull Requests

GitHub automatically includes a [pull request template](.github/PULL_REQUEST_TEMPLATE.md) when you open a new pull request. Use it to summarize your change, link an issue, and report the checks you actually ran.

When submitting a pull request:

- Describe what you changed and why.
- Link the related issue when applicable (for example, `Closes #2`).
- Keep changes focused and easy to review.
- Mention which tests or checks you ran.
- Update documentation when behavior or setup instructions change.
- Be open to feedback and requested revisions.

A pull request is not considered merged until a project maintainer reviews and merges it.

## Our Goal

We want OpenAgentHub to become a useful learning resource for the open-source AI community.

Every meaningful contribution helps improve the project.

Thank you for helping us build OpenAgentHub!

---

Maintained by [@diversfn](https://github.com/diversfn)
