"""Salesforce West, 50 Fremont Street. Local metres. See source.json.

+X faces north-west, -X Mission Street, -Y Fremont Street. Heights and corner
steps come from USGS returns. Window sizes and trim are drawn by eye.
"""
from math import hypot
from art import curtain, edges, glass, metal, window

PLACE = {'name': 'Salesforce West',
 'at': [-122.3972556, 37.79051471],
 'angle': 135.065,
 'group': 'building',
 'order': 55,
 'view': [0, 0, 101.4, 17.16, 44, 240],
 'detail': 54,
 'replace': [[[22.69, -18.52], [22.66, -16.92], [25.01, -16.18], [24.97, -14.64], [25.77, -14.68],
              [26.0, -10.16], [26.13, 14.5], [25.28, 14.51], [25.27, 16.06], [23.03, 16.81],
              [23.07, 18.44], [21.51, 18.4], [21.49, 19.13], [-21.29, 19.09], [-21.31, 18.36],
              [-22.87, 18.42], [-23.58, 16.11], [-25.1, 16.06], [-25.12, 14.51], [-26.13, 14.51],
              [-26.07, -14.65], [-25.1, -14.62], [-25.15, -16.15], [-22.81, -16.91], [-22.86, -18.5],
              [-21.27, -18.47], [-21.27, -19.23], [21.11, -19.23], [21.1, -18.46]]]}

STONE, TRIM, JOINT = 'e6dccd', 'eee6d9', 'c3b8aa'
BAY, FLOOR, PANE = 4.72, 4.0, 3.0


def stepped(*quarter):
    """Mirror one stepped corner, listed from the long face to the short one."""
    q = list(quarter)
    return ([(x, -y) for x, y in q] + [(x, y) for x, y in q[::-1]] +
            [(-x, y) for x, y in q] + [(-x, -y) for x, y in q[::-1]])


CURB = stepped((23.9, 19.75), (23.9, 18.9), (26.5, 18.9))
BASE = stepped((21.6, 19.75), (21.6, 18.9), (24.1, 18.9), (24.1, 17.1), (26.5, 17.1))
SHAFT = stepped((21.35, 19.2), (21.35, 16.9), (23.7, 16.9), (23.7, 14.6), (26, 14.6))
UPPER = stepped((16.7, 19.2), (16.7, 16.9), (19.0, 16.9), (19.0, 14.6), (21.35, 14.6),
                (21.35, 12.25), (23.7, 12.25), (23.7, 9.9), (26, 9.9))
CROWN = stepped((16.7, 14.7), (16.7, 12.3), (19.3, 12.3), (19.3, 9.9), (21.9, 9.9))
RIM = stepped((16.2, 14.2), (16.2, 11.8), (18.8, 11.8), (18.8, 9.4), (21.4, 9.4))
WELL = [(-21, -7), (-9, -7), (-9, 7), (-21, 7)]
SHOULDER, TERRACE, PARAPET, ROOF, TOP = 115, 171.2, 173.4, 181.9, 183


def build(m):
    sheen = curtain('6f95a3')
    dark, shop = glass('4d6873'), glass('3f5058')
    occupied = window('5f7880')
    vent, blade = metal('5d5a57'), metal('8b8781')
    deck = 'cfcac1'

    def busy(face, row, bay):
        """Small groups of rooms, fixed at both detail levels."""
        group = (face * 37 + row * 53 + (bay + row) // 2 * 29 + row * row * 7) % 41
        return group < 8 and (row * 5 + bay * 3 + face) % 7 != 0

    def shaft(ring, z, top):
        """Stone broad faces. Glazed notches with a stone fin on each outer edge."""
        for i, (a, b) in enumerate(edges(ring)):
            wall = m.wall(a, b)
            size = wall.length
            if size > 5:
                wall.panel(size / 2, z, size, top - z, STONE, 0)
                continue
            before = ring[i - 1]
            turn = (a[0] - before[0]) * (b[1] - a[1]) - (a[1] - before[1]) * (b[0] - a[0])
            fin = .55
            wall.panel(fin / 2 if turn > 0 else size - fin / 2, z, fin, top - z, TRIM, 0)
            wall.panel((size + fin) / 2 if turn > 0 else (size - fin) / 2,
                       z, size - fin, top - z, sheen, 0)

    def broad(ring):
        return [m.wall(a, b) for a, b in edges(ring) if hypot(b[0] - a[0], b[1] - a[1]) > 15]

    def rooms(ring, rows, first):
        for face, wall in enumerate(broad(ring)):
            bays = int(wall.length / BAY + .05)
            for row, z in enumerate(rows, first):
                for bay in range(bays):
                    s = wall.length / 2 + (bay - (bays - 1) / 2) * BAY
                    # Count from the centre so rooms line up through the shoulder.
                    place = bay + (9 - bays) // 2
                    wall.panel(s, z, PANE, 2, occupied if busy(face, row, place) else dark, .1)

    # Street base. The lower corner blocks stop below the main parapet.
    m.sides(CURB, -3, CURB, 9.9, STONE)
    m.cap(CURB, 9.9, TRIM)
    m.sides(BASE, 9.9, BASE, 12.4, STONE)
    m.cap(BASE, 12.4, TRIM)
    for wall in broad(CURB):
        bays = 9 if wall.length > 40 else 6
        for bay in range(bays):
            s = wall.length / 2 + (bay - (bays - 1) / 2) * BAY
            entry = wall.a[1] < 0 and wall.b[1] < 0 and abs(bay - 4) < 3
            wall.panel(s, 6.1 if entry else 5.4, 3.2, 2.2 if entry else 2.8, dark, .1)
            wall.panel(s, .25, 4.1 if entry else 3.2, 4.8 if entry else 3.3,
                       occupied if entry and bay % 2 == 0 else shop, .1)
    m.box(0, -21.3, 5.3, 24, 3.4, .5, metal('b9b8b2'))

    shaft(SHAFT, 12.4, SHOULDER)
    m.cap(SHAFT, SHOULDER, deck)
    shaft(UPPER, SHOULDER, PARAPET)

    # Surveyed four-metre floors, interrupted by the tall mechanical louvres.
    rooms(SHAFT, [12.55] + [12.25 + FLOOR * i for i in range(1, 13)], 0)
    rooms(SHAFT, [70.7 + FLOOR * i for i in range(11)], 13)
    rooms(UPPER, [114.7 + FLOOR * i for i in range(14)], 24)
    for wall in broad(SHAFT):
        bays = int(wall.length / BAY + .05)
        for bay in range(bays):
            s = wall.length / 2 + (bay - (bays - 1) / 2) * BAY
            wall.panel(s, 62.3, PANE, 8.3, vent, .1)
            if m.detail:
                for i in range(6):
                    wall.panel(s + (i - 2.5) * .48, 62.3, .15, 8.3, blade, .2)

    # Shaft parapet, the shallow central tier and the set-back crown.
    m.sides(UPPER[::-1], TERRACE, UPPER[::-1], PARAPET, TRIM)
    m.cap(UPPER, TERRACE, deck)
    for x, y, w, d in ((0, 15.7, 29, 2), (0, -15.7, 29, 2), (22.65, 0, 1.5, 15.2), (-22.65, 0, 1.5, 15.2)):
        m.box(x, y, TERRACE, w, d, 179.7 - TERRACE, STONE, top=TRIM, bottom=False)
    m.sides(CROWN, TERRACE, CROWN, TOP, STONE)
    m.cap(CROWN, TOP, TRIM, [RIM])
    m.sides(RIM[::-1], ROOF, RIM[::-1], TOP, TRIM)
    m.cap(RIM, ROOF, deck, [WELL])

    # Cooling equipment sits down in an open well toward Mission Street.
    m.sides(WELL[::-1], 176, WELL[::-1], ROOF, 'aaa59d')
    m.cap(WELL, 176, '8d8b87')
    m.box(-15.5, 0, 176, 5, 9.4, 4.6, metal('8f9694'), bottom=False)
    m.box(7.5, 1, ROOF, 7, 9.5, 1.1, 'c4beb4', bottom=False)
    m.box(-2, 9.5, ROOF, 8, 4.5, 1.1, 'c4beb4', bottom=False)
    if m.detail:
        for i in (-1, 0, 1):
            m.column(-15.5, i * 3.05, 180.6, 1.25, .5, metal('566064'), 12, cap=metal('343c40'))
    for x, y, w, d, h in ((15.5, 4, 3, 2, 4.4), (15.5, -3, 3, 3, 4.4), (4.5, -8, 3, 2.4, 3.3)):
        m.box(x, y, ROOF, w, d, h, metal('a4a8a5'), bottom=False)
    if not m.detail:
        return
    # Panel joints between structural bays.
    for ring, z, top in ((SHAFT, 12.4, SHOULDER), (UPPER, SHOULDER, PARAPET)):
        for wall in broad(ring):
            bays = int(wall.length / BAY + .05)
            for i in range(1, bays):
                wall.panel(wall.length / 2 + (i - bays / 2) * BAY, z, .16, top - z, JOINT, .07)
