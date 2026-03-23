"""
Article 5 - Prohibited AI Practices (Regulation 2024/1689).

This module checks whether an AI system falls under the prohibited practices
defined in Article 5 of the EU AI Act. These practices are banned outright
with no compliance path - the system must not be placed on the market or used.

Prohibited practices (effective February 2, 2025):
  (a) Subliminal, manipulative, or deceptive techniques causing harm
  (b) Exploitation of vulnerabilities (age, disability, social/economic situation)
  (c) Social scoring by public authorities (or private parties with equivalent effect)
  (d) Individual risk assessment/profiling to predict criminal offences (predictive policing)
  (e) Untargeted scraping of facial images for facial recognition databases
  (f) Emotion recognition in workplace and education (except medical/safety reasons)
  (g) Biometric categorisation inferring sensitive attributes (race, political opinions, etc.)
  (h) Real-time remote biometric identification in publicly accessible spaces
      for law enforcement (with narrow exceptions in Art. 5(2)-(3))
"""

from __future__ import annotations

from .models import AISystem, ClassificationResult, RiskCategory

# Mapping of prohibited practice identifiers to their Article 5 sub-points
# and human-readable descriptions.
PROHIBITED_PRACTICES: list[dict] = [
    {
        "id": "social_scoring",
        "article": "Art. 5(1)(c)",
        "description": (
            "Social scoring: evaluation or classification of natural persons based on "
            "social behaviour or personal characteristics, leading to detrimental or "
            "unfavourable treatment unrelated to the context of data collection."
        ),
        "system_types": ["social_scoring"],
        "check_fields": [],
    },
    {
        "id": "manipulation",
        "article": "Art. 5(1)(a)",
        "description": (
            "Subliminal or manipulative techniques: deploying subliminal techniques "
            "beyond a person's consciousness, or purposefully manipulative or deceptive "
            "techniques, to materially distort behaviour causing significant harm."
        ),
        "system_types": ["manipulation"],
        "check_fields": ["is_subliminal"],
    },
    {
        "id": "vulnerability_exploitation",
        "article": "Art. 5(1)(b)",
        "description": (
            "Vulnerability exploitation: exploiting vulnerabilities of specific groups "
            "due to age, disability, or social/economic situation to materially distort "
            "behaviour causing significant harm."
        ),
        "system_types": ["vulnerability_exploitation"],
        "check_fields": ["targets_vulnerable_groups"],
    },
    {
        "id": "predictive_policing",
        "article": "Art. 5(1)(d)",
        "description": (
            "Predictive policing: individual risk assessments of natural persons to "
            "assess or predict the risk of committing a criminal offence, based solely "
            "on profiling or personality traits. Does not apply to AI supporting human "
            "assessment based on objective, verifiable facts linked to criminal activity."
        ),
        "system_types": ["predictive_policing"],
        "check_fields": [],
    },
    {
        "id": "real_time_biometric_public",
        "article": "Art. 5(1)(h)",
        "description": (
            "Real-time remote biometric identification in publicly accessible spaces "
            "for law enforcement purposes. Narrow exceptions exist for targeted search "
            "of specific crime victims, prevention of imminent terrorist threats, and "
            "identification of suspects of serious crimes (Art. 5(2)-(3))."
        ),
        "system_types": ["biometric_identification"],
        "check_fields": [
            "is_real_time_biometric",
            "used_in_public_spaces",
            "used_by_law_enforcement",
        ],
    },
    {
        "id": "emotion_recognition_workplace",
        "article": "Art. 5(1)(f)",
        "description": (
            "Emotion recognition in workplace or educational institutions, except where "
            "intended for medical or safety reasons (e.g., monitoring fatigue of pilots)."
        ),
        "system_types": ["emotion_recognition"],
        "check_fields": [],
        "prohibited_sectors": ["employment", "education"],
    },
    {
        "id": "biometric_categorisation_sensitive",
        "article": "Art. 5(1)(g)",
        "description": (
            "Biometric categorisation systems that categorise natural persons based on "
            "biometric data to infer race, political opinions, trade union membership, "
            "religious or philosophical beliefs, sex life, or sexual orientation. "
            "Does not apply to labelling or filtering of lawfully acquired biometric "
            "datasets or categorisation by law enforcement."
        ),
        "system_types": ["biometric_categorisation"],
        "check_fields": ["uses_biometric"],
    },
]


def check_prohibited(system: AISystem) -> ClassificationResult | None:
    """Check if an AI system falls under Article 5 prohibited practices.

    Evaluates the system against all prohibited practice definitions.
    Returns a ClassificationResult with PROHIBITED category if matched,
    or None if no prohibited practice is triggered.

    Args:
        system: The AI system to evaluate.

    Returns:
        ClassificationResult if prohibited, None otherwise.
    """
    for practice in PROHIBITED_PRACTICES:
        if _matches_practice(system, practice):
            return ClassificationResult(
                category=RiskCategory.PROHIBITED,
                articles=[practice["article"], "Art. 5"],
                obligations=[
                    "System must NOT be placed on the EU market",
                    "System must NOT be put into service in the EU",
                    "System must NOT be used in the EU",
                    "Existing deployments must be withdrawn",
                    (
                        "Violation penalty: up to EUR 35 million "
                        "or 7% of global annual turnover (Art. 99(3))"
                    ),
                ],
                reasoning=practice["description"],
                deadline="February 2, 2025 (already in force)",
                confidence="high",
                system=system,
            )

    return None


def _matches_practice(system: AISystem, practice: dict) -> bool:
    """Check if a system matches a specific prohibited practice definition.

    Matches on system_type first, then checks additional required fields.
    For practices with prohibited_sectors, also checks the sector match.
    """
    # Check system type match
    type_match = system.system_type in practice["system_types"]

    # Special case: real-time biometric needs ALL three flags
    if practice["id"] == "real_time_biometric_public":
        return (
            type_match
            and system.is_real_time_biometric
            and system.used_in_public_spaces
            and system.used_by_law_enforcement
        )

    # Special case: emotion recognition is only prohibited in specific sectors
    if practice["id"] == "emotion_recognition_workplace":
        return type_match and system.sector in practice.get("prohibited_sectors", [])

    # Special case: manipulation requires subliminal flag
    if practice["id"] == "manipulation":
        return type_match or system.is_subliminal

    # Special case: vulnerability exploitation requires the flag
    if practice["id"] == "vulnerability_exploitation":
        return type_match or system.targets_vulnerable_groups

    # Special case: biometric categorisation requires biometric flag
    if practice["id"] == "biometric_categorisation_sensitive":
        return type_match and system.uses_biometric

    # Default: match on system type
    return type_match


def get_all_prohibited_practices() -> list[dict]:
    """Return all prohibited practice definitions for reference.

    Returns:
        List of practice dictionaries with id, article, and description.
    """
    return [
        {"id": p["id"], "article": p["article"], "description": p["description"]}
        for p in PROHIBITED_PRACTICES
    ]
