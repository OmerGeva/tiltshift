"""A slim apartment block with a recessed top floor and pale corner piers."""
from art import curtain, glass, metal, rectangle, warm, washed
from architecture import arcade, facade, mechanical

PLACE = dict(name="55 Willoughby Street", at=[-73.98686874, 40.6923964], angle=-1.900,
             group="tower", order=145, detail=84, view=[0, 0, 77.2, 17.52, 58, 34],
             anchor=[0, 0, 142.9], replace=[[0.0, 0.0, 9, 9]])

SITE = [(15.9, 10.0), (-15.9, 10.0), (-15.9, -10.0), (15.9, -10.0)]


def build(m):
    pewter, buff = metal("9c9794"), "deceb6"
    arcade(m, SITE, 6, "8d8079", warm("655952"), bay=4)
    facade(m, SITE, 6, 17.4, curtain("516573"), buff, bay=4, floors=3)
    bar = rectangle(.4, .4, 30.4, 17.6)
    facade(m, bar, 17.4, 129, curtain("607784"), buff, floors=36, bay=3.1,
           pier=.62, belt=.68, rail=pewter, crown=washed("ffe0b9"))
    for x in (-14.4,15.2):
        m.box(x,.4,17.4,1.1,17.97,111.6, "b5a28d", bottom=False)
    facade(m, rectangle(0,0,27.5,15), 129, 135, glass("678393"), pewter, bay=3)
    mechanical(m, 0, 0, 135, 21, 11.6, 7.9, pewter)
