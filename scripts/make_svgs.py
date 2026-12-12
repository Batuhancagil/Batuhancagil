"""Generate festival-themed SVGs for the GitHub profile README."""
import math
import os
import random
import sys

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
DISPLAY = "'Avenir Next Condensed', 'Arial Narrow', 'Roboto Condensed', 'Helvetica Neue', Arial, sans-serif"

NIGHT = "#0A0A16"
PANEL = "#0F0F22"
INK = "#F4F1FF"
MUTED = "#9A97B8"
GREEN = "#17B790"
MINT = "#5EF2C2"
AMBER = "#FFB547"
PINK = "#FF4F9A"
CYAN = "#3DE0FF"

REDUCED = "@media (prefers-reduced-motion: reduce){*{animation:none !important}}"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def write(name, body):
    with open(os.path.join(OUT, name), "w") as f:
        f.write(body)


def stars(rng, n, w, h, ymax=None, cls="tw", avoid=None):
    out = []
    while len(out) < n:
        x = rng.uniform(10, w - 10)
        y = rng.uniform(10, ymax or h - 10)
        if avoid and avoid[0] < x < avoid[2] and avoid[1] < y < avoid[3]:
            continue
        r = rng.choice([0.7, 0.9, 1.1, 1.4])
        d = rng.uniform(0, 4)
        out.append(f'<circle class="{cls}" cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{INK}" style="animation-delay:-{d:.2f}s"/>')
    return "\n".join(out)


# ---------------------------------------------------------------- header
def header():
    rng = random.Random(7)
    W, H = 900, 300
    parts = []
    # beams
    beams = []
    for i, (x0, col, dur, delay) in enumerate([(560, AMBER, 8, 0), (720, PINK, 9.5, -3), (860, CYAN, 7, -5)]):
        beams.append(
            f'<polygon class="beam" points="{x0-5},-12 {x0+5},-12 {x0+150},330 {x0-150},330" '
            f'fill="url(#beam{i})" style="transform-origin:{x0}px -12px;animation-duration:{dur}s;animation-delay:{delay}s"/>'
        )
    # festoon lights
    p0, p1, p2 = (0, 14), (450, 70), (900, 14)
    bulbs = []
    cols = [AMBER, PINK, CYAN, MINT]
    n = 25
    for i in range(1, n):
        t = i / n
        x = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t ** 2 * p2[0]
        y = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t ** 2 * p2[1]
        c = cols[i % 4]
        d = rng.uniform(0, 3)
        bulbs.append(
            f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x:.1f}" y2="{y+7:.1f}" stroke="#3A3A5C" stroke-width="1.5"/>'
            f'<g class="bulb" style="animation-delay:-{d:.2f}s"><circle cx="{x:.1f}" cy="{y+11:.1f}" r="10" fill="{c}" opacity=".22"/>'
            f'<circle cx="{x:.1f}" cy="{y+11:.1f}" r="4.2" fill="{c}"/></g>'
        )
    # crowd
    crowd = []
    x = -14
    while x < W + 20:
        hy = rng.uniform(262, 276)
        r = rng.uniform(11, 14.5)
        crowd.append(f'<ellipse cx="{x:.1f}" cy="{hy+34:.1f}" rx="{r*1.75:.1f}" ry="{r*1.9:.1f}" fill="#05050B"/>')
        crowd.append(f'<circle cx="{x:.1f}" cy="{hy:.1f}" r="{r:.1f}" fill="#05050B"/>')
        if 600 < x < 690 and rng.random() < 0.6:
            side = rng.choice([-1, 1])
            ax, ay = x + side * rng.uniform(14, 22), hy - rng.uniform(34, 48)
            crowd.append(f'<line x1="{x+side*8:.1f}" y1="{hy+18:.1f}" x2="{ax:.1f}" y2="{ay:.1f}" stroke="#05050B" stroke-width="7" stroke-linecap="round"/>')
            if rng.random() < 0.6:
                d = rng.uniform(0, 5)
                crowd.append(
                    f'<rect x="{ax-5:.1f}" y="{ay-15:.1f}" width="10" height="15" rx="2" fill="#17172C"/>'
                    f'<rect class="phone" x="{ax-3.5:.1f}" y="{ay-13.5:.1f}" width="7" height="11" rx="1" fill="{CYAN}" style="animation-delay:-{d:.2f}s"/>'
                )
        x += rng.uniform(22, 32)
    # QR tile (decorative)
    qx, qy, mod, nmod = 716, 64, 6, 21
    tile = 12 * 2 + mod * nmod
    qr = [f'<rect x="{qx}" y="{qy}" width="{tile}" height="{tile}" rx="12" fill="{INK}"/>']
    ox, oy = qx + 12, qy + 12

    def finder(cx, cy):
        return (f'<rect x="{ox+cx*mod}" y="{oy+cy*mod}" width="{7*mod}" height="{7*mod}" rx="3" fill="{NIGHT}"/>'
                f'<rect x="{ox+(cx+1)*mod}" y="{oy+(cy+1)*mod}" width="{5*mod}" height="{5*mod}" rx="2" fill="{INK}"/>'
                f'<rect x="{ox+(cx+2)*mod}" y="{oy+(cy+2)*mod}" width="{3*mod}" height="{3*mod}" rx="1.5" fill="{NIGHT}"/>')
    qr += [finder(0, 0), finder(14, 0), finder(0, 14)]
    for r_ in range(nmod):
        for c_ in range(nmod):
            in_f = (r_ < 8 and c_ < 8) or (r_ < 8 and c_ > 12) or (r_ > 12 and c_ < 8)
            if in_f:
                continue
            if rng.random() < 0.47:
                qr.append(f'<rect x="{ox+c_*mod}" y="{oy+r_*mod}" width="{mod}" height="{mod}" fill="{NIGHT}"/>')
    scan = (f'<g class="scan" style="transform-origin:0 0"><rect x="{qx-6}" y="{qy+4}" width="{tile+12}" height="3" rx="1.5" fill="{GREEN}"/>'
            f'<rect x="{qx-6}" y="{qy-6}" width="{tile+12}" height="10" fill="{GREEN}" opacity=".18"/></g>')

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
<title id="t">Batuhan Cagil: AI-native product &amp; project manager and agentic engineer at EventPayPro</title>
<desc id="d">A festival night: string lights, stage beams, a crowd with phones up, and a QR code being scanned. Text: Now playing. Batuhan Cagil, AI-native product and project manager, agentic engineer at EventPayPro. Tickets at the gate, payments at the bar, QR orders at the table.</desc>
<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{NIGHT}"/><stop offset="1" stop-color="#1D1038"/></linearGradient>
<linearGradient id="beam0" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{AMBER}" stop-opacity=".5"/><stop offset="1" stop-color="{AMBER}" stop-opacity="0"/></linearGradient>
<linearGradient id="beam1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{PINK}" stop-opacity=".45"/><stop offset="1" stop-color="{PINK}" stop-opacity="0"/></linearGradient>
<linearGradient id="beam2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{CYAN}" stop-opacity=".4"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/></linearGradient>
<radialGradient id="haze" cx=".78" cy=".55" r=".5"><stop offset="0" stop-color="{PINK}" stop-opacity=".18"/><stop offset="1" stop-color="{PINK}" stop-opacity="0"/></radialGradient>
<clipPath id="card"><rect width="{W}" height="{H}" rx="18"/></clipPath>
</defs>
<style>
.beam{{animation:sweep 8s ease-in-out infinite alternate}}
@keyframes sweep{{from{{transform:rotate(-16deg)}}to{{transform:rotate(16deg)}}}}
.bulb{{animation:twinkle 2.6s ease-in-out infinite}}
@keyframes twinkle{{0%,100%{{opacity:1}}50%{{opacity:.35}}}}
.tw{{animation:twinkle 3.4s ease-in-out infinite}}
.phone{{animation:flash 5s steps(1) infinite}}
@keyframes flash{{0%,100%{{opacity:.85}}10%{{opacity:.15}}12%{{opacity:1}}}}
.dot{{animation:blink 1.2s steps(1) infinite}}
@keyframes blink{{50%{{opacity:0}}}}
.scan{{animation:scan 2.8s ease-in-out infinite alternate}}
@keyframes scan{{from{{transform:translateY(0)}}to{{transform:translateY(144px)}}}}
{REDUCED}
</style>
<g clip-path="url(#card)">
<rect width="{W}" height="{H}" fill="url(#sky)"/>
<rect width="{W}" height="{H}" fill="url(#haze)"/>
{stars(rng, 40, W, H, ymax=200, avoid=(30, 70, 620, 250))}
{''.join(beams)}
<path d="M0,14 Q450,70 900,14" fill="none" stroke="#3A3A5C" stroke-width="1.5"/>
{''.join(bulbs)}
{''.join(qr)}
{scan}
<text x="{qx + tile/2}" y="{qy + tile + 24}" text-anchor="middle" font-family="{MONO}" font-size="12" letter-spacing="3" fill="{GREEN}">SCAN · TAP · PAY</text>
<rect x="48" y="70" width="148" height="26" rx="13" fill="{PINK}" fill-opacity=".14" stroke="{PINK}" stroke-opacity=".6"/>
<circle class="dot" cx="64" cy="83" r="4.5" fill="{PINK}"/>
<text x="76" y="87.5" font-family="{SANS}" font-size="12" font-weight="700" letter-spacing="2.4" fill="{PINK}">NOW PLAYING</text>
<text x="46" y="150" font-family="{SANS}" font-size="58" font-weight="800" letter-spacing="1" fill="{INK}">BATUHAN CAGIL</text>
<text x="48" y="183" font-family="{SANS}" font-size="20" font-weight="600" fill="{INK}" fill-opacity=".92">AI-native product &amp; project manager</text>
<text x="48" y="210" font-family="{SANS}" font-size="20" fill="{MUTED}">agentic engineer @ <tspan fill="{GREEN}" font-weight="700">EventPayPro</tspan></text>
<text x="48" y="238" font-family="{SANS}" font-size="15" fill="{INK}" fill-opacity=".78">Tickets at the gate · payments at the bar · QR orders at the table</text>
{''.join(crowd)}
</g>
</svg>
'''
    write("header.svg", svg)


# ---------------------------------------------------------------- lineup poster
def lineup():
    rng = random.Random(11)
    W, H = 900, 580
    rows = [
        (162, "EVIDENCE BEFORE CODE", 50, INK, 760),
        (226, "BRANCH → PR → MERGE", 42, GREEN, 640),
        (282, "BEFORE / AFTER", 34, AMBER, 450),
    ]
    pairs = [
        (334, "BUILD WHAT'S NEEDED TODAY", "BE GENTLE WITH APIs", 19, PINK, 1),
        (372, "TWO-HEADING STATUS UPDATES", "CLEAN UP AFTER THE SHOW", 16, INK, .82),
    ]
    txt = []
    for y, s, size, col, tl in rows:
        op = ' fill-opacity=".82"' if size == 17 else ""
        txt.append(
            f'<text x="450" y="{y}" text-anchor="middle" font-family="{DISPLAY}" font-size="{size}" font-weight="800" '
            f'fill="{col}"{op} textLength="{tl}" lengthAdjust="spacing">{esc(s)}</text>'
        )
    pair_txt = []
    for y, a, b, size, col, op in pairs:
        common = f'font-family="{DISPLAY}" font-size="{size}" font-weight="800" letter-spacing="1.2" fill="{col}" fill-opacity="{op}"'
        pair_txt.append(
            f'<text x="430" y="{y}" text-anchor="end" {common}>{esc(a)}</text>'
            f'<text x="450" y="{y}" text-anchor="middle" font-family="{SANS}" font-size="{size-4}" fill="{AMBER}">✦</text>'
            f'<text x="470" y="{y}" text-anchor="start" {common}>{esc(b)}</text>'
        )
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
<title id="t">The house rules tour: lineup</title>
<desc id="d">A festival lineup poster of working rules. Headliners: Evidence before code. Branch, PR, merge. Before and after. Then: Build what's needed today. Be gentle with APIs. Two-heading status updates. Clean up after the show. Also on stage: React, Redux, Tailwind, Laravel, PostgreSQL, Next.js, Python, Railway. Special guest: Claude Code.</desc>
<defs>
<radialGradient id="g1" cx=".5" cy="0" r=".9"><stop offset="0" stop-color="#5B2A86" stop-opacity=".55"/><stop offset="1" stop-color="{PANEL}" stop-opacity="0"/></radialGradient>
<radialGradient id="g2" cx=".5" cy="1" r=".7"><stop offset="0" stop-color="{GREEN}" stop-opacity=".14"/><stop offset="1" stop-color="{PANEL}" stop-opacity="0"/></radialGradient>
<clipPath id="card"><rect width="{W}" height="{H}" rx="18"/></clipPath>
</defs>
<style>
.tw{{animation:twinkle 3.4s ease-in-out infinite}}
@keyframes twinkle{{0%,100%{{opacity:1}}50%{{opacity:.25}}}}
.head{{animation:glow 3s ease-in-out infinite}}
@keyframes glow{{0%,100%{{opacity:1}}50%{{opacity:.86}}}}
{REDUCED}
</style>
<g clip-path="url(#card)">
<rect width="{W}" height="{H}" fill="{PANEL}"/>
<rect width="{W}" height="{H}" fill="url(#g1)"/>
<rect width="{W}" height="{H}" fill="url(#g2)"/>
{stars(rng, 55, W, H)}
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="17" fill="none" stroke="#2B2B4D"/>
<rect x="18" y="18" width="{W-36}" height="{H-36}" rx="10" fill="none" stroke="{AMBER}" stroke-opacity=".35" stroke-dasharray="2 6"/>
<text x="450" y="64" text-anchor="middle" font-family="{SANS}" font-size="14" font-weight="700" letter-spacing="6" fill="{AMBER}">✦  THE HOUSE RULES TOUR  ✦</text>
<text x="450" y="92" text-anchor="middle" font-family="{SANS}" font-size="12" letter-spacing="3.5" fill="{MUTED}">EVERY WEEKDAY · RAIN OR SHINE · NO SHORTCUTS</text>
<line x1="250" y1="112" x2="650" y2="112" stroke="{MUTED}" stroke-opacity=".35"/>
<g class="head">{txt[0]}</g>
{''.join(txt[1:])}
{''.join(pair_txt)}
<line x1="120" y1="402" x2="780" y2="402" stroke="{MUTED}" stroke-opacity=".35" stroke-dasharray="3 5"/>
<text x="450" y="434" text-anchor="middle" font-family="{SANS}" font-size="12" letter-spacing="4" fill="{MUTED}">ALSO ON STAGE</text>
<text x="450" y="463" text-anchor="middle" font-family="{DISPLAY}" font-size="15" font-weight="700" fill="{INK}" fill-opacity=".85" textLength="700" lengthAdjust="spacing">REACT · REDUX · TAILWIND · LARAVEL · POSTGRESQL · NEXT.JS · PYTHON · RAILWAY</text>
<rect x="160" y="494" width="580" height="46" rx="23" fill="{PINK}" fill-opacity=".1" stroke="{PINK}" stroke-opacity=".55"/>
<text x="450" y="523" text-anchor="middle" font-family="{SANS}" font-size="13" fill="{MUTED}"><tspan font-weight="700" letter-spacing="3" fill="{PINK}">SPECIAL GUEST</tspan><tspan dx="12" font-size="19" font-weight="800" fill="{INK}">CLAUDE CODE</tspan><tspan dx="10">· learned the house rules too</tspan></text>
</g>
</svg>
'''
    write("lineup.svg", svg)


# ---------------------------------------------------------------- route map
def route():
    W, H = 900, 456
    xs = [120, 340, 560, 780]
    ys = [104, 244, 384]
    stops = [
        (xs[0], ys[0], "Task lands", "in Jira", CYAN),
        (xs[1], ys[0], "Data first", "logs, reports, real orders", CYAN),
        (xs[2], ys[0], "Feature branch", "one task, one branch", CYAN),
        (xs[3], ys[0], "Try it locally", "against a mock API", CYAN),
        (xs[3], ys[1], "PR → development", "never a direct push", AMBER),
        (xs[2], ys[1], "Verify", "on the test environment", AMBER),
        (xs[1], ys[1], "PR → beta", "second checkpoint", AMBER),
        (xs[0], ys[1], "PR → master", "into production", AMBER),
        (xs[0], ys[2], "Live test", "at the venue", PINK),
        (xs[1], ys[2], "Close the task", "and clean up branches", PINK),
    ]
    path = (f"M{xs[0]},{ys[0]} H{xs[3]} C870,{ys[0]} 870,{ys[1]} {xs[3]},{ys[1]} "
            f"H{xs[0]} C30,{ys[1]} 30,{ys[2]} {xs[0]},{ys[2]} H470")
    nodes = []
    for i, (x, y, a, b, col) in enumerate(stops, 1):
        nodes.append(
            f'<circle cx="{x}" cy="{y}" r="24" fill="{col}" opacity=".13"/>'
            f'<circle cx="{x}" cy="{y}" r="18" fill="{PANEL}" stroke="{col}" stroke-width="2.5"/>'
            f'<text x="{x}" y="{y+5.5}" text-anchor="middle" font-family="{SANS}" font-size="15" font-weight="800" fill="{col}">{i}</text>'
            f'<text x="{x}" y="{y+42}" text-anchor="middle" font-family="{SANS}" font-size="13.5" font-weight="700" fill="{INK}">{esc(a)}</text>'
            f'<text x="{x}" y="{y+59}" text-anchor="middle" font-family="{SANS}" font-size="12" fill="{MUTED}">{esc(b)}</text>'
        )
    fw = []
    for cx, cy, col, sc, d in [(700, ys[2]-12, PINK, 1, 0), (800, ys[2]-30, AMBER, .75, -1.1), (856, ys[2]+14, CYAN, .55, -0.6)]:
        rays = []
        for k in range(12):
            ang = k * math.pi / 6
            x1, y1 = cx + math.cos(ang) * 10 * sc, cy + math.sin(ang) * 10 * sc
            x2, y2 = cx + math.cos(ang) * 30 * sc, cy + math.sin(ang) * 30 * sc
            rays.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="2.5" stroke-linecap="round"/>')
        fw.append(f'<g class="fw" style="transform-origin:{cx}px {cy}px;animation-delay:{d}s">{"".join(rays)}</g>')
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
<title id="t">The route every task takes</title>
<desc id="d">A festival map with ten stops. Backstage, understand and build: 1 task lands in Jira, 2 data first from logs, reports and real orders, 3 feature branch, 4 try it locally against a mock API. The environments, ship it: 5 PR to development, never a direct push, 6 verify on the test environment, 7 PR to beta, 8 PR to master. Main stage, go live: 9 live test at the venue, 10 close the task and clean up branches. Then: showtime.</desc>
<defs><clipPath id="card"><rect width="{W}" height="{H}" rx="18"/></clipPath></defs>
<style>
.march{{animation:march 1.6s linear infinite}}
@keyframes march{{to{{stroke-dashoffset:-28}}}}
.fw{{animation:pop 2.4s ease-out infinite}}
@keyframes pop{{0%{{transform:scale(.2);opacity:0}}20%{{opacity:1}}70%{{transform:scale(1);opacity:.9}}100%{{transform:scale(1.15);opacity:0}}}}
{REDUCED}
</style>
<g clip-path="url(#card)">
<rect width="{W}" height="{H}" fill="{PANEL}"/>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="17" fill="none" stroke="#2B2B4D"/>
<path d="{path}" fill="none" stroke="#24244A" stroke-width="10" stroke-linecap="round"/>
<path class="march" d="{path}" fill="none" stroke="{GREEN}" stroke-width="3" stroke-linecap="round" stroke-dasharray="1 13"/>
<polygon points="470,{ys[2]-8} 486,{ys[2]} 470,{ys[2]+8}" fill="{GREEN}"/>
<text x="100" y="{ys[0]-46}" font-family="{SANS}" font-size="12" font-weight="700" letter-spacing="3" fill="{CYAN}">ZONE 1 · BACKSTAGE · UNDERSTAND &amp; BUILD</text>
<text x="800" y="{ys[1]-50}" text-anchor="end" font-family="{SANS}" font-size="12" font-weight="700" letter-spacing="3" fill="{AMBER}">ZONE 2 · THE ENVIRONMENTS · SHIP IT</text>
<text x="100" y="{ys[2]-50}" font-family="{SANS}" font-size="12" font-weight="700" letter-spacing="3" fill="{PINK}">ZONE 3 · MAIN STAGE · GO LIVE</text>
{''.join(nodes)}
<text x="500" y="{ys[2]+9}" font-family="{DISPLAY}" font-size="26" font-weight="800" letter-spacing="2" fill="{INK}">SHOWTIME</text>
{''.join(fw)}
</g>
</svg>
'''
    write("route.svg", svg)


# ---------------------------------------------------------------- set times
def settimes():
    W = 900
    acts = [
        ("09:00", "OPENING ACT", 'Scan Jira, write the "Open (on us)" list', CYAN),
        ("09:30", "SOUNDCHECK", "Check yesterday's field issue against real data", CYAN),
        ("11:00", "MAIN SET", "Branch, code, try it against a mock API", GREEN),
        ("14:00", "PR × 3", "development → beta → master", GREEN),
        ("16:00", "SURPRISE GUEST", 'The venue says "terminal not found" → into the logs', PINK),
        ("17:30", "THE RECONCILIATION", "Invoices and reports, down to the last cent", AMBER),
        ("18:30", "ENCORE", "Clean up closed tasks, write tomorrow's list", AMBER),
    ]
    y0, step = 108, 42
    H = y0 + step * len(acts) + 6
    rows = []
    for i, (t, act, desc, col) in enumerate(acts):
        y = y0 + i * step
        if i % 2 == 0:
            rows.append(f'<rect x="24" y="{y-26}" width="{W-48}" height="{step}" rx="8" fill="#FFFFFF" fill-opacity=".03"/>')
        rows.append(
            f'<text x="44" y="{y}" font-family="{MONO}" font-size="16" font-weight="700" fill="{AMBER}">{t}</text>'
            f'<rect x="114" y="{y-17}" width="4" height="24" rx="2" fill="{col}"/>'
            f'<text x="132" y="{y-0.5}" font-family="{SANS}" font-size="13.5" font-weight="800" letter-spacing="1" fill="{col}">{esc(act)}</text>'
            f'<text x="345" y="{y}" font-family="{SANS}" font-size="14.5" fill="{INK}" fill-opacity=".86">{esc(desc)}</text>'
        )
        if act == "SURPRISE GUEST":
            rows.append(
                f'<g class="live"><rect x="790" y="{y-17}" width="64" height="24" rx="12" fill="{PINK}" fill-opacity=".16" stroke="{PINK}"/>'
                f'<circle cx="806" cy="{y-5}" r="4" fill="{PINK}"/>'
                f'<text x="816" y="{y-0.5}" font-family="{SANS}" font-size="11.5" font-weight="800" letter-spacing="1.5" fill="{PINK}">LIVE</text></g>'
            )
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
<title id="t">Set times: a weekday, roughly</title>
<desc id="d">A festival timetable. 09:00 opening act: scan Jira, write the Open (on us) list. 09:30 soundcheck: check yesterday's field issue against real data. 11:00 main set: branch, code, try it against a mock API. 14:00 PR times three: development, beta, master. 16:00 surprise guest, live: the venue says terminal not found, into the logs. 17:30 the reconciliation: invoices and reports, down to the last cent. 18:30 encore: clean up closed tasks, write tomorrow's list.</desc>
<defs><clipPath id="card"><rect width="{W}" height="{H}" rx="18"/></clipPath></defs>
<style>
.live{{animation:pulse 1.4s ease-in-out infinite}}
@keyframes pulse{{0%,100%{{opacity:1}}50%{{opacity:.4}}}}
{REDUCED}
</style>
<g clip-path="url(#card)">
<rect width="{W}" height="{H}" fill="{PANEL}"/>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="17" fill="none" stroke="#2B2B4D"/>
<text x="44" y="50" font-family="{DISPLAY}" font-size="24" font-weight="800" letter-spacing="4" fill="{INK}">SET TIMES</text>
<text x="856" y="49" text-anchor="end" font-family="{SANS}" font-size="12" letter-spacing="3" fill="{MUTED}">MAIN STAGE · A WEEKDAY, ROUGHLY</text>
<line x1="44" y1="66" x2="856" y2="66" stroke="{MUTED}" stroke-opacity=".3"/>
{''.join(rows)}
</g>
</svg>
'''
    write("settimes.svg", svg)


# ---------------------------------------------------------------- ticket
def ticket():
    rng = random.Random(585)
    W, H = 900, 320
    CREAM, TINK, TMUTED = "#FBF6EA", "#14122A", "#6B6680"
    G2, P2, A2, C2 = "#0E9F7B", "#E0367F", "#E8930F", "#1497B5"
    top, bot, px = 20, 300, 680
    shape = (f"M40,{top} H{px-16} A16,16 0 0 0 {px+16},{top} H860 Q880,{top} 880,{top+20} V{bot-20} "
             f"Q880,{bot} 860,{bot} H{px+16} A16,16 0 0 0 {px-16},{bot} H40 Q20,{bot} 20,{bot-20} V{top+20} Q20,{top} 40,{top} Z")
    total, parts = 585, [("Admin panel", 302, G2), ("Mobile web", 178, A2), ("API", 105, C2)]
    bx, bw, by = 50, 600, 226
    seg, legend, cx, lx = [], [], bx, bx
    for name, v, col in parts:
        w = bw * v / total
        seg.append(f'<rect x="{cx:.1f}" y="{by}" width="{w:.1f}" height="12" fill="{col}"/>')
        cx += w
        label = f"{name} {v}"
        legend.append(f'<rect x="{lx}" y="{by+24}" width="10" height="10" rx="2" fill="{col}"/>'
                      f'<text x="{lx+16}" y="{by+33.5}" font-family="{SANS}" font-size="12.5" fill="{TINK}">{esc(name)} <tspan font-weight="800">{v}</tspan></text>')
        lx += 16 + len(label) * 7.2 + 26
    bars, x = [], 716
    while x < 850:
        w = rng.choice([1, 1, 2, 2, 3, 4])
        bars.append(f'<rect x="{x}" y="128" width="{w}" height="96" fill="{TINK}"/>')
        x += w + rng.choice([2, 2, 3, 4])
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
<title id="t">The 2026 shipping tour: a ticket stub of stats</title>
<desc id="d">Admit one, backstage pass, August to December 2026. 585 pull requests, 116 tasks, 202 pull requests in November. Split: admin panel 302, mobile web 178, API 105. Topics: ticketing, wallets and payments, POS and hotel integrations, e-invoicing, reports, scan-to-order.</desc>
<defs>
<clipPath id="tk"><path d="{shape}"/></clipPath>
<clipPath id="bar"><rect x="{bx}" y="{by}" width="{bw}" height="12" rx="6"/></clipPath>
<linearGradient id="shine" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFFFFF" stop-opacity="0"/><stop offset=".5" stop-color="#FFFFFF" stop-opacity=".55"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/></linearGradient>
<filter id="sh" x="-5%" y="-10%" width="110%" height="130%"><feDropShadow dx="0" dy="6" stdDeviation="8" flood-color="#000" flood-opacity=".28"/></filter>
</defs>
<style>
.shine{{animation:shine 6s ease-in-out infinite}}
@keyframes shine{{0%,55%{{transform:translateX(-320px)}}100%{{transform:translateX(1100px)}}}}
{REDUCED}
</style>
<path d="{shape}" fill="{CREAM}" filter="url(#sh)"/>
<g clip-path="url(#tk)">
<rect x="20" y="{top}" width="10" height="{bot-top}" fill="{G2}"/>
<text x="50" y="64" font-family="{SANS}" font-size="12" font-weight="800" letter-spacing="3" fill="{P2}">ADMIT ONE <tspan fill="{TMUTED}" font-weight="600">· BACKSTAGE PASS</tspan></text>
<text x="650" y="64" text-anchor="end" font-family="{MONO}" font-size="12" fill="{TMUTED}">AUG → DEC 2026</text>
<text x="50" y="104" font-family="{DISPLAY}" font-size="30" font-weight="800" letter-spacing="1" fill="{TINK}">THE 2026 SHIPPING TOUR</text>
<text x="50" y="172" font-family="{SANS}" font-size="50" font-weight="800" fill="{G2}">585</text>
<text x="50" y="196" font-family="{SANS}" font-size="11.5" font-weight="700" letter-spacing="2" fill="{TMUTED}">PULL REQUESTS</text>
<text x="250" y="172" font-family="{SANS}" font-size="50" font-weight="800" fill="{TINK}">116</text>
<text x="250" y="196" font-family="{SANS}" font-size="11.5" font-weight="700" letter-spacing="2" fill="{TMUTED}">TASKS</text>
<text x="450" y="172" font-family="{SANS}" font-size="50" font-weight="800" fill="{P2}">202</text>
<text x="450" y="196" font-family="{SANS}" font-size="11.5" font-weight="700" letter-spacing="2" fill="{TMUTED}">PRs IN NOVEMBER 🔥</text>
<g clip-path="url(#bar)">{''.join(seg)}</g>
{''.join(legend)}
<text x="50" y="284" font-family="{SANS}" font-size="11.5" fill="{TMUTED}">ticketing · wallets &amp; payments · POS &amp; hotel integrations · e-invoicing · reports · scan-to-order</text>
<line x1="{px}" y1="{top+22}" x2="{px}" y2="{bot-22}" stroke="#C9BFA6" stroke-width="2" stroke-dasharray="2 7" stroke-linecap="round"/>
<text x="788" y="72" text-anchor="middle" font-family="{SANS}" font-size="11" font-weight="700" letter-spacing="3" fill="{TMUTED}">NO.</text>
<text x="788" y="106" text-anchor="middle" font-family="{MONO}" font-size="28" font-weight="800" fill="{TINK}">0585</text>
{''.join(bars)}
<text x="788" y="256" text-anchor="middle" font-family="{SANS}" font-size="10.5" font-weight="700" letter-spacing="2.5" fill="{TMUTED}">KEEP THIS STUB</text>
<g class="shine"><rect x="0" y="{top}" width="220" height="{bot-top}" fill="url(#shine)" transform="skewX(-20)" opacity=".7"/></g>
</g>
</svg>
'''
    write("ticket.svg", svg)


header()
lineup()
route()
settimes()
ticket()
print("ok", sorted(os.listdir(OUT)))
