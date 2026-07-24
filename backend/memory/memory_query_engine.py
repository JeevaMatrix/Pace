"""
==========================================================
Memory Query Engine

Searches project history.

Author : Jeevanandh R
==========================================================
"""


class MemoryQueryEngine:

    def __init__(self):

        pass

    # --------------------------------------------

    def search(

        self,

        keyword,

        index

    ):

        keyword = keyword.lower()

        return index.get(

            keyword,

            []

        )