"""The Bowie · Austin, Texas."""
from math import cos, pi, sin
from art import (
    brick, curtain, glass, lit_stone, metal, mirror, pavers, rectangle, turf, warm, water,
    window,
)
from architecture import arcade, facade, mechanical

PLACE = {'name': 'The Bowie',
 'at': [-97.75293483, 30.26915764],
 'angle': -25.08,
 'group': 'building',
 'order': 97,
 'view': [-2.81, -4.51, 53.79, 17.825, 51, 176.08],
 'detail': 67,
 'replace': [[-4.9, -1.98, 3, 3]],
 'anchor': [-14.9, -9, 131.14]}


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


def balconies(m,wall,s,z,top,width,n,deck,rail,deep=1.82):
    """A repeated stack of projected residential slab edges and glazed rails."""
    rise=(top-z)/n
    for j in range(n):
        low=z+j*rise
        if m.detail:
            wall.box(s,low,width,deep,.24,deck,deep/2-.02)
            wall.panel(s,low+.24,width-.14,1.08,rail,deep-.12)
            wall.panel(s,low+1.24,width,.13,deck,deep-.045)
        elif not j%2:
            wall.panel(s,low,width,.42,deck,deep-.17)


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
    brickwork=brick("9c634c")
    pale=lit_stone("e6dfd0")
    steel=metal("4e5c63")
    silver=metal("99a8a8")
    stone="ccc5b6"
    view=curtain("54849b")
    rail=glass("6895a7")
    podium=[(-34.76,-24.76),(34.49,-22.31),(31.58,-19.15),(34.75,-14.45),
            (20.24,10.43),(12.42,10.43),(2.46,24.37),(-34.76,24.37)]
    arcade(m,podium,6.61,brickwork,window("564c42"),bay=5.39,base=-4.83,
           sill=1.28,margin=.22)
    canopy(m,m.walls(podium)[7],22.06,5.62,19.61,3.37,steel,"a76f4a",posts=False)
    facade(m,podium,6.61,26.93,glass("626363"),silver,bay=1.32,pier=.67,floors=7,belt=.61,
           rail="656868",crown=pale,cap=pavers("c6b7a4"))
    for j,w in enumerate(m.walls(podium)):
        if j in (0,3,6,7):
            count=max(1,round(w.length/7.49))
            for k in range(count):
                w.box(w.length*(k+.5)/count,6.41,.54,.94,20.82,brickwork,.34)
    # Office levels span the angled east end of the podium.
    low=[(-34.51,-24.22),(34.42,-22.14),(17.41,10.41),(-12.42,10.41),(-12.42,14.07),(-34.51,14.07)]
    facade(m,low,26.93,36.72,mirror("54758c"),steel,bay=3.14,pier=.31,
           floors=2,belt=.74,crown=pale,cap=pavers("c7b7a1"))
    terrace(m,-16.83,20.47,26.93,27.53,3.24,5)
    terrace(m,5.31,7.88,36.72,20.22,2.78,4)
    for i in range(6):
        m.box(-8.63+i*4.61,2.85,36.72,.22,.29,3.17,steel)
    m.box(2.89,3.92,39.89,24.61,3.23,.36,pale)
    # Glass residential bar, with the clay-coloured north wing ending at floor 31.
    wing=rectangle(-23.06,5.63,21.63,17.29)
    facade(m,wing,36.72,104.47,brickwork,stone,bay=4.47,pier=.34,floors=20,
           belt=.57,rail=stone,crown=pale,cap=pavers("c8b4a1"))
    for j,w in enumerate(m.walls(wing)[1:]):
        count=round(w.length/4.49)
        for i in range(20):
            def pane(k):
                value=(k*7+i*11+j*3+i*k)%19
                return warm("4d5961") if value<6 else glass("4d5961")
            w.row(count,37.21+i*3.386,2.31,w.length/count*.73,pane)
    terrace(m,-22.84,11.31,104.47,16.43,2.21,3)
    if m.detail:
        for x in (-29,-21,-15):
            m.column(x,4.21,104.47,.074,2.52,steel,6)
            m.column(x,4.21,106.99,1.72,.56,pale,9,upper=.12)
    shaft=[(-33.63,-22.8),(31.83,-20.64),(22.22,-3.03),(-33.63,-3.03)]
    facade(m,shaft,36.72,121.32,view,silver,bay=2.92,pier=.18,floors=25,
           belt=.49,rail=pale,crown=pale,cap=pavers("bcae9c"))
    for j,w in enumerate(m.walls(shaft)):
        if j in (0,2):
            for f in ((.12,.47,.83) if j==0 else (.15,.48)):
                balconies(m,w,f*w.length,36.72,121.32,10.11,25,pale,rail,1.67)
            for f in (.295,.674):
                w.box(f*w.length,36.72,1.16,.79,84.89,stone,.34)
        else:
            balconies(m,w,w.length*.51,36.72,121.32,10.32,25,pale,rail,1.71)
            w.panel(2.46,36.72,4.73,84.18,brickwork,.11)
    roof_pool(m,-4.23,-18.44,121.32,17.43,4.27,"d6c4ad",chairs=False)
    m.light(-4.23,-18.44,124.82,9.17,"6bdeeb")
    mechanical(m,-27.83,-8.73,121.32,10.82,9.53,5.84,steel)
    mechanical(m,-14.73,-8.81,121.32,12.08,9.83,10.31,stone)
    mechanical(m,14.41,-11.96,121.32,14.13,15.77,3.34,silver)
    m.box(26.83,-18.49,121.32,5.01,3.82,7.55,glass("477489"),top=pale)
