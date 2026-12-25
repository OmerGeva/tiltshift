"""Sri Vadapathira Kaliamman Temple. Serangoon Road is on the negative Y side.

Two street gopurams, the barrel-vaulted prayer hall and three rear vimanas.
Statues, painted scenes and lettering are left out. Their niches stay empty.
"""

from math import cos, pi, sin

from art import clear_glass, glass, metal, pavers, warm, washed

PLACE = dict(
    name="Sri Vadapathira Kaliamman Temple",
    at=[103.857982, 1.3153776],
    angle=51.8,
    group="attraction",
    view=[0, -4, 3.6, 20.65, 62, -38],
    detail=90,
    replace=[[(-11, -9), (11, -9), (11, 11), (-11, 11)]],
    lot=dict(ground=[-12, -12.5, 12, 12], surface="plaza"),
)

TEAL = washed("2f8577")
DEEP = "2c6f70"
WALL = "3b8b7d"
MINT = washed("7fc2a6")
BLUE = washed("8097b4")
SLATE = "5b7f8c"
CREAM = washed("e3cfa4")
ROSE = "a9566a"
WINE = "7d3f50"
PINK = "d9a3a6"
LATTICE = "8fa3b8"
NICHE = "33293a"
DOOR = "4a3029"
GOLD = metal("d9a23c")
ROOF = "b9b6ab"
VAULT = "a9b3b1"
STEEL = "d8d4c4"


def finial(m, x, y, z, h=0.62):
    """A kalasam: one spindle far away, a turned pot up close."""
    if m.detail:
        m.lathe(x, y, [(0.07, z), (0.17, z + h * 0.28), (0.06, z + h * 0.55), (0, z + h)], GOLD, 6)
    else:
        m.column(x, y, z, 0.15, h, GOLD, 3, 0, False)


def horseshoe(m, x, y, z, r, tint, rim):
    """A flat kudu gable facing the street."""
    n = 10 if m.detail else 5
    pts = [(x + r * cos(pi * i / n), y, z + 1.15 * r * sin(pi * i / n)) for i in range(n + 1)]
    for a, b in zip(pts, pts[1:]):
        m.tri((x, y, z), b, a, tint)
    if m.detail:
        m.rail(pts, r * 0.13, rim, 4)


def sala(m, x, y, z, w, d, h, tint, count, horns=False):
    """A wagon roof with its ridge parallel to the street."""
    n = 8 if m.detail else 4
    # Slightly waisted at the springing, full at the shoulder.
    arc = [(y - d / 2 * cos(pi * i / n), z + h * sin(pi * i / n) ** 0.8) for i in range(n + 1)]
    l, r = x - w / 2, x + w / 2
    for (y1, z1), (y2, z2) in zip(arc, arc[1:]):
        m.quad((l, y1, z1), (r, y1, z1), (r, y2, z2), (l, y2, z2), tint)
        m.tri((r, y, z), (r, y2, z2), (r, y1, z1), ROSE)
        m.tri((l, y, z), (l, y1, z1), (l, y2, z2), ROSE)
    if horns:
        for s in (-1, 1):
            m.box(x + s * (w / 2 + 0.06), y, z, 0.24, d * 0.9, h * 0.95, BLUE, bottom=False)
            m.box(x + s * (w / 2 + 0.17), y, z + h * 0.8, 0.24, d * 0.42, h * 0.52, BLUE, bottom=False)
    if m.detail:
        ribs = max(4, round(w / 0.55))
        for i in range(ribs):
            u = l + (i + 0.5) * w / ribs
            m.rail([(u, a, b) for a, b in arc[1:-3]], 0.035, PINK, 3)
    for i in range(count):
        finial(m, x + (i - (count - 1) / 2) * w * 0.8 / count, y, z + h - 0.04)


def bands(m, x, y, z, w, d, rows):
    """Stacked mouldings. Each row is height, projection and tint."""
    for h, out, tint in rows:
        m.box(x, y, z, w + 2 * out, d + 2 * out, h, tint, bottom=out > 0.1)
        z += h
    return z


def pillar(m, x, y, z, h, w=0.3, tint=BLUE):
    m.box(x, y, z, w, w, h, tint, top=False, bottom=False)
    if m.detail:
        m.box(x, y, z, w + 0.1, w + 0.1, 0.2, CREAM, bottom=False)
        m.box(x, y, z + h - 0.42, w + 0.12, w + 0.12, 0.12, ROSE)
        m.box(x, y, z + h - 0.24, w + 0.24, w + 0.24, 0.24, CREAM, top=False)


def arch(m, x, y, half, spring, top, depth, tint):
    """The wall over a round doorway, with its soffit."""
    n = 10 if m.detail else 4
    pts = [(x - half * cos(pi * i / n), spring + half * sin(pi * i / n)) for i in range(n + 1)]
    for (x1, z1), (x2, z2) in zip(pts, pts[1:]):
        m.quad((x1, y, z1), (x2, y, z2), (x2, y, top), (x1, y, top), tint)
        m.quad((x1, y, z1), (x1, y + depth, z1), (x2, y + depth, z2), (x2, y, z2), PINK)
    if m.detail:
        for r, t, tone in ((half + 0.09, 0.1, CREAM), (half + 0.3, 0.12, ROSE)):
            m.rail([(x - r * cos(pi * i / 12), y - 0.05, spring + r * sin(pi * i / 12)) for i in range(13)],
                   t, tone, 4)
        for i in range(11):
            a = pi * (i + 0.5) / 11
            m.box(x - (half + 0.45) * cos(a), y - 0.05, spring + (half + 0.45) * sin(a) - 0.07,
                  0.13, 0.1, 0.14, PINK)
        horseshoe(m, x, y - 0.14, spring + half + 0.34, 0.24, MINT, CREAM)


def niche(m, x, y, z, w, h, round_top=True):
    """An empty shrine recess, drawn as a dark panel in a frame."""
    m.box(x, y - 0.02, z, w, 0.05, h, NICHE, bottom=False)
    if round_top:
        n = 8 if m.detail else 4
        pts = [(x + w / 2 * cos(pi * i / n), y - 0.045, z + h + w / 2 * sin(pi * i / n)) for i in range(n + 1)]
        for a, b in zip(pts, pts[1:]):
            m.tri((x, y - 0.045, z + h), b, a, NICHE)
        if m.detail:
            m.rail(pts, 0.1, CREAM, 4)
    elif m.detail:
        m.box(x, y - 0.08, z + h - 0.16, w + 0.1, 0.1, 0.2, CREAM)
    if m.detail:
        m.box(x, y - 0.14, z, w + 0.2, 0.26, 0.16, SLATE)


def kudus(m, x, y, z, w, n):
    if m.detail:
        for i in range(n):
            horseshoe(m, x + (i + 0.5 - n / 2) * w / n, y, z, 0.2, PINK if i % 2 else MINT, CREAM)


def main_gopuram(m):
    c, f, d = -5, -9, 3
    mid = f + d / 2
    # Ground storey. A square portal between two round passages.
    for a, b in ((-6, -4.95), (-3.35, -1.45), (1.45, 3.35), (4.95, 6)):
        m.box(c + (a + b) / 2, mid, 0, b - a, d, 4.75, TEAL, top=False, bottom=False)
        m.box(c + (a + b) / 2, f - 0.1, 0, b - a, 0.22, 0.42, DEEP, bottom=False)
        if m.detail:
            m.box(c + (a + b) / 2, f - 0.08, 0.42, b - a, 0.18, 0.2, BLUE, bottom=False)
            m.box(c + (a + b) / 2, f - 0.13, 0.62, b - a, 0.28, 0.18, MINT)
            m.box(c + (a + b) / 2, f - 0.08, 0.8, b - a, 0.18, 0.16, ROSE)
    for s in (-1, 1):
        arch(m, c + s * 4.15, f, 0.8, 2.2, 4.75, d, TEAL)
        m.box(c + s * 1.33, f - 0.06, 0, 0.26, 0.24, 4.05, CREAM, top=False, bottom=False)
        for x in (1.72, 3.1, 5.8):
            pillar(m, c + s * x, f - 0.12, 0.96, 3.72, 0.24)
        # Blank panels stand in for the guardian figures.
        m.box(c + s * 2.41, f - 0.03, 1.15, 0.92, 0.08, 2.9, SLATE)
    m.box(c, mid, 4.05, 2.9, d, 0.7, TEAL, top=False)
    m.box(c, f - 0.08, 4.05, 2.9, 0.18, 0.2, CREAM)
    # Dim lamps inside the hall, seen through the open portal.
    m.box(c, f + d - 0.2, 0.15, 2.88, 0.1, 3.9, DOOR)
    m.box(c, f + d - 0.27, 1.1, 1.3, 0.05, 1.7, warm("9a7044"))
    for s in (-1, 1):
        m.box(c + s * 4.15, f + d - 0.15, 0, 1.6, 0.1, 3, DOOR)
        m.box(c + s * 1.36, f + 0.72, 0.05, 0.12, 1.4, 3.8, DOOR)
    z = bands(m, c, mid, 4.75, 12, d, [
        (0.26, 0.1, CREAM), (0.24, 0.32, WINE), (0.32, 0.48, BLUE), (0.16, 0.36, ROSE),
        (0.36, 0.2, MINT), (0.13, 0.3, CREAM)])
    kudus(m, c, f - 0.51, 5.27, 11.8, 12)
    petals(m, c, f - 0.23, 5.76, 12.0, 34)
    # Lower wings with lattice roofs.
    for s in (-1, 1):
        x = c + s * 3.85
        m.box(x, mid + 0.1, z, 3.4, 2.2, 1.7, DEEP, top=False, bottom=False)
        niche(m, x, f + 0.5, z, 1.2, 0.95)
        for u in (-1.5, -0.95, 0.95, 1.5):
            pillar(m, x + u, f + 0.44, z, 1.7, 0.18)
        top = bands(m, x, mid + 0.1, z + 1.7, 3.4, 2.2, [(0.15, 0.1, CREAM), (0.17, 0.3, ROSE), (0.2, 0.2, PINK)])
        sala(m, x, mid + 0.1, top, 3.3, 1.9, 0.68, LATTICE, 3)
        # Free-standing circular halo at each outer end.
        m.box(c + s * 5.85, mid, z, 0.55, 1.2, 0.8, SLATE, bottom=False)
        horseshoe(m, c + s * 5.8, f + 0.8, z + 0.8, 0.45, ROSE, CREAM)
    # Taller centre bay.
    m.box(c, mid, z, 4.35, 2.6, 2.1, DEEP, top=False, bottom=False)
    niche(m, c, f + 0.2, z, 1.65, 1.6, False)
    for s in (-1, 1):
        pillar(m, c + s * 0.98, f + 0.12, z, 2.1, 0.24)
        pillar(m, c + s * 2.02, f + 0.12, z, 2.1, 0.24)
    top = bands(m, c, mid, z + 2.1, 4.35, 2.6, [
        (0.18, 0.08, CREAM), (0.2, 0.34, WINE), (0.2, 0.42, MINT), (0.14, 0.18, PINK)])
    kudus(m, c, f + 0.2 - 0.46, z + 2.51, 4.6, 5)
    m.box(c, mid, top, 3.85, 1.95, 0.3, ROSE, top=False, bottom=False)
    top = bands(m, c, mid, top + 0.3, 3.85, 1.95, [(0.14, 0.18, BLUE)])
    sala(m, c, mid, top, 3.55, 1.7, 0.72, PINK, 5, True)
    horseshoe(m, c, mid - 0.92, top - 0.45, 0.58, MINT, CREAM)


def small_gopuram(m):
    c, f, d = 7.7, -9, 2.8
    mid = f + d / 2
    for s in (-1, 1):
        m.box(c + s * 3.05, mid, 0, 0.5, d, 4.45, TEAL, top=False, bottom=False)
        m.box(c + s * 1.85, f + 1.95, 0, 1.95, 1.7, 3.7, SLATE, top=False, bottom=False)
        m.box(c + s * 1.85, f + 1.0, 0, 1.6, 0.3, 0.95, PINK, bottom=False)
        m.box(c + s * 1.1, f + 0.72, 0, 0.55, 0.55, 1.35, CREAM, bottom=False)
        m.column(c + s * 1.1, f + 0.72, 1.35, 0.2, 1.95, MINT, 8 if m.detail else 5, cap=False)
        m.box(c + s * 1.1, f + 0.72, 3.3, 0.56, 0.56, 0.22, ROSE)
        if m.detail:
            m.box(c + s * 1.1, f + 0.72, 2.6, 0.48, 0.48, 0.14, ROSE)
            m.box(c + s * 1.85, f + 0.9, 0.3, 1.66, 0.3, 0.16, MINT)
            m.box(c + s * 3.05, f - 0.05, 0.1, 0.34, 0.12, 4.0, PINK)
    m.box(c, f + 1.5, 2.95, 1.8, 0.4, 0.75, WINE)
    m.box(c, f + d - 0.12, 0.2, 1.75, 0.1, 2.75, DOOR)
    m.box(c, f + d - 0.19, 0.9, 0.75, 0.05, 1.35, warm("9a7044"))
    for i in range(3 if m.detail else 1):
        m.box(c, f + 0.6 + i * 0.3, 0, 1.6, 1.2 - i * 0.3, 0.15 * (i + 1), "77736f", bottom=False)
    # Curved blue hood over the portal, without its emblems.
    n = 5 if m.detail else 2
    hood = [(f + 1.15 * cos(pi / 2 * i / n), 3.35 + 1.1 * sin(pi / 2 * i / n)) for i in range(n + 1)]
    for (y1, z1), (y2, z2) in zip(hood, hood[1:]):
        m.quad((c - 2.8, y1, z1), (c + 2.8, y1, z1), (c + 2.8, y2, z2), (c - 2.8, y2, z2), SLATE)
    z = bands(m, c, mid, 4.45, 6.6, d, [(0.28, 0.08, CREAM)])
    # Domed pavilions at both corners.
    for s in (-1, 1):
        x, y = c + s * 2.65, mid - 0.45
        m.box(x, y, z, 0.95, 1.2, 0.95, ROSE, top=False, bottom=False)
        for u in (-0.42, 0.42):
            pillar(m, x + u, y - 0.6, z, 0.95, 0.15, MINT)
        top = bands(m, x, y, z + 0.95, 0.95, 1.2, [(0.14, 0.2, ROSE), (0.14, 0.12, BLUE), (0.16, 0, CREAM)])
        m.dome(x, y, top, 0.52, 0.48, MINT, 10 if m.detail else 5, 4 if m.detail else 2)
        finial(m, x, y, top + 0.45, 0.6)
    m.box(c, mid, z, 3.75, 2.3, 2.15, DEEP, top=False, bottom=False)
    niche(m, c, mid - 1.15, z, 1.7, 1.75, False)
    for s in (-1, 1):
        pillar(m, c + s * 1.1, mid - 1.22, z, 2.15, 0.25, BLUE)
        pillar(m, c + s * 1.74, mid - 1.22, z, 2.15, 0.25, BLUE)
    top = bands(m, c, mid, z + 2.15, 3.75, 2.3, [
        (0.15, 0.08, CREAM), (0.25, 0.26, MINT), (0.16, 0.36, BLUE)])
    kudus(m, c, mid - 1.54, top - 0.12, 3.8, 4)
    m.box(c, mid, top, 3.25, 1.8, 0.65, WINE, top=False, bottom=False)
    if m.detail:
        for u in (-1.45, -0.55, 0.55, 1.45):
            pillar(m, c + u, mid - 0.95, top, 0.65, 0.14, BLUE)
    top = bands(m, c, mid, top + 0.65, 3.25, 1.8, [(0.14, 0.18, CREAM)])
    sala(m, c, mid, top, 3.0, 1.55, 0.68, PINK, 5, True)
    horseshoe(m, c, mid - 0.86, top + 0.05, 0.42, BLUE, CREAM)


def vimana(m, x, y, z, w, h, round_top=True):
    """A stepped shrine tower. h runs to the base of its finial."""
    step = (h * 0.62) / 2
    for i in range(2):
        k = w * (1 - 0.22 * i)
        m.box(x, y, z, k, k, step * 0.68, (WALL, ROSE)[i], top=False, bottom=False)
        if m.detail:
            for a, b in ((0, -1), (1, 0), (0, 1), (-1, 0)):
                q = k / 2 + 0.02
                m.box(x + a * q, y + b * q, z, 0.06 if a else k * 0.32, 0.06 if b else k * 0.32,
                      step * 0.55, NICHE, bottom=False)
            for a in (-1, 1):
                for b in (-1, 1):
                    m.box(x + a * k * 0.47, y + b * k * 0.47, z, 0.16, 0.16, step * 0.68, CREAM,
                          top=False, bottom=False)
        z += step * 0.68
        m.box(x, y, z, k + 0.3, k + 0.3, step * 0.32, (PINK, MINT)[i])
        z += step * 0.32
    if round_top:
        r = w * 0.36
        m.column(x, y, z, r * 0.86, h * 0.1, WINE, 8, cap=False)
        m.dome(x, y, z + h * 0.1, r, h * 0.28, BLUE, 12 if m.detail else 6, 5 if m.detail else 2)
        finial(m, x, y, z + h * 0.37, 0.8)
    else:
        sala(m, x, y, z, w * 0.8, w * 0.6, h * 0.36, BLUE, 3)


def plinth(m, x, y, w, d):
    """The striped base mouldings around the shrine walls."""
    bands(m, x, y, 0, w, d, [(0.35, 0.2, DEEP), (0.22, 0.1, "7088a8"), (0.2, 0.17, "68a98d"), (0.16, 0.08, ROSE)])


def parapet(m, x, y, z, w, d):
    m.box(x, y + d / 2 - 0.1, z, w, 0.22, 0.4, PINK)
    for s in (-1, 1):
        m.box(x + s * (w / 2 - 0.1), y, z, 0.22, d - 0.4, 0.4, PINK)


def shrine_bays(m, x, y, d, side, n):
    """Pilasters and empty wall recesses along the side courts."""
    if not m.detail:
        return
    for i in range(n + 1):
        v = y + (i / n - 0.5) * d
        m.box(x + side * 0.06, v, 0.93, 0.16, 0.24, 3.0, "8097b4", top=False, bottom=False)
        m.box(x + side * 0.1, v, 3.72, 0.26, 0.42, 0.22, "d8c59c")
    for i in range(n):
        v = y + ((i + 0.5) / n - 0.5) * d
        m.box(x + side * 0.03, v, 1.35, 0.1, d / n * 0.5, 1.75, "4a6a94")
        m.box(x + side * 0.08, v, 3.1, 0.2, d / n * 0.6, 0.16, PINK)
    m.box(x + side * 0.1, y, 4.0, 0.24, d + 0.3, 0.16, ROSE)


def petals(m, x, y, z, w, n, h=0.24):
    """A row of plain lotus-leaf blocks on a frieze."""
    if m.detail:
        for i in range(n):
            m.box(x + (i + 0.5 - n / 2) * w / n, y, z, w / n * 0.62, 0.08, h,
                  "dfe3da" if i % 2 else PINK, bottom=False)


def halls(m):
    # Prayer hall behind the main gopuram, open at the sides under its beam.
    l, r, a, b = -9.9, 0.6, -6, 3.4
    x = (l + r) / 2
    for side in (l + 0.2, r - 0.2):
        for i in range(4):
            m.box(side, a + 0.4 + i * 2.85, 0, 0.42, 0.42, 4.3, "72ad95", top=False, bottom=False)
        m.box(side, (a + b) / 2, 4.3, 0.5, b - a, 0.85, WALL)
        if m.detail:
            m.box(side, (a + b) / 2, 4.46, 0.6, b - a, 0.12, CREAM)
            m.box(side, (a + b) / 2, 4.92, 0.6, b - a, 0.12, ROSE)
    m.box(l + 0.08, (a + b) / 2, 0, 0.12, b - a, 4.3, "bfa98c", top=False, bottom=False)
    n = 14 if m.detail else 7
    half = (r - l) / 2 - 0.1
    vault = [(x - half * cos(pi * i / n), 5.15 + 2.15 * sin(pi * i / n)) for i in range(n + 1)]
    for (x1, z1), (x2, z2) in zip(vault, vault[1:]):
        m.quad((x1, a, z1), (x2, a, z2), (x2, b, z2), (x1, b, z1), VAULT)
        m.quad((x1, b, z1 - 0.1), (x2, b, z2 - 0.1), (x2, a, z2 - 0.1), (x1, a, z1 - 0.1), "8f6a63")
    for y in (a, b):
        for (x1, z1), (x2, z2) in zip(vault, vault[1:]):
            m.beam((x1, y, z1), (x2, y, z2), 0.09, STEEL, 4 if m.detail else 3)
    if m.detail:
        for i in range(1, 6):
            y = a + i * (b - a) / 6
            m.rail([(u, y, v + 0.02) for u, v in vault], 0.035, "c7cdca", 3)
    # Sanctum block and its row of three vimanas. A walkway runs down its west side.
    sx, sw = -4.45, 9.0
    m.box(sx, 7.1, 0, sw, 7.0, 4.35, WALL, top=ROOF, bottom=False)
    plinth(m, sx, 7.1, sw, 7.0)
    m.box(x, 3.62, 4.35, 9.9, 0.3, 0.6, ROSE)
    parapet(m, sx, 7.1, 4.35, sw, 7.0)
    shrine_bays(m, sx - sw / 2, 7.1, 6.6, -1, 5)
    shrine_bays(m, sx + sw / 2, 7.1, 6.6, 1, 5)
    vimana(m, sx, 7.4, 4.35, 3.1, 3.7)
    vimana(m, sx - 3.0, 7.2, 4.35, 2.1, 2.35)
    vimana(m, sx + 3.0, 7.2, 4.35, 2.1, 2.35, False)
    # Second hall and shrine, behind the smaller gopuram.
    m.box(7.7, -1.2, 0, 6.3, 10, 4.1, SLATE, top=ROOF, bottom=False)
    m.box(7.7, 7.2, 0, 6.3, 6.8, 4.1, WALL, top=ROOF, bottom=False)
    plinth(m, 7.7, 7.2, 6.3, 6.8)
    for u in (4.65, 10.75):
        m.box(u, 2.2, 4.1, 0.22, 16.8, 0.38, PINK)
    m.box(7.7, 10.5, 4.1, 6.3, 0.22, 0.38, PINK)
    shrine_bays(m, 4.55, 7.2, 6.4, -1, 4)
    vimana(m, 7.7, 6.9, 4.1, 2.7, 3.0)
    # Two small cooling units on the flat roof.
    for y in (-1.2, 0.6):
        m.box(9.6, y, 4.1, 0.9, 0.9, 0.8, "c9ccc8", bottom=False)
        if m.detail:
            m.column(9.6, y, 4.9, 0.32, 0.05, "555d61", 10)


def courtyard(m):
    # Low link with a segmental arch, recessed between the gopurams.
    n = 8 if m.detail else 3
    l, r, y = 1.0, 4.4, -7.8
    pts = [(l + (r - l) * i / n, 3.2 + 0.75 * sin(pi * i / n)) for i in range(n + 1)]
    for (x1, z1), (x2, z2) in zip(pts, pts[1:]):
        m.quad((x1, y, z1), (x2, y, z2), (x2, y, 4.55), (x1, y, 4.55), PINK)
        m.quad((x2, y + 0.3, z2), (x1, y + 0.3, z1), (x1, y + 0.3, 4.55), (x2, y + 0.3, 4.55), PINK)
        m.quad((x1, y, z1), (x1, y + 0.3, z1), (x2, y + 0.3, z2), (x2, y, z2), CREAM)
    m.box(2.7, y + 0.15, 4.55, 3.4, 0.5, 0.18, CREAM)
    gable = [(1.25, 4.73), (4.15, 4.73), (4.15, 5.5), (2.7, 6.2), (1.25, 5.5)]
    for s, dy in ((1, -0.0), (-1, 0.3)):
        ring = [(u, y + dy, v) for u, v in gable][::s]
        for i in range(1, 4):
            m.tri(ring[0], ring[i], ring[i + 1], PINK)
    for (x1, z1), (x2, z2) in zip(gable[1:], gable[2:] + gable[:1]):
        m.quad((x1, y, z1), (x1, y + 0.3, z1), (x2, y + 0.3, z2), (x2, y, z2), CREAM)
    # Glazed steel canopy over the side court.
    for x in (1.0, 2.6):
        a, b = x, x + 1.6
        za, zb = (4.9, 5.5) if x == 1.0 else (5.5, 4.9)
        m.quad((a, -7.2, za), (b, -7.2, zb), (b, 10.6, zb), (a, 10.6, za), clear_glass("8fc6b0"))
    k = 7 if m.detail else 3
    for i in range(k):
        q = -7.1 + i * 17.6 / (k - 1)
        m.beam((1.0, q, 4.88), (2.6, q, 5.48), 0.06, STEEL, 4 if m.detail else 3)
        m.beam((2.6, q, 5.48), (4.2, q, 4.88), 0.06, STEEL, 4 if m.detail else 3)
        if m.detail:
            m.box(4.2, q, 0, 0.12, 0.12, 4.88, STEEL, top=False, bottom=False)
    m.box(2.6, 1.7, 5.46, 0.12, 17.8, 0.12, STEEL)


def forecourt(m):
    m.box(0, 0, 0.0, 23.6, 24.0, 0.06, pavers("8b8883"), bottom=False)
    # Low boundary wall with two open gateways.
    for a, b in ((0.4, 6.0), (9.4, 11.4)):
        m.box((a + b) / 2, -11.7, 0.06, b - a, 0.3, 1.75, "cbb795", bottom=False)
        for x in (a, b):
            m.box(x, -11.7, 0.06, 0.55, 0.42, 1.95, "dbc79f", bottom=False)
    m.box(-11.2, -11.7, 0.06, 0.55, 0.42, 1.95, "dbc79f", bottom=False)
    if m.detail:
        for x, y in ((-10.9, -10.8), (0.35, -10.8), (6.0, -10.8), (9.4, -10.8)):
            for i in range(6):
                m.box(x, y - 0.6 + i * 0.24, 0.12, 0.05, 0.05, 1.6, "26282a", bottom=False)
            for z in (0.2, 1.6):
                m.box(x, y, z, 0.05, 1.5, 0.06, "26282a")
    # Floodlight masts at the road edge of the forecourt.
    for x in (-10.4, 0.0, 6.7, 11.3):
        m.column(x, -11.2, 0.06, 0.075, 5.0, "d5d6d1", 6 if m.detail else 3)
        m.box(x, -11.2, 5.0, 0.6, 0.24, 0.32, "26282b")
    m.light(-5, -9.5, 3.9, 5, "ffc98d")
    m.light(7.7, -8.9, 3.5, 4, "ffc98d")
    m.light(2.7, -3, 4.2, 4, "ffd3a0")


def build(m):
    forecourt(m)
    halls(m)
    courtyard(m)
    main_gopuram(m)
    small_gopuram(m)
