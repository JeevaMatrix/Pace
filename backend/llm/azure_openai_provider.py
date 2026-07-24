"""
Production provider. Needs credentials Mindsprint hasn't handed over
yet — confirmed with the manager that Azure OpenAI is the intended
production stack. One GPT-4o-class deployment covers both text and
vision (it's multimodal), plus a separate Whisper deployment for
transcription. Three env vars away from working the moment those
credentials exist; nothing else in the app changes.
"""

import base64
import os

from openai import AzureOpenAI

from llm.base_provider import BaseProvider

AZURE_OPENAI_API_KEY = os.getenv("AZURE_OPENAI_API_KEY")
AZURE_OPENAI_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
AZURE_OPENAI_API_VERSION = os.getenv("AZURE_OPENAI_API_VERSION", "2024-10-21")

# Deployment *names* you gave your Azure resource when setting it up —
# these are whatever your team names them, not fixed model names.
CHAT_DEPLOYMENT = os.getenv("AZURE_OPENAI_CHAT_DEPLOYMENT", "gpt-4o")
WHISPER_DEPLOYMENT = os.getenv("AZURE_OPENAI_WHISPER_DEPLOYMENT", "whisper-1")


class AzureOpenAIProvider(BaseProvider):

    def __init__(self):
        if not AZURE_OPENAI_API_KEY or not AZURE_OPENAI_ENDPOINT:
            raise RuntimeError(
                "AzureOpenAIProvider needs AZURE_OPENAI_API_KEY and "
                "AZURE_OPENAI_ENDPOINT set in .env. Set LLM_PROVIDER=ollama "
                "instead until those credentials exist."
            )
        self.client = AzureOpenAI(
            api_key=AZURE_OPENAI_API_KEY,
            azure_endpoint=AZURE_OPENAI_ENDPOINT,
            api_version=AZURE_OPENAI_API_VERSION,
        )

    def generate_text(self, prompt: str) -> str:
        response = self.client.chat.completions.create(
            model=CHAT_DEPLOYMENT,
            messages=[{"role": "user", "content": prompt}],
        )
        return response.choices[0].message.content

    def analyze_image(self, image_bytes: bytes, prompt: str) -> str:
        b64 = base64.b64encode(image_bytes).decode("utf-8")
        response = self.client.chat.completions.create(
            model=CHAT_DEPLOYMENT,
            messages=[
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": prompt},
                        {
                            "type": "image_url",
                            "image_url": {"url": f"data:image/png;base64,{b64}"},
                        },
                    ],
                }
            ],
        )
        return response.choices[0].message.content

    def transcribe(self, audio_path: str) -> str:
        with open(audio_path, "rb") as f:
            result = self.client.audio.transcriptions.create(
                model=WHISPER_DEPLOYMENT,
                file=f,
            )
        return result.text
