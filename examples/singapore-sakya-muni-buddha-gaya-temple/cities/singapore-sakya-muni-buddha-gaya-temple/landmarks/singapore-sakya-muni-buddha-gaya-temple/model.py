"""Sakya Muni Buddha Gaya Temple, 366 Race Course Road, Singapore.

The origin is the middle of the domed hall. The street is on the negative Y
side. The hall plan is a machine-inferred footprint. The gabled front hall,
the rear annex and all heights are estimates by eye. Figures, reliefs, animal
statues and lettering are left out.
"""
from math import cos, sin, tau

from art import brass, clay, glass, metal, warm

HX, HY = 6.55, 6.85               # half plan of the domed hall
FX, FRONT = 5.5, -16.4            # front hall half width and street wall
AX, BACK = 5.5, 12.2              # rear annex
EAVE, RIDGE = 7.5, 11.7
DECK = 10.9                       # flat roof around the dome
DOME = 15.0

PLACE = dict(
    name="Sakya Muni Buddha Gaya Temple",
    at=[103.85695556, 1.31470600],
    angle=226.66,
    group="attraction",
    view=[0, -4, 9.5, 20.35, 60, 101],
    detail=60,
    replace=[[[-FX, FRONT], [FX, FRONT], [FX, -HY], [HX, -HY], [HX, HY], [AX, HY],
              [AX, BACK], [-AX, BACK], [-AX, HY], [-HX, HY], [-HX, -HY], [-FX, -HY]]],
    lot=dict(ground=[[-6.7, -18.4], [6.9, -18.4], [6.9, -7.9], [7.6, -7.9], [7.6, 13.2],
                     [-7.6, 13.2], [-7.6, -7.9], [-6.7, -7.9]], surface="plaza"),
)

WALL = "f3ead0"
FACADE = "f8f0da"
SHADE = "ddd2b4"
PLINTH = "b9b09b"
GOLD = "e9bd45"
GILT = brass("f0c65a")
CREST = "dfb14a"
TILE = clay("4f9d8a")
RED = "a53d38"
MAROON = "8d3a41"
TEAL = "4fa58f"
AWNING = "2f7a62"
APRICOT = "eda273"
RAIL = metal("d8d4c8")
DARK = glass("59635f")
LAMP = warm("8b9088")
DOORWAY = warm("4b3328")


def block_window(m, w, s, z, width, h, lit=False):
    """A clerestory opening filled with glass blocks."""
    w.panel(s, z, width, h, LAMP if lit else DARK, .04)
    if m.detail:
        for i in range(1, 6):
            w.panel(s - width / 2 + width * i / 6, z, .035, h, "8d958d", .055)
        for i in range(1, 4):
            w.panel(s, z + h * i / 4 - .017, width, .035, "8d958d", .06)


def awning(m, w, s, z, width, out=1.35):
    a, b = s - width / 2, s + width / 2
    m.quad(w.pt(a, z, out), w.pt(b, z, out), w.pt(b, z + .75, .03), w.pt(a, z + .75, .03), AWNING)
    m.quad(w.pt(b, z, out), w.pt(a, z, out), w.pt(a, z + .75, .02), w.pt(b, z + .75, .02), "23604d")


def canopy(m, w, s, width, z, rise, out):
    """One of three hipped hoods over the street doors."""
    a, b, k = s - width / 2, s + width / 2, .6
    low = [w.pt(a, z, 0), w.pt(a, z, out), w.pt(b, z, out), w.pt(b, z, 0)]
    top = [w.pt(a + k, z + rise, 0), w.pt(a + k, z + rise, out * .35),
           w.pt(b - k, z + rise, out * .35), w.pt(b - k, z + rise, 0)]
    for i in range(3):
        m.quad(low[i], low[i + 1], top[i + 1], top[i], GOLD)
    m.quad(*top, GOLD)
    w.box(s, z - .22, width, out, .22, GOLD, out=out / 2)
    # A plain leaf fringe follows the edge of the hood.
    if m.detail:
        n = round(width / .3)
        for i in range(n):
            u, v = a + width * i / n, a + width * (i + 1) / n
            m.tri(w.pt(u, z, out + .03), w.pt(v, z, out + .03), w.pt((u + v) / 2, z + .34, out + .03), TEAL)
    else:
        w.panel(s, z, width, .17, TEAL, out + .03)


def front_hall(m):
    y0, y1 = FRONT, -HY
    w = m.wall((-FX, y0), (FX, y0))
    m.quad((-FX, y0, 0), (FX, y0, 0), (FX, y0, EAVE), (-FX, y0, EAVE), FACADE)
    for x, a, b in ((FX, y0, y1), (-FX, y1, y0)):
        m.quad((x, a, 0), (x, b, 0), (x, b, EAVE), (x, a, EAVE), WALL)
    slope = (RIDGE - EAVE) / FX
    m.tri((-FX, y0, EAVE), (FX, y0, EAVE), (0, y0, RIDGE), FACADE)
    end = -HY + .35
    m.tri((FX, end, EAVE), (-FX, end, EAVE), (0, end, RIDGE), WALL)
    m.box(0, y0 - .04, 0, 2 * FX + .1, .12, .3, PLINTH)

    # Three doors, the hoods above and a row of glass block windows.
    for s, width, h in ((2.0, 1.6, 3.0), (5.5, 2.0, 2.9), (9.0, 1.6, 3.0)):
        w.panel(s, .12, width + .34, h + .16, RED, .04)
        w.panel(s, .12, width, h, DOORWAY, .07)
        if m.detail:
            for e in (-1, 1):
                w.box(s + e * (width / 2 - .22), .12, .44, .1, 2.3, RED, out=.12)
            w.panel(s, 2.45, width, .1, RED, .09)
            w.box(s, 0, width + .7, .6, .12, PLINTH, out=.3)
    w.box(5.5, 2.98, 2.3, .16, .68, RED, out=.14)          # blank sign panel
    for s, width, z, rise, out in ((2.0, 3.6, 3.7, .85, 1.15), (9.0, 3.6, 3.7, .85, 1.15), (5.5, 3.5, 3.72, 1.25, 1.5)):
        canopy(m, w, s, width, z, rise, out)
    if m.detail:
        for s in (.45, 3.65, 7.35, 10.55):
            m.beam(w.pt(s, 2.75, .05), w.pt(s, 3.5, .8), .09, WALL, 4)
        for s in (.0, 3.75, 7.25, 11.0):
            w.box(s, 7.12, .26, .55, .22, WALL, out=.25)
    for i, s in enumerate((2.05, 5.5, 8.95)):
        block_window(m, w, s, 5.95, 2.5, 1.12, lit=i != 0)
    for side in (-1, 1):
        v = m.wall((side * FX, y0 if side > 0 else y1), (side * FX, y1 if side > 0 else y0))
        for i, u in enumerate((2.6, 6.9)):
            block_window(m, v, u if side > 0 else v.length - u, 5.95, 2.5, 1.12, lit=(i + (side > 0)) % 2 == 0)
        for u in (.2, 4.75) if m.detail else ():
            v.box(u if side > 0 else v.length - u, 0, .36, .2, EAVE - .1, WALL, out=.06)
    v = m.wall((FX, y0), (FX, y1))
    v.panel(2.7, .1, 1.7, 2.5, RED, .04)
    v.panel(2.7, .1, 1.35, 2.35, DOORWAY, .07)
    awning(m, v, 2.75, 3.25, 4.6)

    # Tiled roof with red tile borders and a deep gold frame at the street.
    over, lip = .55, .6
    x, z = FX + over, EAVE - over * slope
    f = y0 - lip
    for side in (-1, 1):
        def at(t, y, up=0.):
            """t runs from the ridge to the eave."""
            return (side * x * t, y, RIDGE + (z - RIDGE) * t + .12 + up)

        def sheet(t0, t1, a, b, tint, up=0., under=False):
            p = [at(t0, a, up), at(t1, a, up), at(t1, b, up), at(t0, b, up)]
            m.quad(*(p if (side > 0) != under else p[::-1]), tint)
        sheet(0, 1, f, end, TILE)
        sheet(0, 1, f, y0 + .02, GOLD, -.3, True)
        sheet(.9, 1, y0 + .02, end, SHADE, -.2, True)
        sheet(.93, 1.0, f, end, RED, .03)
        sheet(0, .05, f, end, RED, .035)
        sheet(.05, .93, f, f + .5, RED, .03)
        # Verge board on the street gable and the gutter board at the side.
        p = [at(0, f, .06), at(1, f, .06), at(1, f, -.42), at(0, f, -.52)]
        m.quad(*(p[::-1] if side > 0 else p), GOLD)
        m.box(side * x, (f + end) / 2, z - .16, .14, end - f, .28, TEAL)
        if m.detail:
            for i in range(1, 16):
                b = f + .5 + (end - f - .5) * i / 16
                m.beam(at(.05, b), at(.93, b), .035, clay("3f8876"), 3)
        n = 13 if m.detail else 7
        for i in range(n):
            t = (i + .8) / (n + .35)
            px, _, pz = at(t, f)
            # Pointed gilded crest tiles, broad side to the street.
            r, h = (.21, .62) if m.detail else (.27, .55)
            ring = [(px - r, f + .12), (px, f + .02), (px + r, f + .12), (px, f + .22)]
            mid = [(px + (a - px) * 1.15, b) for a, b in ring]
            m.sides(ring, pz - .1, mid, pz + h * .45, CREST)
            m.sides(mid, pz + h * .45, [(px, f + .12)] * 4, pz + h, CREST)
        ex, _, ez = at(1, f)
        finial(m, ex, f + .15, ez - .1, .95)
    finial(m, 0, f + .15, RIDGE + .05, 1.35)
    m.box(0, f + .3, EAVE - .22, 2 * FX + .9, .5, .26, GOLD)
    m.box(0, y0 - .3, EAVE - .02, 2 * FX, .55, .12, GOLD)
    g = m.wall((-FX, y0), (FX, y0))
    if m.detail:
        n = 26
        for i in range(n):
            u, v = .7 + 9.6 * i / n, .7 + 9.6 * (i + 1) / n
            m.tri(g.pt(u, EAVE + .1, .06), g.pt(v, EAVE + .1, .06), g.pt((u + v) / 2, EAVE + .5, .06), TEAL)
    else:
        g.panel(5.5, EAVE + .1, 9.4, .2, TEAL, .06)


def finial(m, x, y, z, h):
    n = 6 if m.detail else 4
    m.lathe(x, y, [(.17, z), (.13, z + h * .3), (.24, z + h * .55), (.12, z + h * .78), (0, z + h)], CREST, n)


def domed_hall(m):
    ring = [(-HX, -HY), (HX, -HY), (HX, HY), (-HX, HY)]
    m.prism(ring, 0, DECK - .4, WALL, cap=False)
    m.box(0, 0, DECK - .4, 2 * HX + 1.1, 2 * HY + 1.1, .4, MAROON, top="b9836d")
    for side in (-1, 1):
        w = m.wall((side * HX, -side * HY), (side * HX, side * HY))
        for i in range(3):
            block_window(m, w, w.length * (i + .5) / 3, 9.0, 2.7, 1.05, lit=(i + side) % 3 == 0)
        for i in range(4):
            w.box(.2 + (w.length - .4) * i / 3, 0, .4, .3, DECK - .4, WALL, out=.06)
        if m.detail:
            w.panel(w.length * .5, 2.2, 2.4, 1.0, DARK, .04)
    # The low railing at the edge of the roof terrace.
    x, y = HX + .3, HY + .3
    pts = [(-x, -y), (x, -y), (x, y), (-x, y)]
    # It stops on each side of the tiled ridge that meets the terrace.
    run = [(-1.5, -y), (-x, -y), (-x, y), (x, y), (x, -y), (1.5, -y)]
    m.rail([(*p, DECK + .95) for p in run], .035, RAIL, 4 if m.detail else 3)
    if m.detail:
        m.rail([(*p, DECK + .5) for p in run], .022, RAIL, 3)
        for w in m.walls(pts):
            n = 10
            for i in range(n):
                px, py = w.xy(w.length * i / n)
                if py < -HY and abs(px) < 1.5:
                    continue
                m.beam(w.pt(w.length * i / n, DECK), w.pt(w.length * i / n, DECK + .95), .025, RAIL, 3)


def stupa(m):
    n = 48 if m.detail else 20
    m.column(0, 0, DECK, 4.7, .18, WALL, n)
    m.dome(0, 0, DECK + .18, 4.5, DOME - DECK - .18, APRICOT, n, 12 if m.detail else 6)
    k = 18 if m.detail else 9
    # Ringed base, vase, lotus, bell and the long ribbed needle.
    z = DOME - .22
    for r, h, tint in ((1.28, .36, GILT), (1.16, .22, "f1e4d2"), (1.04, .22, "b9695f"),
                       (.92, .22, "e8edf0"), (.78, .2, "7fa9bd"), (.62, .18, "f1e4d2")):
        m.column(0, 0, z, r, h, tint, k, upper=r * .93)
        z += h
    m.lathe(0, 0, [(.4, z), (.42, z + .3), (.62, z + 1.25), (.64, z + 1.4)], CREST, k)
    m.lathe(0, 0, [(.64, z + 1.4), (.72, z + 1.55), (.5, z + 1.95), (.34, z + 2.3)], "c98b6c", k)
    z += 2.3
    if m.detail:
        for i in range(8):
            a = tau * i / 8
            u, v = cos(a), sin(a)
            p, q = (-v * .27, u * .27), (0, 0)
            base, tip = (.3 * u, .3 * v, z - .05), (.86 * u, .86 * v, z + .85)
            left = (.62 * u + p[0], .62 * v + p[1], z + .38)
            right = (.62 * u - p[0], .62 * v - p[1], z + .38)
            for tri in ((base, right, left), (left, right, tip)):
                m.tri(*tri, "dfa3ad")
                m.tri(*tri[::-1], "e9bcc2")
    m.lathe(0, 0, [(.3, z - .05), (.6, z + .4), (.44, z + .72), (.16, z + .95)], "d995a2", 10 if m.detail else 7)
    z += .95
    m.lathe(0, 0, [(.16, z), (.44, z + .12), (.42, z + .38), (.3, z + .72), (.13, z + .98)], GILT, 10 if m.detail else 7)
    z += .98
    m.column(0, 0, z, .11, 23.6 - z, GILT, 8 if m.detail else 5, upper=.055)
    if m.detail:
        for i in range(9):
            m.column(0, 0, z + .3 + i * .32, .15 - i * .008, .07, "b98a35", 6)


def annex(m):
    top, y = 8.6, (HY + BACK) / 2
    d = BACK - HY
    m.box(0, y, 0, 2 * AX, d, top, WALL, top="b7ab95", bottom=False)
    m.box(0, y + .1, top - .1, 2 * AX + .4, d + .2, .2, WALL, top="b7ab95")
    for x, yy, a, b in ((0, BACK - .1, 2 * AX, .18), (AX - .1, y, .18, d), (-AX + .1, y, .18, d)):
        m.box(x, yy, top + .1, a, b, .85, SHADE)
    back = m.wall((AX, BACK), (-AX, BACK))
    for f, z in enumerate((1.2, 3.8, 6.4)):
        for i in range(4):
            back.panel(1.6 + 2.6 * i, z, 1.15, 1.3, LAMP if (i * 2 + f) % 5 == 1 else DARK, .04)
    for side in (-1, 1):
        w = m.wall((side * AX, HY if side > 0 else BACK), (side * AX, BACK if side > 0 else HY))
        for f, z in enumerate((3.8, 6.4)):
            w.panel(w.length / 2, z, 1.1, 1.4, LAMP if (f == 0) == (side > 0) else DARK, .04)
        if side > 0:
            awning(m, w, w.length / 2, 2.8, 4.4)


def build(m):
    front_hall(m)
    domed_hall(m)
    stupa(m)
    annex(m)
    # Two plain pedestals flank the entrance. Their animal statues are omitted.
    for x in (-5.05, 5.75):
        m.box(x, FRONT - .95, 0, .95, 1.6, 1.0, "f0e3bd")
    if m.detail:
        for x in (-3.5, 0, 3.5):
            m.light(x, FRONT - .8, 3.2, 3.6, "ffc987")
