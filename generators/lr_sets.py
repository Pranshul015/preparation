"""Logical reasoning arrangement sets: linear, circular, rectangular, floor/day puzzles and complex (two-attribute) puzzles."""
import random
from common import Bank, esc, p, NAMES
from puzzle import Puzzle, ORD, NUMW

COLOURS = ["Red", "Blue", "Green", "Yellow", "Black", "White", "Pink", "Orange"]
CITIES = ["Pune", "Nagpur", "Nashik", "Thane", "Kolhapur", "Aurangabad", "Solapur", "Satara"]
FRUITS = ["Apple", "Mango", "Banana", "Guava", "Grapes", "Papaya", "Cherry", "Kiwi"]
SUBJECTS = ["Maths", "Physics", "History", "English", "Biology", "Economics", "Hindi", "Chemistry"]
JOBS = ["Doctor", "Lawyer", "Engineer", "Teacher", "Banker", "Pilot", "Chef", "Architect"]
CARS = ["Alto", "Swift", "City", "Creta", "Nexon", "Innova", "Verna", "Baleno"]
CAT_SPECS = [
    ("the person who likes {}", COLOURS, "likes", "does not like"),
    ("the person from {}", CITIES, "is from", "is not from"),
    ("the person who likes {}", FRUITS, "likes", "does not like"),
    ("the person who teaches {}", SUBJECTS, "teaches", "does not teach"),
    ("the {}", JOBS, "is a", "is not a"),
    ("the person who owns a {}", CARS, "owns a", "does not own a"),
]


def letters(rng, n):
    pool = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    start = rng.randrange(0, 26 - n)
    if rng.random() < 0.5:
        return pool[start:start + n]
    return sorted(rng.sample(pool, n))


def pick_names(rng, n):
    if rng.random() < 0.6:
        return letters(rng, n)
    return sorted(rng.sample(NAMES, n))


def make_puzzle(rng, kind):
    for _ in range(40):
        if kind == "row":
            n = rng.choice([7, 8])
            cats = []
        elif kind == "circle":
            n = 8
            cats = []
        elif kind == "rect":
            n = 8
            cats = []
        elif kind in ("floor", "day"):
            n = rng.choice([6, 7]) if kind == "day" else 6
            cats = [rng.choice(CAT_SPECS)]
        elif kind == "cplx":
            n = 5
            cats = rng.sample(CAT_SPECS, 2)
            while cats[0][1] is cats[1][1]:
                cats = rng.sample(CAT_SPECS, 2)
        elif kind == "circle_attr":
            n = 6
            cats = [rng.choice(CAT_SPECS)]
        names = pick_names(rng, n)
        cats2 = []
        for lab, vals, verb, neg in cats:
            cats2.append((lab, rng.sample(vals, n), verb, neg))
        pk = {"cplx": "day", "circle_attr": "circle"}.get(kind, kind)
        pz = Puzzle(rng, pk, names, cats2)
        if pz.build(max_clues=16 if cats else 12):
            pz.label_kind = kind
            return pz
    return None


def intro(pz):
    n = pz.n
    names = ", ".join(pz.names[:-1]) + " and " + pz.names[-1]
    if pz.kind == "row":
        s = f"{NUMW[n].capitalize() if n < 8 else 'Eight'} persons, {names}, sit in a straight row, all facing north. They are not necessarily seated in that order."
    elif pz.kind == "circle":
        s = f"{'Eight' if n == 8 else 'Six'} friends, {names}, sit around a circular table, all facing the centre. They are not necessarily seated in that order."
    elif pz.kind == "rect":
        s = (f"Eight persons, {names}, sit around a rectangular table. Four of them sit at the four corners and face the centre; "
             f"the other four sit one in the middle of each side and face away from the centre.")
    elif pz.kind == "floor":
        s = f"Six persons, {names}, live on six different floors of a building. The ground floor is numbered 1 and the top floor is numbered 6. They do not necessarily live in that order."
    else:
        days = pz.DAYS[:n]
        s = f"{'Seven' if n == 7 else 'Six' if n == 6 else 'Five'} persons, {names}, each attend a training session on a different day from {days[0]} to {days[-1]} of the same week."
    phrase = {"likes": "likes a different one of", "is from": "comes from a different city out of", "teaches": "teaches a different subject out of",
              "is a": "has a different profession out of", "owns a": "owns a different car out of"}
    for lab, vals, verb, neg in pz.cats:
        s += f" Each of them {phrase[verb]}: {', '.join(esc(v) for v in vals)}."
    return s


def body(pz):
    clues = "".join(f"<li>{c}</li>" for c in pz.clues)
    return p(intro(pz)) + f"<ul>{clues}</ul>"


def questions(pz, rng):
    n = pz.n
    N = pz.names
    qs = []  # (stem, correct, wrong list, fifth)

    def others(exclude, k=4):
        pool = [x for x in N if x not in exclude]
        rng.shuffle(pool)
        return pool[:k]

    if pz.kind in ("row", "circle", "rect"):
        # k-th to the right / left
        for _ in range(6):
            i = rng.randrange(n)
            k = rng.choice([1, 2, 3])
            side = rng.choice(["right", "left"])
            j = pz.k_right_of(i, k if side == "right" else -k)
            if j is None:
                continue
            where = "immediately" if k == 1 else ORD[k]
            qs.append((f"Who sits {where} to the {side} of {N[i]}?", N[j], others([N[j], N[i]]), None))
        # how many between
        for _ in range(3):
            i, j = rng.sample(range(n), 2)
            if pz.kind == "row":
                b = pz.between(i, j)
                qs.append((f"How many persons sit between {N[i]} and {N[j]}?", str(b), [str(x) for x in range(0, n - 1) if x != b], None))
            else:
                # counted to the right of i
                s_i = pz.seat(i)
                step = 1 if pz.out[s_i] else -1
                k = next(k for k in range(1, n) if pz.k_right_of(i, k) == j)
                b = k - 1
                qs.append((f"How many persons sit between {N[i]} and {N[j]} when counted from the right of {N[i]}?", str(b), [str(x) for x in range(0, n - 1) if x != b], None))
        # odd one out of pairs
        k = rng.choice([1, 2])
        pairs = []
        starts = list(range(n))
        rng.shuffle(starts)
        for i in starts:
            j = pz.k_right_of(i, k)
            if j is not None:
                pairs.append(f"{N[i]}, {N[j]}")
            if len(pairs) == 4:
                break
        odd = None
        for i in starts:
            j = pz.k_right_of(i, k + 1)
            if j is not None and f"{N[i]}, {N[j]}" not in pairs:
                # make sure the odd pair is not related by k in the other direction either
                if pz.k_right_of(j, k) != i and (pz.kind == "row" or pz.k_right_of(i, -k) != j):
                    odd = f"{N[i]}, {N[j]}"
                    break
        if len(pairs) == 4 and odd:
            qs.append(("Four of the following five pairs are alike in a certain way based on their seating positions and so form a group. Which pair does not belong to that group?", odd, pairs, None))
        if pz.kind == "row":
            ends = sorted([N[pz.person_at(0)], N[pz.person_at(n - 1)]])
            wrongs = set()
            while len(wrongs) < 4:
                a, b = sorted(rng.sample(N, 2))
                if [a, b] != ends:
                    wrongs.add(f"{a}, {b}")
            qs.append(("Who sit at the two extreme ends of the row?", f"{ends[0]}, {ends[1]}", list(wrongs), None))
        if pz.kind == "rect":
            corners = [N[pz.person_at(s)] for s in range(0, n, 2)]
            mids = [N[pz.person_at(s)] for s in range(1, n, 2)]
            c = rng.choice(mids)
            qs.append(("Which of the following persons sits at a corner of the table?", rng.choice(corners), mids[:4] if len(mids) >= 4 else mids, None))
            qs.append(("Which of the following persons sits in the middle of a side (facing away from the centre)?", c, corners, None))
        if pz.kind in ("circle", "rect"):
            i = rng.randrange(n)
            if pz.kind == "rect":
                i = pz.person_at(rng.choice([1, 3, 5, 7]))
            j = pz.person_at((pz.seat(i) + n // 2) % n)
            qs.append((f"Who sits opposite {N[i]}?", N[j], others([N[i], N[j]]), None))
        for c, (lab, vals, verb, neg) in enumerate(pz.cats):
            for _ in range(3):
                vi = rng.randrange(n)
                person = next(i for i in range(n) if pz.attr(i, c) == vals[vi])
                l = lab.format(esc(vals[vi]))
                j = pz.k_right_of(person, 1)
                qs.append((f"Who sits immediately to the right of {l}?", N[j], others([N[j], N[person]]), None))
                i = rng.randrange(n)
                v = pz.attr(i, c)
                qs.append((f"Which of the following is true about {N[i]}?", f"{N[i]} {verb} {esc(v)}", [f"{N[i]} {verb} {esc(x)}" for x in vals if x != v], None))
        # true statement
        tr = []
        fl = []
        for _ in range(30):
            i, j = rng.sample(range(n), 2)
            k = rng.choice([1, 2])
            real = pz.k_right_of(i, k)
            txt = f"{N[j]} sits {'immediately' if k == 1 else 'second'} to the right of {N[i]}"
            (tr if real == j else fl).append(txt)
        if tr and len(set(fl)) >= 4:
            qs.append(("Which of the following is true according to the arrangement?", rng.choice(tr), list(dict.fromkeys(fl))[:4], None))

    else:
        unit = "floor" if pz.kind == "floor" else "day"
        def unit_name(k):
            return f"Floor {k + 1}" if pz.kind == "floor" else pz.DAYS[k]
        for _ in range(4):
            i = rng.randrange(n)
            s = pz.seat(i)
            qs.append((f"On which {unit} {'does' if True else ''} {N[i]} {'live' if pz.kind == 'floor' else 'attend the session'}?", unit_name(s), [unit_name(k) for k in range(n) if k != s], None))
        for _ in range(3):
            k = rng.randrange(n)
            who = N[pz.person_at(k)]
            if pz.kind == "floor":
                stem = f"Who lives on floor {k + 1}?"
            else:
                stem = f"Who attends the session on {pz.DAYS[k]}?"
            qs.append((stem, who, others([who]), None))
        for _ in range(3):
            i = rng.randrange(n)
            s = pz.seat(i)
            if s + 1 < n:
                j = pz.person_at(s + 1)
                stem = f"Who lives immediately above {N[i]}?" if pz.kind == "floor" else f"Who attends the session on the day immediately after {N[i]}?"
                qs.append((stem, N[j], others([N[i], N[j]]), None))
        for _ in range(2):
            i, j = rng.sample(range(n), 2)
            b = pz.between(i, j)
            verb = "live between" if pz.kind == "floor" else "attend between"
            qs.append((f"How many persons {verb} {N[i]} and {N[j]}?", str(b), [str(x) for x in range(0, n - 1) if x != b], None))
        for c, (lab, vals, verb, neg) in enumerate(pz.cats):
            for _ in range(3):
                i = rng.randrange(n)
                v = pz.attr(i, c)
                q = f"Which of the following is true about {N[i]}?"
                wrong = [f"{N[i]} {verb} {esc(x)}" for x in vals if x != v]
                rng.shuffle(wrong)
                qs.append((q, f"{N[i]} {verb} {esc(v)}", wrong, None))
            for _ in range(2):
                vi = rng.randrange(n)
                person = next(i for i in range(n) if pz.attr(i, c) == vals[vi])
                l = lab.format(esc(vals[vi]))
                qs.append((f"Who is {l}?" if not l.startswith("the person") else f"Who is {l}?", N[person], others([N[person]]), None))
                s = pz.seat(person)
                if pz.kind == "floor":
                    qs.append((f"On which floor does {l} live?", unit_name(s), [unit_name(k) for k in range(n) if k != s], None))
                else:
                    qs.append((f"On which day does {l} attend the session?", unit_name(s), [unit_name(k) for k in range(n) if k != s], None))
        # pair grouping odd one out (attribute + person)
        if pz.cats:
            c = 0
            pairs = [f"{N[i]} – {esc(pz.attr(i, c))}" for i in range(n)]
            rng.shuffle(pairs)
            i = rng.randrange(n)
            wrongv = rng.choice([x for x in pz.cats[c][1] if x != pz.attr(i, c)])
            odd = f"{N[i]} – {esc(wrongv)}"
            right = [x for x in pairs if not x.startswith(N[i] + " ")][:4]
            if len(right) == 4:
                qs.append(("Which of the following combinations is <b>not</b> correct?", odd, right, None))
    # de-duplicate by stem
    seen = set()
    out = []
    for q in qs:
        if q[0] in seen:
            continue
        seen.add(q[0])
        w = [x for x in dict.fromkeys(q[2]) if x != q[1]]
        if len(w) >= 4:
            out.append((q[0], q[1], w))
    rng.shuffle(out)
    return out


def build(seed=11, plan=None):
    b = Bank("lr_sets", seed)
    rng = b.rng
    plan = plan or {"lr-lin": [("row", 34)], "lr-circ": [("circle", 30), ("circle_attr", 8)], "lr-rect": [("rect", 18)],
                    "lr-puz": [("floor", 22), ("day", 14)], "lr-cplx": [("cplx", 18)]}
    for chapter, kinds in plan.items():
        for kind, count in kinds:
            made = 0
            while made < count:
                pz = make_puzzle(rng, kind)
                if not pz:
                    continue
                qs = questions(pz, rng)
                if len(qs) < 5:
                    continue
                pid = b.passage(chapter, body(pz), title="Directions: Read the information carefully and answer the questions that follow.")
                for k, (stem, correct, wrong) in enumerate(qs[:5]):
                    b.add(chapter, p(stem), correct, wrong, difficulty=3 if kind in ("cplx", "rect") else 2, passage=pid, seq=k + 1)
                made += 1
    b.save()


if __name__ == "__main__":
    build()
