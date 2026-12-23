"""Thurgood Marshall United States Courthouse. Foley Square is local +Y."""
from art import ashlar, glass, lit, metal, rectangle, warm, washed

PLACE = dict(name="Thurgood Marshall United States Courthouse",
             at=[-74.0024, 40.71372], angle=35.25, group="building",
             replace=[[2.8, -6.8, 14, 14]], view=[-9, 3, 84, 17.4, 53, 121],
             anchor=[-9, 3, 179.8], detail=80)

STONE = ashlar("dfd9cc")
LIGHT = washed("f5ead2")
SHADE = "aba598"
ROOF = "8c9090"
PANE = glass("40505a")
ROOM = warm("ffce82")
GOLD = washed("dfaa52")
EDGE = washed("ffe08a")
BRONZE = metal("796045")
X, Y = -9, 3

# Exterior winds counterclockwise and light courts clockwise.
PLAN = [(-38, 25), (-45, 25), (-54, 2), (-25.4, -7), (-25.4, -13.4),
        (-11, -13.4), (1, -54), (10, -51.5), (13, -56.5), (18, -59.5),
        (23, -60.6), (29, -59.5), (34, -56), (38, -51), (40, -42),
        (46, -40.5), (27, 25), (20, 25), (20, 24), (-38, 24)]
COURTS = [
    [(-38.5, -1.7), (-34.4, 8.5), (-26, 8.5), (-26, -5.6)],
    [(3.3, -14), (8, -14), (8, 13), (15, 13), (20.6, -5.8),
     (18, -6.5), (21.3, -17.1), (5.9, -21.6)],
    [(10, -35.5), (28, -30.3), (31, -41), (14, -48)]
]


def order(m, x, y, z, h, r):
    n = 10 if m.detail else 6
    m.column(x, y, z, r*1.32, .8, LIGHT, n)
    m.column(x, y, z+.8, r, h-1.9, LIGHT, n, r*.85, cap=False)
    m.column(x, y, z+h-1.1, r*.85, 1.1, LIGHT, n, r*1.36, cap=False)
    if m.detail:
        m.column(x, y, z+.73, 1.12*r, .3, STONE, n)
        m.column(x, y, z+h-1.47, r*.96, .4, STONE, n)
        m.box(x, y, z+h-.34, 2.65*r, 2.65*r, .34, STONE, bottom=False)


def portico(m):
    m.box(X, 27.25, -1, 58, 6.5, 5, STONE)
    steps = 20 if m.detail else 5
    for i in range(steps):
        m.box(X, 30.5+(i+.5)*8/steps, -1, 48, 8/steps, 5-i*4/steps, STONE)
    for x in (-35, 17):
        m.box(x, 34.5, -1, 4, 8, 6.3, STONE)
        m.box(x, 34.5, 5.3, 4.3, 8.3, .38, LIGHT)
        m.light(x, 34.5, 6, 11, "ffd99d")
    for i in range(10):
        order(m, X+(i-4.5)*4.92, 28.5, 4, 18, 1.2)
    for x in (-35.6, 17.6):
        m.box(x, 27.2, 4, 4.8, 6.4, 18, STONE)
    for z, w, d, h, paint in ((22, 58, 6.5, 2.3, STONE), (24.3, 59, 7.2, .9, LIGHT),
                             (25.2, 58, 6.3, 4.6, STONE), (29.8, 59, 7, .6, LIGHT)):
        m.box(X, 24+d/2, z, w, d, h, paint)
    front = m.wall((20, 30.3), (-38, 30.3))
    for i in range(11):
        front.panel(29+(i-5)*4.92, 26.1, 1.85, 2.8, PANE, .12)
    if m.detail:
        for x in (-25, -9, 7):
            m.beam((x, 30.5, 5), (x, 38.5, 1), .09, BRONZE, 5)
            for j in range(5):
                m.column(x, 30.5+j*2, 4-j, .09, 1, BRONZE, 5)


def base(m):
    m.prism(PLAN, -1.7, 30.4, STONE, cap=False)
    m.cap(PLAN, 30.4, ROOF, COURTS)
    for ring in COURTS:
        m.sides(ring, 3, ring, 30.4, SHADE)
        m.cap(ring[::-1], 3, ROOF)
        if m.detail:
            for wall in m.walls(ring):
                for j in range(5):
                    wall.row(round(wall.length/4), 5+j*5, 3, 1.65, PANE, 0, .13)
    for side, wall in enumerate(m.walls(PLAN)):
        if wall.length < 4:
            continue
        count = 9 if side == 18 else round(wall.length/4.3)
        for i in range(count):
            c = 29+(i-4)*4.92 if side == 18 else (i+.5)*wall.length/count
            for j in range(6):
                if not m.detail and j%2:
                    continue
                if side == 18 and j == 0 and 2 <= i <= 6:
                    wall.panel(c, 4, 3.3, 5.2, BRONZE, .17)
                    wall.panel(c, 4, 2.6, 4.6, ROOM, .32)
                else:
                    wall.panel(c, 5 if side == 18 and j == 0 else 2+j*4.8, 2, 3 if m.detail else 6,
                               ROOM if (i+3*j)%7 < 2 else PANE, .15)
        if m.detail and side != 18:
            for z in (5.8, 23.8, 29.7):
                wall.box(wall.length/2, z, wall.length, .7, .55, LIGHT, .12)
    m.prism([(20.8,-18), (25,-32), (33,-30), (29,-15)], 30.4, 34.5, STONE, cap=ROOF)
    m.prism([(-1,-22), (3.8,-38.5), (9,-37), (4.5,-21)], 30.4, 34.6, STONE, cap=ROOF)
    portico(m)


def square(m, z, size, h, paint, cap=False):
    m.box(X, Y, z, size, size, h, paint, top=cap, bottom=False)


def shaft(m):
    square(m, 30.4, 32.6, 85.4, STONE)
    square(m, 115.8, 33.7, 1.2, LIGHT, ROOF)
    for side, wall in enumerate(m.walls(rectangle(X, Y, 32.6, 32.6))):
        for i in range(11):
            c = 16.3+(i-5)*2.85
            if m.detail:
                for j in range(16):
                    z = 32+j*4.4
                    wall.panel(c, z, 1.84, 2.75, ROOM if (i*7+j*5+i*j*3+side+(j%4)**2)%17 < 5 else PANE, .15)
                    wall.panel(c, z-.25, 2.14, .28, SHADE, .26)
                    wall.panel(c, z+1.75, 1.84, .16, SHADE, .28)
            else:
                wall.panel(c, 32, 1.68, 69, SHADE, .16)
                for j in range(3):
                    wall.panel(c, 35+j*22, 1.6, 5, ROOM if (i+j)%4 == 0 else PANE, .29)
        for i in range(5):
            c = 16.3+(i-2)*4.35
            wall.arch(c, 104, 2.65, 6.3, ROOM, .17, 8 if m.detail else 4)
            wall.panel(c, 112, 2.22, 2.55, PANE, .16)
            if m.detail:
                wall.panel(c, 104, .15, 6.25, BRONZE, .28)
                wall.panel(c, 108.8, 2.55, .17, BRONZE, .29)
        if m.detail:
            for i in range(6):
                wall.box(16.3+(i-2.5)*4.35, 103, .95, .75, 12.8, STONE, .12)
            for c in (2.8, 29.8):
                wall.panel(c, 105, 1.2, 4.8, PANE, .14)
    for z in (35.5, 96.8, 102.2):
        square(m, z, 33.5, .7, LIGHT, SHADE)
    for x, y in rectangle(X, Y, 31, 31):
        m.column(x, y, 117, .58, 1.8, LIGHT, 8, 1)
        m.column(x, y, 118.8, 1, .85, LIGHT, 8, .53)


def crown(m):
    square(m, 117, 27.6, 5, STONE)
    square(m, 122, 28.3, .7, LIGHT, SHADE)
    square(m, 122.7, 23, 13.5, STONE)
    for x, y in rectangle(X, Y, 24.5, 24.5):
        m.box(x, y, 122.7, 3.3, 3.3, 13.5, STONE, top=False, bottom=False)
    for wall in m.walls(rectangle(X, Y, 23, 23)):
        for i in range(5):
            c = 11.5+(i-2)*4.1
            wall.panel(c, 118, 1.3, 2.7, PANE, 2.45)
            for z in (123.4, 132.1):
                wall.panel(c, z, 2.5, 3.5, ROOM, .16)
            if m.detail:
                wall.panel(c, 128.2, 2.5, 2.3, SHADE, .14)
        for i in range(4):
            order(m, *wall.xy(11.5+(i-1.5)*4.1, 1.33), 122.7, 13.5, .92)
    square(m, 136.2, 28.4, 1.65, LIGHT, SHADE)
    square(m, 137.85, 27.6, 3.95, STONE)
    square(m, 141.8, 28.6, 1, LIGHT, ROOF)
    for wall in m.walls(rectangle(X, Y, 27.6, 27.6)):
        wall.row(7, 138.6, 2.2, 1.45, PANE, 1, .14)
    foot, tip = rectangle(X, Y, 27, 27), rectangle(X, Y, 4.6, 4.6)
    m.prism(foot, 142.8, 166, GOLD, cap=False, roof=tip)
    for a, b in zip(foot, tip):
        m.beam((*a, 142.8), (*b, 166), .38, EDGE, 5)
    if m.detail:
        for wall in m.walls(foot):
            for i in range(-6, 7):
                m.beam(wall.pt(13.5+i*2, 143), wall.pt(13.5+i*.34, 166, -11.1), .1, EDGE, 4)
            wall.box(13.5, 142.8, 3, 2, 3.3, EDGE, -.75)
            wall.panel(13.5, 143, 1.55, 2.5, BRONZE, .37)
            m.tri(wall.pt(11.5, 146, .37), wall.pt(15.5, 146, .37), wall.pt(13.5, 147, .37), EDGE)
    square(m, 166, 5.5, 1.65, EDGE, GOLD)
    square(m, 167.65, 2.85, 5, lit("ffc359"))
    for x, y in rectangle(X, Y, 4, 4):
        m.column(x, y, 167.65, .38, 5, EDGE, 6)
    square(m, 172.65, 5, .72, EDGE, GOLD)
    m.prism(rectangle(X, Y, 4.7, 4.7), 173.37, 177.5, BRONZE, roof=rectangle(X, Y, .7, .7))
    m.column(X, Y, 177.5, .57, 2.3, EDGE, 8, .1)


def build(m):
    base(m)
    shaft(m)
    crown(m)
