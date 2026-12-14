"""Draw the footprint factor charts from the tables in footprint-factors.md.

Run after changing a factor: python3 scripts/plot_factors.py
"""

import math
import re
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / "docs"
PAGE = (DOCS / "methodology/footprint-factors.md").read_text()
# Same colours as the production type badges.
COLOURS = dict(
    re.findall(r"\.gen--(\w+) \{ background: (#\w{6})", (DOCS / "stylesheets/extra.css").read_text())
)
INK = "#74839a"  # readable on both the light and the dark theme


def factors(heading):
    """Return (name, operational, life-cycle) for each row with values."""
    section = PAGE.split(f"## {heading}", 1)[1].split("### Sources", 1)[0]
    rows = []
    for line in section.splitlines():
        cells = [re.sub(r"<sup>.*?</sup>", "", c).strip() for c in line.strip("|").split("|")]
        if line.startswith("|") and re.fullmatch(r"[\d.]+", cells[-1]):
            rows.append((cells[0], float(cells[-2]), float(cells[-1])))
    assert len(rows) == 15, f"{heading}: expected 15 production types, got {len(rows)}"
    return rows


def soft(colour):
    """Lighter step of a colour, for operational values."""
    return "#" + "".join(f"{round(v * 0.6 + 255 * 0.4):02x}" for v in bytes.fromhex(colour[1:]))


def chart(rows, unit, low, high):
    """Grouped bars on a log scale from 10^low to 10^high."""
    width, height, left, top, bottom = 900, 430, 60, 40, 320
    step = (width - left) / len(rows)

    def y(value):
        return bottom - (math.log10(value) - low) / (high - low) * (bottom - top)

    def text(x, ty, content, anchor="middle", extra=""):
        return f'<text x="{x:.1f}" y="{ty:.1f}" text-anchor="{anchor}"{extra}>{content}</text>'

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'font-family="Red Hat Display, sans-serif" font-size="13" fill="{INK}">',
        text(14, (top + bottom) / 2, unit, extra=f' transform="rotate(-90 14 {(top + bottom) / 2})"'),
    ]
    for exponent in range(low, high + 1):
        line = y(10**exponent)
        out.append(f'<path d="M{left} {line:.1f}H{width}" stroke="{INK}" stroke-opacity=".25"/>')
        out.append(text(left - 6, line + 4, f"{10**exponent:g}", "end"))
    for i, (name, *values) in enumerate(rows):
        centre = left + step * (i + 0.5)
        colour = COLOURS[name.lower().replace(" ", "_")]
        for x, value, fill in zip((centre - 17, centre + 1), values, (soft(colour), colour)):
            end = y(value) if value else bottom
            if value:
                out.append(f'<rect x="{x:.1f}" y="{end:.1f}" width="16" height="{bottom - end:.1f}" fill="{fill}"/>')
            label = f"translate({x + 12:.1f} {end - 4:.1f}) rotate(-90)"
            out.append(f'<text transform="{label}" font-size="10">{value:g}</text>')
        out.append(text(centre, bottom + 16, name, "end", f' transform="rotate(-40 {centre:.1f} {bottom + 16})"'))
    for x, opacity, label in ((left, ".45", "Operational (lighter)"), (left + 170, "1", "Life-cycle")):
        out.append(f'<rect x="{x}" y="6" width="12" height="12" fill="{INK}" fill-opacity="{opacity}"/>')
        out.append(text(x + 18, 17, label, "start"))
    return "\n".join(out + ["</svg>", ""])


for slug, heading, unit, low, high in (
    ("carbon", "Carbon Intensity", "gCO₂eq/kWh (log scale)", 0, 4),
    ("water", "Water Consumption", "L/kWh (log scale)", -2, 3),
):
    target = DOCS / f"assets/images/methodology/factors-{slug}.svg"
    target.write_text(chart(factors(heading), unit, low, high))
