"use server";
import { randomUUID } from "node:crypto";
import { requireSignIn } from "@/lib/auth";
import { db, must } from "@/lib/db";
import { CHAPTER_SECTION } from "@/lib/chapters";
import { parseImport } from "@/lib/importer";

export async function importQuestions(_: unknown, form: FormData) {
  await requireSignIn();
  const text = String(form.get("text") || "");
  const dry = form.get("mode") === "check";
  const p = parseImport(text);
  if (dry || p.errors.length || !p.questions.length) {
    return { ok: false, checked: true, questions: p.questions.length, passages: p.passages.length, errors: p.errors };
  }
  const tag = randomUUID().slice(0, 8);
  const pid: Record<string, string> = {};
  if (p.passages.length) {
    const rows = p.passages.map((x, i) => {
      pid[x.key] = `imp-${tag}-p${i}`;
      return { id: pid[x.key], section: CHAPTER_SECTION[x.chapter], chapter: x.chapter, body: x.body, source: "import" };
    });
    must(await db().from("passages").insert(rows));
  }
  const seq: Record<string, number> = {};
  const rows = p.questions.map((q, i) => ({
    id: `imp-${tag}-${i}`,
    section: CHAPTER_SECTION[q.chapter],
    chapter: q.chapter,
    passage_id: q.passageKey ? pid[q.passageKey] : null,
    seq: q.passageKey ? (seq[q.passageKey] = (seq[q.passageKey] || 0) + 1) : 0,
    stem: q.stem,
    options: q.options,
    answer: q.answer,
    source: "import",
  }));
  must(await db().from("questions").insert(rows));
  return { ok: true, checked: false, questions: rows.length, passages: p.passages.length, errors: [] as string[] };
}
