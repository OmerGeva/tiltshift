"""JW Marriott Austin · Austin, Texas."""
from math import cos, pi, sin
from art import (
    ashlar, curtain, glass, lit_stone, metal, mirror, pavers, rectangle, turf, washed,
    water, window,
)
from architecture import arcade, facade, mechanical

PLACE = {'name': 'JW Marriott Austin',
 'at': [-97.74334404, 30.26457173],
 'angle': -17.88,
 'group': 'building',
 'order': 90,
 'view': [13, 0, 46.21, 17.607, 38, 60.88],
 'detail': 67,
 'replace': [[3.24, -5.61, 3, 3]],
 'anchor': [39, 1, 124.51]}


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
    wall=ashlar("d8c3a6")
    sandstone=lit_stone("e8d1b3")
    copper=metal("ae6548")
    wood="8a6042"
    steel=metal("515960")
    glazing=curtain("4c768e")
    frame=metal("a2bbc4")
    lobby=[(-49.61,-42.77),(26.78,-42.77),(26.78,-37.51),(51.18,-37.51),
           (51.18,40.22),(42.48,40.22),(42.48,44.97),(3.61,44.97),
           (3.61,20.74),(-49.61,20.74)]
    arcade(m,lobby,8.04,wall,window("475963"),bay=6.81,margin=.18,depth=.46)
    for i,alongwall in [(0,19.52),(9,42.9)]:
        f=m.walls(lobby)[i]
        canopy(m,f,alongwall,4.84,37.31,3.57,copper,"a08367",posts=False)
        if m.detail:
            for j in range(17):
                f.box(alongwall+2.21*(j-8),5.06,.21,4.22,.26,wood,2.09)
    # Lower suspended ballroom levels under the west-side pool.
    lower=rectangle(-11.36,-12.11,79.39,66.82)
    facade(m,lower,8.04,27.42,wall,copper,bay=7.19,pier=1.14,floors=3,
           belt=.64,rail=sandstone,crown=sandstone,cap=pavers("d7c2a7"))
    for i,w in enumerate(m.walls(lower)):
        if i==1:
            continue
        count=round(w.length/7.18)
        for k in range(count):
            x=w.length*(k+.5)/count
            w.panel(x,9.22,w.length/count-1.72,4.82,glazing,.15)
            w.panel(x,15.31,w.length/count-1.72,3.77,glazing,.15)
        w.box(w.length*.5,25.16,w.length+.36,.64,1.17,copper,.28)
    m.box(-4.64,-8.86,27.42,66.48,50.86,5.93,"c6b499",top="c4b9a6")
    mechanical(m,-22.47,-10.41,33.35,16.87,18.64,2.19,steel)
    mechanical(m,9.42,2.81,33.35,19.87,11.76,2.68,frame)
    roof_pool(m,-45.03,-9.41,27.42,6.63,28.32,"ddd3be")
    terrace(m,-44.8,17.91,27.42,10.12,3,2)
    terrace(m,-32.14,-42.27,27.42,22.31,2.28,5)
    m.light(-45.03,-9.41,28.73,14.6,"7cdeec")
    # One hotel wing returns along the north. Its east end joins the taller room slab.
    north=rectangle(16.52,33.17,25.72,23.78)
    facade(m,north,8.04,79.93,glazing,frame,bay=3.67,pier=.24,floors=19,
           belt=.44,rail=steel,crown=copper,cap="b2b2a7")
    for k,f in enumerate(m.walls(north)):
        if k==1:
            continue
        f.panel(2.19,8.14,4.1,71.84,copper,.28)
        f.box(f.length-1.26,8.11,2.53,.51,72.34,copper,.33)
    m.box(39.75,-1.91,8.04,22.81,72.56,19.38,wall)
    m.box(35.93,39.59,8.04,13.39,10.73,19.38,wall)
    m.box(45.95,37.25,8.04,8.56,5.81,19.38,wall)
    m.box(40.44,-38.29,8.04,21.96,3.19,19.38,glass("38566b"))
    for j in range(4):
        x=32.16+j*5.54
        for s in (-1,1):
            m.beam((x,-37.61,7.91),(x+s*2.69,-43.23,27.43),.61,sandstone,5)
    east=rectangle(40.47,-2.19,21.92,82.24)
    facade(m,east,27.42,114.19,mirror("48758e"),frame,bay=3.44,pier=.23,
           floors=26,belt=.54,rail="718794",crown=copper,cap="b1b3ae")
    for k,w in enumerate(m.walls(east)):
        for s in (-1,1):
            width=3.19 if k%2 else 2.66
            w.box(w.length/2+s*(w.length-width)/2,27.42,width,.51,87.26,copper,.28)
        if k%2:
            w.panel(40.96,27.42,5.97,86.71,copper,.29)
            if m.detail:
                for j in range(13):
                    w.panel(40.96,27.68+j*6.64,5.97,.18,wood,.356)
        else:
            w.box(10.92,27.42,.72,1.12,86.93,sandstone,.48)
    top=rectangle(40.14,.28,20.98,70.08)
    facade(m,top,114.19,124.42,glass("42637c"),steel,bay=2.84,pier=.21,
           floors=3,belt=.42,rail=frame,crown=copper,cap="9eacac")
    for w in m.walls(top):
        w.box(1.82,114.19,3.52,.54,10.32,copper,.29)
        w.panel(w.length/2,123.93,w.length,.19,washed("f2c89e"),.59)
    if m.detail:
        for j in range(6):
            m.column(40.22,(j-2.5)*9.68,124.42,2.65,.21,steel,12)
