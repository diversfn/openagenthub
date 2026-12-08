import unittest

from examples.templates.agent_template import count_characters, run_agent


class AgentTemplateTests(unittest.TestCase):
    def test_runs_registered_word_count_tool(self):
        self.assertEqual(
            run_agent("count_words: AI agents can use tools"),
            "count_words result: 5",
        )

    def test_runs_registered_character_count_tool(self):
        self.assertEqual(
            run_agent("count_characters: hello"),
            "count_characters result: 5",
        )

    def test_character_count_tool_handles_empty_text(self):
        self.assertEqual(count_characters(""), "0")

    def test_trims_tool_name_and_input(self):
        self.assertEqual(
            run_agent("  COUNT_WORDS :  hello   world  "),
            "count_words result: 2",
        )

    def test_rejects_empty_task(self):
        self.assertEqual(run_agent("   "), "Please enter a task.")

    def test_explains_required_command_format(self):
        self.assertEqual(
            run_agent("count_words hello"),
            "Use this format: tool_name: your input",
        )

    def test_rejects_unknown_tool(self):
        self.assertEqual(
            run_agent("delete_files: important data"),
            "Unknown tool. Available tools: count_characters, count_words",
        )

    def test_rejects_empty_tool_input(self):
        self.assertEqual(
            run_agent("count_words:   "),
            "Please provide input after the tool name.",
        )


if __name__ == "__main__":
    unittest.main()
