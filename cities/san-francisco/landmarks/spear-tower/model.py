"""Spear Tower. Local measurements in metres. See source.json.

+X runs northwest along Spear Street, +Y faces southwest onto the street.
A dark glass core sits behind a white frame of broad columns and thin spandrels.
"""
from random import Random
from art import edges, glass, lit, metal, window

RING = [(-26.53, -17.89), (25.82, -17.89), (26.53, 17.89), (-26.13, 17.88)]
PLACE = {'name': 'Spear Tower',
 'at': [-122.39450965, 37.79330156],
 'angle': 135.391,
 'group': 'building',
 'order': 60,
 'view': [0, 0, 80, 17.12, 54, -103],
 'detail': 54,
 'replace': [[list(p) for p in RING]]}

# Surveyed heights above the street.
ROOF = 172.4
FLOOR = 3.81
FASCIA = 168.8
PODIUM = 25.4
# Underside of each spandrel and its depth. The podium roofline has a deeper one.
BANDS = ([(5.0, .9), (9.6, 1.6), (14.0, 1.05), (17.8, 1.05), (21.6, 1.05), (PODIUM, 1.9), (30.1, 1.05)]
         + [(33.97 + FLOOR * i, 1.05) for i in range(35)])
DEPTH = .75      # glass behind the face of the columns
SPANDREL = .2    # spandrels behind the face of the columns
COLUMN = 1.35


def inset(ring, d):
    """Move the edges of a convex, nearly rectangular ring inward."""
    out = []
    n = len(ring)
    for i in range(n):
        (ax, ay), (bx, by), (cx, cy) = ring[i-1], ring[i], ring[(i+1) % n]
        u, v = bx-ax, by-ay
        p, q = cx-bx, cy-by
        k, l = (u*u+v*v)**.5, (p*p+q*q)**.5
        # Points (x, y) with cross(edge, point-start) equal to d * length.
        c1, c2 = d*k + u*ay - v*ax, d*l + p*by - q*bx
        det = u*q - v*p
        out.append(((p*c1 - u*c2) / det, (q*c1 - v*c2) / det))
    return out


def facade(m, stone, mullion):
    # Paler panes and fuller spandrels keep the overview from sparkling.
    dark = glass('263039' if m.detail else '434d57')
    louver = metal('59605f')
    core = inset(RING, DEPTH)
    m.sides(core, -3, core, BANDS[-1][0] + .5, dark)
    m.sides(core, BANDS[-1][0] + .5, core, FASCIA + .1, louver)
    rooms = [window(c) for c in ('36342f', '3b372f', '2f373d')]
    for side, w in enumerate(m.walls(RING)):
        bays = 6 if w.length > 40 else 4
        step = (w.length - COLUMN) / bays
        half = COLUMN / 2

        # Spandrels run unbroken behind the columns. Their tops catch the sun.
        for z, h in BANDS:
            a, b = half, w.length - half
            h += 0 if m.detail else .3
            m.quad(w.pt(a, z, -SPANDREL), w.pt(b, z, -SPANDREL),
                   w.pt(b, z+h, -SPANDREL), w.pt(a, z+h, -SPANDREL), stone)
            m.quad(w.pt(a, z+h, -SPANDREL), w.pt(b, z+h, -SPANDREL),
                   w.pt(b, z+h, -DEPTH), w.pt(a, z+h, -DEPTH), stone)

        for i in range(bays + 1):
            s = half + step * i
            a, b = s - half, s + half
            m.quad(w.pt(a, -3), w.pt(b, -3), w.pt(b, FASCIA), w.pt(a, FASCIA), stone)
            if i:
                m.quad(w.pt(a, -3, -DEPTH), w.pt(a, -3), w.pt(a, FASCIA), w.pt(a, FASCIA, -DEPTH), stone)
            if i < bays:
                m.quad(w.pt(b, -3), w.pt(b, -3, -DEPTH), w.pt(b, FASCIA, -DEPTH), w.pt(b, FASCIA), stone)

        # Occupied rooms fill part of a bay. The same ones burn at both scales.
        rng = Random(601 + side)
        clear = step - COLUMN
        for (z, h), (top, _) in zip(BANDS[1:], BANDS[2:]):
            busy = rng.choice((.1, .16, .2, .28, .42))
            for i in range(bays):
                if rng.random() > busy:
                    continue
                first, count = rng.choice(((0, 4), (0, 2), (2, 2), (1, 2), (0, 3), (3, 1)))
                left = COLUMN + step * i + clear * first / 4
                width = clear * count / 4
                w.panel(left + width/2, z + h, width, top - z - h, rng.choice(rooms), -DEPTH + .06)
        # Lobby light on the Spear Street front.
        if side == 2:
            for i in (2, 3):
                w.panel(COLUMN + step * i + clear/2, .4, clear * .8, 3.6, lit('d9b27c'), -DEPTH + .06)

        if m.detail:
            for i in range(bays):
                for j in range(1, 4):
                    w.panel(COLUMN + step * i + clear * j / 4, .1, .13, BANDS[-1][0], mullion, -DEPTH + .12)
                for j in range(1, 6):
                    w.panel(COLUMN + step * i + clear * j / 6, BANDS[-1][0] + 1.1, .16,
                            FASCIA - BANDS[-1][0] - 1.1, mullion, -DEPTH + .12)

    # The deep fascia hides the roof edge. Its underside shades the louvers.
    m.sides(RING, FASCIA, RING, ROOF, stone)
    for (a, b), (c, d) in zip(edges(RING), edges(core)):
        m.quad((*c, FASCIA), (*d, FASCIA), (*b, FASCIA), (*a, FASCIA), stone)


def rooftop(m, stone):
    ledge = 'c3cacd'
    gravel = 'd8cfbb'
    steel = '8f989b'
    shade = '59626a'
    # A chamfered recess sits three metres inside the parapet.
    deck, west, east, south, c, split = ROOF - .15, -23.4, 23.4, 14.9, 4, 11.1
    octagon = [(west+c, -south), (east-c, -south), (east, -south+c), (east, south-c),
               (east-c, south), (west+c, south), (west, south-c), (west, -south+c)]
    m.cap(RING, ROOF, ledge, [octagon[::-1]])
    m.sides(octagon[::-1], deck, octagon[::-1], ROOF, ledge)
    plateau = [(west+c, -south), (split, -south), (split, south), (west+c, south),
               (west, south-c), (west, -south+c)]
    m.cap(plateau, deck, gravel)

    # The northwest end drops seven metres to the cooling tower floor.
    well = [(split, -south), (east-c, -south), (east, -south+c), (east, south-c),
            (east-c, south), (split, south)]
    m.sides(well[::-1], 165, well[::-1], deck, steel)
    m.cap(well, 165, shade)
    for y in (-5.15, 4.8):
        m.box(17.75, y, 165, 7.3, 7.8, 8.7, steel, top='aeb3ad', bottom=False)
        for v in (-1.95, 1.95):
            m.column(17.75, y+v, 173.7, 1.65, .22, shade, 16 if m.detail else 8)
            if m.detail:
                m.column(17.75, y+v, 173.92, .42, .12, metal('b2b6af'), 8)
                for a, b in (((-1.55, 0), (1.55, 0)), ((0, -1.55), (0, 1.55))):
                    m.beam((17.75+a[0], y+v+a[1], 174), (17.75+b[0], y+v+b[1], 174), .07, steel, 4)

    # Elevator penthouse, off centre toward the southwest face, with a raised curb.
    m.box(-.1, -.5, deck, 23.4, 13.8, 176.9-deck, 'dcd4c3', bottom=False, top='e4dcc9')
    m.box(-2, 2.3, 176.9, 3.6, 3, .8, steel, bottom=False)
    if m.detail:
        m.box(-2, 2.3, 177.7, 1.8, 1.5, .12, shade, bottom=False)
        for x, y, w, d in ((-.1, 4.3, 20, .25), (-.1, -4.3, 20, .25), (-10, 0, .25, 8.4), (9.8, 0, .25, 8.4)):
            m.box(x, y, 176.9, w, d, .75, stone, bottom=False)
        for x in (-6.5, 4.5):
            m.box(x, -1.2, 176.9, 2.2, 1.6, .9, steel, bottom=False)

    # Antennas stand along the penthouse walls. Thicker at a distance.
    for x, y, top in ((-3.5, 6.1, 184.2), (-2, -6.2, 183.7), (3, -6.2, 183.7), (11, -4, 183.3),
                      (5, 6.1, 181.7), (9.5, 6.1, 181.5)):
        m.column(x, y, 176.9, .11 if m.detail else .17, top-176.9, metal('d5d8d6'), 5 if m.detail else 3)


def build(m):
    stone = 'eeebe3'
    facade(m, stone, metal('3b4245'))
    rooftop(m, stone)
