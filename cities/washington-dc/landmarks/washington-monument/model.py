"""Marble obelisk with a change of stone at the 150-foot level."""
from math import tau
from random import Random
from art import rectangle, circle, washed, ashlar, metal, pavers

PLACE = dict(
    name='Washington Monument',
    at=[-77.03524399, 38.88947692],
    angle=0,
    group='monument',
    order=3,
    detail=62,
    replace=[[-0.01, 0.0, 4, 4]],
    clear=[[0, 0, 85, 85]],
    view=[0.0, 0.0, 89.0, 17.597, 39, -31],
)


marble = washed("e3ded2")
top = washed("d6d2ca")


def section(course):
    width = 16.77 - 6.31 * course / 250
    return rectangle(0, 0, width, width)


def point(ring, side, course, t):
    a, b = ring[side - 1], ring[side]
    x, y = (u + (v - u) * t for u, v in zip(a, b))
    return x, y, course * .6096


def build(m):
    # Two-foot courses. The first six above the construction break have
    # stronger brown streaking. Keep that narrow transition at map scale.
    rng = Random(150)
    for start, end, tones in (
        (0, 75, (marble, washed("ded9cc"), washed("e6e1d7"))),
        (75, 81, (washed("bfb3a6"), washed("bfaf9d"), washed("b5a799"))),
        (81, 250, (washed("cecac1"), washed("d2cec6"), washed("c9c5bd"))),
    ):
        if not m.detail:
            m.sides(section(start), start * .6096, section(end), end * .6096, tones[0])
            continue
        # Stagger joints and group neighboring blocks of similar color.
        for i in range(start, end):
            j = i + 1
            low, high = section(i), section(j)
            for side in range(4):
                offset = .05 if (i + side) % 2 else -.05
                cuts = [0, .2 + offset, .4 + offset, .6 + offset, .8 + offset, 1]
                for left, right in zip(cuts, cuts[1:]):
                    m.quad(point(low, side, i, left), point(low, side, i, right),
                           point(high, side, j, right), point(high, side, j, left), rng.choice(tones))
    m.prism(rectangle(0,0,10.46,10.46),152.4,169.25,top,roof=rectangle(0,0,.18,.18))
    m.box(0,0,169.24,.22,.22,.075,metal("b9c3c8"))
    for w in m.walls(rectangle(0,0,10.68,10.68)):
        for s in (3.18,7.5):
            w.panel(s,150.2,1.16,1.33,"333c42",.10)
            if m.detail:
                w.panel(s,150.2,.082,1.33,"d5d3c8",.18)
    east = m.walls(rectangle(0,0,16.77,16.77))[1]
    east.panel(8.385,.19,2.65,4.31,"3f4b53",.06)
    if m.detail:
        east.box(8.385,4.43,3.72,.67,.46,marble,.19)
        m.box(9.95,0,-1,3.1,6,3.96,metal("a4a9a8"))
    with m.drape():
        m.cap(circle(0,0,38.5,64),.174,pavers("d9d3c3"))
        m.cap(circle(0,0,32,64),.195,"ede4d3")
        for i,(x,y) in enumerate(circle(0,0,36,50,tau/100)):
            m.column(x,y,.15,.59,.53,ashlar("c2b9a8"),6)
            m.column(x,y,.68,.094,7.1,metal("d9d5c3"),5,.067)
            if m.detail:
                # A few bold strokes stand in for the stripes at this scale.
                for j in range(5):
                    a,b = 7.64-j*.24,7.4-j*.24
                    m.quad((x,y,a),(x+2.25,y+.49,a-.23),(x+2.25,y+.49,b-.23),
                           (x,y,b),"b84440" if j%2==0 else "fff3e9")
                m.quad((x,y-.025,7.64),(x+.97,y+.17,7.54),(x+.97,y+.17,6.84),
                       (x,y-.025,6.94),"344e77")
                if i%5==0:
                    m.light(x,y,1,5,"ffe1b5",True)
    m.box(0,0,-1,17.04,17.04,1.28,marble)
    for x,y in circle(0,0,14,4):
        m.light(x,y,1,17,"ffe8c7")
