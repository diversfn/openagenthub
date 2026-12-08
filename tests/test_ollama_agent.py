import unittest
from unittest.mock import patch

from examples.ollama_agent import (
    calculate,
    get_assistant_response,
    run_tool,
)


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


class AssistantToolLoopTests(unittest.TestCase):
    def test_returns_model_response_when_no_tool_is_requested(self):
        messages = [{"role": "user", "content": "Hello"}]

        with patch(
            "examples.ollama_agent.chat_with_model",
            return_value={"content": "Hi there.", "tool_calls": []},
        ) as chat:
            self.assertEqual(get_assistant_response(messages), "Hi there.")

        self.assertEqual(chat.call_count, 1)

    def test_runs_tool_and_returns_follow_up_response(self):
        messages = [{"role": "user", "content": "What is 7 times 6?"}]
        tool_request = {
            "role": "assistant",
            "content": "",
            "tool_calls": [
                {
                    "function": {
                        "name": "calculate",
                        "arguments": {"expression": "7 * 6"},
                    }
                }
            ],
        }

        with patch(
            "examples.ollama_agent.chat_with_model",
            side_effect=[tool_request, {"role": "assistant", "content": "42"}],
        ) as chat:
            self.assertEqual(get_assistant_response(messages), "42")

        self.assertEqual(chat.call_count, 2)
        self.assertEqual(messages[-2]["role"], "tool")
        self.assertEqual(messages[-2]["tool_name"], "calculate")
        self.assertEqual(messages[-2]["content"], "42")
        self.assertEqual(messages[-1]["role"], "assistant")

    def test_rejects_non_dictionary_tool_arguments(self):
        messages = [{"role": "user", "content": "Calculate something"}]
        tool_request = {
            "role": "assistant",
            "tool_calls": [
                {
                    "function": {
                        "name": "calculate",
                        "arguments": "not an object",
                    }
                }
            ],
        }

        with patch(
            "examples.ollama_agent.chat_with_model",
            side_effect=[tool_request, {"content": "I could not use that tool."}],
        ):
            self.assertEqual(
                get_assistant_response(messages),
                "I could not use that tool.",
            )

        self.assertEqual(
            messages[-2]["content"],
            "Error: tool arguments must be an object.",
        )

    def test_stops_after_three_tool_rounds(self):
        messages = [{"role": "user", "content": "Keep using tools"}]
        tool_request = {
            "role": "assistant",
            "tool_calls": [
                {
                    "function": {
                        "name": "calculate",
                        "arguments": {"expression": "1 + 1"},
                    }
                }
            ],
        }

        with patch(
            "examples.ollama_agent.chat_with_model",
            return_value=tool_request,
        ) as chat:
            result = get_assistant_response(messages)

        self.assertEqual(chat.call_count, 3)
        self.assertEqual(
            result,
            "I reached the tool-use limit for this message. Please try a simpler request.",
        )


if __name__ == "__main__":
    unittest.main()
