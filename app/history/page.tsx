import Link from "next/link";
import { requireSignIn } from "@/lib/auth";
import { history } from "@/lib/tests";
import { CHAPTER_NAME } from "@/lib/chapters";
import TopNav from "@/components/TopNav";

export const dynamic = "force-dynamic";

const pct = (c: number, a: number) => (a ? Math.round((c / a) * 100) + "%" : "–");

export default async function HistoryPage() {
  await requireSignIn();
  const { tests, secs, chs } = await history();
  const score = (id: string, sec?: string) => secs.filter((s) => s.test_id === id && (!sec || s.section === sec)).reduce((a, s) => a + s.correct, 0);
  const att = (id: string) => secs.filter((s) => s.test_id === id).reduce((a, s) => a + s.attempted, 0);
  const fulls = tests.filter((t) => t.kind === "full");

  // Chapter accuracy across every test taken.
  const agg = new Map<string, { section: string; total: number; attempted: number; correct: number; ms: number }>();
  for (const c of chs) {
    const a = agg.get(c.chapter) || { section: c.section, total: 0, attempted: 0, correct: 0, ms: 0 };
    a.total += c.total; a.attempted += c.attempted; a.correct += c.correct; a.ms += c.time_ms;
    agg.set(c.chapter, a);
  }
  const chapters = [...agg.entries()]
    .map(([id, a]) => ({ id, ...a, acc: a.attempted ? a.correct / a.attempted : -1 }))
    .sort((x, y) => x.acc - y.acc);

  const W = 640, H = 220, P = 30;
  const x = (i: number) => P + (fulls.length < 2 ? (W - 2 * P) / 2 : (i * (W - 2 * P)) / (fulls.length - 1));
  const y = (v: number) => H - P - (v / 150) * (H - 2 * P);

  return (
    <>
      <TopNav />
      <main className="wrap">
        <h1>Results</h1>

        <h2>Full mock scores</h2>
        {fulls.length ? (
          <div className="scroll">
            <svg viewBox={`0 0 ${W} ${H}`} className="trend" role="img" aria-label="Full mock score trend against the target of 110">
              {[0, 50, 100, 150].map((v) => (
                <text key={v} x={P - 6} y={y(v) + 4} textAnchor="end" className="axis">{v}</text>
              ))}
              <line x1={P} x2={W - P} y1={y(110)} y2={y(110)} className="target" />
              <text x={W - P} y={y(110) - 6} textAnchor="end" className="axis">Target 110</text>
              <polyline points={fulls.map((t, i) => `${x(i)},${y(score(t.id))}`).join(" ")} className="line" />
              {fulls.map((t, i) => (
                <g key={t.id}>
                  <circle cx={x(i)} cy={y(score(t.id))} r={4} className="dot" />
                  <text x={x(i)} y={y(score(t.id)) - 9} textAnchor="middle" className="axis">{score(t.id)}</text>
                </g>
              ))}
            </svg>
          </div>
        ) : (
          <p className="mut">Your full mock scores will show here.</p>
        )}

        <h2>All tests</h2>
        {tests.length ? (
          <div className="scroll">
            <table className="tbl">
              <thead><tr><th>Date</th><th>Test</th><th>LR</th><th>AR</th><th>QA</th><th>VA</th><th>Total</th><th>Accuracy</th><th></th></tr></thead>
              <tbody>
                {[...tests].reverse().map((t) => {
                  const max = t.sections.reduce((a, s) => a + s.count, 0);
                  const has = (c: string) => t.sections.some((s) => s.code === c);
                  return (
                    <tr key={t.id}>
                      <td>{new Date(t.submitted_at!).toLocaleDateString("en-IN", { day: "numeric", month: "short", timeZone: "Asia/Kolkata" })}</td>
                      <td>{t.title}</td>
                      {["LR", "AR", "QA", "VA"].map((c) => <td key={c}>{has(c) ? score(t.id, c) : ""}</td>)}
                      <td><b>{score(t.id)}</b> / {max}</td>
                      <td>{pct(score(t.id), att(t.id))}</td>
                      <td><Link href={`/test/${t.id}/result`}>Analysis</Link></td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>
        ) : (
          <p className="mut">No tests yet.</p>
        )}

        <h2>Chapters across all tests</h2>
        <p className="mut">Weakest first. Accuracy is correct out of attempted.</p>
        {chapters.length ? (
          <div className="scroll">
            <table className="tbl">
              <thead><tr><th>Chapter</th><th>Section</th><th>Seen</th><th>Attempted</th><th>Correct</th><th>Accuracy</th><th>Avg time</th></tr></thead>
              <tbody>
                {chapters.map((c) => (
                  <tr key={c.id}>
                    <td>{CHAPTER_NAME[c.id] || c.id}</td><td>{c.section}</td><td>{c.total}</td><td>{c.attempted}</td><td>{c.correct}</td>
                    <td>{pct(c.correct, c.attempted)}</td><td>{Math.round(c.ms / 1000 / Math.max(1, c.total))}s</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        ) : (
          <p className="mut">Nothing yet.</p>
        )}
      </main>
    </>
  );
}
