"""One Dalton. A bowed glass triangle below, folded bays above.
The Boston survey gives the outline and cap heights. Pei Cobb Freed's
section, hotel plan and residential wall study inform the bays.
https://pcfarchitects.com/projects/four-seasons-hotel-private-residences-one-dalton/
"""
from math import tau,cos,sin
from art import metal, curved_glass, glass, lit, curtain, along, scale, ashlar
from details import planter

PLACE=dict(name="One Dalton",at=[-71.08395168,42.34571372],angle=-41.12,
           group="tower",order=16,view=[0,0,104,16.8,60,45],detail=53,
           replace=[[0,0,21,21]],frame=488)
GLASS=curved_glass("295686")
BLUES=curtain("497ca4")
HOTEL=curved_glass("437493")
STONE=ashlar("d0c1ac")
SILVER=metal("b3c6d0")
FLASH=metal("d7dfe8")
EDGE="4b627d"
DARK="21364e"
FOLD=84.45
CROWN=226.75


def polar(x,y,third):
    a=tau*third/3
    return (x*cos(a)-y*sin(a)+.63,x*sin(a)+y*cos(a)+.14)


def bow(m,rise,depth,n):
    # Each of the three walls is slightly convex, with a much tighter
    # (roughly 3 m) curve at the corner.
    side=[]
    for i in range(n+1):
        f=i/n
        side.append((rise-depth*(2*f-1)**2,41.04*(f-.5)))
    arc=[]
    end=polar(*side[0],1)
    end=(end[0]-.63,end[1]-.14)
    a=side[-1]
    b=(a[0]-1.14,a[1]+3.01)
    for i in range(1,6 if m.detail else 3):
        f=i/(6 if m.detail else 3)
        arc.append(along(along(a,b,f),along(b,end,f),f))
    return [polar(*p,j) for j in range(3) for p in (side+arc)]


def base(m):
    outline=[(-29.58,-2.74),(-28.9,-4.96),(-26.5,-6.39),(10.94,-25.51),(13.53,-25.88),
             (15.94,-24.83),(17.64,-22.26),(17.76,21.26),(16.77,24.79),(14.16,26.48),
             (11.88,26.74),(10.31,26.4),(-27.03,3.85),(-29.09,1.55),(-29.6,-.41)]
    m.prism(outline,6.85,21.5,HOTEL,cap="7c8794")
    m.prism(scale(outline,.911),-1,6.89,curved_glass("254860"))
    m.prism(outline,6.31,6.94,EDGE,bottom=True)
    for z,h in ((6.81,.42),(12.76,.46),(17.08,1.21),(21.02,.72)):
        m.prism(scale(outline,1.014),z,z+h,STONE,cap="8193a2")
    for i,w in enumerate(m.walls(outline)):
        if w.length<32:continue
        for j in range(3):
            s=w.length*(.14+.36*j)
            w.box(s,.05,1.09,1.57,6.58,STONE,-1.88)
            if m.detail:m.light(*w.xy(s,-.81),5.39,9.33,"ffdc94")
        if m.detail:
            for j in range(30):
                s=w.length*(j+.5)/30
                w.panel(s,7.24,.143,13.8,SILVER,.16)
                w.panel(s,17.63,.63,3.38,DARK,.083)
            if i in (2,6):
                w.box(.49*w.length,4.78,16.6,5.28,.46,EDGE,.02)
                w.box(.49*w.length,4.62,16.63,5.28,.16,lit("fff3c9"),.02)
                for j in (-1,1):planter(m,*w.xy(w.length*.49+j*7.98,1.21),.24,.77,"8d837e")


def build(m):
    base(m)
    n=8
    ring=bow(m,16.59,3.28,n)
    m.prism(ring,21.64,FOLD,HOTEL,cap=EDGE)
    m.prism(ring,FOLD,CROWN,GLASS,cap=SILVER)
    m.prism(scale(ring,.943),CROWN,CROWN+.066,"677b8a")
    m.edge(ring,CROWN,.175,FLASH)
    for i,w in enumerate(m.walls(ring)):
        slot=i%(len(ring)//3)
        if slot>=n:continue
        # An opaque return between the folded residential bays.
        tip=w.xy(w.length,.68)
        m.quad((*w.a,FOLD),(*tip,FOLD),(*tip,CROWN),(*w.a,CROWN),BLUES)
        m.quad((*tip,FOLD),(*w.b,FOLD),(*w.b,CROWN),(*tip,CROWN),EDGE)
        m.beam((*tip,FOLD),(*tip,CROWN),.164,SILVER,5)
        m.tri((*w.a,CROWN),(*tip,CROWN),(*w.b,CROWN),FLASH)
        if slot==n-2:
            reveal=m.wall(w.a,tip)
            for j in range(12):
                z=171.92+j*3.79
                reveal.panel(reveal.length/2,z,reveal.length-.46,3.26,DARK,.07)
                if m.detail:
                    reveal.panel(reveal.length/2,z,reveal.length-.53,1.29,glass("4f7187"),.14)
                    reveal.box(reveal.length/2,z+1.2,reveal.length-.54,.12,.096,FLASH,.21)
        if m.detail:
            w.panel(w.length*.5,21.72,.082,62.7,EDGE,.089)
            m.beam((*w.a,21.81),(*w.a,FOLD),.084,EDGE,5)
    if m.detail:
        for z in (FOLD,141.36,216.44):
            m.edge(ring,z,.16,EDGE,5)
        m.box(1.62,.54,226.74,7.62,21.04,1.2,"96a5ac")
        m.box(-7.21,5.89,226.81,3.61,11.66,.78,"879598",-.59)
        for y in (-5,0,5):m.column(3.37,y,227.92,1.7,.49,"576876",12)
    for j in range(3):
        x,y=polar(11.06,18.21,j)
        m.column(x,y,CROWN,.26,.89,lit("ff654f"),8)
        m.light(x,y,CROWN+.873,4.55,"ff6053",True)
