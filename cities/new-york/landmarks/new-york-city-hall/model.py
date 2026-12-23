"""Twin end pavilions framing a two-storey portico and a small clock cupola."""
from art import ashlar, brass, glass, rectangle, standing_seam, washed

PLACE = dict(name="New York City Hall", at=[-74.00556846, 40.71336895], angle=-31.300,
             group="landmark", order=114, detail=84, view=[0, -1, 14, 18.5, 51.0, 12],
             anchor=[0, -1, 35.7], replace=[[-0.0, 2.98, 9, 9]])

SITE = [(-20.3, 27.7), (-38.5, 27.8), (-38.3, -19.8), (-19.7, -19.8), (-19.7, -14.1), (-8.2,
        -14.1), (-8.2, -28.3), (8.8, -28.3), (8.8, -13.9), (20.3, -13.9), (20.3, -19.2), (38.5,
        -19.2), (38.4, 28.3), (20.0, 28.3), (20.0, 22.6), (8.1, 22.6), (8.1, 27.3), (-8.4, 27.3),
        (-8.4, 22.5), (-20.3, 22.5)]


STONE = ashlar("f0e7d6")
LIGHT = washed("fff0d2")
SLATE = standing_seam("7d8585")


def build(m):
    m.prism(SITE,-3,3.25,STONE,"c9bda5")
    block = [(-38.3,-19.2),(-20.2,-19.2),(-20.2,-10),(20.2,-10),(20.2,-19.2),
             (38.2,-19.2),(38.2,27.4),(20.3,27.4),(20.3,22.5),(-20.2,22.5),
             (-20.2,27.4),(-38.3,27.4)]
    m.prism(block,3.25,17.2,STONE,"b2aaa1")
    for w in m.walls(block):
        n = max(1,round(w.length/4.45))
        for j in range(n):
            u = w.length*(j+.5)/n
            for z in (4.25,10.66):
                w.arch(u,z,2.27,4.64,glass("637070"),.14,8 if m.detail else 4)
                if m.detail:
                    w.panel(u,z,.13,4.6,STONE,.22)
                    w.panel(u,z+2.56,2.27,.12,STONE,.21)
            if m.detail:
                w.box(u,10.34,2.68,.52,.28,LIGHT,.19)
        for z in (9.65,16.13):
            w.box(w.length/2,z,w.length+.3,.96,.74,LIGHT,.27)
    for s in (-1,1):
        m.prism(rectangle(29.2*s,4.2,18.2,46.6),17.2,21,SLATE,
                roof=rectangle(29.2*s,4.2,10.4,37.2))
    m.prism(rectangle(0,6.5,40.3,33),17.2,20.1,SLATE,roof=rectangle(0,6.5,35,23))
    for z in (3.25,9.85):
        for i in range(10):
            x = (i-4.5)*4.08
            m.column(x,-13.8,z,.54,5.68,STONE,10,.44)
            m.column(x,-13.8,z+5.68,.64,.54,LIGHT,10)
        m.box(0,-12.6,z+6.22,39.8,5.5,.38,STONE)
    n = 17 if m.detail else 6
    for j in range(n):
        # Keep a landing between the stairs and both colonnades.
        m.box(0,-28.34-(j+.5)*5.2/n,-1,16.2,5.2/n,4.25-j*3.25/n,"d9ceba",bottom=False)
    m.box(0,-1,20.1,15.4,15.3,2.2,STONE,bottom=False)
    cupola = rectangle(0,-1,9.4,9.4)
    m.prism(cupola,22.3,29.2,STONE)
    for w in m.walls(cupola):
        if m.detail:
            w.clock(4.7,25.9,1.81,.16)
        else:
            w.arch(4.7,24.25,3.3,3.3,LIGHT,.14,7)
    m.edge(cupola,29.1,.34,LIGHT,5)
    m.dome(0,-1,29.2,5,4.79,SLATE,18,7)
    m.column(0,-1,33.99,.36,1.71,brass("ebc67a"),7,.13)
