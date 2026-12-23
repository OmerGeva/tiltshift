"""Two New York Plaza, with folded aluminum piers facing the harbor."""
from random import Random

from art import glass, metal, window

PLACE = dict(name="Two New York Plaza", at=[-74.01051866, 40.70234713],
             group="tower", angle=12.635, detail=105, replace=[[0, 0, 10, 10]],
             view=[0, 0, 84, 17.35, 57, -36], anchor=[0, 0, 164.3])

ALLOY = metal("d3d3cb")
EDGE = metal("939fa6")
DARK = metal("233040")
PANE = glass("405970")
DECK = "879196"


def fold(w, s, width, path):
    """Sweep the three exposed faces of a pier along its height profile."""
    a, b = s-width/2, s+width/2
    p = w.pt
    for (z, d), (h, e) in zip(path, path[1:]):
        w.model.quad(p(a,z,d), p(b,z,d), p(b,h,e), p(a,h,e), ALLOY)
        w.model.quad(p(a,z), p(a,z,d), p(a,h,e), p(a,h), EDGE)
        w.model.quad(p(b,z,d), p(b,z), p(b,h), p(b,h,e), EDGE)
    z, d = path[-1]
    w.model.quad(p(a,z,d), p(b,z,d), p(b,z), p(a,z), ALLOY)


def front(m, w, face):
    long = face % 2 == 0
    count = 12 if long else 6
    step = (53.6 if long else 29.3) / count
    start = (w.length-count*step)/2
    mid = w.length/2
    # Glass sits just behind the silver faces except at the open folds.
    for bottom, top in ((10.8, 78.1), (89, 155.9)):
        w.box(mid, bottom, w.length-.12, 1.95, top-bottom, DARK, .925, DECK)
    # Two storeys behind the alternating chamfers have dark intake blades.
    if m.detail:
        for i in range(15):
            w.panel(mid, 80.3+i*.49, w.length, .13, EDGE, .08)
    occupancy = Random(131404 + face)
    for floor in range(38):
        if floor in (19, 20):
            continue
        z = 8.2 + floor*3.77
        out = 1.9 if 10.8 <= z and (z+2.34 <= 78.1 or z >= 89) else 0
        if m.detail:
            w.panel(mid, z, w.length-.15, 2.34, PANE, out+.07)
        for bay in range(count):
            s = start+(bay+.5)*step
            key = occupancy.randrange(100)
            if key < 18:
                w.panel(s, z, step-2.12, 2.34,
                        window("637580" if key < 10 else "8b8371"), out+.15)
    for i in range(count+1):
        s = start+i*step
        if i % 2:
            profile = [(7.6,.18), (11,2.5), (78,2.5), (81,.23),
                       (86,.23), (89,2.5), (156.1,2.5)]
        else:
            profile = [(0,2.5), (156.1,2.5)]
            w.box(s, 0, 1.98, 4.65, 7.59, EDGE, .115)
        fold(w, s, 2, profile)
        if m.detail:
            w.panel(s, 12, .065, 65, EDGE, 2.55)
            w.panel(s, 90, .065, 66, EDGE, 2.55)
        if i%2 == 0:
            w.panel(s, 151.4, .95, 4.7, EDGE, 2.56)
    if m.detail:
        for j in range(count):
            w.panel(start+(j+.5)*step, 0, .15, 7.5, EDGE, -2.08)
        for j in range(5):
            w.panel(mid, 152+j*.83, w.length-.15, .18, EDGE, 1.98)
    if face == 3:
        w.box(mid, 5.4, 14, 6, .45, ALLOY, .8)
        for i in (-1, 1):
            w.panel(mid+i*2.5, .2, 4, 4.8, window("70685a"), -2)
            if m.detail:
                m.light(*w.pt(mid+i*3, 4.9, 2), 7, "ffe2b7", True)


def build(m):
    m.box(0, 0, 0, 57.2, 33.8, 7.6, glass("354855"), top=False)
    m.box(0, 0, 7.6, 61.6, 38.2, 143.8, DARK, top=DECK)
    cross = [(-27.8,-19.1),(27.8,-19.1),(27.8,-15.65),(30.8,-15.65),
             (30.8,15.65),(27.8,15.65),(27.8,19.1),(-27.8,19.1),
             (-27.8,15.65),(-30.8,15.65),(-30.8,-15.65),(-27.8,-15.65)]
    m.prism(cross, 151.4, 156.1, DARK, DECK)
    for face, index in enumerate((0, 3, 6, 9)):
        front(m, m.wall(cross[index], cross[index+1]), face)
    # Continuous glass returns at the four lower corners.
    for x in (-1, 1):
        for y in (-1, 1):
            for a, b in [((27.8*x,19.1*y),(30.8*x,19.1*y)),
                         ((30.8*x,19.1*y),(30.8*x,15.65*y))]:
                w = m.wall(a,b) if x*y < 0 else m.wall(b,a)
                w.panel(w.length/2, 7.6, w.length, 143.8, glass("243849"), .06)
                if m.detail:
                    for i in range(1, 4):
                        w.panel(w.length*i/4, 7.6, .095, 143.8, EDGE, .14)
                    for i in range(38):
                        w.panel(w.length/2, 8+i*3.77, w.length, .16, EDGE, .14)
    m.box(-.1, -.4, 156.1, 18.6, 18.8, 3.2, ALLOY, bottom=False)
    m.box(-4.7, 4.65, 159.3, 9.4, 8.7, 3, EDGE, bottom=False)
    plant = [(-3.1,-5.9),(3.1,-5.9),(3.1,.3),(9.2,.3),
             (9.2,6.5),(11.1,6.5),(11.1,9),(0,9),(0,.3),(-3.1,.3)]
    m.prism(plant, 159.3, 164.3, ALLOY, "c2c6c2")
    if m.detail:
        for wall in m.walls(plant):
            for i in range(int(wall.length/.52)):
                wall.panel(.26+i*.52, 159.4, .19, 4.6, EDGE, .06)
