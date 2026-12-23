"""A tall south wing above the low hotel floors on the Jay and Adams block."""
from art import curtain, glass, masonry, metal, rectangle, scale, warm, washed
from architecture import arcade, facade, mechanical

PLACE = dict(name="Brooklyn Renaissance Plaza", at=[-73.9880183, 40.69384917], angle=-2.159,
             group="tower", order=146, detail=84, view=[-5, -23, 73.7, 17.26, 58, 33],
             anchor=[-5, -23, 136.5], replace=[[-2.15, 1.58, 9, 9]])

SITE = [(35.4, 46.4), (-44.2, 46.4), (-44.1, 41.6), (-48.7, 41.6), (-48.7, 6.0), (-44.1, 6.0),
        (-44.1, -3.2), (-48.5, -3.2), (-48.5, -29.8), (-34.5, -30.0), (-34.5, -46.4), (24.9,
        -46.4), (24.9, -38.1), (39.8, -38.1), (39.8, -12.6), (48.7, -12.6), (48.7, 15.9), (39.5,
        15.9), (39.5, 42.8), (35.4, 42.8)]


def build(m):
    brickwork = masonry("b3836f")
    sandstone = "d6bd9f"
    arcade(m, SITE, 8.4, sandstone, warm("685849"), bay=5)
    facade(m, SITE, 8.4, 16, brickwork, sandstone, floors=2, crown="edd5b5")
    hotel = rectangle(-4.5, 5.3, 78, 69.7)
    facade(m, hotel, 16, 32.2, brickwork, sandstone, bay=5, pier=.55, floors=4)
    court = rectangle(-3, 12, 43, 24)
    m.prism(court, 32.2, 34.6, glass("729caa"), glass("90b0bd"), scale(court,.86,-3,12))
    if m.detail:
        for i in range(10):
            m.box(-20+3.8*i, 12, 34.6, .19, 20, .24, "eee0c4", bottom=False)
    plan = rectangle(-4.5,-24.3,59,41.6)
    facade(m, plan, 16, 124.4, curtain("557185"), sandstone, bay=4.7, pier=1.43,
           floors=26, belt=1.33, rail="b7886a", crown=washed("f4d5ac"))
    for x in (-31,22):
        m.box(x, -24.3, 32.2, 4, 42.6, 92.2, brickwork, bottom=False)
    mechanical(m, -8.6, -26, 124.4, 33, 25, 8, metal("a38d82"), vents=4)
    m.box(-4.3,-25.8,132.4,9.1,9.2,4.1,"928076",bottom=False)
