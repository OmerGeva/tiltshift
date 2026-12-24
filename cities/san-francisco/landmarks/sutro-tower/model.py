"""Sutro Tower. Metres from the tower axis, +X east, +Y north. See source.json.

Three triangular legs lean in to a waist at 168 m and out again to a wide
crossarm. Levels, lean and leg section are rounded from USGS lidar returns.
"""
from math import cos, sin, pi
from art import metal

PLACE = {'name': 'Sutro Tower',
 'at': [-122.45282975, 37.75523547],
 'angle': 0,
 'group': 'attraction',
 'order': 8,
 'view': [0, 0, 143, 16.68, 58, 24],
 'detail': 32,
 'replace': [[[8.5, 16.98], [8.46, 32.58], [6.17, 32.57], [6.2, 15.68], [-17.84, 2.01], [-32.36, 10.37], [-33.6, 8.24], [-20.32, 0.6], [-33.1, -6.66], [-32.03, -8.55], [-18.14, -0.65], [6.28, -14.71], [6.31, -31.45], [8.61, -31.45], [8.58, -16.04], [15.5, -20.02], [19.89, -19.72], [8.56, -13.19], [8.51, 14.51], [22.6, 22.51], [21.53, 24.4]],
             [[6.26, -11.87], [6.21, 13.19], [-15.66, 0.75]],
             [[19.89, -19.72], [15.5, -20.02], [22.84, -24.25], [24.07, -22.13]]]}

WHITE = metal('e6e3d9')
RED = metal('c8452f')
CONCRETE = 'b9b6ad'
CABLE = metal('8d8f91')
LEGS = [pi / 3, pi, 5 * pi / 3]          # north-east, west, south-east
WAIST, ARM, TOP = 168, 232.2, 297.8
BANDS = [0, 48, 76, 108, 135, 160, 187, 214, ARM]   # white first, then alternating
GIRDERS = [(52, 57.2), (111.6, 116.9), (165, 169.7)]
SIDE = 2.8                               # one face of a triangular leg


def radius(z):
    """Distance from the tower axis to the centre of a leg."""
    return 26.2 - 15.6 * z / WAIST if z < WAIST else 10.6 + 7 * (z - WAIST) / 60


def paint_at(z):
    return RED if sum(z >= b for b in BANDS[1:-1]) % 2 else WHITE


def section(a, z, k=1):
    """Triangle with its sharp corner facing out, flush with both faces."""
    r, s = radius(z), SIDE * k / 3 ** .5
    return [(r * cos(a) + s * cos(a + t), r * sin(a) + s * sin(a + t))
            for t in (0, 2 * pi / 3, 4 * pi / 3)]


def face(k, z, s, d):
    """Point on side k at height z, s along it from the middle, d inward."""
    n = LEGS[k] + pi / 3
    out = (radius(z) + SIDE / 3 ** .5) / 2 - d
    return (out * cos(n) - s * sin(n), out * sin(n) + s * cos(n), z)


def half(z):
    return (radius(z) + SIDE / 3 ** .5) * .866


def girder(m, k, lo, hi):
    """Plated box girder with curved haunches where it meets the legs."""
    outer, inner = .12, 2.35
    steps = [(0, 2.9), (.35, 1.3), (.9, .35), (2.1, 0)] if m.detail else [(0, 2.7), (2, 0)]
    c = paint_at((lo + hi) / 2)

    def station(sign, inset, rise):
        out = []
        for z in (lo - rise, hi + rise * .6):
            h = half(z)
            clear = h - 2.6 - inset
            # The hidden ends run into the leg. The inner edge is mitred.
            out += [face(k, z, sign * clear, outer), face(k, z, sign * min(clear, h - 1.74 * inner), inner)]
        return out
    rows = [station(-1, *s) for s in steps] + [station(1, *s) for s in steps[::-1]]
    for (a, b, d, e), (f, g, h, i) in zip(rows, rows[1:]):
        m.quad(a, f, h, d, c)
        m.quad(g, b, e, i, c)
        m.quad(d, h, i, e, c)
        m.quad(b, g, f, a, c)


def truss(m, k, lo, hi, reach, panels, r, c, taper=0):
    """Open box truss. Reach is the half-length of its top chord."""
    r *= 1 if m.detail else 1.6          # keep the outline legible far away
    for d in (.25, 2.35):
        end = reach - taper
        at = lambda z, s: face(k, hi, s, d)[:2] + (z,)
        m.beam(at(hi, -reach), at(hi, reach), r, c, 4)
        m.beam(at(lo, -end), at(lo, end), r, c, 4)
        if taper:
            for q in (-1, 1):
                m.beam(at(lo, q * end), at(hi, q * reach), r, c, 4)
        for j in range(panels):
            u, v = (-end + 2 * end * (j + t) / panels for t in (0, 1))
            z, w = (lo, hi) if j % 2 else (hi, lo)
            if m.detail:
                m.beam(at(z, u), at(w, v), r * .6, c, 4)
            else:
                m.wire(at(z, u), at(w, v), r * .6, c)
    for j in range(panels + 1):
        s = -end + 2 * end * j / panels
        if m.detail:
            for z in (lo, hi):
                m.wire(face(k, hi, s, .25)[:2] + (z,), face(k, hi, s, 2.35)[:2] + (z,), r * .5, c)


def mast(m, x, y, top):
    """Lattice support below a smooth cylindrical antenna."""
    foot, neck, w = ARM - 4, 279, .85
    pts = [(x + w * cos(pi / 4 + i * pi / 2), y + w * sin(pi / 4 + i * pi / 2)) for i in range(4)]
    for p in pts:
        m.beam((*p, foot), (*p, neck), .17, WHITE, 4)
    n = 16 if m.detail else 8
    for j in range(n):
        z, h = (ARM + (neck - ARM) * (j + t) / n for t in (0, 1))
        for i in range(4):
            p, q = pts[i], pts[(i + 1) % 4]
            m.wire((*(p if j % 2 else q), z), (*(q if j % 2 else p), h), .09, WHITE)
    m.column(x, y, foot, .42, neck - foot, WHITE, 6, cap=False)
    m.column(x, y, neck, .95, .5, RED, 10)
    m.column(x, y, neck + .5, .72, top - neck - 1.7, RED, 10)
    m.column(x, y, top - 1.2, .16, 1.2, RED, 5)


def build(m):
    for i, a in enumerate(LEGS):
        m.prism(section(a, 0, 2.5), -2, .9, CONCRETE)
        m.prism(section(a, .9, 1.75), .9, 7, WHITE, cap=False, roof=section(a, 7))
        cuts = sorted({7, WAIST, *BANDS[1:]})
        for z, h in zip(cuts, cuts[1:]):
            m.prism(section(a, z), z, h, paint_at((z + h) / 2), cap=None if h == ARM else False,
                    roof=section(a, h))

    levels = [2, 54.6, 114.2, 167.3, 197.8, 229.9]
    for k in range(3):
        for lo, hi in GIRDERS:
            girder(m, k, lo, hi)
        truss(m, k, 195.5, 200, half(200) - 1.6, 8, .24, WHITE)
        truss(m, k, 227.6, ARM, half(ARM) + 15.4, 18, .3, RED, taper=4.2)
        # Slender crossed cables brace every bay, outside the central plane.
        for z, h in zip(levels, levels[1:]):
            for q in (-1, 1):
                m.wire(face(k, z, q * (half(z) - 1.9), 1), face(k, h, -q * (half(h) - 1.9), 1), .15, CABLE)
        m.wire(face(k, 142.5, 1.9 - half(142.5), 1), face(k, 142.5, half(142.5) - 1.9, 1), .15, CABLE)

    r = radius(228)
    for i, a in enumerate(LEGS):
        x, y = r * cos(a), r * sin(a)
        top = TOP if i == 1 else TOP - 1.2
        mast(m, x, y, top)
        # Guys fan from each mast to the crossarm tips beside it and its far ends.
        tips = [face(i, ARM, -half(ARM) - 14, 1), face((i + 2) % 3, ARM, half(ARM) + 14, 1)]
        for tip in tips:
            for z in ((250, 264, 279) if m.detail else (279,)):
                m.wire((x, y, z), tip, .055, CABLE)
        m.light(x, y, top + .3, 13, 'ff3526', True)
        for z in (170.5, 117.5):
            s = radius(z) + SIDE / 3 ** .5 + .3
            m.light(s * cos(a), s * sin(a), z, 5, 'ff3526', True)

    if m.detail:
        a = LEGS[0]
        # Panel antennas climb the outside of the north-east leg above the waist.
        for j in range(6):
            z = 177 + j * 4.3
            s = radius(z) + 1.4
            m.beam((s * cos(a), s * sin(a), z), ((s + 2) * cos(a), (s + 2) * sin(a), z), .1, WHITE, 4)
            m.box((s + 2.3) * cos(a), (s + 2.3) * sin(a), z - .9, .7, 1.2, 1.8, WHITE, a)
        # Equipment on the lowest two decks. Local side 2 faces east.
        for lift, places in ((57.2, (-11, -5.5, 2, 9.5)), (116.9, (-6, 4.5))):
            for j, s in enumerate(places):
                x, y, z = face(2, lift, s, 1.25)
                m.box(x, y, z + .02, 1.5, 2.6 - j % 2, 1.5 + j % 2 * .5, 'c9cbc8')
        for s in (-13, -7.5, 5, 12):
            x, y, z = face(2, 56, s, -.1)
            m.beam((x, y, z), (x + 1.2, y, z), .12, CABLE, 4)
            m.beam((x + 1.2, y, z), (x + 1.9, y, z), .4, WHITE, 10, r2=1.05)
