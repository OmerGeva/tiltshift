"""Wankhede Stadium, D Road, Churchgate, Mumbai.

Plan positions use a compass bearing and a radius from the centre of the
roof ring. The ring has 45 equal bays. Bay k is centred near 8k degrees.
"""
from math import cos, pi, radians, sin
from art import (circle, glass, lit, metal, rectangle, seats, turf, warm, washed)


def P(az, r, z=None):
    a = radians(az)
    p = (r*sin(a), r*cos(a))
    return p if z is None else (*p, z)


def edge(k):
    return 8*k-4.7


NORTH, EAST, SE, PAVILION, GARWARE, WEST = (-7, 7), (7, 15), (15, 18), (18, 23), (23, 29), (29, 38)
COVERED = (NORTH, SE, GARWARE)
SECTORS = (NORTH, EAST, SE, PAVILION, GARWARE, WEST)
BACK = {NORTH: 103.3, SE: 103.3, GARWARE: 103.3, PAVILION: 98, EAST: 89.4, WEST: 89.4}


def plan(extra, spread=0):
    """The building outline, counterclockwise. The deeper stands can take
    a little more room at their ends."""
    ring = []
    for i, s in enumerate(SECTORS):
        r = BACK[s]
        before, after = BACK[SECTORS[i-1]], BACK[SECTORS[(i+1) % len(SECTORS)]]
        bearings = [edge(k) for k in range(s[0], s[1]+1)]
        bearings[0] += spread*((before > r)-(before < r))
        bearings[-1] += spread*((after < r)-(after > r))
        ring += [P(az, r+extra) for az in bearings]
    return ring[::-1]


PLACE = dict(name="Wankhede Stadium", at=[72.8258652, 18.9389221], angle=0, group="attraction",
             view=[0, 0, 12, 17.2, 52, -24], detail=110, anchor=[0, 0, 32],
             replace=[plan(.3)],
             lot=dict(ground=plan(1.5, 1), surface="plaza"))

CREAM, CONCRETE, PEACH = "d9cbae", "b3b0a6", "cfa67c"
STEEL, DARK = metal("5d6f86"), metal("414d5d")
MEMBRANE, UNDER = "efeadb", "e2d3a0"
FASCIA = "3f6d9e"
SHADE = glass("39444c")
SEATS = [seats(c) for c in ("4a74ad", "6f9a78", "8f999f")]


def band(m, a, b, r0, z0, r1, z1, paint, flip=False):
    """One flat facet between two bearings. Faces up, or in when vertical."""
    q = [P(a, r0, z0), P(b, r0, z0), P(b, r1, z1), P(a, r1, z1)]
    m.quad(*(q[::-1] if flip else q), paint)


def spans(sector):
    """Bay limits, with a narrow passage left open between stands."""
    first, last = sector
    for k in range(first, last):
        yield k, edge(k)+(.6 if k == first else 0), edge(k+1)-(.6 if k == last-1 else 0)


def tier(m, k, a, b, near, far, rows, drop, shift=0):
    """Raked seats over a blank coloured balcony front."""
    (r0, z0), (r1, z1) = near, far
    n = rows if m.detail else 1
    paint = SEATS[(k*2+shift) % 3]
    for i in range(n):
        s, t = i/n, (i+1)/n
        ra, rb = r0+(r1-r0)*s, r0+(r1-r0)*t
        za, zb = z0+(z1-z0)*s, z0+(z1-z0)*t
        if m.detail:
            band(m, a, b, ra, za, ra, zb, paint)
            za = zb
        band(m, a, b, ra, za, rb, zb, paint)
    band(m, a, b, r0-.05, z0-drop, r0-.05, z0+.75, FASCIA if drop < 2 else CREAM)
    if m.detail:
        h = (z1-z0)/n+.07
        band(m, a, a+.62*80/r1, r0, z0+h, r1, z1+h, "d3cfc2")


def flank(m, az, profile, paint, flip):
    """A radial end wall. Each profile step is (radius, top)."""
    for (r0, z0), (r1, z1) in zip(profile, profile[1:]):
        q = [P(az, r0, 0), P(az, r1, 0), P(az, r1, z1), P(az, r0, z0)]
        m.quad(*(q[::-1] if flip else q), paint)


def occupied(k, floor):
    return (k*7+floor*11+k*floor*3) % 9 < 2


def lower_bowl(m, k, a, b):
    tier(m, k, a, b, (72.6, 1.5), (84, 6.6), 6, 1.5)
    band(m, a, b, 84, 6.6, 84, 8.2, SHADE)


def covered(m, sector):
    for k, a, b in spans(sector):
        lower_bowl(m, k, a, b)
        tier(m, k, a, b, (81.6, 8.9), (89, 12.4), 4, 1.1, 1)
        band(m, a, b, 81.6, 7.8, 84, 7.8, CONCRETE, True)
        band(m, a, b, 89, 12.4, 89, 14.6, SHADE)
        tier(m, k, a, b, (84.2, 14.6), (102, 23.4), 8, 1.1, 2)
        band(m, a, b, 84.2, 13.5, 89, 13.5, CONCRETE, True)
        # Concourse floors behind the stand, open between the main columns.
        r = 103.1
        band(m, a, b, r-.9, 0, r-.9, 23.4, SHADE, True)
        for f, z in enumerate((0, 4.6, 9.2, 13.8, 18.4)):
            low, high = (z+3.5, z+4.9) if f < 4 else (21.9, 24.4)
            band(m, a, b, r, low, r, high, CREAM, True)
            if m.detail or f == 4:
                band(m, a, b, r-.9, high, r, high, CREAM)
            if occupied(k, f):
                c = (a+b)/2
                band(m, c-1.5, c+1.5, r-.82, z+.9, r-.82, z+3.2, warm("d8b078"), True)
            if m.detail:
                band(m, a, b, r-.9, low, r, low, CONCRETE, True)
                if f:
                    m.wire(P(a, r, z+1.2), P(b, r, z+1.2), .05, STEEL)
        band(m, a, b, 102, 23.4, 102, 24.4, CREAM)
        if m.detail and k % 2:
            c = (a+b)/2
            band(m, c-.8, c+.8, 92.6, 19.3, 92.6, 21.5, "39424a")
            band(m, c-.8, c+.8, 92.6, 21.5, 97, 21.5, PEACH)
            for t, f in ((c-.8, True), (c+.8, False)):
                q = [P(t, 92.6, 18.8), P(t, 97, 21), P(t, 97, 21.5), P(t, 92.6, 21.5)]
                m.quad(*(q if f else q[::-1]), PEACH)
    shape = [(72.6, 2.3), (84, 7.2), (84.2, 15.4), (102.2, 24.3), (103.1, 24.4)]
    first, last = edge(sector[0])+.6, edge(sector[1])-.6
    flank(m, first, shape, PEACH, True)
    flank(m, last, shape, PEACH, False)


def open_stand(m, sector):
    """The lower east and west stands. Tall posts carry the ring above."""
    for k, a, b in spans(sector):
        lower_bowl(m, k, a, b)
        tier(m, k, a, b, (80.6, 8.5), (88.4, 12.6), 4, 1.1, 1)
        band(m, a, b, 80.6, 7.4, 84, 7.4, CONCRETE, True)
        r = 89.2
        band(m, a, b, 88.4, 12.6, 88.4, 13.7, CREAM)
        band(m, a, b, 88.4, 13.7, r, 13.7, CREAM)
        band(m, a, b, r, 0, r, 3.1, SHADE, True)
        band(m, a, b, r+.15, 3.1, r+.15, 5.8, CREAM, True)
        band(m, a, b, r, 5.8, r, 9.5, glass("59483d"), True)
        band(m, a, b, r+.15, 9.5, r+.15, 13.7, CREAM, True)
        for i in range(4):
            c = a+(b-a)*(i+.5)/4
            if m.detail or (k+i*3) % 7 == 0:
                hot = (k+i*3) % 7 == 0
                band(m, c-.62, c+.62, r+.06, 6.2, r+.06, 9.1, warm("c98a50") if hot else "8a5f42", True)
        for z in (13.9, 17.1, 20.3):
            if m.detail:
                m.beam(P(edge(k), 88.8, z), P(edge(k+1), 88.8, z), .27, STEEL, 4)
            else:
                m.wire(P(edge(k), 88.8, z), P(edge(k+1), 88.8, z), .27, STEEL)
        if m.detail:
            for i in range(1, 6):
                c = a+(b-a)*i/6
                m.wire(P(c, 88.8, 13.9), P(c, 88.8, 20.3), .055, DARK)
            for z in (15.5, 18.7):
                m.wire(P(a, 88.85, z), P(b, 88.85, z), .035, "8794a0")
    for k in range(sector[0], sector[1]+1):
        az = edge(k)
        m.box(*P(az, 88.8), 0, 1.35, 1.35, 21.6, STEEL, -radians(az), bottom=False)
    shape = [(72.6, 2.3), (84, 7.2), (84.2, 11.1), (89.2, 13.7)]
    first, last = edge(sector[0])+.6, edge(sector[1])-.6
    flank(m, first, shape, PEACH, True)
    flank(m, last, shape, PEACH, False)


def pavilion(m):
    """Stacked balconies, without fabric overhead."""
    for k, a, b in spans(PAVILION):
        lower_bowl(m, k, a, b)
        for f, z in enumerate((8.2, 11.7)):
            band(m, a, b, 81, z, 85, z, CONCRETE)
            band(m, a, b, 81, z-.5, 81, z+.85, FASCIA)
            band(m, a, b, 81, z-.5, 85, z-.5, CONCRETE, True)
            band(m, a, b, 85, z, 85, z+3, SHADE)
            for i in range(3):
                if occupied(k+i, f):
                    c = a+(b-a)*(i+.5)/3
                    band(m, c-1, c+1, 84.9, z+.4, 84.9, z+2.6, warm("e0bd84"))
        tier(m, k, a, b, (81.2, 15.3), (95, 20.6), 6, .9, 2)
        band(m, a, b, 81.2, 14.4, 85, 14.4, CONCRETE, True)
        r = 97.8
        band(m, a, b, 95, 20.6, 95, 21.6, CREAM)
        band(m, a, b, 95, 21.6, r, 21.6, CREAM)
        band(m, a, b, r, 0, r, 21.6, CREAM, True)
        for f in range(5):
            z = 1+f*4.1
            band(m, a+.5, b-.5, r+.06, z, r+.06, z+2.5, SHADE, True)
            if occupied(k, f+2):
                c = (a+b)/2+(f % 2)*1.6-.8
                band(m, c-.75, c+.75, r+.12, z+.2, r+.12, z+2.3, warm("dcb27a"), True)
    shape = [(72.6, 2.3), (81, 6.2), (81.2, 16.1), (95, 21.5), (97.8, 21.6)]
    flank(m, edge(18)+.6, shape, PEACH, True)
    flank(m, edge(23)-.6, shape, PEACH, False)


def end_box(m, a, b):
    """The dark sight screen and the glazed room over it."""
    n = 2
    for i in range(n):
        u, v = a+(b-a)*i/n, a+(b-a)*(i+1)/n
        band(m, u, v, 72.2, 0, 72.2, 6.9, "282e33")
        band(m, u, v, 72.2, 6.9, 81, 6.9, CREAM)
        band(m, u, v, 80.7, 6.9, 80.7, 7.9, CREAM)
        band(m, u, v, 80.7, 7.9, 80.7, 12.9, SHADE)
        band(m, u, v, 80.4, 10.2, 80.4, 10.7, CREAM)
        band(m, u, v, 80.7, 12.9, 84.4, 12.9, CREAM)
        if m.detail:
            for j in range(5):
                c = u+(v-u)*j/5
                m.wire(P(c, 80.6, 7.9), P(c, 80.6, 12.9), .07, STEEL)
    c = (a+b)/2+1.2
    band(m, c-1.1, c+1.1, 80.6, 8.1, 80.6, 10, warm("ead0a0"))
    for az, flip in ((a, True), (b, False)):
        for r0, r1, z in ((72.2, 80.7, 6.9), (80.7, 84.4, 12.9)):
            q = [P(az, r0, 0), P(az, r1, 0), P(az, r1, z), P(az, r0, z)]
            m.quad(*(q[::-1] if flip else q), CREAM)


def vault(m, k, inner, outer, z0, z1, rise):
    """One bay of stretched fabric, bowed up between its two ribs."""
    n = 5 if m.detail else 2
    a, b = edge(k)+.25, edge(k+1)-.25
    for i in range(n):
        u, v = a+(b-a)*i/n, a+(b-a)*(i+1)/n
        hu, hv = rise*sin(pi*i/n), rise*sin(pi*(i+1)/n)
        q = [P(u, inner, z0+hu), P(v, inner, z0+hv), P(v, outer, z1+hv*.8), P(u, outer, z1+hu*.8)]
        m.quad(*q, MEMBRANE)
        m.quad(*[(x, y, z-.12) for x, y, z in q[::-1]], UNDER)


def roof(m):
    top, low, ring = 28.55, 26.4, 86.2
    for s in SECTORS:
        for k in range(*s):
            if s in COVERED:
                vault(m, k, 87, 103.4, 26.75, 25, 1.15)
            elif s != PAVILION:
                vault(m, k, 87, 90.6, 26.75, 26.4, .8)
    for k in range(45):
        a, b = edge(k), edge(k+1)
        s = next(s for s in SECTORS if s[0] <= k < s[1] or s[0] <= k-45 < s[1])
        m.beam(P(a, ring, top), P(b, ring, top), .27, STEEL, 4)
        if m.detail:
            m.beam(P(a, ring, low), P(b, ring, low), .27, STEEL, 4)
        else:
            m.wire(P(a, ring, low), P(b, ring, low), .27, STEEL)
        n = 3 if m.detail else 2
        for i in range(n):
            u, v = a+(b-a)*i/n, a+(b-a)*(i+1)/n
            c = (u+v)/2
            m.wire(P(u, ring, low), P(c, ring, top), .12, STEEL)
            m.wire(P(c, ring, top), P(v, ring, low), .12, STEEL)
        # Open purlins reach past the ring over the playing area.
        for r in (84.1, 81.6, 79) if m.detail else (82.6, 79):
            z = top+(ring-r)*.045
            m.wire(P(a, r, z), P(b, r, z), .13 if m.detail else .17, STEEL)
        m.wire(P(a, ring, top), P(a, 79, 28.87), .17, STEEL)
        m.wire(P(a, ring, low), P(a, 79, 28.87), .17, STEEL)
        back = 103.4 if s in COVERED else 97 if s == PAVILION else 90.6
        if s in COVERED or s == PAVILION:
            tail = 25 if s in COVERED else 24.2
            m.beam(P(a, ring, 27.1), P(a, back, tail), .3, DARK, 4)
            m.wire(P(a, ring, low), P(a, back-6, tail-1.1), .2, DARK)
            m.wire(P(a, back-6, tail-1.1), P(a, back, tail), .16, DARK)
            m.box(*P(a, back), 0, 1.15, 1.15, tail, STEEL, -radians(a), top=False, bottom=False)
            if m.detail:
                for t in range(2):
                    r = ring+(back-6-ring)*(t+.5)/2
                    m.wire(P(a, r-1.6, low-(low-tail+1.1)*(t+.2)/2), P(a, r+1, 27.1-(27.1-tail)*(r+1-ring)/(back-ring)), .11, DARK)
        else:
            # Forked brackets on the open stands.
            m.wire(P(a, 88.8, 21.4), P(a, ring, low), .28, STEEL)
            m.wire(P(a, 88.8, 21.4), P(a, 90.6, 26.4), .25, STEEL)
            m.wire(P(a, ring, 27.2), P(a, 90.6, 26.4), .22, STEEL)
        if s in COVERED and k % 2 == 0:
            m.column(*P((a+b)/2, 101.6), 25.9, .62, .95, metal("b9bdb9"), 6 if m.detail else 4)


def screen(m, az):
    """A large blank screen between the posts."""
    x, y = P(az, 87.4)
    a = -radians(az)
    m.box(x, y, 14.2, 13.4, .7, 7.2, DARK, a, bottom=False)
    fx, fy = P(az, 87)
    w = rectangle(fx, fy, 12.5, .02, a)
    m.quad((*w[0], 14.7), (*w[1], 14.7), (*w[1], 20.9), (*w[0], 20.9), lit("49698f"))


def mast(m, az):
    """A slender pole and a tall, inward-facing lamp frame."""
    x, y = P(az, 105)
    a = -radians(az)
    m.column(x, y, 0, 1.05, 58.4, metal("c4c9cb"), 10 if m.detail else 6, .5)
    m.box(x, y, 0, 3.4, 3.4, .9, CONCRETE, a, bottom=False)
    fx, fy = P(az, 104.4)
    m.box(fx, fy, 58, 6.9, .34, 12, DARK, a)
    lamp = lit("fff6df")
    for row in range(8):
        z = 58.45+row*1.44
        for i in range(6 if m.detail else 1):
            u = (i-2.5)*1.1 if m.detail else 0
            w = .8 if m.detail else 5.7
            gx, gy = P(az, 104.15)
            r = rectangle(gx+u*cos(a), gy+u*sin(a), w, .02, a)
            h = .92 if m.detail else .72
            m.quad((*r[0], z), (*r[1], z), (*r[1], z+h), (*r[0], z+h), lamp)
    m.light(*P(az, 104), 64, 24, "fff3d6")


def ground(m):
    n = 60 if m.detail else 36
    m.cap(circle(0, 0, 73, n), .1, "a9a497", [circle(0, 0, 70.6, n)])
    # Mown strips clipped to the circular outfield.
    n, r = 14, 70.6
    for i in range(n):
        y0, y1 = -r+2*r*i/n, -r+2*r*(i+1)/n
        side = [(max(0, r*r-y*y)**.5, y) for y in (y0+(y1-y0)*j/3 for j in range(4))]
        ring = side + [(-x, y) for x, y in side[::-1]]
        if i == 0:
            ring = ring[1:-1]+[(0, -r)]
        if i == n-1:
            ring = ring[:3]+[(0, r)]+ring[5:]
        m.cap(ring, .1, turf("5f9849" if i % 2 else "6aa551"))
    # The central square, with red soil strips running north and south.
    for i in range(9):
        if i % 2 == 0 or m.detail:
            m.cap(rectangle((i-4)*3.3, 0, 3.05, 22.4), .15,
                  washed("b98b63") if i % 2 == 0 else turf("86a35c"))
    m.cap(rectangle(0, 0, 3.05, 20.1), .19, washed("d3b184"))
    n = 60 if m.detail else 30
    for i in range(n):
        band(m, i*360/n, (i+1)*360/n, 66.6, .17, 67.1, .17, washed("f4f3ea"))
        band(m, i*360/n, (i+1)*360/n, 70.4, .1, 70.4, 1.05, FASCIA)
        if m.detail and i % 2:
            band(m, i*360/n, (i+.8)*360/n, 27.3, .17, 27.6, .17, washed("f4f3ea"))
    if m.detail:
        for s in (-1, 1):
            m.cap(rectangle(0, s*8.84, 3.66, .14), .23, washed("ffffff"))
            m.cap(rectangle(0, s*10.06, 2.64, .14), .23, washed("ffffff"))
            for x in (-.11, 0, .11):
                m.column(x, s*10.06, .2, .03, .71, "f0d8a0", 4)
        for i in range(45):
            m.wire(P(8*i, 71.9, .1), P(8*i, 71.9, 2.7), .04, DARK)
            m.wire(P(8*i, 71.9, 2.7), P(8*i+8, 71.9, 2.7), .03, DARK)


def build(m):
    ground(m)
    for s in COVERED:
        covered(m, s)
    for s in (EAST, WEST):
        open_stand(m, s)
    pavilion(m)
    end_box(m, -4.7, 7)
    end_box(m, 180.2, 191.3)
    roof(m)
    screen(m, 83.3)
    screen(m, -96.7)
    for az in (41, 127.3, 219, -46.7):
        mast(m, az)
    # Soft light over the seats at night, and small lamps in the entrance passages.
    for az in range(0, 360, 45):
        m.light(*P(az+12, 86), 17, 26, "f3e8cc")
    for s in SECTORS:
        m.light(*P(edge(s[0]), BACK[s]-3), 4, 9, "ffcf94")
