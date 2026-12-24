"""Nassau Street glass tower with three belts of exposed X braces."""
from art import glass, metal, rectangle, warm

PLACE = dict(name="The Beekman Residences", at=[-74.00716326, 40.71101468],
             angle=42.686, group="tower", detail=85, replace=[[0, 0, 7, 7]],
             anchor=[0, 0, 209.4], view=[0, 0, 108, 17.2, 53, -112])

BASE = [(-7.56, -15.35), (7.98, -15.33), (7.96, 15.03), (-8.38, 15.66)]
SHAFT = rectangle(0, 0, 15.6, 30)
STONE = "d6d1c4"
STEEL = metal("e0e4df")
BLUE = glass("426479")
SHADOW = glass("253e52")


def bays(m, ring, bottom, top, count, start):
    step = (top-bottom)/count
    for side, wall in enumerate(m.walls(ring)):
        n = 4 if side % 2 else 2
        w = wall.length/n
        for j in range(n):
            s = (j+.5)*w
            if ring is SHAFT and n == 4 and j in (0, 3):
                continue
            inner = n == 4 and j in (1, 2)
            if inner:
                wall.panel(s, bottom, w-.2, top-bottom, SHADOW, .05)
            if m.detail:
                for k in (-1, 0, 1):
                    wall.panel(s+k*w/4, bottom, .095, top-bottom, metal("82949a"), .19)
            for f in range(count):
                z = bottom+step*f
                for k in range(2):
                    seed = (f+start)*173 + side*71 + j*31 + k*97
                    occupied = (seed*seed % 503) < 84
                    if occupied or (m.detail and not inner):
                        tint = warm("ffda97" if seed%3 else "ffe8bd") if occupied else (
                            glass("57798b") if seed%5 < 2 else BLUE)
                        wall.panel(s+(k-.5)*w/2, z+.39, w*.46, step-.58, tint, .12)
        for j in range(n+1):
            s = max(.14, min(wall.length-.14, j*w))
            if not m.detail:
                wall.panel(s, bottom, .43, top-bottom, STONE, .29)
                continue
            wall.box(s, bottom, .48 if j in (0, n) else .36, .48, top-bottom,
                     STONE, .12, top=False)
        for f in range(count):
            wall.panel(wall.length/2, bottom+step*f, wall.length, .34, STEEL, .22)


def belt(m, z):
    for side, wall in enumerate(m.walls(SHAFT)):
        n = 4 if side % 2 else 2
        w = wall.length/n
        wall.panel(wall.length/2, z, wall.length, 8, SHADOW, .07)
        for h in (z, z+7.55):
            wall.box(wall.length/2, h, wall.length, .55, .45, STEEL, .17)
        for j in range(n):
            a, b = j*w+.12, (j+1)*w-.12
            wall.box(a, z+.45, .35, .46, 7.1, STONE, .15)
            for left, right in ((a, b), (b, a)):
                m.beam(wall.pt(left, z+.25, .34), wall.pt(right, z+7.75, .34),
                       .49, STEEL, 4 if m.detail else 3)
        if m.detail:
            for i in range(1, 16):
                wall.panel(wall.length/2, z+i*.5, wall.length, .09, metal("60717b"), .14)


def build(m):
    m.prism(BASE, -.6, 46, BLUE, cap="82888a")
    bays(m, BASE, 0, 46, 10, 0)
    front = m.wall(*BASE[:2])
    front.box(7.8, 4.1, 8, 2.4, .38, metal("806747"), 1)
    if m.detail:
        for i in range(4):
            front.panel(5.55+i*1.5, .1, 1.35, 3.7, warm("ffc477"), .32)
        for s in (4, 11.6):
            front.box(s, 0, .34, .42, 4.1, metal("967857"), .45)

    m.prism(SHAFT, 46, 189.35, BLUE, cap="747f84")
    for z in (46, 111, 181.35):
        belt(m, z)
    bays(m, SHAFT, 54, 111, 16, 12)
    bays(m, SHAFT, 119, 181.35, 17, 30)

    # Projecting glass wings flank the darker centre of each broad elevation.
    for side in (-1, 1):
        for y in (-11.25, 11.25):
            x = side*8.23
            for lo, hi in ((54, 111), (119, 181.35)):
                m.box(x, y, lo, .86, 7.5, hi-lo, glass("638699"))
                rows = 16 if lo == 54 else 17
                face = m.wall((side*8.66, y-side*3.75), (side*8.66, y+side*3.75))
                for i in range(rows):
                    h = lo+i*(hi-lo)/rows
                    face.panel(3.75, h, 7.5, .32, STEEL, .08)
                    if (i*7 + int(y) + side + rows) % 11 < 3:
                        face.panel(2 if i%2 else 5.5, h+.42, 3.2, 2.9, warm("ffe1a7"), .06)
                if m.detail:
                    for s in (1.875, 3.75, 5.625):
                        face.panel(s, lo, .09, hi-lo, metal("9babae"), .14)
                for dy in (-3.6, 3.6):
                    m.box(side*8.67, y+dy, lo, .32, .33, hi-lo, STONE)
    for y in (-8.9, 8.9):
        lantern = rectangle(0, y, 14.9, 11.6)
        m.prism(lantern, 189.35, 197, glass("88a4b0"), cap=STEEL)
        bays(m, lantern, 189.35, 197, 2, 49)
        for x0, y0 in rectangle(0, y, 13, 10):
            m.beam((x0, y0, 197), (0, y, 208.4), .26, STEEL, 5, .14)
            if m.detail:
                m.beam((x0, y0, 197), (0, y, 202), .14, STEEL, 4)
        m.column(0, y, 201.9, .15, 7.5, STEEL, 6)
