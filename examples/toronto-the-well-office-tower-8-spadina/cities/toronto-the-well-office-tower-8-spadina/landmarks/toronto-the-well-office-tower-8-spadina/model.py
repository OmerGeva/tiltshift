"""8 Spadina, the stepped office tower at The Well. Front Street is on negative Y.

Outlines and roof heights are survey values. Soffits, bracing modules, floor
lines, facade colors and roof furniture are estimates.
"""

from math import cos, pi, sin

from art import clear_glass, curtain, glass, leaf, metal, warm

BASE = [(-22.5, -39.7), (29.07, -35.5), (29.1, 30.7), (28.6, 45.5), (-7.2, 45.5), (-7.2, 24.7), (-22.5, 24.7)]

PLACE = dict(
    name="8 Spadina",
    at=[-79.3947, 43.6430],
    angle=15.72,
    group="tower",
    detail=62,
    view=[3, 0, 84, 17.3, 58, -42],
    anchor=[-12, -6, 178],
    replace=[BASE],
    lot=dict(
        ground=[(-22.8, -40.6), (29.9, -36.4), (29.9, 46), (-7.5, 46), (-7.5, 25), (-22.8, 25)],
        surface="plaza",
    ),
)

STEEL = metal("d3d8d9")
BRACE = metal("c3cbce")
SEAM = metal("9db4bb")
WALL = curtain("47858f")
SPANDREL = glass("36606f")
DARK = glass("1d2f39")
CONCRETE = "bdbab2"
RUST = "a34f35"
PALE = "dcdad2"
LOUVER = metal("a39c93")
FLOOR = 4.5

# west, east, body south, body north, blade south, blade north, soffit, roof, top, modules
SLABS = [
    (-22.5, -2.5, -36.9, 23.1, -38.0, 24.7, 31, 170.9, 175.2, 8),
    (-2.3, 16.5, -29.4, 30.7, -30.6, 32.2, 35, 120.8, 125.1, 5),
    (16.7, 28.6, -21.2, 35.2, -22.3, 36.5, 32, 84.0, 87.9, 3),
]


def rounded(x, y, w, d, r, n):
    return [
        (x + sx * (w / 2 - r) + r * cos(a), y + sy * (d / 2 - r) + r * sin(a))
        for q, (sx, sy) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1)))
        for a in (q * pi / 2 + i * pi / 2 / n for i in range(n + 1))
    ]


def planter(m, x, y, z, w, d):
    n = 4 if m.detail else 1
    m.prism(rounded(x, y, w, d, 2.2, n), z, z + 0.55, PALE)
    m.cap(rounded(x, y, w - 0.9, d - 0.9, 1.9, n), z + 0.68, leaf("6f8450"))


def slab(m, west, east, south, north, tip_s, tip_n, soffit, roof, top, modules):
    mid, width = (west + east) / 2, east - west
    body = [(west, south), (east, south), (east, north), (west, north)]
    m.prism(body, soffit, roof, WALL, cap=PALE, bottom=True)
    step = (roof - soffit) / modules

    # Long steel-edged side walls run past both ends and above the roof.
    for x, side in ((west + 0.35, -1), (east - 0.35, 1)):
        m.box(x, (south + north) / 2, roof, 0.7, north - south, top - roof, glass("5d95a5"), top=STEEL, bottom=False)
        for y, tip in ((south, tip_s), (north, tip_n)):
            m.box(x, (y + tip) / 2, soffit - 0.6, 0.9, abs(tip - y) + 0.1, top - soffit + 0.6, STEEL)

    for (a, b), out in ((((west, south), (east, south)), 1), (((east, north), (west, north)), -1)):
        wall = m.wall(a, b)
        y = a[1] - out * 0.62
        for i in range(modules + 1):
            z = soffit + i * step
            wall.box(width / 2, z - 0.35, width - 1.6, 0.5, 0.7, STEEL, out=0.4)
        for i in range(modules):
            z = soffit + i * step
            m.beam((west + 0.9, y, z + 0.3), (east - 0.9, y, z + step - 0.3), 0.27, BRACE, 4)
            m.beam((east - 0.9, y, z + 0.3), (west + 0.9, y, z + step - 0.3), 0.27, BRACE, 4)
        # Glass guard between the blades.
        wall.panel(width / 2, roof, width - 1.8, 2.6, clear_glass("a9d3da"), 0.05)
        wall.model.quad(wall.pt(width - 0.9, roof, 0), wall.pt(0.9, roof, 0),
                        wall.pt(0.9, roof + 2.6, 0), wall.pt(width - 0.9, roof + 2.6, 0), clear_glass("a9d3da"))
        if m.detail:
            z = soffit + FLOOR
            while z < roof - 1:
                wall.panel(width / 2, z - 0.32, width - 1.8, 0.64, SPANDREL, 0.05)
                z += FLOOR
            wall.row(round(width / 1.55) - 1, soffit, roof - soffit, 0.09, SEAM, 1.0, 0.09)

    for a, b in (((east, south), (east, north)), ((west, north), (west, south))):
        wall = m.wall(a, b)
        run = wall.length
        for i in range(modules + 1):
            wall.panel(run / 2, soffit + i * step - 0.2, run, 0.42, STEEL, 0.12)
        for s in (3.6, run - 3.6):
            wall.panel(s, soffit, 0.95, roof - soffit, DARK, 0.10)
            wall.panel(s + (0.65 if s < run / 2 else -0.65), soffit, 0.3, roof - soffit, STEEL, 0.13)
        if m.detail:
            z = soffit + FLOOR
            while z < roof - 1:
                wall.panel(run / 2, z - 0.32, run, 0.64, SPANDREL, 0.04)
                z += FLOOR
            wall.row(round(run / 3), soffit, roof - soffit, 0.1, SEAM, 0.2, 0.08)


def base(m):
    south, east = m.wall(BASE[0], BASE[1]), m.wall(BASE[1], BASE[2])
    # Deep ground floor, terracotta screen and dark office glass.
    m.prism([(-22.5, -36.9), (26.4, -32.9), (26.4, 45.5), (-7.2, 45.5), (-7.2, 24.7), (-22.5, 24.7)],
            0, 10.4, glass("40535a"), cap=False)
    lower = [(-22.5, -39.7), (29.07, -35.5), (29.1, 30.7), (-7.2, 30.7), (-7.2, 24.7), (-22.5, 24.7)]
    m.prism(lower, 10.4, 25.9, curtain("35606b"), cap=PALE, bottom=True)
    m.prism([(-7.2, 30.7), (29.1, 30.7), (28.6, 45.5), (-7.2, 45.5)], 10.4, 21.4, curtain("35606b"), cap=PALE, bottom=True)

    screen = 37.5
    south.box(screen / 2, 5.4, screen, 2.5, 5, "4a2d25", out=-1.0)
    for z, h in ((5.3, 1.5), (9.2, 1.3)):
        south.box(screen / 2, z, screen, 0.5, h, RUST, out=0.35)
    south.panel(31.2, 6.4, 11.2, 3.5, "344a57", 0.78)  # blank sign panel
    for i in range(9):
        x, y = south.xy(1.2 + i * 6.12, -0.9)
        m.column(x, y, 0, 0.62, 5.4 if i < 6 else 10.4, CONCRETE, 10 if m.detail else 5, cap=False)
    for i in range(8):
        x, y = east.xy(8 + i * 7.6, -0.9)
        m.column(x, y, 0, 0.62, 10.4, CONCRETE, 10 if m.detail else 5, cap=False)

    # Occupied lobby and shop bays, in both versions.
    shop = m.wall((-22.5, -36.9), (26.4, -32.9))
    for i in (0, 2, 3, 5, 7):
        shop.panel(3.1 + i * 6.1, 0.4, 4.9, 4.4, warm("b3a081"), 0.06)
    lobby = m.wall((26.4, -32.9), (26.4, 45.5))
    for i in (0, 1, 2, 4):
        lobby.panel(4 + i * 7.6, 0.4, 6.2, 8.8, warm("b7a27e"), 0.06)

    for wall, height in ((south, 25.9), (east, 25.9)):
        for z in (10.4, 15.5, 20.7, height - 0.3):
            wall.panel(wall.length / 2, z, wall.length, 0.32, SEAM, 0.08)
        wall.panel(wall.length / 2, height, wall.length, 1.15, clear_glass("a9d3da"), 0.02)
        if m.detail:
            wall.row(round(wall.length / 2.9), 10.4, height - 10.4, 0.1, SEAM, 0, 0.1)
    north = m.wall((29.1, 30.7), (28.6, 45.5))
    for z in (10.4, 15.5, 21.1):
        north.panel(north.length / 2, z, north.length, 0.32, SEAM, 0.08)
    if m.detail:
        for i in range(50):
            s = 0.4 + i * 0.75
            if s < 25.4:
                south.panel(s, 6.8, 0.2, 2.4, RUST, 0.5)

    # Recessed glass floors under the raised slabs.
    for w, e, s, n, top in ((-20.3, -2.4, -33, 23.5, 31), (-2.4, 16.6, -26, 29.5, 35), (16.6, 26.6, -17.8, 29.5, 32)):
        m.box((w + e) / 2, (s + n) / 2, 25.9, e - w, n - s, top - 25.9, curtain("2c4a55"), top=False, bottom=False)

    planter(m, 22.3, -28.8, 25.9, 8, 8)
    planter(m, 3.7, 40.4, 21.4, 9, 7)
    planter(m, 17.5, 40.6, 21.4, 12, 7.2)


def core(m):
    # Rounded stair and lift shaft against the north side.
    n = 10 if m.detail else 5
    ring = [(-7.2, 23.4), (-2.5, 23.4)] + [
        (-4.85 + 2.35 * cos(pi * i / n), 33.95 + 2.35 * sin(pi * i / n)) for i in range(n + 1)
    ]
    m.prism(ring, 21.4, 157.1, metal("788890"), cap="a9adab")
    m.box(-3.9, 28.6, 157.1, 2.7, 10.4, 2.2, "a1a7a8", bottom=False)
    if m.detail:
        for i in range(1, 30):
            m.sides([(x + (0.05 if x > -4.85 else -0.05), y + (0.05 if y > 33.95 else 0)) for x, y in ring],
                    21.4 + i * FLOOR, [(x + (0.05 if x > -4.85 else -0.05), y + (0.05 if y > 33.95 else 0)) for x, y in ring],
                    21.8 + i * FLOOR, metal("a5b1b5"))


def roofs(m):
    z = 170.9
    for x, y, w, d, top in ((-13.45, 18.3, 9.7, 9.6, 175.8), (-14.95, 11.9, 6.7, 3.2, 175.8),
                            (-5.95, 18.45, 4.9, 9.3, 174.1), (-9.15, -28.15, 5.3, 7.7, 175.2),
                            (-5.0, -28.15, 2.9, 7.7, 173.8)):
        m.box(x, y, z, w, d, top - z, "c9cbc7", bottom=False)
    # Window-cleaning rig on its long rail, and cooling units.
    for x in (-9.3, -6.6):
        m.box(x, -7, z, 0.35, 34, 0.45, STEEL, bottom=False)
    m.box(-7.95, -1, z + 0.45, 3.0, 5.2, 2.2, "e2e2dc", bottom=False)
    m.beam((-7.95, -2, z + 2.9), (-7.95, -17, z + 3.3), 0.42, STEEL, 4)
    for y in (6.5, 2.2, -2.1):
        m.box(-18.8, y, z, 3.4, 3.2, 2.1, "9da5a7", bottom=False)
        if m.detail:
            m.column(-18.8, y, z + 2.1, 1.1, 0.2, "667075", 10)
    # Shade sails over the south-west terrace.
    for y in (-14, -21.5, -29):
        a, b, c = (-21.2, y + 3.2, z + 3.4), (-21.2, y - 3.2, z + 3.1), (-14.2, y, z + 3.8)
        m.tri(a, b, c, "f1eee4")
        m.tri(c, b, a, "f1eee4")
        for p in (a, b, c):
            m.beam((p[0], p[1], z), p, 0.09, STEEL, 3)

    for y, w, d in ((22.7, 12, 9), (11.9, 11, 7.5), (-2.5, 13, 14), (-20.6, 13, 13.5)):
        planter(m, 7.1, y, 120.8, w, d)
    for y, d in ((24.5, 15), (-11.5, 14)):
        planter(m, 22.4, y, 84, 7.6, d)
    if m.detail:
        for x in (4.3, 9.6):
            for y in (6.4, -11.4):
                m.box(x, y, 120.8, 3, 1.1, 0.6, "8c523d", bottom=False)

    # Mechanical louvers near the top of the tall slab.
    for a, b in (((-2.5, -36.9), (-2.5, 23.1)), ((-22.5, 23.1), (-22.5, -36.9))):
        wall = m.wall(a, b)
        for h in (150.4, 155.0, 159.6):
            wall.panel(30, h, 50.5, 2.3, LOUVER, 0.16)
    # Glazed box projecting over Spadina Avenue.
    m.box(29.9, 10.5, 66, 2.6, 11, 12, curtain("35606b"), top=SEAM)
    for h in (66, 77.6):
        m.box(29.95, 10.5, h, 2.8, 11.2, 0.4, SEAM)


def build(m):
    base(m)
    core(m)
    for item in SLABS:
        slab(m, *item)
    roofs(m)
    for y in (-28, -12, 6):
        m.light(28.2, y, 5, 7, "ffc989")
    for x in (-14, 2):
        m.light(x, -38, 4.4, 5, "ffc989")
