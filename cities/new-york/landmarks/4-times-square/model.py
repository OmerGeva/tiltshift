"""Curving corner screens and a tall lattice broadcast mast."""
from art import curtain, display, metal, rectangle, scale, warm, washed
from architecture import arcade, facade, mechanical

PLACE = dict(name="4 Times Square", at=[-73.9857691, 40.75601549], angle=-28.617,
             group="tower", order=88, detail=84, view=[9, -2, 158, 16.55, 54.0, 142],
             anchor=[9, -2, 340.7], replace=[[2.59, 1.76, 9, 9]])

SITE = [(37.8, 30.4), (-29.8, 30.4), (-35.1, 27.9), (-37.4, 24.1), (-37.6, 19.7), (-26.5, -20.2),
        (-23.2, -26.0), (-14.8, -30.1), (7.8, -30.4), (7.8, -28.0), (37.0, -28.3)]


def build(m):
    steel = metal("a0adb4")
    arcade(m,SITE,8.4,steel,warm("516985"))
    facade(m,SITE,8.4,39.4,curtain("476276"),steel,bay=4,floors=7)
    plan = [(-20,-7),(-15,-25),(34,-25),(34,21),(13,21),(-14,25),(-20,16)]
    facade(m,plan,39.4,116.3,curtain("658a9d"),steel,bay=4.2,floors=19)
    upper = rectangle(9.4,-2.1,49.2,44.2)
    facade(m,upper,116.3,197.5,curtain("587887"),"d6caba",floors=20,bay=4.4,pier=.76)
    facade(m,scale(upper,.97,9.4,-2.1),197.5,215.2,metal("707f84"),steel,bay=3,floors=4)
    for j,w in enumerate(m.walls(SITE)):
        if w.a[0]<-17:
            for k,swatch in enumerate(["4a8caa","5a71ac","e88873"]):
                w.panel(w.length/2,8.8+9.8*k,w.length-.2,9.1,display(swatch),.32)
    mechanical(m,9,-2,215.2,18.8,19.1,10,steel,vents=0)
    for j in range(12):
        a,b = 225.2+8*j,233.2+8*j
        lo,hi = rectangle(9,-2,12-j*.79,12-j*.79),rectangle(9,-2,12-(j+1)*.79,12-(j+1)*.79)
        for k,p in enumerate(lo):
            m.beam((*p,a),(*hi[k],b),.36,steel,5)
            if m.detail or j%2==0:
                m.beam((*p,a),(*hi[(k+1)%4],b),.21,steel,4)
        m.edge(hi,b,.23,washed("f5b289") if j%3==0 else steel,4)
    m.column(9,-2,320,.82,20.7,steel,8,.26)
    m.light(9,-2,340.7,4,"fa775c",True)
