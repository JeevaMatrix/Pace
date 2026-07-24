import axios from "axios";

// Centralized API base URL — the one source of truth (this is the same
// bug class fixed in the previous cleanup pass: don't hardcode this in
// multiple files). Point this at your backend via a frontend/.env file:
//   REACT_APP_API_BASE_URL=https://pace.mindsprint.internal/api
export const API_BASE_URL =
  process.env.REACT_APP_API_BASE_URL || "http://127.0.0.1:8000/api";

const client = axios.create({
  baseURL: API_BASE_URL,
});

// Attach the JWT (if present) to every outgoing request.
client.interceptors.request.use((config) => {
  const token = localStorage.getItem("pace_token");
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// If the backend ever says the session is no longer valid, clear local
// auth state so the app doesn't sit in a half-logged-in limbo.
client.interceptors.response.use(
  (res) => res,
  (err) => {
    if (err?.response?.status === 401) {
      localStorage.removeItem("pace_token");
      localStorage.removeItem("pace_user");
      if (window.location.pathname !== "/login") {
        window.location.href = "/login";
      }
    }
    return Promise.reject(err);
  }
);

export default client;
