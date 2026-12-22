"""North Washington Street. Twin trellises, planted islands, V piers and
a public overlook. Civic street survey and completion photos from Benesch and Rosales+.
"""
from math import sin, cos, pi
from art import glow, lit, metal, washed, floodlit
from bridges import Deck, girder
from harbor import fender

PLACE=dict(name="Bill Russell Bridge",group="bridge",order=34,
           at=[-71.05981440,42.36875903],angle=27.349,anchor=[0,15,18],
           view=[0,16,14.6,18.62,67,-86],frame=680,detail=224,
           pierCut=[[-13,11,100,63]],clear=[[0,9,40,371],[26,31,5,6]],
           roadCut=[[0,9,39.81,371]])
STAIR="d7cdbc"
BASE="bcbfc0"
ROAD="6e7886"
EDGE="f1ebde"
RIB="f0f3f0"
BLUE=floodlit("b7c6ff")
ALUMINUM=metal("939ca7")
RAIL=metal("748493")
PURPLE=glow("ad9aff")
STEEL="606879"
def height(y):
    # The road rises gently from the Boston abutment and falls back to
    # meet the divided approach north of the river.
    if y< -84:return 9.58+(y+84)*.071
    if y>135:return 9.83-(y-135)*.114
    return 9.58+(y+84)*(.25/219)+2.213*(1-((y-25.5)/109.5)**2)


def trellis(m,d,s):
    def p(t):
        a=sin(t*pi)
        y=-18+t*66
        h=1.79+a*6.62
        return (s*9.62,y,height(y)+h)
    def tip(t):
        x,y,z=p(t)
        u=sin(t*pi)
        return x+s*(.44+u*8.43),y+(t-.5)*3.2,z+u*1.73
    n=39 if m.detail else 23
    for j in range(n+1):
        t=j/n
        a=p(t)
        b=tip(t)
        x,y,z=a
        h=height(y)
        arc=sin(t*pi)
        end=(x-s*(.13+.94*arc),y,z+arc*3.05)
        girder(m,(x,y,h+.25),end,.255,.29,RIB)
        girder(m,a,b,.189,.34,BLUE)
        if j:
            q=(j-1)/n
            girder(m,p(q),a,.37,.43,RIB)
            m.beam(tip(q),b,.104,ALUMINUM,5)
            if m.detail:
                m.beam((p(q)[0]+s*.14,p(q)[1],p(q)[2]-.23),(x+s*.14,y,z-.23),.071,PURPLE,4)
        if not m.detail:continue
        m.beam(end,b,.041,ALUMINUM,4)
        m.box(x+s*.22,y,z-.26,.48,.47,.42,lit("98b5ff"))
        m.box(x,y,h+.16,.47,.52,.72,EDGE)
        if not j%3:
            m.light(x+s*.86,y,z-.61,7.41,"7f84ff",True)
            m.light(x+s*.41,y,h+2.27,6.34,"ef74ff")
    for i in range(4):
        y=-1.98+11.35*i
        x=s*17.22
        h=height(y)
        m.box(x,y,h+.278,.84,5.86,.48,"ded7cb",top="ca905c")
        m.box(x+s*.44,y,h+.42,.13,5.86,.69,"936345")


def shore(m,d,s):
    y0=-176
    def edge(y):
        return 15.94+3.41*max(0,1-((y-15.6)/34.7)**2)
    def face(y,z,shift=0):
        return d.point((edge(y)-shift)*s,y,z)
    for y in [*range(-160,-24,16),*range(-24,53,4),*range(68,197,16)]:
        a,b=y0,min(194,y)
        y0=y
        x=face(a,.27)
        u=face(b,.27)
        m.quad(d.point(11.94*s,a,.27),x,u,d.point(11.94*s,b,.27),STAIR)
        m.quad(x,u,face(b,-1.71),face(a,-1.71),"a6adaf")
        m.quad(face(a,-1.71),face(b,-1.71),d.point(11.91*s,b,-1.71),d.point(11.91*s,a,-1.71),STEEL)
        girder(m,face(a,.16),face(b,.16),.25,.36,EDGE)
        m.beam(face(a,1.45,.12),face(b,1.45,.12),.079,RAIL,5)
        if m.detail:
            girder(m,face(a,.9,.113),face(b,.9,.113),.071,.72,RAIL)
            for j in range(round((b-a)/2)):
                v=a+2*j
                m.column(*face(v,.17,.16),.065,1.33,RAIL,5)
        d.slab(10.98*s,a,b,2.43,.238,.32,"8b8688","897e78")
        d.line(11.91*s,a,b,.081,"e6e1cf",.281)
        d.slab(9.29*s,a,b,.96,.43,.55,EDGE)
        d.slab(9.29*s,a,b,.71,.47,.09,"91aa66")
        if m.detail and (a< -33 or a>56):
            for j in range(6):
                v=a+1+j*2.53
                m.ellipsoid(*d.point(s*9.33,v,.53),.334,1.31,.33,("96aa5f","95b471","a9b960")[j%3],7,3)
    trellis(m,d,s)
    for y in (-157,-124,-91,-60,-32,62,92,124,154,181):
        x=s*9.49
        z=height(y)
        m.column(x,y,z,.113,10.64,ALUMINUM,6,.081)
        m.beam((x-s*3.16,y,z+8.33),(x+s*2.54,y,z+8.33),.09,ALUMINUM)
        m.box(x-s*2.81,y,z+8.27,.89,.23,.17,lit("ffda86"))
        m.box(x+s*2.31,y,z+8.27,.65,.25,.18,lit("fff7d4"))
        m.light(x-s*2.81,y,z+8.3,14.27,"ffc778",True)


def build(m):
    d=Deck(m,height)
    knots=[-176,-160,-144,-128,-112,-96,-80,-64,-48,-32,-16,0,16,32,48,64,80,96,112,128,144,160,176,194]
    for a,b in zip(knots,knots[1:]):
        d.slab(0,a,b,24.12,-.11,1.66,STEEL)
        d.slab(0,a,b,18.91,0,.46,BASE,ROAD)
        d.line(-7.14,a,b,3.08,"ad756e",.071)
        d.line(-1.63,a,b,.174,"fddc67",.076)
        d.line(-1.91,a,b,.134,"fddc67",.076)
        if m.detail:d.highway(0,a,b,17.08,5,.081)
    for s in (-1,1):shore(m,d,s)
    for y in (-126,-80,-21.0,51.0,105.4,157):
        h=height(y)
        m.box(0,y,-2.34,28.71,4.38,4.11,BASE)
        for s in (-1,1):
            for x in (-10,-3.54,3.54,10):
                girder(m,(x,y,.63),(x,y+s*9.38,height(y+s*9.38)-1.73),3.88,1.61,BASE)
                if m.detail:girder(m,(x,y,1.78),(x,y+s*7.93,height(y+s*7.93)-1.49),.6,1.2,"f0e5d2")
            m.box(0,y+s*9.28,height(y+s*9.28)-2.23,26.71,1.48,.64,"898f98")
            m.light(s*14.22,y,h-2.74,9.87,"8d8fff")
    for s,y in ((-1,-21.0),(1,51.0)):
        fender(m,(-23,y-s*4.77),(23,y-s*4.77),2.62,1.68)
        for i in (-1,1):
            fender(m,(23*i,y-s*4.77),(29*i,y+s*2),2.62,1.68)
            m.light(29*i,y+s*2,3.11,4.7,"5dda96" if s==1 else "ff6a47",True)
