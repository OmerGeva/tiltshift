"""124 East 40th Street, a brown brick corner block with raised stone frames.

Local axes follow the street grid: +X runs along 40th Street to Lexington
Avenue and +Y faces 40th Street. Plan and roof levels are surveyed.
"""
from art import brick, glass, lit, metal, warm, window

PLACE = dict(name="124 East 40th Street", at=[-73.977321, 40.750127], angle=-29,
             group="tower", detail=60, replace=[[0, 0, 6, 6]],
             view=[0, 0, 21, 19.3, 57, -89], anchor=[0, 0, 47])

W, E, N, S, NOTCH, STEP = -11.75, 10.8, 8.24, -9.74, -6.87, 1.4
DECK, PARAPET, PENT = 35.6, 36.5, 38.5
FIRST, FLOOR = 4.6, 3.1

BROWN = brick("9b8473")
REAR = brick("a18c7b")
RED = brick("a9705f")
STONE = "cbbfa8"
TRIM = "9c8b78"
SHADE = "6a5d54"
PAINTED = "c4986c"
PLINTH = "3b3d42"
FASCIA = metal("292a2d")
ROOF = "c9c5ba"
PANE = glass("35424d")
PALE = glass("66747d")
SASH = "a59b8d"
UNIT = "c2c0b8"
ROOMS = [warm("7b6248"), window("665d50"), warm("6c5a48")]

# Bay centre, width. A third value marks the round-headed stair windows.
AVENUE = [(1.35, 1.1), (2.95, 1.1), (4.15, .45), (6.05, 1.25), (7.85, 1.25),
          (10.35, 1.25), (12.15, 1.25), (15.85, 1.3)]
STREET = [(2.55, 1.25), (5.0, .45), (6.45, 1.1), (7.7, 1.1), (10.2, 1.1),
          (11.4, .4), (12.4, 1.0, True), (13.4, .4), (14.8, 1.05),
          (17.15, 1.1), (18.75, 1.1), (21.2, 1.1)]
# Raised frames around the third-floor arches: left, right, arch centres.
FRAMES = [[(5.0, 13.4, (6.05, 7.85, 10.35, 12.15))],
          [(5.45, 8.75, (7.08,)), (15.75, 20.1, (17.15, 18.75))]]


def opening(m, wall, face, floor, j, s, z, w, h, arched=False):
    seed = (floor*739+j*193+face*467+floor*j*31+j*j*17+56)**2 % 101
    paint = ROOMS[seed % 3] if seed < 15 else PALE if seed % 4 == 0 else PANE
    if arched:
        wall.arch(s, z, w, h, paint, .07, 8 if m.detail else 4)
    else:
        wall.panel(s, z, w, h, paint, .07)
    if not m.detail:
        return
    wall.panel(s, z-.14, w+.2, .14, TRIM, .09)
    if w > .8:
        wall.panel(s, z+h*.5-.035, w, .07, SASH, .1)
        if not arched and seed % 10 in (3, 7):
            wall.box(s, z+.02, .66, .5, .42, UNIT, .27)


def awning(m, wall, s, z, w, tint):
    a, b = wall.pt(s-w/2, z, 1.1), wall.pt(s+w/2, z, 1.1)
    c, d = wall.pt(s+w/2, z+.8, .16), wall.pt(s-w/2, z+.8, .16)
    m.quad(a, b, c, d, tint)
    m.quad(d, c, b, a, tint)
    for p, q, r in ((a, d, wall.pt(s-w/2, z, .16)), (b, wall.pt(s+w/2, z, .16), c)):
        m.tri(p, q, r, tint)
        m.tri(r, q, p, tint)


def belt(m, z, h, out, tint):
    """One mitred band across the two street fronts."""
    i = .08
    m.prism([(E-i, S), (E+out, S), (E+out, N+out), (W, N+out), (W, N-i), (E-i, N-i)],
            z, z+h, tint, bottom=True)


def frames(m, wall, groups):
    """The belt climbs around each group of arches as a square stone frame."""
    z, top, t = 7.55, 10.75, .28
    start = 0
    for left, right, arches in groups:
        wall.panel((left+right)/2, z, right-left, top-z, SHADE, .04)
        wall.box((start+left)/2, z, left-start+t, .3, t, STONE, .08)
        for s in (left, right):
            wall.box(s, z+t, t, .3, top-z-t, STONE, .08)
        wall.box((left+right)/2, top, right-left+t, .3, t, STONE, .08)
        if m.detail:
            wall.panel((left+right)/2, top-.22, right-left-.5, .1, TRIM, .08)
            for s in arches:
                wall.arch(s, 8.2, 1.62, 2.28, STONE if len(arches) == 1 else TRIM, .05, 8)
            wall.box((left+right)/2, 7.95, right-left-.7, .3, .16, TRIM, .1)
        start = right
    wall.box((start+wall.length)/2, z, wall.length-start+t, .3, t, STONE, .08)


def fronts(m, avenue, street):
    for face, (wall, bays) in enumerate(((avenue, AVENUE), (street, STREET))):
        frames(m, wall, FRAMES[face])
        for floor in range(2, 12):
            z = FIRST+(floor-2)*FLOOR+.82
            for j, (s, w, *arch) in enumerate(bays):
                framed = any(a < s < b for a, b, _ in FRAMES[face])
                if face and floor < 4 and framed and (floor == 2 or s < 9):
                    continue  # tall ground arches and the single oriel arch
                arched = bool(arch) and floor > 2 or floor == 3 and framed
                opening(m, wall, face, floor, j, s, z, w, 1.72, arched)
        # Red brick corner, on pale stone piers at the second floor.
        s = wall.length-.42 if face == 0 else .42
        wall.panel(s, 7.85, .84, 27.35, RED, .035)
        wall.box(s, 4.4, .84, .3, 3.15, STONE, .06)
    opening(m, street, 1, 3, 2, 7.08, 8.35, 1.2, 1.85, True)
    belt(m, 22.98, .24, .18, STONE)
    belt(m, 35.35, .42, .24, TRIM)
    belt(m, 36.05, .5, .62, TRIM)
    if m.detail:
        belt(m, 34.95, .1, .1, TRIM)
        for wall, n in ((avenue, 36), (street, 45)):
            for i in range(n):
                wall.box((i+.5)*wall.length/n, 35.77, .22, .42, .28, TRIM, .2)


def shops(m, avenue, street):
    orange, cream, maroon = "c48f62", "cfc4a4", "7d3b42"
    # Restaurant front, wrapping the corner. All sign boards stay blank.
    for wall, a, b in ((avenue, 0, avenue.length), (street, 0, 5.3)):
        mid, w = (a+b)/2, b-a
        wall.panel(mid, .6, w, 3.0, PAINTED, .05)
        wall.box(mid, -2, w, .2, 2.6, PLINTH, .04)
        wall.box(mid, 3.55, w, .24, .8, FASCIA, .1)
    for i, s in enumerate((2.3, 6.45, 10.6)):
        avenue.panel(s, .95, 3.1, 1.85, PANE, .08)
        avenue.panel(s+(-.78, .78, -.78)[i], 1, 1.45, 1.7, lit("8a653f"), .11)
        awning(m, avenue, s, 2.75, 3.7, orange)
    avenue.panel(15.1, .1, 2.5, 2.7, PANE, .16)
    avenue.panel(15.1, .2, 1.05, 2.3, warm("916440"), .19)
    awning(m, avenue, 15.1, 2.75, 3.2, orange)
    street.panel(2.75, 1.0, 2.7, 1.75, PANE, .08)
    street.panel(2.1, 1.05, 1.25, 1.6, lit("8a653f"), .11)
    awning(m, street, 2.75, 2.75, 3.5, orange)
    # Two broad entrance arches rise through the second floor.
    for s, w in ((7.1, 3.3), (17.95, 3.3)):
        street.arch(s, 0, w+.75, 7.25, TRIM, .04, 14 if m.detail else 6)
        street.arch(s, 0, w, 6.85, SHADE, .07, 14 if m.detail else 6)
        street.panel(s, 4.75, 1.5, 1.05, PANE, .1)
        street.panel(s, .8, 1.5, 2.5, warm("765a3e"), .1)
        if m.detail:
            street.box(s, 4.3, w, .3, .22, STONE, .1)
    awning(m, street, 7.1, 3.0, 2.7, orange)
    for s, tint in ((14.5, cream), (20.35, maroon)):
        street.panel(s, .8, 3.5, 2.5, PANE, .1)
        street.panel(s+.8, 1.1, 1.5, 1.95, lit("86704f"), .13)
        street.box(s, 4.0, 3.9, .24, .5, FASCIA, .1)
        awning(m, street, s, 3.2, 4.1, tint)
    if m.detail:
        for s in (.3, 4.4, 8.55, 12.75, 17.4):
            avenue.box(s, 2.35, .16, .2, .26, lit("ffd79a"), .14)
        for wall, s in ((avenue, 15.1), (street, 7.1), (street, 17.95)):
            m.light(*wall.xy(s, 1.2), 2.7, 4.5, "ffc587", False)


def rears(m, walls):
    """Simplified party walls. Window positions here are estimates."""
    for face, wall, bays, first in walls:
        for floor in range(first, 12):
            z = FIRST+(floor-2)*FLOOR+.85
            for j, s in enumerate(bays):
                opening(m, wall, face, floor, j, s, z, 1.05, 1.6)


def roof(m):
    outer = [(STEP, S), (E, S), (E, N), (W, N), (W, NOTCH), (STEP, NOTCH)]
    t = .35
    inner = [(STEP+t, S+t), (E-t, S+t), (E-t, N-t), (W+t, N-t),
             (W+t, NOTCH+t), (STEP+t, NOTCH+t)]
    m.cap(outer, PARAPET, TRIM, holes=[inner[::-1]])
    m.sides(inner[::-1], DECK, inner[::-1], PARAPET, REAR)
    m.cap(inner, DECK, ROOF)
    # Surveyed penthouse, including the bulkhead at the 40th Street side.
    pent = [(-8.5, -6.09), (8.42, -6.09), (8.42, 4.53), (1, 4.53), (1, 6.48),
            (-1.8, 6.48), (-1.8, 4.53), (-8.5, 4.53)]
    m.prism(pent, DECK, PENT, REAR, cap=ROOF)
    for face, wall in enumerate(m.walls(pent)):
        if wall.length < 5:
            continue
        n = int(wall.length//3.3)
        for j in range(n):
            opening(m, wall, face+5, 12, j, (j+.5)*wall.length/n, DECK+.95, 1.3, 1.35)
        if m.detail:
            wall.box(wall.length/2, PENT-.02, wall.length, .3, .22, TRIM, -.12)
    # Lift bulkhead, water tank and small plant, estimated from photographs.
    m.box(-.4, 4.4, PENT, 2.4, 3.6, 2.3, REAR, top="8d8a82", bottom=False)
    x, y = -1.75, .7
    steel, wood = metal("555a5d"), "8c7a68"
    for dx in (-1, 1):
        for dy in (-1, 1):
            m.box(x+dx, y+dy, PENT, .2, .2, 2.0, steel, top=False, bottom=False)
    m.box(x, y, 40.5, 2.7, 2.7, .2, steel)
    m.column(x, y, 40.7, 1.6, 3.3, wood, 18 if m.detail else 10, cap=False)
    m.column(x, y, 44, 1.72, .95, "bdb8ac", 18 if m.detail else 10, 0)
    if m.detail:
        for z in (41.1, 41.8, 42.5, 43.2):
            m.column(x, y, z, 1.63, .07, steel, 18, cap=False)
    for px, py, w, d, h in ((2.9, 1.3, 1.5, 1.3, 1.1), (.7, -2.1, 1.2, 1.8, 1.2),
                            (-1.9, -2.9, 1.6, 1.2, .9), (4.3, -1.3, 1.1, 1.1, .9),
                            (6.6, -4.4, 1.3, 1.0, .7)):
        m.box(px, py, PENT, w, d, h, metal("989b99"), bottom=False)
    if m.detail:
        for px, py in ((-6.7, 1.7), (-6.4, -2.7)):
            m.column(px, py, PENT, .3, .55, steel, 8)


def build(m):
    plan = [(STEP, S), (E, S), (E, N), (W, N), (W, NOTCH), (STEP, NOTCH)]
    south, avenue, street, west, court, notch = m.walls(plan)
    for wall in (avenue, street, south, west, court, notch):
        a, b = wall.a, wall.b
        m.quad((*a, -2), (*b, -2), (*b, PARAPET), (*a, PARAPET),
               BROWN if wall in (avenue, street) else REAR)
    fronts(m, avenue, street)
    shops(m, avenue, street)
    rears(m, ((2, south, (2.2, 6.9), 7), (3, west, (2.6, 7.5, 12.4), 3),
              (4, court, (2.2, 6.0, 10.4), 7)))
    roof(m)
