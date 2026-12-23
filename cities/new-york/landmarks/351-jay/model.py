"""Recessed shoulders on the office tower at Brooklyn Commons."""
from art import curtain, metal, rectangle, warm
from architecture import arcade, facade, mechanical

PLACE = dict(name="351 Jay Street", at=[-73.98671964, 40.69322652], angle=-1.898,
             group="tower", order=153, detail=84, view=[0, 7, 61.4, 17.43, 52.0, -15],
             anchor=[0, 7, 113.7], replace=[[1.11, -1.97, 9, 9]])

SITE = [(32.2, 50.1), (-13.3, 50.1), (-13.3, 39.9), (-17.2, 39.9), (-17.2, 36.1), (-22.0, 36.1),
        (-22.0, 32.3), (-32.2, 32.3), (-32.2, -50.1), (32.2, -50.1)]


def build(m):
    sand = "c49b80"
    glasswork = curtain("486579")
    arcade(m, SITE, 7, "b48974", warm("584c45"))
    facade(m, SITE, 7, 18.9, glasswork, sand, floors=3, belt=1.42)
    terrace = rectangle(0, 6, 63, 49)
    facade(m, terrace, 18.9, 27.3, glasswork, sand, floors=2, crown="caa68f")
    for shape, z, top in [(rectangle(0,8,44.7,46),27.3,97.5),
                          (rectangle(0,6.3,44.7,25.6),97.5,104.5),
                          (rectangle(0,7,21,21),104.5,108.5)]:
        facade(m, shape, z, top, glasswork, sand, bay=5.1, pier=.54,
               floors=round((top-z)/4), belt=1.56, crown="ddb79a")
    mechanical(m, 2, 7, 108.5, 16.3, 18, 5.2, metal("8b9598"))
