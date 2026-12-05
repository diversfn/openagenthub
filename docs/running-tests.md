# Running and Adding Tests

This guide explains how to run OpenAgentHub's automated tests and how to add a small test of your own. You do not need Ollama or an API key to run the automated test suite.

## Before You Start

You need Python 3.11 or newer. The project's automated checks currently run on Python 3.11, 3.12, 3.13, and 3.14.

Check whether Python is installed by opening a terminal and running:

```bash
python --version
```

If your computer does not recognize `python`, try `python3 --version` on macOS or Linux, or `py --version` on Windows. Use the command that works on your computer in place of `python` in the examples below.

## Open a Terminal in the Project Folder

First, download or clone the repository and open a terminal in its main folder (the folder that contains `README.md`, `tests/`, and `examples/`).

If you are using Git, you can clone the repository with:

```bash
git clone https://github.com/diversfn/openagenthub.git
cd openagenthub
```

Make sure the terminal is in the project folder before running the test command. The test command uses the `tests/` folder relative to your current location.

## Run the Full Test Suite

Run this command from the project folder:

```bash
python -m unittest discover -s tests -v
```

Here is what each part means:

- `python` starts Python.
- `-m unittest` runs Python's built-in testing framework.
- `discover` tells it to find test files automatically.
- `-s tests` tells it to look in the `tests/` folder.
- `-v` displays the names of tests as they run.

When a test passes, the output includes `ok`. If a test fails, Python shows a failure or error with details to help you investigate. At the end, unittest reports how many tests ran and whether any failed.

You do not need to install a separate test framework for this project. The tests are written with Python's built-in `unittest` module.

## What Is in the tests/ Folder?

The `tests/` folder contains automated checks for different parts of the project. For example:

- `test_agent_template.py` checks the reusable agent template.
- `test_api_integration.py` checks how API response data is validated.
- `test_ollama_agent.py` checks parts of the Ollama agent.
- `test_readme_links.py` checks that local links in the README point to existing files.
- `test_research_assistant.py` checks the research assistant.
- `test_task_planner.py` checks task-plan validation.

These tests focus on behavior that can be checked automatically. The full test suite is designed not to require a live API request or a running Ollama model.

## How Test Files and Test Methods Are Named

Python's unittest discovery looks for files matching the pattern `test*.py`. In this project, test files use names such as `test_task_planner.py`.

A test file usually contains a class that inherits from `unittest.TestCase`. Test methods inside that class start with `test_`. This naming lets unittest find and run them automatically.

For example:

```python
import unittest


class GreetingTests(unittest.TestCase):
    def test_greeting_contains_name(self):
        greeting = "Hello, Alex!"
        self.assertIn("Alex", greeting)


if __name__ == "__main__":
    unittest.main()
```

The assertion `self.assertIn` checks that the name appears in the greeting. If it does, the test passes. If it does not, the test fails and unittest reports the problem.

## Add a Test for a Small Change

1. Open the relevant file in the `tests/` folder, or create a new file whose name starts with `test_`.
2. Import the function or class you want to test.
3. Add a test class that inherits from `unittest.TestCase`.
4. Write a method whose name starts with `test_`.
5. Use an assertion, such as `assertEqual`, `assertTrue`, or `assertRaises`, to check the expected behavior.
6. Save the file and run the full test command again.

Try to test one behavior at a time. A useful test should make it clear what behavior is expected and should fail if that behavior breaks.

## Keep Tests Repeatable

Tests should give consistent results when they are run again. Whenever possible, test with small sample inputs and controlled data instead of depending on external services.

Avoid requiring a live API, an internet connection, API credentials, or a running Ollama model for ordinary unit tests. External services can be unavailable, slow, rate-limited, or configured differently on another contributor's computer. Those problems can make a test fail even when the code being tested is correct.

If a change genuinely needs an external service, keep that check separate from the normal offline test suite and clearly document its requirements. Never put API keys, passwords, or other secrets in test files.

## Before Opening a Pull Request

Run the full test suite from the project folder:

```bash
python -m unittest discover -s tests -v
```

Check the output and include the actual result in your pull request description. If a test fails, investigate it and explain any issue you cannot resolve. Do not claim that tests passed unless you ran them successfully.

The project's GitHub Actions workflow also checks Python syntax and runs the test suite on its supported Python versions whenever a pull request is opened.
