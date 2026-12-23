"""Green glass and paired stone piers on the courts at Jay Street."""
from art import ashlar, curtain, masonry, rectangle, warm, washed
from architecture import arcade, facade

PLACE = dict(name="330 Jay Street", at=[-73.98770743, 40.69462151], angle=-2.108,
             group="tower", order=141, detail=84, view=[-4, 0, 76.5, 17.37, 58, -27],
             anchor=[-4, 0, 141.7], replace=[[0.0, 0.0, 9, 9]])

SITE = [(30.5, 31.4), (-30.5, 31.4), (-30.5, -31.4), (30.5, -31.4)]


def build(m):
    ivory = "e8d4b4"
    teal = curtain("427878")
    arcade(m, SITE, 8, ashlar("ccba9e"), warm("4d685f"), bay=6.7)
    facade(m, SITE, 8, 30.2, masonry("ad7058"), ivory, bay=6, pier=.94, floors=5)
    main = [(-28,-26), (14,-26), (19,-19), (20,0), (19,18), (13,26), (-28,26)]
    facade(m, main, 30.2, 141.7, teal, ivory, bay=5, pier=1.18,
           floors=25, belt=.87, crown=washed("f2e3c1"), cap="d7ccbc")
    for i in (0,5,6):
        w = m.walls(main)[i]
        for x in (1.72, w.length-1.72):
            w.box(x, 30.2, 3.6, 1.3, 111.5, ashlar("d4bb9c"), .42)
        w.panel(w.length/2, 119, w.length, 1.64, ivory, .28)
    facade(m, rectangle(-5,-28.4,31,4.8), 30.2, 126.9, teal, ivory, bay=4, pier=.61)
    m.box(6, .5, 141.7, 12, 29, .24, "afaaa0", bottom=False)
