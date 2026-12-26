"""The Broad, Grand Avenue, Los Angeles. Grand Avenue is on the negative Y side.

A porous white veil hangs around a recessed glass lobby and lifts at the
corners. Lattice lines are single long ribs, so the relief stays inexpensive.
"""
from math import cos, hypot, sin, tau
from art import Model, glass, metal, rectangle, warm

W, D = 29.4, 30.05          # half width along Grand Avenue, half depth
RIM, ROOF, CROWN = 23.25, 21.85, 23.95
DEEP = .8                   # thickness of the veil

PLACE = dict(name="The Broad", at=[-118.25056516, 34.05445233], angle=52.2,
             group="attraction", view=[4, -5, 9, 18.85, 66, -18],
             detail=60, replace=[[-29.3, -29.95, 29.3, 29.95]],
             lot=dict(ground=[-30.4, -31.05, 30.4, 31.05], surface="plaza"))

VEIL = "f1eee6"
SCOOP = "d3d0c8"
SHADE = "a9a8a4"
DARK = glass("4d5559")
LOBBY = glass("3b464c")
SOFFIT = "8d8c88"
DECK = "c9c8c3"

# Outlines seen from outside: distance along the wall, height. Lower corners
# follow the survey. The plaza, Grand Avenue and 2nd Street sides touch down.
GRAND = [(0, 6.2), (12, 0), (38.3, 0), (2*W, 7.6), (2*W, RIM), (0, RIM)]
SECOND = [(0, 7.6), (9.5, 0), (42, 0), (2*D, 4.2), (2*D, RIM), (0, RIM)]
HOPE = [(0, 4.2), (2*W, 4.2), (2*W, RIM), (0, RIM)]
PLAZA = [(0, 4.2), (7.6, 0), (28.3, 0), (2*D, 6.2), (2*D, RIM), (0, RIM)]

ROW = 1.47                  # rise between staggered rows
BAY = 1.68                  # repeat along the wall
LONG = 1.5*BAY/ROW          # run of a shallow rib for each metre of rise
OCULUS = (24, 10.1, 6.9, 4.5)


def clip(poly, a, b):
    """Part of segment AB inside a counterclockwise convex outline."""
    lo, hi = 0., 1.
    for (x, y), (u, v) in zip(poly, poly[1:]+poly[:1]):
        f = [(u-x)*(q[1]-y)-(v-y)*(q[0]-x) for q in (a, b)]
        if f[0] < 0 and f[1] < 0:
            return None
        if f[0]*f[1] < 0:
            t = f[0]/(f[0]-f[1])
            if f[0] < 0:
                lo = max(lo, t)
            else:
                hi = min(hi, t)
    if hi-lo < 1e-6:
        return None
    return tuple(tuple(p+(q-p)*t for p, q in zip(a, b)) for t in (lo, hi))


def trim(ring, poly):
    """Clip a flat strip to the outline. Points carry their depth along."""
    for (x, y), (u, v) in zip(poly, poly[1:]+poly[:1]):
        side = [(u-x)*(q[1]-y)-(v-y)*(q[0]-x) for q in ring]
        kept = []
        for i, p in enumerate(ring):
            q, f, g = ring[(i+1) % len(ring)], side[i], side[(i+1) % len(ring)]
            if f >= 0:
                kept.append(p)
            if f*g < 0:
                kept.append(tuple(a+(b-a)*f/(f-g) for a, b in zip(p, q)))
        ring = kept
        if len(ring) < 3:
            return []
    return ring


def rho(s, z):
    x, y, a, b = OCULUS
    return hypot((s-x)/a, (z-y)/b)


def dimple(s, z):
    r = rho(s, z)
    return 0 if r >= 1 else -2.9*(1-r*r)**1.5


class Skin:
    """One side of the veil. DIR is 1 where the slots rise to the right."""
    def __init__(self, m, a, b, outline, way, banded=False, eye=False):
        self.m, self.wall = m, m.wall(a, b)
        self.poly, self.way, self.banded, self.eye = outline, way, banded, eye
        self.length = self.wall.length
        mx, my = self.length/2, RIM/2
        self.loose = [(mx+(x-mx)*1.03, my+(y-my)*1.07) for x, y in outline]

    def at(self, p, out=0):
        return self.wall.pt(*p, out+(dimple(*p) if self.eye else 0))

    def flat(self, ring, tint, out, holes=(), flip=False):
        sheet = Model()
        sheet.cap(ring, 0, tint, holes)
        for a, b, c, _ in sheet.faces:
            q = [self.wall.pt(*p[:2], out) for p in (a, b, c)]
            self.m.tri(*(q[::-1] if flip else q), tint)

    def pieces(self, a, b):
        """Split only where the oculus bends a line. Stop at its window."""
        cut = clip(self.loose, a, b)
        if not cut:
            return
        a, b = cut
        n = max(1, round(hypot(b[0]-a[0], b[1]-a[1])/.85))
        pts = [tuple(p+(q-p)*i/n for p, q in zip(a, b)) for i in range(n+1)]
        if not self.eye or min(rho(*p) for p in pts) >= 1:
            yield a, b
            return
        start = None
        step = 1 if self.m.detail else 2
        near = [i for i, p in enumerate(pts) if rho(*p) < 1.12]
        first, last = max(0, near[0]-1), min(n, near[-1]+1)
        if first:
            yield pts[0], pts[first]
        for i in range(first, last, step):
            p, q = pts[i], pts[min(i+step, last)]
            if min(rho(*p), rho(*q)) > .6:
                yield p, q
        if last < n:
            yield pts[last], pts[n]

    def strip(self, ring, tint):
        """A sloped ribbon given as (distance, height, depth) points."""
        ring = [self.at(p[:2], p[2]) for p in trim(ring, self.poly)]
        for i in range(1, len(ring)-1):
            self.m.tri(ring[0], ring[i], ring[i+1], tint)

    def rib(self, a, b, half, out, scoop=0):
        # Run past the outline, then trim, so ends follow the folded edges.
        k = hypot(b[0]-a[0], b[1]-a[1])
        ex, ey = (b[0]-a[0])/k*1.2, (b[1]-a[1])/k*1.2
        for p, q in self.pieces((a[0]-ex, a[1]-ey), (b[0]+ex, b[1]+ey)):
            dx, dy = q[0]-p[0], q[1]-p[1]
            if dx < 0:
                p, q, dx, dy = q, p, -dx, -dy
            k = hypot(dx, dy)
            nx, ny = -dy/k, dx/k

            def e(o, side, back=0):
                return (o[0]+nx*side, o[1]+ny*side, out-back)
            self.strip([e(p, -half), e(q, -half), e(q, half), e(p, half)], VEIL)
            if scoop:
                self.strip([e(p, half), e(q, half), e(q, half+scoop, DEEP-.06),
                            e(p, half+scoop, DEEP-.06)], SCOOP)
            if self.m.detail:
                for side, tint in ((-half, SHADE),) if scoop else ((-half, SHADE), (half, SCOOP)):
                    cut = clip(self.poly, e(p, side)[:2], e(q, side)[:2])
                    if cut:
                        c, d = cut if side < 0 else cut[::-1]
                        self.m.quad(self.at(c, out-DEEP), self.at(d, out-DEEP), self.at(d, out), self.at(c, out), tint)

    def backing(self):
        if not self.eye:
            self.flat(self.poly, DARK, -DEEP)
            return
        x, y, a, b = OCULUS
        n = 28 if self.m.detail else 16

        def ring(r):
            return [(x+a*r*cos(i*tau/n), y+b*r*sin(i*tau/n)) for i in range(n)]
        self.flat(self.poly, DARK, -DEEP, [ring(1)[::-1]])
        steps = (1, .85, .73, .62) if self.m.detail else (1, .8, .62)
        for r, t in zip(steps, steps[1:]):
            A, B = ring(r), ring(t)
            for i in range(n):
                j = (i+1) % n
                self.m.quad(self.at(A[i], -DEEP), self.at(A[j], -DEEP),
                            self.at(B[j], -DEEP), self.at(B[i], -DEEP), DARK)
        # Smooth lip where the ribs run out, then the recessed gallery window.
        lip, pane = ring(.46), ring(.39)
        z = dimple(x+a*.46, y)
        out = ring(.68)
        for i in range(n):
            j = (i+1) % n
            self.m.quad(self.at(out[i], -.12), self.at(out[j], -.12),
                        self.at(lip[j], -.05), self.at(lip[i], -.05), VEIL)
            self.m.quad(self.at(lip[i], -.05), self.at(lip[j], -.05),
                        self.wall.pt(*pane[j], z-.35), self.wall.pt(*pane[i], z-.35), VEIL)
        self.flat(pane, glass("54757c"), z-.35)
        for s in (-1.5, 0, 1.5):
            h = b*.39*(1-(s/(a*.39))**2)**.5
            self.wall.panel(x+s, y-h, .1, 2*h, metal("33393c"), z-.31)

    def build(self):
        self.backing()
        length, way = self.length, self.way
        # Shallow ribs carry the light lower scoop of every slot.
        for i in range(-28, 37):
            s = i*BAY+.4
            a, b = (s, 0), (s+RIM*LONG, RIM)
            if way < 0:
                a, b = (length-a[0], a[1]), (length-b[0], b[1])
            self.rib(a, b, .16, 0, .2)
        if self.banded:
            for j in range(1, 8):
                self.rib((0, j*2*ROW+.4), (length, j*2*ROW+.4), .2, -.02)
        else:
            for i in range(-9, 37):
                s = i*BAY+.4
                a, b = (s, 0), (s+RIM*LONG/3, RIM)
                if way < 0:
                    a, b = (length-a[0], a[1]), (length-b[0], b[1])
                self.rib(a, b, .15, -.02)
        if self.m.detail:
            self.corners()
        self.border()
        self.rooms()

    def nodes(self):
        """Lattice crossings, with the cell to the upper right of each."""
        rows = range(0, 9) if self.banded else range(0, 17)
        for j in rows:
            if self.banded:
                z = j*2*ROW+.4
                for i in range(43):
                    s = (i*BAY+.4+z*LONG)
                    yield i, j, (s % (43*BAY)-5*BAY, z)
            else:
                for i in range(-3, 38):
                    yield i, j, (i*BAY+(j % 2)*BAY/2+.4, j*ROW)

    def fits(self, points):
        for x, y in points:
            for (a, b), (c, d) in zip(self.poly, self.poly[1:]+self.poly[:1]):
                if (c-a)*(y-b)-(d-b)*(x-a) < 0:
                    return False
        return not (self.eye and min(rho(*p) for p in points) < 1.05)

    def tilt(self, points):
        if self.way > 0:
            return points
        return [(self.length-x, y) for x, y in points][::-1]

    def corners(self):
        """Small fillets turn each rhombus into a leaf."""
        shallow = (1.5*BAY, ROW)
        steep = (BAY/2, ROW)
        if self.banded:
            shallow, steep = (3*BAY, 2*ROW), (BAY, 0)
        for _, _, (x, y) in self.nodes():
            far = (x+shallow[0]+steep[0], y+shallow[1]+steep[1])
            k, q = (.28, .72) if self.banded else (.44, .52)
            for (ox, oy), sign in (((x, y), 1), (far, -1)):
                tri = [(ox, oy), (ox+sign*k*shallow[0], oy+sign*k*shallow[1]),
                       (ox+sign*q*steep[0], oy+sign*q*steep[1])]
                if self.banded:
                    tri = [tri[0], tri[2], tri[1]]
                tri = self.tilt(tri)
                if self.fits(tri):
                    self.m.tri(*[self.at(p, -.01) for p in tri], VEIL)

    def rooms(self):
        """A few occupied rooms behind the veil. The same ones at a distance."""
        for i, j, (x, y) in self.nodes():
            if (i*7+j*13+i*j) % 29 or j < 2:
                continue
            if self.banded:
                ring = [(x+2.5, y+1.25), (x+3.3, y+1.25), (x+4.4, y+1.9), (x+3.5, y+1.9)]
            else:
                ring = [(x+.95, y+1.2), (x+1.35, y+1.15), (x+2.4, y+1.75), (x+2.0, y+1.8)]
            ring = self.tilt(ring)
            if self.fits(ring):
                self.m.quad(*[self.at(p, -DEEP+.05) for p in ring], warm("5d6262"))

    def border(self):
        """Folded edge of the veil, including its smooth lower lip."""
        poly = self.poly
        for (a, b) in zip(poly, poly[1:]+poly[:1]):
            low = a[1] < 10 and b[1] < 10
            dx, dy = b[0]-a[0], b[1]-a[1]
            k = hypot(dx, dy)
            t = .34 if low else .2
            nx, ny = -dy/k*t, dx/k*t
            f = [a, b, (b[0]+nx, b[1]+ny), (a[0]+nx, a[1]+ny)]
            self.m.quad(*[self.wall.pt(*p, .015) for p in f], VEIL)
            if low and max(a[1], b[1]) > .1:
                # Underside of the lifted edge and the veil's inner face.
                self.m.quad(self.wall.pt(*a, -1.1), self.wall.pt(*b, -1.1),
                            self.wall.pt(*b, .015), self.wall.pt(*a, .015), VEIL)
                inner = [a, b, (b[0], 8.6), (a[0], 8.6)]
                self.flat(inner, SCOOP, -1.1, flip=True)


def lobby(m):
    # Full-height glass set back under the lifted corners. Only the entry
    # rooms on Grand Avenue glow at night.
    x, y, top = W-3.1, D-3.1, 8.6
    ring = rectangle(0, 0, 2*x, 2*y)
    m.prism(ring, 0, top, LOBBY, cap=False)
    outer = rectangle(0, 0, 2*W-2.2, 2*D-2.2)
    for i in range(4):
        j = (i+1) % 4
        if i:
            m.quad((*ring[i], top), (*ring[j], top), (*outer[j], top), (*outer[i], top), SOFFIT)
    # The Grand Avenue ceiling stops either side of the oculus.
    (l, f), (r, _), (g, h), (k, _) = ring[0], ring[1], outer[0], outer[1]
    for p, q, u, v in ((l, -14, -14, g), (6, r, k, 6)):
        m.quad((p, f, top), (q, f, top), (u, h, top), (v, h, top), SOFFIT)
    for k, face in enumerate(m.walls(ring)):
        n = 18
        for i in range(n):
            s = (i+.5)*face.length/n
            # The Hope Street side backs onto a plain service wall.
            if k == 2:
                continue
            corner = i in (0, 1, 3, 14, 16, 17) if k == 0 else i in (0, 2) if k == 1 else i in (15, 17)
            if corner:
                face.panel(s, .25, face.length/n-.5, 3.1, warm("8a857a"), .05)
            if m.detail:
                face.box(s+face.length/n/2, 0, .1, .16, top, metal("6f7678"), .02, top=False)
        if k == 2:
            face.panel(face.length/2, 0, face.length, top, "b9b7b1", .06)
        elif m.detail:
            face.box(face.length/2, 3.45, face.length, .18, .16, metal("6f7678"), .04)
    # Entry portals at the two Grand Avenue corners. Blank header, no lettering.
    front = m.wall(ring[0], ring[1])
    for s in (3.2, front.length-3.2):
        front.box(s, 0, 4.7, .5, 3.7, metal("50575a"), .12)
        for i in range(4):
            front.panel(s+(i-1.5)*1.08, .1, .92, 2.6, warm("a59c88") if i in (1, 2) else LOBBY, .4)


def skylights(m):
    """North-facing monitors in diagonal rows, broken by drainage joints."""
    bands = [(-27.7, -22.7), (-22.1, -10.5), (-9.9, 1.8), (2.4, 14.0), (14.6, 26.4)]
    west, east, step, broad = -27.6, 27.1, 3.04, 1.95
    for low, high in bands:
        h = high-low
        for i in range(-2, 24):
            # Each strip leans one metre west for every metre north.
            x = west-1.2+i*step - (low % step)
            lo, hi = low, high

            def lane(y):
                return x-(y-low)
            limit = east
            if low < -10 and low > -23 or low == -9.9:
                # Service pit beside 2nd Street.
                if min(high, -1.2) > max(low, -15.4):
                    limit = 22.3 if low == -9.9 else east
            # Trim to the skylight field along the strip.
            lo = max(low, low+(x+broad-limit))
            hi = min(high, low+(x-west))
            if low == -22.1 and lane(-15.2)+broad > 22.3:
                hi = min(hi, -15.4)
            if hi-lo < 1.1:
                continue
            a, b = lane(lo), lane(hi)
            base = ROOF+.02
            p = [(a, lo), (a+broad, lo), (b+broad, hi), (b, hi)]
            q = [(a+.85, lo), (a+broad, lo), (b+broad, hi), (b+.85, hi)]
            m.quad((*p[1], base), (*p[2], base), (*q[2], CROWN), (*q[1], CROWN), glass("71848b"))
            m.quad((*q[0], CROWN), (*q[1], CROWN), (*q[2], CROWN), (*q[3], CROWN), VEIL)
            m.quad((*p[3], base), (*p[0], base), (*q[0], CROWN), (*q[3], CROWN), SCOOP)
            m.quad((*p[0], base), (*p[1], base), (*q[1], CROWN), (*q[0], CROWN), VEIL)
            m.quad((*p[2], base), (*p[3], base), (*q[3], CROWN), (*q[2], CROWN), VEIL)
            if m.detail:
                # One divider for each skylight on the glazed side.
                n = round((hi-lo)/step)
                for k in range(1, n):
                    y = lo+(hi-lo)*k/n
                    c = lane(y)+broad+.03
                    m.quad((c+.1, y-.1, base), (c-.1, y+.1, base),
                           (c-.1, y+.1, CROWN), (c+.1, y-.1, CROWN), VEIL)


def roof(m):
    outer = rectangle(0, 0, 2*W-.02, 2*D-.02)
    inner = rectangle(0, 0, 2*W-1.7, 2*D-1.7)
    m.cap(inner, ROOF, DECK)
    m.cap(outer, RIM, VEIL, [inner[::-1]])
    m.sides(inner[::-1], ROOF, inner[::-1], RIM, SCOOP)
    skylights(m)
    # Low equipment in the pit beside 2nd Street.
    for y, w in ((-12.6, 1.5), (-8.4, 2.1), (-4.2, 1.5)):
        m.box(24.8, y, ROOF, 1.9, w, .75, metal("9ea3a3"), bottom=False)
    if m.detail:
        for y in (-22.4, -10.2, 2.1, 14.3):
            m.box(0, y, ROOF, 54.5, .22, .1, SHADE, bottom=False)


def build(m):
    corner = rectangle(0, 0, 2*W, 2*D)
    for i, (outline, way, banded) in enumerate([
            (GRAND, 1, False), (SECOND, 1, True), (HOPE, -1, False), (PLAZA, -1, True)]):
        Skin(m, corner[i], corner[(i+1) % 4], outline, way, banded, eye=i == 0).build()
    lobby(m)
    roof(m)
    m.cap(rectangle(0, 0, 2*W+1.6, 2*D+1.6), .04, "c6c2b9")
    # A low, even wash along the street and plaza sides, and in the oculus.
    for x in (-21, -7, 7, 21):
        m.light(x, -D-6, 3, 15, "ffd9a6")
    for y in (-20, -5, 10):
        m.light(W+6, y, 3, 14, "ffd9a6")
        m.light(-W-6, y, 3, 14, "ffd9a6")
    m.light(-W+24, -D-1, 9.4, 6.5, "ffe3b8")
