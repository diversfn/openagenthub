import json
import tempfile
import unittest
from pathlib import Path

import openagenthub
from openagenthub.memory import ConversationMemory, NoteMemory
from openagenthub.planner import DONE, FAILED, PENDING, SKIPPED, Plan, Step


class ConversationMemoryTests(unittest.TestCase):
    def test_system_prompt_comes_first(self):
        memory = ConversationMemory("Be brief.")
        memory.add("user", "Hi")
        self.assertEqual(memory.messages(), [
            {"role": "system", "content": "Be brief."},
            {"role": "user", "content": "Hi"},
        ])
        self.assertEqual(len(memory.messages(include_system=False)), 1)

    def test_oldest_messages_are_dropped_but_system_prompt_kept(self):
        memory = ConversationMemory("System", max_messages=2)
        for text in ("one", "two", "three"):
            memory.add("user", text)
        contents = [m["content"] for m in memory.messages()]
        self.assertEqual(contents, ["System", "two", "three"])

    def test_returned_history_is_a_copy(self):
        memory = ConversationMemory()
        memory.add("user", "Hi")
        memory.messages()[0]["content"] = "changed"
        self.assertEqual(memory.messages()[0]["content"], "Hi")

    def test_rejects_bad_role_and_limit(self):
        with self.assertRaises(ValueError):
            ConversationMemory().add("system", "x")
        with self.assertRaises(ValueError):
            ConversationMemory(max_messages=0)

    def test_clear(self):
        memory = ConversationMemory()
        memory.add("user", "Hi")
        memory.clear()
        self.assertEqual(len(memory), 0)


class NoteMemoryTests(unittest.TestCase):
    def test_recall_ranks_by_shared_words(self):
        memory = NoteMemory()
        memory.remember("The user prefers short answers.")
        memory.remember("The user's favourite language is Python.", tags=["coding"])
        memory.remember("The meeting is on Friday.")
        results = memory.recall("Which language does the user like for coding?")
        self.assertEqual(results[0]["text"], "The user's favourite language is Python.")
        self.assertEqual(memory.recall("weather tomorrow"), [])

    def test_newer_note_wins_a_tie(self):
        memory = NoteMemory()
        memory.remember("Deadline is Monday.")
        memory.remember("Deadline is Tuesday.")
        self.assertEqual(memory.recall("deadline", limit=1)[0]["text"], "Deadline is Tuesday.")

    def test_forget_and_empty_note(self):
        memory = NoteMemory()
        memory.remember("Temporary fact.")
        self.assertEqual(memory.forget("Temporary fact."), 1)
        self.assertEqual(len(memory), 0)
        with self.assertRaises(ValueError):
            memory.remember("   ")

    def test_save_and_load_round_trip(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "notes.json"
            memory = NoteMemory(path)
            memory.remember("Project uses unittest.", tags=["Testing"])
            memory.save()
            reloaded = NoteMemory(path)
            self.assertEqual(reloaded.notes, [{"text": "Project uses unittest.", "tags": ["testing"]}])

    def test_invalid_file_is_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "notes.json"
            path.write_text(json.dumps({"text": "not a list"}), encoding="utf-8")
            with self.assertRaises(ValueError):
                NoteMemory(path)

    def test_save_without_path(self):
        with self.assertRaises(ValueError):
            NoteMemory().save()


class PlanTests(unittest.TestCase):
    def test_from_text_strips_numbers_and_bullets(self):
        plan = Plan.from_text("Trip", "1. Pick dates\n2) Book train\n- Pack bag\n\n* Leave")
        self.assertEqual([s.description for s in plan.steps],
                         ["Pick dates", "Book train", "Pack bag", "Leave"])

    def test_from_text_keeps_leading_numbers_that_are_not_numbering(self):
        plan = Plan.from_text("Shop", "3 apples")
        self.assertEqual(plan.steps[0].description, "3 apples")

    def test_runs_all_steps_in_order(self):
        plan = Plan("Count", ["a", "b"])
        seen = []
        self.assertTrue(plan.run(lambda step, _: seen.append(step.description) or step.description.upper()))
        self.assertEqual(seen, ["a", "b"])
        self.assertEqual([s.result for s in plan.steps], ["A", "B"])
        self.assertTrue(plan.finished)

    def test_retries_a_failing_step(self):
        calls = {"n": 0}

        def flaky(step, _):
            calls["n"] += 1
            if calls["n"] == 1:
                raise RuntimeError("timeout")
            return "ok"

        plan = Plan("Flaky", ["fetch"])
        self.assertTrue(plan.run(flaky, max_attempts=2))
        self.assertEqual(plan.steps[0].attempts, 2)
        self.assertEqual(plan.steps[0].error, "")

    def test_failure_without_replan_skips_the_rest(self):
        def fail_b(step, _):
            if step.description == "b":
                raise ValueError("broken")
            return "ok"

        plan = Plan("Stop", ["a", "b", "c"])
        self.assertFalse(plan.run(fail_b))
        self.assertEqual([s.status for s in plan.steps], [DONE, FAILED, SKIPPED])
        self.assertEqual(plan.steps[1].error, "broken")
        self.assertIn("[!] 2. b (error: broken)", plan.summary())

    def test_replan_replaces_remaining_steps(self):
        def execute(step, _):
            if step.description == "use API":
                raise ConnectionError("offline")
            return "ok"

        plan = Plan("Get data", ["use API", "save"])
        finished = plan.run(execute, replan=lambda p, failed: ["use cached copy", "save"])
        self.assertTrue(finished)
        self.assertEqual([s.description for s in plan.steps], ["use API", "use cached copy", "save"])
        self.assertEqual(plan.steps[0].status, SKIPPED)
        self.assertEqual(plan.steps[0].error, "offline")

    def test_repeated_replans_keep_the_full_history(self):
        def execute(step, plan):
            raise RuntimeError("still down")

        plan = Plan("g", ["retry"])
        plan.run(execute, replan=lambda p, failed: ["retry"], max_replans=2)
        self.assertEqual([step.status for step in plan.steps], ["skipped", "skipped", "failed"])

    def test_replan_limit(self):
        plan = Plan("Never", ["x"])

        def always_fail(step, _):
            raise RuntimeError("no")

        self.assertFalse(plan.run(always_fail, max_attempts=1,
                                  replan=lambda p, s: ["x again"], max_replans=1))
        self.assertEqual(plan.steps[-1].status, FAILED)

    def test_invalid_plans(self):
        with self.assertRaises(ValueError):
            Plan("", ["a"])
        with self.assertRaises(ValueError):
            Plan("Goal", [])
        with self.assertRaises(ValueError):
            Plan("Goal", ["a"]).run(lambda s, p: None, max_attempts=0)

    def test_step_objects_are_accepted(self):
        plan = Plan("Goal", [Step("a")])
        self.assertEqual(plan.next_step().status, PENDING)


class PackageTests(unittest.TestCase):
    def test_public_names(self):
        self.assertEqual(openagenthub.__version__, "0.1.0")
        for name in openagenthub.__all__:
            self.assertTrue(hasattr(openagenthub, name))


if __name__ == "__main__":
    unittest.main()
