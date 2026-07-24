import AudioUploader from "../components/dashboard/AudioUploader";
import ProcessingTimeline from "../components/dashboard/ProcessingTimeline";
import { usePipeline } from "../context/PipelineContext";

export default function UploadPage() {
  const { handleMeetingProcessed } = usePipeline();

  return (
    <div className="space-y-6">
      <ProcessingTimeline />
      <AudioUploader onProcessComplete={handleMeetingProcessed} />
    </div>
  );
}
