"""Long runs of windows and an uninterrupted pale party wall."""
from art import curtain, glass, metal, rectangle, warm
from architecture import arcade, facade, mechanical

PLACE = dict(name="111 Willoughby Street", at=[-73.98465961, 40.69231327], angle=-2.461,
             group="tower", order=147, detail=84, view=[0, 0, 68.8, 17.71, 52.0, -150],
             anchor=[0, 0, 127.4], replace=[[0.0, 0.0, 9, 9]])

SITE = [(12.1, -9.2), (12.1, 9.2), (-12.1, 9.2), (-12.1, -9.2)]


def build(m):
    white, graphite = metal("e7e4dc"), metal("455564")
    arcade(m, SITE, 7, "a79789", warm("4e6570"), bay=4)
    box = rectangle(0,0,23.9,17.9)
    facade(m, box, 7, 117, curtain("607990"), graphite,
           bay=2.95, pier=.48, floors=33, belt=.6, sides=(0,2,3))
    m.box(11.94,0,7,.27,17.9,110, "e5e2da", bottom=False)
    for i in (0,2):
        w = m.walls(box)[i]
        for j in range(3):
            w.panel(3.3+j*8, 7, .85, 110, white, .19)
    facade(m, rectangle(0,0,19.6,16), 117, 122.8, glass("697e89"), white, bay=2.4)
    mechanical(m, 1, 0, 122.8, 14, 10, 4.6, graphite)
