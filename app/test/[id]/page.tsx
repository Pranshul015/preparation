import { notFound, redirect } from "next/navigation";
import { requireSignIn } from "@/lib/auth";
import { examPayload, getTest, submitTest } from "@/lib/tests";
import { beginTest } from "@/app/actions";
import ExamClient from "./ExamClient";
import Instructions from "./Instructions";

export const dynamic = "force-dynamic";

export default async function TestPage({ params }: { params: Promise<{ id: string }> }) {
  await requireSignIn();
  const { id } = await params;
  if (!/^[0-9a-f-]{36}$/.test(id)) notFound();
  const test = await getTest(id);
  if (!test) notFound();
  if (test.status === "submitted") redirect(`/test/${id}/result`);

  const candidate = process.env.CANDIDATE_NAME || "Candidate";

  if (test.status === "ready") {
    return <Instructions test={test} candidate={candidate} begin={beginTest.bind(null, id)} />;
  }

  if (test.deadline_at && Date.now() > new Date(test.deadline_at).getTime() + 60_000) {
    await submitTest(id);
    redirect(`/test/${id}/result`);
  }

  const payload = await examPayload(id);
  return (
    <ExamClient
      testId={id}
      title={test.title}
      candidate={candidate}
      sections={test.sections}
      deadline={new Date(test.deadline_at!).getTime()}
      serverNow={Date.now()}
      items={payload.items}
      passages={payload.passages}
    />
  );
}
