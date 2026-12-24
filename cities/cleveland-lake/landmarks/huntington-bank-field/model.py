"""Huntington Bank Field · Cleveland, Ohio lakefront.

Local +X follows the pitch toward the east end, +Y faces the lake. Heights in
the recipe are metres above survey elevation 177.5 m, the level of the pitch.
Each grandstand is a profile (offset from the outer roof edge, height) swept
along stations at the measured piers.
"""
from math import cos, hypot, radians, sin
from art import (display, pavers, edges, glass, lit, metal, rectangle, seats,
                 standing_seam, turf, window)

PLACE = dict(name="Huntington Bank Field", at=[-81.69957316, 41.50603022], angle=34.2,
             group="attraction", view=[0, -4, 14, 16.75, 50, -28], detail=130,
             replace=[], anchor=[0, 0, 58])

# Outer roof edge and its outward bearing at each pier, one half of the north side.
NORTH = [(0, 104.7, 90), (7.25, 104.6, 89), (21.75, 104, 86.8), (36.25, 102.9, 83.8),
         (51.5, 100.7, 79.8), (65.4, 97.6, 75.4), (79.5, 93.2, 69), (92.4, 87.1, 59.6),
         (104.3, 78.2, 47), (114.8, 65.9, 34.3), (123, 58.1, 24.2)]
SOUTH = NORTH[:8]+[(106.5, 83.8, 48.8)]

SEAT, SEAT2 = "c9542f", "d4633a"
CONCRETE = "b9b4aa"
PALE = "dedcd3"
PANEL = metal("a9afb3")
DARK = "565a5c"
TEAL = "4d8189"
ORANGE = "cf5a2c"
BROWN = "4a352c"


def face(m, pts, toward, tint):
    """A quad or triangle whose front looks along the given direction."""
    a, b, c = pts[0], pts[1], pts[2]
    d = pts[-1]
    p, q = [c[i]-a[i] for i in range(3)], [d[i]-b[i] for i in range(3)]
    if len(pts) == 3:
        p, q = [b[i]-a[i] for i in range(3)], [c[i]-a[i] for i in range(3)]
    n = (p[1]*q[2]-p[2]*q[1], p[2]*q[0]-p[0]*q[2], p[0]*q[1]-p[1]*q[0])
    if sum(i*j for i, j in zip(n, toward)) < 0:
        # Keep the first edge in place so seat rows still run the right way.
        pts = [b, a, d, c] if len(pts) == 4 else [b, a, c]
    (m.quad if len(pts) == 4 else m.tri)(*pts, tint)


def slab(m, ring, base, top, tint, cap=None):
    """Extrude a counterclockwise footprint to a flat or sloping roof."""
    f = top if callable(top) else lambda x, y: top
    for a, b in edges(ring):
        m.quad((*a, base), (*b, base), (*b, f(*b)), (*a, f(*a)), tint)
    start = len(m.faces)
    m.cap(ring, 0, cap or tint)
    m.faces[start:] = [tuple((x, y, f(x, y)) for x, y, _ in t[:3])+(t[3],) for t in m.faces[start:]]


def ccw(ring):
    area = sum(a[0]*b[1]-b[0]*a[1] for a, b in edges(ring))
    return ring if area > 0 else ring[::-1]


class Stand:
    """Stations on one long side, from its west end to its east end."""
    def __init__(self, half, side):
        full = [(-x, y, 180-a) for x, y, a in half[:0:-1]]+half[1:]
        self.side = side
        self.at = [(x, side*y, cos(radians(a)), side*sin(radians(a))) for x, y, a in full]
        self.n = len(full)-1

    def p(self, i, s, z):
        j = min(int(i), self.n-1)
        t = i-j
        (x, y, u, v), (a, b, c, d) = self.at[j], self.at[j+1]
        return (x+t*(a-x)+s*(u+t*(c-u)), y+t*(b-y)+s*(v+t*(d-v)), z)

    def out(self, i):
        a, b = self.p(i, 0, 0), self.p(i, 1, 0)
        return b[0]-a[0], b[1]-a[1]

    def strip(self, m, i, j, s, z, r, h, toward, tint):
        """A surface between two profile points, across a run of the stand."""
        u, v = self.out((i+j)/2)
        o, up = toward
        face(m, [self.p(i, s, z), self.p(j, s, z), self.p(j, r, h), self.p(i, r, h)],
             (o*u, o*v, up), tint)


def tier(m, a, b, z, h, inward, rows, color):
    """Stepped seats between front edge a and back edge b, both plan segments."""
    def mix(p, q, t):
        return p[0]+t*(q[0]-p[0]), p[1]+t*(q[1]-p[1])
    count = rows if m.detail else 1
    paint = seats(color)
    for k in range(count):
        s, t = k/count, (k+1)/count
        lo, hi = z+s*(h-z), z+t*(h-z)
        l, r = mix(a[0], b[0], s), mix(a[1], b[1], s)
        u, v = mix(a[0], b[0], t), mix(a[1], b[1], t)
        if m.detail:
            face(m, [(*l, lo), (*r, lo), (*r, hi), (*l, hi)], (*inward, 0), paint)
            lo = hi
        face(m, [(*l, lo), (*r, lo), (*v, hi), (*u, hi)], (*inward, 9), paint)
    if m.detail:
        # One aisle on the shared edge and one halfway across each section.
        lift = (h-z)/count+.05
        for c in (0, .5):
            p, q = mix(a[0], a[1], c), mix(b[0], b[1], c)
            e, f = [mix(k[0], k[1], c+1.1/max(3, hypot(k[1][0]-k[0][0], k[1][1]-k[0][1]))) for k in (a, b)]
            face(m, [(*p, z+lift), (*e, z+lift), (*f, h+lift), (*q, h+lift)], (*inward, 9), "c9c2b5")


def portal(m, a, b, z, h, inward, t=.3, rise=1.2):
    """Vomitory opening, a pale parapet around a dark mouth."""
    def pt(k, w):
        l = [a[0][i]+k*(b[0][i]-a[0][i]) for i in (0, 1)]
        r = [a[1][i]+k*(b[1][i]-a[1][i]) for i in (0, 1)]
        return l[0]+w*(r[0]-l[0]), l[1]+w*(r[1]-l[1])
    mid = z+t*(h-z)
    for k, w, d, tint in ((0, .11, .1, "b9b0a3"), (.02, .075, .18, "343331")):
        ring = [pt(t+k, .25-w), pt(t+k, .25+w), pt(t+.24, .25+w), pt(t+.24, .25-w)]
        d += rise
        climb = .24*(h-z)
        face(m, [(*ring[0], mid+d), (*ring[1], mid+d), (*ring[2], mid+climb+d), (*ring[3], mid+climb+d)],
             (*inward, 9), tint)


def lower_ring(m, north, south):
    """The continuous lower bowl as front edge, back edge and back height."""
    ring = []
    for i in range(north.n, -1, -1):
        last = i in (0, north.n)
        ring.append((north.p(i, -63.5, 0)[:2], north.p(i, -43 if last else -39, 0)[:2], 8.7))
    for x, v in ((-1, 20), (-1, 0), (-1, -20)):
        ring.append(((x*62, v), (x*(88.2-abs(v)*.05), v), 8.7))
    ring.append(((-61.5, -31), (-85.8, -36), 8.6))
    for i in range(south.n+1):
        ring.append((south.p(i, -63, 0)[:2], south.p(i, -44, 0)[:2], 6.3))
    ring.append(((61.5, -31), (85.8, -36), 8.6))
    for v in (-20, 0, 20):
        ring.append(((62, v), (88.2-abs(v)*.05, v), 8.7))
    for k, ((a, b, h), (c, d, g)) in enumerate(edges(ring)):
        inward = (a[0]+c[0]-b[0]-d[0], a[1]+c[1]-b[1]-d[1])
        color = SEAT if k % 2 else SEAT2
        def mid(p, q):
            return p[0]+.46*(q[0]-p[0]), p[1]+.46*(q[1]-p[1])
        e, f = mid(a, b), mid(c, d)
        face(m, [(*a, 1), (*c, 1), (*c, 2.05), (*a, 2.05)], (*inward, 0), BROWN)
        # Track banked up to the wall, clear of the coarse terrain in the corners.
        e, f = [(x*.935, y*.9) for x, y in (a, c)]
        face(m, [(*a, 1.85), (*c, 1.85), (*f, 1.2), (*e, 1.2)], (0, 0, 1), "6d6258")
        tier(m, (a, c), (e, f), 2, 4.1, inward, 4, color)
        # The back row varies slightly in height where the sides meet the corners.
        tier(m, (e, f), (b, d), 4.1, (h+g)/2, inward, 5, color)


def grandstand(m, st, mid, back):
    """Two upper decks, the glazed suites between them, piers and light canopy."""
    front, z0, z1 = mid        # middle deck front offset, its heights
    side = st.side
    for i in range(st.n):
        inward = tuple(-c for c in st.out(i+.5))
        color = SEAT if i % 2 else SEAT2
        def seg(s):
            return st.p(i, s, 0)[:2], st.p(i+1, s, 0)[:2]
        # Glass-fronted suites below each deck.
        st.strip(m, i, i+1, front, back, front, z0, (-1, 0), glass("475157"))
        st.strip(m, i, i+1, front-.12, z0-1.1, front-.12, z0+.8, (-1, 0), ORANGE if side > 0 else PALE)
        tier(m, seg(front), seg(-29.3), z0, z1, inward, 5 if side > 0 else 7, color)
        st.strip(m, i, i+1, -29.3, z1, -29.3, 26, (-1, 0), glass("475157"))
        st.strip(m, i, i+1, -29.45, 25.6, -29.45, 27.5, (-1, 0), PALE)
        tier(m, seg(-29.3), seg(-1.5), 27, 45, inward, 13, color)
        for k in range(3):
            w = (k+.5)/3
            if (i*7+k*5+side) % 4 == 0:
                q = [st.p(i+w-.12, front-.05, back+1), st.p(i+w+.12, front-.05, back+1),
                     st.p(i+w+.12, front-.05, z0-1.6), st.p(i+w-.12, front-.05, z0-1.6)]
                face(m, q, (*inward, 0), window("d9b27c"))
        if m.detail:
            portal(m, seg(front), seg(-29.3), z0, z1, inward, .25)
            portal(m, seg(-29.3), seg(-1.5), 27, 45, inward, .16, 1.42)
        # Underside of the raking deck, closed above the outer concourse.
        st.strip(m, i, i+1, -17, 28.3, -17, 33.4, (1, 0), DARK)
        st.strip(m, i, i+1, -17, 28.3, -7, 28.3, (0, 1), "96938c")
        if m.detail:
            st.strip(m, i, i+1, 1, 44.6, -1.5, 45, (0, 1), CONCRETE)
        bands = 7 if m.detail else 1
        for k in range(bands):
            r, h = -17+18*(k+1)/bands, 33.4+11.2*(k+1)/bands
            s, z = -17+18*k/bands, 33.4+11.2*k/bands
            if m.detail:
                st.strip(m, i, i+1, s, z, s, z+.45, (1, 0), "6f6b66")
                z += .45
            st.strip(m, i, i+1, s, z, r, h, (1, -9), "a7a298")
        # Flat canopy with a gentle fall to its outer edge.
        roof = metal("a3adb4") if side > 0 else metal("e7e7e2")
        st.strip(m, i, i+1, -14, 50.2, .4, 49, (0, 1), roof)
        st.strip(m, i, i+1, -14, 49.3, .4, 48.1, (0, -1), "8a8d8c")
        st.strip(m, i, i+1, -14, 49.3, -14, 50.2, (-1, 0), PALE)
        st.strip(m, i, i+1, .4, 48.1, .4, 49, (1, 0), PALE)
        # Floodlight rack on the inner edge.
        for z in (51.3, 53.05):
            m.wire(st.p(i, -12.7, z), st.p(i+1, -12.7, z), .11, "a8adaf")
        for k in range(4):
            w = i+(k+.5)/4
            face(m, [st.p(w-.045, -12.8, 51.75), st.p(w+.045, -12.8, 51.75),
                     st.p(w+.045, -12.8, 52.7), st.p(w-.045, -12.8, 52.7)], (*inward, 0), lit("fff3d6"))
            if m.detail:
                face(m, [st.p(w-.045, -12.65, 51.75), st.p(w+.045, -12.65, 51.75),
                         st.p(w+.045, -12.65, 52.7), st.p(w-.045, -12.65, 52.7)],
                     tuple(-c for c in inward)+(0,), DARK)
                m.wire(st.p(w, -12.7, 50.1), st.p(w, -12.7, 53.05), .07, "a8adaf")
        # Horizontal truss between the outer ends of the piers.
        for z in (46.3, 47.9):
            m.wire(st.p(i, 2.8, z), st.p(i+1, 2.8, z), .17, PALE)
        if m.detail:
            for k in range(6):
                lo, hi = (46.3, 47.9) if k % 2 else (47.9, 46.3)
                m.wire(st.p(i+k/6, 2.8, lo), st.p(i+(k+1)/6, 2.8, hi), .1, PALE)
    for i in range(st.n+1):
        pier(m, st, i)
        if 0 < i < st.n and i % 2:
            m.light(*st.p(i, -34, 25), 20, "fff1d2", False)
            m.light(*st.p(i, -56, 6), 24, "fff1d2", False)
    for i in (0, st.n):
        end_wall(m, st, i, front, back, z0, z1)
        # Tall poles stand at the ends of both light racks.
        x = (94.8 if i else -94.6, side*70.9)
        m.beam((*x, 45 if side < 0 else 49), (*x, 55.4 if side > 0 and i else 54.7), .13, "c6c9c9", 5)


def across(st, i):
    u, v = st.out(i)
    return -v, u


def pier(m, st, i):
    """Raking pier from the concourse roof to the outer edge of the canopy."""
    side = st.side
    line = [(-8, 28), (-3.2, 28), (4.8, 45.3), (4.8, 47.4), (.4, 49.6), (-1.6, 45.6)]
    a, b = across(st, i)
    def q(k, w):
        s, z = line[k]
        x, y, z = st.p(i, s, z)
        return x+a*w, y+b*w, z
    for w in (-.55, .55):
        way = (a*w, b*w, 0)
        face(m, [q(0, w), q(1, w), q(2, w), q(5, w)], way, PALE)
        face(m, [q(5, w), q(2, w), q(3, w), q(4, w)], way, PALE)
    u, v = st.out(i)
    rims = ((1, (u, v, -.1)), (2, (u, v, 0)), (3, (u, v, 3)))
    for k, way in rims if m.detail else rims[:1]:
        face(m, [q(k, -.55), q(k, .55), q(k+1, .55), q(k+1, -.55)], way, PALE)


def end_wall(m, st, i, front, back, z0, z1):
    """Cut end of a grandstand, showing the depth of each deck."""
    a, b = across(st, i)
    k = 1 if (a*(st.at[i][0])) > 0 else -1
    way = (a*k, b*k, 0)
    for prof in ([(front, 5), (-29.3, 5), (-29.3, z1), (front, z0)],
                 [(-29.3, 5), (-7, 5), (-7, 41.6), (-29.3, 27.2)],
                 [(-7, 40.2), (1, 44.6), (-1.5, 45.2), (-7, 41.6)],
                 [(-14, 49.3), (.4, 48.1), (.4, 49), (-14, 50.2)]):
        face(m, [st.p(i, s, z) for s, z in prof], way, CONCRETE)
    if m.detail:
        # Open concourse levels read as recessed dark bays.
        for s, r, z, h in ((-27, -19, 22, 25), (-17.5, -9, 22, 25), (-27, -19, 14, 18),
                           (-17.5, -9, 14, 18), (-17.5, -9, 29.5, 32.2), (-27, -9, 7, 11)):
            pts = []
            for t, y in ((s, z), (r, z), (r, h), (s, h)):
                x = st.p(i, t, y)
                pts.append((x[0]+way[0]*.08, x[1]+way[1]*.08, y))
            face(m, pts, way, "45484a")


def annex(m, st, i, j, s, top, wall, base=2):
    """Concourse block outside the deck between two station numbers."""
    cuts = [i]+[k for k in range(int(i)+1, int(j)+1) if i < k < j]+[j]
    for a, b in zip(cuts, cuts[1:]):
        st.strip(m, a, b, s, base, s, top, (1, 0), wall)
        st.strip(m, a, b, -7, top, s, top, (0, 1), "b7b9b6")
    for k, way in ((i, -1), (j, 1)):
        t = [c-d for c, d in zip(st.p(j, 0, 0), st.p(i, 0, 0))]
        face(m, [st.p(k, -7, base), st.p(k, s, base), st.p(k, s, top), st.p(k, -7, top)],
             (way*t[0], way*t[1], 0), wall)


def glazing(m, st, i, j, s, z, top, floors, bays, seed):
    """Blue-green window wall. The same few rooms stay lit at both scales."""
    for f in range(floors):
        lo, hi = z+(top-z)*f/floors+.35, z+(top-z)*(f+1)/floors-.35
        st.strip(m, i, j, s, lo, s, hi, (1, 0), glass(TEAL))
        if m.detail:
            st.strip(m, i, j, s+.05, (lo+hi)/2-.06, s+.05, (lo+hi)/2+.06, (1, 0), "c5cccd")
        for k in range(bays):
            a, b = i+(j-i)*(k+.04)/bays, i+(j-i)*(k+.96)/bays
            if (k*5+f*7+seed*3) % 9 == 0:
                st.strip(m, a, b, s+.03, lo, s+.03, hi, (1, 0), window("e0b77f"))
    if m.detail:
        w = .009
        for k in range(2*bays+1):
            c = i+(j-i)*k/(2*bays)
            st.strip(m, c-w, c+w, s+.07, z, s+.07, top, (1, 0), "c5cccd")


def outside(m, st):
    side, n = st.side, st.n
    mid = n/2
    sill = 6.3 if side > 0 else 5.8
    first = mid-3.5             # station number at the inner edge of the pylons
    # Main entrance: a deep canopy over a tall glass hall and branching columns.
    lo, hi = (first+1, n-first-1) if side > 0 else (first+.5, n-first-.5)
    out = 6.5 if side > 0 else 5
    annex(m, st, lo, hi, .8, 28, PANEL)
    cuts = [lo]+[k for k in range(int(lo)+1, int(hi)+1) if lo < k < hi]+[hi]
    for k, (a, b) in enumerate(zip(cuts, cuts[1:])):
        st.strip(m, a, b, out, 28.2, out, 33.2, (1, 0), PANEL)
        st.strip(m, a, b, -7, 33.2, out, 33.2, (0, 1), "b7b9b6")
        st.strip(m, a, b, .8, 28.2, out, 28.2, (0, -1), "c8c5bc")
        bays = max(1, round((b-a)*3))
        glazing(m, st, a, b, .95, 13.2, 27.6, 3, bays, k+4)
        for j in range(bays):       # entrance doors at plaza level
            c, d = a+(b-a)*(j+.1)/bays, a+(b-a)*(j+.9)/bays
            st.strip(m, c, d, .95, sill, .95, 10.6, (1, 0), lit("d9a866") if (j+k) % 3 == 1 else glass("3f565c"))
    for i in range(int(lo+.999), int(hi)+1):
        foot, fork = st.p(i, 3.4, 5), st.p(i, 3.4, 18.5)
        faces = 6 if m.detail else 4
        m.beam(foot, fork, .62, PALE, faces)
        for d in (-.27, .27):
            m.beam(fork, st.p(i+d, 4.4 if side < 0 else 5.4, 28.3), .42, PALE, faces-1, .3)
        m.light(*st.p(i+.5, 4, 8), 8, "ffca8c", False)
    # Metal-clad pylons bracket the hall.
    top, depth = (36.9, 7.5) if side > 0 else (33.3, 5.5)
    for a, b in ((first, lo), (hi, n-first)):
        annex(m, st, a, b, depth, top, PANEL)
        if m.detail:
            for z in range(10, int(top), 4):
                m.wire(st.p(a, depth+.04, z), st.p(b, depth+.04, z), .045, "868c90")
    # Curved wings. The lake side is mostly glass, the city side alternates
    # window bays with blank coloured panels.
    skip = .5 if side > 0 else 0
    for begin, stop in ((0, first-skip), (n-first+skip, n)):
        annex(m, st, begin, stop, 6.3, 28.5, "aaa9a3")
        k = begin
        while k < stop-.01:
            e = min(stop, int(k)+1)
            if side > 0:
                glazing(m, st, k, e, 6.4, 11, 27.3, 4, 3, int(k))
            else:
                glazing(m, st, k, k+(e-k)*.5, 6.4, 11, 27.6, 4, 2, int(k)+2)
                c, d = k+(e-k)*.53, k+(e-k)*.97
                for z, h, tint in ((11, 15, BROWN), (15, 23.6, ORANGE), (23.6, 27.6, BROWN)):
                    st.strip(m, c, d, 6.42, z, 6.42, h, (1, 0), tint)
            st.strip(m, k+.03, e-.03, 6.4, 6.4, 6.4, 9.6, (1, 0), "535a5d")
            k = e


def screen(m, x, side, v, z):
    """Blank video board facing the pitch, with a dark casing."""
    (y0, y1), (z0, z1) = v, z
    m.box(x+side*.9, (y0+y1)/2, z0, 1.8, y1-y0, z1-z0, "33373a", 0, top="6d7274")
    face(m, [(x-side*.05, y0+.8, z0+.8), (x-side*.05, y1-.8, z0+.8),
             (x-side*.05, y1-.8, z1-.8), (x-side*.05, y0+.8, z1-.8)], (-side, 0, 0), display("46576a"))


def end_deck(m, side, stations, slope):
    """Middle seating deck behind one goal."""
    for k, ((a, b), (c, d)) in enumerate(zip(stations, stations[1:])):
        h = 14.5+slope*(hypot(b[0]-a[0], b[1]-a[1])+hypot(d[0]-c[0], d[1]-c[1]))/2
        way = (-side, 0)
        tier(m, (a, c), (b, d), 14.5, h, way, 8, SEAT if k % 2 else SEAT2)
        face(m, [(*a, 8), (*c, 8), (*c, 14.5), (*a, 14.5)], (*way, 0), glass("475157"))
        face(m, [(a[0]-side*.12, a[1], 13.4), (c[0]-side*.12, c[1], 13.4),
                 (c[0]-side*.12, c[1], 15.3), (a[0]-side*.12, a[1], 15.3)], (*way, 0), ORANGE)
        if m.detail:
            portal(m, (a, c), (b, d), 14.5, h, way, .3)
    for (a, b), y in ((stations[0], 1), (stations[-1], -1)):
        h = 14.5+slope*hypot(b[0]-a[0], b[1]-a[1])
        face(m, [(*a, 5), (*b, 5), (*b, h), (*a, 14.5)], (0, y, 0), CONCRETE)


def wall_grid(m, ring, z, levels, step, seed):
    """Sparse square windows and panel seams on an end building."""
    for a, b in edges(ring):
        w = m.wall(a, b)
        if w.length < 7:
            continue
        n = max(1, round(w.length/step))
        for k in range(n):
            for f, (lo, h) in enumerate(levels):
                on = (k*3+f*5+seed) % 7 == 0
                if m.detail or on:
                    w.panel(w.length*(k+.5)/n, lo, w.length/n-1.1, h, window("deb57e") if on else glass("4b6a72"), .09)
        if not m.detail:
            for lo, h in levels:
                w.panel(w.length/2, lo, w.length-1.1, h, glass("5d767d"), .05)
        if m.detail:
            for s in range(1, n):
                w.panel(w.length*s/n, z, .1, levels[-1][0]+levels[-1][1]+1-z, "7f868a", .06)


def east_end(m):
    grey = metal("9ba1a4")
    end_deck(m, 1, [((85.8, 36), (103.6, 41)), ((86.6, 30), (104.4, 30)), ((88, 16), (105, 16)),
                    ((88.2, 0), (104.3, 0)), ((87.6, -16), (103.8, -16)), ((86.6, -28), (103.4, -28)),
                    ((85.8, -36), (103, -39))], .47)
    # Raised party deck in the north corner and the sloping extension opposite.
    slab(m, ccw([(95, 41.2), (99, 20), (104.4, 20), (103.4, 43.6)]), 16,
         lambda x, y: 30.5+.5*(x-95), "8f9496", seats(SEAT2))
    slab(m, ccw([(96, -37), (103, -37), (103, -52), (96, -47)]), 5,
         lambda x, y: 21.8+.32*(x-96), CONCRETE, seats(SEAT))
    body = [(103, -52), (113, -56), (118.2, -42), (121.6, -28), (122, 0), (121.8, 29.2),
            (121, 42), (116.6, 42), (105, 42)]
    slab(m, body, 4, lambda x, y: 31.6-.155*(x-107), grey, standing_seam("c6c9c8"))
    # The lower glazed lobby projects from the curved east wall.
    lobby = [(118, -32), (124.1, -30), (124.5, 0), (123.9, 29.2), (118, 29.2)]
    slab(m, lobby, 4, 20.5, metal("b9bdbe"))
    wall_grid(m, lobby[1:4]+[(119, 0)], 6, [(7, 4.2), (12.3, 2.8), (16.3, 2.8)], 7.5, 2)
    wall_grid(m, body[:4]+[(104, -28)], 6, [(9, 3), (15, 3), (24, 2.6)], 6, 1)
    # Tall block behind the board, with an orange inner slope.
    block = [(108.3, -.4), (109, -.4), (119, 14), (121.8, 29.2), (121, 42), (116.6, 42), (114.6, 47.2),
             (103.4, 43.6), (108.3, 30)]
    slab(m, block, 28, 41.3, grey, "dfe0dc")
    m.quad((103.4, 43.6, 5), (114.6, 47.2, 5), (114.6, 47.2, 28), (103.4, 43.6, 28), grey)
    crown = [(103.4, 43.6), (105, 18), (104.3, -5.2), (108.2, -5.2), (108.8, 18), (107.6, 44.6)][::-1]
    slab(m, ccw(crown), 24, lambda x, y: 45.4-max(0, y-18)*.11, ORANGE)
    slab(m, ccw([(103.9, -5.2), (102.8, -46), (106.6, -46), (111.8, -14), (108, -5.2)]), 24, 41.1, grey, "dfe0dc")
    screen(m, 102.7, 1, (-43, 4), (26.5, 43.4))
    m.box(103.7, 11.5, 29, 1.2, 11, 12.5, BROWN)


def west_end(m):
    grey = metal("9ba1a4")
    end_deck(m, -1, [((-83.8, 40.5), (-103, 47.5)), ((-86.6, 28.4), (-106.5, 30)), ((-87.6, 16), (-107, 16)),
                     ((-88.2, 4), (-107, 3)), ((-87.8, -10), (-107.6, -11)), ((-86.8, -24), (-112, -23)),
                     ((-85.8, -35), (-114, -37))], .47)
    slab(m, ccw([(-96.2, -37), (-95, -46.8), (-111.8, -53.6), (-114.3, -37)]), 5,
         lambda x, y: 21.7+.44*(-95.5-x), CONCRETE, seats(SEAT))
    slab(m, ccw([(-115.8, 53.6), (-103, 48.5), (-104.4, 39.8), (-111.5, 40.5)]), 16, 29.8, CONCRETE, "a9aba8")
    front = [(-117.4, 55.6), (-108.2, 31.6), (-108.6, -13.6), (-115.8, -27.6), (-111.8, -53.6)]
    back = [(-117, -56.8), (-122.2, -39.6), (-124.6, -18), (-125.4, 6), (-124.8, 25.2), (-123, 48.4)]
    ring = ccw(front+back)
    slab(m, ring, 4, lambda x, y: 33.9+.225*(x+125.4), grey, "e4e4df")
    # A folded parapet rises above the inner edge of the pale roof.
    for a, b in zip(front, front[1:]):
        dx, dy = b[0]-a[0], b[1]-a[1]
        l = hypot(dx, dy)
        n = (dy/l*.5, -dx/l*.5)
        strip = ccw([a, b, (b[0]+n[0], b[1]+n[1]), (a[0]+n[0], a[1]+n[1])])
        slab(m, strip, 27, 45.1, ORANGE)
    wall_grid(m, back[:0:-1], 6, [(8, 4), (14, 3), (20, 3), (26, 2.6)], 7, 3)
    slab(m, ccw([(-104, 39.8), (-104, .4), (-107.6, .4), (-106.2, 39.8)]), 25, 45.5, ORANGE)
    slab(m, ccw([(-104.6, .4), (-105.4, -32), (-107.7, -32), (-107.6, .4)]), 25, 41, "6d7274")
    screen(m, -103.3, -1, (-30, 28), (27, 43.6))
    m.box(-103.3, 33.8, 28, 1.2, 9.5, 14, BROWN)


def corners(m):
    floor = "bcb7ac"
    # Open city-side corners: lower seating wedge, concourse bridge and stairs.
    for s in (-1, 1):
        slab(m, ccw([(s*77.5, -51), (s*86, -42), (s*103, -50), (s*117, -56), (s*106.5, -83.8)]), 3, 6.35, floor)
        slab(m, ccw([(s*79, -47.5), (s*85.8, -36.2), (s*95.5, -37.4), (s*94, -47), (s*88, -53)]), 4,
             lambda x, y: 8+.35*(abs(x)-79), CONCRETE, seats(SEAT))
        slab(m, ccw([(s*101.4, -50.5), (s*106.6, -53.6), (s*96.5, -69), (s*91.8, -64.4)]), 14.9, 16.6, PALE)
        for q in ((102, -54.5), (97, -62)):
            m.column(s*q[0], q[1], 5, .55, 10, PALE, 6 if m.detail else 4)
    slab(m, ccw([(84, 40.2), (85.8, 35.8), (95, 38.4), (95, 41.4), (103.4, 43.8), (114.6, 47.4), (108, 51.2)]),
         4, 8.8, CONCRETE, floor)
    # Enclosed ramps: a long glazed diagonal to the east and a short one west.
    def ramp(a, b, z, h, w):
        dx, dy = b[0]-a[0], b[1]-a[1]
        l = hypot(dx, dy)
        n = (-dy/l*w, dx/l*w)
        for k in (-1, 1):
            p, q = (a[0]+k*n[0], a[1]+k*n[1]), (b[0]+k*n[0], b[1]+k*n[1])
            for lo, hi, tint in ((-3.2, -1.7, ORANGE), (-1.7, -.35, glass("5c7278")), (-.35, 0, PALE)):
                face(m, [(*p, z+lo), (*q, h+lo), (*q, h+hi), (*p, z+hi)], (k*n[0], k*n[1], 0), tint)
        A, B = [(p[0]-n[0], p[1]-n[1]) for p in (a, b)], [(p[0]+n[0], p[1]+n[1]) for p in (a, b)]
        face(m, [(*A[0], z), (*A[1], h), (*B[1], h), (*B[0], z)], (0, 0, 1), PALE)
        face(m, [(*A[0], z-3.2), (*A[1], h-3.2), (*B[1], h-3.2), (*B[0], z-3.2)], (0, 0, -1), DARK)
        for end, t, way in ((0, z, -1), (1, h, 1)):
            face(m, [(*A[end], t-3.2), (*B[end], t-3.2), (*B[end], t), (*A[end], t)], (way*dx, way*dy, 0), DARK)
    ramp((97, -70.5), (123.2, -49.4), 31, 19, 1.5)
    ramp((123.2, -49.4), (123.4, -31), 19, 10.2, 1.5)
    ramp((-105.6, -77.8), (-93.8, -68.2), 31.6, 26.2, 1.4)
    ramp((-93.8, -68.2), (-83.8, -56.6), 26.2, 17.5, 1.4)
    for x, y, z in ((104, -65, 24.6), (114, -57, 20), (122, -50.6, 16), (-94, -68, 23)):
        m.column(x, y, 5, .6, z-5, ORANGE if x > 0 else PALE, 6 if m.detail else 4)


def terrace(m, north):
    """Level plaza at the survey's 183.7 m, held above falling ground lakeward."""
    top, stone = pavers("c9c3b6"), "aaa69c"
    for i in range(north.n):
        north.strip(m, i, i+1, -16, 6.2, 17, 6.2, (0, 1), top)
        north.strip(m, i, i+1, 17, .5, 17, 6.2, (1, 0), stone)
    for s, i in ((-1, 0), (1, north.n)):
        a, b = north.p(i, 17, 0)[:2], north.p(i, -12, 0)[:2]
        slab(m, ccw([a, (s*131, 34), (s*131, -30), (s*124, -52), (s*112, -58), (s*110, 0), b]),
             2, 6.2, stone, top)


def pitch(m):
    white = "f4f2e6"
    z = 1.32    # Measured level is 0. The map's 32 m terrain rises to 1.1 m here.
    def field(x, y, w, d, up, tint):
        m.cap(rectangle(x, y, w, d), z+up, tint)
    m.cap(ccw([(66, -36), (66, 33), (36, 42), (0, 42.5), (-36, 42), (-66, 33), (-66, -36),
               (-36, -42), (0, -42.5), (36, -42)]), z-.12, "6d6258")
    m.cap(ccw([(58.8, -29), (58.8, 29), (54, 33), (28, 35.5), (-28, 35.5), (-54, 33),
               (-58.8, 29), (-58.8, -29), (-54, -33), (-28, -35.5), (28, -35.5), (54, -33)]), z, turf("4f7d3f"))
    for j in range(20):
        field((j-9.5)*4.572, 0, 4.572, 48.77, .06, turf("5f9149" if j % 2 else "568544"))
    for s in (-1, 1):
        field(s*50.292, 0, 9.144, 48.77, .06, turf("7b4a2e"))
        field(0, s*25.3, 113.4, 1.83, .09, white)
        field(s*55.78, 0, 1.83, 48.77, .09, white)
        field(s*45.72, 0, .3, 48.77, .12, white)
        x = s*54.86
        m.beam((s*56.9, 0, z), (s*56.9, 0, z+2.6), .2, "e9c33f", 6)
        m.wire((s*56.9, 0, z+2.6), (x, 0, z+3.05), .15, "e9c33f")
        m.wire((x, -2.82, z+3.05), (x, 2.82, z+3.05), .12, "f2d24e")
        for t in (-1, 1):
            m.wire((x, t*2.82, z+3.05), (x, t*2.82, z+13.7), .1, "f2d24e")
    for j in range(-9, 10):
        field(j*4.572, 0, .2, 48.77, .12, white)
    if m.detail:
        for j in range(-49, 50):
            if j % 5:
                for y in (-23.9, -2.82, 2.82, 23.9):
                    field(j*.9144, y, .12, .7, .12, white)
        for s in (-1, 1):       # team benches
            for x in (-9, 9):
                m.box(x, s*36.6, z, 12, 1, .8, PALE)


def build(m):
    north, south = Stand(NORTH, 1), Stand(SOUTH, -1)
    pitch(m)
    lower_ring(m, north, south)
    grandstand(m, north, (-39, 14.5, 19), 8.7)
    grandstand(m, south, (-44, 13.6, 21.4), 6.3)
    terrace(m, north)
    outside(m, north)
    outside(m, south)
    east_end(m)
    west_end(m)
    corners(m)
