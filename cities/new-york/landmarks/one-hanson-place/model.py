"""One Hanson Place, with a deep banking hall and four illuminated dials."""
from math import cos, sin, tau
from art import rectangle, circle, ashlar, brass, metal, glass, warm, washed, window

PLACE = dict(name="One Hanson Place", group="tower", at=[-73.97771792,40.68551679],
             angle=6.26, order=20, anchor=[-2.35,-2.27,161],
             view=[-2.35,-2.27,87,17.08,64,38], detail=69, frame=545,
             replace=[[0,0,28.8,59.75]], clear=[[0,0,26.9,57.5]])

STONE=ashlar("e4d6bf")
BUFF="dec4a1"
LINTEL="f2e0c3"
BAND="b89772"
SLATE="776d69"
RIM=washed("fcd895")
SASH=glass("42556a")
LAMP=warm("6c655c")
BRONZE=metal("6f5540")
X,Y=-2.35,-2.28


def portal(w,s,bay,entry=False):
    w.arch(s,1.05,bay+1.17,14.37,LINTEL,.067)
    w.arch(s,1.24,bay+.48,13.7,BAND,.106)
    w.arch(s,1.47,bay,13.07,LAMP,.16)
    if not w.model.detail:
        return
    for j in range(-3,4):
        w.panel(s+j*bay/8,1.47,.097,12.12-abs(j)**2*.098,BRONZE,.207)
    for z in (6.3,8.48,10.7):
        w.panel(s,z,bay,.121,BRONZE,.24)
    w.panel(s,1.1,bay,4.22,STONE,.263)
    for j in (-1,0,1):
        t=s+j*bay*.306
        w.arch(t,.38 if entry else 1.71,bay*.25,4.38 if entry else 3.05,BRONZE,.299)
        w.arch(t,.39 if entry else 1.72,bay*.219,4.16 if entry else 2.84,SASH,.333)
    w.box(s,5.22,bay+.31,.46,.33,LINTEL,.297)
    w.model.light(*w.xy(s,1.21),5.97,9.83,"ffd19e")


def bank(m):
    main=rectangle(.01,-.24,27.94,59.65)
    m.prism(main,-.76,1.65,"968479")
    m.prism(main,1.65,26.74,STONE,cap=SLATE)
    for wall in m.walls(main):
        s=wall.length*.5
        entry=wall.b[1]<-28 and wall.a[1]<-28
        if wall.length>45:
            for j in (-1,0,1):
                portal(wall,s+9.49*j,6.88)
            offsets=(-23.41,-19.67,19.67,23.41)
        else:
            portal(wall,s,8.52,entry)
            offsets=(-9.56,9.56)
        for u in offsets:
            wall.arch(s+u,2.05,2.35,10.9,SASH,.081,7)
        for h in (1.36,16.07,17.54,20.2,25.98):
            wall.box(s,h,wall.length+.41,.55,.32,LINTEL,.112)
        n=round(wall.length/2.51)
        for i in range(n):
            x=(i+.5)*wall.length/n
            wall.arch(x,17.79,1.22,2.35,LAMP,.083,6)
            if m.detail:
                wall.panel(x,21.43,1.49,2.56,SASH,.128)
                wall.box(x,25.08,.46,.45,.97,BAND,.277)


def offices(m,x,y,w,d,z,top,floors):
    ring=rectangle(x,y,w,d)
    m.prism(ring,z,top,BUFF,cap=SLATE)
    dz=(top-z)/floors
    for side in m.walls(ring):
        n=max(3,round((side.length-1.22)/2.56))
        pitch=(side.length-1.35)/n
        side.box(side.length/2,top-.47,side.length+.47,.56,.51,LINTEL,.151)
        for j in range(floors):
            base=z+.56+dz*j
            for i in range(n):
                u=.675+(i+.5)*pitch
                tint=window("66727c") if (j*5+i*7+j*i)%17<4 else SASH
                if m.detail and j==floors-1:
                    side.arch(u,base,pitch*.61,dz*.676,tint,.09,6)
                else:
                    side.panel(u,base,pitch*.55,dz*.64,tint,.083)
        if m.detail:
            for i in range(1,n,2):
                side.box(.675+i*pitch,z,.237,.19,top-z-.41,LINTEL,.112)
            side.box(side.length/2,top-dz-.03,side.length,.29,.23,BAND,.132)


def lantern(m):
    ring=rectangle(X,Y,11.66,11.78)
    m.prism(ring,118.28,146.56,STONE,cap=SLATE)
    for w in m.walls(ring):
        s=w.length/2
        for u in (.63,w.length-.63):
            w.box(u,118.32,1.21,.45,27.4,LINTEL,.2)
            w.box(u,141.08,1.5,.91,2.34,BUFF,.31)
        for j in (-1,0,1):
            w.arch(s+2.74*j,119.24,1.59,4.71,SASH,.115)
            w.arch(s+2.74*j,136.75,1.79,6.49,LAMP,.12)
        for z in (118.63,124.68,135.76,143.58,145.77):
            w.box(s,z,w.length+.77,.86,.57,RIM if z>141 else LINTEL,.23)
        w.clock(s,130.47,3.88,.295,washed("ffe7ae"),"55493e")
        if m.detail:
            m.light(*w.xy(s,1.02),130.47,9.42,"ffcd8e")
            for u in (1.92,3.48,5.83,8.18,9.74):
                w.panel(u,144.32,.83,1.19,SASH,.089)
    m.column(X,Y,146.49,5.28,3.55,BRONZE,24)
    for x,y in circle(X,Y,5.31,16):
        m.column(x,y,146.48,.34,3.57,LINTEL,6)
    m.column(X,Y,149.82,5.86,.58,RIM,24)
    m.dome(X,Y,150.3,5.69,6.49,brass("bf9651"),24,8)
    if m.detail:
        for i in range(16):
            a=i*tau/16
            m.rail([(X+5.74*cos(j*tau/32)*cos(a),Y+5.74*cos(j*tau/32)*sin(a),
                     150.29+6.56*sin(j*tau/32)) for j in range(9)],.067,RIM,5)
    m.column(X,Y,156.74,.32,.84,RIM,8,.12)


def build(m):
    bank(m)
    offices(m,-1.27,-.64,21.47,57.96,26.68,69.88,13)
    offices(m,-1.37,-1.32,18.43,52.28,69.82,81.07,3)
    offices(m,-.35,-2.14,15.66,46.21,81,87.7,2)
    offices(m,X,Y,11.67,24.95,87.63,118.46,9)
    # Project the short sides of the cruciform shaft beyond the main slab.
    for x in (-9.36,4.75):
        m.box(x,Y,87.45,2.61,11.72,31,BUFF,top=SLATE)
        for side in m.walls(rectangle(x,Y,2.61,11.72)):
            if side.length<7 or (side.a[0]-x)*(x-X)<0:
                continue
            for j in range(9):
                side.row(4,88.29+j*3.39,2.22,1.64,SASH,.51,.1)
            side.box(side.length/2,117.95,side.length+.4,.49,.57,LINTEL,.12)
    lantern(m)
