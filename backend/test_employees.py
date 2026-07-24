"""
File: test_employees.py

Purpose:
Tests employee CSV loading.
"""

from ingestion.employee_loader import load_employees

employees = load_employees(
    "data/employees/employees.csv"
)

print("\nEMPLOYEE DATABASE\n")

print(employees)