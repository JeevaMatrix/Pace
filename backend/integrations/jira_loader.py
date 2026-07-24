"""
File: jira_loader.py

Purpose:
Loads mock JIRA data.

Future:
Replace CSV with real JIRA API.
"""

import pandas as pd


def load_jira_tasks(file_path):
    """
    Reads JIRA task CSV.
    """

    jira_df = pd.read_csv(file_path)

    return jira_df