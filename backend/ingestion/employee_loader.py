"""
File: employee_loader.py

Purpose:
Loads employee information from CSV
into PACE.

This data will later be used for:
1. Skill matching
2. Team recommendation
3. Work allocation
"""

# Pandas is used for reading CSV files
import pandas as pd


def load_employees(file_path):
    """
    Reads employee CSV file
    and returns a DataFrame.
    """

    # Read CSV into DataFrame
    employees_df = pd.read_csv(file_path)

    # Return loaded data
    return employees_df