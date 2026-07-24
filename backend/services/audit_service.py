"""
==========================================================
File : audit_service.py

Purpose:
Centralized Audit Logging Service.

Author : Jeevanandh R
Project : PACE
==========================================================
"""

from repositories.audit_repository import AuditRepository


class AuditService:

    def __init__(self):

        self.repository = AuditRepository()

    def log(

        self,

        event,

        user="PACE",

        details=""

    ):

        self.repository.save(

            {

                "event": event,

                "user": user,

                "details": details

            }

        )