"""BPL's Central Library. The older wing and courtyard face Dartmouth."""
from math import sin, cos, pi, tau
from art import ashlar, brick, shingle, rectangle, window, glass, warm, washed, water, metal, along
from details import statue, flag, archway, lamp, shrub, hip, jet, planter
from lettering import sign

PLACE = dict(name="Boston Public Library",group="civic",order=10,
             angle=20.08,at=[-71.07832683,42.34930792],
             view=[43,0,14,18.23,56,-133],frame=625,replace=[[0,0,100,62]],detail=94)
ROSE=ashlar("e4cdb6")
BAND="f0dfc7"
CAP="fbebd9"
SHADE="bb9e83"
CORNICE="b8a084"
COPPER=metal("759a85")
METAL=metal("496366")
IRON="5b5850"
SLATE=shingle("737d81")
WOOD="844c3f"
CLAY=brick("b86750")
INK=glass("474e5b")
LIGHT=warm("425365")


def mckim(m):
    # Four vaulted ranges surround the cloister. Bates Hall runs down the east.
    for x,y,w,d,ridge in [(62.97,0,27.86,70.4,47.8),(12.56,0,13.96,70.4,49.1),
                          (34.25,27.45,43.5,15.5,43.5),(34.25,-27.6,43.5,15.26,43.5)]:
        # The lower wings continue behind the ends of the reading room.
        if w==43.5:
            m.box(34.25,y,0,29.54,d,22,ROSE)
        else:
            m.box(x,y,0,w,d,22,ROSE)
        hip(m,x,y,22,w+.2,d+.14,6.96 if w>25 else 4.3,CLAY,ridge)
        if w>=d:m.box(x,y,28.81,ridge,.76,.27,"955247")
        else:m.box(x,y,28.81 if w>25 else 26.15,.75,ridge,.29,"955247")
    for i,w in enumerate(m.walls(rectangle(41.24,0,71.32,70.4))):
        if i==3:continue
        s=w.length*.5
        for z,depth,h,c in [(0,.52,1.25,SHADE),(1.19,.57,.32,BAND),(7.57,.58,.27,BAND),
                            (8.28,.73,.26,CAP),(19.04,.42,.28,BAND),(20.78,.93,.39,CORNICE),
                            (21.16,1.46,.54,BAND),(21.68,1.67,.42,COPPER)]:
            w.box(s,z,w.length+depth,depth,h,c)
        if m.detail:
            for j in range(56):
                w.box((j+.5)*w.length/56,20.39,.54,.88,.53,BAND,.14)
                w.box((j+.5)*w.length/56,22.03,.207,.251,.34,COPPER,.46)
            for j in range(1,10):
                w.panel(s,j*.621+1.45,w.length,.055,"ccb59f",.031)
        for j in range(13):
            a= s+(j-6)*5.03
            if abs(j-6)>1 or i==0:
                w.panel(a,2.88,2.38,3.66,BAND,.086)
                w.panel(a,3.18,1.83,2.96,LIGHT if j%3==0 else INK,.143)
                if m.detail:
                    w.panel(a,3.18,.113,2.96,IRON,.178)
                    w.box(a,2.97,2.58,.55,.24,BAND,.17)
            else:
                w.arch(a,1.25,5.06,6.17,CORNICE,.14)
                w.arch(a,1.31,4.29,5.39,LIGHT,.18)
                w.panel(a,1.31,4.29,3.61,WOOD,.23)
                if m.detail:
                    w.panel(a,1.31,.134,3.61,IRON,.32)
                    w.box(a,4.52,4.72,.96,.49,"82324a",.67)
                    archway(w,a,4.55,2.19,.39,.45,BAND,CAP,.56,12)
                    m.light(*w.xy(a,1.84),5.36,6.1,"a5683e")
            w.arch(a,11.6,4.61,6.72,SHADE,.096)
            w.arch(a,11.81,3.84,6.02,LIGHT if (i==1 or j%3==0) else INK,.15)
            if m.detail:
                w.box(a,11.46,4.21,.44,.39,BAND,.19)
                for x in [-.96,0,.96]:
                    w.panel(a+x,11.83,.095,5.64,IRON,.182)
                for z in [13.27,14.79,16.24]:
                    w.panel(a,z,3.81,.073,IRON,.225)
                for d in [-1,1]:
                    w.box(a+d*2.19,8.43,.52,.77,7.89,BAND,.25)
                    w.box(a+d*2.19,15.97,.76,.86,.42,CAP,.35)
                w.panel(a,9.37,.71,1.32,SHADE,.15)
                # Carved roundels between arches.
                if j<12:
                    for k in range(10):
                        p=lambda t:w.pt(a+2.52+.55*cos(t*tau/10),17.91+.55*sin(t*tau/10),.23)
                        m.tri(w.pt(a+2.52,17.91,.28),p(k),p(k+1),CORNICE)
                if j%3==0:
                    m.light(*w.xy(a,2.9),7.33,13.17,"ffc68f")
        if i==1:
            for n in range(9):
                depth=6.41-.49*n
                w.box(s,.12+.14*n,17.65,depth,.14,BAND,.5*depth)
            for side in [-1,1]:
                a=s+side*10.06
                w.box(a,.12,2.76,5.02,1.01,CORNICE,2.48)
                statue(m,*w.xy(a,3.73),1.13,.79,METAL,SHADE)
                lamp(m,*w.xy(s+side*15.42,4.19),.15,5.29)
            if m.detail:
                sign(w,"FREE TO ALL",s,7.81,.41,SHADE,.41,width=4.62)
                for a in [s+j*5.03 for j in (-5,-2,0,2,5)]:
                    start=w.pt(a,9.76,.46)
                    end=w.pt(a,17.62,8.06)
                    m.beam(start,end,.066,"fbebd9")
                    def p(u,v):
                        return w.pt(a+u*3.01,17.41-.32*u-1.57*v,7.94+.25*sin(4*u))
                    for j in range(13):
                        for k in range(5):
                            c="39486c" if k<2 and j<7 else ("e55556" if not j%2 else CAP)
                            m.quad(p(k/5,j/13),p(k/5,(j+1)/13),p((k+1)/5,(j+1)/13),p((k+1)/5,j/13),c)
    m.box(2.63,.11,0,6.83,54.1,17.12,glass("598499"),top=SLATE)
    m.box(2.63,1.8,17.1,6.15,25,3.87,SLATE)


def cloister(m):
    x,y=34.28,-.16
    m.box(x,y,.12,29.81,40,.54,BAND)
    for i,w in enumerate(m.walls(list(reversed(rectangle(x,y,29.65,39.53))))):
        s=w.length/2
        w.box(s,8.66,w.length,.54,.53,CAP,.2)
        w.box(s,16.21,w.length,.38,.36,BAND,.18)
        for k in range(7 if i%2 else 5):
            p=(k+.5)*w.length/(7 if i%2 else 5)
            w.arch(p,15.26,2.35,4.95,LIGHT,.2)
            w.panel(p,11.13,1.44,2.29,INK,.21)
            w.panel(p,2.03,1.42,2.13,INK,.21)
        w.box(s,7.75,w.length,3.51,1.14,CAP,1.73)
        if not m.detail:continue
        for j in range(7 if i%2 else 5):
            a=(j+.5)*4.77+(w.length%4.77)/2
            archway(w,a,5.76,2.18,.54,.61,BAND,CAP,3.41,10)
            u,v=w.xy(a-2.39,3.17)
            m.column(u,v,.66,.31,5.13,"fcf1e4",8)
            m.box(u,v,5.54,.87,.87,.43,ROSE)
            if j%2:m.light(*w.xy(a,2.1),5.13,7.5,"ffcc8f")
    m.box(x,y,.64,9.33,13.55,.26,CAP)
    m.box(x,y,.88,8.57,12.87,.055,water("57bfc7"))
    if m.detail:
        statue(m,x,y,.89,.81,METAL,"4f6560")
        for a,b in rectangle(x,y,13.88,17.8):
            planter(m,a,b,.66,1,bloom="e06d8b")
        for j in range(10):
            jet(m,x+2.2*cos(tau*j/10),y+2.2*sin(tau*j/10),.94,1,.91,tau*j/10,.06,n=6)


def johnson(m):
    x=-35.73
    walls=rectangle(x,0,70.55,69.81)
    m.prism(walls,0,22.1,"c9b4a4")
    hip(m,x,0,22.07,70.31,69.32,5.9,SLATE,43.25)
    m.box(x,0,25.27,36.88,36.47,3.12,"869292")
    for i,w in enumerate(m.walls(walls)):
        for j in range(3):
            a=(j+.5)*w.length/3
            w.panel(a,.12,18.27,16.95,"957e6a",.09)
            w.box(a,1.15,17.37,.49,13.9,"d8c4b2",.22)
            w.arch(a,2.32,12.57,10.41,INK,.51)
            w.panel(a,6.1,17.62,2.97,"d8c4b2",.58)
            w.panel(a,.24,18.1,6.31,LIGHT if i==2 else INK,.64)
            w.panel(a,15.42,17.64,1.53,INK,.56)
            if m.detail:
                for k in range(-4,5):
                    w.panel(a+k*1.87,.24,.13,6.31,SLATE,.7)
                w.box(a,6.34,18.59,1.6,.41,CAP,.75)
                m.light(*w.xy(a,2.15),5,11,"ffc68f")
        w.box(w.length/2,21.38,w.length+1,.98,.69,"d4c0aa")


def build(m):
    mckim(m)
    cloister(m)
    johnson(m)
