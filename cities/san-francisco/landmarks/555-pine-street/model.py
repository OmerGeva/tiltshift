"""555 Pine Street, a telephone switching tower. Metres; see source.json.

+Y faces Pine Street and St. Mary's Square. The street falls to the east.
Tower, wing, floor bands, fin module and rooftop units follow the laser survey.
"""
from art import ashlar, glass, lit, metal, window

PLACE = dict(
    name='555 Pine Street', at=[-122.4050393, 37.7913519], angle=8.8,
    group='building', order=80, detail=52,
    view=[2, 2, 42, 17.75, 57, 141],
    # The survey block also spans the service yard on the southwest.
    replace=[[(31.4, 16.5), (-28, 16.5), (-27.85, -25.2), (-12.75, -24.7), (-12.65, -14.9),
              (-14.9, -14.8), (-14.75, -8), (-6.4, -8.6), (-6.4, -14), (29.2, -13.5), (29.2, -8.85), (31.3, -8.9)]])

TILE = ashlar('dad6cb')        # pale terra-cotta tile on the blind end walls
GRANITE = '7d7f86'
FIN = metal('24262b')
COPING = 'c9c8c3'
MEMBRANE = 'd6d6d1'
WELL = 'c2c3bf'
CONCRETE = 'a8a298'
DARK = glass('2c3744')
MULLION = metal('30333a')
ROOMS = [window('5b6470'), window('4c5a68')]
STEEL = metal('9ea4a7')

BASE = -5.0
TOP, DECK, PIT = 93.3, 92.53, 89.55
WING_TOP, WING_DECK = 86.35, 85.8
X0, X1, N, S = -28.0, 31.4, 16.12, -8.6
WX0, WX1, WS = -4.8, 29.25, -14.2
BAY = 3.277
GLASS_H = 1.2


def sill(k):
    return 8.45 + 5.48*k


def occupied(face, k, i):
    """Few rooms are lit: most of the floors hold equipment."""
    n = (face*37 + k*59 + i*83 + k*i*17 + (k*k*7) % 31) % 97
    return n < 9


def facade(m, wall, first, bays, rows, face, low, high, west=0):
    """Fins between bays, with a shallow glazed strip at each floor.

    `first` is the distance along the wall to the first fin.
    """
    lit_out = .035
    for k in rows:
        z = sill(k)
        run = 0
        for i in range(bays+1):
            if i < bays and not occupied(face, k, i):
                continue
            if i > run:
                w = (i-run)*BAY
                wall.panel(first+run*BAY+w/2, z, w, GLASS_H, DARK, lit_out)
            if i < bays:
                wall.panel(first+(i+.5)*BAY, z, BAY, GLASS_H, ROOMS[(i+k) % 2], lit_out)
            run = i+1
        if m.detail:
            wall.box(first+bays*BAY/2, z-.12, bays*BAY, .16, .12, MULLION, .08)
    for i in range(bays+1):
        s = first+i*BAY
        bottom = low(s) if callable(low) else low
        # Three outward faces and a cap; the back stays inside the wall.
        a, b = s-.24, s+.24
        for u, v, p, q in ((a, a, 0, .42), (a, b, .42, .42), (b, b, .42, 0)):
            m.quad(wall.pt(u, bottom, p), wall.pt(v, bottom, q),
                   wall.pt(v, high, q), wall.pt(u, high, p), FIN)
        m.quad(wall.pt(a, high, 0), wall.pt(a, high, .42),
               wall.pt(b, high, .42), wall.pt(b, high, 0), FIN)
        if m.detail and i < bays:
            for k in rows:
                wall.panel(s+BAY*.36, sill(k), .1, GLASS_H, MULLION, .075)


def side(m, a, b, z, top, tint):
    m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)


def rect(x0, x1, y0, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def inner(m, ring, z, top, tint):
    m.sides(ring[::-1], z, ring[::-1], top, tint)


def dish(m, x, y, z, r, foot):
    m.beam((x, y, foot), (x, y, z), .16, STEEL, 5)
    n = 12 if m.detail else 8
    # A drum-backed dish facing the sky, as the roof returns show.
    m.column(x, y, z-.55, r*.35, .9, 'e6e6e2', n, r, cap='f0f0ec')


def tower(m):
    side(m, (X0, N), (X0, S), BASE, TOP, TILE)
    side(m, (X1, S), (X1, N), BASE, TOP, TILE)
    north = m.wall((X1, N), (X0, N))
    side(m, north.a, north.b, BASE, TOP, GRANITE)
    side(m, (X0, S), (WX0, S), BASE, TOP, GRANITE)
    side(m, (WX0, S), (WX1, S), WING_DECK, TOP, GRANITE)
    side(m, (WX1, S), (X1, S), BASE, TOP, GRANITE)

    # First fin at x = 31.29 beside the east end wall, eighteen bays west.
    # Fins stop above the entrance hood on the second bay from the east.
    def foot(s):
        return 7.1 if 6 < s < 7 else -4.2 + max(0, s)*.128
    facade(m, north, .21, 18, range(15), 1, foot, TOP-.35)
    facade(m, m.wall((X0, S), (WX0, S)), .3, 7, range(15), 2, 2.4, TOP-.35)

    # Wing: ten bays, its lower storeys hidden by the older Bush Street block.
    side(m, (WX0, S), (WX0, WS), BASE, WING_TOP, TILE)
    side(m, (WX1, WS), (WX1, S), BASE, WING_TOP, TILE)
    south = m.wall((WX0, WS), (WX1, WS))
    side(m, south.a, south.b, BASE, WING_TOP, GRANITE)
    facade(m, south, .72, 10, range(4, 14), 3, 27.5, WING_TOP-.25)
    m.cap(rect(WX0+.45, WX1-.45, WS+.45, S), WING_DECK, MEMBRANE)
    for a, b, c, d in ((WX0, WX1, WS, WS+.45), (WX0, WX0+.45, WS+.45, S), (WX1-.45, WX1, WS+.45, S)):
        m.cap(rect(a, b, c, d), WING_TOP, COPING)
    side(m, (WX1-.45, WS+.45), (WX0+.45, WS+.45), WING_DECK, WING_TOP, COPING)
    side(m, (WX0+.45, WS+.45), (WX0+.45, S), WING_DECK, WING_TOP, COPING)
    side(m, (WX1-.45, S), (WX1-.45, WS+.45), WING_DECK, WING_TOP, COPING)


def roof(m):
    outline = rect(X0, X1, S, N)
    lip = rect(X0+.6, X1-.6, S+.6, N-.6)
    pit = [(-24.9, 4.4), (24, 4.4), (24, 10), (28.2, 10), (28.2, 15.05), (-24.9, 15.05)]
    slot = rect(-20.5, -1.9, -7.55, -5.45)
    m.cap(outline, TOP, COPING, [lip])
    inner(m, lip, DECK, TOP, COPING)
    m.cap(lip, DECK, MEMBRANE, [pit, slot])
    inner(m, pit, PIT, DECK, COPING)
    m.cap(pit, PIT, WELL)
    inner(m, slot, 88.65, DECK, COPING)
    m.cap(slot, 88.65, '8f9290')

    # Two cooling units, side by side in the sunken plant court.
    for y, d in ((12.6, 4.9), (6.9, 4.2)):
        m.box(17.95, y, PIT, 4.6, d, 4.15, metal('b5b9b8'), bottom=False)
        for x in (16.85, 19.05):
            m.column(x, y, 93.7, .85, .35, '41474b', 12 if m.detail else 6)
    # Hatch house, three dishes on a rack, corner mast and the south davit.
    m.box(-15.9, 1.9, DECK, 2.6, 3.2, 1.85, 'dcdcd7', bottom=False)
    for x, r in ((-22.3, 1.35), (-13.9, 1.35), (-17.1, .75)):
        dish(m, x, 5.85 if r > 1 else 5.5, 97.35 if r > 1 else 96.6, r, PIT)
    for z in (95.3, 97.1):
        m.beam((-22.9, 4.35, z), (-12.2, 4.35, z), .12, STEEL, 4)
    for x in (-22.8, -17.5, -12.3):
        m.beam((x, 4.2, DECK), (x, 4.35, 97.1), .12, STEEL, 4)
    m.beam((-27.0, 10.1, DECK), (-27.0, 10.1, 97.4), .11, STEEL, 5)
    m.beam((-16.8, -3.2, 93.9), (-16.8, -12.4, 93.9), .3, STEEL, 4)
    m.box(-16.8, -5, DECK, 1, 1.6, 1.2, STEEL, bottom=False)

    if m.detail:
        for x in (-16.9, -14.5, -8):          # beams across the south slot
            m.box(x, -6.5, 92.05, .55, 2.1, .48, COPING)
        for i, y in enumerate((7.3, 9.1, 11, 13.2)):     # condenser pipework
            m.beam((15.6, y, 90.9), (11.8+.7*(i % 2), y, 90.9), .16, metal('a58e63'), 5)
            m.beam((11.8+.7*(i % 2), y, 90.9), (11.8+.7*(i % 2), y, PIT), .16, metal('a58e63'), 5)
        for y in (12.6, 6.9):
            for z in (90.4, 91.4, 92.4):
                m.box(17.95, y, z, 4.7, (4.9 if y > 10 else 4.2)+.1, .22, '777d7f', top=False, bottom=False)
        for x, y, w, d, h in ((-5, 9.5, 3.2, 1.6, 1), (4, 12.6, 1.4, 1.4, .9),
                              (26.4, 13, 1.6, 1.2, 1.1), (22.3, 7, 1, 2.6, .9)):
            m.box(x, y, PIT, w, d, h, metal('aeb3b2'), bottom=False)
        for x, y in ((6, -2), (13, 1.5), (22, -4)):
            m.box(x, y, DECK, .8, .8, .45, 'aeb1ad', bottom=False)
        for x in (3, 15):
            m.box(x, -11.4, WING_DECK, .8, .8, .5, 'aeb1ad', bottom=False)


def street(m):
    wall = m.wall((X1, N), (X0, N))
    # Entrance: blank concrete hood over a dark recess, in the second bay.
    # Local +s runs west, so the bay centre lies 5.13 m from the corner.
    s = 5.13
    m.box(X1-s, N+.45, 1.1, 2.76, .9, 6, CONCRETE)
    wall.panel(s, -3.5, 2.76, 4.6, '14161a', .05)
    wall.panel(s, -2.1, 2.2, 2.9, glass('303c45'), .09)
    # Its downlight and the narrow service door at the upper end.
    wall.panel(s, .85, 1.5, .16, lit('ffd9a0'), .13)
    m.light(X1-s, N+1.2, .6, 4.5, 'ffcf94')
    wall.panel(51, 4.1, 1.5, 2.2, metal('454a50'), .05)
    if m.detail:
        wall.panel(s, -2.1, .08, 2.9, STEEL, .12)
        # Panel joints between the street and the first window strip.
        for z in (.9, 3.4, 5.9):
            for i in range(18):
                a = .21+i*BAY
                if i != 1 and z > -2.6+a*.128:
                    wall.panel(a+BAY/2, z, BAY-.48, .04, '3c3e43', .03)


def yard(m):
    """The walled service yard, on a deck above the lower ground south."""
    m.prism(rect(-28, -10.5, -26.2, S), BASE, 2.4, CONCRETE, '8b8d8c')
    m.box(-27.75, -17.4, 2.4, .35, 17.6, 3.5, TILE, bottom=False)
    for x, y, w, d, h, tint in ((-13.1, -17.5, 2.5, 2.7, 5, STEEL),
                                (-12.5, -20.7, 3, 2.3, 4, metal('b7b9b5')),
                                (-12, -23.8, 2.1, 2.5, 3.1, metal('8f9695')),
                                (-11, -10.9, .8, 2.7, 6, STEEL),
                                (-11.05, -16.1, 1.1, 6.4, 25.1, 'b9b2a4')):
        m.box(x, y, 2.4, w, d, h, tint, bottom=False)
    if m.detail:
        m.box(-22.5, S-.1, 2.4, 6, .2, 3.6, metal('3d4247'), bottom=False)   # dock shutter
        for x in (-25, -21.7, -18.4):
            m.box(x, -21.5, 2.41, .12, 5, .03, 'd9d6c4', bottom=False)


def build(m):
    tower(m)
    roof(m)
    street(m)
    yard(m)
