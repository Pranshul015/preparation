import "server-only";
import { db, must } from "./db";
import { CHAPTER_SECTION } from "./chapters";
import type { Parsed } from "./importer";

// Writes parsed questions. Ids are `${prefix}-p<n>` / `${prefix}-<n>`, so the same prefix twice
// updates the same rows (upsert) instead of adding duplicates.
export async function saveParsed(p: Parsed, prefix: string, source: string) {
  const pid: Record<string, string> = {};
  if (p.passages.length) {
    const rows = p.passages.map((x, i) => {
      pid[x.key] = `${prefix}-p${i}`;
      return { id: pid[x.key], section: CHAPTER_SECTION[x.chapter], chapter: x.chapter, body: x.body, source };
    });
    must(await db().from("passages").upsert(rows));
  }
  const seq: Record<string, number> = {};
  const rows = p.questions.map((q, i) => ({
    id: `${prefix}-${i}`,
    section: CHAPTER_SECTION[q.chapter],
    chapter: q.chapter,
    passage_id: q.passageKey ? pid[q.passageKey] : null,
    seq: q.passageKey ? (seq[q.passageKey] = (seq[q.passageKey] || 0) + 1) : 0,
    stem: q.stem,
    options: q.options,
    answer: q.answer,
    source,
    active: true,
  }));
  for (let i = 0; i < rows.length; i += 250) must(await db().from("questions").upsert(rows.slice(i, i + 250)));
  return { questions: rows.length, passages: p.passages.length };
}
