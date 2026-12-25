"""55 Stockton Street (National Center). Local measurements in metres. See source.json.

+X runs along O'Farrell toward Stockton, +Y toward O'Farrell. The curved
corner is a drum centred on C. Every street bay is drawn on a Run, a flat or
faceted strip of facade with s along the wall and o outward from the pier face.
"""
from math import cos, sin, pi, radians, hypot
from art import glass, metal, standing_seam, warm, window

PLACE = dict(name="55 Stockton Street", at=[-122.4067058, 37.7863577], angle=9.39,
             group="building", view=[2, 0, 19, 18.35, 57, 222], detail=60,
             replace=[[[21.4, -16.95], [21.55, 7.4], [20.95, 10.7], [19.35, 13.45], [16.25, 16.0],
                       [12.6, 16.95], [10.2, 17.1], [-21.1, 17.1], [-21.1, -16.3]]])

W, S, E, N = -21.2, -17.0, 21.2, 16.9     # outer faces
C, R = (11.7, 7.1), 9.1                   # corner drum
E7, N7 = 16.25, 11.65                     # setback walls of level seven
T6, T7 = 30.1, 34.7                       # terraces
INSET = .75                               # depth of the glass behind the piers

STONE, SHADE, PARTY = "eae1cf", "d8cdb9", "ddd4c4"
GRANITE, FRAME = "74402f", "f1ecdf"
PANE = glass("3d5263")
LIT = ("ffd9a0", "ffcf90", "ffe2b4")


class Run:
    """A flat wall from a to b, or an arc about C, divided into equal bays."""
    def __init__(self, m, bays, a=None, b=None, arc=None):
        self.m, self.bays = m, bays
        if arc:
            t0, t1 = map(radians, arc)
            self.n = bays*4
            self.at = lambda i, o: (C[0]+(R+o)*cos(t0+(t1-t0)*i/self.n),
                                    C[1]+(R+o)*sin(t0+(t1-t0)*i/self.n))
            self.length = R*(t1-t0)
        else:
            self.n = 1
            self.length = hypot(b[0]-a[0], b[1]-a[1])
            ux, uy = (b[0]-a[0])/self.length, (b[1]-a[1])/self.length
            self.at = lambda i, o: (a[0]+ux*self.length*i+uy*o, a[1]+uy*self.length*i-ux*o)
        self.w = self.length/bays

    def pt(self, s, z, o):
        k = s/self.length*self.n
        i = min(self.n-1, max(0, int(k+1e-9)))
        p, q = self.at(i, o), self.at(i+1, o)
        return p[0]+(q[0]-p[0])*(k-i), p[1]+(q[1]-p[1])*(k-i), z

    def cuts(self, s0, s1):
        step = self.length/self.n
        return [s0]+[i*step for i in range(1, self.n) if s0+.01 < i*step < s1-.01]+[s1]

    def face(self, s0, s1, z0, z1, o, tint):
        c = self.cuts(s0, s1)
        for a, b in zip(c, c[1:]):
            self.m.quad(self.pt(a, z0, o), self.pt(b, z0, o), self.pt(b, z1, o), self.pt(a, z1, o), tint)

    def slab(self, s0, s1, z0, z1, back, o, tint, ends=True, top=True, under=True):
        m, p = self.m, self.pt
        self.face(s0, s1, z0, z1, o, tint)
        c = self.cuts(s0, s1)
        for a, b in zip(c, c[1:]):
            if top:
                m.quad(p(a, z1, o), p(b, z1, o), p(b, z1, back), p(a, z1, back), tint)
            if under:
                m.quad(p(a, z0, back), p(b, z0, back), p(b, z0, o), p(a, z0, o), tint)
        if ends:
            m.quad(p(s0, z0, back), p(s0, z0, o), p(s0, z1, o), p(s0, z1, back), tint)
            m.quad(p(s1, z0, o), p(s1, z0, back), p(s1, z1, back), p(s1, z1, o), tint)

    def arch(self, mid, w, spring, rise, top, back, o, tint):
        """Stone over an elliptical head, with the curved soffit behind it."""
        n = 12 if self.m.detail else 4
        c = [(mid-w/2*cos(pi*i/n), spring+rise*sin(pi*i/n)) for i in range(n+1)]
        for (a, h), (b, k) in zip(c, c[1:]):
            p = self.pt
            self.m.quad(p(a, h, o), p(b, k, o), p(b, top, o), p(a, top, o), tint)
            self.m.quad(p(a, h, back), p(b, k, back), p(b, k, o), p(a, h, o), SHADE)


def occupied(seed, bay, row):
    return (bay*7+row*5+seed*3+bay*row) % 11 in (0, 4)


def lamp(seed, bay, row):
    return window(LIT[(bay+row*2+seed) % 3])


def base(r, seed, drum=False):
    m, w = r.m, r.w
    for i in range(r.bays+1):
        s = i*w
        a, b = max(0, s-.55), min(r.length, s+.55)
        r.slab(max(0, s-.95), min(r.length, s+.95), -3, 9.3 if not drum else 11.2, -INSET, -.32,
               GRANITE, top=not drum, under=False)
        r.slab(a, b, -3, 3.7, -.32, .02, GRANITE, top=False, under=False)
        r.slab(a, b, 3.7, 11.3, -.32, .14, STONE, top=False)
        if m.detail:
            r.slab(max(0, s-.42), min(r.length, s+.42), 8.7, 11.3, .14, .3, STONE, top=False)
            r.slab(max(0, s-.6), min(r.length, s+.6), 11.2, 12.62, 0, .62, STONE)
            if .7 < s < r.length-.7:
                for q, tint, o in ((.4, SHADE, .65), (.2, "8b7e6d", .68)):
                    ring = [r.pt(s+q*cos(pi*k/4), 11.93+q*sin(pi*k/4), o) for k in range(8)]
                    for k in range(1, 7):
                        m.tri(ring[0], ring[k], ring[k+1], tint)
    for i in range(r.bays):
        mid = (i+.5)*w
        a, b = mid-w/2+.95, mid+w/2-.95
        r.slab(a, b, 5.1, 6.6, -INSET, -.5, GRANITE, ends=False)
        if drum:
            r.slab(a, b, 10.7, 11.3, -INSET, -.4, GRANITE, ends=False, top=False)
        else:
            r.arch(mid, w-1.1, 9.35, 1.6, 11.3, -INSET, -.02, STONE)
        # Shop floor, then the tall second storey. A few rooms are in use.
        if (i+seed) % 3 == 0:
            r.face(a+.1, b-.1, .7, 3.5, -INSET+.05, warm("ffd7a0"))
        if occupied(seed, i, 1):
            r.face(a+.1, mid-.05, 6.8, 8.7, -INSET+.05, lamp(seed, i, 1))
        if m.detail:
            for z in (3.65, 6.6, 8.75):
                r.slab(a, b, z, z+.2, -INSET, -INSET+.18, FRAME, ends=False)
            for s in (a+.05, mid-.75, mid+.75, b-.05):
                r.face(s-.06, s+.06, .1, 5.1, -INSET+.1, FRAME)
                r.face(s-.06, s+.06, 6.6, 10.75, -INSET+.1, FRAME)
    r.slab(0, r.length, 11.3, 12.3, -INSET, .4, STONE, ends=True)


def piers(r, z0, z1, wide, step):
    """Bay piers. Their shallow side strips stop at step, below any arch."""
    for i in range(r.bays+1):
        s = i*r.w
        r.slab(max(0, s-wide/2), min(r.length, s+wide/2), z0, z1, -INSET, 0, STONE, top=False, under=False)
        if r.m.detail:
            r.slab(max(0, s-wide/2-.33), min(r.length, s+wide/2+.33), z0, step, -INSET, -.3, STONE, under=False)


FLOORS = ((12.3, 16.5), (17.3, 20.4), (21.2, 24.3), (25.1, 29.0))   # openings


def wing(r, seed):
    m, w = r.m, r.w
    base(r, seed)
    piers(r, 12.3, T6, .95, 27.45)
    for (_, z), (y, _) in zip(FLOORS, FLOORS[1:]):
        r.slab(0, r.length, z, y, -INSET, -.36, STONE, ends=False)
        if m.detail:
            for i in range(r.bays):
                r.slab(i*w+.5, (i+1)*w-.5, y-.28, y, -.36, -.08, STONE)
    for i in range(r.bays):
        mid = (i+.5)*w
        r.arch(mid, w-.95, 27.35, 1.72, 30.2, -INSET, 0, STONE)
        for row, (z, y) in enumerate(FLOORS):
            z = 14.6 if row == 0 else z
            y = 27.2 if row == 3 else y
            if m.detail:
                for s in (-.72, .72):
                    r.slab(mid+s-.17, mid+s+.17, z, y, -INSET, -.42, STONE, top=False, under=False)
                r.slab(mid-1.5, mid+1.5, z-.05 if row else 14.35, z+.12 if row else 14.6,
                       -INSET, -.45, STONE, ends=False)
                r.face(mid-.55, mid+.55, z+.85, z+.93, -INSET+.09, FRAME)
            if occupied(seed, i, row+2):
                r.face(mid-.5, mid+.5, z+.15, y-.1, -INSET+.05, lamp(seed, i, row))
                if (i+row) % 2:
                    r.face(mid+.94, mid+1.42, z+.15, y-.1, -INSET+.05, lamp(seed, i, row))
        if m.detail:
            r.slab(mid-1.5, mid+1.5, 27.2, 27.42, -INSET, -.45, STONE, ends=False)
            for s in (-.62, .62):
                r.face(mid+s-.08, mid+s+.08, 27.42, 28.95, -INSET+.1, FRAME)
    r.slab(0, r.length, 30.2, 30.5, -.45, .14, STONE)


def panes(r, i, z, y, o=-INSET+.1):
    """The curved windows are four lights wide with a low rail."""
    mid, half = (i+.5)*r.w, r.w/2-.88
    for k in range(-1, 2):
        r.face(mid+k*half/2-.055, mid+k*half/2+.055, z, y, o, FRAME)
    r.face(mid-half, mid+half, z+.72, z+.82, o+.01, FRAME)


def drum(m):
    low = Run(m, 3, arc=(0, 90))
    base(low, 2, True)
    piers(low, 12.3, T6, 1.1, T6)
    w = low.w
    for (_, z), (y, _) in zip(FLOORS, FLOORS[1:]+((30.75, 0),)):
        z = min(z, 29.75)
        low.slab(0, low.length, z, y, -INSET, -.36, STONE, ends=False)
        if m.detail and y < 30:
            for i in range(3):
                low.slab(i*w+.4, (i+1)*w-.4, y-.34, y, -.36, .2, STONE)
    for i in range(3):
        for row, (z, y) in enumerate(FLOORS):
            if m.detail:
                panes(low, i, z, y)
            if (i, row) in ((0, 1), (2, 2), (1, 3)):
                low.face((i+.5)*w+.08, (i+.5)*w+w/2-.95, z+.9, y-.1, -INSET+.05, lamp(1, i, row))
    # A raised lunette marks the entrance bay on the corner.
    n = 10 if m.detail else 4
    mid, half = 1.5*w, w/2-.45
    top = [(mid-half*cos(pi*k/n), 12.3+1.45*sin(pi*k/n)) for k in range(n+1)]
    for (a, h), (b, k) in zip(top, top[1:]):
        m.quad(low.pt(a, 12.3, .3), low.pt(b, 12.3, .3), low.pt(b, k, .3), low.pt(a, h, .3), STONE)
        m.quad(low.pt(a, h, .3), low.pt(b, k, .3), low.pt(b, k, -INSET), low.pt(a, h, -INSET), STONE)

    # Level seven is a rotunda standing clear of the lower wings.
    high = Run(m, 7, arc=(-60, 150))
    piers(high, T6, T7, 1.05, 32.75)
    for i in range(7):
        mid = (i+.5)*w
        high.arch(mid, w-1.05, 32.7, 1.4, 34.75, -INSET, 0, STONE)
        if m.detail:
            panes(high, i, 30.75 if 1 < i < 5 else T6, 34.0)
        if i in (1, 4):
            high.face(mid-1.3, mid-.1, 31.7, 33.4, -INSET+.05, lamp(2, i, 5))
    high.slab(0, high.length, 34.75, 35.05, -.5, .12, STONE)


def setback(r, seed):
    """The recessed wall behind the sixth floor terrace."""
    m, w = r.m, r.w
    for i in range(r.bays+1):
        s = i*w
        r.slab(max(0, s-.45), min(r.length, s+.45), T6, 34.75, -.4, 0, STONE, top=False, under=False)
    for i in range(r.bays):
        mid = (i+.5)*w
        r.arch(mid, w-.9, 32.6, 1.35, 34.75, -.4, 0, STONE)
        if occupied(seed, i, 3):
            r.face(mid-w/2+.6, mid-.1, 30.4, 32.4, -.35, lamp(seed, i, 6))
        if m.detail:
            for s in (-w/4+.1, 0, w/4-.1):
                r.face(mid+s-.06, mid+s+.06, T6, 33.95, -.32, FRAME)
            r.face(mid-w/2+.45, mid+w/2-.45, 32.5, 32.64, -.31, FRAME)
    r.slab(0, r.length, 34.75, 35.05, -.45, .1, STONE)


def arc(r, a, b, n):
    return [(C[0]+r*cos(radians(a+(b-a)*i/n)), C[1]+r*sin(radians(a+(b-a)*i/n))) for i in range(n+1)]


def strip(m, path, z, top, tint):
    for a, b in zip(path, path[1:]):
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)


def roof(m):
    seam, deck = standing_seam("96918a"), "e9e7e1"
    ridge = metal("6f6c68")
    e, n, w, z0, z1 = 11.75, 7.2, W, 36.9, 42.8      # eaves
    a, b, c = 2.1, -2.2, -12.2                       # crown edges, east, north, west
    le, lw, zl = 7.0, -16.7, 39.83                   # lower tier at the south hips
    hip = -12.2
    m.quad((e, S, z0), (e, n, z0), (a, b, z1), (le, hip, zl), seam)
    m.tri((le, hip, zl), (a, b, z1), (a, S, z1), seam)
    m.tri((le, hip, zl), (a, S, z1), (le, S, zl), seam)
    m.quad((e, n, z0), (w, n, z0), (c, b, z1), (a, b, z1), seam)
    m.quad((w, n, z0), (w, S, z0), (lw, hip, zl), (c, b, z1), seam)
    m.tri((c, b, z1), (lw, hip, zl), (c, S, z1), seam)
    m.tri((lw, hip, zl), (lw, S, zl), (c, S, z1), seam)
    m.tri((le, S, z0), (e, S, z0), (le, hip, zl), seam)
    m.tri((w, S, z0), (lw, S, z0), (lw, hip, zl), seam)
    # Party wall gable and the short cheeks beside the hips.
    m.quad((w, S, -3), (E, S, -3), (E, S, T6), (w, S, T6), PARTY)
    m.quad((w, S, T6), (E7, S, T6), (E7, S, T7), (w, S, T7), PARTY)
    m.quad((w, S, T7), (e, S, T7), (e, S, z0), (w, S, z0), PARTY)
    m.quad((lw, S, z0), (le, S, z0), (le, S, zl), (lw, S, zl), PARTY)
    m.quad((lw, S, zl), (le, S, zl), (a, S, z1), (c, S, z1), PARTY)
    m.tri((le, S, z0), (le, hip, zl), (le, S, zl), PARTY)
    m.tri((lw, hip, zl), (lw, S, z0), (lw, S, zl), PARTY)
    # Crown deck around the equipment well.
    x0, x1, y0, y1 = -11.4, 1.0, -9.8, -3.4
    well = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.cap([(c, S), (a, S), (a, b), (c, b)], z1, deck, [well[::-1]])
    strip(m, well[::-1]+[well[-1]], 39, z1, "c9c7c1")
    m.cap(well, 39, "aaa9a5")
    fan = metal("c4c8c9")
    m.box(-8.4, -5.3, 39, 3.4, 2.6, 1.9, fan)
    m.box(-4.2, -5.3, 39, 3.4, 2.6, 1.9, fan)
    m.box(-.7, -5.6, 39, 2.3, 3.2, 2.5, metal("8f9598"))
    if m.detail:
        for x in (-9.2, -7.6, -5, -3.4):
            m.column(x, -5.3, 40.9, .6, .25, metal("5d6468"), 10)
        m.box(-7, -8.5, 39, 5, 1.1, 1.5, metal("9fa5a6"))
        # Ridge caps and the seam where the two roof tiers meet.
        for p, q in (((e, n, z0), (a, b, z1)), ((w, n, z0), (c, b, z1)),
                     ((le, hip, zl), (le, 2.55, zl)), ((lw, hip, zl), (lw, 2.5, zl)),
                     ((le, 2.55, zl), (lw, 2.5, zl)), ((e, S, z0), (le, hip, zl)), ((w, S, z0), (lw, hip, zl))):
            m.beam(p, q, .09, ridge, 4)
    # Penthouse walls below the eaves, set in from the edge.
    for r, seed in ((Run(m, 5, (e-.55, S), (e-.55, 2.4)), 3), (Run(m, 8, (6.9, n-.55), (w, n-.55)), 5)):
        r.face(0, r.length, T7, z0, 0, PANE)
        for i in range(r.bays+1):
            s = i*r.w
            r.slab(max(0, s-.3), min(r.length, s+.3), T7, z0, 0, .12, STONE, top=False, under=False)
        for i in range(r.bays):
            if occupied(seed, i, 2):
                r.face((i+.2)*r.w, (i+.55)*r.w, T7+.3, z0-.3, .05, lamp(seed, i, 7))
        r.slab(0, r.length, z0-.2, z0+.03, -.1, .6, ridge, top=False)
    # Corner lantern: a glazed ring under a conical roof and flagpole.
    hub = arc(4.7, -75, 165, 16)
    strip(m, hub, T7, 37.05, PANE)
    sides = 24 if m.detail else 16
    m.column(*C, 36.9, 5.25, .2, ridge, sides, cap=False)
    m.column(*C, 37.1, 5.25, 3.35, seam, sides, upper=0)
    for i in range(0, 17, 2):
        x, y = hub[i]
        m.column(x, y, T7, .2, 2.3, STONE, 6 if m.detail else 4, cap=False)
    m.column(*C, 40.2, .28, .55, ridge, 8)
    m.column(*C, 40.7, .09, 5.4, metal("e4e4e0"), 6, upper=.05)


def build(m):
    # Glass shell behind both street walls, one plane for every opening.
    g = INSET
    shell = [(E-g, S), (E-g, C[1])]+arc(R-g, 0, 90, 12)+[(C[0], N-g), (W, N-g)]
    strip(m, shell, -3, T6, PANE)
    m.quad((W, N, -3), (W, N7, -3), (W, N7, T6+.4), (W, N, T6+.4), PARTY)
    m.quad((W, N7, -3), (W, S, -3), (W, S, T7), (W, N7, T7), PARTY)
    m.quad((W, 7.2, T7), (W, S, T7), (W, S, 36.9), (W, 7.2, 36.9), PARTY)
    for y in (1.2, -3.4, -8):                         # west roof bays
        m.box(W+.75, y, T7, 1.4, 2.4, 2.75, STONE)
        m.quad((W-.05, y+.85, 35.1), (W-.05, y-.85, 35.1), (W-.05, y-.85, 36.9), (W-.05, y+.85, 36.9), PANE)

    wing(Run(m, 5, (E, S), (E, C[1])), 1)
    wing(Run(m, 7, (C[0], N), (W, N)), 4)

    top = [(E7-.4, S), (E7-.4, -.8)]+arc(R-g, -60, 150, 28)+[(3.8, N7-.4), (W, N7-.4)]
    strip(m, top, T6, T7, PANE)
    floor = "cbc5b9"
    m.cap([(W, S), (E-.4, S), (E-.4, C[1])]+arc(R-.4, 0, 90, 12)+[(C[0], N-.4), (W, N-.4)], T6, floor)
    m.cap([(W, S), (E7-.2, S), (E7-.2, -.8)]+arc(R-.4, -60, 150, 28)+[(3.8, N7-.2), (W, N7-.2)], T7, floor)
    drum(m)
    setback(Run(m, 3, (E7, S), (E7, -.8)), 2)
    setback(Run(m, 5, (3.8, N7), (W, N7)), 6)
    roof(m)
    if m.detail:
        rail = "8c8f8f"
        for path, z in (([(E-.2, S), (E-.2, -.9)], 30.5), ([(3.7, N-.2), (W+.2, N-.2)], 30.5),
                        (arc(R-.25, -60, 150, 28), 35.05)):
            for a, b in zip(path, path[1:]):
                for h in (.45, .85):
                    m.wire((*a, z+h), (*b, z+h), .025, rail)
            step = path if len(path) > 2 else [
                (path[0][0]+(path[1][0]-path[0][0])*k/8, path[0][1]+(path[1][1]-path[0][1])*k/8) for k in range(9)]
            for p in step[::2] if len(path) > 2 else step:
                m.wire((*p, z), (*p, z+.85), .03, rail)
