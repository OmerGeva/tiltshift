"""Ben Hill Griffin Stadium · Gainesville, Florida.

Origin is the middle of the field. Z = 0 is 40.3 m above sea level, the survey
ground there. Outside grade climbs to about +9 m north and +6 m west, so the
lower bowl sits in the ground like the ravine it was built in. The map's 32 m
terrain grid smooths that ravine and rises up to 3 m above the surveyed north
half of the field, so the pitch and lowest rows are drawn higher to clear it.
Everything from the first cross aisle upward follows the survey.
"""
from math import atan2, cos, hypot, pi, sin
from art import (along, brick, circle, curved_glass, display, edges, glass, lit, metal,
                 rectangle, seats, turf, window)
from architecture import facade, floodlights, mechanical

PLACE = {'name': 'Ben Hill Griffin Stadium',
         'at': [-82.34862406, 29.64991346],
         'angle': 0,
         'group': 'attraction',
         'view': [-8, 0, 16, 17.05, 47, -38],
         'detail': 125,
         'replace': [],
         'clear': [[-6, -2, 190, 222], [-101, 2, 34, 150]],
         'anchor': [0, 110, 51]}

FIELD = 3.45
ORANGE = "dd5c33"
CONCRETE = "c9c1b2"
SHADE = "8f897f"
CREAM = "e6dcc3"
WHITE = "e5e7e5"
BLUE = "2f55a0"
BENCH = "c9c8c2"
DARK = "3b3d40"
BRICK = brick("a4563f")
STEEL = metal("8d979c")
PANE = glass("55707f")
ROOM = window("7d8a86")


def face(m, a, b, c, d, tint):
    """A vertical or sloped panel visible from both sides."""
    m.quad(a, b, c, d, tint)
    m.quad(d, c, b, a, tint)


def drop(m, a, b, z, tint, both=False):
    """Hang a wall from the 3D edge a-b down to z."""
    (face if both else m.quad)(*((m,) if both else ()), (*a[:2], z), (*b[:2], z), b, a, tint)


def tier(m, a, b, c, d, rows, *, aisles=0, portals=(), at=.5, tint=BENCH):
    """Raked benches. a-b is the row nearest the field, c-d the highest row."""
    if (b[0]-a[0])*(d[1]-a[1])-(b[1]-a[1])*(d[0]-a[0]) < 0:
        a, b, c, d = b, a, d, c
    paint = seats(tint)

    def pt(u, v, up=0):
        x, y, z = along(along(a, b, u), along(c, d, u), v)
        return x, y, z+up
    if not m.detail:
        m.quad(a, b, d, c, paint)
    else:
        for i in range(rows):
            p, q = pt(0, i/rows), pt(1, i/rows)
            r, s = pt(1, (i+1)/rows), pt(0, (i+1)/rows)
            m.quad(p, q, (*q[:2], r[2]), (*p[:2], s[2]), paint)
            m.quad((*p[:2], s[2]), (*q[:2], r[2]), r, s, paint)
    near, far = hypot(b[0]-a[0], b[1]-a[1]), hypot(d[0]-c[0], d[1]-c[1])
    lift = max(c[2]-a[2], d[2]-b[2])/rows+.07
    if m.detail:
        for i in range(aisles):
            u = (i+.5)/aisles
            n, f = .55/max(near, 2), .55/max(far, 2)
            m.quad(pt(u-n, 0, lift), pt(u+n, 0, lift), pt(u+f, 1, lift), pt(u-f, 1, lift), "cd8d70")
    # Orange entry hoods, open toward the field.
    turn = atan2(b[1]-a[1], b[0]-a[0])
    for u in portals:
        x, y, z = pt(u, at)
        w = rectangle(x, y, 2.9, 3.4, turn)
        m.prism(w, z-1.6, z+1.75, ORANGE)
        if m.detail:
            m.wall(w[0], w[1]).panel(1.45, z-.7, 2.1, 2.0, DARK, .05)


def pier(m, w, s, z, width, depth, h, tint, out=0):
    """Projecting column or band up close, a flat strip at a distance."""
    if m.detail:
        x = w.xy(s-width/2, out-depth/2), w.xy(s+width/2, out-depth/2), w.xy(s+width/2, out+depth/2), w.xy(s-width/2, out+depth/2)
        a, b, c, d = x
        # Three visible sides, plus the ledge. The back stays against the wall.
        for p, q in ((d, c), (c, b), (a, d)):
            m.quad((*p, z), (*q, z), (*q, z+h), (*p, z+h), tint)
        m.quad(*[(*p, z+h) for p in (d, c, b, a)], tint)
    else:
        w.panel(s, z, width, h, tint, max(.1, out+depth/2))


def gridiron(m, z):
    white = "f4f2e6"
    m.cap([(-29, -64.5), (29, -64.5), (34, -58), (34, 56), (29, 61), (-29, 61), (-34, 56), (-34, -58)], z, turf("4d7f42"))
    for j in range(10):
        m.cap(rectangle(0, (j-4.5)*9.144, 48.77, 9.144), z+.05, turf("609650" if j % 2 else "558a47"))
    for s in (-1, 1):
        m.cap(rectangle(0, s*50.29, 48.77, 9.144), z+.05, turf("cc6437"))
        m.cap(rectangle(s*25.2, 0, 1.83, 113.4), z+.09, white)
        m.cap(rectangle(0, s*55.8, 48.77, 1.83), z+.09, white)
        # Goal: gooseneck, crossbar 3.05 m up and two uprights.
        gold = "f2d13f"
        m.beam((0, s*57.4, z), (0, s*57.2, z+3.05), .2, gold)
        m.beam((0, s*57.2, z+3.0), (0, s*54.9, z+3.05), .15, gold)
        m.beam((-2.82, s*54.9, z+3.05), (2.82, s*54.9, z+3.05), .13, gold)
        for k in (-1, 1):
            m.beam((k*2.82, s*54.9, z+3.05), (k*2.82, s*54.9, z+12.1), .1, gold)
    for j in range(-10, 11):
        if m.detail or j % 2 == 0:
            m.cap(rectangle(0, j*4.572, 48.77, .3 if j % 10 else .42), z+.1, white)
    if m.detail:
        for j in range(-49, 50):
            if j % 5:
                for x in (-6.1, 6.1):
                    m.cap(rectangle(x, j*.9144, .7, .16), z+.1, white)


def bowl(m):
    f = FIELD+.85
    # The continuous lower ring. Low orange wall around the field.
    ring = [(34, -58), (34, 56), (29, 61), (-29, 61), (-34, 56), (-34, -58), (-29, -64.5), (29, -64.5)]
    for a, b in edges(ring):
        m.quad((*b, FIELD-.4), (*a, FIELD-.4), (*a, f), (*b, f), ORANGE)
    tier(m, (-29, 61, f), (29, 61, f), (-34, 84, 8.6), (34, 84, 8.6), 9, aisles=8)
    tier(m, (-29, -64.5, f), (29, -64.5, f), (-36, -84, 7.4), (36, -84, 7.4), 8, aisles=8)
    m.quad((6, -64.4, FIELD), (-6, -64.4, FIELD), (-6, -64.4, f-.05), (6, -64.4, f-.05), BLUE)
    entries = [.076+.1694*i for i in range(6)]
    for s in (-1, 1):
        P = lambda x, y, z: (s*x, y, z)
        # Sideline: a shallow lower rake, then the steeper upper deck.
        tier(m, P(34, 43, f), P(34, -41, f), P(53.5, 43, 8.1), P(53.5, -41, 8.1), 9, aisles=12)
        for y0, y1 in ((56, 68), (-58, -64)):
            e = 43 if y0 > 0 else -41
            tier(m, P(34, e, f), P(34, y0, f), P(53.5, e, 8.1), P(53.6, y1, 8.2), 9, aisles=2)
            corner = [P(53.5, e, 8.1), P(53.6, y1, 8.2), P(63, e, 12.7)]
            m.tri(*(corner if s*y0 < 0 else corner[::-1]), "bdbbb4")
        tier(m, P(34, 56, f), P(29, 61, f), P(53.6, 68, 8.2), P(34, 84, 8.6), 9, aisles=3)
        tier(m, P(34, -58, f), P(29, -64.5, f), P(53.6, -64, 8.2), P(36, -84, 7.4), 9, aisles=3)
        back, top = (92, 28.9) if s > 0 else (83, 22.9)
        k = (63-53.5)/(back-53.5)
        tier(m, P(53.5, 43, 8.3), P(53.5, -41, 8.3), P(63, 43, 12.7), P(63, -41, 12.7), 9,
             portals=entries, at=.42)
        tier(m, P(63, 43, 12.7), P(63, -41, 12.7), P(back, 43, top), P(back, -41, top), 14 if s > 0 else 10,
             aisles=12, portals=entries, at=.37 if s > 0 else .5)
        # Corner decks turn outward above orange wedge walls.
        rim = [(92, 43, 28.9), (79.8, 75.5, 28.9)] if s > 0 else [(83, 43, 22.9), (70.5, 75, 24.2)]
        tier(m, P(63, 43, 12.7), P(53.6, 68, 14.3), P(*rim[0]), P(*rim[1]), 14, aisles=4, portals=(.25, .75), at=.4)
        rim = [(92, -41, 28.9), (72.6, -87, 28.9)] if s > 0 else [(83, -41, 22.9), (72.6, -87, 28.9)]
        tier(m, P(63, -41, 12.7), P(53.6, -62, 13.6), P(*rim[0]), P(*rim[1]), 14, aisles=4, portals=(.25, .75), at=.4)
        for y0, y1, z in ((43, 68, 14.3), (-41, -62, 13.6)):
            face(m, P(63, y0, 12.4), P(53.6, y1, 7), P(53.6, y1, z+1), P(63, y0, 13.7), ORANGE)
        # Cut end of the sideline deck beside the north stand.
        face(m, P(53.6, 68, 6), P(*((79.8, 75.5) if s > 0 else (70.5, 75)), 6),
             P(*((79.8, 75.5, 29.9) if s > 0 else (70.5, 75, 25.2))), P(53.6, 68, 15.3), CONCRETE)
        tier(m, P(53.6, -62, 13.6), P(34, -80, 10.8), P(72.6, -87, 28.9), P(48, -112, 28.9), 14, aisles=4, portals=(.25, .75), at=.4)
        face(m, P(53.6, -62, 7.6), P(34, -80, 6), P(34, -80, 11.9), P(53.6, -62, 14.7), ORANGE)
    # Two-deck south end, enclosed over a shaded concourse.
    tier(m, (-34, -80, 10.8), (34, -80, 10.8), (-40, -92, 17.2), (40, -92, 17.2), 8, aisles=8)
    tier(m, (-40, -92, 18.2), (40, -92, 18.2), (-48, -112, 28.9), (48, -112, 28.9), 9, aisles=8,
         portals=(.18, .39, .61, .82), at=.12)
    face(m, (34, -80, 9.2), (-34, -80, 9.2), (-34, -80, 11.9), (34, -80, 11.9), ORANGE)
    m.quad((36, -84, 5.6), (-36, -84, 5.6), (-36, -84, 13), (36, -84, 13), DARK)
    if m.detail:
        for i in range(9):
            m.box(-32+8*i, -81.6, 4.6, .8, .8, 5.6, CONCRETE)


def shell(m):
    """Outer raker shell of the east and south decks, capped by an orange rail."""
    rim = [(48, -112), (72.6, -87), (92, -41), (92, 43), (79.8, 75.5)]
    foot = [(46, -106), (67, -83.5), (85, -39.5), (85, 41.5), (73.5, 72.5)]
    ground = [-1, -1, -1, 1, 4, 6]
    for i, ((a, b), (c, d)) in enumerate(zip(zip(rim, rim[1:]), zip(foot, foot[1:]))):
        m.quad((*a, 27), (*b, 27), (*b, 30), (*a, 30), CONCRETE)
        face(m, (*b, 28.8), (*a, 28.8), (*a, 30.05), (*b, 30.05), ORANGE)
        m.quad((*c, 19.5), (*d, 19.5), (*b, 27), (*a, 27), SHADE)
        w = m.wall(c, d)
        m.quad(w.pt(0, -1), w.pt(w.length, -1), w.pt(w.length, 19.5), w.pt(0, 19.5), BRICK)
        n = max(3, round(w.length/6.9))
        for z in (6.6, 10.8, 15):
            w.panel(w.length/2, z+3.3, w.length, .7, CONCRETE, .1)
            for j in range(n):
                s = w.length*(j+.5)/n
                on = (5*j+3*i+int(z)) % 7 == 0
                if m.detail:
                    for k in (-1, 1):
                        w.panel(s+k*1.35, z+1, 1.5, 1.9, ROOM if on and k > 0 else PANE, .09)
                elif on:
                    w.panel(s+1.35, z+1, 1.5, 1.9, ROOM, .09)
        if m.detail:
            for j in range(n+1):
                p, q = along(c, d, j/n), along(a, b, j/n)
                pier(m, w, w.length*j/n, -1, .8, .9, 20.5, CONCRETE, .3)
                m.beam((*p, 18.6), (*q, 26.9), .48, CONCRETE, 3)


def south(m):
    # Open ramp gallery along Stadium Road, brick only at its solid ends.
    plan = rectangle(-.2, -119.5, 107.6, 15)
    m.prism(plan, -1, 20.9, DARK, CONCRETE)
    m.box(0, -115.2, 20.9, 100, 7, 4.2, CONCRETE)
    for i, w in enumerate(m.walls(plan)):
        if i == 2:
            continue
        for z, h in ((-1, 4.6), (4.2, 1.5), (11.6, 1.6), (19.2, 1.75)):
            pier(m, w, w.length/2, z, w.length+.8, .8, h, BRICK if z < 0 else CONCRETE, .1)
        n = 16 if i == 0 else 2
        for j in range(n+1):
            if m.detail or i or j in (0, 1, n-1, n):
                pier(m, w, w.length*j/n, -1, .95, .85, 21.5, CONCRETE, .12)
        for j in ((0, n-1) if i == 0 else (0,)):
            w.panel(w.length*(j+.5)/n, 5, w.length/n, 14.8, BRICK, .2)
        if m.detail and i == 0:
            for j in range(1, n-1):
                for z in (5.7, 13.2):
                    w.panel(w.length*(j+.5)/n, z, 5.9, .9, SHADE, .05)
                    if (j*3+int(z)) % 8 == 0:
                        w.panel(w.length*(j+.5)/n, z+4.6, 1.1, .3, lit("ffd7a0"), .06)
    m.quad((48, -112, 27), (-48, -112, 27), (-48, -112, 28), (48, -112, 28), CONCRETE)
    face(m, (-48, -112, 24), (48, -112, 24), (48, -112, 30.05), (-48, -112, 30.05), CONCRETE)
    m.quad((48, -111.9, 28.8), (-48, -111.9, 28.8), (-48, -111.9, 30.05), (48, -111.9, 30.05), ORANGE)
    # West return of the south deck, above the football entrance.
    a, b = (-72.6, -87), (-48, -112)
    face(m, (*a, 24), (*b, 24), (*b, 30.05), (*a, 30.05), CONCRETE)
    m.quad((-68, -83, 6), (-46, -106, 6), (*b, 24), (*a, 24), SHADE)
    # Long board on the south rim. No artwork on the panel.
    m.box(-.8, -113.6, 25, 43.6, 3.2, 16.2, "dfe2e2", top=STEEL)
    m.wall((21, -112), (-22.6, -112)).panel(21.8, 30.7, 42.4, 9.9, display("35598f"), .1)
    m.wall((21, -112), (-22.6, -112)).panel(21.8, 30.1, 43.6, .5, BLUE, .14)
    for x, h in ((-8.4, 48.1), (-.4, 51.2), (7.6, 48.1)):
        m.beam((x, -113.4, 41.2), (x, -113.4, h), .16, STEEL, 4, .08)
    if m.detail:
        for i in range(8):
            x = -20+5.5*i
            m.beam((x, -115.2, 38), (x, -118, 25.1), .16, STEEL, 4)


def north(m):
    # Club seats slung beneath the upper deck, with glass lounges behind.
    near = [(-45, 65.5), (-33, 76), (33, 76), (45, 65.5)]
    far = [(-52, 72), (-36, 84), (36, 84), (52, 72)]
    deck = [(-46.6, 68), (-35.7, 80.3), (35.7, 80.3), (46.6, 68)]
    rim = [(-68.2, 88.6), (-49.4, 110), (49.4, 110), (68.2, 88.6)]
    core = [(-62, 87), (-46.5, 104.5), (46.5, 104.5), (62, 87)]
    for i in range(3):
        a, b, c, d = near[i], near[i+1], far[i], far[i+1]
        tier(m, (*a, 10.6), (*b, 10.6), (*c, 14.3), (*d, 14.3), 7, aisles=2 if i != 1 else 8, tint="d9673c")
        face(m, (*a, 8.6), (*b, 8.6), (*b, 11.4), (*a, 11.4), BLUE)
        m.quad((*d, 9), (*c, 9), (*a, 8.6), (*b, 8.6), SHADE)
        m.quad((*d, 8), (*c, 8), (*c, 14.3), (*d, 14.3), DARK)
        w = m.wall(d, c)
        n = 9 if i == 1 else 3
        m.quad(w.pt(0, 14.3), w.pt(w.length, 14.3), w.pt(w.length, 20), w.pt(0, 20), PANE)
        for j in range(n):
            if (j*4+i) % 7 == 0:
                w.panel(w.length*(j+.5)/n, 14.9, w.length/n-1.2, 2.3, ROOM, .06)
            if m.detail:
                pier(m, w, w.length*j/n, 14.3, .7, .7, 5, CONCRETE, .2)
        # Upper deck and its sloped concrete underside.
        a, b, c, d = deck[i], deck[i+1], rim[i], rim[i+1]
        tier(m, (*a, 19.9), (*b, 19.9), (*c, 37.2), (*d, 37.2), 14, aisles=12 if i == 1 else 4,
             portals=[(j+.5)/6 for j in range(6)] if i == 1 else (.5,), at=.4)
        face(m, (*a, 18), (*b, 18), (*b, 20.8), (*a, 20.8), ORANGE)
        e, g = core[i], core[i+1]
        m.quad((*b, 18), (*a, 18), (*c, 33.2), (*d, 33.2), SHADE)
        m.quad((*d, 33.2), (*c, 33.2), (*c, 38.6), (*d, 38.6), CONCRETE)
        face(m, (*c, 37), (*d, 37), (*d, 38.65), (*c, 38.65), ORANGE) if i != 1 else \
            m.quad((*c, 37), (*d, 37), (*d, 38.65), (*c, 38.65), ORANGE)
        # Open concourses with brick at street level.
        w = m.wall(g, e)
        m.quad(w.pt(0, 6), w.pt(w.length, 6), w.pt(w.length, 31.5), w.pt(0, 31.5), DARK)
        m.quad(w.pt(0, 6, .2), w.pt(w.length, 6, .2), w.pt(w.length, 14, .2), w.pt(0, 14, .2), BRICK)
        for z in (14, 20.4, 26.8):
            pier(m, w, w.length/2, z, w.length, 2.4, 1.5, CONCRETE, 1)
        n = 14 if i == 1 else 4
        for j in range(n+1):
            if m.detail or j in (0, n):
                pier(m, w, w.length*j/n, 6, .9, 1.1, 25, CONCRETE, .7)
            if m.detail:
                p, q = along(g, e, j/n), along(d, c, j/n)
                m.beam((*p, 28), (*q, 33), .5, CONCRETE, 3)
            if j < n and m.detail:
                w.panel(w.length*(j+.5)/n, 8.7, 3.4, 3.7, DARK if j % 3 else PANE, .26)
                if (j*5+i) % 9 == 0:
                    w.panel(w.length*(j+.5)/n, 24.7, 1.3, .3, lit("ffd7a0"), .08)
    for s in (-1, 1):
        x = lambda p: (s*p[0], p[1])
        a, b, c = deck[3], core[3], rim[3]
        # Sawtooth cut beside the open north corners.
        face(m, (*x(a), 18), (*x(c), 33.2), (*x(c), 38.65), (*x(a), 20.9), CONCRETE)
        face(m, (*x(far[3]), 8), (*x(b), 8), (*x(b), 28.5), (*x(far[3]), 20.5), SHADE)
        # Low corner buildings beside the gates.
        flank = [(s*u, v) for u, v in ((66, 91), (73, 95), (68, 106), (74, 114), (79, 122), (63, 127), (55, 109), (56, 103))]
        if s < 0:
            flank.reverse()
        m.prism(flank, 6, 13.6, BRICK, "dedcd4")
        for i, w in enumerate(m.walls(flank)):
            w.panel(w.length/2, 12.5, w.length, 1.1, CONCRETE, .08)
            if m.detail and w.length > 8:
                n = round(w.length/4)
                for j in range(n):
                    w.panel(w.length*(j+.5)/n, 9.3, 2, 2.3, ROOM if (j+i) % 5 == 0 else PANE, .07)
        ramp(m, s*38.6, 123.6, s)
    # Upright board. Posts carry it down behind the last row.
    m.box(.8, 110.6, 33.5, 23, 3, 17, "e1e4e5", top=STEEL)
    w = m.wall((-10.7, 109.1), (12.3, 109.1))
    w.panel(11.5, 48, 23, 2.5, BLUE, .08)
    w.panel(11.5, 39.7, 13.4, 7.8, display("4c7cb8"), .1)
    for u in (2.4, 20.6):
        w.panel(u, 39.7, 4, 7.8, display("d8733f"), .1)
    entrance(m)


def ramp(m, x, y, s):
    """Spiral pedestrian ramp. The surveyed top turn climbs from +16.9 to +23.6."""
    n = 20 if m.detail else 12
    turns = 2
    inner, outer = 8.6, 15
    start = -pi/2

    def at(i, r):
        a = start-s*2*pi*i/n
        return x+r*cos(a), y+r*sin(a)
    for i in range(n*turns):
        z, t = 10.2+6.7*i/n, 10.2+6.7*(i+1)/n
        a, b, c, d = at(i, inner), at(i, outer), at(i+1, inner), at(i+1, outer)
        if s > 0:
            a, b, c, d, z, t = c, d, a, b, t, z
        m.quad((*a, z), (*b, z), (*d, t), (*c, t), CONCRETE)
        if i < n or m.detail:
            m.quad((*c, t-.6), (*d, t-.6), (*b, z-.6), (*a, z-.6), SHADE)
        face(m, (*b, z-.6), (*d, t-.6), (*d, t+1.1), (*b, z+1.1), CONCRETE)
        m.quad((*c, t-.6), (*a, z-.6), (*a, z+1.1), (*c, t+1.1), CONCRETE)
    for i in range(0, n, 4 if m.detail else 7):
        m.column(*at(i, 11.8), 6, .5, 10.8+6.7*i/n-.5, CONCRETE, 6)
    if m.detail:
        for a, r in ((.4, 3.2), (2.5, 4), (4.6, 3)):
            m.tree(x+r*cos(a), y+r*sin(a), 8.8, 9.5, "")


def entrance(m):
    # Brick lift tower, two-storey lobby and a glazed barrel vault to the north.
    m.box(1.2, 112.6, 6, 15.5, 4.4, 22.2, BRICK, top=CONCRETE)
    tower = rectangle(1.2, 120, 17.4, 11.4)
    m.prism(tower, 6, 31, BRICK, "d8d5cb")
    for i, w in enumerate(m.walls(tower)):
        w.panel(w.length/2, 29.6, w.length, 1.4, CONCRETE, .1)
        if i != 0:
            for j, z in enumerate((17.8, 21.8, 27.4)):
                for k in range(3):
                    if m.detail or (i+j+k) % 4 == 0:
                        w.panel(w.length*(k+.5)/3, z, w.length/3-1.2, 2.1, ROOM if (i+j+k) % 4 == 0 else PANE, .08)
                if m.detail:
                    w.panel(w.length/2, z-.8, w.length, .45, CONCRETE, .1)
    m.box(1.2, 128.2, 6, 21, 6, 10.4, BRICK, top=CONCRETE)
    lobby = rectangle(1.6, 138, 27, 13.6)
    facade(m, lobby, 6, 20.3, BRICK, CONCRETE, bay=5.4, pier=.9, floors=2, belt=.8, cap="d8d5cb", crown=CONCRETE)
    for i, w in enumerate(m.walls(lobby)):
        if i == 0:
            continue
        n = 5 if i == 2 else 2
        for j in range(n):
            for z, h in ((8.9, 3.3), (14.2, 3)):
                if m.detail or (j+i) % 3 == 0:
                    w.panel(w.length*(j+.5)/n, z, 3.4, h, ROOM if (j+i+int(z)) % 3 == 0 else PANE, .12)
    # Barrel vault, axis north-south.
    r, x0, z0, n = 5.6, 1.4, 19.8, 12 if m.detail else 8
    arc = [(x0+r*cos(pi*i/n), z0+r*sin(pi*i/n)) for i in range(n+1)]
    pane = curved_glass("86b7ba")
    for (a, za), (b, zb) in zip(arc, arc[1:]):
        m.quad((a, 143, za), (a, 152, za), (b, 152, zb), (b, 143, zb), pane)
        m.tri((x0, 152, z0), (b, 152, zb), (a, 152, za), pane)
        m.tri((x0, 143, z0), (a, 143, za), (b, 143, zb), pane)
    m.prism(rectangle(x0, 148.4, 11.2, 7.2), 6, z0, glass("6f9da2"), cap=False)
    front = m.wall((x0+5.6, 152), (x0-5.6, 152))
    front.panel(5.6, 8.9, 6, 3, ROOM, .09)
    for u in ((0, 2.8, 5.6, 8.4, 11.2) if m.detail else (0, 11.2)):
        front.box(u, 6, .36, .4, 13.8, WHITE, .1)
    front.box(5.6, 12.4, 12.6, 2.6, .5, WHITE, 1.1)
    if m.detail:
        rib = [(x0+(a-x0)*1.015, z0+(z-z0)*1.015+.03) for a, z in arc]
        for y in (143.3, 146.1, 149, 151.8):
            for (a, za), (b, zb) in zip(rib, rib[1:]):
                m.quad((a, y-.14, za), (a, y+.14, za), (b, y+.14, zb), (b, y-.14, zb), WHITE)


def press(m):
    """West skybox building, bent twice along the sideline."""
    NF, NB = (-70.5, 81), (-97.5, 89.6)
    SF, SB = (-71, -75.5), (-98.5, -86.4)

    def line(o):
        """Field-side line set back by o metres, listed north to south."""
        return [along(NF, NB, o/28.3), (-85.5-o, 48.2), (-85.5-o, -40), along(SF, SB, o/29.6)]
    back = [SB, (-115.6, -48), (-115.6, 49), NB]
    body = lambda o: (line(o)+back)[::-1]

    m.prism(body(1.5), 2, 30.4, DARK, cap=False)
    m.prism(body(8), 30.4, 42.2, PANE, cap=False)
    # Suspended club deck.
    lip, rear, wall = line(-3), line(8), line(1.5)
    for i in range(3):
        a, b, c, d = lip[i], lip[i+1], rear[i], rear[i+1]
        tier(m, (*a, 31.4), (*b, 31.4), (*c, 37.4), (*d, 37.4), 8, aisles=4 if i != 1 else 11, tint="6d7fa8")
        face(m, (*a, 29.8), (*b, 29.8), (*b, 32.1), (*a, 32.1), CONCRETE)
        c, d = wall[i], wall[i+1]
        m.quad((*c, 28), (*d, 28), (*b, 29.8), (*a, 29.8), SHADE)
        w = m.wall(d, c)
        for j in range(round(w.length/7)):
            if m.detail:
                pier(m, w, 3.5+7*j, 20, .9, .9, 9.5, CONCRETE, .3)
    for p, q in ((lip[0], rear[0]), (rear[3], lip[3])):
        face(m, (*p, 29.8 if p in lip else 30.4), (*q, 30.4 if q in rear else 29.8),
             (*q, 38 if q in rear else 32.1), (*p, 38 if p in rear else 32.1), CONCRETE)
    # Low glazed lounge at midfield.
    m.box(-83.4, 3.7, 21.5, 4.4, 46, 5.6, PANE, top=WHITE)
    lounge = m.wall((-81.2, -19.3), (-81.2, 26.7))
    lounge.panel(23, 21.5, 46, 1.9, WHITE, .06)
    for j in range(16):
        if j % 5 == 2:
            lounge.panel(46*(j+.5)/16, 23.8, 2.3, 2.3, ROOM, .06)
        if m.detail:
            lounge.panel(46*j/16+.1, 23.4, .18, 3.5, WHITE, .09)
    # Two suite floors. Pale spandrels, dark glass and scattered occupied rooms.
    m.prism(body(0), 42.2, 47.9, CREAM, "a6a49e", bottom=True)
    high = line(0)+[along(SF, SB, .62), (-102, -44), (-102, 51), along(NF, NB, .62)]
    m.prism(high[::-1], 47.9, 50.4, CREAM, "8e8f8d")
    front = line(0)
    lines = list(zip(front[1:], front))
    for i, (a, b) in enumerate(lines):
        w = m.wall(a, b)
        c = w.length/2
        w.panel(c, 42.2, w.length, 8.2, PANE, .06)
        w.panel(c, 42.2, w.length, 1.5, WHITE, .16)
        w.panel(c, 46.5, w.length, 1.5, WHITE, .16)
        w.box(c, 50.4, w.length, 1.1, 3.3, WHITE, -.4)
        w.panel(c, 50.3, w.length, .9, "c8d0d2", .22)
        n = round(w.length/3.4)
        for j in range(n):
            s = w.length*(j+.5)/n
            for f, z in enumerate((43.9, 48.2)):
                if (j*7+f*5+i*3) % 11 < 2:
                    w.panel(s, z+.1, w.length/n-.5, 2, ROOM, .1)
            if m.detail:
                w.panel(w.length*j/n+.12, 43.7, .2, 6.7, WHITE, .13)
        # Field lighting on the roof edge.
        for j in range(3 if i != 1 else 8):
            s = w.length*(j+.5)/(3 if i != 1 else 8)
            lamp(m, w, s, 53.7, 1.0, -.4)
    # End parapets and the raised middle block.
    for a, b in ((NF, NB), (SB, SF)):
        w = m.wall(a, b) if a == SB else m.wall(b, a)
        face(m, w.pt(0, 47.9, 0), w.pt(w.length, 47.9, 0), w.pt(w.length, 53.7, 0), w.pt(0, 53.7, 0), CREAM)
    m.box(-110.6, 2, 1, 17.6, 64, 50.3, CREAM, top="8a8a87", bottom=False)
    west_front(m, body(0))
    # Rooftop plant.
    for x, y, w, d, h in ((-97, 5, 7, 13, 3.6), (-95, 27, 6, 10, 2.6), (-95, -16, 6, 12, 3.2), (-94, 56, 5, 9, 2.2)):
        mechanical(m, x, y, 50.4, w, d, h, STEEL)
    m.box(-98, 0, 50.4, 4, 4, 7.4, CREAM)
    m.box(-108, -12, 51.3, 5, 9, 1.8, STEEL)
    # Brick lift core with its vertical glazed slot.
    core = rectangle(-125.5, 18.5, 12.4, 14)
    m.prism(core, 2, 57.2, BRICK, "b9b5ab")
    for i, w in enumerate(m.walls(core)):
        w.panel(w.length/2, 55.8, w.length, 1.4, CONCRETE, .1)
        if i != 1:
            w.panel(w.length/2, 10, 2.8, 43, PANE, .09)
            for j in range(9):
                if (j*4+i) % 9 < 2:
                    w.panel(w.length/2, 11.2+4.6*j, 2.4, 2.6, ROOM, .13)
                if m.detail:
                    w.panel(w.length/2, 10+4.6*j, 3, .3, WHITE, .15)


def west_front(m, plan):
    """Brick piers and open galleries below, cream wall with punched windows above."""
    walls = m.walls(plan)
    rows = []
    for w in walls:
        x, y = w.xy(w.length/2, 5)
        if x < -96:
            rows.append(w)
    mid = [m.wall((-119.4, 34), (-119.4, -30))]
    ends = [m.wall((-70.5, 81), (-97.5, 89.6)), m.wall((-98.5, -86.4), (-71, -75.5))]
    for i, w in enumerate(rows+mid+ends):
        n = max(2, round(w.length/9.2))
        step = w.length/n
        w.panel(w.length/2, 30.4, w.length, 17.5, CREAM, .12)
        w.panel(w.length/2, 1, w.length, 34, DARK, .04)
        for z in (11.6, 17.6, 23.6, 29.6):
            pier(m, w, w.length/2, z, w.length, .9, 1.2, CONCRETE, .3)
        for j in range(n+1):
            s = min(max(j*step, 1.4), w.length-1.4)
            pier(m, w, s, 1, 2.8, 1.5, 31, BRICK, .45)
        pier(m, w, w.length/2, 32, w.length+.4, 1.7, 1.3, CREAM, .5)
        for j in range(n):
            s = (j+.5)*step
            for f, z in enumerate((35, 39.4, 43.8)):
                on = (j*5+f*3+i*2) % 9 == 0
                if m.detail:
                    for k in (-1, 1):
                        w.panel(s+1.7*k, z, 2.4, 2.1, ROOM if on and k > 0 else PANE, .2)
                else:
                    if on:
                        w.panel(s+1.7, z, 2.4, 2.1, ROOM, .24)
                    w.panel(s, z, 5.8, 2.1, PANE, .2)
            if m.detail:
                w.panel(s, 6, step-3.4, 4.6, glass("445962"), .1)
                if (j+i) % 3 == 0:
                    w.panel(s, 16.8, 1.4, .3, lit("ffd7a0"), .1)


def lamp(m, w, s, z, stem, out):
    """A two-row floodlight bank facing the field."""
    if m.detail:
        for k in (-1, 1):
            m.beam(w.pt(s+k*1.4, z-.2, out), w.pt(s+k*1.4, z+stem, out), .12, STEEL, 3)
    w.box(s, z+stem-.5, 4.4, .3, 1.5, STEEL, out)
    w.panel(s, z+stem-.4, 4.1, .55, lit("fff7e2"), out+.2)
    w.panel(s, z+stem+.32, 4.1, .55, lit("fff7e2"), out+.2)


def athletics(m):
    """Football entrance at the southwest corner: tall brick blade and glass hall."""
    hall = [(-91, -92), (-84, -104), (-74, -107), (-60, -97), (-80, -80)]
    m.prism(hall, 3, 15.2, glass("6d8f9b"), "dfe0dc")
    for i, w in enumerate(m.walls(hall)):
        w.panel(w.length/2, 14, w.length, 1.2, WHITE, .1)
        if i in (0, 1):
            w.panel(w.length/2, 6, 5, 3.4, ROOM, .1)
        if m.detail:
            n = round(w.length/2.6)
            for j in range(n+1):
                w.panel(min(max(w.length*j/n, .1), w.length-.1), 3, .2, 11, WHITE, .12)
            w.panel(w.length/2, 9.8, w.length, .25, WHITE, .13)
    blade = [(-78.5, -111), (-73, -117), (-57, -101), (-62, -95.5)]
    m.prism(blade, 3, 21.2, BRICK, "d9d8d2")
    for w in m.walls(blade):
        w.panel(w.length/2, 20.5, w.length, .7, metal("9ab3b2"), .08)
    w = m.wall(blade[1], blade[2])
    w.panel(w.length-4, 8, 4.5, 11, PANE, .09)
    if m.detail:
        w.panel(w.length-4, 13, 4.5, .3, WHITE, .12)
        entry = m.wall(hall[0], hall[1])
        for j in range(4):
            entry.box(entry.length/2, 5, 9, 1.0, 1.0-.25*j, CONCRETE, .6+.7*j)
    m.box(-86.5, -100, 9.6, 9, 3.4, .5, WHITE, -1.04)


def build(m):
    gridiron(m, FIELD)
    bowl(m)
    shell(m)
    south(m)
    north(m)
    press(m)
    athletics(m)
    # Three tall lighting frames on the east rim.
    for y in (-41.6, 2.4, 44):
        w = m.wall((92.4, y+3.4), (92.4, y-3.4))
        for s in (.6, 6.2):
            m.beam(w.pt(s, 27), w.pt(s, 45), .24, STEEL, 4)
        if m.detail:
            for z in (30, 33.4, 36.8):
                m.beam(w.pt(.6, z), w.pt(6.2, z+3.4), .12, STEEL, 4)
        for z in (40.4, 42.1, 43.8):
            w.box(3.4, z, 6.8, .5, 1.3, STEEL)
            w.panel(3.4, z+.25, 6.3, .8, lit("fff7e2"), .3)
    for x, y in ((-50, 0), (50, 0), (0, 66), (0, -72)):
        m.light(x, y, 14, 46, "ffe9c4")
    m.light(1.4, 154, 10, 14, "ffcf94")
    m.light(-88, -106, 8, 13, "ffcf94")
