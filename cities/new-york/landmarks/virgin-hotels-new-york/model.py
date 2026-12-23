"""Virgin Hotels New York City. Local north follows the avenue grid."""
from art import glass, metal, rectangle, water, window

BASE = [(-6.73,-1.02), (-6.66,-30.47), (36.35,-31.77), (13.72,28.28),
        (-4.92,21.63), (-7.39,27.74), (-36.76,25.75), (-37.24,-1.29)]
PLACE = dict(name="Virgin Hotels New York City", at=[-73.9888988,40.7465935],
             angle=-29, group="building", view=[2,0,72,17.75,58,-45],
             detail=80, replace=[BASE])

SILVER = metal("c2d2d7")
INK = metal("334856")
BLUE = glass("527699")
RIM = metal("839aa9")


def podium(m):
    m.prism(BASE, 0, 17, glass("476571"), metal("b6ae9f"))
    for i, wall in enumerate(m.walls(BASE)):
        w = wall.length
        if i in (0,6,7):
            wall.panel(w/2, 0, w, 16.95, RIM, .08)
            continue
        for z in (5.9, 11.7, 16.4):
            wall.box(w/2, z, w, .32, .6, SILVER)
        n = round(w/2.5)
        for j in range(n):
            s = (j+.5)*w/n
            for k in range(3):
                if (j*7+i+3*k)%11 < 2:
                    wall.panel(s, .55+5.85*k, w/n-.35, 4 if k<2 else 3.4,
                               window("9eb9bc"), .09)
            if m.detail:
                wall.panel(j*w/n, 0, .15, 16.4, SILVER, .19)
        if i in (1,3,5):
            for j in range(22 if m.detail else 8):
                wall.panel(w*.27, 6.65+j*(.43 if m.detail else 1.18),
                           w*.54, .17, SILVER, .24)
        wall.box(w/2, 17, w, .13, 1.05, glass("8db6bd"))
    # North entrance and projecting glazed room
    m.box(-1, 23, 5.6, 10, 6, 11.6, glass("71929e"))
    m.box(-1, 23, 5.25, 10.1, 6.1, .35, metal("b43440"))
    for x in (-4,2):
        m.box(x, 23, 0, .5, .5, 5.25, SILVER)
    # Pool deck on the western wing
    m.box(-23, 12, 17, 7, 20, .42, "e8dfcc")
    m.box(-23, 12, 17.42, 6, 19, .08, water("3fb4c6"))
    if m.detail:
        for y in range(4,22,3):
            for x in (-28,-18):
                m.box(x, y, 17, 2.1, .85, .4, "ede4da")
                m.box(x-.65, y, 17.4, .6, .86, .19, "cb4542")
        for y in (-22,-13,-4):
            for x in (13,18):
                for dy in (-3,3):
                    m.box(x, y+dy, 17, .2, .2, 3, INK)
            for dy in range(-3,4):
                m.box(15.5, y+dy, 20, 5.6, .35, .2, SILVER)


def block(m, ring, z, floors, seed, opaque=()):
    h = 3.45
    m.prism(ring, z, z+floors*h, BLUE, RIM, bottom=True)
    for side, wall in enumerate(m.walls(ring)):
        w = wall.length
        n = max(1, round(w/2.75))
        step = w/n
        if side in opaque:
            wall.panel(w/2, z, w, h*floors, metal("71879e"), .08)
        for f in range(floors):
            base = z+f*h
            if side not in opaque:
                wall.panel(w/2, base, w, .53, INK, .07)
            for j in range(n):
                key = (seed+side*19+f*31+j*7+f*j*3+j*j)%47
                s = (j+.5)*step
                if side in opaque:
                    if m.detail and key<18:
                        wall.panel(s, base, step-.08, h-.06, RIM, .16)
                elif key < 8:
                    wall.panel(s, base+.67, step-.25, 2.55, window("92aec1"), .14)
                elif m.detail and key < 25:
                    wall.panel(s, base+.67, step-.25, 2.55,
                               glass("688eab" if key<17 else "41648a"), .14)
        if m.detail:
            for j in range(n*2):
                wall.panel(j*step/2, z, .075, floors*h, RIM, .22)
        wall.panel(.12, z, .24, floors*h, SILVER, .26)


def build(m):
    podium(m)
    # Two offset stacks slide past one another at the dark transfer floor.
    low = [(-6,-28),(6,-28),(6,-17),(10,-17),(10,22),(-4,22),
           (-4,1),(-6,1)]
    high = [(-4,-25),(9,-25),(9,-2),(12,-2),(12,25),
            (0,25),(0,18),(-7,18),(-7,-19),(-4,-19)]
    block(m, low, 17, 17, 3, (1,6))
    m.box(2, 0, 75.65, 12, 40, 1.2, INK, top=False, bottom=False)
    block(m, high, 76.85, 17, 17, (5,7))
    # Double-height sky room, west-facing observation bay and mechanical screen
    block(m, rectangle(2,3,16,39), 135.5, 2, 39)
    m.box(-7, 6, 128, 3.6, 18, 6.8, glass("90b7c1"), top=SILVER)
    for j in range(10):
        m.box(-8.85, j*1.95-2.8, 128, .17, .15, 6.8, SILVER)
    m.box(1, 6, 142.4, 15, 31, 13.36, metal("657e97"), top=INK)
    for wall in m.walls(rectangle(1,6,15,31)):
        n = round(wall.length/1.8)
        for j in range(n):
            wall.panel((j+.5)*wall.length/n, 142.4, wall.length/n-.12, 13.36,
                       RIM if j%3 else BLUE, .08)
        wall.box(wall.length/2,155.45,wall.length,.22,.31,SILVER)
    for y in (-4,5,14):
        m.box(1,y,155.76,8,6,.18,RIM)
        for x in (-1,3):
            m.column(x,y,155.94,1.7,.18,INK,10)
