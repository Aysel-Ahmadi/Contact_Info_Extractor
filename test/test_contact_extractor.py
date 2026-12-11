import unittest
import sys
import os

sys.path.insert(
    0,
    os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src"))
)

from contact_extractor import extract_emails, extract_phones


class TestContactExtractor(unittest.TestCase):

    def test_extract_emails(self):
        text = "Contact me at ali@example.com and sara@gmail.com"
        result = extract_emails(text)

        self.assertEqual(
            result,
            ["ali@example.com", "sara@gmail.com"]
        )

    def test_invalid_emails(self):
        text = "Invalid: ali@@test"
        result = extract_emails(text)

        self.assertEqual(result, [])

    def test_extract_phones(self):
        text = "09123456789, +989123456789, 021-12345678"
        result = extract_phones(text)

        self.assertEqual(
            result,
            ["09123456789", "+989123456789", "021-12345678"]
        )

    def test_invalid_phones(self):
        text = "0912345, 2015, 8:00"
        result = extract_phones(text)

        self.assertEqual(result, [])


if __name__ == "__main__":
    unittest.main()