"""
File: summary_agent.py

Purpose:
Generates a professional meeting summary
from a meeting transcript.
"""

from llm.llm_provider import get_llm_response


def generate_summary(transcript):
    """
    Generates concise meeting summary.
    """

    prompt = f"""
You are an AI Project Coordinator.

Generate a professional meeting summary.

Rules:
1. Do not explain your reasoning.
2. Do not show thinking.
3. Keep summary concise.
4. Use bullet points.
5. Mention project requirements.
6. Mention timeline if available.

Transcript:

{transcript}
"""

    summary = get_llm_response(prompt)

    return summary