"""A trapezoidal shaft with a notched metal crown above Washington Street."""
from art import curtain, glass, metal, warm
from architecture import arcade, facade

PLACE = dict(name="8 Carlisle", at=[-74.01390626, 40.70878622], angle=-19.288,
             group="tower", order=181, detail=84, view=[0, 0, 129.9, 16.95, 49.0, 64],
             anchor=[0, 0, 240.5], replace=[[-0.44, -1.08, 9, 9]])

SITE = [(-13.3, -20.2), (10.7, -19.8), (11.1, -13.0), (14.4, -13.2), (14.3, -3.6), (11.2, -3.1),
        (14.4, 15.3), (-11.3, 20.2), (-11.2, 9.2), (-14.4, 9.3)]


def build(m):
    pale, frame = metal("bac7c6"), metal("889da6")
    arcade(m, SITE, 6.4, "c8c4bb", warm("53707b"), bay=5.1)
    facade(m, SITE, 6.4, 17, curtain("61808d"), pale, bay=4.8, pier=.72, floors=3, belt=.98)
    shaft = [(-13,-19.8),(10.5,-19.6),(13.1,9.4),(-13.3,14.4)]
    facade(m, shaft, 17, 222.7, curtain("628495"), pale, bay=2.66, pier=.41, floors=60,
           belt=.46, rail=frame, crown=pale)
    for j,w in enumerate(m.walls(shaft)):
        for f in ((.23,.72) if j%2 else (.4,.59)):
            w.panel(w.length*f,17,.84,205.7,metal("819ca6"),.23)
        if m.detail:
            for z in (73,144,209):
                w.panel(w.length/2,z,w.length,1.24,metal("526d7a"),.26)
    for j in range(4):
        z = 222.7+j*4.45
        cut = 3.2+j*3.7
        rim = [(-13+cut,-19.8),*shaft[1:],(-13.1,-19.8+cut)]
        facade(m, rim, z, z+4.45, glass("567585"), frame, bay=2.1, pier=.31,
               floors=5, belt=.24, cap="84959b", crown=pale)
