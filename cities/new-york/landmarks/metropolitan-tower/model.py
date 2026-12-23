"""A dark triangular blade behind a broad mid-block entrance."""
from art import curtain, metal, warm
from architecture import arcade, facade, mechanical

PLACE = dict(name="Metropolitan Tower", at=[-73.97921807, 40.76480757], angle=-29.160,
             group="tower", order=168, detail=84, view=[-5, -8, 116.2, 17.08, 51.0, -112],
             anchor=[-5, -8, 215.2], replace=[[-1.68, -0.76, 9, 9]])

SITE = [(10.3, 21.1), (-15.1, 21.1), (-15.1, -21.1), (15.1, -21.1), (15.1, -9.6), (10.2, -9.6)]


def build(m):
    gunmetal = metal("3f4a5b")
    arcade(m,SITE,6.5,"3f4954",warm("3d5362"),bay=4.8)
    facade(m,SITE,6.5,45,curtain("384a61"),gunmetal,bay=2.3,floors=10,belt=.47)
    lower = [(-14.9,-21),(14.6,-21),(14.6,-10),(10,-10),(10,16.8),(-14.9,16.8)]
    facade(m,lower,45,63,curtain("384859"),gunmetal,bay=2.3,floors=5)
    blade = [(-14.7,-21),(10.3,-21),(14.8,-15.6),(-14.7,17.1)]
    facade(m,blade,63,215.2,curtain("324459"),metal("5d7183"),bay=1.82,pier=.12,
           floors=50,belt=.21,rail=gunmetal,cap="5a6872")
    for w in m.walls(blade):
        w.panel(w.length/2,69.2,w.length,1.48,gunmetal,.18)
        w.panel(w.length/2,210.8,w.length,1.28,gunmetal,.18)
    mechanical(m,-5.9,-9.6,215.2,7,3,3.9,"6a747b",vents=1)
