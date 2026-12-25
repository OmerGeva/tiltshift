"""The Freedom Tower, 600 Biscayne Boulevard, Miami. Schultze and Weaver, 1925.

The origin is the centre of the shaft. The entrance front, on Biscayne
Boulevard, faces -Y, so +X runs north and +Y runs back towards the west.
Heights are above the pavement at the entrance. Large forms follow the 2019
and 2024 federal lidar. Openings and ornament are original approximations.
"""
from math import cos, pi, sin, sqrt, tau

from art import (ashlar, brass, circle, glass, metal, pavers, rectangle,
                 standing_seam, warm)

# Outline of the building at street level: front block, then three rear bays.
PLAN = [(-18.3, -6.5), (18.1, -6.5), (18.1, 6.8), (17.35, 6.8), (17.35, 23.6), (18.05, 23.6),
        (18.05, 38.2), (17.35, 38.2), (17.35, 47.7), (-17.6, 47.7), (-17.6, 38.2), (-18.35, 38.2),
        (-18.35, 23.6), (-17.55, 23.6), (-17.55, 6.8), (-18.3, 6.8)]
# Raised terrace in the angle between the front and the boulevard.
TERRACE = [(-18.9, -17.3), (-15.5, -16.9), (-2.0, -12.0), (17.2, -6.9), (17.2, -6.5), (-18.9, -6.5)]

PLACE = dict(
    name="Freedom Tower", at=[-80.18950395, 25.7802952], angle=91.9, group="attraction",
    view=[0, 7, 36, 18.45, 60, -52], detail=96, replace=[PLAN])

YELLOW = "f3cf8a"
STRIP = "e9c27c"
CREAM = "ecd9c4"
SHADE = "cfb8a0"
HOLLOW = "9a8674"
STONE = ashlar("dcbda0")
STONE_EDGE = "e3c9b0"
PEACH = "dcb08a"
PEACH_EDGE = "e6c3a3"
DECK = "b9b8b2"
CLAY = standing_seam("80503f")
COPPER = standing_seam("6da08f")
BRONZE = metal("3f4a47")
TILE = "5b4a42"
PANE = glass("39505a")
LAMP = warm("5a625c")
SASH = "2f4644"
DOOR = "6b3a28"
STEEL = metal("b9bfc1")
CLOTH = "f1efe9"

TIP = 82.6


def night(*key):
    """A stable choice of the few rooms in use after dark."""
    a, b, c = (list(key) + [0, 0])[:3]
    return (a * 37 + b * 101 + c * 59 + a * b * 13 + b * c * 7) % 19 < 3


def opening(m, w, s, z, width, h, lamp=False, frame=None, out=.05, bars=2):
    if frame and m.detail:
        w.panel(s, z - .18, width + .5, h + .42, frame, out)
    w.panel(s, z, width, h, LAMP if lamp else PANE, out + .05)
    if m.detail:
        w.panel(s, z + h * .5 - .04, width, .08, SASH, out + .08)
        for i in range(1, bars):
            w.panel(s - width / 2 + width * i / bars, z, .06, h, SASH, out + .08)
        w.box(s, z - .2, width + .34, .26, .17, CREAM, out)


def balusters(m, w, a, b, z, h, tint, out=0, pitch=.42):
    """Rail, plinth and a dark gap crossed by pale uprights."""
    s, width = (a + b) / 2, b - a
    if not m.detail:
        w.box(s, z, width, .3, h * .8, SHADE, out, top=False)
        w.box(s, z + h * .8, width, .36, h * .2, tint, out)
        return
    w.box(s, z, width, .3, h * .22, tint, out)
    w.box(s, z + h * .8, width, .36, h * .2, tint, out)
    w.box(s, z + h * .22, width, .1, h * .58, HOLLOW, out, top=False)
    n = max(2, round(width / pitch))
    for i in range(n):
        w.panel(a + width * (i + .5) / n, z + h * .22, pitch * .5, h * .58, tint, out + .1)


def obelisk(m, x, y, z, h, r, tint=CREAM):
    if not m.detail:
        m.column(x, y, z, r * 1.5, h, tint, 4, r * .3, cap=False, phase=pi / 4)
        return
    base = h * .3
    m.box(x, y, z, 2.3 * r, 2.3 * r, base, tint, bottom=False)
    m.column(x, y, z + base, r * 1.2, h - base, tint, 4, r * .3, phase=pi / 4)
    if h > 2:
        m.dome(x, y, z + h - .06, r * .42, r * .5, tint, 5, 2)


def parapet(m, a, b, z, top, tint, thick=.34):
    """A wall standing on the edge from a to b, with its outer face on that line."""
    w = m.wall(a, b)
    w.box(w.length / 2, z, w.length, thick, top - z, tint, -thick / 2)


# ---------------------------------------------------------------- base

def body(m):
    ring = [(-18.3, -6.5), (18.1, -6.5), (18.1, 6.8), (-18.3, 6.8)]
    m.sides(ring, 0, ring, 4.0, STONE)
    m.sides(ring, 4.0, ring, 14.55, YELLOW)
    m.cap(ring, 14.55, DECK)
    back = PLAN[3:15]
    for a, b in zip(back, back[1:]):
        w = m.wall(a, b)
        m.quad((*a, 0), (*b, 0), (*b, 15.5), (*a, 15.5), PEACH)
        if w.length > 1:
            parapet(m, a, b, 14.5, 15.56, PEACH_EDGE)
    m.cap(back, 14.55, DECK)


def ornate_face(m, a, b, centres, piers, gaps=(), seed=0):
    """Pilasters, two window storeys, balcony and cornice of the front block."""
    w = m.wall(a, b)
    L = w.length
    for s in piers:
        w.box(s, 0, 1.75, .42, 4.0, STONE)
        w.box(s, 4.0, 1.6, .34, 9.6, STONE_EDGE)
        if m.detail:
            w.box(s, 13.0, 1.8, .5, .3, CREAM)
            w.box(s, 4.0, 1.8, .5, .35, CREAM)
    for i, s in enumerate(centres):
        opening(m, w, s, 1.75, .95, 1.15, night(seed, i, 1), STONE_EDGE)
        opening(m, w, s, 4.1, 1.5, 3.5, night(seed, i, 2), STONE_EDGE, bars=3)
        opening(m, w, s, 11.05, 1.4, 1.75, night(seed, i, 5), STONE_EDGE, bars=3)
        if m.detail:
            w.box(s, 7.95, 2.35, .5, .26, STONE_EDGE)
            w.panel(s, 7.6, 1.9, .35, SHADE, .07)
            w.box(s, 13.05, .75, .24, .32, STONE_EDGE)
            for t in (-.75, .75):
                w.box(s + t, 3.1, .26, .75, .45, SHADE, .2)
    if m.detail:
        for z in (.95, 1.55, 2.2, 2.85, 3.5):
            w.panel(L / 2, z, L, .05, "c4a488", .012)
        w.panel(L / 2, 10.4, L, .2, CREAM, .09)
    for lo, hi in gaps:
        w.box((lo + hi) / 2, 3.55, hi - lo, 1.0, .22, STONE_EDGE, .4)
        balusters(m, w, lo, hi, 3.77, .92, STONE_EDGE, .78)
    return w


def cornice(m, w, a, b, over=0):
    """Architrave, dark modillion course and crown. The ends run past the corners."""
    s, L = (a + b) / 2, b - a
    w.box(s, 13.6, L + .2, .4, .45, STONE_EDGE)
    if m.detail:
        w.box(s, 14.05, L + .7 * over, .9, .42, SHADE, .05)
    w.box(s, 14.47, L + 1.6 * over, 1.75, .5, STONE_EDGE)
    if m.detail:
        n = round(L / .62)
        for i in range(n):
            w.box(a + L * (i + .5) / n, 14.2, .24, .3, .26, STONE_EDGE, .62)


def attic(m, w, a, b):
    if not m.detail:
        w.box((a + b) / 2, 14.97, b - a, .34, 1.68, STONE_EDGE, -.12)
        return
    w.box((a + b) / 2, 14.97, b - a, .34, .35, STONE_EDGE, -.12)
    w.box((a + b) / 2, 15.32, b - a, .26, 1.05, SHADE, -.12, top=False)
    w.box((a + b) / 2, 16.37, b - a, .42, .28, STONE_EDGE, -.12)
    n = round((b - a) / 1.75)
    for i in range(n if m.detail else 0):
        s = a + (b - a) * (i + .5) / n
        w.panel(s, 15.46, 1.25, .76, STONE_EDGE, .03)
        w.panel(s, 15.6, .85, .46, SHADE, .05)
        w.panel(s, 15.7, .45, .26, HOLLOW, .07)


def spikes(m, x, y, across=2, deep=2):
    m.box(x, y, 14.97, 1.75, 1.75, 1.85, STONE_EDGE)
    for i in range(across):
        for j in range(deep):
            obelisk(m, x - .5 + i, y - .5 + j, 16.82, 1.75, .26, STONE_EDGE)


def pavilion(m):
    f = ornate_face(m, (-18.3, -6.5), (18.1, -6.5), [4.1, 6.95, 9.8, 26.6, 29.45, 32.3],
                    [1.0, 12.95, 23.45, 35.4], [(2.3, 11.6), (24.8, 34.1)], 1)
    south = ornate_face(m, (-18.3, 6.8), (-18.3, -6.5), [3.9, 6.65, 9.4], [1.0, 12.3], [(2.3, 11.0)], 2)
    north = ornate_face(m, (18.1, -6.5), (18.1, 6.8), [3.9, 6.65, 9.4], [1.0, 12.3], [(2.3, 11.0)], 3)
    cornice(m, f, 0, 14.3, 1)
    cornice(m, f, 22.1, 36.4, 1)
    attic(m, f, 0, 13.0)
    attic(m, f, 23.4, 36.4)
    for w in (south, north):
        cornice(m, w, 0, 13.3)
        attic(m, w, 0, 13.3)
    for x in (-17.6, 17.4):
        spikes(m, x, -5.85)
        spikes(m, x, 6.0, 1 if not m.detail else 2, 1)
    for x in (-5.35, 5.15):
        spikes(m, x, -6.05)
    # Flagpoles stand behind the outer corners. The flags are left plain.
    for x in (-16.4, 16.6):
        m.beam((x, -5.0, 14.6), (x, -5.0, 23.8), .075, "d9d9d4", 5, .05)
        m.dome(x, -5.0, 23.8, .14, .2, brass("d8b45c"), 6, 2)
        for d in (0, .04):
            p = [(x + .08, -5 + d, 21.7), (x + 1.95, -5 + d, 21.5), (x + 1.95, -5 + d, 22.8), (x + .08, -5 + d, 23.1)]
            m.quad(*(p if not d else p[::-1]), CLOTH)


# Half profile of the baroque gable over the entrance, from pier to apex.
SWOOP = [(4.35, 14.97), (3.4, 15.12), (2.7, 15.55), (2.2, 16.25), (1.85, 16.35), (1.55, 16.95), (.85, 17.15), (0, 17.75)]


def portal(m):
    y = -6.5
    prof = SWOOP
    half = prof if m.detail else [prof[0], prof[2], prof[3], prof[5], prof[-1]]
    line = [(-x, z) for x, z in half] + [(x, z) for x, z in half[-2::-1]]
    f, r = y - .42, y + .1
    for (a, za), (b, zb) in zip(line, line[1:]):
        m.quad((a, f, 14.0), (b, f, 14.0), (b, f, zb), (a, f, za), YELLOW if max(za, zb) < 15.3 else STONE_EDGE)
        m.quad((b, r, 14.0), (a, r, 14.0), (a, r, za), (b, r, zb), STONE_EDGE)
        # Moulded edge following the curve.
        g = f - .42
        m.quad((a, g, za), (b, g, zb), (b, r, zb), (a, r, za), CREAM)
        m.quad((a, g, za - .38), (b, g, zb - .38), (b, g, zb), (a, g, za), CREAM)
        m.quad((b, g, zb - .38), (a, g, za - .38), (a, f, za - .38), (b, f, zb - .38), SHADE)
    for x in (-1.95, 1.95):
        m.box(x, y - .3, 16.2, .75, .75, .55, STONE_EDGE)
        obelisk(m, x, y - .3, 16.75, 1.5, .27, STONE_EDGE)
    w = m.wall((-5.2, y), (5.2, y))
    c = 5.2
    o = .46
    opening(m, w, c, 14.85, 1.0, 1.45, False, STONE_EDGE, o)
    w.box(c, 8.0, 3.3, .3, 3.6, STONE_EDGE)
    w.box(c, 11.6, 2.5, .4, 1.5, STONE_EDGE)
    n = 10 if m.detail else 5
    w.arch(c, 8.05, 1.35, 3.7, LAMP, .24, n)
    # Portal: arched door between columns, under a broken pediment.
    w.box(c, 0, 5.4, 1.0, 6.7, STONE)
    w.box(c, 6.7, 5.9, 1.5, .5, STONE_EDGE)
    w.arch(c, .87, 2.6, 4.95, SHADE, .53, n)
    w.arch(c, .87, 2.2, 4.7, glass("33423f"), .56, n)
    w.panel(c, .87, 2.2, 3.35, DOOR, .59)
    m.light(0, y - 1.6, 4.6, 6.2, "ffc98a")
    for x in (-1.95, 1.95):
        k = 10 if m.detail else 6
        m.box(x, y - .85, .87, 1.1, 1.0, .75, STONE)
        m.column(x, y - .85, 1.62, .4, 4.4, STONE_EDGE, k, .35, cap=False)
        m.box(x, y - .85, 6.02, 1.0, .95, .7, CREAM)
        s = 1 if x > 0 else -1
        m.quad(*[(px, y - .95, pz) for px, pz in ([(s * 2.9, 7.2), (s * .95, 8.35), (s * .95, 7.85), (s * 2.3, 7.2)]
                 if s < 0 else [(s * 2.3, 7.2), (s * .95, 7.85), (s * .95, 8.35), (s * 2.9, 7.2)])][::-1 if s < 0 else 1], CREAM)
        m.beam((s * 2.95, y - .6, 7.3), (s * .95, y - .6, 8.3), .27, CREAM, 6 if m.detail else 4)
        if m.detail:
            m.dome(s * .95, y - .6, 8.15, .36, .42, CREAM, 8, 3)
            # Four-lobed windows, drawn from overlapping discs.
            for d, radius, tint in ((.05, .58, CREAM), (.09, .4, PANE)):
                for du, dv in ((.4, 0), (-.4, 0), (0, .4), (0, -.4)):
                    u, v = c + s * 3.45 + du, 11.4 + dv
                    for i in range(8):
                        a, b = tau * i / 8, tau * (i + 1) / 8
                        m.tri(w.pt(u, v, d), w.pt(u + radius * cos(a), v + radius * sin(a), d),
                              w.pt(u + radius * cos(b), v + radius * sin(b), d), tint)
            for z in (11.9, 12.6):
                m.dome(s * (1.5 - (z - 11.9) * .6), y - .22, z, .34, .5, CREAM, 7, 3)
        else:
            w.panel(c + s * 3.45, 10.75, 1.1, 1.3, PANE, .06)
    # A plain shield where the carved arms are.
    m.ellipsoid(0, y - .75, 7.1, .62, .3, .9, CREAM, 8 if m.detail else 5, 5 if m.detail else 3)
    m.ellipsoid(0, y - .35, 13.1, .55, .25, .7, CREAM, 8 if m.detail else 5, 5 if m.detail else 3)
    if m.detail:
        w.box(c, 7.9, 1.9, .5, .16, BRONZE, .4)
        for i in range(9):
            w.panel(c - .8 + i * .2, 8.06, .04, .9, BRONZE, .62)
        w.panel(c, 8.94, 1.75, .07, BRONZE, .63)
        for i in range(1, 4):
            w.panel(c - 1.1 + i * .55, .87, .06, 3.35, "4e291c", .61)


def flank(m, side):
    """The former press hall. Peach stucco with tall sashes at street level."""
    tall = [(8.2, 2.0), (13.0, 2.0), (17.4, 2.0), (21.7, 2.0), (28.1, 2.9), (33.8, 2.9)]
    for i, (y, width) in enumerate(tall):
        x = (18.05 if side > 0 else -18.35) if y > 23.6 else (17.35 if side > 0 else -17.55)
        w = m.wall((x, y - 3), (x, y + 3)) if side > 0 else m.wall((x, y + 3), (x, y - 3))
        opening(m, w, 3, 3.1, width, 4.6, night(i, 4 + side, 2), None, .01, 4)
        if m.detail:
            w.panel(3, 6.65, width, .16, SASH, .1)
            w.panel(3, .3, width, .75, PANE, .05)
        group = (-1.35, 0, 1.35) if width > 2.5 else (-.62, .62)
        for j, t in enumerate(group):
            opening(m, w, 3 + t, 10.1, .98, 2.15, night(i, j, 7 + side), None, .01)
    for z, h in ((4.2, 1.7), (10.3, 1.9)):
        x = 17.35 if side > 0 else -17.6
        w = m.wall((x, 40), (x, 46)) if side > 0 else m.wall((x, 46), (x, 40))
        for s in (1.6, 4.4):
            opening(m, w, s, z, 1.3, h, night(int(s), int(z), side + 2))


def rear(m):
    w = m.wall((17.35, 47.7), (-17.6, 47.7))
    for i in range(8):
        for z, h in ((3.6, 2.4), (10.2, 2.1)):
            opening(m, w, 2.9 + i * 4.15, z, 1.6, h, night(i, int(z), 4), None, .01, 3)


def gable(m, half, y0, y1, eave, ridge, base, closed=(True, True), over=.3):
    """A pitched metal roof running back from the tower, on stucco walls."""
    for x in (-half, half):
        p = [(x, y0, base), (x, y1, base), (x, y1, eave), (x, y0, eave)]
        m.quad(*(p if x > 0 else p[::-1]), PEACH)
    for y, on in zip((y0, y1), closed):
        if on:
            p = [(-half, y, base), (half, y, base), (half, y, eave), (0, y, ridge), (-half, y, eave)]
            p = p if y == y0 else p[::-1]
            for i in range(1, 4):
                m.tri(p[0], p[i], p[i + 1], PEACH)
    drop = (ridge - eave) / half * over
    h = half + over
    m.quad((0, y0, ridge), (h, y0, eave - drop), (h, y1, eave - drop), (0, y1, ridge), CLAY)
    m.quad((0, y1, ridge), (-h, y1, eave - drop), (-h, y0, eave - drop), (0, y0, ridge), CLAY)
    for x in (-h, h):
        m.box(x, (y0 + y1) / 2, eave - drop - .2, .16, y1 - y0, .22, "6d4336")


def roofs(m):
    gable(m, 6.45, 6.1, 24.3, 21.85, 24.15, 14.55, (False, True))
    gable(m, 6.35, 24.3, 47.35, 17.5, 19.65, 14.55, (False, False))
    # Lean-to roofs over the side aisles, longer on the north.
    for side, y0 in ((-1, 5.4), (1, 1.0)):
        a, b = side * 6.45, side * 10.4
        q = [(a, y0, 19.45), (b, y0, 17.85), (b, 24.0, 17.85), (a, 24.0, 19.45)]
        m.quad(*(q if side > 0 else q[::-1]), CLAY)
        e = side * 10.2
        p = [(e, y0, 14.55), (e, 24.0, 14.55), (e, 24.0, 17.85), (e, y0, 17.85)]
        m.quad(*(p if side > 0 else p[::-1]), PEACH)
        for y in (y0, 24.0):
            p = [(a, y, 14.55), (e, y, 14.55), (e, y, 17.85), (a, y, 19.4)]
            m.quad(*(p if (side > 0) == (y == y0) else p[::-1]), PEACH)
        w = m.wall((a, 6.3), (a, 24.3)) if side > 0 else m.wall((a, 24.3), (a, 6.3))
        for i in range(4):
            opening(m, w, 2.6 + i * 4.2, 20.0, 2.1, 1.05, night(i, side + 3, 9), None, .02, 3)
    # Rear wall, stepped up as a shallow gable behind the roof.
    ring = [(-6.8, 14.55), (6.7, 14.55), (6.7, 18.3), (.6, 20.1), (-.6, 20.1), (-6.8, 18.3)]
    m_face = [(x, 47.7, z) for x, z in ring]
    inner = [(x, 47.3, z) for x, z in ring]
    for i in range(1, 5):
        m.tri(m_face[0], m_face[i + 1], m_face[i], PEACH)
        m.tri(inner[0], inner[i], inner[i + 1], PEACH)
    for i in range(1, 5):
        m.quad(inner[i], m_face[i], m_face[i + 1], inner[i + 1], PEACH_EDGE)
    # Corner penthouses over the stairs.
    for x0, x1, y0, top, lip in ((-17.6, -10.2, 43.2, 17.7, 18.55), (12.4, 17.35, 38.0, 18.55, 18.75)):
        cx, cy, wx, wy = (x0 + x1) / 2, (y0 + 47.7) / 2, x1 - x0, 47.7 - y0
        r = rectangle(cx, cy, wx, wy)
        m.prism(r, 14.5, lip, PEACH, cap=False)
        m.cap(rectangle(cx, cy, wx - .6, wy - .6), top if m.detail else lip, DECK)
        if m.detail:
            i = rectangle(cx, cy, wx - .6, wy - .6)
            m.sides(i[::-1], top, i[::-1], lip, PEACH)
            m.cap(r, lip, PEACH_EDGE, [i])
        else:
            m.cap(r, lip, PEACH_EDGE, [rectangle(cx, cy, wx - .6, wy - .6)])
    # Ranks of louvred air handlers along the north side.
    for y0, y1 in ((25.6, 35.0), (37.0, 46.4)):
        m.box(9.55, (y0 + y1) / 2, 14.55, 2.2, y1 - y0, 4.05, "a59a8d", top="c9c7c0")
        for i in range(8 if m.detail else 0):
            y = y0 + (y1 - y0) * (i + .5) / 8
            m.box(9.55, y, 18.6, 1.9, .5, .16, "77756f", bottom=False)
            for x in (8.42, 10.68):
                m.box(x, y, 15.2, .07, .78, 2.7, "5e5c57", bottom=False)
    n = 10 if m.detail else 6
    for x, y, r, z in ((-11.1, 3.2, .5, 19.3), (-9.6, 41.2, .5, 20.0), (-11.6, 40.4, .42, 18.6),
                       (-10.2, 35.6, .45, 19.8), (14.2, 34.6, .45, 19.9), (12.4, 21.0, .4, 18.9)):
        m.column(x, y, 14.55, r, z - 14.55, STEEL, n)
        if m.detail:
            m.column(x, y, z - .55, r + .1, .16, STEEL, n)
            m.box(x + 1.1, y + .2, 14.55, 1.3, 1.6, 1.2, "a9aba8", bottom=False)


def terrace(m):
    inner = pavers("cdb7a2")
    a, b = TERRACE[2], TERRACE[3]
    dx, dy = b[0] - a[0], b[1] - a[1]
    k = sqrt(dx * dx + dy * dy)
    ux, uy = dx / k, dy / k                     # along the wall, towards the north
    nx, ny = uy, -ux                            # out, towards the boulevard
    at = lambda s, o: (a[0] + ux * s + nx * o, a[1] + uy * s + ny * o)
    lo, hi, depth = .4, 5.2, 1.7
    top = TERRACE[:2] + [at(lo, 0), at(lo, -depth), at(hi, -depth), at(hi, 0)] + TERRACE[3:]
    m.cap(top, .87, inner)
    run = [(-18.9, -6.5), (-18.9, -17.3), (-15.5, -16.9), at(lo, 0)], [at(hi, 0), b, (17.2, -6.7)]
    for path in run:
        for p, q in zip(path, path[1:]):
            w = m.wall(p, q)
            w.box(w.length / 2, 0, w.length, .42, 1.55, STONE, -.21)
            w.box(w.length / 2, 1.55, w.length + .1, .56, .17, STONE_EDGE, -.21)
    n = 5 if m.detail else 2
    for i in range(n):
        d = depth * (n - i) / n
        p = [at(lo, -depth), at(lo, -depth + d), at(hi, -depth + d), at(hi, -depth)]
        m.prism(p, .87 * i / n, .87 * (i + 1) / n, STONE_EDGE)
    for s in (lo, hi):
        p = at(s, -depth / 2)
        m.box(*p, 0, depth + .4, .4, 1.55, STONE, angle=pi / 2 + .26)
    for x, y, h in ((-15.4, -11.2, 7.2), (-11.6, -10.2, 6.4), (-7.0, -10.1, 6.8), (7.4, -8.0, 6.0)):
        m.tree(x, y, .87, h, "royal palm")


# --------------------------------------------------------------- tower

SILLS = [15.4, 18.55, 21.75, 24.95, 28.15, 31.35, 34.55, 37.75, 40.95, 44.1]


def shaft(m):
    m.sides(rectangle(0, 0, 12.3, 12.3), 14.5, rectangle(0, 0, 12.3, 12.3), 46.2, YELLOW)
    for x in (-5.3, 5.3):
        for y in (-5.3, 5.3):
            m.box(x, y, 14.5, 2.0, 2.0, 31.7, CREAM, top=False, bottom=False)
    for k, w in enumerate(m.walls(rectangle(0, 0, 12.3, 12.3))):
        c = w.length / 2
        for f, z in enumerate(SILLS):
            if k == 2 and z < 23:
                continue                          # the hall roof meets the back
            for i, t in enumerate((-2.85, 0, 2.85)):
                opening(m, w, c + t, z, 1.2, 1.75, night(f + 2, i + 3 * k, k + 1), None, .02)
        if m.detail:
            for t in (-4.15, -1.42, 1.42, 4.15):
                w.panel(c + t, 14.6, .34, 29, STRIP, .05)
            w.box(c, 43.65, 8.55, .3, .2, CREAM)
            for i in range(6):                    # brackets stand between the windows
                w.box(c + (i - 2.5) * 1.42, 45.1, .34, .9, .9, CREAM, .25)
            for s in (1.0, w.length - 1.0):
                w.box(s, 45.2, 2.2, .8, .3, CREAM)
        w.box(c, 45.95 if m.detail else 45.6, 12.6, .9, .3 if m.detail else .65, CREAM)


def balcony(m):
    m.box(0, 0, 46.22, 13.85, 13.85, .48, CREAM)
    m.cap(rectangle(0, 0, 13.0, 13.0), 47.15, DECK)
    for w in m.walls(rectangle(0, 0, 13.1, 13.1)):
        balusters(m, w, 0, 13.1, 46.7, 1.42, CREAM, 0, .5)
        for i in range(1, 4 if m.detail else 1):
            w.box(13.1 * i / 4, 46.7, .75, .46, 1.48, CREAM)
    for x in (-5.6, 5.6):
        for y in (-5.6, 5.6):
            turret(m, x, y)


def turret(m, x, y):
    m.box(x, y, 46.7, 2.3, 2.3, 3.85, CREAM, top=False, bottom=False)
    for w in m.walls(rectangle(x, y, 2.3, 2.3)):
        w.arch(1.15, 48.2, .72, 1.75, "473f3a", .03, 6 if m.detail else 3)
        if m.detail:
            for s in (.24, 2.06):
                w.box(s, 48.0, .3, .14, 2.4, CREAM)
    m.box(x, y, 50.5, 2.85, 2.85, .3, CREAM)
    m.prism(rectangle(x, y, 2.75, 2.75), 50.8, 51.55, TILE, cap=False, roof=rectangle(x, y, 1.35, 1.35))
    m.prism(rectangle(x, y, 1.35, 1.35), 51.55, 52.5, TILE, roof=rectangle(x, y, .3, .3))
    m.beam((x, y, 52.4), (x, y, 54.6), .07, BRONZE, 4, .03)
    if m.detail:
        m.dome(x, y, 52.95, .22, .3, BRONZE, 6, 2)
        for z in (53.5, 54.0):
            m.box(x, y, z, .5, .07, .07, BRONZE)
            m.box(x, y, z, .07, .5, .07, BRONZE)


def belfry(m):
    """Square stage with a great blind arch on each side."""
    ring = rectangle(0, 0, 10.1, 10.1)
    m.sides(ring, 47.1, ring, 55.3, CREAM)
    for k, w in enumerate(m.walls(ring)):
        c = 5.05
        n = 12 if m.detail else 6
        w.arch(c, 47.3, 3.7, 7.2, SHADE, .03, n)
        w.arch(c, 51.85, 1.4, 1.95, LAMP if k in (0, 3) else PANE, .08, n // 2)
        for s in (.62, 3.0, 7.1, 9.48):
            w.box(s, 47.15, .62, .3, 7.75, "f1e2d0", .05, top=False)
        for i, t in enumerate((-3.25, 3.25)):
            opening(m, w, c + t, 52.0, 1.05, 1.6, night(k, i, 11), None, .02)
            w.panel(c + t, 47.6, .9, 1.35, PANE, .04)
        w.panel(c, 47.6, 1.0, 1.35, PANE, .06)
        if m.detail:
            w.box(c, 51.45, 3.2, .26, .25, CREAM)
            for t, r in ((-3.25, .52), (0, .62), (3.25, .52)):
                for i in range(12):
                    a, b = tau * i / 12, tau * (i + 1) / 12
                    m.quad(*[w.pt(c + t + q * cos(v), 50.4 + q * sin(v), .1)
                             for q, v in ((r * .66, a), (r, a), (r, b), (r * .66, b))], "f6e9d9")
            for s in (.62, 3.0, 7.1, 9.48):
                w.box(s, 54.25, .86, .5, .65, "f6e9d9", .05)
            for i in range(20):
                w.box(.3 + i * .5, 55.0, .22, .5, .3, CREAM, .3)
        m.ellipsoid(*w.xy(c, .3), 54.72, .62, .3, .78, "f6e9d9", 8 if m.detail else 5, 5 if m.detail else 3, w.angle)
        x, y = w.xy(c, 1.0)
        m.light(x, y, 49.6, 6.5, "ffd29a")
    m.box(0, 0, 55.28, 10.9, 10.9, .37, SHADE)
    m.box(0, 0, 55.65, 12.0, 12.0, .5, CREAM)
    m.cap(rectangle(0, 0, 10.0, 10.0), 56.35, DECK)
    for w in m.walls(rectangle(0, 0, 9.7, 9.7)):
        balusters(m, w, 0, 9.7, 56.15, 1.75, CREAM, 0, .5)
    for i in range(5):
        for j in range(5):
            if {i, j} & {0, 4}:
                obelisk(m, -4.6 + 2.3 * i, -4.6 + 2.3 * j, 56.15, 4.55, .36)


def octagon(apothem):
    return circle(0, 0, apothem / cos(pi / 8), 8, pi / 8)


def lantern(m):
    drum = octagon(3.15)
    m.sides(drum, 56.3, drum, 60.6, CREAM)
    m.prism(octagon(3.55), 60.6, 60.98, CREAM, bottom=True)
    core = octagon(2.6)
    m.sides(core, 60.95, core, 66.3, CREAM)
    n = 10 if m.detail else 4
    for k, w in enumerate(m.walls(core)):
        c = w.length / 2
        w.arch(c, 61.4, 1.3, 4.1, SHADE, .03, n)
        if m.detail:
            w.box(c, 65.6, .36, .3, .5, "f6e9d9")
            w.box(c, 61.0, 1.45, .3, .2, CREAM, .25)
            w.box(c, 61.95, 1.45, .3, .16, CREAM, .25)
            for i in range(4):
                w.panel(c - .5 + i * .33, 61.2, .17, .75, "f1e2d0", .3)
        if k % 2 or m.detail:
            z, r = 64.1, .3
            for i in range(6):
                a, b = tau * i / 6, tau * (i + 1) / 6
                m.tri(w.pt(c, z, .06), w.pt(c + r * cos(a), z + r * sin(a), .06),
                      w.pt(c + r * cos(b), z + r * sin(b), .06), PANE)
    for w in m.walls(drum):
        w.panel(w.length / 2, 58.8, .7, .7, PANE, .03)
    for i, (x, y) in enumerate(circle(0, 0, 3.12, 8, pi / 8)):
        m.column(x, y, 60.98, .32, 5.35, "f1e2d0", 8 if m.detail else 5, .28, cap=False)
        if m.detail:
            m.box(x, y, 60.98, .8, .8, .35, CREAM, pi / 8 + tau * i / 8)
            m.box(x, y, 65.5, .82, .82, .8, "f6e9d9", pi / 8 + tau * i / 8)
    m.prism(octagon(3.2), 66.3, 67.0, CREAM, cap=False, bottom=True)
    m.prism(octagon(3.45), 67.0, 67.2, SHADE, cap=False, bottom=True)
    m.prism(octagon(3.75), 67.2, 67.62, CREAM, bottom=True)
    walk = octagon(3.1)
    for w in m.walls(walk):
        balusters(m, w, .2, w.length - .2, 67.62, 1.72, CREAM, 0, .42)
    for i, (x, y) in enumerate(walk):
        if m.detail:
            m.box(x, y, 67.62, .62, .62, 1.85, CREAM, pi / 8 + tau * i / 8, bottom=False)
            m.lathe(x, y, [(.14, 69.47), (.34, 69.85), (.36, 70.1), (.12, 70.4), (.15, 70.6), (0, 70.95)], CREAM, 7)
        else:
            m.column(x, y, 67.62, .42, 3.33, CREAM, 4, .12, cap=False)
        if i % 2:
            m.light(x * 1.15, y * 1.15, 61.8, 4.6, "ffd29a")
    top = octagon(2.2)
    m.sides(top, 67.6, top, 71.5, CREAM)
    for k, w in enumerate(m.walls(top)):
        w.panel(w.length / 2, 69.75, .62, .95, LAMP if k in (1, 6) else PANE, .03)
    m.prism(octagon(2.48), 71.45, 71.8, CREAM, bottom=True)


def dome(m):
    prof = [(2.1, 71.8), (2.08, 72.4), (1.96, 73.0), (1.7, 73.65), (1.28, 74.25), (.8, 74.7), (.72, 75.2)]
    if not m.detail:
        prof = [prof[0], prof[2], prof[4], prof[6]]
    k = 1 / cos(pi / 8)
    for (r0, z0), (r1, z1) in zip(prof, prof[1:]):
        m.column(0, 0, z0, r0 * k, z1 - z0, COPPER, 8, r1 * k, cap=False, phase=pi / 8)
    m.column(0, 0, 75.18, .9, .26, BRONZE, 8, phase=pi / 8)
    m.column(0, 0, 75.44, .42, 1.5, "28312f", 8 if m.detail else 5, cap=False)
    if m.detail:
        for x, y in circle(0, 0, .62, 8, pi / 8):
            m.column(x, y, 75.44, .11, 1.5, BRONZE, 5, cap=False)
    m.prism(circle(0, 0, 1.04, 8, pi / 8), 76.9, 77.12, BRONZE, bottom=True)
    m.column(0, 0, 77.12, .92, .55, BRONZE, 8, .42, cap=False, phase=pi / 8)
    m.column(0, 0, 77.67, .42, .75, BRONZE, 8, .1, cap=False, phase=pi / 8)
    vane(m)


def vane(m):
    """Compass arms and a small sailing ship, kept to a plain silhouette."""
    m.beam((0, 0, 78.3), (0, 0, TIP), .1, BRONZE, 5, .03)
    m.ellipsoid(0, 0, 78.85, .27, .27, .27, BRONZE, 7 if m.detail else 5, 4 if m.detail else 3)
    m.beam((-.9, 0, 79.5), (.9, 0, 79.5), .055, BRONZE, 4)
    m.beam((0, -.9, 79.5), (0, .9, 79.5), .055, BRONZE, 4)
    if m.detail:
        m.ellipsoid(0, 0, 80.05, .18, .18, .18, BRONZE, 6, 3)
    t = .05
    def sheet(points):
        front = [(u, -t, z) for u, z in points]
        back = [(u, t, z) for u, z in points]
        for i in range(1, len(points) - 1):
            m.tri(front[0], front[i], front[i + 1], BRONZE)
            m.tri(back[0], back[i + 1], back[i], BRONZE)
    sheet([(-.75, 80.42), (.6, 80.42), (1.0, 80.95), (.55, 80.8), (-.55, 80.8), (-1.0, 81.1)])
    sheet([(-.42, 80.95), (.42, 80.95), (.32, 81.5), (-.32, 81.5)])
    sheet([(-.3, 81.58), (.3, 81.58), (.2, 82.0), (-.2, 82.0)])
    sheet([(.55, 80.95), (.98, 81.0), (.6, 81.6)])
    sheet([(-.9, 81.12), (-.52, 80.95), (-.58, 81.65)])


def build(m):
    body(m)
    pavilion(m)
    portal(m)
    flank(m, -1)
    flank(m, 1)
    rear(m)
    roofs(m)
    terrace(m)
    shaft(m)
    balcony(m)
    belfry(m)
    lantern(m)
    dome(m)
