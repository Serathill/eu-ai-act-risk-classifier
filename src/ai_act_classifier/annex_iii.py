"""
Annex III - High-Risk AI Systems (Regulation 2024/1689).

This module maps the eight areas of Annex III where AI systems are considered
high-risk when used in specific contexts. Combined with Art. 6(2), this forms
the basis for high-risk classification.

Annex III Areas:
  1. Biometrics (remote biometric identification, biometric categorisation)
  2. Critical infrastructure (safety components in management/operation)
  3. Education and vocational training (access, assessment, monitoring)
  4. Employment, workers management, access to self-employment
  5. Access to essential private/public services and benefits
  6. Law enforcement
  7. Migration, asylum, border control management
  8. Administration of justice and democratic processes
"""

from __future__ import annotations

from dataclasses import dataclass

from .models import AISystem


@dataclass
class AnnexIIIArea:
    """Represents one area from Annex III of the EU AI Act.

    Attributes:
        point: The Annex III point number (1-8).
        sub_point: The sub-point letter (a, b, c, etc.).
        title: Short title of the area.
        description: What this area covers.
        sectors: Sectors that map to this area.
        system_types: System types that map to this area.
        keywords: Additional keywords for matching descriptions.
        articles: Relevant articles beyond Art. 6.
        obligations: Key obligations for systems in this area.
    """

    point: int
    sub_point: str
    title: str
    description: str
    sectors: list[str]
    system_types: list[str]
    keywords: list[str]
    articles: list[str]
    obligations: list[str]


# Complete mapping of Annex III areas
ANNEX_III_AREAS: list[AnnexIIIArea] = [
    # 1. Biometrics
    AnnexIIIArea(
        point=1,
        sub_point="a",
        title="Remote biometric identification",
        description=(
            "AI systems intended to be used for remote biometric identification "
            "of natural persons, excluding verification (one-to-one matching)."
        ),
        sectors=["biometric"],
        system_types=["biometric_identification"],
        keywords=["facial recognition", "biometric identification", "face matching"],
        articles=["Art. 6(2)", "Art. 26(10)", "Art. 27"],
        obligations=[
            "Fundamental rights impact assessment (Art. 27)",
            "Registration in EU database before deployment (Art. 49)",
            "Real-time use requires prior judicial authorisation (Art. 5(2))",
        ],
    ),
    AnnexIIIArea(
        point=1,
        sub_point="b",
        title="Biometric categorisation",
        description=(
            "AI systems intended for biometric categorisation of natural persons "
            "based on biometric data to assign them to specific categories."
        ),
        sectors=["biometric"],
        system_types=["biometric_categorisation"],
        keywords=["biometric categorisation", "biometric classification"],
        articles=["Art. 6(2)"],
        obligations=[],
    ),
    # 2. Critical infrastructure
    AnnexIIIArea(
        point=2,
        sub_point="a",
        title="Critical infrastructure safety components",
        description=(
            "AI systems intended to be used as safety components in the management "
            "and operation of critical digital infrastructure, road traffic, or "
            "supply of water, gas, heating, or electricity."
        ),
        sectors=["critical_infrastructure", "transport", "energy", "water"],
        system_types=["safety_component", "monitoring"],
        keywords=[
            "safety component",
            "critical infrastructure",
            "power grid",
            "traffic management",
        ],
        articles=["Art. 6(2)"],
        obligations=[
            "Integration with existing safety management systems",
            "Testing under foreseeable abnormal conditions",
        ],
    ),
    # 3. Education and vocational training
    AnnexIIIArea(
        point=3,
        sub_point="a",
        title="Educational access and admission",
        description=(
            "AI systems intended to determine access, admission, or assignment "
            "of natural persons to educational and vocational training institutions "
            "at all levels."
        ),
        sectors=["education"],
        system_types=["automated_decisions", "risk_assessment"],
        keywords=["admission", "enrollment", "student selection", "university admission"],
        articles=["Art. 6(2)"],
        obligations=[
            "Human oversight with ability to override (Art. 14)",
            "Transparency to affected persons (Art. 13)",
        ],
    ),
    AnnexIIIArea(
        point=3,
        sub_point="b",
        title="Educational assessment and monitoring",
        description=(
            "AI systems intended to evaluate learning outcomes, including systems "
            "used to steer the learning process, and AI systems used for monitoring "
            "and detecting prohibited behaviour during tests."
        ),
        sectors=["education"],
        system_types=["monitoring", "risk_assessment", "automated_decisions"],
        keywords=["grading", "exam proctoring", "student assessment", "learning evaluation"],
        articles=["Art. 6(2)"],
        obligations=[
            "Accuracy requirements for assessment (Art. 15)",
            "Record-keeping of assessment decisions (Art. 12)",
        ],
    ),
    # 4. Employment, workers management
    AnnexIIIArea(
        point=4,
        sub_point="a",
        title="Recruitment and selection",
        description=(
            "AI systems intended to be used for recruitment or selection of "
            "natural persons, in particular to place targeted job advertisements, "
            "analyse and filter applications, and evaluate candidates."
        ),
        sectors=["employment"],
        system_types=["recruitment", "automated_decisions", "risk_assessment"],
        keywords=["recruitment", "hiring", "cv screening", "candidate evaluation", "hr"],
        articles=["Art. 6(2)", "Art. 26(7)"],
        obligations=[
            "Inform workers' representatives before deployment (Art. 26(7))",
            "Non-discrimination testing (Art. 10(2)(f))",
            "Human oversight in hiring decisions (Art. 14)",
        ],
    ),
    AnnexIIIArea(
        point=4,
        sub_point="b",
        title="Working conditions and management decisions",
        description=(
            "AI systems intended to make decisions affecting terms of work-related "
            "relationships, promotion, termination, task allocation based on individual "
            "behaviour, personal traits or characteristics, and monitoring/evaluation "
            "of work performance and behaviour."
        ),
        sectors=["employment"],
        system_types=["monitoring", "automated_decisions"],
        keywords=[
            "performance review",
            "promotion",
            "termination",
            "task allocation",
            "worker monitoring",
        ],
        articles=["Art. 6(2)", "Art. 26(7)"],
        obligations=[
            "Inform workers' representatives before deployment (Art. 26(7))",
            "Meaningful human oversight for termination decisions (Art. 14)",
        ],
    ),
    # 5. Essential services
    AnnexIIIArea(
        point=5,
        sub_point="a",
        title="Essential public services eligibility",
        description=(
            "AI systems intended to evaluate eligibility of natural persons for "
            "public assistance benefits and services, and to grant, reduce, revoke, "
            "or reclaim such benefits and services."
        ),
        sectors=["essential_services"],
        system_types=["automated_decisions", "risk_assessment"],
        keywords=["benefits", "welfare", "public assistance", "social services", "eligibility"],
        articles=["Art. 6(2)"],
        obligations=[
            "Right to explanation for affected persons",
            "Human review mechanism for adverse decisions",
        ],
    ),
    AnnexIIIArea(
        point=5,
        sub_point="b",
        title="Credit scoring",
        description=(
            "AI systems intended to evaluate the creditworthiness of natural "
            "persons, with the exception of systems used for detecting financial fraud."
        ),
        sectors=["financial", "insurance"],
        system_types=["credit_scoring", "risk_assessment", "automated_decisions"],
        keywords=["credit score", "creditworthiness", "loan approval", "mortgage", "lending"],
        articles=["Art. 6(2)"],
        obligations=[
            "Explanation of factors leading to credit decision",
            "Non-discrimination in credit assessment (Art. 10)",
        ],
    ),
    AnnexIIIArea(
        point=5,
        sub_point="c",
        title="Insurance risk assessment",
        description=(
            "AI systems intended for risk assessment and pricing in relation to "
            "natural persons in life and health insurance."
        ),
        sectors=["insurance", "healthcare"],
        system_types=["risk_assessment", "automated_decisions"],
        keywords=["insurance pricing", "health insurance", "life insurance", "risk premium"],
        articles=["Art. 6(2)"],
        obligations=[
            "Transparency in risk factors used",
            "Non-discrimination safeguards",
        ],
    ),
    AnnexIIIArea(
        point=5,
        sub_point="d",
        title="Emergency services dispatch",
        description=(
            "AI systems intended to evaluate and classify emergency calls, including "
            "to establish priority of dispatching of emergency first response services."
        ),
        sectors=["essential_services"],
        system_types=["automated_decisions", "risk_assessment"],
        keywords=["emergency dispatch", "911", "112", "triage", "emergency priority"],
        articles=["Art. 6(2)"],
        obligations=[
            "Fail-safe human backup for emergency classification",
            "Accuracy and reliability requirements (Art. 15)",
        ],
    ),
    # 6. Law enforcement
    AnnexIIIArea(
        point=6,
        sub_point="a",
        title="Law enforcement risk assessment",
        description=(
            "AI systems intended to be used by law enforcement authorities for "
            "individual risk assessments of natural persons to assess the risk "
            "of a natural person offending or reoffending, or the risk for "
            "potential victims of criminal offences."
        ),
        sectors=["law_enforcement"],
        system_types=["risk_assessment", "automated_decisions"],
        keywords=["recidivism", "criminal risk", "threat assessment"],
        articles=["Art. 6(2)", "Art. 26(10)"],
        obligations=[
            "Fundamental rights impact assessment (Art. 27)",
            "Registration in EU database (Art. 49)",
            "Human oversight by qualified personnel (Art. 14)",
        ],
    ),
    AnnexIIIArea(
        point=6,
        sub_point="b",
        title="Law enforcement evidence analysis",
        description=(
            "AI systems intended as polygraphs or similar tools, or to detect "
            "the emotional state, or to analyse evidence in the course of "
            "investigation or prosecution of criminal offences."
        ),
        sectors=["law_enforcement"],
        system_types=["emotion_recognition", "monitoring"],
        keywords=["polygraph", "lie detection", "evidence analysis", "forensic"],
        articles=["Art. 6(2)"],
        obligations=[
            "Cannot be sole basis for decisions (Art. 14(4))",
            "Accuracy validation requirements",
        ],
    ),
    # 7. Migration, asylum, border control
    AnnexIIIArea(
        point=7,
        sub_point="a",
        title="Migration risk assessment",
        description=(
            "AI systems intended to be used by competent public authorities for "
            "examining applications for asylum, visa, and residence permits, and "
            "associated complaints regarding eligibility."
        ),
        sectors=["migration"],
        system_types=["risk_assessment", "automated_decisions"],
        keywords=["asylum", "visa", "residence permit", "immigration"],
        articles=["Art. 6(2)", "Art. 27"],
        obligations=[
            "Fundamental rights impact assessment (Art. 27)",
            "Human review of all adverse decisions",
        ],
    ),
    AnnexIIIArea(
        point=7,
        sub_point="b",
        title="Border control document verification",
        description=(
            "AI systems intended for assessing security risks posed by natural "
            "persons entering the territory of a Member State, and for verifying "
            "the authenticity of travel documents."
        ),
        sectors=["migration"],
        system_types=["risk_assessment", "biometric_identification"],
        keywords=["border control", "document verification", "passport check", "entry screening"],
        articles=["Art. 6(2)"],
        obligations=[
            "Accuracy requirements for document verification (Art. 15)",
        ],
    ),
    # 8. Administration of justice and democratic processes
    AnnexIIIArea(
        point=8,
        sub_point="a",
        title="Justice - research and interpretation of law",
        description=(
            "AI systems intended to assist a judicial authority in researching "
            "and interpreting facts and the law and in applying the law to a "
            "concrete set of facts, or to be used in a similar way in "
            "alternative dispute resolution."
        ),
        sectors=["justice"],
        system_types=["automated_decisions", "risk_assessment"],
        keywords=["judicial", "court", "legal analysis", "dispute resolution", "sentencing"],
        articles=["Art. 6(2)"],
        obligations=[
            "Cannot replace judicial decision-making (Art. 14)",
            "Transparency to parties in proceedings",
        ],
    ),
    AnnexIIIArea(
        point=8,
        sub_point="b",
        title="Influence on elections and democratic processes",
        description=(
            "AI systems intended to influence the outcome of an election or "
            "referendum or the voting behaviour of natural persons in the "
            "exercise of their vote. Does not include systems whose output "
            "does not directly interact with natural persons (e.g., tools "
            "for organising, optimising, or structuring political campaigns)."
        ),
        sectors=["democratic"],
        system_types=["manipulation", "content_generation", "recommendation"],
        keywords=["election", "voting", "referendum", "political campaign", "voter targeting"],
        articles=["Art. 6(2)"],
        obligations=[
            "Transparency about AI use in political messaging",
            "Non-manipulation safeguards",
        ],
    ),
]


def find_matching_areas(system: AISystem) -> list[AnnexIIIArea]:
    """Find all Annex III areas that match a given AI system.

    Checks sector, system_type, and description keywords to determine
    which Annex III high-risk areas apply.

    Args:
        system: The AI system to check against Annex III.

    Returns:
        List of matching AnnexIIIArea objects, ordered by point number.
    """
    matches: list[AnnexIIIArea] = []

    for area in ANNEX_III_AREAS:
        if _matches_area(system, area):
            matches.append(area)

    return sorted(matches, key=lambda a: (a.point, a.sub_point))


def _matches_area(system: AISystem, area: AnnexIIIArea) -> bool:
    """Check if a system matches a specific Annex III area.

    Matching is done by:
    1. Sector match AND (system_type match OR affects_people for automated decisions)
    2. System type match AND sector match
    3. Description keyword match AND sector match
    """
    sector_match = system.sector in area.sectors
    type_match = system.system_type in area.system_types

    # Direct match: sector + type
    if sector_match and type_match:
        return True

    # Sector match + affects people + decision-related type
    if (
        sector_match
        and system.affects_people
        and system.system_type
        in (
            "automated_decisions",
            "risk_assessment",
            "recruitment",
            "credit_scoring",
        )
    ):
        return True

    # Safety component match
    if (
        system.is_safety_component
        and "safety_component" in area.system_types
        and system.sector in area.sectors
    ):
        return True

    # Keyword matching on description
    if sector_match and system.description:
        desc_lower = system.description.lower()
        for keyword in area.keywords:
            if keyword in desc_lower:
                return True

    return False


def get_annex_reference(area: AnnexIIIArea) -> str:
    """Format an Annex III reference string for a given area.

    Args:
        area: The Annex III area.

    Returns:
        Formatted reference like 'Annex III, point 4(a)'.
    """
    return f"Annex III, point {area.point}({area.sub_point})"


def get_all_areas() -> list[dict]:
    """Return all Annex III areas for reference.

    Returns:
        List of dictionaries with point, sub_point, title, and description.
    """
    return [
        {
            "point": a.point,
            "sub_point": a.sub_point,
            "reference": get_annex_reference(a),
            "title": a.title,
            "description": a.description,
        }
        for a in ANNEX_III_AREAS
    ]
