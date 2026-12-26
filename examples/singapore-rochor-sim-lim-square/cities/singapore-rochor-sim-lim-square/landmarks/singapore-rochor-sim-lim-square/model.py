"""Sim Lim Square, the 1987 electronics mall at 1 Rochor Canal Road.

Five glazed storeys, each longer than the one below, hang between four
concrete corner towers over a recessed shopping arcade. Rochor Canal Road is
on the negative Y side and Bencoolen Street on the negative X side. The plan
and heights are estimates. All signs and advertising panels are blank.
"""
from math import cos, pi, sin

from art import glass, metal, warm

PLACE = dict(
    name="Sim Lim Square",
    at=[103.853, 1.30306],
    angle=139.7,
    group="attraction",
    view=[0, -4, 13, 18.5, 60, 250],
    detail=90,
    replace=[[-40, -42, 40, 42]],
    lot=dict(ground=[-41.2, -43.2, 41.2, 43.2], surface="plaza"),
)

HX, HY = 40, 42                 # outer faces of the towers
GX, GY = 39.4, 41.4             # glass planes
TOWER = 7.2
BASE = 5.2                      # soffit of the first glazed storey
HEIGHTS = [4.2, 4.2, 4.2, 4.2, 5.0]
STEP = 2.4                      # each storey gains this at both ends
LEDGE = 14.5                    # length of the slot at the end of each storey
SLOT, SET = .85, .95
EAVE = BASE + sum(HEIGHTS)
ROOF = EAVE + 1.15
TOP = 34.5

CONCRETE = "b9b2a5"
CONCRETE_TOP = "a8a297"
JOINT = "968f83"
BLUE = "2a4c78"
GLASS = glass(BLUE)
SHOULDER = glass("6f8fae")
ROOM = warm(BLUE)
DARK = glass("172230")
FRAME = "121b27"
SOFFIT = "8d8b86"
WHITE = "dedbd2"
DECK = "8b8c89"
TAN = "a48f6d"
STEEL = metal("5b6064")
PIPE = "3a78b9"
BLANK = "b9c4ce"


def cross(w, s, cut=0):
    """A storey plan with square corners cut out, and optional end slots."""
    if not cut:
        return [(-w, -GY), (w, -GY), (w, -s), (GX, -s), (GX, s), (w, s),
                (w, GY), (-w, GY), (-w, s), (-GX, s), (-GX, -s), (-w, -s)]
    a, b, x, y = w - LEDGE, s - LEDGE, GX - cut, GY - cut
    return [(-w, -y), (-a, -y), (-a, -GY), (a, -GY), (a, -y), (w, -y), (w, -s),
            (x, -s), (x, -b), (GX, -b), (GX, b), (x, b), (x, s), (w, s),
            (w, y), (a, y), (a, GY), (-a, GY), (-a, y), (-w, y), (-w, s),
            (-x, s), (-x, b), (-GX, b), (-GX, -b), (-x, -b), (-x, -s), (-w, -s)]


def facades(m):
    return [(m.wall((-GX, -GY), (GX, -GY)), 0), (m.wall((GX, -GY), (GX, GY)), 1),
            (m.wall((GX, GY), (-GX, GY)), 0), (m.wall((-GX, GY), (-GX, -GY)), 1)]


def storeys(m):
    z = BASE
    walls = facades(m)
    for f, h in enumerate(HEIGHTS):
        less = STEP * (4 - f)
        w, s = HX - TOWER - less, HY - TOWER - less
        slot = f < 4
        if m.detail and slot:
            m.prism(cross(w, s), z, z + h - SLOT, GLASS, cap=False, bottom=True)
            m.prism(cross(w, s, SET), z + h - SLOT, z + h, DARK, cap=False)
        else:
            m.prism(cross(w, s), z, z + h, GLASS, cap=False, bottom=True)
        for side, (wall, turn) in enumerate(walls):
            half, mid = (s, w)[turn == 0], wall.length / 2
            glazing(m, wall, side, f, z, h, half, mid, slot)
        z += h


def glazing(m, wall, side, f, z, h, half, mid, slot):
    bays = 2 * round(half / 1.9)
    pitch = 2 * half / bays
    rows = 3 if f == 4 else 2
    clear = h - (SLOT if slot else 0)
    if slot:
        for e in (-1, 1):
            a, b = mid + e * half, mid + e * (half - LEDGE)
            if m.detail:
                m.quad(wall.pt(min(a, b), z + clear), wall.pt(max(a, b), z + clear),
                       wall.pt(max(a, b), z + clear + .4, -SET + .02),
                       wall.pt(min(a, b), z + clear + .4, -SET + .02), SHOULDER)
            else:
                wall.panel((a + b) / 2, z + clear, LEDGE, SLOT, "10161f", .05)
        if m.detail:
            wall.panel(mid, z + clear, 2 * (half - LEDGE), SLOT, GLASS, .04)
    # Occupied bays match in both versions. Most of the panes stay dark.
    for i in range(bays):
        s = mid - half + pitch * (i + .5)
        if (i * 37 + f * 53 + side * 29 + i * i * 11 + f * i * 7) % 19 < 3:
            wall.panel(s, z + .25, pitch - .16, clear / rows - .3, ROOM, .05)
    if not m.detail:
        return
    for i in range(bays + 1):
        s = mid - half + pitch * i
        middle = abs(s - mid) < half - LEDGE
        wall.panel(s, z, .11, h if middle or not slot else clear, FRAME, .09)
    for r in range(rows + 1):
        wall.panel(mid, z + clear * r / rows - (.06 if r else 0), 2 * half, .12, FRAME, .1)


def towers(m):
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = sx * (HX - TOWER / 2), sy * (HY - TOWER / 2)
            m.box(x, y, 0, TOWER, TOWER, TOP, CONCRETE, top=CONCRETE_TOP, bottom=False)
            if m.detail:
                for z in (5.4, 11.2, 17, 22.8, 28.6):
                    for wall in m.walls([(x - 3.6, y - 3.6), (x + 3.6, y - 3.6),
                                         (x + 3.6, y + 3.6), (x - 3.6, y + 3.6)]):
                        wall.panel(TOWER / 2, z, TOWER, .09, JOINT, .025)
            # Wing walls slope from each tower down to the roof edge.
            for turn in (0, 1):
                inner = (HX if turn == 0 else HY) - TOWER
                edge = (GY if turn == 0 else GX) - 2.2
                def at(u, v, z):
                    return (sx * u, sy * v, z) if turn == 0 else (sx * v, sy * u, z)
                a, b, c = inner, inner - 3, inner - 14
                for v in (edge, edge - 1.6):
                    m.quad(at(a, v, ROOF - .1), at(b, v, ROOF - .1), at(b, v, TOP - 1.7), at(a, v, TOP), CONCRETE)
                    m.tri(at(b, v, ROOF - .1), at(c, v, ROOF - .1), at(b, v, TOP - 1.7), CONCRETE)
                m.quad(at(a, edge, TOP), at(b, edge, TOP - 1.7), at(b, edge - 1.6, TOP - 1.7), at(a, edge - 1.6, TOP), CONCRETE_TOP)
                m.quad(at(b, edge, TOP - 1.7), at(c, edge, ROOF - .1), at(c, edge - 1.6, ROOF - .1), at(b, edge - 1.6, TOP - 1.7), CONCRETE_TOP)
    for x, y, h in ((-37.5, -38, 2.6), (37, -37, 2.2), (36.5, 38, 2.6)):
        m.beam((x, y, TOP), (x, y, TOP + h), .07, STEEL, 4)
        if m.detail:
            for k in range(3):
                m.beam((x - .7, y, TOP + h - .3 - .4 * k), (x + .7, y, TOP + h - .3 - .4 * k), .035, STEEL, 3)


def arcade(m):
    x, y = 29, 31
    ring = [(-x, -y), (x, -y), (x, y), (-x, y)]
    m.prism(ring, 0, BASE, "76736d", cap=False)
    for side, wall in enumerate(m.walls(ring)):
        n = 11
        pitch = wall.length / n
        for i in range(n):
            s = pitch * (i + .5)
            lit = (i * 5 + side * 3) % 4 == 0
            wall.panel(s, .35, pitch - .6, 2.7, warm("c9b48a") if lit else DARK, .05)
            if m.detail:
                tone = ("a8463d", "d6d2c8", "33465c", "c79a45", "57606a")[(i * 3 + side) % 5]
                wall.panel(s, 3.3, pitch - .4, 1.15, tone, .08)
    for sx in (-1, 1):
        for k in range(-2, 3):
            m.box(k * 10.5, sx * 38, 0, .9, .9, BASE, WHITE, top=False, bottom=False)
            m.box(sx * 36, k * 11.5, 0, .9, .9, BASE, WHITE, top=False, bottom=False)
    # The entrance fascia on Bencoolen Street and the front steps.
    m.box(-37.7, -13, 3.1, 3.8, 17, 1.9, WHITE)
    if m.detail:
        for k in range(4):
            m.box(0, -34.2 + k * .8, 0, 13, 1.6, .16 * (k + 1), "c2bdb2", bottom=False)
        for sx in (-1, 1):
            m.rail([(sx * 6.6, -35, 1.0), (sx * 6.6, -31.6, 1.6)], .05, STEEL, 4)


def cowls(m):
    """Blue ventilation pipes beside the two front towers."""
    for sx in (-1, 1):
        m.box(sx * 27.2, -38.4, 0, 9.4, 4, .7, "8a857b", bottom=False)
        for u, h, r in ((24.2, 3.1, .62), (27, 4.2, .85), (30, 2.4, .5)):
            x, y = sx * u, -38.4
            sides = 10 if m.detail else 5
            m.column(x, y, .7, r, h - .7 - r, PIPE, n=sides, cap=False)
            path = [(x, y, h - r), (x, y - .45 * r, h), (x, y - 1.6 * r, h + .1 * r)]
            if m.detail:
                m.beam(path[0], path[1], r, PIPE, sides)
                m.beam(path[1], path[2], r, PIPE, sides, r2=r * 1.25)
                c = path[2]
                ring = [(c[0] + r * 1.1 * cos(pi * i / 5), c[1] - .03, c[2] + r * 1.1 * sin(pi * i / 5)) for i in range(10)]
                for i in range(1, 9):
                    m.tri(ring[0], ring[i], ring[i + 1], "18202a")
            else:
                m.beam(path[0], path[2], r, PIPE, sides)


def roof(m):
    a = [(-GX, -GY), (GX, -GY), (GX, GY), (-GX, GY)]
    b = [(-GX + 1.1, -GY + 1.1), (GX - 1.1, -GY + 1.1), (GX - 1.1, GY - 1.1), (-GX + 1.1, GY - 1.1)]
    m.sides(a, EAVE, b, ROOF, SHOULDER)
    m.cap(b, ROOF, DECK)
    if m.detail:
        for wall, turn in facades(m):
            half = (HY if turn else HX) - TOWER
            n = 2 * round(half / 1.9)
            for i in range(n + 1):
                s = wall.length / 2 - half + 2 * half * i / n
                m.quad(wall.pt(s - .05, EAVE, .03), wall.pt(s + .05, EAVE, .03),
                       wall.pt(s + .05, ROOF, -1.07), wall.pt(s - .05, ROOF, -1.07), FRAME)
    # Plant rooms, an open canopy and a low skylight, placed by estimate.
    m.box(-20, -10, ROOF, 13, 17, 3.4, WHITE, top="c9c8c1", bottom=False)
    m.box(17, -20, ROOF, 22, 9, 3.0, WHITE, top="c9c8c1", bottom=False)
    m.box(20, 21, ROOF, 15, 13, 3.6, WHITE, top="c9c8c1", bottom=False)
    m.box(-3, -22, ROOF + 4.1, 15, 11, .4, TAN)
    for x in (-9.5, 3.5):
        for y in (-26.5, -17.5):
            m.box(x, y, ROOF, .35, .35, 4.1, STEEL, top=False, bottom=False)
    m.box(4, 3, ROOF, 20, 18, .7, "a9aaa5", top=False, bottom=False)
    e, w, s, n = 14, -6, -6, 12
    z, r = ROOF + .7, ROOF + 2.9
    sky = glass("7f9aa8")
    m.quad((w, s, z), (e, s, z), (e, 3, r), (w, 3, r), sky)
    m.quad((e, n, z), (w, n, z), (w, 3, r), (e, 3, r), sky)
    m.tri((e, s, z), (e, n, z), (e, 3, r), sky)
    m.tri((w, n, z), (w, s, z), (w, 3, r), sky)
    if m.detail:
        for i in range(9):
            x = w + 2.5 * i
            m.beam((x, s, z), (x, 3, r), .07, WHITE, 3)
            m.beam((x, 3, r), (x, n, z), .07, WHITE, 3)
    for i in range(6):
        x = -29 + 4.6 * i
        m.box(x, 23, ROOF, 3.4, 5.4, 2.3, "9ba09f", top="6f7576", bottom=False)
        if m.detail:
            for y in (21.7, 24.3):
                m.column(x, y, ROOF + 2.3, .95, .3, STEEL, n=10, cap="2f3436")
    if m.detail:
        for y in (28.6, 29.6):
            m.beam((-31, y, ROOF + .5), (12, y, ROOF + .5), .22, "b4b6b2", 5)
        m.box(-30, 6, ROOF, 4, 6, 1.6, "a7aaa7", bottom=False)
        m.box(27, 3, ROOF, 5, 8, 1.4, "a7aaa7", bottom=False)


def signs(m):
    """Blank panels in their frames, with the lamp arms over the front."""
    y = -GY + 1.7
    m.box(-18, y, ROOF + 1.1, 17, .22, 2.0, "93503f")
    for i in range(6):
        x = -26 + 3.2 * i
        m.beam((x, y + .2, ROOF), (x, y + .2, ROOF + 3.2), .08, STEEL, 4)
        if m.detail:
            m.beam((x, y + .2, ROOF + 2.6), (x, y + 2.2, ROOF), .06, STEEL, 3)
    wall = facades(m)[0][0]
    wall.panel(GX + 1, 13.9, 20.9, 12.2, BLANK, .14)
    if m.detail:
        for i in range(12):
            wall.panel(GX + 1 - 10.45 + 1.9 * i, 13.9, .06, 12.2, "8493a1", .17)
        for i in range(1, 6):
            wall.panel(GX + 1, 13.9 + 12.2 * i / 6, 20.9, .06, "8493a1", .175)
    for i in range(6):
        x = -9 + 4 * i
        a, b = (x, -GY + 1.3, ROOF), (x, -GY - 1.2, ROOF + 2.7)
        m.beam(a, b, .07, STEEL, 3)
        if m.detail:
            m.box(b[0], b[1], b[2] - .1, 1.1, .4, .22, "4a4f53")
    face = m.wall((-HX, -HY), (-HX + TOWER, -HY))
    face.panel(TOWER / 2 + .4, 11.4, 4.2, 18.6, "cfcabd", .06)


def build(m):
    arcade(m)
    storeys(m)
    towers(m)
    roof(m)
    signs(m)
    cowls(m)
    for x, y in ((0, -37), (-18, -37), (18, -37), (-36, -13), (-36, 12), (35, 0), (0, 36)):
        m.light(x, y, 3.2, 9)
