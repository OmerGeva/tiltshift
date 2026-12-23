"""A chamfered glass hotel shaft over a wedge-shaped Broadway lobby."""
from art import curtain, glass, metal, scale, warm, washed
from architecture import arcade, facade

PLACE = dict(name="1717 Broadway", at=[-73.98269396, 40.76438586], angle=-28.660,
             group="tower", order=164, detail=84, view=[-1, 0, 123.9, 16.98, 55.0, -58],
             anchor=[-1, 0, 229.5], replace=[[-1.73, -0.67, 9, 9]])

SITE = [(-17.7, 15.2), (-18.1, -15.2), (18.1, -15.2), (10.5, 15.0)]


def build(m):
    steel = metal("9ba8b1")
    arcade(m, SITE, 7, "565963", warm("595669"), bay=4.1)
    facade(m, SITE, 7, 19.2, glass("526172"),steel,bay=2.3,floors=3,crown=washed("93c4ee"))
    plan = [(-15,-3),(-5,-13.7),(5.6,-13.7),(13,-5.4),(10,6),(1,13.8),(-9,10)]
    facade(m,plan,19.2,117.2,curtain("5c7e9a"),steel,bay=2.9,pier=.19,floors=30,belt=.34)
    upper = scale(plan,.93,-1,0)
    facade(m,upper,117.2,218.7,curtain("6186a5"),steel,bay=2.9,pier=.19,floors=31,belt=.32)
    for p,z,top in ((plan,19.2,117.2),(upper,117.2,218.7)):
        for i in (0,3,6):
            w = m.walls(p)[i]
            w.panel(w.length*.24,z,2.15,top-z,metal("68869a"),.22)
            w.panel(w.length*.24,z,.3,top-z,steel,.26)
    facade(m,upper,218.7,229.5,glass("748a9a"),steel,bay=2.6,floors=8,
           belt=.29,crown=washed("b7d1e8"))
