"""The former Superior Oil headquarters at Flower and 6th, now The Delphi Hotel.

Local frame: -Y is West 6th Street, -X is South Flower Street.
"""
from math import cos, sin, tau
from zlib import crc32
from art import glass, leaf, lit, metal, rectangle, standing_seam, warm, water

PLACE = dict(name="The Delphi Hotel", at=[-118.25697638, 34.05016575], angle=-38,
             group="attraction", view=[0, 0, 28, 18.75, 60, 112], detail=54,
             replace=[[-17.7, -17.7, 17.7, 17.7]],
             lot=dict(ground=[[-18.7, -18.7], [25.4, -18.7], [25.4, 7.4], [18.7, 7.4], [18.7, 18.3], [-18.7, 18.3]],
                      surface="plaza"))

MARBLE = "eeece5"
COPING = metal("c9cfd1")
RIBBED = standing_seam("a9b2b1")
STEEL = metal("b9c0c2")
FRAME = metal("7f8a89")
GRANITE = "26282b"
GLASS = glass("3f5a53")
SHADE = glass("5d7a71")
DARK = glass("23302f")
RED = "a5392f"
ROOF = "b9b6ad"
STUCCO = "e6e0d3"
HEDGE = leaf("55753f")
ORANGE = "dd8a35"

SIZE = 35.4
BASE = 4.2            # underside of the marble
FLOOR = 3.86
COPE = 49.5
BAYS, FLOORS = 14, 11
CORNER, PIER = 2.74, .92
BAY = (SIZE-2*CORNER-(BAYS-1)*PIER)/BAYS
DEEP = .34            # windows behind the pier faces


def occupied(side, bay, floor):
    return crc32(f"{side}/{bay}/{floor}".encode()) % 100 < 16


def facade(m, j, face):
    top = COPE-.22
    for i in range(BAYS+1):
        # Three slabs at each corner, one between windows.
        w = CORNER if i in (0, BAYS) else PIER
        s = CORNER/2 if i == 0 else SIZE-CORNER/2 if i == BAYS else CORNER+i*(BAY+PIER)-PIER/2
        a, b = s-w/2, s+w/2
        face.panel(s, BASE, w, top-BASE, MARBLE, 0)
        for t, near in ((a, i > 0), (b, i < BAYS)):
            if near:
                p, q = (face.pt(t, 0, -DEEP), face.pt(t, 0)) if t == a else (face.pt(t, 0), face.pt(t, 0, -DEEP))
                m.quad((p[0], p[1], BASE), (q[0], q[1], BASE), (q[0], q[1], top), (p[0], p[1], top), MARBLE)
    inner = SIZE-2*CORNER
    face.panel(SIZE/2, BASE, inner, top-BASE, GLASS, -DEEP)
    for f in range(FLOORS+1):
        z = BASE+f*FLOOR
        h = FLOOR/2 if f < FLOORS else top-z
        face.panel(SIZE/2, z, inner, h, RIBBED, -DEEP+.12)
        if m.detail and f < FLOORS:
            face.panel(SIZE/2, z+h, inner, .11, STEEL, -DEEP+.13)
    for i in range(BAYS):
        s = CORNER+i*(BAY+PIER)+BAY/2
        for f in range(FLOORS):
            z = BASE+(f+.5)*FLOOR
            if occupied(j, i, f):
                face.panel(s, z+.14, BAY-.1, FLOOR/2-.18, warm("8c8a72"), -DEEP+.06)
            elif m.detail and (i*5+f*3+j) % 7 == 0:
                # A drawn blind behind the green glass.
                face.panel(s, z+.75, BAY-.1, FLOOR/2-.8, SHADE, -DEEP+.05)
            if m.detail and i % 3 == 1:
                # The awning sashes, every third bay.
                for t in (-1, 1):
                    face.panel(s+t*(BAY/2-.05), z+.11, .09, FLOOR/2-.11, FRAME, -DEEP+.1)
                face.panel(s, z+FLOOR/2-.1, BAY, .1, FRAME, -DEEP+.1)


def tower(m):
    outline = rectangle(0, 0, SIZE, SIZE)
    for j, face in enumerate(m.walls(outline)):
        facade(m, j, face)
        # Stainless coping, outside face, top and the inside of the parapet.
        a, b = face.a, face.b
        k = (SIZE-1.1)/SIZE
        face.panel(SIZE/2, COPE-.24, SIZE+.12, .24, COPING, .06)
        c, d = (a[0]*k, a[1]*k), (b[0]*k, b[1]*k)
        e = (SIZE+.12)/SIZE
        m.quad((a[0]*e, a[1]*e, COPE), (b[0]*e, b[1]*e, COPE), (*d, COPE), (*c, COPE), COPING)
        m.quad((*d, 47.9), (*c, 47.9), (*c, COPE), (*d, COPE), MARBLE)
    m.quad(*[(*p, BASE) for p in outline[::-1]], STEEL)
    m.box(0, 0, 0, SIZE-.9, SIZE-.9, BASE, GRANITE, top=False, bottom=False)


def street_level(m):
    south, east, north, west = m.walls(rectangle(0, 0, SIZE-.9, SIZE-.9))
    mid = (SIZE-.9)/2
    # Flower Street: open vestibule under a steel canopy, one oval pier, two framed vitrines.
    # Along this wall s grows toward 6th Street.
    west.panel(mid, .1, 8.6, 2.9, DARK, .05)
    for t in (-2.9, 2.9):
        west.panel(mid+t, .1, 2.4, 2.7, warm("6b5f49"), .08)
    m.box(-19.05, 0, 3.06, 2.9, 13, .36, STEEL)
    m.box(-18.95, 0, 3.0, 2.4, 11.9, .06, lit("f3e3bd"), top=False)
    m.column(-18.05, 0, 0, .34, 3.02, STEEL, 12 if m.detail else 6, cap=False)
    for s in (mid-9.8, mid+9.8):
        west.panel(s, .85, 2.9, 1.9, STEEL, .06)
        west.panel(s, 1.03, 2.54, 1.54, warm("8a7c5e"), .1)
    # 6th Street: a flatter canopy and full-height lobby glazing.
    m.box(-2, -18.75, 2.92, 14, 2.2, .3, STEEL)
    for i in range(12):
        s = mid-9.1+i*2.2
        south.panel(s, .3, 2.02, 3.45, warm("71664f") if i in (2, 7, 8) else DARK, .06)
        if m.detail:
            south.panel(s-1.06, .3, .1, 3.45, STEEL, .1)
    # The court entrance and its glass, on the side away from Flower.
    for i in range(7):
        s = mid-9+i*2.6
        east.panel(s, .3, 2.4, 3.3, warm("71664f") if i in (2, 5) else DARK, .06)
    if m.detail:
        for s in (mid-8, mid+6):
            north.panel(s, 0, 2.6, 2.9, FRAME, .05)
        for t in (-4.3, -1.5, 1.5, 4.3):
            west.panel(mid+t, .1, .1, 2.9, STEEL, .1)
    m.light(-19, 0, 1.3, 3.6, "ffd9a0")
    m.light(3, -19, 1.3, 3.6, "ffd9a0")


def court(m):
    # Flat patio roof on slender posts.
    m.box(22, -12.2, 3.02, 5.4, 10, .22, STUCCO)
    for x in (19.7, 24.3):
        for y in (-16.8, -12.2, -7.6):
            m.box(x, y, 0, .16, .16, 3.02, STEEL, top=False, bottom=False)
    for x, y, h in ((21.4, 4.6, 3.4), (22.9, 1.1, 3.9), (21, -3.9, 5.1), (24, -2.4, 3.6)):
        m.tree(x, y, 0, h, "palm")
    if m.detail:
        m.box(21.5, 6.7, 0, 7, .25, 1.3, STUCCO, bottom=False)
        for x, y in ((20, 2.6), (24.2, 4.2), (19.9, -1.6), (23.2, -4.2)):
            m.column(x, y, .72, .5, .05, "f2efe8", 8)
            m.column(x, y, 0, .06, .72, STEEL, 4, cap=False)
    m.light(22, -1, 3, 8, "ffcf8f")


def ring(m, outer, inner, z, tint):
    for (a, b), (c, d) in zip(zip(outer, outer[1:]+outer[:1]), zip(inner, inner[1:]+inner[:1])):
        m.quad((*a, z), (*b, z), (*d, z), (*c, z), tint)


def penthouse(m):
    cy, w, top = -.1, 18.3, 61.4
    outer, inner = rectangle(0, cy, w, w), rectangle(0, cy, w-.8, w-.8)
    walls = m.walls(outer)
    for face in walls:
        face.panel(w/2, 48, w, top-48, MARBLE, 0)
    ring(m, outer, inner, top, COPING)
    for a, b in zip(inner, inner[1:]+inner[:1]):
        m.quad((*b, 55.3), (*a, 55.3), (*a, top), (*b, top), MARBLE)
    # Open roof well, the west half standing higher.
    r = (w-.8)/2
    m.box(-r/2, cy, 55.3, r, w-.8, 3.5, ROOF, bottom=False)
    m.quad((0, cy-r, 55.3), (r, cy-r, 55.3), (r, cy+r, 55.3), (0, cy+r, 55.3), ROOF)
    for x in (-6.4, -2.4):
        m.box(x, .4, 58.8, 2.4, 6, 3.4, metal("a4aaa9"), top="8d9392", bottom=False)
        if m.detail:
            for y in (-1.1, 1.9):
                m.column(x, y, 62.2, .82, .1, "4b5051", 12)
    m.box(-3.2, 7.4, 58.8, 4.4, 1.9, 2.5, metal("b0b4b1"), bottom=False)
    if m.detail:
        for x, y, a, b, h in ((3, 6, 2.2, 1.4, 1.5), (5.6, 5.2, 1.6, 2, 1), (2.4, .4, 2.6, 1.1, 1.8), (6, -.5, 1.3, 1.3, 2.4)):
            m.box(x, y, 55.3, a, b, h, metal("a4aaa9"), bottom=False)
    # Bar openings to the pool, the east deck and the north deck.
    south, east, north, west = walls
    for face, s, z, width in ((south, 13.4, 49.6, 5), (east, 4.6, 49.6, 4), (east, 13.6, 48.3, 4), (north, 4.2, 48.3, 4)):
        face.panel(s, z, width+.3, 3.05, FRAME, .03)
        face.panel(s, z, width, 2.9, DARK, .07)
        face.panel(s+width/4, z, width/2-.1, 2.9, warm("6a5a44"), .1)
    # Five concave steel disks high on the pool side.
    n = 14 if m.detail else 6
    for i in range(5):
        s = 2.6+i*3.27
        center = south.pt(s, 59.7, .05)
        rim = [south.pt(s+.56*cos(tau*k/n), 59.7+.56*sin(tau*k/n), .3) for k in range(n)]
        back = [south.pt(s+.56*cos(tau*k/n), 59.7+.56*sin(tau*k/n), 0) for k in range(n)]
        for k in range(n):
            q = (k+1) % n
            m.tri(center, rim[k], rim[q], STEEL)
            m.quad(back[q], back[k], rim[k], rim[q], FRAME)
    # Elevator canopy on the north deck.
    m.box(-1.9, 9.65, 50.82, 8.8, 1.4, .22, STEEL)
    # Flagpole bracketed to the Flower Street face.
    x, y = -9.72, -.1
    m.column(x, y, 50.4, .11, 15.4, STEEL, 8 if m.detail else 4, .06)
    for z in (53, 60.2):
        m.box(-9.42, y, z, .6, .2, .2, STEEL)
    flag(m, x, y+.1, 63.6)


def flag(m, x, y, z):
    """Small two-sided national flag, simplified to bars and a blue field."""
    def at(t, h):
        return (x+.18*sin(t*2.6), y+t, z+h-.12*t)
    long, high = 3, 1.8
    spans = 4 if m.detail else 1
    bars = 7
    for k in range(bars):
        tint = "b23b3f" if k % 2 == 0 else "f3f0ea"
        for i in range(spans):
            t, u = long*i/spans, long*(i+1)/spans
            p = [at(t, high*k/bars), at(u, high*k/bars), at(u, high*(k+1)/bars), at(t, high*(k+1)/bars)]
            m.quad(*p, tint)
            m.quad(*p[::-1], tint)
    for out in (-.03, .03):
        p = [at(0, high*3/7), at(1.2, high*3/7), at(1.2, high), at(0, high)]
        p = [(a+out, b, c) for a, b, c in p]
        m.quad(*(p if out > 0 else p[::-1]), "35476f")


def roof(m):
    half = (SIZE-1.1)/2
    m.quad((-half, -half, 48.0), (half, -half, 48.0), (half, half, 48.0), (-half, half, 48.0), ROOF)
    # Red decks: a lower one to the north, a raised one around the pool.
    m.box(3, 12.4, 48.0, 26.6, 6.9, .3, RED, bottom=False)
    m.box(12.7, 5, 48.0, 7.2, 8, .3, RED, bottom=False)
    m.box(12.7, -5, 48.0, 7.2, 12.1, 1.6, RED, top=RED, bottom=False)
    m.box(2.2, -12.6, 48.0, 28.2, 6.9, 1.6, STUCCO, top=RED, bottom=False)
    m.box(-.1, -11.95, 49.6, 17.4, 3.5, .08, "f1eee6", bottom=False)
    m.quad((-8.3, -13.2, 49.72), (8.1, -13.2, 49.72), (8.1, -10.7, 49.72), (-8.3, -10.7, 49.72), water("46b9c2"))
    # Service bar between the two deck levels.
    m.box(12.3, .4, 48.3, 7.4, 2, 2.75, STUCCO, top="d8d2c5", bottom=False)
    # Planting on the Flower Street edge, screens along the north.
    m.box(-15.9, 3.6, 48.0, .8, 23.4, 3.05, HEDGE, bottom=False)
    m.box(-11, .4, 48.0, .8, 17.2, 2.9, HEDGE, bottom=False)
    m.box(-14.6, -16, 48.0, 3.2, .8, 3.3, HEDGE, bottom=False)
    m.box(-5.4, 16.1, 48.0, 18.4, .7, 3.05, HEDGE, bottom=False)
    # Round red pods by the pool and orange loungers on the north deck.
    for x, y in ((14.8, -8.2), (14.8, -11.6), (11.6, -14.6), (14.8, -14.8)):
        m.column(x, y, 49.6, 1.05, .55, "c8473a", 12 if m.detail else 6)
        if m.detail:
            m.dome(x, y, 50.15, 1.05, .75, "d65345", 12, 3)
    if m.detail:
        for i in range(9):
            m.box(-8+i*1.9, 13.6, 48.3, .8, 1.9, .38, ORANGE, bottom=False)
        for x, y in ((11, 7), (14.2, 7), (11, 4), (14.2, 4), (11, -3.4), (14.2, -3.4)):
            m.column(x, y, 48.3 if y > 0 else 49.6, .62, .72, "f0ece4", 8)
        # Guard rail around the pool deck.
        for a, b in (((-11.6, -16.4), (16.4, -16.4)), ((16.4, -16.4), (16.4, 1))):
            m.wire((*a, 50.65), (*b, 50.65), .04, STEEL)
            m.wire((*a, 50.15), (*b, 50.15), .025, STEEL)
    m.light(4, -14, 50.6, 9, "9fe0e2")
    m.light(12.5, 9, 50.6, 9, "ffbf84")


def build(m):
    tower(m)
    street_level(m)
    court(m)
    roof(m)
    penthouse(m)
