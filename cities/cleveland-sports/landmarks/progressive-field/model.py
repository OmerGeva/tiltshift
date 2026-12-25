"""Progressive Field · Cleveland, Ohio.

Survey coordinates are metres east and north of the site-pack origin, with heights
from the main concourse (204.9 m). The object's own origin is on the outfield grass,
60 m east and 20 m south of the pack origin and 6 m below that concourse.
"""
from math import atan2, cos, hypot, pi, radians, sin, tau
from art import (
    along, clay, convex_parts, curtain, display, glass, lit, metal, rectangle, seats, standing_seam, turf,
)
from architecture import stand

PLACE = {'name': 'Progressive Field',
 'at': [-81.68528145, 41.49581992],
 'angle': 0,
 'group': 'attraction',
 'order': 1,
 'view': [2, -14, 12, 17.07, 52, 203],
 'detail': 170,
 'replace': [],
 'anchor': [0, -95, 44]}

STEEL = metal("e6e9e4")
WHITE = "e9ebe6"
CONCRETE = "cfc8b8"
STONE = "e3cfa6"
OCHRE = "c89a5c"
NAVY = "2f4868"
PANES = glass("4b6270")
ROOMS = curtain("5a7583")


class Site:
    """Accept survey coordinates and pass them on around the object's origin."""
    dx, dy, dz = -60, 20, 6

    def __init__(self, m):
        self.m, self.detail = m, m.detail

    def p(self, a):
        return a[0]+self.dx, a[1]+self.dy, a[2]+self.dz

    def ring(self, r):
        return [(x+self.dx, y+self.dy) for x, y in r]

    def quad(self, a, b, c, d, tint):
        self.m.quad(self.p(a), self.p(b), self.p(c), self.p(d), tint)

    def both(self, a, b, c, d, tint):
        self.quad(a, b, c, d, tint)
        self.quad(d, c, b, a, tint)

    def cap(self, r, z, tint, holes=()):
        self.m.cap(self.ring(r), z+self.dz, tint, [self.ring(h) for h in holes])

    def prism(self, r, z, top, tint, cap=None):
        self.m.prism(self.ring(r), z+self.dz, top+self.dz, tint, cap=cap)

    def beam(self, a, b, r, tint=STEEL, n=3):
        self.m.beam(self.p(a), self.p(b), r, tint, n)

    def post(self, x, y, z, top, r, tint=STEEL, n=4):
        self.m.column(x+self.dx, y+self.dy, z+self.dz, r, top-z, tint, n, cap=False, phase=pi/4)

    def light(self, x, y, z, r, tint, bulb=False):
        self.m.light(x+self.dx, y+self.dy, z+self.dz, r, tint, bulb)

    def walls(self, r):
        return self.m.walls(self.ring(r))


# ---- The grandstand's plan. A horseshoe behind the plate meets the right-field wing.
def _spine():
    """Points under the front edge of the canopy with an outward (mitred) offset."""
    west, east, right = (-.835, -.55), (.835, -.55), (.826, .564)
    w0, w1, e0, e1, r1 = (-40.2, -1.5), (13.5, -82.4), (106.5, -82.4), (173.6, 19.8), (122.5, 96.5)
    out = [(along(w0, w1, i/13), west) for i in range(13)]
    for i in range(15):
        a = radians(213.4+113.2*i/14)
        out.append(((60+55.7*cos(a), -51.8+55.7*sin(a)), (cos(a), sin(a))))
    out += [(along(e0, e1, i/16), east) for i in range(1, 16)]
    k = 1+east[0]*right[0]+east[1]*right[1]
    out.append((e1, ((east[0]+right[0])/k, (east[1]+right[1])/k)))
    return out+[(along(e1, r1, i/12), right) for i in range(1, 13)]


SPINE = _spine()
ARC, FIRST, CORNER, END = 13, 27, 43, 55
FIELD = [(-10.7, 15.7), (2.4, 1.8), (25.8, -34.2), (42.5, -60), (48.5, -66.4), (54.2, -69.5),
         (60, -70.5), (65.8, -69.5), (71.5, -66.4), (77.5, -60), (95, -34.2), (118.5, 2.7),
         (130.7, 17.1), (106.8, 53.1), (71.3, 66.6), (52.4, 73.4), (.2, 38.2)]
TOWERS = [(-35.7, -30.7), (-28.5, -41.5), (-21.2, -52.2), (-13.9, -62.9), (-6.5, -73.7), (.7, -84.3),
          (120.3, -83.4), (127.4, -72.5), (134.5, -61.7), (141.7, -50.9), (148.8, -40), (155.8, -29.3),
          (162.4, 59.1), (155.1, 69.9), (147.8, 80.5), (140.6, 91.3)]


def at(k, s):
    (x, y), (u, v) = SPINE[k]
    return x+s*u, y+s*v


def from_line(k, t, s):
    """Metres along a straight wing from station k and out from the canopy edge."""
    (x, y), _ = SPINE[k]
    (a, b), n = SPINE[k+1]
    if k == CORNER:
        n = (.826, .564)
    d = hypot(a-x, b-y)
    return x+(a-x)*t/d+s*n[0], y+(b-y)*t/d+s*n[1]


def _well():
    """Open the smoothed 8 m terrain under the sunken bowl, inside covered edges."""
    ring = [at(k, -12.5) for k in (0, 6, 13, 16, 20, 24, 27, 35, 43, 51)]
    ring += [(114.5, 73.5), (79.5, 87.5), (74.5, 76), (71, 72), (47.5, 81), (-4.5, 45.5), (-17.5, 28)]
    return convex_parts([(x-60, y+20) for x, y in ring])


PLACE['cut'] = _well()


def pick(m, a, b, corners=(ARC, FIRST, CORNER)):
    """All stations close up. Far away, long straight bays but a smooth plate curve."""
    if m.detail:
        return list(range(a, b+1))
    return sorted({a, b, *range(a, b, 5), *(c for c in corners if a < c < b),
                   *(c for c in range(ARC, FIRST, 2) if a < c < b)})


def deck(m, ks, s0, z0, s1, z1, rows, base=None):
    """The shared stand helper wants its back edge on the left of each run."""
    ks = ks[::-1]
    stand(m, [at(k, s0) for k in ks], [at(k, s1) for k in ks], z0, z1, rows, NAVY,
          CONCRETE, base=base, aisle=1.5)


def face(m, k, j, s, z, top, tint, out=True, s1=None):
    """One vertical or raking bay, visible from outside or from the field."""
    e = s if s1 is None else s1
    a, b, c, d = (*at(k, s), z), (*at(j, s), z), (*at(j, e), top), (*at(k, e), top)
    m.quad(*((a, b, c, d) if out else (b, a, d, c)), tint)


def floor(m, k, j, s0, s1, z, tint, z1=None, under=False):
    h = z if z1 is None else z1
    v = [(*at(k, s0), z), (*at(k, s1), h), (*at(j, s1), h), (*at(j, s0), z)]
    m.quad(*(v[::-1] if under else v), tint)


def grass(m):
    z = -5.72
    m.cap(FIELD, z, clay("a9684b"))
    c = (60, 6)
    lawn = [along(p, c, 4.6/hypot(p[0]-c[0], p[1]-c[1])) for p in FIELD]
    m.cap(lawn, z+.05, turf("5c9147"))
    if m.detail:
        # Mown lanes run from the plate toward centre field.
        def reach(x):
            hits = []
            for (a, b), (c, d) in zip(lawn, lawn[1:]+lawn[:1]):
                if (a-x)*(c-x) < 0:
                    hits.append(b+(d-b)*(x-a)/(c-a))
            return min(hits), max(hits)
        for i in range(11):
            x = 8+i*10.4
            (a, b), (c, d) = reach(x-2.6), reach(x+2.6)
            m.cap([(x-2.6, a), (x+2.6, c), (x+2.6, d), (x-2.6, b)], z+.09, turf("699d4f"))
    plate = (60, -51.4)
    r = .7071
    def diamond(u, v):
        return plate[0]+(u-v)*r, plate[1]+(u+v)*r
    mound = diamond(13.04, 13.04)
    arc = [(mound[0]+28.96*cos(a), mound[1]+28.96*sin(a))
           for a in [radians(-14+208*i/18) for i in range(19)]]
    m.cap(arc+[diamond(-1.6, 30), diamond(-1.6, -1.6), diamond(30, -1.6)], z+.13, clay("b9724d"))
    m.cap([diamond(1.3, 1.3), diamond(26.1, 1.3), diamond(26.1, 26.1), diamond(1.3, 26.1)], z+.18, turf("66994c"))
    for (x, y), q in ((plate, 4), (mound, 2.75)):
        m.cap([(x+q*cos(tau*i/16), y+q*sin(tau*i/16)) for i in range(16)], z+.23, clay("b9724d"))
    for u, v in ((27.43, 0), (27.43, 27.43), (0, 27.43), (0, 0), (18.44, 0)):
        x, y = diamond(u, v) if (u, v) != (18.44, 0) else (60, -51.4+18.44)
        m.cap(rectangle(x, y, .8, .8, pi/4), z+.3, "f8f4e6")
    for s in (-1, 1):
        ang = pi/2-s*pi/4
        x, y = plate[0]+s*50, plate[1]+50
        m.cap(rectangle(x, y, 141.4-3, .28, ang), z+.27, "f8f4e6")
    # Poles sit 325 ft down each line.
    for x in (-10.05, 130.05):
        m.post(x, 18.7, z, 20.6, .22, "f0c744", 5)
        if m.detail:
            m.both((x, 18.8, 3), (x+(.9 if x < 0 else -.9), 19.7, 3),
                   (x+(.9 if x < 0 else -.9), 19.7, 20), (x, 18.8, 20), "f0c744")
    # The left-field wall is the tall one. All other boundaries are lower.
    wall = "31506b"
    n = len(FIELD)
    for i in range(n):
        a, b = FIELD[i], FIELD[(i+1) % n]
        top = .15 if i in (15, 16) else -3.3 if i in (12, 13, 14) else -4.75
        m.quad((*b, z-.6), (*a, z-.6), (*a, top), (*b, top), wall)
    for i in (12, 13, 14, 15, 16):
        a, b = FIELD[i], FIELD[(i+1) % n]
        if m.detail:
            top = .15 if i > 14 else -3.3
            m.beam((*a, top), (*b, top), .14, "e9c65a")
    if m.detail:
        # Covered dugouts on the two foul sides.
        for a, b, s in (((25.8, -34.2), (42.5, -60), -1), ((77.5, -60), (95, -34.2), 1)):
            p, q = along(a, b, .12), along(a, b, .93)
            dx, dy = (q[0]-p[0]), (q[1]-p[1])
            d = hypot(dx, dy)
            u = (dy/d*3.1, -dx/d*3.1)
            m.quad((*p, -4.3), (p[0]+u[0], p[1]+u[1], -4.3), (q[0]+u[0], q[1]+u[1], -4.3), (*q, -4.3), "41597a")
            m.quad((*q, -5.6), (*p, -5.6), (*p, -4.3), (*q, -4.3), "26313c")


def bowl(m):
    """Lower seats, club boxes, suites and the upper deck."""
    # Field-level seats finish level with the concourse.
    deck(m, pick(m, 0, FIRST), -36.6, -5.1, -10.5, .3, 13, base=-6)
    deck(m, pick(m, FIRST, FIRST+10), -36.2, -5.1, -17.5, -1.5, 10, base=-6)
    deck(m, pick(m, FIRST+10, CORNER), -36.6, -5.1, -15.5, .3, 11, base=-6)
    deck(m, pick(m, CORNER, END-4), -36.2, -4.4, -15.5, .3, 11, base=-6)
    a, b, c, d = at(END-4, -36.2), (106.8, 53.1), (115, 74), at(END-3, -15.5)
    m.quad((*a, -4.4), (*at(END-4, -15.5), .3), (*d, .3), (*b, -4.2), seats(NAVY))
    m.m.tri(m.p((*b, -4.2)), m.p((*d, .3)), m.p((*c, .3)), seats(NAVY))
    # Concourse behind the lower deck.
    ks = pick(m, 0, END)
    for k, j in zip(ks, ks[1:]):
        floor(m, k, j, -17.6 if j > FIRST else -10.6, 18, .22, "c9c1b0")
    # First-base club seats cantilever over the lower deck.
    deck(m, pick(m, FIRST, FIRST+10), -20.4, 2.6, -9.2, 6.7, 7, base=1.6)
    deck(m, pick(m, CORNER, END), -12.8, 5.6, -8.2, 7.1, 3, base=4.4)
    # Two-storey corner bar at the right-field pole.
    bar = [(142.6, 30.8), (155, 13.5), (161, 21.6), (152.5, 41)]
    m.prism(bar, -.5, 5.1, PANES, cap="b8ac98")
    # Stepped open boxes at the end of the left-field side, five measured bays.
    for i in range(5):
        for j, z in enumerate((4.2, 7.9, 11.6)):
            s = -14.2+j*1.2
            ring = [from_line(0, 1+7.4*i, s), from_line(0, 7.7+7.4*i, s+1.4),
                    from_line(0, 7.7+7.4*i, -9), from_line(0, 1+7.4*i, -9)]
            m.prism(ring, z-.6, z+.45, WHITE, cap=seats(NAVY))
    # Suite fronts. Glazing sits behind pale slab edges.
    for k, j in zip(ks, ks[1:]):
        face(m, k, j, -8.4, .2, 3.6, "4d4a45", False)
        face(m, k, j, -8.4, 3.6, 15.6, ROOMS, False)
    lit_bays = {4, 9, 14, 17, 23, 29, 36, 40, 47, 52}
    for z in (3.8, 7.6, 11.4):
        for k, j in zip(ks, ks[1:]):
            face(m, k, j, -10.3, z, z+1.05, WHITE, False)
            if m.detail:
                floor(m, k, j, -10.3, -8.4, z+1.05, "b7b1a4")
                floor(m, k, j, -10.3, -8.4, z, "8d8a83", under=True)
            elif z > 11:
                floor(m, k, j, -10.3, -8.4, z+1.05, "b7b1a4")
    # Occupied suites stay lit at both scales. The slight offset clears merged far glazing.
    for k in sorted(lit_bays):
        z, s = (4.95, 8.75, 12.55)[k % 3], -8.5 if m.detail else -9
        (a, b), (c, d) = along(at(k, s), at(k+1, s), .2), along(at(k, s), at(k+1, s), .7)
        m.quad((c, d, z), (a, b, z), (a, b, z+1.9), (c, d, z+1.9), lit("f3c98c"))
    # The upper deck is a continuous rake to the first-base terraces.
    split = CORNER-4
    deck(m, pick(m, 0, split), -10.8, 15.6, 6.4, 26, 13, base=14.2)
    deck(m, pick(m, split, END), -10.8, 15.6, -4.8, 19, 4, base=14.2)
    ts = pick(m, split, END)
    for k, j in zip(ts, ts[1:]):
        floor(m, k, j, -4.8, .2, 21.6, "d3cbbb")
        face(m, k, j, -4.8, 18.8, 22.6, WHITE, False)
        floor(m, k, j, .2, 6.4, 25.8, "d3cbbb")
        face(m, k, j, .2, 21.5, 26.8, WHITE, False)
        face(m, k, j, 6.4, 25, 26.9, WHITE)
        if m.detail:
            # Counter seating across each terrace.
            for s, z in ((-2.7, 21.6), (3.4, 25.8)):
                p, q = along(at(k, s), at(j, s), .16), along(at(k, s), at(j, s), .84)
                m.both((*p, z), (*q, z), (*q, z+1.0), (*p, z+1.0), NAVY)
    for k in (split, END):
        for tint, flip in ((WHITE, False), (WHITE, True)):
            v = [(*at(k, -4.8), 18), (*at(k, 6.4), 24.6), (*at(k, 6.4), 25.8), (*at(k, .2), 25.8)]
            w = [(*at(k, -4.8), 18), (*at(k, .2), 21.4), (*at(k, .2), 21.6), (*at(k, -4.8), 21.6)]
            for q in (v, w):
                m.quad(*(q[::-1] if flip else q), tint)
    for k, j in zip(ks, ks[1:]):
        # Raking soffit, back fascia and the club-level roof beneath.
        face(m, k, j, -10.8, 14.2, 24.6, "858c8b", s1=6.4)
        if k < split:
            face(m, k, j, 6.4, 24.6, 26.9, WHITE)
        floor(m, k, j, -3, 19 if k < FIRST else 17, 18, "d8ceb8")
    if m.detail:
        # Vomitories cut two dark slots per four bays into the raked seats.
        for k in range(1, split, 2):
            p, q = (along(at(k, s), at(k+1, s), .5) for s in (-3.4, -.4))
            r, t = (along(at(k, s), at(k+1, s), .8) for s in (-3.4, -.4))
            m.quad((*p, 21.0), (*q, 22.8), (*t, 22.8), (*r, 21.0), "39414a")


def canopy(m):
    """A thin inward-rising roof, crescent trusses and the outer lattice."""
    ks = pick(m, 0, END)
    skin = standing_seam("b3c2bb")
    for k, j in zip(ks, ks[1:]):
        floor(m, k, j, .1, 12.1, 36.25, skin, 33.6)
        floor(m, k, j, .1, 12.1, 36.05, "8b9894", 33.4, under=True)
        face(m, k, j, .1, 35.95, 36.45, WHITE, False)
        face(m, k, j, 12.1, 33.2, 33.75, WHITE)
        if not m.detail:
            for s, z in ((12.3, 36.2), (15, 34.8)):
                m.m.wire(m.p((*at(k, s), z)), m.p((*at(j, s), z)), .22, WHITE)
    for k in ks:
        if not m.detail:
            m.m.wire(m.p((*at(k, 12.3), 18)), m.p((*at(k, 12.3), 36.2)), .3, WHITE)
            m.m.wire(m.p((*at(k, .3), 36.4)), m.p((*at(k, 6.4), 37.8)), .22, WHITE)
            m.m.wire(m.p((*at(k, 6.4), 37.8)), m.p((*at(k, 12.3), 36.2)), .22, WHITE)
            continue
        c = [(.3, 36.4), (3.4, 37.5), (6.4, 37.8), (9.4, 37.4), (12.3, 36.2)]
        for (s, z), (e, h) in zip(c, c[1:]):
            m.beam((*at(k, s), z), (*at(k, e), h), .17)
        for s, z, e, h in ((3.4, 37.5, 4.9, 35.2), (4.9, 35.2, 6.4, 37.8), (6.4, 37.8, 8, 34.5),
                           (8, 34.5, 9.4, 37.4), (9.4, 37.4, 12.1, 33.7)):
            m.m.wire(m.p((*at(k, s), z)), m.p((*at(k, e), h)), .1, WHITE)
        m.beam((*at(k, 12.3), 18), (*at(k, 12.3), 36.2), .26, n=4)
        m.beam((*at(k, 6.3), 24.8), (*at(k, -2.6), 18), .24)
        m.beam((*at(k, 12.3), 29.8), (*at(k, 6.4), 25.6), .17)
        m.beam((*at(k, 12.3), 36.2), (*at(k, 15), 34.8), .13)
        m.beam((*at(k, 12.3), 33.5), (*at(k, 15), 34.8), .13)
    if m.detail:
        for k in range(END):
            for s, z in ((12.3, 36.2), (15, 34.8)):
                m.beam((*at(k, s), z), (*at(k+1, s), z), .15)
            mid = along(at(k, 12.3), at(k+1, 12.3), .5)
            m.m.wire(m.p((*at(k, 15), 34.8)), m.p((*mid, 36.2)), .11, WHITE)
            m.m.wire(m.p((*mid, 36.2)), m.p((*at(k+1, 15), 34.8)), .11, WHITE)


def tower(m, x, y, aim, base):
    """One of nineteen vertical light racks, 60.3 m above the concourse."""
    c, s = cos(aim), sin(aim)
    def w(u, v, z):   # u across the rack, v toward the field
        return x-u*s+v*c, y+u*c+v*s, z
    if not m.detail:
        for u in (-1.35, 1.35):
            m.beam(w(u, -.9, base), w(u, -.9, 60.2), .34, n=3)
    else:
        for u in (-1.4, 1.4):
            m.beam(w(u, -1.7, base), w(u, -1.7, 60.2), .3, n=4)
            m.beam(w(u, .2, base), w(u, .2, 60.2), .2)
        z, i = base+3, 0
        while z < 48:
            m.beam(w(-1.4, -1.7, z), w(1.4, -1.7, z), .12)
            m.m.wire(m.p(w(-1.4 if i % 2 else 1.4, .2, z)), m.p(w(1.4 if i % 2 else -1.4, .2, z+5)), .08, WHITE)
            z += 5
            i += 1
        for u in (-1.75, 1.75):
            m.beam(w(u, 1.45, 48.9), w(u, 1.45, 60.3), .11)
            m.beam(w(u, .2, 48.9), w(u, 1.45, 48.9), .1)
            m.beam(w(u, .2, 60.2), w(u, 1.45, 60.2), .1)
        for h in (48.9, 50.7, 52.5, 54.3, 60.2):
            m.beam(w(-1.75, 1.45, h), w(1.75, 1.45, h), .1)
        for j in (0, 1):
            m.m.wire(m.p(w(-1.75, 1.45, 48.9+2.7*j)), m.p(w(1.75, 1.45, 51.6+2.7*j)), .07, WHITE)
    # Louvered bank and individual heads. Six rows of four appear in photographs.
    q = [w(1.6, 1.2, 54.4), w(-1.6, 1.2, 54.4), w(-1.6, 1.2, 60.1), w(1.6, 1.2, 60.1)]
    m.quad(*q[::-1], "8c979a")
    m.quad(*q, "9ba5a5")
    if m.detail:
        for i in range(24):
            u, h = (i % 4-1.5)*.78, 54.95+(i//4)*.93
            m.quad(w(u-.27, 1.55, h-.3), w(u+.27, 1.55, h-.3), w(u+.27, 1.55, h+.3), w(u-.27, 1.55, h+.3), lit("fff6df"))
    else:
        for h in (55.3, 57.2, 59.1):
            m.quad(w(-1.2, 1.4, h-.32), w(1.2, 1.4, h-.32), w(1.2, 1.4, h+.32), w(-1.2, 1.4, h+.32), lit("fff6df"))
        m.quad(w(1.75, -1, 48.9), w(-1.75, -1, 48.9), w(-1.75, -1, 54), w(1.75, -1, 54), STEEL)
    m.light(*w(0, 3.2, 57.3), 13, "fff3dc", False)


def scoreboard(m):
    """Left-field bleachers, the display wall and its three rear light racks."""
    a, b, d, n = (.2, 38.2), (52.4, 73.4), (.829, .559), (-.559, .829)
    front = [along(b, a, i/6) for i in range(7)] if m.detail else [b, a]
    back = [(x+18*n[0], y+18*n[1]) for x, y in front]
    stand(m, front[::-1], back[::-1], .1, 10, 13, NAVY, CONCRETE, base=-.4, aisle=1.7)
    def q(t, v, z):
        return -18.7+.831*t-.556*v, 49.3+.556*t+.831*v, z
    def wall(t0, t1, v, z0, z1, tint, field=True):
        p = [q(t0, v, z0), q(t1, v, z0), q(t1, v, z1), q(t0, v, z1)]
        m.quad(*(p if field else [p[1], p[0], p[3], p[2]]), tint)
    wall(0, 72.4, -2.3, 12, 33, WHITE)
    wall(0, 72.4, 1.3, 11, 33, WHITE, False)
    m.quad(q(0, 1.3, 11), q(0, -2.3, 11), q(0, -2.3, 33), q(0, 1.3, 33), WHITE)
    m.quad(q(72.4, -2.3, 11), q(72.4, 1.3, 11), q(72.4, 1.3, 33), q(72.4, -2.3, 33), WHITE)
    m.quad(q(0, -2.3, 33), q(72.4, -2.3, 33), q(72.4, 1.3, 33), q(0, 1.3, 33), "bdc3c0")
    # The dark panel remains deliberately blank.
    wall(2.5, 69.9, -2.5, 14, 32, display("344b61"))
    for i in range(10 if m.detail else 0):
        t = 4+i*7.2
        m.post(*q(t, 1, 0)[:2], -.8, 11.2, .3)
        m.post(*q(t, -2, 0)[:2], 8, 12, .24)
        for z in (15, 20.5, 26):
            # A punched service wall faces Bolivar and Eagle.
            if (i+int(z)) % 4:
                wall(t, t+2.6, 1.42, z, z+2.1, PANES, False)
    if not m.detail:
        for t in (6, 28, 50, 68):
            m.post(*q(t, 0, 0)[:2], -.8, 12, .4)
    wall(-.6, 73, -2.85, 11.5, 12.6, STEEL)
    aim = -.98
    for x, y in ((1.2, 61), (11.9, 68.3), (22.7, 75.5)):
        tower(m, x, y, aim, 12)
    # The tapering screen by the centre-field gate.
    p, r = (45.5, 91.3), (70, 107)
    for f in ((p, r), (r, p)):
        m.quad((*f[0], 3.8), (*f[1], 3.8), (*f[1], 13.5), (*f[0], 13.5), WHITE)
    for t in (.03, .5, .97) if m.detail else (.5,):
        m.post(*along(p, r, t), -.8, 3.8, .3)


def centre(m):
    """Walks, tiered bullpens and the small planted batter's eye."""
    pave = "cfc3ae"
    m.cap([(-10.7, 15.7), (.2, 38.2), (52.4, 73.4), (42, 88.5), (-20, 47), (-41.6, 2), (-31, 4.5), at(0, -10.6)], .2, pave)
    m.quad((-10.7, 15.7, -4.7), (*at(0, -36), -4.7), (*at(0, -10.6), .2), (-10.7, 15.7, .15), seats(NAVY))
    m.cap([(52.4, 73.4), (71.3, 66.6), (77.5, 85), (76, 92), (43.5, 89)], .1, turf("6b9552"))
    for x, y, h in ((52, 80, 6.5), (57, 81, 7), (62.5, 77.5, 7), (67.5, 75, 7.5), (59, 86, 6), (66, 82, 6.5)):
        m.m.tree(x+m.dx, y+m.dy, .1+m.dz, h, "spruce")
    # Home pen in front, visitors above it.
    pen = [(71.3, 66.6), (106.8, 53.1), (111, 63.5), (75.5, 77)]
    rear = [(75.5, 77), (111, 63.5), (115, 74), (79.4, 88)]
    for ring, z in ((pen, -3.65), (rear, -2.5)):
        m.prism(ring, z-3, z, WHITE, cap=clay("a9684b"))
        c = (sum(x for x, _ in ring)/4, sum(y for _, y in ring)/4)
        m.cap([along(c, p, .86) for p in ring], z+.06, turf("5f9248"))
        if m.detail:
            for t in (.2, .8):
                x, y = along(along(ring[0], ring[1], t), along(ring[3], ring[2], t), .5)
                m.cap([(x+1.4*cos(tau*i/10), y+1.4*sin(tau*i/10)) for i in range(10)], z+.12, clay("b9724d"))
    # Retaining walls join the two pens to the walks and right-field seats.
    for a, b, h, e in (((106.8, 53.1), (115, 74), -4.2, .3), ((71.3, 66.6), (79.4, 88), .15, .2), ((79.4, 88), (115, 74), .2, .2)):
        m.both((*a, -5.6), (*b, -5.6), (*b, e), (*a, h), CONCRETE)
    m.cap([(76, 92), (79.4, 88), (115, 74), at(END-3, -15.5), at(END, -12), (118, 99), (70, 107), (45.5, 91.3)], .2, pave)


def banded(m, ring, z, top, cap, *, windows=True, rows=3, skip=(), hole=None):
    """Pale stone with recurring ochre belts, matching the outer pavilions."""
    m.prism(ring, z, top, STONE, cap=False)
    m.cap(ring, top-.7 if hole else top, cap, [hole] if hole else ())
    rise = (top-1)/rows
    for i, w in enumerate(m.walls(ring)):
        if i in skip or w.length < 4:
            continue
        for j in range(rows+1):
            w.panel(w.length/2, m.dz+.35+j*rise-(.6 if j == rows else 0), w.length, .85, OCHRE, .05)
        if not windows or w.length < 7:
            continue
        n = max(1, round(w.length/5.6))
        for j in range(rows):
            if not m.detail:
                w.panel(w.length/2, m.dz+2+j*rise, w.length*.9, rise*.52, PANES, .07)
            for k in range(n):
                warm = (i*7+j*5+k*3) % 13 == 0
                if warm or m.detail:
                    w.panel((k+.5)*w.length/n, m.dz+2+j*rise, w.length/n*.58, rise*.52,
                            lit("e9bd83") if warm else PANES, .07 if m.detail else .12)
    if m.detail:
        for a, b in zip(ring, ring[1:]+ring[:1]):
            m.beam((*a, top+.25), (*b, top+.25), .28, "efe1c2")


def pavilions(m):
    """Outer service wings, office block and the lantern-topped circulation towers."""
    # Open steel frame with recessed windows between the masonry pavilions.
    ks = pick(m, 0, END)
    for k, j in zip(ks, ks[1:]):
        s = 19 if k < FIRST else 17
        face(m, k, j, s-1.6, -2.5, 18, ROOMS if k % 5 == 2 else PANES)
        for z in (4.4, 9, 13.4, 17.2):
            face(m, k, j, s, z, z+.95, WHITE)
            if m.detail:
                floor(m, k, j, s-1.6, s, z+.95, "bab5a8")
        if m.detail:
            m.beam((*at(k, s), -2.5), (*at(k, s), 18), .34, n=4)
            if k % 3 == 1:
                m.m.wire(m.p((*at(k, s), 5.2)), m.p((*at(j, s), 13.4)), .12, WHITE)
                m.m.wire(m.p((*at(j, s), 5.2)), m.p((*at(k, s), 13.4)), .12, WHITE)
        face(m, k, j, s-.2, 17.9, 18.95, WHITE)
    for k, flip in ((0, True), (END, False)):
        s = 19 if k == 0 else 17
        v = [(*at(k, -10.3), 0), (*at(k, s), 0), (*at(k, s), 18), (*at(k, -10.3), 14.4)]
        m.quad(*(v[::-1] if flip else v), "566069")
        if m.detail:
            for z in (3.6, 8.2, 12.8):
                e = .1 if k else -.1
                (x, y), (u, w) = SPINE[k]
                p, q = at(k, -9.5), at(k, s)
                h = [(p[0]-e*w, p[1]+e*u, z), (q[0]-e*w, q[1]+e*u, z), (q[0]-e*w, q[1]+e*u, z+.8), (p[0]-e*w, p[1]+e*u, z+.8)]
                m.both(*h, WHITE)
            for d in (-8, -1, 6, 13):
                x, y = at(k, d)
                m.post(x, y, 0, 14.6+.1*(d+8), .3)
    roof = "d6c9b0"
    slot = [(-54.4, -28.4), (-40, -57), (-32.4, -51), (-49.6, -25)]
    banded(m, [from_line(0, 47.8, 17), from_line(0, 2.3, 17), from_line(0, 2.3, 32), from_line(0, 47.8, 32)][::-1],
           -2.5, 18, roof, skip=(3,), hole=None)
    if m.detail:
        m.cap(slot, 18.08, "9b9484")
        m.cap([(174.8, 57.5), (182, 61.5), (198.5, 33.5), (191, 30)][::-1], 18.08, "9b9484")
    banded(m, [from_line(FIRST, 12, 16), from_line(FIRST, 12, 26), from_line(FIRST, 67, 26), from_line(FIRST, 67, 16)],
           -2.5, 18, roof, skip=(3,))
    banded(m, [from_line(CORNER, 42.5, 16), from_line(CORNER, 42.5, 27), from_line(CORNER, 74, 27), from_line(CORNER, 74, 16)],
           -2.5, 18, roof, skip=(3,))
    banded(m, [from_line(CORNER, -12.7, 20), from_line(CORNER, -12.7, 37), from_line(CORNER, 38.4, 37), from_line(CORNER, 38.4, 16),
               from_line(CORNER, 4, 16)], -2.5, 18, roof, skip=(3, 4))
    for ring in ([(-15.2, -89.2), (.8, -106), (6, -99), (-8.8, -80)], [(126.5, -91), (122, -86), (114, -99), (119.2, -106)]):
        if ring[0][0] > 60:
            ring = ring[::-1]
        banded(m, ring, -2.5, 18, roof)
    # Raised rooftop rooms, with a shallow ridge along the first-base side.
    m.prism(rectangle(-60, -20.5, 10.5, 6, radians(35)), 17.8, 20.2, STONE, cap="c4b89e")
    m.prism([(174.8, 55.2), (184.7, 35.4), (191.3, 38.7), (181.4, 57.4)], 17.8, 20.3, STONE, cap="c4b89e")
    p, r = from_line(FIRST, 37, 20.5), from_line(FIRST, 57, 20.5)
    for s in (-2.6, 2.6):
        u, v = .835*s, -.55*s
        a, b = (p[0]+u, p[1]+v, 20.6), (r[0]+u, r[1]+v, 20.6)
        m.both(a, b, (*r, 22.4), (*p, 22.4), standing_seam("b99566"))
        m.both((a[0], a[1], 18), (b[0], b[1], 18), b, a, STONE)
    # Corner tower at East Ninth and the block at the Carnegie side.
    banded(m, [(148.8, 97.4), (160, 106.2), (154, 115), (143.5, 109)], -1.5, 17.3, "b8ac94")
    banded(m, [(162.7, -32.8), (168.2, -36), (174.4, -26.6), (168.6, -21.8)], -1.5, 16.5, "b8ac94")
    # Barrel-vaulted office pavilion on Ontario. The lower west court stays open.
    m.cap([(-65.6, -21.2), (-78.1, -38), (-29.6, -65.2), (-24, -61)], 5, "bfb5a0")
    m.quad((-65.6, -21.2, -2), (-78.1, -38, -2), (-78.1, -38, 5), (-65.6, -21.2, 5), STONE)
    ring = [(-88, -55.6), (-39.2, -83.6), (-29.6, -65.2), (-78.1, -38)]
    banded(m, ring, -2.7, 18, roof, rows=4)
    count = 8 if m.detail else 5
    def rib(t, i):
        a = i/count
        x, y = along(along(ring[0], ring[3], a), along(ring[1], ring[2], a), t)
        return x, y, 20.8+5.3*(1-(2*a-1)**2)
    metalroof = standing_seam("a9b9b4")
    for i in range(count):
        m.quad(rib(0, i), rib(1, i), rib(1, i+1), rib(0, i+1), metalroof)
        m.quad(rib(0, i+1), rib(1, i+1), rib(1, i), rib(0, i), "8f9d9a")
        for t in (.01, .99):
            u, v = rib(t, i), rib(t, i+1)
            q = [(u[0], u[1], 18), (v[0], v[1], 18), v, u]
            m.quad(*(q if t > .5 else [q[1], q[0], q[3], q[2]]), ROOMS)
    for i in (0, 3):
        a, b = ring[0 if i == 0 else 3], ring[1 if i == 0 else 2]
        for t in range(9 if m.detail else 3):
            m.post(*along(a, b, t/(8 if m.detail else 2)), 18, 21, .22)
        inset = [along(p, along(ring[0], ring[2], .5), .08) for p in (a, b)]
        if i:
            inset.reverse()
        m.quad((*inset[0], 18), (*inset[1], 18), (*inset[1], 21.6), (*inset[0], 21.6), PANES)
    # Four rounded towers have white lattice lanterns. Heights are survey returns.
    for x, y in ((-56.8, -7.9), (-14.4, -93.2), (124.2, -96), (195.7, 12.7)):
        turn = radians(-33 if x < 60 else 33)
        c, s = cos(turn), sin(turn)
        body = [(x+u*c-v*s, y+u*s+v*c) for u, v in
                ((4.5, -3), (4.5, 3), (3, 4.5), (-3, 4.5), (-4.5, 3), (-4.5, -3), (-3, -4.5), (3, -4.5))]
        m.prism(body, -2.5, 26.7, STONE, cap="aaa492")
        for z in (2.4, 9.8, 17.2, 25.6) if m.detail else (9.8, 25.6):
            for w in m.walls(body):
                w.panel(w.length/2, z+m.dz, w.length, .85, OCHRE, .05)
        if m.detail:
            crown = [(x+4.5*cos(turn+tau*i/8), y+4.5*sin(turn+tau*i/8)) for i in range(8)]
            for a, b in zip(crown, crown[1:]+crown[:1]):
                m.beam((*a, 26.6), (*a, 31.2), .14)
                m.beam((*a, 31.2), (*b, 31.2), .14)
                m.beam((*a, 29), (*b, 29), .1)
            for i in range(4):
                m.beam((*crown[i], 31.2), (*crown[i+4], 31.2), .11)
        else:
            m.m.column(x+m.dx, y+m.dy, 31+m.dz, 4.5, .35, WHITE, 6)
            for i in range(4):
                m.m.wire(m.p((x+4.2*cos(tau*i/4), y+4.2*sin(tau*i/4), 26.7)), m.p((x+4.2*cos(tau*i/4), y+4.2*sin(tau*i/4), 31.1)), .2, WHITE)
    banded(m, rectangle(-30.4, -57.2, 9.3, 8.6, radians(-56)), -2.5, 27.7, "aaa492", windows=False, rows=6)


def entries(m):
    """Home-plate canopy, left-field promenade and the sloping steel screen."""
    # Curved cantilever and truss above the corner entrance.
    n = 12 if m.detail else 6
    def sweep(i, r, z):
        a = radians(-90+34*(2*i/n-1))
        return 60+r*cos(a), -104.5+r*sin(a), z
    edge = [sweep(i, 28.2, 0)[:2] for i in range(n+1)]
    m.prism([(44, -122), *edge, (76, -122)], 4.1, 5.1, "e6ddcb", cap="cbc3b4")
    for x, w in ((46.8, 4), (55.3, 3.2), (64.7, 3.2), (73.2, 4)):
        ring = rectangle(x, -124.8, w, 4.2)
        m.prism(ring, -2.6, 4.2, STONE, cap=False)
        if m.detail:
            for face_ in m.walls(ring):
                for z in (0, 2.6):
                    face_.panel(face_.length/2, z+m.dz, face_.length, .55, OCHRE, .05)
    for x in (50.6, 60, 69.2):
        w = m.walls(rectangle(x, -122.4, 4.6, .3))[0]
        w.panel(w.length/2, -1.8+m.dz, w.length, 5.6, ROOMS, .05)
    for z in (17.6, 18.9):
        for i in range(n):
            m.beam(sweep(i, 27, z), sweep(i+1, 27, z), .2)
    for i in range(0, n+1, 1 if m.detail else 3):
        x, y, _ = sweep(i, 27, 0)
        m.beam((x, y, 17.6), (x, y, 18.9), .13)
        if i % 3 == 0:
            m.beam((x, y, 5), (x, y, 18.9), .3, n=4)
            k = ARC+round(1+12*i/n)
            m.beam((x, y, 18.4), (*at(k, 18.8), 18), .18)
    # Blank arched marker. No name or mark is reproduced.
    f = lambda x: 15.7+1.8*(1-((x-60)/8)**2)
    for i in range(n//4, 3*n//4):
        a, b = sweep(i, 27.7, 0), sweep(i+1, 27.7, 0)
        m.both((a[0], a[1], f(a[0])-2), (b[0], b[1], f(b[0])-2), (b[0], b[1], f(b[0])), (a[0], a[1], f(a[0])), "417aa5")
    # Covered promenade between the garage corner and third-base tower.
    ring = [(-25.4, 42.2), (-52, -5.2), (-41.6, 2), (-20.5, 38.5)]
    m.prism(ring, 7.7, 8.7, "e6ddcb", cap="cfc2aa")
    for a, b, k in ((ring[0], ring[1], 9), (ring[2], ring[3], 7)):
        inset = along(ring[0], ring[2], .5)
        c, d = along(a, inset, .09), along(b, inset, .09)
        m.quad((*c, .2), (*d, .2), (*d, 7.8), (*c, 7.8), PANES)
        for i in range(k if m.detail else 3):
            x, y = along(a, b, (i+.5)/(k if m.detail else 3))
            m.post(x, y, -.6, 7.8, .85 if i % 3 == 0 else .4, STONE if i % 3 == 0 else STEEL)
    # The rising screen beside the player lot is a separate 55 m steel element in lidar.
    a, b = (177, -39.4), (205.2, 2.9)
    lo, hi = (lambda t: 3+11.6*t), (lambda t: 4.4+25.6*t)
    m.both((*a, lo(0)), (*b, lo(1)), (*b, hi(1)), (*a, hi(0)), standing_seam("cdd8d8"))
    m.beam((*a, hi(0)), (*b, hi(1)), .25)
    m.beam((*a, lo(0)), (*b, lo(1)), .25)
    for t in (0, .2, .4, .6, .8, 1) if m.detail else (.1, .55, 1):
        x, y = along(a, b, t)
        m.beam((x, y, -1.5), (x, y, hi(t)), .28)
    # Three gate flags in the outfield plaza.
    for x, y in ((86, 99), (93, 97), (100, 95)):
        m.m.wire(m.p((x, y, .1)), m.p((x, y, 14)), .16, "f4f3ec")
        m.both((x, y, 11.4), (x+3.6, y+.7, 11.2), (x+3.6, y+.7, 13.5), (x, y, 13.7),
               "b94b4d" if x == 93 else "3d5c86")


def build(model):
    m = Site(model)
    grass(m)
    bowl(m)
    canopy(m)
    scoreboard(m)
    centre(m)
    pavilions(m)
    entries(m)
    for i, (x, y) in enumerate(TOWERS):
        out = (-.835, -.55) if i < 6 else (.835, -.55) if i < 12 else (.826, .564)
        tower(m, x+.4*out[0], y+.4*out[1], atan2(-out[1], -out[0]), 18)
    # Broad, soft pools continue the light from the racks onto the field.
    for x, y in ((30, 15), (60, 45), (92, 18), (60, 0), (42, -30), (78, -30)):
        m.light(x, y, -4.6, 27, "b8a988")
