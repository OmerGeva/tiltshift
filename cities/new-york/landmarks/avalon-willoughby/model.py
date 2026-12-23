"""Offset silver frames on the blue corner tower at Willoughby and Bridge."""
from art import curtain, masonry, metal, pavers, rectangle, warm, washed
from architecture import arcade, facade, mechanical

PLACE = dict(name="Avalon Willoughby Square", at=[-73.98483336, 40.69172584], angle=-3.026,
             group="tower", order=133, detail=84, view=[-2, 19, 98.0, 17.05, 58, 147],
             anchor=[-2, 19, 181.4], replace=[[-6.28, 6.22, 9, 9]])

SITE = [(-29.3, -35.9), (0.7, -35.7), (0.1, 7.3), (30.4, 7.5), (30.4, 35.6), (-30.4, 35.9)]


def build(m):
    silver = metal("e0e4dc")
    arcade(m, SITE, 6.5, "b9a99b", warm("435567"), bay=4.7)
    facade(m, SITE, 6.5, 15, masonry("a79282"), "d9c9aa", floors=2, cap=pavers("d2cbbe"))
    for x in (-24, -18, -12, -6):
        m.tree(x, -27, 15, 4.3, "oak")
    steps = [(-27,8), (-21,8), (-21,-8), (-9,-8), (-9,9), (24.7,9),
             (24.7,31.6), (-27,31.6)]
    facade(m, steps, 15, 167, curtain("54748c"), metal("344963"), bay=2.6,
           floors=46, belt=.58, crown=silver)
    for side in (4, 5, 6, 7):
        w = m.walls(steps)[side]
        # The frames turn corners on different storeys.
        for level in range(6):
            z = 15+level*25.3
            u = w.length*(.23+.5*((level+side)%2))
            w.panel(u, z, w.length*.39, 1.15, silver, .24)
            w.panel(u, z+1.15, 1.35, 24.15, silver, .26)
            if m.detail:
                w.panel(u-1.28, z, .48, 19.8, "93adb7", .28)
                w.panel(w.length-u, z+4.5, 2.24, 15.8, metal("2d4557"), .21)
    roof = rectangle(-2, 20.7, 42, 18.4)
    facade(m, roof, 167, 175.7, curtain("48647d"), silver, bay=2, crown=washed("cbe0eb"))
    mechanical(m, -5, 20.5, 175.7, 25, 11, 5.7, metal("798999"), vents=3)
