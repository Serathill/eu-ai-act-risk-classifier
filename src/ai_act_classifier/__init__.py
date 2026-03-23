"""
EU AI Act Risk Classifier - Classify AI systems by EU AI Act (Regulation 2024/1689) risk category.

Supports all risk tiers: Prohibited (Art. 5), High-Risk (Art. 6 + Annex III),
Limited Risk (Art. 50), GPAI (Art. 51-56), and Minimal Risk.

Usage:
    from ai_act_classifier import classify, AISystem

    system = AISystem(system_type="chatbot", sector="retail")
    result = classify(system)
    print(result.category)  # "LIMITED_RISK"
"""

__version__ = "1.0.0"

from .classifier import classify, classify_batch
from .models import AISystem, ClassificationResult, RiskCategory

__all__ = [
    "AISystem",
    "ClassificationResult",
    "RiskCategory",
    "classify",
    "classify_batch",
    "__version__",
]
