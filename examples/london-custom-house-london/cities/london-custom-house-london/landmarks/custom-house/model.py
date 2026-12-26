"""Custom House, 20 Lower Thames Street, London. Laing 1813-17, Smirke 1825.

Origin at the middle of the main block. The Thames is on the negative Y side
and Lower Thames Street on the positive Y side. Z is 0 at street level, which
is about 6.65 m above Ordnance Datum.
"""
from math import cos, pi, sin, tau

from art import (ashlar, brick, clear_glass, glass, metal, shingle,
                 standing_seam, warm, washed)

W, S, N = 74.5, -17.2, 17.2          # half length, river and street walls
C, CS, CN = 29.5, -17.7, 14.6        # centre block, its river and street walls
PV, PH, PY = 52.0, 9.4, -18.2        # wing colonnades: middle, half width, front
PX, PF = 12.4, -23.4                 # central portico: half width, front

PLACE = dict(
    name="Custom House",
    at=[-0.08237618, 51.50881068],
    angle=-10.8,
    group="attraction",
    view=[0, -4, 9, 17.75, 58, -18],
    detail=60,
    replace=[[[-W, S], [-PX, S], [-PX, PF], [PX, PF], [PX, S], [W, S], [W, N], [-W, N]]],
    lot=dict(ground=[[-75.7, -19.5], [-13.4, -19.5], [-13.4, -25.3], [13.4, -25.3], [13.4, -19.5],
                     [75.7, -19.5], [75.7, 18.5], [-75.7, 18.5]], surface="plaza"),
)

STONE = ashlar("dfd8c8")
TRIM = washed("e8e2d4")
WORN = "bdb5a5"                      # weathered tops of the cornices
JOINT = "b9b09f"
STOCK = brick("87775f")              # yellow stock brick, darkened with age
SLATE = shingle("5d5a59")
COPPER = standing_seam("7c8270")
LEAD = "8b8f90"
FRAME = "f1ecdf"
PANE = glass("3c4954")
LAMP = warm("46525a")                # the same glass by day, lit at night
DARK = "6d675c"
BLUE = metal("3f8496")
POT = "a9694a"
PLANT = metal("a7adae")

STRING, SILL, ARCH, CORN = 5.2, 10.75, 14.1, 16.0
ATTIC, HIGH = 18.85, 20.25           # tops of the wing and centre attics

# River windows. Lower Thames Street and the ends use the same 3.4 m rhythm.
SIDE = (-20.4, -16.2, -12.0)
WING_S = [PV + d for d in (*(-q for q in (20.0, 16.2, 12.2)), -7.0, -3.5, 0, 3.5, 7.0, 12.2, 16.2, 20.0)]
CENTRE_S = [4.4 * i for i in range(-6, 7)]
WING_N = [PV + 3.32 * i for i in range(-6, 7)]
CENTRE_N = [3.4 * i for i in range(-8, 9)]
WEST = [-13.2, -6.8, -3.4, 0, 3.4, 6.8, 13.2]
EAST = [3.65 * i for i in range(-4, 5)]


def rect(w, s, e, n):
    return [(w, s), (e, s), (e, n), (w, n)]


COURTS = [rect(-59, -5.2, -47.5, 5.4), rect(-39.5, -5.2, -31, 5.4), rect(39.5, -8.2, 64, 6.4)]
PORCHES = [(-PV - PH, PY, -PV + PH, S), (PV - PH, PY, PV + PH, S), (-PX, PF, PX, CS)]


class Face:
    """An outside wall addressed by its own map coordinate."""

    def __init__(self, m, side, at, lo, hi):
        self.m, self.lo, self.hi = m, lo, hi
        self.flip = side in "NW"
        a, b = (hi, lo) if self.flip else (lo, hi)
        self.w = m.wall(*(((a, at), (b, at)) if side in "SN" else ((at, a), (at, b))))

    def s(self, p):
        return self.hi - p if self.flip else p - self.lo

    def panel(self, p, z, w, h, tint, out):
        self.w.panel(self.s(p), z, w, h, tint, out)

    def box(self, p, z, w, d, h, tint, out=0):
        self.w.box(self.s(p), z, w, d, h, tint, out)

    def pt(self, p, z, out):
        return self.w.pt(self.s(p), z, out)


def offset(ring, d):
    """Move every edge of a rectilinear outline outwards."""
    out = []
    n = len(ring)
    for i, (x, y) in enumerate(ring):
        (ax, ay), (bx, by) = ring[i - 1], ring[(i + 1) % n]
        dx, dy = 0, 0
        for (px, py), (qx, qy) in (((ax, ay), (x, y)), ((x, y), (bx, by))):
            if abs(px - qx) < 1e-6:
                dx = d if qy > py else -d
            else:
                dy = -d if qx > px else d
        out.append((x + dx, y + dy))
    return out


def band(m, ring, out, z, top, tint, cap=None, under=False):
    """A moulding that runs right around an outline."""
    big = offset(ring, out)
    m.sides(big, z, big, top, tint)
    m.cap(big, top, cap or tint, [ring[::-1]])
    if under:
        m.cap(big, z, tint, [ring[::-1]])


def outline(pavilions):
    south = [(-W, S)]
    if pavilions:
        south += [(-PV - PH, S), (-PV - PH, PY), (-PV + PH, PY), (-PV + PH, S)]
    south += [(-C, S), (-C, CS)]
    if pavilions:
        south += [(-PX, CS), (-PX, PF)]
    return (south + [(-x, y) for x, y in south[::-1]] +
            [(W, N), (C, N), (C, CN), (-C, CN), (-C, N), (-W, N)])


def skin(m, ring, z, top):
    """Stone to the river and at both ends, stock brick to the street."""
    for a, b in zip(ring, ring[1:] + ring[:1]):
        street = a[1] > 0 and b[1] > 0
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), STOCK if street else STONE)


def lit(p, z, seed):
    """A sparse, fixed pattern of occupied rooms, shared by both versions."""
    return (int(abs(p) * 7.3) * 13 + int(z * 10) * 29 + seed * 17 + (p > 0) * 5) % 11 in (2, 7)


def window(m, f, p, z, w, h, seed, arch=0, hood=False, surround=True, up=3, on=None):
    on = lit(p, z, seed) if on is None else on
    tint = LAMP if on else PANE
    f.panel(p, z, w, h, tint, .09)
    if arch and m.detail:
        n = 4
        top = [(p - w / 2 + w * i / n, z + h + arch * sin(pi * i / n)) for i in range(n + 1)]
        for a, b in zip(top, top[1:]):
            m.tri(f.pt(p, z + h, .09), *(f.pt(*q, .09) for q in ((b, a) if not f.flip else (a, b))), tint)
    if hood:
        f.box(p, z + h + .32, w + 1.0, .7, .28, TRIM, .2)
    if not m.detail:
        return
    if surround:
        f.panel(p, z - .12, w + .36, h + .3 + arch, TRIM, .045)
    f.panel(p, z - .3, w + .6, .2, TRIM, .14)
    for i in (1, 2):
        f.panel(p - w / 2 + w * i / 3, z, .05, h, FRAME, .12)
    for i in range(1, up + 1):
        f.panel(p, z + h * i / (up + 1) - .03, w, .06, FRAME, .12)
    if hood:
        for q in (-1, 1):
            f.panel(p + q * (w / 2 + .3), z + h - .1, .2, .45, TRIM, .2)


def rusticate(m, f, lo, hi):
    if m.detail:
        for i in range(8):
            f.panel((lo + hi) / 2, .85 + .55 * i, hi - lo, .06, JOINT, .02)


def balustrade(m, f, lo, hi, z=CORN, h=1.6):
    f.box((lo + hi) / 2, z, hi - lo, .34, h, TRIM, -.17)
    n = max(1, round((hi - lo) / 4.4))
    step = (hi - lo) / n
    for i in range(n):
        p = lo + step * (i + .5)
        f.panel(p, z + .42, step - .9, .8, DARK if m.detail else "98917f", .02)
        if m.detail:
            k = round((step - .9) / .4)
            for j in range(k):
                f.panel(p + (step - .9) * ((j + .5) / k - .5), z + .42, .2, .8, TRIM, .05)
    if m.detail:
        f.box((lo + hi) / 2, z + h - .16, hi - lo, .5, .16, WORN, -.17)


def column(m, x, y, z, top, r, ionic=True):
    n = 14 if m.detail else 6
    m.column(x, y, z, r, top - z, TRIM, n, r * .86, cap=False)
    if m.detail:
        m.box(x, y, z, r * 2.7, r * 2.7, .25, TRIM)
        m.column(x, y, z + .25, r * 1.25, .25, TRIM, n)
        m.box(x, y, top - .2, r * 2.5, r * 2.3, .2, TRIM)
        for q in (-1, 1):                 # plain rolls stand in for the volutes
            m.beam((x + q * r, y - r * 1.1, top - .4), (x + q * r, y + r * 1.1, top - .4), .27, TRIM, 7)


def chimney(m, x, y, z, w, d, top, pots=4):
    m.box(x, y, z, w, d, top - .75 - z, STOCK, bottom=False)
    if m.detail:
        m.box(x, y, top - .95, w + .2, d + .2, .2, WORN)
        long = w > d
        for i in range(pots):
            t = ((i + .5) / pots - .5) * (max(w, d) - .2)
            m.column(x + (t if long else 0), y + (0 if long else t), top - .75, .15, .75, POT, 6, .12)
    else:
        m.box(x, y, top - .75, w * .8, d * .8, .6, POT, bottom=False)


def shell(m):
    full, wall = outline(True), outline(False)
    skin(m, full, 0, STRING)
    for x0, y0, x1, y1 in PORCHES:        # floors and ceilings of the colonnades
        m.cap(rect(x0, y0, x1, y1), STRING + .3, WORN)
        m.cap(rect(x0, y0, x1, y1), ARCH, TRIM)
    skin(m, wall, STRING, CORN)
    band(m, full, .14, 0, .55, STONE, WORN)
    band(m, full, .2, STRING, STRING + .3, TRIM, WORN)
    # The entablature steps forward over every colonnade.
    m.sides(full, ARCH, full, CORN, TRIM)
    band(m, full, .85, 15.5, CORN - .05, TRIM, WORN, under=True)
    m.cap(full, CORN - .02, LEAD, [q[::-1] for q in COURTS])
    if m.detail:
        band(m, full, .1, ARCH, ARCH + .3, TRIM)
        band(m, full, .45, 15.2, 15.5, TRIM, under=True)
        band(m, wall, .1, SILL, SILL + .3, TRIM)
        for x in (-W, W):                 # quoins where stone turns to brick
            f = Face(m, "N", N, -W, W)
            for i in range(17):
                f.panel(x - .55 * (1 if x > 0 else -1), .8 + i * .78, 1.1 if i % 2 else .75, .74, STONE, .03)
    else:
        for x in (-W + .5, W - .5):
            Face(m, "N", N, -W, W).panel(x, .6, .95, 13.4, STONE, .03)
        for f, lo, hi in ((Face(m, "N", N, -W, W), -W, -C), (Face(m, "N", N, -W, W), C, W),
                          (Face(m, "N", CN, -C, C), -C, C)):
            f.panel((lo + hi) / 2, SILL, hi - lo, .3, TRIM, .05)


def river(m):
    for side in (-1, 1):
        xs = [side * x for x in WING_S]
        up = Face(m, "S", S, *sorted((side * C, side * W)))
        low = Face(m, "S", PY, side * PV - PH, side * PV + PH)
        for i, x in enumerate(xs):
            mid = 3 <= i <= 7
            f = low if mid else up
            if i == 5:                    # double doors under a wide segmental arch
                f.panel(x, .15, 2.2, 3.7, BLUE, .1)
                f.panel(x, 3.0, 2.0, .75, PANE, .13)
                if m.detail:
                    f.panel(x, .15, 2.6, 4.1, TRIM, .05)
                    f.panel(x, .15, .06, 2.8, "24505d", .13)
            else:
                window(m, f, x, 1.15, 1.45, 2.5, 1, arch=.35)
            window(m, up, x, 6.75, 1.45, 3.05, 2, hood=i in (1, 5, 9))
            window(m, up, x, 11.2, 1.4, 1.75, 3, up=2)
        rusticate(m, low, side * PV - PH, side * PV + PH)
        for q in range(6):
            x = side * PV + 3.5 * (q - 2.5)
            column(m, x, S - .42, STRING + .3, ARCH, .54)
        for i in range(3):
            m.box(side * PV, PY - .35 - .35 * i, 0, 3.6 + .5 * i, .4, .45 - .15 * i, STONE, bottom=False)
    f = Face(m, "S", CS, -C, C)
    p = Face(m, "S", PF, -PX, PX)
    for i, x in enumerate(CENTRE_S):
        mid = 4 <= i <= 8
        g = p if mid else f
        if i == 6:
            g.panel(x, .15, 2.4, 3.9, "2a3a40", .1)
            if m.detail:
                g.panel(x, .15, 2.9, 4.3, TRIM, .05)
                g.panel(x, .15, .06, 3.9, "161f23", .13)
        else:
            window(m, g, x, 1.15, 2.1, 2.6, 1, arch=.45, up=4)
        # The Long Room lights as one space behind a few of these windows.
        window(m, f, x, 7.0, 2.05, 3.9, 4, hood=mid or i in (0, 12), up=4, on=i in (1, 2, 5, 6, 9))
    rusticate(m, f, -C, -PX)
    rusticate(m, f, PX, C)
    rusticate(m, p, -PX, PX)
    for x in (-28.6, -24.2, 24.2, 28.6):  # paired pilasters frame the outer bays
        f.box(x, STRING + .3, 1.1, .5, ARCH - STRING - .3, TRIM)
        if m.detail:
            f.box(x, STRING + .3, 1.4, .8, .4, TRIM)
            f.box(x, ARCH - .4, 1.35, .75, .4, TRIM)
    for q in range(6):
        x = 4.4 * (q - 2.5)
        column(m, x, PF + .85, STRING + .3, ARCH, .62)
        if q in (0, 5):
            f.box(x, STRING + .3, 1.15, .6, ARCH - STRING - .3, TRIM)
    for side, x in (("W", -PX), ("E", PX)):
        window(m, Face(m, side, x, PF, CS), (PF + CS) / 2, 1.15, 2.1, 2.6, 1, arch=.45, up=4)
    # Low flight. The real quay drops further below the door than the flat map.
    for i in range(3):
        m.box(0, PF - .5 - .4 * i, 0, 6.4 + .6 * i, .8, .5 - .16 * i, STONE, bottom=False)


def street(m):
    for side in (-1, 1):
        f = Face(m, "N", N, *sorted((side * C, side * W)))
        for i, x in enumerate(side * x for x in WING_N):
            if i == 6:
                f.panel(x, .15, 1.6, 3.4, BLUE, .12)
                f.panel(x, 3.0, 1.4, .5, PANE, .15)
                f.box(x, 4.0, 3.2, .7, .3, TRIM, .2)
                if m.detail:
                    f.panel(x, .15, 2.4, 3.85, TRIM, .05)
            else:
                window(m, f, x, 1.15, 1.4, 2.4, 5, arch=.3, surround=i in (1, 4, 8, 11))
            window(m, f, x, 6.75, 1.4, 3.0, 6, hood=i in (1, 6, 11), surround=False)
            window(m, f, x, 11.2, 1.35, 1.7, 7, hood=i in (1, 6, 11), surround=False, up=2)
    f = Face(m, "N", CN, -C, C)
    # Seven middle bays: channelled stone below, eight Doric pilasters above.
    f.panel(0, .55, 24.6, STRING - .55, STONE, .015)
    rusticate(m, f, -12.3, 12.3)
    for i, x in enumerate(CENTRE_N):
        if not 7 <= i <= 9:
            window(m, f, x, 1.15, 1.4, 2.4, 5, arch=.3, surround=False)
        window(m, f, x, 6.75, 1.4, 3.0, 6, hood=i == 8, surround=False)
        window(m, f, x, 11.2, 1.35, 1.7, 7, hood=i == 8, surround=False, up=2)
    for q in range(8):
        x = 3.4 * (q - 3.5)
        f.box(x, STRING + .3, .95, .56, ARCH - STRING - .3, TRIM)
        if m.detail:
            f.box(x, STRING + .3, 1.2, .8, .35, TRIM)
            f.box(x, ARCH - .35, 1.2, .8, .35, TRIM)
    # Triple entrance with three bracket lamps and a plain block for the arms.
    for x in (-5.1, -1.7, 1.7, 5.1):
        f.box(x, 0, 1.1, 1.8, 4.7, STONE)
    f.box(0, 4.7, 11.4, 1.8, .65, STONE)
    f.box(0, 5.35, 11.8, 2.1, .22, WORN)
    f.box(0, 5.57, 2.6, .7, .9, TRIM, .3)
    for x in (-3.4, 0, 3.4):
        f.panel(x, .15, 2.3, 4.0, BLUE, .2)
        f.panel(x, 4.15, 2.3, .55, TRIM, .2)
        if m.detail:
            f.panel(x, .15, .07, 4.0, "24505d", .24)
            for q in (-.58, .58):
                for z in (.5, 1.9, 3.1):
                    f.panel(x + q, z, .8, .85, "4c93a5", .23)
        px, py = f.w.xy(f.s(x), 1.55)
        m.column(px, py, 3.9, .16, .6, warm("dfe5da"), 6, .27)
        m.column(px, py, 4.5, .32, .3, BLUE, 6, 0)
        if m.detail:
            m.beam((px, py, 4.85), (px, CN + .9, 5.0), .05, BLUE, 4)
        m.light(px, py, 4.1, 4.0, "ffc987")
    # Area railings, open at the doors.
    for lo, hi, y in ((-W + .3, -PV - 1.6, N + .95), (-PV + 1.6, -C - .3, N + .95), (-C + .3, -6.6, CN + 1.5),
                      (6.6, C - .3, CN + 1.5), (C + .3, PV - 1.6, N + .95), (PV + 1.6, W - .3, N + .95)):
        if m.detail:
            for z in (.25, 1.15):
                m.beam((lo, y, z), (hi, y, z), .035, BLUE, 4)
            k = round((hi - lo) / .42)
            for i in range(k + 1):
                x = lo + (hi - lo) * i / k
                m.quad((x - .03, y, .1), (x + .03, y, .1), (x + .03, y, 1.4), (x - .03, y, 1.4), BLUE)
        else:
            m.quad((lo, y, 1.1), (hi, y, 1.1), (hi, y, 1.25), (lo, y, 1.25), BLUE)


def ends(m):
    f = Face(m, "W", -W, S, N)
    for i, y in enumerate(WEST):
        outer = i in (0, 6)
        if i == 5:
            f.panel(y, .15, 1.45, 2.4, BLUE, .1)
            f.panel(y, 2.7, 1.45, 1.0, PANE, .1)
        else:
            window(m, f, y, 1.15, 1.45, 2.5, 8, arch=.3, hood=i == 3)
        if outer and m.detail:            # blind arches frame the outer windows
            f.w.arch(f.s(y), 5.6, 2.7, 5.0, JOINT, .02, 10)
            f.w.arch(f.s(y), 5.6, 2.5, 4.9, STONE, .035, 10)
        window(m, f, y, 6.75, 1.45, 3.05, 9, hood=i == 3)
        window(m, f, y, 11.2, 1.4, 1.75, 10, hood=i in (0, 3, 6), up=2)
    f = Face(m, "E", W, S, N)
    for i, y in enumerate(EAST):
        window(m, f, y, 1.15, 1.45, 2.5, 8, arch=.3, hood=i in (1, 4, 7))
        window(m, f, y, 6.75, 1.45, 3.05, 9, hood=i in (1, 4, 7))
        window(m, f, y, 11.2, 1.4, 1.75, 10, hood=i in (1, 4, 7), up=2)


def attics(m):
    for side in (-1, 1):
        lo, hi = sorted((side * C, side * W))
        ring = rect(lo + (.4 if side < 0 else 0), S + 1.1, hi - (.4 if side > 0 else 0), N - .4)
        skin(m, ring, CORN - .02, ATTIC)
        band(m, ring, .16, ATTIC - .3, ATTIC, TRIM, WORN)
        pav = rect(side * PV - 8.9, PY + .4, side * PV + 8.9, S + 1.1)
        m.sides(pav, CORN - .02, pav, ATTIC, STONE)
        m.cap(pav, ATTIC, WORN)
        f = Face(m, "S", PY + .4, side * PV - 8.9, side * PV + 8.9)
        for q in range(-2, 3):
            window(m, f, side * PV + 3.5 * q, 16.75, 1.2, 1.5, 11, up=2)
        f = Face(m, "S", S + .1, lo, hi)
        balustrade(m, f, lo + .3, side * PV - 9.0)
        balustrade(m, f, side * PV + 9.0, hi - .3)
        f = Face(m, "N", N - .4, lo, hi)
        for x in WING_N:
            window(m, f, side * x, 16.75, 1.15, 1.4, 12, surround=False, up=2)
        f = Face(m, "W" if side < 0 else "E", side * (W - .4), S, N)
        for y in WEST if side < 0 else EAST:
            window(m, f, y, 16.75, 1.15, 1.45, 13, up=2)
    # Taller attic over the Long Room.
    ring = rect(-C + .1, CS + .4, C - .1, 5.4)
    m.sides(ring, CORN - .02, ring, HIGH, STONE)
    band(m, ring, .2, HIGH - .4, HIGH, TRIM, WORN)
    f = Face(m, "S", CS + .4, -C, C)
    for x in CENTRE_S:
        window(m, f, x, 16.6, 1.75, 2.45, 14)
    # Street range: a windowed middle between two balustrades.
    f = Face(m, "N", CN - .3, -12.3, 12.3)
    ring = rect(-12.3, 7.0, 12.3, CN - .3)
    skin(m, ring, CORN - .02, ATTIC)
    m.cap(ring, ATTIC - .1, LEAD)
    band(m, ring, .14, ATTIC - .3, ATTIC, TRIM, WORN)
    for i in range(-3, 4):
        window(m, f, 3.4 * i, 16.75, 1.2, 1.45, 12, surround=False, up=2)
    if m.detail:
        for i in range(8):
            f.panel(3.4 * (i - 3.5), CORN, .7, 2.6, TRIM, .06)
    g = Face(m, "N", CN - .1, -C, C)
    for lo, hi in ((-C, -12.3), (12.3, C)):
        balustrade(m, g, lo, hi)
        m.quad((hi, CN - 1.5, CORN), (lo, CN - 1.5, CORN), (lo, CN - 1.5, 18.4), (hi, CN - 1.5, 18.4), STOCK)
    # Portico balustrade, with a round stone frame above the middle column gap.
    p = Face(m, "S", PF + .15, -PX, PX)
    balustrade(m, p, -PX + .1, -1.5, h=1.75)
    balustrade(m, p, 1.5, PX - .1, h=1.75)
    p.box(0, CORN, 3.0, .5, 1.75, TRIM, -.2)
    for side, x in (("W", -PX + .15), ("E", PX - .15)):
        balustrade(m, Face(m, side, x, PF, CS), PF + .3, CS + .3, h=1.75)
    n = 20 if m.detail else 10
    for r, tint, y in ((1.3, TRIM, PF - .1), (.95, WORN, PF - .15), (.8, "3a4043", PF - .2)):
        for i in range(n):
            a, b = tau * i / n, tau * (i + 1) / n
            m.tri((0, y, 17.35), (r * cos(a), y, 17.35 + r * sin(a)), (r * cos(b), y, 17.35 + r * sin(b)), tint)
            if r > 1.2:
                q = [(r * cos(t), 17.35 + r * sin(t)) for t in (a, b)]
                m.quad((q[0][0], y, q[0][1]), (q[0][0], y + .5, q[0][1]),
                       (q[1][0], y + .5, q[1][1]), (q[1][0], y, q[1][1]), TRIM)


def well(m, ring, z, top, rows, step, tint):
    """An open light court with its own windowed walls."""
    inside = ring[::-1]
    m.sides(inside, z, inside, top, tint)
    m.cap(ring, z, LEAD)
    for k, w in enumerate(m.walls(inside)):
        n = max(1, round(w.length / step))
        for r in range(rows):
            h = (top - z) / rows
            for i in range(n):
                s = w.length * (i + .5) / n
                w.panel(s, z + h * r + h * .3, w.length / n * .72, h * .52,
                        LAMP if (i * 5 + r * 3 + k * 2) % 13 == 4 else PANE, .06)


def hip(m, w, s, e, n, z, top, tint, inset=None):
    """A hipped roof with its ridge along the longer side."""
    if e - w >= n - s:
        d = (n - s) / 2 if inset is None else inset
        y = (s + n) / 2
        a, b = (w + d, y, top), (e - d, y, top)
        m.quad((w, s, z), (e, s, z), b, a, tint)
        m.quad((e, n, z), (w, n, z), a, b, tint)
        m.tri((w, n, z), (w, s, z), a, tint)
        m.tri((e, s, z), (e, n, z), b, tint)
    else:
        d = (e - w) / 2 if inset is None else inset
        x = (w + e) / 2
        a, b = (x, s + d, top), (x, n - d, top)
        m.quad((e, s, z), (e, n, z), b, a, tint)
        m.quad((w, n, z), (w, s, z), a, b, tint)
        m.tri((w, s, z), (e, s, z), a, tint)
        m.tri((e, n, z), (w, n, z), b, tint)


def wrap(m, side, outer, z0, inner, z1, tint):
    """Three roof slopes around the outer end of a wing, mitred at corners."""
    (x0, s0, n0), (x1, s1, n1) = outer, inner
    c = side * (C + .1)
    m.quad((c, s0, z0), (side * x0, s0, z0), (side * x1, s1, z1), (c, s1, z1), tint)
    m.quad((side * x0, s0, z0), (side * x0, n0, z0), (side * x1, n1, z1), (side * x1, s1, z1), tint)
    m.quad((side * x0, n0, z0), (c, n0, z0), (c, n1, z1), (side * x1, n1, z1), tint)


def roofs(m):
    base, ridge = 18.7, 20.5
    out = (W - 1.3, S + 1.9, N - 1.3)
    # West wing: full slate pitches around two courts.
    top, low = (W - 6.0, -10.9, 11.2), (W - 10.7, -6.4, 6.6)
    wrap(m, -1, out, base, top, ridge, SLATE)
    wrap(m, -1, top, ridge, low, 18.9, SLATE)
    x0, x1, ys, yn = -W + 10.7, -C, -6.4, 6.6
    a, b = COURTS[:2]
    m.cap(rect(x0, ys, x1, yn), 18.9, LEAD, [a[::-1], b[::-1]])
    well(m, a, 5.5, 18.9, 4, 3.6, "cbc3ae")
    well(m, b, 10.9, 18.9, 2, 3.6, "cbc3ae")
    hip(m, -38.2, -3.6, -32.3, 3.8, 11.4, 13.4, clear_glass("9db4bb"))
    m.box(-43.5, .1, 18.9, 6.6, 9.8, 2.9, STOCK, top=False, bottom=False)
    hip(m, -47.1, -5.1, -39.9, 5.3, 21.8, 23.5, SLATE)
    m.box(-48.6, 2.8, 18.9, 2.6, 4.2, 2.2, "ddd9cc", top=LEAD, bottom=False)
    # East wing: slate outside, a plant deck and the postwar court within.
    top = (W - 4.9, S + 5.6, N - 5.0)
    wrap(m, 1, out, base, top, 20.4, SLATE)
    deck = 19.3
    ring = rect(C, top[1], top[0], top[2])
    m.sides(ring[::-1], deck, ring[::-1], 20.4, "a9a598")
    court = COURTS[2]
    m.cap(ring, deck, "9b9a94", [court[::-1]])
    well(m, court, 6.0, deck, 4, 2.45, "e6e4dc")
    for x in (45, 51.7, 58.4):
        m.box(x, -.9, 6.0, 2.8, 9, .8, "cfd3d1", top=clear_glass("9db4bb"), bottom=False)
    m.box(52, 9.2, deck, 13, 5.2, 3.0, "c9c4b4", top=LEAD, bottom=False)
    m.box(53.5, -9.9, deck, 7.2, 3.2, 2.6, "c9c4b4", top=LEAD, bottom=False)
    for x, y, w, d, h in ((33.2, 3, 5, 2.2, 1.3), (33.2, -1.2, 5, 2.2, 1.3), (33.4, -6.2, 4.4, 3.2, 1.7),
                          (36.6, 8.6, 5.6, 2.6, 1.8), (66.9, -5.5, 2.6, 5, 1.4), (66.9, 1.8, 2.6, 5.5, 1.6)):
        m.box(x, y, deck, w, d, h, PLANT, bottom=False)
        if m.detail:
            m.box(x, y, deck + h, w * .6, d * .6, .25, "7e8587", bottom=False)
    if m.detail:
        for a, b in (((36, 7, 19.9), (45, 7, 19.9)), ((65.2, -7, 19.9), (65.2, 5, 19.9)), ((38.4, -7, 19.9), (38.4, 5, 19.9))):
            m.beam(a, b, .28, PLANT, 6)
    # Copper roof of the Long Room, then the lower slate range to the street.
    m.cap(rect(-C + .1, CS + .4, C - .1, 5.4), HIGH - .15, LEAD)
    hip(m, -C + 1.1, CS + 1.4, C - 1.1, 4.4, HIGH - .1, 24.0, COPPER, 7.4)
    ym = (CS + 1.4 + 4.4) / 2
    for i in range(6):
        x = 8.6 * (i - 2.5)
        z = 23.6 if i in (1, 2, 3, 4) else 23.4
        m.box(x, ym, z, .85, .85, 1.1, "4b4640", bottom=False)
        m.column(x, ym, z + 1.1, .78, .7, "3f3b37", 4, 0, phase=pi / 4)
    m.cap(rect(-C, 5.4, C, CN - .3), 18.2, LEAD)
    hip(m, -C, 7.0, C, CN - 1.5, 18.4, 20.4, SLATE, .01)
    m.quad((-C, 7.0, 18.2), (C, 7.0, 18.2), (C, 7.0, 18.4), (-C, 7.0, 18.4), STOCK)
    # Tall stack behind the Long Room: the highest masonry, 32.777 m AOD.
    m.box(-2, 5.9, 18.2, 3.9, 1.1, 26.13 - 18.2, brick("78634e"), top=WORN, bottom=False)
    for x in (-19.4, -9, 9, 19.4):
        chimney(m, x, 10.0, 19.4, .8, 2.3, 22.3)
    for x, y, w, d, h in ((-68.5, 8, 1.1, 2.6, 22.7), (-68.5, 0, 1.0, 2.4, 22.2), (-68.5, -7.5, 1.0, 2.4, 22.2),
                          (-63, 11.2, .8, 2, 22.1), (-56, 11.2, .8, 2, 22.1), (-41, 11.2, 1.0, 2.4, 22.5),
                          (-61, -10.9, 1.1, 2.4, 22.3), (-44, -10.9, 1.1, 2.4, 22.3), (30.4, 6.4, 1.6, 2.2, 23.3),
                          (30.2, -11, .9, 2.2, 22.3)):
        chimney(m, x, y, 19.2, w, d, h)
    # Flagpoles: one tall staff over the portico and two short ones.
    m.beam((0, CS + .9, HIGH - .2), (0, CS + .9, 28.6), .1, "f0efea", 6 if m.detail else 4, .06)
    for x in (-28.6, 28.6):
        m.beam((x, CS + 1.1, HIGH - .2), (x, CS + 1.1, 23.6), .07, "f0efea", 5 if m.detail else 3, .05)


def build(m):
    shell(m)
    river(m)
    street(m)
    ends(m)
    attics(m)
    roofs(m)
