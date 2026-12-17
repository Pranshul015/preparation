import Link from "next/link";
import { requireSignIn } from "@/lib/auth";
import { activeTest, bankStats, closeExpired, history } from "@/lib/tests";
import { CHAPTERS, SECTIONS } from "@/lib/chapters";
import TopNav from "@/components/TopNav";
import NewTestForms from "./NewTestForms";
import LoadBank from "@/components/LoadBank";
import { bankSize } from "@/lib/bank";

export const dynamic = "force-dynamic";
// Loading the question bank can take a while on the first run.
export const maxDuration = 300;

export default async function Home() {
  await requireSignIn();
  await closeExpired();
  const [active, left, hist, size] = await Promise.all([activeTest(), bankStats(), history(), bankSize()]);
  const leftBy: Record<string, number> = {};
  const leftSec: Record<string, number> = {};
  for (const r of left) {
    leftBy[r.chapter] = r.unseen;
    leftSec[r.section] = (leftSec[r.section] || 0) + r.unseen;
  }
  const scoreOf = (id: string) => hist.secs.filter((s) => s.test_id === id).reduce((a, s) => a + s.correct, 0);
  const recent = hist.tests.slice(-5).reverse();
  const fullsLeft = Math.min(...SECTIONS.map((s) => Math.floor((leftSec[s.code] || 0) / s.count)));

  return (
    <>
      <TopNav />
      <main className="wrap">
        {active && (
          <section className="card banner">
            <div>
              <b>{active.title}</b> is {active.status === "in_progress" ? "in progress" : "ready to start"}.
            </div>
            <Link className="button primary" href={`/test/${active.id}`}>{active.status === "in_progress" ? "Resume" : "Open"}</Link>
          </section>
        )}

        {size === 0 && (
          <section className="card stack" style={{ marginTop: 20 }}>
            <h2 style={{ margin: 0 }}>One-time setup: load the question bank</h2>
            <p>The database is empty. Load the built-in bank of about 4,000 questions to start taking tests.</p>
            <LoadBank label="Load question bank" />
          </section>
        )}

        <h1>Start a test</h1>
        <p className="mut">
          Every test uses only questions you have never been shown. The bank has enough unseen questions for about <b>{fullsLeft}</b> more full mocks.
        </p>
        <NewTestForms
          sections={SECTIONS.map((s) => ({ ...s, left: leftSec[s.code] || 0 }))}
          chapters={CHAPTERS.map(([id, section, name]) => ({ id, section, name, left: leftBy[id] || 0 }))}
        />

        <h2>Recent results</h2>
        {recent.length ? (
          <table className="tbl">
            <thead><tr><th>Date</th><th>Test</th><th>Score</th><th></th></tr></thead>
            <tbody>
              {recent.map((t) => {
                const max = t.sections.reduce((a, s) => a + s.count, 0);
                return (
                  <tr key={t.id}>
                    <td>{new Date(t.submitted_at!).toLocaleDateString("en-IN", { day: "numeric", month: "short", timeZone: "Asia/Kolkata" })}</td>
                    <td>{t.title}</td>
                    <td><b>{scoreOf(t.id)}</b> / {max}</td>
                    <td><Link href={`/test/${t.id}/result`}>Analysis</Link></td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        ) : (
          <p className="mut">No tests taken yet.</p>
        )}
      </main>
    </>
  );
}
