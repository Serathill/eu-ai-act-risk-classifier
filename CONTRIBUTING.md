# Contributing to EU AI Act Risk Classifier

Thank you for your interest in improving this project. This tool helps organizations understand their obligations under the EU AI Act, and accuracy matters.

## How to Contribute

### Report Issues

Found an incorrect classification? A missing article reference? An obligation that changed?

Open an issue with:
- The AI system description you classified
- The result you got
- What you expected (with article reference from Regulation 2024/1689)

### Submit Changes

1. Fork the repository
2. Create a feature branch: `git checkout -b fix/annex-iii-point-5`
3. Make your changes
4. Add or update tests (every classification path must have test coverage)
5. Run the test suite: `pytest`
6. Run the linter: `ruff check src/ tests/`
7. Run type checking: `mypy src/`
8. Submit a pull request

### Development Setup

```bash
git clone https://github.com/devidevs/eu-ai-act-risk-classifier.git
cd eu-ai-act-risk-classifier
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest
```

### Code Standards

- Type hints on all function signatures and return types
- Docstrings on all public functions (Google style)
- Article references must cite the correct article from Regulation (EU) 2024/1689
- No AI slop: avoid words like "delve", "tapestry", "pivotal", "seamless", "leverage"
- Keep obligations text factual and precise, not promotional

### What We Need Help With

- **Delegated acts tracking**: The European Commission is issuing delegated acts that refine the classification rules. Help us keep the classifier up to date.
- **Art. 6(3) exceptions**: The narrow exceptions where a system matches Annex III but is NOT high-risk need better coverage.
- **National implementation**: As EU member states transpose the Act, national specifics may affect classification. Help us track these.
- **Translations**: The CLI output could support multiple EU languages.

### Legal Accuracy

This is a technical classification tool, not legal advice. But we aim for accuracy. When adding or changing classification logic:

1. Always cite the specific article and paragraph
2. Use the official English text of Regulation (EU) 2024/1689
3. Note any recital that clarifies the legislative intent
4. If the interpretation is ambiguous, flag it in the code with a comment

## Code of Conduct

Be professional. Be helpful. Be accurate. We are building a tool that helps organizations navigate real regulation with real consequences.
