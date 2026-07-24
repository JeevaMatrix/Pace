import { FileText } from "lucide-react";
import Card from "../ui/Card";

export default function SummaryCard({ summary }) {
  return (
    <Card title="Meeting summary" icon={<FileText size={16} className="text-paper-mid" />} className="h-full">
      <div className="text-[13.5px] text-paper-mid leading-relaxed whitespace-pre-wrap">
        {summary || "No summary yet."}
      </div>
    </Card>
  );
}
