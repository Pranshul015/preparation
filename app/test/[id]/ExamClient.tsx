"use client";
import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { useRouter } from "next/navigation";

type Item = {
  qno: number;
  section: string;
  chosen: number | null;
  marked: boolean;
  visited: boolean;
  timeMs: number;
  stem: string;
  options: string[];
  passageId: string | null;
};
type Props = {
  testId: string;
  title: string;
  candidate: string;
  sections: { code: string; name: string; count: number }[];
  deadline: number;
  serverNow: number;
  items: Item[];
  passages: Record<string, { title: string | null; body: string }>;
};
type Status = "nv" | "na" | "an" | "mr" | "am";

const statusOf = (it: Item): Status =>
  !it.visited ? "nv" : it.marked ? (it.chosen !== null ? "am" : "mr") : it.chosen !== null ? "an" : "na";
const LETTERS = ["A", "B", "C", "D", "E"];
const pad = (n: number) => String(n).padStart(2, "0");
const clock = (ms: number) => {
  const s = Math.max(0, Math.floor(ms / 1000));
  return `${pad(Math.floor(s / 3600))}:${pad(Math.floor((s % 3600) / 60))}:${pad(s % 60)}`;
};

export default function ExamClient(p: Props) {
  const router = useRouter();
  const skew = useMemo(() => p.serverNow - Date.now(), [p.serverNow]);
  const [items, setItems] = useState<Item[]>(p.items);
  const firstOpen = useMemo(() => Math.max(0, p.items.findIndex((i) => !i.visited)), [p.items]);
  const [cur, setCur] = useState(firstOpen);
  const [draft, setDraft] = useState<number | null>(p.items[firstOpen]?.chosen ?? null);
  const [left, setLeft] = useState(p.deadline - (Date.now() + skew));
  const [confirm, setConfirm] = useState(false);
  const [saveErr, setSaveErr] = useState("");
  const [submitting, setSubmitting] = useState(false);
  const dirty = useRef(new Set<number>());
  const itemsRef = useRef(items);
  itemsRef.current = items;
  const curRef = useRef(cur);
  curRef.current = cur;
  const lastTick = useRef(Date.now());
  const finished = useRef(false);

  const it = items[cur];
  const sectionOf = it.section;

  // Mark the question on screen as visited.
  useEffect(() => {
    if (!items[cur].visited) {
      setItems((xs) => xs.map((x, i) => (i === cur ? { ...x, visited: true } : x)));
      dirty.current.add(cur);
    }
  }, [cur, items]);

  const flush = useCallback(async (keepalive = false) => {
    if (!dirty.current.size) return true;
    const idx = [...dirty.current];
    dirty.current.clear();
    const rows = idx.map((i) => {
      const x = itemsRef.current[i];
      return { qno: x.qno, chosen: x.chosen, marked: x.marked, visited: x.visited, timeMs: Math.round(x.timeMs) };
    });
    try {
      const r = await fetch(`/api/tests/${p.testId}/save`, {
        method: "POST",
        headers: { "content-type": "application/json" },
        body: JSON.stringify({ items: rows }),
        keepalive,
      });
      if (!r.ok) throw new Error((await r.json().catch(() => ({}))).error || "Save failed");
      setSaveErr("");
      return true;
    } catch (e) {
      idx.forEach((i) => dirty.current.add(i));
      setSaveErr(e instanceof Error ? e.message : "Save failed");
      return false;
    }
  }, [p.testId]);

  const submit = useCallback(async () => {
    if (finished.current) return;
    finished.current = true;
    setSubmitting(true);
    await flush();
    await fetch(`/api/tests/${p.testId}/submit`, { method: "POST" }).catch(() => null);
    router.replace(`/test/${p.testId}/result`);
  }, [flush, p.testId, router]);

  // Clock: one tick a second adds time to the question on screen; time up submits by itself.
  useEffect(() => {
    const t = setInterval(() => {
      const now = Date.now();
      const dt = Math.min(5000, now - lastTick.current);
      lastTick.current = now;
      if (document.visibilityState === "visible" && !finished.current) {
        const c = curRef.current;
        setItems((xs) => xs.map((x, i) => (i === c ? { ...x, timeMs: x.timeMs + dt } : x)));
        dirty.current.add(c);
      }
      const l = p.deadline - (now + skew);
      setLeft(l);
      if (l <= 0) submit();
    }, 1000);
    return () => clearInterval(t);
  }, [p.deadline, skew, submit]);

  // Save every 15 seconds and when the tab is hidden or closed.
  useEffect(() => {
    const t = setInterval(() => flush(), 15000);
    const onHide = () => document.visibilityState === "hidden" && flush(true);
    const onUnload = () => flush(true);
    document.addEventListener("visibilitychange", onHide);
    window.addEventListener("pagehide", onUnload);
    return () => {
      clearInterval(t);
      document.removeEventListener("visibilitychange", onHide);
      window.removeEventListener("pagehide", onUnload);
    };
  }, [flush]);

  const go = (i: number) => {
    const n = ((i % items.length) + items.length) % items.length;
    setCur(n);
    setDraft(itemsRef.current[n].chosen);
  };
  const update = (patch: Partial<Item>) => {
    setItems((xs) => xs.map((x, i) => (i === cur ? { ...x, ...patch } : x)));
    dirty.current.add(cur);
  };
  const saveNext = () => {
    update({ chosen: draft, marked: false });
    go(cur + 1);
  };
  const markNext = () => {
    update({ chosen: draft, marked: true });
    go(cur + 1);
  };
  const clear = () => {
    setDraft(null);
    update({ chosen: null });
  };

  const secItems = items.map((x, i) => ({ x, i })).filter(({ x }) => x.section === sectionOf);
  const counts = (xs: Item[]) => {
    const c: Record<Status, number> = { nv: 0, na: 0, an: 0, mr: 0, am: 0 };
    xs.forEach((x) => c[statusOf(x)]++);
    return c;
  };
  const secCount = counts(secItems.map((s) => s.x));
  const passage = it.passageId ? p.passages[it.passageId] : null;
  const secName = p.sections.find((s) => s.code === sectionOf)?.name || sectionOf;
  const qInSection = secItems.findIndex((s) => s.i === cur) + 1;
  const lowTime = left < 5 * 60 * 1000;

  return (
    <div className="exam">
      <div className="ex-head">
        <div className="ex-title">MAH-MBA/MMS CET 2027 · {p.title}</div>
        {saveErr && <div className="ex-warn" role="status">Not saved: {saveErr}. Retrying…</div>}
      </div>
      <div className="ex-body">
        <div className="ex-main">
          <div className="ex-bar">
            <div className="ex-tabs" role="tablist">
              {p.sections.map((s) => {
                const first = items.findIndex((x) => x.section === s.code);
                return (
                  <button key={s.code} role="tab" aria-selected={s.code === sectionOf} className={s.code === sectionOf ? "on" : ""} onClick={() => first >= 0 && go(first)}>
                    {s.name}
                  </button>
                );
              })}
            </div>
            <div className={"ex-time" + (lowTime ? " low" : "")} aria-live="off">
              Time Left : <b>{clock(left)}</b>
            </div>
          </div>
          <div className="ex-qhead">
            <span>Question No. {it.qno}</span>
            <span className="mut">{secName} · {qInSection} of {secItems.length} · Marks: +1, −0</span>
          </div>
          <div className={"ex-q" + (passage ? " split" : "")}>
            {passage && (
              <div className="ex-passage">
                {passage.title && <h4>{passage.title}</h4>}
                <div className="content" dangerouslySetInnerHTML={{ __html: passage.body }} />
              </div>
            )}
            <div className="ex-question">
              <div className="content" dangerouslySetInnerHTML={{ __html: it.stem }} />
              <div className="ex-opts" role="radiogroup" aria-label={`Options for question ${it.qno}`}>
                {it.options.map((o, i) => (
                  <label key={i} className={"ex-opt" + (draft === i ? " sel" : "")}>
                    <input type="radio" name={`q${it.qno}`} checked={draft === i} onChange={() => setDraft(i)} />
                    <span className="ex-let">{LETTERS[i]}.</span>
                    <span className="content" dangerouslySetInnerHTML={{ __html: o }} />
                  </label>
                ))}
              </div>
            </div>
          </div>
          <div className="ex-foot">
            <div>
              <button className="ex-btn" onClick={markNext}>Mark for Review &amp; Next</button>
              <button className="ex-btn" onClick={clear}>Clear Response</button>
            </div>
            <div>
              <button className="ex-btn" onClick={() => go(cur - 1)}>&lt;&lt; Back</button>
              <button className="ex-btn blue" onClick={saveNext}>Save &amp; Next</button>
            </div>
          </div>
        </div>

        <aside className="ex-side">
          <div className="ex-cand">
            <div className="ex-photo" aria-hidden>
              <svg viewBox="0 0 40 40"><circle cx="20" cy="14" r="8" fill="#9aa7b4" /><path d="M4 40c2-10 9-14 16-14s14 4 16 14z" fill="#9aa7b4" /></svg>
            </div>
            <div><b>{p.candidate}</b></div>
          </div>
          <div className="ex-legend">
            <div><span className="pal an">{secCount.an}</span> Answered</div>
            <div><span className="pal na">{secCount.na}</span> Not Answered</div>
            <div><span className="pal nv">{secCount.nv}</span> Not Visited</div>
            <div><span className="pal mr">{secCount.mr}</span> Marked for Review</div>
            <div className="wide"><span className="pal am">{secCount.am}</span> Answered &amp; Marked for Review (will be considered for evaluation)</div>
          </div>
          <div className="ex-palhead">{secName}</div>
          <div className="ex-palette">
            <p>Choose a Question</p>
            <div className="grid">
              {secItems.map(({ x, i }) => (
                <button key={x.qno} className={`pal ${statusOf(x)}${i === cur ? " cur" : ""}`} onClick={() => go(i)} aria-label={`Question ${x.qno}`}>
                  {x.qno}
                </button>
              ))}
            </div>
          </div>
          <div className="ex-submit">
            <button className="ex-btn blue" onClick={() => { flush(); setConfirm(true); }}>Submit</button>
          </div>
        </aside>
      </div>

      {confirm && (
        <div className="ex-modal" role="dialog" aria-modal="true" aria-labelledby="sumh">
          <div className="ex-modal-box">
            <h3 id="sumh">Exam Summary</h3>
            <table className="tbl">
              <thead>
                <tr><th>Section</th><th>No. of Questions</th><th>Answered</th><th>Not Answered</th><th>Marked for Review</th><th>Answered &amp; Marked</th><th>Not Visited</th></tr>
              </thead>
              <tbody>
                {p.sections.map((s) => {
                  const c = counts(items.filter((x) => x.section === s.code));
                  return (
                    <tr key={s.code}>
                      <td>{s.name}</td><td>{s.count}</td><td>{c.an}</td><td>{c.na}</td><td>{c.mr}</td><td>{c.am}</td><td>{c.nv}</td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
            <p>Time left: <b>{clock(left)}</b>. Are you sure you want to submit? You cannot change your answers after this.</p>
            <div className="row end">
              <button className="ex-btn" onClick={() => setConfirm(false)} disabled={submitting}>No, go back</button>
              <button className="ex-btn blue" onClick={submit} disabled={submitting}>{submitting ? "Submitting…" : "Yes, submit"}</button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
