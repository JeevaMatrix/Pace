"""
File: test_tasks.py

Purpose:
Tests task extraction from meeting transcript.
"""

from ingestion.transcript_loader import load_transcript
from agents.task_extraction_agent import extract_tasks

# Load transcript
transcript = load_transcript(
    "data/transcripts/meeting_transcript.txt"
)

print("\nEXTRACTING TASKS...\n")

tasks = extract_tasks(transcript)

print(tasks)