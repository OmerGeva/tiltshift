"""Fairmont Austin · Austin, Texas."""
from math import cos, pi, sin
from art import (
    ashlar, brass, curtain, glass, lit_stone, metal, mirror, rectangle, turf, washed, water,
)
from architecture import arcade, facade, mechanical

PLACE = {'name': 'Fairmont Austin',
 'at': [-97.73821112, 30.262175],
 'angle': -17.57,
 'group': 'building',
 'order': 25,
 'view': [0, 6, 75, 17.376, 55, -10.43],
 'detail': 67,
 'replace': [[1.67, -2.41, 3, 3]],
 'anchor': [-12.61, 33, 180]}


def canopy(m,face,s,z,w,d,trim,soffit, *, posts=True):
    """A lit overhang with an edge beam and optional streetfront posts."""
    face.box(s,z,w,d,.31,trim,d/2,top=soffit)
    if posts:
        for side in (-1,1):
            u=s+(w/2-.27)*side
            x,y=face.xy(u,d-.28)
            m.column(x,y,-.54,.135,z+.54,trim,6)
            if m.detail:
                m.column(x,y,-.54,.21,1.56,trim,8)
    if m.detail:
        n=max(1,round(w/3))
        for j in range(n):
            u=s+w*((j+.5)/n-.5)
            x,y=face.xy(u,d*.57)
            m.light(x,y,z-.23,min(6,d*1.9),"ffbd76",True)


def roof_pool(m,x,y,z,w,d,deck,chairs=True):
    """Sun terrace around a contrasting tile coping and a recessed pool."""
    m.box(x,y,z,w+2.24,d+2.24,.24,deck,bottom=False)
    m.box(x,y,z+.24,w+.36,d+.36,.26,"eee9d6",top=water("57baca"),bottom=False)
    if not (m.detail and chairs):
        return
    n=max(2,round(max(w,d)/3))
    for i in range(n):
        q=(i+.5)/n-.5
        a,b=(x+q*w,y+d/2+2.58) if w>=d else (x+w/2+2.58,y+q*d)
        angle=.18 if w>=d else pi/2+.14
        m.box(a,b,z+.26,1.13,2.32,.4,"f1ebd6",angle)
        m.box(a-.81*sin(angle),b+.81*cos(angle),z+.65,1.1,.58,.18,"fef6d5",angle)


def terrace(m,x,y,z,width,depth,count,shade="729754"):
    """Low linear planter on a high setback."""
    m.box(x,y,z,width,depth,.71,"b8b1a3",top=turf(shade),bottom=False)
    for i in range(count):
        q=(i+.5)/count-.5
        px,py=(x+q*width,y) if width>depth else (x,y+q*depth)
        m.tree(px,py,z+.7,3.2+(i*7)%4*.53,"oak")


def build(m):
    graphite=metal("3a505a")
    pearl=metal("b5c6ce")
    blue=mirror("5991aa")
    pale=lit_stone("dfd4b9")
    limestone=ashlar("c5b397")
    golden=brass("d3a551")
    plan=[(-39,-43.8),(41.26,-43.8),(41.26,35.52),(-22.04,35.52),(-22.04,25),(-40,25)]
    arcade(m,plan,8.23,limestone,glass("385669"),bay=6.1)
    facade(m,plan,8.23,34.5,curtain("5e736f"),limestone,bay=6.95,pier=2.68,
           floors=5,belt=1.26,rail=pale,cap="d5c6b2",crown=pearl)
    collar=rectangle(26.39,-23,29.12,40.4)
    facade(m,collar,34.5,40.87,metal("a89e83"),pale,bay=4,pier=1.17,crown=pearl)
    mechanical(m,13,-36,40.92,21.85,10.34,2.34,graphite)
    canopy(m,m.wall((-40,21),(-40,-40)),19,6.94,25.64,6.36,golden,"b1b1a8")
    roof_pool(m,-15.85,-18.44,34.5,33.1,10.91,"cfbca5")
    terrace(m,-15,-36,34.5,42,3.29,9)
    # A slender diagonal corner at the north-west end leaves the arrival court open.
    shaft=[(-40.34,1.01),(40.72,1.01),(40.72,35.28),(-21.64,35.28),(-40.34,24.8)]
    facade(m,shaft,34.5,131.54,blue,pearl,bay=3.13,pier=.13,floors=29,
           belt=.42,rail=metal("547588"),crown=washed("cfe8ee"),cap="a6b6b8")
    for w in m.walls(shaft):
        for i in range(1,round(w.length/15.95)):
            u=i*w.length/round(w.length/15.95)
            w.box(u,34.5,.72,.74,97.1,pearl,.42)
        w.panel(w.length/2,123.66,w.length,.57,pearl,.15)
    upper=rectangle(.36,12.89,80.1,17.46)
    facade(m,upper,131.54,137.4,glass("739cac"),pearl,bay=3.1,pier=.27,crown=washed("bccfd0"))
    mechanical(m,5,19.1,137.51,22.13,9.48,2.24,graphite)
    m.box(-12.6,32.8,131.54,4.28,4.27,5.86,pearl,bottom=False)
    for z,h,r,top in [(137.4,18.1,1.46,1.03),(155.5,13.5,1.03,.67),(169,11,.67,.19)]:
        m.column(-12.6,32.8,z,r,h,washed("ffcc76"),10,top)
        if m.detail:
            m.column(-12.6,32.8,z,r+.18,.5,golden,12)
    for i in (-1,1):
        m.light(i*38,2,134.32,12,"92cdff")
    m.light(-12.6,32.8,180,3.77,"ff7558",True)
