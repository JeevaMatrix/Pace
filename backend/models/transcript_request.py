"""
File: transcript_request.py

Purpose:
Request model for transcript API.
"""

from pydantic import BaseModel


class TranscriptRequest(
    BaseModel
):

    transcript: str