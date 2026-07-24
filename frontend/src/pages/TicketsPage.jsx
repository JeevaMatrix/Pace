import { usePipeline } from "../context/PipelineContext";
import ApprovalQueue from "../components/dashboard/ApprovalQueue";
import TicketsCard from "../components/dashboard/TicketsCard";
import PipelineGate from "../components/dashboard/PipelineGate";

export default function TicketsPage() {
  const { generatedTickets } = usePipeline();

  return (
    <PipelineGate>
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <ApprovalQueue />
        <TicketsCard tickets={generatedTickets} />
      </div>
    </PipelineGate>
  );
}
