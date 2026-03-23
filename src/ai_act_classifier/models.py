"""Data models for the EU AI Act Risk Classifier."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class RiskCategory(str, Enum):
    """Risk categories defined by the EU AI Act (Regulation 2024/1689)."""

    PROHIBITED = "PROHIBITED"
    HIGH_RISK = "HIGH_RISK"
    LIMITED_RISK = "LIMITED_RISK"
    MINIMAL_RISK = "MINIMAL_RISK"
    GPAI = "GPAI"

    def __str__(self) -> str:
        return self.value


class Sector(str, Enum):
    """Sectors relevant to EU AI Act classification, mapped to Annex III areas."""

    BIOMETRIC = "biometric"
    CRITICAL_INFRASTRUCTURE = "critical_infrastructure"
    EDUCATION = "education"
    EMPLOYMENT = "employment"
    FINANCIAL = "financial"
    ESSENTIAL_SERVICES = "essential_services"
    LAW_ENFORCEMENT = "law_enforcement"
    MIGRATION = "migration"
    JUSTICE = "justice"
    DEMOCRATIC = "democratic"
    HEALTHCARE = "healthcare"
    INSURANCE = "insurance"
    RETAIL = "retail"
    MANUFACTURING = "manufacturing"
    ENTERTAINMENT = "entertainment"
    MARKETING = "marketing"
    AGRICULTURE = "agriculture"
    TRANSPORT = "transport"
    ENERGY = "energy"
    WATER = "water"
    TELECOM = "telecom"
    OTHER = "other"

    def __str__(self) -> str:
        return self.value


class SystemType(str, Enum):
    """Types of AI systems relevant to classification."""

    CHATBOT = "chatbot"
    CONTENT_GENERATION = "content_generation"
    DEEPFAKE = "deepfake"
    EMOTION_RECOGNITION = "emotion_recognition"
    BIOMETRIC_IDENTIFICATION = "biometric_identification"
    BIOMETRIC_CATEGORISATION = "biometric_categorisation"
    AUTOMATED_DECISIONS = "automated_decisions"
    SOCIAL_SCORING = "social_scoring"
    PREDICTIVE_POLICING = "predictive_policing"
    RECOMMENDATION = "recommendation"
    MONITORING = "monitoring"
    RISK_ASSESSMENT = "risk_assessment"
    RECRUITMENT = "recruitment"
    CREDIT_SCORING = "credit_scoring"
    SAFETY_COMPONENT = "safety_component"
    MANIPULATION = "manipulation"
    VULNERABILITY_EXPLOITATION = "vulnerability_exploitation"
    GENERAL_PURPOSE = "general_purpose"
    CUSTOM = "custom"

    def __str__(self) -> str:
        return self.value


@dataclass
class AISystem:
    """Represents an AI system to be classified under the EU AI Act.

    Attributes:
        name: Human-readable name for the system.
        system_type: The type of AI system (chatbot, biometric, etc.).
        sector: The sector where the system operates.
        affects_people: Whether the system makes or influences decisions about natural persons.
        uses_biometric: Whether the system processes biometric data.
        is_real_time_biometric: Whether biometric ID happens in real-time.
        is_gpai_provider: Whether this is a GPAI model provider (Art. 51-56).
        gpai_systemic_risk: Whether the GPAI model poses systemic risk.
        is_safety_component: Whether it is a safety component (Annex I).
        targets_vulnerable_groups: Targets children, elderly, or disabled.
        is_subliminal: Whether the system uses subliminal or manipulative techniques.
        used_by_law_enforcement: Whether the system is used by law enforcement authorities.
        used_in_public_spaces: Whether biometric systems operate in publicly accessible spaces.
        description: Optional free-text description for context.
    """

    system_type: str
    sector: str = "other"
    name: str = ""
    affects_people: bool = False
    uses_biometric: bool = False
    is_real_time_biometric: bool = False
    is_gpai_provider: bool = False
    gpai_systemic_risk: bool = False
    is_safety_component: bool = False
    targets_vulnerable_groups: bool = False
    is_subliminal: bool = False
    used_by_law_enforcement: bool = False
    used_in_public_spaces: bool = False
    description: str = ""

    def __post_init__(self) -> None:
        """Normalize string fields to lowercase for consistent matching."""
        self.system_type = self.system_type.lower().strip()
        self.sector = self.sector.lower().strip()


@dataclass
class ClassificationResult:
    """The result of classifying an AI system under the EU AI Act.

    Attributes:
        category: The risk category (PROHIBITED, HIGH_RISK, LIMITED_RISK, MINIMAL_RISK, GPAI).
        articles: List of relevant EU AI Act articles.
        obligations: List of compliance obligations that apply.
        annex_ref: Reference to specific Annex III point (if high-risk).
        deadline: The compliance deadline.
        reasoning: Explanation of why this classification was assigned.
        confidence: How confident the classifier is (high/medium/low).
        system: The original AISystem that was classified.
    """

    category: RiskCategory
    articles: list[str] = field(default_factory=list)
    obligations: list[str] = field(default_factory=list)
    annex_ref: str = ""
    deadline: str = ""
    reasoning: str = ""
    confidence: str = "high"
    system: AISystem | None = None

    @property
    def is_prohibited(self) -> bool:
        """Check if the system is classified as prohibited."""
        return self.category == RiskCategory.PROHIBITED

    @property
    def is_high_risk(self) -> bool:
        """Check if the system is classified as high-risk."""
        return self.category == RiskCategory.HIGH_RISK

    @property
    def requires_conformity_assessment(self) -> bool:
        """Check if the system requires a conformity assessment (Art. 43)."""
        return self.category == RiskCategory.HIGH_RISK

    @property
    def requires_registration(self) -> bool:
        """Check if the system must be registered in the EU database (Art. 49)."""
        return self.category in (RiskCategory.HIGH_RISK, RiskCategory.PROHIBITED)

    def summary(self) -> str:
        """Return a human-readable summary of the classification."""
        lines = [
            f"Classification: {self.category.value}",
            f"Reasoning: {self.reasoning}",
        ]
        if self.articles:
            lines.append(f"Relevant articles: {', '.join(self.articles)}")
        if self.annex_ref:
            lines.append(f"Annex reference: {self.annex_ref}")
        if self.obligations:
            lines.append(f"Obligations ({len(self.obligations)}):")
            for ob in self.obligations:
                lines.append(f"  - {ob}")
        if self.deadline:
            lines.append(f"Compliance deadline: {self.deadline}")
        return "\n".join(lines)

    def to_dict(self) -> dict:
        """Serialize the result to a dictionary."""
        return {
            "category": self.category.value,
            "articles": self.articles,
            "obligations": self.obligations,
            "annex_ref": self.annex_ref,
            "deadline": self.deadline,
            "reasoning": self.reasoning,
            "confidence": self.confidence,
        }
