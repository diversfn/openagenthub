import unittest

from examples.task_planner import validate_plan


class TaskPlannerValidationTests(unittest.TestCase):
    def test_accepts_valid_plan(self):
        raw = '{"steps": ["Choose a topic", "Gather information"]}'
        self.assertEqual(
            validate_plan(raw),
            ["Choose a topic", "Gather information"]
        )

    def test_trims_whitespace_from_steps(self):
        raw = '{"steps": ["  First step  ", " Second step "]}'
        self.assertEqual(
            validate_plan(raw),
            ["First step", "Second step"]
        )

    def test_rejects_invalid_json(self):
        with self.assertRaises(ValueError):
            validate_plan("not json")

    def test_rejects_non_object_response(self):
        with self.assertRaises(ValueError):
            validate_plan('["step one"]')

    def test_rejects_missing_steps(self):
        with self.assertRaises(ValueError):
            validate_plan('{"tasks": ["step one"]}')

    def test_rejects_empty_steps(self):
        with self.assertRaises(ValueError):
            validate_plan('{"steps": []}')

    def test_rejects_more_than_ten_steps(self):
        raw = '{"steps": [' + ",".join(
            '"Step ' + str(number) + '"' for number in range(11)
        ) + ']}'
        with self.assertRaises(ValueError):
            validate_plan(raw)

    def test_rejects_non_string_step(self):
        with self.assertRaises(ValueError):
            validate_plan('{"steps": ["First", 2]}')

    def test_rejects_blank_step(self):
        with self.assertRaises(ValueError):
            validate_plan('{"steps": ["First", "   "]}')

    def test_rejects_empty_response(self):
        with self.assertRaises(ValueError):
            validate_plan("")


if __name__ == "__main__":
    unittest.main()
