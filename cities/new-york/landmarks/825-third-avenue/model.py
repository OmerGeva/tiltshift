"""825 Third Avenue, looking along the corner of East 50th Street."""
from art import glass, metal, window, warm

PLACE = dict(name="825 Third Avenue", at=[-73.97015346, 40.75584935],
             angle=-28.85, group="tower", view=[0, 3, 82, 17.45, 51, -15],
             anchor=[0, 3, 158.3], detail=85, replace=[[.8, 6.7, 6, 6]])

BASE = [(-24.3,-12.6), (24.3,-12.6), (24.3,12.6), (16.9,12.6),
        (16.9,25), (-4.9,25), (-4.9,12.6), (-24.3,12.6)]
SHAFT = [(-17.9,-7.5), (18.6,-7.5), (18.6,12.6), (16.9,12.6),
         (16.9,25), (-4.9,25), (-4.9,12.6), (-17.9,12.6)]
ANNEX = [(-4.9,25), (3.3,25), (3.3,42), (-8.2,42), (-8.2,29.8), (-4.9,29.5)]
FRAME = metal("27303a")
EDGE = metal("59626a")


def offices(m, ring, low, high, floors):
    pitch = (high-low)/floors
    podium = ring == BASE
    for side, wall in enumerate(m.walls(ring)):
        length = wall.length
        bays = max(1, round(length/1.53))
        step = length/bays
        for floor in range(floors):
            z = low + pitch*floor
            # The dark spandrel and the vision glass share an edge.
            band = pitch*(.34 if podium else .27)
            wall.panel(length/2, z, length, band, glass("354454" if podium else "49596a"), 0)
            tint = ("638398", "6c899a", "7896a4")[(floor*7+side+floor//4)%3]
            wall.panel(length/2, z+band, length, pitch-band, glass(tint), 0)
            for i in range(bays):
                seed = (floor+32*side+1)*7351 + (i//2)*1327 + 19*i
                value = (seed*seed % 997)
                if value < 159 and bays > 1:
                    paint = warm("85959d") if value < 72 else window("829aa8")
                    wall.panel((i+.5)*step, z+band+.09, step-.17, pitch-band-.21, paint, .065)
            if m.detail:
                wall.panel(length/2, z+band, length, .105, FRAME, .092)
                wall.panel(length/2, z+.05, length, .08, EDGE, .095)
        for i in range(bays+1):
            s = max(.08, min(length-.08, i*step))
            if m.detail:
                wall.box(s, low, .145, .23, high-low, FRAME, .12)
            else:
                wall.panel(s, low, .145, high-low, FRAME, .12)


def build(m):
    # Tall retail glazing and a stone-lined portal facing the avenue.
    m.prism(BASE, 0, 5.7, glass("364957"), cap=False)
    for k, wall in enumerate(m.walls(BASE)):
        if k not in (0, 1, 7):
            continue
        n = round(wall.length/3.1)
        for i in range(n):
            s = (i+.5)*wall.length/n
            wall.panel(s, .3, wall.length/n-.27, 4.8,
                       warm("827e71") if i%4 == 1 else glass("64818a"), .07)
            wall.box(s, 3.9, wall.length/n, .18, .12, FRAME, .16)
    front = m.walls(BASE)[7]
    for s in (7, 14.5):
        front.box(s, 0, 1.12, 1, 5.7, FRAME, .57)
    front.box(10.75, 5, 8.65, 2.3, .7, FRAME, 1.22)
    front.panel(10.75, .1, 6.38, 4.9, warm("ada897"), .32)
    if m.detail:
        for s in (9.1, 10.75, 12.4):
            front.box(s, 0, .12, .18, 4.9, EDGE, .48)
        m.light(-25.5, 1.85, 4.7, 7, "ffd6a2", False)

    m.prism(ANNEX, 0, 13.2, metal("686362"), cap="a9a49a")
    m.box(-2.4, 35, 13.2, 6, 8, 1.3, EDGE)
    offices(m, BASE, 5.7, 43.9, 10)
    deck = [BASE[0], BASE[1], BASE[2], SHAFT[2], SHAFT[1], SHAFT[0],
            SHAFT[7], BASE[7]]
    m.cap(deck, 43.9, "cac2ae")
    for i in (0, 1, 7):
        wall = m.walls(BASE)[i]
        wall.box(wall.length/2, 43.9, wall.length, .17, 1, FRAME, -.14)
        if m.detail:
            wall.box(wall.length/2, 44.9, wall.length, .21, .09, EDGE, -.14)
            for j in range(int(wall.length//5)):
                s = 2.5+j*5
                wall.box(s, 43.9, 3, .88, .52, "987661", -1.15)
                wall.box(s, 44.42, 2.85, .81, .54, "537449", -1.15)

    offices(m, SHAFT, 43.9, 144.3, 29)
    # Ribbed mechanical screen and inset service roof.
    m.prism(SHAFT, 144.3, 158.3, metal("383c42"), cap="848788")
    for wall in m.walls(SHAFT):
        n = round(wall.length/1.53)
        for i in range(n):
            s = (i+.5)*wall.length/n
            if m.detail:
                wall.box(s, 144.3, .23, .34, 14, EDGE, .17)
            else:
                wall.panel(s, 144.3, .23, 14, EDGE, .17)
        wall.box(wall.length/2, 158.3, wall.length, .28, .45, FRAME, -.14)
    for x in (-10, 0, 10):
        m.box(x, 2.5, 158.3, 7, 11, .65, EDGE)
        if m.detail:
            for y in (0, 5):
                m.column(x, y, 158.95, 2.24, .34, FRAME, 16)
                m.column(x, y, 159.29, 1.87, .05, metal("202931"), 16)
                m.column(x, y, 159.34, .51, .12, EDGE, 8)
