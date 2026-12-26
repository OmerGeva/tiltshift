"""Palais Royale, Worli, Mumbai. An octagonal tower around an open atrium."""
from art import ashlar, circle, glass, metal, pavers, warm
from math import cos, pi

PLACE = dict(name="Palais Royale", at=[72.82027778, 18.99916667], angle=0,
             group="attraction", view=[0, 0, 138, 16.7, 58, 152], detail=50,
             replace=[[(-15.3, -37), (15.3, -37), (37, -15.3), (37, 15.3),
                       (15.3, 37), (-15.3, 37), (-37, 15.3), (-37, -15.3)]],
             lot=dict(ground=[(-15.9, -38.4), (15.9, -38.4), (38.4, -15.9), (38.4, 15.9),
                            (15.9, 38.4), (-15.9, 38.4), (-38.4, 15.9), (-38.4, -15.9)], surface="plaza"))

WHITE = ashlar("e9e3d7")
TRIM = ashlar("f4efe5")
STONE = ashlar("d5cab8")
SLAB = "d3ccbd"
SHADE = "8f887c"
GLASS = glass("34424b")
BRONZE = glass("4a4139")
DARK = metal("33363a")
ROOM = warm("8d8069")

TOP = 297.5          # published structural height
BASE = 75.5          # parking and amenity floors below the transfer level
CROWN = 288.3
TIERS, FLOORS = 5, 11
BREAK = 2.6          # service band between tiers
FLOOR = ((CROWN - BASE) / TIERS - BREAK) / FLOORS
HALF, OUT = 15.3, 37.


def octagon(apothem):
    """Flat faces look north, east, south and west."""
    return circle(0, 0, apothem / cos(pi / 8), 8, pi / 8)


def levels():
    for tier in range(TIERS):
        z = BASE + tier * (CROWN - BASE) / TIERS
        yield tier, z, [z + BREAK + i * FLOOR for i in range(FLOORS)]


def occupied(face, floor, bay):
    """A repeatable scatter of lit rooms, without columns or stripes."""
    n = (face * 73856093) ^ (floor * 19349663) ^ (bay * 83492791)
    n = ((n ^ (n >> 13)) * 1274126177) & 0xffffffff
    return (n ^ (n >> 16)) % 100 < 17


def balcony(m, inner, outer, z, h, tint):
    """An open slab. Its ends die into the framed bays."""
    (a, b), (c, d) = (inner.a, inner.b), (outer.a, outer.b)
    m.quad((*c, z), (*d, z), (*d, z + h), (*c, z + h), tint)
    m.quad((*c, z + h), (*d, z + h), (*b, z + h), (*a, z + h), tint)
    if m.detail:
        m.quad((*a, z), (*b, z), (*d, z), (*c, z), SHADE)


def diagonal(m, k, inner, outer):
    """Residential terraces, set back behind continuous balconies."""
    mid = inner.length / 2
    for tier, z, floors in levels():
        balcony(m, inner, outer, z, BREAK, TRIM)
        for i, f in enumerate(floors):
            if i:
                balcony(m, inner, outer, f - .35, .95, SLAB)
            n = tier * FLOORS + i
            for bay in range(6):
                if occupied(k, n, bay):
                    inner.panel(mid + (bay - 2.5) * 4.55, f + .62, 3.7, FLOOR - 1.15, ROOM, .07)
        if m.detail:
            for u in (-9.1, 0, 9.1):
                inner.box(mid + u, z + BREAK, .75, .9, FLOOR * FLOORS, SLAB, .4, top=False)
    # Louvred parking and amenity floors, framed by solid corners.
    for i in range(14):
        z = 9.5 + i * 4.55
        outer.panel(outer.length / 2, z, 24.4, 2.35, GLASS if i > 9 else DARK, .06)
        if m.detail:
            outer.box(outer.length / 2, z + .95, 24.4, .3, .32, SLAB, .16)
    outer.panel(outer.length / 2, .3, 24.4, 6.4, GLASS, .06)


def framed(m, k, face):
    """White pilasters, a tall glazed slot and slit windows on the four main faces."""
    s = face.length / 2
    for tier, z, floors in levels():
        face.panel(s, z + BREAK, 11.4, FLOOR * FLOORS, BRONZE, .09)
        for i, f in enumerate(floors):
            n = tier * FLOORS + i
            if m.detail:
                if i:
                    face.panel(s, f - .16, 11.4, .34, DARK, .16)
                for side in (-1, 1):
                    face.panel(s + side * 9.2, f + .7, 2.5, FLOOR - 1.35, GLASS, .09)
            for bay, u in enumerate((-9.2, -3.8, 0, 3.8, 9.2)):
                if occupied(k + 3, n, bay):
                    slit = abs(u) > 5
                    face.panel(s + u, f + .7, 2.5 if slit else 3.3, FLOOR - 1.35, ROOM, .2)
        if not m.detail:
            for side in (-1, 1):
                face.panel(s + side * 9.2, z + BREAK + .7, 2.5, FLOOR * FLOORS - 1.35, SHADE, .07)
        else:
            for u in (-1.9, 1.9):
                face.box(s + u, z + BREAK, .28, .3, FLOOR * FLOORS, DARK, .25, top=False)
    for u in (-6.55, 6.55, -13.95, 13.95):
        face.box(s + u, 0, 1.7 if abs(u) < 9 else 2.7, 1.1, CROWN, TRIM, .3, top=False)
    # Square sky lobby opening, parking slots and the entrance portal.
    face.panel(s, 55.5, 11.4, 15.5, GLASS, .12)
    face.box(s, 53.6, 14.8, 1.5, 1.9, TRIM, .6)
    face.box(s, 71, 14.8, 1.5, 1.9, TRIM, .6)
    for i in range(6):
        face.panel(s, 24.6 + i * 4.55, 11.4, 2.5, DARK, .1)
    face.panel(s, .3, 11.4, 18.8, GLASS, .12)
    face.box(s, 19.1, 14.8, 1.6, 2.2, TRIM, .6)
    face.panel(s, .3, 5.2, 4.4, ROOM, .2)
    if m.detail:
        for u in (-2.85, 2.85):
            face.box(s + u, .3, .3, .35, 18.8, SLAB, .25, top=False)
        for z in (5, 9.7, 14.4):
            face.box(s, z, 11.4, .35, .3, SLAB, .25)
        for u in (-1.9, 1.9):
            face.box(s + u, 55.5, .3, .35, 15.5, SLAB, .25, top=False)
        for z in (60.6, 65.8):
            face.box(s, z, 11.4, .35, .3, SLAB, .25)
    m.light(*face.xy(s, 1.6), 6, 15, "ffd6a0")


def crown(m):
    rim, void = octagon(37.6), octagon(15)
    m.prism(rim, CROWN, TOP - .9, WHITE, cap=False, bottom=True)
    m.sides(rim, TOP - .9, rim, TOP, TRIM)
    # Parapet, sunken terrace and the opening above the atrium.
    inner = octagon(36.4)
    m.cap(rim, TOP, TRIM, [inner[::-1]])
    m.sides(inner[::-1], TOP - 1.3, inner[::-1], TOP, WHITE)
    m.cap(inner, TOP - 1.3, STONE, [void[::-1]])
    curb = octagon(16)
    m.sides(curb, TOP - 1.3, curb, TOP - .3, TRIM)
    m.cap(curb, TOP - .3, TRIM, [void[::-1]])
    m.sides(void[::-1], TOP - 8.5, void[::-1], TOP - .3, STONE)
    m.cap(void, TOP - 8.5, GLASS)
    if m.detail:
        for (a, b), (c, d) in zip(void[:4], void[4:]):
            m.beam((a, b, TOP - 8.1), (c, d, TOP - 8.1), .22, SLAB, 4)
    for face in m.walls(rim)[1::2]:
        s = face.length / 2
        face.panel(s, CROWN + 1, 11.4, 7, DARK, .1)      # blank crown panel
        for u in (-9.2, 9.2):
            face.panel(s + u, CROWN + 1, 1.6, 7, SHADE, .1)


def build(m):
    m.prism(octagon(38.3), 0, .08, pavers("b9b1a4"))
    body, core = octagon(OUT), octagon(35)
    m.prism(body, .08, BASE, STONE, cap=TRIM)
    outer, inner = m.walls(body), m.walls(core)
    for k in range(8):
        if k % 2:
            f = outer[k]
            m.quad(f.pt(0, BASE), f.pt(f.length, BASE), f.pt(f.length, CROWN), f.pt(0, CROWN), WHITE)
            for p, q in ((inner[k].a, f.a), (f.b, inner[k].b)):
                m.quad((*p, BASE), (*q, BASE), (*q, CROWN), (*p, CROWN), WHITE)
            framed(m, k, f)
        else:
            f = inner[k]
            m.quad(f.pt(0, BASE), f.pt(f.length, BASE), f.pt(f.length, CROWN), f.pt(0, CROWN), GLASS)
            diagonal(m, k, f, outer[k])
    crown(m)
