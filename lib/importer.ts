import { CHAPTERS } from "./chapters";

export type Parsed = {
  passages: { key: string; chapter: string; body: string }[];
  questions: { chapter: string; passageKey: string | null; stem: string; options: string[]; answer: number }[];
  errors: string[];
};

const esc = (s: string) => s.replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]!);
const html = (s: string) => s.trim().split(/\n{2,}/).map((p) => `<p>${esc(p).replace(/\n/g, "<br>")}</p>`).join("");

function chapterId(v: string): string | null {
  const t = v.trim().toLowerCase();
  const hit = CHAPTERS.find(([id, , name]) => id === t || name.toLowerCase() === t) || CHAPTERS.find(([, , name]) => name.toLowerCase().startsWith(t));
  return hit ? hit[0] : null;
}

// Format (one question per block, blocks separated by a line with ---):
//   Chapter: Percentages            (chapter id or name; stays in force until changed)
//   Passage: text...                (optional; following questions share it until "End passage")
//   Q: question text
//   A) option   B) option ...  E) option   (each on its own line)
//   Answer: C
export function parseImport(text: string): Parsed {
  const out: Parsed = { passages: [], questions: [], errors: [] };
  let chapter: string | null = null;
  let passageKey: string | null = null;
  const blocks = text.replace(/\r/g, "").split(/^\s*---\s*$/m);
  blocks.forEach((block, bi) => {
    const lines = block.split("\n");
    let mode: "none" | "passage" | "q" | number = "none";
    let passage = "";
    let stem = "";
    const opts: string[] = ["", "", "", "", ""];
    let answer: number | null = null;
    for (const raw of lines) {
      const line = raw.trimEnd();
      let m: RegExpMatchArray | null;
      if ((m = line.match(/^\s*chapter\s*:\s*(.+)$/i))) {
        const id = chapterId(m[1]);
        if (!id) out.errors.push(`Block ${bi + 1}: unknown chapter "${m[1].trim()}"`);
        chapter = id;
        mode = "none";
      } else if ((m = line.match(/^\s*passage\s*:\s*(.*)$/i))) {
        passage = m[1];
        mode = "passage";
      } else if (/^\s*end passage\s*$/i.test(line)) {
        passageKey = null;
        mode = "none";
      } else if ((m = line.match(/^\s*q\s*[:.)]\s*(.*)$/i))) {
        stem = m[1];
        mode = "q";
      } else if ((m = line.match(/^\s*\(?([a-e])[).]\s*(.*)$/i)) && mode !== "passage") {
        const i = m[1].toLowerCase().charCodeAt(0) - 97;
        opts[i] = m[2];
        mode = i;
      } else if ((m = line.match(/^\s*answer\s*:\s*\(?([a-e1-5])\)?/i))) {
        const v = m[1].toLowerCase();
        answer = /[1-5]/.test(v) ? +v - 1 : v.charCodeAt(0) - 97;
        mode = "none";
      } else if (mode === "passage") passage += "\n" + line;
      else if (mode === "q") stem += "\n" + line;
      else if (typeof mode === "number") opts[mode] += " " + line.trim();
    }
    if (passage.trim()) {
      if (!chapter) out.errors.push(`Block ${bi + 1}: a passage needs a Chapter line before it`);
      else {
        passageKey = `p${out.passages.length}`;
        out.passages.push({ key: passageKey, chapter, body: html(passage) });
      }
    }
    if (!stem.trim()) return;
    const filled = opts.filter((o) => o.trim()).length;
    if (!chapter) return void out.errors.push(`Block ${bi + 1}: no Chapter line`);
    if (filled < 4) return void out.errors.push(`Block ${bi + 1}: needs at least 4 options (A to D, ideally E too)`);
    if (answer === null || !opts[answer]?.trim()) return void out.errors.push(`Block ${bi + 1}: missing or wrong Answer line`);
    // CET has five options; pad a missing fifth with "None of these".
    const options = opts.map((o) => (o.trim() ? esc(o.trim()) : "None of these"));
    out.questions.push({ chapter, passageKey, stem: html(stem), options, answer });
  });
  return out;
}
