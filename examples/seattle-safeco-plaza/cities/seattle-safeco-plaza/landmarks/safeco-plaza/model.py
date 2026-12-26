"""Safeco Plaza, Seattle. Fourth Avenue is on the negative Y side, Spring Street on positive X.

Height zero is the Fourth Avenue plaza. Plan, bays, storeys and roof levels come from USGS lidar.
"""
from zlib import crc32

from art import glass, leaf, metal, rectangle, warm, window

PLACE = dict(
    name="Safeco Plaza",
    at=[-122.33384262, 47.60611534],
    angle=121.8,
    group="attraction",
    view=[0, 0, 82, 17.05, 60, 24],
    detail=65,
    replace=[[
        (-26, -38), (-20.7, -38), (-20.7, -23.3), (23.5, -23.3), (23.5, -30), (25.5, -42),
        (43, -42), (43, -14), (36.6, -14), (36.6, 12), (21, 12), (21, 23.3), (13, 23.3),
        (13, 26), (-11, 26), (-11, 23.3), (-20.7, 23.3), (-20.7, 12), (-26, 12),
    ]],
    lot=dict(ground=[-30, -43, 44.5, 28], surface="plaza"),
)

HX, HY = 19.33, 22.2  # wall planes
MODULE, STOREY = 1.423, 3.653
SOFFIT, DECK, PARAPET = 11.0, 169.95, 171.2
ROWS = [*range(5, 16), *range(18, 31), *range(33, 45)]  # 11, 13 and 12 window rows

BRONZE = metal("665243")
FIN = metal("5f4c3f")
COLUMN = metal("594739")
LOUVRE = metal("3a3230")
PANE = glass("4a3c31")
STONE = "6d625b"
PAVING = "a59a8f"
ROOF = "b9b2a6"


def rooms(face, floor, bays):
    """Split one row into dark runs and small lit rooms. The same rooms serve both detail levels."""
    runs, i = [], 0
    while i < bays:
        key = crc32(f"{face}/{floor}/{i}".encode())
        n = min(bays-i, 1+key % 3)
        kind = (key >> 8) % 100
        lamp = warm("2f2620") if kind < 9 else window("2f2822") if kind < 15 else None
        if runs and lamp is None and runs[-1][2] is None:
            runs[-1][1] += n
        else:
            runs.append([i, n, lamp])
        i += n
    return runs


def facade(m, face, wall, bays):
    mid, half = wall.length/2, bays*MODULE/2

    def strip(z, top, tint):
        wall.panel(mid, z, 2*half, top-z, tint, 0)

    z = SOFFIT
    for k in ROWS:
        sill = STOREY*k+.55
        if sill-z > 5:  # louvred plant floors
            strip(z, z+.8, BRONZE)
            strip(z+.8, sill-1.4, LOUVRE)
            strip(sill-1.4, sill, BRONZE)
        else:
            strip(z, sill, BRONZE)
        for i, n, lamp in rooms(face, k, bays):
            wall.panel(mid-half+(i+n/2)*MODULE, sill, n*MODULE, 2.05, lamp or PANE, 0)
        if m.detail:  # sill ledge under each window row
            a, b = mid-half, mid+half
            m.quad(wall.pt(a, sill, .13), wall.pt(b, sill, .13), wall.pt(b, sill), wall.pt(a, sill), BRONZE)
            m.quad(wall.pt(a, sill-.16, .13), wall.pt(b, sill-.16, .13), wall.pt(b, sill, .13), wall.pt(a, sill, .13), BRONZE)
        z = sill+2.05
    strip(z, z+.9, BRONZE)
    strip(z+.9, 170.3, LOUVRE)
    strip(170.3, PARAPET, BRONZE)

    if m.detail:  # from afar the fins are thinner than a pixel
        for i in range(bays+1):
            s = mid-half+i*MODULE
            lo, hi = SOFFIT, PARAPET
            a, b = s-.07, s+.07
            m.quad(wall.pt(a, lo, .26), wall.pt(b, lo, .26), wall.pt(b, hi, .26), wall.pt(a, hi, .26), FIN)
            m.quad(wall.pt(a, lo), wall.pt(a, lo, .26), wall.pt(a, hi, .26), wall.pt(a, hi), FIN)
            m.quad(wall.pt(b, lo, .26), wall.pt(b, lo), wall.pt(b, hi), wall.pt(b, hi, .26), FIN)


def lobby(m):
    """Two-storey glass hall, set back behind the corner columns."""
    ring = rectangle(0, 0, 33, 38.8)
    for f, wall in enumerate(m.walls(ring)):
        n = 6 if f % 2 == 0 else 7
        step = wall.length/n
        for i in range(n):
            s = (i+.5)*step
            wall.panel(s, .1, step, 5.1, warm("3a2f27") if (i+f) % 3 == 0 else window("3a3028") if (i+f) % 3 == 1 else PANE, 0)
            wall.panel(s, 5.2, step, SOFFIT-5.2, warm("3a2f27") if (2*i+f) % 5 == 0 else PANE, 0)
            wall.box(i*step, .1, 1.1 if i else 1.5, .7, SOFFIT-.1, COLUMN, .1, False)
        wall.box(wall.length/2, 4.95, wall.length, .5, .5, BRONZE, .2)
        if m.detail:
            for i in range(n*4):
                if i % 4:
                    wall.panel(i*step/4, .1, .09, SOFFIT-.1, FIN, .05)
    m.quad(*[(x, y, SOFFIT) for x, y in rectangle(0, 0, 2*HX, 2*HY)[::-1]], BRONZE)
    if m.detail:
        for x in (-17.9, 17.9):
            for y in (-14, 0, 14):
                m.light(x, y, 10.6, 6, "ffc98e")
        for x in (-10, 0, 10):
            m.light(x, -20.8, 10.6, 6, "ffc98e")


def corners(m):
    """Cross-shaped steel columns, slightly wider at the foot."""
    a, b = 1.07, .56
    for sx in (-1, 1):
        for sy in (-1, 1):
            def ring(k):
                return [(sx*19.6+x*k, sy*22.2+y*k) for x, y in (
                    (-b, -a), (b, -a), (b, -b), (a, -b), (a, b), (b, b),
                    (b, a), (-b, a), (-b, b), (-a, b), (-a, -b), (-b, -b))]
            m.prism(ring(1.24), .1, PARAPET+.05, COLUMN, roof=ring(1))


def roof(m):
    outer, inner = rectangle(0, 0, 2*HX, 2*HY), rectangle(0, 0, 2*HX-1.5, 2*HY-1.5)
    m.cap(inner, DECK, ROOF)
    m.cap(outer, PARAPET, BRONZE, holes=[inner])
    m.sides(inner[::-1], DECK, inner[::-1], PARAPET, STONE)
    # Raised helipad deck over the core, pale centre and darker margin.
    m.box(0, -.2, DECK, 19.8, 25.5, 1.38, "aaa398", bottom=False)
    m.box(0, -1.6, DECK+1.38, 14.6, 17.6, .07, "e6e3dc", bottom=False)
    m.box(-15.05, 8.5, DECK, 2.6, 3.5, 1.25, "d9d4c8", bottom=False)
    m.box(15.3, 8.7, DECK, 1.9, 2.9, .85, "e2ded4", bottom=False)
    # Two rows of four open wells beside the Third Avenue parapet.
    for x in (-11.3, -8.5, -5.7, -3, 3, 5.7, 8.5, 11.3):
        m.box(x, 17.9, DECK, 2.1, 2.7, .1, "242527", bottom=False)
    # Window-washing rig, its boom and one mast.
    m.box(-11.9, 8.2, DECK, 1.7, 3.8, 2.75, metal("bfc3c2"), bottom=False)
    m.box(-11.9, 8.4, DECK+2.75, .7, 3.6, 2.3, metal("8b9194"), bottom=False)
    m.beam((-11.9, 9.5, 173.4), (-11.5, 13.4, 173.6), .2, metal("8b9194"), 4)
    m.column(0, 19.6, DECK, .1, 7.15, metal("8b9194"), 5)
    m.light(0, 19.6, 177.2, 1.2, "ff5a48", True)


def pavilion(m, x, y, w, d, top, key):
    """One-storey retail wing with bronze frame and blank fascia."""
    m.box(x, y, .1, w, d, .5, STONE, top=False, bottom=False)
    for f, wall in enumerate(m.walls(rectangle(x, y, w, d))):
        n = max(2, round(wall.length/3.4))
        step = wall.length/n
        for i in range(n):
            lit = crc32(f"{key}/{f}/{i}".encode()) % 5 < 2
            wall.panel((i+.5)*step, .6, step, top-1.5, warm("3a2f27") if lit else PANE, 0)
            if m.detail:
                wall.panel(i*step+.09, .6, .18, top-1.5, FIN, .05)
    m.box(x, y, top-.9, w+.5, d+.5, .9, BRONZE, top=ROOF)


def grounds(m):
    m.box(7.2, -7.5, .02, 73.4, 69, .08, PAVING, bottom=False)
    pavilion(m, 28.8, -1, 15.4, 26, 4.75, "a")
    pavilion(m, 32.2, -20.4, 16.4, 12.2, 4.45, "b")
    pavilion(m, 34.2, -36.4, 16.4, 10.8, 4.45, "c")
    pavilion(m, 28, -28.8, 4.6, 4.2, 4.3, "d")
    pavilion(m, -23.6, -13, 5.2, 49.5, 4.45, "e")
    pavilion(m, 1, 23.8, 23.8, 4.2, 4.4, "f")
    # Terrace walls and the planted Madison Street edge.
    m.box(42.4, 7, .1, 1.1, 38, 1.15, STONE, bottom=False)
    m.box(32, 25.9, .1, 21.9, 1, 1.15, STONE, bottom=False)
    m.box(-27.7, -13, .1, 1.7, 49.5, 1.2, STONE, bottom=False)
    m.box(-27.7, -13, 1.3, 1.3, 48.6, 1.1, leaf("5d7444"), bottom=False)
    m.box(.3, -32.1, .1, 12.6, 2.3, .55, STONE, bottom=False)
    m.box(.3, -32.1, .65, 12, 1.7, .35, leaf("647c49"), bottom=False)
    for x, y in ((18, -26.2), (-18, -26.2)):
        m.tree(x, y, .1, 6.2, "oak")
    if m.detail:
        # Pyramid skylights over the Spring Street shops.
        for y in (-9, -4, 1, 6):
            for a, b in zip(q := rectangle(28.8, y, 3, 3), q[1:]+q[:1]):
                m.tri((*a, 4.76), (*b, 4.76), (28.8, y, 6), glass("66757c"))
        # Paving joints on the open plaza, clear of the wings.
        for i in range(8):
            m.box(1, -25.5-i*2.2, .1, 36, .07, .012, "8d8379", bottom=False)
        for y in (-28, -37):
            for x in (-12, 14):
                m.box(x, y, .1, 2.4, .6, .45, "5a4c42", bottom=False)
                m.light(x, y, 3.4, 5, "ffc98e")


def build(m):
    tower = rectangle(0, 0, 2*HX, 2*HY)
    for f, wall in enumerate(m.walls(tower)):
        facade(m, f, wall, 26 if f % 2 == 0 else 30)
    lobby(m)
    corners(m)
    roof(m)
    grounds(m)
