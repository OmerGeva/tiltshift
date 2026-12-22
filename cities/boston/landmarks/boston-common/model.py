"""Features of Boston Common. City Open Space boundary and two surveyed features.
A simplified reading of the castings and granite at walking scale.
"""
from math import cos, sin, tau, pi
from art import metal, brass, ashlar, washed, water
from details import statue, jet

PARK = [
    (278.39,199.25), (167.95,189.76), (-226.68,199.48), (-235.48,196.34), (-240.12,184.85),
    (-205.46,-214.81), (-202.42,-221.66), (-176.59,-233.71), (-93.89,-190.68), (-36.21,-208.92),
    (-80.58,-274.19), (-14.87,-304.03), (-8.04,-302.94), (32.61,-235.76), (66.44,-186.96),
    (178.09,-51.32), (326.86,53.8), (328.69,59.77), (327.29,67.86), (282.38,195.31),
]
PLACE=dict(area=PARK,name="Boston Common",group="park",at=[-71.06570944,42.35511114],angle=18.23,
           order=3,view=[0,0,6.1,16.78,47,-18.23],replace=[[-43,55,6,6]],
           clear=[[-43,55,10,10],[241.72,46.26,10,10]],frame=792,detail=280)
BRONZE=brass("706253")
GREEN=metal("4e6c66")
CAP="f4ece3"
STONE=ashlar("d9d4cd")
INK="6a635b"


def monument(m,x,y,z):
    # Soldiers & Sailors Monument, ~80 ft from the Boston survey.
    n=24 if m.detail else 12
    for h,w,t in ((-.66,12.48,1.05),(.39,11.77,.34),(.73,11.09,.34),(1.07,10.27,.44),(1.51,9.76,1.28)):
        m.box(x,y,z+h,w,w,t,STONE)
    m.box(x,y,z+2.79,6.42,6.42,1.85,STONE)
    for a in range(4):
        dx,dy=cos(a*pi/2),sin(a*pi/2)
        m.box(x+3.23*dx,y+3.23*dy,z+3.35,.081,2.57,.94,INK,a*pi/2)
        if m.detail:
            statue(m,x+3.33*dx-3.33*dy,y+3.33*dx+3.33*dy,z+2.47,.93,GREEN,STONE)
            statue(m,x+1.02*dx,y+1.02*dy,z+9.65,.66,STONE,STONE)
            m.light(x+4.32*dx,y+4.32*dy,z+3.3,7,"ffc67b")
            m.box(x+1.82*dx,y+1.82*dy,z+6.57,.07,2.46,2.94,CAP,a*pi/2)
    m.box(x,y,z+4.61,4.2,4.2,1.12,STONE)
    m.box(x,y,z+5.68,3.6,3.6,4.42,STONE)
    for a,w,t in ((9.87,3.96,.35),(10.19,4.22,.19),(10.38,3.11,.27)):
        m.box(x,y,z+a,w,w,t,CAP)
    m.column(x,y,z+10.61,1.43,1.02,STONE,n,1.02)
    m.column(x,y,z+11.56,1.064,9.74,washed("dedad7"),n,.72)
    for a,r in ((13.98,1.14),(16.24,1.04),(18.51,.98),(20.63,1.02)):
        m.column(x,y,z+a,r,.21,CAP,n)
    m.column(x,y,z+20.74,.95,.54,CAP,n,1.27)
    m.box(x,y,z+21.23,2.19,2.19,.24,STONE)
    statue(m,x,y,z+19.31,.9,GREEN,STONE)
    m.beam((x+.58,y,z+21.89),(x+.62,y,z+24.77),.06,BRONZE,5)
    m.light(x,y,z+23.42,6,"ffd3ac")


def fountain(m,x,y,z):
    # Two bronze bowls, four seated groups and streams into the basin.
    n=28 if m.detail else 12
    m.column(x,y,z-.37,4.61,.69,STONE,n)
    m.column(x,y,z+.29,4.49,.33,CAP,n)
    m.column(x,y,z+.56,4.19,.074,water("67bec3"),n)
    m.column(x,y,z+.62,1.78,.9,BRONZE,12,1.56)
    m.column(x,y,z+1.52,.86,2.03,BRONZE,12,.71)
    for base,r in ((3.42,1.96),(5.56,1.02)):
        m.lathe(x,y,[(r*p,z+base+q) for p,q in ((.29,-.35),(.62,-.17),(.89,.05),(1,.41),(.95,.48),(.92,.31),(0,.27))],BRONZE,n)
        m.column(x,y,z+base+.28,r*.93,.09,water("77c6ce"),n)
        m.column(x,y,z+base+.36,r*.24,1.39 if base<4 else .68,BRONZE,9,r*.15)
    for j in range(4):
        a=j*pi/2
        u,v=cos(a),sin(a)
        m.ellipsoid(x+1.04*u,y+1.04*v,z+2.04,.41,.42,.67,BRONZE,7,5)
        m.ellipsoid(x+.94*u,y+.94*v,z+2.77,.23,.24,.27,BRONZE,7,4)
        if m.detail:
            for s in (-1,1):
                k=(x+1.76*u+.21*s*v,y+1.76*v-.21*s*u,z+1.65)
                m.beam((x+u,y+v,z+1.58),k,.219,BRONZE,6,.16)
                m.beam(k,(x+1.88*u+.18*s*v,y+1.88*v-.18*s*u,z+.86),.16,BRONZE,6,.104)
            m.light(x+1.55*u,y+1.55*v,z+1.06,4,"ffc879")
            jet(m,x+3.51*u,y+3.51*v,z+.66,2.29,5.78,a+pi,.068,n=14)
    if m.detail:
        jet(m,x,y,z+6.45,.81,width=.15)
        for i in range(14):
            a=i*tau/14
            jet(m,x+2.36*cos(a),y+2.36*sin(a),z+.65,3.26,1.04,a+pi,.042,n=11)


def build(m):
    monument(m,-43,55,2.46)
    fountain(m,241.72,46.26,4.37)
