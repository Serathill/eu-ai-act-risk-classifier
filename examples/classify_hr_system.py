"""Example: Classify an AI-powered HR recruitment system.

CV screening and candidate evaluation systems are high-risk under
Annex III, point 4(a) - employment, recruitment, and selection.
Over 70% of AI systems used in HR fall under high-risk classification.
"""

from ai_act_classifier import AISystem, classify

system = AISystem(
    name="TalentScreen AI",
    system_type="recruitment",
    sector="employment",
    affects_people=True,
    description="AI system that screens CVs, ranks candidates, and recommends interview shortlists.",
)

result = classify(system)

print(f"System: {system.name}")
print(f"Category: {result.category}")
print(f"Annex Reference: {result.annex_ref}")
print(f"Deadline: {result.deadline}")
print()
print(f"Relevant Articles: {', '.join(result.articles)}")
print()
print(f"Obligations ({len(result.obligations)}):")
for i, ob in enumerate(result.obligations, 1):
    print(f"  {i}. {ob}")
print()
print("This system requires:")
print(f"  - Conformity assessment: {result.requires_conformity_assessment}")
print(f"  - EU database registration: {result.requires_registration}")
