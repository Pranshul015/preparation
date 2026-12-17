"use client";
import { useActionState, useMemo, useState } from "react";
import { newTest } from "./actions";

type Sec = { code: string; name: string; count: number; left: number };
type Ch = { id: string; section: string; name: string; left: number };

function Submit({ pending, label }: { pending: boolean; label: string }) {
  return <button className="primary" disabled={pending}>{pending ? "Building the test…" : label}</button>;
}

export default function NewTestForms({ sections, chapters }: { sections: Sec[]; chapters: Ch[] }) {
  const [fullState, fullAction, fullPending] = useActionState(newTest, null);
  const [secState, secAction, secPending] = useActionState(newTest, null);
  const [topState, topAction, topPending] = useActionState(newTest, null);
  const [topicSec, setTopicSec] = useState("LR");
  const [picked, setPicked] = useState<string[]>([]);
  const [count, setCount] = useState(20);
  const [minutes, setMinutes] = useState(16);
  const shown = useMemo(() => chapters.filter((c) => c.section === topicSec), [chapters, topicSec]);
  const avail = chapters.filter((c) => picked.includes(c.id)).reduce((a, c) => a + c.left, 0);

  return (
    <div className="grid3">
      <form action={fullAction} className="card stack">
        <input type="hidden" name="kind" value="full" />
        <h3>Full mock</h3>
        <p>150 questions, 120 minutes, exactly like CET 2027: LR 60, AR 10, QA 40, VA/RC 40. One timer, move freely between sections, no negative marking.</p>
        {fullState?.error && <p className="err">{fullState.error}</p>}
        <Submit pending={fullPending} label="Build a full mock" />
      </form>

      <form action={secAction} className="card stack">
        <input type="hidden" name="kind" value="sectional" />
        <h3>Sectional test</h3>
        <p>One full section at the real pace of 48 seconds a question.</p>
        <fieldset className="stack">
          <legend className="sr">Section</legend>
          {sections.map((s) => (
            <label key={s.code} className="check">
              <input type="radio" name="section" value={s.code} defaultChecked={s.code === "LR"} />
              {s.name} · {s.count} Qs, {Math.round((s.count * 48) / 60)} min <span className="mut">({s.left} unseen)</span>
            </label>
          ))}
        </fieldset>
        {secState?.error && <p className="err">{secState.error}</p>}
        <Submit pending={secPending} label="Build a sectional" />
      </form>

      <form action={topAction} className="card stack">
        <input type="hidden" name="kind" value="topic" />
        <h3>Topic-wise test</h3>
        <div className="seg">
          {sections.map((s) => (
            <button type="button" key={s.code} className={topicSec === s.code ? "on" : ""} onClick={() => setTopicSec(s.code)}>{s.code}</button>
          ))}
        </div>
        <div className="chlist">
          {shown.map((c) => (
            <label key={c.id} className="check">
              <input
                type="checkbox"
                checked={picked.includes(c.id)}
                onChange={(e) => setPicked((p) => (e.target.checked ? [...p, c.id] : p.filter((x) => x !== c.id)))}
                disabled={!c.left}
              />
              {c.name} <span className="mut">({c.left})</span>
            </label>
          ))}
        </div>
        {picked.map((id) => <input key={id} type="hidden" name="chapter" value={id} />)}
        <div className="row">
          <label>Questions<input type="number" name="count" min={5} max={60} value={count} onChange={(e) => { const n = +e.target.value; setCount(n); setMinutes(Math.max(3, Math.round(n * 0.8))); }} /></label>
          <label>Minutes<input type="number" name="minutes" min={3} max={120} value={minutes} onChange={(e) => setMinutes(+e.target.value)} /></label>
        </div>
        <p className="mut">{picked.length ? `${picked.length} chapter${picked.length > 1 ? "s" : ""} picked, ${avail} unseen questions.` : "Pick one or more chapters (from any section)."}</p>
        {topState?.error && <p className="err">{topState.error}</p>}
        <Submit pending={topPending} label="Build a topic test" />
      </form>
    </div>
  );
}
