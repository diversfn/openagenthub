import unittest

from examples.ollama_agent import calculate, run_tool


class CalculatorToolTests(unittest.TestCase):
    def test_addition(self):
        self.assertEqual(calculate("12 + 8"), "20")

    def test_parentheses_and_multiplication(self):
        self.assertEqual(calculate("(12 + 8) * 3"), "60")

    def test_division(self):
        self.assertEqual(calculate("10 / 2"), "5.0")

    def test_power(self):
        self.assertEqual(calculate("2 ** 3"), "8")

    def test_division_by_zero_is_handled(self):
        self.assertIn("could not calculate", calculate("5 / 0").lower())

    def test_rejects_python_function_calls(self):
        result = calculate("__import__('os').system('echo unsafe')")
        self.assertIn("could not calculate", result.lower())

    def test_rejects_expressions_that_are_too_long(self):
        self.assertIn("too long", calculate("1" * 101).lower())

    def test_unknown_tool_is_rejected(self):
        self.assertEqual(run_tool("unknown_tool", {}), "Error: unknown tool.")

    def test_calculate_tool(self):
        self.assertEqual(
            run_tool("calculate", {"expression": "7 * 6"}),
            "42"
        )


if __name__ == "__main__":
    unittest.main()
