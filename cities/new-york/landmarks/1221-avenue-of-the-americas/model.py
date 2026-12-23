"""A bronze and limestone office slab above a tall recessed colonnade."""
from art import ashlar, curtain, metal, rectangle, warm
from architecture import arcade, facade, mechanical

PLACE = dict(name="1221 Avenue of the Americas", at=[-73.98223646, 40.7594422], angle=-29.068,
             group="tower", order=174, detail=84, view=[9, 0, 113.8, 16.94, 53.0, 73],
             anchor=[9, 0, 210.7], replace=[[-5.78, -2.38, 9, 9]])

SITE = [(59.7, 17.0), (-15.7, 17.0), (-15.7, 29.9), (-59.7, 29.9), (-59.7, 6.7), (-57.7, 6.7),
        (-57.7, -29.9), (31.9, -29.9), (31.9, -17.2), (59.7, -17.2)]


def build(m):
    stone, bronze = ashlar("b9a794"), metal("857968")
    arcade(m,SITE,11.6,stone,warm("5a605f"),bay=6.1,margin=.22,depth=.64)
    facade(m,SITE,11.6,31.4,curtain("555d62"),bronze,bay=1.6,pier=.56,floors=5)
    mechanical(m,-39,-5,31.4,32,36,4.9,"918983",vents=4)
    shaft = rectangle(9.1,-.3,101,34)
    facade(m,shaft,31.4,205.8,curtain("51595e"),stone,bay=1.55,pier=.61,
           floors=43,belt=.31,rail=bronze,crown=stone)
    for w in m.walls(shaft):
        for z in (32,86.5,151,197):
            w.panel(w.length/2,z,w.length,4.6,metal("42484a"),.083)
            if m.detail:
                for j in range(5):
                    w.panel(w.length/2,z+.5+j*.83,w.length,.15,bronze,.114)
        for u in (.74,w.length-.74):
            w.panel(u,31.4,1.48,174.4,stone,.2)
    mechanical(m,9.5,-1,205.8,52,12.4,4.9,"a9a8a1",vents=5)
