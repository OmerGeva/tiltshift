"""Millennium Tower, 301 Mission Street. Local measurements in metres. See source.json.

+X faces Mission Street, +Y Fremont Street, -Y the atrium and mid-rise. The
tower repeats itself after half a turn, so one half is drawn twice.
"""
from math import hypot
from art import edges, glass, metal, silvered, window

PLACE = {'name': 'Millennium Tower',
 'at': [-122.39617431, 37.79041474],
 'angle': 134.944,
 'group': 'building',
 'order': 52,
 'view': [0, 0, 86.7, 17.1, 54, -103],
 'detail': 54,
 'replace': [[[22.89, -14.78], [23.91, 13.34], [13.61, 13.22], [11.86, 16.51], [-23.91, 16.51],
              [-23.88, -14.77], [-10.0, -14.67], [-8.62, -16.51], [11.66, -16.49], [12.71, -14.66]],
             [[-22.9, -29.1], [11.8, -29.2], [11.7, -19.3], [-22.9, -19.6]],
             [[-20.2, -66.9], [23.7, -66.9], [23.9, -41.1], [-18.5, -41.7], [-21.2, -41.9]]]}

# Half of the outline, counterclockwise from the east corner to the west one.
HALF = [(-21.1, -12.9), (-10.6, -12.9), (-10.6, -11.9), (-9.8, -11.9), (-8.9, -14.6),
        (11.4, -14.6), (12.3, -11.9), (13.1, -11.9), (13.1, -12.9), (22.5, -12.9),
        (22.5, -1.6), (23.8, -1.6)]
BASE, STOREY = 8.4, 3.09
PEAK, TIP, HEEL = 196.05, 193.4, 186.7
TERRACE, BAY = 180.8, 184.3

GLASS = silvered('5f8dab')
BANDED = silvered('6c9ab4')
SLOT = silvered('9cc0cf')
LINE = '88a5b5'
WHITE = 'e3e8e8'
STONE = 'd3d0c8'
DARK = glass('3b4c58')
ROOM = window('82b2d6')


def turn(p):
    return (2.7 - p[0], 2.3 - p[1], *p[2:])


def noise(*key):
    n = 17
    for k in key:
        n = (n * 1103 + int(k) * 7919 + 12345) % 1000003
    return (n * 7907 % 1000003) / 1000003


def grow(ring, d):
    """Offset a counterclockwise ring outward, with square corners."""
    out = []
    for i, (x, y) in enumerate(ring):
        (a, b), (c, e) = ring[i - 1], ring[(i + 1) % len(ring)]
        l, r = hypot(x - a, y - b), hypot(c - x, e - y)
        ux, uy, vx, vy = (y - b) / l, (a - x) / l, (e - y) / r, (x - c) / r
        k = d / (1 + ux * vx + uy * vy)
        out.append((x + (ux + vx) * k, y + (uy + vy) * k))
    return out


class Face:
    """One flat facade whose top may slope from end to end."""

    def __init__(self, m, a, b, top, end=None):
        self.m, self.a, self.top, self.end = m, a, top, top if end is None else end
        self.length = hypot(b[0] - a[0], b[1] - a[1])
        self.u = ((b[0] - a[0]) / self.length, (b[1] - a[1]) / self.length)

    def pt(self, s, z, out=0.):
        x, y = self.u
        return (self.a[0] + s * x + out * y, self.a[1] + s * y - out * x, z)

    def height(self, s):
        return self.top + (self.end - self.top) * s / self.length

    def patch(self, s, t, z, h, paint, out):
        self.m.quad(self.pt(s, z, out), self.pt(t, z, out), self.pt(t, z + h, out), self.pt(s, z + h, out), paint)

    def shell(self, z, paint):
        n = self.length
        self.m.quad(self.pt(0, z), self.pt(n, z), self.pt(n, self.end), self.pt(0, self.top), paint)

    def storeys(self, z, step, h, paint, out):
        """Floor lines stop where they meet a sloping roof edge."""
        while z + h < max(self.top, self.end) - .3:
            s, t = 0, self.length
            if z + h > min(self.top, self.end):
                cut = self.length * (z + h - self.top) / (self.end - self.top)
                s, t = (cut, t) if self.end > self.top else (s, cut)
            if t - s > .4:
                self.patch(s, t, z, h, paint, out)
            z += step

    def rooms(self, z, step, share, seed, out):
        """The same few occupied rooms at both levels of detail."""
        n = max(1, round(self.length / 2.5))
        w = self.length / n
        level = 0
        while z + step < min(self.top, self.end) - 1:
            for i in range(n):
                # Neighbouring bays often belong to one apartment.
                home = noise(seed, level, i // 2, 3) < share * (.3 + 1.4 * noise(seed, level // 4, 91))
                if home and noise(seed, level, i, 7) < .72:
                    self.patch(i * w + .22, (i + 1) * w - .22, z + .8, step - 1.25, ROOM, out)
            z += step
            level += 1

    def fins(self, low, high):
        """Vertical blades between two sloping lines, each given as end heights."""
        n = round(self.length / 1.2)
        lo = lambda t: low[0] + (low[1] - low[0]) * t
        hi = lambda t: high[0] + (high[1] - high[0]) * t
        if not self.m.detail:
            q = self.length
            self.m.quad(self.pt(0, lo(0), .06), self.pt(q, lo(1), .06),
                        self.pt(q, hi(1), .06), self.pt(0, hi(0), .06), silvered('a5bfca'))
            return
        for i in range(n):
            t = (i + .5) / n
            s = t * self.length
            a, b, z, top = s - .15, s + .15, lo(t), hi(t)
            p = [self.pt(a, z), self.pt(a, z, .55), self.pt(b, z, .55), self.pt(b, z)]
            q = [(x, y, top) for x, y, _ in p]
            for j in range(3):
                self.m.quad(p[j], p[j + 1], q[j + 1], q[j], WHITE)
            self.m.quad(*q, WHITE)


def half(m, side):
    """East or west half of the shaft and its folded glass crown."""
    place = turn if side else (lambda p: p)
    ring = [place(p) for p in HALF + [turn(HALF[0])]]
    tops = [(PEAK, TIP), BAY, BAY, BAY, (188.5, 185.3), BAY, BAY, TERRACE,
            TERRACE, TERRACE, HEEL, (HEEL, PEAK)]
    faces = []
    for i, top in enumerate(tops):
        face = Face(m, ring[i], ring[i + 1], *(top if isinstance(top, tuple) else (top,)))
        faces.append(face)
        kind = 'band' if i in (8, 9) else 'plain' if i in (0, 4, 11) else 'slot'
        face.shell(BASE - .2, dict(band=BANDED, plain=GLASS, slot=SLOT)[kind])
        if m.detail:
            if kind == 'band':
                face.storeys(BASE + STOREY, STOREY, .62, WHITE, .16)
            elif kind == 'plain':
                face.storeys(BASE + STOREY, STOREY, .2, LINE, .09)
            elif face.length > .9:
                face.storeys(BASE + STOREY, STOREY, .22, WHITE, .05)
        if kind != 'slot':
            face.rooms(BASE, STOREY, .17, i + 20 * side, .11 if not m.detail else .045)

    # The blades climb round the shaft in one continuous diagonal.
    faces[11].fins((158, 101), (HEEL - 2, PEAK - 2))
    faces[0].fins((95, 62), (PEAK - 2, TIP - 2))
    faces[4].fins((54, 14), (184, 116))

    # A tilted glass triangle over each half, above a lower bay and terrace.
    roof, deck = metal('a9bcc6'), 'd0cec6'
    heel, tip, peak = (23.8, -1.6), (-10.6, -12.9), (23.8, 15.2)
    knee, root = (18.7, -3.27), (-9.6, -12.57)
    up = lambda p, z: place((*p, z))
    m.tri(up(tip, TIP), up(heel, HEEL), up(peak, PEAK), roof)
    at = lambda p: HEEL + (TIP - HEEL) * (heel[0] - p[0]) / (heel[0] - tip[0])
    m.quad(up(tip, BAY), up(knee, BAY), up(knee, at(knee)), up(tip, TIP), GLASS)
    m.quad(up(knee, TERRACE - .5), up(heel, TERRACE - .5), up(heel, HEEL), up(knee, at(knee)), GLASS)
    m.quad(up(peak, 184.4), up(tip, 184.4), up(tip, TIP), up(peak, PEAK), metal('8fa4af'))
    m.cap([place(p) for p in (root, HALF[4], HALF[5], HALF[6], knee)], BAY, deck)
    m.cap([place(p) for p in (HALF[6], HALF[7], HALF[8], HALF[9], (22.5, -2.03), knee)], TERRACE - .5, deck)
    m.quad(up(HALF[6], TERRACE - .5), up(knee, TERRACE - .5), up(knee, 185.4), up(HALF[6], 185.3), BANDED)
    # Inner faces of the parapets, seen from above.
    m.quad(up(HALF[5], BAY), up(HALF[4], BAY), up(HALF[4], 188.5), up(HALF[5], 185.3), metal('b9c6cb'))
    m.quad(up(tip, 184.4), up(HALF[0], 184.4), up(HALF[0], PEAK), up(tip, TIP), metal('8fa4af'))
    if m.detail:
        # Bright copings trace the folds.
        for a, b in (((*tip, TIP), (*peak, PEAK)), ((*tip, TIP), (*heel, HEEL)), ((*heel, HEEL), (*peak, PEAK)),
                     ((*HALF[0], PEAK), (*tip, TIP)), ((*HALF[4], 188.5), (*HALF[5], 185.3)),
                     ((*HALF[6], 185.3), (*knee, 185.4)), ((*HALF[8], TERRACE), (*HALF[9], TERRACE)),
                     ((*HALF[9], TERRACE), (*HALF[10], TERRACE))):
            m.beam(place(a), place(b), .17, WHITE, 4)
        for i in range(1, 6):
            # Panel joints run up the slope to the ridge.
            t = i / 6
            a = tuple(p + (q - p) * t for p, q in zip((*tip, TIP + .06), (*heel, HEEL + .06)))
            b = tuple(p + (q - p) * t for p, q in zip((*tip, TIP + .06), (*peak, PEAK + .06)))
            m.wire(place(a), place(b), .05, '7f949f')


def crown(m):
    """Plant between the two ridges. Dark wells lie at either end."""
    west = turn(HALF[1])
    m.cap([HALF[0], HALF[1], turn(HALF[0]), west], 184.4, '69757b')
    a, b, c, d = HALF[0], HALF[1], turn(HALF[0]), west

    def cross(t, k):
        return tuple(p + (q - p) * k for p, q in zip(
            tuple(p + (q - p) * t for p, q in zip(a, d)), tuple(p + (q - p) * t for p, q in zip(b, c))))
    plan = [cross(.31, .06), cross(.31, .94), cross(.69, .94), cross(.69, .06)]
    m.prism(plan, 184.4, 191.2, metal('9ba3a3'), cap='b4b5af')
    if m.detail:
        for t in (.42, .58):
            m.column(*cross(t, .5), 191.2, 1.5, .9, metal('78868d'), 10)
        for t in (.2, .8):
            m.column(*cross(t, .5), 184.4, 1.7, 2.2, metal('8c999e'), 10)
        # Window-washing arm, folded along the trench.
        m.beam((*cross(.36, .5), 194.2), (*cross(.64, .5), 194.2), .4, 'c9cbc6', 4)
        m.beam((*cross(.5, .5), 191.2), (*cross(.5, .5), 194.2), .55, 'c9cbc6', 6)


def street(m):
    """Glazed shopfronts below a pale stone course."""
    ring = HALF + [turn(p) for p in HALF]
    m.sides(ring, -3, ring, 5.2, DARK)
    band = grow(ring, .3)
    m.sides(band, 5.2, band, BASE, STONE)
    m.cap(band, BASE, STONE, [ring[::-1]])
    m.cap(ring[::-1], 5.2, STONE)
    # Shallow drive canopy on the south-east side.
    m.box(-23.1, 1.6, 4.4, 4.1, 26, .6, '737c80')
    for n, (a, b) in enumerate(edges(ring)):
        face = Face(m, a, b, 5.2)
        if face.length < 5:
            continue
        bays = round(face.length / 3.6)
        w = face.length / bays
        for i in range(bays):
            if noise(n, i, 5) < .4:
                face.patch(i * w + .5, (i + 1) * w - .5, .7, 2.9, ROOM, .06)
        if m.detail:
            for i in range(bays + 1):
                s = min(max(i * w, .35), face.length - .35)
                face.patch(s - .35, s + .35, -3, 8.2, '8a8d8c', .18)
            face.patch(0, face.length, 3.9, .22, 'aeb6b8', .12)


def garden(m):
    """Two-storey atrium with roof planting, linking tower and mid-rise."""
    deck = [(-21, -39.6), (22.8, -39.6), (19.6, -12.95), (-21, -12.95)]
    m.prism(deck, -3, 8.6, '9ca5a7', cap='c9c8be')
    rim = [(-22.9, -31), (21.6, -31), (20.4, -20.6), (-22.9, -20.6)]
    tops = [12.7, 10.6, 10.6, 12.7]
    for i in range(4):
        j = (i + 1) % 4
        m.quad((*rim[i], 0), (*rim[j], 0), (*rim[j], tops[j]), (*rim[i], tops[i]), SLOT)
    m.quad(*[(*p, z) for p, z in zip(rim, tops)], silvered('a3b7bd'))
    for (x, y, w, d) in ((-10, -37.7, 17, 1.6), (9, -37.7, 16, 1.6), (-13, -34, 8, 1.8), (12, -34, 8, 1.8)):
        m.box(x, y, 8.6, w, d, 1.1, '6f9a5a', bottom=False)
    for x in (-15.5, -10, -4.5, 1, 6.5, 12):
        m.tree(x, -17.7, 8.6, 5.2)
    for x, z in ((21.6, 10.6), (-22.9, 12.7)):
        a, b = ((21.6, -31), (20.4, -20.6)) if x > 0 else ((-22.9, -20.6), (-22.9, -31))
        face = Face(m, a, b, z)
        for i in range(4):
            if i != 2:
                face.patch(i * 2.6 + .3, i * 2.6 + 2.2, .8, 3.2, ROOM, .06)
        if m.detail:
            for i in range(5):
                face.patch(min(i * 2.6, 10.2), min(i * 2.6, 10.2) + .2, 0, z, WHITE, .1)
            face.patch(0, face.length, 5.2, .3, WHITE, .1)
    if m.detail:
        for i in range(1, 12):
            t = i / 12
            z = 12.75 - 2.1 * t
            m.wire((-22.9 + 44.5 * t, -31, z), (-22.9 + 43.3 * t, -20.6, z), .09, WHITE)


def midrise(m):
    """Eleven storeys facing Beale Street, with a sloping glass shoulder."""
    x0, x1, y0, y1 = -19.8, 23.8, -67, -39.6
    top, sill = 46, 36
    plan = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.sides(plan, -3, plan, 5.2, DARK)
    for i, (a, b) in enumerate(edges(plan)):
        face = Face(m, a, b, sill if i == 0 else top)
        n = face.length
        if i in (1, 3):
            # Side walls follow the slope of the shoulder.
            s, t = (1.8, n) if i == 1 else (0, n - 1.8)
            m.quad(face.pt(0, 5.2), face.pt(n, 5.2), face.pt(n, sill), face.pt(0, sill), BANDED)
            m.quad(face.pt(0, sill), face.pt(n, sill), face.pt(t, top), face.pt(s, top), BANDED)
        else:
            face.shell(5.2, BANDED)
        face.patch(0, n, 5.2, 2.4, STONE, .2)
        trimmed = Face(m, a, b, sill)
        trimmed.rooms(7.6, 3.6, .2, 60 + i, .11 if not m.detail else .045)
        if m.detail:
            trimmed.storeys(7.6 + 3.6, 3.6, .7, WHITE, .16)
            for z in (36.4, 40, 43.6):
                if i:
                    s, t = {1: (1.9, n), 2: (0, n), 3: (0, n - 1.9)}[i]
                    face.patch(s, t, z, .7, WHITE, .16)
                else:
                    y = y0 + 1.8 * (z - sill) / (top - sill) - .16
                    m.quad((x0, y, z), (x1, y, z), (x1, y + .126, z + .7), (x0, y + .126, z + .7), WHITE)
            bays = round(n / 4.4)
            for j in range(bays + 1):
                s = min(max(j * n / bays, .35), n - .35)
                face.patch(s - .35, s + .35, -3, 8.2, '8a8d8c', .18)
    m.quad((x0, y0, sill), (x1, y0, sill), (x1, y0 + 1.8, top), (x0, y0 + 1.8, top), SLOT)
    # A deep plant court is open to the sky between the parapets.
    outer = [(x0, y0 + 1.8), (x1, y0 + 1.8), (x1, y1), (x0, y1)]
    inner = [(x0 + 2.6, -62.2), (x1 - 2.6, -62.2), (x1 - 2.6, -54.8), (x0 + 2.6, -54.8)]
    rim = grow(outer, -.6)
    m.cap(outer, top, WHITE, [rim[::-1]])
    m.sides(rim[::-1], 43.8, rim[::-1], top, 'b9c0c0')
    m.cap(rim, 43.8, 'cfcdc5', [inner[::-1]])
    m.sides(inner[::-1], 39.6, inner[::-1], 43.8, '9aa3a5')
    m.cap(inner, 39.6, '7b8588')
    for x, w in ((-9.5, 9.6), (2.7, 8), (14.6, 8)):
        m.box(x, -58.5, 39.6, w, 4.6, 5, metal('a3aaa9'), bottom=False)
    m.box(4.6, -51.5, 43.8, 10.4, 6, 1.9, 'bfc1bc', bottom=False)


def build(m):
    street(m)
    half(m, 0)
    half(m, 1)
    crown(m)
    garden(m)
    midrise(m)
