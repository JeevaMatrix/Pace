"""
==========================================================
File : ticket_generation_agent.py

Purpose:
Generates professional Agile tickets from
tasks extracted during the meeting.

This agent is provider independent.

Output:
TicketSchema objects.

Author : Jeevanandh R
Project : PACE
==========================================================
"""

# --------------------------------------------------------
# Imports
# --------------------------------------------------------

import json

from models.ticket_schema import TicketSchema

from llm.llm_provider import get_llm_response


# --------------------------------------------------------
# Prompt
# --------------------------------------------------------

PROMPT = """
You are an Agile Product Owner.

Given a software development task,
generate a professional Agile ticket.

Return ONLY valid JSON.

Format:

{
    "summary":"",
    "description":"",
    "business_value":"",
    "story_points":0,
    "priority":"",
    "labels":[],
    "acceptance_criteria":[]
}

Rules:

1. Summary should be concise.

2. Description should explain the task clearly.

3. Business Value should explain WHY the task matters.

4. Story Points must be one of:
1
2
3
5
8
13

5. Priority must EXACTLY be one of:
Low
Medium
High
Critical

6. Generate exactly THREE labels.

7. Generate exactly FIVE acceptance criteria.

Return ONLY JSON.
"""


# --------------------------------------------------------
# Generate Single Ticket
# --------------------------------------------------------

def generate_ticket(task: str):

    """
    Generates one structured ticket.
    """

    response = get_llm_response(

        PROMPT + f"\n\nTask:\n{task}"

    )

    # --------------------------------------------
    # Clean Gemini Markdown if present
    # --------------------------------------------

    response = response.strip()

    if response.startswith("```json"):
        response = response.replace("```json", "", 1)

    if response.startswith("```"):
        response = response.replace("```", "", 1)

    if response.endswith("```"):
        response = response[:-3]

    response = response.strip()

    # --------------------------------------------
    # Parse JSON
    # --------------------------------------------

    try:

        data = json.loads(response)

    except Exception:

        print("\n========= RAW LLM RESPONSE =========")
        print(response)
        print("====================================\n")

        raise

    # --------------------------------------------
    # Build Ticket Schema
    # --------------------------------------------

    return TicketSchema(

    summary=data.get(

        "summary",

        task

    ),

    description=data.get(

        "description",

        ""

    ),

    business_value=data.get(

        "business_value",

        ""

    ),

    story_points=data.get(

        "story_points",

        3

    ),

    priority=data.get(

        "priority",

        "Medium"

    ),

    assignee="",

    labels=data.get(

        "labels",

        []

    ),

    acceptance_criteria=data.get(

        "acceptance_criteria",

        []

    )

)

# --------------------------------------------------------
# Generate Multiple Tickets
# --------------------------------------------------------

def generate_multiple_tickets(tasks):

    """
    Generates tickets for every task.
    """

    tickets = []

    for task in tasks:

        tickets.append(

            generate_ticket(task)

        )

    return tickets