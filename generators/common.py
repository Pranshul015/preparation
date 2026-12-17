"""Shared helpers for building the question bank.

Every generator returns questions as dicts matching the `questions` table, and passages matching `passages`.
Answers are computed by code, never typed by hand, wherever the topic allows it.
"""
import json
import os
import random
import html
import re
import sys

# Some generators collect options in sets, whose order depends on Python's hash seed.
# Fix the seed so every rebuild gives identical questions: past results are scored
# against the stored answer, so a question must never change under the same id.
if os.environ.get("PYTHONHASHSEED") != "0":
    os.environ["PYTHONHASHSEED"] = "0"
    os.execv(sys.executable, [sys.executable] + sys.argv)

BANK = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "bank")
SECTION = {"qa": "QA", "lr": "LR", "ar": "AR", "va": "VA"}


def esc(s):
    return html.escape(str(s), quote=False)


def articles(s):
    """Fix 'a Apple' -> 'an Apple' produced by templates."""
    return re.sub(r"\b([Aa]) ([AEIOU][a-z])", lambda m: m.group(1) + "n " + m.group(2), s)


def p(*paras):
    """Wrap plain-text paragraphs (already escaped or trusted HTML) in <p>."""
    return "".join(f"<p>{x}</p>" for x in paras)


class Bank:
    def __init__(self, name, seed):
        self.name = name
        self.rng = random.Random(seed)
        self.questions = []
        self.passages = []
        self.seen_stems = set()
        self.counter = {}

    def _id(self, chapter):
        self.counter[chapter] = self.counter.get(chapter, 0) + 1
        return f"{chapter}-{self.counter[chapter]:04d}"

    def add(self, chapter, stem, correct, wrong, difficulty=2, passage=None, seq=0, keep_order=False, fifth=None):
        """Add a question. `correct` is the right option, `wrong` a list of distractors (>=4 used).
        Options are shuffled unless keep_order (then `wrong` must already hold all 5 options and `correct` is the index)."""
        if keep_order:
            options = list(wrong)
            answer = correct
        else:
            wrong = [w for w in dict.fromkeys(str(x) for x in wrong) if w != str(correct)]
            if fifth is not None:
                # A fixed last option such as "None of these" / "Cannot be determined".
                opts = [str(correct)] + wrong[:3]
                self.rng.shuffle(opts)
                options = opts + [str(fifth)]
            else:
                opts = [str(correct)] + wrong[:4]
                self.rng.shuffle(opts)
                options = opts
            answer = options.index(str(correct))
        stem = articles(stem)
        options = [articles(o) for o in options]
        if len(options) != 5 or len(set(options)) != 5:
            return None
        key = (stem, tuple(sorted(options)), passage)
        if key in self.seen_stems:
            return None
        self.seen_stems.add(key)
        q = {
            "id": self._id(chapter),
            "section": SECTION[chapter[:2]],
            "chapter": chapter,
            "passage_id": passage,
            "seq": seq,
            "stem": stem,
            "options": options,
            "answer": answer,
            "difficulty": difficulty,
            "source": "claude",
            "active": True,
        }
        self.questions.append(q)
        return q

    def passage(self, chapter, body, title=None):
        body = articles(body)
        pid = "p-" + self._id(chapter)
        self.passages.append({"id": pid, "section": SECTION[chapter[:2]], "chapter": chapter, "title": title, "body": body, "source": "claude"})
        return pid

    def count(self, chapter):
        return sum(1 for q in self.questions if q["chapter"] == chapter)

    def save(self):
        os.makedirs(BANK, exist_ok=True)
        # Drop passages that ended up with fewer than 2 questions.
        used = {}
        for q in self.questions:
            if q["passage_id"]:
                used[q["passage_id"]] = used.get(q["passage_id"], 0) + 1
        bad = {p_["id"] for p_ in self.passages if used.get(p_["id"], 0) < 2}
        self.questions = [q for q in self.questions if q["passage_id"] not in bad]
        self.passages = [p_ for p_ in self.passages if p_["id"] not in bad]
        path = os.path.join(BANK, self.name + ".json")
        with open(path, "w") as f:
            json.dump({"passages": self.passages, "questions": self.questions}, f, ensure_ascii=False, indent=0)
        by = {}
        for q in self.questions:
            by[q["chapter"]] = by.get(q["chapter"], 0) + 1
        print(self.name, len(self.questions), "questions,", len(self.passages), "passages", dict(sorted(by.items())))


def near_numbers(rng, x, n=4, spread=None, integer=True, positive=True):
    """Plausible wrong numeric answers near x."""
    out = set()
    spread = spread or max(1, abs(x) * 0.25)
    tries = 0
    while len(out) < n and tries < 500:
        tries += 1
        d = rng.uniform(-spread, spread)
        v = x + d
        if integer:
            v = int(round(v))
        else:
            v = round(v, 2)
        if v == x or (positive and v <= 0):
            continue
        gap = spread / 6
        if not integer and (abs(v - x) < gap or any(abs(v - o) < gap for o in out)):
            continue
        out.add(v)
    k = 1
    while len(out) < n:
        out.add(x + k if integer else round(x + k * 0.5, 2))
        k += 1
    return list(out)


def fmt_num(v):
    if isinstance(v, float):
        if abs(v - round(v)) < 1e-9:
            return f"{int(round(v)):,}".replace(",", ",")
        return f"{v:,.2f}".rstrip("0").rstrip(".")
    return f"{v:,}"


NAMES = ["Asha", "Bhavin", "Chirag", "Divya", "Esha", "Farhan", "Gauri", "Harsh", "Isha", "Jatin", "Kavya", "Lalit", "Meera",
         "Nikhil", "Ojas", "Pooja", "Qadir", "Riya", "Sameer", "Tanvi", "Uday", "Varun", "Wasim", "Yash", "Zoya"]
