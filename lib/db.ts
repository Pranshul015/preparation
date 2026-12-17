import "server-only";
import { createClient, type SupabaseClient } from "@supabase/supabase-js";

let client: SupabaseClient | null = null;

// Server-only Supabase client using the secret key. Row level security blocks everyone else.
export function db(): SupabaseClient {
  if (client) return client;
  const url = process.env.SUPABASE_URL;
  const key = process.env.SUPABASE_SECRET_KEY;
  if (!url || !key) throw new Error("SUPABASE_URL and SUPABASE_SECRET_KEY must be set");
  client = createClient(url, key, { auth: { persistSession: false, autoRefreshToken: false } });
  return client;
}

export function must<T>(res: { data: T | null; error: { message: string } | null }): T {
  if (res.error) throw new Error(res.error.message);
  return res.data as T;
}

export type QuestionRow = {
  id: string;
  section: "LR" | "AR" | "QA" | "VA";
  chapter: string;
  passage_id: string | null;
  seq: number;
  stem: string;
  options: string[];
  answer: number;
  difficulty: number;
  source: string;
};
export type PassageRow = { id: string; section: string; chapter: string; title: string | null; body: string };
export type TestRow = {
  id: string;
  kind: "full" | "sectional" | "topic";
  title: string;
  sections: { code: string; name: string; count: number }[];
  duration_sec: number;
  status: "ready" | "in_progress" | "submitted";
  created_at: string;
  started_at: string | null;
  deadline_at: string | null;
  submitted_at: string | null;
};
export type ItemRow = {
  test_id: string;
  qno: number;
  question_id: string;
  section: string;
  chosen: number | null;
  marked: boolean;
  visited: boolean;
  time_ms: number;
};
