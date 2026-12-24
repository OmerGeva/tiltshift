"""St Regis Museum Tower. Local measurements in metres. See source.json.

One precast shaft with two folded corners and two glazed notches, a sloped
glass crown, the older Williams Building on the corner and a low museum base.
Local +X points away from Third Street, +Y towards Mission Street.
"""
from math import ceil, hypot
from art import glass, metal, warm, leaf, edges

PLACE = {'name': 'St Regis Museum Tower',
 'at': [-122.40138851, 37.78629749],
 'angle': 45.063,
 'group': 'building',
 'order': 73,
 'view': [0, 0, 70.0, 17.32, 50, 72],
 'detail': 54,
 'replace': [[[-6.06, 23.62], [-6.03, 24.65], [-31.44, 24.9], [-30.04, -19.22], [-6.19, -21.09],
              [-0.02, -19.71], [0.1, -24.9], [25.3, -22.7], [25.26, -17.3], [31.44, -17.19],
              [31.44, 23.29]]]}

FLOOR, FIRST = 3.07, 24.4      # storey pitch and one measured slab line
BAY = 2.46
FOLD = 74                      # the corners start to fold here
HOMES = FIRST + 17 * FLOOR     # wider windows and balconies above the hotel

STONE, PIER, SILL = 'd2c2aa', 'e2d9ca', 'ebe4d8'
PANE = glass('567f80')
BLIND = glass('8fbdb2')
TEAL = glass('7fb5b0')
ROOM = warm('6d7f78')
SLAB = 'b9cfca'
ROOF, DECK = 'b5b2aa', 'c4bcae'


def noise(*key):
    """A repeatable value in 0..1 for choosing occupied rooms."""
    n = 17
    for k in key:
        n = (n * 7919 + int(k) * 104729 + 13) % 1000003
        n = n * n % 1000003
    return n / 1000003


class Face:
    """A wall seen from outside, left a to right b. A cut follows a fold."""

    def __init__(self, m, a, b, base, tops, left=0, right=0, key=0):
        self.m, self.a, self.base, self.tops = m, a, base, tops
        self.L = hypot(b[0] - a[0], b[1] - a[1])
        self.d = ((b[0] - a[0]) / self.L, (b[1] - a[1]) / self.L)
        self.left, self.right, self.key = left, right, key

    def p(self, s, z, out=0.0):
        dx, dy = self.d
        return (self.a[0] + s * dx + out * dy, self.a[1] + s * dy - out * dx, z)

    def lo(self, z): return self.left * max(0, z - FOLD)
    def hi(self, z): return self.L - self.right * max(0, z - FOLD)
    def top(self, s): return self.tops[0] + (self.tops[1] - self.tops[0]) * s / self.L

    def strip(self, z, top, out, paint, ledge=False):
        l0, r0, l1, r1 = self.lo(z), self.hi(z), self.lo(top), self.hi(top)
        p, m = self.p, self.m
        m.quad(p(l0, z, out), p(r0, z, out), p(r1, top, out), p(l1, top, out), paint)
        if ledge:
            m.quad(p(l1, top, out), p(r1, top, out), p(r1, top), p(l1, top), paint)

    def pier(self, s, w, z, top, out, paint):
        p, m = self.p, self.m
        l, r = s - w / 2, s + w / 2
        m.quad(p(l, z, out), p(r, z, out), p(r, top, out), p(l, top, out), paint)
        if m.detail:
            m.quad(p(l, z), p(l, z, out), p(l, top, out), p(l, top), paint)
            m.quad(p(r, z, out), p(r, z), p(r, top), p(r, top, out), paint)

    def ceiling(self, s):
        """Where a vertical line meets the fold or the parapet."""
        z = self.top(s)
        if self.left: z = min(z, FOLD + s / self.left)
        if self.right: z = min(z, FOLD + (self.L - s) / self.right)
        return z

    def precast(self):
        m, p = self.m, self.p
        cl = cr = 0
        shape = [(0, self.base), (self.L, self.base)]
        if self.right:
            cr = self.right * (self.tops[1] - FOLD)
            shape += [(self.L, FOLD), (self.L - cr, self.tops[1])]
        else:
            shape += [(self.L, self.tops[1])]
        if self.left:
            cl = self.left * (self.tops[0] - FOLD)
            shape += [(cl, self.tops[0]), (0, FOLD)]
            shape = shape[1:] + shape[:1]
        else:
            shape += [(0, self.tops[0])]
        for q, r in zip(shape[1:], shape[2:]):
            m.tri(p(*shape[0]), p(*q), p(*r), PANE)

        n = max(1, round(self.L / BAY))
        w = self.L / n
        for i in range(n + 1):
            s = min(max(i * w, .3), self.L - .3)
            end = self.ceiling(s)
            m_z = min(end, HOMES)
            self.pier(s, .92 if 0 < i < n else .6, self.base, m_z, .34, PIER)
            if end > HOMES + 1:
                self.pier(s, .56 if 0 < i < n else .6, HOMES, end, .34, PIER)
        low = min(self.tops)
        for k in range(ceil((self.base - FIRST) / FLOOR), 36):
            z = FIRST + k * FLOOR
            if z > low - 2.2:
                break
            hotel = z < HOMES - .1
            self.strip(z - .45 if hotel else z - .32, z + (.85 if hotel else .62), .24, STONE, m.detail)
            if m.detail:
                self.strip(z - .12, z + .2, .3, SILL)
            a, b = z + (.85 if hotel else .62), z + FLOOR - (.45 if hotel else .32)
            half = w / 2 - (.46 if hotel else .28)
            if z + FLOOR > low - 2.2:
                continue
            for i in range(n):
                s = (i + .5) * w
                if s - half < self.lo(b) or s + half > self.hi(b):
                    continue
                pick = noise(self.key, k + 9, i)
                tint = ROOM if pick < .15 else BLIND if pick > .74 and m.detail else None
                if tint:
                    m.quad(p(s - half, a, .06), p(s + half, a, .06), p(s + half, b, .06), p(s - half, b, .06), tint)
                if m.detail and not hotel:
                    m.quad(p(s - .07, a, .13), p(s + .07, a, .13), p(s + .07, b, .13), p(s - .07, b, .13), PIER)
        # Sloped coping, with its inner side facing the roof terrace.
        e0, e1 = cl, self.L - cr
        t0, t1 = self.tops
        m.quad(p(e0, t0 - 1.1, .38), p(e1, t1 - 1.1, .38), p(e1, t1, .38), p(e0, t0, .38), SILL)
        m.quad(p(e0, t0, .38), p(e1, t1, .38), p(e1, t1, -.5), p(e0, t0, -.5), SILL)
        m.quad(p(e1, 125.5, -.5), p(e0, 125.5, -.5), p(e0, t0, -.5), p(e1, t1, -.5), STONE)


def fold(m, one, two, top, key):
    """The tilted triangle between two walls that part above FOLD."""
    def ends(z):
        return one.p(one.hi(z), z), two.p(two.lo(z), z)
    q, r = ends(top)
    foot = one.p(one.L, FOLD)
    m.tri(foot, r, q, PANE)
    width = hypot(r[0] - q[0], r[1] - q[1])
    dx, dy = (r[0] - q[0]) / width, (r[1] - q[1]) / width
    rate = width / (top - FOLD)

    def at(s, z, out):
        a = ends(z)[0]
        return (a[0] + s * dx + out * dy, a[1] + s * dy - out * dx, z)

    def bar(s, z, w, out, paint, end=top):
        m.quad(at(s, z, out), at(s + w, z, out), at(s + w, end, out), at(s, end, out), paint)
    for i in range(1, 4):
        s = i * width / 4
        bar(s - .28, FOLD + (s + .28) / rate, .56, .34, PIER)
    # Pale lines along both creases.
    m.quad(at(0, FOLD, .36), at(.4, FOLD, .36), at(.4, top, .36), at(0, top, .36), PIER)
    m.quad(at(-.4, FOLD, .36), at(0, FOLD, .36), at(width, top, .36), at(width - .4, top, .36), PIER)
    k = ceil((FOLD - FIRST) / FLOOR)
    while FIRST + k * FLOOR < top - 2.2:
        z = FIRST + k * FLOOR
        a, b = z - .32, z + .62
        wa, wb = rate * max(0, a - FOLD), rate * max(0, b - FOLD)
        a = max(a, FOLD)
        m.quad(at(0, a, .24), at(wa, a, .24), at(wb, b, .24), at(0, b, .24), STONE)
        if m.detail:
            m.quad(at(0, b, .24), at(wb, b, .24), at(wb, b, 0), at(0, b, 0), STONE)
            m.quad(at(0, z - .12, .3), at(wa, z - .12, .3), at(wa, z + .2, .3), at(0, z + .2, .3), SILL)
        if noise(key, k) < .3 and wb > width / 4:
            m.quad(at(.45, b, .06), at(width / 4 - .28, b, .06),
                   at(width / 4 - .28, b + 2.1, .06), at(.45, b + 2.1, .06), ROOM)
        k += 1
    m.quad(at(0, top - 1.1, .38), at(width, top - 1.1, .38), at(width, top, .38), at(0, top, .38), SILL)
    m.quad(at(0, top, .38), at(width, top, .38), at(width, top, -.5), at(0, top, -.5), SILL)
    m.quad(at(width, 125.5, -.5), at(0, 125.5, -.5), at(0, top, -.5), at(width, top, -.5), STONE)


def notch(m, path, base, top, key):
    """Stepped glass between the stone walls, with a slab edge at each floor."""
    for j, (a, b) in enumerate(zip(path, path[1:])):
        f = Face(m, a, b, base, (top, top))
        f.strip(base, top, 0, TEAL)
        for k in range(ceil((base - FIRST) / FLOOR), 35):
            z = FIRST + k * FLOOR
            if m.detail:
                f.strip(z - .2, z + .2, .12, SLAB)
            if noise(key, j, k + 9) < .16:
                m.quad(f.p(.25, z + .4, .06), f.p(f.L - .25, z + .4, .06),
                       f.p(f.L - .25, z + 2.7, .06), f.p(.25, z + 2.7, .06), ROOM)


def tower(m):
    nw = Face(m, (20, 20.8), (-7, 20.8), 13, (133.5, 135), right=.141, key=1)
    sw = Face(m, (-7, 20.8), (-7, -14), 13, (135, 131.9), left=.082, key=2)
    se = Face(m, (-.6, -24.2), (24.1, -24.2), -3, (129.2, 130.9), right=.146, key=3)
    ne = Face(m, (24.1, -24.2), (24.1, 13.3), 13, (130.9, 133.2), left=.0855, key=4)
    for f in (nw, sw, se, ne,
              Face(m, (-.6, -19.2), (-.6, -24.2), 0, (129.2, 129.2), key=5),
              Face(m, (20, 17), (20, 20.8), 13, (133.5, 133.5), key=6)):
        f.precast()
    fold(m, nw, sw, 135, 7)
    fold(m, se, ne, 130.9, 8)
    notch(m, [(-7, -14), (-4, -14), (-4, -16.6), (-.6, -16.6), (-.6, -19.2)], 0, 131.6, 9)
    notch(m, [(24.1, 13.3), (22, 13.3), (22, 17), (20, 17)], 13, 133, 10)

    # Terraces step around the crown. The one away from Mission is lowest.
    m.cap([(-.6, -24.2), (15.8, -24.2), (24.1, -19.3), (24.1, -16.3), (-.6, -16.3)], 125.5, DECK)
    m.cap([(-7, -14), (-4, -14), (-4, 16.8), (22, 16.8), (22, 17), (20, 17), (20, 20.8),
           (1.6, 20.8), (-7, 15.8)], 131, DECK)
    m.cap([(22, -16.3), (24.1, -16.3), (24.1, 13.3), (22, 13.3)], 129.5, DECK)
    m.quad((-.6, -16.3, 125.5), (22, -16.3, 125.5), (22, -16.3, 130), (-.6, -16.3, 130), TEAL)

    # Glass penthouse, then the mechanical screen with its twisting top edge.
    pent = [(-4, -16.3), (22, -16.3), (22, 16.8), (-4, 16.8)]
    m.sides(pent, 129, pent, 140, TEAL)
    inner = [(-3.6, -15.9), (21.6, -15.9), (21.6, 16.4), (-3.6, 16.4)]
    m.sides(inner[::-1], 138, inner[::-1], 140, glass('86b7b4'))
    m.cap(inner, 138, ROOF)
    for a, b in edges(pent):
        f = Face(m, a, b, 129, (140, 140))
        f.strip(139.75, 140, .1, SLAB)
        f.strip(136.9, 137.3, .1, SLAB)
        m.quad(f.p(0, 140, .1), f.p(f.L, 140, .1), f.p(f.L - .4, 140, -.4), f.p(.4, 140, -.4), SLAB)
        if m.detail:
            f.strip(133.6, 133.9, .1, SLAB)
            n = round(f.L / 2.46)
            for i in range(n + 1):
                f.pier(min(max(i * f.L / n, .1), f.L - .1), .14, 129, 140, .16, SLAB)
    screen = [(-1.3, -13, 146.3), (18.6, -13, 143.4), (18.6, 13.5, 146.3), (-1.3, 13.5, 143.4)]
    veil = glass('bdd6d3')
    for a, b in edges(screen):
        f = Face(m, a[:2], b[:2], 138, (a[2], b[2]))
        n = 8
        p, L = f.p, f.L
        m.quad(p(0, 138), p(L, 138), p(L, b[2]), p(0, a[2]), veil)
        m.quad(p(L, 138, -.25), p(0, 138, -.25), p(0, a[2], -.25), p(L, b[2], -.25), veil)
        m.quad(p(0, a[2] - .3, .1), p(L, b[2] - .3, .1), p(L, b[2], .1), p(0, a[2], .1), SLAB)
        m.quad(p(0, a[2], .1), p(L, b[2], .1), p(L, b[2], -.35), p(0, a[2], -.35), SLAB)
        if m.detail:
            for i in range(n + 1):
                s = min(max(i * L / n, .1), L - .1)
                f.pier(s, .16, 138, f.top(s) - .1, .12, SLAB)
            for t in (1 / 3, 2 / 3):
                m.quad(p(0, 138 + (a[2] - 138) * t, .08), p(L, 138 + (b[2] - 138) * t, .08),
                       p(L, 138.15 + (b[2] - 138) * t, .08), p(0, 138.15 + (a[2] - 138) * t, .08), SLAB)
    plant = '8f989a'
    m.box(5.2, 9, 138, 8, 3.4, 3.2, plant, bottom=False)
    m.box(3.4, 3.2, 138, 7, 6, 3.9, 'a5aaa8', bottom=False)
    if m.detail:
        m.box(10.6, 1.2, 138, 3.2, 10.5, 2.8, plant, bottom=False)
        m.box(9, -7.8, 138, 9.5, 3, 3, plant, bottom=False)
        m.box(1.4, -6, 138, 2.8, 9, 2.5, 'a5aaa8', bottom=False)
        for i in range(3):
            m.column(6.2 + i * 2.8, -7.8, 141, 1, .5, '586569', 10)
        for x, y, w, d, h in ((15.5, -19.8, 3, 2.4, 1.9), (19.6, -18.6, 3, 2, 2.1), (4, -22.6, 5, 1, 1)):
            m.box(x, y, 125.5, w, d, h, leaf('6f8f5b'), bottom=False)

        # Balconies rise beside each glass notch.
        for k in range(17, 35):
            z = FIRST + k * FLOOR
            m.box(-8.35, -11.2, z - .25, 2.2, 3.3, .3, PIER)
            m.box(-9.4, -11.2, z + .05, .08, 3.3, 1, SLAB, bottom=False)
            if k > 28:
                m.box(25.35, 11.5, z - .25, 2.1, 3.3, .3, PIER)
                m.box(26.35, 11.5, z + .05, .08, 3.3, 1, SLAB, bottom=False)


def williams(m):
    """The eight-storey corner block, with its deep cornice and roof terrace."""
    ochre, trim, dark = 'b08d68', 'c8a985', '6b594a'
    w, e, s, n = -31.1, -7.05, 5.7, 24.2
    ring = [(w, s), (e, s), (e, n), (w, n)]
    m.sides(ring, -3, ring, 33.9, ochre)
    m.cap(ring, 33.2, DECK)
    inside = [(w + .6, s + .6), (e - .3, s + .6), (e - .3, n - .6), (w + .6, n - .6)]
    m.sides(inside[::-1], 33.2, inside[::-1], 33.9, trim)
    m.cap(ring, 33.9, trim, [inside[::-1]])
    m.quad((w, s - .06, 14), (e, s - .06, 14), (e, s - .06, 33.9), (w, s - .06, 33.9), 'd9cfba')
    m.box(-19, 15.6, 33.2, 13.8, 5, 2.7, 'd8d8d2', bottom=False)
    for key, a, b in ((11, (e, n), (w, n)), (12, (w, n), (w, s))):
        f = Face(m, a, b, 0, (33.9, 33.9))
        end = f.L + (.9 if key == 11 else 0)
        start = -.9 if key == 12 else 0
        for z, top, out, c in ((31.6, 32.5, .5, dark), (32.5, 33.9, .9, dark), (25.9, 26.5, .3, trim), (4.6, 5.3, .3, trim)):
            q0, q1 = max(start, -out), min(end, f.L + (out if key == 11 else 0))
            m.quad(f.p(q0, z, out), f.p(q1, z, out), f.p(q1, top, out), f.p(q0, top, out), c)
            m.quad(f.p(q0, top, out), f.p(q1, top, out), f.p(q1, top), f.p(q0, top), c)
        bays = 8 if key == 11 else 6
        step = f.L / bays
        for i in range(bays):
            c = (i + .5) * step
            m.quad(f.p(c - 1.15, .5, .06), f.p(c + 1.15, .5, .06), f.p(c + 1.15, 4.2, .06), f.p(c - 1.15, 4.2, .06), PANE)
            for k in range(7):
                z = 6.1 + k * 3.72
                h = 2.2 if k < 5 else 2.5
                if k == 6:
                    z += .1
                on = noise(key, k, i) < .17
                if on or m.detail:
                    m.quad(f.p(c - .85, z, .06), f.p(c + .85, z, .06), f.p(c + .85, z + h, .06), f.p(c - .85, z + h, .06),
                           ROOM if on else glass('47595d'))
                if m.detail:
                    m.quad(f.p(c - .06, z, .1), f.p(c + .06, z, .1), f.p(c + .06, z + h, .1), f.p(c - .06, z + h, .1), trim)
                    m.quad(f.p(c - 1.05, z - .3, .16), f.p(c + 1.05, z - .3, .16), f.p(c + 1.05, z, .16), f.p(c - 1.05, z, .16), trim)
            if m.detail and i:
                f.pier(i * step, .5, 5.3, 31.6, .2, trim)


def base(m):
    """Museum front on Mission, the low hall on Third and the lane side."""
    lime, white = 'd9ceb4', 'e9e8e2'
    # Museum and the low strip beside the shaft.
    shell = [(-7, 14), (-7, 23.4), (31.3, 23.2), (31.3, -17.1), (24.1, -17.1), (24.1, 14)]
    m.sides(shell[::-1], -3, shell[::-1], 19.3, lime)
    m.cap(shell[::-1], 18.6, ROOF)
    f = Face(m, (31.3, 23.2), (-7, 23.4), 0, (19.3, 19.3))
    m.quad(f.p(0, 19.3), f.p(f.L, 19.3), f.p(f.L, 19.3, -.6), f.p(0, 19.3, -.6), lime)
    m.quad(f.p(f.L, 18.6, -.6), f.p(0, 18.6, -.6), f.p(0, 19.3, -.6), f.p(f.L, 19.3, -.6), lime)
    a, b = 18.2, 36.6
    m.quad(f.p(a, .4, .06), f.p(b, .4, .06), f.p(b, 15.6, .06), f.p(a, 15.6, .06), glass('5d7f86'))
    for i, k in ((1, 1), (4, 2), (5, 0), (2, 3), (6, 3)):
        s = a + i * (b - a) / 8
        m.quad(f.p(s + .1, 1 + k * 3.6, .1), f.p(s + 2.2, 1 + k * 3.6, .1),
               f.p(s + 2.2, 4 + k * 3.6, .1), f.p(s + .1, 4 + k * 3.6, .1), ROOM)
    m.quad(f.p(2, .3, .06), f.p(12, .3, .06), f.p(12, 4.2, .06), f.p(2, 4.2, .06), '6d706c')
    # Thin orange canopy over the museum entrance.
    c, d = f.p(14, 0, .7), f.p(33, 0, .7)
    m.box((c[0] + d[0]) / 2, (c[1] + d[1]) / 2, 4.8, 19, 1.4, .35, 'd9773f')
    if m.detail:
        for i in range(9):
            f.pier(a + i * (b - a) / 8, .14, .4, 15.6, .18, 'dfe2df')
        for k in range(1, 6):
            z = .4 + k * 2.55
            m.quad(f.p(a, z, .14), f.p(b, z, .14), f.p(b, z + .12, .14), f.p(a, z + .12, .14), 'dfe2df')
        for x, y, w, d, h in ((27.6, 7, 3, 5, 1.2), (27.9, -6, 2.6, 4, 1.4), (27.6, 18.5, 3.4, 3, 1)):
            m.box(x, y, 18.6, w, d, h, '9ea3a1', bottom=False)

    # Hall on Third Street, with a shallow white gable measured by lidar.
    w, e = -30.6, -11
    low = [(w, -16), (e, -16), (e, 5.7), (w, 5.7)]
    m.sides(low, -3, low, 17.2, lime)
    m.cap(low, 16.6, white)
    for y0, z0, y1, z1 in ((-16, 17.2, -6, 20), (-6, 20, 4, 17.2)):
        m.quad((w, y0, z0), (e, y0, z0), (e, y1, z1), (w, y1, z1), white)
    m.tri((w, 4, 17.2), (w, -16, 17.2), (w, -6, 20), white)
    m.tri((e, -16, 17.2), (e, 4, 17.2), (e, -6, 20), white)
    lane = [(-30, -19.4), (-6.2, -21), (-.6, -19.7), (-.6, -14), (-7, -14), (-7, 5.7), (-11, 5.7), (-11, -16), (-30.1, -16)]
    m.sides(lane, -3, lane, 13.6, 'cbbfa8')
    m.cap(lane, 13.6, ROOF)
    f = Face(m, (w, 5.7), (w, -16), 0, (17.2, 17.2))
    for i in range(6):
        s = 1.9 + i * 3.6
        m.quad(f.p(s - 1.35, .5, .08), f.p(s + 1.35, .5, .08), f.p(s + 1.35, 5, .08), f.p(s - 1.35, 5, .08),
               ROOM if i in (2, 3) else PANE)
        if m.detail:
            m.quad(f.p(s - 1.35, 7.4, .08), f.p(s + 1.35, 7.4, .08), f.p(s + 1.35, 14, .08), f.p(s - 1.35, 14, .08), PANE)
    m.box(-31.2, -5.1, 5.3, 1.6, 9, .3, metal('9c9a92'))


def build(m):
    tower(m)
    williams(m)
    base(m)
