"""A pale vertical seam breaks up the blue glass on Ashland Place."""
from art import curtain, glass, metal, rectangle, warm, washed
from architecture import arcade, facade, mechanical

PLACE = dict(name="The Everly", at=[-73.97883003, 40.68945021], angle=6.038,
             group="tower", order=132, detail=84, view=[0, -11, 100.4, 17.03, 52.0, -75],
             anchor=[0, -11, 185.9], replace=[[0.28, -4.1, 9, 9]])

SITE = [(-13.4, -34.3), (14.4, -34.3), (15.5, 29.7), (10.9, 30.1), (7.7, 11.1), (-4.5, 11.1),
        (-1.4, 32.4), (-12.5, 34.3), (-15.8, 14.4), (-13.5, 14.4)]


def build(m):
    pearl, steel = metal("eeeae0"), metal("afbdc4")
    arcade(m, SITE, 7, "d4cabc", warm("405567"), bay=4.3)
    facade(m, SITE, 7, 15.2, curtain("78949d"), steel, bay=3, floors=2)
    shaft = [(-12.6,-31.2), (13.5,-31.2), (13.5,9.5), (7.3,9.5),
             (7.3,5.1), (-12.6,5.1)]
    facade(m, shaft, 15.2, 175.3, curtain("6d94a9"), steel,
           bay=1.9, pier=.19, floors=48, rail="91a9b2", belt=.41, crown=pearl)
    for side in (1,5):
        w = m.walls(shaft)[side]
        for j in range(6):
            x = (w.length*.31 if side==1 else w.length*.64)+(j-3)*1.68
            w.box(x, 15.2, .82 if j%2 else 1.13, .52, 160.1, pearl, .29)
    m.prism(rectangle(0,-12,24,32), 175.3, 180, glass("6a8d9f"), pearl)
    mechanical(m, 0, -11, 180, 19, 23, 5.9, "93a2a7", vents=2)
    m.edge(rectangle(0,-12,24,32), 179.4, .33, washed("fff0ca"), 4)
