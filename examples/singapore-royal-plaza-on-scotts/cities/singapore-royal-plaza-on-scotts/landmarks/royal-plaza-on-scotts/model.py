"""Royal Plaza on Scotts. Scotts Road is on the negative Y side."""

from math import cos, sin, pi
from zlib import crc32
from art import ashlar, glass, lit, metal, pavers, turf, warm, water

SLAB = (-35.0, -55.5, -18.0, -3.0)  # west, south, east, north, metres
BLOCK = (-35.15, -57.6, -10.1, -43.0)
POD = (-10.1, -53.2, 41.0, -7.9)

PLACE = dict(
    name="Royal Plaza on Scotts",
    at=[103.832189125, 1.307485121],
    angle=65.1,
    group="attraction",
    view=[2, -31, 21, 18.15, 59, -72],
    anchor=[-26.5, -28, 56],
    detail=95,
    replace=[
        [(-35, -57.6), (-10.1, -57.6), (-10.1, -8), (-18, -8), (-18, -3), (-35, -3)],
        [(-10.1, -53.2), (41, -53.2), (41, -7.9), (-10.1, -7.9)],
    ],
    lot=dict(
        # Stop before the service lane and the separate building behind the slab.
        ground=[(-35.8, -61.0), (41.3, -61.0), (41.3, -7.6), (-17.4, -7.6), (-17.4, -2.7), (-35.8, -2.7)],
        surface="plaza",
    ),
)

WALL = "d3bfa4"
PIER = "e0cfb6"
BAND = "c8b192"
STONE = ashlar("dfd0b8")
PANE = glass("3d4b55")
GREEN = glass("4b7a70")
FIN = metal("ccd0ce")
STEEL = metal("d9dbd8")
DARK = "4d5154"
ROOF = "a29b90"
DECK = "b5b1a8"
RED = "a93437"

FLOORS, BAYS = 13, 12
BASE, STEP = 9.4, 3.05  # guest floors above lobby and mezzanine
EAVE = BASE + FLOORS * STEP
TOP = EAVE + 1.0
Y0, Y1 = -54.0, -4.5
BAY = (Y1 - Y0) / BAYS


def occupied(side, floor, room):
    """Same scattered rooms at both detail levels."""
    return crc32(f"{side}/{floor}/{room}".encode()) % 100 < 19


def slab(m):
    w, s, e, n = SLAB
    mid = (w + e) / 2
    # End walls and recessed window planes. One face owns each surface.
    m.box(mid, (s + Y0) / 2, 0, e - w, Y0 - s, TOP, WALL)
    m.box(mid, (Y1 + n) / 2, 0, e - w, n - Y1, TOP, WALL)
    m.box(mid, (Y0 + Y1) / 2, 0, e - w, Y1 - Y0, BASE, WALL, top=False, bottom=False)
    m.box(mid, (Y0 + Y1) / 2, TOP - 0.4, e - w - 1.2, Y1 - Y0, 0.02, ROOF, bottom=False)
    for side, x, out in ((0, e, 1), (1, w, -1)):
        plane = x - out * 0.55

        def face(y0, y1, z0, z1, paint, dx=0.0):
            a, b = (y0, y1) if out > 0 else (y1, y0)
            q = plane + out * dx
            m.quad((q, a, z0), (q, b, z0), (q, b, z1), (q, a, z1), paint)

        face(Y0, Y1, BASE, EAVE, PANE)
        for f in range(FLOORS + 1):
            z = BASE + f * STEP
            height = 1.0 if f < FLOORS else TOP - EAVE
            m.box(x - out * 0.38, (Y0 + Y1) / 2, z, 0.44, Y1 - Y0, height, BAND)
        for b in range(BAYS + 1):
            m.box(x - out * 0.22, Y0 + b * BAY, BASE, 0.62, 0.62, TOP - BASE, PIER, bottom=False)
        for f in range(FLOORS):
            z = BASE + f * STEP + 1.02
            for b in range(BAYS):
                if occupied(side, f, b):
                    y = Y0 + b * BAY + 0.36
                    face(y, y + BAY - 0.72, z, z + STEP - 1.05, warm("a89a82"), 0.05)
                if m.detail:
                    y = Y0 + (b + 0.5) * BAY
                    for dy in (-BAY / 6, BAY / 6):  # three panes to a room
                        face(y + dy - 0.05, y + dy + 0.05, z, z + STEP - 1.03, DARK, 0.09)
    # Stair and lift walls rise above both ends, offset as in the original plan.
    m.box(w + 2.6, s + 1.4, TOP, 5.2, 2.8, 2.3, WALL, bottom=False)
    m.box(e - 2.8, n - 1.4, TOP, 5.6, 2.8, 2.3, WALL, bottom=False)
    # Long roof plant enclosure.
    m.box(mid, -26, TOP - 0.38, 8.6, 31, 4.1, "9b8a74", bottom=False)
    m.box(mid, -26, TOP + 3.72, 9, 31.4, 0.3, "b7a78f")
    for i in range(3):
        y = -35 + i * 9
        m.box(mid, y, TOP + 4.02, 4.2, 5.2, 1.2, metal("aeb3b2"), bottom=False)
        if m.detail:
            for dy in (-1.25, 1.25):
                m.column(mid, y + dy, TOP + 5.22, 0.9, 0.12, DARK, 10)
    if m.detail:
        for i in range(4, FLOORS + 1):  # panel joints on the blind street wall
            m.box(mid, s - 0.02, BASE + i * STEP, e - w, 0.05, 0.07, "b5a086")
        m.box(w + 5.4, s - 0.03, 20.3, 0.3, 0.08, TOP - 20.3, "b5a086")
        for y in (-48, -45):
            m.box(mid + 2, y, TOP - 0.38, 2.6, 2, 1.4, metal("b4b8b6"), bottom=False)


def street_block(m):
    w, s, e, n = BLOCK
    mid, y = (w + e) / 2, (s + n) / 2
    m.box(mid, y, 0, e - w, n - s, 20.2, STONE, top=False, bottom=False)
    m.box(mid, y, 19.6, e - w - 0.7, n - s - 0.7, 0.05, ROOF, bottom=False)
    for x0, width in ((w + 0.18, 0.36), (e - 0.18, 0.36)):
        m.box(x0, y, 20.2, width, n - s, 0.18, "eee2cf")
    m.box(mid, s + 0.18, 20.2, e - w - 0.72, 0.36, 0.18, "eee2cf")
    m.box(-14, y + 1, 19.65, 4.6, 6, 1.7, "b5aa99", bottom=False)
    # Low lobby link between the slab and podium.
    m.box(-14.05, -25.5, 0, 7.9, 35, 11.5, WALL, top=ROOF, bottom=False)
    # Restaurant window beside the lobby entrance.
    m.box(e - 6.8, s - 0.08, 1.0, 11.8, 0.16, 3.5, glass("6f8d92"))
    m.box(e - 9.2, s - 0.18, 1.2, 3.6, 0.06, 3.1, warm("bd9f77"))
    if m.detail:
        for i in range(6):
            m.box(e - 12.7 + i * 2.36, s - 0.24, 1, 0.1, 0.1, 3.5, STEEL)
        for i in range(1, 9):  # tall stone courses
            m.box(w + i * 2.77, s - 0.02, 7.7, 0.06, 0.05, 12.3, "cdbb9f")
        m.box(w + 5.2, s - 0.09, 2.7, 4.6, 0.1, 1.25, "cbb692")  # blank sign panel


def curved(grow=0.0, west=None, north=None):
    """Podium outline with the rounded corner beside the hotel entrance."""
    w, s, e, n = POD
    west = w if west is None else west
    north = n if north is None else north
    r = 7.5
    ring = [(west - grow, north), (west - grow, s + r)]
    ring += [(west + r - (r + grow) * cos(t), s + r - (r + grow) * sin(t)) for t in (pi / 8, pi / 4, 3 * pi / 8, pi / 2)]
    ring += [(e - r + (r + grow) * sin(t), s + r - (r + grow) * cos(t)) for t in (0, pi / 8, pi / 4, 3 * pi / 8, pi / 2)]
    ring += [(e + grow, north)]
    return ring


def podium(m):
    w, s, e, n = POD
    inner = curved(-1.1)
    m.prism(inner, 0, 6.2, glass("52666b"), cap=False)
    # Shop bays stay individually lit below the metal fascia.
    for i in range(8):
        x = w + 9.5 + i * 4.65
        paint = warm("c5ae8a") if i in (0, 2, 3, 6) else glass("617a80")
        m.box(x, s + 0.98, 0.5, 3.7, 0.16, 4.6, paint)
        m.box(x + 2.32, s + 0.75, 0, 0.75, 0.75, 6.2, STONE, top=False, bottom=False)
    m.prism(curved(-0.35), 6.2, 17.2, "8d9391", cap=False, bottom=True)
    for i in range(6):
        z = 6.7 + i * 1.8
        m.prism(curved(0.05), z, z + 0.72, FIN, bottom=True)
        if m.detail:
            m.prism(curved(0.3), z + 0.72, z + 0.9, STEEL, bottom=True)
    m.prism(curved(-0.1), 17.2, 18.5, DARK, cap=ROOF, bottom=True)

    # Function rooms wrap the street side of the pool court.
    m.box(15.5, -45.1, 18.5, 43, 11.8, 3.6, GREEN, top=False, bottom=False)
    m.box(15.5, -45.1, 22.1, 44, 12.8, 0.45, DECK)
    m.box(32, -24, 18.5, 14, 30.4, 3.6, GREEN, top=False, bottom=False)
    m.box(32, -24, 22.1, 15, 30.4, 0.45, DECK)
    # Folded red walls above the glazing face the pool.
    m.box(9, -38.9, 21.0, 31, 0.5, 4.2, RED)
    m.box(24.7, -24, 21.0, 0.5, 30, 4.2, RED)
    m.box(9, -38.95, 18.5, 31, 0.35, 0.8, DARK)
    m.box(24.75, -24, 18.5, 0.35, 30, 0.8, DARK)
    m.box(7.2, -23.5, 18.5, 33.6, 29, 0.12, turf("5e8248"), bottom=False)
    m.box(12.8, -32.6, 18.62, 17.2, 9.4, 0.16, "bcb9b1", bottom=False)
    m.box(12.8, -32.6, 18.79, 15.8, 8, 0.05, water("3ba5c1"), bottom=False)
    m.box(-4.8, -23.5, 18.62, 7.2, 27, 0.1, "7c4f3c", bottom=False)
    for x, y, a, b in ((32, -17, 7, 5), (32, -29, 6, 8), (8, -45.5, 9, 5), (24, -45.5, 7, 5)):
        m.box(x, y, 22.55, a, b, 1.5, metal("a9afad"), bottom=False)
    if m.detail:
        for i in range(15):
            m.box(-4 + i * 2.8, -51.05, 18.5, 0.1, 0.1, 3.6, STEEL, top=False, bottom=False)
        for i in range(10):
            m.box(-4.8 + i * 3, -39.18, 18.9, 0.1, 0.1, 2.1, STEEL)
            m.box(24.42, -37 + i * 2.9, 18.9, 0.1, 0.1, 2.1, STEEL)
        for i, paint in enumerate(("57b7c7", "d65383", "a5ca5a", "e29a42", "57b7c7", "d65383")):
            m.box(5 + i * 3, -25, 18.62, 0.75, 1.9, 0.42, paint)
        for i in range(6):
            m.dome(-7.2, -34 + i * 4.6, 18.7, 0.95, 1.5, "587344", 8, 3)
        for i in range(4):
            m.box(8 + i * 4.8, -12, 18.62, 0.1, 0.1, 2.4, DARK)
            m.box(8 + i * 4.8, -12, 20.95, 2.8, 2.8, 0.13, RED)


def canopy(m):
    # One shallow curve links the stone block to the podium entrance.
    front = [(-33.5, -59.2), (-26, -60.1), (-18, -60.7), (-10, -60.6), (-3, -59.6), (3.5, -57.4), (9, -54.2)]
    back = [(9, -53.0), (-2.6, -53.0), (-6.5, -51.6), (-9.7, -48), (-9.7, -57.4), (-33.5, -57.4)]
    ring = front + back
    m.prism(ring, 5.3, 6.65, STEEL, cap="b8b5ad", bottom=True)
    for i in range(len(front) - 1):
        a, b = front[i], front[i + 1]
        if m.detail:
            m.beam((a[0], a[1] + 0.15, 7.6), (b[0], b[1] + 0.15, 7.6), 0.05, STEEL, 4)
            m.beam((a[0], a[1] + 0.15, 6.65), (a[0], a[1] + 0.15, 7.6), 0.04, STEEL, 4)
            m.beam((a[0], a[1] + 0.5, 5.24), (b[0], b[1] + 0.5, 5.24), 0.06, lit("e9cd76"), 4)
    m.box(-9.9, -48.6, 0, 0.5, 9.5, 5.2, warm("b99a70"))
    for i in range(3):
        m.box(-7.6, -54.4 + i * 0.5, 0, 6.2, 1.5 - i * 0.3, 0.17 * (i + 1), "c9b697")
    m.light(-18, -58.8, 5.0, 5, "ffd394")
    m.light(-5, -57.0, 5.0, 5, "ffd394")
    if m.detail:
        for i in range(6):
            x = -22 + i * 2.1
            m.column(x, -59.3, 0, 0.24, 1.05, "eeece6", 8, 0.36)
            m.dome(x, -59.3, 1.05, 0.42, 0.75, "4f7041", 8, 4)


def build(m):
    m.cap(PLACE["lot"]["ground"], 0.04, pavers("a5a099"))
    slab(m)
    street_block(m)
    podium(m)
    canopy(m)
