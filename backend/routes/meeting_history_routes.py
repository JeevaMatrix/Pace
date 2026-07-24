from fastapi import APIRouter

from repositories.meeting_repository import (
    MeetingRepository
)

router = APIRouter()

repo = MeetingRepository()


@router.get("/meetings")

def get_meetings():

    return repo.get_all()