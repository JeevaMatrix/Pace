"""
Google Gemini provider. Worth trying specifically because it's a
different vendor/domain than Ollama entirely — if Netskope is blocking
by "unsanctioned AI tool" category rather than blocking Google
specifically, this may get through where Ollama didn't.

Free tier (Google AI Studio, no credit card): Gemini Flash / Flash-Lite
models, generous enough for demo-scale use (order of hundreds of
requests/day). Gemini's Pro models were moved behind billing in 2026 —
this uses Flash by default, which stays free.

One real thing to flag to your manager before using this on actual
meeting recordings: Google's free-tier terms allow using your prompts
and responses to improve their models — there's no data-privacy
guarantee like the paid tier has. Fine for a demo with placeholder
audio; worth a second thought before running real internal meeting
content through it.

Bonus: Gemini accepts audio directly as multimodal input, so unlike
Ollama (separate Whisper) or Azure (separate Whisper deployment), one
API key covers all three needs here — text, vision, AND transcription.

Get a free key: https://aistudio.google.com/apikey
"""

import os

from google import genai
from google.genai import types

from llm.base_provider import BaseProvider

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_TEXT_MODEL = os.getenv("GEMINI_TEXT_MODEL", "gemini-2.5-flash")
GEMINI_VISION_MODEL = os.getenv("GEMINI_VISION_MODEL", "gemini-2.5-flash")
GEMINI_AUDIO_MODEL = os.getenv("GEMINI_AUDIO_MODEL", "gemini-2.5-flash")

_AUDIO_MIME_BY_EXT = {
    ".wav": "audio/wav",
    ".mp3": "audio/mp3",
    ".m4a": "audio/mp4",
    ".mp4": "audio/mp4",
    ".mov": "video/quicktime",
    ".mkv": "video/x-matroska",
    ".webm": "video/webm",
}


class GeminiProvider(BaseProvider):

    def __init__(self):
        if not GEMINI_API_KEY:
            raise RuntimeError(
                "GeminiProvider needs GEMINI_API_KEY set in .env. Get a "
                "free key (no credit card) at https://aistudio.google.com/apikey"
            )
        self.client = genai.Client(api_key=GEMINI_API_KEY)

    def _extract_text(self, response, context: str) -> str:
        """response.text can legitimately be None — the SDK doesn't raise
        when a response is safety-blocked, hits a token limit before any
        text, or otherwise comes back empty. That None used to propagate
        silently into every calling agent (e.g. transcript_cleaner) and
        crash several frames away with a confusing 'NoneType is not a
        container' error. This gives an actual reason instead."""
        if response.text:
            return response.text

        reason = None
        if getattr(response, "prompt_feedback", None) and getattr(
            response.prompt_feedback, "block_reason", None
        ):
            reason = f"prompt blocked ({response.prompt_feedback.block_reason})"
        elif getattr(response, "candidates", None):
            finish = getattr(response.candidates[0], "finish_reason", None)
            if finish and str(finish) != "STOP":
                reason = f"generation stopped early ({finish})"

        raise RuntimeError(
            f"Gemini returned no text for {context}"
            + (f" — {reason}" if reason else " (empty response, reason unknown)")
            + ". This is usually the safety filter, a token limit, or a "
            "transient API issue — try again, or shorten the input if it "
            "recurs."
        )

    def generate_text(self, prompt: str) -> str:
        response = self.client.models.generate_content(
            model=GEMINI_TEXT_MODEL,
            contents=prompt,
        )
        return self._extract_text(response, "a text generation request")

    def analyze_image(self, image_bytes: bytes, prompt: str) -> str:
        response = self.client.models.generate_content(
            model=GEMINI_VISION_MODEL,
            contents=[
                types.Part.from_bytes(data=image_bytes, mime_type="image/png"),
                prompt,
            ],
        )
        return self._extract_text(response, "an image analysis request")

    def transcribe(self, audio_path: str) -> str:
        import os as _os
        ext = _os.path.splitext(audio_path)[1].lower()
        mime_type = _AUDIO_MIME_BY_EXT.get(ext, "audio/wav")

        with open(audio_path, "rb") as f:
            audio_bytes = f.read()

        print("=" * 50)
        print("TEXT MODEL :", GEMINI_TEXT_MODEL)
        print("VISION MODEL :", GEMINI_VISION_MODEL)
        print("AUDIO MODEL :", GEMINI_AUDIO_MODEL)
        print("=" * 50)

        
        print("generate_content() model =", GEMINI_AUDIO_MODEL)
        response = self.client.models.generate_content(
            model=GEMINI_AUDIO_MODEL,
            contents=[
                types.Part.from_bytes(data=audio_bytes, mime_type=mime_type),
                "Transcribe this meeting recording word-for-word. "
                "Return only the transcript text, no commentary.",
            ],
        )
        return self._extract_text(response, "audio transcription")