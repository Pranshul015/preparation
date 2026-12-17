"use client";
import { useState, useTransition } from "react";
import type { TestRow } from "@/lib/db";

export default function Instructions({ test, candidate, begin }: { test: TestRow; candidate: string; begin: () => Promise<void> }) {
  const [ok, setOk] = useState(false);
  const [pending, start] = useTransition();
  const total = test.sections.reduce((a, s) => a + s.count, 0);
  const mins = Math.round(test.duration_sec / 60);

  return (
    <div className="exam">
      <div className="ex-head">
        <div className="ex-title">MAH-MBA/MMS CET 2027 · {test.title}</div>
      </div>
      <div className="ex-instr">
        <div className="ex-instr-body">
          <h2>General Instructions</h2>
          <p>Please read the instructions carefully.</p>
          <ol>
            <li>Total duration of this test is <b>{mins} minutes</b>. It has <b>{total} questions</b>, each worth 1 mark. There is <b>no negative marking</b>.</li>
            <li>
              Sections:{" "}
              {test.sections.map((s, i) => (
                <span key={s.code}>{i ? ", " : ""}{s.name} ({s.count})</span>
              ))}
              . There is no separate time limit for any section; you can move between sections at any time.
            </li>
            <li>The clock is set at the server. The countdown timer at the top right shows the time left. When it reaches zero the test ends by itself; you do not need to submit.</li>
            <li>No calculator is allowed. Use rough paper.</li>
            <li>
              The Question Palette on the right shows the status of each question:
              <ul className="legend-list">
                <li><span className="pal nv">1</span> You have not visited the question yet.</li>
                <li><span className="pal na">2</span> You have not answered the question.</li>
                <li><span className="pal an">3</span> You have answered the question.</li>
                <li><span className="pal mr">4</span> You have not answered the question, but have marked it for review.</li>
                <li><span className="pal am">5</span> You have answered the question and marked it for review. It <b>will</b> be evaluated.</li>
              </ul>
            </li>
            <li>To answer: click an option, then click <b>Save &amp; Next</b>. <b>An option you click is not saved until you click Save &amp; Next or Mark for Review &amp; Next.</b> If you jump to another question from the palette without saving, your selection is lost, as in the real exam.</li>
            <li>To change an answer, select another option and click Save &amp; Next. To remove an answer, click <b>Clear Response</b>.</li>
            <li>Your answers are saved to the server as you go. If the page closes, open the test again from the home page and continue; the timer keeps running.</li>
          </ol>
          <label className="check agree">
            <input type="checkbox" checked={ok} onChange={(e) => setOk(e.target.checked)} />
            I have read and understood the instructions. I am {candidate}.
          </label>
        </div>
        <div className="ex-instr-foot">
          <button className="ex-btn blue" disabled={!ok || pending} onClick={() => start(() => begin())}>
            {pending ? "Starting…" : "I am ready to begin"}
          </button>
        </div>
      </div>
    </div>
  );
}
