import { usePipeline } from "../context/PipelineContext";
import ImpactCard from "../components/dashboard/ImpactCard";
import WorkloadChart from "../components/dashboard/WorkloadChart";
import AIInsights from "../components/dashboard/AIInsights";
import ScreenInsightsCard from "../components/dashboard/ScreenInsightsCard";
import PipelineGate from "../components/dashboard/PipelineGate";

export default function InsightsPage() {
  const { impact, team, screenInsights } = usePipeline();

  return (
    <PipelineGate>
      <div className="space-y-6">
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          <WorkloadChart team={team} />
          <ImpactCard impact={impact} />
        </div>
        <ScreenInsightsCard screenInsights={screenInsights} />
        <AIInsights team={team} />
      </div>
    </PipelineGate>
  );
}
