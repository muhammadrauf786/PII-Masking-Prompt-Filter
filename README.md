# PII Masking Prompt Filter: Regex Redaction for LLM Prompts

A small Python prompt guard that scans outgoing text and replaces email addresses, US style phone numbers, and Social Security Number format values with redaction tokens before the text reaches an external LLM provider.

Full write-up: https://muhammadrauf.com/pii-masking-python-llm-prompts/

## Features

- Email redaction with plus addressing and subdomain support, replaced with `[EMAIL_REDACTED]`
- US phone redaction for dashed, dotted, spaced, and ten digit forms, replaced with `[PHONE_REDACTED]`
- SSN format redaction for the three two four dashed shape, replaced with `[SSN_REDACTED]`
- Ordered rule list of dictionaries, so a new pattern is one more entry
- Idempotent: running the filter on already redacted text changes nothing
- Standard library only, the filter itself has no dependencies

## Installation

Requires Python 3.9 or newer. Clone the repository:

```bash
git clone https://github.com/muhammadrauf786/PII-Masking-Prompt-Filter.git
cd PII-Masking-Prompt-Filter
python src/pii_filter.py
```

`requirements.txt` pins pytest 8.0.0 for testing. The shipped tests use `unittest` from the standard library.

## Usage

```python
from src.pii_filter import PIIFilter

pii_filter = PIIFilter()
safe_prompt = pii_filter.mask(
    "Email the invoice to sara.ahmed@example.com or call 555-123-4567"
)
print(safe_prompt)
# Email the invoice to [EMAIL_REDACTED] or call [PHONE_REDACTED]
```

Send only the masked string to your LLM provider. Keep any original value you still need inside your own system.

## Configuration

No configuration file or environment variables. Rules are defined in the `PIIFilter` constructor in `src/pii_filter.py`. Add a rule dictionary with a name, a compiled pattern, and a replacement token to extend coverage, and add tests for both matches and near misses.

## Testing

```bash
python -m unittest discover -s tests -v
```

Honest status at this release: four of five tests pass. `test_phone_redaction` fails for the bracketed format because the pattern starts with a word boundary before an optional opening bracket, so `(123) 456-7890` becomes `([PHONE_REDACTED]` with the bracket left behind. The failing test is kept visible rather than weakened.

## Limitations

- Only three pattern families: email, US phone, SSN format. Names, addresses, credit cards, API keys, IP addresses, passport numbers, and non US phone or ID formats pass through.
- Email top level domains longer than seven characters are missed, for example `user@site.technology`. The TLD character class also accepts a literal pipe.
- Bracketed phone numbers leave the opening bracket behind, country codes and extensions survive, and any bare ten digit run, including order numbers, is masked as a phone.
- SSN values must use hyphens. Spaced forms are not detected, and no validity check separates a real SSN from a lookalike.
- Regex masking is one layer, not anonymisation. Combine it with entity detection, locale rules, provider retention settings, and process controls for sensitive workflows.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT. See [LICENSE](LICENSE). Copyright holder as stated in the LICENSE file.

Maintainer: Muhammad Rauf. Related work: https://muhammadrauf.com/ai-solutions/
