"""The Bloc's retail and parking podium, home of the Macy's store until 2025.

X runs northeast along Hope Street and Y northwest toward Flower Street, so
Hope Street is on the negative Y side and 8th Street at negative X. Heights are
metres above the 80.0 m average street grade. The two towers stay on the map.
"""
from math import cos, hypot, pi, sin, tau

from art import brick, curtain, glass, metal, warm, window

W, S, E, N = -49.1, -50.2, 44.95, 51.6      # parapet line
BEND, NIB = 12.0, 4.5                       # 8th Street curves, plaza corners
SOFFIT, BAND, DECK, TOP = 8.8, 16.4, 37.4, 39.3
FLOOR = 3.5                                 # one parking level
HOPE, FLOWER = -30.0, -29.0                 # the window walls step out here


def outline(d=0, big=8, small=3):
    """The rounded parapet line, moved in by d metres, counterclockwise."""
    w, s, e, n = W + d, S + d, E - d, N - d
    ring = []
    for x, y, r, k, start in (
        (w, s, BEND - d, big, pi),
        (e, s, NIB - d, small, 1.5 * pi),
        (e, n, NIB - d, small, 0),
        (w, n, BEND - d, big, 0.5 * pi),
    ):
        cx = x + r if x == w else x - r
        cy = y + r if y == s else y - r
        ring += [(cx + r * cos(start + pi / 2 * i / k), cy + r * sin(start + pi / 2 * i / k))
                 for i in range(k + 1)]
    return ring


PLACE = dict(
    name="The Bloc (former Macy's)",
    at=[-118.25915488, 34.04733537],
    angle=52.5,
    detail=95,
    view=[0, 0, 17, 17.75, 57, -24],
    replace=[outline(0, 4, 2)],
)

PAINT = "8597a0"            # the blue grey coat on the street walls
PAINT_DARK = brick("61737e")
WHITE = "e6e6e1"            # the wall over the plaza
CURB = "b9c1c3"
DECKING = "a7b1b4"
LINE = "d2d8d8"
RECESS = "2b343b"
BASE = "565d62"
POST = "8d9496"
CONCRETE = "c9ccc8"
HOUSE = "d5d4cc"
HOUSE_TOP = "c4c4bd"
FAN = "3b4348"
DARK = glass("26323a")
STEEL = metal("7d878c")


def strip(m, a, b, za, zb, tint, only=None):
    """Join two matching rings. Both run counterclockwise."""
    n = len(a)
    for i in only if only is not None else range(n):
        j = (i + 1) % n
        m.quad((*a[i], za), (*a[j], za), (*b[j], zb), (*b[i], zb), tint)


def lit_bay(side, i, k):
    """The same few garage openings glow at both detail levels."""
    return (i * 7 + k * 11 + side * 5 + i * k * 3) % 13 in (0, 5)


def openings(m, wall, side, stops):
    """Five rows of narrow punched openings."""
    for i, s in enumerate(stops):
        for k in range(5):
            z = BAND + 2.1 + k * FLOOR
            on = lit_bay(side, i, k)
            wall.panel(s, z, 1.15, 2.1, window("6f6655") if on else DARK, 0.05)
            if m.detail:
                tint = "f2f1ec" if side == 3 else "a3b0b5"
                wall.panel(s, z + 1.02, 1.15, 0.1, tint, 0.09)
                wall.box(s, z - 0.16, 1.4, 0.22, 0.14, tint, 0.06)


def upper(m, big, small):
    """Parking levels behind painted walls, with open curved ramps."""
    ring = outline(1.6, big, small)
    south, north = ring[big + 1:big + small + 2], ring[big + small + 2:big + 2 * small + 3]
    out = 0.95
    # Street walls stand forward of the ramps. The plaza wall is flush.
    hope = [(HOPE, S + 0.65), (E - NIB, S + 0.65)]
    flower = [(E - NIB, N - 0.65), (FLOWER, N - 0.65)]
    eighth = [(W + 0.65, 32.0), (W + 0.65, -30.0)]
    plaza = [(E - 0.05, S + NIB), (E - 0.05, N - NIB)]
    lo, hi = BAND, DECK - 0.4
    for (a, b), tint in ((hope, PAINT), (flower, PAINT), (eighth, PAINT), (plaza, WHITE)):
        m.quad((*a, lo), (*b, lo), (*b, hi), (*a, hi), tint)
    # Small plaza corners.
    for a, b, tint in ((hope[1], plaza[0], PAINT), (plaza[1], flower[0], PAINT)):
        cx, cy = E - NIB, (S + NIB if a == hope[1] else N - NIB)
        ry = NIB - 0.65
        first = -pi / 2 if a == hope[1] else 0
        pts = [(cx + (NIB - 0.05) * cos(first + pi / 2 * i / small),
                cy + ry * sin(first + pi / 2 * i / small)) for i in range(small + 1)]
        pts[0], pts[-1] = a, b
        for p, q in zip(pts, pts[1:]):
            m.quad((*p, lo), (*q, lo), (*q, hi), (*p, hi), tint)
    # Blank panels between each window wall and the ramp, and the step beside it.
    yh, yf, xe = S + 1.6, N - 1.6, W + 1.6
    for a, b in (
        ((W + BEND, yh), (HOPE, yh)), ((HOPE, yh), hope[0]),
        (flower[1], (FLOWER, yf)), ((FLOWER, yf), (W + BEND, yf)),
        ((xe, N - BEND), (xe, 32.0)), ((xe, 32.0), eighth[0]),
        (eighth[1], (xe, -30.0)), ((xe, -30.0), (xe, S + BEND)),
    ):
        m.quad((*a, lo), (*b, lo), (*b, hi), (*a, hi), PAINT)
    # Ramp corners. A dark interior and a pale curved guard at every level.
    face = outline(0.6, big, small)
    n = len(ring)
    for first in (0, n - big - 1):
        turn = range(first, first + big)
        strip(m, ring, ring, lo, hi, RECESS, turn)
        for k in range(6):
            z = lo + k * FLOOR
            strip(m, face, face, z, z + 1.75, CONCRETE, turn)
            strip(m, face, ring, z + 1.75, z + 1.75, CURB, turn)
            if k:
                strip(m, ring, face, z, z, POST, turn)
        for i in (first, first + big):          # jambs close the ends
            a, b = ring[i], face[i]
            for p, q in ((a, b), (b, a)):
                m.quad((*p, lo), (*q, lo), (*q, hi), (*p, hi), PAINT)
    pitch = 3.45
    run = [-10, -9] + [i - 7 for i in range(15)] + [9, 10]
    wall = m.wall(*hope)
    openings(m, wall, 0, [wall.length / 2 + 0.6 + i * pitch for i in run])
    wall = m.wall(*flower)
    openings(m, wall, 1, [wall.length / 2 - 0.6 + i * pitch for i in run])
    wall = m.wall(*eighth)
    openings(m, wall, 2, [wall.length / 2 + (i - 7) * pitch for i in range(15)])
    wall = m.wall(*plaza)
    openings(m, wall, 3, [wall.length / 2 + (i - 12.5) * pitch for i in range(26)])


def street(m, big, small):
    """Recessed shopfronts under a deep masonry band."""
    band, core = outline(0, big, small), outline(1.8, big, small)
    strip(m, core, core, 0, SOFFIT, BASE)
    strip(m, core, band, SOFFIT, SOFFIT, "474e53")
    strip(m, band, band, SOFFIT, BAND, PAINT_DARK)
    strip(m, band, outline(1.6, big, small), BAND, BAND, CURB)
    if m.detail:
        lip = outline(-0.08, big, small)
        for z in (SOFFIT, BAND - 0.3):
            strip(m, lip, lip, z, z + 0.3, "76878f")
            strip(m, lip, band, z + 0.3, z + 0.3, "76878f")
            strip(m, band, lip, z, z, "76878f")
    # Bay kinds: g garage opening, d dark shop, s lit shop, e entry, b blank.
    for a, b, kinds in (
        ((W + BEND, S + 1.8), (E - NIB, S + 1.8), "gdsbedsd"),
        ((E - NIB, N - 1.8), (W + BEND, N - 1.8), "dsdebsdg"),
        ((W + 1.8, N - BEND), (W + 1.8, S + BEND), "gdsbgbdg"),
    ):
        wall = m.wall(a, b)
        n = len(kinds)
        step = wall.length / n
        for i in range(n + 1):
            wall.box(i * step, 0, 1.05, 1.1, SOFFIT, POST, 0.95, False)
        for i, kind in enumerate(kinds):
            s = (i + 0.5) * step
            if kind == "g":
                wall.panel(s, 0, step - 1.8, 4.6, "1d2429", 0.06)
                wall.box(s, 4.6, step - 1.5, 0.3, 0.4, CONCRETE, 0.15)
                if m.detail:
                    wall.panel(s, 4.1, step - 2.4, 0.2, warm("e8c78e"), 0.1)
                continue
            if kind == "b":
                if m.detail:
                    for z in (2.2, 4.4, 6.6):
                        wall.panel(s, z, step - 1.05, 0.1, "454b50", 0.03)
                continue
            tint = curtain("7a8d92") if kind in "se" else DARK
            wall.panel(s, 0.45, step - 1.9, 4.2, tint, 0.06)
            # A blank fascia holds the place of the shop sign.
            wall.box(s, 4.95, step - 1.6, 0.35, 1.0, "3a4146", 0.18)
            if m.detail:
                for j in range(4):
                    wall.box(s + (j - 1.5) * (step - 1.9) / 3, 0.2, 0.12, 0.14, 4.5, STEEL, 0.1)
                wall.box(s, 3.3, step - 1.9, 0.12, 0.1, STEEL, 0.1)
                wall.box(s, 0, step - 1.9, 0.3, 0.45, "777f83", 0.1)
            if kind == "e":
                wall.box(s, 4.75, step - 1.0, 1.7, 0.2, STEEL, 0.9)
                m.light(*wall.pt(s, 4.4, 1.0), 5, "ffc98a")


def plaza_front(m):
    """The tall glass store entrance facing the plaza, one floor up."""
    wall = m.wall((E, -14), (E, 14))
    wall.panel(14, 0, 27.6, 3.7, "4a5156", 0.12)
    wall.box(14, 3.7, 28, 0.5, 0.35, CONCRETE, 0.2)
    wall.panel(14, 4.05, 27.4, 9.3, glass("7fa39f"), 0.12)
    wall.panel(14, 4.05, 11.0, 3.2, curtain("d2c4a4"), 0.17)
    wall.panel(14, 9.6, 13.0, 1.9, "dfe6e3", 0.17)      # blank sign panel
    wall.box(14, 7.4, 12.5, 0.8, 0.25, STEEL, 0.4)
    if m.detail:
        for i in range(11):
            wall.box(0.5 + i * 2.7, 4.05, 0.1, 0.12, 9.3, "c5d1cd", 0.2)
        for z in (9.3, 11.7, 13.25):
            wall.box(14, z, 27.4, 0.12, 0.1, "c5d1cd", 0.2)


# Open ramps cut into two corners of the deck, from the roof returns.
RAMPS = (
    ([(-46.3, 38.4), (-40.0, 38.4), (-36.0, 42.9), (-30.8, 42.3), (-27.4, 46.6),
      (-30.6, 49.4), (-42.0, 49.4), (-46.3, 45.3)], (-35.2, 37.9)),
    ([(-46.4, -41.4), (-41.5, -47.0), (-31.0, -47.0), (-27.7, -44.3), (-31.0, -41.0),
      (-35.5, -41.0), (-40.0, -36.4), (-46.4, -36.4)], (-35.4, -36.0)),
)


def roof(m, big, small):
    outer, inner = outline(0, big, small), outline(0.4, big, small)
    strip(m, outline(1.6, big, small), outer, DECK - 0.4, DECK - 0.4, POST)
    strip(m, outer, outer, DECK - 0.4, TOP, CURB)
    strip(m, outer, inner, TOP, TOP, "c8cfd0")
    strip(m, inner[::-1], inner[::-1], DECK, TOP, "98a4a8")
    m.cap(inner, DECK, DECKING, [r for r, _ in RAMPS])
    for ring, (x, y) in RAMPS:
        m.cap(ring, 35.9, "7f898c")
        m.sides(ring[::-1], 35.9, ring[::-1], DECK, "8b9598")
        for a, b in zip(ring, ring[1:] + ring[:1]):
            # The guard stops where it meets the round light well.
            wall = m.wall(a, b)
            clear = [i / 40 * wall.length for i in range(41)
                     if hypot(wall.xy(i / 40 * wall.length)[0] - x,
                              wall.xy(i / 40 * wall.length)[1] - y) > 4.75]
            if len(clear) > 1 and clear[-1] - clear[0] > 0.6:
                wall.box((clear[0] + clear[-1]) / 2, DECK - 0.05,
                         clear[-1] - clear[0] + 0.2, 0.3, 1.65, CURB)
        # The ramp's round light well: a pale wheel with eight dark openings.
        k = 24 if m.detail else 16
        m.column(x, y, 35.9, 4.8, 2.9, CONCRETE, k)
        for i in range(8):
            a, b = tau * (i + 0.16) / 8, tau * (i + 0.84) / 8
            p = [(x + r * cos(t), y + r * sin(t)) for r, t in ((2.3, a), (4.3, a), (4.3, b), (2.3, b))]
            m.quad(*[(*q, 38.92) for q in p], "2a3034")
        m.column(x, y, 38.8, 2.0, 1.6, "dcdcd6", 12)
    # Machine penthouse and its lower plant room.
    m.box(-5.3, 0.9, DECK, 24.8, 15.6, 10.2, HOUSE, top=HOUSE_TOP, bottom=False)
    m.box(10.4, 0.65, DECK, 6.6, 10.7, 10.2, HOUSE, top=HOUSE_TOP, bottom=False)
    m.box(-21.65, 3.5, DECK, 6.1, 9.0, 6.3, "b4b4ad", top="9fa3a1", bottom=False)
    for i in range(5):
        m.box(-15.4 + i * 2.7, 1.0, 47.6, 1.35, 9.4, 0.2, FAN, bottom=False)
    for x, y, w, d, h in ((-21.5, -4.0, 4.4, 3.4, 2.5), (-16.6, -7.6, 4.2, 1.3, 2.4),
                          (-26.8, 4.6, 2.2, 3.2, 1.6), (2.0, 9.4, 5.0, 1.0, 1.9)):
        m.box(x, y, DECK, w, d, h, STEEL, bottom=False)
    # Stair heads beside three edges.
    for x, y, w, d in ((33.9, 48.1, 5.3, 6.0), (33.6, -46.7, 5.2, 6.0), (-45.6, 20.2, 6.0, 5.6)):
        m.box(x, y, DECK, w, d, 2.05, HOUSE, top=HOUSE_TOP, bottom=False)
    if not m.detail:
        return
    for x, y, w, d in ((-5.3, 0.9, 24.8, 15.6),):
        for sy in (-1, 1):
            m.box(x, y + sy * (d / 2 - 0.15), 47.6, w, 0.3, 0.25, HOUSE, bottom=False)
        for sx in (-1, 1):
            m.box(x + sx * (w / 2 - 0.15), y, 47.6, 0.3, d - 0.6, 0.25, HOUSE, bottom=False)
    wall = m.wall((-17.7, -6.9), (7.1, -6.9))
    for s in (4, 10, 21):
        wall.panel(s, DECK + 0.1, 1.3, 2.3, "6c7478", 0.04)
    wall.panel(15.5, DECK + 5.8, 6.5, 2.2, "8f9696", 0.04)
    wall = m.wall((7.1, 8.7), (-17.7, 8.7))
    for s in (5, 13, 21):
        wall.panel(s, DECK + 5.8, 4.2, 2.2, "8f9696", 0.04)
    m.rail([(-18, -9, 38.9), (-29.6, -9, 38.9), (-29.6, 8.6, 38.9), (-18, 8.6, 38.9)], 0.07, STEEL, 4)
    for x, y in ((-24, -9), (-29.6, -9), (-29.6, 0), (-29.6, 8.6), (-24, 8.6)):
        m.box(x, y, DECK, 0.14, 0.14, 1.5, STEEL, bottom=False)
    # Painted stalls: single rows at the edges and double rows between aisles.
    z = DECK + 0.05

    def dash(x, y, w, d):
        m.quad((x - w / 2, y - d / 2, z), (x + w / 2, y - d / 2, z),
               (x + w / 2, y + d / 2, z), (x - w / 2, y + d / 2, z), LINE)

    for y, length, a, b in (
        (47.9, 5.2, -23, 29), (31.0, 10.4, -28, 38), (15.8, 10.4, -28, 38),
        (-15.0, 10.4, -28, 38), (-30.0, 10.4, -28, 38), (-46.8, 5.2, -25, 29),
    ):
        n = round((b - a) / 2.75)
        for i in range(n + 1):
            dash(a + (b - a) * i / n, y, 0.16, length)
        if length > 6:
            dash((a + b) / 2, y, b - a + 0.16, 0.16)
    for i in range(24):
        dash(41.9, -31 + i * 2.75, 5.0, 0.16)


def build(m):
    big, small = (8, 3) if m.detail else (5, 2)
    street(m, big, small)
    plaza_front(m)
    upper(m, big, small)
    roof(m, big, small)
