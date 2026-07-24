"""
File: acceptance_criteria_agent.py

Purpose:
Generate acceptance criteria
for project tasks.
"""

from llm.llm_provider import (
    get_llm_response
)


def generate_acceptance_criteria(
        task
):

    prompt = f"""
You are a Senior Project Manager.

Generate acceptance criteria
for the following task.

Task:
{task}

Rules:

1. Return only bullet points.
2. Keep criteria measurable.
3. Maximum 5 criteria.
4. Do not explain.

Acceptance Criteria:
"""

    response = get_llm_response(
        prompt
    )

    return response