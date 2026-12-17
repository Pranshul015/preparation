"use client";
import { useActionState } from "react";
import { importQuestions } from "./actions";

export default function ImportForm() {
  const [state, action, pending] = useActionState(importQuestions, null);
  return (
    <form action={action} className="stack">
      <textarea name="text" rows={16} required placeholder="Paste questions here" />
      <div className="row">
        <button name="mode" value="check" disabled={pending}>Check</button>
        <button name="mode" value="save" className="primary" disabled={pending}>Add to bank</button>
      </div>
      {state && (
        <div className={state.errors.length ? "err" : "ok"} role="status">
          {state.ok
            ? `Added ${state.questions} questions${state.passages ? ` and ${state.passages} passages` : ""}.`
            : `Found ${state.questions} questions${state.passages ? ` and ${state.passages} passages` : ""}.${state.errors.length ? " Fix these first:" : " Looks good."}`}
          {state.errors.length > 0 && <ul>{state.errors.map((e, i) => <li key={i}>{e}</li>)}</ul>}
        </div>
      )}
    </form>
  );
}
