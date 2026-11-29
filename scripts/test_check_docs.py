import tempfile
import unittest
from pathlib import Path

from check_docs import check_file, markdown_files


class CheckDocsTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary_directory.name)
        self.document = self.root / "page.md"

    def tearDown(self) -> None:
        self.temporary_directory.cleanup()

    def write(self, text: str) -> None:
        self.document.write_text(text, encoding="utf-8")

    def test_local_and_external_links_and_heading_fragments(self) -> None:
        self.write(
            "# Guide\n\n"
            "[same page](#guide) [other](other.md#details) [web](https://example.com).\n"
        )
        (self.root / "other.md").write_text("## Details\n", encoding="utf-8")

        findings, links, _, _ = check_file(self.document)

        self.assertEqual([], findings)
        self.assertEqual(3, links)

    def test_missing_paths_and_fragments_are_reported(self) -> None:
        self.write("[missing](absent.md) [bad anchor](#nope)\n")

        findings, _, _, _ = check_file(self.document)

        self.assertEqual(2, len(findings))
        self.assertIn("missing local link target", findings[0].message)
        self.assertIn("missing fragment", findings[1].message)

    def test_html_ids_can_be_linked(self) -> None:
        self.write('<span id="custom-anchor"></span>\n[custom](#custom-anchor)\n')

        findings, _, _, _ = check_file(self.document)

        self.assertEqual([], findings)

    def test_footnotes_and_trailing_whitespace(self) -> None:
        self.write("Text[^known] and [^missing].  \n\n[^known]: source note\n")

        findings, _, references, definitions = check_file(self.document)

        self.assertEqual(2, references)
        self.assertEqual(1, definitions)
        self.assertEqual(
            ["trailing whitespace", "undefined footnote reference: [^missing]"],
            [finding.message for finding in findings],
        )

    def test_fenced_code_is_ignored(self) -> None:
        self.write("```md\n[bad](missing.md) [^missing]\n```\n[good](#visible)\n# Visible\n")

        findings, links, references, definitions = check_file(self.document)

        self.assertEqual([], findings)
        self.assertEqual(1, links)
        self.assertEqual(0, references)
        self.assertEqual(0, definitions)

    def test_duplicate_heading_slugs_are_supported(self) -> None:
        self.write("# Repeat\n# Repeat\n[second](#repeat-1)\n")

        findings, _, _, _ = check_file(self.document)

        self.assertEqual([], findings)

    def test_missing_path_is_reported_by_path_expansion(self) -> None:
        files, errors = markdown_files([self.root / "missing.md"], self.root)

        self.assertEqual([], files)
        self.assertEqual(1, len(errors))
        self.assertIn("does not exist", errors[0])


if __name__ == "__main__":
    unittest.main()