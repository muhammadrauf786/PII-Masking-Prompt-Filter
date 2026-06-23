import re

class PIIFilter:
    def __init__(self):
        # Define regex patterns for PII detection
        self.rules = [
            {
                "name": "EMAIL",
                "pattern": re.compile(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,7}\b'),
                "replacement": "[EMAIL_REDACTED]"
            },
            {
                "name": "PHONE",
                # Matches typical US formats like (123) 456-7890, 123-456-7890, 123.456.7890
                "pattern": re.compile(r'\b\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}\b'),
                "replacement": "[PHONE_REDACTED]"
            },
            {
                "name": "SSN",
                # Matches SSN format XXX-XX-XXXX
                "pattern": re.compile(r'\b\d{3}-\d{2}-\d{4}\b'),
                "replacement": "[SSN_REDACTED]"
            }
        ]

    def mask(self, text: str) -> str:
        """
        Scans text and replaces PII with redacted placeholder tokens.
        """
        if not text:
            return ""
            
        masked_text = text
        for rule in self.rules:
            masked_text = rule["pattern"].sub(rule["replacement"], masked_text)
            
        return masked_text

if __name__ == "__main__":
    sample_text = (
        "Please send the receipt to john.doe@example.com or call me at "
        "(555) 123-4567. For identity verification, my SSN is 000-11-2222."
    )
    
    pii_filter = PIIFilter()
    redacted = pii_filter.mask(sample_text)
    
    print("Original Prompt:")
    print(sample_text)
    print("\nRedacted Prompt:")
    print(redacted)
