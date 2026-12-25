"""Arch Street Meeting House, Philadelphia, 1803-05 and 1810-11.

The front faces Arch Street on the negative Y side, so +X runs west toward
4th Street. Roof planes, eaves, porches and garden walls follow federal lidar.
"""
from math import cos, pi, sin

from art import (ashlar, brick, glass, metal, pavers, rectangle,
                 standing_seam, warm)

PLACE = dict(
    name="Arch Street Meeting House",
    at=[-75.14615319, 39.95187298],
    angle=170.7,
    group="attraction",
    view=[0.5, -4, 5, 19.05, 58, 160],
    detail=70,
    replace=[[[-26.7, -14.95], [-7.8, -14.95], [-7.8, -15.4], [8, -15.4], [8, -14.95], [27.7, -14.95],
              [27.7, 11.4], [8.2, 11.4], [8.2, 15.9], [-7.8, 15.9], [-7.8, 11.4], [-26.7, 11.4]]],
    lot=dict(ground=[-39, -36.9, 57.1, 20], surface="lawn",
             driveway=dict(path=[[.3, -24], [.3, -36.8]], width=2.9, color="8f6256")),
)

BRICK = brick("8f4a3d")
BASE = brick("874538")
WALLS = brick("8a4b3e")
CREAM = "ece0bd"
PANEL = "d9cba4"
SHADE = "cfc19b"
MARBLE = ashlar("cfcdc4")
RUBBLE = ashlar("9d968a")
ROOF = standing_seam("a7afae")
CAP = "7c8486"
DECK = "8a8077"
IRON = metal("23272a")
PIPE = "5b6266"
PAVING = pavers("8f6256")
PANE = glass("35424a")
LAMP = warm("35424a")
GLOW = warm("ffe0a6")

L, R, S, N = -26.7, 27.7, -14.95, 11.4      # main walls
PL, PR, PS = -7.8, 8.0, -15.4               # front pavilion
WL, WR, WN = -7.8, 8.2, 15.9                # rear wing
EAVE = 8.07
RIDGE = 13.42
Y0 = -6.4                                   # long ridge
XL, XR, YL, YR = -17.4, 17.6, 3.1, 1.6      # end ridges and their rear hips
TOP = 11.25                                 # both cross gables
WEST = [-10.15 + 4.12 * i for i in range(5)]
EAST = [-11.85 + 3.48 * i for i in range(7)]


def grow(l, s, r, n, d):
    return [(l - d, s - d), (r + d, s - d), (r + d, n + d), (l - d, n + d)]


def cornice(m, l, s, r, n, top):
    """A plain Quaker entablature: frieze, spreading moulding and gutter."""
    m.prism(grow(l, s, r, n, .1), top - .66, top - .36, CREAM, cap=False, bottom=True)
    m.prism(grow(l, s, r, n, .16), top - .36, top - .12, CREAM, cap=False,
            roof=grow(l, s, r, n, .42), bottom=True)
    m.prism(grow(l, s, r, n, .47), top - .12, top, CAP, bottom=True)


def sash(m, w, s, z, h, lit=False, shutters=None, width=1.06):
    w.panel(s, z - .1, width + .26, h + .22, CREAM, .05)
    w.panel(s, z, width, h, LAMP if lit else PANE, .08)
    w.panel(s, z + h / 2 - .035, width, .07, CREAM, .105)
    if m.detail:
        rows = 6 if h > 1.9 else 4
        for i in (1, 2, 3):
            w.panel(s + width * (i / 4 - .5), z, .032, h, CREAM, .1)
        for i in range(1, rows):
            if i * 2 != rows:
                w.panel(s, z + h * i / rows - .016, width, .032, CREAM, .1)
        w.box(s, z - .24, width + .42, .26, .14, CREAM)
    if shutters:
        for side in (-1, 1):
            c = s + side * (width / 2 + .4)
            if not m.detail:
                w.panel(c, z - .06, .52, h + .12, CREAM, .1)
                continue
            w.box(c, z - .06, .52, .07, h + .12, CREAM, .09)
            if shutters == "panel":
                for a, b in ((.05, .36), (.41, .55), (.6, .95)):
                    w.panel(c, z + h * a, .34, h * (b - a), PANEL, .135)
            else:
                for i in range(9):
                    w.panel(c, z + .08 + i * (h - .1) / 9, .4, .055, SHADE, .135)


def porch(m, w, s, top, steps=2, width=3.3, reach=1.6):
    """Two columns carrying a flat entablature over double doors."""
    floor = .17 * steps
    for i in range(steps):
        k = steps - 1 - i
        w.box(s, .17 * i, width - .15 + .55 * k, reach + .1 + .32 * k, .17, MARBLE,
              (reach + .1 + .32 * k) / 2)
    head = top - .72
    door = min(3.0, head - floor - .3)
    w.panel(s, floor, 2.14, door + .16, CREAM, .05)
    w.panel(s, floor + .1, 1.84, door - .1, PANEL, .08)
    w.panel(s, floor + .1, .035, door - .1, "8f8468", .1)
    if m.detail:
        for side in (-1, 1):
            for a, b in ((.06, .44), (.48, .6), (.64, .95)):
                w.panel(s + side * .47, floor + door * a, .64, door * (b - a), CREAM, .1)
        w.panel(s + .02, floor + 1.15, .3, .07, IRON, .13)
    for side in (-1, 1):
        x, y = w.xy(s + side * (width / 2 - .5), reach - .3)
        m.box(x, y, floor, .48, .48, .38, MARBLE, w.angle, bottom=False)
        m.column(x, y, floor + .38, .175, head - floor - .5, CREAM, 12 if m.detail else 6, upper=.145, cap=False)
        m.box(x, y, head - .12, .46, .46, .12, CREAM, w.angle)
    w.box(s, head, width - .56, reach, .32, CREAM, reach / 2)
    a, b = width / 2 - .28, width / 2
    lower = [w.xy(s - a, 0), w.xy(s - a, reach), w.xy(s + a, reach), w.xy(s + a, 0)]
    upper = [w.xy(s - b, 0), w.xy(s - b, reach + .28), w.xy(s + b, reach + .28), w.xy(s + b, 0)]
    m.prism(lower, head + .32, top - .06, CREAM, roof=upper)
    m.prism(upper, top - .06, top, CAP)
    w.box(s, head - .06, .42, .24, .06, GLOW, reach / 2)
    x, y = w.xy(s, reach / 2 + .2)
    m.light(x, y, 1.6, 3.4, "ffce8c")


def gable(m, y, back, side, l, r, wall):
    """A shallow gable end with a deep raking cornice. side is its Y direction."""
    x = (l + r) / 2
    e = y + side * .47
    a, b = l - .47, r + .47
    def face(points, tint):
        m.quad(*(points if side < 0 else points[::-1]), tint)
    tri = [(l, y, EAVE - .02), (r, y, EAVE - .02), (x, y, TOP - .2)]
    m.tri(*(tri if side < 0 else tri[::-1]), BRICK)
    for p, sign in ((a, 1), (b, -1)):
        order = lambda *q: q if sign > 0 else q[::-1]
        face(order((p, e, EAVE - .28), (x, e, TOP - .28), (x, e, TOP - .07), (p, e, EAVE - .07)), CREAM)
        face(order((p, e, EAVE - .07), (x, e, TOP - .07), (x, e, TOP), (p, e, EAVE)), CAP)
        i = y + side * .16
        face(order((p, i, EAVE - .62), (x, i, TOP - .62), (x, i, TOP - .28), (p, i, EAVE - .28)), CREAM)
        # The soffit, seen from the ground.
        face(order((p, i, EAVE - .28), (x, i, TOP - .28), (x, e, TOP - .28), (p, e, EAVE - .28)), SHADE)
        slope = [(p, e, EAVE), (x, e, TOP), (x, back, TOP), (p, back, EAVE)]
        if sign * side > 0:
            slope = slope[::-1]
        m.quad(*slope[::-1], ROOF)


def roofs(m):
    l, r, s, n = -26.65, 27.4, -14.55, 11.25
    z = EAVE + .02
    a, b = (XL, Y0, RIDGE), (XR, Y0, RIDGE)
    c, d = (XL, YL, RIDGE), (XR, YR, RIDGE)
    m.quad((l, s, z), (r, s, z), b, a, ROOF)
    m.quad((l, n, z), (l, s, z), a, c, ROOF)
    m.quad((r, s, z), (r, n, z), d, b, ROOF)
    m.quad(b, a, (XL, 1.8, 8.15), (XR, 1.8, 8.15), ROOF)
    # Inner slopes of the two rooms fall to flat gutters beside the rear wing.
    m.quad(c, a, (-8, Y0, 8.25), (-8, n, 8.25), ROOF)
    m.tri((-8, n, z), (l, n, z), c, ROOF)
    m.quad(b, d, (8.3, n, 8.25), (8.3, Y0, 8.25), ROOF)
    m.tri((r, n, z), (8.3, n, z), d, ROOF)
    for x, w, h in ((-7.5, 3.1, 8.8), (7.85, 1.7, 8.5)):
        m.box(x, 6.45, h - .5, w, 10.4, .5, DECK, bottom=False)
    if m.detail:
        for p, q in ((a, b), (a, c), (b, d), ((l, s, z), a), ((r, s, z), b), ((l, n, z), c), ((r, n, z), d),
                     ((.1, -15.85, TOP), (.1, -9.8, TOP)), ((.2, -3.1, TOP), (.2, 16.35, TOP))):
            m.beam(p, q, .06, CAP, 4)


def rooftop(m):
    # Louvred ventilators over the East and West rooms.
    for x, y in ((-17.0, -1.55), (17.7, -2.25)):
        m.box(x, y, 12.6, 2.15, 2.15, 2.5, CREAM, top=False, bottom=False)
        m.prism(rectangle(x, y, 2.3, 2.3), 15.05, 15.45, CREAM, cap=False, roof=rectangle(x, y, 3.0, 3.0), bottom=True)
        m.prism(rectangle(x, y, 3.05, 3.05), 15.45, 15.78, CAP, roof=rectangle(x, y, 2.4, 2.4), bottom=True)
        ring = rectangle(x, y, 2.15, 2.15)
        for w in m.walls(ring):
            for s in (.6, 1.55):
                w.panel(s, 13.55, .72, 1.35, SHADE, .04)
                if m.detail:
                    for i in range(6):
                        w.panel(s, 13.66 + i * .21, .64, .07, "a99d7b", .06)
    for x, y, top in ((-7.7, -3.55, 14.87), (7.9, -3.9, 15.04)):
        m.box(x, y, 10.8, 1.0, 1.25, top - 11, BRICK, top=False, bottom=False)
        m.box(x, y, top - .2, 1.18, 1.43, .2, MARBLE)
    for x, y, top in ((-2.4, -5.1, 13.75), (2.0, -5.1, 13.95)):
        m.column(x, y, 12, .3, top - 12.2, CAP, 8, cap=False)
        m.column(x, y, top - .2, .42, .2, CAP, 8, upper=.2)
    # Low triangular vents on the rear slopes, then the condensers in the gutter.
    for x, y, h in ((-16.7, 10.0, 10.5), (17.7, 9.9, 10.55)):
        k = .42
        m.quad((x - k, y, h - 1.7), (x - k, y, h), (x + k, y, h), (x + k, y, h - 1.7), SHADE)
        m.quad((x - k, y, h), (x - k, y - 2.3, h + .1), (x + k, y - 2.3, h + .1), (x + k, y, h), CAP)
        m.tri((x - k, y, h - 1.7), (x - k, y - 2.3, h + .1), (x - k, y, h), CAP)
        m.tri((x + k, y, h - 1.7), (x + k, y, h), (x + k, y - 2.3, h + .1), CAP)
    for i in range(4):
        y = 3.6 + 1.45 * i
        m.box(-8.1, y, 8.8, .95, 1.0, 1.0, "b9bdba", bottom=False)
        if m.detail:
            m.column(-8.1, y, 9.8, .36, .03, IRON, 10)


def facades(m):
    # The whole brick shell. Each visible wall has one face.
    south = m.wall((L, S), (R, S))
    pav = m.wall((PL, PS), (PR, PS))
    west = m.wall((R, S), (R, N))
    east = m.wall((L, N), (L, S))
    m.prism([(L, S), (R, S), (R, N), (L, N)], 0, EAVE - .4, BRICK, cap=False)
    m.prism([(PL, S), (PL, PS), (PR, PS), (PR, S)], 0, EAVE - .4, BRICK, cap=False)
    m.prism([(WR, N), (WR, WN), (WL, WN), (WL, N)], 0, EAVE - .4, BRICK, cap=False)
    # A projecting brick water table over a stone course.
    m.prism(grow(L, S, R, N, .06), .28, 1.42, BASE, cap="7c4236")
    m.prism(grow(L, S, R, N, .1), 0, .28, RUBBLE)
    m.prism([(PL - .06, S), (PL - .06, PS - .06), (PR + .06, PS - .06), (PR + .06, S)], .55, 1.42, BASE, cap="7c4236")
    m.prism([(PL - .1, S), (PL - .1, PS - .1), (PR + .1, PS - .1), (PR + .1, S)], 0, .55, RUBBLE)
    cornice(m, L, S, R, N, EAVE)
    cornice(m, PL, PS, PR, -13, EAVE + .02)

    lit_low, lit_up = {1, 8}, {3, 6}
    for k, c in enumerate((-17.2, 17.7)):
        for i in range(5):
            x = c + 3.62 * (i - 2)
            n = 5 * k + i
            if i != 2:
                sash(m, south, x - L, 2.3, 2.25, n in lit_low, "panel")
            sash(m, south, x - L, 5.72, 1.5, n in lit_up)
        porch(m, south, (-17.0, 17.5)[k] - L, 4.52, 3 if k == 0 else 2)
    for i, x in enumerate((-4.6, .1, 4.8)):
        if i != 1:
            sash(m, pav, x - PL, 2.35, 2.25, i == 2, "panel")
        sash(m, pav, x - PL, 5.72, 1.5, i == 0)
    porch(m, pav, .1 - PL, 4.55, 4)
    # The 1804 date stone stays blank.
    pav.panel(.1 - PL, 9.45, 1.15, .42, MARBLE, .05)
    for i, y in enumerate(WEST):
        if i not in (0, 4):
            sash(m, west, y - S, 2.3, 2.25, i == 2, "panel")
        sash(m, west, y - S, 5.72, 1.5, i == 3, "louvre")
    for i, y in enumerate(EAST):
        if i not in (1, 5):
            sash(m, east, N - y, 2.3, 2.25, i == 4, "panel")
        sash(m, east, N - y, 5.72, 1.5, i in (0, 5), "louvre")
    for y in (WEST[0], WEST[4]):
        porch(m, west, y - S, 3.95)
    for y in (EAST[1], EAST[5]):
        porch(m, east, N - y, 4.5)

    # Rear openings are an estimate. The 1968-69 wing gets plain windows.
    rear = m.wall((R, N), (L, N))
    for k, c in enumerate((17.9, -17.2)):
        for i in range(4):
            x = c + 4.3 * (1.5 - i)
            sash(m, rear, R - x, 2.3, 2.25, k == 0 and i == 1)
            sash(m, rear, R - x, 5.72, 1.5, k == 1 and i == 2)
    wing = m.wall((WR, WN), (WL, WN))
    for i in range(5):
        for z, h in ((2.3, 1.7), (5.4, 1.5)):
            sash(m, wing, wing.length * (i + .5) / 5, z, h, (i, z) in ((1, 5.4), (3, 5.4), (3, 2.3)))

    # Cellar windows, their marble heads and the dark downspouts.
    for w, spots in ((south, (4.3, 14.9, 38.8, 49.5)), (pav, (3.2, 12.6)), (west, (5, 21)), (east, (9.4,))):
        for s in spots:
            w.panel(s, .12, 1.0, .55, IRON, .12)
            w.box(s, .67, 1.2, .2, .2, MARBLE, .08)
    if m.detail:
        for w, spots in ((south, (.45, 18.55, 36.05, 53.95)), (west, (.45, 25.9)), (east, (8.6, 17.9, 25.9))):
            for s in spots:
                m.beam(w.pt(s, .3, .16), w.pt(s, 7.45, .16), .065, PIPE, 5)
    # The sloping cellar doors on both long sides.
    for x, y, side in ((R, 1.2, 1), (L, .1, -1)):
        q = [(x, y - 1, .95), (x + side * 1.7, y - 1, .15), (x + side * 1.7, y + 1, .15), (x, y + 1, .95)]
        m.quad(*(q if side > 0 else q[::-1]), "36483f")
        for t in (-1, 1):
            p = [(x, y + t, 0), (x + side * 1.7, y + t, 0), (x + side * 1.7, y + t, .15), (x, y + t, .95)]
            m.quad(*(p if t * side < 0 else p[::-1]), BASE)


def run(m, a, b, za, zb, thick=.42):
    """A straight brick garden wall whose coping follows the measured slope."""
    (x, y), (u, v) = a, b
    along = abs(u - x) > abs(v - y)
    def strip(t, low, high, tint, top):
        ox, oy = (0, t / 2) if along else (t / 2, 0)
        p = [(x - ox, y - oy), (u - ox, v - oy), (u + ox, v + oy), (x + ox, y + oy)]
        if not along:
            p = [p[0], p[3], p[2], p[1]]
        h = [za if min(abs(q[0] - x) + abs(q[1] - y), 9) < .6 else zb for q in p]
        for i in range(4):
            j = (i + 1) % 4
            m.quad((*p[i], low(h[i])), (*p[j], low(h[j])), (*p[j], high(h[j])), (*p[i], high(h[i])), tint)
        m.quad(*[(*q, high(k)) for q, k in zip(p, h)], top)
    strip(thick, lambda h: 0, lambda h: h - .2, WALLS, WALLS)
    strip(thick + .24, lambda h: h - .2, lambda h: h, "6e4a40", "6e4a40")


def pier(m, x, y, top, w=.95):
    m.box(x, y, 0, w, w, top - .3, WALLS, top=False, bottom=False)
    m.box(x, y, 0, w + .14, w + .14, .5, WALLS, bottom=False)
    m.prism(rectangle(x, y, w + .3, w + .3), top - .3, top - .1, "4b3d38", cap=False)
    m.prism(rectangle(x, y, w + .3, w + .3), top - .1, top + .1, "4b3d38", roof=rectangle(x, y, .1, .1))


def gate(m, x, half, y, side, h=1.9):
    """An open iron leaf, folded back into the garden."""
    e = x + side * half
    d = half * .95
    for z in (.2, h - .35):
        m.box(e, y + .5 + d / 2, z, .05, d, .06, IRON)
    n = 8 if m.detail else 3
    for i in range(n):
        m.box(e, y + .5 + d * (i + .5) / n, .1, .035, .035, h - .1, IRON, bottom=False)


def grounds(m):
    # Herringbone brick around the house, with walks to the two gates.
    z = .1
    m.cap([(-31, -23), (-1.15, -23), (1.75, -23), (32.5, -23), (32.5, 18), (-31, 18)], z, PAVING)
    m.quad((-1.15, -36.7, z), (1.75, -36.7, z), (1.75, -23, z), (-1.15, -23, z), PAVING)
    m.quad((38, -36.7, z), (40.4, -36.7, z), (40.4, -27, z), (38, -27, z), PAVING)
    m.quad((38, -27, z), (40.4, -27, z), (32.5, -17, z), (32.5, -20.2, z), PAVING)
    bed = [(9 + 5.4 * cos(pi * i / 8), -22 + 2.4 * sin(pi * i / 8)) for i in range(16)]
    m.prism(bed, .08, .22, "b3aa9c", cap="58723f")
    if m.detail:
        for i in range(14):
            a = 2.4 * i
            r = .25 + .6 * ((i * 37) % 10) / 10
            x, y = 9 + 5 * r * cos(a), -22 + 2 * r * sin(a)
            m.ellipsoid(x, y, .46, .55, .5, .4, ("5f7d42", "6f8d4a", "9a6b5e")[i % 3], 6, 3)

    # The garden wall along Arch Street and 4th Street, open at both gates.
    y, h = -36.05, lambda x: 1.82 - .0088 * x
    for a, b in ((-38.7, -2), (2.6, 37.4), (41, 56.3)):
        run(m, (a, y), (b, y), h(a), h(b))
    for x in (-1.65, 2.25):
        pier(m, x, y, 2.45, .9)
    for x in (37.5, 40.9):
        pier(m, x, y, 2.15, .9)
    pier(m, 56.3, y, 1.65, .8)
    run(m, (56.3, -35.7), (56.3, 16), 1.36, .85)
    pier(m, 56.3, 16.3, 1.45, .8)
    for x, half in ((.3, 1.45), (39.2, 1.2)):
        for side in (-1, 1):
            gate(m, x, half, y, side)

    # Gas-style lanterns in front of the pavilion.
    for x in (-5.3, 5.5):
        q = -21.8 if x < 0 else -18.6
        m.column(x, q, 0, .19, .9, IRON, 8, upper=.12, cap=False)
        m.column(x, q, .9, .075, 1.75, IRON, 6, upper=.055, cap=False)
        m.prism(rectangle(x, q, .2, .2), 2.65, 3.1, GLOW, cap=False, roof=rectangle(x, q, .42, .42))
        m.prism(rectangle(x, q, .5, .5), 3.1, 3.38, IRON, roof=rectangle(x, q, .1, .1))
        m.light(x, q, 2.9, 6, "ffbf78")

    # Measured heights and positions. Trees that would hide the front are left out.
    for x, q, height, kind in ((47.5, -31.5, 23, "sycamore"), (-33.5, -8.5, 23.4, "sycamore"),
                               (46, 10.5, 7.3, "dogwood")):
        m.tree(x, q, 0, height, kind)


def build(m):
    facades(m)
    gable(m, PS, -9.6, -1, PL, PR, True)
    gable(m, WN, -3.2, 1, WL, WR, True)
    roofs(m)
    rooftop(m)
    grounds(m)
