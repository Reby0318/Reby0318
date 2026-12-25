"""Draw the profile page's moving pictures. Run: python3 art/make_art.py"""
from pathlib import Path
HERE = Path(__file__).parent
INK, CREAM, CORAL, GOLD, TEAL, PLUM = "#2B2140", "#FFF6E5", "#F2685A", "#FFC145", "#2FA79B", "#6C4AB6"
FONT = "font-family=\"'Avenir Next','Trebuchet MS',Verdana,sans-serif\""


def save(name, w, h, title, css, body):
    (HERE / name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" {FONT}><title>{title}</title>'
        f'<style>{css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>'
        f'<clipPath id="c"><rect width="{w}" height="{h}" rx="22"/></clipPath><g clip-path="url(#c)">{body}</g></svg>\n', encoding="utf-8")


def note(x, y, color, size=1):
    return f'<g transform="translate({x} {y}) scale({size})" fill="{color}"><ellipse rx="13" ry="9.5" transform="rotate(-20)"/><path d="M10-3h3.6v-46q3 12 17 15v9q-10-2-17-9z"/></g>'


# 1. A piano that plays the first two lines of a tune, one key per beat.
TUNE = [(0, 0), (0, 1), (4, 2), (4, 3), (5, 4), (5, 5), (4, 6), (3, 8), (3, 9), (2, 10), (2, 11), (1, 12), (1, 13), (0, 14)]  # (white key, beat)
START, BEATS, BEAT, KEY = 4, 18, 0.5, 63
COLORS = [CORAL, GOLD, TEAL, PLUM, CORAL, GOLD]
css, keys, notes = "", "", ""
for k in range(14):
    n = k - START
    hits = [b for key, b in TUNE if key == n]
    if hits:
        press, rise = "", "0%{opacity:0;transform:translateY(0)}"
        for b in hits:
            long = 1.6 if b in (6, 14) else 0.7
            a, z = 100 * b / BEATS, 100 * (b + long) / BEATS
            press += f"{a:.2f}%,{z:.2f}%{{fill:{COLORS[n]}}}{max(a - .01, 0):.2f}%,{z + .01:.2f}%{{fill:#fff}}" if b else f"0%,{z:.2f}%{{fill:{COLORS[n]}}}{z + .01:.2f}%{{fill:#fff}}"
            rise += (f"{a:.2f}%{{opacity:0;transform:translateY(0)}}" if b else "") + f"{a + .01:.2f}%{{opacity:1;transform:translateY(0)}}{z + .5:.2f}%{{opacity:0;transform:translateY(-55px)}}{z + .51:.2f}%{{opacity:0;transform:translateY(0)}}"
        css += f"@keyframes p{n}{{{press}100%{{fill:#fff}}}}@keyframes r{n}{{{rise}100%{{opacity:0}}}}.p{n}{{animation:p{n} {BEATS * BEAT}s linear infinite}}.r{n}{{opacity:0;animation:r{n} {BEATS * BEAT}s linear infinite}}"
        notes += f'<g class="r{n}">{note(k * KEY + 28, 212, COLORS[n])}</g>'
    keys += f'<rect class="p{n if hits else "x"}" x="{k * KEY}" y="232" width="{KEY - 3}" height="150" rx="7" fill="#fff"/>'
blacks = "".join(f'<rect x="{(k + 1) * KEY - 20}" y="232" width="37" height="78" rx="5" fill="{INK}"/>' for k in range(13) if (k - START) % 7 not in (2, 6))
save("piano.svg", 880, 360, "Hi, I'm Rebecca. A piano plays a tune.", css,
     f'<rect width="880" height="360" fill="{CREAM}"/><circle cx="800" cy="50" r="120" fill="{GOLD}" opacity=".35"/>'
     f'<text x="44" y="88" font-size="58" font-weight="800" fill="{INK}">Hi, I’m Rebecca!</text>'
     f'<text x="46" y="130" font-size="27" fill="{INK}">A musician who tests ideas with data.</text>'
     f'{notes}<rect y="224" width="880" height="140" fill="{INK}"/>{keys}{blacks}')


# 2. One card per project: a number, the question, and a small moving picture that shows the idea.
def card(name, number, lines, color, ink, css, art):
    text = "".join(f'<text x="118" y="{(82 if len(lines) == 2 else 100) + i * 42}" font-size="34" font-weight="800" fill="{ink}">{l}</text>' for i, l in enumerate(lines))
    save(name, 880, 180, " ".join(lines), css, f'<rect width="880" height="180" fill="{color}"/><circle cx="62" cy="90" r="34" fill="{ink}"/>'
         f'<text x="62" y="101" font-size="31" font-weight="800" text-anchor="middle" fill="{color}">{number}</text>{text}{art}')


bars = "".join(f'<rect class="b" style="animation-delay:{-i * .37:.2f}s" x="{640 + i * 32}" y="40" width="22" height="104" rx="6" fill="{[CREAM, GOLD][i % 2]}"/>' for i in range(6))
card("card-1.svg", 1, ["Is local music taking", "over the charts?"], TEAL, "#10302D",
     "@keyframes g{from{transform:scaleY(.25)}to{transform:scaleY(1)}}.b{transform-origin:0 144px;animation:g 1.1s ease-in-out infinite alternate}", bars)

dots = "".join(f'<circle cx="{620 + i * 29}" cy="120" r="{8 if i < 7 else 13}" fill="{INK if i < 7 else CORAL}"/>' for i in range(8))
card("card-2.svg", 2, ["Can you spot a lasting", "hit in its first week?"], GOLD, INK,
     "@keyframes w{0%{transform:translate(620px,96px)}" + "".join(f"{(i + .5) * 11:.1f}%{{transform:translate({620 + (i + .5) * 29:.0f}px,58px)}}{(i + 1) * 11}%{{transform:translate({620 + (i + 1) * 29}px,{96 if i < 6 else 90}px)}}" for i in range(7))
     + "100%{transform:translate(823px,90px)}}.w{transform:translate(823px,90px);animation:w 5s ease-in-out infinite}",
     dots + f'<text x="620" y="156" font-size="19" font-weight="700" text-anchor="middle" fill="{INK}">1</text><text x="823" y="160" font-size="19" font-weight="700" text-anchor="middle" fill="{INK}">week 8</text><g class="w">{note(0, 0, INK, .9)}</g>')

heart = "M0 12C-22-6-14-22-4-19Q0-18 0-12Q0-18 4-19C14-22 22-6 0 12Z"
hearts = "".join(f'<g transform="translate({x} 60)"><path class="h" style="animation-delay:{-d}s" d="{heart}" fill="{GOLD}"/></g>' for x, d in ((660, 0), (735, .9), (810, 1.7)))
card("card-3.svg", 3, ["What should Spotify", "do next to grow?"], CORAL, "#3B1220",
     "@keyframes h{from{transform:translateY(40px);opacity:0}40%{opacity:1}to{transform:translateY(-42px);opacity:0}}.h{animation:h 2.6s ease-out infinite}@keyframes t{from{transform:rotate(-5deg)}to{transform:rotate(4deg)}}.t{transform-origin:735px 120px;animation:t .9s ease-in-out infinite alternate}",
     f'{hearts}<g class="t"><path d="M645 92H825V112a10 10 0 0 0 0 20V152H645V132a10 10 0 0 0 0-20Z" fill="{CREAM}"/><path d="M785 97V148" stroke="{CORAL}" stroke-width="3" stroke-dasharray="6 6"/><text x="720" y="129" font-size="19" font-weight="800" text-anchor="middle" fill="#3B1220">SUPERFAN</text></g>')

trays = "".join(f'<path d="M{x} 118v36h84v-36" fill="none" stroke="{CREAM}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/><text x="{x + 42}" y="145" font-size="19" font-weight="700" text-anchor="middle" fill="{CREAM}">{t}</text>' for x, t in ((635, "Team A"), (755, "Team B")))
card("card-4.svg", 4, ["Can AI send a complaint", "to the right team?"], PLUM, CREAM,
     "@keyframes e{0%,8%{transform:translate(737px,40px)}30%{transform:translate(677px,40px)}42%,50%{transform:translate(677px,98px)}50.1%,58%{transform:translate(737px,40px)}80%{transform:translate(797px,40px)}92%,100%{transform:translate(797px,98px)}}.e{transform:translate(737px,40px);animation:e 5s ease-in-out infinite}",
     f'<g class="e"><rect x="-31" y="-21" width="62" height="42" rx="6" fill="{GOLD}"/><path d="M-29-18L0 4L29-18" fill="none" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/></g>{trays}')

# 3. The regional chart as notes on a staff. Shares: Global Repertoire Shift, third quarter of 2026.
REGIONS = [("Australasia", 5), ("USA & Canada", 17), ("Europe", 61), ("Latin America", 68), ("Asia", 77), ("Middle East &|North Africa", 85), ("Sub-Saharan|Africa", 93)]
body = f'<rect width="880" height="330" fill="{CREAM}"/><text x="40" y="48" font-size="26" font-weight="800" fill="{INK}">How much of each region’s chart is local music?</text><text x="40" y="76" font-size="18" fill="{INK}">Higher note = more local. Spotify, July–September 2026.</text>'
body += "".join(f'<path d="M40 {118 + i * 29}H840" stroke="{INK}" opacity=".22" stroke-width="2"/>' for i in range(5))
for i, (name, v) in enumerate(REGIONS):
    x, y, c = 82 + i * 116, 236 - v * 1.3, [TEAL, CORAL, PLUM][i % 3]
    body += f'<g class="n" style="animation-delay:{i * .18:.2f}s">{note(x, round(y), c)}<text x="{x + 19}" y="{y + 9:.0f}" font-size="21" font-weight="800" fill="{INK}" stroke="{CREAM}" stroke-width="5" paint-order="stroke">{v}%</text></g>'
    body += "".join(f'<text x="{x + 5}" y="{282 + j * 20}" font-size="15.5" font-weight="600" text-anchor="middle" fill="{INK}">{l.replace("&", "&amp;")}</text>' for j, l in enumerate(name.split("|")))
save("local-music.svg", 880, 330, "Local share of streams on Spotify charts by region", "@keyframes n{0%,12%,100%{transform:none}6%{transform:translateY(-9px)}}.n{animation:n 3.2s ease-in-out infinite}", body)
