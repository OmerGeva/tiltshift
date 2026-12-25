"""Philadelphia City Hall on Penn Square: a hollow square of marble ranges
under slate mansards, eight pavilions and the tower that carries William Penn.

The plan is symmetrical about the Broad Street axis. X runs along Market
Street, Y along Broad Street. Heights start at the pavement.
"""
from math import cos, pi, sin, tau
from art import (ashlar, circle, edges, glass, metal, rectangle, setts,
                 shingle, warm, washed)

# Cornice line of the east half, counterclockwise from the south door.
HALF = [
    (7.2, -75.4), (7.2, -73.9), (13.8, -73.9), (13.8, -69.1), (30.2, -69.1), (30.2, -66.7),
    (49.8, -66.7), (49.8, -69.4), (51.4, -69.4), (51.4, -71.2), (63.4, -71.2), (63.4, -69.4),
    (65.3, -69.4), (65.3, -67), (67.5, -67), (67.5, -55), (65.3, -55), (65.3, -52.4),
    (63.1, -52.4), (63.1, -33.2), (65.5, -33.2), (65.5, -17.3), (70.4, -17.3), (70.4, -10.7),
    (71.9, -10.7), (71.9, 4), (70.4, 4), (70.4, 10.6), (65.5, 10.6), (65.5, 26.6),
    (63.1, 26.6), (63.1, 45.7), (65.3, 45.7), (65.3, 48.3), (67.5, 48.3), (67.5, 60.3),
    (65.3, 60.3), (65.3, 62.6), (63.4, 62.6), (63.4, 64.6), (51.4, 64.6), (51.4, 62.6),
    (49.8, 62.6), (49.8, 60.35), (30.2, 60.35), (30.2, 66.5), (13.7, 66.5), (13.7, 72.6),
    (7.2, 72.6), (7.2, 74.1),
]
OUTER = HALF + [(-x, y) for x, y in reversed(HALF)]
# The courtyard, clockwise. Its south arm narrows to the Broad Street passage.
COURT_HALF = [(6, -35.7), (6, -21.7), (26, -21.7), (26, -23.6), (33.3, -23.6), (33.3, 35.6)]
COURT = [(-x, y) for x, y in COURT_HALF] + COURT_HALF[::-1]
WELLS = [[(k*35.2-9.6, -48), (k*35.2-9.6, -34.2), (k*35.2+9.6, -34.2), (k*35.2+9.6, -48)] for k in (-1, 1)]
TOWER = (-.2, 34.1)
# Distance to the flank of each middle pavilion, its half width and shift.
MIDDLE = [((0, -1), 73.9, 13.8, 0), ((1, 0), 70.4, 13.95, -3.35),
          ((0, 1), 72.6, 13.7, 0), ((-1, 0), 70.4, 13.95, 3.35)]
APRON = [(8.4, -76.4), (14.8, -75), (31.2, -70.2), (50, -70.4), (50.4, -72.2), (64.4, -72.2),
         (66.3, -70.4), (68.5, -68), (68.5, -54), (66.5, -51), (66.5, -18.3), (71.4, -18.3),
         (72.9, -11.7), (72.9, 5), (71.4, 11.6), (66.5, 11.6), (66.5, 45), (68.5, 47.3),
         (68.5, 61.3), (66.3, 63.6), (64.4, 65.6), (50.4, 65.6), (48.8, 62.6), (31.2, 67.5),
         (14.7, 67.5), (14.7, 73.6), (8.2, 75.1)]

PLACE = dict(name="Philadelphia City Hall", at=[-75.1635906, 39.9524164], angle=-9.35,
             group="attraction", view=[0, 0, 60, 17.15, 60, 150], detail=84,
             replace=[OUTER],
             lot=dict(ground=APRON + [(-x, y) for x, y in reversed(APRON)], surface="plaza"))

MARBLE = ashlar("e4dccb")
PALE = "e6e1d4"
TRIM = "cbc4b4"
GRANITE = ashlar("aaa599")
SLATE = shingle("5b6771")
IRON = "b9b8ad"
DECK = "6b6a67"
GLASS = glass("3b444b")
DARK = "2d3237"
ROOM = warm("6f675a")
BRONZE = metal("5f7a6d")
LANTERN = metal("cfd5d6")
SOFT = "ffd49a"


def inset(ring, d):
    """Move every edge of a square-cornered ring to its left."""
    n, out = len(ring), []
    for i, (x, y) in enumerate(ring):
        (a, b), (c, e) = ring[i-1], ring[(i+1) % n]
        dx = -d*((y > b)-(y < b)) - d*((e > y)-(e < y))
        dy = d*((x > a)-(x < a)) + d*((c > x)-(c < x))
        out.append((x+dx, y+dy))
    return out


def ledge(m, ring, d, z, top, tint, under=False):
    """A projecting course with its upper surface, and a soffit where seen."""
    outer = inset(ring, -d)
    m.sides(outer, z, outer, top, tint)
    if not m.detail:
        return
    for (a, b), (c, e) in zip(edges(outer), edges(ring)):
        m.quad((*a, top), (*b, top), (*e, top), (*c, top), tint)
        if under:
            m.quad((*c, z), (*e, z), (*b, z), (*a, z), tint)


def roof(m, x0, y0, x1, y1, profile, tint, cap=DECK):
    """Stacked slopes over a rectangle. Profile rows are height and inset."""
    def ring(d):
        return [(x0+d, y0+d), (x1-d, y0+d), (x1-d, y1-d), (x0+d, y1-d)]
    for (z, d), (t, e) in zip(profile, profile[1:]):
        m.sides(ring(d), z, ring(e), t, tint)
    if cap:
        m.cap(ring(profile[-1][1]), profile[-1][0], cap)


def coping(m, x0, y0, x1, y1, d, z, top, tint=PALE):
    roof(m, x0, y0, x1, y1, [(z, d+.45), (z+.5, d), (top, d)], tint)


class Front:
    """A compass side of the building: s runs to the right-hand end, d is outward."""
    def __init__(self, m, out, x=0, y=0):
        self.m, self.o, self.x, self.y = m, out, x, y
        self.t = (-out[1], out[0])

    def xy(self, s, d):
        return (self.x+s*self.t[0]+d*self.o[0], self.y+s*self.t[1]+d*self.o[1])

    def rect(self, s0, s1, d0, d1):
        (a, b), (c, e) = self.xy(s0, d0), self.xy(s1, d1)
        return min(a, c), min(b, e), max(a, c), max(b, e)

    def block(self, s, d, z, w, depth, h, tint, top=None):
        w, depth = (w, depth) if self.o[1] else (depth, w)
        self.m.box(*self.xy(s, d), z, w, depth, h, tint, top=top, bottom=False)

    def wall(self, s0, s1, d):
        return self.m.wall(self.xy(s0, d), self.xy(s1, d))

    def gable(self, s, z, w, rise, d0, d1, tint, round_=False, field=None):
        """A pediment, with a triangular or segmental head."""
        m = self.m
        n = (8 if m.detail else 3) if round_ else 2
        head = [(s+w*(i/n-.5), z+rise*(sin(pi*i/n)**.8 if round_ else 1-abs(2*i/n-1))) for i in range(n+1)]
        for (a, p), (b, q) in zip(head, head[1:]):
            m.quad((*self.xy(a, d1), p), (*self.xy(b, d1), q), (*self.xy(b, d0), q), (*self.xy(a, d0), p), tint)
            m.tri((*self.xy(s, d1), z), (*self.xy(b, d1), q), (*self.xy(a, d1), p), tint)
        if field and m.detail:
            k = .68
            for (a, p), (b, q) in zip(head, head[1:]):
                m.tri((*self.xy(s, d1+.06), z+.35), (*self.xy(s+(b-s)*k, d1+.06), z+.35+(q-z)*k),
                      (*self.xy(s+(a-s)*k, d1+.06), z+.35+(p-z)*k), field)


def occupied(*key):
    """A stable, scattered choice of rooms still in use after dark."""
    n = 17
    for k in key:
        n = (n*31+int(k*7)+11) % 1009
    return n % 100 < 19


def pane(face, s, z, w, h, *key, arch=False):
    on = occupied(*key)
    if arch and face.model.detail:
        face.arch(s, z, w, h, ROOM if on else GLASS, .09, 6)
    elif on or face.model.detail:
        face.panel(s, z, w, h, ROOM if on else GLASS, .09)


def strip(face, s, z, w, depth, h, tint):
    """Three visible sides of a shallow pier."""
    m, a, b = face.model, s-w/2, s+w/2
    m.quad(face.pt(a, z, depth), face.pt(b, z, depth), face.pt(b, z+h, depth), face.pt(a, z+h, depth), tint)
    m.quad(face.pt(a, z), face.pt(a, z, depth), face.pt(a, z+h, depth), face.pt(a, z+h), tint)
    m.quad(face.pt(b, z, depth), face.pt(b, z), face.pt(b, z+h), face.pt(b, z+h, depth), tint)


STOREYS = [(1.7, 2.7), (7.4, 3.4), (12.1, 2.3), (17.7, 3.1), (21.9, 2.3)]


def bays(m, face, n, key, court=False):
    """Paired storeys of windows between flat pilasters."""
    step = face.length/n
    for i in range(n):
        s = step*(i+.5)
        if not m.detail:
            for z, h in ((7.4, 16.8),) if court else ((1.7, 2.7), (7.4, 7), (17.7, 6.5)):
                face.panel(s, z, 1.65, h, GLASS, .05)
        for f, (z, h) in enumerate(STOREYS):
            pane(face, s, z, 1.65, h, key, i, f)
        if m.detail and not court:
            for z, h in ((11, .9), (21, .7)):
                face.panel(s, z, 1.9, h, PALE, .12)
    if m.detail and not court:
        for i in range(n+1):
            s = min(max(i*step, .5), face.length-.5)
            for z, h in ((6.1, 9.2), (16.5, 8.6)):
                strip(face, s, z, .72, .3, h, PALE)


def dormers(m, front, s0, s1, d, n, key, tall=False):
    """Stone dormers along the cornice, with small iron ones above."""
    step = (s1-s0)/n
    for i in range(n):
        s = s0+(i+.5)*step
        face = front.wall(s-1, s+1, d-.85)
        if m.detail:
            front.block(s, d-1.45, 26.7, 2, 1.2, 4, PALE, top=False)
            front.gable(s, 30.7, 2.5, 1.05, d-2.3, d-.75, PALE, tall)
            z = 32.9 if tall else 32.1
            front.block(s, d-1.75, z, 1.15, 1.3, 1.7, DARK)
        pane_on = occupied(key, i, 8)
        face.panel(1, 27.4, 1.1, 2.7, ROOM if pane_on else GLASS, .07)


def ranges(m):
    wall, court = inset(OUTER, .6), inset(COURT, .45)
    holes = WELLS
    m.sides(wall, 5.8, wall, 26.1, MARBLE)
    m.sides(inset(wall, -.2), -1, inset(wall, -.2), 5.4, GRANITE)
    if m.detail:
        ledge(m, wall, .38, 5.4, 6.1, TRIM)
        ledge(m, wall, .25, 25.1, 26, TRIM)
        ledge(m, court, .3, 15.4, 16.3, PALE)
    if m.detail:
        ledge(m, wall, .5, 15.3, 16.5, PALE, True)
    m.sides(OUTER, 26, OUTER, 26.7, PALE)
    if m.detail:
        for (a, b), (c, e) in zip(edges(OUTER), edges(wall)):
            m.quad((*c, 26), (*e, 26), (*b, 26), (*a, 26), TRIM)
    m.cap(OUTER, 26.7, TRIM, [COURT]+holes)
    m.sides(court, -.5, court, 26, MARBLE)
    m.sides(COURT, 26, COURT, 26.7, PALE)
    for ring in holes:
        m.sides(ring, -.5, ring, 35.5, "a79b8b")
        m.cap(ring[::-1], .1, "77756f")

    # One continuous slate mansard. Pavilions break through it.
    x, s, n = 63.1, -66.7, 60.35
    roof(m, -x, s, x, n, [(26.7, .95), (34.3, 1.9)], SLATE, None)
    inner = [inset(COURT, -d) for d in (-.6, -1.6, -1.1)]
    m.sides(inner[0], 26.7, inner[1], 34.3, SLATE)
    roof(m, -x, s, x, n, [(34.3, 1.9), (34.8, 1.4), (36.1, 1.4)], PALE, None)
    m.sides(inner[1], 34.3, inner[2], 34.8, PALE)
    m.sides(inner[2], 34.8, inner[2], 35.8, PALE)
    m.cap([(-x+1.4, s+1.4), (x-1.4, s+1.4), (x-1.4, n-1.4), (-x+1.4, n-1.4)], 35.75, DECK, [inner[2]]+holes)

    # Curved mansards beside each middle pavilion.
    curve = [(26.7, 1), (31, 1.25), (35, 2), (37.7, 3)]
    for box in ((-30.2, 35.6, 30.2, 66.5), (-30.2, -69.1, 30.2, -51.5),
                (48.5, -33.2, 65.5, 26.6), (-65.5, -33.2, -48.5, 26.6)):
        roof(m, *box, curve, SLATE, None)
        coping(m, *box, 2.45, 37.7, 39.3)

    for i, (a, b) in enumerate(edges(wall)):
        face = m.wall(a, b)
        if face.length > 15:
            bays(m, face, 4 if face.length < 18 else 5, i)
        elif 5 < face.length < 8:
            bays(m, face, 1, i)
    for i, (a, b) in enumerate(edges(court)):
        face = m.wall(a, b)
        if face.length > 6.5:
            if face.length > 64:     # the tower stands in front of its middle
                for lo, hi in ((0, 20), (46.5, face.length)):
                    bays(m, m.wall(face.xy(lo), face.xy(hi)), 4, 60+i+lo, True)
            else:
                bays(m, face, max(1, round(face.length/4.6)), 60+i, True)
    for ring, k in zip(holes, (1, 2)):
        if not m.detail:
            break
        for i, (a, b) in enumerate(edges(ring)):
            face = m.wall(a, b)
            for j in range(3):
                for f, z in enumerate((14, 20, 26, 31)):
                    pane(face, face.length*(j+.5)/3, z, 1.3, 2.1, k, i, j, f)

    for out, d, half, shift in MIDDLE:
        f = Front(m, out)
        side = 66.5 if out == (0, 1) else 69.1 if out == (0, -1) else 65.5
        back = 60.35 if out == (0, 1) else 66.7 if out == (0, -1) else 63.1
        if out[1]:
            wide, far = (-30.2, 30.2), (-49.8, 49.8)
        else:
            k = out[0]
            wide = (-33.2, 26.6) if k > 0 else (-26.6, 33.2)
            far = (-52.4, 45.7) if k > 0 else (-45.7, 52.4)
        dormers(m, f, wide[0]+1.2, shift-half, side, 4, 90+d, True)
        dormers(m, f, shift+half, wide[1]-1.2, side, 4, 91+d, True)
        dormers(m, f, far[0], wide[0], back, 5, 92+d)
        dormers(m, f, wide[1], far[1], back, 5, 93+d)


def figure(m, x, y, z, h, tint, angle=0):
    """A small standing form, only a silhouette."""
    if not m.detail:
        m.lathe(x, y, [(h*.17, z), (h*.15, z+h*.78), (0, z+h)], tint, 4)
        return
    m.lathe(x, y, [(h*.15, z), (h*.1, z+h*.42), (h*.15, z+h*.74), (h*.045, z+h*.83),
                   (h*.08, z+h*.91), (0, z+h)], tint, 6)


def pole(m, x, y, z, top):
    m.column(x, y, z, .55, .9, IRON, 6, .2)
    m.wire((x, y, z+.8), (x, y, top), .1, metal("d8d8d2"))


def middle(m, out, d, half, shift):
    """A gate pavilion: portal, three orders, great dormer and flared lantern."""
    f = Front(m, out)
    lo, hi = shift-half, shift+half
    c = d-8.5
    box = f.rect(lo, hi, d-28 if out != (0, 1) else d-28.6, d)
    if not out[1]:
        inner = f.rect(lo, hi, 33.1, 46)
        roof(m, *inner, [(26.7, .8), (42.6, .8)], MARBLE, None)
        coping(m, *inner, .3, 42.6, 44.4)
        box = f.rect(lo, hi, 44.2, d)
        for s in (lo+2.1, hi-2.1):
            f.block(s, 33.1, 0, 4, 4, 45.6, MARBLE, top=PALE)
            m.column(*f.xy(s, 33.1), 45.6, 2.2, 3, SLATE, 4, 0, phase=pi/4)
    roof(m, *box, [(26.7, .9), (38.2, .9)], MARBLE, None)
    coping(m, *box, .3, 38.2, 39.3, TRIM)
    roof(m, *box, [(39.3, 1), (43, 1.4), (46, 2.4), (47.5, 3)], SLATE, None)
    coping(m, *box, 1.9, 47.3, 49.2)

    # Middle bay above the second cornice, then the tall dormer.
    f.block(shift, d-1, 26.7, 13.2, 4, 10.8, MARBLE)
    f.block(shift, d-.9, 37.3, 14.2, 4.6, .9, PALE)
    f.gable(shift, 38.2, 9.4, 2, d-3, d+1.25, PALE, True, TRIM)
    f.block(shift, d-3.4, 38.2, 7.4, 7.2, 8, PALE)
    f.gable(shift, 46.2, 8.4, 3.9, d-7, d+.4, PALE, True, TRIM)

    # The lantern roof.
    at = lambda a: f.rect(shift-a, shift+a, c-a, c+a)
    m.sides(rectangle(*f.xy(shift, c), 15.4, 15.4), 39.3, rectangle(*f.xy(shift, c), 9.8, 9.8), 54.6, SLATE)
    roof(m, *at(5.9), [(54.6, 1), (55.6, .85), (56.3, 0), (58.3, 0)], IRON, IRON)
    m.column(*f.xy(shift, c), 58.3, 7.2, 3, SLATE, 4, .5, phase=pi/4)
    pole(m, *f.xy(shift, c), 61, 75.1)
    if m.detail:
        for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            m.beam((*f.xy(shift+a*7.7, c+b*7.7), 39.3), (*f.xy(shift+a*4.9, c+b*4.9), 54.8), .42, PALE, 4)

    bay = f.wall(shift-6.6, shift+6.6, d+.9)
    arch = 6.6
    bay.arch(arch, 0, 6.2, 10.4, PALE, .42, 8 if m.detail else 3)
    bay.arch(arch, 0, 4.9, 9.5, "26282a", .47, 8 if m.detail else 3)
    m.light(*f.xy(shift, d+2.2), 4.2, 9, SOFT)
    for k, (z, h) in enumerate(((11.6, 3.2), (17.6, 6.4), (28, 7.4))):
        if k:
            for j, s in enumerate((arch-2, arch, arch+2)):
                pane(bay if k < 2 else f.wall(shift-6.6, shift+6.6, d+1), s, z, 1.5, h, d, k, j, arch=True)
                if not m.detail:
                    (bay if k < 2 else f.wall(shift-6.6, shift+6.6, d+1)).panel(s, z, 1.5, h, GLASS, .05)
    top = f.wall(shift-2, shift+2, d+.2)
    top.arch(2, 39.9, 2.2, 5.8, GLASS, .08, 6 if m.detail else 2)
    for side in (lo+3.8, hi-3.8):
        face = f.wall(side-2, side+2, d-.9)
        face.panel(2, 28.2, 1.7, 5, GLASS, .08)
    if m.detail:
        for z, h, r, out_ in ((6.1, 9.2, .5, 1.15), (16.5, 8.6, .46, 1.15), (27.2, 10.1, .42, 1.4)):
            for s in (-5.9, -4.5, 4.5, 5.9):
                if z < 10 and abs(s) < 5:
                    s *= 1.02
                m.column(*f.xy(shift+s, d+out_), z, r, h, PALE, 7, r*.86, cap=False)
            for s in (-half+1.4, half-1.4):
                f.block(shift+s, d-.45, z, 1.1, .7, h, PALE, top=False)
        for s in (-3, 3):
            figure(m, *f.xy(shift+s, d+.9), 39.3, 4.4, PALE)
        for s in (-half+3.4, half-3.4):       # round lights in the curved slates
            f.block(shift+s, d-1.7, 41, 1.7, 1.4, 2.2, PALE)
            f.wall(shift+s-1, shift+s+1, d-1).panel(1, 41.4, .9, 1.3, GLASS, .05)


def corner(m, kx, ky):
    """A corner pavilion, with a portico on each street."""
    cx, cy = kx*57.45, 54.35 if ky > 0 else -61.05
    deep = 8.25 if ky > 0 else 8.35
    y0, y1 = sorted((cy-ky*8.6, cy+ky*deep))
    box = (cx-7.85, y0, cx+7.85, y1)
    roof(m, *box, [(26.7, .7), (29.6, .7)], MARBLE, None)
    coping(m, *box, .3, 29.5, 30.4, PALE)
    m.sides(rectangle(cx, cy, 14, 14), 30.4, rectangle(cx, cy, 10, 10), 42.4, SLATE)
    roof(m, cx-5.85, cy-5.85, cx+5.85, cy+5.85, [(42.4, .9), (43.2, .8), (44, 0), (45, 0)], PALE, None)
    m.column(cx, cy, 45, 5.85*2**.5, 4.3, SLATE, 4, .35, phase=pi/4)
    pole(m, cx, cy, 49.1, 58.2)
    # Lower attic behind the pavilion, toward the ranges.
    ax, by = kx*48.4, cy-ky*2.2
    roof(m, ax-3.6, by-4.6, ax+3.6, by+4.6, [(35.7, 0), (41.6, .35)], SLATE, None)
    coping(m, ax-3.6, by-4.6, ax+3.6, by+4.6, 0, 41.6, 43)
    if m.detail:
        for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            m.beam((cx+a*7, cy+b*7, 30.4), (cx+a*5, cy+b*5, 42.5), .4, PALE, 4)
    for out, d in (((kx, 0), 10.05), ((0, ky), 10.25 if ky > 0 else 10.15)):
        f = Front(m, out, cx, cy)
        f.gable(0, 26.7, 12, 2.6, d-3, d, PALE, field=TRIM)
        f.block(0, 6.4, 30, 5.2, 4.2, 6.6, PALE)
        f.gable(0, 36.6, 6, 2.1, 4, 8.7, PALE, True, TRIM)
        face = f.wall(-2.6, 2.6, 8.5)
        face.arch(2.6, 31, 1.7, 4.8, GLASS, .07, 6 if m.detail else 2)
        front = f.wall(-5.4, 5.4, d-.6)
        for k, (z, h) in enumerate(((1.2, 3.3), (7.3, 6.6), (17.6, 6.2))):
            on = occupied(kx+2, ky+3, d, k)
            front.arch(5.4, z, 2.3, h, ROOM if on else GLASS, .08, 6 if m.detail else 2)
        if m.detail:
            for z, h in ((6.1, 9.2), (16.5, 8.6)):
                for s in (-4.7, -3.2, 3.2, 4.7):
                    m.column(*f.xy(s, d-.32), z, .46, h, PALE, 7, .4, cap=False)
            for s in (-1.75, 1.75):
                figure(m, *f.xy(s, 9), 30.4, 4.2, PALE)


def shaft(m):
    x, y = TOWER

    def tier(half, z, top, tint=MARBLE, upper=None, cap=False):
        upper = half if upper is None else upper
        m.prism(rectangle(x, y, half*2, half*2), z, top, tint, cap=cap, roof=rectangle(x, y, upper*2, upper*2))
    tier(12.9, -.5, 26.7)
    tier(12.9, 26.7, 55, upper=12.3)
    tier(12.3, 55, 56.2, PALE, 11.3, PALE)
    tier(11.1, 56.2, 63.2)
    tier(11.1, 63.2, 63.9, TRIM, 12.4)
    tier(12.4, 63.9, 65.4, PALE, cap=PALE)
    tier(10.6, 65.4, 84.2)
    tier(10.6, 84.2, 85.6, TRIM, 11.8)
    tier(11.8, 85.6, 87.4, PALE, cap=PALE)
    tier(9.5, 87.4, 100.4)
    tier(10.6, 100.4, 101.2, TRIM, 11.5, None)
    tier(11.5, 101.2, 102.6, PALE, cap=PALE)
    tier(10.2, 102.6, 104.6, PALE, cap=PALE)
    tier(8.9, 104.6, 115)
    tier(9.6, 115, 115.6, TRIM, 10.6)
    tier(10.6, 115.6, 117, PALE, cap=PALE)
    for out in ((0, -1), (1, 0), (0, 1), (-1, 0)):
        f = Front(m, out, x, y)
        key = out[0]*3+out[1]+5
        # Tall lights above the roofs.
        base = f.wall(-12.4, 12.4, 12.72)
        for s in (-7, 0, 7):
            base.panel(12.4+s, 40, 1.5, 5.6, GLASS, .05)
        # Middle tower: slits, a triple light and its half-round head.
        face = f.wall(-10, 10, 10.6)
        for s in (-1.9, 0, 1.9):
            face.panel(10+s, 67.4, 1.05, 2.4, GLASS, .08)
            face.panel(10+s, 72.2, 1.3, 5, ROOM if s == 0 else GLASS, .08)
        face.arch(10, 78.2, 5.4, 2.71, GLASS, .08, 8 if m.detail else 4)
        # Belvedere arch.
        face = f.wall(-9.5, 9.5, 9.5)
        face.arch(9.5, 89.2, 4.6, 9.9, PALE, .3, 8 if m.detail else 4)
        face.arch(9.5, 89.2, 3.2, 8.7, GLASS, .36, 8 if m.detail else 4)
        m.light(*f.xy(0, 12.5), 90, 8, SOFT)
        # Clock face, 7.9 m across.
        face = f.wall(-8.9, 8.9, 8.9)
        dial(m, face, 8.9, 109.6)
        f.gable(0, 117, 12.6, 3.3, 6.5, 10.6, PALE, True, TRIM)
        eagle(m, f, 9.6, 120.2)
        if m.detail:
            for z in (37.4, 48.2):
                f.block(0, 12.62, z, 25.2, .8, .7, PALE)
            for s in (-11, -3.5, 3.5, 11):
                f.block(s, 12.62, 38.1, 1.4, .5, 10.1, PALE, top=False)
            for s in (-9.6, 9.6):
                strip(f.wall(-10.6, 10.6, 10.6), 10.6+s, 65.4, 2, .4, 18.8, PALE)
                strip(f.wall(-11.1, 11.1, 11.1), 11.1+s, 56.2, 2, .45, 7, PALE)
            for i in range(9):                # balcony brackets
                f.block(-8+i*2, 11.7, 62.4, .6, 1, 1.5, TRIM, top=False)
            f.block(0, 10.75, 88.9, 7, .25, .25, PALE)
            for i in range(8):
                f.block(-3.1+i*.89, 10.75, 87.4, .28, .25, 1.5, PALE, top=False)
            for s in (-9.5, -7.9, -5, 5, 7.9, 9.5):
                m.column(*f.xy(s, 10.55), 88.6, .56, 11.8, PALE, 8, .49, cap=False)
                f.block(s, 10.55, 87.4, 1.35, 1.35, 1.2, PALE)
            for s in (-6.3, -4.9, 4.9, 6.3):
                m.column(*f.xy(s, 9.75), 104.6, .48, 10.4, PALE, 8, .42, cap=False)
        else:
            for s in (-7.2, 7.2):
                f.block(s, 9.8, 87.4, 4.4, 1.7, 13, PALE, top=False)
                f.block(s*.78, 9.4, 104.6, 2, 1.2, 10.4, PALE, top=False)
    for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
        m.column(x+a*8.2, y+b*8.2, 104.6, 2.1, 10.6, MARBLE, 10 if m.detail else 6, cap=False)
        m.column(x+a*7.9, y+b*7.9, 117, 1.9, 1.7, PALE, 8 if m.detail else 5)
        figure(m, x+a*7.9, y+b*7.9, 118.7, 7.2, BRONZE)
        if m.detail:                          # each settler or Lenape has a companion
            figure(m, x+a*7.9-b*1.1, y+b*7.9+a*1.1, 118.7, 3.9, BRONZE)
            m.beam((x+a*8.1, y+b*8.1, 123.8), (x+a*8.9+b*.9, y+b*8.9-a*.9, 121.8), .3, BRONZE, 4)

    def octagon(r):
        return circle(x, y, r, 8, pi/8)
    crown = [(117, 10.7), (122, 9.75), (126, 8.95), (130, 8.15), (134, 7.35), (137.8, 6.5)]
    for (z, r), (t, q) in zip(crown, crown[1:]):
        m.sides(octagon(r), z, octagon(q), t, LANTERN)
    # Louvres sit just proud of the eight iron slopes.
    for (z, r), (t, q) in zip(crown[1:4], crown[2:5]):
        for (a, b), (c, e) in zip(edges(octagon(r+.07)), edges(octagon(q+.07))):
            mix = lambda p, w, k: (p[0]+(w[0]-p[0])*k, p[1]+(w[1]-p[1])*k)
            rows = 3 if m.detail else 1
            for i in range(rows):
                lo, hi = (i+.1)/rows, (i+(.66 if m.detail else .7))/rows
                def at(k, v):
                    p, w = mix(a, b, k), mix(c, e, k)
                    return (*mix(p, w, v), z+(t-z)*v)
                m.quad(at(.23, lo), at(.77, lo), at(.77, hi), at(.23, hi), "7f8a90")
    n = 16 if m.detail else 8
    m.lathe(x, y, [(6.5, 137.8), (6.9, 138.4), (6.7, 139.6), (5.3, 140.6), (4.4, 143),
                   (3.5, 145.4), (4.9, 147.4), (5.05, 148.9), (3.7, 149), (2.6, 151),
                   (1.75, 152.8), (1.45, 154.2)], LANTERN, n)
    if m.detail:
        for i in range(8):                    # round lights below the balcony
            a = tau*i/8
            m.ellipsoid(x+6.3*cos(a), y+6.3*sin(a), 138.9, .6, .85, .95, LANTERN, 6, 4, a)
            m.beam((x+6.8*cos(a), y+6.8*sin(a), 138.9), (x+7*cos(a), y+7*sin(a), 138.9), .5, DARK, 6)
            m.tri(*[(x+7*cos(a)-.5*sin(a)*cos(q), y+7*sin(a)+.5*cos(a)*cos(q), 138.9+.5*sin(q))
                    for q in (0, tau/3, 2*tau/3)], DARK)
        for p, q in edges(circle(x, y, 4.95, 16)):
            m.wire((*p, 148.9), (*p, 150.3), .045, IRON)
            m.wire((*p, 150.3), (*q, 150.3), .06, IRON)
    for a in range(4):
        q = a*pi/2+pi/4
        m.light(x+12*cos(q), y+12*sin(q), 103.5, 14, "ffe3bd")
        m.light(x+9*cos(q), y+9*sin(q), 126, 9, "fff0d6")
    penn(m, x, y, 154.1)


def dial(m, face, s, z):
    n = 24 if m.detail else 8
    centre = face.pt(s, z, .32)
    def at(a, r, d=.32):
        return face.pt(s+r*sin(a), z+r*cos(a), d)
    for i in range(n):
        a, b = tau*i/n, tau*(i+1)/n
        m.tri(centre, at(b, 3.55), at(a, 3.55), washed("f3cf82"))
        m.quad(at(a, 3.55, .36), at(b, 3.55, .36), at(b, 4.05, .36), at(a, 4.05, .36), DARK)
        if m.detail:
            m.quad(at(b, 4.05, .36), at(a, 4.05, .36), at(a, 4.6, .12), at(b, 4.6, .12), PALE)
    def hand(a, r0, r1, w, d=.42):
        u = (cos(a)*w, -sin(a)*w)
        p = [(s+r*sin(a)+k*u[0], z+r*cos(a)+k*u[1]) for r, k in ((r0, -1), (r1, -1), (r1, 1), (r0, 1))]
        m.quad(*[face.pt(q[0], q[1], d) for q in p[::-1]], DARK)
    if m.detail:
        for i in range(12):
            hand(tau*i/12, 2.55, 3.45, .13, .37)
    hand(tau*(10+9/60)/12, -.5, 2.1, .24)
    hand(tau*9/60, -.7, 3.2, .17)


def eagle(m, f, d, z):
    tint = BRONZE
    p = lambda s, o, h: (*f.xy(s, d+o), z+h)
    m.column(*f.xy(0, d), z, .75, 2, tint, 5, .45)
    m.column(*f.xy(0, d+.35), z+2, .45, .8, tint, 5, 0)
    for k in (-1, 1):
        a = p(k*.4, 0, .5), p(k*1.75, -.5, 1.1), p(k*1.8, -.6, 3), p(k*.5, 0, 2)
        m.quad(*a, tint)
        m.quad(*a[::-1], tint)


def penn(m, x, y, z):
    """The founder looks northeast. Bronze, 11.3 m with the hat."""
    n, q = (9, 5) if m.detail else (5, 3)
    a = pi/4+.16                              # face the true northeast
    c, s = cos(a), sin(a)
    at = lambda u, v, h: (x+u*c-v*s, y+u*s+v*c, z+h)
    m.column(x, y, z, 1.5, 1.1, BRONZE, n)
    for v in (-.5, .5):
        m.beam(at(0, v, 1), at(-.05, v*.9, 5.2), .42, BRONZE, q, .55)
    m.lathe(x, y, [(1.62, z+3.7), (1.2, z+6.4), (1.42, z+8.7), (1.15, z+9.8), (.45, z+10.3)], BRONZE, n)
    m.cap(circle(x, y, 1.62, n)[::-1], z+3.7, BRONZE)
    head = at(.1, 0, 0)
    m.lathe(head[0], head[1], [(.42, z+10.1), (.68, z+10.8), (.62, z+11.6)], BRONZE, n)
    m.lathe(head[0], head[1], [(.6, z+11.4), (1.3, z+11.6), (.72, z+11.8), (.62, z+12.8)], BRONZE, n)
    m.cap(circle(head[0], head[1], .62, n), z+12.8, BRONZE)
    m.beam(at(0, -1.3, 9.2), at(.5, -1.95, 7.1), .4, BRONZE, q)
    m.beam(at(.5, -1.95, 7.1), at(1.75, -1.7, 6.7), .32, BRONZE, q)
    m.beam(at(0, 1.3, 9.2), at(.1, 1.95, 7), .4, BRONZE, q)
    m.beam(at(.1, 1.95, 7), at(.75, 1.8, 5.5), .32, BRONZE, q)
    m.box(*at(.8, 1.9, 0)[:2], z+4.7, .3, 1.4, 1.6, BRONZE, a)


def courtyard(m):
    m.cap(COURT[::-1], .06, setts("9b948a"))
    # Compass paving at the crossing. Plain rings, no lettering.
    m.cap(circle(0, -5.5, 6.8, 20 if m.detail else 10), .1, setts("c2b69f"))
    m.cap(circle(0, -5.5, 5.8, 16 if m.detail else 8), .13, setts("64798a"))
    m.cap(circle(0, -5.5, 2.2, 12 if m.detail else 6), .16, setts("cfc4ad"))
    for k in (-1, 1):
        x0, x1 = sorted((k*14.6, k*30.6))
        m.cap([(x0, 12), (x1, 12), (x1, 33), (x0, 33)], .12, "6f7f55")
        for x, y, h in ((k*20, 25, 11), (k*27, 18, 9.5), (k*24, -12, 8)):
            m.tree(x, y, .1, h, "honeylocust")
        # Stair turrets flank the south passage.
        n = 14 if m.detail else 8
        m.column(k*9.5, -22.4, 0, 2.9, 37.4, MARBLE, n, cap=False)
        m.lathe(k*9.5, -22.4, [(2.9, 37.4), (3.3, 38), (3.3, 38.7), (2.5, 39.2), (0, 47.4)], IRON, n)
        # Stair heads in the light wells.
        m.box(k*43.9, -48.9, 30, 4.8, 4.8, 9.4, "a79b8b", bottom=False)
        m.column(k*43.9, -48.9, 39.4, 3.7, 3.4, SLATE, 4, 0, phase=pi/4)
        for s in (-8, 14):
            m.light(k*31, s, 4, 6, SOFT)
    # Rounded stair on the courtyard side of the tower.
    n = 18 if m.detail else 10
    m.column(0, 21.4, 0, 7.4, 26.2, MARBLE, n, cap=DECK)
    m.column(0, 21.4, 25.2, 7.7, 1.2, PALE, n, cap=DECK)
    stair = [(sin(a)*7.42, 21.4-cos(a)*7.42) for a in (-1, -.5, 0, .5, 1)]
    for i, (px, py) in enumerate(stair):
        t = (py-21.4)/7.42, -px/7.42
        a, b = (px+t[0]*.7, py+t[1]*.7), (px-t[0]*.7, py-t[1]*.7)
        face = m.wall(a, b)
        for j, (z, h) in enumerate(((2, 3.6), (8, 5), (17.5, 5))):
            face.panel(.7, z, 1.3, h, ROOM if occupied(i, j, 4) else GLASS, .14)
    # Boiler stack and small roof houses.
    m.column(35.2, -34.6, 0, 2.4, 45.9, "a3806b", 12 if m.detail else 8, 2.3, cap=DARK)
    m.column(35.2, -34.6, 45.9, 2.65, 1.2, TRIM, 12 if m.detail else 8, cap=DARK)
    for px, py, w, d, h in ((45.2, 40.1, 5.8, 4.6, 7), (-44.7, 40.3, 3.2, 7.6, 4.2), (-49, 44.8, 4.6, 3, 4)):
        m.box(px, py, 35.7, w, d, h, IRON, top=DECK, bottom=False)
    if m.detail:
        for px, py in ((-20, -29), (18, -42), (-54, 32), (54, 33), (-38, 53), (39, 48), (-55, -40), (55, -44)):
            m.box(px, py, 35.7, 2.6, 1.7, 1.2, IRON, bottom=False)


def build(m):
    ranges(m)
    for spec in MIDDLE:
        middle(m, *spec)
    for kx in (-1, 1):
        for ky in (-1, 1):
            corner(m, kx, ky)
    courtyard(m)
    shaft(m)
