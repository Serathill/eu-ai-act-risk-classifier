"""
GPAI - General-Purpose AI Model Obligations (Regulation 2024/1689, Art. 51-56).

General-purpose AI models (like GPT-4, Claude, Gemini, Llama) have their own
obligation tier separate from the risk-based classification of AI systems.

Key distinctions:
- GPAI obligations apply to MODEL PROVIDERS, not deployers.
- All GPAI models: Art. 53 obligations (technical documentation, copyright policy, etc.)
- GPAI with systemic risk: Art. 55 additional obligations (model evaluation, adversarial
  testing, incident reporting, cybersecurity).

Systemic risk threshold (Art. 51(2)):
- Cumulative training compute > 10^25 FLOPs, OR
- Designated by Commission decision based on capabilities.

Effective dates:
- GPAI obligations: August 2, 2025
- Codes of practice: May 2, 2025 (draft), August 2, 2025 (final)

Free/open-source exemption (Art. 53(2)):
- GPAI released under free/open-source license with open weights/parameters
  are exempt from some Art. 53 obligations (not from systemic risk obligations).
"""

from __future__ import annotations

from .models import AISystem, ClassificationResult, RiskCategory

# Base obligations for ALL GPAI model providers (Art. 53)
GPAI_BASE_OBLIGATIONS: list[str] = [
    ("Draw up and keep up to date technical documentation of the model (Art. 53(1)(a), Annex XI)"),
    (
        "Draw up and keep up to date information for downstream "
        "providers integrating the model (Art. 53(1)(b), Annex XII)"
    ),
    (
        "Put in place a policy to comply with Union copyright law, "
        "including text and data mining opt-out (Art. 53(1)(c))"
    ),
    (
        "Draw up and make publicly available a detailed summary of "
        "training data content, using AI Office template (Art. 53(1)(d))"
    ),
]

# Additional obligations for GPAI models with systemic risk (Art. 55)
GPAI_SYSTEMIC_RISK_OBLIGATIONS: list[str] = [
    (
        "Perform model evaluation including adversarial testing "
        "to identify and mitigate systemic risks (Art. 55(1)(a))"
    ),
    (
        "Assess and mitigate possible systemic risks at Union level, "
        "including their sources (Art. 55(1)(b))"
    ),
    (
        "Track, document, and report serious incidents and corrective "
        "measures to the AI Office without undue delay (Art. 55(1)(c))"
    ),
    (
        "Ensure adequate cybersecurity protection for the model "
        "and its physical infrastructure (Art. 55(1)(d))"
    ),
]


def check_gpai(system: AISystem) -> ClassificationResult | None:
    """Check if an AI system qualifies as a GPAI model provider.

    Args:
        system: The AI system to evaluate.

    Returns:
        ClassificationResult if GPAI obligations apply, None otherwise.
    """
    if not system.is_gpai_provider and system.system_type != "general_purpose":
        return None

    is_systemic = system.gpai_systemic_risk

    obligations = list(GPAI_BASE_OBLIGATIONS)
    articles = ["Art. 51", "Art. 53"]

    if is_systemic:
        obligations.extend(GPAI_SYSTEMIC_RISK_OBLIGATIONS)
        articles.extend(["Art. 52", "Art. 55"])
        reasoning = (
            "General-purpose AI model with systemic risk. The model meets the "
            "presumed systemic risk threshold (>10^25 FLOPs cumulative training "
            "compute) or has been designated by Commission decision. Both base "
            "GPAI obligations (Art. 53) and systemic risk obligations (Art. 55) apply."
        )
        confidence = "high"
    else:
        reasoning = (
            "General-purpose AI model provider. Base GPAI model obligations apply "
            "under Art. 53. The model does not meet the systemic risk threshold "
            "(10^25 FLOPs) and has not been designated as posing systemic risk."
        )
        confidence = "high" if system.is_gpai_provider else "medium"

    return ClassificationResult(
        category=RiskCategory.GPAI,
        articles=articles,
        obligations=obligations,
        reasoning=reasoning,
        deadline="August 2, 2025 (GPAI provisions)",
        confidence=confidence,
        system=system,
    )


def get_gpai_obligations(systemic_risk: bool = False) -> list[str]:
    """Return the list of GPAI obligations.

    Args:
        systemic_risk: Whether to include systemic risk obligations.

    Returns:
        List of obligation strings.
    """
    obligations = list(GPAI_BASE_OBLIGATIONS)
    if systemic_risk:
        obligations.extend(GPAI_SYSTEMIC_RISK_OBLIGATIONS)
    return obligations
