"""Draws the animated panels in assets/. Run: python3 tools/build_panels.py

Each panel comes in light and dark, desktop and mobile. GitHub shows SVGs as
images, so they can't load fonts or run scripts: all motion is CSS, and every
animation must end on (or fall back to) a complete picture.
"""
import html
import json
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"

THEMES = {
    "dark": dict(bg="#0b111c", bar="#111927", line="#2c3240", edge="#3a3f4a", text="#f1ece1", mute="#8f97a5",
                 gold="#e6be6a", jade="#4fb794", faint="#2b3444", off="#1c2535", right="#e6be6a", wrong="#dd4b2c"),
    "light": dict(bg="#fcfaf5", bar="#f4efe4", line="#e0d6c1", edge="#d3c7ad", text="#1b2230", mute="#666c78",
                  gold="#966712", jade="#1d7d5b", faint="#cfc8b8", off="#ebe5d8", right="#dda83f", wrong="#ad2a17"),
}


def width(mobile):
    return 440 if mobile else 880


def frame(mobile, height, title, body, c, css, label):
    w = width(mobile)
    lights = "".join(f'<circle cx="{22 + i * 17}" cy="18" r="4.5" fill="none" stroke="{c["mute"]}" stroke-opacity=".6"/>'
                     for i in range(3))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {height}" width="{w}" height="{height}" role="img" aria-label="{html.escape(label)}">
<style>text{{font-family:{MONO};font-size:14px;fill:{c["text"]};white-space:pre}}.m{{fill:{c["mute"]}}}.g{{fill:{c["gold"]}}}.s{{font-size:12.5px}}.b{{font-size:24px;font-weight:600}}
@keyframes on{{from{{fill-opacity:0}}to{{fill-opacity:1}}}}
@keyframes up{{from{{opacity:0;transform:translateY(5px)}}to{{opacity:1;transform:none}}}}
@keyframes blink{{0%,49%{{fill-opacity:1}}50%,100%{{fill-opacity:0}}}}
.k{{animation:on .01s linear both}}.u{{animation:up .55s cubic-bezier(.2,.7,.2,1) both}}
{css}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<rect x=".5" y=".5" width="{w - 1}" height="{height - 1}" rx="11" fill="{c["bg"]}" stroke="{c["edge"]}"/>
<path d="M1 36V12A11 11 0 0 1 12 1H{w - 12}A11 11 0 0 1 {w - 1} 12V36Z" fill="{c["bar"]}"/><path d="M1 36.5H{w - 1}" stroke="{c["line"]}"/>
{lights}<text class="m" x="{w / 2:g}" y="22.5" text-anchor="middle" style="font-size:12px">{title}</text>
{body}</svg>
'''


def typed(x, y, command, start, step=.055, prompt_at=None):
    """A command that types itself, one character at a time.

    Characters fade in individually because the reader's monospace font, and so
    its character width, is unknown: a sliding mask would not line up.
    """
    prompt_at = max(start - .25, 0) if prompt_at is None else prompt_at
    chars = "".join(f'<tspan class="k" style="animation-delay:{start + i * step:.2f}s">{html.escape(ch)}</tspan>'
                    for i, ch in enumerate(command))
    return f'<text x="{x}" y="{y}"><tspan class="g k" style="animation-delay:{prompt_at:.2f}s">$ </tspan>{chars}</text>'


def rise(delay, body):
    return f'<g class="u" style="animation-delay:{delay:g}s">{body}</g>'


def dots(points):
    """Round-capped zero-length strokes: one path for many dots."""
    return "".join(f"M{x:g} {y:g}h0" for x, y in points)


LETTERS = {
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "C": ["01110", "10001", "10000", "10000", "10000", "10001", "01110"],
}


def hero(c, mobile):
    cols, rows, step, left, top, pad = (26, 18, 14.6, 37.5, 62, 2) if mobile else (26, 20, 9.6, 34, 96, 3)
    small, big = (4.6, 9.6) if mobile else (3.4, 6.6)
    lit = {(offset + col * 2 + i, pad + row * 2 + j)
           for offset, letter in ((2, "A"), (14, "C"))
           for row, bits in enumerate(LETTERS[letter]) for col, bit in enumerate(bits) if bit == "1"
           for i in (0, 1) for j in (0, 1)}
    diagonals = {}
    for x in range(cols):
        for y in range(rows):
            diagonals.setdefault((x + y, (x, y) in lit), []).append((round(left + x * step, 1), round(top + y * step, 1)))
    body = "".join(f'<path class="{"n" if on else "o"}" style="animation-delay:{d * .055:.2f}s,{2.5 + d * .055:.2f}s" d="{dots(p)}"/>'
                   for (d, on), p in sorted(diagonals.items(), key=lambda kv: (kv[0][1], kv[0][0])))
    x, y = (28, 356) if mobile else (330, 74)
    body += typed(x, y, "whoami", .5)
    body += rise(1.1, f'<text x="{x}" y="{y + 40}" style="font-size:33px;font-weight:600;letter-spacing:-.6px">Akanksh Caimi</text>')
    body += rise(1.3, f'<text class="g" x="{x}" y="{y + 67}" style="font-size:15.5px">Applied AI and software engineer</text>')
    body += typed(x, y + 110, "cat education.txt", 2.1)
    for i, (award, subject, place, year) in enumerate((
            ("MSc", "Applied Artificial Intelligence", "University of Warwick", 2026),
            ("B.Tech", "Computer Science and Engineering", "IIT Ropar", 2025))):
        row = y + 139 + i * 48
        where = f"{place}, {year}" if mobile else place
        side = "" if mobile else f'<text class="m" x="846" y="{row}" text-anchor="end">{year}</text>'
        body += rise(3.3 + i * .3, f'<text class="g" x="{x}" y="{row}">{award}</text><text x="{x + 74}" y="{row}">{subject}</text>'
                                   f'{side}<text class="m" x="{x + 74}" y="{row + 20}">{where}</text>')
    body += f'<text x="{x}" y="{y + 244}"><tspan class="g k" style="animation-delay:4.4s">$ </tspan><tspan class="cur">█</tspan></text>'
    css = f'''.o,.n{{fill:none;stroke-linecap:round}}
.o{{stroke:{c["off"]};stroke-width:{small};animation:grow0 .4s ease-out both,wave0 9s ease-in-out infinite}}
.n{{stroke:{c["gold"]};stroke-width:{big};animation:grow1 .5s ease-out both,wave1 9s ease-in-out infinite}}
@keyframes grow0{{from{{stroke-width:0}}}}@keyframes grow1{{from{{stroke-width:0}}}}
@keyframes wave0{{0%,14%,100%{{stroke:{c["off"]};stroke-width:{small}}}6%{{stroke:{c["faint"]};stroke-width:{small * 1.45:.1f}}}}}
@keyframes wave1{{0%,14%,100%{{stroke-width:{big}}}6%{{stroke-width:{big * 1.32:.1f}}}}}
.cur{{fill:{c["gold"]};animation:on .01s linear 4.4s both,blink 1.1s step-end 4.6s infinite}}'''
    return frame(mobile, y + 270, "akanksh@github: ~", body, c, css,
                 "Akanksh Caimi, applied AI and software engineer. MSc Applied Artificial Intelligence, University of Warwick, "
                 "2026. B.Tech Computer Science and Engineering, IIT Ropar, 2025.")


RESULTS = json.loads((ROOT / "tools/abstention_results.json").read_text())


def abstention(c, mobile):
    """Real graded outcomes: one dot per question, one scene per threshold."""
    thresholds, questions = RESULTS["thresholds"], RESULTS["questions"]
    last = len(thresholds) - 1
    hold, total = 2.6, 2.6 * len(thresholds) + 1.6
    per_col, step, left, size = (20, 15.9, 29.2, 9.6) if mobile else (10, 16.5, 35.5, 10)
    x0 = 28 if mobile else 34
    numbers_y = 440 if mobile else 296
    slide_x, slide_w, slide_y = (35, 370, 490) if mobile else (640, 206, 290)
    body = typed(x0, 72, "ask-mistral --required-confidence ", .4, .03)
    body += f'<path d="M{slide_x} {slide_y}h{slide_w}" stroke="{c["line"]}" stroke-width="2" stroke-linecap="round"/>'
    css = ""
    for i, t in enumerate(thresholds):
        start, end = i * hold / total * 100, (i + 1) * hold / total * 100
        fade = .5 / total * 100
        if i == 0:
            keys = f"0%,{end - fade:.2f}%{{opacity:1}}{end:.2f}%,99.9%{{opacity:0}}100%{{opacity:1}}"
        elif i == last:
            keys = f"0%,{start - fade:.2f}%{{opacity:0}}{start:.2f}%,98%{{opacity:1}}100%{{opacity:0}}"
        else:
            keys = f"0%,{start - fade:.2f}%{{opacity:0}}{start:.2f}%,{end - fade:.2f}%{{opacity:1}}{end:.2f}%,100%{{opacity:0}}"
        css += f"@keyframes f{i}{{{keys}}}.f{i}{{opacity:{int(i == last)};animation:f{i} {total}s linear 1.6s infinite both}}"
        scene = ""
        for grade, colour, width_ in (("N", c["faint"], size / 2), ("C", c["right"], size), ("I", c["wrong"], size)):
            points = [(round(left + (k // per_col) * step, 1), round(100 + (k % per_col) * step, 1))
                      for k, q in enumerate(questions) if q[i] == grade]
            scene += f'<path d="{dots(points)}" fill="none" stroke-linecap="round" stroke="{colour}" stroke-width="{width_:g}"/>'
        scene += f'<text x="{x0 + 304}" y="72" class="g" style="font-weight:600">{t:.2f}</text>'
        for j, (grade, colour, name) in enumerate((("C", c["gold"], "right"), ("I", c["wrong"], "wrong"), ("N", c["mute"], "“I don’t know”"))):
            x = x0 + j * (120 if mobile else 176)
            lx, ly = (x, numbers_y + 20) if mobile else (x + 52, numbers_y - 1)
            count = sum(q[i] == grade for q in questions)
            scene += f'<text class="b" x="{x}" y="{numbers_y}" style="fill:{colour}">{count}</text><text class="m" x="{lx}" y="{ly}">{name}</text>'
        scene += f'<circle cx="{slide_x + t / .9 * slide_w:.1f}" cy="{slide_y}" r="7" fill="{c["gold"]}"/>'
        body += f'<g class="f{i}">{scene}</g>'
    return frame(mobile, 516 if mobile else 322, "llm-abstention", body, c, css,
                 "500 trivia questions put to a fine-tuned Mistral-7B. As the required confidence rises from 0 to 0.9, "
                 "wrong answers fall from 146 to 15 and declined questions rise from 11 to 287.")


# Sample week: (day, start row, length in rows, accepted). A row is three hours.
BOOKINGS = [(0, .4, 1.1, True), (1, 2.7, 1, True), (2, 1, .9, True), (3, 2.2, 1.4, False),
            (4, .3, 1.6, True), (5, 1.1, 2.4, True), (6, .6, 1.2, True), (2, 2.6, 1.1, True)]


def bookings(c, mobile):
    x0, left, day_w, top, row_h, right = (28, 80, 47.4, 142, 34, 412) if mobile else (34, 92, 107.7, 120, 26, 846)
    body = typed(x0, 72, "flask --app app auto-decline", 7.2, .04, prompt_at=.2)
    log_x, log_y = (x0, 94) if mobile else (314, 72)
    body += f'<text class="m k" x="{log_x}" y="{log_y}" style="animation-delay:8.8s">Auto-decline run: 1 declined.</text>'
    for i, day in enumerate("Mon Tue Wed Thu Fri Sat Sun".split()):
        body += f'<text class="m s" x="{left + i * day_w + 6:.1f}" y="{top - 14}">{day}</text>'
    for i, hour in enumerate(("09:00", "12:00", "15:00", "18:00", "21:00")):
        y = top + i * row_h
        body += f'<text class="m s" x="{x0}" y="{y + 4}">{hour}</text><path d="M{left} {y + .5}H{right}" stroke="{c["line"]}"/>'
    body += "".join(f'<path d="M{left + i * day_w:.1f} {top}V{top + 4 * row_h}" stroke="{c["line"]}"/>' for i in range(8))
    gap = 3 if mobile else 5
    for i, (day, row, length, accepted) in enumerate(BOOKINGS):
        box = (f'x="{left + day * day_w + gap:.1f}" y="{top + row * row_h:.1f}" '
               f'width="{day_w - 2 * gap:.1f}" height="{length * row_h:.1f}" rx="4"')
        fate = "" if accepted else ' class="gone"'
        body += rise(round(1 + i * .55, 2), f'<rect {box} fill="{c["bg"]}" stroke="{c["gold"]}" stroke-dasharray="4 3"{fate}/>')
        if accepted:
            body += f'<rect class="u" style="animation-delay:{3.6 + i * .4:.1f}s" {box} fill="{c["jade"]}"/>'
    legend = (("requested", f'fill="none" stroke="{c["gold"]}" stroke-dasharray="4 3"'),
              ("accepted", f'fill="{c["jade"]}"'),
              ("no reply in 48 hours, declined", f'fill="none" stroke="{c["mute"]}" stroke-opacity=".6" stroke-dasharray="4 3"'))
    base = top + 4 * row_h + 30
    spots = ((left, base), (left + 120, base), (left, base + 24)) if mobile else ((left, base), (left + 116, base), (left + 222, base))
    for (name, style), (x, y) in zip(legend, spots):
        body += f'<rect x="{x}" y="{y - 10}" width="14" height="11" rx="2.5" {style}/><text class="m s" x="{x + 22}" y="{y}">{name}</text>'
    css = (f'.gone{{stroke:{c["mute"]};opacity:.4;animation:gone .8s ease 9s both}}'
           f'@keyframes gone{{from{{stroke:{c["gold"]};opacity:1}}to{{stroke:{c["mute"]};opacity:.4}}}}')
    return frame(mobile, base + (44 if mobile else 20), "community-centre-website", body, c, css,
                 "A sample week of hall bookings: requests arrive, most are accepted, and one left unanswered for 48 hours "
                 "is declined automatically.")


# Lot numbers per block, copied from the game. 0 is a building that is never for sale.
BLOCKS = [
    ("Baxter St", 4, [0, 1, 2, 0, 0, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 0, 13, 14, 15, 0]),
    ("Mulberry St", 3, [16, 17, 18, 19, 20, 21, 22, 23, 0, 24, 25, 0, 26, 27, 0]),
    ("Mott St", 4, [28, 29, 30, 0, 31, 32, 33, 0, 34, 35, 36, 0, 0, 37, 38, 39, 0, 40, 41, 42]),
    ("Elizabeth St", 4, [43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 0, 0, 55, 56, 0, 0, 57, 58]),
    ("Bayard St", 3, [59, 60, 0, 61, 62, 0, 63, 64, 65, 66, 67, 68, 0, 69, 70]),
    ("Pell St", 4, [71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 0]),
]
# The game's shop colours and the most lots each shop can fill.
SHOPS = [("#ac3031", 3), ("#00606a", 3), ("#c25485", 3), ("#186b45", 4), ("#dc701c", 4), ("#b4d3e3", 4),
         ("#deba42", 5), ("#21abb8", 5), ("#d5aa4f", 5), ("#68101f", 6), ("#4b3860", 6), ("#636a71", 6)]


def chinatown(c, mobile):
    rng = random.Random(11)
    size, gap, x0 = (31, 21, 28) if mobile else (31, 25, 35)
    body, spot, where = typed(x0, 72, "open chinatown", .4), {}, {}
    x, y = x0, 94
    for b, (street, cols, grid) in enumerate(BLOCKS):
        if mobile and b == 3:
            x, y = x0, 94 + 5 * size + 46
        for i, lot in enumerate(grid):
            if lot:
                spot[lot] = (x + i % cols * size, y + i // cols * size)
                where[lot] = (b, i % cols, i // cols)
        body += f'<text class="m s" x="{x}" y="{y + 5 * size + 20}">{street}</text>'
        x += cols * size + gap

    def tile(lot, colour):
        return f'<rect x="{spot[lot][0] + 1}" y="{spot[lot][1] + 1}" width="{size - 2}" height="{size - 2}" rx="3" fill="{colour}"/>'

    def neighbours(lot):
        b, col, row = where[lot]
        return [o for o, (b2, c2, r2) in where.items() if b2 == b and abs(c2 - col) + abs(r2 - row) == 1]

    body += "".join(tile(lot, c["off"]) for lot in spot)
    free, css, years, per_year = set(spot), "", 6, 2.1
    total = years * per_year + 3
    for n in range(years):
        start = n * per_year / total * 100
        end = (n + 1) * per_year / total * 100 if n < years - 1 else 98
        css += (f"@keyframes y{n}{{0%,{start:.2f}%{{opacity:0}}{start + 3:.2f}%,96%{{opacity:1}}100%{{opacity:0}}}}"
                f".y{n}{{animation:y{n} {total}s ease 1.4s infinite both}}"
                f"@keyframes l{n}{{0%,{max(start - .01, 0):.2f}%{{opacity:0}}{start + .01:.2f}%,{end - .02:.2f}%{{opacity:1}}{end:.2f}%,100%{{opacity:0}}}}"
                f".l{n}{{opacity:{int(n == years - 1)};animation:l{n} {total}s linear 1.4s infinite both}}")
        tiles = ""
        for _ in range(4 if n else 3):
            colour, most = rng.choice(SHOPS)
            shop, want = [rng.choice(sorted(free))], rng.randint(2, min(most, 4))
            while len(shop) < want:
                options = sorted({o for lot in shop for o in neighbours(lot) if o in free and o not in shop})
                if not options:
                    break
                shop.append(rng.choice(options))
            free -= set(shop)
            tiles += "".join(tile(lot, colour) for lot in shop)
        body += (f'<g class="y{n}">{tiles}</g><text class="l{n} g" x="{width(mobile) - x0}" y="72" text-anchor="end" '
                 f'style="font-weight:600">{1965 + n}</text>')
    return frame(mobile, y + 5 * size + 41, "chinatown", body, c, css,
                 "The Chinatown board: 85 lots across six blocks filling with shops from 1965 to 1970.")


if __name__ == "__main__":
    ASSETS.mkdir(exist_ok=True)
    for theme, colours in THEMES.items():
        for draw in (hero, abstention, bookings, chinatown):
            for mobile in (False, True):
                path = ASSETS / f"{draw.__name__}-{theme}{'-mobile' if mobile else ''}.svg"
                path.write_text(draw(colours, mobile), encoding="utf-8")
                print(f"{path.name}: {path.stat().st_size / 1024:.0f} KB")
