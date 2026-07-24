"""
Local, free, no API key — today's demo path. Needs Ollama running
(`ollama serve`) with `ollama pull qwen3:8b` and `ollama pull llava`
done at least once. Whisper runs fully locally too (via speech/local_whisper.py),
separate from Ollama, but grouped here since it's the other half of
"the local/offline option".
"""

import os

import ollama

from llm.base_provider import BaseProvider

TEXT_MODEL = os.getenv("OLLAMA_TEXT_MODEL", "qwen3:8b")
VISION_MODEL = os.getenv("OLLAMA_VISION_MODEL", "llava")


class OllamaProvider(BaseProvider):

    def generate_text(self, prompt: str) -> str:
        response = ollama.chat(
            model=TEXT_MODEL,
            messages=[{"role": "user", "content": prompt}],
        )
        return response["message"]["content"]

    def analyze_image(self, image_bytes: bytes, prompt: str) -> str:
        response = ollama.chat(
            model=VISION_MODEL,
            messages=[{"role": "user", "content": prompt, "images": [image_bytes]}],
        )
        return response["message"]["content"]

    def transcribe(self, audio_path: str) -> str:
        # Lazy import: whisper + torch are multi-GB and shouldn't load
        # at all if someone's running purely on Azure instead.
        from speech.local_whisper import transcribe_local
        return transcribe_local(audio_path)
