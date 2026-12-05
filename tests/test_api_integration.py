import unittest

from examples.api_integration import parse_post


class ApiResponseValidationTests(unittest.TestCase):
    def test_accepts_valid_post(self):
        data = {
            "id": 1,
            "title": " Example title ",
            "body": " Example body "
        }
        self.assertEqual(
            parse_post(data),
            {"id": 1, "title": "Example title", "body": "Example body"}
        )

    def test_rejects_non_object_response(self):
        with self.assertRaises(ValueError):
            parse_post(["not", "an", "object"])

    def test_rejects_missing_or_invalid_id(self):
        with self.assertRaises(ValueError):
            parse_post({"title": "Title", "body": "Body", "id": "1"})

    def test_rejects_empty_title(self):
        with self.assertRaises(ValueError):
            parse_post({"id": 1, "title": " ", "body": "Body"})

    def test_rejects_missing_body(self):
        with self.assertRaises(ValueError):
            parse_post({"id": 1, "title": "Title"})


if __name__ == "__main__":
    unittest.main()
