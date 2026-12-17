"""Quantitative aptitude single questions with computed answers."""
import math
from fractions import Fraction as F
from common import Bank, p, NAMES, near_numbers

R = lambda x, n=2: round(x + 1e-12, n)


def num(x):
    """Pretty number: integers without decimals, else up to 2 decimals."""
    if isinstance(x, F):
        x = float(x)
    if abs(x - round(x)) < 1e-9:
        return f"{int(round(x))}"
    return f"{x:.2f}".rstrip("0").rstrip(".")


def opts_num(rng, ans, unit="", n=4, spread=None, integer=None, pre=""):
    integer = (abs(ans - round(ans)) < 1e-9) if integer is None else integer
    vals = near_numbers(rng, round(ans) if integer else round(ans, 2), n, spread=spread or max(2, abs(ans) * 0.2), integer=integer, positive=ans > 0)
    return f"{pre}{num(ans)}{unit}", [f"{pre}{num(v)}{unit}" for v in vals]


def frac_str(fr):
    fr = F(fr)
    return f"{fr.numerator}/{fr.denominator}" if fr.denominator != 1 else str(fr.numerator)


class Q:
    def __init__(self, b):
        self.b = b
        self.rng = b.rng

    def add(self, ch, stem, ans, wrong, d=2):
        return self.b.add(ch, p(stem) if not stem.startswith("<p>") else stem, ans, wrong, difficulty=d)

    def addn(self, ch, stem, ans, unit="", d=2, spread=None, pre=""):
        a, w = opts_num(self.rng, ans, unit, spread=spread, pre=pre)
        return self.add(ch, stem, a, w, d)


def nice(x, k=2):
    """True if x is a multiple of 1/k (so answers like 7.5 days, not 6.3158)."""
    return abs(x * k - round(x * k)) < 1e-9


def gen(b, ch, fn, n):
    made = 0
    tries = 0
    while made < n and tries < n * 50:
        tries += 1
        if fn():
            made += 1


def build(seed=31, scale=1.0):
    b = Bank("qa_single", seed)
    q = Q(b)
    rng = b.rng
    S = lambda k: int(k * scale)

    # ---------------- calculation
    def calc():
        t = rng.randrange(4)
        if t == 0:
            a, x, c = rng.choice([12, 15, 20, 25, 35, 40, 45, 60, 75]), rng.randrange(120, 980, 20), rng.randint(11, 99)
            ans = a * x / 100 + c
            return q.addn("qa-calc", f"What is the value of {a}% of {x} + {c}?", ans)
        if t == 1:
            a, b_, c = rng.randint(11, 39), rng.randint(11, 39), rng.randint(2, 9)
            ans = a * a - b_ * b_ + c * 10
            return q.addn("qa-calc", f"Simplify: {a}² − {b_}² + {c} × 10", ans)
        if t == 2:
            x = rng.choice([F(1, 8), F(3, 8), F(5, 8), F(1, 6), F(5, 6), F(2, 3), F(3, 4), F(7, 8), F(1, 12), F(7, 12)])
            pct = float(x) * 100
            a = f"{num(R(pct))}%"
            w = [f"{num(R(pct + d))}%" for d in (-2.5, 2.5, 5, -5)]
            return q.add("qa-calc", f"The fraction {frac_str(x)} expressed as a percentage is approximately:", a, w)
        a, b_ = rng.randint(1201, 9899), rng.randint(11, 99)
        ans = round(a / b_)
        return q.add("qa-calc", f"What is the approximate value of {a} ÷ {b_}?", str(ans), [str(ans + d) for d in (-12, -5, 6, 14)])
    gen(b, "qa-calc", calc, S(40))

    # ---------------- percentages
    def pct():
        t = rng.randrange(6)
        if t == 0:
            a, c = rng.choice([10, 20, 25, 30, 40, 50]), rng.choice([10, 20, 25, 30])
            net = (1 + a / 100) * (1 - c / 100) * 100 - 100
            word = "increase" if net > 0 else "decrease"
            if abs(net) < 1e-9:
                return False
            ans = f"{num(R(abs(net)))}% {word}"
            wr = [f"{num(R(abs(net) + d))}% {w}" for d, w in ((0, "increase" if word == "decrease" else "decrease"), (2, word), (-1, word), (a - c - abs(net), word))]
            return q.add("qa-pct", f"The price of an article is first increased by {a}% and then decreased by {c}%. What is the net change in its price?", ans, wr)
        if t == 1:
            x = rng.choice([10, 20, 25, 30, 40, 50, 60])
            ans = x / (100 + x) * 100
            return q.addn("qa-pct", f"If A's income is {x}% more than B's, by what percentage is B's income less than A's?", R(ans), "%", spread=5)
        if t == 2:
            x = rng.choice([10, 20, 25, 30, 40])
            ans = x / (100 + x) * 100
            return q.addn("qa-pct", f"The price of sugar rises by {x}%. By what percentage must a family reduce its consumption so that its expenditure on sugar does not change?", R(ans), "%", spread=5)
        if t == 3:
            pop, r, yrs = rng.choice([10000, 20000, 25000, 40000, 50000, 80000]), rng.choice([5, 10, 20]), rng.choice([2, 3])
            ans = pop * (1 + r / 100) ** yrs
            return q.addn("qa-pct", f"The population of a town is {pop:,}. It grows at {r}% per annum. What will the population be after {yrs} years?", R(ans, 0), spread=ans * 0.06)
        if t == 4:
            tot = rng.choice([4000, 5000, 6000, 8000, 10000])
            inval = rng.choice([5, 10, 20])
            win = rng.choice([52, 55, 60, 65])
            valid = tot * (100 - inval) / 100
            ans = valid * win / 100 - valid * (100 - win) / 100
            if ans != int(ans):
                return False
            return q.addn("qa-pct", f"In an election between two candidates, {inval}% of the {tot:,} votes cast were invalid. The winner got {win}% of the valid votes. By how many votes did the winner win?", ans)
        a, bb = rng.randint(30, 80), rng.randint(20, 60)
        x = rng.choice([200, 300, 400, 500, 600, 800])
        ans = x * a / 100 * bb / 100
        return q.addn("qa-pct", f"What is {bb}% of {a}% of {x}?", ans)
    gen(b, "qa-pct", pct, S(45))

    # ---------------- profit and loss
    def pl():
        t = rng.randrange(5)
        if t == 0:
            cp = rng.randrange(200, 2000, 20)
            g = rng.choice([10, 12, 15, 20, 25, 30, -10, -15, -20])
            sp = cp * (100 + g) / 100
            ans = abs(g)
            return q.add("qa-pl", f"An article bought for ₹{cp:,} is sold for ₹{num(sp)}. What is the {'profit' if g > 0 else 'loss'} per cent?",
                         f"{ans}%", [f"{ans + d}%" for d in (-5, 5, 2, -2) if ans + d > 0] + [f"{ans + 8}%"])
        if t == 1:
            m, d = rng.choice([20, 25, 30, 40, 50]), rng.choice([10, 15, 20, 25])
            g = (1 + m / 100) * (1 - d / 100) * 100 - 100
            if g <= 0:
                return False
            return q.addn("qa-pl", f"A shopkeeper marks his goods {m}% above the cost price and allows a discount of {d}%. What is his profit per cent?", R(g), "%", spread=4)
        if t == 2:
            w = rng.choice([800, 900, 950, 960, 750])
            g = (1000 - w) / w * 100
            return q.addn("qa-pl", f"A dishonest dealer claims to sell at cost price but uses a weight of {w} g instead of 1 kg. What is his gain per cent?", R(g), "%", spread=4)
        if t == 3:
            x = rng.choice([10, 15, 20, 25])
            loss = x * x / 100
            return q.addn("qa-pl", f"A man sells two articles for the same price. On one he gains {x}% and on the other he loses {x}%. What is his overall loss per cent?", R(loss), "%", spread=1.5)
        cp = rng.randrange(500, 5000, 50)
        g = rng.choice([10, 20, 25])
        d = rng.choice([10, 20])
        mp = cp * (100 + g) / (100 - d)
        if mp != int(mp):
            return False
        return q.addn("qa-pl", f"An article costs ₹{cp:,}. At what price should it be marked so that after a discount of {d}% the seller still gains {g}%?", mp, pre="₹")
    gen(b, "qa-pl", pl, S(40))

    # ---------------- interest
    def sici():
        t = rng.randrange(4)
        P = rng.choice([5000, 8000, 10000, 12000, 15000, 20000, 25000])
        r = rng.choice([4, 5, 8, 10, 12, 15, 20])
        n = rng.choice([2, 3])
        if t == 0:
            si = P * r * n / 100
            return q.addn("qa-sici", f"What is the simple interest on ₹{P:,} at {r}% per annum for {n} years?", si, pre="₹")
        if t == 1:
            ci = P * ((1 + r / 100) ** n - 1)
            return q.addn("qa-sici", f"What is the compound interest on ₹{P:,} at {r}% per annum for {n} years, compounded annually?", R(ci), pre="₹", spread=ci * 0.08)
        if t == 2:
            d = P * (r / 100) ** 2
            return q.addn("qa-sici", f"The difference between compound interest and simple interest on ₹{P:,} for 2 years at {r}% per annum is:", R(d), pre="₹")
        k = rng.choice([2, 3, 4])
        yrs = rng.choice([5, 8, 10, 12, 20])
        rr = (k - 1) * 100 / yrs
        return q.addn("qa-sici", f"At what rate of simple interest per annum will a sum become {['', '', 'double', 'three times', 'four times'][k]} itself in {yrs} years?", R(rr), "%", spread=4)
    gen(b, "qa-sici", sici, S(30))

    def stock():
        fv = rng.choice([10, 100])
        mv = fv * rng.choice([0.8, 1.2, 1.25, 1.5, 2])
        div = rng.choice([5, 8, 10, 12, 15])
        y = div * fv / mv
        return q.addn("qa-stock", f"A company declares a dividend of {div}% on its shares of face value ₹{fv}. If a share is bought at ₹{num(mv)}, what is the investor's rate of return?", R(y), "%", spread=3)
    gen(b, "qa-stock", stock, S(10))

    # ---------------- averages
    def avg():
        t = rng.randrange(4)
        if t == 0:
            n = rng.randint(10, 40)
            a = rng.randint(30, 60)
            inc = rng.choice([1, 2, 3, 0.5])
            new = a + inc * (n + 1)
            return q.addn("qa-avg", f"The average age of {n} students is {a} years. When the teacher's age is included, the average increases by {num(inc)} year(s). What is the teacher's age?", new)
        if t == 1:
            n = rng.randint(6, 20)
            a = rng.randint(40, 80)
            old = rng.randint(30, 70)
            dec = rng.choice([1, 2, 1.5])
            new = old - dec * n
            if new <= 0:
                return False
            return q.addn("qa-avg", f"The average weight of {n} persons decreases by {num(dec)} kg when one of them weighing {old} kg is replaced by a new person. What is the weight of the new person?", new, " kg")
        if t == 2:
            k = rng.randint(5, 9)
            start = rng.randint(10, 60)
            seq = [start + 2 * i for i in range(k)]
            return q.addn("qa-avg", f"The average of {k} consecutive even numbers is {sum(seq) / k:g}. What is the largest of these numbers?", seq[-1])
        n1, a1, n2, a2 = rng.randint(20, 40), rng.randint(50, 70), rng.randint(20, 40), rng.randint(60, 80)
        av = (n1 * a1 + n2 * a2) / (n1 + n2)
        return q.addn("qa-avg", f"Section A has {n1} students with an average score of {a1} and section B has {n2} students with an average of {a2}. What is the average score of both sections together?", R(av), spread=3)
    gen(b, "qa-avg", avg, S(35))

    # ---------------- ratio
    def rp():
        t = rng.randrange(4)
        if t == 0:
            a, b_, c = rng.sample(range(1, 9), 3)
            tot = (a + b_ + c) * rng.randint(100, 900)
            ans = tot * b_ / (a + b_ + c)
            return q.addn("qa-rp", f"₹{tot:,} is divided among X, Y and Z in the ratio {a} : {b_} : {c}. What is Y's share?", ans, pre="₹")
        if t == 1:
            a, b1 = rng.randint(2, 7), rng.randint(2, 7)
            b2, c = rng.randint(2, 7), rng.randint(2, 7)
            A, B, C = a * b2, b1 * b2, b1 * c
            g = math.gcd(math.gcd(A, B), C)
            ans = f"{A // g} : {B // g} : {C // g}"
            wr = [f"{a} : {b1} : {c}", f"{A // g} : {C // g} : {B // g}", f"{a * b1} : {b1 * b2} : {b2 * c}", f"{B // g} : {A // g} : {C // g}", f"{A // g + 1} : {B // g} : {C // g}"]
            return q.add("qa-rp", f"If A : B = {a} : {b1} and B : C = {b2} : {c}, find A : B : C.", ans, wr)
        if t == 2:
            a, b_ = rng.sample(range(2, 9), 2)
            k = rng.randint(3, 12)
            x = rng.randint(2, 9)
            # (a k + x) / (b k + x)
            A, B = a * k + x, b_ * k + x
            g = math.gcd(A, B)
            return q.add("qa-rp", f"Two numbers are in the ratio {a} : {b_}. If {x} is added to each, the ratio becomes {A // g} : {B // g}. What is the smaller number?", str(min(a, b_) * k), [str(min(a, b_) * k + d) for d in (-3, 3, 6, k)])
        a, b_ = rng.sample(range(2, 12), 2)
        tot = rng.randint(30, 90)
        x = tot * a / (a + b_)
        if x != int(x):
            return False
        return q.addn("qa-rp", f"A bag contains {tot} coins of two kinds in the ratio {a} : {b_}. How many coins of the first kind are there?", x)
    gen(b, "qa-rp", rp, S(35))

    def part():
        a, b_ = rng.randrange(10000, 90000, 5000), rng.randrange(10000, 90000, 5000)
        ma, mb = 12, rng.choice([4, 6, 8, 9, 10])
        prof = rng.randrange(10000, 100000, 1000)
        sa = prof * a * ma / (a * ma + b_ * mb)
        if abs(sa - round(sa)) > 1e-9:
            return False
        n1, n2 = rng.sample(NAMES, 2)
        return q.addn("qa-part", f"{n1} starts a business with ₹{a:,}. After {12 - mb} months {n2} joins with ₹{b_:,}. Out of a total profit of ₹{prof:,} at the end of the year, what is {n1}'s share?", sa, pre="₹")
    gen(b, "qa-part", part, S(20))

    def mix():
        t = rng.randrange(2)
        if t == 0:
            c1, c2 = rng.randrange(20, 60, 2), rng.randrange(62, 120, 2)
            m = rng.randrange(c1 + 2, c2 - 1, 2)
            r1, r2 = c2 - m, m - c1
            g = math.gcd(r1, r2)
            ans = f"{r1 // g} : {r2 // g}"
            wr = [f"{r2 // g} : {r1 // g}", f"{r1 // g + 1} : {r2 // g}", f"{r1 // g} : {r2 // g + 1}", f"{c1} : {c2}"]
            return q.add("qa-mix", f"In what ratio must rice at ₹{c1}/kg be mixed with rice at ₹{c2}/kg so that the mixture costs ₹{m}/kg?", ans, wr)
        V = rng.choice([40, 50, 60, 80, 100])
        x = rng.choice([4, 5, 8, 10, 20])
        k = rng.choice([2, 3])
        milk = V * (1 - x / V) ** k
        return q.addn("qa-mix", f"A container has {V} litres of milk. {x} litres are taken out and replaced with water. This is done {k} times in all. How much milk is left in the container?", R(milk), " litres", spread=4)
    gen(b, "qa-mix", mix, S(25))

    def var():
        t = rng.randrange(2)
        x1, y1 = rng.randint(2, 12), rng.randint(2, 30)
        x2 = rng.randint(2, 20)
        if t == 0:
            y2 = y1 * x2 / x1
            if not nice(y2):
                return False
            return q.addn("qa-var", f"y varies directly as x. When x = {x1}, y = {y1}. What is y when x = {x2}?", R(y2))
        y2 = y1 * x1 / x2
        if not nice(y2):
            return False
        return q.addn("qa-var", f"y varies inversely as x. When x = {x1}, y = {y1}. What is y when x = {x2}?", R(y2))
    gen(b, "qa-var", var, S(15))

    # ---------------- time and work
    def tw():
        t = rng.randrange(4)
        a, b_ = rng.sample([6, 8, 10, 12, 15, 18, 20, 24, 30, 36, 40], 2)
        if t == 0:
            d = a * b_ / (a + b_)
            if not nice(d):
                return False
            return q.addn("qa-tw", f"A can finish a work in {a} days and B in {b_} days. In how many days will they finish it working together?", R(d), " days", spread=3)
        if t == 1:
            c = rng.choice([10, 12, 15, 20, 30, 40, 60])
            d = F(1) / (F(1, a) + F(1, b_) + F(1, c))
            if not nice(float(d)):
                return False
            d = float(d)
            return q.addn("qa-tw", f"A, B and C can do a piece of work in {a}, {b_} and {c} days respectively. How long will they take working together?", R(d), " days", spread=2)
        if t == 2:
            if a == b_:
                return False
            f_, e = min(a, b_), max(a, b_)
            d = f_ * e / (e - f_)
            if not nice(d):
                return False
            return q.addn("qa-tw", f"A pipe can fill a tank in {f_} hours and another pipe can empty it in {e} hours. If both are opened together, in how many hours will the tank be full?", R(d), " hours", spread=4)
        wage = rng.randrange(1000, 9000, 100)
        share = wage * (1 / a) / (1 / a + 1 / b_)
        if abs(share - round(share)) > 1e-9:
            return False
        return q.addn("qa-tw", f"A can do a job in {a} days and B in {b_} days. They work together and are paid ₹{wage:,}. What is A's share?", share, pre="₹")
    gen(b, "qa-tw", tw, S(40))

    def tsd():
        t = rng.randrange(5)
        if t == 0:
            s1, s2 = rng.sample([20, 30, 40, 45, 50, 60, 72, 80], 2)
            av = 2 * s1 * s2 / (s1 + s2)
            if not nice(av):
                return False
            return q.addn("qa-tsd", f"A car goes from P to Q at {s1} km/h and returns at {s2} km/h. What is its average speed for the whole journey?", R(av), " km/h", spread=6)
        if t == 1:
            L = rng.randrange(100, 400, 10)
            v = rng.choice([36, 45, 54, 72, 90, 108])
            tt = L / (v * 5 / 18)
            if not nice(tt):
                return False
            return q.addn("qa-tsd", f"A train {L} m long runs at {v} km/h. How long will it take to cross a pole?", R(tt), " seconds", spread=4)
        if t == 2:
            L1, L2 = rng.randrange(100, 300, 10), rng.randrange(100, 300, 10)
            v1, v2 = rng.sample([36, 45, 54, 72], 2)
            same = rng.random() < 0.5
            rel = (abs(v1 - v2) if same else v1 + v2) * 5 / 18
            tt = (L1 + L2) / rel
            if not nice(tt):
                return False
            return q.addn("qa-tsd", f"Two trains of lengths {L1} m and {L2} m run on parallel tracks at {v1} km/h and {v2} km/h in {'the same direction' if same else 'opposite directions'}. How long will they take to cross each other completely?", R(tt), " seconds", spread=6)
        if t == 3:
            bs, ws = rng.randint(8, 20), rng.randint(1, 6)
            dist = rng.choice([24, 30, 36, 48, 60])
            tt = dist / (bs - ws) + dist / (bs + ws)
            if not nice(tt):
                return False
            return q.addn("qa-tsd", f"A boat's speed in still water is {bs} km/h and the stream flows at {ws} km/h. How long will the boat take to go {dist} km upstream and come back?", R(tt), " hours", spread=2)
        v = rng.choice([30, 40, 50, 60])
        late = rng.choice([10, 15, 20, 30])
        v2 = v + rng.choice([10, 20])
        # d/v - d/v2 = late/60
        d = late / 60 / (1 / v - 1 / v2)
        if not nice(d):
            return False
        return q.addn("qa-tsd", f"If a man drives at {v2} km/h instead of {v} km/h, he reaches {late} minutes earlier. What is the distance he travels?", R(d), " km", spread=8)
    gen(b, "qa-tsd", tsd, S(45))

    def lin():
        t = rng.randrange(3)
        x, y = rng.randint(5, 60), rng.randint(5, 60)
        if t == 0:
            return q.addn("qa-lin", f"The sum of two numbers is {x + y} and their difference is {abs(x - y)}. What is the larger number?", max(x, y))
        if t == 1:
            a, c = rng.randint(2, 9), rng.randint(2, 9)
            return q.addn("qa-lin", f"If {a}x + {c}y = {a * x + c * y} and x + y = {x + y}, what is the value of x?", x)
        p1, p2 = rng.choice([(5, 10), (2, 5), (10, 20)])
        n1, n2 = rng.randint(5, 30), rng.randint(5, 30)
        return q.addn("qa-lin", f"A purse has {n1 + n2} coins, some of ₹{p1} and the rest of ₹{p2}, worth ₹{p1 * n1 + p2 * n2} in all. How many ₹{p1} coins are there?", n1)
    gen(b, "qa-lin", lin, S(25))

    def age():
        t = rng.randrange(2)
        a, b_ = rng.sample(range(2, 9), 2)
        k = rng.randint(3, 9)
        n = rng.randint(3, 10)
        A, B = a * k, b_ * k
        if t == 0:
            A2, B2 = A + n, B + n
            g = math.gcd(A2, B2)
            return q.addn("qa-age", f"The ratio of the present ages of P and Q is {a} : {b_}. After {n} years the ratio will be {A2 // g} : {B2 // g}. What is P's present age?", A, " years")
        if A - n <= 0 or B - n <= 0:
            return False
        return q.addn("qa-age", f"The present ages of a mother and her son add up to {A + B} years. {n} years ago, the mother's age was {num((max(A, B) - n) / (min(A, B) - n))} times the son's age. What is the son's present age?", min(A, B), " years") if (max(A, B) - n) % (min(A, B) - n) == 0 else False
    gen(b, "qa-age", age, S(25))

    # ---------------- numbers
    def nums():
        t = rng.randrange(6)
        if t == 0:
            a, c = rng.randint(12, 90), rng.randint(12, 90)
            return q.addn("qa-num", f"What is the LCM of {a} and {c}?", a * c // math.gcd(a, c), spread=40)
        if t == 1:
            g = rng.randint(4, 30)
            a, c = g * rng.randint(2, 12), g * rng.randint(2, 12)
            return q.addn("qa-num", f"What is the HCF of {a} and {c}?", math.gcd(a, c), spread=5)
        if t == 2:
            base, e = rng.randint(2, 99), rng.randint(20, 200)
            u = pow(base, e, 10)
            return q.add("qa-num", f"What is the unit digit of {base}<sup>{e}</sup>?", str(u), [str(x) for x in range(10) if x != u][:4] if False else rng.sample([str(x) for x in range(10) if x != u], 4))
        if t == 3:
            d = rng.randint(3, 13)
            lo, hi = rng.randint(100, 300), rng.randint(500, 999)
            cnt = hi // d - (lo - 1) // d
            return q.addn("qa-num", f"How many numbers between {lo} and {hi} (both included) are divisible by {d}?", cnt, spread=4)
        if t == 4:
            n = rng.choice([36, 48, 60, 72, 84, 90, 96, 100, 108, 120, 144, 180, 210, 240, 360])
            c = sum(1 for k in range(1, n + 1) if n % k == 0)
            return q.addn("qa-num", f"How many factors does {n} have?", c, spread=4)
        d1 = rng.randint(5, 25)
        k = rng.randint(20, 200)
        r1 = rng.randint(1, d1 - 1)
        N = d1 * k + r1
        d2 = rng.choice([x for x in range(3, d1) if d1 % x == 0] or [None])
        if not d2:
            return False
        return q.addn("qa-num", f"A number when divided by {d1} leaves a remainder {r1}. What will be the remainder when the same number is divided by {d2}?", r1 % d2, spread=3) if r1 % d2 != r1 or rng.random() < 0.3 else False
    gen(b, "qa-num", nums, S(45))

    def cc():
        t = rng.randrange(2)
        if t == 0:
            h, m = rng.randint(1, 12), rng.choice([0, 10, 15, 20, 25, 30, 35, 40, 45, 50])
            ang = abs(30 * h - 5.5 * m)
            ang = min(ang, 360 - ang)
            a = f"{num(ang)}°"
            w = [f"{num(x)}°" for x in {abs(30 * h - 6 * m) % 360, ang + 15, abs(ang - 7.5), ang + 30, abs(ang - 30) + 2.5} if abs(x - ang) > 1e-9]
            return q.add("qa-cc", f"What is the angle between the hour hand and the minute hand of a clock at {h}:{m:02d}?", a, w)
        days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        d0 = rng.randrange(7)
        n = rng.randint(20, 400)
        ans = days[(d0 + n) % 7]
        return q.add("qa-cc", f"If today is {days[d0]}, what day of the week will it be after {n} days?", ans, [d for d in days if d != ans])
    gen(b, "qa-cc", cc, S(20))

    # ---------------- algebra
    def alg():
        t = rng.randrange(3)
        a, c = rng.randint(2, 12), rng.randint(2, 12)
        s, pr = a + c, a * c
        if t == 0:
            return q.addn("qa-alg", f"If a + b = {s} and ab = {pr}, what is the value of a² + b²?", s * s - 2 * pr)
        if t == 1:
            return q.addn("qa-alg", f"If a + b = {s} and ab = {pr}, what is the value of a³ + b³?", s ** 3 - 3 * pr * s, spread=60)
        x = rng.randint(2, 9)
        return q.addn("qa-alg", f"If x + 1/x = {x}, what is the value of x² + 1/x²?", x * x - 2)
    gen(b, "qa-alg", alg, S(20))

    QC5 = ["Quantity I > Quantity II", "Quantity I < Quantity II", "Quantity I ≥ Quantity II", "Quantity I ≤ Quantity II", "Quantity I = Quantity II or the relationship cannot be established"]

    def quad():
        t = rng.randrange(2)
        r1, r2 = rng.sample([x for x in range(-9, 10) if x], 2)
        if t == 0:
            b_, c = -(r1 + r2), r1 * r2
            eq = f"x² {'+' if b_ >= 0 else '−'} {abs(b_)}x {'+' if c >= 0 else '−'} {abs(c)} = 0"
            ans = f"{min(r1, r2)}, {max(r1, r2)}"
            wr = [f"{-max(r1, r2)}, {-min(r1, r2)}", f"{min(r1, r2) - 1}, {max(r1, r2) + 1}", f"{min(r1, r2)}, {-max(r1, r2)}", f"{-min(r1, r2)}, {max(r1, r2)}"]
            return q.add("qa-quad", f"What are the roots of the equation {eq}?", ans, wr)
        # compare roots of two quadratics (IBPS style)
        xs = rng.sample([x for x in range(-9, 10) if x], 2)
        ys = rng.sample([x for x in range(-9, 10) if x], 2)
        def eq(v, rs):
            b_, c = -(rs[0] + rs[1]), rs[0] * rs[1]
            return f"{v}² {'+' if b_ >= 0 else '−'} {abs(b_)}{v} {'+' if c >= 0 else '−'} {abs(c)} = 0"
        opts = ["x > y", "x < y", "x ≥ y", "x ≤ y", "x = y or the relationship cannot be established"]
        if min(xs) > max(ys):
            idx = 0
        elif max(xs) < min(ys):
            idx = 1
        elif min(xs) >= max(ys):
            idx = 2
        elif max(xs) <= min(ys):
            idx = 3
        else:
            idx = 4
        stem = p("Solve the two equations and choose the correct relationship between x and y.", f"I. {eq('x', xs)}<br>II. {eq('y', ys)}")
        return q.b.add("qa-quad", stem, idx, opts, keep_order=True, difficulty=2)
    gen(b, "qa-quad", quad, S(30))

    def qc():
        # Quantity comparison built from two small computations
        makers = []
        def m1():
            P, r = rng.choice([5000, 8000, 10000]), rng.choice([5, 10, 20])
            return f"Simple interest on ₹{P:,} at {r}% per annum for 2 years", P * r * 2 / 100
        def m2():
            P, r = rng.choice([5000, 8000, 10000]), rng.choice([5, 10, 20])
            return f"Compound interest on ₹{P:,} at {r}% per annum for 2 years", P * ((1 + r / 100) ** 2 - 1)
        def m3():
            a, b_ = rng.sample([10, 12, 15, 20, 30], 2)
            return f"Days A and B take together if A alone takes {a} days and B alone {b_} days", a * b_ / (a + b_)
        def m4():
            n = rng.randint(5, 12)
            return f"Average of the first {n} natural numbers", (n + 1) / 2
        def m5():
            s = rng.randint(4, 12)
            return f"Area of a square of side {s} cm (in cm²)", s * s
        def m6():
            r = rng.choice([7, 14])
            return f"Circumference of a circle of radius {r} cm (π = 22/7)", 2 * 22 / 7 * r
        makers = [m1, m2, m3, m4, m5, m6]
        f1, f2 = rng.choice(makers), rng.choice(makers)
        (t1, v1), (t2, v2) = f1(), f2()
        if t1 == t2:
            return False
        idx = 0 if v1 > v2 + 1e-9 else 1 if v1 < v2 - 1e-9 else 4
        stem = p("Compare the two quantities and choose the correct option.", f"<b>Quantity I:</b> {t1}", f"<b>Quantity II:</b> {t2}")
        got = [x["answer"] for x in b.questions if x["chapter"] == "qa-qc"]
        if got.count(idx) > 0.45 * len(got) + 2:
            return False
        return q.b.add("qa-qc", stem, idx, QC5, keep_order=True)
    gen(b, "qa-qc", qc, S(30))

    # ---------------- geometry / mensuration
    def geo():
        t = rng.randrange(4)
        if t == 0:
            a, c = rng.randint(30, 80), rng.randint(20, 70)
            if a + c >= 170:
                return False
            return q.addn("qa-geo", f"Two angles of a triangle are {a}° and {c}°. What is the third angle?", 180 - a - c, "°", spread=12)
        if t == 1:
            n = rng.choice([5, 6, 8, 9, 10, 12])
            return q.addn("qa-geo", f"What is each interior angle of a regular polygon with {n} sides?", R((n - 2) * 180 / n), "°", spread=15)
        if t == 2:
            a, b_, c = rng.choice([(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (6, 8, 10), (9, 12, 15)])
            return q.addn("qa-geo", f"The two shorter sides of a right-angled triangle are {a} cm and {b_} cm. What is the length of the hypotenuse?", c, " cm", spread=4)
        n = rng.choice([5, 6, 8, 10, 12])
        return q.addn("qa-geo", f"How many diagonals does a polygon with {n} sides have?", n * (n - 3) // 2, spread=6)
    gen(b, "qa-geo", geo, S(25))

    def area():
        t = rng.randrange(4)
        if t == 0:
            l, w_ = rng.randint(10, 60), rng.randint(8, 40)
            return q.addn("qa-area", f"A rectangle is {l} m long and {w_} m wide. What is its perimeter?", 2 * (l + w_), " m", spread=12)
        if t == 1:
            r = rng.choice([7, 14, 21, 28, 35])
            return q.addn("qa-area", f"What is the area of a circle of radius {r} cm? (π = 22/7)", 22 / 7 * r * r, " cm²", spread=r * r * 0.4)
        if t == 2:
            l, w_, pw = rng.randint(20, 80), rng.randint(15, 50), rng.choice([1, 2, 2.5, 3])
            ar = (l + 2 * pw) * (w_ + 2 * pw) - l * w_
            return q.addn("qa-area", f"A rectangular park {l} m × {w_} m has a path {num(pw)} m wide running all around it on the outside. What is the area of the path?", ar, " m²", spread=ar * 0.2)
        s = rng.randint(4, 30)
        return q.addn("qa-area", f"The diagonal of a square is {s}√2 cm. What is its area?", s * s, " cm²", spread=s * 3)
    gen(b, "qa-area", area, S(25))

    def vol():
        t = rng.randrange(4)
        if t == 0:
            a = rng.randint(3, 15)
            return q.addn("qa-vol", f"What is the total surface area of a cube of edge {a} cm?", 6 * a * a, " cm²", spread=a * a)
        if t == 1:
            r, h = rng.choice([7, 14]), rng.randint(5, 20)
            return q.addn("qa-vol", f"What is the volume of a cylinder with radius {r} cm and height {h} cm? (π = 22/7)", 22 / 7 * r * r * h, " cm³", spread=r * r * h)
        if t == 2:
            r, h = rng.choice([7, 14, 21]), rng.choice([6, 9, 12, 15, 24])
            return q.addn("qa-vol", f"What is the volume of a cone with base radius {r} cm and height {h} cm? (π = 22/7)", R(22 / 7 * r * r * h / 3), " cm³", spread=r * r * h * 0.3)
        r = rng.choice([3, 6, 7, 21, 14])
        return q.addn("qa-vol", f"What is the volume of a sphere of radius {r} cm? (π = 22/7)", R(4 / 3 * 22 / 7 * r ** 3), " cm³", spread=r ** 3)
    gen(b, "qa-vol", vol, S(25))

    def prog():
        t = rng.randrange(3)
        a, d, n = rng.randint(2, 30), rng.randint(2, 12), rng.randint(10, 40)
        if t == 0:
            return q.addn("qa-prog", f"What is the {n}th term of the arithmetic progression {a}, {a + d}, {a + 2 * d}, ...?", a + (n - 1) * d, spread=d * 3)
        if t == 1:
            return q.addn("qa-prog", f"What is the sum of the first {n} terms of the arithmetic progression {a}, {a + d}, {a + 2 * d}, ...?", n * (2 * a + (n - 1) * d) // 2 if n * (2 * a + (n - 1) * d) % 2 == 0 else n * (2 * a + (n - 1) * d) / 2, spread=n * d * 2)
        r = rng.choice([2, 3])
        a = rng.randint(1, 5)
        k = rng.randint(5, 8)
        return q.addn("qa-prog", f"What is the {k}th term of the geometric progression {a}, {a * r}, {a * r * r}, ...?", a * r ** (k - 1), spread=a * r ** (k - 2))
    gen(b, "qa-prog", prog, S(25))

    def pnc():
        t = rng.randrange(4)
        if t == 0:
            w = rng.choice(["BANANA", "LETTER", "SCHOOL", "APPLE", "MANGO", "TABLE", "PEPPER", "COFFEE", "ORANGE", "DIRECT", "BALLOON", "SUCCESS"])
            cnt = math.factorial(len(w))
            for c in set(w):
                cnt //= math.factorial(w.count(c))
            return q.addn("qa-pnc", f"In how many different ways can the letters of the word {w} be arranged?", cnt, spread=cnt * 0.5)
        if t == 1:
            m, f_ = rng.randint(5, 9), rng.randint(4, 7)
            a, c = rng.randint(2, 3), rng.randint(1, 2)
            ans = math.comb(m, a) * math.comb(f_, c)
            return q.addn("qa-pnc", f"From {m} men and {f_} women, a committee of {a} men and {c} women is to be formed. In how many ways can this be done?", ans, spread=ans * 0.4)
        if t == 2:
            n = rng.randint(5, 8)
            return q.addn("qa-pnc", f"In how many ways can {n} people be seated around a round table?", math.factorial(n - 1), spread=math.factorial(n - 1) * 0.5)
        n, r = rng.randint(5, 9), rng.randint(2, 4)
        return q.addn("qa-pnc", f"How many {r}-digit numbers can be formed using the digits 1 to {n} if no digit is repeated?", math.perm(n, r), spread=math.perm(n, r) * 0.4)
    gen(b, "qa-pnc", pnc, S(25))

    def prob():
        t = rng.randrange(3)
        if t == 0:
            s = rng.randint(3, 11)
            ways = sum(1 for a in range(1, 7) for c in range(1, 7) if a + c == s)
            fr = F(ways, 36)
            ans = frac_str(fr)
            wr = [frac_str(F(ways + d, 36)) for d in (1, -1, 2, 3) if 0 < ways + d <= 36] + [frac_str(F(ways, 12))]
            return q.add("qa-prob", f"Two fair dice are thrown together. What is the probability that the sum of the numbers is {s}?", ans, wr)
        if t == 1:
            r_, g, bl = rng.randint(2, 8), rng.randint(2, 8), rng.randint(2, 8)
            tot = r_ + g + bl
            fr = F(math.comb(r_, 2), math.comb(tot, 2))
            ans = frac_str(fr)
            wr = [frac_str(F(r_, tot)), frac_str(F(r_ * (r_ - 1), tot * tot)), frac_str(F(math.comb(r_, 2) + 1, math.comb(tot, 2))), frac_str(F(math.comb(g, 2), math.comb(tot, 2)))]
            return q.add("qa-prob", f"A bag has {r_} red, {g} green and {bl} blue balls. Two balls are drawn at random. What is the probability that both are red?", ans, wr)
        k = rng.choice(["a king", "a heart", "a face card", "a red card", "an ace or a king"])
        cnt = {"a king": 4, "a heart": 13, "a face card": 12, "a red card": 26, "an ace or a king": 8}[k]
        ans = frac_str(F(cnt, 52))
        wr = [frac_str(F(x, 52)) for x in (4, 13, 12, 26, 8, 16) if x != cnt]
        return q.add("qa-prob", f"A card is drawn at random from a well-shuffled pack of 52 cards. What is the probability that it is {k}?", ans, wr)
    gen(b, "qa-prob", prob, S(25))

    # ---------------- data sufficiency
    DS5 = ["Statement I alone is sufficient, but statement II alone is not sufficient",
           "Statement II alone is sufficient, but statement I alone is not sufficient",
           "Each statement alone is sufficient",
           "Both statements together are sufficient, but neither statement alone is sufficient",
           "Statements I and II together are not sufficient"]

    def ds():
        t = rng.randrange(6)
        x, y = rng.randint(3, 40), rng.randint(3, 40)
        if t == 0:
            stem = p("What is the value of x?", f"I. x + y = {x + y}", f"II. x − y = {x - y}")
            idx = 3
        elif t == 1:
            stem = p("What is the value of x?", f"I. 3x = {3 * x}", f"II. x + y = {x + y}")
            idx = 0
        elif t == 2:
            stem = p("What is the value of x?", f"I. x > {x - 5}", f"II. 2x = {2 * x}")
            idx = 1
        elif t == 3:
            stem = p("What is the value of x?", f"I. x/2 = {num(x / 2)}", f"II. x + 5 = {x + 5}")
            idx = 2
        elif t == 4:
            stem = p("What is the value of x?", f"I. x + y = {x + y}", f"II. 2x + 2y = {2 * (x + y)}")
            idx = 4
        else:
            P, r = rng.choice([1000, 2000, 5000]), rng.choice([5, 10])
            n1 = rng.choice(NAMES)
            stem = p(f"What is the simple interest earned by {n1} in 3 years?", f"I. The principal is ₹{P:,}.", f"II. The rate of interest is {r}% per annum.")
            idx = 3
        got = [x_["answer"] for x_ in b.questions if x_["chapter"] == "qa-ds"]
        if got.count(idx) > 0.3 * len(got) + 2:
            return False
        stem = p("Each question below is followed by two statements. Decide whether the data in the statements are sufficient to answer the question.") + stem
        return q.b.add("qa-ds", stem, idx, DS5, keep_order=True)
    gen(b, "qa-ds", ds, S(30))

    b.save()


if __name__ == "__main__":
    build()
