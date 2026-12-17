import { NextResponse } from "next/server";
import { timingSafeEqual } from "node:crypto";
import { db, must, type TestRow } from "@/lib/db";
import { testResult } from "@/lib/tests";

// Read-only export of finished tests, for Claude to analyse results and update the companion page.
// Needs EXPORT_TOKEN set in Vercel, sent as "Authorization: Bearer <token>". Answers to questions are never included.
export async function GET(req: Request) {
  // Trim both sides: a stray space or newline from copy-paste is the most common mismatch.
  const want = (process.env.EXPORT_TOKEN || "").trim();
  if (!want) {
    return NextResponse.json({ error: "EXPORT_TOKEN is not set on the server. Add it in Vercel and redeploy." }, { status: 503 });
  }
  const got = (req.headers.get("authorization") || "").trim().replace(/^Bearer\s+/i, "").trim();
  if (got.length !== want.length || !timingSafeEqual(Buffer.from(got), Buffer.from(want))) {
    return NextResponse.json({ error: "Not allowed" }, { status: 401 });
  }
  const since = new URL(req.url).searchParams.get("since");
  let q = db().from("tests").select("*").eq("status", "submitted").order("submitted_at");
  if (since) q = q.gt("submitted_at", since);
  const tests: TestRow[] = must(await q);
  const out = [];
  for (const t of tests) {
    const r = await testResult(t.id);
    if (!r) continue;
    out.push({
      id: t.id,
      kind: t.kind,
      title: t.title,
      startedAt: t.started_at,
      submittedAt: t.submitted_at,
      durationSec: t.duration_sec,
      overall: r.overall,
      sections: r.sections,
      chapters: r.chapters,
      questions: r.rows,
    });
  }
  const left = must(await db().from("bank_left").select("*"));
  return NextResponse.json({ tests: out, bankLeft: left });
}
