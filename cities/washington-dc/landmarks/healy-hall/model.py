"""Georgetown’s Healy Hall with four-sided clock and slate spire."""
from math import pi
from art import rectangle, circle, ashlar, warm, washed, brass, shingle
from architecture import bays, steps
from details import roundel, hip, sash

PLACE = dict(
    name='Georgetown University · Healy Hall',
    at=[-77.07283795, 38.90728067],
    angle=-2.24,
    group='landmark',
    order=53,
    detail=62,
    replace=[[5.29, -1.11, 4, 4]],
    view=[0.41, 0.88, 23.82, 18.317, 50, -66.76],
)


rock = ashlar("837d78")
lime = washed("d0bc9b")
slate = shingle("45505a")
gold = brass("cba157")
pane = warm("3b4046")


def turret(m,x,y,z,r,rise):
    m.column(x,y,z,r,rise*.39,rock,8,phase=pi/8)
    m.column(x,y,z+rise*.39,r*1.1,.56,lime,8)
    m.column(x,y,z+rise*.39+.56,r*1.1,rise*.61,slate,8,.08)
    if m.detail:
        m.column(x,y,z+rise+.56,.12,1.26,gold,5,.05)
        for wall in m.walls(circle(x,y,r,8,pi/8)):
            wall.arch(wall.length/2,z+rise*.09,r*.37,rise*.25,pane,.06,6)


def clock(m):
    x,y = 14.36,1.42
    plan = rectangle(x,y,10.81,11.03)
    m.prism(plan,-3.24,38.44,rock)
    for i,w in enumerate(m.walls(plan)):
        c = w.length/2
        for z in (7.61,21.67,29.1,37.95):
            w.box(c,z,w.length+.76,.75,.55,lime,.14)
        for k in (-1,0,1):
            w.arch(c+2.67*k,22.95,1.67,5.14,pane,.081,6)
            if m.detail:
                sash(w,c+2.67*k,10.04,1.48,7.54,pane,lime)
        if m.detail:
            w.clock(c,33.57,3.04,.26,ink="372e2b")
        else:
            roundel(w,c,33.57,3.02,"faf0d0","383032",.22,.28,12)
    for u,v in plan:
        m.column(u,v,.02,.71,37.18,lime,6)
        turret(m,u,v,36.91,.93,5.37)
    m.prism(rectangle(x,y,11.07,11.07),38.44,41.09,slate,roof=rectangle(x,y,7.61,7.61))
    m.column(x,y,41.09,4.89,13.31,slate,8,.09,phase=pi/8)
    m.column(x,y,54.4,.16,2.31,gold,6,.05)
    east = m.walls(plan)[1]
    for k,tint in enumerate([lime,"635347",rock,pane]):
        east.arch(5.51,1.65,7.91-.84*k,7.28-.42*k,tint,.11+k*.085)
    steps(east,5.51,1.67,8.15,4.34,2.31,lime,base=-3.03,rails=.39)
    m.light(22.52,y,4.2,9.74,"ffca87")


def build(m):
    ranges = [(9.56,0,14.77,64.09,19.53),(6.42,35.61,27.66,24.05,22.18),
              (12.07,-34.21,21.51,21.8,22.47),(-10.12,-30.46,25.74,15.27,17.29)]
    for x,y,w,d,h in ranges:
        bays(m,(x,y,w,d),2.33,h,rock,lime,[pane,"3c3938",pane,"443d3a"],floors=4,
             bay=3.45,arch=True,piers=True,base=-4.06,cap=slate)
        hip(m,x,y,h,w+.46,d+.51,8.07,slate,ridge=max(w,d)-4)
        if m.detail:
            for i,wall in enumerate(m.walls(rectangle(x,y,w,d))):
                if (d>w)!=(i%2==1):
                    continue
                count = round(wall.length/5.44)
                for j in range(count):
                    c = (j+.5)*wall.length/count
                    wall.box(c,h,2.16,3.15,2.53,rock,-1.53)
                    wall.arch(c,h+.33,1.38,2.05,pane,.18)
                    a,b = wall.pt(c-1.28,h+2.53,.16),wall.pt(c+1.28,h+2.53,.16)
                    m.tri(a,b,wall.pt(c,h+4.18,.18),lime)
    for x,y in [(19.59,44.54),(19.25,27.14),(20.33,-43.13),(20.36,-24.35),(-8.49,42.69)]:
        m.column(x,y,-4.02,2.68,24.73,rock,10)
        turret(m,x,y,20.71,2.78,17.71 if y<0 else 13.38)
    clock(m)
