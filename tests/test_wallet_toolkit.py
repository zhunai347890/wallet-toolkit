"""Unit tests for read-only address utilities."""
import contextlib
import io
import tempfile
import unittest
from pathlib import Path

from src.wallet_toolkit import AddressBook, AddressEntry, is_valid_address, main, validate_file


ZERO = "0x" + "0" * 40


class TestAddressValidation(unittest.TestCase):
    def test_accepts_valid_address(self):
        self.assertTrue(is_valid_address(ZERO))

    def test_rejects_short_address(self):
        self.assertFalse(is_valid_address("0x1234"))

    def test_rejects_non_hex(self):
        self.assertFalse(is_valid_address("0x" + "z" * 40))


class TestAddressBook(unittest.TestCase):
    def test_add_valid_and_invalid(self):
        book = AddressBook()
        self.assertTrue(book.add(AddressEntry(ZERO, "test", "11155111")))
        self.assertFalse(book.add(AddressEntry("bad", "invalid")))
        self.assertEqual(len(book.entries), 1)

    def test_export_csv(self):
        with tempfile.TemporaryDirectory() as d:
            book = AddressBook()
            book.add(AddressEntry(ZERO, "test"))
            out = book.export_csv(str(Path(d) / "addresses.csv"))
            self.assertIn(ZERO, Path(out).read_text(encoding="utf-8"))


class TestValidateFile(unittest.TestCase):
    def test_mixed_addresses(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "addresses.txt"
            p.write_text(f"{ZERO}\n# comment\n0x1234\n\n{ZERO}\n", encoding="utf-8")
            result = validate_file(str(p))
        self.assertEqual(result["valid_count"], 2)
        self.assertEqual(result["invalid_count"], 1)
        self.assertEqual(result["valid"], [1, 5])

    def test_utf8_bom_first_line_is_valid(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "addresses.txt"
            p.write_text(f"{ZERO}\n", encoding="utf-8-sig")
            result = validate_file(str(p))
        self.assertEqual(result["valid"], [1])
        self.assertEqual(result["invalid_count"], 0)


class TestCli(unittest.TestCase):
    def test_empty_validate_argument_is_invalid(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = main(["--validate", ""])
        self.assertEqual(code, 0)
        self.assertEqual(out.getvalue().strip(), "invalid")

    def test_missing_file_reports_clean_error(self):
        err = io.StringIO()
        with tempfile.TemporaryDirectory() as d:
            missing = str(Path(d) / "missing.txt")
            with contextlib.redirect_stderr(err):
                code = main(["--validate-file", missing])
        self.assertEqual(code, 2)
        self.assertIn("cannot read input file", err.getvalue())
        self.assertNotIn("Traceback", err.getvalue())
        self.assertNotIn(missing, err.getvalue())

    def test_invalid_utf8_reports_clean_error(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "addresses.txt"
            p.write_bytes(b"\xff\xfe")
            err = io.StringIO()
            with contextlib.redirect_stderr(err):
                code = main(["--validate-file", str(p)])
        self.assertEqual(code, 2)
        self.assertIn("not valid UTF-8", err.getvalue())

    def test_no_action_returns_usage_code(self):
        with contextlib.redirect_stdout(io.StringIO()):
            code = main([])
        self.assertEqual(code, 2)


if __name__ == "__main__":
    unittest.main()
