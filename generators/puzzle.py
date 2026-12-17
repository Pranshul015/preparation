"""Arrangement-puzzle engine: builds seating, floor and scheduling sets whose answers are proved by brute force.

A puzzle has n people and one or more categories (position plus optional attributes such as colour or city).
Every candidate world is enumerated with numpy; clues are added until exactly one world remains,
then questions are asked about that world. A question is only kept if its answer is the same in every world
consistent with the clues (there is just one, so this always holds).
"""
import itertools
import numpy as np

from common import esc, p

ORD = ["", "first", "second", "third", "fourth", "fifth", "sixth", "seventh", "eighth"]
NUMW = ["no one", "one", "two", "three", "four", "five", "six", "seven"]


class World:
    """All candidate assignments. vals[c] has shape (N, n): value of category c for person i."""

    def __init__(self, n, ncat, fixed_first=False):
        perms = np.array(list(itertools.permutations(range(n))), dtype=np.int8)
        if fixed_first:
            # Circular puzzles: fix person 0 at seat 0 to remove rotations.
            perms0 = perms[perms[:, 0] == 0]
        else:
            perms0 = perms
        grids = [perms0] + [perms] * (ncat - 1)
        sizes = [len(g) for g in grids]
        total = int(np.prod(sizes))
        idx = np.indices(sizes).reshape(len(sizes), total)
        self.n = n
        self.vals = [grids[c][idx[c]] for c in range(ncat)]
        self.inv = [np.argsort(v, axis=1).astype(np.int8) for v in self.vals]
        self.N = total

    def who(self, cat, val):
        """Index of the person holding value val in category cat (cat -1 means the person themself)."""
        if cat == -1:
            return np.full(self.N, val, dtype=np.int8)
        return self.inv[cat][:, val]

    def get(self, cat, person_idx):
        return self.vals[cat][np.arange(self.N), person_idx]

    def filter(self, mask):
        self.vals = [v[mask] for v in self.vals]
        self.inv = [v[mask] for v in self.inv]
        self.N = int(mask.sum())


class Puzzle:
    """kind: 'row' (one row facing north), 'circle' (facing centre), 'mixed' (circle, some facing out),
    'rect' (8 seats; corners face centre, middles face out), 'floor' (1 = bottom), 'day' (scheduling)."""

    def __init__(self, rng, kind, names, cats, facing_out=None):
        self.rng = rng
        self.kind = kind
        self.names = names
        self.n = len(names)
        self.cats = cats  # list of (label, values) for attribute categories; position is category 0
        self.circular = kind in ("circle", "mixed", "rect")
        self.world = World(self.n, 1 + len(cats), fixed_first=self.circular)
        # truth: a random world
        sol = rng.randrange(self.world.N)
        self.sol = [v[sol].copy() for v in self.world.vals]
        if kind == "rect":
            self.out = [s % 2 == 1 for s in range(self.n)]
        elif kind == "mixed":
            self.out = facing_out
        else:
            self.out = [False] * self.n
        self.clues = []

    # ---------- position helpers (work on arrays) ----------
    def pos(self, w, subj):
        cat, val = subj
        return w.get(0, w.who(cat, val)) if cat != -1 else w.vals[0][:, val]

    def label(self, subj):
        cat, val = subj
        if cat == -1:
            return self.names[val]
        lab, vals = self.cats[cat - 1][:2]
        return lab.format(esc(vals[val]))

    def spos(self, subj):
        cat, val = subj
        if cat == -1:
            return int(self.sol[0][val])
        person = int(np.argsort(self.sol[cat])[val])
        return int(self.sol[0][person])

    def right_step(self, seat):
        """+1 or -1: the seat index change for 'right' of a person at this seat."""
        if self.kind == "row":
            return 1  # facing north, right = higher index (left end is seat 0)
        if self.circular:
            # Seats numbered clockwise. Facing centre, right is anticlockwise.
            out = self.out[seat] if not isinstance(seat, np.ndarray) else None
            return 1 if out else -1
        raise ValueError

    # ---------- clue makers. Each returns (text, mask_fn) true in the solution ----------
    def clue_candidates(self):
        rng = self.rng
        n = self.n
        subs = [(-1, i) for i in range(n)] + [(c + 1, v) for c in range(len(self.cats)) for v in range(n)]
        out = []
        for _ in range(60):
            a, b = rng.sample(subs, 2)
            if a[0] != -1 and b[0] == a[0]:
                continue
            pa, pb = self.spos(a), self.spos(b)
            if self.same_person(a, b):
                continue
            out.extend(self.relation_clues(a, b, pa, pb))
        # Attribute links: "A likes Red" / "A does not like Red"
        for c in range(len(self.cats)):
            lab, vals, verb, neg = self.cats[c]
            for i in range(n):
                v = int(self.sol[c + 1][i])
                out.append((f"{self.names[i]} {verb} {esc(vals[v])}.", self._link(-1, i, c + 1, v), 2))
                wrong = rng.choice([x for x in range(n) if x != v])
                out.append((f"{self.names[i]} {neg} {esc(vals[wrong])}.", self._nolink(i, c + 1, wrong), 1))
        # Position facts
        for s in subs:
            ps = self.spos(s)
            if self.kind in ("floor", "day"):
                if ps in (0, n - 1):
                    out.append((self.extreme_text(s, ps), self._at(s, ps), 3))
                par = (ps + 1) % 2
                out.append((f"{self.label(s)} {self.verb_pos()} an {'even' if (ps + 1) % 2 == 0 else 'odd'}-numbered {self.unit()}.", self._parity(s, ps % 2), 1))
                if ps not in (0, n - 1):
                    k = rng.choice([x for x in range(n) if x != ps])
                    out.append((f"{self.label(s)} does not {self.verb_pos_bare()} {self.unit_name(k)}.", self._not_at(s, k), 1))
            elif self.kind == "row":
                if ps in (0, n - 1):
                    out.append((f"{self.label(s)} sits at an extreme end of the row.", self._ext(s), 2))
                else:
                    out.append((f"{self.label(s)} does not sit at either end of the row.", (lambda w, f=self._ext_fn(s): ~f(w)), 1))
            elif self.kind == "rect":
                corner = ps % 2 == 0
                out.append((f"{self.label(s)} sits at {'one of the corners' if corner else 'the middle of one of the sides'}.", self._corner(s, corner), 2))
        sw = self.solution_world()
        out = [(t[0][0].upper() + t[0][1:],) + tuple(t[1:]) for t in out]
        for t in out:
            assert t[1](sw).all(), t[0]
        return out

    def same_person(self, a, b):
        def person(s):
            if s[0] == -1:
                return s[1]
            return int(np.argsort(self.sol[s[0]])[s[1]])
        return person(a) == person(b)

    def solution_world(self):
        class W:
            pass
        w = W()
        w.N = 1
        w.vals = [v[None, :] for v in self.sol]
        w.inv = [np.argsort(v)[None, :].astype(np.int8) for v in self.sol]
        w.who = lambda cat, val: np.full(1, val, dtype=np.int8) if cat == -1 else w.inv[cat][:, val]
        w.get = lambda cat, pi: w.vals[cat][np.arange(1), pi]
        return w

    # mask builders: each returns fn(world) -> bool array
    def _link(self, ca, va, cb, vb):
        return lambda w: w.get(cb, w.who(ca, va)) == vb

    def _nolink(self, i, cb, vb):
        return lambda w: w.get(cb, w.who(-1, i)) != vb

    def _at(self, s, k):
        return lambda w: self.pos(w, s) == k

    def _not_at(self, s, k):
        return lambda w: self.pos(w, s) != k

    def _parity(self, s, par):
        return lambda w: (self.pos(w, s) % 2) == par

    def _ext_fn(self, s):
        return lambda w: (self.pos(w, s) == 0) | (self.pos(w, s) == self.n - 1)

    def _ext(self, s):
        f = self._ext_fn(s)
        return f

    def _corner(self, s, corner):
        return lambda w: (self.pos(w, s) % 2 == 0) == corner

    def unit(self):
        return "floor" if self.kind == "floor" else "day"

    def verb_pos(self):
        return "lives on" if self.kind == "floor" else "is scheduled on"

    def verb_pos_bare(self):
        return "live on" if self.kind == "floor" else "come on"

    def unit_name(self, k):
        if self.kind == "floor":
            return f"floor {k + 1}"
        return self.DAYS[k]

    DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

    def extreme_text(self, s, ps):
        if self.kind == "floor":
            return f"{self.label(s)} lives on the {'bottom' if ps == 0 else 'top'} floor."
        return f"{self.label(s)} is scheduled on {self.DAYS[ps]}."


    def relation_clues(self, a, b, pa, pb):
        """Clues relating two subjects, true in the solution."""
        n = self.n
        A, B = self.label(a), self.label(b)
        res = []
        if self.kind in ("floor", "day"):
            d = pa - pb
            word_up = "above" if self.kind == "floor" else "after"
            word_dn = "below" if self.kind == "floor" else "before"
            if d == 1:
                res.append((f"{A} {'lives' if self.kind == 'floor' else 'is scheduled'} immediately {word_up} {B}.", lambda w: self.pos(w, a) - self.pos(w, b) == 1, 3))
            elif d == -1:
                res.append((f"{A} {'lives' if self.kind == 'floor' else 'is scheduled'} immediately {word_dn} {B}.", lambda w: self.pos(w, a) - self.pos(w, b) == -1, 3))
            elif d > 1:
                res.append((f"{A} {'lives' if self.kind == 'floor' else 'is scheduled'} {word_up} {B}.", lambda w: self.pos(w, a) > self.pos(w, b), 1))
                res.append((f"Only {NUMW[d - 1]} {'person lives' if d == 2 and self.kind == 'floor' else 'persons live' if self.kind == 'floor' else 'person is scheduled' if d == 2 else 'persons are scheduled'} between {A} and {B}, and {A} is {word_up} {B}.",
                            lambda w, d=d: self.pos(w, a) - self.pos(w, b) == d, 3))
            elif d < -1:
                res.append((f"{A} {'lives' if self.kind == 'floor' else 'is scheduled'} {word_dn} {B}.", lambda w: self.pos(w, a) < self.pos(w, b), 1))
                k = -d - 1
                res.append((f"Only {NUMW[k]} {'person' if k == 1 else 'persons'} {'lives' if self.kind == 'floor' and k == 1 else 'live' if self.kind == 'floor' else 'is scheduled' if k == 1 else 'are scheduled'} between {A} and {B}.",
                            lambda w, d=abs(d): np.abs(self.pos(w, a) - self.pos(w, b)) == d, 2))
            if abs(d) > 1 and self.rng.random() < 0.3:
                res.append((f"{A} and {B} do not {'live on adjacent floors' if self.kind == 'floor' else 'come on consecutive days'}.", lambda w: np.abs(self.pos(w, a) - self.pos(w, b)) != 1, 1))
            return res

        if self.kind == "row":
            d = pa - pb  # positive: A is to the right of B (all face north)
            if abs(d) <= 3:
                side = "right" if d > 0 else "left"
                k = abs(d)
                txt = f"{A} sits {'immediately' if k == 1 else ORD[k]} to the {side} of {B}." if k > 1 else f"{A} sits immediately to the {side} of {B}."
                res.append((txt, lambda w, d=d: self.pos(w, a) - self.pos(w, b) == d, 3))
            k = abs(d) - 1
            if k >= 1:
                res.append((f"Only {NUMW[k]} {'person sits' if k == 1 else 'persons sit'} between {A} and {B}.", lambda w, k=k: np.abs(self.pos(w, a) - self.pos(w, b)) == k + 1, 2))
                res.append((f"{A} is not an immediate neighbour of {B}.", lambda w: np.abs(self.pos(w, a) - self.pos(w, b)) != 1, 1))
            if d > 0:
                res.append((f"{A} sits somewhere to the right of {B}.", lambda w: self.pos(w, a) > self.pos(w, b), 1))
            return res

        # circular kinds. Seats are clockwise; step for "right" depends on facing of the subject's seat.
        out_a = self.out[pa]
        step = 1 if out_a else -1
        cw = (pb - pa) % n  # clockwise distance from A to B
        # B is k places to A's right if moving k steps in A's 'right' direction from A lands on B.
        k_right = cw if step == 1 else (-cw) % n
        def pos_rel(w, k_right=k_right):
            pa_, pb_ = self.pos(w, a), self.pos(w, b)
            st = np.where(np.array(self.out, dtype=bool)[pa_], 1, -1)
            return ((pb_ - pa_) * st) % n == k_right
        if k_right in (1, 2, 3):
            res.append((f"{B} sits {'immediately' if k_right == 1 else ORD[k_right]} to the right of {A}.", pos_rel, 3))
        elif n - k_right in (1, 2, 3):
            kl = n - k_right
            res.append((f"{B} sits {'immediately' if kl == 1 else ORD[kl]} to the left of {A}.", pos_rel, 3))
        if n % 2 == 0 and cw == n // 2:
            res.append((f"{A} sits opposite {B}.", lambda w: (self.pos(w, a) - self.pos(w, b)) % n == n // 2, 3))
        between = min(cw, n - cw) - 1
        if between >= 1 and cw != n // 2:
            res.append((f"Only {NUMW[between]} {'person sits' if between == 1 else 'persons sit'} between {A} and {B} (counted the shorter way round).",
                        lambda w, s=between + 1: np.minimum((self.pos(w, a) - self.pos(w, b)) % n, (self.pos(w, b) - self.pos(w, a)) % n) == s, 2))
        if min(cw, n - cw) != 1:
            res.append((f"{A} is not an immediate neighbour of {B}.", lambda w: np.minimum((self.pos(w, a) - self.pos(w, b)) % n, (self.pos(w, b) - self.pos(w, a)) % n) != 1, 1))
        else:
            res.append((f"{A} and {B} are immediate neighbours.", lambda w: np.minimum((self.pos(w, a) - self.pos(w, b)) % n, (self.pos(w, b) - self.pos(w, a)) % n) == 1, 2))
        return res

    # ---------- solve ----------
    def build(self, max_clues=14):
        """Pick clues until one world remains. Returns False if it can't within max_clues."""
        w = self.world
        cands = self.clue_candidates()
        self.rng.shuffle(cands)
        # Prefer informative clue types first, but keep variety.
        cands.sort(key=lambda t: -t[2] - self.rng.random() * 2)
        chosen = []
        for text, fn, _ in cands:
            if w.N <= 1:
                break
            if text in [c[0] for c in chosen]:
                continue
            m = fn(w)
            if m.all():
                continue
            if m.sum() == 0:
                continue
            w.filter(m)
            chosen.append((text, fn))
            if len(chosen) > max_clues:
                return False
        if w.N != 1:
            return False
        # Drop clues that turned out to be unnecessary (re-check from scratch would be costly; do a cheap pass).
        self.clues = [c[0] for c in chosen]
        self.rng.shuffle(self.clues)
        return True

    # ---------- facts about the solution for questions ----------
    def person_at(self, k):
        return int(np.argsort(self.sol[0])[k])

    def attr(self, i, c):
        return self.cats[c][1][int(self.sol[c + 1][i])]

    def seat(self, i):
        return int(self.sol[0][i])

    def k_right_of(self, i, k):
        """Person sitting k places to the right of person i."""
        s = self.seat(i)
        if self.kind == "row":
            t = s + k
            return self.person_at(t) if 0 <= t < self.n else None
        step = 1 if self.out[s] else -1
        return self.person_at((s + step * k) % self.n)

    def between(self, i, j):
        a, b = self.seat(i), self.seat(j)
        if self.kind in ("row", "floor", "day"):
            return abs(a - b) - 1
        d = (a - b) % self.n
        return min(d, self.n - d) - 1
