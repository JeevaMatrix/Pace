from fastapi import APIRouter

from repositories.audit_repository import AuditRepository


router = APIRouter()

repository = AuditRepository()


@router.get("/audit")

def get_audit():

    return repository.get_all()