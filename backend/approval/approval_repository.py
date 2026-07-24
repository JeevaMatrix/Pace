"""
==========================================================
Approval Repository

Author : Jeevanandh R
==========================================================
"""


class ApprovalRepository:

    def __init__(self):

        self.records = []

    def save(self, approval):

        self.records.append(approval)

    def get_all(self):

        return self.records