"""Salesforce Tower. Local measurements in metres. See source.json."""
from math import cos, radians, sin
from art import along, ceramic, curtain, edges, glass, metal, warm, washed

PLACE = {'name': 'Salesforce Tower',
 'at': [-122.39691235, 37.78979236],
 'angle': 44.962,
 'group': 'attraction',
 'order': 2,
 'view': [0, 0, 143.4, 16.44, 54, 32],
 'detail': 54,
 'replace': [[[-29.99, 27.97], [-30.83, 10.73], [-30.43, -27.87], [30.83, -28.46], [30.24, 28.46]]]}

# Lidar places the finished tower slightly off the older site outline.
CX, CY = -1.6, -1.35
# Height and half width at the sunshade tips, from the lidar slices.
PROFILE = [(0, 26.9), (150, 26.9), (180, 26.4), (203, 25.8), (223, 25.2), (243, 24.3),
           (260, 23.3), (272, 22.2), (278.1, 21.4), (291, 19.9), (300, 18.6), (309, 17.2),
           (317, 15.6), (326, 13.6)]
CROWN, DECK, TOP = 278.1, 324, 326
LOBBY = 11
SHADE = 0.6
FLOOR = 4.5
TURNS = (0, 14, 26, 36, 45, 54, 64, 76)
FULL = [q + t for q in (0, 90, 180, 270) for t in TURNS]


def half(z):
    for (a, r), (b, s) in zip(PROFILE, PROFILE[1:]):
        if z <= b:
            return r + (s - r) * max(0, z - a) / (b - a)
    return PROFILE[-1][1]


def spot(degrees, r):
    """A square with generous round corners."""
    c, s = cos(radians(degrees)), sin(radians(degrees))
    k = r / (abs(c) ** 3.5 + abs(s) ** 3.5) ** (1 / 3.5)
    return (CX + k * c, CY + k * s)


def ring(z, out=0.0):
    return [spot(t, half(z) - SHADE + out) for t in FULL]


def quarters(z, out=0.0):
    """Four crown panels, open for the slot in the middle of each face."""
    r = half(z) - SHADE + out
    paths = []
    for q in (0, 90, 180, 270):
        c, s = cos(radians(q)), sin(radians(q))
        first = (CX + r * c - s, CY + r * s + c)
        last = (CX - r * s + c, CY + r * c + s)
        paths.append([first] + [spot(q + t, r) for t in TURNS[1:]] + [last])
    return paths


def strip(m, low, z, high, top, tint):
    for a, b in zip(low, high):
        for i in range(len(a) - 1):
            m.quad((*a[i], z), (*a[i + 1], z), (*b[i + 1], top), (*b[i], top), tint)


def crown(m):
    scrim = ['b7c6cf', 'bccad2', 'c3cfd6']
    glow = ['c3d3df', 'cad7e0', 'd3dbe0', 'dcdedf', 'e4e0db', 'eae1d6']
    pitch = (DECK - CROWN) / 9
    for i in range(9):
        z, h = CROWN + i * pitch, CROWN + (i + 1) * pitch
        # The artwork lights the six upper storeys. The three below stay quiet.
        paint = ceramic(scrim[i]) if i < 3 else washed(glow[i - 3])
        strip(m, quarters(z), z, quarters(h), h, paint)
        low, high = quarters(z), quarters(h)
        back, over = quarters(z, -0.8), quarters(h, -0.8)
        for j in range(4):
            k = (j + 1) % 4
            m.quad((*back[j][-1], z), (*back[k][0], z), (*over[k][0], h), (*over[j][-1], h), glass('8496a2'))
            m.quad((*low[j][-1], z), (*back[j][-1], z), (*over[j][-1], h), (*high[j][-1], h), ceramic('d9e1e4'))
            m.quad((*back[k][0], z), (*low[k][0], z), (*high[k][0], h), (*over[k][0], h), ceramic('d9e1e4'))
        if m.detail:
            for n in range(3):
                a = z + n * pitch / 3
                b = a + (0.75 if n == 0 else 0.45)
                out = 0.42 if n == 0 else 0.25
                strip(m, quarters(a, out), a, quarters(b, out), b, ceramic('eef1f0'))


def roof(m):
    rim, inner = ring(TOP, 0.2), ring(TOP, -0.9)
    m.sides(ring(DECK, 0.2), DECK, rim, TOP, ceramic('eef1f0'))
    for (a, b), (c, d) in zip(edges(rim), edges(inner)):
        m.quad((*a, TOP), (*b, TOP), (*d, TOP), (*c, TOP), ceramic('eef1f0'))
        m.quad((*d, DECK), (*c, DECK), (*c, TOP), (*d, TOP), ceramic('b9c3c7'))
    wells = [(-7.1, -4.9, -4, 7), (4.9, 7.1, -6, 7), (-1.1, 1.1, 2, 7)]
    holes = [[(CX + a, CY + c), (CX + a, CY + d), (CX + b, CY + d), (CX + b, CY + c)]
             for a, b, c, d in wells]
    m.cap(inner, DECK, '98a4aa', holes)
    for hole in holes:
        m.sides(hole, DECK - 8, hole, DECK, '3c4850')
        m.cap(hole[::-1], DECK - 8, '2b343b')
    # Two parked window washing booms.
    for x, y, long, end in ((9.4, 0.5, 13, 7.5), (-3, -2.5, 12, -9)):
        m.box(CX + x, CY + y, DECK + 0.9, 0.6, long, 0.6, ceramic('e3e6e3'))
        m.box(CX + x, CY + end, DECK, 2.2, 2.6, 2.6, ceramic('d5d0c2'))
    if m.detail:
        for a, b, c, d in wells:
            for x in (a - 0.2, b + 0.2):
                m.box(CX + x, CY + (c + d) / 2, DECK, 0.35, d - c + 0.8, 0.5, ceramic('dfe4e4'))
        for y in (-0.5, -3.5):
            m.box(CX + 0.6, CY + y, DECK, 2.2, 1.8, 1.5, '6d7a82')


def base(m):
    low = ring(0, -0.35)
    m.sides(low, -3, low, LOBBY, glass('52697a'))
    face = ring(0, -0.3)
    # Entrances and lit lobby bays on the three street and plaza sides.
    # The fourth side backs onto the transit center.
    for i, (a, b) in enumerate(edges(face)):
        if i // 8 == 3 and i % 8 > 4 or i // 8 == 2 and i % 8 > 4 or i % 8 in (2, 5):
            continue
        for n in range(2):
            if (i * 3 + n * 5) % 7 in (0, 3):
                continue
            p, q = along(a, b, 0.08 + n * 0.46), along(a, b, 0.46 + n * 0.46)
            m.quad((*p, 0.5), (*q, 0.5), (*q, 6.2), (*p, 6.2), warm('5f7583'))
    sill, lip = ring(0, 0.1), ring(0, 0.75)
    for (a, b), (c, d) in zip(edges(sill), edges(lip)):
        m.quad((*c, LOBBY), (*d, LOBBY), (*d, LOBBY + 0.9), (*c, LOBBY + 0.9), ceramic('eef1f0'))
        if m.detail:
            m.quad((*b, LOBBY), (*d, LOBBY), (*c, LOBBY), (*a, LOBBY), ceramic('c4ced2'))
            m.quad((*c, LOBBY + 0.9), (*d, LOBBY + 0.9), (*b, LOBBY + 0.9), (*a, LOBBY + 0.9), ceramic('eef1f0'))
    if m.detail:
        # Horizontal trusses and slim posts carry the tall lobby glass.
        for z in [6.4]:
            band = ring(0, -0.15)
            m.sides(band, z, band, z + 0.3, ceramic('d3dadd'))
        for i, (a, b) in enumerate(edges(ring(0, -0.1))):
            for t in (0, 0.5):
                x, y = along(a, b, t)
                m.box(x, y, -3, 0.3, 0.3, LOBBY + 3, ceramic('dde3e4'), radians(FULL[i]), bottom=False)


def build(m):
    base(m)
    cuts = [LOBBY] + [z for z, _ in PROFILE if 150 <= z <= CROWN]
    for z, h in zip(cuts, cuts[1:]):
        m.sides(ring(z), z, ring(h), h, curtain('8ba6b6' if m.detail else 'b4c5ce'))
    if m.detail:
        levels = [16.6, 21.5]
        while levels[-1] + FLOOR < CROWN - 2:
            levels.append(levels[-1] + FLOOR)
        for z in levels:
            inner, tip = ring(z), ring(z, SHADE)
            # One projecting blade at each floor, visible from above and below.
            m.sides(inner, z - 0.2, tip, z + 0.1, ceramic('dfe6e8'))
            m.sides(tip, z + 0.1, inner, z + 0.55, ceramic('f1f3f1'))
            light = ring(z + 2.75, 0.22)
            m.sides(light, z + 2.75, light, z + 3, ceramic('e3e9ea'))
        for z, h in zip(cuts, cuts[1:]):
            for a, b, c, d in zip(ring(z), ring(z, 0.4), ring(h), ring(h, 0.4)):
                m.quad((*a, z), (*b, z), (*d, h), (*c, h), ceramic('dfe6e8'))
                m.quad((*b, z), (*a, z), (*c, h), (*d, h), ceramic('dfe6e8'))
    crown(m)
    roof(m)
