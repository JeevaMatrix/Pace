import { BrainCircuit } from "lucide-react";
import { useNavigate } from "react-router-dom";
import Button from "./Button";

export default function EmptyState({ message = "No meeting processed yet — upload a recording to begin." }) {
  const navigate = useNavigate();
  return (
    <div className="flex flex-col items-center justify-center text-center py-24">
      <div className="w-14 h-14 rounded-full bg-ink-800 border border-ink-line flex items-center justify-center mb-5">
        <BrainCircuit size={24} className="text-paper-dim" />
      </div>
      <p className="text-[13.5px] text-paper-dim max-w-sm">{message}</p>
      <Button className="mt-6" onClick={() => navigate("/app/upload")}>
        Upload a meeting
      </Button>
    </div>
  );
}
