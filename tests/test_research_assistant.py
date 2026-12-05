import unittest

from examples.research_assistant import (
    parse_page_summaries,
    parse_search_results,
)


class ResearchAssistantParsingTests(unittest.TestCase):
    def test_parses_search_results(self):
        data = {
            "query": {
                "search": [
                    {"title": "Artificial intelligence", "pageid": 42},
                    {"title": "Machine learning", "pageid": 43}
                ]
            }
        }
        self.assertEqual(
            parse_search_results(data),
            [
                {"title": "Artificial intelligence", "pageid": 42},
                {"title": "Machine learning", "pageid": 43}
            ]
        )

    def test_limits_search_results(self):
        data = {
            "query": {
                "search": [
                    {"title": f"Page {number}", "pageid": number}
                    for number in range(5)
                ]
            }
        }
        self.assertEqual(len(parse_search_results(data, limit=2)), 2)

    def test_ignores_invalid_search_items(self):
        data = {
            "query": {
                "search": [
                    {"title": "Valid page", "pageid": 1},
                    {"title": "", "pageid": 2},
                    {"title": "Invalid ID", "pageid": "3"}
                ]
            }
        }
        self.assertEqual(
            parse_search_results(data),
            [{"title": "Valid page", "pageid": 1}]
        )

    def test_rejects_invalid_search_response(self):
        with self.assertRaises(ValueError):
            parse_search_results({"unexpected": []})

    def test_rejects_invalid_nested_search_query(self):
        for query in (None, [], "not an object"):
            with self.subTest(query=query):
                with self.assertRaises(ValueError):
                    parse_search_results({"query": query})

    def test_rejects_invalid_nested_search_results(self):
        for search in (None, {}, "not a list"):
            with self.subTest(search=search):
                with self.assertRaises(ValueError):
                    parse_search_results({"query": {"search": search}})

    def test_matches_page_extracts_to_search_results(self):
        search_results = [
            {"title": "First page", "pageid": 1},
            {"title": "Second page", "pageid": 2}
        ]
        data = {
            "query": {
                "pages": {
                    "1": {"extract": " First extract "},
                    "2": {"extract": "Second extract"}
                }
            }
        }
        summaries = parse_page_summaries(data, search_results)
        self.assertEqual(summaries[0]["title"], "First page")
        self.assertEqual(summaries[0]["extract"], "First extract")
        self.assertTrue(
            summaries[0]["url"].startswith("https://en.wikipedia.org/wiki/")
        )

    def test_skips_pages_without_extracts(self):
        search_results = [{"title": "Page without extract", "pageid": 7}]
        data = {"query": {"pages": {"7": {"title": "Page without extract"}}}}
        self.assertEqual(parse_page_summaries(data, search_results), [])

    def test_rejects_invalid_page_response(self):
        with self.assertRaises(ValueError):
            parse_page_summaries({}, [{"title": "Page", "pageid": 1}])

    def test_rejects_invalid_nested_page_query(self):
        search_results = [{"title": "Page", "pageid": 1}]
        for query in (None, [], "not an object"):
            with self.subTest(query=query):
                with self.assertRaises(ValueError):
                    parse_page_summaries({"query": query}, search_results)

    def test_rejects_invalid_nested_pages(self):
        search_results = [{"title": "Page", "pageid": 1}]
        for pages in (None, [], "not an object"):
            with self.subTest(pages=pages):
                with self.assertRaises(ValueError):
                    parse_page_summaries({"query": {"pages": pages}}, search_results)


if __name__ == "__main__":
    unittest.main()
