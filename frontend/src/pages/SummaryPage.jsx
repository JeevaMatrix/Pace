import { usePipeline } from "../context/PipelineContext";
import SummaryCard from "../components/dashboard/SummaryCard";
import TranscriptCard from "../components/dashboard/TranscriptCard";
import PipelineGate from "../components/dashboard/PipelineGate";

export default function SummaryPage() {
  const { summary, transcript } = usePipeline();

  return (
    <PipelineGate>
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <SummaryCard summary={summary} />
        <TranscriptCard transcript={transcript} />
      </div>
    </PipelineGate>
  );
}
