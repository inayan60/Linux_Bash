"""Regression tests; all fixtures live under the configured scratch directory."""

from pathlib import Path
import os
import shutil
import tempfile
import unittest

from validate_docs import scan, validate


class MarkdownTests(unittest.TestCase):
    def test_open_fence(self):
        self.assertTrue(scan("# Title\n```bash\necho ok\n", "test")[3])

    def test_language_required(self):
        self.assertTrue(scan("# Title\n```\noutput\n```\n", "test")[3])

    def test_details_balance(self):
        self.assertTrue(scan("# Title\n<details>\n", "test")[3])

    def test_explicit_duplicate_anchor(self):
        self.assertTrue(scan('# Title\n<a id="x"></a>\n<a id="x"></a>\n', "test")[3])

    def test_duplicate_heading_slugs(self):
        anchors = scan("# Title\n## Opções\n## Opções\n", "test")[0]
        self.assertTrue({"title", "opções", "opções-1"} <= anchors)

    def test_code_is_not_a_link(self):
        self.assertEqual(scan("# Title\n`[x](missing)`\n", "test")[1], [])

    def test_tilde_and_indented_fences(self):
        source = "# Title\n    ~~~bash\n    echo ok\n    ~~~\n"
        _, _, blocks, errors = scan(source, "test")
        self.assertFalse(errors)
        self.assertEqual(blocks, [(2, "echo ok\n")])

    @unittest.skipUnless(shutil.which("bash"), "Bash required")
    def test_links_and_bash_parse_without_execution(self):
        with tempfile.TemporaryDirectory(dir=os.environ.get("TMPDIR")) as directory:
            root = Path(directory)
            sentinel = root / "must-not-exist"
            readme = root / "README.md"
            readme.write_text(
                '# Title\n[ok](#title)\n```bash\n'
                f'printf danger > "{sentinel.as_posix()}"\n```\n', encoding="utf-8"
            )
            errors, counts = validate(root)
            self.assertEqual(errors, [])
            self.assertEqual(counts, (1, 1, 1))
            self.assertFalse(sentinel.exists(), "syntax check must never execute examples")
            readme.write_text('# Title\n[bad](#missing)\n[absent](no.md)\n```bash\nif then\n```\n', encoding="utf-8")
            errors, _ = validate(root)
            self.assertTrue(any("missing anchor" in error for error in errors))
            self.assertTrue(any("missing target" in error for error in errors))
            self.assertTrue(any("Bash syntax" in error for error in errors))
            readme.write_text('# Title\n[escape](../outside.md)\n', encoding="utf-8")
            self.assertTrue(any("escapes repository" in error for error in validate(root)[0]))


if __name__ == "__main__":
    unittest.main()
