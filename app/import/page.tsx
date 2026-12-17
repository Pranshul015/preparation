import { requireSignIn } from "@/lib/auth";
import TopNav from "@/components/TopNav";
import ImportForm from "./ImportForm";
import { CHAPTERS } from "@/lib/chapters";
import LoadBank from "@/components/LoadBank";

// Loading the question bank can take a while.
export const maxDuration = 300;

export default async function ImportPage() {
  await requireSignIn();
  return (
    <>
      <TopNav />
      <main className="wrap">
        <h1>Add your own questions</h1>
        <p>Paste questions in the format below and they join the bank. They are used in mocks and topic tests like any other question, and never shown twice.</p>
        <pre className="sample">{`Chapter: Percentages
Q: A number is increased by 20% and then decreased by 20%. The net change is
A) No change
B) 4% increase
C) 4% decrease
D) 2% decrease
E) 2% increase
Answer: C
---
Chapter: Reading comprehension
Passage: (paste the whole passage here, as many lines as needed)
---
Q: The author's main point is that
A) ...
B) ...
C) ...
D) ...
E) ...
Answer: B
---
End passage`}</pre>
        <p className="mut">Separate questions with a line containing only ---. The Chapter line stays in force until you write another. Questions after a Passage share it until a line that says End passage.</p>
        <ImportForm />
        <h2>Built-in question bank</h2>
        <p className="mut">When Claude adds new questions to the bank, press this after the new version is deployed. Questions you have already seen stay excluded.</p>
        <LoadBank label="Update built-in bank" />
        <details>
          <summary>Chapter names you can use</summary>
          <ul className="cols">{CHAPTERS.map(([id, s, n]) => <li key={id}>{n} <span className="mut">({s})</span></li>)}</ul>
        </details>
      </main>
    </>
  );
}
