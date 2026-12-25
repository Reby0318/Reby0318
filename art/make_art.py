"""Draw the profile page's charts from project results. Run: python3 art/make_art.py"""
from pathlib import Path
import csv, json, math
HERE = Path(__file__).parent
INK, SOFT, LINE, PAPER, ACCENT = "#1F2A37", "#5B6573", "#CBD0D6", "#FBFAF7", "#8C2F39"
# Everything is drawn in its final place, so it still reads correctly when motion is turned off.
CSS = """<style>
.bar{transform-box:fill-box;transform-origin:left;animation:grow 11s cubic-bezier(.2,.7,.2,1) infinite backwards}
.dot{animation:fill 11s linear infinite backwards}
.tease{transform-box:fill-box;transform-origin:left;animation:wonder 2.6s ease-in-out infinite alternate}
.blink{animation:blink 2.4s ease-in-out infinite alternate}
.beat{transform-box:fill-box;transform-origin:center bottom;animation:beat 1.1s ease-in-out infinite alternate}
@keyframes grow{0%{transform:scaleX(0)}13%,95%{transform:scaleX(1)}100%{transform:scaleX(0)}}
@keyframes fill{0%{opacity:0}3%,90%{opacity:1}94%,100%{opacity:0}}
@keyframes wonder{from{transform:scaleX(.35)}to{transform:scaleX(1)}}
@keyframes blink{from{opacity:.12}to{opacity:.7}}
@keyframes beat{from{transform:scaleY(.25)}to{transform:scaleY(1)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>"""
SERIF, SANS = "Georgia,'Times New Roman',serif", "'Helvetica Neue',Helvetica,Arial,sans-serif"


def text(x, y, s, size=17, color=INK, font=SANS, anchor="start", weight=400):
    s = str(s).replace("&", "&amp;")
    return f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}">{s}</text>'


def save(name, h, title, body, css=""):
    (HERE / name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 {h}" role="img"><title>{title.replace("&", "&amp;")}</title>{CSS.replace("@media", css + "@media")}'
        f'<rect x=".75" y=".75" width="878.5" height="{h - 1.5}" rx="6" fill="{PAPER}" stroke="{LINE}" stroke-width="1.5"/>{body}</svg>\n', encoding="utf-8")


# Header: local share of charted streams by region, written as notes that move from 2019 to 2026.
SHARES = Path.home() / "Projects/global-repertoire-shift/data/processed/region_quarter_kpis.csv"
with open(SHARES, encoding="utf-8") as f:
    share = {(r["region"], r["chart_quarter"]): 100 * float(r["local_share_streams"]) for r in csv.DictReader(f)}
REGIONS = ["Australasia", "USA & Canada", "Europe", "Latin America", "Asia", "Middle East & North Africa", "Sub-Saharan Africa"]
LABELS = {"Middle East & North Africa": "Middle East &|North Africa", "Sub-Saharan Africa": "Sub-Saharan|Africa"}
STOPS = ["2019Q3", "2020Q3", "2021Q4", "2022Q3", "2023Q3", "2024Q3", "2025Q3", "2026Q3"]  # 2021 has no third-quarter data
STEP, LAST = 7, len(STOPS) - 1  # each year takes 7% of a 14-second loop; the last one stays on screen
css = ""
for k in range(len(STOPS)):  # .y0 to .y7 are shown only during their own year
    show = "0%{opacity:1}7%{opacity:0}98%,100%{opacity:1}" if k == 0 else f"0%{{opacity:0}}{k * STEP}%{{opacity:1}}{98 if k == LAST else (k + 1) * STEP}%,100%{{opacity:0}}"
    css += f"@keyframes y{k}{{{show}}}.y{k}{{opacity:{int(k == LAST)};animation:y{k} 14s step-end infinite}}"
body = text(44, 82, "Rebecca Wu", 50, font=SERIF) + text(46, 116, "Classically trained musician. MBA candidate in IT and Business Analytics.", 21, SOFT)
body += "".join(f'<g class="y{k}">{text(836, 82, q[:4], 44, ACCENT, SERIF, "end")}</g>' for k, q in enumerate(STOPS))
body += "".join(f'<path d="M44 {180 + i * 27}H836" stroke="{LINE}" stroke-width="1.5"/>' for i in range(5)) + f'<path d="M829 180V288M836 180V288" stroke="{INK}" stroke-width="2"/>'
for i, name in enumerate(REGIONS):
    x, vals = 92 + i * 112, [share.get((name, q)) for q in STOPS]
    first = next(k for k, v in enumerate(vals) if v is not None)
    y = lambda v: 290 - v * 1.2
    end, c = y(vals[-1]), ACCENT if vals[-1] > 50 else INK
    move = f"0%{{transform:translateY({y(vals[first]) - end:.1f}px);opacity:{int(first == 0)}}}"
    for k in range(max(first, 1), len(STOPS)):
        before = vals[k - 1] if k > first else vals[k]
        move += f"{k * STEP}%{{transform:translateY({y(before) - end:.1f}px);opacity:{int(k > first)}}}{k * STEP + 3}%{{transform:translateY({y(vals[k]) - end:.1f}px);opacity:1}}"
    css += f"@keyframes m{i}{{{move}96%{{transform:none;opacity:1}}100%{{transform:translateY({y(vals[first]) - end:.1f}px);opacity:{int(first == 0)}}}}}.m{i}{{animation:m{i} 14s ease-in-out infinite}}"
    stem = f"M{x + 9.5} {end - 3:.1f}V{end - 44:.1f}" if vals[-1] < 50 else f"M{x - 9.5} {end + 3:.1f}V{end + 44:.1f}"
    body += f'<g class="m{i}"><rect x="{x + 15}" y="{end - 10:.1f}" width="39" height="19" fill="{PAPER}"/><ellipse cx="{x}" cy="{end:.1f}" rx="10.5" ry="7.5" transform="rotate(-20 {x} {end:.1f})" fill="{c}"/><path d="{stem}" stroke="{c}" stroke-width="2"/>'
    body += "".join(f'<g class="y{k}">{text(x + 17, f"{end + 6:.1f}", f"{v:.0f}%", 17, c, weight=600)}</g>' for k, v in enumerate(vals) if v is not None) + "</g>"
    body += "".join(text(x + 4, 332 + j * 19, part, 15, SOFT, anchor="middle") for j, part in enumerate(LABELS.get(name, name).split("|")))
body += text(44, 386, "Local music’s share of each region’s Spotify chart. A note joins in the year its data begins.", 15.5, SOFT)
save("header.svg", 408, "Rebecca Wu. Local music's share of Spotify charts by region, 2019 to 2026", body, css)

# Banner for the page that plays the numbers.
wave = "".join(f'<rect class="beat" style="animation-delay:{-i * .23:.2f}s" x="{520 + i * 13}" y="28" width="6" height="{50 + 14 * math.sin(i):.0f}" rx="3" fill="{ACCENT}" opacity="{.45 + .02 * i:.2f}"/>' for i in range(24))
save("play.svg", 108, "Hear the data", f'<circle cx="74" cy="54" r="26" fill="{ACCENT}"/><path d="M66 41V67L88 54Z" fill="{PAPER}"/>' + text(122, 50, "Hear seven years of music charts", 26, font=SERIF) + text(122, 77, "Press play, drag through time, pick a region", 17, SOFT) + wave)

# The same numbers, for play/index.html.
quarters = sorted({q for _, q in share})
data = {"quarters": quarters, "regions": [{"name": n, "share": [round(share[n, q], 1) if (n, q) in share else None for q in quarters]} for n in REGIONS]}
(HERE.parent / "play/data.js").write_text("const DATA = " + json.dumps(data) + ";\n", encoding="utf-8")


def project(name, number, lines, label, chart):
    body = text(44, 62, number, 25, ACCENT, SERIF) + "".join(text(96, 62 + i * 35, l, 27, font=SERIF) for i, l in enumerate(lines))
    save(name, 176, " ".join(lines), body + f'<path d="M500 30V146" stroke="{LINE}" stroke-width="1.5"/>' + text(532, 45, label, 16, SOFT) + chart)


def bars(rows, top, unit="", space=30):
    out = ""
    for i, (label, value, main) in enumerate(rows):
        y, c = 62 + i * space, ACCENT if main else "#A9B0B9"
        out += text(532, y + 15, label, 16) + f'<rect class="bar" style="animation-delay:{i * .25}s" x="648" y="{y}" width="{float(value) / top * 130:.1f}" height="18" fill="{c}"/>' + text(786, y + 15, f"{value}{unit}", 16, weight=600)
    return out


dots = ""
for i in range(72):
    spot = f'cx="{539 + i % 18 * 17}" cy="{70 + i // 18 * 19}" r="6"'
    dots += f'<circle {spot} fill="#D5D9DE"/>' + (f'<circle class="dot" style="animation-delay:{i * .04:.2f}s" {spot} fill="{ACCENT}"/>' if i < 55 else "")
project("project-1.svg", "I", ["Is local music taking", "over the charts?"], "Rising in 55 of 72 countries", dots)
project("project-2.svg", "II", ["Can you spot a lasting hit", "in its first week?"], "Picking lasting hits (0.50 = a coin flip)", bars([("Debut rank", "0.47", False), ("Week 8 rank", "0.70", True)], 1, space=36) + f'<path d="M713 60V130" stroke="{INK}" stroke-width="1.5" stroke-dasharray="4 4"/>')
project("project-3.svg", "III", ["What should Spotify do", "next to grow?"], "My score for each option", bars([("Superfan plan", 4.5, True), ("New services", 3.05, False), ("Raise prices", 2.83, False), ("More ads", 2.4, False)], 5, space=25))
project("project-4.svg", "IV", ["Can AI send a complaint", "to the right team?"], "Agreed with the customer", bars([("Word counter", 62, False), ("Smaller AI", 78, False), ("Larger AI", 80, True)], 100, "%"))


def teaser(number, lines, art):
    project(f"question-{number}.svg", ["I", "II", "III", "IV"][number - 1], lines, "What’s your guess?", art)


def unsure(labels, space):
    return "".join(text(532, 77 + i * space, l, 16) + f'<rect class="tease" style="animation-delay:{-i * .9:.1f}s;animation-duration:{2.3 + i * .4:.1f}s" x="648" y="{62 + i * space}" width="130" height="18" fill="#A9B0B9"/>' + text(800, 77 + i * space, "?", 17, ACCENT, SERIF) for i, l in enumerate(labels))


teaser(1, ["Is local music taking", "over the charts?"], "".join(f'<circle class="blink" style="animation-delay:{-(i * 37 % 48) / 10}s" cx="{539 + i % 18 * 17}" cy="{70 + i // 18 * 19}" r="6" fill="{ACCENT}" opacity=".3"/>' for i in range(72)))
teaser(2, ["Can you spot a lasting hit", "in its first week?"], unsure(["Debut rank", "Week 8 rank"], 36))
teaser(3, ["What should Spotify do", "next to grow?"], unsure(["Raise prices", "Superfan plan", "More ads", "New services"], 25))
teaser(4, ["Can AI send a complaint", "to the right team?"], unsure(["Word counter", "Smaller AI", "Larger AI"], 30))
