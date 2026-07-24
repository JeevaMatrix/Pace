"""
==========================================================
Project Service
==========================================================
"""

from repositories.project_repository import ProjectRepository


class ProjectService:

    def __init__(self):

        self.repository = ProjectRepository()