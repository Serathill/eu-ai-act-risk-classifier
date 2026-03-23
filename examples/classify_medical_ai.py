"""Example: Classify a medical diagnostic AI system.

Medical AI that makes or assists diagnostic decisions about patients
is high-risk. If it processes biometric data (e.g., retinal scans),
additional obligations apply.
"""

from ai_act_classifier import AISystem, classify

system = AISystem(
    name="RadiologyAssist",
    system_type="automated_decisions",
    sector="healthcare",
    affects_people=True,
    uses_biometric=False,
    is_safety_component=True,
    description="AI system that analyzes chest X-rays and flags potential abnormalities for radiologist review.",
)

result = classify(system)

print(f"System: {system.name}")
print(f"Category: {result.category}")
print(f"Annex Reference: {result.annex_ref}")
print(f"Deadline: {result.deadline}")
print()
print("Reasoning:")
print(f"  {result.reasoning}")
print()
print(f"Total obligations: {len(result.obligations)}")
for i, ob in enumerate(result.obligations, 1):
    print(f"  {i}. {ob}")
