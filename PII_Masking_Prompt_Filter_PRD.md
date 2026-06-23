# Product Requirements Document (PRD)

**Project Title:** Python Custom Prompt Guard (PII Masking Prompt Filter)
**Category:** Python & Go - Advanced AI & Custom Engines
**Target Audience:** Security Engineers, Data Privacy Officers.

## 1. Executive Summary & Objective
Sending Personally Identifiable Information (PII) like phone numbers, emails, or Social Security Numbers to third-party LLM providers violates data privacy regulations. This project implements a Python-based Prompt Guard that scans outgoing text and automatically masks sensitive PII before it reaches the external API.

## 2. Core Features & Capabilities
- **Regex-based Scanning:** Detects emails, standard US phone numbers, and SSN formats.
- **Auto-Masking:** Replaces matched PII with placeholder tokens (e.g., `[EMAIL_REDACTED]`, `[PHONE_REDACTED]`).
- **Flexible Ruleset:** Can be easily extended with new regex patterns for credit card numbers or other sensitive data.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Key Libraries:** `re`

### 3.1 Required Directory Structure
```text
PII_Masking_Prompt_Filter/
├── PII_Masking_Prompt_Filter_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   └── pii_filter.py
└── tests/
    └── test_pii_filter.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** Privacy and DevSecOps.
- **Commit Strategy:** 
  - `init custom PII masking prompt filter`
  - `add regex rules for email, phone, and SSN redaction`
  - `implement masking logic and unit tests`

## 5. Security & Edge Cases
- **False Positives:** Care is taken to ensure standard numbers or text aren't aggressively redacted.
- **Idempotency:** Running the filter multiple times on already redacted text is safe and does not modify it further.
