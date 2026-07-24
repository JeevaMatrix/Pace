"""
==========================================================
File : base_employee_provider.py

Purpose:
Defines the Employee Provider interface.

Every employee source (CSV, Azure AD,
SQL Server, SAP, etc.) must implement
this interface.

Author : Jeevanandh R
Project : PACE
==========================================================
"""

from abc import ABC, abstractmethod


class BaseEmployeeProvider(ABC):

    """
    Abstract Employee Provider.
    """

    @abstractmethod
    def get_all_employees(self):
        pass

    @abstractmethod
    def get_employee(self, employee_id):
        pass

    @abstractmethod
    def health(self):
        pass