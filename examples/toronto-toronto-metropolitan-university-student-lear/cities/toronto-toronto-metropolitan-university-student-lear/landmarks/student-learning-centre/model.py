"""Faceted glass student centre at Yonge and Gould, Toronto.

Local +X runs east along Gould Street and +Y north along Yonge Street.
"""
from math import hypot
from art import glass, metal, warm

PLACE = dict(
    name="Sheldon & Tracy Levy Student Learning Centre",
    at=[-79.38110, 43.65770], angle=16.6, group="attraction",
    view=[0, 8, 22, 18.3, 63, 21], detail=54,
    replace=[[[-20.1, -11], [5.4, -13.8], [11, -13.8], [19, -8.6],
              [19, 34.5], [-20.1, 34.5]]],
    lot=dict(ground=[[-21, -12.6], [5.4, -15], [19.6, -15], [19.6, 35.2], [-21, 35.2]],
             surface="plaza"),
)

CONCRETE = "b5b3ab"
PALE = "cbc8bf"
PANEL = metal("ccd2d4")
FRAME = metal("8297a3")
WHITE = metal("e6e9e8")
DARK = glass("304653")
CLEAR = glass("5c7d8b")
BANDS = [glass(c) for c in ("8eacbb", "a4c0cd", "b2ccd7", "9ab7c5")]
FRIT = [glass(c) for c in ("dbe7eb", "c8d9e1", "7395a6")]
CROWN = glass("b7ced8")
ROOMS = [warm("ddd8c4"), warm("d3d6cd"), warm("dccfae")]
BLUE = metal("1c56a8")
FOLD = metal("3478c8")
DEEP = metal("153d7b")
GREEN = "49643c"

# Heights. Overall top is published, the remaining levels are estimates.
BASE, DECK, TOP = 8.2, 43, 50.6
LEVELS = [BASE, 12.8, 17.5, 22.2, 26.9, 31.6, 36.3, 41, 50]


def west(y): return -20 + (29.8 - y) * .0707
def south(x, z): return -14.3 - .0094 * x + .06 * z


W = lambda u, z: (west(u), u, z)
S = lambda u, z: (u, south(u, z), z)
E = lambda u, z: (19.05, u, z)

# Corners of the two cut-away prows and the chamfered crown.
SW_CUT = (-17.17, 27.0)
SW_TOP = (-17.12, 49.0)
S_LIFT = (-11.5, 15.2)
W_LIFT = 1.0
SE_CUT, SE_APEX = 22.2, 36.3
CROWN_S = (9.6, 47.2)
CROWN_E = (.8, 47.6)

WEST = [(29.8, BASE), (29.8, 28), (23.4, 45), (south(*SW_TOP), SW_TOP[1]),
        (south(*SW_CUT), SW_CUT[1]), (W_LIFT, BASE)]
SOUTH = [SW_CUT, S_LIFT, (10, BASE), (14.6, BASE), (19.05, SE_CUT),
         (19.05, SE_APEX), CROWN_S, SW_TOP]
EAST = [(-9.2, BASE), (34.5, BASE), (34.5, 49), (23.5, 49), CROWN_E,
        (south(19.05, SE_APEX), SE_APEX), (south(19.05, SE_CUT), SE_CUT)]


def clip(ring, axis, limit, keep):
    """Cut a convex polygon by one axis-aligned line."""
    out = []
    for a, b in zip(ring, ring[1:] + ring[:1]):
        da, db = (a[axis] - limit) * keep, (b[axis] - limit) * keep
        if da >= 0:
            out.append(a)
        if da * db < 0:
            t = da / (da - db)
            out.append(tuple(p + (q - p) * t for p, q in zip(a, b)))
    return out


def window_of(ring, u0, z0, u1, z1):
    for args in ((0, u0, 1), (0, u1, -1), (1, z0, 1), (1, z1, -1)):
        ring = clip(ring, *args)
        if len(ring) < 3:
            return []
    return ring


def face(m, points, paint, outward, lift=0):
    """Convex 3D polygon, turned to face outward."""
    a = points[0]
    n = [0, 0, 0]
    for b, c in zip(points[1:], points[2:]):
        p, q = [i - j for i, j in zip(b, a)], [i - j for i, j in zip(c, a)]
        n = [n[0] + p[1]*q[2] - p[2]*q[1], n[1] + p[2]*q[0] - p[0]*q[2],
             n[2] + p[0]*q[1] - p[1]*q[0]]
    if sum(i * j for i, j in zip(n, outward)) < 0:
        points = points[::-1]
    size = hypot(*outward)
    points = [tuple(p + o / size * lift for p, o in zip(v, outward)) for v in points]
    for b, c in zip(points[1:], points[2:]):
        m.tri(points[0], b, c, paint)


def facade(m, ring, at, out, seed):
    """Banded glazing, occupied rooms, scattered frit and a fine curtain grid."""
    lo, hi = min(p[0] for p in ring), max(p[0] for p in ring)
    n = round((hi - lo) / 3.05)
    step = (hi - lo) / n
    for f, (z0, z1) in enumerate(zip(LEVELS, LEVELS[1:])):
        band = window_of(ring, lo, z0, hi, z1)
        if not band:
            continue
        face(m, [at(*p) for p in band], BANDS[(f * 3 + 1) % 4], out)
        for i in range(n):
            u = lo + i * step
            for row in range(2):
                z = z0 + 2.35 * row
                room = (i * 7 + f * 11 + row * 5 + seed * 3 + i * f) % 19
                if f < 7 and room < 5:
                    lamp = window_of(ring, u + .1, z + .12, u + step - .1, z + 2.23)
                    if lamp:
                        face(m, [at(*p) for p in lamp], ROOMS[(room + f) % 3], out, .05)
                elif m.detail:
                    # Original angular frit, never a copy of the printed artwork.
                    # Clip to the facade so the sloped cuts stay clean.
                    k = (i * 5 + f * 3 + row * 7 + seed) % 11
                    if k in (4, 9):
                        continue
                    a, b, c = k * .024, (k * 3 % 11) * .03, (k * 7 % 11) * .07
                    shard = [(u + step * (.04 + a), z + .2 + c), (u + step * (.5 + b), z + .1),
                             (u + step * .96, z + .55 + c), (u + step * (.9 - b), z + 2.2),
                             (u + step * (.08 + b), z + 2.24 - c)]
                    shard = window_of(shard, lo, BASE, hi, 50)
                    cell = window_of(ring, u, z, u + step, z + 2.35)
                    area = abs(sum(p[0]*q[1] - q[0]*p[1] for p, q in zip(cell, cell[1:] + cell[:1]))) / 2
                    if area > step * 2.33 and len(shard) > 2:
                        face(m, [at(*p) for p in shard], FRIT[2 if k in (2, 7) else k % 2], out, .04)
        line = clip(clip(ring, 1, z0, 1), 1, z0 + .28, -1)
        if m.detail and f and len(line) > 2:
            face(m, [at(*p) for p in line], FRAME, out, .09)
    if m.detail:
        for i in range(1, 2 * n):
            u = lo + i * step / 2
            line = window_of(ring, u - .001, -9, u + .001, 99)
            if line:
                zs = [p[1] for p in line]
                o = [v * .1 for v in out]
                a, b = [tuple(p + q for p, q in zip(at(u, z), o)) for z in (min(zs), max(zs))]
                m.wire(a, b, .045, FRAME)
        for z0 in LEVELS[:-1]:
            z = z0 + 2.35
            line = window_of(ring, lo, z - .001, hi, z + .001)
            if line:
                us = [p[0] for p in line]
                o = [v * .1 for v in out]
                a, b = [tuple(p + q for p, q in zip(at(u, z), o)) for u in (min(us), max(us))]
                m.wire(a, b, .04, FRAME)


def folded(m, a, b, c, n, outward, base=BLUE):
    """Blue triangular panels on a prow or soffit, a over b and c."""
    face(m, [a, b, c], base, outward)
    if not m.detail:
        n = max(3, n // 3)

    def at(i, j):
        s, t = i / n, j / n
        return tuple(p + (q - p) * (s - t) + (r - p) * t for p, q, r in zip(a, b, c))

    for i in range(n):
        for j in range(i + 1):
            p, q, r = at(i, j), at(i + 1, j), at(i + 1, j + 1)
            mid = tuple(sum(v) / 3 for v in zip(p, q, r))
            face(m, [p, q, mid], FOLD if (i + j) % 3 else DEEP, outward, .05)


def shell(m):
    facade(m, WEST, W, (-1, -.07, 0), 1)
    facade(m, SOUTH, S, (0, -1, .06), 4)
    facade(m, EAST, E, (1, 0, 0), 2)

    a, b, c = S(*SW_CUT), S(*S_LIFT), W(W_LIFT, BASE)
    folded(m, a, b, c, 12, (-1, -1, -.3))
    p, q, r = S(19.05, SE_CUT), S(14.6, BASE), E(-9.2, BASE)
    folded(m, p, q, r, 9, (1, -1, -.3))

    # Lifted entrance soffit: two sloping planes meeting on an inner ridge.
    d = S(10, BASE)
    inner = (-4.2, 3, BASE)
    folded(m, c, b, inner, 11, (0, -.2, -1), DEEP)
    folded(m, inner, b, d, 11, (0, -.2, -1), DEEP)
    under = ([inner, d, q, r, E(34.5, BASE), (-6, 34.5, BASE),
            (-6, 29.8, BASE), (-20, 29.8, BASE), c])
    # Reversed winding makes this flat, concave underside face the ground.
    m.cap([v[:2] for v in under][::-1], BASE, DEEP)

    # Crown chamfers at the two opposite corners.
    ne = [S(*CROWN_S), E(*CROWN_E), S(19.05, SE_APEX)]
    nw = [(-13.1, 29.8, 45), W(23.4, 45), W(29.8, 28)]
    face(m, ne, CROWN, (1, -1, .6))
    face(m, nw, BANDS[0], (-1, 1, .3))
    # Fritted return and tall panelled core on the north side.
    face(m, [(-6, 29.8, BASE), (-20, 29.8, BASE), (-20, 29.8, 28), (-13.1, 29.8, 45),
             (-6, 29.8, 45)], BANDS[1], (0, 1, 0))
    if m.detail:
        for k, tri in enumerate((ne, nw)):
            a, b, c = tri
            o = (.1, -.1, .1) if k == 0 else (-.1, .1, .1)
            mix = lambda p, q, t: tuple(i + (j-i)*t + v for i, j, v in zip(p, q, o))
            for t in (.2, .4, .6, .8):
                m.wire(mix(a, c, t), mix(b, c, t), .05, FRAME)
                m.wire(mix(a, b, t), mix(a, c, t) if t < .5 else mix(b, c, 1-t), .045, FRAME)

    # Crisp dark joints draw the silhouette at both distances.
    for ring, at in ((WEST, W), (SOUTH, S), (EAST, E)):
        for i, j in zip(ring, ring[1:] + ring[:1]):
            m.wire(at(*i), at(*j), .1, FRAME)


def roof(m):
    crown = [(-6, 29.8, 45), (-13.1, 29.8, 45), W(23.4, 45), S(*SW_TOP), S(*CROWN_S),
             E(*CROWN_E), E(23.5, 49)]
    m.cap([(-6.2, 29.7), (18.95, 29.7), (18.95, .8), (9.6, south(9.6, DECK) + .25),
           (-16.9, south(-17, DECK) + .25), (-19.4, 23.4), (-13.1, 29.7)][::-1], DECK, "dfe1dc")
    # Back of the raised glass screen.
    centre = (0, 12)
    for a, b in zip(crown, crown[1:]):
        def back(p):
            s = .3 / hypot(p[0] - centre[0], p[1] - centre[1])
            return p[0] + (centre[0]-p[0]) * s, p[1] + (centre[1]-p[1]) * s
        p, q = back(a), back(b)
        mid = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        inward = (centre[0] - mid[0], centre[1] - mid[1], 0)
        face(m, [(*p, DECK), (*q, DECK), (*q, b[2]), (*p, a[2])], CROWN, inward)
        face(m, [a, b, (*q, b[2]), (*p, a[2])], WHITE, (0, 0, 1))

    # Taller mechanical penthouse with a planted roof inside its parapet.
    north = [(-6, 29.8), (-6, 34.5), (19.05, 34.5), (19.05, 23.5)]
    house = [(-6, 34.5), (-5.8, 9.2), (4.6, -.2), (16.3, .6), (17.1, 23.5),
             (19.05, 23.5), (19.05, 34.5)]
    m.sides(house, DECK, house, TOP, PANEL)
    m.wall((19.05, 34.5), (-6, 34.5)).panel(12.525, BASE - .3, 25.05, DECK - BASE + .3, PANEL, 0)
    m.wall((-6, 34.5), (-6, 29.8)).panel(2.35, BASE - .3, 4.7, DECK - BASE + .3, PANEL, 0)
    inner = [(-5.4, 33.9), (-5.2, 9.5), (4.8, .4), (15.7, 1.2), (16.5, 24.1),
             (18.45, 24.1), (18.45, 33.9)]
    m.cap(house, TOP, WHITE, holes=[inner[::-1]])
    m.sides(inner[::-1], TOP - .8, inner[::-1], TOP, WHITE)
    m.cap(inner, TOP - .8, "6d7449")
    m.box(3.2, 25.6, TOP - .8, 2.4, 2.4, .75, WHITE, top=DARK, bottom=False)
    m.column(3.7, 32, TOP - .8, .55, .75, PANEL, 8)
    # Three banks of rooftop condensers.
    for row in range(3):
        y = 27.2 - row * 1.9
        m.box(-10.6, y, DECK, 7, 1.25, 1.35, metal("8d989c"), bottom=False)
        if m.detail:
            for i in range(4):
                m.column(-13.2 + i * 1.75, y, DECK + 1.35, .5, .1, "414b50", 6)
    if m.detail:
        for x in range(-4, 19, 4):
            m.wire((x, 34.58, BASE), (x, 34.58, TOP), .05, FRAME)
        for z in range(13, 50, 6):
            m.wire((-6, 34.58, z), (19.05, 34.58, z), .05, FRAME)


def podium(m):
    # Concrete service base, glazed lobby and shops facing Yonge Street.
    base = [(8.6, -2.4), (9.3, -8.6), (19.05, -8.6), (19.05, 34.5), (-6, 34.5),
            (-6, 29.8), (8.6, 29.8)]
    m.prism(base, 0, BASE, CONCRETE, cap=False)
    lobby = [(-16.2, 4.4), (-4.4, 3.7), (-4, -1.3), (8.6, -2.4)]
    tops = [BASE, BASE + .1, 10.5, BASE + .4]
    for i, (a, b) in enumerate(zip(lobby, lobby[1:])):
        wall = m.wall(a, b)
        z0, z1 = 3, max(tops[i], tops[i+1])
        wall.panel(wall.length / 2, z0, wall.length, z1 - z0, DARK, 0)
        count = max(2, round(wall.length / 1.6))
        for k in range(count):
            u = wall.length * (k + .5) / count
            if (k * 3 + i) % 4 != 1:
                wall.panel(u, 3.15, wall.length / count - .16, 2.65,
                           ROOMS[(k + i) % 3], .05)
            if m.detail:
                wall.box(u - wall.length / count / 2, 3, .09, .13, z1 - 3, FRAME, .06)
        if m.detail:
            wall.box(wall.length / 2, 5.95, wall.length, .18, .2, FRAME, .08)
    # Blank fascia above the doors, without lettering.
    doors = m.wall(*lobby[:2])
    doors.box(doors.length / 2, 6, doors.length * .8, .3, .65, WHITE, .2)

    shops = [(-20.1, 3.4), (-6, 3.4), (-6, 34.5), (-20.1, 34.5)]
    m.prism(shops, 0, 6.7, CLEAR, cap=GREEN)
    # Clear storey between the shops and the lifted volume.
    m.box(-12.6, 17.2, 6.7, 11.5, 25, 1.6, DARK, top=False, bottom=False)
    front = m.wall((-20.1, 34.5), (-20.1, 3.4))
    front.box(15.55, 6.1, 31.1, .55, .75, WHITE, .05)
    for i in range(9):
        front.box(i * 31.1 / 8, 0, .3 if i % 8 else .55, .45, 6.2, WHITE, .02)
        if i < 8:
            u = (i + .5) * 31.1 / 8
            if i in (0, 2, 3, 6):
                front.panel(u, .6, 3.1, 2.7, ROOMS[i % 3], .05)
            if m.detail:
                front.box(u, 3.5, 3.6, .2, .16, FRAME, .06)
                front.box(u, .6, .1, .15, 5.5, FRAME, .06)
    # Planted wedge folds from the shop roof down to the Gould Street corner.
    tip, back, high, edge = (-19.7, -11, .4), (-16.3, -2.5, 3.3), (-16.2, 3.4, 6.7), (-20.1, 3.4, 6.7)
    face(m, [tip, back, high], GREEN, (.6, -.4, 1))
    face(m, [tip, high, edge], GREEN, (0, -.4, 1))
    face(m, [tip, edge, (-20.1, 3.4, 0), (-19.7, -11, 0)], PALE, (-1, 0, 0))
    face(m, [tip, (-19.7, -11, 0), (-16.3, -2.5, 0), back], PALE, (1, -.4, 0))
    face(m, [back, (-16.3, -2.5, 0), (-16.2, 3.4, 0), high], PALE, (1, 0, 0))
    m.beam(tip, edge, .24, WHITE, 4)
    if m.detail:
        # Corner shopfront and service doors in the concrete base.
        w = m.wall((9.3, -8.6), (19.05, -8.6))
        w.panel(8.1, .3, 3.1, 4, DARK, .05)
        w.panel(8.1, .6, 2.6, 2.2, ROOMS[2], .1)
        w.panel(4.6, .1, 1.2, 2.4, FRAME, .05)
        e = m.wall((19.05, -8.6), (19.05, 34.5))
        e.panel(1.7, .3, 3.1, 4, DARK, .05)
        for u in (13, 18, 23):
            e.panel(u, .1, 3.8, 4.3, FRAME, .05)
        e.panel(8, .1, 1.2, 2.4, FRAME, .05)


def steps(m):
    """Broad public stairs with deep seating ledges beside them."""
    n = 14 if m.detail else 5
    inner = [(-16.3, -2.5), (-4.6, -2.5), (8.6, -2.6)]
    outer = [(-19.3, -11), (-7.4, -12.3), (9.6, -13.9)]
    rise = 3 / n
    mix = lambda i, t: tuple(a + (b-a) * t for a, b in zip(inner[i], outer[i]))
    for k in range(n):
        z = 3 - k * rise
        a, b = mix(0, k / n), mix(1, k / n)
        c, d = mix(1, (k + 1) / n), mix(0, (k + 1) / n)
        m.quad((*d, z), (*c, z), (*b, z), (*a, z), PALE)
        m.quad((*d, z - rise), (*c, z - rise), (*c, z), (*d, z), CONCRETE)
    r = 7 if m.detail else 5
    for k in range(r):
        z = 3 - k * 3 / r
        a, b = mix(1, k / r), mix(2, k / r)
        c, d = mix(2, (k + 1) / r), mix(1, (k + 1) / r)
        m.quad((*d, z), (*c, z), (*b, z), (*a, z), PALE)
        m.quad((*d, z - 3 / r), (*c, z - 3 / r), (*c, z), (*d, z), CONCRETE)
        # Cheek between the stairs and seats, and the open east end.
        m.quad((*d, 0), (*d, z), (*a, z), (*a, 0), CONCRETE)
        m.quad((*b, 0), (*b, z), (*c, z), (*c, 0), CONCRETE)
        if m.detail and k:
            at = lambda t: tuple(p + (q-p) * t for p, q in zip(d, c))
            t = .12 + (k * 5 % 7) * .08
            p, q = at(t), at(t + .3)
            m.beam((*p, z + .05), (*q, z + .05), .16, "b99c72", 4)
    # Landing in front of the lobby.
    m.cap([(-16.3, -2.5), (-4.6, -2.5), (8.6, -2.6), (8.6, -2.4), (-4, -1.3),
           (-4.4, 3.7), (-16.2, 4.4)], 3, PALE)
    if m.detail:
        for x0, x1 in ((-15.8, -18.2), (-10.5, -13.3), (-5, -7.5)):
            a, b = (x0, -2.6, 3.95), (x1, -11, 1.05)
            m.beam(a, b, .05, WHITE, 4)
            for p in (a, b):
                m.beam((p[0], p[1], p[2] - .95), p, .05, WHITE, 4)


def columns(m):
    def pier(foot, head, z0, z1, w=.62):
        a = [(foot[0]+u, foot[1]+v) for u, v in ((-w, -w*.7), (w, -w*.7), (w, w*.7), (-w, w*.7))]
        b = [(p[0]+head[0]-foot[0], p[1]+head[1]-foot[1]) for p in a]
        m.sides(a, z0, b, z1, PALE)
    pier((-4, -10.9), (-9.2, -8.7), .3, 13.6, .75)
    pier((-1.8, -10.9), (-1, -9.4), .3, 11.6, .7)
    pier((14.3, -11), (11.7, -10.7), 0, BASE + .5, .7)
    pier((-14.4, 1.3), (-14.9, 2.2), 3, BASE + .5, .5)


def bridge(m):
    """Two-storey glazed link over the service lane to the library."""
    ring = [(19.05, 1), (26.2, 4.3), (26.2, 21), (19.05, 24.1)]
    m.prism(ring, 8, 17.6, CLEAR, cap="7d8069", bottom=True)
    for a, b in ((ring[0], ring[1]), (ring[2], ring[3])):
        w = m.wall(a, b)
        s = w.length / 2
        w.box(s, 7.9, w.length, .2, 1, FRAME, .03)
        w.box(s, 16.7, w.length, .2, 1, FRAME, .03)
        for i in range(4):
            u = (i + .5) * w.length / 4
            if i != 2:
                w.panel(u, 9.2, 1.6, 2.7, ROOMS[i % 3], .05)
        if m.detail:
            for i in range(1, 5):
                w.box(i * w.length / 5, 8.9, .09, .14, 7.8, FRAME, .04)
            w.box(s, 12.9, w.length, .14, .16, FRAME, .04)
            for u, v in ((.15, .5), (.85, .5)):
                m.beam(w.pt(w.length*u, 16.7, .12), w.pt(w.length*v, 9, .12), .14, WHITE, 4)


def build(m):
    shell(m)
    roof(m)
    podium(m)
    steps(m)
    columns(m)
    bridge(m)
    for x, y in ((-11, 1), (-1, -4), (8, -9)):
        m.light(x, y, 6.6, 8, "ffd59a")
