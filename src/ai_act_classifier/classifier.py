"""
Core classification engine for the EU AI Act Risk Classifier.

Evaluates an AI system through a priority-ordered pipeline:
  1. Check Article 5 prohibited practices (highest priority)
  2. Check GPAI model provider obligations (Art. 51-56)
  3. Check Annex III high-risk areas (Art. 6)
  4. Check Article 50 limited-risk transparency obligations
  5. Default to minimal risk

The EU AI Act (Regulation 2024/1689) entered into force August 1, 2024.
Key compliance deadlines:
  - February 2, 2025: Prohibited practices ban (Art. 5)
  - August 2, 2025: GPAI obligations (Art. 51-56) + transparency (Art. 50)
  - August 2, 2026: Full high-risk system obligations (Art. 6-49)
  - August 2, 2027: High-risk systems in Annex I (product safety legislation)
"""

from __future__ import annotations

from .annex_iii import find_matching_areas, get_annex_reference
from .article_5 import check_prohibited
from .article_50 import check_limited_risk
from .gpai import check_gpai
from .models import AISystem, ClassificationResult, RiskCategory

# Common obligations for ALL high-risk AI systems (Art. 8-15, Art. 26)
HIGH_RISK_OBLIGATIONS: list[str] = [
    "Establish and maintain a risk management system (Art. 9)",
    "Data governance: training, validation, and testing datasets must meet quality (Art. 10)",
    "Draw up technical documentation before placing on market (Art. 11, Annex IV)",
    "Design system for automatic recording of events (logging) (Art. 12)",
    "Transparency: provide clear instructions for use to deployers (Art. 13)",
    "Design for effective human oversight during use (Art. 14)",
    "Achieve appropriate levels of accuracy, robustness, and cybersecurity (Art. 15)",
    "Quality management system (Art. 17)",
    "Retain documentation for 10 years (or product lifetime + 10 years for Annex I) (Art. 18)",
    "Conformity assessment before placing on market (Art. 43)",
    "EU declaration of conformity (Art. 47)",
    "CE marking (Art. 48)",
    "Registration in the EU database (Art. 49)",
    "Post-market monitoring system (Art. 72)",
    "Report serious incidents to market surveillance authorities (Art. 73)",
]

# Additional obligations for deployers of high-risk AI systems (Art. 26)
HIGH_RISK_DEPLOYER_OBLIGATIONS: list[str] = [
    "Use the system in accordance with instructions for use (Art. 26(1))",
    "Assign human oversight to competent, trained, authorised persons (Art. 26(2))",
    "Ensure input data is relevant and representative (Art. 26(4))",
    "Monitor operation and report malfunctions/incidents (Art. 26(5))",
    "Fundamental rights impact assessment before deployment (public bodies) (Art. 27)",
    "Inform workers' representatives and workers before workplace deployment (Art. 26(7))",
]


def classify(system: AISystem) -> ClassificationResult:
    """Classify an AI system under the EU AI Act risk framework.

    Applies classification checks in priority order:
    1. Prohibited practices (Art. 5) - system must not exist
    2. GPAI provider obligations (Art. 51-56) - separate obligation track
    3. High-risk (Art. 6 + Annex III) - full compliance regime
    4. Limited risk (Art. 50) - transparency obligations
    5. Minimal risk - no specific obligations beyond voluntary codes

    Args:
        system: An AISystem instance describing the system to classify.

    Returns:
        ClassificationResult with the risk category, applicable articles,
        obligations, and reasoning.

    Example:
        >>> from ai_act_classifier import classify, AISystem
        >>> system = AISystem(system_type="chatbot", sector="retail")
        >>> result = classify(system)
        >>> result.category
        <RiskCategory.LIMITED_RISK: 'LIMITED_RISK'>
    """
    # 1. Check prohibited practices first (Art. 5)
    prohibited = check_prohibited(system)
    if prohibited is not None:
        return prohibited

    # 2. Check GPAI model provider (Art. 51-56)
    gpai = check_gpai(system)
    if gpai is not None:
        return gpai

    # 3. Check high-risk via Annex III (Art. 6)
    high_risk = _check_high_risk(system)
    if high_risk is not None:
        return high_risk

    # 4. Check limited risk / transparency obligations (Art. 50)
    limited = check_limited_risk(system)
    if limited is not None:
        return limited

    # 5. Default: minimal risk
    return _minimal_risk(system)


def classify_batch(systems: list[AISystem]) -> list[ClassificationResult]:
    """Classify multiple AI systems at once.

    Args:
        systems: List of AISystem instances.

    Returns:
        List of ClassificationResult objects, one per input system.

    Example:
        >>> systems = [
        ...     AISystem(system_type="chatbot", sector="retail"),
        ...     AISystem(system_type="recruitment", sector="employment", affects_people=True),
        ... ]
        >>> results = classify_batch(systems)
        >>> [r.category.value for r in results]
        ['LIMITED_RISK', 'HIGH_RISK']
    """
    return [classify(system) for system in systems]


def _check_high_risk(system: AISystem) -> ClassificationResult | None:
    """Check if a system is high-risk under Art. 6 + Annex III.

    A system is high-risk if it:
    - Falls under one of the Annex III areas, AND
    - Is not excluded by Art. 6(3) exceptions (narrow procedural tasks,
      preparatory tasks, pattern detection without replacement of human assessment,
      etc.)

    For safety components of products listed in Annex I (Art. 6(1)),
    the system is high-risk by virtue of the product safety legislation.
    """
    matching_areas = find_matching_areas(system)

    if not matching_areas:
        # Check if it's a safety component (Art. 6(1) path)
        if system.is_safety_component:
            return ClassificationResult(
                category=RiskCategory.HIGH_RISK,
                articles=["Art. 6(1)", "Art. 8-15", "Art. 43"],
                obligations=HIGH_RISK_OBLIGATIONS,
                annex_ref="Annex I (product safety legislation)",
                reasoning=(
                    "AI system is a safety component of a product covered by "
                    "Union harmonisation legislation listed in Annex I. High-risk "
                    "classification applies under Art. 6(1)."
                ),
                deadline="August 2, 2027 (Annex I products)",
                confidence="medium",
                system=system,
            )
        return None

    # Use the first (most relevant) matching area
    primary_area = matching_areas[0]
    annex_ref = get_annex_reference(primary_area)

    # Collect articles from all matching areas
    articles = ["Art. 6(2)"]
    for area in matching_areas:
        articles.extend(area.articles)
    articles = sorted(set(articles))

    # Collect area-specific obligations on top of common ones
    obligations = list(HIGH_RISK_OBLIGATIONS)
    for area in matching_areas:
        obligations.extend(area.obligations)
    # Deduplicate while preserving order
    seen: set[str] = set()
    unique_obligations: list[str] = []
    for ob in obligations:
        if ob not in seen:
            seen.add(ob)
            unique_obligations.append(ob)

    # Add deployer obligations if system affects people
    if system.affects_people:
        for ob in HIGH_RISK_DEPLOYER_OBLIGATIONS:
            if ob not in seen:
                seen.add(ob)
                unique_obligations.append(ob)

    # Build reasoning
    area_names = [f"{get_annex_reference(a)} - {a.title}" for a in matching_areas]
    reasoning = (
        f"High-risk AI system under Art. 6(2) + {annex_ref}. "
        f"Matched Annex III areas: {'; '.join(area_names)}. "
        f"{primary_area.description}"
    )

    return ClassificationResult(
        category=RiskCategory.HIGH_RISK,
        articles=articles,
        obligations=unique_obligations,
        annex_ref=annex_ref,
        reasoning=reasoning,
        deadline="August 2, 2026 (high-risk obligations)",
        confidence="high",
        system=system,
    )


def _minimal_risk(system: AISystem) -> ClassificationResult:
    """Return a minimal-risk classification.

    Minimal-risk AI systems have no specific obligations under the EU AI Act,
    though providers are encouraged to voluntarily adhere to codes of conduct (Art. 95).
    """
    return ClassificationResult(
        category=RiskCategory.MINIMAL_RISK,
        articles=["Art. 95"],
        obligations=[
            "No mandatory obligations under the EU AI Act",
            "Voluntary adherence to codes of conduct encouraged (Art. 95)",
            "General product safety and liability rules still apply",
            "GDPR obligations remain applicable where personal data is processed",
        ],
        reasoning=(
            "AI system does not fall under prohibited practices (Art. 5), high-risk "
            "categories (Art. 6 + Annex III), GPAI provisions (Art. 51-56), or "
            "limited-risk transparency obligations (Art. 50). Classified as minimal "
            "risk with no specific AI Act obligations."
        ),
        deadline="N/A (no specific AI Act deadline)",
        confidence="high" if system.system_type != "custom" else "medium",
        system=system,
    )
