"""A dark reflective slab facing the United Nations grounds."""
from art import brass, curtain, glass, metal, rectangle, warm
from architecture import arcade, facade, mechanical

PLACE = dict(name="Trump World Tower", at=[-73.96770099, 40.75253011], angle=-28.987,
             group="tower", order=154, detail=84, view=[0, 0, 141.4, 16.71, 54.0, 91],
             anchor=[0, 0, 261.8], replace=[[-0.0, 0.0, 9, 9]])

SITE = [(11.6, 21.9), (-11.6, 21.9), (-11.6, -21.9), (11.6, -21.9)]


def build(m):
    bronze = metal("9a876b")
    arcade(m, SITE, 8.3, "746e62", warm("4c5660"), bay=4.6, margin=.12)
    m.box(12.7,0,4.2,3.5,12,.62,brass("c5a265"),top="696b67")
    facade(m, SITE, 8.3, 255, curtain("465762"), bronze, bay=1.96, pier=.115,
           floors=71, belt=.26, rail=metal("748084"), crown=bronze)
    inner = rectangle(0,0,21.9,42.5)
    m.sides(SITE,255,SITE,261.3,glass("485a66"))
    m.sides(inner[::-1],255,inner[::-1],261.3,"797f81")
    m.cap(SITE,261.3,bronze,[inner])
    mechanical(m, -.7, .45, 255, 14.2, 23, 6.8, "67727b")
    if m.detail:
        mechanical(m,0,-17,255,15.6,4.5,2.2,"868c8a")
        for x in (-10,10):
            m.light(x,18,261.6,4,"ee926d",True)
