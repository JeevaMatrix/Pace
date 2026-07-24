import client from "./client";

/**
 * Auth API contract expected from the backend (not built yet — this is
 * the spec for the "backend + DB" phase we're doing next).
 *
 *   POST /api/auth/login     { email, password }        -> { access_token, user }
 *   POST /api/auth/register  { name, email, password }   -> { access_token, user }
 *   GET  /api/auth/me        (Bearer token)               -> { user }
 *
 * `user` shape assumed: { id, name, email, role }
 * `role` drives things like whether someone can see the approval queue —
 * that's a product decision to confirm before wiring the backend.
 */

export async function loginRequest(email, password) {
  const { data } = await client.post("/auth/login", { email, password });
  return data;
}

export async function registerRequest(name, email, password) {
  const { data } = await client.post("/auth/register", {
    name,
    email,
    password,
  });
  return data;
}

export async function meRequest() {
  const { data } = await client.get("/auth/me");
  return data;
}

export async function updateNameRequest(name) {
  const { data } = await client.put("/auth/me", { name });
  return data;
}

export async function changePasswordRequest(currentPassword, newPassword) {
  const { data } = await client.put("/auth/me/password", {
    current_password: currentPassword,
    new_password: newPassword,
  });
  return data;
}
