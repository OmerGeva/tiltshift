"""A straight base gradually opens into four bowed lobes beside The Shed.
NYC BIN 1089411 covers both buildings, so each has its own model.
"""
from math import pi,cos,sin
from art import rectangle, curved_glass, glass, curtain, metal, along, edges, glow, washed, warm, lit
from architecture import section, ribbon
from skyline import SILVER, CHARCOAL, GLINT, tower

PLACE=dict(name="15 Hudson Yards",at=[-74.00322062,40.75352286],angle=-29,order=52,group="tower",
           view=[0,0,159,16.73,61,109],frame=370,
           replace=[[46,0,111,48]],clear=[[0,0,28.5,45.1]],detail=49)
BLUE=curved_glass("2f739a")
SILK=glass("467b93")
ALLOY=metal("779aaa")
SHADOW=glass("294f6a")
LUX=warm("617f85")


def rings(n):
    def arc(a,b,c,d):
        out=[]
        for i in range(n):
            t=i/n;u=1-t
            out.append(tuple(a[j]*u**3+3*b[j]*t*u*u+3*c[j]*u*t*t+d[j]*t**3 for j in (0,1)))
        return out
    curve=arc((10.78,0),(16.52,14.12),(13.98,20.14),(7,22.04))
    curve+=arc((7,22.04),(4.47,22.7),(1.62,21.77),(0,19.97))
    curve+=[(0,19.97)]
    pos=curve+[(-x,y) for x,y in curve[-2::-1]]
    line=[(14,0)]+[(14,23.36*i/(n-1)) for i in range(1,n)]
    line+=[(14-14*(i+1)/(n+1),23.36) for i in range(n+1)]
    base=line+[(-x,y) for x,y in line[-2::-1]]
    def close(r):return r[:-1]+[(-x,-y) for x,y in r[:-1]]
    return close(base),close(pos)


def build(m):
    low,top=rings(6 if m.detail else 3)
    body=rectangle(0,0,28,46.72)
    m.prism(body,-2,16.18,glass("3a627a"))
    m.prism(body,16.18,66.95,curtain("557d95"),False)
    floors=[(66.95,0),(91.74,.037),(121.64,.247),(147.53,.54),(169.91,.786),
            (197.2,.94),(224.8,.995),(251.86,1),(266.43,1)]
    last=low
    for (z,_),(h,f) in zip(floors,floors[1:]):
        q=section(low,top,f)
        m.sides(last,z,q,h,BLUE)
        last=q
    m.edge(top,266.43,.23,GLINT,4)
    m.prism(top,266.43,276.94,SILK,"adb9bd")
    m.edge(top,276.88,.215,SILVER,4)
    if not m.detail:return
    # A dark mechanical band at each end and a luminous inset crown.
    for z,h in [(63.67,3.04),(152.82,2.14),(263.12,1.92),(271.54,5.23)]:
        f=next((s+(t-s)*(z-a)/(b-a) for (a,s),(b,t) in zip(floors,floors[1:]) if a<=z<=b),1.)
        r=section(low,top,f)
        for i,w in enumerate(m.walls(r)):
            tint=SHADOW if z<270 else washed("7092a9")
            w.panel(w.length/2,z,w.length,h,tint,.176)
            for k in range(round(w.length/.67)):
                w.panel(.31+.67*k,z,.103,h,ALLOY,.219)
    for x in (-6.68,6.68):
        for y in (-15.77,15.77):
            m.box(x,y,276.94,8.9,7.6,.55,"65717c",bottom=False)
            for i in (-1,1):
                m.column(x+i*2,y,277.48,1.75,.25,"94979a",12)
                m.column(x+i*2,y,277.72,1.28,.14,"505e6a",10)
            m.light(x,y,278,11,"a6d5ff")
    for w in m.walls(body):
        count=round(w.length/2.4)
        s=w.length/count
        for i in range(count):
            w.panel((i+.5)*s,-.43,s-.16,15.33,LUX,.27)
            w.box(i*s,-1.27,.21,.63,17.58,CHARCOAL,.36)
        for j in (6.66,14.93):
            w.box(w.length*.5,j,w.length,.62,.48,SILVER,.39)
    m.box(0,25.21,6.47,20.3,4.7,.66,ALLOY)
    m.box(0,25.21,6.36,20.41,4.71,.17,lit("ffe1a3"))
    for x in (-8,0,8):m.light(x,23.7,6.13,13,"ffc665")
