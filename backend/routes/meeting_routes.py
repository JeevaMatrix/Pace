"""
==========================================================
File : meeting_routes.py

Purpose:
Meeting Processing APIs.

Responsibilities
----------------
• Upload meeting audio
• Execute the complete PACE workflow
• Process transcript

Business logic is delegated to
GraphRunner.

Author : Jeevanandh R
Project : PACE
==========================================================
"""

# --------------------------------------------------------
# Imports
# --------------------------------------------------------

import os
import tempfile

from fastapi import (
    APIRouter,
    UploadFile,
    File,
    HTTPException
)

from graph.graph_runner import (
    GraphRunner
)

from models.transcript_request import (
    TranscriptRequest
)

# --------------------------------------------------------
# Router
# --------------------------------------------------------

router = APIRouter()

runner = GraphRunner()

# --------------------------------------------------------
# Process Meeting Audio
# --------------------------------------------------------

@router.post("/process-meeting-audio")
async def process_meeting_audio(
    file: UploadFile = File(...)
):

    try:

        os.makedirs(

            "recordings",

            exist_ok=True

        )

        file_path = os.path.join(

            "recordings",

            file.filename

        )

        with open(

            file_path,

            "wb"

        ) as buffer:

            buffer.write(

                await file.read()

            )

        return runner.run(

            file_path

        )

    except Exception as e:
        import traceback
        traceback.print_exc()
        raise HTTPException(

            status_code=500,

            detail=str(e)

        )

# --------------------------------------------------------
# Process Transcript
# --------------------------------------------------------

@router.post("/process-transcript")
def process_transcript(

    request: TranscriptRequest

):

    """
    Executes the LangGraph workflow
    using a transcript.

    NOTE:
    Transcript execution will be
    supported after the graph is
    updated to accept transcript
    input directly.
    """

    raise HTTPException(

        status_code=501,

        detail="Transcript processing through LangGraph is under development."

    )

# --------------------------------------------------------
# Run PACE
# --------------------------------------------------------

@router.post("/run-pace")
def run_pace(

    request: TranscriptRequest

):

    """
    Legacy endpoint.

    Kept for backward compatibility.
    """

    raise HTTPException(

        status_code=501,

        detail="Use /process-meeting-audio endpoint."

    )