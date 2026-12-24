"""Memorial Stadium, Lincoln, Nebraska, as complete from 2013 through the 2026 season.

Heights are metres above the sunken field. Curved side stands use two fitted
arc centres, one per side. The octagonal ends use fitted planes.
"""
from math import cos, sin, radians, pi, atan2
from art import (along, ashlar, brick, clay, display, glass, lit, metal, rectangle,
                 seats, standing_seam, turf, washed, window)

PLACE = dict(name='Memorial Stadium', at=[-96.70562715, 40.82061233], angle=0,
             group='attraction', view=[0, 0, 16, 16.75, 50, 38], detail=120,
             anchor=[0, 0, 40], clear=[[0, 0, 214, 268]], replace=[])

STONE = ashlar('cdbda2')
TRIM = 'e4d8c1'
CONCRETE = 'bdb6a9'
ROOF = '55565a'
BRICK = brick('9b5145')
BENCH = seats('c3c6c8')
RED = seats('ad3238')
AISLE = 'b9545a'
SLATE = standing_seam('a9b1b8')
STEEL = metal('747d84')
DARK = glass('41515c')
BOARD = display('39404a')


def lerp(table, x):
    """Piecewise interpolation of a number or a tuple."""
    for (a, p), (b, q) in zip(table, table[1:]):
        if x <= b:
            t = max(0, (x-a)/(b-a))
            return along(p, q, t) if isinstance(p, tuple) else p+(q-p)*t
    return table[-1][1]


def face(m, a, b, c, d, tint, toward):
    """Quad with its front toward a direction. The first edge stays on the row."""
    u = [q-p for p, q in zip(a, c)]
    v = [q-p for p, q in zip(b, d)]
    n = (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])
    if sum(p*q for p, q in zip(n, toward)) < 0:
        a, b, c, d = b, a, d, c
    m.quad(a, b, c, d, tint)


def deck(m, rows, tint, away, coarse):
    """Benches between successive (left, right, z) lines, as treads and risers."""
    if not m.detail:
        rows = [rows[i] for i in coarse]
    for (a, b, z), (c, d, h) in zip(rows, rows[1:]):
        low = z
        if m.detail:
            face(m, (*a, z), (*b, z), (*b, h), (*a, h), tint, (-away[0], -away[1], 0))
            low = h
        face(m, (*a, low), (*b, low), (*d, h), (*c, h), tint, (0, 0, 1))


def stripe(m, p, q, width, tint, lift=1.12):
    """An aisle or tunnel laid on a rake between two 3D points."""
    dx, dy = q[0]-p[0], q[1]-p[1]
    n = (dx*dx+dy*dy)**.5
    u, v = -dy/n*width/2, dx/n*width/2
    m.quad((p[0]-u, p[1]-v, p[2]+lift), (q[0]-u, q[1]-v, q[2]+lift),
           (q[0]+u, q[1]+v, q[2]+lift), (p[0]+u, p[1]+v, p[2]+lift), tint)


# ---------------------------------------------------------------- side stands
def at(s, r, deg):
    """A point on the east (s=1) or west (s=-1) seating arc."""
    a = radians(deg)
    return (-101+r*cos(a), -1+r*sin(a)) if s > 0 else (103-r*cos(a), -1+r*sin(a))


def spread(a, b, n):
    return [a+(b-a)*i/n for i in range(n+1)]


def sector(m, s, r0, r1, angles, z, top, tint, cap):
    ring = [at(s, r0, a) for a in reversed(angles)] + [at(s, r1, a) for a in angles]
    m.prism(ring if s > 0 else ring[::-1], z, top, tint, cap=cap)


def curve(m, s, r, angles, outside):
    """Wall panels following an arc and facing away from or toward the field."""
    if (s > 0) != outside:
        angles = angles[::-1]
    return [m.wall(at(s, r, a), at(s, r, b)) for a, b in zip(angles, angles[1:])]


def rake(m, s, profile, span, segments, count, tint, base):
    angles = spread(-span, span, segments)
    radii = spread(profile[0][0], profile[-1][0], count)
    for a, b in zip(angles, angles[1:]):
        rows = [(at(s, r, a), at(s, r, b), lerp(profile, r)) for r in radii]
        deck(m, rows, tint, (s, 0), (0, count))
        for r, side in ((profile[0], -s), (profile[-1], s)):
            p, q = at(s, r[0], a), at(s, r[0], b)
            face(m, (*p, base), (*q, base), (*q, r[1]), (*p, r[1]), CONCRETE, (side, 0, 0))
    (r, z), (q, h) = profile[0], profile[-1]
    for side in (-1, 1):
        a, b = at(s, r, side*span), at(s, q, side*span)
        face(m, (*a, base), (*b, base), (*b, h), (*a, z), CONCRETE, (0, side, 0))
    if m.detail:
        for i in range(1, 12):
            a = -span+2*span*i/12
            stripe(m, (*at(s, r, a), z), (*at(s, q, a), h), .8, AISLE, .68)


def bank(m, x, y, base, top):
    """Floodlights on a raised frame, aimed across the field."""
    toward = atan2(-y*.4, -x)+pi/2
    m.box(x, y, base, .8, .8, top-base-2.6, STEEL, toward, bottom=False)
    m.box(x, y, top-2.6, 9.6, .7, 2.6, STEEL, toward)
    c, s = cos(toward), sin(toward)
    w = m.wall((x-4.8*c, y-4.8*s), (x+4.8*c, y+4.8*s))
    if w.sn*(-x) - w.cs*(-y) < 0:
        w = m.wall(w.b, w.a)
    for j in range(2):
        w.panel(4.8, top-2.35+j*1.2, 8.9, .92, lit('fff6dd'), .42)
        if m.detail:
            for i in range(1, 9):
                w.panel(.35+i*.99, top-2.4+j*1.2, .2, 1.02, STEEL, .47)
    m.light(x-1.5*(1 if x > 0 else -1), y, top-1.4, 20, 'fff0d0')


def tower(m, x, y, w, d, z, top, apex, angle=0):
    m.box(x, y, z, w, d, top-z, STONE, angle, bottom=False)
    m.box(x, y, top, w+.7, d+.7, .6, TRIM, angle)
    ring = rectangle(x, y, w-.6, d-.6, angle)
    for a, b in zip(ring, ring[1:]+ring[:1]):
        m.tri((*a, top+.6), (*b, top+.6), (x, y, apex), SLATE)


def occupied(*key):
    v = 17
    for k in key:
        v = (v*131+k*37+11) % 1009
    return (v*v*7+v*53) % 1009 % 100 < 27


def pane(*key):
    return window('5b5c56') if occupied(*key) else DARK


def west(m):
    s = -1
    rake(m, s, [(145, 1.75), (150, 2.2), (160, 5.3), (172, 10.4)], 22, 12, 16, BENCH, -1)
    sector(m, s, 172, 183, spread(-21.4, 21.4, 8), -1, 14.7, CONCRETE, CONCRETE)
    rake(m, s, [(173, 16.6), (178, 18.2), (182.6, 20.8)], 20, 12, 7, RED, 14.7)
    for w in curve(m, s, 172.8, spread(-20, 20, 12), False):
        w.panel(w.length/2, 15.1, w.length, 1.1, BOARD, .12)
    for q in (-1, 1):
        sector(m, s, 164, 190, sorted([q*20.9, q*24.8]), -1, 8.4, CONCRETE, CONCRETE)
    # Club ends carry the small corner boards.
    for q in (-1, 1):
        x, y = at(s, 176, q*21.6)
        a = radians(-q*21.6)
        m.box(x, y, 10, 7, 7, 13, STONE, a, top=CONCRETE)
        m.box(x+3.9*cos(a), y+3.9*sin(a), 14.6, .5, 6.4, 7, BOARD, a)
    # The glazed press box looks over the club seats.
    inner = spread(-21, 21, 12)
    sector(m, s, 183, 197, inner, -1, 45, STONE, ROOF)
    for i, w in enumerate(curve(m, s, 183, inner, False)):
        n = w.length
        w.panel(n/2, 21, n, 4.1, DARK, .1)
        for j, z in enumerate((25.2, 29.9, 34.6)):
            w.panel(n/2, z, n, 1.75, metal('a83b43'), .24)
            w.panel(n/2, z+1.75, n, 2.95, DARK, .12)
            for k in range(3):
                if occupied(i, j, k):
                    w.panel(n*(k+.5)/3, z+2.05, n/3-.5, 2.2, window('77746a'), .2)
        w.panel(n/2, 39.4, n, 5, glass('71838e'), .14)
        w.panel(n/2, 44.3, n, .75, metal('c7cbcc'), .3)
        if m.detail:
            for k in range(6):
                w.panel(n*(k+.5)/6, 21, .17, 4.1, STEEL, .2)
                w.panel(n*(k+.5)/6, 39.4, .17, 5, metal('c7cbcc'), .25)
            w.panel(n/2, 41.8, n, .17, metal('c7cbcc'), .25)
    sector(m, s, 182.6, 190, spread(-6.6, 4.8, 4), 45, 49.3, STONE, ROOF)
    for w in curve(m, s, 182.6, spread(-6.6, 4.8, 4), False):
        w.panel(w.length/2, 46.1, w.length, 1.9, DARK, .12)
    # Tan precast wall to Stadium Drive, with stepped roofs behind its parapet.
    bays = [-25, -21, -16.9, -12.6, -8.2, -3.4, 4, 8.4, 12.7, 17, 21, 25]
    tops = [44.5, 45, 39.5, 39.5, 45, 44.8, 45, 39.5, 39.5, 45, 44.5]
    for a, b, top in zip(bays, bays[1:], tops):
        r0 = 189 if abs(a+b) > 42 else 197
        sector(m, s, r0, 204.8, [a, b], -3, top, STONE, ROOF)
    for i, w in enumerate(curve(m, s, 204.8, bays, True)):
        n = w.length
        i = 10-i
        w.box(0, -2, 1.3, 1.1, 40.6, TRIM, .2)
        w.box(n/2, 37.8, n, .7, .75, TRIM, .2)
        w.panel(n/2, -2, n, 4.2, BRICK, .12)
        if i == 5:
            # Three tall glazed arches mark the main west entry.
            for j in range(3):
                u = n*(j+.5)/3
                if m.detail:
                    w.arch(u, .8, 6, 34.4, TRIM, .25, 8)
                w.arch(u, .8, 5, 33.8, window('9c8a62') if j == 0 else DARK, .35,
                       8 if m.detail else 3)
                for z in (8.6, 14, 19.4, 24.8, 30.2):
                    w.panel(u, z, 5, 1.1, STONE, .42)
                if m.detail:
                    for k in (-1, 0, 1):
                        w.panel(u+k*1.25, .8, .16, 31.5, TRIM, .4)
            continue
        if i in (4, 6):
            continue
        if m.detail:
            w.arch(n/2, 3.4, 6.9, 12.8, TRIM, .2, 8)
        w.arch(n/2, 3.8, 6, 12.1, pane(i, 3), .3, 8 if m.detail else 3)
        w.panel(n/2, 10.7, 6, .8, STONE, .38)
        for k in (-1, 1):
            w.panel(n/2+k*2.1, 24.8, 2.3, 3.6, pane(i, k+4), .2)
        if m.detail:
            w.panel(n/2, 28.7, 8, 1, TRIM, .2)
            for k in (-2, -1, 0, 1, 2):
                w.panel(n/2+k*1.2, 3.8, .15, 9 if abs(k) == 2 else 11.4, TRIM, .36)
            for k in (-1, 1):
                w.panel(n/2+k*2.1, 24.8, .15, 3.6, TRIM, .27)
                w.panel(n/2+k*2.1, 31, .8, 1.5, DARK, .2)
    for y in (19, -18):
        a = -atan2(y+1, 197.5)
        tower(m, -94.8, y, 14.2, 12.6, -3, 50.6, 54, a)
        q = rectangle(-94.8, y, 14.2, 12.6, a)
        w = m.wall(q[3], q[0])
        w.panel(w.length/2, -2, w.length, 4.2, BRICK, .1)
        w.box(w.length/2, 37.8, w.length, .4, .75, TRIM, .1)
        for k in (-1, 0, 1):
            if m.detail:
                w.panel(w.length/2+k*2.2, 42.5, .9, 1.6, DARK, .12)
    for q in (-1, 1):
        tower(m, -84, q*71-1, 14, 13, 40, 47.2, 50.4, radians(-q*22.5))
    if m.detail:
        for a in (-15.5, -10.5, 9.5, 15):
            m.box(*at(s, 192, a), 45, 3.4, 5, 1.8, 'a7a9a8', radians(-a))
    for x, y in ((-75, 47), (-79, 18), (-79, -15), (-76, -45)):
        bank(m, x, y, 45, 54.4)


def east(m):
    s = 1
    rake(m, s, [(145, 1.75), (150, 2.3), (160, 5.8), (171.6, 10.2)], 22, 12, 16, BENCH, -1)
    sector(m, s, 171.6, 184, spread(-21.4, 21.4, 8), -1, 14.7, CONCRETE, CONCRETE)
    rake(m, s, [(172, 16.5), (177, 17.8), (183.4, 21.6)], 19.6, 12, 8, RED, 14.7)
    for w in curve(m, s, 171.8, spread(-19.6, 19.6, 12), False):
        w.panel(w.length/2, 15, w.length, 1.1, BOARD, .12)
    for q in (-1, 1):
        x, y = at(s, 177.5, q*21.4)
        a = radians(q*21.4)
        m.box(x, y, 10, 9, 7, 12, STONE, a, top=CONCRETE)
        m.box(x-4.9*cos(a), y-4.9*sin(a), 14.2, .5, 6.4, 7, BOARD, a)
    for q in (-1, 1):
        sector(m, s, 164, 184, sorted([q*21.4, q*24.6]), -1, 8.4, CONCRETE, CONCRETE)
    ends = spread(-24.2, 24.2, 12)
    # Suites sit in the shade beneath the 2013 upper deck.
    sector(m, s, 187, 203, ends, 0, 36, STONE, CONCRETE)
    for i, w in enumerate(curve(m, s, 187, ends, False)):
        n = w.length
        w.panel(n/2, 22, n, 3.4, DARK, .12)
        w.panel(n/2, 30.2, n, 4, DARK, .12)
        for j, z in enumerate((22.3, 30.6)):
            for k in range(3):
                if occupied(i, j, k, 5):
                    w.panel(n*(k+.5)/3, z, n/3-.5, 2.6, window('77746a'), .2)
    rake(m, s, [(182.8, 26.6), (187, 28.8)], 22, 12, 3, RED, 25.2)
    # Its cantilevered seating slab, soffit and exposed rear rakers.
    rake(m, s, [(183, 36.7), (190, 42), (198, 47.9), (201, 50)], 24.2, 12, 14, BENCH, 35)
    for a, b in zip(ends, ends[1:]):
        p, q, u, v = at(s, 183, a), at(s, 183, b), at(s, 201, b), at(s, 201, a)
        face(m, (*p, 35), (*q, 35), (*u, 35), (*v, 35), CONCRETE, (0, 0, -1))
    for w in curve(m, s, 201, ends, True):
        w.panel(w.length/2, 40.5, w.length, 5.5, '6b665f', .1)
        w.box(w.length/2, 49.4, w.length, .8, 1.6, TRIM, .1)
        if m.detail:
            for k in range(2):
                w.box(w.length*(k+.5)/2, 36, .9, 1.8, 13.5, STONE, .8)
    sector(m, s, 203, 209.5, spread(-19.8, 19.8, 10), 0, 35, STONE, ROOF)
    for i, w in enumerate(curve(m, s, 209.5, spread(-19.8, 19.8, 10), True)):
        for k in range(3):
            w.panel(w.length*(k+.5)/3, 25.8, w.length/3-1.1, 5, pane(i, k, 9), .12)
        w.panel(w.length/2, 34.1, w.length, .9, TRIM, .15)
    if m.detail:
        for i in range(12):
            a = ends[i]+2.02
            stripe(m, (*at(s, 189, a), 41.3), (*at(s, 191.6, a), 43.2), 2.2, '45474a', 1)
    # Brick arcade facing the plaza. This front has a tighter curve.
    def front(r, deg):
        return -21+r*cos(radians(deg)), -1+r*sin(radians(deg))
    angles = spread(-37.8, -6.3, 8)+spread(6.3, 37.8, 8)
    m.prism([front(138, a) for a in angles]+[front(119, a) for a in reversed(angles[::2]+angles[-1:])],
            -1, 22.9, BRICK, cap=CONCRETE)
    for i, (a, b) in enumerate(zip(angles, angles[1:])):
        w = m.wall(front(138, a), front(138, b))
        n = w.length
        if i == 8:
            w.box(n/2, 0, 20, 2.6, 24.6, washed('ddcdb0'), .5)
            w.arch(n/2, 3.6, 14, 16.4, '8d7c62', 1.9, 14 if m.detail else 7)
            w.arch(n/2, 3.6, 12.6, 15.4, window('b0966a'), 2, 14 if m.detail else 7)
            for z in (8.2, 12.6):
                w.panel(n/2, z, 12.6, .3, TRIM, 2.08)
            if m.detail:
                for k in (-2, -1, 0, 1, 2):
                    w.panel(n/2+k*2.1, 3.6, .24, 12.5 if abs(k) == 2 else 14.6, TRIM, 2.12)
                for k in range(4):
                    w.box(n/2, 2.6, 21, 4-k*.9, .25+k*.25, CONCRETE, 3)
            w.box(n/2, 23.9, 20.6, 3.2, .9, TRIM, .5)
            continue
        w.panel(n/2, 2, n, 3.8, TRIM, .1)
        w.arch(n/2, 3.6, 5.2, 12.7, pane(i, 2, 7), .2, 8 if m.detail else 3)
        w.panel(n/2, 8, 5.2, .7, TRIM, .28)
        w.box(n/2, 22.2, n, .8, .9, TRIM, .1)
        if m.detail:
            w.panel(n/2, 17.1, n, .45, TRIM, .12)
        for k in (-1, 1):
            w.panel(n/2+k*1.6, 18.5, 2.2, 1.9, pane(i, k+2, 3), .12)
        if m.detail:
            w.box(0, 3, 1.1, .7, 19.3, BRICK, .25)
            for k in (-1, 0, 1):
                w.panel(n/2+k*1.3, 3.6, .14, 11.6, TRIM, .27)
            w.panel(n/2, 12.9, 5.2, .22, TRIM, .28)
    # Two square entrance towers flank a high glazed lobby.
    m.box(104, 1.7, 10, 12, 24, 30.2, STONE, top=ROOF, bottom=False)
    w = m.wall((110, -10.3), (110, 13.7))
    for k in range(3):
        w.arch(4+k*8, 25.5, 6.6, 13, window('a8916a') if k != 1 else DARK, .15,
               8 if m.detail else 3)
        w.panel(4+k*8, 30.4, 6.6, .4, TRIM, .25)
    for i, y in enumerate((20, -16.8)):
        tower(m, 107, y, 13, 13.2, 14, 47, 49.7)
        for q, w in enumerate(m.walls(rectangle(107, y, 13, 13.2))[:3]):
            for k in (-1, 1):
                for j in range(4):
                    w.panel(w.length/2+k*2.4, 25+j*5.1, 2.3, 3.2, pane(i, q, k+1, j), .12)
                    if m.detail:
                        w.panel(w.length/2+k*2.4, 25+j*5.1, .16, 3.2, TRIM, .2)
    for q in (-1, 1):
        a = radians(q*23.5)
        tower(m, 87, q*70-.5, 12.5, 12.5, 0, 50.8, 54.8, a)
        c = rectangle(87, q*70-.5, 12.5, 12.5, a)
        w = m.wall(c[1], c[2])
        for k in (-1, 1):
            for j in range(4):
                w.panel(w.length/2+k*2, 26+j*5.1, 1.7, 2.8, pane(q+1, k+1, j, 8), .12)
    for x, y in ((94, 34), (94.5, -37), (91, 52), (91, -54)):
        bank(m, x, y, 48, 55.6)


# ------------------------------------------------------------------- end bowls
NORTH = [(60, 2.2), (70, 4.8), (82, 8.8), (94, 13.1), (106, 17.6), (114, 20.6), (124, 25)]
SOUTH = [(57, 2.7), (66, 5.2), (78, 8.8), (90, 13.3), (102, 18), (114, 22.6), (122, 25.8)]


def end(m, s, profile, heading, near, far, boundary):
    """An open octagonal end. Creases run from near to far, mirrored in X."""
    start, stop = profile[0][0], profile[-1][0]
    count = 22
    rows = []
    for y in spread(start, stop, count):
        x = near+(far-near)*(y-start)/(stop-start)
        rows.append(((-x, s*y), (x, s*y), lerp(profile, y)))
    coarse = (0, 8, 22)
    deck(m, rows, BENCH, (0, s), coarse)
    nx, ny = cos(radians(heading)), sin(radians(heading))
    dist = lambda p: p[0]*nx+p[1]*ny
    head, tail = (near, start), (far, stop)
    left = [(dist(p), p) for p in [head]+boundary]
    right = [(dist(head), head), (dist(tail), tail)]
    high = [(dist(head), profile[0][1])]
    high += [(dist(along(head, tail, (y-start)/(stop-start))), z) for y, z in profile[1:]]
    if left[-1][0] > right[-1][0]:
        right.append(left[-1])
        high.append((left[-1][0], profile[-1][1]+2.2))
    else:
        left.append((right[-1][0], tail))
    ds = sorted(set(spread(left[0][0], max(left[-1][0], right[-1][0]), count)
                    + [d for d, _ in left+right]))
    base = 3.2 if s < 0 else -2
    for q in (-1, 1):
        side = lambda p: (q*p[0], s*p[1])
        wing = [(side(lerp(right, d)), side(lerp(left, d)), lerp(high, d)) for d in ds]
        keep = sorted({0, len(ds)//3, len(ds)-1}
                      | {ds.index(d) for d, _ in left+right})
        deck(m, wing, BENCH, (q*nx, s*ny), keep)
        # End walls follow the bent boundary beside each side stand.
        run = [(side(p), lerp(high, d)) for d, p in left[1:]]
        for (a, z), (b, h) in zip(run[:2], run[1:3]):
            face(m, (*a, -1), (*b, -1), (*b, h), (*a, z), CONCRETE, (q, -s*.8, 0))
        a, z = run[0]
        b = side(head)
        face(m, (*a, -1), (*b, -1), (*b, profile[0][1]), (*a, z), CONCRETE, (0, -s, 0))
        # Rear parapet and the soffit of the elevated slab.
        a, b = side(boundary[-1]), side(tail)
        za = lerp(high, dist(boundary[-1]))
        zb = profile[-1][1]
        face(m, (*a, za-2.5), (*b, zb-2.5), (*b, zb+1.1), (*a, za+1.1), TRIM, (q*nx, s*ny, 0))
        inside = [(side(along(head, tail, .35)), lerp(profile, start+.35*(stop-start))-2.5),
                  (side(along(boundary[0], boundary[1], .45)), 8)]
        face(m, (*a, za-2.5), (*b, zb-2.5), (*inside[0][0], inside[0][1]),
             (*inside[1][0], inside[1][1]), CONCRETE, (0, 0, -1))
        if s < 0:
            for t in (.08, .36, .64, .92):
                x, y = along(a, b, t)
                x, y = x*.965, y*.965
                m.box(x, y, 1, 1.3, 1.3, za+(zb-za)*t-4.2, TRIM, bottom=False, top=False)
        # The concourse wall beneath stays back in shadow.
        back = .1 if s > 0 else .3
        p, r = along(a, inside[1][0], back), along(b, inside[0][0], back)
        face(m, (*p, base-4), (*r, base-4), (*r, zb-2.5-back*24), (*p, za-2.5-back*24), '8c857b', (q*nx, s*ny, 0))
        if m.detail:
            for t in (.34, .67):
                pts = []
                for d in (ds[4], (ds[4]+ds[-5])/2, ds[-5]):
                    u, v = side(lerp(right, d)), side(lerp(left, d))
                    pts.append((*along(u, v, t), lerp(high, d)))
                for a1, b1 in zip(pts, pts[1:]):
                    stripe(m, a1, b1, .8, AISLE if s > 0 else 'aa9c89')
            d = ds[len(ds)//2]
            u, v = side(lerp(right, d)), side(lerp(left, d))
            m.box(*along(u, v, .5), lerp(high, d)-1, 2.2, 3, 2.1, '55534f', atan2(s*ny, q*nx)+pi/2)
    z = profile[-1][1]
    face(m, (-far, s*stop, z-2.5), (far, s*stop, z-2.5), (far, s*stop, z+1.1),
         (-far, s*stop, z+1.1), TRIM, (0, s, 0))
    y = start+.35*(stop-start)
    x = near+(far-near)*.35
    face(m, (-far, s*stop, z-2.5), (far, s*stop, z-2.5), (x, s*y, lerp(profile, y)-2.5),
         (-x, s*y, lerp(profile, y)-2.5), CONCRETE, (0, 0, -1))
    face(m, (-near, s*start, -1), (near, s*start, -1), (near, s*start, profile[0][1]),
         (-near, s*start, profile[0][1]), '8f3037', (0, -s, 0))
    y = stop-.4*.65*(stop-start)
    face(m, (-far, s*y, base-4), (far, s*y, base-4), (far, s*y, 16), (-far, s*y, 16),
         '8c857b', (0, s, 0))
    if m.detail:
        for i in range(7):
            t = (i+.5)/3.5-1
            pts = [((near+(far-near)*(y-start)/(stop-start))*t, s*y, z) for y, z in profile]
            for a, b in zip(pts, pts[1:]):
                stripe(m, a, b, .8, AISLE if s > 0 else 'aa9c89')
        for x, y in ((-15, 74), (-5, 72), (5, 72), (15, 74), (-10, 92), (10, 92)) if s > 0 else ((0, 95), (-28, 107), (28, 107)):
            m.box(x, s*y, lerp(profile, y)-1.2, 2.2, 3.4, 2.4, '55534f')


def north(m):
    end(m, 1, NORTH, 50, 30, 46, [(41, 55), (68, 73), (75, 108)])
    # Suites and press-side pylons on the 2006 north building.
    m.box(1, 130.6, -4, 86, 12.4, 36.4, STONE, top=ROOF, bottom=False)
    w = m.wall((-42, 124.4), (44, 124.4))
    for i in range(13):
        w.panel(3.3+i*6.61, 27.3, 5.7, 2.9, pane(i, 6), .12)
    w.box(43, 32, 86, .8, 1.2, TRIM, .1)
    w = m.wall((44, 136.8), (-42, 136.8))
    for i in range(12):
        for j in range(3):
            w.panel(3.6+i*7.17, 12+j*6, 4.8, 3.3, pane(i, j, 4), .12)
    for j in range(2):
        w.panel(43, 16.6+j*6, 86, .6, TRIM, .1)
    m.box(-45, 135.5, -4, 5.6, 16.5, 40.3, STONE, .22, bottom=False, top=TRIM)
    m.box(44.8, 133.4, -4, 7, 11, 41.6, STONE, bottom=False, top=TRIM)
    m.box(2.5, 143.8, -4, 62, 14.4, 12.8, BRICK, bottom=False, top=ROOF)
    w = m.wall((33.5, 151), (-28.5, 151))
    for i in range(9):
        w.panel(3.5+i*6.87, -.8, 5.3, 6.6, pane(i, 1, 2), .1)
    # The main board steps up in the middle under an unlettered white arch.
    m.box(2, 127.2, 32.4, 50, 3, 12.6, '34373c')
    m.box(2, 127.2, 45, 38, 2.6, 4, '34373c')
    w = m.wall((-23, 125.7), (27, 125.7))
    w.panel(25, 33.6, 42, 10.6, BOARD, .15)
    for u in (2, 48):
        w.panel(u, 33, 3, 11.6, TRIM, .12)
    n = 14 if m.detail else 8
    arc = [(2-16*cos(pi*i/n), 127.2, 47.6+6.2*sin(pi*i/n)) for i in range(n+1)]
    m.rail(arc, .5, washed('f0eee6'), 4)
    if m.detail:
        for i in range(3, n-2):
            m.beam((arc[i][0], 127.2, arc[i][2]-1), (arc[i][0], 127.2, arc[i][2]+1), .2,
                   washed('f0eee6'), 4)
        for x in (-34, 38):
            m.column(x, 127, 32.4, .22, 15, TRIM, 6, .1)
            m.box(x, 134, 32.4, 5, 3.5, 2.2, 'a7a9a8')


def south(m):
    end(m, -1, SOUTH, 48.7, 27, 45, [(41, 54), (68, 72), (76, 90)])
    # A low lobby and ticket building beneath the elevated south rows.
    m.box(-3.5, -120.5, -1, 60, 16, 11.4, 'b7afa3', bottom=False, top='dfddd6')
    w = m.wall((-33.5, -128.5), (26.5, -128.5))
    w.box(30, 9.4, 61, 1, 1.6, TRIM, .2)
    for i in range(12):
        w.panel(2.5+i*5, 3.6, 3.6, 4.4, pane(i, 7, 7), .1)
    for x in spread(-42, 42, 6):
        m.box(x, -119.6, 1, 1.3, 1.3, 21, TRIM, bottom=False, top=False)
    # Small lookout at the centre of the rear parapet.
    m.box(-1.5, -122, 23.5, 6.6, 5.4, 7.2, STONE, top='d8d5cd')
    m.wall((1.8, -119.3), (-4.8, -119.3)).panel(3.3, 27.4, 5.7, 2.2, DARK, .1)
    m.wall((-4.8, -124.7), (1.8, -124.7)).panel(3.3, 26.4, 4.6, 3.1, DARK, .1)


def field(m):
    """A regulation gridiron with plain red end zones and no lettering."""
    white = 'f3f0e4'
    # The 32 m map terrain rises into the south-east corner. Lift the level
    # surface clear of it. The survey field itself is at zero.
    z = 1.72
    ring = [(-30, -57.4), (30, -57.4), (41, -54.5), (41.5, -40), (44.4, -18), (44.4, 16),
            (41.5, 38), (41, 55.5), (30, 60.4), (-30, 60.4), (-41, 55.5), (-41.5, 38),
            (-42.4, 16), (-42.4, -18), (-41.5, -40), (-41, -54.5)]
    m.prism(ring, -2, z-.2, CONCRETE, cap='b9ada0')
    m.cap(rectangle(0, 1.5, 65, 114.5), z-.1, turf('4d7b42'))
    for s in (-1, 1):
        m.cap(rectangle(s*34.6, 1.5, 4, 92), z-.09, clay('a5604f'))
        m.cap(rectangle(0, 1.5+s*50.292, 48.77, 9.144), z, turf('a43a3b'))
        m.cap(rectangle(s*25.3, 1.5, 1.83, 113.4), z+.02, white)
        m.cap(rectangle(0, 1.5+s*55.78, 48.77, 1.83), z+.02, white)
    for j in range(10):
        m.cap(rectangle(0, 1.5+(j-4.5)*9.144, 48.77, 9.144), z, turf('568849' if j % 2 else '4d7d42'))
    for j in range(-10, 11):
        if m.detail or j % 2 == 0:
            m.cap(rectangle(0, 1.5+j*4.572, 48.77, .28), z+.06, white)
    if m.detail:
        for j in range(-49, 50):
            if j % 5:
                for x in (-6.1, 6.1):
                    m.cap(rectangle(x, 1.5+j*.9144, .7, .16), z+.06, white)
    for s in (-1, 1):
        y = 1.5+s*54.86
        gold = 'edd9a0'
        m.column(0, y+s*1.6, z, .16, 3, gold, 6)
        m.wire((0, y+s*1.6, z+3), (0, y, z+3.05), .12, gold)
        m.wire((-2.82, y, z+3.05), (2.82, y, z+3.05), .1, gold)
        for x in (-2.82, 2.82):
            m.wire((x, y, z+3.05), (x, y, z+12.2), .09, gold)
    for x in (-24, 24):
        for y in (-34, 1, 36):
            m.light(x, y, 5, 30, 'fff0cf')


def build(m):
    field(m)
    west(m)
    east(m)
    north(m)
    south(m)
