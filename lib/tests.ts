import "server-only";
import { db, must, type ItemRow, type PassageRow, type QuestionRow, type TestRow } from "./db";
import { BLUEPRINT, CHAPTER_NAME, CHAPTER_SECTION, FULL_DURATION_SEC, SEC_PER_Q, SECTIONS, type Section, type Slot } from "./chapters";

type Unit = { passageId: string | null; ids: string[]; slot: number };

async function unseenSingles(section: Section, chapters: string[] | null, limit: number): Promise<QuestionRow[]> {
  if (limit <= 0) return [];
  return must(await db().rpc("pick_unseen", { p_section: section, p_chapters: chapters, p_limit: limit }));
}

async function unseenPassages(section: Section, chapters: string[] | null, limit: number) {
  const rows: { passage_id: string; chapter: string; n: number }[] = must(
    await db().rpc("pick_unseen_passages", { p_section: section, p_chapters: chapters, p_limit: limit }),
  );
  return rows;
}

async function passageQuestionIds(passageIds: string[]): Promise<Record<string, string[]>> {
  if (!passageIds.length) return {};
  const rows: { id: string; passage_id: string; seq: number }[] = must(
    await db().from("questions").select("id,passage_id,seq").in("passage_id", passageIds).eq("active", true).order("seq"),
  );
  const out: Record<string, string[]> = {};
  for (const r of rows) (out[r.passage_id] ||= []).push(r.id);
  return out;
}

// Fills one section from its slots. Sets (passages) are kept whole; single questions absorb the difference
// so the section lands on exactly `target` questions whenever the bank allows it.
async function composeSection(section: Section, slots: Slot[], target: number): Promise<{ units: Unit[]; short: number }> {
  const units: Unit[] = [];
  const used = new Set<string>();

  for (let s = 0; s < slots.length; s++) {
    const slot = slots[s];
    if (slot.sets) {
      const cands = await unseenPassages(section, slot.chapters, 30);
      const chosen: string[] = [];
      let n = 0;
      for (const c of cands) {
        if (n >= slot.count - 1) break;
        if (n + c.n > slot.count + 2) continue;
        chosen.push(c.passage_id);
        n += c.n;
      }
      const qids = await passageQuestionIds(chosen);
      for (const pid of chosen) {
        units.push({ passageId: pid, ids: qids[pid] || [], slot: s });
        qids[pid]?.forEach((id) => used.add(id));
      }
    } else {
      const qs = await unseenSingles(section, slot.chapters, slot.count);
      for (const q of qs) {
        units.push({ passageId: null, ids: [q.id], slot: s });
        used.add(q.id);
      }
    }
  }

  let total = units.reduce((a, u) => a + u.ids.length, 0);

  // Too many: drop single questions, taking from the biggest single slots first.
  while (total > target) {
    const counts = new Map<number, number>();
    units.forEach((u) => !u.passageId && counts.set(u.slot, (counts.get(u.slot) || 0) + 1));
    if (!counts.size) break;
    const slot = [...counts.entries()].sort((a, b) => b[1] - a[1])[0][0];
    const idx = units.findLastIndex((u) => !u.passageId && u.slot === slot);
    used.delete(units[idx].ids[0]);
    units.splice(idx, 1);
    total--;
  }

  // Too few: top up with any unseen single question from this section, then with whole sets.
  if (total < target) {
    const extra = (await unseenSingles(section, null, target - total + used.size)).filter((q) => !used.has(q.id));
    for (const q of extra) {
      if (total >= target) break;
      const slot = Math.max(0, slots.findIndex((sl) => sl.chapters.includes(q.chapter)));
      units.push({ passageId: null, ids: [q.id], slot });
      used.add(q.id);
      total++;
    }
  }
  if (total < target) {
    const have = new Set(units.map((u) => u.passageId));
    const cands = (await unseenPassages(section, null, 30)).filter((c) => !have.has(c.passage_id));
    const pick: string[] = [];
    for (const c of cands) {
      if (total >= target) break;
      pick.push(c.passage_id);
      total += c.n;
    }
    const qids = await passageQuestionIds(pick);
    for (const pid of pick) {
      const p = cands.find((c) => c.passage_id === pid)!;
      const slot = Math.max(0, slots.findIndex((sl) => sl.chapters.includes(p.chapter)));
      units.push({ passageId: pid, ids: qids[pid] || [], slot });
    }
  }

  // Keep similar questions together, in blueprint order, like the real paper.
  units.sort((a, b) => a.slot - b.slot);
  return { units, short: Math.max(0, target - total) };
}

export type NewTest =
  | { kind: "full" }
  | { kind: "sectional"; section: Section }
  | { kind: "topic"; chapters: string[]; count: number; minutes: number };

export async function createTest(spec: NewTest): Promise<{ id: string; short: number }> {
  // Only one unstarted test at a time, so two drafts never share questions.
  must(await db().from("tests").delete().eq("status", "ready"));

  let sections: { code: Section; name: string; count: number; units: Unit[] }[] = [];
  let title: string;
  let duration: number;
  let short = 0;

  if (spec.kind === "full" || spec.kind === "sectional") {
    const list = spec.kind === "full" ? SECTIONS : SECTIONS.filter((s) => s.code === spec.section);
    for (const s of list) {
      const r = await composeSection(s.code, BLUEPRINT[s.code], s.count);
      short += r.short;
      sections.push({ ...s, count: r.units.reduce((a, u) => a + u.ids.length, 0), units: r.units });
    }
    const n = await db().from("tests").select("id", { count: "exact", head: true }).eq("kind", spec.kind);
    const no = (n.count || 0) + 1;
    title = spec.kind === "full" ? `Full mock ${no}` : `${list[0].name} sectional`;
    duration = spec.kind === "full" ? FULL_DURATION_SEC : Math.round((list[0].count * SEC_PER_Q) / 60) * 60;
  } else {
    const bySection = new Map<Section, string[]>();
    for (const c of spec.chapters) {
      const s = CHAPTER_SECTION[c];
      if (s) bySection.set(s, [...(bySection.get(s) || []), c]);
    }
    if (!bySection.size) throw new Error("Pick at least one chapter");
    const per = Math.max(1, Math.round(spec.count / bySection.size));
    for (const s of SECTIONS) {
      const chs = bySection.get(s.code);
      if (!chs) continue;
      // Singles first; sets only cover what singles could not.
      const singles = await unseenSingles(s.code, chs, per);
      const units: Unit[] = singles.map((q) => ({ passageId: null, ids: [q.id], slot: 0 }));
      let have = units.length;
      if (have < per) {
        const ps = await unseenPassages(s.code, chs, 20);
        const pick: string[] = [];
        for (const p of ps) {
          if (have >= per) break;
          pick.push(p.passage_id);
          have += p.n;
        }
        const qids = await passageQuestionIds(pick);
        pick.forEach((pid) => units.push({ passageId: pid, ids: qids[pid] || [], slot: 1 }));
      }
      short += Math.max(0, per - have);
      sections.push({ ...s, count: have, units });
    }
    sections = sections.filter((s) => s.count > 0);
    const names = spec.chapters.map((c) => CHAPTER_NAME[c]).filter(Boolean);
    title = names.length <= 2 ? `Topic test: ${names.join(" + ")}` : `Topic test: ${names.slice(0, 2).join(", ")} and ${names.length - 2} more`;
    duration = Math.max(1, Math.round(spec.minutes)) * 60;
  }

  const total = sections.reduce((a, s) => a + s.count, 0);
  if (!total) throw new Error("No unseen questions are left for this choice. Add questions or pick other chapters.");

  const test: TestRow = must(
    await db()
      .from("tests")
      .insert({
        kind: spec.kind,
        title,
        duration_sec: duration,
        sections: sections.map(({ code, name, count }) => ({ code, name, count })),
      })
      .select()
      .single(),
  );

  const items: Partial<ItemRow>[] = [];
  let qno = 1;
  for (const s of sections) for (const u of s.units) for (const id of u.ids) items.push({ test_id: test.id, qno: qno++, question_id: id, section: s.code });
  must(await db().from("test_items").insert(items));
  return { id: test.id, short };
}

export async function getTest(id: string): Promise<TestRow | null> {
  const r = await db().from("tests").select("*").eq("id", id).maybeSingle();
  return must(r);
}

export async function activeTest(): Promise<TestRow | null> {
  return must(await db().from("tests").select("*").in("status", ["ready", "in_progress"]).order("created_at", { ascending: false }).limit(1).maybeSingle());
}

// Everything the exam screen needs. Answers never leave the server.
export async function examPayload(id: string) {
  const items: ItemRow[] = must(await db().from("test_items").select("*").eq("test_id", id).order("qno"));
  const qids = items.map((i) => i.question_id);
  type ExamQ = Omit<QuestionRow, "answer" | "difficulty" | "source">;
  const qs: ExamQ[] = [];
  for (let i = 0; i < qids.length; i += 100) {
    qs.push(...must<ExamQ[]>(await db().from("questions").select("id,section,chapter,passage_id,seq,stem,options").in("id", qids.slice(i, i + 100))));
  }
  const pids = [...new Set(qs.map((q) => q.passage_id).filter(Boolean))] as string[];
  const ps: Pick<PassageRow, "id" | "title" | "body">[] = pids.length ? must(await db().from("passages").select("id,title,body").in("id", pids)) : [];
  const qmap = new Map(qs.map((q) => [q.id, q]));
  return {
    items: items.map((it) => {
      const q = qmap.get(it.question_id)!;
      return { qno: it.qno, section: it.section, chosen: it.chosen, marked: it.marked, visited: it.visited, timeMs: it.time_ms, stem: q.stem, options: q.options, passageId: q.passage_id };
    }),
    passages: Object.fromEntries(ps.map((p) => [p.id, { title: p.title, body: p.body }])),
  };
}

export async function startTest(id: string) {
  const t = await getTest(id);
  if (!t) throw new Error("Test not found");
  if (t.status !== "ready") return t;
  const now = new Date();
  return must(
    await db()
      .from("tests")
      .update({ status: "in_progress", started_at: now.toISOString(), deadline_at: new Date(now.getTime() + t.duration_sec * 1000).toISOString() })
      .eq("id", id)
      .eq("status", "ready")
      .select()
      .single(),
  ) as TestRow;
}

export type SaveItem = { qno: number; chosen: number | null; marked: boolean; visited: boolean; timeMs: number };

export async function saveItems(id: string, rows: SaveItem[]) {
  const t = await getTest(id);
  if (!t || t.status !== "in_progress") throw new Error("This test is not running");
  // 30 seconds of grace for the last save to arrive after time runs out.
  if (t.deadline_at && Date.now() > new Date(t.deadline_at).getTime() + 30_000) throw new Error("Time is over");
  const clean = rows.map((r) => ({
    qno: Math.trunc(r.qno),
    chosen: r.chosen === null || r.chosen === undefined ? null : Math.max(0, Math.min(4, Math.trunc(r.chosen))),
    marked: !!r.marked,
    visited: !!r.visited,
    timeMs: Math.max(0, Math.trunc(r.timeMs || 0)),
  }));
  must(await db().rpc("save_items", { p_test: id, p_rows: clean }));
}

export async function submitTest(id: string) {
  must(await db().from("tests").update({ status: "submitted", submitted_at: new Date().toISOString() }).eq("id", id).eq("status", "in_progress"));
}

// Submits any test whose time ran out without a submit (closed tab, lost connection).
export async function closeExpired() {
  must(
    await db()
      .from("tests")
      .update({ status: "submitted", submitted_at: new Date().toISOString() })
      .eq("status", "in_progress")
      .lt("deadline_at", new Date(Date.now() - 60_000).toISOString()),
  );
}

export type Result = Awaited<ReturnType<typeof testResult>>;

export async function testResult(id: string) {
  const t = await getTest(id);
  if (!t) return null;
  const items: ItemRow[] = must(await db().from("test_items").select("*").eq("test_id", id).order("qno"));
  const qs: { id: string; chapter: string; answer: number }[] = [];
  const ids = items.map((i) => i.question_id);
  for (let i = 0; i < ids.length; i += 100) qs.push(...must<{ id: string; chapter: string; answer: number }[]>(await db().from("questions").select("id,chapter,answer").in("id", ids.slice(i, i + 100))));
  const qm = new Map(qs.map((q) => [q.id, q]));
  const rows = items.map((it) => {
    const q = qm.get(it.question_id)!;
    const status = it.chosen === null ? "skipped" : it.chosen === q.answer ? "correct" : "wrong";
    return { qno: it.qno, section: it.section, chapter: q.chapter, status: status as "correct" | "wrong" | "skipped", timeMs: it.time_ms, visited: it.visited };
  });
  const agg = (rs: typeof rows) => {
    const attempted = rs.filter((r) => r.status !== "skipped").length;
    const correct = rs.filter((r) => r.status === "correct").length;
    const time = rs.reduce((a, r) => a + r.timeMs, 0);
    return { total: rs.length, attempted, correct, wrong: attempted - correct, skipped: rs.length - attempted, accuracy: attempted ? correct / attempted : null, timeMs: time, avgMs: rs.length ? time / rs.length : 0 };
  };
  const sections = t.sections.map((s) => ({ code: s.code, name: s.name, ...agg(rows.filter((r) => r.section === s.code)) }));
  const chapterIds = [...new Set(rows.map((r) => r.chapter))];
  const chapters = chapterIds
    .map((c) => ({ chapter: c, name: CHAPTER_NAME[c] || c, section: CHAPTER_SECTION[c] || "", ...agg(rows.filter((r) => r.chapter === c)) }))
    .sort((a, b) => (a.accuracy ?? 2) - (b.accuracy ?? 2) || b.total - a.total);
  return { test: t, overall: agg(rows), sections, chapters, rows };
}

export async function history() {
  const tests: TestRow[] = must(await db().from("tests").select("*").eq("status", "submitted").order("submitted_at", { ascending: true }));
  const secs: { test_id: string; section: string; total: number; attempted: number; correct: number; time_ms: number }[] = must(
    await db().from("section_results").select("test_id,section,total,attempted,correct,time_ms"),
  );
  const chs: { test_id: string; section: string; chapter: string; total: number; attempted: number; correct: number; time_ms: number }[] = must(
    await db().from("chapter_results").select("test_id,section,chapter,total,attempted,correct,time_ms"),
  );
  return { tests, secs, chs };
}

export async function bankStats() {
  const left: { section: string; chapter: string; unseen: number }[] = must(await db().from("bank_left").select("*"));
  return left;
}
