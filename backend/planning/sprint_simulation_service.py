"""
==========================================================
Sprint Simulation Service
==========================================================
"""

from planning.simulation_engine import (
    SimulationEngine
)

from planning.optimization_engine import (
    OptimizationEngine
)


class SprintSimulationService:

    def __init__(self):

        self.simulator = SimulationEngine()

        self.optimizer = OptimizationEngine()

    def simulate(

        self,

        sprint_capacity,

        sprint_used,

        approved_tickets

    ):

        simulation = self.simulator.simulate(

            sprint_capacity,

            sprint_used,

            approved_tickets

        )

        suggestions = self.optimizer.optimize(

            approved_tickets,

            simulation["overflow"]

        )

        simulation["suggested_moves"] = (

            suggestions

        )

        return simulation