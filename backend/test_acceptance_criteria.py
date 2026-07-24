from agents.acceptance_criteria_agent import (
    generate_acceptance_criteria
)

task = "Develop Backend APIs"

criteria = generate_acceptance_criteria(
    task
)

print("\nACCEPTANCE CRITERIA\n")

print(criteria)