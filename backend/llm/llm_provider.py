"""
File: llm_provider.py

Purpose:
Backward-compatible entry point — every agent file (task_extraction,
summary, acceptance_criteria, ticket_generation, transcript_cleaner)
already imports get_llm_response from here, so this stays a thin
wrapper instead of touching all five of those files. The real
provider selection lives in provider_factory.py; this just delegates.

Switching providers: set LLM_PROVIDER=azure_openai in .env (see
provider_factory.py). Nothing in this file, or in any agent file,
needs to change.
"""

from llm.provider_factory import get_llm_provider


def get_llm_response(prompt: str) -> str:
    return get_llm_provider().generate_text(prompt)
