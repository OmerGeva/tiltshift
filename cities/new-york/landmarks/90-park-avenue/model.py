"""90 Park Avenue — stepped office block and a recessed mechanical court."""
from art import glass, metal, window, warm

PLACE = dict(name="90 Park Avenue", at=[-73.979359, 40.750745], angle=-28.8,
             group="building", view=[4, 1, 77, 17.48, 48, -35],
             detail=80, replace=[[0, 0, 14, 14]])

SPANDREL = metal("48525f")
FRAME = metal("868d92")
DECK = metal("a2a198")
DARK = metal("333e4a")
PANE = glass("55758c")
LIGHT = window("7894a2")


def outline(south, north):
    # East wings flank a 25 m wide forecourt. The western lot line jogs at midblock.
    return [(-33.4, south), (-1.3, south), (-1.3, -28.2), (28.8, -28.2),
            (28.8, -10.8), (21.6, -10.8), (21.6, 14.2), (28.8, 14.2),
            (28.8, 31.1), (-1.3, 31.1), (-1.3, north), (-25.6, north),
            (-25.6, 1.2), (-33.4, 1.2)]


BASE = [(-33.4, -28.2), (28.8, -28.2), (28.8, -10.8), (21.6, -10.8),
        (21.6, 14.2), (28.8, 14.2), (28.8, 31.1), (-25.6, 31.1),
        (-25.6, 1.2), (-33.4, 1.2)]
SHOULDER = [(-33.4, -15.6), (-1.3, -15.6), (-1.3, -21.6), (15.6, -21.6),
            (15.6, -15.6), (21.6, -15.6), (21.6, 18.7), (15.6, 18.7),
            (15.6, 24.5), (-1.3, 24.5), (-1.3, 18.7), (-25.6, 18.7),
            (-25.6, 1.2), (-33.4, 1.2)]
SECOND = BASE.copy()
SECOND[:1] = [(-33.4, -25.9), (-1.3, -25.9), (-1.3, -28.2)]
STEP = SHOULDER.copy()
STEP[0] = (-33.4, -19.6)
STEP[1] = (-1.3, -19.6)
STEP[10:12] = [(-1.3, 22.2), (-25.6, 22.2)]
TOWER = [(-8.6, -15.6), (21.6, -15.6), (21.6, 18.7), (-8.6, 18.7)]


def offices(m, ring, bottom, top, first, floors):
    m.prism(ring, bottom, top, SPANDREL, DECK)
    pitch = (top-bottom)/floors
    for side, wall in enumerate(m.walls(ring)):
        width = wall.length
        bays = max(1, round(width/3.05))
        unit = width/bays
        for j in range(floors):
            z = bottom + (j+.22)*pitch
            wall.panel(width/2, z, width, .64*pitch, PANE, .06)
            for i in range(bays):
                seed = (first+j)*193 + side*61 + i*37
                if (seed*seed + seed//7) % 29 < 4:
                    wall.panel((i+.5)*unit, z, unit-.19, .64*pitch, LIGHT, .13)
            if m.detail:
                wall.panel(width/2, z-.12, width, .12, FRAME, .12)
        if m.detail:
            for i in range(bays):
                wall.panel(i*unit+.09, bottom, .18, top-bottom, FRAME, .2)
                wall.panel((i+.5)*unit, bottom, .08, top-bottom, DARK, .18)


def build(m):
    m.prism(BASE, -1, 6, glass("30495a"), False)
    for side, wall in enumerate(m.walls(BASE)):
        n = round(wall.length/2.5)
        unit = wall.length/n
        for i in range(n):
            if (side == 3 and i % 3) or (i+side)%4 == 1:
                wall.panel((i+.5)*unit, .22, unit-.25, 5.35, warm("b3a68b"), .08)
            if m.detail:
                wall.box(i*unit+.12, 0, .24, .28, 6, DARK, .12)
        wall.box(wall.length/2, 5.65, wall.length, .55, .35, DARK)
        if m.detail:
            wall.panel(wall.length/2, 3.6, wall.length, .16, DARK, .18)
    m.box(22.6, 1.7, 4.9, 2.4, 10, .32, FRAME)
    m.box(23.8, 1.7, 4.87, .1, 10, .12, warm("fff1ce"))

    for args in [(BASE, 6, 27.1, 2, 6),
                 (SECOND, 27.1, 35.8, 8, 2),
                 (outline(-21.7, 25.4), 35.8, 45.8, 10, 3),
                 (STEP, 45.8, 52.7, 13, 2), (SHOULDER, 52.7, 66.5, 15, 4),
                 (TOWER, 66.5, 144.6, 19, 23)]:
        offices(m, *args)

    well = [(-4.6, -11.9), (17.9, -11.9), (17.9, 14.8), (-4.6, 14.8)]
    m.prism(TOWER, 144.6, 156.4, DARK, False)
    m.prism(well[::-1], 144.6, 156.4, SPANDREL, False)
    m.cap(TOWER, 156.4, FRAME, [well])
    m.box(2.9, 1.45, 144.6, 15, 26.7, 8.8, FRAME, top=DECK)
    m.box(-.4, -1, 153.4, 8.4, 18, 3, SPANDREL, top=DECK)
    for wall in m.walls(TOWER):
        n = round(wall.length/3)
        wall.panel(wall.length/2, 155.95, wall.length, .45, FRAME, .1)
        for i in range(n):
            wall.panel(i*wall.length/n+.14, 144.6, .28, 11.8, FRAME, .15)
        if m.detail:
            for j in range(19):
                wall.panel(wall.length/2, 145+j*.56, wall.length, .16, SPANDREL, .07)
    if m.detail:
        for y in (-7, 0, 7):
            m.box(7.2, y, 153.4, 4.4, 5, 1.55, SPANDREL, top=FRAME)
            m.column(7.2, y, 154.95, 1.8, .38, DARK, 12)
