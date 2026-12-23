"""Alternating glass folds at 100 East 53rd Street."""
from math import hypot
from art import along, curtain, edges, metal, rectangle, warm
from architecture import arcade, mechanical

PLACE = dict(name="Selene", at=[-73.97143176, 40.75831196], angle=-28.628,
             group="tower", order=167, detail=84, view=[-9, 0, 117.0, 17.11, 49.0, -174],
             anchor=[-9, 0, 216.7], replace=[[-0.0, 0.0, 9, 9]])

SITE = [(-16.8, 15.3), (-16.8, -15.3), (16.8, -15.3), (16.8, 15.3)]


def pleats(plan):
    ring = []
    for a,b in edges(plan):
        n = max(1,round(hypot(a[0]-b[0],a[1]-b[1])/2.42))
        for k in range(n):
            x,y = along(a,b,(k+.5)/n)
            ring.extend([along(a,b,k/n),(x+.48*(b[1]-a[1])/(n*2.42),y-.48*(b[0]-a[0])/(n*2.42))])
    return ring


def build(m):
    white = metal("d4deda")
    arcade(m,SITE,7.1,"d8d7d1",warm("476873"),bay=5.6,margin=.17)
    main = rectangle(-9.1,0,14.8,29.6)
    base = rectangle(.0,0,33,29.8)
    for plan,z,top in ((base,7.1,36),(main,36,216.7)):
        p = pleats(plan)
        m.prism(p,z,top,curtain("6c98a4"),"b9c1c0")
        for j,w in enumerate(m.walls(p)):
            if j%2: continue
            w.panel(w.length-.04,z,.14,top-z,white,.085)
            if m.detail:
                for level in (70,107,145,188,212):
                    if level<top:
                        w.panel(w.length/2,level,w.length,1,white,.064)
        m.edge(p,top,.11,white,4)
    mechanical(m,7,0,36,12,18,3.1,"97a2a5")
