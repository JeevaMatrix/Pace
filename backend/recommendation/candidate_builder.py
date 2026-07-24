"""
==========================================================
File : candidate_builder.py

Purpose:
Builds the initial list of employees
eligible for a given task.

This module only determines WHO
can potentially perform the task.

It does NOT score or rank them.

Author : Jeevanandh R
Project : PACE
==========================================================
"""

from recommendation.skill_matcher import (
    find_matching_employees
)


class CandidateBuilder:

    """
    Creates candidate employees
    for recommendation.
    """

    def build_candidates(

        self,

        task,

        employees_df

    ):

        # ----------------------------------------
        # Get Skill Matches
        # ----------------------------------------

        skill_matches = find_matching_employees(

            task,

            employees_df

        )

        candidates = []

        # ----------------------------------------
        # Exact Matches
        # ----------------------------------------

        if len(skill_matches) > 0:

            for _, employee in employees_df.iterrows():

                employee_name = employee["Employee"]

                if employee_name not in skill_matches:

                    continue

                candidates.append(

                    {

                        "Employee":

                            employee_name,

                        "SkillScore":

                            skill_matches[employee_name],

                        "Performance":

                            employee["Performance"],

                        "Experience":

                            employee["Experience_Years"],

                        "Skills":

                            employee["Skills"]

                    }

                )

        # ----------------------------------------
        # Fallback
        # ----------------------------------------

        else:

            for _, employee in employees_df.iterrows():

                candidates.append(

                    {

                        "Employee":

                            employee["Employee"],

                        "SkillScore":

                            0.25,

                        "Performance":

                            employee["Performance"],

                        "Experience":

                            employee["Experience_Years"],

                        "Skills":

                            employee["Skills"]

                    }

                )

        return candidates