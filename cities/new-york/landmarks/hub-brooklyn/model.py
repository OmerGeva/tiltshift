"""A tall dark brick needle with glazed slots on Schermerhorn Street."""
from art import brick, curtain, masonry, metal, pavers, rectangle, warm, washed
from architecture import arcade, facade, mechanical

PLACE = dict(name="Hub", at=[-73.98053762, 40.68722659], angle=-26.723,
             group="tower", order=134, detail=84, view=[-45, 0, 95.0, 17.09, 52.0, -45],
             anchor=[-45, 0, 175.9], replace=[[-8.1, -3.97, 9, 9]])

SITE = [(-61.7, 25.6), (-61.6, -5.3), (-71.1, -5.2), (-71.8, -25.3), (-41.8, -25.6), (-19.6,
        -24.1), (-19.5, -22.5), (71.8, -15.0), (71.4, 2.2), (47.5, 18.9), (37.0, 3.8), (-25.6,
        4.2), (-25.6, 25.6)]


def build(m):
    clay, bronze = brick("69463d"), metal("b99678")
    arcade(m, SITE, 6.5, clay, warm("63636a"), bay=5.3)
    facade(m, SITE, 6.5, 14.6, masonry("94705c"), bronze, floors=2,
           cap=pavers("c9b8a0"), crown="d6c9b4")
    for j in range(9):
        m.tree(-16+j*7, -10, 14.6, 4+j%3, "oak")
    plan = [(-60,21), (-60,-17), (-53,-17), (-53,-22), (-29,-22),
            (-29,1), (-33,1), (-33,21)]
    facade(m, plan, 14.6, 156, curtain("495f6a"), clay, bay=3.6, pier=1.34,
           floors=44, rail=brick("8d5e48"), belt=.94, crown=bronze)
    for i in (0,3,4,7):
        w = m.walls(plan)[i]
        w.panel(w.length*.42, 14.6, min(7.8,w.length*.33), 141.4, curtain("739bac"), .21)
    facade(m, rectangle(-46,2,23,33), 156, 170.1, curtain("5c8091"), clay,
           bay=3.5, pier=1.28, floors=4, crown=washed("ffcfa3"))
    mechanical(m, -46, 3, 170.1, 17.5, 17.2, 5.8, "6e6360")
