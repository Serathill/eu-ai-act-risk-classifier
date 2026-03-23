"""Example: Batch classify multiple AI systems.

Useful for organizations running an AI inventory audit to determine
which of their systems need compliance work before the August 2026 deadline.
"""

from ai_act_classifier import AISystem, classify_batch

# Define your AI system inventory
inventory = [
    AISystem(
        name="Customer Chatbot",
        system_type="chatbot",
        sector="retail",
    ),
    AISystem(
        name="CV Screener",
        system_type="recruitment",
        sector="employment",
        affects_people=True,
    ),
    AISystem(
        name="Fraud Detection",
        system_type="risk_assessment",
        sector="financial",
        affects_people=True,
    ),
    AISystem(
        name="Product Recommender",
        system_type="recommendation",
        sector="retail",
    ),
    AISystem(
        name="Content Generator",
        system_type="content_generation",
        sector="marketing",
    ),
    AISystem(
        name="Employee Monitoring",
        system_type="monitoring",
        sector="employment",
        affects_people=True,
    ),
]

results = classify_batch(inventory)

# Print summary table
print(f"{'System':<25} {'Category':<15} {'Deadline':<30} {'Obligations'}")
print("-" * 90)

for system, result in zip(inventory, results):
    print(
        f"{system.name:<25} "
        f"{result.category.value:<15} "
        f"{result.deadline:<30} "
        f"{len(result.obligations)}"
    )

print()

# Count by category
from collections import Counter

counts = Counter(r.category.value for r in results)
print("Summary:")
for category, count in sorted(counts.items()):
    print(f"  {category}: {count} system(s)")

# Flag systems that need immediate attention
high_priority = [
    (s, r) for s, r in zip(inventory, results)
    if r.category.value in ("PROHIBITED", "HIGH_RISK")
]

if high_priority:
    print(f"\nSystems requiring immediate compliance action: {len(high_priority)}")
    for system, result in high_priority:
        print(f"  - {system.name} ({result.category.value})")
