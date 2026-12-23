"""300 Madison Avenue. Local east faces Madison, north faces 42nd."""
from math import sin
from art import glass, metal, rectangle, window, warm, lit

PLACE = dict(name="300 Madison Avenue", at=[-73.98005284, 40.75265915],
             angle=-29, group="tower", order=85, detail=105,
             anchor=[1, 3, 169.3], view=[0, 0, 88, 17.52, 47, -39],
             replace=[[0, 0, 6, 6]])

BASE = [(-40.4, -28.3), (34.4, -28.3), (34.4, 29.8),
        (-26.4, 29.8), (-26.4, -2.4), (-40.4, -2.4)]
SHAFT = rectangle(1, 2.8, 54.8, 40.2)
STEEL = metal("b6c3ca")
FRAME = metal("516675")
SILL = metal("d6dbda")


def rooms(w, side, bays, rows, bottom, step, tint, seed):
    pitch = w.length / bays
    for floor in range(rows):
        for i in range(bays):
            key = (seed + side*317 + floor*71 + i*19) * 2654435761
            key ^= key >> 13
            if key % 23 < 4:
                w.panel((i+.5)*pitch, bottom+floor*step+.16, pitch-.32,
                        step*.59, (warm if key % 3 else window)(tint), .055)


def podium(m):
    entry = BASE[:2] + [(34.4, 21.8), (26.4, 29.8)] + BASE[3:]
    m.prism(entry, -1, 5, glass("394c59"), cap=False)
    m.prism(BASE, 5, 6, STEEL, cap=False, bottom=True)
    m.prism(BASE, 6, 11, glass("5b717b"), cap=False)
    m.prism(BASE, 11, 45.5, glass("496779"), cap=metal("919da3"))
    for j, w in enumerate(m.walls(entry)):
        n = round(w.length/3)
        if j in (1, 2, 3):
            w.row(n, .3, 4.4, w.length/n-.25, warm("617782") if j == 2 else glass("526873"))
            if m.detail:
                for k in range(n):
                    w.box((k+.5)*w.length/n, 0, .13, .25, 5, STEEL)
                w.panel(w.length/2, 3.5, w.length, .18, STEEL, .16)
        if j in (1, 3):
            w.box(w.length-.95 if j == 1 else .95, 0, 1.9, .65, 5, STEEL)
    for j, w in enumerate(m.walls(BASE)):
        n = round(w.length/3.1)
        mid = w.length/2
        if j in (1, 2):
            w.panel(mid, 5.18, w.length, .65, lit("ffe9c4"))
            # Clear corner stack between the mirrored street walls.
            corner = w.length-4.6 if j == 1 else 4.6
            w.panel(corner, 11, 9.2, 34.5, glass("77929d"), .025)
            for k in range(8):
                w.panel(corner, 11+k*4.3, 9.2, .35, STEEL, .11)
        rooms(w, j, n, 1, 6, 5, "6d7779", 37)
        rooms(w, j, n, 8, 11, 4.3, "526f80", 61)
        w.box(mid, 45.5, w.length, .24, .75, STEEL)
        if m.detail:
            for k in range(1, n):
                w.panel(k*w.length/n, 6, .105, 39.5, FRAME, .14)
            for k in range(9):
                w.panel(mid, 10.75+k*4.3, w.length, .11, FRAME, .09)
            w.panel(mid, 8.8, w.length, .17, FRAME, .12)


def build(m):
    podium(m)
    m.prism(SHAFT, 45.5, 157.5, glass("59788f"), cap=FRAME)
    step = 112/25
    for side, w in enumerate(m.walls(SHAFT)):
        bays = (18, 13)[side % 2]
        rooms(w, side, bays, 25, 45.5, step, "607f93", 171)
        mid = w.length/2
        for floor in range(25):
            z = 45.5 + (floor+1)*step
            w.panel(mid, z-1.49, w.length, 1.49, STEEL, .085)
            if m.detail:
                w.panel(mid, z-.13, w.length, .13, FRAME, .105)
        # Vary the exposed fin width in waves across the glazing.
        for i in range(bays*2):
            s = (i+.5)*w.length/(2*bays)
            if m.detail:
                w.panel(s, 45.5, .1, 112, FRAME, .13)
            width = .1 + .135*(1+sin(i*.54+side))
            if m.detail or i % 2:
                m.quad(w.pt(s, 45.5, .15), w.pt(s+width, 45.5, .43),
                       w.pt(s+width, 157.5, .43), w.pt(s, 157.5, .15), SILL)

    # Mechanical screen surrounds a lower open well on the Madison side.
    well = [(11.6, -14.4), (23.3, -14.4), (26, -12.1),
            (26, 18), (23.1, 20.4), (11.6, 20.4)]
    m.prism(SHAFT, 157.5, 164.7, FRAME, cap=False)
    m.sides(well[::-1], 157.5, well[::-1], 164.7, FRAME)
    west = [SHAFT[0], (11.6, -17.3), (11.6, 22.9), SHAFT[3]]
    east = [(11.6, -17.3), SHAFT[1], SHAFT[2], (11.6, 22.9)] + well[::-1]
    for ring in (west, east):
        m.cap(ring, 164.7, metal("94a2a9"))
    for w in m.walls(SHAFT):
        w.panel(w.length/2, 164, w.length, .7, SILL)
        if m.detail:
            for k in range(8):
                w.panel(w.length/2, 157.7+k*.78, w.length, .23, STEEL)
    for x, y, width, depth, h in [(-4.05, 6.35, 8.7, 6.5, 4.4), (9.95, 6.55, 3.3, 6.9, 4.6)]:
        m.box(x, y, 164.7, width, depth, h, STEEL, top=SILL, bottom=False)
    if m.detail:
        # Raised roof seams and a maintenance walk to the plant enclosures.
        for i in range(12):
            m.box(-24+i*3, 2.8, 164.7, .11, 39.8, .09, STEEL, bottom=False)
        m.box(-5, 2, 164.7, 32, 1.45, .15, SILL, bottom=False)
        for y in (-8, 0, 8, 16):
            m.box(18, y, 157.5, 8, 6, 2, STEEL, bottom=False)
            for x in (16, 20):
                m.column(x, y, 159.5, 1.65, .26, FRAME, 12)
