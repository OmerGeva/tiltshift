"""A thin silver tower above a cross-block plinth, topped by two wind rotors."""
from math import cos, sin, tau
from art import curtain, glow, masonry, metal, warm, washed
from architecture import arcade, facade, mechanical

PLACE = dict(name="388 Bridge Street", at=[-73.98580496, 40.69164347], angle=-3.121,
             group="tower", order=131, detail=84, view=[17, 1, 103.4, 17.01, 61, -32],
             anchor=[17, 1, 191.4], replace=[[5.85, 1.67, 9, 9]])

SITE = [(32.9, 19.9), (0.0, 19.9), (0.0, 13.0), (-32.9, 12.8), (-32.5, -6.4), (0.5, -6.1), (0.5,
        -14.4), (10.4, -14.4), (10.4, -19.9), (32.9, -19.8)]


def build(m):
    silver, slate = metal("c8d3d5"), metal("586876")
    arcade(m, SITE, 6.8, "d6c7b6", warm("506379"), bay=4.3)
    facade(m, SITE, 6.8, 15.2, masonry("b2ada6"), slate, floors=2, crown=silver)
    m.box(-15, 3, 15.2, 30, 16, 4.6, "abb3b5", top="d4d7d4", bottom=False)
    plan = [(6.3,-14), (10,-14), (10,-17.1), (27.6,-17.1), (27.6,-9.7),
            (31,-9.7), (31,15.9), (9,15.9), (9,13.6), (6.3,13.6)]
    facade(m, plan, 15.2, 148, curtain("60849b"), silver, bay=3, pier=.47,
           floors=41, belt=.5, crown=washed("cee8f2"))
    shoulder = [(6.3,-7), (10,-7), (10,-11), (25,-11), (25,-7),
                (27.2,-7), (27.2,14.8), (9.5,14.8), (9.5,11.4), (6.3,11.4)]
    facade(m, shoulder, 148, 172.9, curtain("54758b"), silver, floors=7, bay=2.6)
    for w in m.walls(plan)[5:7]:
        for u in (.13, .74):
            w.panel(w.length*u, 15.2, 1.65, 132.8, slate, .25)
            w.panel(w.length*u+.85, 15.2, .32, 132.8, silver, .32)
    mechanical(m, 17, 4, 172.9, 17.1, 14.1, 7, slate, vents=1)
    m.box(17, 3, 179.9, 8, 6.5, 3.6, washed("7199b1"), bottom=False)
    for x in (14.4, 19.6):
        m.column(x, 3, 183.5, .31, 7.9, silver, 8)
        m.column(x, 3, 185.6, 1.28, .22, glow("ffcd9d"), 12)
        for j in range(3):
            a = j*tau/3
            path = [(x+.91*cos(a+t*.27), 3+.91*sin(a+t*.27), 185.9+t) for t in range(6)]
            m.rail(path, .16, silver, 4)
