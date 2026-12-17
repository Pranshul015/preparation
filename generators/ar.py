"""Abstract (non-verbal) reasoning: figure series, odd figure out, figure analogies, mirror and water images.

Figures are built from simple shapes as polygons, so every transformation (move, rotate, reflect) is exact,
and two figures can be compared by their geometry to make sure options are really different.
"""
import math
from common import Bank, p

OUTER = [(-27, -27), (0, -27), (27, -27), (27, 0), (27, 27), (0, 27), (-27, 27), (-27, 0)]  # clockwise from top-left
SHAPES = {
    "tri": [(0, -1), (0.9, 0.75), (-0.9, 0.75)],
    "sq": [(-0.8, -0.8), (0.8, -0.8), (0.8, 0.8), (-0.8, 0.8)],
    "arrow": [(0, -1), (0.7, -0.2), (0.25, -0.2), (0.25, 1), (-0.25, 1), (-0.25, -0.2), (-0.7, -0.2)],
    "ell": [(-0.7, -1), (-0.2, -1), (-0.2, 0.5), (0.8, 0.5), (0.8, 1), (-0.7, 1)],
    "flag": [(-0.6, -1), (0.8, -0.55), (-0.3, -0.1), (-0.3, 1), (-0.6, 1)],
    "star": [(math.cos(math.radians(-90 + 36 * k)) * (1 if k % 2 == 0 else 0.45), math.sin(math.radians(-90 + 36 * k)) * (1 if k % 2 == 0 else 0.45)) for k in range(10)],
    "plus": [(-0.3, -1), (0.3, -1), (0.3, -0.3), (1, -0.3), (1, 0.3), (0.3, 0.3), (0.3, 1), (-0.3, 1), (-0.3, 0.3), (-1, 0.3), (-1, -0.3), (-0.3, -0.3)],
    "hex": [(math.cos(math.radians(60 * k)), math.sin(math.radians(60 * k))) for k in range(6)],
    "pent": [(math.cos(math.radians(-90 + 72 * k)), math.sin(math.radians(-90 + 72 * k))) for k in range(5)],
    "circ": None,
    "dot": None,
}
OLD_KEYS = [k for k in SHAPES if k != "hex"]  # shapes the first batch drew from (keeps its ids stable)
ASYM = ["arrow", "ell", "flag", "tri"]


class El:
    def __init__(self, shape, pos, size=11, rot=0, fill=False, own=(1, 0, 0, 1)):
        # own: a 2x2 transform of the shape about its own centre (e.g. a reflection), applied before rotation.
        self.shape, self.pos, self.size, self.rot, self.fill, self.own = shape, pos, size, rot, fill, own

    def copy(self, **kw):
        e = El(self.shape, self.pos, self.size, self.rot, self.fill, self.own)
        for k, v in kw.items():
            setattr(e, k, v)
        return e

    def pts(self, M=(1, 0, 0, 1)):
        """Vertices after own rotation, placement and figure transform M (2x2 about figure centre)."""
        a, b, c, d = M
        x0, y0 = self.pos
        if SHAPES.get(self.shape) is None:
            r = self.size * 0.85 if self.shape == "circ" else 3.5
            pts = [(x0, y0), (x0 + r, y0)]
            out = [(a * x + b * y, c * x + d * y) for x, y in pts]
            return out[:1], r
        th = math.radians(self.rot)
        out = []
        oa, ob, oc, od = self.own
        for x, y in SHAPES[self.shape]:
            x, y = oa * x + ob * y, oc * x + od * y
            xr, yr = x * math.cos(th) - y * math.sin(th), x * math.sin(th) + y * math.cos(th)
            X, Y = x0 + xr * self.size, y0 + yr * self.size
            out.append((a * X + b * Y, c * X + d * Y))
        return out, None


class Fig:
    def __init__(self, els, M=(1, 0, 0, 1)):
        self.els = els
        self.M = M

    def key(self):
        parts = []
        for e in self.els:
            pts, r = e.pts(self.M)
            if r is not None:
                parts.append((e.shape, e.fill, round(pts[0][0], 1), round(pts[0][1], 1), r))
            else:
                parts.append((e.shape, e.fill, tuple(sorted((round(x, 1), round(y, 1)) for x, y in pts))))
        return tuple(sorted(parts, key=str))

    def svg(self, label=None, size=86):
        s = [f'<svg class="fig" width="{size}" height="{size}" viewBox="-44 -44 88 88" role="img" aria-label="figure {label or ""}">',
             '<rect x="-42" y="-42" width="84" height="84" fill="#fff" stroke="#333" stroke-width="1.2"/>']
        for e in self.els:
            pts, r = e.pts(self.M)
            fill = "#222" if e.fill else "none"
            if r is not None:
                if e.shape == "dot":
                    s.append(f'<circle cx="{pts[0][0]:.1f}" cy="{pts[0][1]:.1f}" r="{r}" fill="#222"/>')
                else:
                    s.append(f'<circle cx="{pts[0][0]:.1f}" cy="{pts[0][1]:.1f}" r="{r}" fill="{fill}" stroke="#222" stroke-width="1.6"/>')
            else:
                s.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{fill}" stroke="#222" stroke-width="1.6" stroke-linejoin="round"/>')
        s.append("</svg>")
        return "".join(s)


ROT90 = (0, -1, 1, 0)  # clockwise on screen (y down)
ROT180 = (-1, 0, 0, -1)
ROT270 = (0, 1, -1, 0)
MIRX = (-1, 0, 0, 1)   # mirror on a vertical line (left-right)
MIRY = (1, 0, 0, -1)   # water image (top-bottom)


def mul(A, B):
    a, b, c, d = A
    e, f, g, h = B
    return (a * e + b * g, a * f + b * h, c * e + d * g, c * f + d * h)


def row(figs, labels):
    return '<div class="figrow">' + "".join(f"<div>{f.svg(l)}<br>{l}</div>" for f, l in zip(figs, labels)) + "</div>"


def random_fig(rng, k=None, asym=True):
    k = k or rng.choice([3, 3, 4])
    spots = rng.sample(OUTER + [(0, 0)], k)
    els = []
    for i, sp in enumerate(spots):
        shape = rng.choice(ASYM) if (asym and i == 0) else rng.choice(list(OLD_KEYS))
        els.append(El(shape, sp, size=rng.choice([7, 8]) if shape not in ("dot",) else 4, rot=rng.choice([0, 45, 90, 135, 180, 270]), fill=rng.random() < 0.4))
    return Fig(els)


def figure_series(b, n):
    """Problem figures change by fixed rules: one element moves round the corners, one rotates, one flips its shading."""
    rng = b.rng
    made = 0
    corners = [OUTER[i] for i in (0, 2, 4, 6)]
    mids = [OUTER[i] for i in (1, 3, 5, 7)] + [(0, 0)]
    while made < n:
        c0 = rng.choice(corners)
        m1, m2 = rng.sample(mids, 2)
        base = Fig([
            El(rng.choice(list(OLD_KEYS)), c0, size=7 if True else 7, rot=rng.choice([0, 90]), fill=rng.random() < 0.5),
            El(rng.choice(ASYM), m1, size=8, rot=rng.choice([0, 45, 90, 180])),
            El(rng.choice([s_ for s_ in OLD_KEYS if s_ != "dot"]), m2, size=7, rot=0, fill=rng.random() < 0.5),
        ])
        if base.els[0].shape == "dot":
            base.els[0].size = 4
        mstep = rng.choice([1, -1, 2])
        rstep = rng.choice([45, 90, -90, -45])
        def at(t, skip=None):
            e0, e1, e2 = (e.copy() for e in base.els)
            if skip != "move":
                e0.pos = corners[(corners.index(c0) + mstep * t) % 4]
            if skip != "rot":
                e1.rot = (e1.rot + rstep * t) % 360
            if skip != "fill":
                e2.fill = base.els[2].fill if t % 2 == 0 else not base.els[2].fill
            return Fig([e0, e1, e2])
        seq = [at(t) for t in range(5)]
        ans = at(5)
        wrongs = [at(5, "move"), at(5, "rot"), at(5, "fill"), at(4), at(6), at(3)]
        keys = {ans.key()}
        opts = []
        for w in wrongs:
            if w.key() not in keys:
                keys.add(w.key())
                opts.append(w)
        if len(opts) < 4 or len({f.key() for f in seq}) < 4:
            continue
        stem = p("Which answer figure will continue the series of problem figures?",
                 "<b>Problem figures</b>" + row(seq, ["1", "2", "3", "4", "5"]))
        allopts = [ans] + opts[:4]
        rng.shuffle(allopts)
        idx = allopts.index(ans)
        options = [f.svg(str(i + 1), 72) for i, f in enumerate(allopts)]
        if b.add("ar-ser", stem, idx, options, keep_order=True, difficulty=3):
            made += 1


def odd_figure(b, n):
    rng = b.rng
    made = 0
    while made < n:
        base = random_fig(rng, k=rng.choice([2, 3]))
        rots = [(1, 0, 0, 1), ROT90, ROT180, ROT270]
        same = [Fig(base.els, M) for M in rots]
        odd = Fig(base.els, mul(rng.choice(rots), MIRX))
        keys = [f.key() for f in same]
        if len(set(keys)) < 4 or odd.key() in keys:
            continue
        figs = same + [odd]
        rng.shuffle(figs)
        idx = figs.index(odd)
        stem = p("Four of the following five figures are alike in a certain way and so form a group. Which figure does not belong to that group?",
                 row(figs, ["1", "2", "3", "4", "5"]))
        options = ["Figure 1", "Figure 2", "Figure 3", "Figure 4", "Figure 5"]
        if b.add("ar-odd", stem, idx, options, keep_order=True, difficulty=2):
            made += 1
    # second kind: four figures with the same number of elements/sides rule
    made = 0
    while made < n // 3:
        k = rng.choice([3, 4])
        figs = [random_fig(rng, k=k, asym=False) for _ in range(4)]
        odd = random_fig(rng, k=k + rng.choice([1, -1]), asym=False)
        allf = figs + [odd]
        rng.shuffle(allf)
        idx = allf.index(odd)
        stem = p("Four of the following five figures are alike in a certain way and so form a group. Which figure does not belong to that group?",
                 row(allf, ["1", "2", "3", "4", "5"]))
        if b.add("ar-odd", stem, idx, ["Figure 1", "Figure 2", "Figure 3", "Figure 4", "Figure 5"], keep_order=True, difficulty=2):
            made += 1


def analogy(b, n):
    rng = b.rng
    made = 0
    T = {"rotate 90° clockwise": ROT90, "rotate 180°": ROT180, "mirror": MIRX, "water image": MIRY, "rotate 90° anticlockwise": ROT270}
    while made < n:
        name, M = rng.choice(list(T.items()))
        A = random_fig(rng, k=rng.choice([2, 3]))
        C = random_fig(rng, k=rng.choice([2, 3]))
        Bf = Fig(A.els, M)
        ans = Fig(C.els, M)
        others = [Fig(C.els, M2) for n2, M2 in T.items() if n2 != name] + [C]
        keys = {ans.key()}
        opts = []
        for o in others:
            if o.key() not in keys:
                keys.add(o.key())
                opts.append(o)
        if len(opts) < 4 or A.key() == Bf.key():
            continue
        allo = [ans] + opts[:4]
        rng.shuffle(allo)
        idx = allo.index(ans)
        q = Fig([El("circ", (0, 0), 3, fill=False)])
        stem = p("Figure 1 is related to Figure 2 in a certain way. Figure 3 is related to one of the answer figures in the same way. Which one?",
                 '<div class="figrow">' + f"<div>{A.svg('1')}<br>1</div><div style='font-size:22px'>:</div><div>{Bf.svg('2')}<br>2</div>"
                 f"<div style='font-size:22px'>::</div><div>{C.svg('3')}<br>3</div><div style='font-size:22px'>:</div><div style='font-size:30px;width:86px'>?</div></div>")
        options = [f.svg(str(i + 1), 72) for i, f in enumerate(allo)]
        if b.add("ar-ana", stem, idx, options, keep_order=True, difficulty=2):
            made += 1


WORDS = ["CET2027", "MBA48", "PUNE", "RANK7", "LOGIC", "FIGURE", "MOCK15", "QUANT", "VERBAL", "TIMER", "SCORE9", "CAMPUS", "BRAND3", "DATA4"]


def text_svg(t, M=(1, 0, 0, 1), size=(150, 50)):
    a, b, c, d = M
    W, H = size
    return (f'<svg class="fig" width="{W}" height="{H}" viewBox="{-W / 2} {-H / 2} {W} {H}" role="img" aria-label="text figure">'
            f'<rect x="{-W / 2 + 1}" y="{-H / 2 + 1}" width="{W - 2}" height="{H - 2}" fill="#fff" stroke="#333"/>'
            f'<g transform="matrix({a} {c} {b} {d} 0 0)"><text x="0" y="9" text-anchor="middle" font-family="Arial" font-size="26" font-weight="bold">{t}</text></g></svg>')


def mirror(b, n):
    rng = b.rng
    made = 0
    while made < n:
        kind = rng.choice(["mirror", "water"])
        if rng.random() < 0.6:
            f = random_fig(rng, k=rng.choice([3, 4]))
            M = MIRX if kind == "mirror" else MIRY
            ans = Fig(f.els, M)
            others = [Fig(f.els, X) for X in (MIRY if kind == "mirror" else MIRX, ROT180, ROT90, (1, 0, 0, 1), ROT270)]
            keys = {ans.key()}
            opts = []
            for o in others:
                if o.key() not in keys:
                    keys.add(o.key())
                    opts.append(o)
            if len(opts) < 4:
                continue
            allo = [ans] + opts[:4]
            rng.shuffle(allo)
            idx = allo.index(ans)
            where = "when a mirror is placed vertically to the right of it (mirror image)" if kind == "mirror" else "when it is reflected in water placed below it (water image)"
            stem = p(f"Which answer figure shows how the problem figure will look {where}?", f.svg("problem"))
            options = [x.svg(str(i + 1), 72) for i, x in enumerate(allo)]
        else:
            w = rng.choice(WORDS)
            M = MIRX if kind == "mirror" else MIRY
            choices = [(M, True), (MIRY if kind == "mirror" else MIRX, False), (ROT180, False), ((1, 0, 0, 1), False)]
            # fifth: mirror of reversed text
            opts_svg = [text_svg(w, X) for X, _ in choices] + [text_svg(w[::-1], (1, 0, 0, 1))]
            order = list(range(5))
            rng.shuffle(order)
            options = [opts_svg[i] for i in order]
            idx = order.index(0)
            where = "mirror image (mirror placed vertically on the right)" if kind == "mirror" else "water image (water below)"
            stem = p(f"Choose the correct {where} of the figure:", text_svg(w))
        if b.add("ar-mir", stem, idx, options, keep_order=True, difficulty=2):
            made += 1


def build(seed=51, scale=1.0):
    b = Bank("ar", seed)
    S = lambda k: int(k * scale)
    figure_series(b, S(70))
    odd_figure(b, S(55))
    analogy(b, S(50))
    mirror(b, S(50))
    # Dec 17: khushi found the first batch too easy. It is kept (ids stay stable) but switched off,
    # and replaced by harder questions with several rules at once and near-miss options.
    for q in b.questions:
        q["active"] = False
    import ar_hard
    ar_hard.series_hard(b, S(140))
    ar_hard.matrix(b, S(80))
    ar_hard.analogy_hard(b, S(100))
    ar_hard.odd_hard(b, S(100))
    ar_hard.mirror_hard(b, S(100))
    b.save()


if __name__ == "__main__":
    build()
