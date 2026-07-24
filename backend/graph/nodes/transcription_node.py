"""
Speech → Text Node

Routed through the same provider switch as everything else — local
Whisper today (llm/ollama_provider.py), Azure's Whisper endpoint once
LLM_PROVIDER=azure_openai and credentials are set.
"""

from llm.provider_factory import get_llm_provider


def transcription_node(state):

    state["transcript"] = get_llm_provider().transcribe(

        state["audio_path"]

    )

    return state
