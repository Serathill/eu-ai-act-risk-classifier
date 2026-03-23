"""Example: Classify a customer support chatbot.

A standard chatbot used for customer support in retail falls under
Art. 50 limited-risk transparency obligations - the user must be
informed they are interacting with AI.
"""

from ai_act_classifier import AISystem, classify

system = AISystem(
    name="RetailBot Pro",
    system_type="chatbot",
    sector="retail",
    affects_people=False,
    description="Customer support chatbot for e-commerce returns and order tracking.",
)

result = classify(system)

print(f"System: {system.name}")
print(f"Category: {result.category}")
print(f"Deadline: {result.deadline}")
print()
print("Obligations:")
for ob in result.obligations:
    print(f"  - {ob}")
print()
print(f"Key takeaway: Users must know they're talking to AI, not a human.")
