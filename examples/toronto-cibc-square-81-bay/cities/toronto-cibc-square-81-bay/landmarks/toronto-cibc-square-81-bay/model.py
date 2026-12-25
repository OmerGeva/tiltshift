"""CIBC Square, 81 Bay Street, Toronto. Bay Street runs along the west (-X) side.

Plan positions follow City of Toronto massing record 2604. Intermediate roof
heights, the facade lattice, materials and planting are original estimates.
"""
from math import cos, sin, tau
from art import curtain, glass, metal, warm, washed

# Podium edge at the ground. The rail deck park and 141 Bay are separate.
BASE = [(-31.8, -56), (-23, -56), (-23, -54.5), (-11.9, -54.5), (6.2, -48.9),
        (28.5, -42.7), (65.6, -31.4), (72.6, -28.3), (72.7, 46.7), (-22.8, 46.7),
        (-22.9, 27.7), (-25.4, 27.7), (-25.4, -29.1), (-22.9, -29.1),
        (-22.9, -39.2), (-31.8, -39.2)]
UPPER = [(19, -32.4), (29.2, -32.4), (29.2, -40), (59.9, -30.6), (60.1, 35.9),
         (29.3, 35.9), (29.3, 30.6), (19, 30.6)]
WELLS = [(48.95, 12.45, 9.3, 16.1), (48.95, -15.35, 9.2, 13.9)]

PLACE = dict(
    name="CIBC Square, 81 Bay", at=[-79.37764, 43.6441], angle=17,
    group="attraction", view=[8, -4, 92, 16.8, 62, -38], detail=52,
    replace=[BASE, [-36.6, -33.6, -25.4, 32.4]],
    lot=dict(ground=[(-39, -57.2), (-11.7, -55.7), (28.8, -43.9), (66, -32.6), (73.8, -29),
                     (73.9, 47.9), (-24, 47.9), (-39, 36)], surface="plaza"),
)

TOP = 237.8       # survey
SOUTH = 216.8     # estimated, five storeys lower
DECK = 24.4       # park level, 80 ft in the architectural press
TERRACE = 28.4
ROOF = 32.8
STEP = 21.0       # half of the ten-storey diamond
FOLD = .76        # 30 in

BLUES = [curtain(c) for c in ("3f7397", "5688a8", "2f5f84", "6c9ab4")]
PLAIN = curtain("41708f")
SLOT = curtain("2b4d66")
LOBBY = curtain("7c9aa5")
SCREEN = glass("82b0c2")
WHITE = metal("e9eff2")
LINE = "d9e3e8"
GLOW = washed("9fb9c4")
STEEL = metal("aebbc3")
STONE = "d3d3cc"
GREEN = "7d9a59"
GREEN2 = "6c8b50"


def lattice(m, a, b, first, top, odd):
    """One folded glass face, from a to b with its outside on the right.

    Junctions lie on the facade plane. The middle of each diamond stands
    proud, so every diamond is four flat triangles.
    """
    wall = m.wall(a, b)
    rows = round((top - 3.8 - first) / STEP)

    def node(i, j):
        if j == rows:                      # the rim dips and folds inwards
            dip = 1 - abs(i - 2) / 2
            return wall.pt(wall.length * i / 4, top - 2.4 * dip, -1.5 * dip)
        out = FOLD if (i + j + odd) % 2 else 0
        if j == rows - 1 and i == 2:
            out = -.75
        return wall.pt(wall.length * i / 4, first + STEP * j, out)

    for j in range(rows):
        for i in range(4):
            p, q, r, s = node(i, j), node(i + 1, j), node(i + 1, j + 1), node(i, j + 1)
            tone = (i * 3 + j * 5 + odd) % 4
            one, two = BLUES[tone], BLUES[(tone + 1 + j % 2) % 4]
            if (i + j + odd) % 2 == 0:     # white line climbs to the right
                m.tri(p, q, r, one)
                m.tri(p, r, s, two)
                line = p, r
            else:
                m.tri(p, q, s, one)
                m.tri(q, r, s, two)
                line = q, s
            if j == rows - 1 and i in (1, 2):
                continue
            nudge = wall.sn * .06, -wall.cs * .06
            (x, y, z), (u, v, w) = [(x + nudge[0], y + nudge[1], z) for x, y, z in line]
            if m.detail:
                m.beam((x, y, z), (u, v, w), .17, LINE, 4)
            else:                          # one flat ribbon from afar
                x, y, u, v = (q + 2 * d for q, d in zip((x, y, u, v), nudge * 2))
                m.quad((x, y, z - .5), (u, v, w - .5), (u, v, min(top, w + .5)), (x, y, min(top, z + .5)), LINE)
    if m.detail:
        m.rail([node(i, rows) for i in range(5)], .13, WHITE, 4)


def tower(m):
    m.box(-.8, -.8, DECK - 1, 36.2, 68, SOUTH - 5.2 - DECK, SLOT, top=False, bottom=False)
    # The six big faces and two ends. North faces start on a corner junction.
    for a, b, first, top, odd in (
        ((19.1, 4), (19.1, 33.7), 24, TOP, 0), ((-20.8, 33.7), (-20.8, 4), 24, TOP, 0),
        ((14.2, 35.9), (-15.8, 35.9), 24, TOP, 0),
        ((19.1, -35.3), (19.1, -5.5), 24, SOUTH, 1), ((-20.8, -5.5), (-20.8, -35.3), 24, SOUTH, 1),
        ((-15.8, -37.4), (14.1, -37.4), 24, SOUTH, 1),
    ):
        lattice(m, a, b, first, top, odd)
    # Recessed corners, with a white blade at the edge of each large face.
    for x, side in ((-18.1, -1), (16.4, 1)):
        for y, z in ((33.6, TOP - 9), (-35.2, SOUTH - 4)):
            m.box(x, y, DECK, 4.4, 1.6, z - DECK, PLAIN, bottom=False)
    for x in (-20.85, 19.15):
        for y, z in ((33.75, TOP), (4, TOP), (-5.5, SOUTH), (-35.35, SOUTH)):
            m.box(x, y, 24, .42, .34, z - 24, LINE, bottom=False)
    for x in (-15.85, 14.2):
        m.box(x, 35.95, 24, .34, .42, TOP - 24, LINE, bottom=False)
        m.box(x, -37.45, 24, .34, .42, SOUTH - 24, LINE, bottom=False)
    # Shaft beside the side notches, below the south roof.
    for x in (-19.6, 18):
        m.box(x, -.7, DECK, 1.4, 5.8, 212.4 - DECK, PLAIN, bottom=False)


def crown(m):
    floor = 221.6
    # North block above the lower roof. Its south wall looks over the garden.
    m.box(-.8, 18.6, 208, 34.2, 28.8, floor - 208, PLAIN, top="b5b9b7", bottom=False)
    rim = [((19, 4), (19, 33.7), (16.2, 6.8), (16.2, 30.6)),
           ((14.2, 35.8), (-15.8, 35.8), (11.2, 32.9), (-12.7, 32.9)),
           ((-20.7, 33.7), (-20.7, 4), (-17.8, 30.6), (-17.8, 6.8)),
           ((-12.8, 4.2), (11.2, 4.2), (-12.7, 7), (11.2, 7))]
    for n, (a, b, c, d) in enumerate(rim):
        wall = m.wall(a, b)
        mid = wall.pt(wall.length / 2, TOP - 2.4, -1.5)
        lining = m.wall(c, d)
        fold = lining.pt(lining.length / 2, TOP - 7.4, -1.4)
        e, f = (*a, TOP), (*b, TOP)
        g, h = (*c, TOP - 5.4), (*d, TOP - 5.4)
        if n == 3:                         # south screen, with a blank sign panel
            foot = wall.pt(wall.length / 2, floor)
            m.tri((*a, floor), foot, e, PLAIN)
            m.tri(foot, mid, e, PLAIN)
            m.tri(foot, (*b, floor), f, PLAIN)
            m.tri(foot, f, mid, PLAIN)
            m.box(-.8, 4.15, 226.6, 9.6, .4, 2.4, "8d9aa1")
        # Sloping glass between the outer rim and the inner lining.
        m.quad(e, mid, fold, g, SCREEN)
        m.quad(mid, f, h, fold, SCREEN)
        low = fold[0], fold[1], floor
        m.quad((*c, floor), g, fold, low, GLOW)
        m.quad(low, fold, h, (*d, floor), GLOW)
        m.beam(e, mid, .16, WHITE, 4)
        m.beam(mid, f, .16, WHITE, 4)
        if m.detail:
            m.beam(g, fold, .14, WHITE, 4)
            m.beam(fold, h, .14, WHITE, 4)
            for t in (.17, .34, .66, .83):
                o = wall.pt(wall.length * t, TOP - 4.8 * min(t, 1 - t), -3 * min(t, 1 - t))
                i = lining.pt(lining.length * t, TOP - 5.4 - 4 * min(t, 1 - t), -2.8 * min(t, 1 - t))
                m.beam(o, i, .1, WHITE, 4)
    # Cooling plant and open frame.
    m.box(-.85, 23, floor, 25.3, 10.4, 5.6, "c9cdcb", bottom=False)
    m.box(-.85, 12.8, floor, 22, 5.4, 2.6, "a9b0b1", bottom=False)
    for i, x in enumerate((-9.4, -3.6, 2.2, 8)):
        n = 16 if m.detail else 8
        m.column(x, 23, floor + 5.6, 2.35, 1, "e4e6e3", n, cap="56616a")
        if m.detail:
            m.column(x, 23, floor + 6.6, .5, .15, "d5d8d6", 8)
            for k in range(4):
                a = tau * k / 4 + i * .3
                m.beam((x, 23, floor + 6.68), (x + 2.1 * cos(a), 23 + 2.1 * sin(a), floor + 6.68), .13, "a4adb1", 4)
    for y in (9.4, 28.6):
        m.beam((-17.8, y, 231.8), (16.2, y, 231.8), .34, STEEL, 4)
    for x in (-12.7, 11.2):
        m.beam((x, 7, 231.8), (x, 32.8, 231.8), .34, STEEL, 4)
    if m.detail:
        for x0, x1 in ((-17.8, -12.7), (16.2, 11.2)):
            for y0, y1 in ((9.4, 15), (15, 9.4), (21, 28.6), (28.6, 21)):
                m.beam((x0, y0, 231.8), (x1, y1, 231.8), .19, STEEL, 4)
        for x in (-12.7, -4.7, 3.2, 11.2):
            m.beam((x, 9.4, 231.8), (x, 9.4, floor), .24, STEEL, 4)


def south_roof(m):
    z = 212.6
    # The slab follows the inward fold of each parapet.
    m.prism([(-15.5, -37), (-.85, -35.5), (13.8, -37), (14, -35.3), (18.6, -35.2),
             (17.3, -20.4), (18.6, -5.6), (17.1, -5.5), (17.1, 3.6), (-18.8, 3.6),
             (-18.8, -5.5), (-20.3, -5.6), (-19, -20.4), (-20.3, -35.2), (-15.6, -35.3)],
            z - 3, z, STONE)
    # Reverse sides of the glass parapets, visible across the roof.
    for a, b in (((19, -35.3), (19, -5.5)), ((-20.7, -5.5), (-20.7, -35.3)), ((-15.8, -37.3), (14.1, -37.3))):
        w = m.wall(a, b)
        mid = w.pt(w.length / 2, SOUTH - 2.4, -1.9)
        low = mid[0], mid[1], z
        p, q = w.xy(0, -.35), w.xy(w.length, -.35)
        m.quad((*p, z), (*p, SOUTH), mid, low, SCREEN)
        m.quad(low, mid, (*q, SOUTH), (*q, z), SCREEN)
    for x, w in ((-9.7, 13.6), (9, 11.6)):
        m.box(x, -21.5, z, w, 25, .22, GREEN, bottom=False)
    for x, w, tone in ((-13.2, 6.2, GREEN2), (-.8, 14.4, GREEN), (11.6, 6.2, GREEN2)):
        m.box(x, -.4, z, w, 6.2, .22, tone, bottom=False)
    # Window-washing crane folded on its track.
    m.box(.1, -20, z, 2, 25, .3, "b7b9b5", bottom=False)
    m.box(.1, -26, z + .3, 3.2, 3.6, 2.7, "e4e5e1", bottom=False)
    m.beam((.1, -26, z + 3.2), (.1, -11.5, z + 3.2), .5, "d9dcd9", 4)
    m.box(.1, -11.4, z + .3, 3.6, 1.2, 2.4, STEEL, bottom=False)


def podium(m):
    m.prism(BASE, 0, DECK, LOBBY, STONE)
    # The upper storeys stand in front of a long outdoor terrace.
    terrace = [(28.7, -42.3), (65.4, -31.1), (65.5, 26.3), (28.7, 26.3)]
    m.prism(terrace, DECK, TERRACE, PLAIN, "c8c3b6")
    m.prism(UPPER, DECK, ROOF, PLAIN, "cfcec6")
    for ring, z in ((BASE, DECK), (terrace, TERRACE), (UPPER, ROOF)):
        for w in m.walls(ring):
            if w.length > 5:
                w.box(w.length / 2, z - .7, w.length, .5, 1.15, WHITE, out=.05)
    for w in m.walls(BASE):
        if w.length > 5:
            w.box(w.length / 2, 6, w.length, .36, .8, WHITE, out=.06)
            w.box(w.length / 2, 14.8, w.length, .3, .5, STEEL, out=.05)
            if m.detail:
                n = max(1, round(w.length / 7.4))
                for i in range(n + 1):
                    w.box(w.length * i / n, 0, .34, .5, DECK - .7, STEEL, out=.08)
    # Bus bays along the east half, behind the street wall.
    south, east = m.wall(BASE[5], BASE[6]), m.wall(BASE[7], BASE[8])
    for w, n in ((south, 5), (east, 8)):
        for i in range(n):
            s = w.length * (i + .5) / n
            w.panel(s, .3, w.length / n - 1.6, 5, warm("d3bd94") if i % 3 == 1 else glass("37474f"), .3)
    # Lawns on the main podium roof, separated by paths.
    for x, y, w, d, tone in (
        (45.2, 28.6, 27, 11.2, GREEN), (45.6, -1.9, 26, 9.4, GREEN2),
        (39.8, 12.5, 6.2, 15, GREEN), (39.8, -15.4, 6.2, 13, GREEN2),
        (57.1, 12.4, 4, 16, GREEN2), (57.1, -15.4, 4, 13, GREEN),
        (47, -26.4, 23, 5, GREEN),
    ):
        m.box(x, y, ROOF, w, d, .28, tone, bottom=False)
    for x, y, w, d in WELLS:
        m.box(x, y, ROOF, w, d, .9, "e2e3de", bottom=False, top="8c9699")
        m.box(x - w * .28, y, ROOF + .9, w * .38, d - .8, 1.4, "f0f0ec", bottom=False)
        for i in range(4 if m.detail else 2):
            n = 4 if m.detail else 2
            m.box(x + w * .2, y + d * ((i + .5) / n - .5) * .86, ROOF + .9, w * .4, d / n * .6, 1.5, STEEL, bottom=False)
    for y in (-14, 9):
        m.box(26.2, y, ROOF, 1.5, 15, .85, "5d7748", bottom=False)
    # Low roofs beside Lake Shore Boulevard and beside the rail park.
    m.cap([(-30.6, -54.8), (-24.2, -54.8), (-24.2, -40.4), (-30.6, -40.4)], DECK + .16, GREEN)
    m.cap([(-20.4, -52.6), (-12, -52.6), (6, -47), (15.6, -44.2), (15.6, -39.6), (-20.4, -39.6)], DECK + .16, GREEN2)
    m.box(66.9 + 2.2, 8, DECK, 3.6, 66, .16, GREEN, bottom=False)
    m.box(28, 41.6, DECK, 58, 6.4, .16, GREEN2, bottom=False)
    if m.detail:
        for i in range(13):                # terrace tables
            y = -25 + i * 3.9
            m.box(62.8, y, TERRACE, 1.6, .9, .74, "93745a", bottom=False)
        for i in range(9):
            m.box(22.4, -26 + i * 6.4, ROOF, 1.6, 1.6, .74, "a37e5e", bottom=False)
    for x, y in ((24, -20), (24, 0), (24, 20), (62.8, -10), (62.8, 14)):
        m.light(x, y, (ROOF if x < 60 else TERRACE) + .6, 6, "ffd29a")


def canopy(m):
    """Lobby canopy over surveyed columns on Bay Street."""
    west, east, south, north, z = -36.6, -21.2, -33.6, 32.4, 21.8
    m.box((west + east) / 2, (south + north) / 2, z, east - west, north - south, .55,
          WHITE, top=glass("86a4ad"))
    for i in range(6):
        m.column(-34.3, 27.3 - 11.22 * i, 0, .42, z, WHITE, 10 if m.detail else 6, cap=False)
    if m.detail:
        # A diagonal roof grid, clipped to the canopy.
        wide, deep, pitch = east - west, north - south, 4.4
        for sign in (1, -1):
            for i in range(-4, 16):
                v0 = i * pitch if sign > 0 else i * pitch + wide
                points = []
                for t in range(2):
                    points.append((t * wide, v0 + sign * t * wide))
                (u, v), (p, q) = points
                lo, hi = 0., 1.
                for edge in (0., deep):
                    t = (edge - v) / (q - v)
                    if (edge == 0) == (q > v):
                        lo = max(lo, t)
                    else:
                        hi = min(hi, t)
                if hi - lo > .04:
                    m.beam((west + wide * lo, south + v + (q - v) * lo, z + .58),
                           (west + wide * hi, south + v + (q - v) * hi, z + .58), .1, WHITE, 3)
    for i in range(3):
        m.light(-29.5, 21.7 - 22.4 * i, 5, 9, "ffd9a2")


def build(m):
    podium(m)
    canopy(m)
    tower(m)
    crown(m)
    south_roof(m)
