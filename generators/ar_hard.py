"""Harder abstract reasoning, closer to (or above) the CET level.

Every question has several rules working at once, and every wrong option differs from the answer in one
detail only, so options cannot be ruled out at a glance. Answers are still computed and checked by geometry.
"""
from ar import El, Fig, OUTER, ROT90, ROT180, ROT270, MIRX, MIRY, mul, row
from common import p

ASYM = ["arrow", "ell", "flag", "tri"]
PLAIN = ["sq", "circ", "pent", "hex", "star", "plus", "tri"]
SIDES = {"tri": 3, "sq": 4, "pent": 5, "hex": 6, "flag": 5, "ell": 6, "arrow": 7}
QSTEM = "<div style='width:70px;height:70px;border:1.2px solid #333;display:flex;align-items:center;justify-content:center;font-size:30px;background:#fff'>?</div>"


def pick_distinct(ans, cands, k=4):
    keys = {ans.key()}
    out = []
    for c in cands:
        if c.key() not in keys:
            keys.add(c.key())
            out.append(c)
    return out[:k] if len(out) >= k else None


def put(b, chapter, stem, ans, wrongs, diff):
    allo = [ans] + wrongs
    b.rng.shuffle(allo)
    idx = allo.index(ans)
    return b.add(chapter, stem, idx, [f.svg(str(i + 1), 72) for i, f in enumerate(allo)], keep_order=True, difficulty=diff)


# ---------- 1. Series with three or four independent rules ----------
def series_hard(b, n):
    rng = b.rng
    made = 0
    while made < n:
        k = rng.choice([3, 3, 4])
        specs = []
        start = rng.sample(range(8), k)
        for i in range(k):
            shape = rng.choice(ASYM) if i < 2 else rng.choice(PLAIN + ASYM)
            mv = rng.choice([0, 1, -1, 2, -2, 3, "inc", "-inc"])
            rot = rng.choice([0, 45, 90, -90, -45, 135, "inc45", "inc90"]) if shape in ASYM else 0
            fill = rng.choice(["keep", "alt", "alt2"])
            cyc = None
            if shape not in ASYM and rng.random() < 0.5:
                cyc = rng.sample(["sq", "pent", "hex", "circ", "star", "plus"], 3)
            specs.append(dict(shape=shape, p0=start[i], mv=mv, rot=rot, r0=rng.choice([0, 90, 180, 270]), f0=rng.random() < 0.5, fill=fill, cyc=cyc))
        if sum(1 for s in specs if s["mv"] != 0) < 2:
            continue

        def state(s, t):
            mv = s["mv"]
            if mv == "inc":
                off = t * (t + 1) // 2
            elif mv == "-inc":
                off = -t * (t + 1) // 2
            else:
                off = mv * t
            r = s["rot"]
            if r == "inc45":
                ang = 45 * t * (t + 1) // 2
            elif r == "inc90":
                ang = 90 * t * (t + 1) // 2
            else:
                ang = r * t
            f = s["f0"] if s["fill"] == "keep" else (s["f0"] ^ (t % 2 == 1) if s["fill"] == "alt" else s["f0"] ^ ((t // 2) % 2 == 1))
            shape = s["cyc"][t % 3] if s["cyc"] else s["shape"]
            return dict(pos=(s["p0"] + off) % 8, rot=(s["r0"] + ang) % 360, fill=f, shape=shape)

        def fig(sts):
            return Fig([El(st["shape"], OUTER[st["pos"]], size=8, rot=st["rot"], fill=st["fill"]) for st in sts])

        states = [[state(s, t) for s in specs] for t in range(7)]
        if any(len({st["pos"] for st in sts}) < k for sts in states):
            continue  # two elements on one spot
        seq = [fig(states[t]) for t in range(5)]
        if len({f.key() for f in seq}) < 5:
            continue
        ans_st = states[5]
        ans = fig(ans_st)
        cands = []
        for i, s in enumerate(specs):
            for alt in (states[4][i], states[6][i]):
                for attr in ("pos", "rot", "fill", "shape"):
                    w = [dict(x) for x in ans_st]
                    w[i][attr] = alt[attr]
                    if len({x["pos"] for x in w}) == k:
                        cands.append(fig(w))
            w = [dict(x) for x in ans_st]
            w[i]["fill"] = not w[i]["fill"]
            cands.append(fig(w))
            if s["shape"] in ASYM:
                w = [dict(x) for x in ans_st]
                w[i]["rot"] = (w[i]["rot"] + rng.choice([90, 180, 270])) % 360
                cands.append(fig(w))
        rng.shuffle(cands)
        wr = pick_distinct(ans, cands)
        if not wr:
            continue
        stem = p("Which answer figure will continue the series of problem figures? (Each element follows its own rule.)",
                 "<b>Problem figures</b>" + row(seq, ["1", "2", "3", "4", "5"]))
        if put(b, "ar-ser", stem, ans, wr, 4):
            made += 1


# ---------- 2. 3x3 matrix ----------
def matrix(b, n):
    rng = b.rng
    made = 0
    while made < n:
        row_shapes = rng.sample(["tri", "sq", "pent", "hex", "star", "plus"], 3)
        mover_start = rng.randrange(8)
        mstep = rng.choice([1, 2, -1, -2, 3])
        rshift = rng.choice([1, 2, 3, 5])  # rows start further along the path
        pointer = rng.choice(ASYM)
        a = rng.choice([45, 90, -90, 135])
        latin = rng.sample([("circ", False), ("circ", True), ("sq", True), ("dot", True), ("tri", True)], 3)
        lat_spot = rng.choice([1, 3, 5, 7])
        lat_dir = rng.choice([1, 2])

        def cell(r, c, over=None):
            over = over or {}
            pos = (mover_start + rshift * r + mstep * c) % 8
            lshape, lfill = latin[(r * lat_dir + c) % 3]
            st = dict(pos=pos, shape=row_shapes[r], rot=(a * (r + c)) % 360, lat=(lshape, lfill))
            st.update(over)
            if OUTER[st["pos"]] == OUTER[lat_spot]:
                return None
            els = [El(st["shape"], OUTER[st["pos"]], size=8, fill=False),
                   El(pointer, (0, 0), size=9, rot=st["rot"]),
                   El(st["lat"][0], OUTER[lat_spot], size=4 if st["lat"][0] == "dot" else 7, fill=st["lat"][1])]
            return Fig(els)

        grid = [[cell(r, c) for c in range(3)] for r in range(3)]
        if any(g is None for rw in grid for g in rw):
            continue
        ans = grid[2][2]
        base = dict(pos=(mover_start + rshift * 2 + mstep * 2) % 8, rot=(a * 4) % 360)
        cands = [cell(2, 2, {"shape": row_shapes[0]}), cell(2, 2, {"shape": row_shapes[1]}),
                 cell(2, 2, {"pos": (base["pos"] + 1) % 8}), cell(2, 2, {"pos": (base["pos"] - mstep) % 8}),
                 cell(2, 2, {"rot": (base["rot"] + a) % 360}), cell(2, 2, {"rot": (base["rot"] - a) % 360}),
                 cell(2, 2, {"lat": latin[(2 * lat_dir + 1) % 3]}), cell(2, 2, {"lat": latin[(2 * lat_dir) % 3]})]
        cands = [c for c in cands if c is not None]
        rng.shuffle(cands)
        wr = pick_distinct(ans, cands)
        if not wr:
            continue
        rows_html = ""
        for r in range(3):
            figs = "".join(f"<div>{grid[r][c].svg(None, 70)}</div>" for c in range(3) if not (r == 2 and c == 2))
            if r == 2:
                figs += f"<div>{QSTEM}</div>"
            rows_html += f'<div class="figrow">{figs}</div>'
        stem = p("The nine figures below follow rules along the rows and down the columns. Which answer figure replaces the question mark?", rows_html)
        if put(b, "ar-ser", stem, ans, wr, 4):
            made += 1


# ---------- 3. Two-step analogies ----------
def ring_fig(rng, k, allow_dot=False):
    spots = rng.sample(range(8), k)
    els = []
    for i, sp in enumerate(spots):
        sh = rng.choice(ASYM) if i < 2 else rng.choice(PLAIN + ASYM)
        els.append(El(sh, OUTER[sp], size=8, rot=rng.choice([0, 90, 180, 270]), fill=(i % 2 == 0) if i < 2 else rng.random() < 0.5))
    return Fig(els)


def move_ring(f, s, rot=0, invert=False, M=(1, 0, 0, 1)):
    els = []
    for e in f.els:
        i = OUTER.index(e.pos)
        els.append(e.copy(pos=OUTER[(i + s) % 8], rot=(e.rot + rot) % 360, fill=(not e.fill) if invert else e.fill))
    return Fig(els, mul(M, f.M))


def analogy_hard(b, n):
    rng = b.rng
    made = 0
    Ms = {"r90": ROT90, "r180": ROT180, "r270": ROT270, "mx": MIRX, "my": MIRY, "id": (1, 0, 0, 1)}
    while made < n:
        kind = rng.choice(["M+invert", "move+rot", "move+invert", "M+move"])
        A = ring_fig(rng, rng.choice([3, 4]))
        C = ring_fig(rng, rng.choice([3, 4]))
        if kind == "M+invert":
            m = rng.choice(["r90", "r180", "r270", "mx", "my"])
            T = lambda f, m=m: move_ring(f, 0, invert=True, M=Ms[m])
            cands = [move_ring(C, 0, invert=False, M=Ms[m])] + [move_ring(C, 0, invert=True, M=Ms[x]) for x in Ms if x != m] + [move_ring(C, 0, invert=False, M=Ms[x]) for x in Ms if x != m]
        elif kind == "move+rot":
            s = rng.choice([1, 2, 3, -1, -2, -3])
            r = rng.choice([90, 180, 270])
            T = lambda f, s=s, r=r: move_ring(f, s, rot=r)
            cands = [move_ring(C, s), move_ring(C, -s, rot=r), move_ring(C, s, rot=(r + 90) % 360), move_ring(C, s, rot=(r + 180) % 360),
                     move_ring(C, s + 1, rot=r), move_ring(C, s - 1, rot=r), move_ring(C, 0, rot=r)]
        elif kind == "move+invert":
            s = rng.choice([1, 2, 3, -1, -2, -3])
            T = lambda f, s=s: move_ring(f, s, invert=True)
            cands = [move_ring(C, s), move_ring(C, -s, invert=True), move_ring(C, s + 1, invert=True), move_ring(C, s - 1, invert=True),
                     move_ring(C, 0, invert=True), move_ring(C, -s)]
        else:
            m = rng.choice(["r90", "r180", "r270", "mx", "my"])
            s = rng.choice([1, 2, -1, -2])
            T = lambda f, s=s, m=m: move_ring(f, s, M=Ms[m])
            cands = [move_ring(C, s), move_ring(C, 0, M=Ms[m]), move_ring(C, -s, M=Ms[m])] + [move_ring(C, s, M=Ms[x]) for x in Ms if x not in (m, "id")]
        Bf, ans = T(A), T(C)
        if Bf.key() == A.key() or ans.key() == C.key():
            continue
        rng.shuffle(cands)
        wr = pick_distinct(ans, cands)
        if not wr:
            continue
        stem = p("Figure 1 is related to Figure 2 in a certain way (more than one change may be involved). Figure 3 is related to one of the answer figures in the same way. Which one?",
                 '<div class="figrow">' + f"<div>{A.svg('1')}<br>1</div><div style='font-size:22px'>:</div><div>{Bf.svg('2')}<br>2</div>"
                 f"<div style='font-size:22px'>::</div><div>{C.svg('3')}<br>3</div><div style='font-size:22px'>:</div><div style='font-size:30px;width:86px'>?</div></div>")
        if put(b, "ar-ana", stem, ans, wr, 4):
            made += 1


# ---------- 4. Odd one out: hidden mirror image, total number of sides ----------
def odd_hard(b, n):
    rng = b.rng
    made = 0
    labels = ["1", "2", "3", "4", "5"]
    opts = ["Figure 1", "Figure 2", "Figure 3", "Figure 4", "Figure 5"]
    while made < n // 2:
        base = ring_fig(rng, 4)
        rots = [(1, 0, 0, 1), ROT90, ROT180, ROT270]
        same = [Fig(base.els, M) for M in rots]
        odd = Fig(base.els, mul(rng.choice(rots), rng.choice([MIRX, MIRY])))
        keys = [f.key() for f in same]
        if len(set(keys)) < 4 or odd.key() in keys:
            continue
        figs = same + [odd]
        rng.shuffle(figs)
        stem = p("Four of the following five figures are alike in a certain way and so form a group. Which figure does not belong to that group?", row(figs, labels))
        if b.add("ar-odd", stem, figs.index(odd), opts, keep_order=True, difficulty=4):
            made += 1
    made = 0
    names = list(SIDES)
    while made < n - n // 2:
        total = rng.randint(14, 20)

        def make(tot):
            for _ in range(200):
                k = rng.choice([3, 4])
                shapes = [rng.choice(names) for _ in range(k - 1)]
                rest = tot - sum(SIDES[s] for s in shapes)
                last = [s for s in names if SIDES[s] == rest]
                if last:
                    shapes.append(rng.choice(last))
                    spots = rng.sample(OUTER + [(0, 0)], k)
                    filled = rng.randrange(k)  # exactly one shaded element in every figure
                    return Fig([El(s, sp, size=8, rot=rng.choice([0, 90, 180, 270]), fill=(j == filled)) for j, (s, sp) in enumerate(zip(shapes, spots))])
            return None

        figs = [make(total) for _ in range(4)]
        odd = make(total + rng.choice([1, -1, 2]))
        if any(f is None for f in figs + [odd]):
            continue
        counts = [len(f.els) for f in figs + [odd]]
        # the element count must not give the odd one away
        if any(counts.count(c) == 1 for c in counts) or len({f.key() for f in figs + [odd]}) < 5:
            continue
        allf = figs + [odd]
        rng.shuffle(allf)
        stem = p("Four of the following five figures are alike in a certain way and so form a group. Which figure does not belong to that group?", row(allf, labels))
        if b.add("ar-odd", stem, allf.index(odd), opts, keep_order=True, difficulty=4):
            made += 1


# ---------- 5. Mirror and water images with near-miss options ----------
H_SYM = set("AHIMOTUVWXY08")   # look the same in a vertical mirror
V_SYM = set("BCDEHIKOX038")    # look the same in water
ALPH = "ABCDEFGHJKLMNPQRSTUVWXYZ2345679"


def glyphs_svg(chars, flips, order_rev=False, size=(170, 50)):
    W, H = size
    step = 22
    n = len(chars)
    x0 = -step * (n - 1) / 2
    seq = list(range(n))[::-1] if order_rev else list(range(n))
    s = [f'<svg class="fig" width="{W}" height="{H}" viewBox="{-W / 2} {-H / 2} {W} {H}" role="img" aria-label="text figure">',
         f'<rect x="{-W / 2 + 1}" y="{-H / 2 + 1}" width="{W - 2}" height="{H - 2}" fill="#fff" stroke="#333"/>']
    for slot, i in enumerate(seq):
        a, b_, c, d = flips[i]
        s.append(f'<g transform="translate({x0 + slot * step:.1f} 0) matrix({a} {c} {b_} {d} 0 0)"><text x="0" y="9" text-anchor="middle" font-family="Arial" font-size="26" font-weight="bold">{chars[i]}</text></g>')
    s.append("</svg>")
    return "".join(s)


def mirror_hard(b, n):
    rng = b.rng
    made = 0
    while made < n:
        kind = rng.choice(["mirror", "water"])
        M = MIRX if kind == "mirror" else MIRY
        where = ("when a mirror is placed vertically to the right of it (mirror image)" if kind == "mirror"
                 else "when it is reflected in water placed below it (water image)")
        if made % 2 == 0:
            f = ring_fig(rng, rng.choice([4, 5]))
            for e in f.els[:2]:
                e.shape = rng.choice(["flag", "ell", "arrow"])
            ans = Fig(f.els, M)
            cands = []
            for i, e in enumerate(f.els):
                # one element keeps its own orientation (only its place is reflected)
                els = [x.copy() for x in f.els]
                els[i] = els[i].copy(own=M)
                cands.append(Fig(els, M))
                # one element keeps its place (only its shape is reflected)
                els = [x.copy() for x in f.els]
                x, y = els[i].pos
                els[i] = els[i].copy(pos=(-x, y) if kind == "mirror" else (x, -y))
                cands.append(Fig(els, M))
                els = [x.copy() for x in f.els]
                els[i] = els[i].copy(fill=not els[i].fill)
                cands.append(Fig(els, M))
            cands.append(Fig(f.els, MIRY if kind == "mirror" else MIRX))
            cands.append(Fig(f.els, ROT180))
            rng.shuffle(cands)
            wr = pick_distinct(ans, cands)
            if not wr:
                continue
            stem = p(f"Which answer figure shows how the problem figure will look {where}?", f.svg("problem"))
            if put(b, "ar-mir", stem, ans, wr, 4):
                made += 1
        else:
            L = rng.choice([5, 6])
            chars = "".join(rng.choice(ALPH) for _ in range(L))
            sym = H_SYM if kind == "mirror" else V_SYM
            asym = [i for i, ch in enumerate(chars) if ch not in sym]
            if len(asym) < 3 or len(set(chars)) < L - 1:
                continue
            I = (1, 0, 0, 1)
            rev = kind == "mirror"  # a vertical mirror reverses the order; water keeps it
            correct = glyphs_svg(chars, [M] * L, order_rev=rev)
            i1, i2 = rng.sample(asym, 2)
            one_off = lambda i: glyphs_svg(chars, [I if j == i else M for j in range(L)], order_rev=rev)
            other = MIRY if kind == "mirror" else MIRX
            wrong = [glyphs_svg(chars, [M] * L, order_rev=not rev), one_off(i1), one_off(i2),
                     glyphs_svg(chars, [I] * L, order_rev=rev), glyphs_svg(chars, [other] * L, order_rev=not rev)]
            if chars == chars[::-1]:
                continue
            wrong = list(dict.fromkeys(w for w in wrong if w != correct))
            rng.shuffle(wrong)
            if len(wrong) < 4:
                continue
            opts = [correct] + wrong[:4]
            rng.shuffle(opts)
            stem = p(f"Choose the correct {'mirror image (mirror placed vertically on the right)' if kind == 'mirror' else 'water image (water below)'} of the figure:",
                     glyphs_svg(chars, [I] * L))
            if b.add("ar-mir", stem, opts.index(correct), opts, keep_order=True, difficulty=4):
                made += 1
