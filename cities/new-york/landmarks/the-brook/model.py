"""A bronze frame facing the diagonal of Fulton Street."""
from art import curtain, metal, pavers, rectangle, warm, washed
from architecture import arcade, facade, mechanical

PLACE = dict(name="The Brook", at=[-73.98166253, 40.68958284], angle=-27.214,
             group="tower", order=135, detail=84, view=[-12.8, -5, 94.7, 17.09, 58, -38],
             anchor=[-12.8, -5, 175.3], replace=[[-7.59, -5.98, 9, 9]])

SITE = [(-35.2, 16.6), (-35.6, -26.2), (32.7, -26.2), (35.6, -19.5), (-14.5, 26.2)]


def build(m):
    bronze = metal("c29b79")
    arcade(m, SITE, 7.6, "956e53", warm("52493d"), bay=4.8)
    facade(m, SITE, 7.6, 19.2, curtain("6c8796"), bronze, bay=2.7, pier=.58,
           floors=3, crown="efd0ac", cap=pavers("cfc2ab"))
    plan = [(-30,-21), (14,-21), (14,-6), (-8,13), (-30,13)]
    facade(m, plan, 19.2, 54, curtain("718b96"), bronze, bay=3.4, pier=.67, floors=11)
    high = rectangle(-12.8,-5,30.6,29)
    facade(m, high, 54, 168, curtain("486576"), bronze, floors=35,
           bay=2.83, pier=.53, belt=.62, crown=washed("eed7b2"))
    for w in m.walls(high):
        for j in (0,1,2):
            w.box(.39+j*(w.length-.78)/2, 54, .75, .55, 114, bronze, .29)
        for level in (86.5, 132.1):
            w.panel(w.length/2, level, w.length, 1.24, "55453f", .22)
    mechanical(m, -13, -4.8, 168, 23, 20, 7.3, bronze, vents=3)
