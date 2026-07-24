import { usePipeline } from "../context/PipelineContext";
import TeamCard from "../components/dashboard/TeamCard";
import ReasoningCard from "../components/dashboard/ReasoningCard";
import ConfidenceTable from "../components/dashboard/ConfidenceTable";
import PipelineGate from "../components/dashboard/PipelineGate";

export default function TeamPage() {
  const { team } = usePipeline();

  return (
    <PipelineGate>
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="lg:col-span-2">
          <TeamCard team={team} />
        </div>
        <div className="space-y-6">
          <ConfidenceTable team={team} />
          <ReasoningCard team={team} />
        </div>
      </div>
    </PipelineGate>
  );
}
