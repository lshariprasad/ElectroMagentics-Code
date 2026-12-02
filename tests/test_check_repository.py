"""Unit tests for the repository hygiene checker."""

from pathlib import Path
import sys
import tempfile
import unittest

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))

from check_repository import collect_errors  # noqa: E402


class CollectErrorsTests(unittest.TestCase):
    def make_repository(self, root: Path) -> None:
        (root / "README.md").write_text(
            "# Electromagnetics practicals\n\n[Program](example.sci)\n",
            encoding="utf-8",
        )
        (root / "example.sci").write_text(
            "disp('reproducible example')\n",
            encoding="utf-8",
        )

    def test_valid_repository_has_no_errors(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.make_repository(root)
            self.assertEqual(collect_errors(root), [])

    def test_missing_local_link_is_reported(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.make_repository(root)
            (root / "README.md").write_text(
                "# Practicals\n[Missing](not-present.sci)\n",
                encoding="utf-8",
            )
            self.assertTrue(
                any("missing local target not-present.sci" in error
                    for error in collect_errors(root))
            )

    def test_empty_scilab_source_is_reported(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.make_repository(root)
            (root / "example.sci").write_text("", encoding="utf-8")
            self.assertTrue(
                any("example.sci is empty" in error
                    for error in collect_errors(root))
            )


if __name__ == "__main__":
    unittest.main()
