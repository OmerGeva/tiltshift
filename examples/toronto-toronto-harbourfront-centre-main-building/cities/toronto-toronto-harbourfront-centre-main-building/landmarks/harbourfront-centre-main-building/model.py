"""Harbourfront Centre Main Building, 235 Queens Quay West, Toronto.

Local frame: Queens Quay on -Y, the lake on +Y, Ontario Square on -X.
"""
from math import cos, pi, sin

from art import brick, glass, metal, standing_seam, warm


OUTLINE = [(-26.3, -44.1), (-23, -44.2), (-23, -45.3), (-21.9, -46.4), (5, -48.1),
           (6.3, -46.7), (34.2, -46.9), (34.3, -28.3), (14.5, -28.2), (14.4, 26.9),
           (10.8, 26.9), (10.9, 57.2), (-6.2, 57.5), (-6.3, 51.4), (-22, 51.4),
           (-22, 32.1), (-20.7, 32.1), (-20.7, 27), (-27, 27), (-27, -28.3), (-26.3, -28.3)]

PLACE = dict(name="Harbourfront Centre Main Building", at=[-79.382943360, 43.638897003],
             group="attraction", angle=196.66, view=[-3, 2, 5, 18.6, 57, -116],
             detail=110, replace=[OUTLINE],
             lot=dict(ground=[(-28, -45.2), (-24, -45.4), (-22.3, -47.4), (5.4, -49.1),
                              (6.8, -47.8), (35.2, -47.9), (35.3, -27.3), (15.5, -27.2),
                              (15.4, 27.9), (11.9, 27.9), (11.9, 58.3), (-7.2, 58.5),
                              (-7.3, 52.4), (-23, 52.4), (-23, 31.1), (-21.7, 31.1),
                              (-21.7, 28), (-28, 28)], surface="plaza"))

CHARCOAL = brick("41444d")
BLACK = "2b2d33"
WHITE = "eceae4"
COPING = metal("e6e8e6")
CORRUGATED = metal("b4b9bc")
GROOVE = metal("979da1")
SEAM = standing_seam("c3c8c5")
GRAVEL = "a49d91"
PALE_ROOF = "bfc1bc"
GREY = "85888b"
RED = "c02a37"
GLASS = glass("4d7f7c")
DARK = glass("35444d")
FRAME = metal("cfd6d4")
SOLAR = glass("27344f")
DUCT = metal("25272b")
WHITE_DUCT = metal("dedfd9")
STEEL = metal("a8adab")
SIGN = metal("202329")
PLUM = "4b3a68"
LIT = warm("e9c58e")


def occupied(seed, i):
    return (seed * 7 + i * 5 + i * i * 3) % 11 < 3


def glaze(m, face, start, end, z, h, n, seed, tint=GLASS, transom=False, out=.06):
    """One dark sheet with a few occupied rooms. The same rooms glow at every distance."""
    face.panel((start + end) / 2, z, end - start, h, tint, out)
    w = (end - start) / n
    for i in range(n):
        if occupied(seed, i):
            face.panel(start + (i + .5) * w, z + .12, w - .16, h * (.47 if transom else 1) - .24, LIT, out + .05)
    if m.detail:
        for i in range(n + 1):
            face.panel(start + i * w, z, .11, h, FRAME, out + .1)
        if transom:
            face.panel((start + end) / 2, z + h * .5, end - start, .11, FRAME, out + .11)


def grooves(m, face, start, end, z, top, step=1.1):
    if m.detail:
        while z < top:
            face.panel((start + end) / 2, z, end - start, .07, GROOVE, .035)
            z += step


def coping(m, ring, z, tint=COPING, t=.3):
    """Vertical band flush with the parapet top."""
    for face in m.walls(ring):
        face.panel(face.length / 2, z - t, face.length + .1, t, tint, .07)


def flag(m, x, y, z, h):
    m.beam((x, y, z), (x, y, z + h), .07, STEEL, 5)
    # Red, white, red only. The leaf is too small to read and stays out.
    for a, b, tint in ((0, .5, "c8242f"), (.5, 1.5, "f1efe9"), (1.5, 2, "c8242f")):
        p = [(x + a, y + .1 * a, z + h - 1.15), (x + b, y + .1 * b, z + h - 1.15),
             (x + b, y + .1 * b, z + h - .15), (x + a, y + .1 * a, z + h - .15)]
        m.quad(*p, tint)
        m.quad(*p[::-1], tint)


def street_block(m):
    """Painted brick, three floors on Queens Quay with a rounded east corner."""
    r, steps = 3.0, 7 if m.detail else 5
    corner = [(-20 - r * cos(pi / 2 * i / steps), -43.3 - r * sin(pi / 2 * i / steps))
              for i in range(steps + 1)]
    west = [(3.4, -48), (4.9, -47.8), (5.9, -47.2), (6.3, -46.2)]
    ring = corner + west + [(10.9, -46.2), (11, -28.35), (3.9, -28.35), (3.9, -40.6), (-23, -40.6)]
    m.prism(ring, 0, 13.3, CHARCOAL, cap=PALE_ROOF)
    coping(m, ring, 13.3)

    street = m.wall(corner[-1], west[0])
    n = 4
    bay = (street.length - 1.2) / n
    for i in range(n):
        s = .6 + i * bay
        for floor, z in enumerate((5.4, 8.75)):
            glaze(m, street, s + .4, s + bay - .4, z, 2.35, 4, 3 + i * 3 + floor * 5, DARK)
            if m.detail:
                street.box(s + bay / 2, z - .2, bay - .6, .3, .18, BLACK, .08)
        # Display windows hold a plain tint. Their printed graphics are left out.
        street.panel(s + bay / 2, .8, bay - .9, 3.3, PLUM if i != 1 else DARK, .06)
        if m.detail:
            for j in range(1, 3):
                street.panel(s + .45 + (bay - .9) * j / 3, .8, .1, 3.3, SIGN, .1)
    street.box(street.length / 2, 11.35, street.length - 1, .25, 1.45, SIGN, .12)

    side = m.wall((-23, -40.6), (-23, -43.3))
    for z in (5.4, 8.75):
        side.panel(1.2, z, 1.5, 2.3, DARK, .06)

    # Lower service well behind the street range.
    well = [(-23, -40.6), (3.9, -40.6), (3.9, -28.35), (-23, -28.35)]
    m.prism(well, 0, 9.1, CHARCOAL, cap=GRAVEL)
    east = m.wall((-23, -28.35), (-23, -40.6))
    east.panel(east.length / 2, 8.85, east.length, .25, COPING, .07)
    for i, s in enumerate((2, 5, 8, 10.8)):
        east.panel(s, 6.5, 1.3, 1.5, LIT if i == 2 else DARK, .06)
    m.box(-9, -35.6, 9.1, 9.5, 2.9, 2.2, STEEL, bottom=False)
    m.box(-18.8, -37.6, 9.1, 3.1, 3.4, 2.5, STEEL, bottom=False)
    for path in ([(-16.5, -33), (-4, -33), (-1.2, -35), (-1.2, -38.6)],
                 [(-16.6, -38.5), (-6, -38.5), (-3.2, -37)]):
        m.rail([(x, y, 10.1) for x, y in path], .5, WHITE_DUCT, 6 if m.detail else 4)
    if m.detail:
        for x in (-12.5, -9, -5.5):
            m.column(x, -35.6, 11.3, .85, .3, DUCT, 8)
        for x in (.4, 2.2):
            m.box(x, -30.6, 9.1, 1.3, 1.6, 1.5, WHITE_DUCT, bottom=False)
        for x, h in ((-21.7, 1.6), (-19.4, 1.3)):
            m.box(x, -44.6, 13.3, .45, .4, h, DUCT, bottom=False)
    m.box(-11.1, -29.55, 9.1, 5.8, 2.4, 8, CORRUGATED, top=PALE_ROOF, bottom=False)
    flag(m, -21.4, -42.4, 13.3, 6.4)
    flag(m, 3.6, -46.4, 13.3, 3.6)


def canopy(m):
    """Suspended entrance canopy with a blank fascia."""
    ring = [(-26.3, -44.1), (-23.03, -44.1), (-23.03, -28.4), (-26.3, -28.4)]
    m.prism(ring, 4.5, 4.75, STEEL, cap=GRAVEL, bottom=True)
    front = m.wall((-26.3, -28.4), (-26.3, -44.1))
    front.box(front.length / 2, 4.55, front.length, .2, 1.45, SIGN, .05)
    m.box(-24.65, -44.1, 4.55, 3.3, .2, 1.45, SIGN)
    wall = m.wall((-23, -28.35), (-23, -40.6))
    wall.panel(8.3, .15, 4.2, 3.3, DARK, .07)
    wall.panel(8.3, .3, 1.7, 2.5, LIT, .12)
    wall.panel(3, 1, 2.4, 1.9, DARK, .07)
    if m.detail:
        for s in (6.2, 7.4, 8.3, 9.2, 10.4):
            wall.panel(s, .15, .1, 3.3, FRAME, .16)
        for s in (1.5, 5.4, 9.3, 13.2):
            m.beam(front.pt(s, 5.9, -.1), front.pt(s, 7.7, -3.25), .06, STEEL, 4)
        for s in range(1, 16, 3):
            front.box(s, 4.3, .15, 3.1, .2, FRAME, -1.6)
    for y in (-41, -32):
        m.light(-24.7, y, 3.9, 6, "ffd9a0")


def northwest_wing(m):
    ring = [(11.05, -46.75), (34.2, -46.75), (34.2, -28.3), (11.05, -28.3)]
    m.prism(ring, 0, 7.1, CHARCOAL, cap=PALE_ROOF)
    coping(m, ring, 7.1)
    front, west = m.wall(*ring[:2]), m.wall(ring[1], ring[2])
    for i in range(3):
        s = 4 + i * 7.5
        front.panel(s, .8, 5.7, 3.7, (RED, PLUM, RED)[i], .06)
    for i in range(3):
        west.panel(3.4 + i * 5.8, 1, 3.4, 2.6, LIT if i == 1 else DARK, .06)
    m.box(23, -38.6, 7.1, 3.4, 2.4, 1.5, STEEL, bottom=False)
    m.rail([(19, -34, 7.55), (19, -41, 7.55), (27.5, -41, 7.55)], .4, DUCT, 4)
    if m.detail:
        m.box(26.6, -34.2, 7.1, 1.8, 1.8, 1.2, WHITE_DUCT, bottom=False)
        m.column(15.4, -37, 7.1, .55, .9, COPING, 8)
        for y in (-40.3, -32):
            m.box(12.7, y, 7.1, .9, 1.8, .8, COPING, bottom=False)


def roof_z(x):
    """The metal roof falls gently from Ontario Square to the west."""
    return 16.6 - (x + 27) / 38.4 * 1.3


def hall(m):
    # Ground floor sits back under the overhanging upper level.
    base = [(-24.6, -28.3), (11.3, -28.3), (11.3, 26.8), (-24.6, 26.8)]
    m.prism(base, 0, 6.2, BLACK, cap=False)
    shop = m.wall((-24.6, 26.8), (-24.6, -28.3))
    shop.panel(23, .1, 45, 5.9, RED, .05)
    for i in range(7):
        s = 3.6 + i * 6.45
        glaze(m, shop, s - 2.2, s + 2.2, .3, 3.1, 3, 2 + i * 4, DARK, out=.12)
        if m.detail:
            shop.box(s, 3.75, 5, .5, .22, FRAME, .3)
    # The overhang reads as a clear cantilever, with one pale post near the canopy.
    m.column(-26.4, -27.6, 0, .2, 6.2, COPING, 8 if m.detail else 4, cap=False)
    for y in (18, 2, -14):
        m.light(-26, y, 4.8, 7, "ffcf92")

    # Upper hall, corrugated metal under a shallow single pitch.
    lo, hi = -27, 11.4
    a, b, c, d = (lo, -28.3), (hi, -28.3), (hi, 26.9), (lo, 26.9)
    ring = [a, b, c, d]
    m.cap(ring[::-1], 6.2, GREY)
    for p, q in zip(ring, ring[1:] + ring[:1]):
        m.quad((*p, 6.2), (*q, 6.2), (*q, roof_z(q[0])), (*p, roof_z(p[0])), CORRUGATED)
    # Thin metal roof with a pale edge.
    over = [(lo - .5, -28.7), (hi + .3, -28.7), (hi + .3, 27.3), (lo - .5, 27.3)]
    for p, q in zip(over, over[1:] + over[:1]):
        m.quad((*p, roof_z(p[0])), (*q, roof_z(q[0])),
               (*q, roof_z(q[0]) + .32), (*p, roof_z(p[0]) + .32), COPING)
    m.quad(*[(*p, roof_z(p[0]) + .32) for p in over], SEAM)
    m.quad(*[(*p, roof_z(p[0])) for p in over[::-1]], GREY)

    east = m.wall(d, a)
    grooves(m, east, 0, east.length, 6.6, 8.3)
    # Long studio windows, broken by two slim metal piers.
    for i, (s, e, n) in enumerate(((.12, 17, 8), (17.8, 38, 9), (38.8, 48.4, 5), (49, 55.08, 3))):
        glaze(m, east, s, e, 8.5, 7.1, n, 4 + i * 3, transom=True)
    north = m.wall(a, b)
    glaze(m, north, .12, 4.7, 8.5, 7.1, 2, 1, transom=True)
    grooves(m, north, 4.8, 12.8, 9.6, 15.8)
    grooves(m, north, 19, 38.2, 13.6, 15)
    south = m.wall(c, d)
    glaze(m, south, south.length - 4.3, south.length - .12, 8.5, 7.1, 2, 9, transom=True)
    grooves(m, south, .2, 20.6, 10.8, 15)
    west = m.wall(b, c)
    for i in range(6):
        glaze(m, west, 1.2 + i * 9, 8.8 + i * 9, 9.3, 3.1, 4, 6 + i * 5, DARK)
    grooves(m, west, .1, west.length - .1, 13, 15)
    hall_roof(m)


def hall_roof(m):
    def sheet(x0, x1, y0, y1, dz, tint):
        z = lambda x: roof_z(x) + .32 + dz
        m.quad((x0, y0, z(x0)), (x1, y0, z(x1)), (x1, y1, z(x1)), (x0, y1, z(x0)), tint)

    # Solar rows follow the general layout seen from above. Counts are estimates.
    arrays = [(-24, -13, -25.2, -16), (-12.4, 5, -23.4, -13.4), (-23.2, -14, -14.6, -2.6),
              (-.6, 5.4, -12.8, 5), (-24, -7.4, 6.2, 21.6), (-3.6, 5.4, 6.6, 23.4)]
    for x0, x1, y0, y1 in arrays:
        sheet(x0, x1, y0, y1, .22, SOLAR)
        if m.detail:
            n = round((y1 - y0) / 1.75)
            for i in range(1, n):
                y = y0 + (y1 - y0) * i / n
                sheet(x0, x1, y - .06, y + .06, .27, STEEL)
            n = round((x1 - x0) / 2.1)
            for i in range(1, n):
                x = x0 + (x1 - x0) * i / n
                sheet(x - .05, x + .05, y0, y1, .31, STEEL)
    m.box(-6.5, -3.95, 15.8, 7.4, 11.9, 1.5, COPING, top=SEAM, bottom=False)
    for x0, x1 in ((-25.6, -18.2), (-9, 2.4)):
        z = roof_z((x0 + x1) / 2) + 1
        m.beam((x0, 25.4, z), (x1, 25.4, z), .6, DUCT, 8 if m.detail else 5)
        for x, turn in ((x0, 1), (x1, -1)):
            p = [(x, 25.4 + .6 * cos(k * pi / 3) * turn, z + .6 * sin(k * pi / 3)) for k in range(6)]
            if m.detail:
                for k in range(1, 5):
                    m.tri(p[0], p[k + 1], p[k], DUCT)
    if m.detail:
        for x, y in ((-6.3, -5.4), (-5.6, 9.4), (-5.4, 14), (-9.6, -12.4), (7.8, -20)):
            m.column(x, y, roof_z(x) + (1.1 if y == -5.4 else .32), .4, .7, COPING, 8)
        for i in range(8):
            m.box(-25.6, -24 + i * 6.3, roof_z(-25.6) + .32, .6, .6, .3, COPING, bottom=False)


def west_gallery(m):
    """Low glazed range and slim frames along the festival lawn."""
    ring = [(11.45, -28.2), (14.4, -28.2), (14.4, 26.9), (11.45, 26.9)]
    m.prism(ring, 0, 6.4, WHITE, cap=DARK)
    face = m.wall(ring[1], ring[2])
    for i in range(9):
        s = 3.06 + i * 6.12
        glaze(m, face, s - 2.65, s + 2.65, .4, 3.5, 4, 5 + i * 3, DARK)
    face.panel(face.length / 2, 4.6, face.length - .8, 1.1, GLASS, .06)
    if m.detail:
        for i in range(10):
            face.box(.15 + i * 6.08, 0, .24, .5, 6.75, COPING, .15)
    for y in (-14, 10):
        m.light(15, y, 3.5, 6, "ffd6a0")


def lake_end(m):
    """White terrace blocks stepping down towards the pond and lake."""
    low = [(-3.7, 26.95), (10.75, 26.95), (10.85, 57.3), (-6.2, 57.3), (-6.2, 51.35), (-3.7, 51.35)]
    m.prism(low, 0, 8.3, WHITE, cap=GRAVEL)
    faces = m.walls(low)
    west, south = faces[1], faces[2]
    for i in range(5):
        s = 3.2 + i * 5.95
        glaze(m, west, s - 2, s + 2, 5.1, 1.8, 3, 3 + i * 4, DARK)
        glaze(m, west, s - 2.3, s + 2.3, .5, 3, 3, 8 + i * 3, DARK)
    glaze(m, south, .7, 16.3, .4, 3.3, 9, 4, DARK)
    glaze(m, south, 1, 11, 4.6, 1.7, 5, 2, DARK)
    south.box(8.5, 6.55, 15.8, .25, 1.5, SIGN, .12)
    south.box(8.5, 3.85, 16.6, 1.5, .22, WHITE, .7)
    faces[3].panel(3, .5, 4.4, 3, DARK, .06)

    # Two-storey east block with a recessed upper terrace behind square piers.
    e, w, back, lip, end = -22, -3.75, 33.4, 46.6, 51.35
    m.prism([(e, back), (w, back), (w, end), (e, end)], 0, 5, WHITE, cap=GRAVEL)
    m.prism([(-17.4, 26.95), (w, 26.95), (w, back), (-17.4, back)], 0, 10.3, WHITE, cap=GRAVEL)
    upper = [(e, back), (w, back), (w, lip), (e, lip)]
    m.prism(upper, 5, 10.3, WHITE, cap=GRAVEL)
    m.box((e + w) / 2, end - .35, 9.3, w - e, .7, 1, WHITE)
    for x in (e + .35, w - .35):
        m.box(x, (lip + end - .7) / 2, 9.3, .7, end - .7 - lip, 1, WHITE)
    for i, x in enumerate((e + .35, -17.6, -13, -8.4, w - .35)):
        m.box(x, end - .35, 5, 1.6 if i == 2 else .7, .7, 4.3, WHITE, top=False, bottom=False)
    inner = m.wall((w, lip), (e, lip))
    glaze(m, inner, .8, inner.length - .8, 5.2, 3, 8, 7, DARK)
    ground = m.wall((w, end), (e, end))
    glaze(m, ground, .8, ground.length - .8, .4, 3.3, 10, 5, DARK)
    ground.box(ground.length / 2, 4, ground.length, 1.3, .2, WHITE, .6)
    side = m.wall((e, end), (e, back))
    for i in range(3):
        glaze(m, side, 6 + i * 4, 9 + i * 4, 6, 2, 2, 4 + i * 5, DARK)
        glaze(m, side, 2 + i * 5.2, 5.6 + i * 5.2, .5, 2.9, 2, 6 + i * 3, DARK)
    if m.detail:
        for z in (5.55, 6.05):
            m.rail([(e + .3, end - .1, z), (w - .3, end - .1, z)], .035, STEEL, 4)
    # Small lobby and the grey stair box that rises beside the hall.
    m.box(-19.05, 30.1, 0, 3.3, 6, 7.3, WHITE, top=GRAVEL, bottom=False)
    m.box(-13.65, 30.1, 10.3, 7.5, 6.5, 6.8, GREY, top=PALE_ROOF, bottom=False)
    tower = m.wall((-9.9, 33.35), (-17.4, 33.35))
    tower.panel(1.3, 13.1, 1.1, 1.3, GLASS, .06)
    tower.panel(6.2, 13.1, 1.1, 1.3, LIT, .06)
    if m.detail:
        tower.panel(3.75, 11.2, 2.7, 4.7, STEEL, .05)
        tower.panel(3.75, 11.4, .06, 4.3, DUCT, .09)
    for x, y, r in ((-12, 53.2, 3.6), (3, 59, 3.8)):
        m.light(x, y, 1.6, r, "ffd09a")

    # Skylight spine, corrugated plant and rooftop units.
    m.prism([(1.4, 32), (3.2, 32), (3.2, 50), (1.4, 50)], 8.3, 9.1, COPING, cap=GLASS)
    m.box(7.6, 30.4, 8.3, 3.4, 5.2, 2.2, STEEL, bottom=False)
    m.box(-6.4, 30.4, 10.3, 3, 5.8, 1.8, STEEL, bottom=False)
    m.box(7.2, 48.6, 8.3, 1.7, 3.8, 1.2, WHITE_DUCT, bottom=False)
    m.rail([(-1.2, 28, 9.2), (-1.2, 35, 9.2)], .6, DUCT, 6 if m.detail else 4)
    for y in (38.4, 42.4):
        m.box(-14.4, y, 10.3, 2, 1.7, 1.2, WHITE_DUCT, bottom=False)
        m.beam((-13.4, y, 10.85), (-9.6, y + .8, 10.85), .4, DUCT, 6 if m.detail else 4)
    if m.detail:
        for y in range(34, 50, 2):
            m.box(2.3, y, 9.1, 1.8, .12, .08, FRAME, bottom=False)


def build(m):
    street_block(m)
    canopy(m)
    northwest_wing(m)
    hall(m)
    west_gallery(m)
    lake_end(m)
