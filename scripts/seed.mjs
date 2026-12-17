// Loads every bank/*.json file into Supabase. Safe to run again: rows are upserted by id.
// Usage: SUPABASE_URL=... SUPABASE_SECRET_KEY=... npm run seed
// (or put both in .env.local and run: node --env-file=.env.local scripts/seed.mjs)
import { readdirSync, readFileSync } from "node:fs";
import { join } from "node:path";
import { createClient } from "@supabase/supabase-js";

const url = process.env.SUPABASE_URL;
const key = process.env.SUPABASE_SECRET_KEY;
if (!url || !key) {
  console.error("Set SUPABASE_URL and SUPABASE_SECRET_KEY first.");
  process.exit(1);
}
const db = createClient(url, key, { auth: { persistSession: false } });
const dir = join(process.cwd(), "bank");
const files = readdirSync(dir).filter((f) => f.endsWith(".json")).sort();

let np = 0, nq = 0;
for (const f of files) {
  const { passages = [], questions = [] } = JSON.parse(readFileSync(join(dir, f), "utf8"));
  for (let i = 0; i < passages.length; i += 200) {
    const { error } = await db.from("passages").upsert(passages.slice(i, i + 200));
    if (error) throw new Error(`${f}: ${error.message}`);
  }
  for (let i = 0; i < questions.length; i += 200) {
    const { error } = await db.from("questions").upsert(questions.slice(i, i + 200));
    if (error) throw new Error(`${f}: ${error.message}`);
  }
  np += passages.length;
  nq += questions.length;
  console.log(`${f}: ${questions.length} questions, ${passages.length} passages`);
}
console.log(`Done: ${nq} questions and ${np} passages loaded.`);
