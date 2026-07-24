"""
File: test_skill_matcher.py

Purpose:
Tests employee-task matching.
"""

from ingestion.employee_loader import load_employees
from recommendation.skill_matcher import find_matching_employees

employees = load_employees(
    "data/employees/employees.csv"
)

task = "Develop Backend APIs"

matches = find_matching_employees(
    task,
    employees
)

print("\nMATCHES\n")

print(matches)