import { Mic } from "lucide-react";
import Card from "../ui/Card";

export default function TranscriptCard({ transcript }) {
  return (
    <Card title="Cleaned transcript" icon={<Mic size={16} className="text-paper-mid" />} className="h-full">
      <div className="text-[13px] text-paper-mid leading-relaxed whitespace-pre-wrap max-h-[420px] overflow-y-auto">
        {transcript || "No transcript yet."}
      </div>
    </Card>
  );
}
