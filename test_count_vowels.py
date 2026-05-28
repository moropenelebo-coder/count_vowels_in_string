import unittest
from count_vowels import count_vowels


class TestCountVowels(unittest.TestCase):

    # Test normal lowercase words
    def test_lowercase_words(self):
        self.assertEqual(count_vowels(["lebo", "apple"]), [2, 2])

    # Test uppercase vowels
    def test_uppercase_words(self):
        self.assertEqual(count_vowels(["AEIOU", "HELLO"]), [5, 2])

    # Test empty string
    def test_empty_string(self):
        self.assertEqual(count_vowels([""]), [0])

    # Test words with no vowels
    def test_no_vowels(self):
        self.assertEqual(count_vowels(["rhythm", "sky"]), [0, 0])

    # Test multiple mixed words
    def test_multiple_words(self):
        self.assertEqual(
            count_vowels(["lethabo", "lebo", "seapei"]),
            [3, 2, 4]
        )


if __name__ == "__main__":
    unittest.main()