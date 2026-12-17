"use server";
import { redirect } from "next/navigation";
import { endSession, passwordOk, requireSignIn, startSession } from "@/lib/auth";
import { createTest, startTest, submitTest } from "@/lib/tests";
import { CHAPTER_SECTION, type Section } from "@/lib/chapters";
import { loadBank } from "@/lib/bank";

export async function login(_: unknown, form: FormData) {
  if (!passwordOk(String(form.get("password") || ""))) return { error: "That password is not right." };
  await startSession();
  redirect("/");
}

export async function logout() {
  await endSession();
  redirect("/login");
}

export async function newTest(_: unknown, form: FormData) {
  await requireSignIn();
  const kind = String(form.get("kind"));
  let id: string;
  try {
    if (kind === "full") id = (await createTest({ kind: "full" })).id;
    else if (kind === "sectional") {
      const section = String(form.get("section")) as Section;
      if (!["LR", "AR", "QA", "VA"].includes(section)) return { error: "Pick a section." };
      id = (await createTest({ kind: "sectional", section })).id;
    } else {
      const chapters = form.getAll("chapter").map(String).filter((c) => CHAPTER_SECTION[c]);
      if (!chapters.length) return { error: "Pick at least one chapter." };
      const count = Math.min(60, Math.max(5, Number(form.get("count")) || 20));
      const minutes = Math.min(120, Math.max(3, Number(form.get("minutes")) || Math.round(count * 0.8)));
      id = (await createTest({ kind: "topic", chapters, count, minutes })).id;
    }
  } catch (e) {
    return { error: e instanceof Error ? e.message : "Could not build the test." };
  }
  redirect(`/test/${id}`);
}

export async function beginTest(id: string) {
  await requireSignIn();
  await startTest(id);
  redirect(`/test/${id}`);
}

export async function finishTest(id: string) {
  await requireSignIn();
  await submitTest(id);
  redirect(`/test/${id}/result`);
}

export async function loadQuestionBank(_: unknown) {
  await requireSignIn();
  try {
    const r = await loadBank();
    return { ok: true, message: `Loaded ${r.questions} questions and ${r.passages} passages.` };
  } catch (e) {
    return { ok: false, message: e instanceof Error ? e.message : "Could not load the bank." };
  }
}
