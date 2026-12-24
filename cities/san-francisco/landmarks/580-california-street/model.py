"""580 California Street. Local measurements in metres. See source.json.

Four equal fronts. Each has two corner piers and four bows between columns.
Side 0 faces California Street, 1 the east, 2 the north, 3 Kearny Street.
"""
from math import cos, pi, sin
import mapbox_earcut as earcut
import numpy as np
from art import ashlar, circle, glass, metal, warm

H = 18.9                 # centre to pier face
FLOORS, SILL, STEP, TALL = 19, 12.75, 3.944, 2.45
SPAN = 11.25             # bows occupy the middle of a front
BOWS = (-9.07, -3.02, 3.02, 9.07)
COLUMNS = (-6.05, 0, 6.05)
PIER = 7.65              # width of a corner pier
CORNICE, DECK = 89.8, 98.0
NORTH = 7                # rows below this meet the neighbour's wall

STONE = ashlar("cfc7b9")
PLAIN = "cfc7b9"
TRIM = "ddd6c9"
SHADE = "aaa398"
PLINTH = "8a5f57"
IRON = metal("38433f")
SLATE = metal("687177")
RIB = metal("7d878b")
PANES = (glass("4a5d6b"), glass("536877"), glass("425461"))
ROOMS = (warm("65676a"), warm("6d6c6b"), warm("5d6469"))  # quiet by day
# Street height at each end, eased to the map's smoother terrain.
GRADE = ((1.7, .4), (.4, -.2), (-.2, .9), (.9, 1.7))

PLACE = dict(name="580 California Street", at=[-122.4041438, 37.7929727],
             angle=9.1, group="building", order=90,
             view=[0, 0, 54, 18.0, 48, 19], detail=54,
             replace=[[[-19.3, -19.3], [19.3, -19.3], [19.3, 19.3], [-19.3, 19.3]]])


def chance(*key):
    n = 2166136261
    for k in key:
        n = ((n ^ (k + 37)) * 16777619) & 0xffffffff
    n ^= n >> 15
    n = (n * 2246822519) & 0xffffffff
    return ((n ^ (n >> 13)) & 0xffff) / 65536


def pane(side, floor, bay, part=0):
    """The same rooms are occupied at both detail levels."""
    busy = .30 if chance(side, floor, 77) < .3 else .10
    if chance(side, floor, bay, 5) < busy and chance(side, floor, bay, part, 9) < .75:
        return ROOMS[int(chance(floor, bay, side, 3) * 3)]
    return PANES[int(chance(side, floor, bay, 1) * 3)]


class Front:
    """T runs left to right seen from the street. Out is measured from H."""
    def __init__(self, m, side):
        self.m, self.side = m, side

    def pt(self, t, out, z):
        x, y = t, -(H + out)
        for _ in range(self.side):
            x, y = -y, x
        return x, y, z

    def quad(self, a, b, lo, hi, paint):
        self.m.quad(self.pt(*a, lo), self.pt(*b, lo), self.pt(*b, hi), self.pt(*a, hi), paint)

    def flat(self, t0, t1, lo, hi, paint, out=0.):
        self.quad((t0, out), (t1, out), lo, hi, paint)

    def shelf(self, t0, t1, o0, o1, z, paint, down=False):
        p = [self.pt(t0, o1, z), self.pt(t1, o1, z), self.pt(t1, o0, z), self.pt(t0, o0, z)]
        self.m.quad(*(p[::-1] if down else p), paint)


def bow(centre, n, extra=0.):
    """A shallow arc whose crest is level with the piers."""
    half, rise = 2.12, .62
    radius = (half*half + rise*rise) / (2*rise)
    limit = np.arcsin(half / radius)
    out = []
    for i in range(n+1):
        a = -limit + 2*limit*i/n
        out.append((centre + (radius+extra)*sin(a), (radius+extra)*cos(a) - radius - .03))
    return out


def shaft(centre, n):
    """The exposed front of an engaged column."""
    return [(centre + 1.0*sin(a), 1.0*cos(a) - 1.0 + .03)
            for a in (-1.75 + 3.5*i/n for i in range(n+1))]


def pier(f, t0):
    m, side = f.m, f.side
    first = NORTH if side == 2 else 0
    centre, wide = t0 + PIER/2, 1.38
    spots = [centre + k*2.22 for k in (-1, 0, 1)]
    base = 10.4
    # Two-storey arched arcade.
    half, spring = 1.85, 6.45
    foot = -3.
    if side == 2:
        f.flat(t0, t0+PIER, foot, base, STONE)
    elif m.detail:
        arc = [(centre + half*cos(pi*i/10), spring + half*sin(pi*i/10)) for i in range(11)]
        ring = [(t0, foot), (centre-half, foot)] + arc[::-1] + [
            (centre+half, foot), (t0+PIER, foot), (t0+PIER, base), (t0, base)]
        cells = earcut.triangulate_float64(np.array(ring), np.array([len(ring)], dtype=np.uint32))
        for i, j, k in cells.reshape(-1, 3):
            m.tri(*(f.pt(ring[q][0], 0, ring[q][1]) for q in (i, j, k)), STONE)
        edge = [(centre+half, foot)] + arc + [(centre-half, foot)]
        for (a, z), (b, y) in zip(edge, edge[1:]):
            m.quad(f.pt(a, -1.5, z), f.pt(a, 0, z), f.pt(b, 0, y), f.pt(b, -1.5, y), SHADE)
        for i in range(10):           # projecting arch ring
            p = [(centre + r*cos(pi*q/10), spring + r*sin(pi*q/10))
                 for r, q in ((1.86, i), (2.35, i), (2.35, i+1), (1.86, i+1))]
            m.quad(*(f.pt(a, .06, z) for a, z in p), TRIM)
        f.flat(centre-half, centre+half, foot, spring+half, glass("35434a"), -1.5)
        for s in (-.62, .62):
            f.flat(centre+s-.05, centre+s+.05, foot, spring+1.5, IRON, -1.44)
        f.flat(centre-half, centre+half, 5.2, 5.4, IRON, -1.43)
    else:
        f.flat(t0, t0+PIER, foot, base, STONE)
        f.flat(centre-half, centre+half, foot, spring+1.2, glass("35434a"), .06)
    if side != 2:
        ground = GRADE[side][0 if t0 < 0 else 1]
        for a, b in ((t0, centre-half), (centre+half, t0+PIER)):
            a -= .05 if a == -H else 0
            b += .05 if b > H-.01 else 0
            f.flat(a, b, foot, ground+1.05, PLINTH, .05)

    if not m.detail:
        f.flat(t0, t0+PIER, base, CORNICE, STONE)
        for floor in range(first, FLOORS):
            z = SILL + floor*STEP
            for i, s in enumerate(spots):
                f.flat(s-wide/2, s+wide/2, z, z+TALL, pane(side, floor, i+(10 if t0 > 0 else 20)), .06)
        return
    # Real openings: full-height stone strips, spandrels, reveals and sills.
    low = SILL + first*STEP
    top = SILL + (FLOORS-1)*STEP + TALL
    f.flat(t0, t0+PIER, base, low, STONE)
    f.flat(t0, t0+PIER, top, CORNICE, STONE)
    cuts = [t0] + [q for s in spots for q in (s-wide/2, s+wide/2)] + [t0+PIER]
    for a, b in zip(cuts[::2], cuts[1::2]):
        f.flat(a, b, low, top, STONE)
    deep = -.34
    for i, s in enumerate(spots):
        a, b = s-wide/2, s+wide/2
        f.quad((a, 0), (a, deep), low, top, SHADE)
        f.quad((b, deep), (b, 0), low, top, SHADE)
        f.flat(s-.045, s+.045, low, top, TRIM, deep+.05)
        for floor in range(first, FLOORS):
            z = SILL + floor*STEP
            if floor+1 < FLOORS:
                f.flat(a, b, z+TALL, z+STEP, PLAIN)
            f.flat(a, b, z, z+TALL, pane(side, floor, i+(10 if t0 > 0 else 20)), deep)
            f.flat(a, b, z+1.58, z+1.67, TRIM, deep+.06)
            f.shelf(a, b, deep, 0, z, TRIM)


def bows(f):
    m, side = f.m, f.side
    first = NORTH if side == 2 else 0
    segments = 5 if m.detail else 3
    top = 87.5
    for number, centre in enumerate(BOWS):
        path = bow(centre, segments)
        parts = list(zip(path, path[1:]))
        if m.detail:
            for floor in range(first, FLOORS+1):
                z = SILL + floor*STEP
                lo = 10.3 if floor == first and side != 2 else z-STEP+TALL
                if floor == first and side == 2:
                    lo = 10.3
                hi = top if floor == FLOORS else z
                for a, b in parts:
                    f.quad(a, b, lo, hi, PLAIN)
        else:
            for a, b in parts:
                f.quad(a, b, 10.3, top, PLAIN)
        proud = bow(centre, segments, .07)
        for floor in range(first, FLOORS):
            z = SILL + floor*STEP
            for i, (a, b) in enumerate(parts if m.detail else zip(proud, proud[1:])):
                f.quad(a, b, z, z+TALL, pane(side, floor, number, int((i+.5)*3/segments)))
            if m.detail:
                for t, o in path[1:-1]:
                    f.flat(t-.05, t+.05, z, z+TALL, TRIM, o+.05)
                a, b = proud[0], proud[-1]
                for a, b in zip(proud, proud[1:]):
                    f.quad(a, b, z+1.58, z+1.66, TRIM)
        # Ornamental iron skirt under each bow.
        skirt = [(t, o+.1) for t, o in bow(centre, segments)]
        if side != 2:
            for a, b in zip(skirt, skirt[1:]):
                f.quad(a, b, 9.0, 10.45, IRON)
                if m.detail:
                    p, q = [tuple(u+(v-u)*k for u, v in zip(a, b)) for k in (.3, .7)]
                    m.quad(f.pt(*p, 8.6), f.pt(*q, 8.6), f.pt(*b, 9.0), f.pt(*a, 9.0), IRON)
    for centre in COLUMNS:
        path = shaft(centre, 6 if m.detail else 3)
        for a, b in zip(path, path[1:]):
            f.quad(a, b, -3, top, PLAIN)
        if m.detail:
            m.box(*f.pt(centre, -.75, 86.95)[:2], 86.95, 2.15, 1.75, .55, TRIM,
                  angle=side*pi/2, top=False)
    # Entablature, and the recessed lobby behind the columns.
    f.flat(-SPAN, SPAN, top, CORNICE, PLAIN)
    f.shelf(-SPAN, SPAN, -1.8, 0, top, SHADE, True)
    if side == 2:
        f.flat(-SPAN, SPAN, -3, 10.3, PLAIN, -.7)
        return
    back = -3.1
    f.flat(-SPAN, SPAN, -3, 10.3, glass("3b4a52"), back)
    f.shelf(-SPAN, SPAN, back, 0, 9.0, SHADE, True)
    f.quad((-SPAN, 0), (-SPAN, back), -3, 10.3, PLAIN)
    f.quad((SPAN, back), (SPAN, 0), -3, 10.3, PLAIN)
    ground = sum(GRADE[side]) / 2
    for centre in BOWS[1:3]:          # two occupied lobby bays per front
        f.flat(centre-1.5, centre+1.5, ground+.4, ground+3.3, ROOMS[0], back+.08)
    if m.detail:
        for i in range(13):
            t = -SPAN + .3 + i*(2*SPAN-.6)/12
            f.flat(t-.07, t+.07, -3, 9, IRON, back+.14)
        f.flat(-SPAN, SPAN, ground+3.45, ground+3.75, IRON, back+.16)


def outline(corner, middle, notch):
    """Square corner pavilions with the four middle walls set back."""
    ring = []
    c, k = corner, middle
    for turn in range(4):
        for x, y in ((-c, -c), (-notch, -c), (-notch, -k), (notch, -k), (notch, -c)):
            for _ in range(turn):
                x, y = -y, x
            ring.append((x, y))
    return ring


def square(r):
    return [(-r, -r), (r, -r), (r, r), (-r, r)]


def crown(m):
    m.prism(square(H+.13), CORNICE-1.3, CORNICE-.95, TRIM, cap=False)
    m.prism(square(H+.38), CORNICE-.4, CORNICE, TRIM, cap=metal("727b7e"))
    if m.detail:
        m.cap(square(H+.38)[::-1], CORNICE-.4, SHADE)
    notch = 12.25
    rings = [(CORNICE, outline(18.95, 17.55, notch)), (93.2, outline(18.4, 17.25, notch)),
             (97.9, outline(17.95, 16.85, notch))]
    for (z, a), (y, b) in zip(rings, rings[1:]):
        m.sides(a, z, b, y, SLATE)
    rim = outline(18.2, 17.15, notch+.15)
    inner = square(16.25)
    m.sides(rim, 97.9, rim, 98.9, RIB)
    m.cap(rim, 98.9, metal("a5aaa8"), [inner[::-1]])
    m.sides(inner[::-1], DECK, inner[::-1], 98.9, SLATE)
    m.cap(inner, DECK, "c9c6bd", [square(9.1)[::-1]])

    for side in range(4):
        f = Front(m, side)

        def slope(t0, t1, z0, z1, corner, paint, gap=.07):
            def out(z):
                stops = ((CORNICE, 18.95, 17.55), (93.2, 18.4, 17.25), (97.9, 17.95, 16.85))
                a, b = stops[:2] if z <= 93.2 else stops[1:]
                q = (z-a[0]) / (b[0]-a[0])
                i = 1 if corner else 2
                return a[i] + (b[i]-a[i])*q - H + gap
            m.quad(f.pt(t0, out(z0), z0), f.pt(t1, out(z0), z0),
                   f.pt(t1, out(z1), z1), f.pt(t0, out(z1), z1), paint)

        # A grid of glass set in the dark metal roof.
        rows = ((90.6, 93.05), (93.35, 95.35), (95.6, 97.5))
        for corner, start, end, bays in ((False, -11.7, 11.7, 12), (True, -17.35, -12.75, 3),
                                         (True, 12.75, 17.35, 3)):
            pitch = (end-start) / bays
            for r, (lo, hi) in enumerate(rows):
                if not m.detail:
                    slope(start, end, lo, hi, corner, PANES[2])
                for i in range(bays):
                    t = start + i*pitch
                    paint = pane(side, 30+r, i + (40 if corner else 0) + (start > 0)*9)
                    if m.detail:
                        slope(t+.09, t+pitch-.09, lo, hi, corner, paint)
                    elif paint in ROOMS:
                        slope(t+.09, t+pitch-.09, lo, hi, corner, paint, .13)
            if m.detail:
                for i in range(bays):
                    t = start + (i+.5)*pitch
                    for lo, hi in ((90.6, 93.05), (93.35, 97.5)):
                        slope(t-.05, t+.05, lo, hi, corner, RIB, .12)
        # Pedestals only. The protected sculpture that stands on them is omitted.
        for t in COLUMNS:
            x, y, _ = f.pt(t, -.35, 0)
            m.box(x, y, CORNICE, 1.45, 1.2, 1.15, SLATE, angle=side*pi/2, bottom=False)
        if m.detail:
            for t in (-17.95, -12.5, 12.5):
                x, y, _ = f.pt(t, -.95, 0)
                m.column(x, y, 98.9, .16, .45, SLATE, 6)
                m.column(x, y, 99.35, .09, 1.25, SLATE, 5, 0.)

    # Penthouse, leaning slightly inward below its flat rim.
    top = 102.8
    m.sides(square(9.1), DECK, square(8.75), top, "aaa9a2")
    edge = square(9.15)
    well = [(-3.8, -8.5), (8.5, -8.5), (8.5, 3.4), (-3.8, 3.4)]
    m.sides(edge, top, edge, top+.4, metal("b6b8b4"))
    m.cap(edge, top+.4, "d8d5cc", [well[::-1]])
    m.sides(well[::-1], top-.35, well[::-1], top+.4, SLATE)
    m.cap(well, top-.35, metal("687175"))
    if m.detail:
        for x in (-1.5, 2.3, 6.1):    # cooling fans under the grille
            m.column(x, -5.4, top-.35, 1.25, .5, metal("98a09f"), 14, cap=metal("3c474c"))
            m.column(x, -5.4, top+.15, .35, .08, metal("a7adab"), 8)
        for i in range(5):
            y = -2.4 + i*1.2
            m.box(2.35, y, top-.35, 12, .14, .3, metal("8b9496"), bottom=False)
        m.box(-5.9, -1.6, top+.4, 1.2, 1.2, .8, metal("9da3a0"), bottom=False)
    # Compact window-washing rig on the north side of the deck.
    m.box(-.9, 12, DECK, 2.7, 1.9, 2.9, metal("a5a99f"), angle=.2, bottom=False)
    if m.detail:
        m.beam((-.4, 12.3, 100.6), (5.6, 13.6, 102.4), .22, metal("a5a99f"), 4)


def build(m):
    for side in range(4):
        f = Front(m, side)
        pier(f, -H)
        pier(f, SPAN)
        bows(f)
    crown(m)
