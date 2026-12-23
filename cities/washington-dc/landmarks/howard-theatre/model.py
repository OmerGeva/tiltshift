"""The Howard Theatre’s T Street front and stage house."""
from art import brick, ashlar, metal, glass, lit, warm
from architecture import marquee, mechanical
from details import sash, roundel

PLACE = dict(
    name='Howard Theatre',
    at=[-77.02110695, 38.91528765],
    angle=0,
    group='theater',
    order=89,
    detail=62,
    replace=[[0.87, -0.58, 4, 4]],
    view=[0.01, 2.12, 8.16, 19.138, 53, 154],
)


masonry = brick("a46952")
stucco = "dfc79d"
limestone = ashlar("f1e4ce")
shadow = "b09675"
bronze = metal("4a4543")
amber = lit("ffc47f")


def build(m):
    # T Street is on the north. The east and west party walls diverge slightly.
    walls = [(-13.49,-19.18),(13.27,-20.01),(13.5,19.27),(-10.81,19.31)]
    m.prism(walls,-2.44,13.72,masonry,"958d81")
    face = m.walls(walls)
    for i in (1,3):
        w = face[i]
        for j in range(8):
            s = w.length*(j+.5)/8
            w.arch(s,.36,4.34,11.62,"be8b6f",.09)
            w.arch(s,.49,3.74,11.12,masonry,.14)
            if m.detail:
                w.box(s,1.51,2.55,.25,.31,"c49573",.22)
                w.panel(s,8.02,1.57,1.73,"5d5148",.19)
        w.box(w.length/2,12.91,w.length,.56,.51,stucco,.24)
    m.box(-.17,-12.21,13.72,25.17,14.03,5.31,masonry,top="757271")
    m.box(-.17,-12.21,19.03,25.53,14.47,.41,"aa8e75")
    face[0].panel(13.28,-.63,5.8,5.52,bronze)
    mechanical(m,1.1,3.28,13.74,9.16,5.73,2.11,"7f7e79",vents=2)
    w = face[2]
    c = w.length/2
    w.box(c,-2.41,24.19,2.04,17.09,stucco,-.47)
    for u in (c-11.53,c-6.59,c+6.59,c+11.53):
        w.box(u,-2.21,.96,.92,17.11,limestone,.64)
        w.box(u,13.17,1.28,1.02,.59,limestone,.63)
    for z,d in ((4.33,.72),(13.84,1.51),(14.55,1.24)):
        w.box(c,z,24.71,d,.36,limestone,.61)
    w.arch(c,4.86,12.27,8.75,limestone,.73)
    w.arch(c,5.13,11.07,8.08,shadow,.83)
    for j in range(-1,2):
        u = c+3.43*j
        w.panel(u,.15,3.13,3.69,warm("514645"),.79)
        sash(w,u,5.46,2.69,6.88-abs(j)*1.41,glass("475660"),limestone,.97)
    for side in (-1,1):
        u = c+side*9.02
        sash(w,u,5.54,2.18,4.79,glass("535b61"),limestone,.72)
        roundel(w,u,11.91,.84,shadow,limestone,.89,.21)
        w.panel(u,.2,2.36,3.73,warm("514645"),.78)
        m.light(*w.xy(u,3.16),4.49,7.46,"f7b773")
    marquee(w,c,3.68,12.97,4.11,1.97,bronze,amber,out=.76,bulbs=21)
    w.panel(c,4.12,12.39,.97,"fff1c5",4.93)
    w.box(c,14.91,8.38,1.81,.73,limestone,.32)
