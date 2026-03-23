"""
Article 50 - Transparency Obligations for Limited-Risk AI Systems (Regulation 2024/1689).

Limited-risk systems are not banned or subject to the full high-risk compliance regime,
but they must meet specific transparency obligations so that people interacting with
AI know they are doing so.

Art. 50 obligations:
  (1) AI systems intended for direct interaction with natural persons must be designed
      so that persons are informed they are interacting with AI (unless obvious from context).
  (2) Providers of AI systems generating synthetic audio, image, video, or text content
      must ensure outputs are marked as artificially generated in a machine-readable format.
  (3) Deployers of emotion recognition or biometric categorisation systems must inform
      exposed persons of the system's operation and process data in accordance with GDPR.
  (4) Deployers of deepfake systems must disclose that content has been artificially
      generated or manipulated.

Effective: August 2, 2025 (transparency obligations).
"""

from __future__ import annotations

from dataclasses import dataclass

from .models import AISystem, ClassificationResult, RiskCategory


@dataclass
class TransparencyObligation:
    """A specific transparency obligation under Article 50.

    Attributes:
        article: The specific article sub-point.
        applies_to: Who the obligation applies to (provider/deployer).
        description: What must be done.
        system_types: System types that trigger this obligation.
    """

    article: str
    applies_to: str
    description: str
    system_types: list[str]


TRANSPARENCY_OBLIGATIONS: list[TransparencyObligation] = [
    TransparencyObligation(
        article="Art. 50(1)",
        applies_to="provider",
        description=(
            "Design the AI system so that natural persons are informed they are "
            "interacting with an AI system, unless this is obvious from the "
            "circumstances and context of use. This applies to chatbots, virtual "
            "assistants, and any AI that directly interacts with people."
        ),
        system_types=["chatbot"],
    ),
    TransparencyObligation(
        article="Art. 50(2)",
        applies_to="provider",
        description=(
            "Ensure that AI-generated synthetic audio, image, video, or text content "
            "is marked in a machine-readable format as artificially generated or "
            "manipulated. Use technical solutions that are effective, interoperable, "
            "robust, and reliable (e.g., C2PA metadata, watermarking)."
        ),
        system_types=["content_generation", "deepfake"],
    ),
    TransparencyObligation(
        article="Art. 50(3)",
        applies_to="deployer",
        description=(
            "Inform natural persons exposed to emotion recognition or biometric "
            "categorisation systems about the operation of the system and process "
            "personal data in accordance with GDPR, the Law Enforcement Directive, "
            "and national law."
        ),
        system_types=["emotion_recognition", "biometric_categorisation"],
    ),
    TransparencyObligation(
        article="Art. 50(4)",
        applies_to="deployer",
        description=(
            "Disclose that audio, image, or video content has been artificially "
            "generated or manipulated (deepfake). Disclosure must be made in a "
            "clear and distinguishable manner at the latest at the time of first "
            "display. Exception for content that is part of an obviously artistic, "
            "creative, satirical, or fictional work."
        ),
        system_types=["deepfake"],
    ),
]

# System types that trigger limited-risk classification
LIMITED_RISK_TYPES: set[str] = {
    "chatbot",
    "content_generation",
    "deepfake",
    "emotion_recognition",
}


def check_limited_risk(system: AISystem) -> ClassificationResult | None:
    """Check if an AI system falls under Article 50 limited-risk transparency obligations.

    Args:
        system: The AI system to evaluate.

    Returns:
        ClassificationResult if limited-risk obligations apply, None otherwise.
    """
    if system.system_type not in LIMITED_RISK_TYPES:
        return None

    applicable = _get_applicable_obligations(system)
    if not applicable:
        return None

    articles = sorted(set(ob.article for ob in applicable))
    articles.append("Art. 50")

    obligations = [ob.description for ob in applicable]

    # Determine reasoning based on system type
    type_descriptions = {
        "chatbot": (
            "Chatbot / conversational AI system - users must be informed they are "
            "interacting with an AI system (Art. 50(1))."
        ),
        "content_generation": (
            "AI-generated content system - outputs must be marked as artificially "
            "generated in a machine-readable format (Art. 50(2))."
        ),
        "deepfake": (
            "Deepfake / synthetic media system - content must be disclosed as "
            "artificially generated or manipulated (Art. 50(2), Art. 50(4))."
        ),
        "emotion_recognition": (
            "Emotion recognition system (outside prohibited workplace/education context) - "
            "exposed persons must be informed of the system's operation (Art. 50(3))."
        ),
    }

    reasoning = type_descriptions.get(
        system.system_type,
        "System triggers Article 50 transparency obligations.",
    )

    return ClassificationResult(
        category=RiskCategory.LIMITED_RISK,
        articles=articles,
        obligations=obligations,
        reasoning=reasoning,
        deadline="August 2, 2025 (transparency obligations)",
        confidence="high",
        system=system,
    )


def _get_applicable_obligations(system: AISystem) -> list[TransparencyObligation]:
    """Get all transparency obligations that apply to a given system."""
    return [ob for ob in TRANSPARENCY_OBLIGATIONS if system.system_type in ob.system_types]


def get_all_obligations() -> list[dict]:
    """Return all transparency obligations for reference.

    Returns:
        List of obligation dictionaries.
    """
    return [
        {
            "article": ob.article,
            "applies_to": ob.applies_to,
            "description": ob.description,
            "system_types": ob.system_types,
        }
        for ob in TRANSPARENCY_OBLIGATIONS
    ]
