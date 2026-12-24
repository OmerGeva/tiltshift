"""Eight overlapping roof wings around an open eight-petal aperture.

Plan points are metres east and north of the centre of the surveyed roof.
Plates are numbered clockwise from the north. Each has a high tip T, a crest
B and an inner seam I. Opposite plates are equal under a half turn.
"""
from math import cos, hypot, pi, radians, sin, tau
from random import Random
from architecture import stand
from art import (along, circle, curtain, display, glass, lit, metal, pavers,
                 rectangle, standing_seam, turf, warm, washed)

PLACE = dict(name="Mercedes-Benz Stadium", at=[-84.40084949195094, 33.755409473593666],
             angle=0, group="attraction", order=10, detail=110,
             view=[0, 0, 38, 16.85, 47, -38], anchor=[0, 0, 97], replace=[],
             clear=[[(-43,-126.5), (78,-107), (152,-24), (152,28), (132,67.5), (43,126.5),
                     (-78,107), (-143,24), (-132,-67.5)]])

HALF = [((43, 126.5), (56, 106), (65.5, 65)), ((132, 67.5), (124, 45), (105, 19)),
        ((143, -24), (121, -39.5), (71, -49)), ((78, -107), (46.5, -101.5), (10, -85.5))]
WINGS = HALF + [tuple((-x, -y) for x, y in w) for w in HALF]
TIP, LOW, ROOF, FOOT = 68, 57.3, 80, 5
OVAL = 1.08, .92
FIELD = radians(17)


def turn(x, y, a):
    return x*cos(a)-y*sin(a), x*sin(a)+y*cos(a)


def oval(r, n):
    return [(x*OVAL[0], y*OVAL[1]) for x, y in circle(0, 0, r, n)]


def feet():
    """Bottom point of every inverted facade triangle. The east window leans out."""
    points = []
    for i in range(8):
        a, b = WINGS[i][0], WINGS[i-1][0]
        x, y = along(a, b, .5)
        dx, dy = b[0]-a[0], b[1]-a[1]
        k = hypot(dx, dy)
        out = 18 if i == 2 else 2
        points.append((x-dy/k*out, y+dx/k*out))
    return points


class Bay:
    """A sloping facade polygon addressed by distance along its base and height."""
    def __init__(self, m, points, a, b):
        self.m, self.points = m, points
        length = hypot(b[0]-a[0], b[1]-a[1])
        self.d = (b[0]-a[0])/length, (b[1]-a[1])/length
        self.a, self.length = a, length
        self.flat = [((p[0]-a[0])*self.d[0]+(p[1]-a[1])*self.d[1], p[2]) for p in points]
        # Outward normal distance is linear in height because the base is level.
        n = self.d[1], -self.d[0]
        off = [(p[0]-a[0])*n[0]+(p[1]-a[1])*n[1] for p in points]
        k = max(range(len(points)), key=lambda j: abs(points[j][2]-a[2]))
        self.slope, self.n = off[k]/(points[k][2]-a[2]), n

    def pt(self, s, z, out=.2):
        v = (z-self.a[2])*self.slope+out
        return self.a[0]+s*self.d[0]+v*self.n[0], self.a[1]+s*self.d[1]+v*self.n[1], z

    def cross(self, value, axis):
        hits = []
        for p, q in zip(self.flat, self.flat[1:]+self.flat[:1]):
            u, v = p[axis]-value, q[axis]-value
            if u*v < 0:
                hits.append(p[1-axis]+(q[1-axis]-p[1-axis])*u/(u-v))
        return (min(hits), max(hits)) if len(hits) > 1 else None

    def rows(self, levels, r, tint):
        for z in levels:
            hit = self.cross(z, 1)
            if hit:
                self.m.wire(self.pt(hit[0], z), self.pt(hit[1], z), r, tint)

    def posts(self, stations, r, tint):
        for s in stations:
            hit = self.cross(s, 0)
            if hit:
                self.m.wire(self.pt(s, hit[0]), self.pt(s, hit[1]), r, tint)

    def panel(self, s, z, w, h, tint, out=.12):
        self.m.quad(self.pt(s-w/2, z, out), self.pt(s+w/2, z, out),
                    self.pt(s+w/2, z+h, out), self.pt(s-w/2, z+h, out), tint)


def facade(m, base):
    panel, frame = standing_seam("a9b2b8"), metal("c9d1d3")
    pane, etfe = glass("4e6470"), glass("83a7bb")
    rng = Random(8)
    for i in range(8):
        high, low = WINGS[i][0], WINGS[i-1][0]
        foot, after = (*base[i], FOOT), (*base[(i+1) % 8], FOOT)
        # Inverted wing. Seven are metal and the east one is the city window.
        tri = [foot, (*high, TIP), (*low, LOW)]
        east = i == 2
        m.tri(*tri, etfe if east else panel)
        # A level line in the wing's plane, even where the wall leans outward.
        level = along(foot, tri[1], (LOW-FOOT)/(TIP-FOOT))
        a = foot
        d = low[0]-level[0], low[1]-level[1]
        wing = Bay(m, tri, a, (a[0]+d[0], a[1]+d[1], FOOT))
        for p, q in ((foot, tri[1]), (tri[2], foot)):
            m.beam(p, q, .62, frame, 4)
        if east:
            wing.rows(range(13, 68, 9), .19, frame)
            if m.detail:
                wing.posts([s*8.6 for s in range(-6, 7)], .2, frame)
        elif m.detail:
            wing.posts([s*7.6 for s in range(-8, 9)], .07, "7f898f")
        # Upright glazed corner. Its peak passes beneath the next roof tip.
        # It meets the neighbouring low edge, then folds up beneath the tip.
        m.tri(after, foot, (*high, LOW), pane)
        m.tri(foot, (*high, TIP), (*high, LOW), pane)
        bay = Bay(m, [after, foot, (*high, LOW)], after, foot)
        bay.rows([15.5], .5, frame)
        bay.rows(range(24, 66, 9), .16, frame)
        if m.detail:
            count = round(bay.length/8.5)
            bay.posts([bay.length*(j+.5)/count for j in range(count)], .16, frame)
        # Carry the grid across the narrow fold to the edge of the metal wing.
        peak, eave = (*high, TIP), (*high, LOW)
        out = [.2*v for v in bay.n]

        def fold(end, q):
            x, y, z = along(foot, end, q)
            return x+out[0], y+out[1], z
        for z in (15.5, *range(24, 57, 9)):
            m.wire(fold(eave, (z-FOOT)/(LOW-FOOT)), fold(peak, (z-FOOT)/(TIP-FOOT)),
                   .5 if z == 15.5 else .16, frame)
        if m.detail:
            half = bay.flat[2][0]
            for j in range(count):
                q = (bay.length-bay.length*(j+.5)/count)/(bay.length-half)
                if q < 1:
                    m.wire(fold(eave, q), fold(peak, q), .16, frame)
        # Bright concourse panes and scattered occupied rooms behind the screen.
        count = 9
        for j in range(count):
            s = bay.length*(j+.5)/count
            if bay.cross(14.8, 1)[0]+4 < s < bay.cross(14.8, 1)[1]-4:
                bay.panel(s, 6, bay.length/count-1.5, 8.6, curtain("7294a4"))
                m.beam(bay.pt(s-bay.length/count/2, 5, .6),
                       bay.pt(s-bay.length/count/2, 15.5, .6), .5, frame, 4)
        for z in (18.7, 27.3, 36.2, 45):
            left, right = bay.cross(z+3, 1)
            for j in range(max(0, int((right-left-9)//8.5)+1)):
                if rng.random() < .2:
                    bay.panel(left+5+j*8.5, z, 3.8, 1.9, warm("b5a183"))


def base_level(m, base):
    """Recessed ground floor, gates and their blank canopies."""
    inner = [(x*.97, y*.97) for x, y in base]
    ring = inner[::-1]
    m.sides(ring, -4, ring, FOOT+.2, "777f82")
    m.cap(base[::-1], FOOT, "9aa1a2", [[(x*.9, y*.9) for x, y in base]])
    for i in range(8):
        w = m.wall(inner[(i+1) % 8], inner[i])
        n = 9
        for j in range(n):
            s = w.length*(j+.5)/n
            gate = 3 <= j <= 5
            w.panel(s, .35, w.length/n-1.7, 3.7,
                    curtain("708b96") if gate else glass("364650"), .12)
        w.box(w.length/2, 4.15, w.length/3+3, 4.5, .45, metal("dce1e0"), 2.2)
        if m.detail:
            for j in range(13):
                w.box(w.length*(1/3+j/36), .3, .16, .16, 3.7, metal("bdc7c9"), .2)
        for s in (.4, .6):
            m.light(*w.xy(w.length*s, 3), 3.8, 11, "ffd7a0")


def roof(m):
    skin, crest, dark = "d3d9d9", "dfe3e2", metal("7b858b")
    star = []
    for i, (t, b, s) in enumerate(WINGS):
        under = WINGS[i-1]
        m.quad((*under[0], LOW), (*under[2], ROOF), (*b, ROOF), (*t, TIP), skin)
        # Vertical return where this plate rides over its clockwise neighbour.
        m.quad((*t, LOW), (*s, ROOF), (*b, ROOF), (*t, TIP), dark)
        star += [b, s]
        m.rail([(*t, TIP+.1), (*b, ROOF+.12), (*s, ROOF+.12)], .4, crest, 4)
        m.beam((*t, TIP), (*under[0], LOW), .5, crest, 4)
        if m.detail:
            for k in (.25, .5, .75):
                p, q = along(under[0], t, k), along(under[2], b, k)
                m.wire((*p, LOW+(TIP-LOW)*k+.15), (*q, ROOF+.15), .09, "aab3b5")
            m.wire((*b, ROOF+.12), (*[v*.63 for v in b], ROOF+.12), .1, "aab3b5")
    n = 64 if m.detail else 32
    hole, rim = oval(53.4, n), oval(57.2, n)
    m.cap(star[::-1], ROOF, skin, [hole])
    m.sides(rim, ROOF, rim, ROOF+1.7, metal("aeb8bc"))
    m.cap(rim, ROOF+1.7, "e4e8e7", [hole])
    # Continuous video ring below the opening. Its blank fields have no artwork.
    low, high = 61.8, ROOF-.4
    for j in range(n):
        p, q = hole[j], hole[(j+1) % n]
        m.quad((*q, low), (*p, low), (*p, high), (*q, high),
               display("4f86ad" if j*16//n % 2 else "31618a"))
        m.quad((*q, high), (*p, high), (*p, ROOF+1.7), (*q, ROOF+1.7), metal("8e999e"))


def petals(m):
    """Translucent leaves parked outside the aperture on straight tracks.

    Air pillows run from the point to the rounded outer edge of each leaf.
    """
    white, shade, side = "f3f6f5", "cad5d8", metal("98a4aa")
    dark = metal("6f7b81")
    reach, spread = 61, radians(23)
    count = 12 if m.detail else 6
    wide = reach*sin(spread)
    for k in range(8):
        a = k*pi/4
        tip = 55.5*cos(a), 55.5*sin(a)
        axis = a-radians(72)

        def at(u, v, z):
            x, y = turn(u, v, axis)
            return (tip[0]+x)*OVAL[0], (tip[1]+y)*OVAL[1], z

        def top(u):
            return 94.3-3.1*u/reach

        def bottom(u):
            return 91.6-5.2*u/reach

        def ends(v):
            return abs(v)*cos(spread)/sin(spread), (reach**2-v*v)**.5

        for j in range(count):
            v, w = (wide*(2*q/count-1) for q in (j, j+1))
            c = (v+w)/2
            (s, e), (t, f) = ends(v), ends(w)
            r, h = ends(c)
            A, B = at(s, v, top(s)), at(e, v, top(e))
            C, D = at(f, w, top(f)), at(t, w, top(t))
            if m.detail:
                P, Q = at(r, c, top(r)), at(h-.6, c, top(h)+1)
                R = at(min(r+4, h-1), c, top(r+4)+1)
                m.quad(A, B, Q, R, shade)
                m.tri(A, R, P, shade)
                m.quad(R, Q, C, D, white)
                m.tri(P, R, D, white)
                m.tri(B, C, Q, white)
            else:
                m.quad(A, B, C, D, white if j % 2 else shade)
            m.quad(at(e, v, bottom(e)), at(f, w, bottom(f)), C, B, side)
        u, v = reach*cos(spread), wide
        for q in (-v, v):
            wall = [at(0, 0, bottom(0)), at(u, q, bottom(u)), at(u, q, top(u)), at(0, 0, top(0))]
            m.quad(*(wall if q < 0 else wall[::-1]), side)
        for q in (.55, .61) if m.detail else (.58,):
            path = [(reach*q*cos(t), reach*q*sin(t)) for t in (spread*.98*(g/3-1) for g in range(7))]
            m.rail([at(x, y, top(x)+1) for x, y in path], .42, "59666c", 4)
        for q in (-13, 13):
            m.beam(at(6, q*.35, ROOF+1.95), at(56, q, ROOF+.5), .55, dark, 4)
            m.beam(at(48, q, ROOF), at(48, q, 88), .8, dark, 4)


def bowl(m):
    white = "eef1e8"
    floor, z = "61696b", .5
    m.cap([turn(x, y, FIELD) for x, y in rectangle(0, 0, 128, 66)], z, turf("416f40"))
    def mark(x, y, w, d, tint=white, lift=.12):
        m.cap([turn(u, v, FIELD) for u, v in rectangle(x, y, w, d)], z+lift, tint)
    for j in range(10):
        mark((j-4.5)*9.144, 0, 9.144, 48.8, turf("56924d" if j % 2 else "4c8647"), .06)
    for s in (-1, 1):
        mark(s*50.3, 0, 9.144, 48.8, turf("9b4442"), .06)
        mark(0, s*25.3, 113.4, 1.8)
        mark(s*55.8, 0, 1.8, 48.8)
        for x in range(-50, 51, 5 if m.detail else 10):
            if s == 1:
                mark(x*.9144, 0, .22, 48.8)
        # Goal posts stand on the end lines.
        def goal(x, y, h):
            return (*turn(x, y, FIELD), h)
        yellow = "f1cf54"
        m.wire(goal(s*56.5, 0, z), goal(s*55, 0, 3.5), .16, yellow)
        m.wire(goal(s*55, -2.82, 3.5), goal(s*55, 2.82, 3.5), .13, yellow)
        for y in (-2.82, 2.82):
            m.wire(goal(s*55, y, 3.5), goal(s*55, y, 14), .1, yellow)
    n = 32 if m.detail else 20

    def ring(w, d):
        out = []
        for j in range(n+1):
            t = tau*j/n
            c, s = cos(t), sin(t)
            f = (abs(c)**4+abs(s)**4)**(-1/4)
            out.append(turn(w*c*f, d*s*f, FIELD))
        return out

    m.cap(ring(110, 90)[:-1], .2, floor)
    for inside, outside, low, high, rows, color in (
            ((64, 34), (82, 55), 2.2, 14.5, 6, "a6373b"),
            ((80, 54), (92, 67), 18, 26, 4, "454b50"),
            ((90, 66), (109, 88), 31, 48, 6, "a6373b")):
        front, back = ring(*inside), ring(*outside)
        if low == 18:
            # The club level breaks at the east end in front of the city window.
            k = n//10
            front, back = front[k:n+1-k], back[k:n+1-k]
        stand(m, front, back, low, high, rows, color, "8d9293", base=low-2)
        for j in range(len(front)-1):
            p, q = front[j], front[j+1]
            if low > 2.2:
                m.quad((*[v*.995 for v in p], low-1.4), (*[v*.995 for v in q], low-1.4),
                       (*[v*.995 for v in q], low-.6), (*[v*.995 for v in p], low-.6),
                       display("4f9eac"))
    # Sports lighting hangs just outside the video ring.
    lamps = oval(57, 24)
    for j, (x, y) in enumerate(lamps):
        if j % 3:
            m.box(x, y, 59.8, 3.6, 1.1, .8, lit("fff7e2"), tau*j/24+pi/2)
    for x in (-36, 0, 36):
        for y in (-12, 12):
            m.light(*turn(x, y, FIELD), 9, 30, "eaf1e7")


def build(m):
    with m.drape():
        m.cap([(t[0]*1.02, t[1]*1.02) for t, _, _ in WINGS][::-1], .12, pavers("bdbbb4"))
    base = feet()
    base_level(m, base)
    facade(m, base)
    roof(m)
    petals(m)
    bowl(m)
