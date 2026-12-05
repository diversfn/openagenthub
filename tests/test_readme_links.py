import re
import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
README_PATH = ROOT / "README.md"
MARKDOWN_LINK = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")


class ReadmeLinkTests(unittest.TestCase):
    def test_local_readme_links_point_to_existing_paths(self):
        readme = README_PATH.read_text(encoding="utf-8")
        missing_paths = []

        for match in MARKDOWN_LINK.finditer(readme):
            target = match.group(1).strip()

            # Ignore external links and same-page heading links.
            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue

            relative_path = unquote(parsed.path)
            destination = ROOT / relative_path

            if not destination.exists():
                missing_paths.append(relative_path)

        self.assertEqual(
            missing_paths,
            [],
            "README contains links to missing local files: "
            + ", ".join(missing_paths),
        )


if __name__ == "__main__":
    unittest.main()
