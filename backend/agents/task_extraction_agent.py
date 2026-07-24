"""
File: task_extraction_agent.py

Purpose:
Extracts actionable project tasks from
meeting transcripts.

Output:
Structured task list that can later
be assigned to employees and pushed
to JIRA.
"""

# Import centralized LLM access
from llm.llm_provider import get_llm_response


def extract_tasks(transcript, context_text=""):
    """
    Converts transcript into
    structured project tasks.

    context_text: optional manually-logged project background (owners,
    prior decisions, known work) so references like "the caching thing
    Priya mentioned last week" resolve even if this transcript alone
    doesn't spell it out. Empty string is a no-op — behavior is
    unchanged when no context has been logged yet.
    """

    context_block = (
        f"\n{context_text}\n"
        if context_text else ""
    )

    prompt = f"""
You are an AI Project Coordinator.

Analyze the transcript and identify project tasks.
{context_block}
Rules:

1. Return ONLY task information.
2. Do not explain reasoning.
3. One task per line.
4. If owner is known, mention it.
5. If owner is unknown, write Unassigned.
6. Use the project background above only to resolve references made in
   the transcript — never invent a task that wasn't discussed in the
   transcript itself.

Format:

Task: <task name> | Owner: <owner>

Transcript:

{transcript}
"""

    tasks = get_llm_response(prompt)

    return tasks