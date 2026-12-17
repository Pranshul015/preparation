-- CET mock test site: database schema.
-- Run once in the Supabase SQL editor (Dashboard > SQL Editor > New query > paste > Run).
-- Safe to re-run: it only creates what is missing.

create extension if not exists pgcrypto;

-- A passage is shared context for a group of questions:
-- an RC passage, a seating/puzzle set, a DI table or chart, a cloze passage.
create table if not exists passages (
  id          text primary key,
  section     text not null check (section in ('LR','AR','QA','VA')),
  chapter     text not null,
  title       text,
  body        text not null,              -- trusted HTML (may contain <table>, <svg>)
  source      text not null default 'claude',
  created_at  timestamptz not null default now()
);

create table if not exists questions (
  id          text primary key,
  section     text not null check (section in ('LR','AR','QA','VA')),
  chapter     text not null,              -- chapter id, same ids as the companion page (qa-pct, lr-circ, ...)
  passage_id  text references passages(id) on delete cascade,
  seq         smallint not null default 0, -- order inside a passage
  stem        text not null,              -- trusted HTML
  options     jsonb not null,             -- array of 5 HTML strings
  answer      smallint not null check (answer between 0 and 4),
  difficulty  smallint not null default 2 check (difficulty between 1 and 3),
  source      text not null default 'claude', -- 'claude', 'import' (pasted on the site) or 'book' (added by Claude via /api/import)
  active      boolean not null default true,
  created_at  timestamptz not null default now()
);
create index if not exists questions_section_chapter on questions(section, chapter) where active;
create index if not exists questions_passage on questions(passage_id);

create table if not exists tests (
  id            uuid primary key default gen_random_uuid(),
  kind          text not null check (kind in ('full','sectional','topic')),
  title         text not null,
  sections      jsonb not null,           -- [{"code":"LR","name":"Logical Reasoning","count":60}, ...]
  duration_sec  integer not null,
  status        text not null default 'ready' check (status in ('ready','in_progress','submitted')),
  created_at    timestamptz not null default now(),
  started_at    timestamptz,
  deadline_at   timestamptz,
  submitted_at  timestamptz,
  synced_at     timestamptz               -- when Claude copied the result to the companion page
);

create table if not exists test_items (
  test_id      uuid not null references tests(id) on delete cascade,
  qno          integer not null,          -- 1-based position in the test
  question_id  text not null references questions(id),
  section      text not null,
  chosen       smallint check (chosen between 0 and 4),
  marked       boolean not null default false,
  visited      boolean not null default false,
  time_ms      integer not null default 0,
  primary key (test_id, qno)
);
create index if not exists test_items_question on test_items(question_id);

-- Questions that have been shown in a started or finished test. These never come back.
create or replace view seen_questions with (security_invoker = true) as
  select distinct ti.question_id
  from test_items ti join tests t on t.id = ti.test_id
  where t.status <> 'ready';

-- One row per finished test and section, for analysis.
create or replace view section_results with (security_invoker = true) as
  select t.id as test_id, t.kind, t.title, t.submitted_at, ti.section,
         count(*)                                             as total,
         count(ti.chosen)                                     as attempted,
         count(*) filter (where ti.chosen = q.answer)         as correct,
         count(*) filter (where ti.chosen is not null and ti.chosen <> q.answer) as wrong,
         sum(ti.time_ms)                                      as time_ms
  from tests t
  join test_items ti on ti.test_id = t.id
  join questions q on q.id = ti.question_id
  where t.status = 'submitted'
  group by t.id, t.kind, t.title, t.submitted_at, ti.section;

-- One row per finished test and chapter.
create or replace view chapter_results with (security_invoker = true) as
  select t.id as test_id, t.submitted_at, q.section, q.chapter,
         count(*)                                             as total,
         count(ti.chosen)                                     as attempted,
         count(*) filter (where ti.chosen = q.answer)         as correct,
         sum(ti.time_ms)                                      as time_ms
  from tests t
  join test_items ti on ti.test_id = t.id
  join questions q on q.id = ti.question_id
  where t.status = 'submitted'
  group by t.id, t.submitted_at, q.section, q.chapter;

-- Unseen questions left per chapter.
create or replace view bank_left with (security_invoker = true) as
  select q.section, q.chapter, count(*) as unseen
  from questions q
  where q.active and q.id not in (select question_id from seen_questions)
  group by q.section, q.chapter;

-- Only the server (secret key) may read or write. No public access.
alter table passages   enable row level security;
alter table questions  enable row level security;
alter table tests      enable row level security;
alter table test_items enable row level security;

-- Belt and braces: the public API roles get nothing.
revoke all on passages, questions, tests, test_items from anon, authenticated;
revoke all on seen_questions, section_results, chapter_results, bank_left from anon, authenticated;

-- The app picks random unseen questions through this function.
create or replace function pick_unseen(p_section text, p_chapters text[], p_limit int)
returns setof questions language sql stable as $$
  select q.* from questions q
  where q.active and q.passage_id is null and q.section = p_section
    and (p_chapters is null or q.chapter = any(p_chapters))
    and q.id not in (select question_id from seen_questions)
  order by random() limit p_limit
$$;

-- Passages whose questions are all unseen, in random order, with their question counts.
create or replace function pick_unseen_passages(p_section text, p_chapters text[], p_limit int)
returns table(passage_id text, chapter text, n int) language sql stable as $$
  select p.id, p.chapter, count(q.id)::int
  from passages p join questions q on q.passage_id = p.id and q.active
  where p.section = p_section
    and (p_chapters is null or p.chapter = any(p_chapters))
    and not exists (select 1 from seen_questions s join questions q2 on q2.id = s.question_id where q2.passage_id = p.id)
  group by p.id, p.chapter
  order by random() limit p_limit
$$;
revoke all on function pick_unseen(text,text[],int), pick_unseen_passages(text,text[],int) from public, anon, authenticated;

-- Saves many answers in one call: p_rows = [{"qno":1,"chosen":2,"marked":false,"visited":true,"timeMs":12000}, ...]
create or replace function save_items(p_test uuid, p_rows jsonb)
returns void language sql as $$
  update test_items ti set
    chosen  = (r->>'chosen')::smallint,
    marked  = coalesce((r->>'marked')::boolean, false),
    visited = coalesce((r->>'visited')::boolean, false),
    time_ms = least(greatest(coalesce((r->>'timeMs')::numeric, 0), 0), 3600000)::int
  from jsonb_array_elements(p_rows) r
  where ti.test_id = p_test and ti.qno = (r->>'qno')::int
$$;
revoke all on function save_items(uuid, jsonb) from public, anon, authenticated;
