"""A bronze and blue wedge with a narrow prow at Flatbush and State."""
from art import curtain, glass, metal, scale, warm, washed
from architecture import arcade, facade, mechanical

PLACE = dict(name="505 State Street", at=[-73.97892658, 40.68562661], angle=-43.708,
             group="tower", order=140, detail=84, view=[-9, 0, 80.6, 17.34, 58, 27],
             anchor=[-9, 0, 149.3], replace=[[-8.46, -0.15, 9, 9]])

SITE = [(-28.7, -18.7), (28.7, -1.6), (28.6, 0.8), (-28.7, 18.7)]


def build(m):
    copper, navy = metal("a68667"), metal("3c4753")
    arcade(m, SITE, 7.1, navy, warm("75696a"), bay=3.9)
    lower = [(-28,-18), (26,-1.8), (26,.9), (-28,18)]
    facade(m, lower, 7.1, 43.5, curtain("48616b"), copper,
           floors=10, bay=2.4, pier=.36, belt=.51, crown=navy)
    upper = [(-27.7,-17.4), (16.4,-4), (16.4,3.3), (-27.7,17.4)]
    facade(m, upper, 43.5, 140, curtain("455f70"), copper, floors=29, bay=1.9,
           pier=.33, belt=.47, rail=navy, crown=washed("e8c899"))
    for a in (0, 2):
        w = m.walls(upper)[a]
        for j in range(1, 6):
            w.box(j*w.length/6, 43.5, .44, .49, 96.5, copper, .26)
    m.prism(scale(upper,.73,-9), 140, 145, glass("42586b"), "b6c0bf")
    mechanical(m, -12, 0, 145, 16, 9, 4.3, navy)
