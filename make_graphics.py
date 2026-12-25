"""Draw the banner and the tools panel for the profile page. Run: python make_graphics.py"""
from pathlib import Path

OUT = Path(__file__).parent / "assets"
FONT = "font-family=\"'Segoe UI',system-ui,-apple-system,Helvetica,Arial,sans-serif\""
MONO = "font-family=\"ui-monospace,Consolas,Menlo,monospace\""
BG, PANEL, LINE, TEXT, MUTED = "#0B1220", "#121C2E", "#24324A", "#F4F7FB", "#A3B1C6"
BRONZE, SILVER, GOLD, TEAL = "#D08A54", "#B9C4D3", "#F0C04F", "#3FC1B0"

STYLE = """<style>
.dot{animation:move 5s linear infinite}
@keyframes move{0%{transform:translateX(0);opacity:0}12%{opacity:1}88%{opacity:1}100%{transform:translateX(380px);opacity:0}}
@media (prefers-reduced-motion:reduce){.dot{animation:none;opacity:.9}}
</style>"""


def banner():
    layers = [("bronze", "raw, as it arrived", BRONZE), ("silver", "cleaned and tested", SILVER), ("gold", "ready for reports", GOLD)]
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 400" role="img" aria-labelledby="t">'
             f'<title id="t">Sayan Jana, data engineer. Raw data in, trusted data out.</title>{STYLE}'
             f'<rect width="1200" height="400" rx="18" fill="{BG}"/>']
    parts.append(f'<text x="64" y="160" fill="{TEXT}" font-size="76" font-weight="700" letter-spacing="-2" {FONT}>Sayan Jana</text>'
                 f'<text x="66" y="214" fill="{TEAL}" font-size="34" font-weight="600" {FONT}>Data engineer</text>'
                 f'<text x="66" y="272" fill="{MUTED}" font-size="27" {FONT}>Raw data in, trusted data out.</text>'
                 f'<text x="66" y="310" fill="{MUTED}" font-size="27" {FONT}>Microsoft Fabric, Spark, SQL, Python</text>')
    for i, (name, note, colour) in enumerate(layers):
        y = 62 + i * 96
        parts.append(f'<rect x="700" y="{y}" width="436" height="80" rx="10" fill="{PANEL}" stroke="{LINE}"/>'
                     f'<rect x="700" y="{y}" width="8" height="80" rx="4" fill="{colour}"/>'
                     f'<text x="730" y="{y + 34}" fill="{colour}" font-size="25" font-weight="600" {MONO}>{name}</text>'
                     f'<text x="1112" y="{y + 33}" fill="{MUTED}" font-size="21" text-anchor="end" {FONT}>{note}</text>'
                     f'<line x1="730" y1="{y + 58}" x2="1112" y2="{y + 58}" stroke="{LINE}" stroke-width="2"/>')
        # Fewer, larger records in each layer: data is refined as it moves down.
        for n in range(6 - i * 2):
            delay = -5 * n / (6 - i * 2)
            parts.append(f'<circle class="dot" cx="{731}" cy="{y + 58}" r="{4 + i * 1.5}" fill="{colour}" style="animation-delay:{delay:.2f}s"/>')
    parts.append("</svg>")
    return "".join(parts)


def tools():
    groups = [("Platform", BRONZE, ["Microsoft Fabric", "OneLake", "Azure Synapse"]),
              ("Transform", SILVER, ["Apache Spark", "SQL", "Python"]),
              ("Store and serve", GOLD, ["Delta Lake", "Lakehouse", "Power BI"]),
              ("Ship", TEAL, ["Git", "GitHub Actions", "VS Code"])]
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 270" role="img" aria-labelledby="t">'
             '<title id="t">Tools: ' + "; ".join(f"{g}: {', '.join(i)}" for g, _, i in groups) + "</title>"
             f'<rect width="1200" height="270" rx="18" fill="{BG}"/>']
    for i, (group, colour, items) in enumerate(groups):
        x = 48 + i * 284
        parts.append(f'<rect x="{x}" y="42" width="252" height="4" rx="2" fill="{colour}"/>'
                     f'<text x="{x}" y="88" fill="{colour}" font-size="25" font-weight="600" {FONT}>{group}</text>')
        for j, item in enumerate(items):
            parts.append(f'<text x="{x}" y="{136 + j * 42}" fill="{TEXT}" font-size="26" {FONT}>{item}</text>')
    parts.append("</svg>")
    return "".join(parts)


OUT.mkdir(exist_ok=True)
(OUT / "banner.svg").write_text(banner(), encoding="utf-8")
(OUT / "tools.svg").write_text(tools(), encoding="utf-8")
