import os

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = "/mnt/user-data/outputs/zefir-logo"
os.makedirs(OUT, exist_ok=True)

FONT = "Poppins, Jost, 'Work Sans', 'Helvetica Neue', Arial, sans-serif"

LEVELS_FULL = [-1.45, -1.00, -0.62, -0.30, 0.30, 0.62, 1.00, 1.45]
LEVELS_MIN = [-0.62, -0.30, 0.30, 0.62]

LIGHT = {
    "ring": "#5DCAA5",
    "disc": "#0F6E56",
    "inner": "#0F6E56",
    "mid": "#1D9E75",
    "outer": "#5DCAA5",
    "text": "#1A1A18",
    "sub": "#6B6B66",
}
DARK = {
    "ring": "#1D9E75",
    "disc": "#5DCAA5",
    "inner": "#9FE1CB",
    "mid": "#5DCAA5",
    "outer": "#1D9E75",
    "text": "#EDEDE8",
    "sub": "#9C9A92",
}


def streamlines(cx, cy, s, levels, npts=70):
    """Contours of psi = U y (1 - a^2/r^2) mapped to SVG coordinates."""
    a, u, n = 1.0, 1.0, 900
    x = np.linspace(-3.4, 3.4, n)
    y = np.linspace(-2.4, 2.4, n)
    xx, yy = np.meshgrid(x, y)
    r2 = xx**2 + yy**2
    psi = u * yy * (1.0 - a**2 / np.maximum(r2, 1e-12))
    psi[r2 < a**2] = np.nan

    fig = plt.figure()
    cs = plt.contour(xx, yy, psi, levels=sorted(levels))
    plt.close(fig)

    paths = []
    for lev, segs in zip(cs.levels, cs.allsegs):
        for arr in segs:
            if len(arr) < 12:
                continue
            step = max(1, len(arr) // npts)
            arr = arr[::step]
            pts = [(cx + p[0] * s, cy - p[1] * s) for p in arr]
            d = "M%.2f %.2f" % pts[0] + "".join("L%.2f %.2f" % p for p in pts[1:])
            paths.append((float(lev), d))
    return paths


def band(lev, pal):
    """Colour and relative weight by distance from the body."""
    m = abs(lev)
    if m <= 0.35:
        return pal["inner"], 1.00, 1.0
    if m <= 0.70:
        return pal["mid"], 0.87, 0.88
    if m <= 1.10:
        return pal["mid"], 0.72, 0.75
    return pal["outer"], 0.52, 0.62


def mark(cx, cy, cyl_r, badge_r, base_sw, pal, levels, clip_id):
    s = cyl_r / 1.0
    paths = streamlines(cx, cy, s, levels)
    out = [
        '<defs><clipPath id="%s"><circle cx="%.1f" cy="%.1f" r="%.1f"/>'
        "</clipPath></defs>" % (clip_id, cx, cy, badge_r),
        '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="none" stroke="%s" '
        'stroke-width="%.2f" opacity="0.6"/>'
        % (cx, cy, badge_r, pal["ring"], base_sw * 0.7),
        '<g clip-path="url(#%s)" fill="none" stroke-linecap="round" '
        'stroke-linejoin="round">' % clip_id,
    ]
    for lev, d in paths:
        col, op, w = band(lev, pal)
        out.append(
            '<path d="%s" stroke="%s" stroke-width="%.2f" opacity="%.2f"/>'
            % (d, col, base_sw * w, op)
        )
    out.append("</g>")
    out.append(
        '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/>'
        % (cx, cy, cyl_r, pal["disc"])
    )
    return "\n  ".join(out)


def write(name, w, h, body, title, desc):
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" '
        'width="%d" height="%d" role="img" aria-labelledby="t d">\n'
        '  <title id="t">%s</title>\n  <desc id="d">%s</desc>\n  %s\n</svg>\n'
        % (w, h, w, h, title, desc, body)
    )
    path = os.path.join(OUT, name)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(svg)
    print(name, len(svg), "bytes")


TITLE = "zefir"
DESC = (
    "Streamlines of uniform flow past a circular cylinder, contours of the "
    "streamfunction psi = U y (1 - a^2/r^2)."
)

# 1. square mark, light
write(
    "zefir-mark.svg", 200, 200,
    mark(100, 100, 48, 96, 2.3, LIGHT, LEVELS_FULL, "c1"),
    TITLE, DESC,
)

# 2. square mark, dark backgrounds
write(
    "zefir-mark-dark.svg", 200, 200,
    mark(100, 100, 48, 96, 2.3, DARK, LEVELS_FULL, "c2"),
    TITLE, DESC,
)

# 3. monochrome mark, inherits currentColor
MONO = {k: "currentColor" for k in LIGHT}
write(
    "zefir-mark-mono.svg", 200, 200,
    mark(100, 100, 48, 96, 2.3, MONO, LEVELS_FULL, "c3"),
    TITLE, DESC,
)

# 4. favicon, simplified
write(
    "zefir-favicon.svg", 64, 64,
    mark(32, 32, 16, 30, 2.0, LIGHT, LEVELS_MIN, "c4"),
    TITLE, "zefir favicon",
)

# 5 & 6. horizontal lockup
for suffix, pal in (("", LIGHT), ("-dark", DARK)):
    body = mark(62, 60, 26, 52, 1.35, pal, LEVELS_FULL, "c5" + suffix)
    body += (
        '\n  <text x="136" y="76" font-family="%s" font-size="46" '
        'font-weight="500" letter-spacing="9" fill="%s">zefir</text>'
        % (FONT, pal["text"])
    )
    write(
        "zefir-logo%s.svg" % suffix, 330, 120, body,
        TITLE, DESC,
    )

# 7 & 8. stacked lockup with tagline
for suffix, pal in (("", LIGHT), ("-dark", DARK)):
    body = mark(160, 112, 48, 96, 2.3, pal, LEVELS_FULL, "c7" + suffix)
    body += (
        '\n  <text x="160" y="268" text-anchor="middle" font-family="%s" '
        'font-size="52" font-weight="500" letter-spacing="11" fill="%s">'
        "zefir</text>" % (FONT, pal["text"])
    )
    body += (
        '\n  <text x="160" y="294" text-anchor="middle" font-family="%s" '
        'font-size="13" letter-spacing="2" fill="%s">'
        "turning flow into insight</text>" % (FONT, pal["sub"])
    )
    write(
        "zefir-logo-stacked%s.svg" % suffix, 320, 320, body,
        TITLE, DESC,
    )
