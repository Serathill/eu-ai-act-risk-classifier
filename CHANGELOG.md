# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-03-23

### Added
- Core classification engine with priority-ordered pipeline (Prohibited > GPAI > High-Risk > Limited > Minimal)
- Article 5 prohibited practices detection (7 practice types)
- Annex III high-risk area mapping (8 areas, 17 sub-points)
- Article 50 transparency obligation detection (4 obligation types)
- GPAI model provider classification with systemic risk tier (Art. 51-56)
- Minimal risk default classification with voluntary code references (Art. 95)
- Click-based CLI with colored output, JSON mode, and interactive mode
- Batch classification support via `classify_batch()`
- Full type hints and docstrings on all public APIs
- 40+ test cases covering all risk categories
- 4 example scripts (chatbot, HR, medical, batch)
- GitHub Actions CI pipeline (lint + test on Python 3.10-3.13)
- PyPI-ready packaging with pyproject.toml

### References
- Based on Regulation (EU) 2024/1689 (EU AI Act), published OJ L 2024/1689, 12.7.2024
- Article numbers and obligation text verified against the official consolidated text
