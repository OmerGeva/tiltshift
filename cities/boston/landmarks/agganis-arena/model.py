"""Agganis Arena. A brick ring around one shallow white roof.

Plan corners and roof levels come from the city's survey. Heights are metres
above the terrain at the origin, which lies 7.3 m above the survey's zero.
The bowl is enclosed, so there is no ice or seating to see from outside.
"""
from math import atan2, cos, sin, hypot, pi
from art import (brick, ashlar, metal, glass, curtain, warm, washed, pavers,
                 turf, along, edges)
from details import shrub

OUTLINE=[(6.9,-66.4),(24.4,-64.3),(34.8,-62),(39.95,-59.7),(43,-41.1),(41.7,-40.8),
         (45.6,-17.1),(51.2,18.2),(53.4,31.5),(56.3,49.2),(48.1,52.5),(41.1,58.2),
         (31.9,63.2),(19.1,67.5),(8.4,68.7),(-7.9,67),(-18.1,63.4),(-27,62.8),
         (-42.1,-30.9),(-43.4,-30.7),(-45.8,-45.8),(-39,-51.9),(-28,-59.1),(-15.7,-63)]
# The survey also carries the brick mall beside the arena as a tall slab.
# Its laser returns are level with the street, so it is redrawn as paving.
PLACE=dict(name="Agganis Arena",group="arena",at=[-71.1178,42.3522],angle=0,
           view=[2,-4,8,17.62,55,38],detail=118,
           replace=[OUTLINE,[82.3,.7,1.5,1.5]],
           clear=[OUTLINE,[(40,-59.7),(47.4,-60.8),(61.2,17.8),(63.2,29.9),(53.3,31.5)]])

BRICK=brick("99614f")
STONE=ashlar("d9c9ad")
CAP="e3d7bf"
LEDGE="cdbb9d"
PANEL="b9bfc0"
FASCIA=metal("c3b6a2")
FRAME="dfe4e3"
PANE=glass("4d6f7b")
BAND=curtain("6f949b")
DECK="4b5257"
WHITE="e6e8e5"
RIM="d2d6d5"
UNIT="e9e9e3"
VENT="8e989c"
DOOR="6c7377"

LOW=-4
TERRACE=11.1
WING=10.7
FRONT_TOP=15.8
CANOPY=5.75
MALL=.65

ROOF=[(-6.9,-41.2),(.7,-42.3),(8.2,-43.3),(12.1,-43),(15.7,-42.4),(18.9,-41.2),(22.2,-39.6),
      (25,-38),(27.2,-36.1),(29.2,-34.2),(31.1,-32.1),(32.9,-29.6),(34.6,-26.4),(35.5,-23.3),
      (43.8,27.1),(43.8,30.3),(43.3,33.4),(42.5,36.8),(41.5,40.2),(40.2,43.5),(38.9,46.6),
      (36.8,49.2),(34.1,51.3),(31.3,52.6),(28.1,53.9),(24.4,55),(16.9,56.2),(5.4,58.1),
      (1.5,58.6),(-2,58.4),(-5.6,57.7),(-8.6,56.2),(-11.5,54.5),(-14.5,52),(-16.8,49.3),
      (-18.6,46.3),(-20.4,42.4),(-21.6,38.6),(-30.2,-13.3),(-30.2,-16.6),(-29.5,-19.9),
      (-28.7,-23.3),(-27.3,-26.2),(-25.3,-28.9),(-23,-31.6),(-20.5,-34.4),(-17.7,-36.7),
      (-14.6,-38.8),(-10.8,-40.2)]
BODY=[(-6.7,-51.2),(-12.9,-49.4),(-19.2,-46.8),(-25.4,-43.5),(-29.9,-50.7),(-36.2,-46.4),
      (-39.5,-43.5),(-38.2,-35.1),(-42.6,-34.3),(-31,37.3),(-25,36.3),(-21,60.9),(-18.6,60.5),
      (-18.1,63.2),(-13,65.3),(-5.4,67.5),(1.3,68.4),(8.4,68.6),(19.1,67.4),(26.8,65.2),
      (31.9,63.1),(41,58.1),(48,52.4),(47.6,49.8),(50.1,49.3),(45.2,19.3),(51.2,18.3),
      (45.5,-17),(37.8,-15.7),(35.2,-31.6),(37,-31.9),(35.9,-38.7),(33.4,-38.3),(31.5,-49.3),
      (25.4,-51.6),(21.4,-51),(15.8,-52.1),(6.2,-52.8)][::-1]
BACK=[(21.4,-51),(15.8,-52.1),(9.5,-52.7),(2.9,-52.7),(-3.6,-51.9),(-12.9,-49.4),
      (-19.2,-46.8),(-25.4,-43.5)]
SE_WING=[(25.4,-51.6),(21.7,-52.6),(23.3,-59.4),(30.5,-57.2),(34.6,-55.6),(35.9,-47.1),
         (34.5,-46.9),(35.9,-38.7),(33.4,-38.3),(31.5,-49.3)]
SE_CANOPY=[(23.3,-59.4),(24.4,-64.2),(30.1,-63.7),(34.8,-61.9),(39.9,-59.6),(42.9,-41.1),
           (41.6,-40.9),(40.5,-47.9),(35.9,-47.1),(34.6,-55.6),(30.5,-57.2)]
SW_CANOPY=[(-32.5,-54.9),(-29.9,-50.7),(-36.2,-46.4),(-39.5,-43.5),(-38.2,-35.1),(-42.6,-34.3),
           (-42,-31),(-43.3,-30.8),(-45.7,-45.8),(-39,-51.8),(-31.3,-57.1),(-28,-59),(-27.4,-57.9)]
TOWERS=[([(-31,37.3),(-25,36.3),(-20.9,61.7),(-26.9,62.7)],LOW,15.7),
        ([(37.8,-15.7),(34.5,-46.9),(40.5,-47.9),(45.5,-17)],LOW,15.9),
        ([(51.2,18.3),(56.2,49.2),(50.2,50.1),(45.2,19.3)],LOW,15.8),
        ([(-42.6,-34.3),(-36.6,-35.3),(-34.5,-22.6),(-40.62,-21.6)],11,15.8),
        ([(-38.8,-10.32),(-32.7,-11.3),(-31.6,-4.5),(-37.7,-3.5)],11,15.8)]
UNITS=[([(-22.5,-42.5),(-19.3,-38.3),(-29.5,-30.5),(-32.7,-34.7)],14.8),
       ([(-17.2,-42.1),(-6.4,-50.4),(-3.2,-46.1),(-14.2,-37.9)],15.3),
       ([(-.6,-46.6),(1.1,-51.5),(13.9,-47.1),(12.2,-42.2)],15.3),
       ([(17.1,-44.1),(18.9,-49.3),(31.1,-45),(29.3,-39.9)],14.8),
       ([(33.5,53.7),(43.7,45.9),(46.9,50.1),(36.7,57.9)],15.2),
       ([(16.9,61.1),(27.3,53.2),(30.8,57),(20.1,65.1)],15.4),
       ([(1.9,57),(14.2,61.4),(12.5,66.4),(-.2,62.1)],15.4),
       ([(-15.6,55.5),(-3.7,59.9),(-5.5,64.8),(-17.4,60.4)],14.9)]
DUCTS=[(41.1,-7.4),(42,-1.4),(42.9,4.6),(43.7,10.9)]
COS,SIN=.98672,.16246


def ring(points):
    area=sum(a[0]*b[1]-b[0]*a[1] for a,b in edges(points))
    return points if area>0 else points[::-1]


def arc(a,b,c,n):
    """Points on the circle through three survey corners."""
    d=2*(a[0]*(b[1]-c[1])+b[0]*(c[1]-a[1])+c[0]*(a[1]-b[1]))
    q=[x*x+y*y for x,y in (a,b,c)]
    x=(q[0]*(b[1]-c[1])+q[1]*(c[1]-a[1])+q[2]*(a[1]-b[1]))/d
    y=(q[0]*(c[0]-b[0])+q[1]*(a[0]-c[0])+q[2]*(b[0]-a[0]))/d
    r=hypot(a[0]-x,a[1]-y)
    s,t=atan2(a[1]-y,a[0]-x),atan2(c[1]-y,c[0]-x)
    if t<s:t+=2*pi
    return [(x+r*cos(s+(t-s)*i/n),y+r*sin(s+(t-s)*i/n)) for i in range(n+1)]


def sash(m,w,s,z,wid,h,paint,rows,cols=2,out=.07):
    w.panel(s,z,wid,h,paint,out)
    if m.detail:
        for i in range(1,rows):w.panel(s,z+h*i/rows-.05,wid,.1,FRAME,out+.04)
        for i in range(1,cols):w.panel(s+wid*(i/cols-.5),z,.1,h,FRAME,out+.055)


def coping(m,points,z,wide=.62,high=.5):
    for a,b in edges(points):
        w=m.wall(a,b)
        w.box(w.length/2,z-high,w.length+wide*.4,wide,high+.02,CAP,-wide*.4)


def screen(m,path,z,top,paint,wide=.4):
    for a,b in zip(path,path[1:]):
        w=m.wall(a,b)
        w.box(w.length/2,z,w.length+.1,wide,top-z,paint,top=RIM)


def roof(m):
    outline=ROOF if m.detail else ROOF[::2]
    def across(p):return p[0]*COS-p[1]*SIN-5.59
    def high(u):return 20.6-4.7*(u/33.4)**2
    keys=sorted(across(p) for p in outline)
    def span(u):
        hits=[]
        for a,b in edges(outline):
            p,q=across(a),across(b)
            if min(p,q)-1e-6<=u<=max(p,q)+1e-6 and abs(p-q)>1e-6:
                hits.append(along(a,b,max(0,min(1,(u-p)/(q-p)))))
        hits.sort(key=lambda p:p[0]*SIN+p[1]*COS)
        return hits[0],hits[-1]
    stops=[(u,*span(u)) for u in keys]
    for (u,a,b),(v,c,d) in zip(stops,stops[1:]):
        m.quad((*a,high(u)),(*c,high(v)),(*d,high(v)),(*b,high(u)),WHITE)
    # A white gutter lip above a recessed metal clerestory wall.
    for a,b in edges(outline):
        za,zb=high(across(a)),high(across(b))
        m.quad((*a,TERRACE),(*b,TERRACE),(*b,zb),(*a,za),PANEL)
        if m.detail:m.beam((*a,za-.12),(*b,zb-.12),.3,RIM,5)
    if m.detail:
        for u in (-22,-11,0,11,22):
            a,b=span(u)
            m.beam((*along(a,b,.015),high(u)-.03),(*along(a,b,.985),high(u)-.03),.075,"cfd4d4",4)


def front(m):
    curve=arc((-32.5,-54.9),(-3.3,-65.7),(24.4,-64.2),21)
    outline=curve+BACK
    for i,(a,b) in enumerate(zip(curve,curve[1:])):
        m.quad((*a,LOW),(*b,LOW),(*b,5.9),(*a,5.9),STONE)
        m.quad((*a,5.9),(*b,5.9),(*b,14.55),(*a,14.55),BRICK)
        m.quad((*a,14.55),(*b,14.55),(*b,FRONT_TOP),(*a,FRONT_TOP),CAP)
        w=m.wall(a,b)
        s,n=w.length/2,w.length
        w.box(s,5.75,n+.06,.42,.38,LEDGE,.06)
        middle=2<=i<=18
        if middle:
            w.box(s,6.75,n+.04,.3,.32,LEDGE,.08)
            w.box(s,13.15,n+.04,.34,.5,LEDGE,.08)
        if middle and i%2==0:
            lit=i in (6,12,16)
            sash(m,w,s,7.07,n-.42,6.08,BAND if lit else PANE,6,2,.06)
            sash(m,w,s,1.25,n-.5,3.7,warm("826a48") if i in (4,10) else PANE,3,2,.06)
        elif middle:
            for d in (-1,1):w.box(s+d*(n/2-.2),7.05,.36,.3,6.12,LEDGE,.1)
            if m.detail:
                # Raked poles with plain pennants. No lettering or marks.
                x,y=w.xy(s,.35)
                u,v=w.xy(s,2.6)
                m.beam((x,y,7.9),(u,v,14.3),.085,RIM,5,.05)
                m.box(*w.xy(s,.32),8.2,.24,.6,.18,VENT,w.angle)
                p,q=w.xy(s,2.45),w.xy(s,1.98)
                tint=("b8323a","e5a83c","5b4b91","2f5a9c")[(i//2)%4]
                for e in (1,-1):
                    f=[(*p,13.85),(*q,12.5),(q[0]+.85*w.cs,q[1]+.85*w.sn,11.9),
                       (p[0]+1.05*w.cs,p[1]+1.05*w.sn,13.1)][::e]
                    m.quad(*f,washed(tint))
        if m.detail:
            for z in (1.9,3.1,4.3):
                if not middle or i%2:w.panel(s,z,n,.09,LEDGE,.03)
    for a,b in edges(outline[21:]+outline[:1]):
        if a==outline[0]:continue
        w=m.wall(a,b)
        end=b==BACK[0] or b==outline[0]
        w.panel(w.length/2,LOW if end else 10.9,w.length,14.55-(LOW if end else 10.9),BRICK,0)
        w.panel(w.length/2,14.55,w.length,FRONT_TOP-14.55,CAP,0)
    m.cap(outline,14.75,DECK)
    for a,b in edges(outline):
        w=m.wall(b,a)
        w.panel(w.length/2,14.75,w.length,FRONT_TOP-14.75,CAP,.42)
    if m.detail:coping(m,outline,FRONT_TOP,.45,.12)
    else:
        for a,b in edges(outline):
            w=m.wall(a,b)
            m.quad(w.pt(0,FRONT_TOP),w.pt(w.length,FRONT_TOP),
                   w.pt(w.length,FRONT_TOP,-.42),w.pt(0,FRONT_TOP,-.42),CAP)


def glazed(m,path,top,lights):
    """Lobby glass, a second storey ribbon and pale panels above the canopy."""
    k=0
    for a,b in zip(path,path[1:]):
        w=m.wall(a,b)
        s,n=w.length/2,w.length
        w.panel(s,LOW,n,4.6,STONE,.03)
        w.panel(s,.6,n,4.5,PANE,.04)
        w.panel(s,5.1,n,.9,STONE,.03)
        w.panel(s,6,n,2.9,BAND,.04)
        w.panel(s,8.9,n,top-8.9,PANEL,.05)
        bays=max(1,round(n/1.75))
        for i in range(bays):
            x=n*(i+.5)/bays
            if (k*5+2)%7 in lights:w.panel(x,.75,n/bays-.2,3.9,warm("8a7048"),.07)
            if m.detail:
                w.panel(n*i/bays+.05,.6,.12,4.5,FRAME,.1)
                w.panel(n*i/bays+.05,6,.1,2.9,FRAME,.1)
            k+=1
        if m.detail:
            for z in (1.7,2.85,4):w.panel(s,z,n,.08,FRAME,.11)
            for z in (6.75,7.5,8.2):w.panel(s,z,n,.09,FRAME,.11)
            w.panel(s,9.75,n,.05,VENT,.07)


def canopy(m,outline,sky):
    outline=ring(outline)
    m.prism(outline,CANOPY-.75,CANOPY,FASCIA,cap=DECK,bottom=True)
    for p in sky:m.cap(ring(p),CANOPY+.05,glass("9fb8bb"))
    if m.detail:
        for p in sky:
            for j in range(1,6):
                a,b=along(p[0],p[1],j/6),along(p[3],p[2],j/6)
                m.beam((*a,CANOPY+.08),(*b,CANOPY+.08),.06,FRAME,4)
        m.edge(outline,CANOPY-.02,.12,RIM,4)


def bays(m,w,n,top,upper,start=0,stop=1,lights=(1,),cap=None):
    """Limestone base, regular openings and brick above. Rhythm estimated."""
    run=w.length*(stop-start)
    s=w.length*(start+stop)/2
    w.panel(s,LOW,run,4.7-LOW,STONE,.05)
    w.box(s,4.6,run,.3,.34,LEDGE,.04)
    p,q=cap or (start,stop)
    w.panel(w.length*(p+q)/2,top-.85,w.length*(q-p),.85,CAP,.05)
    for i in range(n):
        x=w.length*start+run*(i+.5)/n
        on=(i*3+n)%5 in lights
        sash(m,w,x,1.55,run/n*.52,2.35,warm("77634a") if on else PANE,2,3,.09)
        if upper:
            w.panel(x,5.9,run/n*.6,top-7.6,LEDGE,.06)
            sash(m,w,x,6.15,run/n*.5,top-8.1,BAND if (i*2+n)%5==1 else PANE,4,2,.09)
        if m.detail:
            w.panel(w.length*start+run*i/n+.12,1,.16,3.4,LEDGE,.08)


def body(m):
    m.prism(BODY,LOW,TERRACE,BRICK,cap=DECK)
    m.prism(ring(SE_WING),LOW,WING,PANEL,cap=DECK)
    glazed(m,[(23.3,-59.4),(30.5,-57.2),(34.6,-55.6),(35.9,-47.1)],WING+.95,(1,4,6))
    glazed(m,[(-38.2,-35.1),(-39.5,-43.5),(-36.2,-46.4),(-29.9,-50.7)],WING+.95,(1,4,6))
    # Parapets seen behind the glazed corners.
    for path in ([(23.3,-59.4),(30.5,-57.2),(34.6,-55.6),(35.9,-47.1)],
                 [(-38.2,-35.1),(-39.5,-43.5),(-36.2,-46.4),(-29.9,-50.7)]):
        for a,b in zip(path,path[1:]):
            w=m.wall(a,b)
            w.box(w.length/2,WING-.2,w.length,.5,1.2,PANEL,-.27,top=RIM)
    for path in ([(-32.5,-27.5),(-34.3,-38.4),(-32.3,-40.3),(-26.1,-44.6)],
                 [(21.7,-52.6),(25.4,-51.65),(31.55,-49.35),(33.45,-38.25)]):
        screen(m,path,TERRACE-.5,14.8,CAP,.5)
    screen(m,[(-37.3,-3.7),(-31.5,32)],TERRACE-.1,12.2,CAP)
    screen(m,[(-35.85,-3.75),(-30.05,31.7)],TERRACE-.1,15.3,PANEL)
    screen(m,[(45.3,-16.9),(51,18.4)],TERRACE-.1,12.2,CAP)
    screen(m,[(43.7,-16.7),(49.4,18.6)],TERRACE-.1,15.3,PANEL)
    # The north wall steps up in front of the air handlers.
    north=[(48,52.4),(41,58.1),(31.9,63.1),(26.8,65.2),(19.1,67.4),(8.4,68.6),(1.3,68.4),
           (-5.4,67.5),(-13,65.3),(-18.1,63.2),(-19.6,54)]
    for a,b in zip(north,north[1:]):
        w=m.wall(a,b)
        w.box(w.length/2,TERRACE-.2,w.length+.12,.5,14.5-TERRACE+.2,BRICK,-.25,top=CAP)
        w.panel(w.length/2,13.75,w.length,.75,CAP,.04)
        w.panel(w.length/2,LOW,w.length,5-LOW,STONE,.05)
    for i,(a,b) in enumerate(zip(north[1:4],north[2:5])):
        w=m.wall(a,b)
        for s in ((.28,.72) if w.length>9 else (.5,)):
            w.panel(w.length*s,-2.1,3.5,4,DOOR,.1)
            if m.detail:
                for j in range(1,5):w.panel(w.length*s,-2.1+j*.8,3.5,.07,VENT,.13)
    m.prism(ring([(-24.2,40.9),(-22,54.4),(-13.3,53),(-14.5,52),(-17.2,48.6),(-20.4,42.5),
                  (-21.1,40.4)]),TERRACE-.1,14.9,PANEL,cap=DECK)


def towers(m):
    for i,(shape,z,top) in enumerate(TOWERS):
        shape=ring(shape)
        m.prism(shape,z,top-.8,BRICK,cap=False)
        m.sides(shape,top-.8,shape,top,CAP)
        m.cap(shape,top-.65,DECK)
        if m.detail:coping(m,shape,top+.02,.6,.7)
        else:
            for a,b in edges(shape):
                w=m.wall(a,b)
                w.box(w.length/2,top-.7,w.length,.6,.72,CAP,-.28)
    west=m.wall((-31,37.3),(-42.6,-34.3))
    # The south tower rises straight out of this same wall.
    bays(m,west,8,TERRACE+.1,True,0,.56,(1,))
    bays(m,west,5,TERRACE+.1,False,.56,.955,(2,),(.667,.823))
    east=m.wall((45.5,-17),(51.2,18.3))
    bays(m,east,6,TERRACE+.1,True,0,1,(1,))
    for a,b,n in (((-26.9,62.7),(-31,37.3),4),((40.5,-47.9),(45.5,-17),5)):
        w=m.wall(a,b)
        w.panel(w.length/2,LOW,w.length,4.7-LOW,STONE,.05)
        w.box(w.length/2,4.6,w.length,.3,.34,LEDGE,.04)
        for i in range(n):
            x=w.length*(i+.5)/n
            sash(m,w,x,1.55,2.7,2.35,warm("77634a") if i==1 else PANE,2,3,.09)
            sash(m,w,x,7.2,1.7,2.4,PANE,2,2,.05)
    # The northeast stair tower is a blank brick wall above a low stone base.
    for a,b in (((51.2,18.3),(56.2,49.2)),((56.2,49.2),(50.2,50.1))):
        w=m.wall(a,b)
        w.panel(w.length/2,LOW,w.length,1.6-LOW,STONE,.05)
        if m.detail:w.panel(w.length/2,8.1,w.length,.16,"8c5144",.03)


def plant(m):
    for shape,top in UNITS:
        shape=ring(shape)
        m.prism(shape,TERRACE-.1,top,UNIT,cap="f5f5f0")
        if m.detail:
            for w in m.walls(shape):
                if w.length<8:continue
                w.panel(w.length/2,TERRACE+.8,w.length*.8,1.5,VENT,.05)
                for j in range(1,5):
                    w.panel(w.length*(.1+.8*j/5),TERRACE+.8,.14,1.5,UNIT,.08)
    a=-.1626
    for x,y in DUCTS:
        m.box(x,y,TERRACE-.1,5.8,2.05 if y<9 else 1.35,3.5,UNIT,a,bottom=False)


def ground(m):
    deck=ring([(42.9,-41.2),(39.9,-59.6),(47.4,-60.8),(50.4,-42.2),(51.4,-42.4),(61.2,17.8),
               (71.5,16.1),(70.5,9.5),(104.3,4),(100,-22.6),(111.1,-24.4),(131.8,10.3),
               (120,12.1),(120.5,16.8),(117.8,17.3),(118.5,20.8),(53.3,31.5),(41.6,-40.9)])
    m.prism(deck,LOW,MALL,STONE,cap=pavers("ab6b5a"))
    m.cap(ring([(72.5,12.4),(104.6,7.2),(116.5,12.5),(116.4,18.2),(67,26.3),(66,20.5)]),MALL+.04,turf("7ea75f"))
    def mall(s,t):
        # s runs north from the avenue, t across from the arena wall.
        a=along((42.6,-41),(53.2,30.5),s)
        b=along((51.2,-42),(62.8,28.8),s)
        return along(a,b,t)
    if m.detail:
        for j in range(13):
            s=j/12
            a,b=mall(s,.06),mall(s,.95)
            w=m.wall(a,b)
            m.quad(w.pt(0,MALL+.03,.2),w.pt(w.length,MALL+.03,.2),
                   w.pt(w.length,MALL+.03,-.2),w.pt(0,MALL+.03,-.2),CAP)
        for j in range(3):
            m.box(43.55-.16*j,-60.35-.34*j,LOW,7.4,.4,MALL-LOW-.16*(j+1),CAP,-.1626)
    for j in range(8):
        x,y=mall((j+.7)/8.3,.62)
        if m.detail:
            m.box(x,y,MALL,1.9,1.9,.45,STONE,-.1626,top="6c5846")
            if j%2==0:m.light(*mall((j+.7)/8.3,.3),MALL+3.2,6,"ffc98b")
        m.tree(x,y,MALL+.35,6.2+.5*(j%3),"Gleditsia triacanthos")
    # Low planters at the two corner entrances, one with an unmarked sign wall.
    for x,y,a,wid in ((44.2,-65.2,-.1626,5.2),(-42.5,-57.2,.72,5.6)):
        m.box(x,y,LOW,wid,2.3,1.25-LOW,STONE,a,top="6c5846")
        if m.detail:
            for i in range(4):
                u=wid*((i+.5)/4-.5)
                shrub(m,x+u*cos(a),y+u*sin(a),1.2,.62,("6f9a55","d9a441","7fa35c","c25a78")[i],7)
    m.box(38,-64.2,LOW,5.4,.8,2.95-LOW,STONE,.12,top=CAP)


def build(m):
    body(m)
    canopy(m,SE_CANOPY,[[(25.9,-60.6),(34.2,-57.7),(35.4,-60.2),(26.2,-62.7)],
                        [(36.9,-55.6),(38.1,-48.3),(40.9,-48.8),(39.5,-57.8)]])
    canopy(m,SW_CANOPY,[[(-41.9,-44.3),(-40.4,-36.2),(-43,-35.8),(-44.4,-44.8)],
                        [(-32.4,-53.3),(-39.8,-47.8),(-41.4,-49.1),(-31.9,-55.8)]])
    front(m)
    towers(m)
    plant(m)
    roof(m)
    ground(m)
    if m.detail:
        for x,y in ((29,-60.4),(38,-55),(-35,-52),(-42.3,-42)):
            m.light(x,y,4.6,6.5,"ffcf94")
        for i in (3,9,15):
            p=arc((-32.5,-54.9),(-3.3,-65.7),(24.4,-64.2),21)[i]
            m.light(p[0],p[1]-1,7.3,5.5,"ffd3a0")
