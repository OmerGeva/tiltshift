"""Staggered stone and glass slabs with a low western pavilion on Federal Plaza."""
from art import ashlar, curtain, glass, metal, rectangle, scale, warm
from architecture import arcade, facade, mechanical

PLACE = dict(name="Jacob K. Javits Federal Building", at=[-74.00429074, 40.71551964], angle=-32.872,
             group="tower", order=130, detail=84, view=[4, 0, 96.6, 17.11, 54.0, -45],
             anchor=[4, 0, 178.9], replace=[[5.75, -0.05, 9, 9]])

SITE = [(-26.7, 37.5), (-33.6, 37.5), (-33.7, 8.1), (-38.5, 8.1), (-38.5, -7.7), (-33.6, -7.8),
        (-33.7, -38.3), (-27.0, -38.3), (-26.8, -8.4), (-20.0, -8.4), (-20.0, -36.7), (6.1, -36.7),
        (6.1, -46.0), (38.5, -46.0), (38.5, 46.0), (6.6, 46.0), (6.6, 36.7), (-20.0, 36.7), (-20.0,
        7.4), (-26.8, 7.4)]


STONE = ashlar("d2cbc1")
ALLOY = metal("adaeaa")


def slab(m,plan,top,levels):
    m.prism(scale(plan,.95,plan[0][0]+(plan[1][0]-plan[0][0])/2,0),
            -3.5,7.3,glass("435056"))
    m.prism(plan,7.3,top,curtain("657583"),"a5a199",bottom=True)
    for w in m.walls(plan):
        count = round(w.length/3.17)
        for j in range(count+1):
            u = .37+j*(w.length-.74)/count
            w.panel(u,7.3,.72,top-7.3,STONE,.26)
            if j%2==0:
                w.box(u,-3.5,.79,.79,10.8,ALLOY,-.21)
        if m.detail:
            for i in range(levels):
                w.panel(w.length/2,7.3+i*(top-7.3)/levels,w.length,1,STONE,.15)
        for z in (top-4,top-9.3):
            w.panel(w.length/2,z,w.length,1.5,STONE,.32)


def build(m):
    arcade(m,SITE,5.9,ALLOY,warm("435657"),bay=6.3,margin=.1)
    facade(m,rectangle(-30.3,0,6.4,75.4),5.9,9.9,curtain("637985"),ALLOY,bay=3.6)
    slab(m,rectangle(22.4,0,31.9,91.5),164.2,38)
    slab(m,rectangle(-.49,0,38.9,72.9),177.6,41)
    for x,y,d in [(-8,0,55),(8,-17,16),(6,14,22)]:
        mechanical(m,x,y,177.6,9,d,.92,"939492",vents=1)
