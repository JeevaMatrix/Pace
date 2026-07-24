"""
File: transcript_cleaner.py

Purpose:
Uses LLM to correct
speech-to-text mistakes.
"""

from llm.llm_provider import (
    get_llm_response
)


def clean_transcript(
        transcript,
        employees_df
):

    employee_list = ", ".join(
        employees_df["Employee"]
        .tolist()
    )

    # BUG FIX: this prompt used to also hardcode a fixed "Project
    # Vocabulary" list (Backend APIs, React Dashboard, FastAPI, LangGraph,
    # GenAI, JIRA, Acceptance Criteria) and instructed the model to
    # "correct ... technical terms, project terminology" against it
    # unconditionally. That's fine for a demo recording that actually
    # uses those exact terms, but for any other meeting it forced real
    # words the speakers actually said (GitLab, Terraform, SLA, Kubernetes
    # via a different tool, etc.) to be overwritten with whichever of
    # those fixed terms sounded conceptually closest — the model wasn't
    # matching mis-transcribed sounds, it was pattern-matching topics and
    # substituting in unrelated real content. Removed entirely: there's
    # no safe way to hardcode "the vocabulary of every meeting this
    # system will ever process."
    #
    # The employee-name correction below is scoped the same cautious way
    # for the same reason: this directory only reflects whoever's
    # actually configured for the current project (or the demo CSV, if
    # that hasn't been swapped for a real directory yet — see
    # providers/employee/csv_employee_provider.py). A name spoken in the
    # meeting that isn't a clear phonetic near-match to anyone here is
    # very likely a real person who just isn't in this directory, not a
    # mis-transcription — forcing a match in that case silently replaces
    # a real name with the wrong one.
    prompt = f"""
You are a transcript correction engine. Your only job is to fix
speech-to-text artifacts — filler words, false starts, and words that
were clearly mis-heard by the transcription engine. You must NOT change
the meaning, content, or people/terms actually discussed.

Known team directory for this project (use ONLY to fix a name that is
almost certainly a mis-transcription of one of these — e.g. "Naveen"
transcribed as "Navin" or "Nah-veen"):
{employee_list}

STRICT RULES:

- Only correct a name to one of the directory names above if it is a
  clear, high-confidence phonetic near-match (a mis-heard version of
  that exact name). If a spoken name doesn't closely match anyone in
  the directory, leave it exactly as transcribed — it is very likely a
  real person (e.g. an external guest, a client, a community member)
  who simply isn't in this directory. Do NOT substitute the closest
  directory name as a guess.
- Do NOT correct or replace technical terms, tool names, product names,
  or company/vendor names based on what you assume the meeting "should"
  be about. Keep every technical term, acronym, and proper noun exactly
  as transcribed unless it is an obvious, unambiguous transcription
  error of a common word (e.g. "there" vs "their" from dictation-style
  errors), never a topic-based substitution.
- Only remove clear disfluencies: "um", "uh", false starts, and
  stutters. Do not shorten, summarize, or paraphrase any sentence.
- Return ONLY the corrected transcript, with no explanation, headings,
  bullet points, or repetition of the directory above.
- Output must start with the first sentence of the transcript.

Transcript:

{transcript}
"""

    try:
        cleaned = (
            get_llm_response(
                prompt
            )
        )
    except Exception as e:
        cleaned = None
        print(f"Transcript cleaning failed, using raw transcript instead: {e}")

    if not cleaned:
        # Cleaning is a nice-to-have pass over the transcript, not
        # critical path — whether the LLM call raised or just came back
        # empty/None (Gemini does this silently on a blocked or
        # truncated response), the whole meeting shouldn't be lost.
        # Falling back to the raw transcript means the rest of the
        # pipeline (summary, tasks, tickets) still runs on real content,
        # just with filler words left in.
        return transcript

    if "Transcript:" in cleaned:
        cleaned = cleaned.split(
            "Transcript:"
        )[-1].strip()

    return cleaned