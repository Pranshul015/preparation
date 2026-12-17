-- Read-only login for Claude, so it can analyse your tests without being able to change anything.
-- 1. Replace CHOOSE-A-LONG-PASSWORD below with a long random password (letters and digits only).
-- 2. Run this in the Supabase SQL editor.
create role claude_reader with login password 'CHOOSE-A-LONG-PASSWORD';
grant usage on schema public to claude_reader;
grant select on passages, questions, tests, test_items,
                seen_questions, section_results, chapter_results, bank_left to claude_reader;
alter role claude_reader set default_transaction_read_only = on;
-- RLS is on for every table, so this role also needs a read policy on each:
create policy claude_reader_read on passages   for select to claude_reader using (true);
create policy claude_reader_read on questions  for select to claude_reader using (true);
create policy claude_reader_read on tests      for select to claude_reader using (true);
create policy claude_reader_read on test_items for select to claude_reader using (true);
