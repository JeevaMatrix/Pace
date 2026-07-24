import { usePipeline } from "../context/PipelineContext";
import TasksTable from "../components/dashboard/TasksTable";
import AcceptanceCard from "../components/dashboard/AcceptanceCard";
import DependencyCard from "../components/dashboard/DependencyCard";
import PipelineGate from "../components/dashboard/PipelineGate";

export default function TasksPage() {
  const { tasks, acceptanceCriteria, dependency } = usePipeline();

  return (
    <PipelineGate>
      <div className="space-y-6">
        <TasksTable tasks={tasks} />
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          <AcceptanceCard acceptanceCriteria={acceptanceCriteria} />
          <DependencyCard dependency={dependency} />
        </div>
      </div>
    </PipelineGate>
  );
}
