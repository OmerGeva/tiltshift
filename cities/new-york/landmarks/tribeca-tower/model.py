"""Tribeca Tower, 105 Duane Street. Local X follows Duane eastward."""
from art import brick, glass, window, metal, scale

PLACE = dict(name="Tribeca Tower", at=[-74.00585, 40.71584], angle=-29.7,
             group="tower", view=[0, 0, 81, 17.49, 57, 64], detail=78,
             replace=[[1.3, -1.3, 7, 7]])

# Simplified CityGML deck perimeter, starting at the southwest bay.
DECK = [(-14.2,-14.3), (-13.2,-15.4), (-11.8,-15.4), (-11,-14.7),
        (-.3,-14.7), (-.3,-12.9), (2.6,-12.9), (3.4,-12.1),
        (3.4,-8), (5.6,-8), (6.3,-7.3), (6.3,-6.2), (10,-6.2),
        (10.7,-7.3), (12.1,-7.3), (13.3,-6.1), (13.3,-4.7),
        (12.7,-3.9), (12.7,5.7), (13.5,6.6), (13.5,7.8),
        (12.3,9.1), (11,9.1), (10.1,8.4), (6.6,8.4), (6.6,9.3),
        (5.8,10.2), (3.7,10.2), (3.7,14.5), (2.9,15.4), (0,15.4),
        (0,16.7), (-.9,17.7), (-10.7,17.7), (-11.4,18.3),
        (-12.4,18.3), (-13.5,17.2), (-13.5,15.7), (-13.1,15.1),
        (-13.3,8.3), (-14.5,7.4), (-14.7,-4.2), (-13.6,-5.1),
        (-13.6,-12.4), (-14.2,-13)]
BASE = DECK[:4] + [(-.3,-14.7), (4.1,-14.7), (4.1,-27.3),
                   (4.8,-27.8), (14.7,-27.8), (14.7,17.3), (0,17.3)] + DECK[32:]
RED = brick("aa5849")
STEEL = metal("b9c2bf")
SLATE = metal("43525a")
BLUE = glass("36556a")
SKY = glass("668598")
ROOM = window("8a9391")


def build(m):
    m.prism(BASE, 0, 7.3, RED, cap="978f86")
    for i, w in enumerate(m.walls(BASE)):
        if w.length < 3:
            continue
        n = round(w.length / 2.5)
        w.row(n, .32, 3.9, w.length/n-.25, lambda j: ROOM if (i+j)%5 == 1 else BLUE)
        w.row(n, 4.75, 1.95, w.length/n-.32, SKY)
        w.panel(w.length/2, 4.29, w.length, .26, STEEL, .08)

    # Sheltered entry on Duane.
    m.box(-6, -19, 4.35, 8, 9, .32, SLATE)
    m.box(-6, -19, 4.67, 7.65, 8.6, .11, SKY)
    for x in (-9.5, -2.5):
        for y in (-17, -23):
            m.box(x, y, 0, .6, .65, 4.35, SLATE, top=False)
            m.box(x, y, 0, 1.3, 1.5, .65, "b7aa98")
    if m.detail:
        for y in range(-23, -15):
            m.box(-6, y, 4.78, 7.8, .09, .08, STEEL, bottom=False)
        m.light(-6, -18, 3.9, 7)

    m.prism(DECK, 7.3, 148.4, RED, cap="b9afa0")
    # Faceted projecting stacks have full glazing and pale slab edges.
    step = 140.5 / 50
    for i, w in enumerate(m.walls(DECK)):
        bay = i in (0,1,2,5,6,9,12,13,14,15,16,18,19,20,21,22,
                    25,28,29,33,34,35,36,37,39,41,43,44)
        if not bay and w.length < 2:
            continue
        n = max(1, round(w.length/3.25))
        pitch = w.length/n
        width = pitch-.09 if bay else pitch*.66
        for j in range(n):
            s = (j+.5)*pitch
            if not m.detail:
                w.panel(s, 7.6, width, 139.9, SKY if bay else BLUE, .06)
            for floor in range(50):
                z = 7.3 + floor*step
                key = (i*173 + j*61 + floor*107 + 17) * 2654435761
                on = ((key ^ (key >> 13)) % 19) < 4
                if m.detail or on:
                    tint = ROOM if on else SKY if bay else BLUE
                    w.panel(s, z+(.36 if bay else .69), width,
                            2.21 if bay else 1.72, tint, .12)
                if m.detail and width > 1.8:
                    w.panel(s, z+.69, .085, 1.72, STEEL, .19)
        if m.detail:
            for floor in range(50):
                w.panel(w.length/2, 7.3+floor*step, w.length,
                        .31 if bay else .135, STEEL, .1)
        w.panel(w.length/2, 147.89, w.length, .5, STEEL, .13)

    # Chamfered mechanical enclosure with an open screen above the fan deck.
    core = [(-6.2,-2.1), (-5.2,-3), (2.2,-3), (3.2,-2.2),
            (3.2,4.4), (2.2,5.3), (-5.1,5.3), (-6.2,4.4)]
    inner = scale(core, .91, -1.5, 1.15)
    m.prism(core, 148.4, 163.4, RED, cap=False)
    m.prism(inner[::-1], 156.7, 163.4, SLATE, cap=False)
    m.cap(inner, 156.7, "716e67")
    m.cap(core, 163.4, STEEL, holes=[inner[::-1]])
    for y, h in [(-3.95, 8), (6.3, 7.9)]:
        m.box(-1.5, y, 148.4, 6.3, 2, h, RED, top=STEEL, bottom=False)
    for w in m.walls(core):
        w.panel(w.length/2, 156.5, w.length, .56, STEEL, .1)
        w.panel(w.length/2, 163, w.length, .4, STEEL, .1)
        if w.length < 2:
            w.panel(w.length/2, 148.5, w.length, 14.4, SLATE, .07)
    if m.detail:
        for x in (-3.4, .35):
            m.column(x, 1, 156.7, 1.52, .56, STEEL, 12, cap=SLATE)
