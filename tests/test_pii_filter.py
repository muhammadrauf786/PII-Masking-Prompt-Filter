import unittest
from src.pii_filter import PIIFilter

class TestPIIFilter(unittest.TestCase):
    def setUp(self):
        self.pii_filter = PIIFilter()

    def test_email_redaction(self):
        text = "Contact me at admin@test.com."
        result = self.pii_filter.mask(text)
        self.assertEqual(result, "Contact me at [EMAIL_REDACTED].")

    def test_phone_redaction(self):
        text1 = "Call (123) 456-7890"
        text2 = "Call 123-456-7890"
        text3 = "Call 123.456.7890"
        
        self.assertEqual(self.pii_filter.mask(text1), "Call [PHONE_REDACTED]")
        self.assertEqual(self.pii_filter.mask(text2), "Call [PHONE_REDACTED]")
        self.assertEqual(self.pii_filter.mask(text3), "Call [PHONE_REDACTED]")

    def test_ssn_redaction(self):
        text = "My SSN is 123-45-6789."
        result = self.pii_filter.mask(text)
        self.assertEqual(result, "My SSN is [SSN_REDACTED].")

    def test_idempotency(self):
        text = "Email [EMAIL_REDACTED]."
        result = self.pii_filter.mask(text)
        self.assertEqual(result, text)

    def test_empty_string(self):
        self.assertEqual(self.pii_filter.mask(""), "")
        self.assertEqual(self.pii_filter.mask(None), "")

if __name__ == "__main__":
    unittest.main()
