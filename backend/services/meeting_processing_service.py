"""
Meeting Processing Service

Legacy compatibility wrapper.

Author : Jeevanandh R
Project : PACE
"""

from graph.graph_runner import (
    GraphRunner
)


class MeetingProcessingService:

    def __init__(self):

        self.runner = GraphRunner()

    # --------------------------------------------

    def process(

        self,

        file_path

    ):

        return self.runner.run(

            file_path

        )