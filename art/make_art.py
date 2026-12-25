"""Draw the profile page's charts from project results. Run: python3 art/make_art.py"""
from pathlib import Path
HERE = Path(__file__).parent
INK, SOFT, LINE, PAPER, ACCENT = "#1F2A37", "#5B6573", "#CBD0D6", "#FBFAF7", "#8C2F39"
SERIF, SANS = "Georgia,'Times New Roman',serif", "'Helvetica Neue',Helvetica,Arial,sans-serif"


def text(x, y, s, size=17, color=INK, font=SANS, anchor="start", weight=400):
    s = str(s).replace("&", "&amp;")
    return f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}">{s}</text>'


def save(name, h, title, body):
    (HERE / name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 {h}" role="img"><title>{title.replace("&", "&amp;")}</title>'
        f'<rect x=".75" y=".75" width="878.5" height="{h - 1.5}" rx="6" fill="{PAPER}" stroke="{LINE}" stroke-width="1.5"/>{body}</svg>\n', encoding="utf-8")


# Header: local share of charted streams by region, written as notes. Global Repertoire Shift, third quarter of 2026.
REGIONS = [("Australasia", 5), ("USA & Canada", 17), ("Europe", 61), ("Latin America", 68), ("Asia", 77), ("Middle East &|North Africa", 85), ("Sub-Saharan|Africa", 93)]
body = text(44, 82, "Rebecca Wu", 50, font=SERIF) + text(46, 116, "Classically trained musician. MBA candidate in IT and Business Analytics.", 21, SOFT)
body += "".join(f'<path d="M44 {170 + i * 24}H836" stroke="{LINE}" stroke-width="1.5"/>' for i in range(5))
body += f'<path d="M829 170V266M836 170V266" stroke="{INK}" stroke-width="2"/>'
for i, (name, v) in enumerate(REGIONS):
    x, y, c = 92 + i * 112, 268 - v * 1.08, ACCENT if v > 50 else INK
    stem = f"M{x + 9.5} {y - 3:.1f}V{y - 44:.1f}" if v < 50 else f"M{x - 9.5} {y + 3:.1f}V{y + 44:.1f}"
    body += f'<ellipse cx="{x}" cy="{y:.1f}" rx="10.5" ry="7.5" transform="rotate(-20 {x} {y:.1f})" fill="{c}"/><path d="{stem}" stroke="{c}" stroke-width="2"/>'
    body += f'<rect x="{x + 15}" y="{y - 10:.1f}" width="39" height="19" fill="{PAPER}"/>' + text(x + 17, f"{y + 6:.1f}", f"{v}%", 17, c, weight=600)
    body += "".join(text(x + 4, 312 + j * 19, part, 15, SOFT, anchor="middle") for j, part in enumerate(name.split("|")))
body += text(44, 366, "Each note is a region. The higher it sits, the more of its Spotify chart is local music (July–September 2026).", 15.5, SOFT)
save("header.svg", 390, "Rebecca Wu, classically trained musician and MBA candidate", body)


def project(name, number, lines, label, chart):
    body = text(44, 62, number, 25, ACCENT, SERIF) + "".join(text(96, 62 + i * 35, l, 27, font=SERIF) for i, l in enumerate(lines))
    save(name, 176, " ".join(lines), body + f'<path d="M500 30V146" stroke="{LINE}" stroke-width="1.5"/>' + text(532, 45, label, 16, SOFT) + chart)


def bars(rows, top, unit="", space=30):
    out = ""
    for i, (label, value, main) in enumerate(rows):
        y, c = 62 + i * space, ACCENT if main else "#A9B0B9"
        out += text(532, y + 15, label, 16) + f'<rect x="648" y="{y}" width="{float(value) / top * 130:.1f}" height="18" fill="{c}"/>' + text(786, y + 15, f"{value}{unit}", 16, weight=600)
    return out


dots = "".join(f'<circle cx="{539 + i % 18 * 17}" cy="{70 + i // 18 * 19}" r="6" fill="{ACCENT if i < 55 else "#D5D9DE"}"/>' for i in range(72))
project("project-1.svg", "I", ["Is local music taking", "over the charts?"], "Rising in 55 of 72 countries", dots)
project("project-2.svg", "II", ["Can you spot a lasting hit", "in its first week?"], "Picking lasting hits (0.50 = a coin flip)", bars([("Debut rank", "0.47", False), ("Week 8 rank", "0.70", True)], 1, space=36) + f'<path d="M713 60V130" stroke="{INK}" stroke-width="1.5" stroke-dasharray="4 4"/>')
project("project-3.svg", "III", ["What should Spotify do", "next to grow?"], "My score for each option", bars([("Superfan plan", 4.5, True), ("New services", 3.05, False), ("Raise prices", 2.83, False), ("More ads", 2.4, False)], 5, space=25))
project("project-4.svg", "IV", ["Can AI send a complaint", "to the right team?"], "Agreed with the customer", bars([("Word counter", 62, False), ("Smaller AI", 78, False), ("Larger AI", 80, True)], 100, "%"))
