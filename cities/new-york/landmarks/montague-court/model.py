"""Limestone arcade and warm setback brickwork above Borough Hall."""
from art import ashlar, brick, masonry, rectangle, warm, washed
from architecture import arcade, facade

PLACE = dict(name="Montague–Court Building", at=[-73.99086723, 40.69360559], angle=-20.212,
             group="tower", order=144, detail=84, view=[0, 0, 73.9, 17.54, 62, -48],
             anchor=[0, 0, 136.9], replace=[[1.43, 1.28, 9, 9]])

SITE = [(18.9, -14.2), (18.8, 14.1), (-18.9, 14.2), (-18.8, -6.1), (-3.9, -6.2), (-3.9, -14.2)]


def build(m):
    stone = ashlar("ebd7b8")
    arch = warm("536171")
    arcade(m, SITE, 13.5, stone, arch, bay=5.6, margin=.28, arch=True)
    levels = [(SITE, 62.8), ([(-18,-5), (2,-5), (2,-13), (12,-13), (12,10), (-18,10)], 90.5),
              (rectangle(0,0,25,16), 127.6), (rectangle(0,0,19.6,11.6), 136.9)]
    z = 13.5
    for j,(shape,top) in enumerate(levels):
        facade(m, shape, z, top, masonry("c59872"), brick("ae7449"),
               bay=4.3, pier=.61, crown=washed("f9d2a2"))
        for w in m.walls(shape):
            w.box(w.length/2, top-1.65, w.length, .63, .56, stone, .23)
            if m.detail and j in (1,2):
                step = w.length/max(1,round(w.length/3.8))
                for col in range(round(w.length/step)):
                    w.arch((col+.5)*step, top-6.5, min(2.16,.75*step), 4.5, arch, .24)
        z = top
