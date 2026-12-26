"""Draw the paper's vector figures at reading-column and handset widths."""
from html import escape
from math import log
from pathlib import Path

INK, MUTED, RULE = "#29261f", "#625d51", "#d8d2c4"
PINE, SIENNA, GOLD = "#354f3e", "#a44326", "#996516"
SERIF = 'font-family="Georgia, Times New Roman, serif"'
SANS = 'font-family="Helvetica Neue, Arial, sans-serif"'


def scale(lo, hi, start, end, logarithmic=False):
    transform = log if logarithmic else float
    a, b = transform(lo), transform(hi)
    return lambda value: start + (transform(value) - a) / (b - a) * (end - start)


class Plate:
    def __init__(self, narrow):
        self.small = narrow
        self.width = 374 if narrow else 780
        self.parts = []

    def text(self, x, y, value, size=14, color=INK, align="start", style=""):
        self.parts.append(
            f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{align}" font-size="{size}" '
            f'fill="{color}" {style}>{escape(value)}</text>')

    def line(self, x, y, x2, y2, color=RULE, weight=1):
        self.parts.append(
            f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'stroke="{color}" stroke-width="{weight}"/>')

    def mark(self, x, y, color, tip="", kind="dot", r=4.5):
        # The silhouette or open centre distinguishes series in monochrome.
        label = f"<title>{escape(tip)}</title>" if tip else ""
        attrs = f'fill="{color}" stroke="white" stroke-width="1" fill-opacity=".92"'
        if kind == "ring":
            attrs = f'fill="white" stroke="{color}" stroke-width="1.8"'
            r -= .9
        if kind == "diamond":
            r *= 1.23
            shape = f'path d="M{x:.1f},{y-r:.1f}l{r},{r} -{r},{r} -{r},-{r}Z"'
        elif kind == "square":
            shape = f'rect x="{x-r:.1f}" y="{y-r:.1f}" width="{2*r}" height="{2*r}"'
        else:
            shape = f'circle cx="{x:.1f}" cy="{y:.1f}" r="{r}"'
        self.parts.append(f'<{shape} {attrs}>{label}</{shape.split()[0]}>')

    def key(self, x, y, title, color, kind):
        self.mark(x+6, y-5, color, kind=kind, r=5)
        self.text(x+19, y, title, 14 if self.small else 15, INK, style=SERIF)

    def lines(self, y, lines, note=False):
        for value in lines:
            self.text(1, y, value, 13 if note else 16 if self.small else 18,
                      MUTED if note else INK, style=SANS if note else SERIF)
            y += 18 if note else 21
        return y

    def save(self, path, title, desc, y, notes):
        self.line(1, y, self.width-1, y)
        height = self.lines(y+22, notes, True) - 10
        w = self.width
        if self.small:
            path = path.with_stem(path.stem + "_narrow")
        header = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {height}" '
                  f'width="{w}" height="{height}" role="img" aria-label="{escape(title)}" {SANS}>'
                  f'<title>{escape(title)}</title><desc>{escape(desc)}</desc>'
                  f'<rect width="{w}" height="{height}" fill="white"/>')
        path.write_text("\n".join([header, *self.parts, "</svg>", ""]), encoding="utf-8", newline="\n")


def axes(p, box, x, y, xticks, yticks):
    left, top, right, bottom = box
    for value, label in yticks:
        pos = y(value)
        p.line(left, pos, right, pos)
        p.text(left-9, pos+4, label, 13, MUTED, "end")
    p.line(left, bottom, right, bottom, MUTED)
    for value, label in xticks:
        pos = x(value)
        p.line(pos, bottom, pos, bottom+5, MUTED)
        p.text(pos, bottom+21, label, 13, MUTED, "middle")


def annotate(p, box, points, names):
    """Reserve room for every mark, then fit a few labels entirely inside the axes."""
    left, top, right, bottom = box
    occupied = [(x-5, y-5, x+5, y+5) for x, y, _ in points]
    for x, y, code in points:
        if code not in names:
            continue
        name = names[code]
        width = sum(4 if c in "ilrt " else 11 if c in "WmM" else 8 for c in name)
        for dx, dy, align in [(9, 4, "start"), (-9, 4, "end"), (0, -10, "middle"),
                              (0, 20, "middle"), (8, -7, "start"), (-8, -7, "end")]:
            x0 = x + dx - {"start":0, "end":width, "middle":width/2}[align]
            a, b, c, d = x0-1, y+dy-12, x0+width+1, y+dy+4
            if a < left or b < top or c > right or d > bottom:
                continue
            if all(c < l or a > r or d < t or b > h for l, t, r, h in occupied):
                p.text(x+dx, y+dy, name, 14, INK, align, SERIF + ' font-style="italic" stroke="white" stroke-width="3" paint-order="stroke"')
                occupied.append((a, b, c, d))
                break


def pay_shares(p, out, data, panel):
    title = "Subscription price as a share of one month of developer pay"
    desc = "Four ChatGPT tiers in 23 countries, ordered by the share of gross monthly pay needed for Plus. Each step on the horizontal axis is a tenfold increase."
    countries = sorted(panel, key=lambda c: data[c]["pwr_plus_dev_pct"])
    tiers = [("go", "Go", GOLD, "ring"), ("plus", "Plus", PINE, "dot"),
             ("pro200", "Pro 200", SIENNA, "diamond"), ("pro500", "Pro 500", INK, "square")]
    w = p.width
    top = p.lines(19, ["100% equals one month’s gross developer pay.", "Each tick marks a tenfold increase."]
                  if p.small else ["100% equals one month’s gross developer pay. Each tick marks a tenfold increase."])
    for i, (_, name, color, kind) in enumerate(tiers):
        us_price = {"Go": " ($8 US)", "Plus": " ($20 US)"}.get(name, "")
        p.key(i*(90 if p.small else 134)+1, top+17, name if p.small else name+us_price, color, kind)
    top += 68
    row = 24 if p.small else 25
    bottom = top + row*(len(countries)-1)
    x = scale(.05, 200, 112 if p.small else 168, w-(9 if p.small else 94), True)
    for v in (.1, 1, 10, 100):
        p.line(x(v), top-13, x(v), bottom+13, MUTED if v==100 else RULE)
        for y in (top-21, bottom+32):
            p.text(x(v), y, f"{v:g}%", 13, INK if v==100 else MUTED, "middle")
    if not p.small:
        p.text(w-6, top-21, "Pro 200", 14, SIENNA, "end", 'font-weight="bold"')
    for i, c in enumerate(countries):
        d = data[c]
        y = top + i*row
        label = d["country"] + (" †" if d["dev_wage_n_2024_2026"] < 30 else "")
        p.text(1, y+5, label, 14 if p.small else 16, style=SERIF)
        p.line(x(d["pwr_go_dev_pct"]), y, x(d["pwr_pro500_dev_pct"]), y, "#aaa18e", 1.3)
        for key, name, color, kind in tiers:
            value = d[f"pwr_{key}_dev_pct"]
            p.mark(x(value), y, color, f'{d["country"]}, {name}: {value:.2f}%', kind, 4.5 if p.small else 5.6)
        if not p.small:
            p.text(w-6, y+5, f'{d["pwr_pro200_dev_pct"]:.1f}%', 15, SIENNA, "end", SERIF)
    notes = (["† Fewer than 30 pay responses. Median gross monthly pay.",
              "OpenAI checkout prices, December 2026. Stack Overflow",
              "Developer Survey, pooled responses from 2024–2026."] if p.small else
             ["† Fewer than 30 pay responses. OpenAI checkout prices, December 2026, as a share of nominal gross monthly pay.",
              "Pay is the pooled median from the Stack Overflow Developer Survey, 2024–2026."])
    p.save(out/"fig1_price_to_developer_pay.svg", title, desc, bottom+49, notes)


def list_prices(p, out, results, story, income, price, countries):
    title = "ChatGPT list price against income"
    desc = "Each country appears once per plan. Go prices rise more with GDP per capita than Plus prices. Both axes are logarithmic."
    n = len(countries)
    w = p.width
    top = p.lines(19, [f"{n} countries, one point per plan in each country.",
                       "Both axes use a logarithmic scale."] if p.small else
                  [f"{n} countries, one point per plan in each country. Both axes use a logarithmic scale."])
    plans = [("Plus", PINE, "dot", "COL SAU BRA IND USA"), ("Go", SIENNA, "diamond", "IND ZAF USA IDN")]
    for i, (name, color, kind, _) in enumerate(plans):
        rate = results["price_income_elasticity"]["ChatGPT "+name]["elasticity"]
        p.key(1 if p.small else 1+390*i, top+16+(24*i if p.small else 0),
              f"{name} price rises {rate:.2f}% per 1% rise in income", color, kind)
    top += 69 if p.small else 45
    bottom = top+(303 if p.small else 325)
    box = (40, top, w-16, bottom)
    x = scale(400, 180000, box[0], box[2], True)
    y = scale(3.5, 36, bottom, top, True)
    ticks = (500, 10000, 100000) if p.small else (500, 2000, 10000, 50000, 100000)
    axes(p, box, x, y, [(v, f"${v:,}") for v in ticks], [(v, f"${v}") for v in (4, 8, 20, 30)])
    points, labels = [], {}
    for name, color, kind, sample in plans:
        for c in countries:
            value = price(c, "ChatGPT "+name)[0]
            a, b = x(income(c, "gdp_pc_usd")), y(value)
            p.mark(a, b, color, f'{story[c]["country"]}, ChatGPT {name}: ${value:.2f}', kind, 3.7 if p.small else 4.7)
            points.append((a, b, (name,c)))
            if c in sample.split():
                labels[name,c] = story[c]["country"]
    annotate(p, box, points, labels)
    p.text(w/2, bottom+47, "Nominal GDP per capita, US dollars", 15, align="middle", style=SERIF)
    notes = (["List prices in US dollars at 25 December 2026 rates,",
              "before tax where added at checkout. OpenAI checkout",
              "files, ExchangeRate-API and World Bank WDI."] if p.small else
             ["List prices in US dollars at 25 December 2026 rates, before tax where added at checkout.",
              "OpenAI checkout files, ExchangeRate-API and World Bank World Development Indicators."])
    p.save(out/"fig2_price_vs_income.svg", title, desc, bottom+66, notes)

def scatter(p, box, x, y, observations, color, story, sample):
    points = []
    for c, xv, yv, detail in observations:
        a, b = x(xv), y(yv)
        p.mark(a, b, color, f'{story[c]["country"]}: {detail}', r=4.4)
        points.append((a, b, c))
    annotate(p, box, points, {c:story[c]["country"] for c in sample.split()})


def requests(p, out, story, income, countries):
    title = "Cost complaints and safety requests against income"
    desc = "Across countries, a smaller share of interviewed Claude users mention cost and a larger share request safety at higher incomes."
    start = p.lines(19, ["Each dot is a country. Claude users were",
                         "interviewed in September and October 2026."]
                    if p.small else ["Each dot is a country. Claude users were interviewed in September and October 2026."])
    panels = [("Cost as the main barrier to access", "cost_main_share_pct", 12, SIENNA),
              ("Safer AI development", "safer_people", 60, PINE)]
    for i, (heading, key, maximum, color) in enumerate(panels):
        observations = []
        for c in countries:
            try:
                value = float(story[c][key])
            except (ValueError, TypeError):
                continue
            if key == "safer_people":
                value = 100 * int(value) / int(story[c]["n_interviews"])
            observations.append((c, income(c, "gdp_pc_usd"), value, f"{value:.1f}%"))
        left = 1 if p.small else 1+i*397
        top = start+82+(i*374 if p.small else 0)
        bottom = top+(228 if p.small else 290)
        right = left+346
        p.text(left, top-51, heading, 21, color, style=SERIF+' font-weight="bold"')
        p.text(left, top-29, f"Share of interviewees in each of {len(observations)} countries", 14, MUTED)
        box = (left+40, top, right, bottom)
        x = scale(400, 170000, box[0], right, True)
        y = scale(0, maximum, bottom, top)
        axes(p, box, x, y, [(v, f"${v:,}") for v in (1000, 10000, 100000)],
             [(v, f"{v}%") for v in range(0, maximum+1, maximum//3)])
        scatter(p, box, x, y, observations, color, story, "USA DEU IND BRA NGA TUR SGP SAU")
        p.text(left+185, bottom+45, "Nominal GDP per capita, US$ (log scale)", 15, align="middle", style=SERIF)
    notes = (["Anthropic, What half a million people want from AI,",
              "10 December 2026. World Bank WDI."] if p.small else
             ["Anthropic, What half a million people want from AI, 10 December 2026. World Bank World Development Indicators."])
    p.save(out/"fig3_cost_and_safety_vs_income.svg", title, desc, bottom+65, notes)


def builders(p, out, results, story, panel, price, countries, wage, survey):
    title = "Builders: price requests and Chinese model use"
    desc = "The first panel compares requests for lower prices by last AI use. The second shows Chinese model use against the share of pay needed for Plus."
    data = results["builders_by_country"]
    selected = sorted((c for c in panel if data[c]["n_builders"] >= 50 and data[c]["n_others"] >= 50),
                      key=lambda c: -data[c]["others_pct"])
    p.text(1, 22, "Who asks for lower prices?", 22, style=SERIF+' font-weight="bold"')
    p.text(1, 47, "Share of Anthropic interviewees by last AI use", 14, MUTED)
    p.key(1, 76, "Software", SIENNA, "dot")
    p.key(112, 76, "Other uses", INK, "ring")
    x = scale(0, 30, 117, 353)
    top, step = 111, 21
    bottom = top+(len(selected)-1)*step+11
    for v in (0, 10, 20, 30):
        p.line(x(v), top-12, x(v), bottom)
        p.text(x(v), bottom+21, f"{v}%", 13, MUTED, "middle")
    for i, c in enumerate(selected):
        y = top + i*step
        name = story[c]["country"]
        a, b = data[c]["others_pct"], data[c]["builders_pct"]
        p.text(1, y+5, name, 14, style=SERIF)
        p.line(x(a), y, x(b), y, MUTED, 1.4)
        p.mark(x(a), y, INK, f"{name} others {a:.1f}%", "ring", 5)
        p.mark(x(b), y, SIENNA, f"{name} builders {b:.1f}%", r=4.8)
    observations = []
    for c in countries:
        if c in survey and c in wage and survey[c][0] >= 25:
            n, used = survey[c][:2]
            share = 100 * used/n
            observations.append((c, 100*price(c, "ChatGPT Plus")[1]/wage[c], share, f"{share:.0f}% of {n}"))
    left = 1 if p.small else 410
    offset = bottom+50 if p.small else 0
    p.text(left, offset+22, "Use of Chinese models", 22, style=SERIF+' font-weight="bold"')
    p.text(left, offset+47, "Share using at least one Chinese model vendor", 14, MUTED)
    p.text(left, offset+68, f"Developers in {len(observations)} countries, one dot per country.", 14, MUTED)
    top = offset+100
    bottom = top+277 if p.small else bottom-25
    box = (left+42, top, left+348, bottom)
    x = scale(.1, 10, box[0], box[2], True)
    y = scale(0, 70, bottom, top)
    axes(p, box, x, y, [(v, f"{v:g}%") for v in (.1, 1, 10)], [(v, f"{v}%") for v in (0,20,40,60)])
    scatter(p, box, x, y, observations, PINE, story, "USA NGA KEN IDN VNM IND BRA DEU ZAF EGY GBR")
    p.text(left+184, bottom+47, "Plus as a share of monthly developer pay (log scale)", 14, align="middle", style=SERIF)
    notes = (["Anthropic public interviews with at least 50 people per",
              "group in each country. Stack Overflow Developer Survey",
              "2026, at least 25 responses per country. OpenAI prices."] if p.small else
             ["Anthropic public interviews, at least 50 people per group in each country. Stack Overflow Developer Survey 2026,",
              "at least 25 responses per country. OpenAI checkout prices."])
    p.save(out/"fig4_builders.svg", title, desc, bottom+68, notes)


def draw(ROOT, D, P, R, story, W, price, allc, wage, dsw):
    out = Path(ROOT) / "figures"
    out.mkdir(exist_ok=True)
    for narrow in (False, True):
        pay_shares(Plate(narrow), out, D, P)
        list_prices(Plate(narrow), out, R, story, W, price, allc)
        requests(Plate(narrow), out, story, W, allc)
        builders(Plate(narrow), out, R, story, P, price, allc, wage, dsw)
