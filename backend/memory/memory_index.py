"""
==========================================================
Memory Index

Creates searchable indexes
for project memory.

Author : Jeevanandh R
==========================================================
"""


class MemoryIndex:

    def __init__(self):

        pass

    # --------------------------------------------

    def build(

        self,

        memories

    ):

        index = {}

        for memory in memories:

            summary = memory["summary"].lower()

            words = summary.split()

            for word in words:

                if word not in index:

                    index[word] = []

                index[word].append(

                    memory

                )

        return index