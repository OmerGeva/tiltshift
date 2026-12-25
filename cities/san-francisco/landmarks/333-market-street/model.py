"""333 Market Street. Local measurements in metres. See source.json.

+y faces Market Street, +x Beale, -x Fremont and -y the rear plaza.
"""
from art import glass, metal, rectangle, warm

PLACE = {'name': '333 Market Street',
 'at': [-122.39739875, 37.79194268],
 'angle': 44.783,
 'group': 'building',
 'order': 76,
 'view': [0, 0, 72, 17.42, 50, 200],
 'detail': 54,
 'replace': [[[23.52, 17.95], [24.29, 18.71], [23.21, 19.76], [22.53, 19.11], [18.21, 19.77],
              [14.3, 19.12], [13.68, 19.82], [9.75, 19.12], [9.1, 19.84], [8.4, 19.12], [4.55, 19.82],
              [3.86, 19.13], [-0.02, 19.8], [-0.74, 19.13], [-4.62, 19.8], [-8.51, 19.14], [-9.09, 19.83],
              [-9.79, 19.14], [-13.7, 19.82], [-17.63, 19.15], [-18.27, 19.84], [-22.55, 19.16],
              [-23.24, 19.83], [-24.35, 18.75], [-23.51, 17.86], [-23.51, 14.58], [-24.38, 13.75],
              [-23.5, 12.94], [-23.5, 9.94], [-24.37, 9.19], [-23.5, 8.35], [-23.49, 5.46],
              [-24.35, 4.59], [-23.49, 3.77], [-23.49, 0.81], [-24.33, 0.02], [-23.48, -0.83],
              [-23.48, -3.74], [-24.35, -4.51], [-23.48, -5.32], [-23.47, -8.24], [-24.3, -9.03],
              [-23.47, -9.86], [-23.47, -12.88], [-24.3, -13.66], [-23.46, -14.43], [-23.46, -17.85],
              [-24.27, -18.67], [-23.22, -19.69], [-22.41, -18.91], [-18.91, -18.92], [-18.21, -19.7],
              [-17.35, -18.92], [-14.3, -18.93], [-13.63, -19.71], [-9.81, -18.94], [-9.1, -19.74],
              [-8.34, -18.94], [-5.25, -18.95], [-4.49, -19.72], [-3.75, -18.95], [-0.73, -18.96],
              [0.04, -19.77], [0.86, -18.96], [4.6, -19.72], [8.43, -18.98], [9.16, -19.77],
              [9.93, -18.99], [13.73, -19.74], [17.47, -19.0], [18.28, -19.79], [19.02, -19.01],
              [22.46, -19.01], [23.25, -19.84], [24.36, -18.65], [23.68, -17.92], [24.38, -13.7],
              [23.66, -13.01], [24.31, -9.17], [23.64, -8.49], [24.28, -4.6], [23.6, -0.71],
              [24.28, -0.04], [23.58, 3.83], [24.3, 4.54], [23.56, 8.36], [24.3, 9.1], [23.56, 9.87],
              [24.24, 13.64]]]}

# Glass plane and the diamond column grid, both from the survey footprint.
X, NORTH, SOUTH = 23.52, 19.13, -18.95
BAY, TIP, HALF = 4.56, 0.76, 0.72
SOFFIT, DECK, TOP = 5.4, 135.85, 137.05
FLOORS = 32
STOREY = (DECK - SOFFIT) / FLOORS

CONCRETE = 'd8cfc1'


def corners():
    """Chamfered corner piers, counterclockwise from the inner point."""
    for sx, sy, y in ((1, 1, NORTH), (-1, 1, NORTH), (-1, -1, SOUTH), (1, -1, SOUTH)):
        ring = [(sx * (X - 1.05), y - sy * 1.2), (sx * X, y - sy * 1.2),
                (sx * (X + 0.78), y - sy * 0.42), (sx * (X - 0.3), y + sy * 0.7),
                (sx * (X - 1.05), y)]
        yield ring if sx * sy > 0 else ring[:1] + ring[:0:-1]


def room(face, floor, bay):
    """0 dark, 1 or 2 one half of the bay, 3 the whole bay. Same at both levels."""
    # Neighbouring bays on a floor share a tenant, so light them in short runs.
    tenant = (face * 71 + floor * 37 + (bay + floor) // 3 * 53 + floor * floor * 11) % 101
    desk = (face * 29 + floor * 17 + bay * 43 + floor * bay * 7) % 19
    if tenant < 31:
        return 3 if desk < 12 else desk % 3
    return 1 + desk % 2 if desk < 2 else 0


def build(m):
    pane, spandrel = glass('3b4959'), glass('667584')
    shaft = [(-X, SOUTH), (X, SOUTH), (X, NORTH), (-X, NORTH)]
    inner = [(-X + 0.7, SOUTH + 0.7), (X - 0.7, SOUTH + 0.7),
             (X - 0.7, NORTH - 0.7), (-X + 0.7, NORTH - 0.7)]

    # Glass box, carried over an open arcade on the three street sides.
    m.sides(shaft, SOFFIT, shaft, TOP, pane)
    m.quad(*[(*p, SOFFIT) for p in shaft[::-1]], '8d857a')
    m.cap(shaft, TOP, CONCRETE, [inner])
    m.sides(inner[::-1], DECK, inner[::-1], TOP, 'b9b3a8')
    m.cap(inner, DECK, 'b2b2b0')

    lobby = [(-X + 4.2, SOUTH + 0.6), (X - 4.2, SOUTH + 0.6),
             (X - 4.2, NORTH - 4.2), (-X + 4.2, NORTH - 4.2)]
    m.sides(lobby, -3, lobby, SOFFIT, glass('3b4650'))

    for face, wall in enumerate(m.walls(shaft)):
        count = 10 if face % 2 == 0 else 8
        step = BAY if face % 2 == 0 else 4.55
        middle = wall.length / 2
        for i in range(1, count):
            s = middle + (i - count / 2) * step
            a, b, tip, back = (wall.xy(s - HALF), wall.xy(s + HALF),
                               wall.xy(s, TIP), wall.xy(s, -TIP))
            for p, q in ((a, tip), (tip, b)):
                m.quad((*p, -3), (*q, -3), (*q, TOP), (*p, TOP), CONCRETE)
            m.tri((*a, TOP), (*tip, TOP), (*b, TOP), CONCRETE)
            for p, q in ((b, back), (back, a)):
                m.quad((*p, -3), (*q, -3), (*q, SOFFIT), (*p, SOFFIT), CONCRETE)

        for f in range(FLOORS):
            z = SOFFIT + f * STOREY
            wall.panel(middle, z, wall.length, 1.5, spandrel, 0.05)
            for i in range(count):
                use = room(face, f, i)
                if use:
                    s = middle + (i - count / 2 + 0.5) * step
                    # End bays reach only to the corner pier.
                    shift = {1: -0.82, 2: 0.82, 3: 0}[use]
                    wall.panel(s + shift, z + 1.62, 3.0 if use == 3 else 1.36, 2.2,
                               warm('35465a'), 0.05)
        wall.panel(middle, DECK, wall.length, TOP - DECK, spandrel, 0.05)

        if m.detail:
            for i in range(count):
                s = middle + (i - count / 2 + 0.5) * step
                wall.panel(s, SOFFIT, 0.13, TOP - SOFFIT, metal('252d35'), 0.1)
            if face == 1:
                # Open louvres run up one bay near the rear of the Beale side.
                s = middle + (2 - count / 2 + 0.5) * step
                for f in range(10, FLOORS):
                    wall.panel(s, SOFFIT + f * STOREY + 0.2, 2.9, 1.1, '2b343d', 0.13)

    for ring in corners():
        m.sides(ring, -3, ring, TOP, CONCRETE)
        m.cap(ring, TOP + 0.02, CONCRETE)

    if m.detail:
        for face, wall in enumerate(m.walls(lobby)):
            n = round(wall.length / 2.28)
            for i in range(1, n):
                wall.panel(i * wall.length / n, 0, 0.12, SOFFIT, metal('252d35'), 0.05)
            for i in (3, 4, 7, 11, 12):
                if i < n - 1:
                    wall.panel((i + 0.5) * wall.length / n, 0.3, 1.9, 2.7, warm('69604f'), 0.04)

    # Roof. The perimeter track sits just above a slightly darker inner field.
    m.quad(*[(*p, DECK + 0.08) for p in rectangle(0, 0.1, 40.4, 31.6)], 'a3a4a3')
    screen, lid, rim = 'b3b0aa', 'bcbbb8', 'cbc7bf'
    base = DECK
    outline = [(-11.3, -10.3), (1.7, -10.3), (1.7, 4.4), (10.7, 4.4), (10.7, 10.3), (-11.3, 10.3)]
    m.prism(outline, base, 145.25, screen, lid)
    # An open yard notched into the Beale side, closed by a narrow screen.
    m.box(9.95, 1.55, base, 1.5, 5.7, 8.65, screen, top=rim, bottom=False)
    # Sunken cooling plant fills the rear corner.
    yard = [(1.7, -10.3), (10.7, -10.3), (10.7, -1.3), (1.7, -1.3)]
    well = [(2.2, -9.8), (10.2, -9.8), (10.2, -1.8), (2.2, -1.8)]
    m.sides(yard, base, yard, 145.0, screen)
    m.cap(yard, 145.0, rim, [well])
    m.sides(well[::-1], 143.75, well[::-1], 145.0, '7f7d79')
    m.cap(well, 143.75, '6f7376')
    # Lower ledges, access boxes and hatches seen in the lidar returns.
    m.box(11.7, -3.45, base, 2.0, 15.7, 2.55, '9d9a94', bottom=False)
    m.box(18.7, -7.3, base, 4.0, 4.0, 1.4, 'c9d0d4', bottom=False)
    m.box(2.7, -14.8, base, 4.0, 3.2, 1.4, 'c9d0d4', bottom=False)
    if m.detail:
        for x in (4.2, 8.2):
            for y in (-7.8, -3.8):
                m.column(x, y, 143.75, 1.45, 0.5, '8d9498', 14, cap='454c52')
        m.box(15.2, 5.6, base, 3.0, 1.2, 1.3, '8d9498', bottom=False)
        m.box(5.2, 1.6, base, 4.6, 2.6, 1.6, '7d8488', bottom=False)
