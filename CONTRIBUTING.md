# Contributing

Thanks for your interest in the PII Masking Prompt Filter.

## Setup

- Python 3.9 or newer
- Clone the repo and run `python -m unittest discover -s tests -v`

## Process

- Open an issue first for new detection categories or locale support.
- Every rule change needs match and near miss tests with exact input and output.
- Report false positives and false negatives with a minimal example string. Never paste real personal data into an issue.
- Keep the filter dependency free unless there is a strong reason.
- One focused change per pull request, with test output in the description. Note the known failing bracketed phone test until it is fixed.
