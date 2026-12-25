"""Gillette Stadium · Foxborough, Massachusetts.

+Y follows the field axis, 17.75 degrees west of north. Heights are written
as surveyed elevations and lowered to local ground by Z().
"""
from math import cos, sin, radians, pi, hypot
from art import (along, circle, curtain, display, edges, glass, lit, metal, pavers,
                 rectangle, seats, turf, washed)

PLACE = dict(
    name="Gillette Stadium",
    at=[-71.26434448, 42.09090997],
    angle=17.75,
    group="stadium",
    order=10,
    detail=110,
    replace=[],
    view=[0, 14, 18, 17.02, 51, 152],
    anchor=[0, 0, 60],
)

NAVY = "26364f"
STEEL = metal("39465a")
PALE = metal("aeb8c0")
CONCRETE = "c4bfb3"
SEAT = "3a5480"
RED = "b23a42"
WHITE = "f3f4ee"
# The 32 m display terrain smooths the hillside into the west field corner.
# This lifts the turf 1.4 m so that the pack ground stays below it.
TURF = 1.75


def Z(elevation):
    return elevation-79.3


# Radii in metres from the bowl centre against bearing from the local east axis.
# Each row averages the matching survey breaks on the east and west stands.
BREAKS = [  # bearing, front row, club front, suite face
    (-57, 65.5, 93.5, 109.5), (-51, 61.5, 90, 108), (-45, 56, 86.5, 104.3),
    (-39.5, 52.5, 83.5, 102), (-36, 50.5, 80.5, 98.5), (-31.5, 49, 77.5, 96),
    (-27, 47.5, 74.5, 92.5), (-22, 45.5, 73.2, 89.8), (-17, 44.7, 71.5, 88.5),
    (-11, 43.7, 69.8, 87.6), (-5.5, 43, 69.6, 86.8), (0, 42.8, 69.5, 86.4),
    (5.5, 42.8, 69.8, 86.8), (11, 43, 70.9, 87), (17, 44, 72.4, 88.8),
    (22, 46, 73.4, 90.3), (27, 47.6, 75.4, 93), (31.5, 50, 78.3, 96),
    (36, 52.5, 81.5, 99), (39.5, 54.5, 85, 102.8), (45, 58.5, 88.8, 106.8),
    (51, 62, 92.2, 110.8), (57, 66.5, 95.4, 112)]


def at(side, bearing, r):
    a = radians(bearing)
    return side*r*cos(a), r*sin(a)


def board(u):
    """Plan curve of the north video board."""
    return 118-13*(u/54)**2


def rim(u):
    """Outer edge of the north glass hall at roof level.

    A parabola through the surveyed ramp towers. Its depth encloses the
    published 36,000 square foot atrium behind the screen.
    """
    return 143-21*(u/78)**2


def face(m, a, b, z, top, paint):
    m.quad((*a, z), (*b, z), (*b, top), (*a, top), paint)


def tier(m, cols, rows, color, base=None, aisles=True):
    """Seats between front and back points, each with its own elevation."""
    paint = color if callable(color) else lambda i: color
    n = rows if m.detail else 1
    for i, ((a, p), (b, q)) in enumerate(zip(cols, cols[1:])):
        tint = paint(i)
        if tint is None:
            continue
        for j in range(n):
            u, v = along(a, p, j/n), along(b, q, j/n)
            s, t = along(a, p, (j+1)/n), along(b, q, (j+1)/n)
            if m.detail:
                m.quad(u, v, (*v[:2], t[2]), (*u[:2], s[2]), seats(tint))
                u, v = (*u[:2], s[2]), (*v[:2], t[2])
            m.quad(u, v, t, s, seats(tint))
    if base is not None:
        for a, p in (cols[0], cols[-1]):
            m.quad((*a[:2], Z(base)), (*p[:2], Z(base)), p, a, CONCRETE)
    if aisles and m.detail:
        for i, (a, p) in enumerate(cols):
            c, d = cols[min(i+1, len(cols)-1)][0], cols[max(i-1, 0)][0]
            k = hypot(c[0]-d[0], c[1]-d[1])
            x, y = .6*(c[0]-d[0])/k, .6*(c[1]-d[1])/k
            h = (p[2]-a[2])/n+.07
            m.quad((a[0]-x, a[1]-y, a[2]+h), (a[0]+x, a[1]+y, a[2]+h),
                   (p[0]+x, p[1]+y, p[2]+h), (p[0]-x, p[1]-y, p[2]+h), "d3c49f")


def field(m, floor):
    """Football markings only. The playing surface carries no team art."""
    m.cap(floor, TURF, "7d8587")
    m.box(-14.5, 61.4, 0, 47, 7.4, 2.4, "878e8f", bottom=False)
    y0 = 1
    m.cap(rectangle(0, y0-1, 60, 117), TURF+.08, turf("47793f"))
    for j in range(20):
        m.cap(rectangle(0, y0-43.43+4.572*j, 48.77, 4.572), TURF+.14, turf("5b934a" if j % 2 else "508644"))
    for s in (-1, 1):
        m.cap(rectangle(0, y0+s*50.29, 48.77, 9.14), TURF+.14, turf("2f4c78"))
        m.cap(rectangle(s*25.3, y0, 1.83, 113.4), TURF+.18, WHITE)
        m.cap(rectangle(0, y0+s*55.78, 48.77, 1.83), TURF+.18, WHITE)
        y = y0+s*54.86
        gold = "e8c84a"
        m.beam((0, y+s*1.8, TURF), (0, y+s*1.8, TURF+3.05), .15, gold, 5)
        m.beam((0, y+s*1.8, TURF+3.05), (0, y, TURF+3.05), .13, gold, 5)
        m.beam((-2.82, y, TURF+3.05), (2.82, y, TURF+3.05), .11, gold, 5)
        for k in (-1, 1):
            m.beam((k*2.82, y, TURF+3.05), (k*2.82, y, TURF+13.7), .09, gold, 4)
    for j in range(21 if m.detail else 0):
        y = y0-45.72+4.572*j
        m.cap(rectangle(0, y, 48.77, .28 if j % 20 else .5), TURF+.21, WHITE)
        for k in (-1, 1):
            if j % 20:
                m.cap(rectangle(k*2.82, y, .3, 1.5), TURF+.24, WHITE)


def deckhouse(m, x, y, w, d, base, tops, bays, core="2b3440"):
    """An open steel circulation tower with visible floor plates."""
    m.box(x, y, Z(base), w-4.5, d-4, Z(tops[-1])-Z(base)-.3, core, bottom=False)
    for t in tops:
        m.box(x, y, Z(t)-.55, w, d, .55, STEEL, top="9a9d9a")
    if not m.detail:
        return
    for j in range(bays+1):
        v = y-d/2+.35+(d-.7)*j/bays
        for s in (-1, 1):
            m.box(x+s*(w/2-.3), v, Z(base), .55, .55, Z(tops[-1])-Z(base)+1.4, STEEL, bottom=False)
    for t in tops:
        for s in (-1, 1):
            u = x+s*(w/2-.05)
            m.quad((u, y-d/2, Z(t)), (u, y+d/2, Z(t)), (u, y+d/2, Z(t)+1.05), (u, y-d/2, Z(t)+1.05), PALE)


def side_stand(m, side):
    step = 1 if m.detail else 2
    rows = BREAKS[::step]
    club = lambda i: (None if abs(sum(r[0] for r in rows[i:i+2])/2) > 31.5
                      and abs(sum(r[0] for r in rows[i:i+2])/2) < 36 else
                      RED if abs(sum(r[0] for r in rows[i:i+2])/2) < 31.5 else SEAT)
    ground = 78 if side > 0 else 88
    P = lambda b, r, e: (*at(side, b, r), Z(e))
    # The club level breaks at two dark portals on each long side.
    ring = [(P(b, c, 92.2), P(b, s, 98.7)) for b, f, c, s in rows]
    tier(m, ring, 5, club)
    for i, ((b, f, c, s), (b2, f2, c2, s2)) in enumerate(zip(rows, rows[1:])):
        A = lambda r, r2: (at(side, b, r), at(side, b2, r2))
        front, inner = A(c, c2), A(s, s2)
        if club(i) is None:
            m.quad((*front[0], Z(88.6)), (*front[1], Z(88.6)), (*inner[1], Z(88.6)), (*inner[0], Z(88.6)), "4a515b")
            for q in (0, 1):
                m.quad((*front[q], Z(88.6)), (*inner[q], Z(88.6)), (*inner[q], Z(98.7)), (*front[q], Z(92.2)), CONCRETE)
            face(m, *inner, Z(88.6), Z(98.7), "20262e")
        else:
            face(m, *front, Z(87.6), Z(91.3), "1f2937")
            face(m, *A(c-.35, c2-.35), Z(91), Z(92.9), NAVY)
        # Two suite floors. A slim ribbon board follows the upper deck lip.
        face(m, *inner, Z(98.7), Z(112), curtain("566b7e"))
        for low, high, out, paint in ((98.6, 99.7, .5, NAVY), (104.6, 105.7, .7, PALE),
                                      (110.1, 111.4, 1.2, display("284f8c")), (111.4, 113.7, 1.1, NAVY)):
            face(m, *A(s-out, s2-out), Z(low), Z(high), paint)
        # Upper promenade between the two banks of seats, then the back of the bowl.
        mid = A(s+8, s2+8), A(s+9.6, s2+9.6)
        m.quad(*[(*p, Z(118.1)) for p in (*mid[0], *mid[1][::-1])], CONCRETE)
        face(m, *mid[1], Z(118.1), Z(119.4), CONCRETE)
        back = A(s+24, s2+24)
        m.quad(*[(*p, Z(130.6)) for p in (*A(s+22.8, s2+22.8), *back[::-1])], CONCRETE)
        face(m, *back, Z(119), Z(131.8), STEEL)
        face(m, *back, Z(ground), Z(119), "b7b6af")
        if m.detail:
            face(m, *A(s+22.8, s2+22.8), Z(130.6), Z(131.8), PALE)
            for low in (96, 103, 110):
                face(m, *A(s+24.12, s2+24.12), Z(low), Z(low+3.5), curtain("4c6072"))
        # Stepped shoulders behind the corners.
        if 31 <= abs(b+b2)/2 <= 48:
            out = 34 if side < 0 or b < 0 else 32
            block = [*back, *A(s+out, s2+out)[::-1]]
            block = block if (side > 0) == (b2 < b) else block[::-1]
            m.prism(block, Z(ground), Z(107), "a9aaa6", "d5d7d4")
    tier(m, [(P(b, s-1, 113.6), P(b, s+8, 118.1)) for b, f, c, s in rows], 5, SEAT)
    tier(m, [(P(b, s+9.6, 119.4), P(b, s+22.8, 130.4)) for b, f, c, s in rows], 7, SEAT)
    # Close the four radial ends without hiding the raised light arms.
    for b, f, c, s in (rows[0], rows[-1]):
        pts = [(at(side, b, r), e) for r, e in ((s-1, 113.6), (s+8, 118.1), (s+9.6, 119.4), (s+22.8, 130.4), (s+24, 131.8))]
        for (p, e), (q, h) in zip(pts, pts[1:]):
            m.quad((*p, Z(98)), (*q, Z(98)), (*q, Z(h)), (*p, Z(e)), STEEL)
        p, q = at(side, b, s), at(side, b, s+24)
        face(m, p, q, Z(ground), Z(98), "b7b6af")
    light_arc(m, side, rows)
    # Rectangular annexes measured outside the west and east walls.
    x = side*115.5
    m.box(x, 1, Z(ground), 12.5, 76, Z(119.4)-Z(ground), curtain("61717d"), top="d9dcda", bottom=False)
    for y, d in ((49.5, 23), (-48.5, 23)):
        m.box(side*117.5, y, Z(ground), 17, d, Z(122.6)-Z(ground), "bcbab2", top="d9dcda", bottom=False)
        if m.detail:
            for z in (97, 104, 111):
                m.box(side*117.5, y, Z(z), 17.3, d-5, 2.8, curtain("4c6072"), top=False, bottom=False)
            m.box(side*117.5, y, Z(122.6), 8, 10, 1.6, PALE, bottom=False)
    if m.detail:
        for j in range(11):
            m.box(side*121.9, -34+7*j, Z(ground), .5, .7, Z(119.4)-Z(ground), PALE, bottom=False)


def light_arc(m, side, rows):
    """The high tubular lamp gantry leans over the upper rows."""
    line = [(*at(side, b, s+17.3), Z(135.7)) for b, f, c, s in rows]
    for i, (a, b) in enumerate(zip(line, line[1:])):
        m.beam(a, b, .62, STEEL, 4)
        c, d = [(p[0]*1.022, p[1]*1.022, p[2]-1.7) for p in (a, b)]
        if m.detail:
            m.beam(c, d, .28, STEEL, 4)
            m.wire(a, d, .13, PALE)
            m.wire(c, b, .13, PALE)
        n = 5 if m.detail else 1
        for j in range(n):
            p, q = along(a, b, (j+.22)/n), along(a, b, (j+.78)/n)
            m.quad((*p[:2], p[2]+.45), (*q[:2], q[2]+.45), (q[0]*.997, q[1]*.997, q[2]+1.6),
                   (p[0]*.997, p[1]*.997, p[2]+1.6), lit("fff6df"))
        if i % 4 == 1:
            m.light(a[0]*.985, a[1]*.985, a[2], 24, "eef2ff")
    for i, (b, f, c, s) in enumerate(rows):
        if m.detail and i % 2 and i != len(rows)-1:
            continue
        root, knee = at(side, b, s+24), at(side, b, s+23.2)
        m.beam((*root, Z(124)), (*knee, Z(136.4)), .5, STEEL, 4)
        m.beam((*knee, Z(136.4)), line[i], .4, STEEL, 4)


def lower_bowl(m):
    """The front tier, open at the north-east ramp. Returns the field floor."""
    step = 1 if m.detail else 2
    rows = BREAKS[::step]
    def col(side, b, f, c, s):
        t = max(0, (-b-45)/12)
        return (*at(side, b, f), Z(82+.7*t)), (*at(side, b, c), Z(88.2+1.3*t))
    east = [col(1, *r) for r in rows]
    west = [col(-1, *r) for r in rows]
    P = lambda x, y, e: (x, y, Z(e))
    south = [(P(-34, -66, 82.9), P(-40, -93, 90)), (P(-18, -69.7, 83), P(-20, -98.5, 90.4)),
             (P(0, -69.7, 83), P(0, -98.5, 90.4)), (P(18, -69.7, 83), P(20, -98.5, 90.4)),
             (P(34, -66, 82.9), P(40, -93, 90))]
    north = [(P(8, 64.5, 82), P(8, 92, 90)), (P(-4, 64.5, 82), P(-6, 92, 90)),
             (P(-17, 64.5, 82), P(-21, 92, 89.6)), (P(-28, 62.5, 82), P(-38, 89, 88.6))]
    end = [(P(36.5, 60.5, 82), P(39, 88, 88.4))]
    cols = north+west[::-1]+south+east+end
    tier(m, cols, 8, SEAT, 78)
    for (a, _), (b, _) in zip(cols, cols[1:]):
        m.quad((*a[:2], 0), (*b[:2], 0), b, a, NAVY)
    if m.detail:
        # A pale parapet picks out the first row around the field.
        m.rail([(p[0], p[1], p[2]+.55) for p, _ in cols], .09, PALE, 3)
    return [a[:2] for a, _ in cols][::-1]


def corners(m):
    """Club seating beyond the main arcs, with the south-end concourses."""
    P = lambda x, y, e: (x, y, Z(e))
    b, f, c, s = BREAKS[-1]
    for k in (-1, 1):
        cols = [(P(*at(k, b, c), 92.2), P(*at(k, b, s), 98.9)),
                (P(k*45, 84.5, 92.2), P(k*54, 104, 100.8)),
                (P(k*39, 88.5, 92), P(k*40, 110.5, 100.8))]
        tier(m, cols, 6, SEAT, 88)
        for (p, _), (q, _) in zip(cols, cols[1:]):
            face(m, p[:2], q[:2], Z(87.6), Z(92.4), NAVY)
        for (_, p), (_, q) in zip(cols, cols[1:]):
            face(m, p[:2], q[:2], Z(79.5 if k > 0 else 90), p[2], CONCRETE)
        # Close the landing between the upper deck and the glass hall.
        gap = [at(k, b, s), at(k, b, s+24), (k*54, 108), (k*54, 104)]
        m.cap(gap if k > 0 else gap[::-1], Z(98.6), CONCRETE)
        # A short southern return meets the end-zone deck.
        b0, f0, c0, s0 = BREAKS[0]
        cols = [(P(*at(k, b0, c0), 92.2), P(*at(k, b0, s0), 98.7)),
                (P(k*40, -93, 92.2), P(k*47, -105, 98))]
        tier(m, cols, 5, SEAT, 88)
        face(m, cols[0][0][:2], cols[1][0][:2], Z(89), Z(92.4), NAVY)
    deck = [(-47, -105), (-28, -113.5), (28, -113.5), (47, -105), (40, -93), (20, -98.5), (-20, -98.5), (-40, -93)]
    m.cap(deck, Z(93.9), "a7a9a4")
    for p, q in zip(deck[4:], deck[5:]):
        face(m, p, q, Z(90), Z(93.9), NAVY)
    # South-west club at 121 m and the narrower south-east link at 117.5 m.
    west = [(-59.6, -91.8), (-72.7, -111.9), (-50, -117), (-28, -123), (-28, -108), (-46, -99.5)]
    m.prism(west, Z(91), Z(121), curtain("66798a"), "dfe1dd")
    east = [(60, -92.5), (49.6, -106), (39.5, -108.5), (30, -113), (30, -120), (42, -115), (54, -112.8), (67, -103)]
    m.prism(east[::-1], Z(78), Z(94), "b7b6af")
    m.prism(east[::-1], Z(94), Z(117.5), curtain("5b6d7d"), "b9bdbb")
    if m.detail:
        for ring in (west, east[::-1]):
            for z in (99.5, 106, 112.5):
                for p, q in edges([(x*1.002, y*1.004) for x, y in ring]):
                    face(m, p, q, Z(z), Z(z+1), PALE)


def south_end(m):
    """Open ramps behind the smaller video board."""
    deckhouse(m, 0, -134, 69, 25, 79, (88, 94, 99.5, 105, 111), 9)
    for y, d, top in ((-125, 9, 116.4), (-143.5, 6, 114)):
        m.box(0, y, Z(111), 69, d, Z(top)-Z(111), "8b9298", top="b4b8b6", bottom=False)
    face(m, (-28, -113.5), (28, -113.5), Z(93.9), Z(111.8), curtain("51667a"))
    m.box(0, -117.5, Z(93.9), 56, 7.9, Z(116)-Z(93.9), "565e67", top="b4b8b6", bottom=False)
    m.box(0, -115.4, Z(111.6), 52, 2.6, Z(125.2)-Z(111.6), "1d2530")
    face(m, (-25, -114), (25, -114), Z(112.1), Z(124.7), display("34588d"))
    for u in (-30, 30):
        m.box(u, -117, Z(94), 6.5, 7, Z(119.5)-Z(94), PALE, bottom=False)


def north_end(m):
    """Glass hall and one curved screen across the full north end."""
    n = 14 if m.detail else 8
    us = [-54+108*i/n for i in range(n+1)]
    front = [(u, board(u)) for u in us]
    rear = [(u*1.01, board(u)+2.2) for u in us]
    for i, (a, b) in enumerate(zip(front, front[1:])):
        c, d = rear[i], rear[i+1]
        face(m, a, b, Z(100.4), Z(119.4), "151c26")
        k = lambda p: (p[0], p[1]-.12)
        face(m, k(a), k(b), Z(100.9), Z(119.2), display("2f5a9c" if i*4//n % 2 else "3a6fae"))
        m.quad((*a, Z(119.4)), (*b, Z(119.4)), (*d, Z(119.4)), (*c, Z(119.4)), PALE)
        face(m, d, c, Z(114.6), Z(119.4), STEEL)
        # Sheltered hospitality balconies beneath the screen.
        face(m, k(a), k(b), Z(96.4), Z(97.7), NAVY)
        face(m, (a[0], a[1]+3), (b[0], b[1]+3), Z(97.6), Z(100.4), curtain("6c7f8f"))
        m.quad((*a, Z(97.4)), (*b, Z(97.4)), (b[0], b[1]+3, Z(97.4)), (a[0], a[1]+3, Z(97.4)), "a7a9a4")
        # The stepped plant roof sits behind the display.
        e, f = (c[0], c[1]+8), (d[0], d[1]+8)
        m.quad((*c, Z(118.4)), (*d, Z(118.4)), (*f, Z(118.4)), (*e, Z(118.4)), "c9c6c2")
        face(m, f, e, Z(114.6), Z(118.4), "aaa9a5")
    for s in (0, -1):
        p, q = front[s], rear[s]
        r = (q[0], q[1]+8)
        face(m, p, q, Z(97), Z(119.4), STEEL)
        face(m, q, r, Z(114.6), Z(118.4), "aaa9a5")
    k = 24 if m.detail else 12
    top = [(x, rim(x)) for x in (-78+156*i/k for i in range(k+1))]
    low = [(x*.955, y-4.2) for x, y in top]
    ends = [at(1, 57, 136), *[(u, board(u)+1.8) for u in (54, 27, 0, -27, -54)], at(-1, 57, 136)]
    roof = top[::-1]+ends[::-1]
    m.cap(roof, Z(114.6), "a4aaac")
    m.cap([*low[::-1], *ends[::-1]], Z(97), "9c8668")
    for i, (a, b) in enumerate(zip(top, top[1:])):
        c, d = low[i], low[i+1]
        def lift(p, q, z):
            t = (z-97)/(114.6-97)
            return *along(p, q, t), Z(z)
        for z, h, paint in ((97, 98.3, STEEL), (98.3, 105.6, curtain("8ba0a9")),
                            (105.6, 106.3, STEEL), (106.3, 113, curtain("8ba0a9")), (113, 114.6, PALE)):
            m.quad(lift(d, b, z), lift(c, a, z), lift(c, a, h), lift(d, b, h), paint)
        if m.detail:
            m.quad((*b, Z(114.6)), (*a, Z(114.6)), (*a, Z(115.7)), (*b, Z(115.7)), PALE)
            for t in (0, .25, .5, .75):
                p, q = along(c, d, t), along(a, b, t)
                m.wire((*p, Z(97.1)), (*q, Z(114.5)), .22 if t == 0 else .1, STEEL if t == 0 else PALE)
    # Radial walls complete the hall against the ends of the seating arcs.
    for s in (0, -1):
        side = 1 if s else -1
        p = at(side, 57, 136)
        m.quad((*low[s], Z(97)), (*p, Z(97)), (*p, Z(114.6)), (*top[s], Z(114.6)), curtain("71838d"))
    # Blank sign cabinets leave the building anonymous on the map.
    for u in (-33, 33):
        slope = -(1 if u > 0 else -1)*0.228
        m.box(u, rim(u)-1.2, Z(115), 25, 1.1, 3.4, "1e2b42", slope)
        m.box(u, rim(u)-1.2, Z(118.4), 17, 1.1, 4.1, washed("3f69ad"), slope)
    # Public concourse on the hillside and the ground-level opening to its east.
    ledge = [(9, 92), (9, 138), (-10, 138), (-58, 125), (-73, 116), (-57, 104), (-38, 89), (-21, 92)]
    m.cap(ledge, Z(90.35), pavers("c5c0b4"))
    for p, q in zip(ledge, ledge[1:5]):
        face(m, p, q, Z(79), Z(90.35), "b9b2a3")
    block = [(43, 113), (55, 107), (74, 114), (72, 121), (43, 130)]
    m.prism(block, Z(78), Z(97), "c3bcae", False)
    for i in range(1, k, 2 if m.detail else 3):
        x, y = low[i]
        x, y = x*.96, y-3
        if x < 42:
            m.box(x, y, Z(79), .95, .95, Z(97)-Z(79), STEEL, bottom=False)
    for x in ((-48, -36, -24, -12, 0, 13, 26, 37) if m.detail else ()):
        m.box(x, board(x)+3.5, Z(79), .9, .9, Z(97)-Z(79), STEEL, bottom=False)
    with m.drape():
        m.cap([(20, 62), (36, 62), (39, 112), (38, 141), (19, 141)], .16, pavers("bdb9ae"))
    # The arched entry bridge crosses the opening at the surveyed deck height.
    m.box(26, 126, Z(90.4), 35, 6.5, .9, STEEL, top="b9b8b1")
    for y in (122.8, 129.2):
        arch = [(9+34*i/8, y, Z(81.5+7.6*sin(pi*i/8))) for i in range(9)]
        for i, (a, b) in enumerate(zip(arch, arch[1:])):
            m.beam(a, b, .33, STEEL, 4)
            if m.detail:
                m.wire(a, (a[0], y, Z(90.5)), .16, STEEL)
                m.wire(a, (b[0], y, Z(90.5)), .12, STEEL)
        face(m, (9, y), (43, y), Z(91.3), Z(92.4), PALE)
    # Planting beside the entry ramp.
    for x, y, h in ((13, 72, 5), (15, 81, 6.5), (12.5, 90, 6), (15, 99, 5)):
        with m.drape():
            m.tree(x, y, 0, h, "pine")
    # North stair from the plaza to the upper concourse.
    count = 14 if m.detail else 5
    for j in range(count):
        t = j/count
        top_z = 90.2-6.9*(j+.5)/count
        m.box(-12.7, 160+30*(t+.5/count), Z(81), 8, 30/count, Z(top_z)-Z(81), "d3cdbf", bottom=False)
    m.box(-12.7, 149, Z(82), 8, 22, Z(90.3)-Z(82), "c9c3b6", bottom=False)
    with m.drape():
        m.cap(rectangle(-12.7, 192.5, 13, 9), .15, pavers("c5c0b4"))
    for x in (-17, -8.4):
        m.quad((x, 160, Z(80)), (x, 188, Z(80)), (x, 188, Z(84.9)), (x, 160, Z(91.3)), "b5ad9d")


def lighthouse(m):
    """Tapered octagon, open gallery and lantern reaching 218 feet above the field."""
    x, y = 0, 152.5
    ring = lambda r: circle(x, y, r, 8, pi/8)
    low, high = ring(8.3), ring(5.9)
    cast = "cec5b4"
    m.prism(low, Z(79), Z(85), cast, cap=False)
    m.prism(low, Z(85), Z(128), cast, cap=False, roof=high)
    # Four opposite recesses hold tall lit panels with a dark ladder frame.
    for i, ((a, b), (c, d)) in enumerate(zip(edges(low), edges(high))):
        if i % 2 == 0:
            continue
        def spot(t, w, out):
            p, q = along(a, c, t), along(b, d, t)
            u, v = along(p, q, .5-w), along(p, q, .5+w)
            grow = lambda s: (x+(s[0]-x)*out, y+(s[1]-y)*out, Z(85+43*t))
            return grow(u), grow(v)
        u, v = spot(.04, .36, 1.018)
        s, t = spot(.985, .36, 1.018)
        m.quad(u, v, t, s, STEEL)
        count = 9 if m.detail else 3
        for j in range(count):
            u, v = spot(.05+.93*(j+.06)/count, .28, 1.035)
            s, t = spot(.05+.93*(j+.94)/count, .28, 1.035)
            m.quad(u, v, t, s, washed("d9dbe4"))
    m.prism(ring(5.95), Z(128), Z(131.4), lit("dbe6f4"), cap=False, roof=ring(6.05))
    m.prism(ring(6.1), Z(130.3), Z(132), STEEL, cap="8d9397", roof=ring(8.6))
    m.sides(ring(8.6), Z(132), ring(8.75), Z(133.3), glass("9fc0cb"))
    if m.detail:
        m.edge(ring(8.75), Z(133.35), .07, PALE, 3)
        for p, q in zip(ring(6.1), ring(8.5)):
            m.beam((*p, Z(129)), (*q, Z(131.8)), .17, STEEL, 3)
    m.prism(ring(5.7), Z(132), Z(140.6), lit("dfe9f6"), cap=False, roof=ring(6.3))
    if m.detail:
        for p, q in zip(ring(5.78), ring(6.38)):
            m.beam((*p, Z(132)), (*q, Z(140.6)), .15, STEEL, 3)
        for (a, b), (c, d) in zip(edges(ring(5.76)), edges(ring(6.36))):
            for t in (.33, .67):
                m.wire((*along(a, b, t), Z(132)), (*along(c, d, t), Z(140.6)), .08, STEEL)
    m.prism(ring(6.3), Z(140.6), Z(142.6), NAVY, cap=False, roof=ring(7.3))
    m.prism(ring(7.3), Z(142.6), Z(145.75), NAVY, "aeb1b0", ring(6.2))
    m.light(x, y, Z(136), 26, "dfe9ff")


def build(m):
    floor = lower_bowl(m)
    field(m, floor)
    for side in (-1, 1):
        side_stand(m, side)
        tops = (90.5, 95.5, 100.5, 105.5, 111) if side > 0 else (97, 102, 107, 112)
        deckhouse(m, side*87.5, 137, 12.5, 58, 79 if side > 0 else 90, tops, 7)
        m.box(side*87.5, 154, Z(tops[-1]), 9, 11, Z(118)-Z(tops[-1]), PALE, bottom=False)
    corners(m)
    south_end(m)
    north_end(m)
    lighthouse(m)
    # Low field house attached to the east wall.
    m.box(136, -1.5, Z(77.5), 27, 73, Z(90.2)-Z(77.5), "c9c7bf", top="e3e4e0", bottom=False)
    m.box(133, 4, Z(90.2), 8, 40, 3.7, PALE, bottom=False)
    m.box(134.5, -47, Z(77.5), 16, 16, Z(84.5)-Z(77.5), "bdbab1", top="d7d8d4", bottom=False)
    if m.detail:
        for j in range(9):
            m.box(149.6, -33.5+8*j, Z(80), .3, 4.8, 5.2, glass("49606f"))
    for x, y in ((-33, 151), (33, 151), (100, -75), (-130, 0), (-130, 40), (-130, -40)):
        with m.drape():
            m.light(x, y, 5, 13, "ffcf96", True)
