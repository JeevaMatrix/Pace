"""
==========================================================
Run Graph

Author : Jeevanandh R
==========================================================
"""

from graph.graph_runner import GraphRunner

runner = GraphRunner()


def run_pace_graph(

    project_id,

    meeting_id,

    audio_path

):

    return runner.run(

        audio_path

    )