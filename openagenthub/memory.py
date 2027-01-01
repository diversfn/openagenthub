"""Two simple kinds of agent memory.

ConversationMemory is short-term memory: the recent messages sent to a model
with each request. It keeps the system prompt and drops the oldest messages
once a limit is reached, so requests stay a predictable size.

NoteMemory is long-term memory: facts the agent saves and looks up later by
keyword. It can be saved to a JSON file so notes survive a restart.

See docs/agent-memory.md for the ideas behind both.
"""

import json
import re
from pathlib import Path

VALID_ROLES = ("system", "user", "assistant")


class ConversationMemory:
    """Keep the most recent messages of a conversation."""

    def __init__(self, system_prompt=None, max_messages=20):
        if max_messages < 1:
            raise ValueError("max_messages must be at least 1.")
        self.system_prompt = system_prompt
        self.max_messages = max_messages
        self._messages = []

    def add(self, role, content):
        if role not in ("user", "assistant"):
            raise ValueError("role must be 'user' or 'assistant'.")
        self._messages.append({"role": role, "content": content})
        # Drop the oldest messages; the system prompt is kept separately.
        del self._messages[:-self.max_messages]

    def messages(self, include_system=True):
        """Return a copy of the history, ready to send to a chat model."""
        history = [dict(message) for message in self._messages]
        if include_system and self.system_prompt:
            history.insert(0, {"role": "system", "content": self.system_prompt})
        return history

    def clear(self):
        self._messages.clear()

    def __len__(self):
        return len(self._messages)


def _words(text):
    return set(re.findall(r"[a-z0-9]+", text.lower()))


class NoteMemory:
    """Save short notes and find them again by keyword."""

    def __init__(self, path=None):
        self.path = Path(path) if path else None
        self.notes = []
        if self.path and self.path.exists():
            self.load()

    def remember(self, text, tags=()):
        text = text.strip()
        if not text:
            raise ValueError("A note cannot be empty.")
        note = {"text": text, "tags": sorted({tag.lower() for tag in tags})}
        self.notes.append(note)
        return note

    def recall(self, query, limit=3):
        """Return the notes sharing the most words with the query, best first."""
        query_words = _words(query)
        scored = []
        for index, note in enumerate(self.notes):
            score = len(query_words & (_words(note["text"]) | set(note["tags"])))
            if score:
                # Newer notes win ties, so updated facts come first.
                scored.append((score, index, note))
        scored.sort(key=lambda item: (item[0], item[1]), reverse=True)
        return [note for _, _, note in scored[:limit]]

    def forget(self, text):
        """Remove every note with exactly this text. Returns how many were removed."""
        before = len(self.notes)
        self.notes = [note for note in self.notes if note["text"] != text.strip()]
        return before - len(self.notes)

    def save(self):
        if not self.path:
            raise ValueError("No file path was given for this memory.")
        self.path.write_text(json.dumps(self.notes, indent=2), encoding="utf-8")

    def load(self):
        data = json.loads(self.path.read_text(encoding="utf-8"))
        if not isinstance(data, list) or not all(
            isinstance(note, dict) and isinstance(note.get("text"), str) for note in data
        ):
            raise ValueError(f"{self.path} does not contain a list of notes.")
        self.notes = [{"text": n["text"], "tags": list(n.get("tags", []))} for n in data]

    def __len__(self):
        return len(self.notes)
