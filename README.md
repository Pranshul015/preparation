# CET 2027 mock tests

A private mock test site for MAH MBA CET 2027: the real exam screen, full mocks in the 2027 pattern
(150 questions, 120 minutes, LR 60 / AR 10 / QA 40 / VA 40, no negative marking), sectional tests,
topic-wise tests and results with score, section scores, accuracy and time per question.
A question you have been shown never comes back.

Built with Next.js and Supabase (Postgres). Deployed on Vercel.

## Set it up (about 15 minutes, once)

### 1. Supabase

1. Create a free project at [supabase.com](https://supabase.com) (any region close to you, e.g. Mumbai).
2. Open **SQL Editor → New query**, paste the whole of [`supabase/schema.sql`](supabase/schema.sql) and press **Run**.
3. Open **Project Settings → API Keys** and keep two values handy:
   - the **Project URL** (looks like `https://abcd1234.supabase.co`)
   - the **secret** key (`sb_secret_…`; on older projects it is the `service_role` key). Never share it or put it in the browser.

### 2. Vercel

1. In [Vercel](https://vercel.com), **Add New → Project**, import the `preparation` GitHub repo, keep the defaults.
2. Before deploying, add these **Environment Variables**:

| Name | Value |
| --- | --- |
| `SUPABASE_URL` | the Project URL from Supabase |
| `SUPABASE_SECRET_KEY` | the secret key from Supabase |
| `APP_PASSWORD` | the password you will type to open the site |
| `SESSION_SECRET` | any long random string (keeps you signed in safely) |
| `CANDIDATE_NAME` | the name shown on the exam screen, e.g. `Khushi` |
| `EXPORT_TOKEN` | another long random string (lets Claude read your results, read-only) |

3. Press **Deploy**.

### 3. First visit

Open the site, sign in with `APP_PASSWORD`, and press **Load question bank** (it takes up to a minute).
That's it. Start with a full mock.

## How it works

- **Full mock**: built fresh from questions you have never seen, following the CET 2027 section sizes and a
  typical chapter mix (arrangement and puzzle sets, syllogisms, inequalities, DI sets, RC passages and so on).
- **Sectional**: one section at 48 seconds a question (LR 48 min, AR 8, QA 32, VA 32).
- **Topic-wise**: pick any chapters, number of questions and minutes.
- **Exam screen**: like the CET computer-based test. An option is saved only when you press **Save & Next**
  or **Mark for Review & Next**; jumping away from a question without saving drops the selection, as in the real exam.
  Answers are saved to the server every 15 seconds and when you leave the page; the timer is set by the server,
  so a closed tab does not pause it. When time runs out the test submits itself.
- **Results**: score, section scores, accuracy, time per question (with the 48-second pace line), chapter-wise
  accuracy, and a history page with the full-mock trend against the target of 110. No solutions are shown.
- **Add questions**: paste your own questions in a simple text format; they join the bank.

## The question bank

About 4,000 original questions written for this site in the CET style (`bank/*.json`), tagged with the same
chapter ids as the prep companion page. Most are produced by the scripts in `generators/`, which compute every
answer in code: arrangement puzzles are solved by brute force to make sure exactly one arrangement fits the clues,
syllogisms are checked against every possible Venn diagram, DI answers are computed from the chart data, and
abstract reasoning figures are compared geometrically so that no two options are the same. Verbal ability,
RC and verbal reasoning items are hand-written.

To rebuild the bank after changing a generator: `python3 generators/build_all.py`, deploy, then press
**Update built-in bank** on the *Add questions* page.

## Results export (read-only)

`GET /api/export` with `Authorization: Bearer <EXPORT_TOKEN>` returns finished tests with section and chapter
scores and time per question (never the answers). Claude uses it to update the prep companion page.

## Local development

```
cp .env.example .env.local   # fill in the values
npm install
npm run dev
```
`npm run seed` loads the bank from the command line instead of the button.
