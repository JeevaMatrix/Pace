"""
The one interface every LLM/vision/transcription provider implements.
Everything upstream (all the agent files, all the graph nodes) calls
into these three functions and never touches Ollama or Azure directly
— that's what makes the provider swap in provider_factory.py a
one-line config change instead of a rewrite.
"""

from abc import ABC, abstractmethod


class BaseProvider(ABC):

    @abstractmethod
    def generate_text(self, prompt: str) -> str:
        """Plain text-in, text-out. Used for cleaning, summarizing,
        extracting tasks, recommendations, ticket generation — every
        text LLM call in the pipeline goes through this one method."""
        raise NotImplementedError

    @abstractmethod
    def analyze_image(self, image_bytes: bytes, prompt: str) -> str:
        """One frame in, description out. Used by the screen
        understanding pipeline."""
        raise NotImplementedError

    @abstractmethod
    def transcribe(self, audio_path: str) -> str:
        """Audio/video file path in, transcript text out."""
        raise NotImplementedError
