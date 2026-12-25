"""Tanjong Pagar Railway Station, Singapore, 1932.

The origin is on the front wall line of the two office wings, on the axis of
the hall. Keppel Road's forecourt is on the negative Y side (east) and the
platforms run back along positive Y (west). Plan sizes are approximate, from
machine-inferred outlines. The 22 m vault is a published height and the other
heights are estimates.
"""
from math import cos, pi, sin

from art import ashlar, glass, leaf, metal, shingle, standing_seam, warm

PLACE = dict(
    name="Tanjong Pagar Railway Station",
    at=[103.83882769, 1.27298055],
    angle=91.9,
    group="attraction",
    view=[0, 6, 7, 19.3, 60, -122],
    detail=200,
    replace=[[[-32.3, 0], [-20.8, 0], [-20.8, -15.6], [20.8, -15.6], [20.8, 0], [32.3, 0],
              [32.3, 90.9], [16.5, 90.9], [16.5, 330.1], [4.4, 330.1], [4.4, 40.5], [-4.4, 40.5],
              [-4.4, 330.1], [-21.2, 330.1], [-21.2, 118.5], [-32.3, 118.5]]],
    lot=dict(ground=[[-33, -3.6], [-24, -3.6], [-21.8, -1], [-21.8, -16.9], [21.8, -16.9], [21.8, -1],
                     [24, -3.6], [33, -3.6], [33, 91.6], [17.2, 91.6],
                     [17.2, 331], [-22, 331], [-22, 119.2], [-33, 119.2]], surface="plaza"),
)

STONE = ashlar("cfc7b5")
PALE = ashlar("ded7c7")
DARK = ashlar("aaa392")
SOFFIT = "8c8577"
CONCRETE = "b9b09e"
VAULT = standing_seam("9dbaa9")
VERDIGRIS = "86a594"
RED = standing_seam("b2453d")
ORANGE = shingle("bd6540")
GREEN = shingle("4c7a5a")
FELT = "5d6162"
CANOPY = "646a6b"
FRAME = "e6e3da"
PANE = glass("3d4c50")
LAMP = warm("4a5552")
BLUE = "33568c"
POLE = metal("7d7568")
PAVE = "a9a498"
GRASS = leaf("7d9a58")
GRAVEL = "938b7e"
RAILS = metal("6c625a")

HALF, BACK = 32.3, 40.5           # office wings
INNER = 20.8                      # outer face of the towers beside the portico
WING, TOWER = 13.6, 15.0
CROWN = 22.0                      # published vault height, 72 ft
FRONT = -15.5                     # portico face


def opening(m, w, s0, s1, z, top, s, width, height, depth, tint, reveal=SOFFIT):
    """A wall panel from s0 to s1 with one round arch cut through it."""
    n = 12 if m.detail else 6
    r = width / 2
    spring = z + height - r
    for a, b in ((s0, s - r), (s + r, s1)):
        if b - a > .01:
            m.quad(w.pt(a, z), w.pt(b, z), w.pt(b, top), w.pt(a, top), tint)
    arc = [(s - r * cos(pi * i / n), spring + r * sin(pi * i / n)) for i in range(n + 1)]
    for (a, za), (b, zb) in zip(arc, arc[1:]):
        m.quad(w.pt(a, za), w.pt(b, zb), w.pt(b, top), w.pt(a, top), tint)
        m.quad(w.pt(b, zb), w.pt(a, za), w.pt(a, za, -depth), w.pt(b, zb, -depth), reveal)
    m.quad(w.pt(s - r, z, -depth), w.pt(s - r, spring, -depth), w.pt(s - r, spring), w.pt(s - r, z), reveal)
    m.quad(w.pt(s + r, z), w.pt(s + r, spring), w.pt(s + r, spring, -depth), w.pt(s + r, z, -depth), reveal)


def surround(m, w, s, z, width, height, band, out=.09, tint=PALE):
    """The flat raised ring of voussoirs around an arch."""
    n = 12 if m.detail else 6
    r, spring = width / 2, z + height - width / 2
    for i in range(n):
        a, b = pi * i / n, pi * (i + 1) / n
        p = [(s + k * cos(t), spring + k * sin(t)) for k, t in ((r, a), (r + band, a), (r + band, b), (r, b))]
        m.quad(*[w.pt(u, v, out) for u, v in p], tint)
    for side in (-1, 1):
        w.panel(s + side * (r + band / 2), z, band, spring - z, tint, out)


def bars(w, s, z, width, h, across, up, out=.1):
    for i in range(1, across):
        w.panel(s - width / 2 + width * i / across, z, .09, h, FRAME, out)
    for i in range(1, up):
        w.panel(s, z + h * i / up - .045, width, .09, FRAME, out + .004)


def tall(m, w, s, z, width, low, height, lit=False, across=4):
    """A big ground-floor window with a separate half-round light over it."""
    n = 10 if m.detail else 4
    glazing = LAMP if lit else PANE
    w.panel(s, z, width, low, glazing, .05)
    r = width / 2
    spring = z + height - r
    w.arch(s, spring - .25, width, r + .25, glazing, .05, n)
    if m.detail:
        surround(m, w, s, z, width, height, .22, .03)
        bars(w, s, z, width, low, across, 3)
        bars(w, s, spring - .25, width, r * .8, across, 2)
        w.panel(s, z + low - .05, width, .12, FRAME, .11)


def pair(m, w, s, z, lit=(False, False), hood=True):
    """Two tall hotel windows under one concrete sun hood."""
    for i, d in enumerate((-.85, .85)):
        w.panel(s + d, z, 1.2, 2.2, LAMP if lit[i] else PANE, .05)
        if m.detail:
            bars(w, s + d, z, 1.2, 2.2, 2, 2)
    if hood:
        w.box(s, z + 2.4, 4.0, 1.1, .2, DARK, out=.5)


def roof(m, x0, x1, y0, y1, eave, ridge, tint, at=None, hip=0, soffit=None):
    """A pitched roof with its ridge along Y, hipped at the far end if asked."""
    c = (x0 + x1) / 2 if at is None else at
    e = y1 - hip
    m.quad((x1, y0, eave), (x1, y1, eave), (c, e, ridge), (c, y0, ridge), tint)
    m.quad((x0, y1, eave), (x0, y0, eave), (c, y0, ridge), (c, e, ridge), tint)
    m.tri((x1, y1, eave), (x0, y1, eave), (c, e, ridge), tint if hip else STONE)
    m.tri((x0, y0, eave), (x1, y0, eave), (c, y0, ridge), STONE)
    if soffit:
        m.quad((x0, y0, eave), (x0, y1, eave), (x1, y1, eave), (x1, y0, eave), soffit)


def pylon(m, x, y, w, d, top, crest):
    """A portico pier with a stepped cap, a blank shield and an empty niche."""
    m.box(x, y, 0, w + .3, d + .3, 1.5, DARK, bottom=False)
    m.box(x, y, 1.5, w, d, top - 2.0, STONE, bottom=False, top=False)
    m.box(x, y, top - .5, w - .3, d - .3, .5, PALE, top=FELT, bottom=False)
    front = y - d / 2
    face = m.wall((x - w / 2, front), (x + w / 2, front))
    c = w / 2
    # Service door, balconette and the flat panel behind the omitted figure.
    face.panel(c, .3, 1.35, 3.1, "4a453e", .17)
    face.panel(c, 5.0, 1.6, 4.4, PALE, .05)
    face.box(c, 4.2, 1.7, .7, .65, PALE, out=.3)
    if crest:
        # Blank enamel shield. The original carries a letter, left out here.
        z = top - 3.6
        ring = [(-.62, 1.7), (-.62, .7), (0, 0), (.62, .7), (.62, 1.7)]
        for k, out, tint in ((1.35, .06, "4f7a5c"), (1, .1, BLUE)):
            p = [face.pt(c + a * k, z + .9 + (b - .9) * k, out) for a, b in ring]
            for i in range(1, 4):
                m.tri(p[0], p[i], p[i + 1], tint)
    if m.detail:
        n = int(w / .55)
        for i in range(n):
            s = (i + .5) * w / n
            face.panel(s, top - 1.35, .2, .75, DARK, .03)
        for s in (.35, w - .35):
            face.panel(s, 1.5, .16, top - 3.2, DARK, .03)
            face.box(s, top - 1.9, .5, .25, .5, PALE)


def portico(m):
    x1, wall, cope = 20.0, 9.9, 11.9
    back = -2.5
    m.box(0, (FRONT + back) / 2, 0, 2 * x1 - 1, back - FRONT - .6, .2, PAVE, bottom=False)
    front = m.wall((-17.4, FRONT + .5), (17.4, FRONT + .5))
    cuts = [(0, 11.7), (11.7, 23.1), (23.1, 34.8)]
    for (a, b), x in zip(cuts, (-11.4, 0, 11.4)):
        opening(m, front, a, b, .2, wall, 17.4 + x, 6.0, 7.1, 1.6, STONE)
        surround(m, front, 17.4 + x, .2, 6.0, 7.1, .85)
        if m.detail:
            front.box(17.4 + x, 7.35, .8, .3, 1.5, PALE)
    for side in (-1, 1):
        a, b = (side * (x1 - .4), FRONT + 4), (side * (x1 - .4), back)
        w = m.wall(a, b) if side > 0 else m.wall(b, a)
        opening(m, w, 0, w.length, .2, wall, w.length / 2, 5.6, 7.0, 1.6, STONE)
        surround(m, w, w.length / 2, .2, 5.6, 7.0, .7)
    # Ceiling, the dark slot over the wall, and the green tiled skirt.
    r = [(-x1 + 1.5, FRONT + 2), (x1 - 1.5, FRONT + 2), (x1 - 1.5, back), (-x1 + 1.5, back)]
    m.quad(*[(*p, 8.6) for p in r[::-1]], "c5bdab")
    m.box(0, (FRONT + back) / 2 + .2, wall, 2 * x1 - 1.2, back - FRONT - 1.4, .06, DARK, bottom=False)
    slot = [(-x1 + 1.5, FRONT + 1.6), (x1 - 1.5, FRONT + 1.6), (x1 - 1.5, back), (-x1 + 1.5, back)]
    m.prism(slot, wall, cope, "4d4a44", cap=FELT)
    lo, hi = 10.65, cope + .05
    y0, y1 = FRONT + .3, FRONT + 2.2
    m.quad((-17.4, y0, lo), (17.4, y0, lo), (17.4, y1, hi), (-17.4, y1, hi), GREEN)
    m.quad((-17.4, y1, lo), (17.4, y1, lo), (17.4, y0, lo), (-17.4, y0, lo), SOFFIT)
    for side in (-1, 1):
        o, i = side * (x1 - .1), side * (x1 - 2)
        p = [(o, FRONT + 4.4, lo), (o, back - .8, lo), (i, back - .8, hi), (i, FRONT + 4.4, hi)]
        m.quad(*(p if side > 0 else p[::-1]), GREEN)
        q = [(i, FRONT + 4.4, lo), (i, back - .8, lo), (o, back - .8, lo), (o, FRONT + 4.4, lo)]
        m.quad(*(q if side > 0 else q[::-1]), SOFFIT)
    if m.detail:
        for k in range(38):               # round cover tiles on the skirt
            x = -16.9 + 33.8 * k / 37
            if min(abs(x - 5.6), abs(x + 5.6)) > 1.7:
                m.beam((x, y0 - .03, lo + .05), (x, y1, hi + .04), .09, GREEN, 3)
    for x in (-5.65, 5.65):
        pylon(m, x, FRONT + 1.15, 3.1, 3.3, 14.2, True)
    for side in (-1, 1):
        x = side * 17.6
        pylon(m, x, FRONT + 2.1, 5.2, 4.6, 14.6, True)
        m.column(x + side * .4, FRONT + 2.6, 14.6, .2, 6.7, POLE, 6, .11)
        # Scrolled buttress where the porch meets the tower.
        m.box(side * 20.2, back - .5, 0, 1.6, 1.1, 13.2, STONE, bottom=False, top=PALE)
    # Entrance wall inside the porch: three tall glazed arches.
    w = m.wall((-15.3, back), (15.3, back))
    for i, x in enumerate((-11.4, 0, 11.4)):
        n = 10 if m.detail else 5
        w.arch(15.3 + x, 5.2, 5.4, 2.7, LAMP, .06, n)
        w.panel(15.3 + x, .2, 5.4, 4.0, PANE, .06)
        w.box(15.3 + x, 4.2, 5.8, .5, .9, PALE)
        if m.detail:
            bars(w, 15.3 + x, 5.2, 5.4, 2.1, 7, 3)
            bars(w, 15.3 + x, .2, 5.4, 4.0, 5, 2)
        m.light(x, FRONT + 7, 4.2, 5.6, "ffc68a")


def towers(m):
    for side in (-1, 1):
        x = side * 18.05
        m.box(x, 3, 0, 5.5, 11, TOWER, STONE, top=FELT, bottom=False)
        m.box(x, 3, TOWER, 5.7, 11.2, .35, PALE, top=FELT, bottom=False)
        out = side * 20.8
        a, b = (out, -2.5), (out, 0)
        w = m.wall(a, b) if side > 0 else m.wall(b, a)
        for z in (6.0, 10.2):
            w.panel(1.25, z, 1.15, 1.9, PANE, .05)
            if m.detail:
                bars(w, 1.25, z, 1.15, 1.9, 2, 2)
        if m.detail:
            f = m.wall((x - 2.75, -2.5), (x + 2.75, -2.5))
            for i in range(9):
                f.panel(.5 + i * .56, TOWER - 1.2, .22, .8, DARK, .03)


def side_wall(m, side):
    """One long outer elevation, five bays with a raised centrepiece."""
    x = side * HALF
    a, b = (x, 0), (x, BACK)
    w = m.wall(a, b) if side > 0 else m.wall(b, a)
    at = (lambda y: y) if side > 0 else (lambda y: BACK - y)
    for k, y in enumerate((4.7, 12.6, 20.25, 27.9, 35.8)):
        s = at(y)
        pair(m, w, s, 9.9, (k == (1 if side > 0 else 3), k == 4 and side > 0))
        if k in (0, 2, 4):
            tall(m, w, s, 1.7, 3.2, 3.6, 7.0, k == 2)
        else:
            w.panel(s, .3, 1.8, 3.2, "4a453e", .05)
            w.box(s, 3.6, 2.6, .5, .4, PALE)
            w.panel(s, 5.6, 1.2, 1.6, PANE, .05)
    # Curved canopies over the end bays, flattened to three facets.
    for y in (4.7, 35.8):
        s = at(y)
        ring = [w.pt(s - 2, 7.3), w.pt(s - 1.4, 7.3, 1.3), w.pt(s + 1.4, 7.3, 1.3), w.pt(s + 2, 7.3)]
        top = [w.pt(s - 1.2, 8.7), w.pt(s - .8, 8.5, .6), w.pt(s + .8, 8.5, .6), w.pt(s + 1.2, 8.7)]
        for i in range(3):
            m.quad(ring[i], ring[i + 1], top[i + 1], top[i], "6a665d")
        m.quad(*ring[::-1], SOFFIT)
    m.box(x - side * .3, 20.25, WING, 1.0, 9.0, 1.3, STONE, top=PALE, bottom=False)
    for y in (16.2, 24.3):
        m.box(x + side * .1, y, 1.2, .5, 1.0, WING - .2, STONE, bottom=False, top=PALE)
    m.column(x - side * .5, 20.25, WING + 1.3, .16, 6.0, POLE, 6, .09)
    if m.detail:
        for y in (8.6, 31.8):
            px, py = w.xy(at(y), .14)
            m.column(px, py, .4, .09, 12.4, "8d8f8c", 5, cap=False)


def wings(m):
    for side in (-1, 1):
        lo, hi = sorted((side * 16.4, side * HALF))
        plan = [(lo, 0), (hi, 0), (hi, BACK), (lo, BACK)]
        m.prism(plan, 0, WING, STONE, cap=False)
        o = side * HALF
        m.box((lo + hi) / 2 + side * .08, BACK / 2, 0, hi - lo + .16, BACK + .3, 1.3, DARK, top=PALE, bottom=False)
        # Parapet: coping on three sides around a shallow metal roof.
        for cx, cy, cw, cd in ((o - side * .22, BACK / 2, .5, BACK + .1), ((lo + hi) / 2, .2, hi - lo, .5),
                               ((lo + hi) / 2, BACK - .2, hi - lo, .5)):
            m.box(cx, cy, WING, cw, cd, .3, PALE)
        roof(m, lo + (.4 if side < 0 else 0), hi - (.4 if side > 0 else 0), .4, BACK - .4,
             WING - .15, 14.7, RED, side * 24.6)
        m.box(side * 24.6, BACK / 2, 14.65, .3, BACK - 1, .14, "7a2f2b", bottom=False)
        fa, fb = sorted((side * INNER, o))
        f = m.wall((fa, 0), (fb, 0))
        r = m.wall((hi, BACK), (lo, BACK))
        for i, s in enumerate((3.1, 8.4)):
            tall(m, f, s, 1.7, 3.3, 3.5, 7.0, side > 0 and i == 1)
            pair(m, f, s, 9.9, (i == 0 and side < 0, i == 1 and side > 0))
        for i, s in enumerate((4, 11.9)):
            pair(m, r, s, 10.3, (i == 0, False), hood=False)
        side_wall(m, side)


def hall(m):
    """The barrel-vaulted hall and the lower blocks before and behind it."""
    x1, y0, y1, spring = 15.8, 7.6, 30.6, 17.0
    # Front block between the towers with a stepped red roof.
    m.box(0, 2.6, 0, 30.6, 10.2, 12.3, STONE, top=False, bottom=False)
    m.quad((-15.3, -2.3, 12.35), (15.3, -2.3, 12.35), (15.3, y0, 13.1), (-15.3, y0, 13.1), RED)
    m.box(0, -2.4, 12.3, 30.6, .4, .6, PALE, bottom=False)
    for side in (-1, 1):
        m.box(side * 10.3, 3.8, 12.4, 9.0, 7.6, 1.5, STONE, top=RED, bottom=False)
    m.box(0, y0 - 1.0, 12.6, 9.6, 1.6, 1.1, "d9d8d2", bottom=False)
    # Hall body.
    m.prism([(-x1, y0), (x1, y0), (x1, y1), (-x1, y1)], 12, spring, STONE, cap=False)
    n = 18 if m.detail else 8
    rise = CROWN - spring
    r = ((y1 - y0) ** 2 / 4 + rise ** 2) / (2 * rise)
    c = (y0 + y1) / 2
    def arc(k, grow=0):
        y = y0 - grow + (y1 - y0 + 2 * grow) * k / n
        return y, CROWN - r + (max(0, r * r - (y - c) ** 2)) ** .5
    for k in range(n):
        (a, za), (b, zb) = arc(k), arc(k + 1)
        m.quad((-x1, a, za), (x1, a, za), (x1, b, zb), (-x1, b, zb), VAULT)
        for side in (-1, 1):
            p = [(side * x1, a, spring - .1), (side * x1, b, spring - .1), (side * x1, b, zb), (side * x1, a, za)]
            m.quad(*(p if side > 0 else p[::-1]), STONE)
            # Raised verdigris rim over each arched end, below the crown.
            i, o = side * (x1 - .5), side * (x1 + .3)
            lo, hi = min(i, o), max(i, o)
            t = 0 if k in (n // 2 - 1, n // 2) else .02
            m.quad((lo, a, za + t), (hi, a, za + t), (hi, b, zb + t), (lo, b, zb + t), VERDIGRIS)
            e = [(o, a, za - .5), (o, b, zb - .5), (o, b, zb + t), (o, a, za + t)]
            m.quad(*(e if side > 0 else e[::-1]), VERDIGRIS)
    # Five tall lights rise into each arched end.
    for side in (-1, 1):
        a, b = (side * x1, y0), (side * x1, y1)
        w = m.wall(a, b) if side > 0 else m.wall(b, a)
        for i in range(5):
            s = w.length / 2 + (i - 2) * 2.9
            h = 5.0 - .55 * abs(i - 2)
            w.panel(s, 15.0, 1.5, h, LAMP if i in (1, 2, 3) else PANE, .06)
            if m.detail:
                bars(w, s, 15.0, 1.5, h, 2, 4)
    # Clerestory bands under the eaves, front and back.
    for a, b, lit in (((-x1, y0), (x1, y0), (2, 5)), ((x1, y1), (-x1, y1), (1, 6))):
        w = m.wall(a, b)
        w.box(w.length / 2, spring - .3, 2 * x1 + .5, .7, .35, VERDIGRIS)
        for i in range(8):
            s = 2.4 + i * (w.length - 4.8) / 7
            w.panel(s, 14.3, 1.5, 1.9, LAMP if i in lit else PANE, .05)
            if m.detail:
                bars(w, s, 14.3, 1.5, 1.9, 2, 2)
                if i < 7:
                    w.box(s + 1.92, 13.4, .5, .3, 3.3, PALE)
    # Flat green gutter roof, then the red-roofed offices over the concourse.
    m.box(0, 32.1, 12, 30.6, 3.0, 4.5, STONE, top=VERDIGRIS, bottom=False)
    m.box(0, 36.9, 0, 32.8, 7.2, 10.2, STONE, top=False, bottom=False)
    m.quad((16.4, BACK + .5, 10.2), (-16.4, BACK + .5, 10.2), (-16.4, 33.4, 11.8), (16.4, 33.4, 11.8), RED)
    for side in (-1, 1):
        m.box(side * 11.9, 36.6, 10.3, 6.4, 6.4, 2.4, "e4e1d8", top=RED, bottom=False)
    w = m.wall((16.4, BACK), (-16.4, BACK))
    for i in range(14):
        s = 1.9 + i * 29 / 13
        w.panel(s, 7.0, 1.0, 1.7, LAMP if i in (3, 4, 9) else PANE, .05)
    if m.detail:
        for side in (-1, 1):
            ww = m.wall((side * 11.9 + 3.2, 39.8), (side * 11.9 - 3.2, 39.8))
            for s in (1.4, 3.2, 5.0):
                ww.panel(s, 11.1, 1.0, 1.0, PANE, .05)


def ranges(m):
    """The two tiled platform buildings, 16 m wide."""
    for side, y0, y1, hip in ((-1, BACK, 118.5, 7), (1, 46.6, 90.9, 0)):
        lo, hi = sorted((side * 16.4, side * HALF))
        a, b = lo + (1.1 if side < 0 else .3), hi - (1.1 if side > 0 else .3)
        end = y1 - (1.1 if hip else .4)
        m.prism([(a, y0), (b, y0), (b, end), (a, end)], 0, 7.4, STONE, cap=False)
        m.box((a + b) / 2, (y0 + end) / 2, 0, b - a + .2, end - y0 + .1, 1.3, DARK, top=PALE, bottom=False)
        roof(m, lo, hi, y0, y1, 7.3, 10.7, ORANGE, None, hip, SOFFIT)
        m.beam(((lo + hi) / 2, y0, 10.72), ((lo + hi) / 2, y1 - hip, 10.72), .17, "8f4a30", 4)
        x = b if side > 0 else a
        w = m.wall((x, y0), (x, end)) if side > 0 else m.wall((x, end), (x, y0))
        n = round(w.length / 5.5)
        for i in range(n):
            s = (i + .5) * w.length / n
            tall(m, w, s, 1.7, 3.2, 3.0, 5.4, i in (2, 7, 8), 4)
            if m.detail and i:
                px, py = w.xy(i * w.length / n, .12)
                m.column(px, py, .4, .09, 6.6, "8d8f8c", 5, cap=False)
    # Low grey link between the north wing and its platform building.
    m.box(24.6, 43.5, 0, 15.0, 6.2, 5.6, DARK, top="b9bcbb", bottom=False)
    # Side porch on the road face of the south building.
    m.box(-HALF + .3, 71, 0, 1.6, 12, 4.6, STONE, top=ORANGE, bottom=False)


def canopies(m):
    """Concrete butterfly shelters on single rows of flared columns."""
    end = 330.1                       # 950 ft of shelter behind the hall
    fascia = 1.0
    runs = [(-16.4, -4.6, BACK, 118.5), (-21.2, -4.6, 118.5, end), (4.6, 16.4, BACK, end)]
    for k, (a, b, y0, y1) in enumerate(runs):
        c = -10.5 if k < 2 else 10.5
        m.box((a + b) / 2, (y0 + y1) / 2, 0, b - a - 1.2, y1 - y0, 1.0, "aaa59a", bottom=False)
        for p, q in ((a, c), (c, b)):
            zp, zq = (6.1, 5.3) if q == c else (5.3, 6.1)
            m.quad((p, y0, zp), (q, y0, zq), (q, y1, zq), (p, y1, zp), CANOPY)
            m.quad((p, y1, zp - .3), (q, y1, zq - .3), (q, y0, zq - .3), (p, y0, zp - .3), CONCRETE)
        # Fluted fascia on the open edges.
        for x in ((b,) if k == 0 else (a, b) if k == 1 else (a,)):
            m.box(x, (y0 + y1) / 2, 5.35, .35, y1 - y0, fascia, CONCRETE)
        if k == 2:
            m.box(b, (90.9 + y1) / 2, 5.35, .35, y1 - 90.9, fascia, CONCRETE)
        if k:
            m.box((a + b) / 2, y1, 5.1, b - a + .35, .35, fascia + .25, CONCRETE)
        n = round((y1 - y0) / 7)
        for i in range(n):
            y = y0 + (i + .5) * (y1 - y0) / n
            if m.detail:
                m.box(c, y, 1.0, .65, .65, 4.1, CONCRETE, bottom=False, top=False)
                for p, q in ((a, c), (c, b)):     # upstand ribs over the slab
                    zp, zq = (6.35, 5.6) if q == c else (5.6, 6.35)
                    m.quad((p, y - .12, zp), (q, y - .12, zq), (q, y + .12, zq), (p, y + .12, zp), "7d8280")
                    m.quad((p, y - .12, zp - .3), (q, y - .12, zq - .3), (q, y - .12, zq), (p, y - .12, zp), "7d8280")
                    m.quad((q, y + .12, zq - .3), (p, y + .12, zp - .3), (p, y + .12, zp), (q, y + .12, zq), "7d8280")
            elif i % 4 == 1:
                m.box(c, y, 1.0, .65, .65, 4.1, CONCRETE, bottom=False, top=False)
            if i % 4 == 1:
                m.light(c, y, 2.7, 2.5, "ffd9a4")
        if m.detail:
            x = b if k < 2 else a
            for i in range(int((y1 - y0) / 2.4)):
                m.box(x, y0 + 1.2 + i * 2.4, 6.35, .5, .42, .34, PALE, bottom=False)
    m.box(-19.0, 118.75, 5.35, 4.4, .3, fascia, CONCRETE)
    # The shelter returns across the buffers.
    m.box(0, 42.0, 5.3, 9.2, 3.2, .8, CONCRETE, top=CANOPY)
    m.box(0, 41.8, 0, 9.4, 2.8, 1.0, "aaa59a", bottom=False)


def grounds(m):
    # Track bed between the platforms, grown over since the line closed.
    m.box(0, 186.6, 0, 10.2, 286.8, .06, GRAVEL, bottom=False)
    m.box(0, 187, .02, 2.6, 285, .08, GRASS, bottom=False)
    for c in (-3.0, 3.0):
        for d in (-.5, .5):               # metre gauge
            m.box(c + d, 187, .06, .1, 285, .12, RAILS, bottom=False)
    for x, y, w, d in ((-28, -1.9, 7.6, 2.8), (28, -1.9, 7.6, 2.8), (0, -16.2, 41, 1.1)):
        m.box(x, y, 0, w, d, .12, GRASS, bottom=False)
    for x, y, h in ((-25.6, -2.1, 6.2), (-30, -2.0, 5.4), (25.6, -2.1, 6.2), (30, -2.0, 5.4),
                    (-14.6, -16.2, 4.6), (14.6, -16.2, 4.6)):
        m.column(x, y, .1, .16, h - .8, "9a8a70", 5, .1, cap=False)
        n = 7 if m.detail else 5
        for i in range(n):                # arching palm fronds
            t = 2 * pi * i / n + x
            u, v = cos(t), sin(t)
            top, mid = (x, y, h - .7), (x + 1.1 * u, y + 1.1 * v, h)
            tip = (x + 2.1 * u, y + 2.1 * v, h - 1.1)
            l, r = (mid[0] - .38 * v, mid[1] + .38 * u, h - .1), (mid[0] + .38 * v, mid[1] - .38 * u, h - .1)
            for p in ((top, r, l), (r, tip, l), (top, l, r), (l, tip, r)):
                m.tri(*p, GRASS)


def build(m):
    portico(m)
    towers(m)
    wings(m)
    hall(m)
    ranges(m)
    canopies(m)
    grounds(m)
