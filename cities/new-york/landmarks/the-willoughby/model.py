"""A pinched glass slab beside the athletic field at Long Island University."""
from art import curtain, metal, warm, washed
from architecture import arcade, facade, mechanical

PLACE = dict(name="The Willoughby", at=[-73.97991441, 40.69138486], angle=14.023,
             group="tower", order=149, detail=84, view=[-1, 0, 67.5, 17.52, 49.0, -145],
             anchor=[-1, 0, 125], replace=[[-0.7, -0.44, 9, 9]])

SITE = [(-12.5, 34.8), (-7.6, 5.6), (-12.5, -32.9), (3.9, -34.8), (4.7, -27.9), (7.6, -26.4),
        (12.5, 14.5), (8.2, 15.1), (5.1, 31.9)]


def build(m):
    zinc = metal("a6b6b6")
    arcade(m, SITE, 7, "c2b5a7", warm("606868"), bay=5)
    facade(m, SITE, 7, 22, curtain("628798"), zinc, bay=2, floors=4)
    plan = [(-11,29),(-7,4),(-11,-31),(4,-32),(10,13),(4,29)]
    facade(m, plan, 22, 119.7, curtain("6590a1"), zinc, bay=2.4, pier=.21,
           floors=29, belt=.59, crown=washed("d4eaf1"))
    for i in (2,5):
        w = m.walls(plan)[i]
        for j in range(4):
            w.panel(w.length*(j+.5)/4, 22, 1.14, 97.7, metal("c5cfcc"), .21)
    mechanical(m, -.8, -1, 119.7, 10, 32, 5.3, "80919b", vents=1)
