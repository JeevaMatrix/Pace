import client from "./client";

export async function listProjects() {
  const { data } = await client.get("/projects");
  return data;
}

export async function createProject(name, description) {
  const { data } = await client.post("/projects", { name, description });
  return data;
}

export async function startLiveBot(projectId, meetingUrl) {
  const { data } = await client.post(`/projects/${projectId}/bot/live/start`, {
    meeting_url: meetingUrl,
  });
  return data;
}

export async function addMember(projectId, email, role = "member") {
  const { data } = await client.post(`/projects/${projectId}/members`, {
    email,
    role,
  });
  return data;
}

export async function listMembers(projectId) {
  const { data } = await client.get(`/projects/${projectId}/members`);
  return data;
}

export async function uploadToBot(projectId, file, title, onData) {
  const fd = new FormData();
  fd.append("file", file);
  fd.append("title", title || "");
  const { data } = await client.post(`/projects/${projectId}/bot/upload`, fd, {
    headers: { "Content-Type": "multipart/form-data" },
  });
  return data;
}

export async function updateProjectDetails(projectId, fields) {
  const { data } = await client.put(`/projects/${projectId}/details`, fields);
  return data;
}

export async function setApprover(projectId, email) {
  const { data } = await client.put(`/projects/${projectId}/approver`, { email });
  return data;
}

export async function listContextEntries(projectId) {
  const { data } = await client.get(`/projects/${projectId}/context`);
  return data;
}

export async function addContextEntry(projectId, content, entryType = "note") {
  const { data } = await client.post(`/projects/${projectId}/context`, {
    content,
    entry_type: entryType,
  });
  return data;
}

export async function listProjectMeetings(projectId) {
  const { data } = await client.get(`/projects/${projectId}/meetings`);
  return data;
}

export async function getProjectMeeting(projectId, meetingId) {
  const { data } = await client.get(`/projects/${projectId}/meetings/${meetingId}`);
  return data;
}
