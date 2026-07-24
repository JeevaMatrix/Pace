#To test before API integration
from ingestion.transcript_loader import load_transcript
transcript = load_transcript(
    "data/transcripts/meeting_transcript.txt"
)
print(transcript)
