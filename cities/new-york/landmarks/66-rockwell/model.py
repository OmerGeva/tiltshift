"""A many-sided blue glass tower with narrow stacks of balconies."""
from art import curtain, glass, masonry, metal, warm
from architecture import arcade, facade, mechanical

PLACE = dict(name="66 Rockwell Place", at=[-73.97970419, 40.68803399], angle=14.641,
             group="tower", order=143, detail=84, view=[14, -1, 75.3, 17.4, 52.0, -135],
             anchor=[14, -1, 139.5], replace=[[5.39, -6.08, 9, 9]])

SITE = [(12.5, 23.3), (-5.4, 4.6), (-3.4, -3.5), (-30.1, -10.2), (-26.2, -23.3), (25.3, -23.3),
        (30.1, 7.5)]


def build(m):
    parapet = metal("bdcbcb")
    arcade(m, SITE, 6, "baa89a", warm("5e6268"))
    facade(m, SITE, 6, 15, masonry("bb9e87"), parapet, floors=2, cap="bbb6a6")
    shape = [(1.5,-19), (24,-19), (28.7,6), (12,21), (0,7)]
    facade(m, shape, 15, 132.7, curtain("417490"), parapet, bay=2.6,
           pier=.23, floors=36, belt=.54, crown="dbe7e7")
    for i in (0,2,4):
        w = m.walls(shape)[i]
        for j in range(35):
            if not m.detail and j%3:
                continue
            z = 16.8+j*3.27
            w.box(4.4, z, 6.6, 1.7, .25, parapet, .83)
            w.panel(4.4, z+.25, 6.6, .89, glass("9dc1cb"), 1.68)
    mechanical(m, 17, -.4, 132.7, 12, 21, 6.8, metal("7796a5"))
