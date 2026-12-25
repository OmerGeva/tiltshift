"""19 Clementina Street, a wedge of live/work lofts. See source.json.

Working frame: +U runs northeast along Clementina, +V faces the street.
Coordinates are metres from the survey point at the middle of the lot, then
moved by ANCHOR so the ground is sampled at the street frontage.
"""
from math import hypot, radians
from art import edges, glass, metal, warm, window

ANCHOR = 4, 8
FRONT = 9.72


def local(points):
    return [(u - ANCHOR[0], v - ANCHOR[1]) for u, v in points]


# Survey outline, counterclockwise, with the five shallow street bays removed.
SOUTH = [(-16.79, -21.75), (-9.09, -16.06), (-9.96, -14.85), (-4.55, -10.98),
         (-3.58, -12.31), (1.33, -9.1), (1.31, -6.4), (4.65, -6.75),
         (12.5, -2.2), (23.05, 3.15), (34.66, 8.75), (33.61, 10.87),
         (29.6, 9.9), (23.74, 9.9), (20.52, 10.6)]
NORTH = [(-17.87, FRONT), (-17.46, -20.19)]
BODY = local(SOUTH + [(20.5, FRONT)] + NORTH)
# The entrance is cut out of the first two levels.
BASE = local(SOUTH + [(20.5, 5.2), (16.7, 5.2), (16.7, FRONT)] + NORTH)

BAYS = [(-13.29, -10.19), (-8.21, -4.99), (-3.06, .22), (2.13, 5.41), (7.43, 10.71)]
TOWER = 13.77, 17.19, 10.73

PLACE = dict(name='19 Clementina Street', at=[-122.39549156, 37.78724645], angle=44.32,
             group='building', order=140, view=[2, -5, 10, 18.9, 54, 158], detail=52,
             replace=[BODY])

DECK, PARAPET, HOUSE = 21.05, 22.15, 24.15
SOFFIT, JETTY = 7.8, 10.1

GREY = '8f8c8d'
PALE = 'cfccc4'
YELLOW = 'd9a520'
BLUE = '6483a8'
ROOF = '958d85'
FRAME = metal('c9ced1')
PANE = glass('3d4d59')
VENT = metal('dcdcd6')


def inset(ring, d):
    """Move each edge inward and intersect neighbours."""
    out = []
    n = len(ring)
    for i in range(n):
        (a, b), (c, e), (f, g) = ring[i - 1], ring[i], ring[(i + 1) % n]
        p, q = hypot(c - a, e - b), hypot(f - c, g - e)
        ux, uy, wx, wy = (c - a) / p, (e - b) / p, (f - c) / q, (g - e) / q
        k = d / (1 + ux * wx + uy * wy)
        out.append((c - k * (uy + wy), e + k * (ux + wx)))
    return out


def room(seed):
    """About one room in five is occupied, the same ones in both models."""
    k = (seed * 37 + seed * seed * 11) % 23
    return warm('f1c17c') if k in (2, 9) else window('dcb98a') if k in (5, 14) else PANE


def sash(m, wall, s, z, w, h, paint, out, bars=1):
    """A pane in a pale metal surround with thin glazing bars."""
    if m.detail:
        wall.panel(s, z - .1, w + .2, h + .2, FRAME, out)
        wall.panel(s, z, w, h, paint, out + .04)
        for i in range(bars):
            wall.panel(s - w / 2 + w * (i + 1) / (bars + 1), z, .07, h, FRAME, out + .08)
        if h > 1.7:
            wall.panel(s, z + h * .64, w, .07, FRAME, out + .08)
    else:
        wall.panel(s, z, w, h, paint, out + .05)


def street(m, v):
    """A wall in the plane V, and the position along it for a given U."""
    wall = m.wall((40 - ANCHOR[0], v - ANCHOR[1]), (-20 - ANCHOR[0], v - ANCHOR[1]))
    return wall, lambda u: 40 - u


def block(m, u0, u1, v0, v1, z, top, paint, cap=None, bottom=False):
    m.box((u0 + u1) / 2 - ANCHOR[0], (v0 + v1) / 2 - ANCHOR[1], z,
          u1 - u0, v1 - v0, top - z, paint, top=cap, bottom=bottom)


def body(m):
    m.sides(BASE, -3, BASE, SOFFIT, GREY)
    m.sides(BODY, SOFFIT, BODY, PARAPET, GREY)
    inner = inset(BODY, .28)
    m.cap(BODY, PARAPET, 'b9b5ad', [inner])
    m.sides(inner[::-1], DECK, inner[::-1], PARAPET, 'a9a59e')
    m.cap(inner, DECK, ROOF)
    m.quad(*[(*p, SOFFIT) for p in local([(16.7, 5.2), (16.7, FRONT), (20.5, FRONT), (20.5, 5.2)])],
           'b7b2a8')


def frontage(m):
    wall, at = street(m, FRONT)
    # Pale panels between the grey piers. The upper two lofts step forward.
    for i, (a, b) in enumerate(BAYS):
        c, w = (a + b) / 2, b - a
        wall.panel(at(c), 0, w, JETTY, PALE, .03)
        block(m, a, b, FRONT - .1, FRONT + .48, JETTY, PARAPET + .2, BLUE, 'b4bbc1', True)
        face, on = street(m, FRONT + .48)
        for tier in range(2):
            z = JETTY + .1 + 5 * tier
            for part, (dz, h) in enumerate(((.75, 1.75), (3.0, 1.7))):
                sash(m, face, on(c), z + dz, 2.45, h, room(i * 5 + tier * 3 + part * 7 + 1), .02, 2)
            if m.detail:
                face.panel(on(c), z + 2.55, 2.75, .4, PALE, .03)
                face.box(on(c) + 1.38, z + .85, .34, .26, .38, VENT, .13)
        if m.detail:
            face.panel(on(c), 20.55, w, .12, FRAME, .03)
            # A course of louvres under each jetty and along its parapet.
            for k in range(4):
                face.panel(on(c), 20.85 + k * .32, w - .3, .1, '4d6b90', .03)
        for part, (z, h) in enumerate(((6.0, 1.7), (8.15, 1.55))):
            sash(m, wall, at(c), z, 2.45, h, room(i * 5 + part * 7 + 12), .05, 2)
        if i in (1, 3):
            # Garage doors
            wall.panel(at(c), 0, 2.75, 2.75, metal('8b9194'), .06)
            if m.detail:
                for k in range(1, 5):
                    wall.panel(at(c), k * .55, 2.75, .05, '656c70', .09)
        else:
            sash(m, wall, at(c), .75, 2.45, 2.0, room(i * 4 + 6), .05, 2)
        sash(m, wall, at(c), 3.35, 2.45, 1.4, room(i * 4 + 17), .05, 2)
        if m.detail:
            wall.box(at(c) + 1.38, 6.1, .34, .26, .38, VENT, .17)
            wall.box(at(c) + 1.38, 3.45, .34, .26, .38, VENT, .17)
    if m.detail:
        for z in (5.2, JETTY, 15.15):
            for a, b in zip([-17.6] + [q for _, q in BAYS], [p for p, _ in BAYS] + [TOWER[0]]):
                wall.panel(at((a + b) / 2), z, b - a, .07, '74716f', .03)


def entrance(m):
    wall, at = street(m, FRONT)
    a, b, v = TOWER
    block(m, a, b, 3.4, v, SOFFIT, HOUSE, YELLOW, ROOF, True)
    face, on = street(m, v)
    c = (a + b) / 2
    for i, z in enumerate((8.7, 11.4, 13.9, 16.5, 19.0)):
        sash(m, face, on(c), z, 1.75, 1.7, room(i * 3 + 4), .02)
    # The ivy wall under the tower turns grey into the entrance.
    wall.panel(at(14.55), 0, 4.3, SOFFIT, YELLOW, .03)
    sash(m, wall, at(13.6), 5.0, 1.3, 1.6, PANE, .06)
    green = ('4d6936', '5f7c3e', '3f5a30')
    if m.detail:
        for i in range(36):
            u = 13.05 + (i % 9) * .43
            z = .35 + (i // 9) * 1.0 + (i * 7 % 5) * .09
            h = 1.15 + (i * 11 % 7) * .07
            wall.box(at(u), z, .5, .22 + (i * 5 % 4) * .05, h, green[i % 3], .16)
    else:
        wall.panel(at(14.85), .35, 3.8, 4.3, green[0], .08)
    back, on = street(m, 5.2)
    back.panel(on(18.6), 0, 3.8, SOFFIT, YELLOW, .02)
    back.panel(on(18.95), .1, 2.95, 2.95, FRAME, .05)
    for i in range(2):
        back.panel(on(18.25 + i * 1.42), .2, 1.34, 1.75, glass('7f969f'), .08)
        back.panel(on(18.25 + i * 1.42), 2.05, 1.34, .9, warm('d9ad72'), .08)
    back.panel(on(17.05), .1, .8, 2.6, FRAME, .05)
    back.panel(on(17.05), .25, .62, 2.3, PANE, .08)
    sash(m, back, on(17.9), 5.0, 1.9, 1.7, room(9), .04)
    m.light(18.6 - ANCHOR[0], 7.4 - ANCHOR[1], 3.6, 4.5, 'ffcf91')


def prow(m):
    """The narrow end beyond the entrance and the unseen south side."""
    skip = {(-17.87, FRONT), (16.7, FRONT), (20.5, FRONT)}
    ring = SOUTH + [(20.5, FRONT)] + NORTH
    for i, ((a, b), (c, d)) in enumerate(edges(ring)):
        wall = m.wall(*local([(a, b), (c, d)]))
        party = (a, b) in skip
        if party or wall.length < 2.5 or (a, b) == (-17.46, -20.19):
            continue
        front = b > 9.8 and d > 9.8 and a > 20
        n = max(1, int((wall.length - .5) // 3.4))
        width = min(2.2, wall.length / n - 1)
        if m.detail or front:
            wall.panel(wall.length / 2, JETTY, wall.length, .12, FRAME, .03)
        for tier in range(4):
            z = .2 + 5 * tier
            # South yard is about three metres above Clementina.
            for part, (dz, h) in enumerate(((.8, 1.75), (3.05, 1.65))):
                if not front and z + dz < 3.4:
                    continue
                for k in range(n):
                    s = wall.length * (k + .5) / n
                    sash(m, wall, s, z + dz, width, h,
                         room(i * 7 + tier * 5 + part * 3 + k * 4), .03)


def roofscape(m):
    # Survey heights: long penthouse, its south wing, the west stair, the lift.
    pale = 'b7b3aa'
    long = (-9.4, 10.4, -2.1, 3.2)
    block(m, *long, DECK, HOUSE, pale, ROOF)
    block(m, -9.0, -4.4, -9.9, -2.1, DECK, HOUSE, pale, ROOF)
    block(m, -16.6, -13.2, -6.0, 2.8, DECK, 23.72, GREY, ROOF)
    turn = radians(-54)
    m.box(20.3 - ANCHOR[0], 5.3 - ANCHOR[1], DECK, 4.1, 3.4, HOUSE - DECK, GREY, turn, ROOF, False)
    m.box(20.75 - ANCHOR[0], 5.3 - ANCHOR[1], HOUSE, 3.1, 2.7, 1.95, pale, turn, ROOF, False)
    for u in (-10.5, -4.5, 5.9):
        block(m, u - .8, u + .8, 6.3, 7.9, DECK, PARAPET, 'c9c7c0', glass('8fa5ae'))
    wall, at = street(m, 3.2)
    south = m.wall(*local([(-4.4, -2.1), (10.4, -2.1)]))
    for k in range(5):
        sash(m, south, 1.5 + k * 2.95, DECK + .25, 2.1, 2.2, room(k * 3 + 5), .03)
        if m.detail:
            # Joints between the roof sections and clerestories facing the street.
            block(m, -8.0 + k * 3.95, -7.88 + k * 3.95, -2.05, 3.15, HOUSE, HOUSE + .12, 'c3c0b8')
            sash(m, wall, at(-7.4 + k * 3.95), DECK + 1.45, 2.4, .9, PANE, .03)
    if m.detail:
        for u, v0, v1 in ((-12.1, -15.6, -10.2), (-1.0, -9.9, -2.2), (5.4, -5.6, -2.2)):
            block(m, u, u + .12, v0, v1, DECK, DECK + 1.5, 'a89c8b')
        for u, v in ((-14.6, 6.2), (.7, 6.7), (12.3, 1.3), (25.6, 7.6), (28.4, 8.3), (-13.8, -12.5)):
            m.column(u - ANCHOR[0], v - ANCHOR[1], DECK, .24, .75, metal('9ea3a4'), 8)
        block(m, 22.9, 24.3, 6.4, 7.7, DECK, DECK + .8, metal('a8adad'))


def build(m):
    body(m)
    frontage(m)
    entrance(m)
    prow(m)
    roofscape(m)
