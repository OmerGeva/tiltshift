"""KOMO Plaza West, the 2003 building at Fourth Avenue North and Denny Way.

Denny Way is on the negative Y side and Fourth Avenue North on the negative X
side. Wall lines, terraces and roof heights follow the 2021 federal lidar.
Window sizes, curtain wall bands, canopies and storefronts are drawn by eye.
"""
from math import cos, hypot, pi, radians, sin, tau
from zlib import crc32

from art import ashlar, clear_glass, glass, metal, pavers, warm

WEST, EAST, SOUTH, NORTH = -21.4, 2.6, -31.3, 25.1
WING, OUTER, TIP = 12.2, 16.3, 29.3          # east wing, its terraces, north terraces
STEP = -12.2                                 # north wall of the east wing
E0, E1 = -27.0, -16.5                        # middle of the east terraces
N0, N1 = -16.5, -1.8                         # middle of the north terraces
F2, F3, F4, F5, F6, DECK, RIM = 5.0, 9.05, 13.1, 17.2, 21.3, 25.2, 26.3

CORNER = [(-18.9, -22.3), (-18.5, -24.2), (-17.5, -26.0), (-15.8, -27.4), (-14.0, -28.2), (-12.2, -28.6)]
DRUM = [(7.2, STEP), (6.9, -10.0), (6.4, -7.5), (5.8, -5.0), (5.3, -3.3)]
EBAY = [(20.8, E0), (20.7, -24.0), (20.3, -20.4), (19.7, E1)]
NBAY = [(N1, 33.8), (-5.0, 33.7), (-9.0, 33.2), (-13.0, 32.3), (N0, 31.1)]
WBAY = [(-23.95, 14.8), (-23.85, 12.6), (-23.45, 10.3), (-22.9, 8.2), (-22.2, 6.2)]
WBAY2 = [(x, y - 18.5) for x, y in WBAY]

OUTLINE = ([(OUTER, SOUTH), (OUTER, E0)] + EBAY + [(OUTER, E1), (OUTER, STEP)] + DRUM +
           [(EAST, -3.3), (EAST, TIP), (N1, TIP)] + NBAY + [(N0, TIP), (WEST, TIP), (WEST, 14.8)] + WBAY +
           [(WEST, 6.2), (WEST, -3.7)] + WBAY2 + [(WEST, -12.3), (WEST, -22.3)] + CORNER + [(-12.2, SOUTH)])

PLACE = dict(
    name="KOMO Plaza West",
    at=[-122.3485, 47.61895],
    angle=-0.5,
    group="attraction",
    view=[-1, -3, 11, 18.95, 62, -42],
    detail=110,
    replace=[[list(p) for p in OUTLINE]],
)

WHITE = "e4e6e2"
SHADE = "c3c8c5"
SEAM = "bcc2c0"
GRANITE = ashlar("b7b3ab")
BLACK = metal("2b2e30")
PLINTH = "35383a"
PANE = glass("294842")
ROOM = warm("294842")
SHOP = glass("2a3335")
SHOPLIT = warm("3a3f3b")
GREEN = glass("4c8a7d")
VISION = glass("2f665c")
VROOM = warm("2f665c")
FRAME = "e9ecea"
AWNING = glass("7fb0a4")
RAILING = clear_glass("a9cdc4")
GRAVEL = "8b867d"
TILE = pavers("a29e95")
STEEL = metal("a7adad")
UNIT = metal("8f9797")
DISH = "e8e8e2"


def occupied(*key):
    return crc32(repr(key).encode()) % 100 < 21


def quad(w, pts, tint):
    w.model.quad(*[w.pt(*p) for p in pts], tint)


def punched(m, name, a, b, z0, z1, floors, centers, width, sill=.95, height=2.45, depth=.5,
            wall=WHITE, panes=(PANE, ROOM), shop=False):
    """A panelled wall with real window reveals. The face is laid as bands and piers."""
    w = m.wall(a, b)
    if not m.detail:                           # flat panes in the same places
        w.panel(w.length / 2, z0, w.length, z1 - z0, wall, 0)
        for f in floors:
            for c in centers:
                w.panel(c, f + sill, width, height, panes[occupied(name, f, round(c, 1))], .04)
        return w
    at = z0
    for f in floors:
        lo, hi = f + sill, f + sill + height
        w.panel(w.length / 2, at, w.length, lo - at, wall, 0)
        s = 0
        for c in list(centers) + [None]:
            e = w.length if c is None else c - width / 2
            w.panel((s + e) / 2, lo, e - s, hi - lo, wall, 0)
            if c is None:
                break
            s = c + width / 2
            on = occupied(name, f, round(c, 1))
            w.panel(c, lo, width, height, panes[on], -depth)
            quad(w, [(e, lo, -depth), (e, hi, -depth), (e, hi, 0), (e, lo, 0)], SHADE)
            quad(w, [(s, lo, 0), (s, hi, 0), (s, hi, -depth), (s, lo, -depth)], SHADE)
            quad(w, [(e, lo, -depth), (e, lo, 0), (s, lo, 0), (s, lo, -depth)], wall)
            quad(w, [(s, hi, -depth), (s, hi, 0), (e, hi, 0), (e, hi, -depth)], SHADE)
            if shop:
                w.panel(c, hi - .75, width, .1, BLACK, .04 - depth)
                for t in (-width / 6, width / 6):
                    w.panel(c + t, lo, .09, height, BLACK, .04 - depth)
            else:
                w.panel(c, lo + .55, width, .08, FRAME, .04 - depth)
                w.panel(c, hi - .62, width, .1, FRAME, .04 - depth)
        at = hi
    w.panel(w.length / 2, at, w.length, z1 - at, wall, 0)
    if not shop:
        for f in floors:
            w.panel(w.length / 2, f + .12, w.length, .045, SEAM, .015)
    return w


def spread(length, n):
    return [length * (i + .5) / n for i in range(n)]


def curtain_wall(m, name, path, floors, top):
    """Green glass with white horizontal bands, one tall vision row on each floor."""
    for k, (a, b) in enumerate(zip(path, path[1:])):
        w = m.wall(a, b)
        n = max(1, round(w.length / 1.5))
        for i, f in enumerate(floors):
            end = floors[i + 1] if i + 1 < len(floors) else top
            w.panel(w.length / 2, f, w.length, 1.5, GREEN, 0)
            w.panel(w.length / 2, f + 3.1, w.length, end - f - 3.1, GREEN, 0)
            step = w.length / n
            on = [occupied(name, k, i, j) for j in range(n)]
            j = 0
            while j < n:                       # merge equal neighbours into one pane
                e = j
                while e < n and on[e] == on[j]:
                    e += 1
                w.panel(step * (j + e) / 2, f + 1.5, step * (e - j), 1.6, VROOM if on[j] else VISION, 0)
                j = e
            for z in (f, f + .75, f + 1.5, f + 3.1) if m.detail else (f, f + 1.5):
                w.panel(w.length / 2, z - .07, w.length, .15, FRAME, .06)
        if m.detail:
            for j in range(n):
                w.panel(w.length * j / n, floors[0], .06, top - floors[0], "3a5a54", .03)
        w.panel(w.length / 2, top - .2, w.length, .3, FRAME, .07)


def rail(m, path, z):
    for a, b in zip(path, path[1:]):
        w = m.wall(a, b)
        w.box(w.length / 2, z, w.length, .05, .95, RAILING, -.15, top=False if m.detail else FRAME)
        if not m.detail:
            continue
        w.box(w.length / 2, z + .95, w.length, .1, .09, FRAME, -.15)
        if m.detail:
            n = max(1, round(w.length / 2.4))
            for i in range(n + 1):
                w.box(min(max(w.length * i / n, .08), w.length - .08), z, .09, .09, .95, FRAME, -.15)


def awning(m, w, s, z, width, depth=1.5):
    """A sloped glass sunshade over a terrace window."""
    p = [(s - width / 2, z, .05), (s + width / 2, z, .05), (s + width / 2, z + .35, depth), (s - width / 2, z + .35, depth)]
    quad(w, p[::-1], AWNING)
    quad(w, p, AWNING)
    if m.detail:
        for e in (s - width / 2, s + width / 2):
            m.beam(w.pt(e, z + .02, .05), w.pt(e, z + .37, depth), .05, FRAME, 4)
        m.beam(w.pt(s - width / 2, z + .37, depth), w.pt(s + width / 2, z + .37, depth), .05, FRAME, 4)


def canopy(m, w, a, b, z=4.0, depth=1.55, tint=AWNING):
    """Steel and glass street canopy."""
    s, n = (a + b) / 2, b - a
    w.box(s, z, n, depth, .13, BLACK, depth / 2)
    quad(w, [(b - .1, z + .15, .1), (a + .1, z + .15, .1), (a + .1, z + .15, depth - .12), (b - .1, z + .15, depth - .12)][::-1], tint)
    if m.detail:
        k = max(2, round(n / 1.3))
        for i in range(k + 1):
            w.box(a + .06 + (n - .12) * i / k, z + .13, .1, depth, .12, BLACK, depth / 2)


def street(m):
    """Granite piers, black plinth and shopfronts, all round the ground floor."""
    ring = OUTLINE
    for k, (a, b) in enumerate(zip(ring, ring[1:] + ring[:1])):
        w = m.wall(a, b)
        flat = w.length
        if a in DRUM and b in DRUM:
            w.panel(flat / 2, 0, flat, 3.7, SHOPLIT, -.02)
            w.panel(flat / 2, 3.7, flat, 1.3, GRANITE, 0)
            if m.detail:
                for s in (0, flat / 2):
                    w.panel(s + .05, 0, .1, 3.7, BLACK, .02)
        elif flat < 3.2:
            w.panel(flat / 2, 0, flat, 5, GRANITE, 0)
            w.panel(flat / 2, 0, flat, .75, PLINTH, .04)
            if flat > 1.7 and a[0] != b[0] and a[1] != b[1]:       # curved bays
                w.panel(flat / 2, .75, flat - .7, 2.95, SHOPLIT if k % 4 == 1 else SHOP, .04)
                if a in CORNER or b[0] > 0:
                    canopy(m, w, 0, flat, depth=1.8)
        else:
            n = max(1, round(flat / 4.7))
            c = spread(flat, n)
            width = flat / n - 1.35
            punched(m, ("street", k), a, b, 0, 5, [0], c, width, .35, 3.25, .7, GRANITE, (SHOP, SHOPLIT), True)
            for i in range(n + 1):
                lo, hi = max(0, flat * i / n - .675), min(flat, flat * i / n + .675)
                w.panel((lo + hi) / 2, 0, hi - lo, .75, PLINTH, .04)
            if flat > 5:
                for i in range(n):
                    if (i + k) % 4 != 3:
                        canopy(m, w, c[i] - flat / n / 2 + .15, c[i] + flat / n / 2 - .15)
                if m.detail:
                    for i in range(1, n):
                        w.box(flat * i / n, 4.25, .22, .25, .5, BLACK, .15)
        w.box(flat / 2, 4.72, flat, .16, .26, BLACK, .04)
    # Entrance to 100 Fourth Avenue North, under a curved glass canopy.
    for a, b in list(zip(DRUM, DRUM[1:])):
        w = m.wall(a, b)
        canopy(m, w, 0, w.length, 4.05, 2.0)
    w = m.wall(DRUM[1], DRUM[2])
    w.box(w.length / 2, 3.15, 2.5, .2, .62, BLACK, .2)       # blank sign panel
    w.panel(w.length / 2, .05, 1.9, 2.4, STEEL, .05)
    w.panel(w.length / 2, .2, 1.6, 2.1, SHOPLIT, .08)


def walls(m):
    six = [4.75 * (i + .5) for i in range(6)]
    punched(m, "s", (-12.2, SOUTH), (OUTER, SOUTH), F2, F5, [F2, F3, F4], six, 3.05)
    punched(m, "s", (-12.2, SOUTH), (WING, SOUTH), F5, RIM, [F5, F6], six[:5], 3.05)
    # East wing. Two corner blocks stop at the fifth floor, the middle at the sixth.
    for y0, y1 in ((SOUTH, E0), (E1, STEP)):
        n = y1 - y0
        punched(m, "e", (OUTER, y0), (OUTER, y1), F2, F5, [F2, F3, F4], [n / 2], n - 1.1)
        w = punched(m, "e5", (WING, y0), (WING, y1), F5, F6, [F5], [n / 2], n - 1.4, .3, 2.6, .25)
        awning(m, w, n / 2, F5 + 3.05, n - 1.0)
    punched(m, "em", (OUTER, E0), (OUTER, E1), F4, F6 + .1, [F4, F5], spread(E1 - E0, 2), 4.0)
    n = STEP - SOUTH
    w = punched(m, "e6", (WING, SOUTH), (WING, STEP), F6, RIM, [F6],
                [2.15, 6.05, 9.55, 13.05, 16.95], 2.9, .3, 2.6, .25)
    for s in (6.05, 9.55, 13.05):
        awning(m, w, s, F6 + 3.05, 3.0)
    w = m.wall((OUTER, E0), (OUTER, E1))
    for s in spread(w.length, 3):
        awning(m, w, s, F4 + 3.55, 2.9)
    for y, out in ((E0, -1), (E1, 1)):
        a, b = (WING, y), (OUTER, y)
        w = m.wall(*((a, b) if out < 0 else (b, a)))
        w.panel(w.length / 2, F5, w.length, F6 + .1 - F5, WHITE, 0)
    # North wall of the wing, beside the entrance drum.
    punched(m, "step", (OUTER, STEP), (7.2, STEP), F2, F5, [F2, F3, F4], [2.3, 6.6], 3.0)
    punched(m, "step", (WING, STEP), (7.2, STEP), F5, RIM, [F5, F6], [2.5], 3.0)
    m.quad((7.2, STEP, DECK), (EAST, STEP, DECK), (EAST, STEP, RIM), (7.2, STEP, RIM), WHITE)
    # Courtyard side.
    seven = [4.7 * (i + .5) for i in range(7)]
    punched(m, "c", (EAST, -3.3), (EAST, TIP), F2, F5, [F2, F3, F4], seven[:6] + [30.35], 3.1)
    punched(m, "c", (EAST, -3.3), (EAST, NORTH), F5, RIM, [F5, F6], seven[:6], 3.1)
    m.quad((EAST, STEP, DECK), (EAST, -3.3, DECK), (EAST, -3.3, RIM), (EAST, STEP, RIM), WHITE)
    # North end, stepped like the wing.
    for x0, x1 in ((EAST, N1), (N0, WEST)):
        n = x0 - x1
        punched(m, "n", (x0, TIP), (x1, TIP), F2, F5, [F2, F3, F4], [n / 2], n - 1.2)
        w = punched(m, "n5", (x0, NORTH), (x1, NORTH), F5, F6, [F5], [n / 2], n - 1.5, .3, 2.6, .25)
    punched(m, "nm", (N1, TIP), (N0, TIP), F4, F6 + .1, [F4, F5], spread(N1 - N0, 3), 3.7)
    w = punched(m, "n6", (EAST, NORTH), (WEST, NORTH), F6, RIM, [F6],
                [2.2, 6.9, 11.75, 16.6, 21.5], 3.1, .3, 2.6, .25)
    for s in (6.9, 11.75, 16.6):
        awning(m, w, s, F6 + 3.05, 3.4)
    w = m.wall((N1, TIP), (N0, TIP))
    for s in spread(w.length, 3):
        awning(m, w, s, F4 + 3.55, 3.4)
    for x, east in ((N1, True), (N0, False)):
        a, b = (x, NORTH), (x, TIP)
        w = m.wall(*((a, b) if east else (b, a)))
        w.panel(w.length / 2, F5, w.length, F6 + .1 - F5, WHITE, 0)
    # Fourth Avenue. Glass bays interrupt the punched windows up to the sixth floor.
    side = [2.1, 6.9, 11.8, 25.7, 30.5, 44.1, 48.9]
    punched(m, "w", (WEST, TIP), (WEST, -22.3), F2, F5, [F2, F3, F4], side, 3.1)
    off = TIP - NORTH
    punched(m, "w", (WEST, NORTH), (WEST, -22.3), F5, F6, [F5], [s - off for s in side[1:]], 3.1)
    punched(m, "w", (WEST, NORTH), (WEST, -22.3), F6, RIM, [F6],
            [s - off for s in (6.9, 11.8, 16.45, 21.05, 25.7, 30.5, 35.1, 39.6, 44.1, 48.9)], 3.1)
    for a, b in (((WEST, -22.3), CORNER[0]), (CORNER[-1], (-12.2, SOUTH))):
        w = m.wall(a, b)
        w.panel(w.length / 2, F2, w.length, RIM - F2, WHITE, 0)


def glazing(m):
    up = [F2, F3, F4, F5, F6]
    curtain_wall(m, "corner", CORNER, up, DECK)
    for a, b in zip(CORNER, CORNER[1:]):
        w = m.wall(a, b)
        w.panel(w.length / 2, DECK, w.length, RIM - DECK, WHITE, 0)
    drum = DRUM + [(EAST, -3.3)]
    curtain_wall(m, "drum", drum, up, 25.55)
    m.cap([(EAST, STEP)] + drum, 25.3, "dcdedb")
    for path, back, floors, top in (
            ([(OUTER, E0)] + EBAY + [(OUTER, E1)], "east", [F2, F3], F4 + .1),
            ([(N1, TIP)] + NBAY + [(N0, TIP)], "north", [F2, F3], F4 + .1),
            ([(WEST, 14.8)] + WBAY + [(WEST, 6.2)], "w1", up[:4], F6 + .1),
            ([(WEST, -3.7)] + WBAY2 + [(WEST, -12.3)], "w2", up[:4], F6 + .1)):
        curtain_wall(m, back, path, floors, top)
        m.cap(path, top, TILE)
        rail(m, path[1:-1] if back[0] == "w" else path, top)


def terraces(m):
    for x0, y0, x1, y1, z in ((WING, SOUTH, OUTER, E0, F5), (WING, E1, OUTER, STEP, F5), (WING, E0, OUTER, E1, F6 + .1),
                              (WEST, NORTH, N0, TIP, F5), (N1, NORTH, EAST, TIP, F5), (N0, NORTH, N1, TIP, F6 + .1)):
        m.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), TILE)
    rail(m, [(WING, SOUTH), (OUTER, SOUTH), (OUTER, E0)], F5)
    rail(m, [(OUTER, E1), (OUTER, STEP), (WING, STEP)], F5)
    rail(m, [(WING, E0), (OUTER, E0), (OUTER, E1), (WING, E1)], F6 + .1)
    rail(m, [(EAST, NORTH), (EAST, TIP), (N1, TIP)], F5)
    rail(m, [(N0, TIP), (WEST, TIP), (WEST, NORTH)], F5)
    rail(m, [(N1, NORTH), (N1, TIP), (N0, TIP), (N0, NORTH)], F6 + .1)


def inset(ring, d):
    out = []
    for p, q, r in zip(ring[-1:] + ring[:-1], ring, ring[1:] + ring[:1]):
        a = ((q[0] - p[0]), (q[1] - p[1]))
        b = ((r[0] - q[0]), (r[1] - q[1]))
        la, lb = hypot(*a), hypot(*b)
        n, k = (-a[1] / la, a[0] / la), (-b[1] / lb, b[0] / lb)
        t = d / (1 + n[0] * k[0] + n[1] * k[1])
        out.append((q[0] + (n[0] + k[0]) * t, q[1] + (n[1] + k[1]) * t))
    return out


def dish(m, x, y, z, r, heading, tilt=36):
    """A satellite antenna. Heading is clockwise from north, tilt is above the horizon."""
    h, e = radians(heading), radians(tilt)
    ax = (sin(h) * cos(e), cos(h) * cos(e), sin(e))
    u = (cos(h), -sin(h), 0)
    v = (-sin(h) * sin(e), -cos(h) * sin(e), cos(e))
    n = 16 if m.detail else 8

    def at(q, d, i):
        a = tau * i / n
        return tuple(c + q * cos(a) * s + q * sin(a) * t + d * k for c, s, t, k in zip((x, y, z), u, v, ax))

    def back(p):
        return tuple(c - .12 * k for c, k in zip(p, ax))
    rings = [(0, -.55), (r * .6, -.35), (r, 0)] if m.detail else [(0, -.55), (r, 0)]
    for (q0, d0), (q1, d1) in zip(rings, rings[1:]):
        for i in range(n):
            a, b, c, d = at(q0, d0, i), at(q1, d1, i), at(q1, d1, i + 1), at(q0, d0, i + 1)
            if q0:
                m.quad(a, b, c, d, DISH)
                m.quad(*[back(p) for p in (d, c, b, a)], STEEL)
            else:
                m.tri(a, b, c, DISH)
                m.tri(*[back(p) for p in (a, c, b)], STEEL)
    hub = at(0, -.6, 0)
    m.beam((hub[0], hub[1], DECK), hub, .2, STEEL, 6 if m.detail else 4)
    m.beam(hub, at(0, 1.35, 0), .06, STEEL, 4)
    if m.detail:
        for i in range(3):
            a = tau * i / 3
            m.beam(at(r, 0, i * n // 3), at(0, 1.35, 0), .03, STEEL, 3)
        m.box(*at(0, 1.35, 0), .26, .26, .26, STEEL)


def rack(m, lines, z=25.72):
    """Steel dunnage that carries the roof equipment."""
    if not m.detail:
        for (x0, y0, x1, y1) in lines:
            w = m.wall((x0, y0), (x1, y1))
            quad(w, [(0, z + .18, .1), (w.length, z + .18, .1), (w.length, z + .18, -.1), (0, z + .18, -.1)], FRAME)
        return
    for x0, y0, x1, y1 in lines:
        w = m.wall((x0, y0), (x1, y1))
        w.box(w.length / 2, z, w.length, .2, .18, FRAME)


def fan(m, x, y, z, r):
    n = 14 if m.detail else 6
    m.column(x, y, z, r, .22, UNIT, n, cap="2f3638")
    if m.detail:
        m.column(x, y, z + .22, r * .25, .06, STEEL, 6)


def roof(m):
    ring = ([(WING, SOUTH), (WING, STEP), (EAST, STEP), (EAST, NORTH), (WEST, NORTH), (WEST, -22.3)] +
            CORNER + [(-12.2, SOUTH)])
    inner = inset(ring, .42)
    m.cap(ring, RIM, FRAME, holes=[inner[::-1]])
    m.sides(inner[::-1], DECK, inner[::-1], RIM, SHADE)
    m.cap(inner, DECK, GRAVEL)
    # Open steel frames, north field and dish field.
    rack(m, [(-18.2, y, 0, y) for y in (21.9, 17.2)] + [(-18.2, 12.7, -9.1, 12.7), (-9.1, 12.7, -4.6, 17.2)] +
         [(x, 12.7 if x < -9 else 17.2, x, 21.9) for x in (-18.2, -13.65, -9.1, -4.55, 0)])
    rack(m, [(-17.5, -17.9, 9.9, -17.9), (-13.2, -22.7, 10.4, -22.7), (-8.7, -27.1, 10.4, -27.1)] +
         [(x, -27.1, x, -17.9) for x in (-8.7, -4.1, .6, 5.3, 10.4)] + [(-13.2, -22.7, -13.2, -17.9)])
    # Louvred screen around the cooling yard, open to the southeast.
    top = 30.5
    for x0, y0, x1, y1 in ((-16, 5.8, -16, -16.2), (-5.4, 5.8, -16, 5.8), (-5.4, -2.6, -5.4, 5.8), (-16, -16.2, -11, -16.2)):
        w = m.wall((x0, y0), (x1, y1))
        w.box(w.length / 2, DECK, w.length, .3, top - DECK, STEEL, top=FRAME)
        if m.detail:
            for i in range(1, 8):
                for o in (.17, -.17):
                    a, b = (0, w.length) if o > 0 else (w.length, 0)
                    z = DECK + .62 * i
                    quad(w, [(a, z, o), (b, z, o), (b, z + .12, o), (a, z + .12, o)], UNIT)
    for y0, y1 in ((.1, 3.4), (-5.0, -1.6)):
        m.box(-10.8, (y0 + y1) / 2, DECK + .8, 7.6, y1 - y0, 4.0, UNIT)
        for x in (-12.1, -9.9) if m.detail else (-11,):
            for y in (y0 + .85, y1 - .85):
                fan(m, x, y, 30.0, .8)
    # Chillers north of the screen.
    for x0, x1 in ((-15.2, -10.6), (-9.6, -5.0)):
        m.box((x0 + x1) / 2, 8.6, DECK + .3, x1 - x0, 2.9, 2.2, UNIT, top=STEEL)
        if m.detail:
            for i in range(4):
                for y in (7.9, 9.3):
                    fan(m, x0 + (x1 - x0) * (i + .5) / 4, y, DECK + 2.5, .45)
    rack(m, [(-16, 10.9, -2.2, 10.9), (-16, 6.5, -2.2, 6.5)], 27.95)
    m.box(-3.3, 8.6, DECK, 1.4, 3.4, 2.9, STEEL)
    m.box(-4.4, 11.9, DECK, 2.4, 1.6, 1.6, FRAME)
    m.box(1.1, 8.2, DECK, 1.3, 2.0, 2.2, UNIT)
    # Elevator and stair penthouses.
    m.box(-2.1, -7.9, DECK, 6.2, 10.2, 30.45 - DECK, WHITE, top="eceeeb")
    m.box(-7.1, -11.8, DECK, 3.8, 8.5, 28.4 - DECK, WHITE, top="eceeeb")
    m.box(-1.8, -14.6, DECK, 6.6, 3.2, 28.4 - DECK, WHITE, top="eceeeb")
    m.box(-6.6, -12.6, 28.4, 1.8, 2.6, 1.35, STEEL)
    m.box(-3.2, -14.4, 28.4, 2.0, 1.8, 1.4, STEEL)
    if m.detail:
        m.box(-7.6, -16.2, DECK, 1.1, .2, 2.2, BLACK)
        # Pipework and its triangular frame.
        for i in range(3):
            y = 5.0 - i * .35
            m.rail([(-4.8, y, 25.9), (-1.6 + i * .3, y, 25.9), (-1.6 + i * .3, 10, 25.9)], .11, STEEL, 5)
        for a, b in (((-3.2, 2.6), (1, 2.6)), ((1, 2.6), (-.9, 7.0)), ((-.9, 7.0), (-3.2, 2.6))):
            m.beam((*a, 26.3), (*b, 26.3), .1, FRAME, 4)
        m.beam((-17.2, -16.8, 25.9), (-17.2, 11, 25.9), .18, STEEL, 6)
    for x, y, z, h in ((-12.2, -24.0, 28.75, 158), (-3.0, -24.0, 29.15, 182), (5.4, -24.1, 29.1, 150), (10.6, -19.5, 28.65, 205)):
        dish(m, x, y, z, 2.05, h)


def build(m):
    street(m)
    walls(m)
    glazing(m)
    terraces(m)
    roof(m)
    for x, y in ((8.6, -9), (0, -33), (18.5, -29), (-24, 1), (22, -21)):
        m.light(x, y, 3.4, 5, "ffcf96")
