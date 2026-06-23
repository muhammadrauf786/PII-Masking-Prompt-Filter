# Custom PII Masking Prompt Filter

![License](https://img.shields.io/badge/license-MIT-blue.svg)

This repository implements a lightweight **PII Prompt Guard** in Python. When connecting enterprise applications to third-party Large Language Models (e.g., OpenAI, Anthropic), transmitting Personally Identifiable Information (PII) is a severe privacy risk. This module acts as an outgoing proxy filter, scanning prompt text and replacing sensitive information with safe redacting tokens.

> **White-Hat Educational Disclaimer:** This tool is purely for educational DevSecOps and data privacy demonstration. It complies fully with GitHub's Terms of Service and Community Guidelines. 

## Features
- **Email Redaction:** Safely detects and replaces email addresses.
- **Phone Redaction:** Detects standard US phone number formats.
- **SSN Redaction:** Protects highly sensitive Social Security Numbers.
- **Extensible:** The regex rules engine is dictionary-based, making it trivial to add custom patterns (e.g., Credit Cards, API Keys).

## Setup
1. Clone the repository.
2. (Optional) Install `pytest`:
   ```bash
   pip install -r requirements.txt
   ```

## Usage
Run the script to see the masking in action:
```bash
python src/pii_filter.py
```

Run tests using:
```bash
pytest tests/
```

## License
MIT License. See the `LICENSE` file for details.
