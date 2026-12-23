"""Warm masonry, slender bays and a stepped north wing at Gold Street."""
from art import ashlar, curtain, warm
from architecture import arcade, facade, mechanical

PLACE = dict(name="Avalon Fort Greene", at=[-73.98279839, 40.69409374], angle=-2.388,
             group="tower", order=184, detail=84, view=[0, -4, 70.5, 17.55, 49.0, -105],
             anchor=[0, -4, 130.5], replace=[[0.1, -1.05, 9, 9]])

SITE = [(8.8, 36.0), (-5.7, 36.0), (-5.7, 27.1), (-9.2, 27.1), (-10.9, -23.7), (-8.9, -23.7),
        (-8.9, -36.0), (9.2, -35.1), (9.2, -23.1), (10.9, -23.1), (10.9, 4.6), (9.8, 4.6), (9.8,
        16.3), (8.8, 16.3)]


def build(m):
    clay = ashlar("cf9275")
    arcade(m, SITE, 6.3, "987363", warm("5a6d76"), bay=4.7)
    facade(m, SITE, 6.3, 52, curtain("73909a"), clay, bay=3.3, pier=1.42, floors=14,
           belt=1.17, crown="dcc2a9")
    shaft = [(9.1,26),(-9,25),(-10.6,-23.5),(-8.7,-23.5),(-8.7,-35.6),
             (9.1,-34.9),(10.7,4)]
    top = [(9,23),(-9,22),(-10.6,-23.5),(-8.7,-23.5),(-8.7,-32),
           (9.1,-31.2),(10.7,4)]
    for plan, z, up, n in ((shaft,52,100,16), (top,100,123.7,8)):
        facade(m, plan, z, up, curtain("65889b"), clay, bay=3.2, pier=1.23,
               floors=n, belt=1.05, crown="d8b199")
        for k in (1,5):
            w = m.walls(plan)[k]
            w.panel(w.length*.49, z, 4.6, up-z, clay, .22)
            w.panel(w.length*.77, z, 3.6, up-z, curtain("839ba4"), .24)
    mechanical(m, .3, -4.4, 123.7, 6.6, 15, 3.5, "a48276")
    for y in (-16.2, 7.5):
        mechanical(m, 1.2, y, 123.7, 4.5, 7.5, 6.8, "ba9482", vents=1)
