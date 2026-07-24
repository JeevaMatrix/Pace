"""
File: test_summary.py

Purpose:
Tests transcript loading
and summary generation.
"""

from ingestion.transcript_loader import load_transcript
from agents.summary_agent import generate_summary

# Load transcript
transcript = load_transcript(
    "data/transcripts/meeting_transcript.txt"
)

print("\nTRANSCRIPT\n")
print(transcript)

print("\nGENERATING SUMMARY...\n")

summary = generate_summary(transcript)

print(summary)