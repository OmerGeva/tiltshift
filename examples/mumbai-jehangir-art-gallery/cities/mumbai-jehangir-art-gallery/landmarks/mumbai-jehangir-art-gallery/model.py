"""Jehangir Art Gallery, Kala Ghoda, 1952. Durga Bajpai with G. M. Bhuta.

A curved entrance block at the street corner joins a taller auditorium on the
north to an eleven-bay gallery wing on the south. The origin is the lobby.
"""
from math import cos, hypot, pi, radians, sin, sqrt, tau

from art import (ashlar, brass, edges, glass, masonry, metal, pavers, scale,
                 standing_seam, warm)

# Entrance block: an arc seen from the street, u to the right, n outward.
AXIS, R, HALF = radians(170), 20.0, 12.31
APEX = (-16.0, 0.0)
D = (cos(AXIS), sin(AXIS))
T = (-D[1], D[0])


def plan(u, n):
    return (APEX[0] + u * T[0] + n * D[0], APEX[1] + u * T[1] + n * D[1])


def bow(u):
    return sqrt(R * R - u * u) - R


# Auditorium: a long oval running north-east from the corner, with its gentle
# street curve just behind the entrance front. A vertex sits at each pilaster
# and one between.
OX, OY, OA, OB, TURN = 4.4, 10.1, 15.0, 9.0, radians(38)
BAYS = 16


def oval(out=0.0):
    fine = []
    for i in range(1441):
        c, s = cos(tau * i / 1440), sin(tau * i / 1440)
        fine.append((OA * abs(c) ** .84 * (1 if c > 0 else -1), OB * abs(s) ** .84 * (1 if s > 0 else -1)))
    run = [0.0]
    for a, b in zip(fine, fine[1:]):
        run.append(run[-1] + hypot(b[0] - a[0], b[1] - a[1]))
    ring, j = [], 0
    for i in range(BAYS * 2):
        while run[j] < run[-1] * i / (BAYS * 2):
            j += 1
        x, y = fine[j]
        a, b = fine[(j - 6) % 1440], fine[(j + 6) % 1440]
        g = hypot(b[0] - a[0], b[1] - a[1])
        x, y = x + out * (b[1] - a[1]) / g, y - out * (b[0] - a[0]) / g
        ring.append((OX + x * cos(TURN) - y * sin(TURN), OY + x * sin(TURN) + y * cos(TURN)))
    return ring


# Gallery wing: 11 bays, 40 m by 9 m inside.
BAY, NB = 3.7, 11
NORTH = -12.86
SOUTH = NORTH - BAY * NB
FIN, WEST, EAST, PORCH = -13.65, -12.35, -2.75, .15

ARC = [plan(R * sin(a), R * cos(a) - R) for a in
       [radians(-38 + 76 * i / 16) for i in range(17)]]
# Union of the three parts at ground level, then a one metre plaza margin.
OUTLINE = [
    [0.17, -12.88], [7.52, -12.87], [7.52, 1.22], [10.08, 3.09], [13.69, 6.26], [15.32, 8.13],
    [16.67, 10.15], [17.64, 12.41], [18.00, 14.87], [17.50, 17.28], [16.24, 19.35], [14.50, 21.10],
    [12.28, 22.15], [9.79, 22.39], [7.37, 21.98], [5.08, 21.15], [2.86, 20.01], [0.77, 18.65],
    [-3.08, 15.64], [-4.89, 13.94], [-6.52, 12.07], [-7.48, 10.62], [-9.70, 11.41], [-11.97, 8.99],
    [-13.81, 6.23], [-15.18, 3.21], [-16.02, 0.00], [-16.32, -3.30], [-16.08, -6.61], [-15.29, -9.82],
    [-14.70, -11.37], [-13.98, -12.87], [-13.67, -12.88], [-13.67, -53.57], [0.17, -53.56],
]
GROUND = [
    [-14.50, -53.91], [-13.67, -54.48], [0.50, -54.41], [1.07, -53.58], [1.07, -13.78], [7.59, -13.78],
    [8.27, -13.37], [8.42, 0.73], [14.35, 5.65], [17.43, 9.67], [18.47, 12.07], [18.90, 14.90],
    [18.34, 17.61], [16.95, 19.90], [15.08, 21.79], [12.52, 23.02], [9.80, 23.29], [4.69, 21.96],
    [0.27, 19.40], [-3.66, 16.32], [-7.84, 11.71], [-9.56, 12.30], [-10.26, 12.11], [-14.19, 7.35],
    [-17.00, 7.76], [-19.60, -6.92], [-16.81, -7.52], [-16.14, -10.13], [-14.63, -13.49],
]

PLACE = dict(
    name="Jehangir Art Gallery",
    at=[72.831703, 18.9274559],
    angle=0,
    group="attraction",
    view=[-5, -11, 4, 19.35, 58, 115],
    detail=60,
    replace=[OUTLINE],
    lot=dict(ground=GROUND, surface="plaza"),
)

CREAM = ashlar("e6dcc8")
REVEAL = ashlar("cdb893")
MALAD = ashlar("c0a985")
RAISED = "d6c4a2"
SUNK = "9c8663"
WHITE = "eee8db"
SHELL = "f2eee4"
SOFFIT = "dcd6ca"
COPING = "8d877b"
RED = masonry("a5614a")
TREAD = "c98a72"
NOSE = "eadfce"
TERRACE = pavers("cfc4b0")
ROOF = "b9b3a7"
SHEET = standing_seam("9da19d")
IRON = metal("35332f")
RAIL = metal("8b8a83")
YELLOW = "e3b43c"
WOOD = "5a3426"
PLATE = brass("c79a44")
PANE = glass("34414a")
LAMP = warm("4a4438")
GLOW = warm("e8c587")

EAVE = 12.6
STRING = 8.75
TOP = 9.3
FLOOR = .96
DECK = 8.45
JAMB, DOOR, BACK = 5.0, 2.6, -4.2        # recess half widths and depth


def lip(t, f, under=False):
    """The folded shell. t runs across, f from the door out to the free edge."""
    half = 2.75 + f * 4.5
    u = half * (2 * t - 1)
    z = 4.42 + .95 * f + (.14 + .30 * f) * cos(tau * 5 * t)
    return u, BACK + f * 6.4, z - (.24 if under else 0)


def shell_at(u, n, under=False):
    f = (n - BACK) / 6.4
    half = 2.75 + f * 4.5
    return lip((u / half + 1) / 2, f, under)[2]


def canopy(m):
    n = 50 if m.detail else 30
    rows = (0, .32, .66, 1) if m.detail else (0, .66, 1)

    def p(t, f, under=False):
        u, d, z = lip(t, f, under)
        return (*plan(u, d), z)
    for f, g in zip(rows, rows[1:]):
        for i in range(n):
            a, b = i / n, (i + 1) / n
            m.quad(p(a, g), p(b, g), p(b, f), p(a, f), SHELL)
            m.quad(p(a, f, True), p(b, f, True), p(b, g, True), p(a, g, True), SOFFIT)
        m.quad(p(0, f, True), p(0, g, True), p(0, g), p(0, f), SHELL)
        m.quad(p(1, g, True), p(1, f, True), p(1, f), p(1, g), SHELL)
    for i in range(n):
        a, b = i / n, (i + 1) / n
        m.quad(p(a, 1, True), p(b, 1, True), p(b, 1), p(a, 1), SHELL)
    if m.detail:
        for t in (.1, .3, .5, .7, .9):       # weathered joints at the valleys
            u, d, z = lip(t, 1)
            m.box(*plan(u, d - .02), z - .25, .1, .2, .26, COPING, AXIS)
    for t in (.2, .4, .6, .8):               # floodlights standing on the crests
        u, d, z = lip(t, .8)
        m.box(*plan(u, d), z, .42, .75, .42, IRON, AXIS)


def entrance(m):
    def pt(u, z, out=0):
        return (*plan(u, bow(u) + out), z)

    def strip(u, v, z, w, tint, out=0):
        m.quad(pt(u, z, out), pt(v, z, out), pt(v, w, out), pt(u, w, out), tint)

    side = [JAMB + (HALF - JAMB) * i / 5 for i in range(6)]
    for a, b in zip(side, side[1:]):
        strip(a, b, 0, TOP, CREAM)
        strip(-b, -a, 0, TOP, CREAM)
    k, wide, sill = 7 if m.detail else 5, JAMB / 2, 5.7
    for i in range(4):                       # the wall sits on the folded shell
        a, b = wide * (i - 2), wide * (i - 1)
        strip(a, b, sill, TOP, CREAM)
        na, nb = bow(a), bow(b)
        for h in range(k):
            f, g = h / k, (h + 1) / k
            u, v, n, o = a + (b - a) * f, a + (b - a) * g, na + (nb - na) * f, na + (nb - na) * g
            m.quad((*plan(u, n), shell_at(u, n)), (*plan(v, o), shell_at(v, o)),
                   (*plan(v, o), sill), (*plan(u, n), sill), CREAM)
    # Parapet inner face and coping.
    for a, b in zip(ARC, ARC[1:]):
        c = [(p[0] + .35 * (3.7 - p[0]) / R, p[1] + .35 * (-3.47 - p[1]) / R) for p in (a, b)]
        o = [(p[0] - .06 * (3.7 - p[0]) / R, p[1] - .06 * (-3.47 - p[1]) / R) for p in (a, b)]
        m.quad((*o[0], TOP), (*o[1], TOP), (*o[1], TOP + .14), (*o[0], TOP + .14), COPING)
        m.quad((*o[0], TOP + .14), (*o[1], TOP + .14), (*c[1], TOP + .14), (*c[0], TOP + .14), COPING)
        m.quad((*c[1], DECK), (*c[0], DECK), (*c[0], TOP + .14), (*c[1], TOP + .14), WHITE)

    # Recess: splayed stone sides, a red marble wall, the glazed doors.
    outer = bow(JAMB)
    z0, z1 = shell_at(JAMB, outer), 4.6

    def q(u, n, z):
        return (*plan(u, n), z)
    m.quad(q(-JAMB, outer, 0), q(-DOOR, BACK, 0), q(-DOOR, BACK, z1), q(-JAMB, outer, z0), REVEAL)
    m.quad(q(DOOR, BACK, 0), q(JAMB, outer, 0), q(JAMB, outer, z0), q(DOOR, BACK, z1), REVEAL)
    back = m.wall(plan(-DOOR, BACK), plan(DOOR, BACK))
    mid = back.length / 2
    back.panel(mid, FLOOR, back.length, z1 - FLOOR, RED, 0)
    back.panel(mid, FLOOR, 3.0, 2.45, IRON, .04)
    for i, s in enumerate((-1.02, 0, 1.02)):
        back.panel(mid + s, FLOOR + .06, .9, 2.3, GLOW if i == 1 else LAMP, .08)
    back.box(mid, FLOOR + 2.58, 3.0, .1, .42, PLATE, .06)      # blank plate
    left = m.wall(plan(-JAMB, outer), plan(-DOOR, BACK))
    right = m.wall(plan(DOOR, BACK), plan(JAMB, outer))
    left.box(left.length * .52, 1.55, 3.0, .16, 2.3, WOOD, .09)
    for i in range(4):
        left.panel(left.length * .52 - 1.08 + .72 * i, 1.68, .6, 2.04, LAMP if i in (1, 2) else PANE, .2)
    right.box(right.length * .55, 2.0, 1.7, .08, 1.9, WHITE, .05)   # blank board

    def across(n):                           # half width of the recess at depth n
        return DOOR + (JAMB - DOOR) * (n - BACK) / (outer - BACK)
    for i in range(6):
        z, n = FLOOR - .16 * i, -2.75 + .35 * i
        n0 = BACK if i == 0 else n - .35
        a, b = across(n0) - .01, across(min(n, outer)) - .01
        m.quad(q(-b, n, z), q(b, n, z), q(a, n0, z), q(-a, n0, z), TREAD)
        m.quad(q(-b, n, z - .16), q(b, n, z - .16), q(b, n, z), q(-b, n, z), TREAD)
        if m.detail:
            m.quad(q(-b, n + .012, z - .05), q(b, n + .012, z - .05), q(b, n + .012, z), q(-b, n + .012, z), NOSE)
    if m.detail:
        m.beam(q(across(-2.9) - .18, -2.9, FLOOR + .95), q(across(-.8) - .18, -.8, .95), .035, IRON, 4)

    # Two grilled windows, and the string course below the blank name band.
    for u in (-7.35, 7.35):
        w = m.wall(plan(u - .62, bow(u - .62)), plan(u + .62, bow(u + .62)))
        w.panel(w.length / 2, 2.98, 1.3, 2.3, COPING, .04)
        w.panel(w.length / 2, 3.05, 1.14, 2.16, LAMP if u > 0 else PANE, .07)
        if m.detail:
            for i in range(1, 4):
                w.panel(w.length * i / 4, 3.05, .04, 2.16, IRON, .1)
            for i in range(1, 6):
                w.panel(w.length / 2, 3.05 + .36 * i, 1.14, .04, IRON, .105)
    if m.detail:
        seam = [plan(u, bow(u) + .03) for u in [HALF * (i / 12 - 1) for i in range(25)]]
        for a, b in zip(seam, seam[1:]):
            m.wall(a, b).panel(hypot(b[0] - a[0], b[1] - a[1]) / 2, 7.95, hypot(b[0] - a[0], b[1] - a[1]), .05, SUNK, 0)

    # Curved stone bench to the left of the steps.
    us = [-11.4 + 7.0 * i / 8 for i in range(9)]
    front = [plan(u, bow(u) + 1.45 * min(1, sqrt(max(0, (-4.3 - u) / 2.2)))) for u in us]
    inner = [plan(u, bow(u) - (.02 if u < -JAMB else .3)) for u in us]
    m.prism(front + inner[::-1], 0, .92, WHITE, NOSE)


def terrace(m):
    deck = [(x + .2 * (3.7 - x) / R, y + .2 * (-3.47 - y) / R) for x, y in ARC]
    ring = deck + [(FIN, NORTH), (7.5, NORTH), (7.5, 3.0), (-3.0, 9.0)]
    m.cap(ring, DECK, TERRACE)
    corner = ARC[-1]
    for a, b in ((corner, (7.5, NORTH)), ((7.5, NORTH), (7.5, 3.0)), ((-3.0, 9.0), ARC[0])):
        w = m.wall(a, b)
        w.panel(w.length / 2, 0, w.length, TOP, CREAM, 0)
        m.beam((*a, TOP), (*b, TOP), .16, COPING, 4)
        m.quad((*b, DECK), (*a, DECK), (*a, TOP), (*b, TOP), WHITE)
    east = m.wall((7.5, NORTH), (7.5, 3.0))
    for i in range(4):
        east.panel(2.2 + 3.1 * i, 1.4, 1.5, 2.2, LAMP if i == 2 else PANE, .05)
        east.panel(2.2 + 3.1 * i, 5.4, 1.5, 1.5, PANE, .05)
    # Lobby lantern, the stair cover and the steps to the terrace gallery.
    m.column(-6.0, -3.4, DECK, 1.5, .75, YELLOW, 20, cap=False)
    m.column(-6.0, -3.4, DECK + .75, 1.75, .16, NOSE, 20)
    m.box(4.4, -4.1, DECK + 2.75, 4.4, 5.2, .16, SHEET)
    for x, y in ((2.4, -6.5), (6.4, -6.5)):
        m.box(x, y, DECK, .12, .12, 2.75, IRON, top=False, bottom=False)
    for i in range(4):
        m.box(4.4, -3.0 + .35 * i, DECK, 2.2, .35, .16 * (i + 1), NOSE, bottom=False)
    if m.detail:
        for x in (3.3, 5.5):
            m.rail([(x, -3.3, DECK + .95), (x, -1.7, DECK + 1.6)], .035, YELLOW, 4)
            for y in (-3.3, -2.5):
                m.beam((x, y, DECK), (x, y, DECK + .95 + (y + 3.3) * .4), .03, YELLOW, 4)
    # Fence above the parapet.
    k = 16 if m.detail else 8
    posts = [plan(.985 * R * sin(a), .985 * R * cos(a) - R) for a in
             [radians(-37 + 74 * i / k) for i in range(k + 1)]]
    for x, y in posts:
        m.beam((x, y, DECK), (x, y, TOP + 1.05), .035, RAIL, 4 if m.detail else 3)
    for z in ((TOP + .55, TOP + 1.05) if m.detail else (TOP + 1.05,)):
        for a, b in zip(posts, posts[1:]):
            m.beam((*a, z), (*b, z), .025, RAIL, 3)


def auditorium(m):
    ring = oval()
    m.prism(ring, 0, EAVE, MALAD, cap=False)
    m.prism(oval(out=.12), 0, .85, REVEAL, NOSE)
    m.prism(oval(out=.14), EAVE - .55, EAVE, WHITE, cap=False)
    m.prism(oval(out=.10), STRING - .12, STRING + .12, WHITE, WHITE, bottom=True)
    # Low corrugated metal roof on steel trusses.
    eave = oval(out=.55)
    m.cap(eave[::-1], EAVE, COPING)
    m.prism(eave, EAVE, EAVE + .12, SHEET, cap=False)
    m.prism(eave, EAVE + .12, EAVE + 1.45, SHEET, SHEET, roof=scale(eave, .22, OX, OY))
    count = len(ring)
    for i in range(BAYS):
        j = 2 * i
        x, y = ring[j]
        a, b = ring[j - 1], ring[(j + 1) % count]
        turn = hypot(b[0] - a[0], b[1] - a[1])
        dx, dy = (b[0] - a[0]) / turn, (b[1] - a[1]) / turn
        w = m.wall((x - dx * .4, y - dy * .4), (x + dx * .4, y + dy * .4))
        w.box(.4, 0, .8, .7, EAVE - .1, CREAM, .1, False)
        # Raised stone patterns face the street, alternating bay by bay.
        if i > 7:
            continue
        p0, p1, p2 = ring[j], ring[j + 1], ring[(j + 2) % count]
        one, two = m.wall(p0, p1), m.wall(p1, p2)
        span = one.length + two.length

        def pt(s, z, out):
            return one.pt(s, z, out) if s <= one.length else two.pt(s - one.length, z, out)

        def bar(s, z, e, y, wide, tint, out):
            cuts = [(s, z)]
            if (s - one.length) * (e - one.length) < 0:
                cuts.append((one.length, z + (y - z) * (one.length - s) / (e - s)))
            cuts.append((e, y))
            for (g, h), (c, d) in zip(cuts, cuts[1:]):
                m.quad(pt(g, h, out), pt(c, d, out), pt(c, d + wide, out), pt(g, h + wide, out), tint)
        lo, hi, l, r = 1.0, STRING - .25, .52, span - .52
        c = one.length
        if i % 2:
            sizes = (1, .62, .26) if m.detail else (1, .5)
            half = (hi - lo) / 4
            for mid in (lo + half, lo + 3 * half):
                for k in sizes:
                    g, h = (c - l) * k, half * k * .93
                    for s, z, e, y in ((c - g, mid, c, mid - h), (c, mid - h, c + g, mid),
                                       (c - g, mid, c, mid + h - .3), (c, mid + h - .3, c + g, mid)):
                        bar(s, z, e, y, .26, RAISED, .09)
                        if m.detail:
                            bar(s, z - .13, e, y - .13, .13, SUNK, .06)
        else:
            step = .95 if m.detail else 1.9
            rise = (r - l) * .95
            z = lo - rise + step
            while z < hi - .3:
                s0, z0, s1, z1 = l, z + rise, r, z
                if z1 < lo:
                    s1, z1 = l + (z0 - lo) * (r - l) / rise, lo
                if z0 > hi - .26:
                    s0, z0 = l + (z0 - hi + .26) * (r - l) / rise, hi - .26
                if s1 - s0 > .3:
                    bar(s0, z0, s1, z1, .26, RAISED, .09)
                    if m.detail:
                        bar(s0, z0 - .13, s1, z1 - .13, .13, SUNK, .06)
                z += step


def wing(m):
    cy = (NORTH + SOUTH) / 2
    long = NORTH - SOUTH

    west = m.wall((WEST, NORTH), (WEST, SOUTH))
    south = m.wall((WEST, SOUTH), (EAST, SOUTH))
    east = m.wall((EAST, SOUTH), (EAST, NORTH))
    west.panel(long / 2, 0, long, 6.6, MALAD, 0)
    west.panel(long / 2, 6.6, long, 1.95, WHITE, 0)
    south.panel(south.length / 2, 0, south.length, 8.55, CREAM, 0)
    east.panel(long / 2, 0, long, 8.55, CREAM, 0)
    # Roof slab, deep beam and the fins that carry it.
    m.box((WEST + EAST) / 2, cy, 8.55, EAST - WEST + 1.1, long, .28, WHITE, top=ROOF)
    m.box((FIN - .1 + WEST) / 2, cy, 6.55, WEST - FIN + .1, long, .42, WHITE)
    m.box((FIN + WEST) / 2, cy, 0, WEST - FIN, long, .9, REVEAL, top=NOSE, bottom=False)
    for i in range(NB + 1):
        y = NORTH - .14 - (long - .28) * i / NB
        m.box((FIN + WEST) / 2, y, .9, WEST - FIN, .28, 5.65, CREAM, top=False, bottom=False)
    for i in range(NB):
        s = BAY * (i + .5)
        # Dark glazing between a stone screen's raised courses.
        west.panel(s, 4.55, 2.5, 1.55, LAMP if i in (2, 6, 7) else PANE, .05)
        if m.detail:
            for k in (-.42, .42):
                west.panel(s + k, 4.55, .07, 1.55, WHITE, .08)
            for k in range(3):
                bar = 1.35 + k * 1.0
                west.panel(s, bar, 2.5, .3, RAISED, .06)
        for c in (-.92, .92):
            lit = (i, c > 0) in ((1, True), (4, False), (8, True))
            if m.detail:
                for z in (7.22, 7.85):
                    west.panel(s + c - .36, z, .5, .46, LAMP if lit else PANE, .04)
                    west.panel(s + c + .36, z, .5, .46, PANE, .04)
            else:
                west.panel(s + c - .36, 7.22, .5, 1.09, LAMP if lit else PANE, .04)
                west.panel(s + c + .36, 7.22, .5, 1.09, PANE, .04)
        east.panel(s, 5.6, 2.3, 1.5, LAMP if i in (3, 9) else PANE, .05)
        # Garden verandah on the museum side.
        east.panel(s, .5, 2.7, 2.5, LAMP if i in (5, 6, 9) else PANE, .05)
        m.box(PORCH - .15, SOUTH + BAY * (i + 1) - .15, 0, .26, .26, 3.3, CREAM, top=False, bottom=False)
    m.box(PORCH - .15, SOUTH + .15, 0, .26, .26, 3.3, CREAM, top=False, bottom=False)
    m.box((EAST + PORCH) / 2, cy, 3.3, PORCH - EAST, long, .24, WHITE, top=ROOF)
    m.box((EAST + PORCH) / 2, cy, 0, PORCH - EAST, long, .3, REVEAL, top=NOSE, bottom=False)
    # Roof rail and the plant over the last bay.
    x0, x1, y0, y1 = WEST - .3, EAST + .3, SOUTH + .3, NORTH - .1
    path = [(x0, y1), (x0, y0), (x1, y0), (x1, y1)]
    for z in ((9.35, 9.8) if m.detail else (9.8,)):
        m.rail([(*p, z) for p in path], .028, RAIL, 3)
    k = 22 if m.detail else 11
    for i in range(k + 1):
        y = y1 + (y0 - y1) * i / k
        for x in (x0, x1):
            m.beam((x, y, 8.83), (x, y, 9.8), .028, RAIL, 3)
    for x in (-9.6, -6.0):
        m.box(x, SOUTH + 2.1, 8.83, 2.3, 1.7, 1.3, RAIL, bottom=False)
        m.column(x, SOUTH + 2.1, 10.13, .6, .1, IRON, 12)
    m.box(-7.6, SOUTH + 5.6, 8.83, 3.2, 2.2, .55, WHITE, bottom=False)


def build(m):
    auditorium(m)
    entrance(m)
    canopy(m)
    terrace(m)
    wing(m)
    for u in (-.7, .7):
        m.light(*plan(u, BACK + .8), 4.0, 6, "ffc47a", True)
    m.light(*plan(0, 1.4), 1.2, 9, "ffbf84")
