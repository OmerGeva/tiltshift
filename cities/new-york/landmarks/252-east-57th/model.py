"""Inverted bays tighten into the northern corners of a blue glass tower."""
from math import hypot, pi, sin
from art import along, curtain, edges, metal, rectangle, warm
from architecture import arcade, facade, fins, mechanical, ribbon

PLACE = dict(name="252 East 57th Street", at=[-73.96587779, 40.75909036], angle=-28.832,
             group="tower", order=170, detail=66, view=[0, 0, 115.2, 17.1, 48.0, -52],
             anchor=[0, 0, 213.4], replace=[[0.0, 0.0, 9, 9]])

SITE = [(-17.1, 30.7), (-17.1, -30.6), (17.1, -30.7), (17.1, 30.6)]


def profile(t):
    points = []
    for a,b in edges(rectangle(0,0,32.5,55)):
        length = hypot(b[0]-a[0],b[1]-a[1])
        nx,ny = (a[1]-b[1])/length,(b[0]-a[0])/length
        depth = 1+3.8*(t if nx>0 or ny<0 else 1-t)
        for u in (0,.21,.3,.39,.48,.57,.66,.75,.84):
            x,y = along(a,b,u)
            d = depth*sin(pi*(u-.21)/.63)**2 if .21<u<.84 else 0
            points.append((x+nx*d,y+ny*d))
    return points


def build(m):
    pale, zinc = metal("c7d4dc"), metal("8599ad")
    arcade(m,SITE,7.7,"aaa7a1",warm("5c6772"),bay=6)
    facade(m,SITE,7.7,23.4,curtain("5e7682"),zinc,bay=2.7,floors=4,belt=.86)
    lo,hi = profile(0),profile(1)
    m.prism(lo,23.4,209.2,curtain("5e829a"),"8c9ca7",roof=hi)
    if m.detail:
        fins(m,lo,hi,23.4,209.2,zinc,.09)
    ribbon(m,lo,hi,23.4,208.4,29,pale,.42,far=5)
    for j in (1,2,3):
        a,b = lo[9*j:(9*j)+2]
        c,d = hi[9*j:(9*j)+2]
        for k in range(26,58,1 if m.detail else 3):
            z = 23.4+185*k/58
            w = m.wall(along(a,c,k/58),along(b,d,k/58))
            w.box(w.length/2,z,w.length,1,.28,pale,.41)
    mechanical(m,-1,2,209.2,12,26,4.2,"8594a3",vents=3)
