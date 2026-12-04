"""Unit tests for read-only address utilities."""
import tempfile
import unittest
from pathlib import Path

from src.wallet_toolkit import AddressBook, AddressEntry, is_valid_address, validate_file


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


if __name__ == "__main__":
    unittest.main()
