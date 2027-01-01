# Using the OpenAgentHub Package

The `openagenthub` package turns two ideas from the guides into small, tested Python code you can import:

- **Memory** ([guide](agent-memory.md)): `ConversationMemory` and `NoteMemory`
- **Planning** ([guide](agent-planning-and-reasoning.md)): `Plan` and `Step`

It uses only the Python standard library and needs Python 3.11 or newer.

## Install

From the repository root:

```bash
pip install .
```

Use `pip install -e .` instead if you want your edits to take effect without reinstalling.

## Short-Term Memory: `ConversationMemory`

Keeps the recent messages you send to a chat model. The system prompt is always kept; the oldest messages are dropped once `max_messages` is reached.

```python
from openagenthub import ConversationMemory

memory = ConversationMemory("You are a helpful assistant.", max_messages=10)
memory.add("user", "What is RAG?")
memory.add("assistant", "Retrieval-augmented generation is ...")

messages = memory.messages()  # ready to send to a chat API
```

## Long-Term Memory: `NoteMemory`

Saves short facts and finds them again by keyword. Pass a file path to keep notes between runs.

```python
from openagenthub import NoteMemory

notes = NoteMemory("notes.json")
notes.remember("The user prefers short answers.", tags=["style"])
notes.save()

print(notes.recall("how long should answers be?"))
```

`recall` counts shared words, so it is easy to understand but doesn't know that "car" and "vehicle" mean the same thing. Real systems often use embeddings for this (see the [RAG guide](what-is-retrieval-augmented-generation.md)).

## Planning: `Plan`

A plan is a goal and a list of steps. `run()` passes each step to a function you write, retries failures, and can ask a `replan` function for new steps when one keeps failing.

```python
from openagenthub import Plan

plan = Plan.from_text("Write a summary", """
1. Find the article
2. Read it
3. Write three bullet points
""")

def execute(step, plan):
    print("Doing:", step.description)
    return "ok"

plan.run(execute, max_attempts=2)
print(plan.summary())
```

`Plan.from_text` accepts numbered or bulleted lines, so you can feed it a model's reply directly.

## Tests

```bash
python -m unittest tests.test_package -v
```
