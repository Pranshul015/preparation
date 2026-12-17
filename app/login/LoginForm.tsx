"use client";
import { useActionState } from "react";
import { login } from "../actions";

export default function LoginForm() {
  const [state, action, pending] = useActionState(login, null);
  return (
    <form action={action} className="card stack">
      <label>
        Password
        <input type="password" name="password" autoFocus required autoComplete="current-password" />
      </label>
      {state?.error && <p className="err">{state.error}</p>}
      <button className="primary" disabled={pending}>{pending ? "Checking…" : "Open"}</button>
    </form>
  );
}
