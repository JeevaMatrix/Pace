"""
==========================================================
File : meeting.py

Purpose:
Meeting Domain Model.

Author : Jeevanandh R
Project : PACE
==========================================================
"""

from dataclasses import dataclass


@dataclass

class Meeting:

    meeting_name: str

    meeting_date: str

    transcript: str

    summary: str