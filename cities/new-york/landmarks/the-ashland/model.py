"""A masonry street wall and a glass tower meet at a diagonal corner."""
from art import brick, curtain, masonry, metal, scale, warm
from architecture import arcade, facade, mechanical

PLACE = dict(name="The Ashland", at=[-73.97885314, 40.6878141], angle=6.043,
             group="tower", order=136, detail=84, view=[-5, -6, 93.5, 17.14, 58, -56],
             anchor=[-5, -6, 173.1], replace=[[-4.19, -5.6, 9, 9]])

SITE = [(-23.5, -31.8), (15.0, -31.7), (15.1, -12.2), (23.2, -12.5), (23.5, 1.3), (-23.5, 31.8)]


def build(m):
    stone = "c5aea0"
    copper = metal("bb8b6c")
    arcade(m, SITE, 7.5, brick("875b49"), warm("524347"), bay=4.5)
    facade(m, SITE, 7.5, 21.5, masonry("aa7459"), stone, bay=5, pier=.39,
           floors=4, crown="d9b18d", cap="bdbaae")
    plan = [(-21,-27), (-3,-27), (14.5,1.8), (-6.1,15.1), (-21,-9.4)]
    facade(m, plan, 21.5, 160, curtain("507688"), metal("aabcc0"),
           bay=3.12, floors=43, belt=.41)
    for side in (0, 3, 4):
        w = m.walls(plan)[side]
        w.panel(w.length/2, 21.5, w.length, 138.5, masonry("9c6348"), .2)
        if m.detail:
            for j in range(8):
                w.panel(w.length/2, 24+j*17, w.length, .49, copper, .29)
    m.prism(scale(plan,.87,-4,-8), 160, 166.5, curtain("476c87"), stone)
    mechanical(m, -6.6, -6.7, 166.5, 13.8, 14, 6.6, metal("6f7980"))
    for i in range(4):
        m.tree(5+i*2, -25, 21.5, 3.4, "oak")
