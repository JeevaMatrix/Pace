"""
Screen understanding.

Pipeline: video file -> sample one frame every N seconds (ffmpeg,
must be installed and on PATH) -> each frame through whichever vision
model llm/provider_factory.py has selected -> merged into the
`screen_insights` list the frontend's ScreenInsightsCard expects.

Same provider switch as the rest of the app: local llava via Ollama
today, Azure OpenAI's GPT-4o once LLM_PROVIDER=azure_openai. This file
never talks to Ollama or Azure directly.

Swap-in path for the live bot later: once TeamsLiveBotProvider
delivers a real video stream, replace `extract_frames()`'s ffmpeg
call with a live frame grabber — `analyze_frame()` and everything
downstream stays identical.
"""

import os
import subprocess
import tempfile
from pathlib import Path

from llm.provider_factory import get_llm_provider

FRAME_INTERVAL_SECONDS = int(os.getenv("SCREEN_FRAME_INTERVAL", "8"))

VIDEO_EXTENSIONS = {".mp4", ".mov", ".mkv", ".webm", ".avi"}


def is_video(file_path: str) -> bool:
    return Path(file_path).suffix.lower() in VIDEO_EXTENSIONS


def _resolve_ffmpeg() -> str:
    bundled = os.path.join(
        os.path.dirname(os.path.dirname(os.path.dirname(__file__))),
        "ffmpeg", "bin", "ffmpeg.exe" if os.name == "nt" else "ffmpeg",
    )
    return bundled if os.path.exists(bundled) else "ffmpeg"


def _ffmpeg_available() -> bool:
    try:
        subprocess.run(
            [_resolve_ffmpeg(), "-version"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            check=True,
        )
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False


def extract_frames(video_path: str, interval_seconds: int = FRAME_INTERVAL_SECONDS):
    """Returns a list of (timestamp_seconds, frame_path) tuples."""
    if not _ffmpeg_available():
        return []

    out_dir = tempfile.mkdtemp(prefix="pace_frames_")
    pattern = os.path.join(out_dir, "frame_%05d.png")

    subprocess.run(
        [
            _resolve_ffmpeg(), "-y", "-i", video_path,
            "-vf", f"fps=1/{interval_seconds}",
            pattern,
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        check=False,
    )

    frames = sorted(Path(out_dir).glob("frame_*.png"))
    return [(i * interval_seconds, str(f)) for i, f in enumerate(frames)]


def analyze_frame(frame_path: str) -> dict:
    """One frame -> one vision-model read. Returns label/description/tags."""
    prompt = (
        "You are looking at a single frame from a screen-shared work "
        "meeting. In 1-2 sentences, describe what's on screen "
        "(e.g. code, a ticket board, a slide, a spreadsheet, a design "
        "mockup). Then give a short 3-6 word label for it. "
        "Respond as: LABEL: <label>\\nDESCRIPTION: <description>"
    )

    with open(frame_path, "rb") as f:
        image_bytes = f.read()

    text = get_llm_provider().analyze_image(image_bytes, prompt)

    label, description = "Screen content", text.strip()
    for line in text.splitlines():
        if line.upper().startswith("LABEL:"):
            label = line.split(":", 1)[1].strip()
        elif line.upper().startswith("DESCRIPTION:"):
            description = line.split(":", 1)[1].strip()

    return {"label": label, "description": description, "tags": []}


def build_screen_insights(video_path: str, linked_tasks: list[str] = None) -> list[dict]:
    """
    Full pipeline for one recording. Fails soft — if ffmpeg or the
    vision model aren't available, returns [] rather than breaking the
    rest of the meeting pipeline (audio processing still runs fine
    without this).
    """
    insights = []
    try:
        frames = extract_frames(video_path)
        for timestamp, frame_path in frames:
            try:
                result = analyze_frame(frame_path)
                insights.append(
                    {
                        "timestamp_seconds": timestamp,
                        "label": result["label"],
                        "description": result["description"],
                        "tags": result["tags"],
                        "linked_task": None,
                    }
                )
            except Exception:
                # One bad frame shouldn't kill the whole batch.
                continue
    except Exception:
        return []

    return insights
