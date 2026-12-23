"""Bowed glass ends on the southern tower of Manhattan West."""
from art import curtain, glass, metal, scale, warm, washed
from architecture import mechanical

PLACE = dict(name="Two Manhattan West", at=[-73.99808503, 40.75204611], angle=-27.798,
             group="tower", order=97, detail=84, view=[0, 0, 153.9, 16.61, 56.0, 76],
             anchor=[0, 0, 285], replace=[[-0.2, -0.38, 9, 9]])


def build(m):
    n = 14 if m.detail else 6
    east = [(26.5+3.45*(1-(2*i/n-1)**2),21.7*(2*i/n-1)) for i in range(n+1)]
    slab = east+[(-x,-y) for x,y in east]
    glasswall = curtain("5c889f")
    shadow = metal("5a7c90")
    silver = metal("afc7cf")
    lobby = scale(slab,.87)
    m.prism(lobby,-3,11.5,warm("4f707b"),cap=False)
    m.prism(lobby,11.5,18,glass("6a92a6"),roof=slab)
    m.prism(slab,18,274.9,glasswall,"97a9b1")
    for w in m.walls(slab):
        if m.detail:
            count = max(1,round(w.length/2.72))
            for i in range(count):
                w.panel(w.length*i/count,18,.14,256.9,silver,.07)
            for j in range(1,57):
                w.panel(w.length*.5,18+4.48*j,w.length,.3,shadow,.15)
        for z in (38,142,245.4,268.1):
            w.panel(w.length/2,z,w.length,4.7,metal("708f9e"),.22)
    m.sides(slab,274.9,slab,285,glass("8aadb9"))
    m.edge(slab,284.7,.31,washed("c4dfef"),4)
    mechanical(m,-4,-1,274.9,28,19,6.3,"8fa3aa",vents=4)
