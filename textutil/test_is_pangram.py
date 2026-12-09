import unittest

from textutil import is_pangram


class IsPangramTest(unittest.TestCase):
    def test_empty(self):
        self.assertFalse(is_pangram(""))

    def test_classic_pangram(self):
        self.assertTrue(is_pangram("The quick brown fox jumps over the lazy dog"))

    def test_missing_one_letter(self):
        self.assertFalse(is_pangram("The quick brown fox jumps over the lazy do"))

    def test_ignores_case(self):
        self.assertTrue(is_pangram("THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG"))

    def test_digits_and_punctuation_do_not_count(self):
        self.assertFalse(is_pangram("abcdefghijklm 1234567890 !?.,"))

    def test_non_ascii_does_not_count(self):
        # Kelvin sign (U+212A) lowercases to ASCII 'k' but is not an ASCII letter.
        self.assertFalse(is_pangram("The quicK brown fox jumps over the lazy dog"))


if __name__ == "__main__":
    unittest.main()
