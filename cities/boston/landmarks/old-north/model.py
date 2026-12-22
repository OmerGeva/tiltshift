"""Christ Church in the North End. The church, apse and tower belong to
a connected survey block, so cut out only those parts. Sections measured
from Boston 3D and checked against the Old North steeple history.
https://oldnorth.com/steeple-bell-chamber/
"""
from math import pi,tau,cos,sin
from art import rectangle, circle, brick, ashlar, shingle, metal, glass, lit, warm, washed, ceramic
from details import hip, sash, doric, roundel, lamp

PLACE=dict(name="Old North Church",at=[-71.05445702,42.36631993],angle=-30.50,
           group="civic",order=12,view=[-9,.16,25.71,18.42,62,83],detail=82,anchor=[-13.08,.39,57.8],
           buildingCut=[[-3.09,.42,29.96,17.37],[12.39,-.18,4.5,7.9]],
           clear=[[-3,.35,29.4,15.33]],frame=396)

BRICK=brick("ae5744")
SHADE=brick("90483e")
TRIM="fff2d7"
GRANITE=ashlar("bca99e")
WHITE=washed("fff5e9")
EAVE="ccc2b8"
TIMBER="f6f2ec"
GOLD=metal("f1bf53")
SLATE=shingle("637383")
PANE=warm("45566a")
LOUVER="444858"
X=-13.08
Y=.39


def lantern(m,x,y,z,w,h,n,openings):
    r=rectangle(x,y,w,w) if n==4 else circle(x,y,w*.5412,n,pi/8)
    m.prism(r,z,z+h,WHITE)
    m.box(x,y,z+h-.26,w+.31,w+.31,.34,EAVE)
    m.box(x,y,z+h+.07,w+.66,w+.66,.26,TIMBER)
    for wall in m.walls(r):
        span=wall.length/openings
        for i in range(openings):
            u=(i+.5)*span
            base=z+.24*h
            width=span*.64
            wall.arch(u,base,width+.21,h*.61+.14,EAVE,.041)
            wall.arch(u,base,width,h*.61,LOUVER,.082,9)
            if m.detail:
                for j in range(11):
                    wall.panel(u,base+.032+j*h*.045,width*.93,.058,"888485",.117)
        if not m.detail:continue
        for j in range(openings+1):
            doric(m,*wall.xy(span*j,.11),z+.21*h,h*.724,.136,TIMBER,TRIM)
        wall.box(wall.length/2,z+.212*h,wall.length+.24,.34,.27,WHITE,.1)
        if n==4:
            wall.box(wall.length/2,z+.43,wall.length+.59,.45,.29,TRIM,.05)
            for i in range(13):
                wall.panel((.5+i)*wall.length/13,z+.56,.115,h*.18-.53,"a89d95",.062)
        m.light(*wall.xy(span*.83,.59),z+h-.73,4.2,"ffe6c5")


def steeple(m):
    x,y=X,Y
    outline=rectangle(x,y,7.98,8.17)
    m.prism(outline,-.81,27.78,BRICK)
    m.box(x,y,27.42,8.24,8.44,.32,TRIM)
    m.box(x,y,27.72,8.58,8.82,.31,EAVE)
    m.box(x,y,28.01,8.82,9.08,.18,TIMBER)
    for i,w in enumerate(m.walls(outline)):
        u=w.length*.5
        w.arch(u,22.51,2.34,3.82,TRIM)
        w.arch(u,22.57,2.01,3.6,LOUVER,.073)
        if i==3:
            w.box(u,1.1,2.4,.19,3.35,"9b3028",.136)
            w.arch(u,1.11,2.62,4.99,TRIM,.252)
            w.arch(u,1.13,2.31,4.77,glass("483f3e"),.29)
            w.box(u,1.13,2.26,.18,3.45,"a12e2d",.405)
            w.box(u,4.55,2.29,.18,.18,TRIM,.432)
            w.panel(u,1.16,.049,3.4,"652f29",.508)
            sash(w,u,7.28,2.33,4.66,PANE,TRIM)
            w.box(u,16.12,4.01,.18,2.13,"cbb185",.094)
            if m.detail:
                for j in range(6):
                    w.panel(u,16.45+.284*j,2.69 if j!=5 else 1.78,.099,"857963",.192)
                w.box(u+2.32,2.13,.99,.12,1.4,"463f39",.12)
            for j in range(4):
                w.box(u,.3+.196*j,3.44,.53,.267,GRANITE,1.88-j*.42)
        if m.detail:
            for j in range(12):w.panel(u,22.68+j*.213,1.89,.095,"888184",.107)
            for z in (5.52,13.01,19.59):
                w.box(u,z,w.length+.08,.123,.177,SHADE)
            for k in range(21):
                w.box(w.length*(k+.5)/21,27.49,.18,.41,.33,WHITE,.175)
        m.light(*w.xy(u,.83),27.58,6.2,"ffdeac")
    lantern(m,x,y,28.15,5.75,8.72,4,2)
    lantern(m,x,y,37.22,3.71,4.56,4,1)
    for a,b in rectangle(x,y,7.21,7.25):
        m.column(a,b,28.16,.33,2.65,WHITE,8,.085)
        m.dome(a,b,30.79,.15,.28,GOLD,7,4)
    for a,b in rectangle(x,y,5.41,5.41):
        m.column(a,b,37.04,.19,1.35,WHITE,6,.082)
    m.column(x,y,42.11,2.08,13.9,WHITE,8,.116,phase=pi/8)
    if m.detail:
        for u,v in circle(x,y,2.08,8,pi/8):
            m.beam((u,v,42.2),(x,y,56.41),.069,TRIM,4,.021)
    m.column(x,y,55.37,.088,2.49,GOLD,7)
    m.ellipsoid(x,y,56.18,.22,.22,.23,GOLD,8,5)
    m.beam((x-1.44,y,57.38),(x+1.43,y,57.38),.096,GOLD,6)
    m.box(x+1.22,y,57.14,.57,.097,.53,GOLD)
    m.light(x,y,48,6.9,"ffda98")


def build(m):
    r=rectangle(.49,.04,22.15,15.8)
    m.prism(r,-1.44,1.5,GRANITE)
    m.prism(r,1.46,14.76,BRICK)
    m.box(.49,.04,14.32,22.45,16.19,.38,TRIM)
    hip(m,.49,.04,14.73,22.51,16.31,6.46,SLATE,22.51)
    for i,w in enumerate(m.walls(r)):
        u=w.length*.5
        if i%2:
            m.tri(w.pt(0,14.57,.12),w.pt(w.length,14.57,.12),w.pt(u,21.23,.12),BRICK)
            m.rail([w.pt(.03,14.7,.18),w.pt(u,21.27,.18),w.pt(w.length-.03,14.7,.18)],.171,TRIM,4)
            locations=[2.11,w.length-2.11]
            if i==1:roundel(w,u,16.85,1.04,PANE,TRIM,.21)
        else:
            locations=[w.length*(j+.56)/5.12 for j in range(5)]
        for s in locations:
            sash(w,s,2.65,1.39,3.08,PANE,TRIM)
            sash(w,s,8.22,1.55,3.79,PANE,TRIM)
            if m.detail:
                w.panel(s,.77,1.19,.43,LOUVER)
                m.light(*w.xy(s,1.02),3.35,6.61)
    curve=[(11.43+2.66*cos(pi*j/10),.04+3.51*sin(pi*j/10)) for j in range(-5,6)]
    m.prism(curve,-1.27,11.91,BRICK,cap=SLATE)
    m.prism(curve,11.76,11.98,TRIM,cap=SLATE)
    steeple(m)
    if m.detail:
        for i in (-1,1):lamp(m,-18.67,Y+i*2.63,.46,2.96)
