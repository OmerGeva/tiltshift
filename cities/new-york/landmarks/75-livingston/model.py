"""Asymmetric brick terraces climbing to the corner penthouse."""
from art import ashlar, glass, masonry, rectangle, warm, washed
from architecture import arcade, facade

PLACE = dict(name="75 Livingston Street", at=[-73.99163697, 40.69187996], angle=-19.906,
             group="tower", order=150, detail=84, view=[-4, 3, 64.0, 17.78, 62, -49],
             anchor=[-4, 3, 118.5], replace=[[0.18, -0.15, 9, 9]])

SITE = [(-11.7, 13.3), (-11.7, 7.8), (-13.5, 7.8), (-13.5, -13.3), (13.5, -13.3), (13.5, 13.3)]


def build(m):
    sand = "dbb388"
    stone = ashlar("dec6a8")
    arcade(m, SITE, 8, stone, warm("584842"), arch=True, bay=4.5)
    z = 8
    for shape, top in [(SITE,47.7), (rectangle(-.4,.3,24.7,24),57.7),
                       (rectangle(-.7,1.3,23.6,22),70.8), (rectangle(-2,2.6,21,19.3),77.6),
                       (rectangle(-2.8,3.1,18.8,18),87.5), (rectangle(-4.4,3.6,16.8,15),118.5)]:
        facade(m, shape, z, top, masonry("bd845f"), sand, bay=3.9, pier=.45,
               crown=washed("f5ce96"), cap="ad9983")
        m.edge(shape, top-.94, .26, "855840", 4)
        z = top
    for w in m.walls(shape):
        for j in range(5):
            x = (j+.5)*w.length/5
            w.panel(x, 112, 1.47, 4.84, glass("3a5363"), .19)
            if m.detail:
                w.box(x, 116.84, 1.57, .55, .54, stone, .32)
