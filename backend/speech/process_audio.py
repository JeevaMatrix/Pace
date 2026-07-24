"""
Speech Processing Wrapper

Author : Jeevanandh R
Project : PACE
"""

from graph.graph_runner import (
    GraphRunner
)


runner = GraphRunner()


def process_audio(file_path):

    """
    Legacy wrapper.

    Executes the LangGraph workflow.
    """

    return runner.run(file_path)