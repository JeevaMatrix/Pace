"""
Local Whisper transcription. Split out from transcription_agent.py so
it's only imported (and only pulls in whisper + torch, both multi-GB)
when OllamaProvider.transcribe() actually needs it — running on Azure
instead loads none of this.

FFmpeg note (this was the source of the Windows "[WinError 2] The
system cannot find the file specified" error): Whisper shells out to
an `ffmpeg` executable to decode audio, for every format including
.wav. Checks for a bundled portable copy at <repo root>/ffmpeg/bin/
first, then falls back to system PATH, and fails with a clear message
instead of a bare WinError if neither exists.

To fix on Windows: install ffmpeg (`winget install ffmpeg` or download
a build from https://www.gyan.dev/ffmpeg/builds/) and make sure
ffmpeg.exe is on PATH, then open a new terminal. On Mac:
`brew install ffmpeg`. On Linux: `apt install ffmpeg`.
"""

import os
import shutil

PROJECT_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..")
)
BUNDLED_FFMPEG_BIN = os.path.join(PROJECT_ROOT, "ffmpeg", "bin")
BUNDLED_FFMPEG_EXE = os.path.join(
    BUNDLED_FFMPEG_BIN, "ffmpeg.exe" if os.name == "nt" else "ffmpeg"
)

_model = None


def _ensure_ffmpeg_on_path():
    if os.path.exists(BUNDLED_FFMPEG_EXE):
        os.environ["PATH"] = BUNDLED_FFMPEG_BIN + os.pathsep + os.environ.get("PATH", "")
        return

    if shutil.which("ffmpeg"):
        return

    raise RuntimeError(
        "ffmpeg was not found. Whisper needs it to read audio/video, "
        "even .wav files. Install it and make sure it's on PATH:\n"
        "  Windows: winget install ffmpeg  (then open a NEW terminal)\n"
        "  Mac:     brew install ffmpeg\n"
        "  Linux:   apt install ffmpeg\n"
        f"(Looked for a bundled copy at {BUNDLED_FFMPEG_EXE} first — "
        "not found there either.)"
    )


def _get_model():
    global _model
    if _model is None:
        _ensure_ffmpeg_on_path()
        import whisper
        _model = whisper.load_model(os.getenv("WHISPER_MODEL", "base"))
    return _model


def transcribe_local(audio_path: str) -> str:
    """Supported: wav, mp3, m4a, mp4, mov, mkv, webm"""
    result = _get_model().transcribe(audio_path, fp16=False)
    return result["text"]
