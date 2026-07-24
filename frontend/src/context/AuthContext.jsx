import { createContext, useContext, useEffect, useState, useCallback } from "react";
import {
  loginRequest,
  registerRequest,
  meRequest,
  updateNameRequest,
  changePasswordRequest,
} from "../api/auth";

const AuthContext = createContext(null);

export function AuthProvider({ children }) {
  const [user, setUser] = useState(() => {
    const raw = localStorage.getItem("pace_user");
    return raw ? JSON.parse(raw) : null;
  });
  const [token, setToken] = useState(() => localStorage.getItem("pace_token"));
  const [booting, setBooting] = useState(true);
  const [authError, setAuthError] = useState("");

  // On load, if a token exists, confirm it's still valid against the
  // backend rather than trusting the cached user object forever.
  useEffect(() => {
    let cancelled = false;
    async function restore() {
      if (!token) {
        setBooting(false);
        return;
      }
      try {
        const data = await meRequest();
        if (!cancelled) setUser(data.user || data);
      } catch {
        if (!cancelled) {
          localStorage.removeItem("pace_token");
          localStorage.removeItem("pace_user");
          setToken(null);
          setUser(null);
        }
      } finally {
        if (!cancelled) setBooting(false);
      }
    }
    restore();
    return () => {
      cancelled = true;
    };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  const persist = (accessToken, userObj) => {
    localStorage.setItem("pace_token", accessToken);
    localStorage.setItem("pace_user", JSON.stringify(userObj));
    setToken(accessToken);
    setUser(userObj);
  };

  const login = useCallback(async (email, password) => {
    setAuthError("");
    try {
      const data = await loginRequest(email, password);
      persist(data.access_token, data.user);
      return true;
    } catch (err) {
      setAuthError(
        err?.response?.data?.detail ||
          "Couldn't sign in. Check your email and password."
      );
      return false;
    }
  }, []);

  const register = useCallback(async (name, email, password) => {
    setAuthError("");
    try {
      const data = await registerRequest(name, email, password);
      persist(data.access_token, data.user);
      return true;
    } catch (err) {
      setAuthError(
        err?.response?.data?.detail ||
          "Couldn't create your account. Try a different email."
      );
      return false;
    }
  }, []);

  const logout = useCallback(() => {
    localStorage.removeItem("pace_token");
    localStorage.removeItem("pace_user");
    setToken(null);
    setUser(null);
  }, []);

  const updateName = useCallback(async (name) => {
    const data = await updateNameRequest(name);
    const updatedUser = data.user;
    localStorage.setItem("pace_user", JSON.stringify(updatedUser));
    setUser(updatedUser);
    return updatedUser;
  }, []);

  const changePassword = useCallback(async (currentPassword, newPassword) => {
    await changePasswordRequest(currentPassword, newPassword);
  }, []);

  return (
    <AuthContext.Provider
      value={{
        user,
        token,
        booting,
        authError,
        setAuthError,
        isAuthenticated: !!token,
        login,
        register,
        logout,
        updateName,
        changePassword,
      }}
    >
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth() {
  const ctx = useContext(AuthContext);
  if (!ctx) throw new Error("useAuth must be used inside AuthProvider");
  return ctx;
}
