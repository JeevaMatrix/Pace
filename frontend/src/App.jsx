import { Routes, Route, Navigate } from "react-router-dom";
import LandingPage from "./pages/LandingPage";
import LoginPage from "./pages/LoginPage";
import RegisterPage from "./pages/RegisterPage";
import UploadPage from "./pages/UploadPage";
import ProjectsPage from "./pages/ProjectsPage";
import OverviewPage from "./pages/OverviewPage";
import SummaryPage from "./pages/SummaryPage";
import TasksPage from "./pages/TasksPage";
import TeamPage from "./pages/TeamPage";
import TicketsPage from "./pages/TicketsPage";
import InsightsPage from "./pages/InsightsPage";
import ProfilePage from "./pages/ProfilePage";
import DashboardLayout from "./components/layout/DashboardLayout";
import ProtectedRoute from "./components/layout/ProtectedRoute";

export default function App() {
  return (
    <Routes>
      <Route path="/" element={<LandingPage />} />
      {/* <Route path="/" element={<Navigate to="/app/upload" replace />} /> */}
      <Route path="/login" element={<LoginPage />} />
      <Route path="/register" element={<RegisterPage />} />

      <Route
        path="/app"
        element={
          <ProtectedRoute>
            <DashboardLayout />
          </ProtectedRoute>
        }
      >
        <Route index element={<Navigate to="upload" replace />} />
        <Route path="projects" element={<ProjectsPage />} />
        <Route path="upload" element={<UploadPage />} />
        <Route path="overview" element={<OverviewPage />} />
        <Route path="summary" element={<SummaryPage />} />
        <Route path="tasks" element={<TasksPage />} />
        <Route path="team" element={<TeamPage />} />
        <Route path="tickets" element={<TicketsPage />} />
        <Route path="insights" element={<InsightsPage />} />
        <Route path="profile" element={<ProfilePage />} />
      </Route>

      <Route path="*" element={<Navigate to="/app/upload" replace />} />
    </Routes>
  );
}
