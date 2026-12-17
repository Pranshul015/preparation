"use server";
import { randomUUID } from "node:crypto";
import { requireSignIn } from "@/lib/auth";
import { parseImport } from "@/lib/importer";
import { saveParsed } from "@/lib/importSave";

export async function importQuestions(_: unknown, form: FormData) {
  await requireSignIn();
  const text = String(form.get("text") || "");
  const dry = form.get("mode") === "check";
  const p = parseImport(text);
  if (dry || p.errors.length || !p.questions.length) {
    return { ok: false, checked: true, questions: p.questions.length, passages: p.passages.length, errors: p.errors };
  }
  const saved = await saveParsed(p, `imp-${randomUUID().slice(0, 8)}`, "import");
  return { ok: true, checked: false, questions: saved.questions, passages: saved.passages, errors: [] as string[] };
}
