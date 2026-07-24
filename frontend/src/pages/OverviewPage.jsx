import { usePipeline } from "../context/PipelineContext";
import StatsBar from "../components/dashboard/StatsBar";
import ExecutiveSnapshot from "../components/dashboard/ExecutiveSnapshot";
import ProjectHealth from "../components/dashboard/ProjectHealth";
import SprintPlanningCard from "../components/dashboard/SprintPlanningCard";
import ExecutiveDecisionCard from "../components/dashboard/ExecutiveDecisionCard";
import PipelineGate from "../components/dashboard/PipelineGate";

export default function OverviewPage() {
  const { taskCount, teamCount, ticketCount, team, sprint, executive } = usePipeline();

  return (
    <PipelineGate>
      <div className="space-y-6">
        <StatsBar taskCount={taskCount} teamCount={teamCount} ticketCount={ticketCount} />
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          <ExecutiveSnapshot
            taskCount={taskCount}
            teamCount={teamCount}
            ticketCount={ticketCount}
            team={team}
          />
          <ProjectHealth team={team} />
          <SprintPlanningCard sprint={sprint} />
        </div>
        <ExecutiveDecisionCard executive={executive} />
      </div>
    </PipelineGate>
  );
}
