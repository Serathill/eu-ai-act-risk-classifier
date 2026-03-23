# EU AI Act Risk Classifier

[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/downloads/)
[![Tests](https://img.shields.io/badge/tests-40%2B%20passing-brightgreen.svg)](#testing)
[![PyPI](https://img.shields.io/badge/pip%20install-eu--ai--act--classifier-orange.svg)](#installation)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

**Classify AI systems by EU AI Act risk category. CLI + Python library.**

Determine whether your AI system is **Prohibited**, **High-Risk**, **Limited Risk**, **Minimal Risk**, or a **GPAI model** under Regulation (EU) 2024/1689 - and get the specific articles, obligations, and deadlines that apply.

```
$ ai-act-classify --system-type recruitment --sector employment --affects-people

  [!] HIGH_RISK

  High-risk AI system under Art. 6(2) + Annex III, point 4(a).
  Matched Annex III areas: Annex III, point 4(a) - Recruitment and selection.

  Relevant Articles:
  Art. 6(2), Art. 26(7)

  Annex Reference:
  Annex III, point 4(a)

  Obligations (17):
   1. Establish and maintain a risk management system (Art. 9)
   2. Data governance: training, validation, and testing datasets must meet quality criteria (Art. 10)
   3. Draw up technical documentation before placing on market (Art. 11, Annex IV)
   ...

  Compliance Deadline:
  August 2, 2026 (high-risk obligations)
```

<!-- Terminal recording placeholder: a GIF showing three classifications in sequence -
     chatbot (LIMITED_RISK in cyan), social_scoring (PROHIBITED in red),
     and recruitment (HIGH_RISK in yellow) - would go here.
     Record with asciinema or vhs (https://github.com/charmbracelet/vhs). -->

---

## Quick Start

```bash
pip install eu-ai-act-classifier
```

```python
from ai_act_classifier import classify, AISystem

result = classify(AISystem(system_type="chatbot", sector="retail"))
print(result.category)  # LIMITED_RISK
```

That's it. Three lines to know your risk category.

---

## Table of Contents

- [Installation](#installation)
- [CLI Usage](#cli-usage)
- [Python API](#python-api)
- [Risk Categories](#risk-categories)
- [Classification Logic](#classification-logic)
- [Examples](#examples)
- [API Reference](#api-reference)
- [Testing](#testing)
- [Legal Disclaimer](#legal-disclaimer)
- [Contributing](#contributing)
- [About](#about)

---

## Installation

```bash
# From PyPI
pip install eu-ai-act-classifier

# From source
git clone https://github.com/devidevs/eu-ai-act-risk-classifier.git
cd eu-ai-act-risk-classifier
pip install -e ".[dev]"
```

Requires Python 3.10+. Only dependency: `click` (for CLI).

---

## CLI Usage

### Basic Classification

```bash
# Chatbot - limited risk, transparency obligations
ai-act-classify --system-type chatbot --sector retail

# HR recruitment system - high risk
ai-act-classify --system-type recruitment --sector employment --affects-people

# Social scoring - prohibited
ai-act-classify --system-type social_scoring

# GPAI model provider
ai-act-classify --system-type general_purpose --gpai-provider

# GPAI with systemic risk (>10^25 FLOPs)
ai-act-classify --system-type general_purpose --gpai-provider --systemic-risk
```

### JSON Output

```bash
ai-act-classify --system-type chatbot --sector retail --json-output
```

```json
{
  "category": "LIMITED_RISK",
  "articles": ["Art. 50(1)", "Art. 50"],
  "obligations": ["Design the AI system so that natural persons are informed..."],
  "annex_ref": "",
  "deadline": "August 2, 2025 (transparency obligations)",
  "reasoning": "Chatbot / conversational AI system...",
  "confidence": "high"
}
```

### Interactive Mode

```bash
ai-act-classify --interactive
```

Walks you through a guided questionnaire to determine your system's classification.

### Reference Commands

```bash
ai-act-classify --list-sectors     # Show all available sectors
ai-act-classify --list-types       # Show all system types
ai-act-classify --help             # Full usage
ai-act-classify --version          # Show version
```

### All CLI Flags

| Flag | Description |
|------|-------------|
| `--system-type` | Type of AI system (required unless `--interactive`) |
| `--sector` | Operating sector (default: `other`) |
| `--affects-people` | System makes decisions about people |
| `--uses-biometric` | System processes biometric data |
| `--real-time-biometric` | Real-time biometric identification |
| `--gpai-provider` | General-purpose AI model provider |
| `--systemic-risk` | GPAI model with systemic risk |
| `--safety-component` | Safety component of Annex I product |
| `--law-enforcement` | Used by law enforcement |
| `--public-spaces` | Operates in public spaces |
| `--name` | System name for display |
| `--description` | Free-text description |
| `--json-output` | Output as JSON |
| `--interactive` | Guided classification |

---

## Python API

### Basic Usage

```python
from ai_act_classifier import classify, AISystem

system = AISystem(
    system_type="automated_decisions",
    sector="financial",
    affects_people=True,
    uses_biometric=False,
    is_gpai_provider=False,
)

result = classify(system)

print(result.category)       # HIGH_RISK
print(result.articles)       # ["Art. 6(2)"]
print(result.obligations)    # ["Risk management system (Art. 9)", ...]
print(result.annex_ref)      # "Annex III, point 5(b)"
print(result.deadline)       # "August 2, 2026 (high-risk obligations)"
print(result.reasoning)      # Human-readable explanation
print(result.confidence)     # "high"
```

### Batch Classification

```python
from ai_act_classifier import classify_batch, AISystem

systems = [
    AISystem(system_type="chatbot", sector="retail"),
    AISystem(system_type="recruitment", sector="employment", affects_people=True),
    AISystem(system_type="social_scoring"),
    AISystem(system_type="recommendation", sector="retail"),
]

results = classify_batch(systems)

for system, result in zip(systems, results):
    print(f"{system.system_type}: {result.category}")
```

Output:
```
chatbot: LIMITED_RISK
recruitment: HIGH_RISK
social_scoring: PROHIBITED
recommendation: MINIMAL_RISK
```

### Result Properties

```python
result = classify(system)

result.is_prohibited                  # True if Art. 5 banned
result.is_high_risk                   # True if Annex III match
result.requires_conformity_assessment # True for high-risk (Art. 43)
result.requires_registration          # True for high-risk + prohibited (Art. 49)
result.summary()                      # Human-readable multi-line summary
result.to_dict()                      # Serializable dictionary
```

### Reference Data

```python
from ai_act_classifier.article_5 import get_all_prohibited_practices
from ai_act_classifier.annex_iii import get_all_areas
from ai_act_classifier.article_50 import get_all_obligations
from ai_act_classifier.gpai import get_gpai_obligations

# Get all prohibited practice definitions
practices = get_all_prohibited_practices()

# Get all Annex III high-risk areas
areas = get_all_areas()

# Get all Art. 50 transparency obligations
obligations = get_all_obligations()

# Get GPAI obligations (with or without systemic risk)
gpai_obs = get_gpai_obligations(systemic_risk=True)
```

---

## Risk Categories

### Prohibited (Art. 5) - Banned, no compliance path

Effective **February 2, 2025**. Penalty: up to EUR 35M or 7% global turnover.

| Practice | Article |
|----------|---------|
| Social scoring by public authorities | Art. 5(1)(c) |
| Subliminal/manipulative techniques causing harm | Art. 5(1)(a) |
| Exploitation of age, disability, social situation | Art. 5(1)(b) |
| Predictive policing based on profiling | Art. 5(1)(d) |
| Untargeted facial image scraping | Art. 5(1)(e) |
| Emotion recognition in workplace/education | Art. 5(1)(f) |
| Biometric categorisation inferring sensitive attributes | Art. 5(1)(g) |
| Real-time remote biometric ID in public spaces (law enforcement) | Art. 5(1)(h) |

### High-Risk (Art. 6 + Annex III) - Full compliance regime

Effective **August 2, 2026**. Penalty: up to EUR 15M or 3% global turnover.

| Annex III Area | Point | Examples |
|----------------|-------|----------|
| Biometrics | 1 | Remote biometric ID, biometric categorisation |
| Critical infrastructure | 2 | Power grid AI, traffic management, water systems |
| Education | 3 | University admissions, exam proctoring, grading |
| Employment | 4 | CV screening, promotion decisions, worker monitoring |
| Essential services | 5 | Credit scoring, benefits eligibility, insurance pricing, emergency dispatch |
| Law enforcement | 6 | Recidivism risk, evidence analysis, polygraphs |
| Migration | 7 | Asylum applications, border control, visa processing |
| Justice and democracy | 8 | Court assistance, election influence |

High-risk systems must comply with Art. 8-15 (risk management, data governance, technical documentation, logging, transparency, human oversight, accuracy/robustness/cybersecurity), undergo conformity assessment (Art. 43), and register in the EU database (Art. 49).

### Limited Risk (Art. 50) - Transparency obligations

Effective **August 2, 2025**.

| System Type | Obligation |
|-------------|-----------|
| Chatbots | Inform users they are interacting with AI |
| Content generation | Mark outputs as AI-generated (machine-readable) |
| Deepfakes | Disclose content is artificially generated/manipulated |
| Emotion recognition | Inform exposed persons of system operation |

### GPAI Models (Art. 51-56) - Provider obligations

Effective **August 2, 2025**.

All GPAI providers: technical documentation, downstream provider information, copyright policy, training data summary.

GPAI with systemic risk (>10^25 FLOPs): additional model evaluation, adversarial testing, incident reporting, cybersecurity requirements.

### Minimal Risk (Art. 95) - No mandatory obligations

AI systems that don't fall into any of the above categories. Voluntary codes of conduct encouraged. General product safety, liability, and GDPR rules still apply.

---

## Classification Logic

The classifier applies checks in strict priority order:

```
Input: AISystem
  |
  +--> Art. 5 prohibited? ----YES----> PROHIBITED (system must not exist)
  |         |
  |         NO
  |         |
  +--> GPAI provider? --------YES----> GPAI (Art. 53 + maybe Art. 55)
  |         |
  |         NO
  |         |
  +--> Annex III match? ------YES----> HIGH_RISK (Art. 6-49 compliance)
  |         |
  |         NO
  |         |
  +--> Art. 50 match? --------YES----> LIMITED_RISK (transparency only)
  |         |
  |         NO
  |         |
  +--> Default --------------------------> MINIMAL_RISK (voluntary codes)
```

This means:
- A social scoring system is always PROHIBITED, even if it also matches a high-risk sector.
- A GPAI chatbot is classified as GPAI, not limited risk (provider obligations take precedence).
- Emotion recognition in the workplace is PROHIBITED (Art. 5(1)(f)), not limited risk.

---

## Examples

Four example scripts in the [`examples/`](examples/) directory:

| File | What it does |
|------|-------------|
| `classify_chatbot.py` | Classify a retail customer support chatbot |
| `classify_hr_system.py` | Classify a CV screening / recruitment AI |
| `classify_medical_ai.py` | Classify a radiology diagnostic assistant |
| `batch_classify.py` | Audit an inventory of 6 systems at once |

Run any example:
```bash
python examples/classify_chatbot.py
```

---

## API Reference

### `AISystem` (dataclass)

| Field | Type | Default | Description |
|-------|------|---------|-------------|
| `system_type` | `str` | required | System type (`chatbot`, `recruitment`, etc.) |
| `sector` | `str` | `"other"` | Operating sector (`financial`, `employment`, etc.) |
| `name` | `str` | `""` | Human-readable name |
| `affects_people` | `bool` | `False` | Makes decisions about natural persons |
| `uses_biometric` | `bool` | `False` | Processes biometric data |
| `is_real_time_biometric` | `bool` | `False` | Real-time biometric identification |
| `is_gpai_provider` | `bool` | `False` | General-purpose AI model provider |
| `gpai_systemic_risk` | `bool` | `False` | GPAI with systemic risk |
| `is_safety_component` | `bool` | `False` | Safety component of Annex I product |
| `targets_vulnerable_groups` | `bool` | `False` | Targets children, elderly, disabled |
| `is_subliminal` | `bool` | `False` | Uses subliminal techniques |
| `used_by_law_enforcement` | `bool` | `False` | Law enforcement use |
| `used_in_public_spaces` | `bool` | `False` | Operates in public spaces |
| `description` | `str` | `""` | Free-text description for keyword matching |

### `ClassificationResult` (dataclass)

| Field | Type | Description |
|-------|------|-------------|
| `category` | `RiskCategory` | `PROHIBITED`, `HIGH_RISK`, `LIMITED_RISK`, `MINIMAL_RISK`, or `GPAI` |
| `articles` | `list[str]` | Relevant EU AI Act articles |
| `obligations` | `list[str]` | Compliance obligations that apply |
| `annex_ref` | `str` | Annex III reference (if high-risk) |
| `deadline` | `str` | Compliance deadline |
| `reasoning` | `str` | Why this classification was assigned |
| `confidence` | `str` | `high`, `medium`, or `low` |

### `classify(system: AISystem) -> ClassificationResult`

Classify a single AI system. Priority: Prohibited > GPAI > High-Risk > Limited > Minimal.

### `classify_batch(systems: list[AISystem]) -> list[ClassificationResult]`

Classify multiple systems. Returns one result per input.

### `RiskCategory` (enum)

```python
RiskCategory.PROHIBITED    # "PROHIBITED"
RiskCategory.HIGH_RISK     # "HIGH_RISK"
RiskCategory.LIMITED_RISK  # "LIMITED_RISK"
RiskCategory.MINIMAL_RISK  # "MINIMAL_RISK"
RiskCategory.GPAI          # "GPAI"
```

---

## Testing

```bash
# Install dev dependencies
pip install -e ".[dev]"

# Run all tests
pytest

# Run with coverage
pytest --cov=ai_act_classifier --cov-report=term-missing

# Lint
ruff check src/ tests/

# Type check
mypy src/
```

40+ test cases covering:
- All 7 prohibited practice types
- All 8 Annex III high-risk areas
- All 4 Art. 50 transparency obligations
- GPAI base and systemic risk tiers
- Minimal risk defaults
- Priority ordering (prohibited > GPAI > high-risk > limited)
- Edge cases (case insensitivity, whitespace, batch operations)
- CLI output formats (text, JSON, interactive, reference commands)

---

## Legal Disclaimer

This tool provides automated classification based on Regulation (EU) 2024/1689 (EU AI Act). It is a technical aid for initial assessment, **not legal advice**.

The EU AI Act is complex. Classification depends on context, intended purpose, and specific deployment circumstances that a software tool cannot fully evaluate. The European Commission is issuing delegated acts and guidelines that may refine these rules.

**Always consult qualified legal counsel for compliance decisions.**

---

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

We especially need help tracking:
- Delegated acts and Commission guidelines as they are published
- Art. 6(3) exceptions (cases where Annex III match does NOT mean high-risk)
- National implementation specifics across EU member states

---

## About

Built by **[DeviDevs](https://devidevs.com)** - EU AI Act Compliance and AI Security consultants based in Bucharest, Romania.

We help organizations:
- Classify their AI systems under the EU AI Act
- Build compliance documentation (technical docs, risk management, FRIA)
- Implement required safeguards before the August 2026 deadline

**Need help with compliance?** [Book a free consultation](https://devidevs.com/eu-ai-act-consulting)

---

If this tool saved you time, please consider giving it a star. It helps others find it.

[![Star this repo](https://img.shields.io/github/stars/devidevs/eu-ai-act-risk-classifier?style=social)](https://github.com/devidevs/eu-ai-act-risk-classifier)
