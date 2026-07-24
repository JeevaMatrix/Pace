"""
Bot provider interface. Same shape as
`integrations/project_management/base_provider.py` — one interface,
swappable implementations, picked by `bot_provider_factory.py`.

Two providers:

  ManualUploadBotProvider  — works today, no external API. The "bot"
                              is whoever uploads the recording; it feeds
                              the same GraphRunner pipeline.

  TeamsLiveBotProvider     — the real thing your manager wants: joins
                              the Teams meeting, captures audio + video
                              live. Stubbed here because it needs
                              credentials Mindsprint hasn't handed over
                              yet (GRAPH_CLIENT_ID / SECRET / TENANT_ID
                              — already in config/settings.py, unused
                              until this is wired). The join/capture
                              logic goes in the TODO block below the
                              moment those exist — nothing else in the
                              app needs to change, because everything
                              upstream (routes, DB, frontend) already
                              talks to this interface, not to a
                              specific provider.
"""

from abc import ABC, abstractmethod


class BotProvider(ABC):

    @abstractmethod
    def join(self, meeting_url: str, bot_name: str) -> dict:
        """Join a live meeting. Returns a session descriptor."""
        raise NotImplementedError

    @abstractmethod
    def leave(self, session: dict) -> None:
        raise NotImplementedError


class ManualUploadBotProvider(BotProvider):
    """
    Demo-mode provider. There is no live join — a human uploads the
    recording (audio or video) after the meeting ends, and it's treated
    as if the bot had captured it. This is the path that's actually
    wired end-to-end today.
    """

    def join(self, meeting_url: str, bot_name: str) -> dict:
        return {
            "mode": "manual_upload",
            "status": "awaiting_upload",
            "message": (
                "Live join isn't configured yet. Upload the meeting "
                "recording (audio or video) instead — it runs through "
                "the exact same pipeline a live join would."
            ),
        }

    def leave(self, session: dict) -> None:
        return None


class TeamsLiveBotProvider(BotProvider):
    """
    Not implemented — waiting on Mindsprint IT to provide:
      - Azure AD app registration (GRAPH_CLIENT_ID / SECRET / TENANT_ID)
      - Teams Application Access Policy (admin PowerShell grant)
      - Calling/meetings Graph permissions for a bot to join as a
        participant and pull real-time audio + video media streams

    Once those exist, `join()` below is where the Graph "communications"
    API call goes (POST /communications/calls, join a meeting by URL,
    subscribe to the audio + video media streams). `leave()` ends the
    call. The live audio stream feeds Whisper the same way an uploaded
    file does today; the live video stream feeds the screen-vision
    sampler in `vision/screen_vision_service.py` the same way an
    uploaded video does today. No other code changes needed.
    """

    def join(self, meeting_url: str, bot_name: str) -> dict:
        raise NotImplementedError(
            "TeamsLiveBotProvider.join() needs Graph API credentials "
            "from Mindsprint IT before this can do anything. Set "
            "GRAPH_CLIENT_ID / GRAPH_CLIENT_SECRET / GRAPH_TENANT_ID "
            "in .env once provided, then implement the "
            "POST /communications/calls join here."
        )

    def leave(self, session: dict) -> None:
        raise NotImplementedError
