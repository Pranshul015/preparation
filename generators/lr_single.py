"""Logical reasoning single questions with computed answers."""
import itertools
import math
import string
from common import Bank, esc, p, NAMES, near_numbers

AL = string.ascii_uppercase
FIVE = ["Only conclusion I follows", "Only conclusion II follows", "Either conclusion I or II follows", "Neither conclusion I nor II follows", "Both conclusions I and II follow"]


def balanced(b, chapter, idx, share=0.32):
    """Keep any one answer from dominating a chapter."""
    got = [q["answer"] for q in b.questions if q["chapter"] == chapter]
    return got.count(idx) <= share * len(got) + 2


def five_choice(b, chapter, stem, idx, difficulty=2):
    b.add(chapter, stem, idx, FIVE, difficulty=difficulty, keep_order=True)


# ---------------------------------------------------------------- series
def series(b, n):
    rng = b.rng
    made = 0
    while made < n:
        t = rng.randrange(9)
        if t == 0:  # second difference constant
            a, d, dd = rng.randint(2, 30), rng.randint(1, 9), rng.randint(1, 6)
            seq = [a]
            for i in range(6):
                seq.append(seq[-1] + d + dd * i)
        elif t == 1:  # x*m + c
            a, m, c = rng.randint(1, 9), rng.choice([2, 3]), rng.randint(-3, 5)
            seq = [a]
            for _ in range(6):
                seq.append(seq[-1] * m + c)
        elif t == 2:  # x*1+1, x*2+2, ...
            a = rng.randint(1, 9)
            seq = [a]
            for i in range(1, 7):
                seq.append(seq[-1] * i + i)
        elif t == 3:  # squares/cubes +- k
            k = rng.randint(-3, 3)
            pw = rng.choice([2, 2, 3])
            s0 = rng.randint(2, 8)
            seq = [(s0 + i) ** pw + k for i in range(7)]
        elif t == 4:  # alternate two series
            a, d1, c, d2 = rng.randint(1, 20), rng.randint(2, 7), rng.randint(30, 60), rng.randint(-5, -1)
            seq = []
            for i in range(7):
                seq.append(a + d1 * (i // 2) if i % 2 == 0 else c + d2 * (i // 2))
        elif t == 5:  # fibonacci-like
            a, c = rng.randint(1, 8), rng.randint(1, 8)
            seq = [a, c]
            while len(seq) < 7:
                seq.append(seq[-1] + seq[-2])
        elif t == 6:  # x*k - alternating
            a = rng.randint(2, 12)
            seq = [a]
            for i in range(6):
                seq.append(seq[-1] * 2 - 1 if i % 2 == 0 else seq[-1] + 3)
        elif t == 7:  # divide pattern (reverse of multiply)
            m = rng.choice([2, 3])
            last = rng.randint(2, 9)
            seq = [last * m ** i for i in range(6, -1, -1)]
            if seq[0] > 50000:
                continue
        else:  # primes-based or n^2+n
            s0 = rng.randint(1, 6)
            seq = [(s0 + i) * (s0 + i + 1) for i in range(7)]
        if max(abs(x) for x in seq) > 99999:
            continue
        kind = rng.random()
        if kind < 0.5:
            shown = seq[:6]
            ans = seq[6]
            stem = p("What should come in place of the question mark (?) in the following number series?", "<b>" + ", ".join(map(str, shown)) + ", ?</b>")
        elif kind < 0.8:
            i = rng.randrange(1, 6)
            ans = seq[i]
            shown = [str(x) if j != i else "?" for j, x in enumerate(seq[:7])]
            stem = p("What should come in place of the question mark (?) in the following number series?", "<b>" + ", ".join(shown) + "</b>")
        else:
            i = rng.randrange(1, 7)
            wrong = seq[i] + rng.choice([-1, 1]) * rng.randint(1, max(2, abs(seq[i]) // 10 + 1))
            if wrong in seq:
                continue
            shown = seq[:7]
            shown[i] = wrong
            stem = p("In the following number series one number is wrong. Find the wrong number.", "<b>" + ", ".join(map(str, shown)) + "</b>")
            others = [x for j, x in enumerate(shown) if j != i]
            rng.shuffle(others)
            if b.add("lr-ser", stem, wrong, others[:4], difficulty=2):
                made += 1
            continue
        wr = near_numbers(rng, ans, 4, spread=max(3, abs(ans) * 0.15), positive=False)
        if b.add("lr-ser", stem, ans, wr):
            made += 1
    # letter series
    made = 0
    while made < n // 3:
        start = rng.randrange(26)
        steps = rng.choice([[1, 2, 3, 4, 5, 6], [2, 2, 2, 2, 2, 2], [3, 3, 3, 3, 3, 3], [1, 2, 4, 7, 11, 16], [2, 3, 5, 8, 12, 17], [-1, -2, -3, -4, -5, -6], [5, 4, 3, 2, 1, 0]])
        width = rng.choice([1, 2])
        if width == 1:
            seq = [start]
            for s in steps[:5]:
                seq.append(seq[-1] + s)
            terms = [AL[x % 26] for x in seq]
        else:
            off = rng.choice([1, 2, -1, 3])
            seq = [start]
            for s in steps[:5]:
                seq.append(seq[-1] + s)
            terms = [AL[x % 26] + AL[(x + off) % 26] for x in seq]
        ans = terms[-1]
        stem = p("Which letter group should come next in the series?", "<b>" + ", ".join(terms[:-1]) + ", ?</b>")
        wr = set()
        while len(wr) < 4:
            d = rng.choice([-2, -1, 1, 2, 3])
            if width == 1:
                w = AL[(seq[-1] + d) % 26]
            else:
                w = AL[(seq[-1] + d) % 26] + AL[(seq[-1] + off + rng.choice([0, d])) % 26]
            if w != ans:
                wr.add(w)
        if b.add("lr-ser", stem, ans, list(wr)):
            made += 1


# ---------------------------------------------------------------- odd one out
WORD_GROUPS = {
    "fruits": ["Mango", "Apple", "Guava", "Papaya", "Banana", "Pear", "Plum", "Orange"],
    "vegetables": ["Carrot", "Cabbage", "Spinach", "Radish", "Brinjal", "Cauliflower", "Okra", "Beetroot"],
    "metals": ["Iron", "Copper", "Silver", "Zinc", "Aluminium", "Lead", "Tin", "Gold"],
    "planets": ["Mars", "Venus", "Jupiter", "Saturn", "Mercury", "Neptune", "Uranus"],
    "string instruments": ["Sitar", "Violin", "Guitar", "Veena", "Sarod", "Cello"],
    "units of length": ["Metre", "Inch", "Foot", "Yard", "Mile", "Furlong"],
    "units of weight": ["Kilogram", "Gram", "Pound", "Ounce", "Tonne"],
    "gases": ["Oxygen", "Nitrogen", "Hydrogen", "Helium", "Argon", "Neon"],
    "birds": ["Sparrow", "Crow", "Parrot", "Pigeon", "Eagle", "Peacock", "Owl"],
    "flowers": ["Rose", "Lotus", "Lily", "Jasmine", "Marigold", "Tulip", "Daisy"],
    "currencies": ["Rupee", "Dollar", "Euro", "Yen", "Pound sterling", "Dinar", "Peso"],
    "body organs": ["Heart", "Liver", "Kidney", "Lungs", "Brain", "Pancreas"],
    "colours of the rainbow": ["Violet", "Indigo", "Blue", "Green", "Yellow", "Orange", "Red"],
    "months with 31 days": ["January", "March", "May", "July", "August", "October", "December"],
    "writing tools": ["Pen", "Pencil", "Chalk", "Crayon", "Marker"],
    "footwear": ["Sandal", "Shoe", "Slipper", "Boot", "Sneaker"],
    "furniture": ["Chair", "Table", "Sofa", "Bed", "Cupboard", "Stool"],
    "Indian classical dances": ["Kathak", "Bharatanatyam", "Odissi", "Kuchipudi", "Manipuri", "Kathakali"],
    "sports played with a ball": ["Cricket", "Football", "Hockey", "Tennis", "Volleyball", "Basketball"],
}
CLEAR_PAIRS = [("fruits", "vegetables"), ("metals", "gases"), ("birds", "flowers"), ("string instruments", "furniture"), ("units of length", "units of weight"),
               ("planets", "metals"), ("currencies", "units of length"), ("body organs", "vegetables"), ("writing tools", "footwear"),
               ("Indian classical dances", "sports played with a ball"), ("birds", "metals"), ("flowers", "gases"), ("furniture", "footwear")]


def is_prime(x):
    return x > 1 and all(x % d for d in range(2, int(x ** 0.5) + 1))


def odd(b, n):
    rng = b.rng
    made = 0
    while made < n:
        t = rng.randrange(6)
        if t == 0:
            group = rng.sample([x for x in range(11, 120) if is_prime(x)], 4)
            oddv = rng.choice([x for x in range(11, 120) if not is_prime(x) and x % 2 == 1 and x % 5 != 0])
            stem = p("Find the odd one out.")
        elif t == 1:
            base = rng.sample(range(4, 32), 4)
            group = [x * x for x in base]
            oddv = rng.choice([x * x + rng.choice([-1, 1, 2]) for x in range(5, 30)])
            stem = p("Find the odd number out.")
        elif t == 2:
            k = rng.choice([7, 11, 13, 17])
            group = [k * m for m in rng.sample(range(3, 20), 4)]
            oddv = k * rng.randint(3, 19) + rng.randint(1, k - 1)
            stem = p("Three of the following numbers... rather, four of the five numbers share a property. Find the one that does not.").replace("Three of the following numbers... rather, four", "Four")
        elif t == 3:
            base = rng.sample(range(2, 12), 4)
            group = [x ** 3 for x in base]
            oddv = rng.choice([x ** 3 + rng.choice([-1, 1]) for x in range(3, 12)])
            stem = p("Find the odd number out.")
        elif t == 4:  # letter groups with equal gaps
            gap = rng.randint(1, 4)
            group = []
            for s in rng.sample(range(0, 26 - 2 * gap - 1), 4):
                group.append(AL[s] + AL[s + gap] + AL[s + 2 * gap])
            s = rng.randrange(0, 26 - 2 * gap - 2)
            oddv = AL[s] + AL[s + gap] + AL[s + 2 * gap + rng.choice([1, -1])]
            stem = p("Four of the following five letter groups are alike in a certain way. Find the one that is different.")
        else:
            a, c = rng.choice(CLEAR_PAIRS)
            group = rng.sample(WORD_GROUPS[a], 4)
            oddv = rng.choice(WORD_GROUPS[c])
            if oddv in group:
                continue
            stem = p("Four of the following five are alike in a certain way. Which is the odd one out?")
        if oddv in group:
            continue
        if b.add("lr-odd", stem, oddv, group):
            made += 1


# ---------------------------------------------------------------- analogies
def analogy(b, n):
    rng = b.rng
    made = 0
    funcs = [
        ("x^2", lambda x: x * x), ("x^3", lambda x: x ** 3), ("x^2+1", lambda x: x * x + 1), ("x^2-1", lambda x: x * x - 1),
        ("x^3+x", lambda x: x ** 3 + x), ("2x+3", lambda x: 2 * x + 3), ("x(x+1)", lambda x: x * (x + 1)), ("x^2+x+1", lambda x: x * x + x + 1),
        ("x^3-1", lambda x: x ** 3 - 1), ("(x+1)^2", lambda x: (x + 1) ** 2),
    ]
    while made < n:
        if rng.random() < 0.65:
            name, f = rng.choice(funcs)
            x, y = rng.sample(range(3, 15), 2)
            ans = f(y)
            stem = p("Select the number that completes the analogy.", f"<b>{x} : {f(x)} :: {y} : ?</b>")
            wr = near_numbers(rng, ans, 4, spread=max(3, ans * 0.12))
            if b.add("lr-ana", stem, ans, wr):
                made += 1
        else:
            shift = rng.choice([1, 2, 3, -1, -2])
            def tr(w):
                return "".join(AL[(AL.index(c) + shift) % 26] for c in w)
            def rev(w):
                return w[::-1]
            mode = rng.choice(["shift", "rev", "revshift"])
            f = {"shift": tr, "rev": rev, "revshift": lambda w: rev(tr(w))}[mode]
            w1 = "".join(rng.sample(AL, 4))
            w2 = "".join(rng.sample(AL, 4))
            ans = f(w2)
            stem = p("Select the letter group that completes the analogy.", f"<b>{w1} : {f(w1)} :: {w2} : ?</b>")
            alts = {tr(w2), rev(w2), rev(tr(w2)), "".join(AL[(AL.index(c) + shift + 1) % 26] for c in w2), "".join(AL[(AL.index(c) - shift) % 26] for c in w2), tr(w2)[::-1][1:] + tr(w2)[-1]}
            alts.discard(ans)
            if len(alts) < 4:
                continue
            if b.add("lr-ana", stem, ans, list(alts)):
                made += 1


# ---------------------------------------------------------------- coding-decoding
WORDS = ["MARKET", "SCHOOL", "PLANET", "GARDEN", "BRIDGE", "FOREST", "WINDOW", "CANDLE", "SILVER", "ORANGE", "PENCIL", "ROCKET", "SUMMER", "TRAVEL",
         "MOTHER", "FINGER", "BOTTLE", "CAMERA", "DOCTOR", "FLOWER", "HAMMER", "ISLAND", "JUNGLE", "KITTEN", "LEMONS", "MIRROR", "NATION", "OFFICE",
         "PILLOW", "QUARTZ", "RIBBON", "SECRET", "TEMPLE", "VALLEY", "WALNUT", "YELLOW", "ANSWER", "BUTTER", "CASTLE", "DINNER", "EMPIRE", "FABRIC",
         "GOLDEN", "HUNTER", "INSECT", "JACKET", "KERNEL", "LADDER", "MAGNET", "NEEDLE", "PARROT", "RABBIT", "SHADOW", "TICKET", "UNITED", "VELVET",
         "WINTER", "BASKET", "CIRCLE", "DESERT", "ENERGY", "FRIEND", "GUITAR", "HEALTH", "IMPACT", "LETTER", "MEMORY", "NUMBER", "PEOPLE", "RESULT",
         "STREAM", "THRONE", "VISION", "WEALTH", "PRAISE", "SPRING", "CLIENT", "STRONG", "BRANCH", "CREDIT"]


def coding(b, n):
    rng = b.rng
    made = 0
    rules = ["shift", "shiftalt", "reverse_alpha", "rev_shift", "pairs", "pos_sum", "pos_each"]
    while made < n:
        rule = rng.choice(rules)
        w1, w2 = rng.sample(WORDS, 2)
        k = rng.choice([1, 2, 3, -1, -2])
        if rule == "shift":
            f = lambda w: "".join(AL[(AL.index(c) + k) % 26] for c in w)
        elif rule == "shiftalt":
            f = lambda w: "".join(AL[(AL.index(c) + (k if i % 2 == 0 else -k)) % 26] for i, c in enumerate(w))
        elif rule == "reverse_alpha":
            f = lambda w: "".join(AL[25 - AL.index(c)] for c in w)
        elif rule == "rev_shift":
            f = lambda w: "".join(AL[(AL.index(c) + k) % 26] for c in w[::-1])
        elif rule == "pairs":
            f = lambda w: "".join(w[i + 1] + w[i] for i in range(0, len(w), 2))
        elif rule == "pos_sum":
            f = lambda w: str(sum(AL.index(c) + 1 for c in w))
        else:
            f = lambda w: "-".join(str(AL.index(c) + 1) for c in w[:4]) if False else "".join(str(AL.index(c) + 1) for c in w)
        c1, ans = f(w1), f(w2)
        if rule == "pos_sum" and c1 == ans:
            continue
        if rule in ("pos_sum",):
            wr = [str(x) for x in near_numbers(rng, int(ans), 4, spread=12)]
        elif rule == "pos_each":
            wr = set()
            while len(wr) < 4:
                ww = list(w2)
                i = rng.randrange(len(ww))
                ww[i] = AL[(AL.index(ww[i]) + rng.choice([1, -1, 2])) % 26]
                cand = "".join(str(AL.index(c) + 1) for c in ww)
                if cand != ans:
                    wr.add(cand)
            wr = list(wr)
        else:
            wr = set()
            tries = 0
            while len(wr) < 4 and tries < 100:
                tries += 1
                a = list(ans)
                i, j = rng.sample(range(len(a)), 2)
                choice = rng.random()
                if choice < 0.4:
                    a[i], a[j] = a[j], a[i]
                else:
                    a[i] = AL[(AL.index(a[i]) + rng.choice([1, -1])) % 26] if a[i] in AL else a[i]
                cand = "".join(a)
                if cand != ans:
                    wr.add(cand)
            wr = list(wr)
        stem = p(f"In a certain code language, <b>{w1}</b> is written as <b>{c1}</b>. How is <b>{w2}</b> written in that code?")
        if len(set(wr)) >= 4 and b.add("lr-code", stem, ans, wr):
            made += 1
    # sentence codes
    made = 0
    vocab = ["sky", "is", "blue", "rain", "falls", "green", "grass", "grows", "fast", "birds", "fly", "high", "sun", "rises", "early", "trees", "are", "tall",
             "work", "hard", "always", "good", "people", "win", "time", "flies", "very", "water", "flows", "down"]
    while made < n // 3:
        words = rng.sample(vocab, 6)
        codes = rng.sample(["ka", "pa", "ta", "na", "ra", "ji", "mo", "se", "lu", "de", "zo", "bi", "fu", "go"], 6)
        cmap = dict(zip(words, codes))
        a, bb, c, d, e, f2 = words
        s1 = [a, bb, c]
        s2 = [bb, c, d]
        s3 = [c, e, a]
        sents = [s1, s2, s3]
        # Target: which code means d? s2 - s1 leaves d uniquely.
        target = rng.choice([d, e, c])
        text = []
        for s in sents:
            ws = s[:]
            cs = [cmap[x] for x in s]
            rng.shuffle(cs)
            text.append(f"'{' '.join(ws)}' is written as '{' '.join(cs)}'")
        # verify uniqueness by brute force over all assignments consistent with the statements
        consistent = []
        for perm in itertools.permutations(codes[:5]):
            m = dict(zip(words[:5], perm))
            if all(sorted(m[x] for x in s) == sorted(cmap[x] for x in s) for s in sents):
                consistent.append(m[target])
        if len(set(consistent)) != 1:
            continue
        stem = p("In a certain code language:", "<br>".join(text) + ".", f"What is the code for '<b>{target}</b>'?")
        wr = [x for x in codes[:5] if x != cmap[target]]
        if b.add("lr-code", stem, cmap[target], wr[:3], fifth="Cannot be determined"):
            made += 1


# ---------------------------------------------------------------- coded operations
def coded_ops(b, n):
    rng = b.rng
    made = 0
    ops = ["+", "−", "×", "÷"]
    pyop = {"+": "+", "−": "-", "×": "*", "÷": "/"}
    while made < n:
        perm = rng.sample(ops, 4)
        mapping = dict(zip(ops, perm))  # written symbol -> real operation
        if all(k == v for k, v in mapping.items()):
            continue
        nums = [rng.randint(2, 30) for _ in range(5)]
        sy = [rng.choice(ops) for _ in range(4)]
        real = " ".join(f"{nums[i]} {pyop[mapping[sy[i]]]}" for i in range(4)) + f" {nums[4]}"
        try:
            v = eval(real)
        except ZeroDivisionError:
            continue
        if abs(v - round(v)) > 1e-9 or abs(v) > 2000:
            continue
        v = int(round(v))
        expr = " ".join(f"{nums[i]} {sy[i]}" for i in range(4)) + f" {nums[4]}"
        desc = ", ".join(f"'{k}' means '{mapping[k]}'" for k in ops)
        stem = p(f"If {desc}, then what is the value of:", f"<b>{expr}</b>")
        wr = near_numbers(rng, v, 4, spread=max(4, abs(v) * 0.3), positive=False)
        # include the naive (uncoded) value as a trap when it is an integer
        try:
            naive = eval(" ".join(f"{nums[i]} {pyop[sy[i]]}" for i in range(4)) + f" {nums[4]}")
            if abs(naive - round(naive)) < 1e-9 and int(naive) != v:
                wr = [int(naive)] + wr
        except ZeroDivisionError:
            pass
        if b.add("lr-cop", stem, v, wr):
            made += 1


# ---------------------------------------------------------------- inequalities
REL = [">", "≥", "=", "≤", "<"]


def chain_relation(syms):
    """Relation of first to last over a chain of symbols, or None if undetermined."""
    if all(s in (">", "≥", "=") for s in syms):
        return ">" if ">" in syms else ("≥" if "≥" in syms else "=")
    if all(s in ("<", "≤", "=") for s in syms):
        return "<" if "<" in syms else ("≤" if "≤" in syms else "=")
    return None


FLIP = {">": "<", "<": ">", "≥": "≤", "≤": "≥", "=": "="}


def follows(rel, concl):
    """Does conclusion relation follow from actual definite relation rel (between same ordered pair)?"""
    if rel is None:
        return False
    ok = {">": {">", "≥"}, "≥": {"≥"}, "=": {"=", "≥", "≤"}, "<": {"<", "≤"}, "≤": {"≤"}}
    return concl in ok[rel]


def ent(s):
    return s.replace("<", "&lt;").replace(">", "&gt;")


def inequality(b, n, coded=False):
    rng = b.rng
    made = 0
    letters = list("ABCDEFGHJKLMNPQRSTUVWXYZ")
    while made < n:
        k = rng.choice([5, 6])
        vs = rng.sample(letters, k)
        syms = [rng.choice(REL) for _ in range(k - 1)]
        # make chain readable: split into 2 statements sharing a variable
        cut = rng.randint(2, k - 2)
        st1 = " ".join(x for pair in zip(vs[:cut], syms[:cut - 1] + [""]) for x in pair).strip()
        st2 = " ".join(x for pair in zip(vs[cut - 1:], syms[cut - 1:] + [""]) for x in pair).strip()

        def rel(i, j):
            if i < j:
                return chain_relation(syms[i:j])
            r = chain_relation(syms[j:i])
            return FLIP[r] if r else None

        def far_pair():
            for _ in range(20):
                i, j = rng.sample(range(k), 2)
                if abs(i - j) >= 2:
                    return i, j
            return i, j
        i, j = far_pair()
        # build two conclusions
        def concl_for(i, j):
            r = rel(i, j)
            if r and rng.random() < 0.55:
                c = rng.choice(sorted({">": [">", "≥"], "≥": ["≥"], "=": ["=", "≥", "≤"], "<": ["<", "≤"], "≤": ["≤"]}[r]))
            else:
                c = rng.choice(REL)
            return (i, j, c)
        c1 = concl_for(i, j)
        if rng.random() < 0.25 and rel(i, j) in ("≥", "≤"):
            # either-or pair on the same variables
            r0 = rel(i, j)
            strict = ">" if r0 == "≥" else "<"
            c1 = (i, j, strict)
            c2 = (i, j, "=")
        else:
            a2, b2 = far_pair()
            c2 = concl_for(a2, b2)
        f1 = follows(rel(c1[0], c1[1]), c1[2])
        f2 = follows(rel(c2[0], c2[1]), c2[2])
        either = (not f1 and not f2 and c1[:2] == c2[:2] and rel(c1[0], c1[1]) in ("≥", "≤")
                  and {c1[2], c2[2]} == ({">", "="} if rel(c1[0], c1[1]) == "≥" else {"<", "="}))
        idx = 4 if f1 and f2 else 0 if f1 else 1 if f2 else 2 if either else 3
        code = {">": "@", "≥": "#", "=": "$", "≤": "%", "<": "&"}
        if coded:
            keys = list(code.values())
            rng.shuffle(keys)
            code = dict(zip(REL, keys))
            meaning = {">": "is greater than", "≥": "is either greater than or equal to", "=": "is equal to", "≤": "is either smaller than or equal to", "<": "is smaller than"}
            legend = "<br>".join(f"'P {code[r]} Q' means 'P {meaning[r]} Q'" for r in REL)
            def show(s):
                for r in REL:
                    s = s.replace(f" {r} ", f" {code[r]} ")
                return s
            stmts = f"{show(st1 + ' ')}; {show(st2 + ' ')}".replace(" ;", ";")
            cs = [show(f"{vs[c[0]]} {c[2]} {vs[c[1]]} ") for c in (c1, c2)]
            stem = p("In the following question, the symbols are used with the meanings below.", legend,
                     f"<b>Statements:</b> {stmts.strip()}", f"<b>Conclusions:</b> I. {cs[0].strip()} &nbsp; II. {cs[1].strip()}")
        else:
            st1, st2 = ent(st1), ent(st2)
            stem = p("In the question below, a relationship between different elements is shown in the statements. Study the conclusions based on the statements and choose the correct option.",
                     f"<b>Statements:</b> {st1}; {st2}", f"<b>Conclusions:</b> I. {vs[c1[0]]} {ent(c1[2])} {vs[c1[1]]} &nbsp; II. {vs[c2[0]]} {ent(c2[2])} {vs[c2[1]]}")
        if c1 == c2 or (set(c1[:2]) == set(c2[:2]) and not either):
            continue
        if not balanced(b, "lr-ineq", idx):
            continue
        if b.add("lr-ineq", stem, idx, FIVE, keep_order=True, difficulty=3 if coded else 2):
            made += 1


# ---------------------------------------------------------------- syllogisms (model checking over Venn regions)
TERMS = [["pens", "books", "chairs", "tables"], ["cats", "dogs", "rats", "lions"], ["roses", "lilies", "flowers", "plants"], ["cars", "buses", "trucks", "jeeps"],
         ["doctors", "nurses", "teachers", "clerks"], ["apples", "mangoes", "grapes", "fruits"], ["rings", "chains", "bangles", "coins"],
         ["papers", "files", "folders", "boxes"], ["rivers", "lakes", "ponds", "seas"], ["phones", "laptops", "tablets", "watches"],
         ["kites", "birds", "planes", "clouds"], ["tigers", "bears", "wolves", "foxes"], ["shirts", "trousers", "jackets", "caps"],
         ["stones", "bricks", "walls", "houses"], ["songs", "poems", "stories", "plays"], ["bottles", "glasses", "jars", "mugs"]]


def syl_models(k):
    regions = [r for r in itertools.product([0, 1], repeat=k) if any(r)]
    models = []
    for bits in itertools.product([0, 1], repeat=len(regions)):
        occ = [regions[i] for i, b_ in enumerate(bits) if b_]
        # every term non-empty
        if all(any(r[t] for r in occ) for t in range(k)):
            models.append(occ)
    return models


MODELS = {3: syl_models(3), 4: None}


def holds(occ, kind, a, bb):
    if kind == "all":
        return not any(r[a] and not r[bb] for r in occ)
    if kind == "some":
        return any(r[a] and r[bb] for r in occ)
    if kind == "no":
        return not any(r[a] and r[bb] for r in occ)
    if kind == "somenot":
        return any(r[a] and not r[bb] for r in occ)
    raise ValueError


def sentence(kind, A, B):
    return {"all": f"All {A} are {B}.", "some": f"Some {A} are {B}.", "no": f"No {A} is a {B[:-1] if B.endswith('s') else B}.".replace("No ", "No ") if False else f"No {A} are {B}.",
            "somenot": f"Some {A} are not {B}."}[kind]


POSS = {"all": "All {A} being {B} is a possibility.", "some": "Some {A} being {B} is a possibility.", "no": "No {A} being {B} is a possibility."}


def syllogism(b, n):
    rng = b.rng
    made = 0
    k = 3
    models = MODELS[3]
    kinds = ["all", "some", "no", "somenot"]
    while made < n:
        terms = rng.choice(TERMS)[:]
        rng.shuffle(terms)
        terms = terms[:k]
        # two statements linking terms 0-1 and 1-2 (orientation random)
        st = []
        for (x, y) in [(0, 1), (1, 2)]:
            kd = rng.choice(["all", "all", "some", "no"])
            if rng.random() < 0.5 and kd in ("some", "no"):
                x, y = y, x
            st.append((kd, x, y))
        valid = [m for m in models if all(holds(m, kd, x, y) for kd, x, y in st)]
        if not valid:
            continue

        def concl():
            if rng.random() < 0.3:
                kd = rng.choice(["all", "some", "no"])
                x, y = rng.sample(range(k), 2)
                txt = POSS[kd].format(A=terms[x], B=terms[y])
                ok = any(holds(m, kd, x, y) for m in valid)
                return (("poss", kd, x, y), txt, ok)
            kd = rng.choice(kinds)
            x, y = rng.sample(range(k), 2)
            ok = all(holds(m, kd, x, y) for m in valid)
            return ((kd, x, y), sentence(kd, terms[x], terms[y]), ok)

        c1 = concl()
        if rng.random() < 0.3:
            # complementary pair -> either/or candidates
            kd = rng.choice(["some", "all"])
            x, y = rng.sample(range(k), 2)
            comp = {"some": "no", "all": "somenot"}[kd]
            c1 = ((kd, x, y), sentence(kd, terms[x], terms[y]), all(holds(m, kd, x, y) for m in valid))
            c2 = ((comp, x, y), sentence(comp, terms[x], terms[y]), all(holds(m, comp, x, y) for m in valid))
        else:
            c2 = concl()
        if c1[1] == c2[1]:
            continue
        f1, f2 = c1[2], c2[2]
        either = False
        if not f1 and not f2 and c1[0][0] != "poss" and c2[0][0] != "poss" and c1[0][1:] == c2[0][1:]:
            pair = {c1[0][0], c2[0][0]}
            if pair in ({"some", "no"}, {"all", "somenot"}):
                x, y = c1[0][1], c1[0][2]
                # exactly one is true in every model
                either = all(holds(m, c1[0][0], x, y) != holds(m, c2[0][0], x, y) for m in valid)
        idx = 4 if f1 and f2 else 0 if f1 else 1 if f2 else 2 if either else 3
        stem = p("In the question below are two statements followed by two conclusions. Take the statements to be true even if they seem to be at variance with commonly known facts. Decide which of the conclusions logically follow(s) from the statements.",
                 "<b>Statements:</b><br>" + "<br>".join(sentence(kd, terms[x], terms[y]) for kd, x, y in st),
                 f"<b>Conclusions:</b><br>I. {c1[1]}<br>II. {c2[1]}")
        if not balanced(b, "lr-syl", idx):
            continue
        if b.add("lr-syl", stem, idx, FIVE, keep_order=True, difficulty=2):
            made += 1


# ---------------------------------------------------------------- blood relations
class Fam:
    def __init__(self, rng):
        self.rng = rng
        self.g = {}  # person -> 'M'/'F'
        self.par = {}  # child -> (father, mother)
        self.sp = {}
        names = list(AL)
        rng.shuffle(names)
        self.pool = names

    def new(self, g):
        x = self.pool.pop()
        self.g[x] = g
        return x

    def build(self):
        rng = self.rng
        gf, gm = self.new("M"), self.new("F")
        self.sp[gf], self.sp[gm] = gm, gf
        kids = []
        for _ in range(rng.choice([2, 3])):
            c = self.new(rng.choice("MF"))
            self.par[c] = (gf, gm)
            kids.append(c)
        for c in kids:
            if rng.random() < 0.8:
                s = self.new("F" if self.g[c] == "M" else "M")
                self.sp[c], self.sp[s] = s, c
                f, m = (c, s) if self.g[c] == "M" else (s, c)
                for _ in range(rng.choice([1, 2])):
                    gc = self.new(rng.choice("MF"))
                    self.par[gc] = (f, m)
        return self

    def parents(self, x):
        return self.par.get(x, ())

    def children(self, x):
        return [c for c, ps in self.par.items() if x in ps]

    def sibs(self, x):
        ps = self.parents(x)
        return [y for y, q in self.par.items() if q == ps and y != x] if ps else []

    def rel(self, x, y):
        """x is the ___ of y"""
        gx = self.g[x]
        pick = lambda m, f: m if gx == "M" else f
        if self.sp.get(y) == x:
            return pick("husband", "wife")
        if x in self.parents(y):
            return pick("father", "mother")
        if y in self.parents(x):
            return pick("son", "daughter")
        if x in self.sibs(y):
            return pick("brother", "sister")
        if any(x in self.parents(p_) for p_ in self.parents(y)):
            return pick("grandfather", "grandmother")
        if any(y in self.parents(p_) for p_ in self.parents(x)):
            return pick("grandson", "granddaughter")
        for p_ in self.parents(y):
            if x in self.sibs(p_) or any(self.sp.get(s) == x for s in self.sibs(p_)):
                return pick("uncle", "aunt")
        for p_ in self.parents(x):
            if y in self.sibs(p_) or any(self.sp.get(s) == y for s in self.sibs(p_)):
                return pick("nephew", "niece")
        if y in self.sp and x in self.parents(self.sp[y]):
            return pick("father-in-law", "mother-in-law")
        if x in self.sp and y in self.parents(self.sp[x]):
            return pick("son-in-law", "daughter-in-law")
        if (y in self.sp and x in self.sibs(self.sp[y])) or any(self.sp.get(s) == x for s in self.sibs(y)):
            return pick("brother-in-law", "sister-in-law")
        if any(set(self.parents(p_)) & set(self.parents(q)) and p_ != q for p_ in self.parents(x) for q in self.parents(y)):
            return "cousin"
        return None

    def edges(self, x):
        out = []
        for p_ in self.parents(x):
            out.append(p_)
        out += self.children(x)
        out += self.sibs(x)
        if x in self.sp:
            out.append(self.sp[x])
        return out


ALLREL = ["father", "mother", "son", "daughter", "brother", "sister", "husband", "wife", "grandfather", "grandmother", "grandson", "granddaughter",
          "uncle", "aunt", "nephew", "niece", "father-in-law", "mother-in-law", "son-in-law", "daughter-in-law", "brother-in-law", "sister-in-law", "cousin"]
OPP = {"father": "mother", "mother": "father", "son": "daughter", "daughter": "son", "brother": "sister", "sister": "brother", "husband": "wife", "wife": "husband",
       "uncle": "aunt", "aunt": "uncle", "nephew": "niece", "niece": "nephew", "grandfather": "grandmother", "grandmother": "grandfather", "grandson": "granddaughter",
       "granddaughter": "grandson", "father-in-law": "mother-in-law", "mother-in-law": "father-in-law", "son-in-law": "daughter-in-law", "daughter-in-law": "son-in-law",
       "brother-in-law": "sister-in-law", "sister-in-law": "brother-in-law", "cousin": "cousin"}


def blood(b, n):
    rng = b.rng
    made = 0
    while made < n:
        f = Fam(rng).build()
        people = list(f.g)
        x = rng.choice(people)
        # random path of 2-4 edges
        path = [x]
        for _ in range(rng.choice([2, 3, 3, 4])):
            nxt = [y for y in f.edges(path[-1]) if y not in path]
            if not nxt:
                break
            path.append(rng.choice(nxt))
        if len(path) < 3:
            continue
        y = path[-1]
        r = f.rel(x, y)
        if not r:
            continue
        # statements along the path; x's gender must be clear from the first statement
        sts = [f"{path[i]} is the {f.rel(path[i], path[i + 1])} of {path[i + 1]}" for i in range(len(path) - 1)]
        if any("None" in s for s in sts):
            continue
        # the statements must pin the relation: with sibling edges of unknown-gender people it is still fine
        if rng.random() < 0.3:
            # coded form
            code = {"father": "+", "mother": "−", "brother": "×", "sister": "÷", "son": "@", "daughter": "#", "husband": "$", "wife": "%"}
            usable = all(f.rel(path[i], path[i + 1]) in code for i in range(len(path) - 1))
            if usable:
                legend = "; ".join(f"'P {v} Q' means 'P is the {k} of Q'" for k, v in code.items())
                expr = path[0]
                for i in range(len(path) - 1):
                    expr += f" {code[f.rel(path[i], path[i + 1])]} {path[i + 1]}"
                stem = p(legend + ".", f"If <b>{expr}</b>, how is {x} related to {y}?")
                wr = [z for z in ALLREL if z != r]
                rng.shuffle(wr)
                wr = [OPP[r]] + wr if OPP[r] != r else wr
                if b.add("lr-blood", stem, r.capitalize(), [w.capitalize() for w in wr], difficulty=3):
                    made += 1
                continue
        stem = p(". ".join(sts) + ".", f"How is {x} related to {y}?")
        wr = [z for z in ALLREL if z != r]
        rng.shuffle(wr)
        if OPP[r] != r:
            wr = [OPP[r]] + wr
        if b.add("lr-blood", stem, r.capitalize(), [w.capitalize() for w in wr]):
            made += 1


# ---------------------------------------------------------------- directions
DIRS = ["North", "East", "South", "West"]
VEC = {"North": (0, 1), "East": (1, 0), "South": (0, -1), "West": (-1, 0)}


def direction_name(dx, dy):
    if dx == 0 and dy == 0:
        return "At the starting point"
    if dx == 0:
        return "North" if dy > 0 else "South"
    if dy == 0:
        return "East" if dx > 0 else "West"
    return ("North" if dy > 0 else "South") + "-" + ("East" if dx > 0 else "West")


def directions(b, n):
    rng = b.rng
    made = 0
    while made < n:
        name = rng.choice(NAMES)
        h = rng.randrange(4)
        legs = rng.choice([3, 4, 4, 5])
        x = y = 0
        parts = []
        for i in range(legs):
            d = rng.randint(2, 15)
            if i == 0:
                parts.append(f"{name} walks {d} km towards the {DIRS[h]}")
            else:
                turn = rng.choice(["right", "left"])
                h = (h + (1 if turn == "right" else -1)) % 4
                parts.append(f"turns {turn} and walks {d} km")
            dx, dy = VEC[DIRS[h]]
            x += dx * d
            y += dy * d
        story = ", ".join(parts[:-1]) + ", and then " + parts[-1] + "."
        q = rng.random()
        if q < 0.45:
            dist2 = x * x + y * y
            r = math.isqrt(dist2)
            fmt = lambda v: f"{v} km"
            if r * r == dist2:
                ans = fmt(r)
                wr = [fmt(v) for v in near_numbers(rng, r, 4, spread=max(3, r * 0.4))]
            else:
                ans = f"√{dist2} km"
                wr = [f"√{v} km" for v in near_numbers(rng, dist2, 3, spread=max(10, dist2 * 0.3))] + [f"{abs(x) + abs(y)} km"]
            if dist2 == 0:
                continue
            stem = p(story, f"How far is {name} now from the starting point (shortest distance)?")
            if b.add("lr-dir", stem, ans, wr):
                made += 1
        elif q < 0.8:
            ans = direction_name(x, y)
            if ans == "At the starting point":
                continue
            stem = p(story, f"In which direction is {name} now with respect to the starting point?")
            wr = [d for d in ["North", "South", "East", "West", "North-East", "North-West", "South-East", "South-West"] if d != ans]
            rng.shuffle(wr)
            if b.add("lr-dir", stem, ans, wr):
                made += 1
        else:
            ans = DIRS[h]
            stem = p(story, f"Which direction is {name} facing at the end?")
            wr = [d for d in DIRS if d != ans] + [direction_name(1, 1)]
            if b.add("lr-dir", stem, ans, wr):
                made += 1


# ---------------------------------------------------------------- ranks and ordering
def ranks(b, n):
    rng = b.rng
    made = 0
    while made < n:
        t = rng.randrange(4)
        if t == 0:
            l, r = rng.randint(5, 30), rng.randint(5, 30)
            tot = l + r - 1
            nm = rng.choice(NAMES)
            stem = p(f"In a row of students, {nm} is {l}th from the left end and {r}th from the right end. How many students are there in the row?")
            wr = [tot + 1, tot - 1, tot + 2, l + r]
            if b.add("lr-rank", stem.replace("1th", "1st").replace("2th", "2nd").replace("3th", "3rd").replace("11st", "11th").replace("12nd", "12th").replace("13rd", "13th"), tot, wr):
                made += 1
        elif t == 1:
            tot = rng.randint(30, 60)
            top = rng.randint(5, tot - 5)
            nm = rng.choice(NAMES)
            ans = tot - top + 1
            stem = p(f"In a class of {tot} students, {nm} ranks {top} from the top. What is {nm}'s rank from the bottom?")
            if b.add("lr-rank", stem, ans, [ans - 1, ans + 1, tot - top, top]):
                made += 1
        elif t == 2:
            # interchange
            a_l, b_r = rng.randint(5, 15), rng.randint(5, 15)
            a_new = rng.randint(a_l + 3, a_l + 15)
            # after interchange A takes B's place: A is a_new from left; B's original left pos = a_new; B's right = b_r => total = a_new + b_r - 1
            tot = a_new + b_r - 1
            nA, nB = rng.sample(NAMES, 2)
            stem = p(f"In a row, {nA} is {a_l} from the left end and {nB} is {b_r} from the right end. When they interchange their places, {nA} becomes {a_new} from the left end. How many persons are there in the row?")
            if b.add("lr-rank", stem, tot, [tot + 1, tot - 1, a_l + b_r, a_new + b_r]):
                made += 1
        else:
            # comparisons: total order from clues
            k = 5
            ppl = rng.sample(NAMES, k)
            order = ppl[:]  # tallest first
            rng.shuffle(order)
            pairs = []
            perms = list(itertools.permutations(ppl))
            cands = perms
            tries = 0
            while len(cands) > 1 and tries < 40:
                tries += 1
                i, j = sorted(rng.sample(range(k), 2))
                pr = (order[i], order[j])  # order[i] taller than order[j]
                new = [c for c in cands if c.index(pr[0]) < c.index(pr[1])]
                if len(new) < len(cands):
                    cands = new
                    pairs.append(pr)
            if len(cands) != 1:
                continue
            adj = rng.choice(["taller", "heavier", "older"])
            sup, inf = {"taller": ("tallest", "shortest"), "heavier": ("heaviest", "lightest"), "older": ("oldest", "youngest")}[adj]
            clue = " ".join(f"{a} is {adj} than {c}." for a, c in pairs)
            pos = rng.randrange(k)
            if pos == 0:
                qtxt, ans = f"Who is the {sup}?", order[0]
            elif pos == k - 1:
                qtxt, ans = f"Who is the {inf}?", order[-1]
            else:
                qtxt, ans = f"Who is the {['', 'second', 'third', 'fourth'][pos]} {sup}?", order[pos]
            stem = p(f"Among five friends, {', '.join(ppl[:-1])} and {ppl[-1]}: {clue}", qtxt)
            if b.add("lr-rank", stem, ans, [x for x in ppl if x != ans]):
                made += 1


# ---------------------------------------------------------------- word puzzles
DICT_WORDS = ["Garden", "Garland", "Gargle", "Garment", "Garnish", "Gather", "Gallant", "Galaxy", "Ganges", "Gamble", "Number", "Nurture", "Nuance", "Nucleus",
              "Nuclear", "Nudge", "Nuisance", "Numeral", "Practice", "Prairie", "Praise", "Prank", "Prayer", "Precise", "Predict", "Preface", "Station", "Stamina",
              "Stable", "Stagger", "Stadium", "Stallion", "Stamp", "Standard", "Develop", "Devote", "Devise", "Device", "Devour", "Detail", "Detect", "Deter"]


def word_puzzles(b, n):
    rng = b.rng
    made = 0
    while made < n:
        t = rng.randrange(3)
        if t == 0:
            group = [w for w in DICT_WORDS if w[:2] == rng.choice(DICT_WORDS)[:2]]
            if len(group) < 5:
                continue
            ws = rng.sample(group, 5)
            srt = sorted(ws, key=str.lower)
            k = rng.randrange(5)
            stem = p("If the following words are arranged in the order in which they appear in a dictionary, which word will come " + ["first", "second", "third", "fourth", "last"][k] + "?",
                     "<b>" + ", ".join(ws) + "</b>")
            if b.add("lr-word", stem, srt[k], [w for w in ws if w != srt[k]]):
                made += 1
        elif t == 1:
            w = rng.choice(WORDS)
            cnt = 0
            for i in range(len(w)):
                for j in range(i + 1, len(w)):
                    if abs(AL.index(w[j]) - AL.index(w[i])) == j - i:
                        cnt += 1
            stem = p(f"How many pairs of letters are there in the word <b>{w}</b> which have as many letters between them in the word as in the English alphabet (in either direction)?")
            wr = [x for x in range(0, 7) if x != cnt][:4]
            rng.shuffle(wr)
            if b.add("lr-word", stem, cnt, wr):
                made += 1
        else:
            w = rng.choice(WORDS)
            s = "".join(sorted(w))
            k = rng.randint(2, 4)
            side = rng.choice(["left", "right"])
            ans = s[k - 1] if side == "left" else s[-k]
            stem = p(f"If the letters of the word <b>{w}</b> are arranged in alphabetical order, which letter will be {['', 'first', 'second', 'third', 'fourth'][k]} from the {side}?")
            wr = list(dict.fromkeys([c for c in w if c != ans]))
            if len(wr) < 4:
                continue
            rng.shuffle(wr)
            if b.add("lr-word", stem, ans, wr):
                made += 1


# ---------------------------------------------------------------- input-output
IO_WORDS = ["apple", "zebra", "mango", "river", "candle", "house", "tiger", "orbit", "fruit", "glass", "lemon", "night", "queen", "stone", "train", "water", "eagle",
            "basket", "drum", "jungle"]


def io_steps(items, kind):
    """Each step moves the next item (smallest number / first word alphabetically) to its place from the left.
    An item already in its place costs no step."""
    steps = []
    cur = items[:]
    key = (lambda x: x) if kind == "num" else (lambda x: x.lower())
    placed = 0
    while placed < len(cur) - 1:
        rest = cur[placed:]
        target = min(rest, key=key)
        if cur[placed] == target:
            placed += 1
            continue
        cur.remove(target)
        cur.insert(placed, target)
        placed += 1
        steps.append(cur[:])
    return steps


def input_output(b, n):
    rng = b.rng
    made = 0
    while made < n:
        kind = rng.choice(["num", "word"])
        def make():
            return rng.sample(range(11, 99), 6) if kind == "num" else rng.sample(IO_WORDS, 6)
        ex = make()
        ex_steps = io_steps(ex, kind)
        if len(ex_steps) < 3:
            continue
        qin = make()
        qs = io_steps(qin, kind)
        if len(qs) < 3:
            continue
        fmt = lambda xs: " ".join(map(str, xs))
        illus = f"Input: {fmt(ex)}<br>" + "<br>".join(f"Step {i + 1}: {fmt(s)}" for i, s in enumerate(ex_steps)) + f"<br>Step {len(ex_steps)} is the last step."
        what = rng.choice(["step", "last"])
        if what == "step":
            k = rng.randrange(1, len(qs) + 1)
            ans = fmt(qs[k - 1])
            wr = set()
            for s in qs:
                if fmt(s) != ans:
                    wr.add(fmt(s))
            while len(wr) < 4:
                x = qs[k - 1][:]
                i, j = rng.sample(range(6), 2)
                x[i], x[j] = x[j], x[i]
                if fmt(x) != ans:
                    wr.add(fmt(x))
            stem = p("A word and number arrangement machine rearranges an input line step by step following a fixed rule. Here is an illustration:", illus,
                     f"Following the same rule, for the input <b>{fmt(qin)}</b>, which of the following is Step {k}?")
            if b.add("lr-io", stem, ans, list(wr)):
                made += 1
        else:
            ans = len(qs)
            stem = p("A word and number arrangement machine rearranges an input line step by step following a fixed rule. Here is an illustration:", illus,
                     f"Following the same rule, how many steps are needed to complete the arrangement for the input <b>{fmt(qin)}</b>?")
            wr = [x for x in range(2, 8) if x != ans]
            if b.add("lr-io", stem, ans, wr):
                made += 1


# ---------------------------------------------------------------- venn (numeric)
def venn(b, n):
    rng = b.rng
    made = 0
    while made < n:
        tot = rng.choice([100, 120, 150, 200, 250, 300])
        both = rng.randint(5, tot // 5)
        a_only = rng.randint(10, tot // 3)
        b_only = rng.randint(10, tot // 3)
        neither = tot - both - a_only - b_only
        if neither < 0:
            continue
        A, B = rng.choice([("tea", "coffee"), ("cricket", "football"), ("English newspapers", "Marathi newspapers"), ("Hindi", "French"), ("Netflix", "Prime Video")])
        q = rng.randrange(3)
        if q == 0:
            stem = p(f"In a group of {tot} people, {a_only + both} like {A}, {b_only + both} like {B} and {both} like both. How many people like neither?")
            ans = neither
        elif q == 1:
            stem = p(f"In a group of {tot} people, {a_only + both} like {A}, {b_only + both} like {B} and {neither} like neither. How many like both?")
            ans = both
        else:
            stem = p(f"In a group of {tot} people, {a_only + both} like {A}, {b_only + both} like {B} and {both} like both. How many like only {A}?")
            ans = a_only
        wr = near_numbers(rng, ans, 4, spread=max(4, ans * 0.3), positive=False)
        wr = [w for w in wr if w >= 0] + [ans + both, abs(ans - both) + 1]
        if b.add("lr-venn", stem, ans, wr):
            made += 1


def build(seed=21, scale=1.0):
    b = Bank("lr_single", seed)
    s = lambda k: int(k * scale)
    series(b, s(80))
    odd(b, s(50))
    analogy(b, s(45))
    coding(b, s(90))
    coded_ops(b, s(40))
    inequality(b, s(75))
    inequality(b, s(30), coded=True)
    syllogism(b, s(110))
    blood(b, s(80))
    directions(b, s(80))
    ranks(b, s(55))
    word_puzzles(b, s(35))
    input_output(b, s(50))
    venn(b, s(30))
    b.save()


if __name__ == "__main__":
    build()
