import { NextResponse } from "next/server";
import { timingSafeEqual } from "node:crypto";
import { parseImport } from "@/lib/importer";
import { saveParsed } from "@/lib/importSave";

export const maxDuration = 120;

// Lets Claude add questions (e.g. from a book you own) straight into your database, with the same
// EXPORT_TOKEN as /api/export. Insert/update only: it cannot read answers or delete anything.
// Body: { "batch": "rsa-percentage", "text": "<Add questions format>", "check": false }
// Sending the same batch name again updates those questions instead of duplicating them.
export async function POST(req: Request) {
  const want = (process.env.EXPORT_TOKEN || "").trim();
  if (!want) return NextResponse.json({ error: "EXPORT_TOKEN is not set on the server." }, { status: 503 });
  const got = (req.headers.get("authorization") || "").trim().replace(/^Bearer\s+/i, "").trim();
  if (got.length !== want.length || !timingSafeEqual(Buffer.from(got), Buffer.from(want))) {
    return NextResponse.json({ error: "Not allowed" }, { status: 401 });
  }
  const body = await req.json().catch(() => null);
  const batch = String(body?.batch || "");
  if (!/^[a-z0-9][a-z0-9-]{1,60}$/.test(batch)) {
    return NextResponse.json({ error: "batch must be 2-61 chars of a-z, 0-9 and -" }, { status: 400 });
  }
  const p = parseImport(String(body?.text || ""));
  if (p.errors.length || !p.questions.length || body?.check) {
    return NextResponse.json({ ok: false, questions: p.questions.length, passages: p.passages.length, errors: p.errors.slice(0, 50) }, { status: p.errors.length ? 422 : 200 });
  }
  const saved = await saveParsed(p, `book-${batch}`, "book");
  return NextResponse.json({ ok: true, ...saved });
}
