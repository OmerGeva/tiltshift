"""Residential bays over two office terraces on Fulton Street."""
from art import curtain, metal, pavers, rectangle, warm, washed
from architecture import arcade, facade, mechanical

PLACE = dict(name="The Paxton", at=[-73.98151749, 40.68879913], angle=-27.330,
             group="tower", order=139, detail=84, view=[2, 0, 82.3, 17.38, 52.0, 135],
             anchor=[2, 0, 152.4], replace=[[-0.0, -0.12, 9, 9]])

SITE = [(-16.7, 21.4), (-16.4, -21.4), (16.6, -21.4), (16.7, 20.8)]


def build(m):
    sand, bronze = metal("c8b49d"), metal("92715e")
    arcade(m, SITE, 7.2, bronze, warm("705845"), bay=5.6)
    facade(m, SITE, 7.2, 16, curtain("607982"), bronze, bay=3.7,
           floors=2, cap=pavers("c5b9a4"))
    offices = rectangle(1,-1.5,30.8,36.8)
    facade(m, offices, 16, 44.5, curtain("698692"), sand, floors=8, belt=.82, bay=3.42)
    tower = rectangle(2,-.6,26,31.5)
    facade(m, tower, 44.5, 146.2, curtain("547283"), sand,
           bay=3.1, pier=.56, floors=31, belt=.76)
    for w in m.walls(tower):
        for j in range(1,6):
            w.panel(w.length/2, 44.5+j*19.68, w.length, .85, bronze, .19)
        w.panel(w.length/2, 145.3, w.length, .82, washed("efcbab"), .22)
    for i in range(6):
        m.tree(-13.07, -12+i*4.6, 44.5, 3.3, "oak")
    mechanical(m, 2, .5, 146.2, 19, 21, 6.2, bronze)
