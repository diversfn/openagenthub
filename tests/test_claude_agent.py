import json
import os
import unittest
import urllib.error
from unittest.mock import MagicMock, patch

from examples import claude_agent
from examples.claude_agent import (
    chat_with_model,
    get_assistant_response,
    run_tool,
)


def text_reply(text):
    return {"content": [{"type": "text", "text": text}], "stop_reason": "end_turn"}


def tool_reply(expression, tool_id="toolu_1"):
    return {
        "content": [
            {"type": "text", "text": "Let me calculate that."},
            {"type": "tool_use", "id": tool_id, "name": "calculate",
             "input": {"expression": expression}},
        ],
        "stop_reason": "tool_use",
    }


class ToolTests(unittest.TestCase):
    def test_calculate_tool(self):
        self.assertEqual(run_tool("calculate", {"expression": "7 * 6"}), "42")

    def test_unknown_tool_is_rejected(self):
        self.assertEqual(run_tool("unknown_tool", {}), "Error: unknown tool.")

    def test_tool_schema_uses_claude_format(self):
        tool = claude_agent.TOOLS[0]
        self.assertEqual(tool["name"], "calculate")
        self.assertIn("input_schema", tool)
        self.assertEqual(tool["input_schema"]["required"], ["expression"])


class AssistantToolLoopTests(unittest.TestCase):
    def test_returns_text_when_no_tool_is_requested(self):
        messages = [{"role": "user", "content": "Hello"}]
        with patch("examples.claude_agent.chat_with_model",
                   return_value=text_reply("Hi there.")) as chat:
            self.assertEqual(get_assistant_response(messages), "Hi there.")
        self.assertEqual(chat.call_count, 1)
        self.assertEqual(messages[-1]["role"], "assistant")

    def test_runs_tool_and_sends_matching_tool_result(self):
        messages = [{"role": "user", "content": "What is 7 times 6?"}]
        with patch("examples.claude_agent.chat_with_model",
                   side_effect=[tool_reply("7 * 6"), text_reply("7 times 6 is 42.")]):
            self.assertEqual(get_assistant_response(messages), "7 times 6 is 42.")

        result = messages[2]["content"][0]
        self.assertEqual(messages[2]["role"], "user")
        self.assertEqual(result["type"], "tool_result")
        self.assertEqual(result["tool_use_id"], "toolu_1")
        self.assertEqual(result["content"], "42")

    def test_answers_every_tool_call_in_one_reply(self):
        reply = tool_reply("1 + 1", "toolu_a")
        reply["content"].append({"type": "tool_use", "id": "toolu_b",
                                 "name": "calculate", "input": {"expression": "2 * 3"}})
        messages = [{"role": "user", "content": "Two sums"}]
        with patch("examples.claude_agent.chat_with_model",
                   side_effect=[reply, text_reply("2 and 6.")]):
            get_assistant_response(messages)
        results = messages[2]["content"]
        self.assertEqual([(r["tool_use_id"], r["content"]) for r in results],
                         [("toolu_a", "2"), ("toolu_b", "6")])

    def test_rejects_non_object_tool_input(self):
        reply = tool_reply("ignored")
        reply["content"][1]["input"] = "1 + 1"
        messages = [{"role": "user", "content": "Bad input"}]
        with patch("examples.claude_agent.chat_with_model",
                   side_effect=[reply, text_reply("Sorry.")]):
            get_assistant_response(messages)
        self.assertIn("must be an object", messages[2]["content"][0]["content"])

    def test_stops_after_tool_round_limit(self):
        messages = [{"role": "user", "content": "Loop forever"}]
        with patch("examples.claude_agent.chat_with_model",
                   return_value=tool_reply("1 + 1")) as chat:
            result = get_assistant_response(messages)
        self.assertIn("tool-use limit", result)
        self.assertEqual(chat.call_count, claude_agent.MAX_TOOL_ROUNDS)

    def test_error_reply_is_returned_and_not_added_to_history(self):
        messages = [{"role": "user", "content": "Hi"}]
        error = claude_agent.error_response("Could not connect to the Anthropic API.")
        with patch("examples.claude_agent.chat_with_model", return_value=error):
            self.assertIn("Could not connect", get_assistant_response(messages))
        self.assertEqual(len(messages), 1)


class ChatWithModelTests(unittest.TestCase):
    def test_missing_api_key_gives_clear_message(self):
        with patch.dict(os.environ, {}, clear=True):
            reply = chat_with_model([{"role": "user", "content": "Hi"}])
        self.assertIn("ANTHROPIC_API_KEY", reply["content"][0]["text"])

    @patch.dict(os.environ, {"ANTHROPIC_API_KEY": "test-key"})
    def test_sends_expected_request(self):
        response = MagicMock()
        response.read.return_value = json.dumps(text_reply("ok")).encode("utf-8")
        response.__enter__.return_value = response

        with patch("urllib.request.urlopen", return_value=response) as urlopen:
            reply = chat_with_model([{"role": "user", "content": "Hi"}])

        self.assertEqual(reply["content"][0]["text"], "ok")
        request = urlopen.call_args.args[0]
        self.assertEqual(request.full_url, claude_agent.API_URL)
        self.assertEqual(request.get_header("X-api-key"), "test-key")
        self.assertEqual(request.get_header("Anthropic-version"), claude_agent.API_VERSION)
        body = json.loads(request.data)
        self.assertEqual(body["system"], claude_agent.SYSTEM_PROMPT)
        self.assertEqual(body["tools"], claude_agent.TOOLS)
        self.assertIn("max_tokens", body)

    @patch.dict(os.environ, {"ANTHROPIC_API_KEY": "test-key"})
    def test_http_error_is_reported(self):
        error = urllib.error.HTTPError(claude_agent.API_URL, 401, "Unauthorized", {}, None)
        with patch("urllib.request.urlopen", side_effect=error):
            reply = chat_with_model([{"role": "user", "content": "Hi"}])
        self.assertIn("HTTP 401", reply["content"][0]["text"])
        self.assertEqual(reply["stop_reason"], "error")

    @patch.dict(os.environ, {"ANTHROPIC_API_KEY": "test-key"})
    def test_connection_error_is_reported(self):
        with patch("urllib.request.urlopen", side_effect=urllib.error.URLError("down")):
            reply = chat_with_model([{"role": "user", "content": "Hi"}])
        self.assertIn("Could not connect", reply["content"][0]["text"])


if __name__ == "__main__":
    unittest.main()
