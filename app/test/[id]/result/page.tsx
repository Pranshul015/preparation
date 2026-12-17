import Link from "next/link";
import { notFound, redirect } from "next/navigation";
import { requireSignIn } from "@/lib/auth";
import { testResult } from "@/lib/tests";
import TopNav from "@/components/TopNav";

export const dynamic = "force-dynamic";

const pct = (x: number | null) => (x === null ? "–" : Math.round(x * 100) + "%");
const secs = (ms: number) => {
  const s = Math.round(ms / 1000);
  return s >= 60 ? `${Math.floor(s / 60)}m ${s % 60}s` : `${s}s`;
};

export default async function ResultPage({ params }: { params: Promise<{ id: string }> }) {
  await requireSignIn();
  const { id } = await params;
  if (!/^[0-9a-f-]{36}$/.test(id)) notFound();
  const r = await testResult(id);
  if (!r) notFound();
  if (r.test.status !== "submitted") redirect(`/test/${id}`);
  const { test, overall, sections, chapters, rows } = r;
  const usedMs = test.started_at && test.submitted_at ? new Date(test.submitted_at).getTime() - new Date(test.started_at).getTime() : overall.timeMs;
  const maxMs = Math.max(72_000, ...rows.map((x) => x.timeMs));
  const paceMs = 48_000;

  return (
    <>
      <TopNav />
      <main className="wrap">
        <p className="mut">
          {test.title} · {new Date(test.submitted_at!).toLocaleString("en-IN", { dateStyle: "medium", timeStyle: "short", timeZone: "Asia/Kolkata" })}
        </p>
        <div className="scorehead">
          <div className="bigscore">
            {overall.correct}
            <small>/ {overall.total}</small>
          </div>
          <div className="kpis">
            <div><b>{overall.attempted}</b><span>attempted</span></div>
            <div><b>{pct(overall.accuracy)}</b><span>accuracy</span></div>
            <div><b>{overall.wrong}</b><span>wrong</span></div>
            <div><b>{secs(overall.avgMs)}</b><span>avg time per question</span></div>
            <div><b>{secs(usedMs)}</b><span>of {Math.round(test.duration_sec / 60)}m used</span></div>
          </div>
        </div>

        <h2>Section scores</h2>
        <div className="scroll">
          <table className="tbl">
            <thead>
              <tr><th>Section</th><th>Score</th><th>Attempted</th><th>Correct</th><th>Wrong</th><th>Skipped</th><th>Accuracy</th><th>Time spent</th><th>Avg / question</th></tr>
            </thead>
            <tbody>
              {sections.map((s) => (
                <tr key={s.code}>
                  <td>{s.name}</td>
                  <td><b>{s.correct}</b> / {s.total}</td>
                  <td>{s.attempted}</td>
                  <td>{s.correct}</td>
                  <td>{s.wrong}</td>
                  <td>{s.skipped}</td>
                  <td>{pct(s.accuracy)}</td>
                  <td>{secs(s.timeMs)}</td>
                  <td>{secs(s.avgMs)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>

        <h2>Time per question</h2>
        <p className="mut">Each bar is one question. The dashed line is the exam pace of 48 seconds a question.</p>
        {sections.map((s) => {
          const rs = rows.filter((x) => x.section === s.code);
          const w = Math.max(rs.length * 14, 200);
          const h = 140;
          const y = (ms: number) => h - 18 - (ms / maxMs) * (h - 30);
          return (
            <div key={s.code} className="tq">
              <h3>{s.name}</h3>
              <div className="scroll">
                <svg width={w} height={h} role="img" aria-label={`Time per question in ${s.name}`}>
                  {rs.map((x, i) => (
                    <g key={x.qno}>
                      <title>{`Q${x.qno}: ${secs(x.timeMs)}, ${x.status}`}</title>
                      <rect x={i * 14 + 2} y={y(x.timeMs)} width={10} height={Math.max(1, h - 18 - y(x.timeMs))} className={"bar " + x.status} rx={1} />
                    </g>
                  ))}
                  {<line x1={0} x2={w} y1={y(paceMs)} y2={y(paceMs)} className="pace" />}
                  <text x={2} y={h - 4} className="axis">Q{rs[0]?.qno}</text>
                  <text x={w - 2} y={h - 4} textAnchor="end" className="axis">Q{rs[rs.length - 1]?.qno}</text>
                </svg>
              </div>
            </div>
          );
        })}
        <div className="legend-inline">
          <span><i className="bar correct" /> Correct</span>
          <span><i className="bar wrong" /> Wrong</span>
          <span><i className="bar skipped" /> Not answered</span>
        </div>

        <h2>By chapter</h2>
        <p className="mut">Weakest first. Chapters you did not attempt are at the end.</p>
        <div className="scroll">
          <table className="tbl">
            <thead><tr><th>Chapter</th><th>Section</th><th>Questions</th><th>Attempted</th><th>Correct</th><th>Accuracy</th><th>Avg time</th></tr></thead>
            <tbody>
              {chapters.map((c) => (
                <tr key={c.chapter}>
                  <td>{c.name}</td><td>{c.section}</td><td>{c.total}</td><td>{c.attempted}</td><td>{c.correct}</td><td>{pct(c.accuracy)}</td><td>{secs(c.avgMs)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>

        <h2>Every question</h2>
        <div className="qgrid">
          {rows.map((x) => (
            <div key={x.qno} className={"qcell " + x.status} title={`${x.chapter}`}>
              <b>{x.qno}</b>
              <span>{secs(x.timeMs)}</span>
            </div>
          ))}
        </div>
        <p><Link href="/">Back to tests</Link></p>
      </main>
    </>
  );
}
