"""A thin pale curtain of limestone fins over a recessed glass lobby."""
from art import ashlar, curtain, metal, rectangle, warm
from architecture import arcade, facade, mechanical

PLACE = dict(name="1251 Avenue of the Americas", at=[-73.98179035, 40.76006824], angle=-28.906,
             group="tower", order=161, detail=84, view=[14, 0, 123.8, 16.92, 49.0, -102],
             anchor=[14, 0, 229.2], replace=[[-2.53, -1.93, 9, 9]])

SITE = [(-20.0, 28.7), (-41.8, 28.7), (-41.8, -0.6), (-60.0, -0.6), (-60.0, -28.7), (-14.4, -28.7),
        (-14.4, -16.9), (60.0, -16.9), (60.0, 17.1), (-20.0, 17.1)]


def build(m):
    stone = ashlar("d6d1bf")
    arcade(m, SITE, 9.7, stone, warm("546977"), bay=5.5, margin=.23)
    facade(m, SITE, 9.7, 29.8, curtain("637885"),stone,bay=1.44,pier=.59,floors=5)
    mechanical(m,-47,-15,29.8,16,19,12.8,"a6a5a1")
    plan = rectangle(14.6,.1,90.7,33.9)
    facade(m, plan, 29.8, 224.4, curtain("536779"),stone,bay=1.426,pier=.62,floors=47,
           belt=.21,rail=metal("859195"),crown=stone,cap="c3c2b9")
    for w in m.walls(plan):
        for z in (75,156.8,213):
            w.panel(w.length/2,z,w.length,5,metal("455459"),.081)
            if m.detail:
                for j in range(6):
                    w.panel(w.length/2,z+.48+.76*j,w.length,.18,"778384",.108)
        for u in (.86,w.length-.86):
            w.panel(u,29.8,1.5,194.6,stone,.2)
    mechanical(m,14,-.65,224.4,46.7,13.3,4.8,"b1b2aa",vents=4)
