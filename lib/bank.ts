import "server-only";
import { readdir, readFile } from "node:fs/promises";
import path from "node:path";
import { db, must } from "./db";

// Loads the built-in question bank (bank/*.json, shipped with the site) into the database.
// Upserts by id, so running it again only adds new questions and updates edited ones.
export async function loadBank() {
  const dir = path.join(process.cwd(), "bank");
  const files = (await readdir(dir)).filter((f) => f.endsWith(".json")).sort();
  let nq = 0;
  let np = 0;
  for (const f of files) {
    const { passages = [], questions = [] } = JSON.parse(await readFile(path.join(dir, f), "utf8"));
    for (let i = 0; i < passages.length; i += 200) must(await db().from("passages").upsert(passages.slice(i, i + 200)));
    for (let i = 0; i < questions.length; i += 250) must(await db().from("questions").upsert(questions.slice(i, i + 250)));
    nq += questions.length;
    np += passages.length;
  }
  return { questions: nq, passages: np };
}

export async function bankSize() {
  const r = await db().from("questions").select("id", { count: "exact", head: true });
  if (r.error) throw new Error(r.error.message);
  return r.count || 0;
}
