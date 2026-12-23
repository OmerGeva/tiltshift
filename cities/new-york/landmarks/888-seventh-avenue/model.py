"""888 Seventh Avenue, with a return wing along the 57th Street plaza."""
from random import Random
from art import glass, metal, window, warm

PLACE = dict(name="888 Seventh Avenue", at=[-73.98087935, 40.76536583],
             angle=-29.08, group="tower", detail=90, view=[2, 0, 100, 17.34, 56, -24],
             anchor=[-5, 4, 184.2], replace=[[1.9, .2, 8, 8]])

BASE = [(-22.1, -18.2), (33.9, -18.2), (33.9, 4.2), (2.8, 4.2),
        (2.8, 29.9), (-17.9, 29.9), (-17.9, 4.2), (-22.1, 4.2)]
SHAFT = [(-22.1, -13.8), (29.8, -13.8), (29.8, 4.2), (8.3, 4.2),
         (8.3, 1.8), (2.8, 1.8)] + BASE[4:]
WELL = [(-20, -11.5), (27.5, -11.5), (27.5, 2.1), (10.7, 2.1),
        (10.7, -.6), (.7, -.6), (.7, 27.8), (-15.9, 27.8),
        (-15.9, 2.2), (-20, 2.2)]
FIN = metal("393b40")
EDGE = metal("858789")
VENT = metal("555457")
DECK = metal("81898a")


def offices(m, ring, lo, hi, rows, seed):
    rng = Random(seed)
    step = (hi-lo)/rows
    m.prism(ring, lo, hi, glass("34505b"), cap=False)
    for wall in m.walls(ring):
        length = wall.length
        bays = max(1, round(length/2.94))
        pitch = length/bays
        for j in range(rows):
            z = lo+j*step
            tint = ("507884", "608590", "567d89", "4b727f")[rng.randrange(4)]
            wall.panel(length/2, z+.34, length, step*.68, glass(tint), .045)
            if m.detail:
                wall.panel(length/2, z, length, .14, FIN, .065)
            for i in range(bays):
                chance = rng.random()
                if chance < .145:
                    pane = warm("8a9392") if chance < .09 else window("75939a")
                elif chance < .34 and m.detail:
                    pane = glass("3e6473")
                else:
                    continue
                wall.panel((i+.5)*pitch, z+.36, pitch-.21, step*.65, pane, .09)
        for i in range(bays):
            if m.detail:
                wall.box(i*pitch+.085, lo, .17, .32, hi-lo, FIN, .16)
                wall.panel((i+.5)*pitch, lo, .065, hi-lo, FIN, .12)
            else:
                wall.panel(i*pitch+.1, lo, .2, hi-lo, FIN, .15)


def grille(m, ring, z, h):
    m.prism(ring, z, z+h, VENT, cap=False)
    for wall in m.walls(ring):
        n = max(1, round(wall.length/2.94))
        for i in range(n):
            wall.panel(i*wall.length/n+.11, z, .22, h, FIN, .12)
        if m.detail:
            for i in range(1, round(h/.42)):
                wall.panel(wall.length/2, z+.42*i, wall.length, .15, FIN, .06)
        wall.panel(wall.length/2, z+h-.24, wall.length, .24, EDGE, .16)


def build(m):
    m.prism(BASE, -.6, 7, glass("263842"), cap=False)
    for i, wall in enumerate(m.walls(BASE)):
        mid = wall.length/2
        wall.box(mid, 6.4, wall.length, .48, .55, FIN)
        if m.detail:
            wall.row(max(1, round(wall.length/2)), 0, 6.4, .14, EDGE)
        if i in (1, 3, 4):
            wall.box(mid, 4.35, 15, 2.5, .36, metal("c12436"), 1.2)
            wall.row(4, .18, 3.75, 1.72, warm("937968"), mid-4, .1)
            if m.detail:
                wall.box(mid, 5.94, 15, .5, .24, metal("a61d33"), .3)
                for side in (-1, 1):
                    wall.box(mid+side*7, 0, .55, .8, 4.35, "dedad1", .38)

    offices(m, BASE, 7, 44, 10, 888)
    grille(m, BASE, 44, 7)
    m.cap(BASE[:3]+[SHAFT[2], SHAFT[1], SHAFT[0]], 51, DECK)
    m.cap([SHAFT[5], SHAFT[4], SHAFT[3], BASE[3]], 51, DECK)
    offices(m, SHAFT, 51, 171.6, 32, 57)
    m.cap(SHAFT, 171.6, DECK)
    grille(m, SHAFT, 171.6, 9.2)
    m.cap(SHAFT, 180.8, EDGE, [WELL])
    m.prism(WELL[::-1], 171.6, 180.8, FIN, cap=False)
    m.box(-7.6, 14.7, 171.6, 16.6, 26.2, 4.3, DECK, bottom=False)
    m.box(-2.6, 13.1, 175.9, 9.2, 20.8, 4.9, VENT, bottom=False)
    m.box(-9, .95, 171.6, 10.7, 4.3, 12.1, metal("9a9992"), bottom=False)
    m.box(-3.9, 12.6, 180.8, 4.2, 5.8, 3.4, EDGE, bottom=False)
    m.box(22.5, -.55, 171.6, 9.7, 5, 6, VENT, bottom=False)
    if m.detail:
        for x in (-5, 1, 7, 13):
            m.box(x, -7, 171.6, 5.1, 5.1, 3.2, EDGE, bottom=False)
            m.column(x, -7, 174.8, 2, .5, FIN, 12)
            m.column(x, -7, 175.3, .55, .18, EDGE, 8)
