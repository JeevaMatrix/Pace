"""
==========================================================
File : base_repository.py

Purpose:
Defines the abstract Repository interface used
throughout PACE.

All repositories should inherit from this class.

Author : Jeevanandh R
Project : PACE
==========================================================
"""

from abc import ABC, abstractmethod


class BaseRepository(ABC):

    """
    Generic repository contract.
    """

    @abstractmethod
    def get_all(self):
        pass

    @abstractmethod
    def get_by_id(self, entity_id):
        pass

    @abstractmethod
    def save(self, entity):
        pass

    @abstractmethod
    def update(self, entity):
        pass

    @abstractmethod
    def delete(self, entity_id):
        pass