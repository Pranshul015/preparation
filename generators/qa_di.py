"""Data interpretation sets: tables, bar graphs, line graphs, pie charts, caselets and multiple graphs. SVG charts are drawn here."""
import math
from fractions import Fraction as F
from common import Bank, esc, p, near_numbers
from qa_single import num, opts_num

YEARS = ["2019", "2020", "2021", "2022", "2023"]
COLORS = ["#2f6aa6", "#e0812b", "#3a9a5b", "#b23a48", "#7a5ab5", "#8c6d31"]
COMP = [["P", "Q", "R", "S"], ["Alpha", "Beta", "Gamma", "Delta"], ["A", "B", "C", "D"], ["Unit 1", "Unit 2", "Unit 3", "Unit 4"]]
WHAT = [("production of cars", "thousand units"), ("sales of laptops", "thousand units"), ("profit", "₹ crore"), ("number of cars sold", "hundreds"),
        ("exports of textiles", "₹ crore"), ("revenue", "₹ crore"), ("number of employees", "hundreds")]


def table_html(rows, cols, data, corner=""):
    h = "<table><tr><th>" + esc(corner) + "</th>" + "".join(f"<th>{esc(c)}</th>" for c in cols) + "</tr>"
    for r, row in zip(rows, data):
        h += f"<tr><th>{esc(r)}</th>" + "".join(f"<td>{num(v)}</td>" for v in row) + "</tr>"
    return h + "</table>"


def bar_svg(cats, series, data, ylab):
    W, H, L, B, T = 600, 320, 48, 40, 34
    vmax = max(max(r) for r in data)
    step = next(st for st in (10, 20, 25, 50, 100, 200, 250, 500) if vmax / st <= 6)
    top = math.ceil(vmax / step) * step
    gw = (W - L - 10) / len(cats)
    bw = gw * 0.8 / len(series)
    s = [f'<svg viewBox="0 0 {W} {H}" width="{W}" role="img" aria-label="Bar chart" font-family="Arial" font-size="12">']
    for k in range(0, top + 1, step):
        y = H - B - (H - B - T) * k / top
        s.append(f'<line x1="{L}" x2="{W - 10}" y1="{y:.1f}" y2="{y:.1f}" stroke="#ddd"/><text x="{L - 6}" y="{y + 4:.1f}" text-anchor="end">{k}</text>')
    for i, c in enumerate(cats):
        x0 = L + gw * i + gw * 0.1
        for j in range(len(series)):
            v = data[j][i]
            h = (H - B - T) * v / top
            x = x0 + bw * j
            s.append(f'<rect x="{x:.1f}" y="{H - B - h:.1f}" width="{bw - 1:.1f}" height="{h:.1f}" fill="{COLORS[j]}"/>')
            s.append(f'<text x="{x + bw / 2:.1f}" y="{H - B - h - 3:.1f}" text-anchor="middle" font-size="10">{num(v)}</text>')
        s.append(f'<text x="{L + gw * i + gw / 2:.1f}" y="{H - B + 16}" text-anchor="middle">{esc(c)}</text>')
    for j, name in enumerate(series):
        s.append(f'<rect x="{L + j * 110}" y="6" width="12" height="12" fill="{COLORS[j]}"/><text x="{L + j * 110 + 16}" y="16">{esc(name)}</text>')
    s.append(f'<text x="12" y="{T - 6}" font-size="11">({esc(ylab)})</text>')
    s.append("</svg>")
    return "".join(s)


def line_svg(cats, series, data, ylab):
    W, H, L, B, T = 600, 320, 48, 40, 34
    vmax = max(max(r) for r in data)
    step = next(st for st in (10, 20, 25, 50, 100, 200, 250, 500) if vmax / st <= 6)
    top = math.ceil(vmax / step) * step
    s = [f'<svg viewBox="0 0 {W} {H}" width="{W}" role="img" aria-label="Line graph" font-family="Arial" font-size="12">']
    for k in range(0, top + 1, step):
        y = H - B - (H - B - T) * k / top
        s.append(f'<line x1="{L}" x2="{W - 20}" y1="{y:.1f}" y2="{y:.1f}" stroke="#ddd"/><text x="{L - 6}" y="{y + 4:.1f}" text-anchor="end">{k}</text>')
    xs = [L + 20 + (W - L - 60) * i / (len(cats) - 1) for i in range(len(cats))]
    for i, c in enumerate(cats):
        s.append(f'<text x="{xs[i]:.1f}" y="{H - B + 16}" text-anchor="middle">{esc(c)}</text>')
    marks = ["circle", "rect", "tri", "diamond"]
    for j, name in enumerate(series):
        pts = [(xs[i], H - B - (H - B - T) * data[j][i] / top) for i in range(len(cats))]
        s.append(f'<polyline fill="none" stroke="{COLORS[j]}" stroke-width="2" points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}"/>')
        for (x, y), v in zip(pts, data[j]):
            s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.5" fill="{COLORS[j]}"/><text x="{x:.1f}" y="{y - 7 if j % 2 == 0 else y + 15:.1f}" text-anchor="middle" font-size="10">{num(v)}</text>')
        s.append(f'<rect x="{L + j * 110}" y="6" width="12" height="12" fill="{COLORS[j]}"/><text x="{L + j * 110 + 16}" y="16">{esc(name)}</text>')
    s.append(f'<text x="12" y="{T - 6}" font-size="11">({esc(ylab)})</text>')
    s.append("</svg>")
    return "".join(s)


def pie_svg(labels, pcts, title):
    W, H, cx, cy, r = 600, 320, 170, 165, 130
    s = [f'<svg viewBox="0 0 {W} {H}" width="{W}" role="img" aria-label="Pie chart" font-family="Arial" font-size="12">']
    a0 = -math.pi / 2
    for i, (lab, v) in enumerate(zip(labels, pcts)):
        a1 = a0 + 2 * math.pi * v / 100
        x0, y0 = cx + r * math.cos(a0), cy + r * math.sin(a0)
        x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
        large = 1 if v > 50 else 0
        col = COLORS[i % len(COLORS)]
        s.append(f'<path d="M{cx},{cy} L{x0:.1f},{y0:.1f} A{r},{r} 0 {large} 1 {x1:.1f},{y1:.1f} Z" fill="{col}" stroke="#fff"/>')
        am = (a0 + a1) / 2
        s.append(f'<text x="{cx + r * 0.65 * math.cos(am):.1f}" y="{cy + r * 0.65 * math.sin(am) + 4:.1f}" text-anchor="middle" fill="#fff" font-weight="bold">{num(v)}%</text>')
        s.append(f'<rect x="340" y="{40 + i * 26}" width="14" height="14" fill="{col}"/><text x="360" y="{52 + i * 26}">{esc(lab)} ({num(v)}%)</text>')
        a0 = a1
    s.append(f'<text x="340" y="22" font-weight="bold">{esc(title)}</text></svg>')
    return "".join(s)


def ratio_str(a, b):
    fa, fb = F(a).limit_denominator(1000), F(b).limit_denominator(1000)
    r = fa / fb
    return f"{r.numerator} : {r.denominator}"


def wrong_ratios(rng, ans, a, b):
    n, d = map(int, ans.split(" : "))
    cands = [(d, n), (n + 1, d), (n, d + 1), (n + 2, d + 1), (max(1, n - 1), d), (n + 1, d + 2), (n * 2 + 1, d * 2), (n + 3, d + 2)]
    out = []
    for x, y in cands:
        if math.gcd(x, y) == 1 and x != y and (x, y) != (n, d):
            s = f"{x} : {y}"
            if s not in out:
                out.append(s)
    return out


def series_questions(rng, rows, cols, data, unit):
    """rows = series names (companies), cols = years; data[row][col]."""
    qs = []
    nr, nc = len(rows), len(cols)
    # 1 ratio
    i, j = rng.sample(range(nr), 2)
    c1, c2 = rng.randrange(nc), rng.randrange(nc)
    a, b_ = data[i][c1], data[j][c2]
    ans = ratio_str(a, b_)
    qs.append((f"What is the ratio of {rows[i]} in {cols[c1]} to {rows[j]} in {cols[c2]}?", ans, wrong_ratios(rng, ans, a, b_)))
    # 2 percentage change
    i = rng.randrange(nr)
    c1, c2 = sorted(rng.sample(range(nc), 2))
    a, b_ = data[i][c1], data[i][c2]
    if a != b_:
        ch = (b_ - a) / a * 100
        word = "increase" if ch > 0 else "decrease"
        ans = f"{num(round(abs(ch), 2))}%"
        w = [f"{num(round(abs(ch) + d, 2))}%" for d in (-4, 3, 7, -9) if abs(ch) + d > 0] + [f"{num(round(abs(b_ - a) / b_ * 100, 2))}%"]
        qs.append((f"What is the approximate percentage {word} in {rows[i]} from {cols[c1]} to {cols[c2]}?", ans, w))
    # 3 average
    i = rng.randrange(nr)
    av = sum(data[i]) / nc
    a_, w = opts_num(rng, round(av, 2), spread=max(2, av * 0.12))
    qs.append((f"What is the average of {rows[i]} over the {len(cols)} {('years' if cols[0].isdigit() else 'periods')}?", a_, w))
    # 4 max total column
    tots = [sum(data[r][c] for r in range(nr)) for c in range(nc)]
    if tots.count(max(tots)) == 1:
        best = cols[tots.index(max(tots))]
        qs.append((f"In which {'year' if cols[0].isdigit() else 'period'} was the combined total of all the companies the highest?", best, [c for c in cols if c != best]))
    # 5 difference of totals
    i, j = rng.sample(range(nr), 2)
    d = abs(sum(data[i]) - sum(data[j]))
    if d:
        a_, w = opts_num(rng, d, spread=max(5, d * 0.3))
        qs.append((f"What is the difference between the total of {rows[i]} and the total of {rows[j]} over all the {('years' if cols[0].isdigit() else 'periods')}?", a_, w))
    # 6 percent of
    i, j = rng.sample(range(nr), 2)
    c = rng.randrange(nc)
    v = data[i][c] / data[j][c] * 100
    a_, w = opts_num(rng, round(v, 2), "%", spread=max(5, v * 0.15))
    qs.append((f"{rows[i]} in {cols[c]} is approximately what percent of {rows[j]} in the same {'year' if cols[0].isdigit() else 'period'}?", a_, w))
    # 7 number of years above average
    i = rng.randrange(nr)
    av = sum(data[i]) / nc
    k = sum(1 for v in data[i] if v > av)
    qs.append((f"In how many {('years' if cols[0].isdigit() else 'periods')} was {rows[i]} above its own average for the whole period?", str(k), [str(x) for x in range(0, nc + 1) if x != k]))
    rng.shuffle(qs)
    return qs


def make_series_data(rng, nr, nc):
    base = [rng.randrange(30, 80, 5) for _ in range(nr)]
    data = []
    for r in range(nr):
        row = []
        v = base[r]
        for c in range(nc):
            row.append(max(10, v))
            v += rng.choice([-15, -10, -5, 5, 5, 10, 10, 15, 20])
        data.append(row)
    return data


def build(seed=41, scale=1.0):
    b = Bank("qa_di", seed)
    rng = b.rng
    S = lambda k: int(k * scale)

    def add_set(ch, body, qs, title="Directions: Study the data carefully and answer the questions that follow.", d=2):
        uniq = []
        seen = set()
        for q in qs:
            w = [x for x in dict.fromkeys(q[2]) if x != q[1]]
            if q[0] in seen or len(w) < 4:
                continue
            seen.add(q[0])
            uniq.append((q[0], q[1], w))
        if len(uniq) < 4:
            return False
        pid = b.passage(ch, body, title)
        for k, (stem, a, w) in enumerate(uniq[:5]):
            b.add(ch, p(stem), a, w, difficulty=d, passage=pid, seq=k + 1)
        return True

    # tables
    made = 0
    while made < S(16):
        rows = rng.choice(COMP)
        what, unit = rng.choice(WHAT)
        data = make_series_data(rng, 4, 5)
        body = p(f"The table shows the {what} of four companies over five years (in {unit}).") + table_html(rows, YEARS, data, "Company / Year")
        qs = series_questions(rng, [f"Company {r}" if len(r) <= 2 else r for r in rows], YEARS, data, unit)
        if add_set("qa-tab", body, qs):
            made += 1
    # bar graphs
    made = 0
    while made < S(14):
        rows = rng.choice(COMP)[:3]
        what, unit = rng.choice(WHAT)
        data = make_series_data(rng, 3, 5)
        names = [f"Company {r}" if len(r) <= 2 else r for r in rows]
        body = p(f"The bar graph shows the {what} of three companies over five years (in {unit}).") + bar_svg(YEARS, names, data, unit)
        if add_set("qa-bar", body, series_questions(rng, names, YEARS, data, unit)):
            made += 1
    # line graphs
    made = 0
    while made < S(12):
        rows = rng.choice(COMP)[:2]
        what, unit = rng.choice(WHAT)
        data = make_series_data(rng, 2, 5)
        names = [f"Company {r}" if len(r) <= 2 else r for r in rows]
        body = p(f"The line graph shows the {what} of two companies over five years (in {unit}).") + line_svg(YEARS, names, data, unit)
        if add_set("qa-line", body, series_questions(rng, names, YEARS, data, unit)):
            made += 1
    # pie charts
    PIE = [("Expenditure of a family in a month", ["Food", "Rent", "Education", "Transport", "Savings", "Others"], "₹", 1, "monthly income"),
           ("Expenses of a publishing company on one book", ["Paper", "Printing", "Binding", "Royalty", "Promotion", "Transport"], "₹", 1, "total cost"),
           ("Students enrolled in different courses", ["MBA", "MCA", "B.Tech", "B.Com", "BBA", "BA"], "", 0, "total number of students")]
    made = 0
    while made < S(14):
        title, labels, cur, money, total_word = rng.choice(PIE)
        k = 5 if rng.random() < 0.5 else 6
        labels = labels[:k]
        # percentages that are multiples of 2.5 summing to 100
        cuts = sorted(rng.sample(range(2, 39), k - 1))
        parts = [b_ - a for a, b_ in zip([0] + cuts, cuts + [40])]
        if min(parts) < 2:
            continue
        pcts = [x * 2.5 for x in parts]
        total = rng.choice([40000, 50000, 60000, 80000, 120000, 2400, 3600, 4800])
        if money == 0:
            total = rng.choice([2400, 3600, 4000, 4800, 6000])
        body = p(f"The pie chart shows the distribution of the {total_word} ({cur}{total:,}).".replace("( ", "(")) + pie_svg(labels, pcts, title)
        qs = []
        i = rng.randrange(k)
        v = total * pcts[i] / 100
        a_, w = opts_num(rng, v, pre=cur, spread=max(50, v * 0.25))
        qs.append((f"What is the amount for {labels[i]}?" if money else f"How many students are enrolled in {labels[i]}?", a_, w))
        i = rng.randrange(k)
        deg = pcts[i] * 3.6
        a_, w = opts_num(rng, deg, "°", spread=15)
        qs.append((f"What is the central angle of the sector for {labels[i]}?", a_, w))
        i, j = rng.sample(range(k), 2)
        if pcts[i] != pcts[j]:
            hi, lo = (i, j) if pcts[i] > pcts[j] else (j, i)
            v = (pcts[hi] - pcts[lo]) / pcts[lo] * 100
            a_, w = opts_num(rng, round(v, 2), "%", spread=max(6, v * 0.2))
            qs.append((f"By what percentage is the share of {labels[hi]} more than that of {labels[lo]}?", a_, w))
        i, j = rng.sample(range(k), 2)
        ans = ratio_str(pcts[i], pcts[j])
        qs.append((f"What is the ratio of the share of {labels[i]} to that of {labels[j]}?", ans, wrong_ratios(rng, ans, pcts[i], pcts[j])))
        i, j = rng.sample(range(k), 2)
        v = total * (pcts[i] + pcts[j]) / 100
        a_, w = opts_num(rng, v, pre=cur, spread=max(50, v * 0.2))
        qs.append((f"What is the combined {'amount' if money else 'number'} for {labels[i]} and {labels[j]}?", a_, w))
        rng.shuffle(qs)
        if add_set("qa-pie", body, qs):
            made += 1
    # caselets
    made = 0
    while made < S(12):
        depts = ["Marketing", "Finance", "HR", "Operations"]
        tot = rng.choice([400, 500, 600, 800, 1000, 1200])
        shares = rng.choice([[30, 25, 20, 25], [35, 25, 15, 25], [40, 20, 15, 25], [25, 30, 20, 25], [20, 35, 15, 30]])
        fem = [rng.choice([20, 25, 40, 50, 60, 75]) for _ in depts]
        emp = [tot * s // 100 for s in shares]
        women = [e * f // 100 for e, f in zip(emp, fem)]
        if any(e * f % 100 for e, f in zip(emp, fem)):
            continue
        text = (f"A company has {tot} employees in four departments. {shares[0]}% work in Marketing, {shares[1]}% in Finance, {shares[2]}% in HR and the rest in Operations. "
                f"Women make up {fem[0]}% of Marketing, {fem[1]}% of Finance, {fem[2]}% of HR and {fem[3]}% of Operations.")
        qs = []
        i = rng.randrange(4)
        qs.append((f"How many men work in {depts[i]}?", str(emp[i] - women[i]), [str(x) for x in near_numbers(rng, emp[i] - women[i], 4, spread=max(5, emp[i] * 0.2))]))
        tw = sum(women)
        qs.append(("What is the total number of women in the company?", str(tw), [str(x) for x in near_numbers(rng, tw, 4, spread=max(10, tw * 0.15))]))
        i, j = rng.sample(range(4), 2)
        ans = ratio_str(women[i], women[j]) if women[j] else None
        if ans:
            qs.append((f"What is the ratio of women in {depts[i]} to women in {depts[j]}?", ans, wrong_ratios(rng, ans, women[i], women[j])))
        pctw = tw / tot * 100
        a_, w = opts_num(rng, round(pctw, 2), "%", spread=6)
        qs.append(("What percentage of all employees are women?", a_, w))
        men = [e - x for e, x in zip(emp, women)]
        if men.count(max(men)) == 1:
            best = depts[men.index(max(men))]
            qs.append(("Which department has the most men?", best, [d for d in depts if d != best] + ["Marketing and Finance equally"]))
        if add_set("qa-case", p(text), qs):
            made += 1
    # multiple graphs: bar of totals + table of percentages
    made = 0
    while made < S(10):
        cities = ["Pune", "Mumbai", "Nagpur", "Nashik", "Thane"]
        sold = [rng.randrange(200, 800, 20) for _ in cities]
        online = [rng.choice([20, 25, 30, 40, 45, 50, 60, 75]) for _ in cities]
        if any(s * o % 100 for s, o in zip(sold, online)):
            continue
        body = p("The bar graph shows the number of smartphones sold by a retailer in five cities in a year. The table shows what percentage of those were sold online.") + \
            bar_svg(cities, ["Phones sold"], [sold], "units") + table_html(["Online share (%)"], cities, [online])
        on = [s * o // 100 for s, o in zip(sold, online)]
        off = [s - x for s, x in zip(sold, on)]
        qs = []
        i = rng.randrange(5)
        qs.append((f"How many phones were sold offline in {cities[i]}?", str(off[i]), [str(x) for x in near_numbers(rng, off[i], 4, spread=max(10, off[i] * 0.2))]))
        qs.append(("What is the total number of phones sold online in all five cities?", str(sum(on)), [str(x) for x in near_numbers(rng, sum(on), 4, spread=sum(on) * 0.12)]))
        i, j = rng.sample(range(5), 2)
        ans = ratio_str(on[i], on[j])
        qs.append((f"What is the ratio of online sales in {cities[i]} to online sales in {cities[j]}?", ans, wrong_ratios(rng, ans, on[i], on[j])))
        if on.count(max(on)) == 1:
            best = cities[on.index(max(on))]
            qs.append(("In which city were the most phones sold online?", best, [c for c in cities if c != best]))
        av = sum(off) / 5
        a_, w = opts_num(rng, round(av, 2), spread=av * 0.15)
        qs.append(("What is the average number of phones sold offline per city?", a_, w))
        if add_set("qa-mg", body, qs, d=3):
            made += 1
    b.save()


if __name__ == "__main__":
    build()
