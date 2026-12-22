"""Draws the panels in assets/. Run: python3 tools/build_panels.py

Each panel comes in light and dark, wide and compact. The compact one serves
phones and part-width windows, where a profile README is only 300 to 600px
wide; the README picks between them. GitHub shows SVGs as
images, so they can't load fonts, files or scripts: logos are inlined from
logos.json, and the hero's motion is CSS that ends on a complete picture.
"""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"

THEMES = {
    "dark": dict(bg="#0b111c", bar="#111927", line="#2c3240", edge="#3a3f4a", text="#f1ece1", mute="#8f97a5",
                 gold="#e6be6a", untuned="#8f97a5", faint="#2b3444", off="#1c2535"),
    "light": dict(bg="#fcfaf5", bar="#f4efe4", line="#e0d6c1", edge="#d3c7ad", text="#1b2230", mute="#666c78",
                  gold="#966712", untuned="#8b919c", faint="#cfc8b8", off="#ebe5d8"),
}


def width(mobile):
    return 360 if mobile else 880


def size_attrs(mobile, height):
    """The compact panels are drawn at 360 and shown up to 440 wide."""
    w = width(mobile)
    shown = 440 if mobile else 880
    return f'viewBox="0 0 {w} {height}" width="{shown}" height="{round(height * shown / w)}"'


def frame(mobile, height, title, body, c, css, label):
    w = width(mobile)
    lights = "".join(f'<circle cx="{22 + i * 17}" cy="18" r="4.5" fill="none" stroke="{c["mute"]}" stroke-opacity=".6"/>'
                     for i in range(3))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" {size_attrs(mobile, height)} role="img" aria-label="{html.escape(label)}">
<style>text{{font-family:{MONO};font-size:14px;fill:{c["text"]};white-space:pre}}.m{{fill:{c["mute"]}}}.g{{fill:{c["gold"]}}}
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
    cols, rows, step, left, top, pad = (26, 18, 11.9, 31.2, 60, 2) if mobile else (26, 20, 9.6, 34, 96, 3)
    small, big = (3.8, 7.8) if mobile else (3.4, 6.6)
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
    x, y = (24, 302) if mobile else (330, 74)
    body += typed(x, y, "whoami", .5)
    body += rise(1.1, f'<text x="{x}" y="{y + 40}" style="font-size:33px;font-weight:600;letter-spacing:-.6px">Akanksh Caimi</text>')
    body += rise(1.3, f'<text class="g" x="{x}" y="{y + 67}" style="font-size:15.5px">Applied AI and Software Engineer</text>')
    body += typed(x, y + 110, "cat education.txt", 2.1)
    for i, (award, subject, place, year) in enumerate((
            ("MSc", "Applied Artificial Intelligence", "University of Warwick", "2025-26"),
            ("B.Tech", "Computer Science and Engineering", "IIT Ropar", "2021-25"))):
        row = y + 139 + i * (74 if mobile else 48)
        sx, sy = (x, row + 21) if mobile else (x + 74, row)
        body += rise(3.3 + i * .3, f'<text class="g" x="{x}" y="{row}">{award}</text><text x="{sx}" y="{sy}">{subject}</text>'
                                   f'<text class="m" x="{336 if mobile else 846}" y="{row}" text-anchor="end">{year}</text>'
                                   f'<text class="m" x="{sx}" y="{sy + 20}">{place}</text>')
    end = y + (296 if mobile else 244)
    body += f'<text x="{x}" y="{end}"><tspan class="g k" style="animation-delay:4.4s">$ </tspan><tspan class="cur">█</tspan></text>'
    css = f'''.o,.n{{fill:none;stroke-linecap:round}}
.o{{stroke:{c["off"]};stroke-width:{small};animation:grow0 .4s ease-out both,wave0 9s ease-in-out infinite}}
.n{{stroke:{c["gold"]};stroke-width:{big};animation:grow1 .5s ease-out both,wave1 9s ease-in-out infinite}}
@keyframes grow0{{from{{stroke-width:0}}}}@keyframes grow1{{from{{stroke-width:0}}}}
@keyframes wave0{{0%,14%,100%{{stroke:{c["off"]};stroke-width:{small}}}6%{{stroke:{c["faint"]};stroke-width:{small * 1.45:.1f}}}}}
@keyframes wave1{{0%,14%,100%{{stroke-width:{big}}}6%{{stroke-width:{big * 1.32:.1f}}}}}
.cur{{fill:{c["gold"]};animation:on .01s linear 4.4s both,blink 1.1s step-end 4.6s infinite}}'''
    return frame(mobile, end + 26, "akanksh@github: ~", body, c, css,
                 "Akanksh Caimi, Applied AI and Software Engineer. MSc Applied Artificial Intelligence, University of Warwick, "
                 "2025-26. B.Tech Computer Science and Engineering, IIT Ropar, 2021-25.")


LOGOS = json.loads((ROOT / "tools/logos.json").read_text())
LOGOS["reactnative"] = {**LOGOS["react"], "label": "React Native", "color": "#20232A", "glyph": "#61DAFB"}
LOGOS["amazonwebservices"]["glyph"] = "#FF9900"


def luminance(colour):
    channels = [int(colour[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    r, g, b = (v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in channels)
    return .2126 * r + .7152 * g + .0722 * b


def contrast(a, b):
    low, high = sorted((luminance(a), luminance(b)))
    return (high + .05) / (low + .05)


def tile(key, x, y, size, c, outline=False):
    """A technology's logo on a square of its brand colour, or outlined if it isn't in use yet."""
    logo = LOGOS[key]
    if outline:
        fill, edge = c["bg"], c["edge"]
        glyph = logo["color"] if contrast(logo["color"], c["bg"]) >= 3 else c["text"]
    else:
        fill = logo["color"]
        glyph = logo.get("glyph") or ("#ffffff" if contrast(fill, "#ffffff") >= 2.4 else "#14181f")
        edge = c["edge"] if contrast(fill, c["bg"]) < 1.6 else fill
    inner = size * .56
    move = f"translate({x + (size - inner) / 2:.2f} {y + (size - inner) / 2:.2f}) scale({inner / logo['box']:.5f})"
    paths = "".join(f'<path d="{d}"/>' for d in logo["paths"])
    dash = ' stroke-dasharray="3 3"' if outline else ""
    return (f'<rect x="{x + .5:g}" y="{y + .5:g}" width="{size - 1}" height="{size - 1}" rx="{size * .23:.1f}" fill="{fill}" stroke="{edge}"{dash}/>'
            f'<g transform="{move}" fill="{glyph}">{paths}</g>')


def text(x, y, content, cls="", anchor="", size=None):
    attrs = (f' class="{cls}"' if cls else "") + (f' text-anchor="{anchor}"' if anchor else "") + (f' style="font-size:{size}px"' if size else "")
    return f'<text x="{x:g}" y="{y:g}"{attrs}>{html.escape(content, quote=False)}</text>'


def panel(mobile, height, body, c, label):
    """A still panel: names in GitHub's own font, code in monospace."""
    w = width(mobile)
    base, title, code = (15, 16.5, 13.5) if mobile else (13, 14.5, 12)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" {size_attrs(mobile, height)} role="img" aria-label="{html.escape(label)}">
<style>text{{font-family:{SANS};font-size:{base}px;fill:{c["text"]};white-space:pre}}.t{{font-size:{title}px;font-weight:600}}.m{{fill:{c["mute"]}}}.c{{font-family:{MONO};font-size:{code}px}}.h{{stroke:{c["bg"]};stroke-width:6px;stroke-linejoin:round;paint-order:stroke}}</style>
<defs><marker id="a" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="8" markerHeight="8" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 .5 7.5 4 0 7.5Z" fill="{c["gold"]}"/></marker></defs>
<rect x=".5" y=".5" width="{w - 1}" height="{height - 1}" rx="11" fill="{c["bg"]}" stroke="{c["edge"]}"/>
{body}</svg>
"""


STACK = (
    ("Languages", "python typescript javascript go java cplusplus c gnubash"),
    ("AI and ML", "pytorch huggingface langchain tensorflow keras scikitlearn opencv jupyter"),
    ("Frontend", "react reactnative expo vuedotjs nextdotjs tailwindcss vite shadcnui"),
    ("Backend", "flask django nodedotjs express socketdotio webrtc gunicorn sentry"),
    ("Data", "postgresql redis sqlite mongodb firebase neon pandas numpy"),
    ("Cloud and CI", "docker googlecloud azure amazonwebservices git githubactions pytest vitest"),
    ("Learning next", "langgraph modelcontextprotocol crewai pydantic fastapi kubernetes terraform mlflow"),
)


def stack(c, mobile):
    cols, left, pitch, size, row_h, head = (4, 16, 82, 46, 84, 36) if mobile else (8, 166, 86, 46, 90, 0)
    body, y = "", 6
    for i, (group, keys) in enumerate(STACK):
        keys = keys.split()
        if i:
            body += f'<path d="M{16 if mobile else 28} {y + .5}H{344 if mobile else 852}" stroke="{c["line"]}"/>'
        body += text(20, y + 28, group, "t") if mobile else text(28, y + 42, group, "t")
        for k, key in enumerate(keys):
            cx, top = left + (k % cols + .5) * pitch, y + head + (k // cols) * row_h + 14
            body += tile(key, cx - size / 2, top, size, c, outline=group == "Learning next")
            body += text(cx, top + size + (19 if mobile else 18), LOGOS[key]["label"], anchor="middle", size=13.5 if mobile else 12.5)
        y += head + -(-len(keys) // cols) * row_h + (10 if mobile else 0)
    names = " ".join(f"{group}: {', '.join(LOGOS[k]['label'] for k in keys.split())}." for group, keys in STACK)
    return panel(mobile, y + 6, body, c, names)


def metrics(mobile, tiles):
    """Padding, logo size, distance from the top to the title, line height."""
    pad, size, first, bare, step = (18, 32, 24, 14, 22) if mobile else (14, 26, 21, 12, 19)
    return pad, size, pad + (size + first if tiles else bare), step


def node_height(mobile, tiles, title, lines):
    pad, _, head, step = metrics(mobile, tiles)
    return round(head + sum(step if line else step * .45 for line in lines) + pad)


def node(x, y, w, h, c, mobile, tiles, title, lines):
    pad, size, head, step = metrics(mobile, tiles)
    spare = (h - node_height(mobile, tiles, title, lines)) / max(1, lines.count("")) if "" in lines else 0
    body = f'<rect x="{x + .5}" y="{y + .5}" width="{w - 1}" height="{h - 1}" rx="9" fill="{c["bar"]}" stroke="{c["line"]}"/>'
    body += "".join(tile(key, x + pad + i * (size + 6), y + pad, size, c) for i, key in enumerate(tiles))
    row = y + head
    body += text(x + pad, row, title, "t")
    for line in lines:
        cls, content = ("c", line[1:]) if line.startswith("`") else ("m", line)
        row += step if content else step * .45 + spare
        if content:
            body += text(x + pad, row, content, cls)
    return body


def arrow(points, c):
    return f'<path d="M{" L".join(f"{x:g} {y:g}" for x, y in points)}" fill="none" stroke="{c["gold"]}" stroke-width="1.75" marker-end="url(#a)"/>'


def system(c, mobile, client, server, store, source, worker, forward, link, strip, label, zone=None):
    """Two flows that meet at one store: the shape both applications share.

    client -> server -> store on top. Below, `forward` says which way the second
    flow runs: source -> worker -> store, or back out of the store.
    """
    top_labels, low_labels = link["top"], link["low"]
    body = ""
    if mobile:
        x, w, y, gap = 16, 328, 18, 52
        if zone:
            tiles, title, detail = zone
            body += "".join(tile(k, x + i * 38, y, 32, c) for i, k in enumerate(tiles)) + text(x, y + 56, title, "t") + text(x, y + 78, detail, "m")
            y += 96
        order = [client, server, store, worker, source]
        labels = top_labels + low_labels[::-1]
        for i, spec in enumerate(order):
            h = node_height(True, *spec)
            body += node(x, y, w, h, c, True, *spec)
            y += h
            if i < 4:
                down = i < 2 or not forward
                ends = [(x + 34, y + 6), (x + 34, y + gap - 6)]
                body += arrow(ends if down else ends[::-1], c)
                body += text(x + 52, y + gap / 2 + 5, labels[i], "c")
                y += gap
        strip_body, strip_h = strip(c, True, y + 28)
        return panel(True, round(y + 28 + strip_h), body + strip_body, c, label)

    ax, aw, bx, bw, sx, sw = (46, 178, 302, 250, 634, 218) if zone else (28, 192, 298, 258, 634, 218)
    y1, h1 = 88 if zone else 28, max(node_height(False, *client), node_height(False, *server))
    h2 = max(node_height(False, *source), node_height(False, *worker))
    y2 = y1 + h1 + (54 if zone else 62)
    top, bottom = 28, y2 + h2 + (18 if zone else 0)
    if zone:
        tiles, title, detail = zone
        body += (f'<rect x="28.5" y="28.5" width="{bx + bw + 18 - 29}" height="{bottom - 29}" rx="10" fill="none" stroke="{c["edge"]}" stroke-dasharray="4 4"/>'
                 + "".join(tile(k, 46 + i * 32, 46, 26, c) for i, k in enumerate(tiles))
                 + text(46 + len(tiles) * 32 + 6, 57, title, "t") + text(46 + len(tiles) * 32 + 6, 74, detail, "m"))
    body += node(ax, y1, aw, h1, c, False, *client) + node(bx, y1, bw, h1, c, False, *server)
    body += node(ax, y2, aw, h2, c, False, *source) + node(bx, y2, bw, h2, c, False, *worker)
    body += node(sx, top, sw, bottom - top, c, False, *store)
    for y, labels, ahead in ((y1 + h1 / 2, top_labels, True), (y2 + h2 / 2, low_labels, forward)):
        for (left, right), name in zip((((ax + aw), bx), ((bx + bw), sx)), labels):
            ends = [(left + 6, y), (right - 6, y)]
            body += arrow(ends if ahead else ends[::-1], c) + text((left + right) / 2, y - 10, name, "c h", "middle")
    body += link["between"](c, bx, y1 + h1, y2)
    strip_body, strip_h = strip(c, False, bottom + 32)
    return panel(False, round(bottom + 32 + strip_h), body + strip_body, c, label)


def booking(c, mobile):
    def shared_image(c, x, top, bottom):
        middle = (top + bottom) / 2
        return (f'<path d="M{x + 30} {top + 5}V{bottom - 5}" stroke="{c["mute"]}" stroke-width="1.5" stroke-dasharray="2 4"/>'
                + tile("docker", x + 44, middle - 11, 22, c) + text(x + 74, middle + 4.5, "one Docker image runs both", "m"))

    def checks(c, mobile, y):
        jobs = ((("ruff", "eslint"), "Lint", "Ruff, ESLint"),
                (("pytest", "vitest"), "Test", "481 pytest, 200 Vitest"),
                (("docker",), "Build", "multi-stage image"))
        x0 = 16 if mobile else 28
        body = f'<path d="M{x0} {y - 14.5}H{width(mobile) - x0}" stroke="{c["line"]}"/>'
        size = 32 if mobile else 26
        if mobile:
            body += tile("githubactions", x0, y + 4, size, c) + text(x0 + 46, y + 18, "GitHub Actions", "t") + text(x0 + 46, y + 38, "on every pull request", "m")
            for i, (keys, name, detail) in enumerate(jobs):
                row = y + 62 + i * 46
                body += "".join(tile(k, x0 + j * (size + 6), row, size, c) for j, k in enumerate(keys))
                body += text(x0 + 90, row + 21, name, "t") + text(x0 + 142, row + 21, detail, "m")
            return body, 62 + 3 * 46 + 8
        body += tile("githubactions", x0, y + 4, size, c) + text(x0 + 36, y + 15, "GitHub Actions", "t") + text(x0 + 36, y + 32, "on every pull request", "m")
        for x, (keys, name, detail) in zip((238, 432, 672), jobs):
            body += "".join(tile(k, x + j * (size + 6), y + 4, size, c) for j, k in enumerate(keys))
            tx = x + len(keys) * (size + 6) + 4
            body += text(tx, y + 15, name, "t") + text(tx, y + 32, detail, "m")
        return body, 54

    return system(
        c, mobile,
        client=(("react", "vite", "tailwindcss", "shadcnui"), "React 19 client", ("Vite 8, Tailwind CSS 4", "shadcn/ui components")),
        server=(("googlecloud", "gunicorn", "flask", "python"), "Cloud Run service",
                ("Gunicorn, Flask 3.1, Python 3.14", "routes, services, repositories", "Argon2id, HttpOnly session cookie")),
        store=(("postgresql", "neon"), "PostgreSQL on Neon",
               ("", "`EXCLUDE USING gist", "no double bookings", "", "`pg_advisory_xact_lock", "serialised submissions", "",
                "`FOR UPDATE SKIP LOCKED", "concurrent-safe jobs", "", "`BEFORE UPDATE trigger", "declined is a final state")),
        source=(("googlecloud",), "Cloud Scheduler", ("`0 * * * *", "`30 * * * *")),
        worker=(("googlecloud", "python"), "Cloud Run jobs", ("auto-decline after 48 hours", "purge personal data after 6 months")),
        forward=True, link=dict(top=["/api/v1", "psycopg 3"], low=["run job", "psycopg 3"], between=shared_image), strip=checks,
        label="Architecture: a React 19 client calls a Flask API on Google Cloud Run over /api/v1, which uses psycopg 3 to reach PostgreSQL on Neon. "
              "Cloud Scheduler starts hourly Cloud Run jobs from the same Docker image. PostgreSQL enforces one booking per day with a GiST exclusion "
              "constraint. GitHub Actions lints, tests and builds the image on every pull request.")


def chinatown(c, mobile):
    def nothing(c, x, top, bottom):
        up = 46 + 89
        return arrow([(up, bottom - 5), (up, top + 5)], c) + text(up + 12, (top + bottom) / 2 + 4.5, "next action", "c")

    def log(c, mobile, y):
        """The event log itself, with real action types."""
        actions = ["DEAL_KEEP", "DRAW_TILES", "TRADE", "PLACE", "END_BUILD", "PAYOUT", "SET_FIRST"]
        x0 = 16 if mobile else 28
        size, char, high, step = (13.5, 8.3, 32, 42) if mobile else (12, 7.4, 28, 0)
        body = f'<path d="M{x0} {y - 14.5}H{width(mobile) - x0}" stroke="{c["line"]}"/>'
        body += text(x0, y + 22, "Event log", "t")
        x, row = (x0, y + 40) if mobile else (x0 + 88, y + 3)
        for i, name in enumerate(["seed"] + actions + ["state"]):
            w = round(len(name) * char + 20)
            if mobile and x + w > 344:
                x, row = x0, row + step
            ends = name in ("seed", "state")
            body += (f'<rect x="{x + .5}" y="{row + .5}" width="{w - 1}" height="{high - 1}" rx="6" fill="{c["bg"] if ends else c["bar"]}" '
                     f'stroke="{c["gold"] if ends else c["line"]}"/>' + text(x + w / 2, row + high / 2 + size * .35, name, "c", "middle"))
            x += w + (8 if mobile else 9)
        return body, (row - y + high + 18) if mobile else 50

    return system(
        c, mobile,
        zone=(("javascript", "html5", "css", "github"), "Browser client", "no build step, on GitHub Pages"),
        client=((), "Player input", ("`Session.send(action)", "one call for every move")),
        server=((), "Validate", ("`legal(state, action)", "18 action types: check, apply")),
        store=(("firebase",), "Firebase Realtime DB",
               ("anonymous Firebase Auth", "", "`rooms/{code}/log", "push() keys fix one order", "", "`rooms/{code}/seats",
                "runTransaction() claims", "", "`rooms/{code}/presence", "onDisconnect(), heartbeat")),
        source=((), "Render", ("`render(state)", "DOM updates")),
        worker=((), "Replay", ("`reduce(state, action)", "seed + log, stale moves skipped")),
        forward=False, link=dict(top=["action", "push()"], low=["state", "onValue()"], between=nothing), strip=log,
        label="Architecture: a player's action is validated by legal(state, action) and pushed to an ordered log in Firebase Realtime Database. "
              "Every client receives the log through onValue, replays it from the seed with a pure reducer, and renders the same state.")


# Error rate (%) on 500 held-out TriviaQA questions at each threshold, from
# results/*/step6_*_curve_qwen-32b-nf4.csv in LLM-Abstention-Tuning.
THRESHOLDS = (0, .1, .2, .25, .3, .4, .5, .6, .7, .75, .8, .9)
CURVES = (
    ("mistralai", "Mistral-7B-Instruct", (28.4, 17.2, 18.6, 16.8, 19.6, 19.6, 18.0, 19.8, 17.8, 17.4, 18.8, 18.2),
     (29.2, 13.0, 12.8, 13.0, 12.8, 12.2, 10.4, 10.2, 9.2, 9.2, 7.4, 3.0)),
    ("meta", "Llama-3.1-8B-Instruct", (22.0, 15.0, 12.2, 12.4, 11.2, 11.2, 13.2, 11.8, 11.0, 10.4, 12.6, 11.6),
     (23.6, 10.2, 10.4, 11.4, 9.2, 7.2, 6.0, 4.4, 3.4, 3.2, 2.8, 1.6)),
    ("google", "Gemma-2-9B-it", (26.4, 24.2, 23.0, 23.2, 23.0, 23.2, 24.0, 23.8, 24.4, 24.8, 24.6, 24.2),
     (27.4, 13.8, 14.0, 15.0, 13.6, 12.6, 12.4, 10.4, 8.0, 8.0, 5.8, 4.6)),
)
PIPELINE = (
    ("huggingface", "Hugging Face Datasets", "TriviaQA: 2,000 train,", "500 held-out questions"),
    ("pytorch", "Transformers sampling", "k = 8 per question at T = 0.7,", "untuned base model"),
    ("qwen", "Qwen2.5-32B grader, NF4", "p = correct / 8;", "Cohen’s κ = 0.864 vs Gemini"),
    ("python", "Threshold-conditioned pairs", "p ≥ t: the answer;", "p < t: “I don’t know.”"),
    ("huggingface", "PEFT LoRA fine-tuning", "r = 16, α = 32, all-linear,", "completion-only loss"),
    ("python", "Statistical evaluation", "12 thresholds, exact McNemar,", "10,000 bootstrap resamples"),
)


def abstention(c, mobile):
    x0, size, step, tx, top = (16, 42, 88, 72, 60) if mobile else (28, 36, 68, 80, 58)
    body = text(x0, 38 if mobile else 36, "Training and evaluation pipeline", "t")
    for i, (key, name, one, two) in enumerate(PIPELINE):
        y = top + i * step
        body += tile(key, x0, y, size, c)
        if i < len(PIPELINE) - 1:
            body += arrow([(x0 + size / 2, y + size + 5), (x0 + size / 2, y + step - 4)], c)
        if mobile:
            body += text(tx, y + 15, name, "t") + text(tx, y + 37, one, "m") + text(tx, y + 57, two, "m")
        else:
            body += text(tx, y + 14, name, "t") + text(tx, y + 33, f"{one} {two}", "m")

    left, right, plot_h, facet = (54, 284, 86, 140) if mobile else (546, 798, 76, 122)
    edge = x0 if mobile else 508
    y = top + len(PIPELINE) * step + 14 if mobile else 36
    if mobile:
        body += f'<path d="M16 {y - 26.5}H344" stroke="{c["line"]}"/>'
        y += 8
    else:
        body += f'<path d="M476.5 28V{top + 6 * step - 14}" stroke="{c["line"]}"/>'
    body += text(edge, y, "Error rate by confidence threshold t", "t")
    key_y = y + (26 if mobile else 22)
    for x, colour, name in ((edge, c["gold"], "LoRA-tuned"), (edge + (124 if mobile else 108), c["untuned"], "untuned")):
        body += f'<path d="M{x} {key_y - 4.5}h18" stroke="{colour}" stroke-width="2" stroke-linecap="round"/>' + text(x + 25, key_y, name, "m")
    small = 13 if mobile else 11.5
    y = key_y + (20 if mobile else 14)
    for i, (key, model, base, tuned) in enumerate(CURVES):
        y0 = y + i * facet + (34 if mobile else 30)
        body += tile(key, edge, y0 - (30 if mobile else 26), 20 if mobile else 18, c) + text(edge + (28 if mobile else 25), y0 - (15 if mobile else 12.5), model)

        def at(t, e):
            return round(left + t / .9 * (right - left), 1), round(y0 + plot_h - e / 30 * plot_h, 1)

        for e in (0, 15, 30):
            gy = round(at(0, e)[1]) + .5
            body += f'<path d="M{left} {gy}H{right}" stroke="{c["line"]}"/>' + text(left - 8, gy + 4, f"{e}%", "m", "end", small)
        for values, colour in ((base, c["untuned"]), (tuned, c["gold"])):
            points = [at(t, e) for t, e in zip(THRESHOLDS, values)]
            ex, ey = points[-1]
            body += (f'<path d="M{" ".join(f"{px} {py}" for px, py in points)}" fill="none" stroke="{colour}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>'
                     f'<circle cx="{ex}" cy="{ey}" r="5" fill="{colour}" stroke="{c["bg"]}" stroke-width="2"/>' + text(ex + 11, ey + 4.5, f"{values[-1]:.1f}%", size=small + 1))
    base_y = y + 2 * facet + (34 if mobile else 30) + plot_h
    for t in (0, .3, .6, .9):
        body += text(left + t / .9 * (right - left), base_y + (20 if mobile else 17), f"t = {t:g}" if t in (0, .9) else f"{t:g}", "m", "middle", small)
    height = base_y + 38 if mobile else top + 6 * step + 2
    return panel(mobile, round(height), body, c,
                 "Pipeline: TriviaQA questions, eight sampled answers each, graded by Qwen2.5-32B, turned into threshold-conditioned pairs, used for "
                 "LoRA fine-tuning, then evaluated at 12 thresholds. At t = 0.9 the error rate is 3.0% tuned against 18.2% untuned for Mistral-7B, "
                 "1.6% against 11.6% for Llama-3.1-8B, and 4.6% against 24.2% for Gemma-2-9B.")


def button(name, fill, ink, icon, w):
    """Solid colours, so one file suits both of GitHub's themes."""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} 38" width="{w}" height="38" role="img" aria-label="{name}">
<rect width="{w}" height="38" rx="8" fill="{fill}"/>{icon}<text x="42" y="24" fill="{ink}" style="font:600 14.5px {SANS}">{name}</text></svg>
"""


if __name__ == "__main__":
    ASSETS.mkdir(exist_ok=True)
    out = {}
    for name, draw in (("hero", hero), ("stack", stack), ("arch-abstention", abstention), ("arch-booking", booking), ("arch-chinatown", chinatown)):
        for theme, c in THEMES.items():
            for mobile in (False, True):
                out[f"{name}-{theme}{'-mobile' * mobile}.svg"] = draw(c, mobile)
    logo = LOGOS["linkedin"]
    out["link-linkedin.svg"] = button("LinkedIn", logo["color"], "#ffffff", f'<g transform="translate(13 9) scale({20 / logo["box"]})" fill="#ffffff">'
                                      + "".join(f'<path d="{d}"/>' for d in logo["paths"]) + "</g>", 118)
    out["link-portfolio.svg"] = button("Portfolio", "#e6be6a", "#14181f", '<g transform="translate(13 9)" fill="none" stroke="#14181f" stroke-width="1.7">'
                                       '<circle cx="10" cy="10" r="8.2"/><ellipse cx="10" cy="10" rx="3.6" ry="8.2"/><path d="M1.8 10h16.4"/></g>', 118)
    for name, svg in out.items():
        (ASSETS / name).write_text(svg)
        print(f"{name}: {len(svg.encode()) / 1024:.0f} KB")
