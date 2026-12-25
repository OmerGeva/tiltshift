"""Suzzallo Library: the 1926 west wing, 1935 south wing and 1963 addition.

Plan and roof levels were measured from the USGS WA_KingCo_1_2021 lidar.
Local +X runs east through the building, +Y runs north along the ridge of the
great reading room. The elevations below are survey metres; e() moves them
to the local ground. The attached Allen Library is a separate building.
"""
from math import atan, cos, sin, pi, sqrt, tan
import mapbox_earcut as earcut
import numpy as np
from art import (ashlar, brick, curtain, glass, metal, shingle, warm,
                 rectangle, edges)

GROUND = 47.25  # the map's smoothed terrain at the model origin


def e(z):
    return z-GROUND


PLACE = dict(
    name="Suzzallo Library",
    at=[-122.30850423, 47.65585444],
    angle=-10.24,
    group="attraction",
    detail=62,
    replace=[],
    view=[4, -8, 12, 18.35, 57, 60],
)

STONE = ashlar("d9ccbc")
TRIM = "e3d6c6"
SHADE = "b9aa9b"
BRICK = brick("a27a69")
SLATE = shingle("9aa69e")
COPPER = metal("5fa18c")
PANE = glass("3d5260")
GOLD = warm("6f6350")
DOOR = warm("5f4430")
CONCRETE = "cfcabd"
FIN = "dcd7ca"
ROOF = "b9b7af"
GRID = curtain("4a5f69")

RIDGE = -2.0            # ridge line of the west wing
NORTH, SOUTH = 29.1, -34.7   # apex of each hipped apse
FIRST, BAY = 26.55, 5.31     # northern pinnacle and measured bay spacing


# ---------------------------------------------------------------- helpers

def bar(wall, s, z, w, depth, h, tint, out=0, top=None):
    """A box on a wall. Undersides are never visible, so they are omitted."""
    wall.model.box(*wall.xy(s, out), z, w, depth, h, tint, wall.angle, top, False)


def pointed(w, h, n=5, grow=0.0, rise=1.3):
    """Outline of a pointed opening from lower left, counterclockwise."""
    a = w/2
    r = a*rise
    c = (a*a-r*r)/(2*a)
    R = a-c+grow
    top = sqrt(R*R-c*c)
    end = atan(top/-c) if c < 0 else pi/2
    spring = h-r
    right = [(c+R*cos(end*i/n), spring+R*sin(end*i/n)) for i in range(n+1)]
    left = [(-x, z) for x, z in reversed(right[:-1])]
    return [(-a-grow, 0), (a+grow, 0)] + right + left


def face(wall, path, tint, out):
    pts = np.array(path, dtype=np.float64)
    idx = earcut.triangulate_float64(pts, np.array([len(pts)], dtype=np.uint32))
    for tri in idx.reshape(-1, 3):
        wall.model.tri(*[wall.pt(*path[i], out) for i in tri], tint)


def screen(wall, s0, s1, z0, z1, openings, tint, out, back, reveal):
    """A masonry sheet with real pointed openings and deep reveals."""
    points = [(s0, z0), (s1, z0), (s1, z1), (s0, z1)]
    ends = [4]
    for path in openings:
        points += path
        ends.append(len(points))
    idx = earcut.triangulate_float64(np.array(points, dtype=np.float64),
                                     np.array(ends, dtype=np.uint32))
    m = wall.model
    for tri in idx.reshape(-1, 3):
        m.tri(*[wall.pt(*points[i], out) for i in tri], tint)
    for path in openings:
        for (a, b), (c, d) in edges(path):
            m.quad(wall.pt(a, b, back), wall.pt(c, d, back),
                   wall.pt(c, d, out), wall.pt(a, b, out), reveal)


def band(wall, inner, outer, tint, out, back=None):
    """A stone moulding between two outlines, open at the sill."""
    m = wall.model
    pairs = list(zip(inner[1:]+inner[:1], outer[1:]+outer[:1]))
    for (a, b), (c, d) in zip(pairs, pairs[1:]):
        m.quad(wall.pt(*a, out), wall.pt(*b, out), wall.pt(*d, out), wall.pt(*c, out), tint)
        if back is not None:
            m.quad(wall.pt(*b, out), wall.pt(*b, back), wall.pt(*d, back), wall.pt(*d, out), tint)


def shift(path, s, z):
    return [(s+x, z+y) for x, y in path]


def spire(m, x, y, z, w, h, tint, angle=0):
    """A square pinnacle: shaft below, pyramid above."""
    shaft = h*.42
    m.box(x, y, z, w, w, shaft, tint, angle, top=False, bottom=False)
    a = rectangle(x, y, w*1.25, w*1.25, angle)
    for p, q in edges(a):
        m.tri((*p, z+shaft), (*q, z+shaft), (x, y, z+h), tint)


def ring_wall(m, chain, thick, z0, z1, tint, centre):
    """A thin parapet on an open chain, with a coping and an inner face."""
    cx, cy, r = centre
    k = (r-thick)/r
    inner = [(cx+(x-cx)*k, cy+(y-cy)*k) for x, y in chain]
    for a, b, c, d in zip(chain, chain[1:], inner, inner[1:]):
        m.quad((*a, z0), (*b, z0), (*b, z1), (*a, z1), tint)
        m.quad((*d, z0), (*c, z0), (*c, z1), (*d, z1), tint)
        m.quad((*a, z1), (*b, z1), (*d, z1), (*c, z1), tint)


def apse(r, y0, d):
    t = r*tan(pi/8)
    path = [(r, 0), (r, t), (t, r), (-t, r), (-r, t), (-r, 0)]
    path = [(RIDGE+x, y0+d*y) for x, y in path]
    return path if d > 0 else path[::-1]


def gothic(wall, s, z, w, h, out, lights, detail, n):
    """Two lancets under a tracery eye. `lights` holds the lit lancets."""
    m = wall.model
    face(wall, shift(pointed(w, h, n), s, z), PANE, out)
    lancet = w*.36
    for k, side in enumerate((-1, 1)):
        if k in lights:
            wall.panel(s+side*w*.245, z+.35, lancet, h*.62, GOLD, out+.05)
    if not detail:
        wall.panel(s, z, .3, h*.8, TRIM, out+.1)
        return
    bar(wall, s, z, .26, .24, h*.72, TRIM, out+.12, top=False)
    for side in (-1, 1):
        # Sub-arches, then thin bars across the leaded glass.
        inner = pointed(w*.40, h*.20, 3)
        outer = pointed(w*.40, h*.20, 3, grow=.12)
        band(wall, shift(inner, s+side*w*.245, z+h*.585)[0:],
             shift(outer, s+side*w*.245, z+h*.585), TRIM, out+.16)
        for j in (1, 2, 3):
            wall.panel(s+side*w*.245, z+h*.155*j, w*.42, .09, "83796d", out+.09)
    eye = z+h-w*.47
    for i in range(8):
        a, b = 2*pi*i/8, 2*pi*(i+1)/8
        q = [(s+r*cos(t), eye+r*sin(t)) for t, r in
             ((a, w*.17), (a, w*.235), (b, w*.235), (b, w*.17))]
        m.quad(*[wall.pt(*p, out+.16) for p in q], TRIM)


# ---------------------------------------------------------------- west wing

def west_wing(m):
    d = m.detail
    n = 5 if d else 2
    x0, x1 = -10.75, 7.3
    top = e(72.8)

    # Solid behind the masonry screens. Slopes measure 1.2 m per metre.
    m.prism([(x0, SOUTH-.5), (x1, SOUTH-.5), (x1, NORTH+.4), (x0, NORTH+.4)],
            e(43.5), top, BRICK, cap=SHADE)
    apex = e(82.4)
    for x in (-10, 6):
        p, q = ((x, NORTH), (x, SOUTH)) if x < 0 else ((x, SOUTH), (x, NORTH))
        r, s = ((RIDGE, SOUTH), (RIDGE, NORTH)) if x < 0 else ((RIDGE, NORTH), (RIDGE, SOUTH))
        m.quad((*p, top), (*q, top), (*r, apex), (*s, apex), SLATE)
    m.tri((6, NORTH, top), (-10, NORTH, top), (RIDGE, NORTH, apex), STONE)
    m.tri((-10, SOUTH, top), (6, SOUTH, top), (RIDGE, SOUTH, apex), STONE)

    # The two chamfered ends, each with a raised drum behind its balustrade.
    for y0, sign in ((NORTH, 1), (SOUTH, -1)):
        big, drum = apse(5.45, y0, sign), apse(4.5, y0, sign)
        for a, b in zip(big, big[1:]):
            m.quad((*a, e(43.5)), (*b, e(43.5)), (*b, e(72.7)), (*a, e(72.7)), BRICK)
        m.cap(big, e(72.7), SHADE)
        ring_wall(m, big, .28, e(72.7), e(73.9), STONE, (RIDGE, y0, 5.45))
        for a, b in zip(drum, drum[1:]):
            m.quad((*a, e(72.7)), (*b, e(72.7)), (*b, e(77)), (*a, e(77)), BRICK)
            m.tri((*a, e(77)), (*b, e(77)), (RIDGE, y0, apex), SLATE)
        for i, (a, b) in enumerate(list(zip(big, big[1:]))[1:4]):
            w = m.wall(a, b)
            c = w.length/2
            gothic(w, c, e(61), 2.5, 9.6, .08, (0,) if i == 1 else (), d, n)
            band(w, shift(pointed(2.5, 9.6, n), c, e(61)),
                 shift(pointed(2.5, 9.6, n, .38), c, e(61)), STONE, .28, 0)
            bar(w, c, e(60.4), w.length, .3, .5, STONE, .1)
            w.panel(c, e(53), 1.1, 2.1, PANE, .06)
            if d:
                bar(w, c, e(72.1), w.length+.1, .4, .5, STONE, .14)
                bar(w, c, e(56.7), w.length, .2, .35, STONE, .08)

    # West front. Walls read from north to south, so +out faces Red Square.
    length = NORTH+.4-(SOUTH-.5)
    front = m.wall((x0, NORTH+.4), (x0, SOUTH-.5))
    at = lambda y: NORTH+.4-y
    bays = [at(FIRST-BAY*(i+.5)) for i in range(11)]
    piers = [at(FIRST-BAY*i) for i in range(12)]

    lower = [shift(pointed(4.05, 8.1, n, rise=1.1), s, e(49.75)) for s in bays]
    upper = [shift(pointed(3.45, 10.75, n), s, e(60.75)) for s in bays]
    screen(front, 0, length, e(46.5), e(60.5), lower, STONE, 1.45, .02, SHADE)
    screen(front, 0, length, e(60.5), e(72.8), upper, BRICK, .55, .02, TRIM)
    # Sloped ledge between the two storeys, then a carved belt.
    m.quad(front.pt(0, e(60.5), 1.45), front.pt(length, e(60.5), 1.45),
           front.pt(length, e(60.8), .55), front.pt(0, e(60.8), .55), STONE)
    bar(front, length/2, e(59.75), length, .35, .45, TRIM, 1.5)
    bar(front, length/2, e(72.55), length, .5, .4, TRIM, .55)
    # The balustrade above the eaves.
    bar(front, length/2, e(72.95), length, .28, .95, STONE, .45)

    # An uneven, fixed pattern of occupied lancets in the one long room.
    lit_west = {0: (1,), 2: (0, 1), 3: (0,), 5: (0, 1), 6: (1,), 8: (0,), 9: (0, 1)}
    for i, s in enumerate(bays):
        gothic(front, s, e(60.75), 3.45, 10.75, .06, lit_west.get(i, ()), d, n)
        band(front, upper[i], shift(pointed(3.45, 10.75, n, .42), s, e(60.75)),
             TRIM, .78, .55)
        portal = i in (4, 5, 6)
        inner = shift(pointed(3.7, 7.9, n, rise=1.1), s, e(49.75))
        if portal:
            face(front, inner, "3a2d28", .06)
            for side in (-1, 1):
                front.panel(s+side*.92, e(49.8), 1.35, 3.6, DOOR, .1)
            bar(front, s, e(49.7), .4, .4, 5.6, TRIM, .25)
            if d:
                eye = pointed(1.5, 1.7, 3)
                for side in (-1, 1):
                    band(front, shift(eye, s+side*.92, e(53.6)),
                         shift(pointed(1.5, 1.7, 3, .16), s+side*.92, e(53.6)), TRIM, .3)
            # Steep gable over each entrance, breaking the belt course.
            for a, b, tint, o in ((2.45, 62.7, TRIM, 1.72), (1.75, 61.8, STONE, 1.76)):
                m.tri(front.pt(s-a, e(58.6), o), front.pt(s+a, e(58.6), o),
                      front.pt(s, e(b), o), tint)
            for side in (-1, 1):
                p, q = front.pt(s+side*2.45, e(58.6), 1.72), front.pt(s, e(62.7), 1.72)
                r, t = front.pt(s, e(62.7), .56), front.pt(s+side*2.45, e(58.6), .56)
                m.quad(*((p, t, r, q) if side > 0 else (q, r, t, p)), TRIM)
            if d:
                spire(m, *front.xy(s, 1.6), e(62.3), .35, 1.5, TRIM, front.angle)
        else:
            face(front, inner, SHADE, .06)
            for k, side in enumerate((-1, 1)):
                on = (i*3+k) % 5 == 1
                front.panel(s+side*.85, e(51.9), 1.1, 3.1, GOLD if on else PANE, .12)
            if d:
                bar(front, s, e(51.4), .28, .25, 4.4, TRIM, .2)
                bar(front, s, e(51.3), 3.7, .55, .35, TRIM, .3)
                for side in (-1, 1):
                    face(front, shift(pointed(1.1, .85, 2), s+side*.85, e(55.05)), PANE, .12)
                eye = [(s+.45*cos(pi*j/4), e(56.45)+.45*sin(pi*j/4)) for j in range(8)]
                face(front, eye, PANE, .14)
        front.panel(s, e(49.7), 4.05, .04, SHADE, 1.4)
        if d:
            # Pierced quatrefoil parapet, drawn as four dark lozenges.
            for j in range(4):
                c = s+(j-1.5)*1.06
                m.quad(*[front.pt(c+a, e(73.42)+b, .62) for a, b in
                         ((0, -.32), (.36, 0), (0, .32), (-.36, 0))], "77705f")

    # Stepped buttresses: stone foot, brick shaft, blank niche and pinnacle.
    ends = [at(NORTH+.05), at(SOUTH-.2)]
    for i, s in enumerate(piers+ends):
        big = i > 11
        bar(front, s, e(46.5), 1.35, .95, 12.8 if d else 15.1, STONE, 1.65, top=TRIM)
        if d:
            bar(front, s, e(59.3), 1.15, .85, 2.3, STONE, 1.45, top=TRIM)
        bar(front, s, e(60.5), 1.25, .95, 5.7, BRICK, 1.0, top=TRIM)
        bar(front, s, e(66.2), 1.12, .8, 5.4 if d else 7.7, STONE, .95, top=TRIM)
        if d:
            bar(front, s, e(71.6), .8, .62, 2.3, STONE, .85, top=False)
        spire(m, *front.xy(s, .85), e(73.8), .55, 2.4 if big else 1.8, TRIM, front.angle)
        if d:
            bar(front, s, e(66.0), 1.36, 1.05, .3, TRIM, 1.0)
            front.panel(s, e(67.2), .52, 2.3, "8b7c70", 1.37)
            for zz, ww in ((61.6, .85), (69.9, .95)):
                m.tri(front.pt(s-ww/2, e(zz), 1.9 if zz < 65 else 1.42),
                      front.pt(s+ww/2, e(zz), 1.9 if zz < 65 else 1.42),
                      front.pt(s, e(zz+1.25), 1.45 if zz < 65 else 1.36), TRIM)

    # Three reading room bays remain exposed on the courtyard side.
    court = m.wall((x1, SOUTH-.5), (x1, NORTH+.4))
    at2 = lambda y: y-(SOUTH-.5)
    for i in (8, 9, 10):
        s = at2(FIRST-BAY*(i+.5))
        gothic(court, s, e(60.75), 3.3, 10.6, .06, (1,) if i == 9 else (), d, n)
        band(court, shift(pointed(3.3, 10.6, n), s, e(60.75)),
             shift(pointed(3.3, 10.6, n, .4), s, e(60.75)), TRIM, .25, 0)
        for k in (-1, 1):
            court.panel(s+k*.95, e(53.2), 1.2, 2.5, PANE, .06)
    for i in range(12):
        y = FIRST-BAY*i
        low = 51 if y < -14 else 69
        if low == 69 and not d:
            continue
        bar(court, at2(y), e(low), 1.1, 1, 72.6-low, BRICK, .5, top=TRIM)
    bar(court, court.length/2, e(72.8), court.length, .28, 1.0, STONE, -.1)

    # Belfry turrets at the four corners.
    for x in (-9.5, 5.55):
        for y in (27.5, -33.45):
            w = 3.5
            m.box(x, y, e(72.8), w, w, 1.9, STONE, top=TRIM, bottom=False)
            for a in (-1, 1):
                for b in (-1, 1) if d or a < 0 else ():
                    spire(m, x+a*1.5, y+b*1.5, e(74.6), .6, 2.3, TRIM)
            m.column(x, y, e(74.7), 1.2, 2.2, STONE, 8, cap=False, phase=pi/8)
            if d:
                m.column(x, y, e(76.9), 1.42, .25, TRIM, 8, phase=pi/8)
            m.column(x, y, e(77.15), 1.2, 2.0, STONE, 8, upper=.12, phase=pi/8)
            if d:
                for k in range(4):
                    q = m.wall((x+1.12*cos(k*pi/2-.36)*1.05, y+1.12*sin(k*pi/2-.36)*1.05),
                               (x+1.12*cos(k*pi/2+.36)*1.05, y+1.12*sin(k*pi/2+.36)*1.05))
                    face(q, shift(pointed(.55, 1.7, 2), q.length/2, e(75)), "4b4541", .06)
    # Copper cresting along the ridge.
    mid = (NORTH+SOUTH)/2
    m.box(RIDGE, mid, e(82.32), .22, NORTH-SOUTH, .3, COPPER, bottom=False)
    if d:
        for i in range(33):
            y = SOUTH+.4+i*(NORTH-SOUTH-.8)/32
            m.box(RIDGE, y, e(82.6), .1, .75, .28, COPPER, bottom=False)


def terrace(m):
    """The raised stone apron and broad stair facing Red Square."""
    x0, x1 = -17.2, -12.1
    y0, y1 = -26.2, 26.2
    m.prism(rectangle((x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0), e(46.5), e(49.5), STONE, cap="cbc3b7")
    lo, hi = -13.2, 7.8
    steps = 7 if m.detail else 3
    for i in range(steps):
        out = 6.0*(1-i/steps)
        m.box(x0-out/2, (lo+hi)/2, e(46.8), out, hi-lo, 1.35+(i+1)*1.35/steps, "c9c1b4", bottom=False)
    for a, b in ((y0, lo-1.2), (hi+1.2, y1)):
        length = b-a
        m.box(x0+.2, (a+b)/2, e(50.35), .42, length, .22, TRIM)
        m.box(x0+.2, (a+b)/2, e(49.5), .34, length, .16, TRIM, bottom=False)
        count = round(length/1.15) if m.detail else 2
        for i in range(count+1):
            m.box(x0+.2, a+length*i/count, e(49.6), .3, .3, .78, STONE, top=False, bottom=False)
    for y in (lo-.6, hi+.6):
        m.box(x0-.1, y, e(46.5), 1.5, 1.4, 4.0, STONE, top=TRIM, bottom=False)
        if m.detail:
            m.column(x0-.1, y, e(50.5), .22, .5, COPPER, 6)
        m.column(x0-.1, y, e(51), .34, .75, warm("e8b566"), 6)
        if m.detail:
            m.column(x0-.1, y, e(51.75), .42, .5, COPPER, 6, upper=.05)
        m.light(x0-.1, y, e(51.4), 7, "ffc27a")
    for i in (4, 5, 6):
        m.light(-13.6, FIRST-BAY*(i+.5), e(52.5), 6, "ffbd78")


# ---------------------------------------------------------------- south wing

SA = atan(.7104)
SX, SY = 20.0, -33.64


def south(s, t):
    return (SX+s*cos(SA)-t*sin(SA), SY+s*sin(SA)+t*cos(SA))


def south_wing(m):
    d = m.detail
    n = 4 if d else 2
    s0, s1, half = -28.0, 33.0, 6.2
    plan = [south(s0, -half), south(s1, -half), south(s1, half), south(s0, half)]
    eave, ridge = e(64.1), e(71.25)
    m.prism(plan, e(43), eave, BRICK, cap=False)
    a, b, c, f = plan
    p, q = south(s0, 0), south(s1, 0)
    m.quad((*a, eave), (*b, eave), (*q, ridge), (*p, ridge), SLATE)
    m.quad((*c, eave), (*f, eave), (*p, ridge), (*q, ridge), SLATE)
    m.tri((*b, eave), (*c, eave), (*q, ridge), BRICK)
    m.box(*south((s0+s1)/2, 0), ridge-.08, s1-s0, .2, .28, COPPER, SA, bottom=False)

    # Eleven bays; the buttress spacing is measured in the survey.
    pitch = 4.93
    side = m.wall(a, b)
    lit_south = {(1, 0), (3, 2), (4, 1), (6, 0), (6, 2), (8, 1), (9, 2)}
    for i in range(12):
        s = i*pitch+.95
        bar(side, s, e(43), 1.05, 1.3, 15.6, BRICK, .55, top=TRIM)
        if d:
            bar(side, s, e(58.6), .85, .7, 3.6, BRICK, .3, top=TRIM)
    for i in range(11):
        s = (i+.5)*pitch+.95
        if s > 52:
            continue
        for lev, (z, h) in enumerate(((46.7, 2.7), (51.0, 6.7), (59.6, 3.2))):
            on = (i, lev) in lit_south
            if lev == 1:
                face(side, shift(pointed(2.9, h, n, .22), s, e(z)), TRIM, .05)
                face(side, shift(pointed(2.9, h, n), s, e(z)), PANE, .09)
                if on:
                    side.panel(s+.72, e(z+.3), 1.15, 3.9, GOLD, .13)
                side.panel(s, e(z), .2, h*.86, TRIM, .17)
                if d:
                    side.panel(s, e(z+2.9), 2.9, .32, TRIM, .17)
            else:
                side.panel(s, e(z-.2), 3.0, h+.4, TRIM, .05)
                for k in (-1, 0, 1):
                    side.panel(s+k*.92, e(z), .74, h, GOLD if on and k == 0 else PANE, .1)
    bar(side, side.length/2, e(58.4), side.length, .4, .45, TRIM, .1)
    bar(side, side.length/2, e(63.7), side.length, .45, .5, TRIM, .12)

    # Courtyard elevation, mostly plain above the lower roofs.
    back = m.wall(c, f)
    for i in range(3, 11):
        s = back.length-((i+.5)*pitch+.95)
        if s < 8:
            continue
        for k in (-1, 0, 1):
            if not d and (i, k) != (5, 0):
                continue
            back.panel(s+k*.95, e(61), .74, 2.3, GOLD if (i, k) == (5, 0) else PANE, .06)
    bar(back, back.length/2, e(63.7), back.length, .4, .5, TRIM, .1)

    # Southwest gable, standing just clear of the slates.
    g = m.wall(f, a)
    mid = g.length/2
    outline = [(0, e(43)), (g.length, e(43)), (g.length, e(65)), (mid, e(72)), (0, e(65))]
    face(g, outline, BRICK, .55)
    face(g, [outline[4], outline[3], outline[2]], BRICK, .56)
    for (sa, za), (sb, zb) in ((outline[2], outline[3]), (outline[3], outline[4])):
        lo, hi = g.pt(sa, za, .7), g.pt(sb, zb, .7)
        li, hi2 = g.pt(sa, za, -.2), g.pt(sb, zb, -.2)
        up = lambda v, h: (v[0], v[1], v[2]+h)
        m.quad(up(lo, .35), up(li, .35), up(hi2, .35), up(hi, .35), TRIM)
        m.quad(up(lo, -.1), up(lo, .35), up(hi, .35), up(hi, -.1), TRIM)
        m.quad(up(hi2, -.9), up(hi2, .35), up(li, .35), up(li, -.9), TRIM)
    for s in (0.6, g.length-.6):
        x, y = g.xy(s, .1)
        m.column(x, y, e(43), 1.15, 25.4, BRICK, 8, cap=False)
        if d:
            m.column(x, y, e(68.4), 1.25, .4, TRIM, 8)
        m.column(x, y, e(68.8), 1.0, 2.0, STONE, 8, upper=.12)
        for zz in (49.6, 58.4, 64.2) if d else ():
            m.column(x, y, e(zz), 1.24, .4, TRIM, 8)
    face(g, shift(pointed(4.3, 11.2, n, .45), mid, e(54.3)), TRIM, .62)
    gothic(g, mid, e(54.3), 4.3, 11.2, .68, (1,), d, n)
    bar(g, mid, e(49.6), g.length-2, .3, .4, TRIM, .6)
    face(g, shift(pointed(1.0, 2.1, 2), mid, e(67.6)), PANE, .62)
    for k in (-1, 0, 1):
        g.panel(mid+k*1.5, e(46.4), .95, 2.4, PANE, .62)

    # Low stone link between the reading room apse and this wing.
    m.prism(rectangle(-3.8, -41, 6.0, 6.4), e(43.5), e(59.4), STONE, cap=ROOF)


# ---------------------------------------------------------------- 1963 wing

def modern(m, a, b, z0, z1, pitch=2.45):
    """Slender precast fins over a shallow arcade, in front of dark glazing."""
    w = m.wall(a, b)
    count = max(2, round(w.length/pitch))
    step = w.length/count
    foot = z0+4.4
    w.panel(w.length/2, z0, w.length, z1-z0-1.0, GRID, .02)
    bar(w, w.length/2, z1-1.05, w.length, .5, 1.05, FIN, .2)
    for i in range(count+1):
        if m.detail or i % 4 == 0:
            bar(w, i*step, z0-1, .3 if m.detail else .6, .55, z1-z0, FIN, .3, top=False)
    bar(w, w.length/2, foot-.1, w.length, .3, .55, FIN, .18)
    if m.detail:
        for i in range(count):
            for side in (-1, 1):
                s = (i+.5+side*.5)*step
                m.tri(*[w.pt(*p, .34) for p in
                        (((s, foot-1.0), (s, foot), (s-side*step*.42, foot)) if side > 0 else
                         ((s, foot-1.0), (s-side*step*.42, foot), (s, foot)))], FIN)
        z = foot+3.7
        while z < z1-2:
            w.panel(w.length/2, z, w.length, .3, "8d8f88", .06)
            z += 3.7


def addition(m):
    d = m.detail
    base = e(43)
    # North block, lower stack roof, upper stack roof and their light court.
    m.prism(rectangle(25.6, 18.4, 36.5, 20.7), base, e(69.4), CONCRETE, cap=ROOF)
    m.prism([(7.2, -14.9), (35, -14.9), (35, 9.8), (7.2, 9.8)], base, e(71.2), CONCRETE, cap="bfbdb5")
    m.prism(rectangle(49.4, -3.6, 29.2, 23), e(64), e(73.75), CONCRETE, cap=ROOF)
    m.prism([(35, -23), (83.8, -23), (83.8, 17.1), (35, 17.1)], base, e(65), CONCRETE, cap="b2b1aa")
    # Low roofs beside the triangular courtyard.
    m.prism([(7.2, -27), (14, -27), (22, -22), (24, -14), (7.2, -14)], base, e(51.4), CONCRETE, cap=ROOF)
    m.prism([(24.5, -21), (28, -21), (36, -16), (36, -14), (24.5, -14)], base, e(60.7), CONCRETE, cap=ROOF)
    m.prism(rectangle(15.5, -17.8, 7.5, 6), e(51), e(55.5), CONCRETE, cap=ROOF)

    # Exposed elevations. Grade falls from about 48 m to 45 m eastward.
    modern(m, (43.85, 28.75), (8.4, 28.75), e(46.2), e(69.4))
    modern(m, (43.85, 17.1), (43.85, 28.75), e(45.8), e(69.4))
    modern(m, (83.8, 17.1), (43.85, 17.1), e(45.4), e(65))
    modern(m, (50.5, -23), (83.8, -23), e(45.2), e(65))
    # Penthouse bands above the library roof.
    for a, b in (((64, -15.1), (64, 7.9)), ((64, 7.9), (44, 7.9)), ((47, -15.1), (64, -15.1))):
        w = m.wall(a, b)
        w.panel(w.length/2, e(66.1), w.length-.8, 5.4, GRID, .04)
        count = round(w.length/(2.45 if d else 4.9))
        for i in range(count+1):
            bar(w, i*w.length/count, e(65), .28, .35, 8.75, FIN, .15, top=False)
        bar(w, w.length/2, e(72.75), w.length, .4, 1.05, FIN, .15)

    # Low parapets and the seam against the neighbouring Allen Library.
    m.box(83.9, -2.95, e(65), 1.4, 40, 1.8, "d8d4c9", bottom=False)
    for x, y, w, h, z in ((25.6, 28.55, 36.5, .4, 69.4), (43.65, 18.4, .4, 20.7, 69.4),
                          (63.9, 16.9, 40, .4, 65), (67, -22.8, 33.6, .4, 65),
                          (15.5, 9.6, 15, .5, 71.2), (21, -14.7, 27, .5, 71.2),
                          (34.8, -3, .8, 23, 71.2)):
        m.box(x, y, e(z), w, h, .45 if z < 71 else .8, FIN, bottom=False)

    # Octagonal rooflight over the former rotunda.
    cx, cy = 26.2, -3.1
    m.column(cx, cy, e(71.2), 7.4, .55, FIN, 8, phase=pi/8)
    skylight = glass("5b7280")
    rings = ((6.3, 71.75), (4.3, 73.9), (2.2, 75.6), (.5, 76.1))
    for (r1, z1), (r2, z2) in zip(rings, rings[1:]):
        m.column(cx, cy, e(z1), r1, z2-z1, skylight, 8, upper=r2, cap=False, phase=pi/8)
    if d:
        for i in range(8):
            t = pi/8+i*pi/4
            for (r1, z1), (r2, z2) in zip(rings, rings[1:]):
                m.beam((cx+r1*cos(t), cy+r1*sin(t), e(z1)+.05),
                       (cx+r2*cos(t), cy+r2*sin(t), e(z2)+.05), .11, FIN, 3)
    m.column(cx, cy, e(76.05), .55, .25, FIN, 8)
    # Measured plant enclosure on the upper roof.
    m.box(54.2, -3.4, e(73.7), 5.6, 5.4, 2.7, "a9aba6", bottom=False)
    if d:
        m.box(53.7, -4.4, e(76.4), 1.6, 2.6, .04, "656b6b", bottom=False)


def build(m):
    west_wing(m)
    terrace(m)
    south_wing(m)
    addition(m)
