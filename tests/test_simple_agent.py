"""Offline tests for the beginner-friendly simple agent example."""

import importlib.util
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MODULE_PATH = ROOT / "examples" / "simple-agent.py"
SPEC = importlib.util.spec_from_file_location("simple_agent_example", MODULE_PATH)
simple_agent_example = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(simple_agent_example)


class CalculatorTests(unittest.TestCase):
    def test_adds_two_numbers(self):
        self.assertEqual(simple_agent_example.calculator("10 add 5"), 15.0)

    def test_subtracts_two_numbers(self):
        self.assertEqual(simple_agent_example.calculator("10 subtract 4"), 6.0)

    def test_multiplies_two_numbers(self):
        self.assertEqual(simple_agent_example.calculator("8 multiply 4"), 32.0)

    def test_accepts_decimal_numbers(self):
        self.assertEqual(simple_agent_example.calculator("1.5 add 2.25"), 3.75)

    def test_rejects_non_numeric_values(self):
        self.assertEqual(
            simple_agent_example.calculator("ten add five"),
            "Invalid numbers.",
        )

    def test_rejects_unsupported_operation(self):
        self.assertEqual(
            simple_agent_example.calculator("10 divide 2"),
            "Supported operations: add, subtract, multiply.",
        )

    def test_rejects_wrong_number_of_parts(self):
        self.assertEqual(
            simple_agent_example.calculator("10 add"),
            "Please use: number operation number",
        )


class SimpleAgentTests(unittest.TestCase):
    def test_routes_calculation_tasks_to_calculator(self):
        self.assertEqual(
            simple_agent_example.simple_agent("calculate: 10 add 5"),
            15.0,
        )

    def test_returns_helpful_message_for_unknown_tasks(self):
        self.assertEqual(
            simple_agent_example.simple_agent("write a poem"),
            "I don't have a tool for that task yet.",
        )

    def test_accepts_whitespace_after_command_prefix(self):
        self.assertEqual(
            simple_agent_example.simple_agent("calculate:   8 multiply 4"),
            32.0,
        )


if __name__ == "__main__":
    unittest.main()
