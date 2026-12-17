"use client";
import { useActionState, useEffect } from "react";
import { useRouter } from "next/navigation";
import { loadQuestionBank } from "@/app/actions";

export default function LoadBank({ label }: { label: string }) {
  const [state, action, pending] = useActionState(loadQuestionBank, null);
  const router = useRouter();
  useEffect(() => {
    if (state?.ok) {
      const t = setTimeout(() => router.refresh(), 2500);
      return () => clearTimeout(t);
    }
  }, [state, router]);
  return (
    <form action={action} className="row">
      <button className="primary" disabled={pending}>{pending ? "Loading… (takes about a minute)" : label}</button>
      {state && <span className={state.ok ? "ok" : "err"} role="status">{state.message}</span>}
    </form>
  );
}
