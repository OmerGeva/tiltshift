"""The Hazelton Hotel, 118 Yorkville Avenue, Toronto. Nine storeys, 2008.

Yorkville Avenue is on the negative Y side, Hazelton Avenue on positive X.
Tier outlines and heights follow the City of Toronto 3D Massing. A red brick
street front with a round corner stands before a pale stone podium. The
residences step back above it.
"""
from math import cos, hypot, pi, sin

from art import brick, circle, edges, glass, leaf, metal, turf, warm

PLACE = dict(
    name="The Hazelton Hotel",
    at=[-79.3936473, 43.6708812],
    angle=16.09,
    group="attraction",
    view=[1, -2, 14, 18.75, 60, -48],
    detail=60,
    replace=[[[-33.24, -14.13], [-26.24, -14.13], [-25.33, -16.95], [27.5, -16.4], [30.6, -16.4],
              [32.6, -14.4], [33.2, -8], [33.2, 12.45], [31, 17.03], [-33.24, 17.03]]],
    lot=dict(ground=[[-34.2, -15.2], [-26.4, -18], [28, -18], [34.2, -15.8],
                     [37.2, -9.5], [37.2, 15.4], [32, 18], [-34.2, 18]], surface="plaza"),
)

BRICK = brick("a8553f")
STONE = "d8d1c3"
PALE = "dfd9cc"
TRIM = "ebe5d8"
PIER = "e6e0d4"
DECK = "cfcac0"
IRON = metal("2b2d2f")
BRONZE = glass("33383b")
BRONZE_LIT = warm("33383b")
TEAL = glass("52737c")
TEAL_LIT = warm("52737c")
FRAME = "9db0b0"
DARK = "2a2928"
GREEN = turf("72884a")
HEDGE = leaf("4f7038")
MAPLE = leaf("7d3230")

FLOORS = [14.6, 18.2, 21.8, 25.4]          # residences above the podium
SOUTH, NORTH = -14.0, 13.87
BAYS = [(-25.33, -20.53), (-16.04, -5.9), (-1.52, 8.7), (13.06, 23.27)]
CORNER = (29.1, -12.8)                     # centre of the round corner


def inset(ring, d):
    """Move each edge of a counterclockwise ring inwards."""
    out = []
    n = len(ring)
    for i in range(n):
        (ax, ay), (bx, by), (cx, cy) = ring[i - 1], ring[i], ring[(i + 1) % n]
        l1, l2 = hypot(bx - ax, by - ay), hypot(cx - bx, cy - by)
        n1, n2 = (-(by - ay) / l1, (bx - ax) / l1), (-(cy - by) / l2, (cx - bx) / l2)
        k = d / (1 + n1[0] * n2[0] + n1[1] * n2[1])
        out.append((bx + k * (n1[0] + n2[0]), by + k * (n1[1] + n2[1])))
    return out


def terrace(m, ring, z, deck, top, wall, floor=DECK, thick=.35, rail=0):
    """Walls up to a parapet, with the roof deck sunk behind it."""
    inner = inset(ring, thick)
    m.prism(ring, z, top, wall, cap=False)
    m.cap(inner, deck, floor)
    for (a, b), (c, d) in zip(edges(ring), edges(inner)):
        m.quad((*a, top), (*b, top), (*d, top), (*c, top), TRIM)
        m.quad((*d, deck), (*c, deck), (*c, top), (*d, top), PALE)
    if rail:
        railing(m, inset(ring, thick / 2), top, rail, True)


def railing(m, path, z, h, loop=False):
    pts = path + path[:1] if loop else path
    for a, b in zip(pts, pts[1:]):
        m.wire((*a, z + h), (*b, z + h), .035, IRON)
        if m.detail:
            m.wire((*a, z), (*a, z + h), .03, IRON)
            if h > .6:
                m.wire((*a, z + h * .5), (*b, z + h * .5), .02, IRON)


def occupied(face, floor, bay):
    """The same scattered rooms at both detail levels."""
    return (face * 37 + floor * 53 + bay * 29 + floor * bay * 7) % 19 in (2, 7, 11, 15)


def pane(m, w, s, z, width, h, on, teal=True, out=.05, rows=1):
    tint = (TEAL_LIT if on else TEAL) if teal else (BRONZE_LIT if on else BRONZE)
    w.panel(s, z, width, h, tint, out)
    if m.detail:
        bar = FRAME if teal else DARK
        w.panel(s, z, .09, h, bar, out + .04)
        for i in range(1, rows + 1):
            w.panel(s, z + h * i / (rows + 1) + (.35 if rows == 1 else 0), width, .08, bar, out + .045)


def balcony(m, a, b, floors, depth=1.55):
    """A solid stone balcony with a sloping underside and an iron rail."""
    w = m.wall(a, b)
    for f in floors:
        z = FLOORS[f]
        p = [w.xy(.25), w.xy(w.length - .25), w.xy(w.length - .25, depth), w.xy(.25, depth)]
        low = [w.pt(.25, z - .75), w.pt(w.length - .25, z - .75)]
        A, B, C, D = [(*q, z + .32) for q in p]
        c, d = (*p[2], z - .2), (*p[3], z - .2)
        m.quad(D, C, B, A, PALE)
        m.quad(d, c, C, D, PALE)
        m.quad(low[1], c, d, low[0], "c2bbae")
        m.quad(low[0], d, D, A, PALE)
        m.quad(c, low[1], B, C, PALE)
        railing(m, [p[0], p[3], p[2], p[1]], z + .32, .8)


def shrub(m, x, y, z, r, h, tint=HEDGE):
    if m.detail:
        m.ellipsoid(x, y, z, r, r, h, tint, 6, 4)
    else:
        m.column(x, y, z, r * .8, h * .85, tint, 5, upper=r * .5)


def residences(m):
    # Walls step in and out by about 0.6 m. Balconies hang in the set-back bays.
    step = 4.875
    south = [(-26.95, SOUTH)]
    hung = []
    for i in (1, 4, 7):
        x0, x1 = -26.95 + step * i, -26.95 + step * (i + 1)
        south += [(x0, SOUTH), (x0, SOUTH + .6), (x1, SOUTH + .6), (x1, SOUTH)]
        hung.append(((x0, SOUTH + .6), (x1, SOUTH + .6), (1, 2, 3)))
    south.append((21.75, SOUTH))
    east = [(21.75, -12.58), (22.23, -12.58), (22.23, -7.16), (21.68, -7.16), (21.68, -2.87),
            (22.2, -2.87), (22.2, 2.55), (21.53, 2.55), (21.53, 6.87), (22.1, 6.87),
            (22.1, 11.9), (21.7, 11.9), (21.7, 15.04)]
    north = [(12.96, 15.04), (12.96, NORTH)]
    for x1, x0 in ((8.45, 3.63), (-1.19, -6.07), (-10.99, -15.77), (-20.7, -25.47)):
        north += [(x1, NORTH), (x1, 14.5), (x0, 14.5), (x0, NORTH)]
    west = [(-26.53, NORTH), (-26.53, 11.76), (-27.5, 11.76), (-27.5, 7.02), (-26.54, 7.02), (-26.54, 2.21),
            (-27.43, 2.21), (-27.43, -2.68), (-26.61, -2.68), (-26.61, -7.26), (-27.62, -7.26),
            (-27.62, -12.78), (-26.95, -12.78)]
    ring = south + east + north + west
    terrace(m, ring, 14.4, 29.05, 30.0, PALE, rail=.45)
    ns, ne, nn = len(south), len(east), len(north)

    def part(i, j, floors, face):
        for k in range(i, j):
            a, b = ring[k], ring[(k + 1) % len(ring)]
            if hypot(b[0] - a[0], b[1] - a[1]) > 3:
                upper_edge(m, a, b, floors, face + k)
    part(0, ns - 1, (0, 1, 2, 3), 0)
    part(ns, ns + ne - 2, (2, 3), 3)
    part(ns + ne - 1, ns + ne, (2, 3), 5)
    part(ns + ne, len(ring), (0, 1, 2, 3), 7)

    lower = [(20.5, SOUTH + .05), (26.53, SOUTH + .05), (26.53, -12.67), (27.22, -12.67), (27.22, -7.18), (26.55, -7.18),
             (26.55, -2.97), (27.22, -2.97), (27.22, 2.51), (26.58, 2.51), (26.58, 6.73),
             (27.23, 6.73), (27.23, 12.29), (26.57, 12.29), (26.57, 16.92), (17.83, 16.92), (17.83, 14.5), (20.5, 14.5)]
    terrace(m, lower, 14.4, 21.6, 22.5, PALE, rail=.4)
    upper_edge(m, (21.75, SOUTH + .05), (26.53, SOUTH + .05), (0, 1), 2)
    for k, (a, b) in enumerate(list(edges(lower))[2:15]):
        if hypot(b[0] - a[0], b[1] - a[1]) > 3:
            upper_edge(m, a, b, (0, 1), 11 + k)

    for a, b, floors in hung:
        balcony(m, a, b, floors)
    for y1, y0 in ((7.02, 2.21), (-2.68, -7.26)):
        balcony(m, (-26.57, y1), (-26.57, y0), (1, 2, 3))
    for x1, x0 in ((3.63, -1.19), (-6.07, -10.99), (-15.77, -20.7)):
        balcony(m, (x1, NORTH), (x0, NORTH), (1, 2, 3), 1.3)
    for y0, y1 in ((-7.16, -2.87), (2.55, 6.87)):
        balcony(m, (21.6, y0), (21.6, y1), (3,), 1.3)
        balcony(m, (26.56, y0), (26.56, y1), (1,), 1.3)


def upper_edge(m, a, b, floors, face):
    w = m.wall(a, b)
    n = max(1, round(w.length / 2.44))
    step = w.length / n
    top = FLOORS[floors[-1]] + 3.6
    for f in floors:
        z = FLOORS[f]
        for i in range(n):
            pane(m, w, step * (i + .5), z + .35, step - .72, 2.75, occupied(face, f, i))
        if m.detail:
            w.panel(w.length / 2, z - .2, w.length, .14, TRIM, .04)
    if m.detail:
        for i in range(n + 1):
            s = min(max(step * i, .18), w.length - .18)
            w.box(s, FLOORS[floors[0]], .36, .32, top - FLOORS[floors[0]], PIER)


def rooftop(m):
    # Ninth floor, then two shallow steps of the mechanical level.
    nine = [(-24.63, -7.56), (15.24, -7.56), (15.24, 11.95), (-24.63, 11.95)]
    terrace(m, nine, 29.05, 33.85, 34.4, PALE, thick=.5)
    for k, (a, b) in enumerate(edges(nine)):
        w = m.wall(a, b)
        n = round(w.length / 3.3)
        for i in range(n):
            pane(m, w, w.length * (i + .5) / n, 29.45, 2.3, 2.9, (i * 5 + k * 3) % 11 in (1, 6))
        if m.detail:
            w.box(w.length / 2, 33.0, w.length + .5, .5, .22, TRIM)
    for x0, y0, x1, y1 in ((-22.4, -5.9, 0, -5.2), (1, -5.9, 13, -5.2), (-22.4, -5.2, -18.6, 9.9),
                           (-18.6, 7.5, .3, 9.9), (1.6, 7.5, 13, 9.9)):
        m.quad((x0, y0, 33.95), (x1, y0, 33.95), (x1, y1, 33.95), (x0, y1, 33.95), GREEN)
    m.prism([(-18.52, -5.13), (12.65, -5.13), (12.65, 7.48), (-18.52, 7.48)], 33.85, 37.6, PALE, cap=TRIM)
    crown = [(-17.73, -4.33), (11.87, -4.33), (11.87, 6.58), (-17.73, 6.58)]
    terrace(m, crown, 37.6, 38.35, 39.0, PALE, thick=.7)
    m.quad((-16.8, -3.4, 38.42), (7.2, -3.4, 38.42), (7.2, 5.65, 38.42), (-16.8, 5.65, 38.42), GREEN)
    m.box(7.6, 1.12, 38.35, .35, 9.4, .55, TRIM, bottom=False)
    for y in (-1.6, 3.9):
        m.box(9.5, y, 38.35, 2.7, 2.9, .45, "8d9294", bottom=False)
        m.column(9.5, y, 38.8, 1.1, .18, IRON, 12 if m.detail else 6, cap="4a4f52")
        if m.detail:
            m.column(9.5, y, 38.98, .28, .06, "b9bdbd", 6)
    if m.detail:
        m.box(9.5, 1.1, 38.35, 2.3, 1.6, .4, "b4b6b3", bottom=False)
        for x, y, r in ((-14.6, 2.7, .3), (-7.5, 1.7, .25), (-8.4, -1.9, .32), (-7.6, -1.3, .32),
                        (-3.4, 1.4, .4), (-4.2, -2.0, .25), (3.1, 3.8, .3), (4.9, -.4, .35)):
            m.column(x, y, 38.42, r, .5, "d5d6d2", 6)

    # Terrace furniture on the eighth-floor roof, and the dark stair cover.
    m.box(18.7, -1.0, 29.05, 2.7, 5.2, 1.9, metal("4a4d50"), bottom=False)
    m.box(24.6, 8.6, 21.6, 1.3, 4.6, 1.3, metal("4a4d50"), bottom=False)
    m.box(-9.2, -11.2, 29.05, 3.0, 2.0, 1.5, metal("6a6d6e"), bottom=False)
    for x, y, w, d in ((-20.5, -12.9, 4.4, .8), (-3.0, -12.9, 4.6, .8), (6.0, -12.9, 4.4, .8), (17.5, 13.5, 4.2, .9)):
        m.box(x, y, 29.05, w, d, .7, TRIM, bottom=False)
        m.box(x, y, 29.75, w - .2, d - .1, .75, HEDGE, bottom=False)
    if m.detail:
        for x, y in ((-14, -10.5), (1.5, -11.3), (10.5, -11), (18.6, -11), (18.7, 6.6), (-25.6, 4)):
            m.box(x, y, 29.05, 1.7, 1.0, .45, "b9b2a5", bottom=False)


def brick_bay(m, a, b, depth, top, cols, face, sides=(True, True)):
    """A three-storey brick front with stone bands and dark bronze windows."""
    w = m.wall(a, b)
    ring = [w.xy(0, 0), w.xy(w.length, 0), w.xy(w.length, -depth), w.xy(0, -depth)]
    m.prism(ring, 0, top, BRICK, cap=False)
    m.cap(ring, top - .75, DECK)
    w.box(w.length / 2, top - .45, w.length + .3, .5, .45, TRIM, out=.02)
    for s in (.12, w.length - .12):
        x, y = w.xy(s, -depth / 2)
        m.box(x, y, top - .45, .4, depth, .45, TRIM, w.angle)
    railing(m, [w.xy(.1), w.xy(w.length - .1)], top, .5)
    w.panel(w.length / 2, 4.15, w.length, .38, TRIM, .06)
    step = w.length / cols
    for i in range(cols):
        s = step * (i + .5)
        width = 2.5
        w.panel(s, .1, step - 1.9, 3.75, BRONZE_LIT if (face + i) % 3 else BRONZE, .06)
        if m.detail:
            w.panel(s, 2.9, step - 1.9, .12, DARK, .1)
            w.panel(s, .1, .12, 3.75, DARK, .1)
        for f, z in enumerate((5.0, 8.65)):
            pane(m, w, s, z, width, 2.45, occupied(face, f + 5, i), False, .06, 2)
            if m.detail:
                w.box(s, z + 2.45, width + .5, .22, .3, TRIM)
                w.box(s, z - .24, width + .5, .26, .24, TRIM)
    if m.detail:
        # Banded brick piers stand between the street openings.
        for i in range(cols + 1):
            s = min(max(step * i, .5), w.length - .5)
            wide = 1.0 if i in (0, cols) else 1.9
            w.panel(s, 0, wide, .95, "b8b1a4", .05)
            for z in (1.35, 2.75):
                w.panel(s, z, wide, .22, TRIM, .05)
        for i in range(cols * 4 + 1):
            s = .5 + (w.length - 1) * i / (cols * 4)
            for z in (8.0, 11.7):
                w.panel(s, z, .26, .26, TRIM, .045)
        # Brick returns carry one narrow window on each upper floor.
        for on, p, q in ((sides[0], ring[3], ring[0]), (sides[1], ring[1], ring[2])):
            if on:
                r = m.wall(p, q)
                r.panel(r.length / 2, 4.15, r.length, .38, TRIM, .04)
                for z in (5.0, 8.65):
                    r.panel(r.length / 2, z, r.length * .5, 2.45, BRONZE, .04)


def corner(m):
    """Round brick tower at Hazelton Avenue with a stone drum on top."""
    x, y = CORNER
    n = 32 if m.detail else 16
    m.column(x, y, 0, 3.9, 12.45, BRICK, n, cap=False)
    m.column(x, y, 4.15, 3.96, .38, TRIM, n)
    m.column(x, y, 12.45, 4.12, .4, TRIM, n)
    m.column(x, y, 12.85, 3.55, 2.55, PALE, n, cap=DECK)
    m.column(x, y, 15.12, 3.72, .3, TRIM, n)
    railing(m, circle(x, y, 3.95, n // 2), 12.85, .6, True)
    railing(m, circle(x, y, 3.55, n // 2), 15.42, .85, True)

    def facet(a, z, width, h, tint, r):
        # Two flat panes follow the curve.
        half = width / 2 / r
        for p, q in ((a - half, a), (a, a + half)):
            m.quad((x + r * cos(p), y + r * sin(p), z), (x + r * cos(q), y + r * sin(q), z),
                   (x + r * cos(q), y + r * sin(q), z + h), (x + r * cos(p), y + r * sin(p), z + h), tint)

    for i in range(5):
        a = -pi / 4 + (i - 2) * .66
        for f, z in enumerate((5.0, 8.65)):
            facet(a, z, 1.5, 2.6, BRONZE_LIT if occupied(4, f + 1, i) else BRONZE, 4.0)
            if m.detail:
                facet(a, z + 2.6, 1.9, .28, TRIM, 4.08)
                facet(a, z - .26, 1.9, .24, TRIM, 4.1)
                facet(a, z, .1, 2.6, DARK, 4.05)
                facet(a, z + 1.55, 1.5, .08, DARK, 4.06)
        facet(a, .1, 1.9, 3.7, BRONZE_LIT if i in (1, 2, 4) else BRONZE, 4.0)
        facet(a, 13.05, 1.25, 1.85, TEAL_LIT if i == 3 else TEAL, 3.66)
        if m.detail:
            facet(a, 13.05, .1, 1.85, FRAME, 3.7)
            for z in (8.0, 11.75):
                for d in (-.33, 0, .33):
                    facet(a + d, z, .24, .24, TRIM, 3.96)
    # Plain dark awning over the corner entrance.
    p = [(-pi / 4 + d) for d in (-.42, -.14, .14, .42)]
    for a, b in zip(p, p[1:]):
        m.quad((x + 5.1 * cos(a), y + 5.1 * sin(a), 2.75), (x + 5.1 * cos(b), y + 5.1 * sin(b), 2.75),
               (x + 3.98 * cos(b), y + 3.98 * sin(b), 3.75), (x + 3.98 * cos(a), y + 3.98 * sin(a), 3.75), "26282b")
    for dx, dy, r, h, tint in ((.9, -1.6, 1.0, 2.3, MAPLE), (2.0, .6, 1.0, 2.5, MAPLE), (-1.4, -1.9, .9, 1.7, HEDGE),
                               (.3, 1.9, .9, 1.9, HEDGE)):
        shrub(m, x + dx, y + dy, 15.42, r, h, tint)


def podium(m):
    ring = [(-33.24, -14.13), (-26.24, -14.13), (-26.24, -14.95), (29.1, -14.95), (31.0, -12.8), (31.0, 17.03),
            (17.83, 17.03), (17.83, 13.8), (-26.0, 13.8), (-26.0, 14.35), (-33.24, 14.35)]
    terrace(m, ring, 0, 14.4, 15.4, STONE, rail=.35)
    # Low service strip along the rear lane.
    m.prism([(-26.18, 13.8), (17.9, 13.8), (17.9, 17.03), (-26.18, 17.03)], 0, 7.0, STONE, cap=DECK)
    w = m.wall((17.83, 17.03), (-26.18, 17.03))
    for i in range(8):
        w.panel(3 + i * 5.4, .1, 3.4 if i % 3 else 4.2, 3.6, "6b6c6b" if i % 3 else "4d5051", .05)
        w.panel(3 + i * 5.4, 4.6, 2.2, 1.5, BRONZE_LIT if i in (2, 5) else BRONZE, .05)
    for x1, x0 in ((8.45, 3.63), (-1.19, -6.07), (-10.99, -15.77), (-20.7, -25.47)):
        m.box((x1 + x0) / 2, 14.05, 7.0, x1 - x0, .9, 7.5, PALE, bottom=False, top=False)
        b = m.wall((x1, 14.5), (x0, 14.5))
        for f, z in enumerate((7.7, 11.2)):
            for i in range(2):
                pane(m, b, b.length * (i + .5) / 2, z, 1.6, 2.5, occupied(9, f, i + int(x1)))
    # Stone wall in the gaps, and fourth-floor doors behind the brick roofs.
    w = m.wall((-26.24, -14.95), (29.1, -14.95))
    for i, (a, b) in enumerate(((-20.53, -16.04), (-5.9, -1.52), (8.7, 13.06))):
        s = (a + b) / 2 + 26.24
        for f, z in enumerate((5.0, 8.65)):
            pane(m, w, s, z, 2.4, 2.6, occupied(14, f, i), False, .05, 2)
        w.panel(s, .1, 3.2, 3.8, BRONZE_LIT, .05)
        w.panel(s, 12.1, 2.2, 1.9, TEAL_LIT if i == 1 else TEAL, .05)
    for i, (a, b) in enumerate(BAYS):
        n = 2 if b - a < 6 else 4
        for j in range(n):
            pane(m, w, a + 26.24 + (b - a) * (j + .5) / n, 12.05, 1.5, 2.1, occupied(15 + i, 4, j))
    w = m.wall((31.0, -8.9), (31.0, 17.03))
    for j in range(7):
        pane(m, w, 2.2 + 3.1 * j, 12.05, 1.5, 2.1, occupied(6, 4, j))
    for z in (5.0, 8.65):
        pane(m, w, 23.7, z, 1.8, 2.5, z > 6, False, .05, 2)
    if m.detail:
        for a, b in (((-26.24, -14.95), (28, -14.95)), ((31.0, -9.5), (31.0, 17.03)), ((-33.24, 14.35), (-33.24, -14.13)),
                     ((-33.24, -14.13), (-26.24, -14.13))):
            v = m.wall(a, b)
            v.box(v.length / 2, 14.55, v.length, .2, .2, TRIM)
            v.panel(v.length / 2, 11.75, v.length, .09, "bdb5a6", .03)

    # Carriage arch and curved bay window at the west end.
    w = m.wall((-33.24, -14.13), (-26.24, -14.13))
    n = 12 if m.detail else 8
    w.arch(3.7, 0, 5.0, 4.45, TRIM, .04, n)
    w.arch(3.7, 0, 4.4, 4.15, "3b3734", .08, n)
    w.panel(3.7, .1, 2.6, 2.6, warm("6a5642"), .11)
    bow = [(-31.65, -14.1), (-31.2, -14.65), (-30.3, -15.0), (-28.8, -15.0), (-27.9, -14.65), (-27.45, -14.1)]
    m.prism(bow, 5.5, 5.85, TRIM, bottom=True)
    m.prism(bow, 5.85, 11.0, glass("48605c"), cap=False)
    m.prism(bow, 11.0, 11.3, TRIM)
    if m.detail:
        for a, b in zip(bow, bow[1:]):
            v = m.wall(a, b)
            for s in ((0, v.length / 2) if v.length > 1 else (0,)):
                v.panel(s + .04, 5.85, .08, 5.15, "2f3a38", .03)
            v.panel(v.length / 2, 8.3, v.length, .14, "2f3a38", .035)


def street(m):
    for i, (a, b) in enumerate(BAYS):
        brick_bay(m, (a, -16.95), (b, -16.95), 2.1, 12.8, 1 if b - a < 6 else 2, 16 + i)
    brick_bay(m, (33.2, -8.0), (33.2, 12.45), 2.25, 12.3, 4, 24)
    corner(m)
    # Blank canopy at the hotel door, and the slatted cover over the east patio.
    m.box(-13.6, -17.45, 3.45, 5.4, .95, .4, "2a2b2d")
    m.quad((-16.2, -17.85, 3.44), (-16.2, -17.05, 3.44), (-11.0, -17.05, 3.44), (-11.0, -17.85, 3.44), warm("f0d6a4"))
    m.light(-13.6, -17.6, 2.9, 5, "ffc987")
    m.light(34.6, -13.5, 2.6, 5, "ffc987")
    x0, x1, y0, y1 = 33.3, 36.8, -8.6, 14.8
    m.box((x0 + x1) / 2, (y0 + y1) / 2, 3.2, x1 - x0, y1 - y0, .12, "77756f" if m.detail else "aeaba4")
    if m.detail:
        n = 34
        for i in range(n):
            y = y0 + (y1 - y0) * (i + .5) / n
            m.quad((x0, y - .19, 3.36), (x1, y - .19, 3.36), (x1, y + .19, 3.36), (x0, y + .19, 3.36), "e9e6de")
        for i in range(6):
            m.box(x1 - .12, y0 + .1 + (y1 - y0 - .2) * i / 5, 0, .13, .13, 3.2, IRON, bottom=False, top=False)
    for i in range(3):
        m.light(35.2, -4 + 7 * i, 2.7, 4.2, "ffc27c")


def planting(m):
    # Greenery on the podium roof and the lower east terrace.
    for x, y, w, d in ((-32.5, -9.5, .7, 7.5), (-32.5, 8.5, .7, 7), (30.1, 6.5, .9, 8.0), (30.1, -4.0, .9, 6.5)):
        m.box(x, y, 14.4, w, d, 1.9, HEDGE, bottom=False)
    for x, y, r, h in ((29.0, 1.6, 1.1, 2.6), (29.1, 12.6, .9, 2.1), (28.9, -6.8, 1.1, 2.7)):
        shrub(m, x, y, 14.4, r, h)
    for x, y, r, h in ((25.6, -10.4, .9, 2.0), (25.5, 1.0, .8, 1.8), (18.9, 15.9, .9, 2.2)):
        shrub(m, x, y, 21.6, r, h)


def build(m):
    podium(m)
    street(m)
    residences(m)
    rooftop(m)
    planting(m)
