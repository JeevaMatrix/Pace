import { createContext, useContext, useState, useEffect, useCallback } from "react";
import { listProjects, createProject as apiCreateProject } from "../api/projects";
import { useAuth } from "./AuthContext";

const ProjectContext = createContext(null);

export function ProjectProvider({ children }) {
  const { isAuthenticated } = useAuth();
  const [projects, setProjects] = useState([]);
  const [currentProjectId, setCurrentProjectId] = useState(() =>
    localStorage.getItem("pace_current_project")
  );
  const [loading, setLoading] = useState(false);

  const refresh = useCallback(async () => {
    if (!isAuthenticated) return;
    setLoading(true);
    try {
      const data = await listProjects();
      setProjects(data);
      if (!currentProjectId && data.length > 0) {
        selectProject(data[0].project.id);
      }
    } finally {
      setLoading(false);
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [isAuthenticated]);

  useEffect(() => {
    refresh();
  }, [refresh]);

  const selectProject = (id) => {
    setCurrentProjectId(String(id));
    localStorage.setItem("pace_current_project", String(id));
  };

  const createProject = async (name, description) => {
    const data = await apiCreateProject(name, description);
    setProjects((prev) => [data, ...prev]);
    selectProject(data.project.id);
    return data;
  };

  const current = projects.find(
    (p) => String(p.project.id) === String(currentProjectId)
  );

  return (
    <ProjectContext.Provider
      value={{
        projects,
        loading,
        currentProjectId,
        currentProject: current?.project,
        currentBot: current?.bot,
        selectProject,
        createProject,
        refresh,
      }}
    >
      {children}
    </ProjectContext.Provider>
  );
}

export function useProjects() {
  const ctx = useContext(ProjectContext);
  if (!ctx) throw new Error("useProjects must be used inside ProjectProvider");
  return ctx;
}
