"""The arena above North Station. Stepped eaves from the city roof survey.
The thin arched roof is split lengthwise into white membrane bays.
"""
from art import rectangle, metal, lit, warm, glass, mirror, washed, glow, ashlar
from lettering import sign
from math import sin,cos,pi

PLACE=dict(name="TD Garden",group="arena",at=[-71.06215700,42.36632010],angle=35.69,
           order=9,view=[0,2,32,17.21,54,-119],frame=653,detail=126,
           replace=[[-.6,-4.3,155.45,102.94]],clear=[[0,-3,126,88]])
WALL="c6b7a9"
CREAM="ded3c6"
FOOT="8c8580"
SHADE="aea399"
PANEL=glass("5a8baf")
INK="26394b"
BLUE="496678"
VENT="273641"
RIM="d4d4ce"
TRIM=metal("a2aebd")
ROOF="c5cbd0"
GOLD=lit("ffbd45")


def name(w,s,z,k=1):
    sign(w,"GARDEN",s,z+.087*k,2.55*k,GOLD,.77,17.48*k,.095)


def screen(w,s,z,wid,h):
    w.panel(s,z,wid,h,PANEL,.14)
    w.box(s,z,wid,.34,.324,TRIM,.121)
    if not w.model.detail:return
    w.box(s,z+h-.21,wid,.34,.31,TRIM,.121)
    for i in range(1,8):w.panel(s,z+i*h/8,wid,.098,"7aa9c6",.162)
    n=round(wid/1.68)
    for i in range(n):
        w.panel(s+wid*((i+.51)/n-.5),z,.068,h,TRIM,.182)


def barrel(m):
    # x extents follow both stepped ends of the arena. The crest height and
    # the smaller rooftop penthouse are recorded independently in Bos3D.
    def point(t,u,down=0):
        # The southeast corner has more overhang than the northeast.
        left=-77+.97*t if t<=.42 else -65.5+2.36*(t-.42)
        if t>=.96:left=-61.7
        right=74.98-18.88*t
        y=(-49.18+93.18*t)*(1-u)+(-45.8+92.65*t)*u
        return (left+(right-left)*u,y,49.52-6.28*(2*t-1)**2-down)
    stops=sorted({0,.25,.42,.424,.5,.75,.955,.96,1} |
                 ({i/16 for i in range(17)} if m.detail else set()))
    for end in (0,1):
        a,b=point(end,0),point(end,1)
        m.quad(a,b,(*b[:2],38.35),(*a[:2],38.35),VENT)
        m.beam(a,b,.365,RIM,5)
    for side in (0,1):
        path=[point(t,side) for t in stops]
        for j,(a,b) in enumerate(zip(path,path[1:])):
            m.quad((*a[:2],38.32),(*b[:2],38.32),b,a,VENT)
            m.quad(point(stops[j],side,.93),point(stops[j+1],side,.93),b,a,TRIM)
        m.rail(path,.343,RIM,6)
        if m.detail:
            for j in range(45):
                a=(j+.5)/45
                p=point(a,side)
                m.column(*p[:2],38.51,.164,p[2]-39.22,TRIM,5)
    for a,b in zip(stops,stops[1:]):
        m.quad(point(a,0),point(a,1),point(b,1),point(b,0),ROOF)
    if m.detail:
        for j in range(1,12):
            x=53.68-j*9.19
            line=[]
            for t in stops:
                a,b=point(t,0),point(t,1)
                line.append(point(t,(x-a[0])/(b[0]-a[0]),-.042))
            m.rail(line,.106,TRIM,4)
        for i in (-1,1):
            a=point(.48,1 if i==1 else 0)
            m.light(a[0],a[1],44.5,9.88,"8bcbff")
    m.box(45.77,41.09,39.43,5.73,10.96,14.83,TRIM,top=RIM)
    m.column(46.3,41.2,54.21,.116,3.31,TRIM,7)
    m.light(46.3,41.2,57.51,4,"ff5741",True)


def build(m):
    outline=[(-77,-49.18),(74.98,-45.8),(56.1,46.85),(-61.7,44),
             (-61.6,40.2),(-64.2,40.2),(-64.7,18.9),(-65.5,-8.6),(-76.6,-8.9)]
    m.prism(outline,-.76,10.78,FOOT)
    m.prism(outline,10.75,38.61,WALL)
    m.edge(outline,38.56,.65,RIM)
    m.edge(outline,10.88,.33,SHADE)
    m.box(-3.58,-50.59,1.01,86.27,9.24,40.27,SHADE,top=RIM)
    barrel(m)
    for i,w in enumerate(m.walls(outline)):
        s=w.length/2
        if w.length<12:continue
        w.panel(s,6.98,w.length,1.43,warm("4f5a62"))
        if i==1:
            screen(w,62.42,17.15,52.46,16.19)
            screen(w,4.19,17.15,6.36,16.19)
            w.box(18.39,17.13,21.87,.48,16.61,INK,.41)
            sign(w,"BOSTON",18.39,23.59,3.11,lit("fff1cc"),.84,18.83)
            if m.detail:
                for z,wid in ((20,12),(21,16),(30,12)):
                    w.panel(18.39,z,wid,.48,glow("d1ad56"),.91)
            name(w,47.44,34.66,1.03)
        if i==2:
            w.panel(s,35.04,w.length,3.34,INK,.093)
            name(w,25.64,34.69,.99)
            screen(w,9.94,13.06,16.27,16.55)
            for j in range(26):
                x=23.29+j*3.64
                w.panel(x,12.26,.119,20.67,SHADE,.074)
                if j%5==0 and m.detail:
                    w.panel(x,16.48,2.01,3.96,INK,.122)
                    w.panel(x,20.92,2.01,3.54,INK,.122)
        if m.detail:
            for j in range(8):
                z=11.24+j*3.42
                w.panel(s,z,w.length,.152,SHADE,.077)
            for k in range(round(w.length/6.6)):
                u=3.01+6.6*k
                w.panel(u,7,.44,1.45,FOOT,.09)
                if k%3==0:m.light(*w.xy(u,.98),7.73,8.92,"ffcd90")
    m.box(-69.99,18.79,-.69,9.71,53.73,37.04,WALL,top=RIM)
    if m.detail:
        for j in range(3):
            x,y=-69,27+6.5*j
            m.box(x,y,36.1,4.22,5.91,1.47,TRIM,top=VENT)
            m.column(x,y,37.2,1.91,.56,TRIM,12,cap=SHADE)
