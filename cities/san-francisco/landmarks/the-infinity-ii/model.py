"""The Infinity II, 338 Spear Street. A green glass quatrefoil with a round roof screen.

Local measurements in metres. +X faces northwest and -Y faces Spear Street.
See source.json for what was surveyed and what was estimated.
"""
from math import cos, hypot, sin, tau
from art import circle, edges, glass, metal, warm, window

PLACE = {'name': 'The Infinity II',
 'at': [-122.3906231, 37.78942794],
 'angle': 134.563,
 'group': 'building',
 'order': 82,
 'view': [0, 0, 62, 17.68, 54, -103],
 'detail': 54,
 'replace': [[[18.21, -13.08], [18.16, -10.89], [16.57, -10.91], [17.29, -5.84], [15.55, 0.75],
              [17.24, 5.53], [17.15, 8.38], [18.23, 8.39], [18.16, 10.58], [16.6, 10.58], [12.15, 15.87],
              [7.39, 17.31], [0.45, 15.6], [-4.78, 17.0], [-9.35, 16.82], [-14.07, 14.36],
              [-16.59, 10.44], [-18.18, 10.43], [-15.28, -2.45], [-17.33, -6.49], [-16.33, -11.3],
              [-18.23, -11.32], [-18.16, -13.52], [-14.96, -13.48], [-8.65, -17.27], [0.51, -15.61],
              [6.32, -17.27], [11.46, -16.23], [15.31, -13.12]]]}

# One quadrant of the plan, from the middle of the +Y bay to the middle of the
# +X bay. The survey outline is averaged over its four near-identical lobes.
QUADRANT = [(0, 15.55), (2.05, 15.9), (3.85, 16.75), (6.3, 17.3), (8.9, 17.05), (11.4, 16.2), (13.0, 15.25),
            (14.3, 14.0), (15.3, 12.9), (16.05, 11.85), (16.95, 9.7), (17.3, 7.7), (17.15, 5.6), (16.3, 3.45),
            (15.75, 1.7), (15.55, 0)]
FLOOR = 3.0
SLABS = [6.75 + FLOOR * i for i in range(38)]  # laser returns fix the upper slabs
LOGGIAS = SLABS[-12:]
SOFFIT = 6.35
HEAD = 120.55   # underside of the glass fascia over the top loggias
ROOF = 121.7
PARAPET = 123.0
DRUM = 13.4
SCREEN = 127.7
CORE = 128.25

SHELL = glass('356b61')
FAR = [glass('4c8477'), glass('427a6e')]
DEEP = glass('1d3b3b')
PANES = [glass(c) for c in ('86bba8', '73ab9a', '5f9a8b', '4a8478', '98c8b5', '6aa2a0')]
ROOMS = [window('86bba8'), warm('73ab9a'), warm('86bba8')]
DISTANT = [window('5b9283'), warm('568d7f'), warm('5b9283')]
RAIL = glass('8fb5ac')
SLAB = 'eceee8'
SILVER = metal('b9c1c1')
SCREENS = [glass('cfdeda'), glass('dce8e3')]


def quatrefoil():
    """Counterclockwise plan, starting in the middle of the -Y bay."""
    q = QUADRANT
    ring = [(x, -y) for x, y in q[:-1]]
    ring += [(x, y) for x, y in q[:0:-1]]
    ring += [(-x, y) for x, y in q[:-1]]
    ring += [(-x, -y) for x, y in q[:0:-1]]
    return ring


def inset(ring, d):
    """Offset a smooth ring inward along the average of its edge normals."""
    out = []
    for i, (x, y) in enumerate(ring):
        (a, b), (c, e) = ring[i - 1], ring[(i + 1) % len(ring)]
        k = d / hypot(c - a, e - b)
        out.append((x - (e - b) * k, y + (c - a) * k))
    return out


def occupied(run, floor):
    """An apartment spans two or three panes. The same rooms glow in both levels."""
    room = (run + floor * 2) // 3
    mix = room * 73856093 ^ floor * 19349663
    return (mix ^ mix >> 13) * 1274126177 % 1009 < 125


def facade(m, ring, inner, loggia, balcony):
    rooms = ROOMS if m.detail else DISTANT
    n = len(ring)
    for i, w in enumerate(m.walls(ring)):
        j = (i + 1) % n
        skin = SHELL if m.detail else FAR[i % 2]
        top = LOGGIAS[0] if i in loggia else HEAD
        w.panel(w.length / 2, SOFFIT, w.length, top - SOFFIT, DEEP if i in balcony else skin, 0)
        w.panel(w.length / 2, HEAD, w.length, PARAPET - HEAD, skin, 0)
        if m.detail:
            w.panel(w.length / 2, HEAD + .5, w.length - .3, 1.45, PANES[2 + i % 2], .07)
        back = m.wall(inner[i], inner[j]) if i in loggia else None
        if back:
            back.panel(back.length / 2, top, back.length, HEAD - top, DEEP, 0)
            for z in LOGGIAS:
                w.panel(w.length / 2, z - .16, w.length, .42, SLAB, .1)
                m.quad((*inner[i], z + .26), (*w.xy(0, .1), z + .26), (*w.xy(w.length, .1), z + .26),
                       (*inner[j], z + .26), SLAB)
                if m.detail:
                    m.quad((*inner[j], z - .16), (*w.xy(w.length, .1), z - .16), (*w.xy(0, .1), z - .16),
                           (*inner[i], z - .16), SLAB)
                    w.panel(w.length / 2, z + .34, w.length, .82, RAIL, .04)
                    w.panel(w.length / 2, z + 1.16, w.length, .09, SILVER, .06)
        for f, z in enumerate(SLABS):
            on = occupied(i, f)
            if not (m.detail or on):
                continue
            face = back if back and z >= LOGGIAS[0] else w
            tone = (i * 29 + f * 47 + i * f * 13) % 23
            paint = rooms[(i + f) % 3] if on else PANES[tone % 6] if tone < 17 else PANES[3]
            if (i in balcony or face is back) and not on:
                paint = PANES[3]
            face.panel(face.length / 2, z + .5, face.length - .3, 2.15, paint, .07)
    # Close the two ends of each stack of loggias.
    for i in loggia:
        for k, start in ((i, True), ((i + 1) % n, False)):
            if (i - 1) % n in loggia if start else k in loggia:
                continue
            a, b = (inner[k], ring[k]) if start else (ring[k], inner[k])
            m.wall(b, a).panel(hypot(a[0] - b[0], a[1] - b[1]) / 2, LOGGIAS[0],
                               hypot(a[0] - b[0], a[1] - b[1]), HEAD - LOGGIAS[0], DEEP, 0)


def balconies(m, ring, balcony):
    """Four slender stacks of projecting slabs, on the flanks of the +X and -X bays."""
    for i in balcony:
        a, b = ring[i], ring[(i + 1) % len(ring)]
        side = 1 if a[0] > 0 else -1
        plan = [a, (18.25 * side, a[1]), (18.25 * side, b[1]), b]
        for z in SLABS[1:]:
            for k, w in enumerate(m.walls(plan)):
                if k == 3:
                    continue
                w.panel(w.length / 2, z - .16, w.length, .42, SLAB, 0)
                if m.detail:
                    w.panel(w.length / 2, z + .34, w.length, .82, RAIL, -.05)
                    w.panel(w.length / 2, z + 1.16, w.length, .09, SILVER, -.02)
            m.cap(plan, z + .26, SLAB)


def crown(m, ring):
    lip = inset(ring, .55)
    m.cap(ring, PARAPET, 'd9ddd9', [lip])
    m.sides(lip[::-1], ROOF, lip[::-1], PARAPET, 'aeb3b0')
    n = 48 if m.detail else 24
    outer = circle(0, 0, DRUM, n)
    m.cap(lip, ROOF, '9da19d', [outer])
    # The screen is an open cylinder. Its louvred panels alternate faintly.
    within = circle(0, 0, DRUM - .28, n)
    for i, (a, b) in enumerate(edges(outer)):
        m.quad((*a, ROOF), (*b, ROOF), (*b, SCREEN), (*a, SCREEN), SCREENS[i % 2])
        if m.detail:
            w = m.wall(a, b)
            w.panel(.07, ROOF, .14, SCREEN - ROOF, 'f0f3ef', .06)
            w.panel(w.length / 2, 125.2, w.length, .12, 'e4e9e6', .05)
    m.sides(within[::-1], 122.9, within[::-1], SCREEN, 'a3b0b0')
    m.cap(outer, SCREEN, 'e1e6e3', [within])
    m.cap(within, 122.9, '858b89')
    m.box(0, 0, 122.9, 10.9, 15.5, CORE - 122.9, 'bfc4c1', top='cdd1ce', bottom=False)
    if not m.detail:
        return
    m.box(0, 0, CORE, 10.3, 14.9, .06, 'b3b9b6', bottom=False)
    # Service gallery and radial steel behind the screen.
    m.cap(within, 125.3, 'b7bdba', [circle(0, 0, 11.75, n)])
    for i in range(28):
        t = tau * (i + .5) / 28
        m.beam((11.9 * cos(t), 11.9 * sin(t), 125.15), (9.75 * cos(t), 9.75 * sin(t), 125.15), .14, 'c5cac6', 4)
    for x, y, w, d, h in ((-7.9, -3.1, 2.2, 4.6, 1.9), (-7.7, 3.2, 2.4, 3.6, 1.5), (7.9, 2.7, 2.2, 5, 2.1),
                          (7.8, -3.6, 2.4, 3.2, 1.6)):
        m.box(x, y, 122.9, w, d, h, '788481', top='a5aeab', bottom=False)


def lobby(m, ring):
    """Tall recessed glazing behind a colonnade that carries the lobes."""
    base = inset(ring, 2.6)
    m.sides(base, -3, base, SOFFIT, DEEP)
    m.cap(ring[::-1], SOFFIT, 'b9bdb9')
    for i, w in enumerate(m.walls(base)):
        street = w.a[1] < 0 and w.b[1] < 0
        if i % 3 != 2:
            w.panel(w.length / 2, .55, w.length - .16, 3.1, warm('7c9a90') if street and i % 2 else PANES[3], .05)
            if m.detail:
                w.panel(w.length / 2, 3.85, w.length - .16, 2.1, PANES[2], .05)
        if m.detail:
            w.panel(w.length / 2, 3.65, w.length, .16, SILVER, .08)
    for sx in (-1, 1):
        for sy in (-1, 1):
            for x, y in ((5.6, 15.75), (12.6, 13.4), (15.6, 6.9)):
                m.column(x * sx, y * sy, -3, .72, SOFFIT + 3, 'c6cccb', 14 if m.detail else 6, cap=False)


def build(m):
    ring = quatrefoil()
    n, half = len(ring), len(QUADRANT) - 1
    # Edge indices of the four concave bays: two edges either side of the +Y
    # and -Y centres, three either side of the wider +X and -X centres.
    loggia = {(c + k) % n for c, r in ((0, 2), (half, 3), (2 * half, 2), (3 * half, 3)) for k in range(-r, r)}
    balcony = [i for i, (a, b) in enumerate(edges(ring))
               if sorted((abs(a[1]), abs(b[1]))) == [9.7, 11.85]]
    inner = inset(ring, 1.8)
    lobby(m, ring)
    facade(m, ring, inner, loggia, balcony)
    balconies(m, ring, balcony)
    # A continuous pale fin marks the right-hand end of every bay.
    for i in loggia:
        if (i + 1) % n not in loggia:
            w = m.wall(ring[i], ring[(i + 1) % n])
            w.box(w.length, SOFFIT, .3, .62, 123.5 - SOFFIT, 'dde2df', .22)
    crown(m, ring)
