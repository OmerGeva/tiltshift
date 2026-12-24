"""Richardson's Trinity Church at Copley Square. West is the porch end.

Local frame: +X runs from the porch to the apse, +Y towards Boylston Street.
"""
from math import tau, pi, sin, cos
from art import ashlar, shingle, standing_seam, rectangle, circle, along, glass, warm, metal, leaf, water
from details import hip, archway

PLACE = dict(name="Trinity Church", group="civic", order=7,
             at=[-71.07545498,42.35002530],angle=19.98,
             view=[-8,-6,22,18.42,57,105],replace=[[0,0,39,37]],detail=82)
SAND=ashlar("eccea9")
GRANITE=ashlar("ddb692")
RUST="8f5341"
COCOA="754237"
CAP=shingle("8a5b4b")
RED=shingle("bd5a38")
BORDER="d9a47c"
ROOF=standing_seam("6b797d")
SLATE=shingle("74848a")
PALE="b4b3aa"
PATINA=metal("729892")
SHADE=glass("3f4852")
PANE=warm("524343")
TOWER=(-3.45,-7.6)


# Small parts. Each draws only the faces that can be seen.

def band(w,s,z,length,h,tint,out=.16):
    """A projecting course with a face, a top and a soffit."""
    a,b=s-length/2,s+length/2
    m=w.model
    w.panel(s,z,length,h,tint,out)
    if m.detail:
        m.quad(w.pt(a,z+h,out),w.pt(b,z+h,out),w.pt(b,z+h,0),w.pt(a,z+h,0),tint)
        m.quad(w.pt(a,z,0),w.pt(b,z,0),w.pt(b,z,out),w.pt(a,z,out),tint)


def girdle(m,ring,courses):
    for w in m.walls(ring):
        for z,h,tint,out in courses:
            band(w,w.length/2,z,w.length+2*out,h,tint,out)


def checker(w,s,z,length,size=.56,rows=2,out=.07):
    """Alternating brown and buff blocks, or their average from far away."""
    if not w.model.detail:
        w.panel(s,z,length,size*rows,"b58a70",out)
        return
    n=round(length/size)
    d=length/n
    for i in range(n):
        for j in range(rows):
            if (i+j)%2:w.panel(s-length/2+(i+.5)*d,z+j*size,d,size,COCOA,out)


def opening(w,x,z,width,h,color=SHADE,out=.06,trim=RUST):
    fine=w.model.detail
    small=width<1.2
    n=(5 if small else 8) if fine else 3
    if fine or not small:w.arch(x,z,width+.6,h+.3,trim,out,n)
    w.arch(x,z+.12,width,h-.12,color,out+.06,n)
    if fine and not small:
        w.panel(x,z+.12,.1,h-.2,BORDER,out+.1)
        w.panel(x,z+h*.52,width,.13,trim,out+.11)
        w.panel(x,z-.22,width+.9,.26,BORDER,out+.08)


def casement(w,x,z,width,h,color=SHADE,out=.06):
    if w.model.detail or width>1.5:
        w.panel(x,z-.3,width+.7,h+.65,RUST,out)
    w.panel(x,z,width,h,color,out+.06)
    if w.model.detail:
        w.panel(x,z,.15,h,RUST,out+.1)
        w.panel(x,z+h*.66,width,.12,RUST,out+.11)


def roundel(w,x,z,r,out=.12,color=SHADE):
    n=10 if w.model.detail else 8
    def at(i,k,d):return w.pt(x+k*cos(tau*i/n),z+k*sin(tau*i/n),d)
    for i in range(n):
        w.model.tri(at(0,0,out),at(i,r*1.38,out),at(i+1,r*1.38,out),RUST)
        w.model.tri(at(0,0,out+.06),at(i,r,out+.06),at(i+1,r,out+.06),color)


def shaft(m,x,y,z,h,r,tint=BORDER):
    if not m.detail:
        m.column(x,y,z,r,h,tint,4,cap=False)
        return
    m.column(x,y,z,r*1.6,.3,COCOA,5,r,cap=False)
    m.column(x,y,z+.3,r,h-.72,tint,6,r*.88,cap=False)
    m.column(x,y,z+h-.42,r*.9,.42,COCOA,5,r*1.6,cap=False)


def gable(w,s,width,z,shoulder,peak,back,stone=GRANITE,roof=SLATE,out=.14,cross=False):
    """A gabled wall dormer with cheeks and a roof running back into the slope."""
    m=w.model
    a,b=s-width/2,s+width/2
    if shoulder>z:
        w.panel(s,z,width,shoulder-z,stone,out)
        m.quad(w.pt(a,z,-back),w.pt(a,z,out),w.pt(a,shoulder,out),w.pt(a,shoulder,-back),stone)
        m.quad(w.pt(b,z,out),w.pt(b,z,-back),w.pt(b,shoulder,-back),w.pt(b,shoulder,out),stone)
    m.tri(w.pt(a,shoulder,out),w.pt(b,shoulder,out),w.pt(s,peak,out),stone)
    m.quad(w.pt(a,shoulder,-back),w.pt(a,shoulder,out),w.pt(s,peak,out),w.pt(s,peak,-back),roof)
    m.quad(w.pt(b,shoulder,out),w.pt(b,shoulder,-back),w.pt(s,peak,-back),w.pt(s,peak,out),roof)
    if m.detail:
        k=max(.13,width*.024)
        m.rail([w.pt(a-.1,shoulder,out),w.pt(s,peak+.08,out),w.pt(b+.1,shoulder,out)],k,RUST,4)
        if cross:
            m.box(*w.xy(s,out),peak,.2,.2,1.15,COCOA)
            w.box(s,peak+.58,.78,.18,.2,COCOA,out)


def chamfered(x,y,w,d,c):
    a,b=w/2,d/2
    return [(x+u,y+v) for u,v in ((-a+c,-b),(a-c,-b),(a,-b+c),(a,b-c),(a-c,b),(-a+c,b),(-a,b-c),(-a,-b+c))]


def point(m,ring,z,x,y,top,tint):
    """A spire of plain triangles from any outline."""
    for a,b in zip(ring,ring[1:]+ring[:1]):
        m.tri((*a,z),(*b,z),(x,y,top),tint)


# The church

def crossing(m):
    x,y=TOWER
    walls=rectangle(x,y,16.3,16)
    m.prism(walls,16,40.8,SAND)
    girdle(m,walls,[(27.55,.4,RUST,.14),(33,.5,COCOA,.3),(40.25,.6,COCOA,.34)])
    for i,w in enumerate(m.walls(walls)):
        s=w.length/2
        # Paired lights below, then the recessed brownstone arcade.
        for k in (-1,0,1):
            for d in (-.72,.72):
                opening(w,s+k*3.9+d,28.5,.98,4,SHADE)
        w.panel(s,33.5,12.5,6.75,RUST,.07)
        opening(w,s,34.3,2.5,5.6,PANE,.13,BORDER)
        for side in (-1,1):
            for j in range(3):
                a=s+side*(2.45+1.5*j)
                lit=(i+j+side)%3==0
                opening(w,a,34.3,.95,2.3,SHADE,.13,COCOA)
                opening(w,a,37.2,.95,2.65,PANE if lit else SHADE,.13,COCOA)
            if m.detail:
                for a in (1.68,3.2,4.7,6.2):
                    m.column(*w.xy(s+side*a,.2),33.5,.18,6.6,BORDER,4,cap=False)
        if m.detail:
            band(w,s,36.85,12.4,.26,BORDER,.32)
        gable(w,s,4.3,40.8,43.1,46.3,3,SAND,RED,.34,True)
        roundel(w,s,43.9,.62,.42)
        for j in (-1,0,1):
            w.arch(s+j*1.12,41.15,.72,1.45,SHADE,.42,4 if m.detail else 3)
        if m.detail:band(w,s,42.75,4.2,.2,RUST,.44)
    # The tile spire has eight faces. Round turrets fill its cut corners.
    eaves=chamfered(x,y,17,16.7,3)
    point(m,eaves,40.85,x,y,58.13,RED)
    for a in eaves:
        if m.detail:
            m.beam((*a,40.95),(x,y,58.15),.15,CAP,3)
            for j in range(1,6):
                u,v=along(a,(x,y),j/6.3)
                z=40.95+17.2*j/6.3
                m.column(u,v,z,.2,.68,CAP,3,0)
    for a,b,r,top,peak in ((-10.95,-14.85,1.62,41.4,45.3),(-10.95,-.2,1.62,41.4,45.3),
                           (3.8,-14.6,1.7,41.4,45.3),(3.85,-.45,1.95,43.6,48.3)):
        n=10 if m.detail else 7
        stair=r>1.9
        m.column(a,b,18,r,top-18,SAND,n,cap=False)
        for z in (23.6,28.2,33,37.6,top-.5) if m.detail else (28.2,37.6):
            m.column(a,b,z,r+.16,.45,COCOA,n,r,cap=False)
        m.column(a,b,top,r+.24,peak-top,CAP,n,0)
        if m.detail:
            m.column(a,b,peak-.35,.2,.75,COCOA,5,.07)
        if stair:
            # The north-east turret climbs higher and opens under its cap.
            for q in m.walls(circle(a,b,r,8,pi/8)):
                q.arch(q.length/2,38.7,.7,4,SHADE,.12,5 if m.detail else 3)
    m.column(x,y,57.9,.42,.7,PATINA,8,.2)
    m.column(x,y,58.5,.12,3.3,"605145",6)
    m.box(x,y,60.55,.16,1.9,.18,metal("eec785"))


def west_tower(m,y,d):
    x=-26.1
    ring=rectangle(x,y,7.8,d)
    m.prism(ring,0,23.8,SAND)
    girdle(m,ring,[(0,1.5,RUST,.12),(12.7,.45,RUST,.12),(20.6,.24,RUST,.09),(23.1,.75,COCOA,.4)])
    for i,w in enumerate(m.walls(ring)):
        inner=i==(2 if y<-7 else 0)
        s=w.length/2
        if i==1 or inner:continue
        checker(w,s,21,w.length,.78,2)
        for side in (-1,1):
            opening(w,s+side*1.3,14.2,1.55,5.8,SHADE)
            if i!=3:opening(w,s+side*1.3,3.6,1.2,3.6,SHADE)
        if m.detail:
            shaft(m,*w.xy(s,.2),14,4.4,.17)
    # An eight-sided belfry, four tourelles and a stone spire.
    belfry=chamfered(x,y,6.8,d-.8,1.7)
    m.prism(belfry,23.8,28.2,GRANITE)
    for w in m.walls(rectangle(x,y,6.8,d-.8)):
        s=w.length/2
        gable(w,s,2.9,23.85,28,30.6,1.7,GRANITE,CAP,.1)
        if m.detail:
            for side in (-1,1):opening(w,s+side*.55,24.6,.68,3.1,SHADE,.16)
        else:w.arch(s,24.6,1.7,3.3,SHADE,.2,3)
    point(m,chamfered(x,y,7.4,d-.2,1.9),28.2,x,y,36.7,CAP)
    for a,b in rectangle(x,y,6.5,d-1.1):
        k=6 if m.detail else 4
        m.column(a,b,23.8,.62,3.9,RUST,k,cap=False)
        m.column(a,b,27.7,.8,2.6,CAP,k,0)
    if m.detail:
        m.edge(chamfered(x,y,7.4,d-.2,1.9),28.2,.13,COCOA,4)
        m.column(x,y,36.4,.3,.9,COCOA,5,.12)


def front(m):
    """The five tall bays between the towers. The outer two are blind."""
    m.box(-28.85,-7.6,0,2.3,16.1,23.8,SAND,top=PALE)
    w=m.wall((-30,.45),(-30,-15.65))
    s=w.length/2
    band(w,s,23.1,w.length,.75,COCOA,.36)
    band(w,s,22.1,w.length,.2,RUST,.14)
    band(w,s,12.7,w.length,.45,RUST,.14)
    w.panel(s,20.75,w.length,1.35,SAND,.05)
    if m.detail:
        # Zigzag course, then a frieze of small square panels.
        n=26
        d=w.length/n
        for i in range(n):
            a=i*d
            m.tri(w.pt(a,20.85,.09),w.pt(a+d,20.85,.09),w.pt(a+d/2,21.95,.09),COCOA)
            w.panel(a+d/2,22.45,d*.62,.42,COCOA,.09)
    for j in range(5):
        a=s+(j-2)*2.85
        blind=j in (0,4)
        if blind:w.arch(a,13.3,2.05,7,RUST,.13,8 if m.detail else 3)
        else:opening(w,a,13.3,2.05,7,PANE,.07)
    for j in range(6):
        shaft(m,*w.xy(s+(j-2.5)*2.85,.3),13.15,5.3,.25)
    gable(w,s,4.4,23.85,23.85,26.3,1.6,GRANITE,CAP,.3,True)


def transept(m):
    x,y,w0,d0=-3.55,-7.9,17.9,37.2
    ring=rectangle(x,y,w0,d0)
    m.prism(ring,0,17.6,SAND,cap=False)
    a,b=x-w0/2-.25,x+w0/2+.25
    south,north=y-d0/2,y+d0/2
    ridge=27.3
    m.quad((b,south,17.5),(b,north,17.5),(x,north,ridge),(x,south,ridge),SLATE)
    m.quad((a,north,17.5),(a,south,17.5),(x,south,ridge),(x,north,ridge),SLATE)
    if m.detail:m.beam((x,south,ridge+.08),(x,north,ridge+.08),.16,PATINA,4)
    for i,w in enumerate(m.walls(ring)):
        s=w.length/2
        if i%2:
            # Side returns beside the nave and the chancel.
            for side in (-1,1):
                p=s+side*13.95
                for z,h,tint in ((0,1.5,RUST),(9.3,.4,RUST),(17,.55,COCOA)):
                    band(w,p,z,9.3,h,tint)
                if i==1:continue
                checker(w,p,7.9,9.2)
                for d in (-1,1):
                    opening(w,p+d*1.75,3,1.4,3.3,SHADE)
                    opening(w,p+d*1.75,10.6,1.8,5.4,PANE if (side+d)==0 else SHADE)
            continue
        m.tri(w.pt(0,17.6),w.pt(w.length,17.6),w.pt(s,ridge+.35),SAND)
        for z,h,tint in ((0,1.5,RUST),(9.3,.4,RUST),(17.6,.4,RUST)):
            band(w,s,z,w.length+.3,h,tint)
        checker(w,s,7.9,w.length)
        for j in (-1,0,1):
            opening(w,s+j*3.9,10.3,2.15,7.7+(1-abs(j))*.6,PANE,.2)
            for d in (-.6,.6):
                casement(w,s+j*3.9+d,3.2,.95,2.7,SHADE)
        roundel(w,s,21.7,1.3)
        band(w,s,24.55,5.5,.3,RUST,.1)
        if m.detail:
            m.rail([w.pt(-.2,17.6,0),w.pt(s,ridge+.45,0),w.pt(w.length+.2,17.6,0)],.3,RUST,4)
            for j in (-.5,.5):shaft(m,*w.xy(s+j*3.9,.22),10.1,6,.2)
        for e in (.35,w.length-.35):
            m.column(*w.xy(e,0),0,.75,19.6,GRANITE,6,cap=False)
            m.column(*w.xy(e,0),19.6,.9,2,CAP,6,0)
        m.box(*w.xy(s,0),ridge+.3,.3,.3,1.1,COCOA)


def nave(m):
    ring=[(-28,-16.5),(-11.6,-16.5),(-11.6,1.4),(-28,1.4)]
    m.prism(ring,0,17.7,SAND,cap=False)
    m.quad((-28,-16.75,17.6),(-11,-16.75,17.6),(-11,-7.55,26.8),(-28,-7.55,26.8),SLATE)
    m.quad((-11,1.65,17.6),(-28,1.65,17.6),(-28,-7.55,26.8),(-11,-7.55,26.8),SLATE)
    if m.detail:m.beam((-28,-7.55,26.9),(-11.6,-7.55,26.9),.16,PATINA,4)
    for w,s in ((m.wall((-22.2,-16.5),(-12.5,-16.5)),4.85),(m.wall((-12.5,1.4),(-22.2,1.4)),4.85)):
        south=w.a[1]<-7
        band(w,s,17.05,9.7,.55,COCOA)
        band(w,s,10.75,9.7,.35,RUST)
        for j in (-1,1):
            opening(w,s+j*2.4,11.3,1.95,5.1,PANE if j<0 else SHADE)
        if south:
            band(w,s,0,9.7,1.5,RUST)
            checker(w,s,7.9,9.7)
            for j in (-1,1):
                for d in (-.6,.6):casement(w,s+j*2.4+d,3.2,.95,2.7,SHADE)
    # Low aisle on the Boylston side.
    m.box(-17.35,3.05,0,9.7,3.3,9.7,SAND)
    m.quad((-12.5,4.95,9.7),(-22.2,4.95,9.7),(-22.2,1.4,10.65),(-12.5,1.4,10.65),SLATE)
    w=m.wall((-12.5,4.7),(-22.2,4.7))
    band(w,4.85,0,9.7,1.5,RUST)
    checker(w,4.85,7.9,9.7)
    for j in (-1,0,1):casement(w,4.85+j*2.8,3.2,1.6,2.9,PANE if j==1 else SHADE)


def apse(m):
    x,y,r=12.2,-7.55,9.05
    n=14
    arc=[(x+r*cos(pi*(i/n-.5)),y+r*sin(pi*(i/n-.5))) for i in range(n+1)]
    ring=[(4,y-r)]+arc+[(4,y+r)]
    m.prism(ring,0,18.1,SAND,cap=False)
    k=(r+.3)/r
    lip=[(x+(a-x)*k,y+(b-y)*k) for a,b in arc]
    top=(x,y,27.3)
    # One roof: a straight gable that turns into a half cone at the ridge end.
    m.quad((4,y-r*k,18),(*lip[0],18),top,(4,y,27.3),SLATE)
    m.quad((*lip[-1],18),(4,y+r*k,18),(4,y,27.3),top,SLATE)
    for a,b in zip(lip,lip[1:]):m.tri((*a,18),(*b,18),top,SLATE)
    for i in range(n):
        w=m.wall(arc[i],arc[i+1])
        s=w.length/2
        for z,h,tint in ((0,1.5,RUST),(8.6,.4,RUST),(15.95,.3,RUST),(17.5,.5,COCOA)):
            band(w,s,z,w.length+.05,h,tint,.14)
        checker(w,s,7.3,w.length,w.length/4)
        if i%2:opening(w,s,9.5,1.35,6,PANE if i%4==1 else SHADE)
        elif m.detail:casement(w,s,3.1,.9,2.6,SHADE)
        if m.detail:
            for d in (-.5,.5):w.panel(s+d,16.4,.55,.95,COCOA,.07)
    if m.detail:m.beam((4,y,27.4),top,.16,PATINA,4)


def annexes(m):
    """Low vestries and stair turrets in the angles beside the chancel."""
    # Clarendon and St James side.
    m.box(8.4,-21,0,6,9.4,13.1,SAND)
    m.quad((5.4,-25.95,13),(11.65,-25.95,13),(8.5,-22.8,17.4),(5.4,-22.8,17.4),SLATE)
    m.quad((11.65,-25.95,13),(11.65,-16.3,13),(8.5,-16.3,17.4),(8.5,-22.8,17.4),SLATE)
    m.quad((5.4,-22.8,17.4),(8.5,-22.8,17.4),(8.5,-16.3,17.4),(5.4,-16.3,17.4),SLATE)
    n=12 if m.detail else 8
    m.column(10.9,-23.6,0,2.2,13.1,SAND,n,cap=False)
    m.column(10.9,-23.6,13.05,2.45,2.9,SLATE,n,0)
    for z in (0,7.9,12.6):m.column(10.9,-23.6,z,2.32,1.2 if z==0 else .45,RUST,n)
    w=m.wall((5.4,-25.7),(11.4,-25.7))
    for z,h in ((0,1.2),(7.9,.45),(12.6,.5)):band(w,1.6,z,3.2,h,RUST)
    for z in (3,9.1):casement(w,1.7,z,1.4,2.6,PANE if z>5 else SHADE)
    # Garden side, ending in the eight-sided room at the cloister door.
    m.box(8.8,6,0,6.8,9.4,12.1,SAND)
    m.quad((12.3,1.2,12),(12.3,10.8,12),(7.5,7.6,16.8),(7.5,1.2,16.8),SLATE)
    m.tri((12.3,10.8,12),(5.4,10.8,12),(7.5,7.6,16.8),SLATE)
    m.quad((5.4,10.8,12),(5.4,1.2,12),(7.5,1.2,16.8),(7.5,7.6,16.8),SLATE)
    m.box(15.15,3.5,0,5.9,4.4,9.2,SAND)
    m.box(15.15,3.5,9.2,6.2,4.7,.4,RUST,top=SLATE)
    m.column(19.3,2,0,1.3,7.4,SAND,n,cap=False)
    m.column(19.3,2,7.35,1.5,2.8,SLATE,n,0)
    c=circle(13.4,9.2,2.8,8,pi/8)
    m.prism(c,0,12.1,SAND,cap=False)
    m.column(13.4,9.2,12.05,3.1,2.9,SLATE,8,0,phase=pi/8)
    girdle(m,c,[(0,1.3,RUST,.12),(11.4,.65,COCOA,.16)])
    for i,w in enumerate(m.walls(c)):
        if i in (0,1,2,7):casement(w,w.length/2,6,1,2.9,PANE if i==1 else SHADE)
    if m.detail:m.column(13.4,9.2,14.7,.26,.8,PATINA,6,.14)


# Porch

def porch(m):
    w=m.wall((-34.89,7.42),(-34.89,-22.04))
    s=w.length/2
    m.box(-32.3,-7.32,.11,6.34,29.77,.62,GRANITE)
    for j in range(4):
        w.box(s,.13+.148*j,29.7,1.92-.39*j,.151,GRANITE,.89-.195*j)
    for i,dx in enumerate((-11.66,0,11.66)):
        r=2.85 if i==1 else 1.94
        h=6.39 if i==1 else 5.6
        k=s+dx
        w.arch(k,.7,2*r,h+r-.9,"4b3630",-4.8,8 if m.detail else 4)
        w.panel(k,.76,2*r-.43,4.51,"7d4f39",-4.71)
        archway(w,k,h,r,.75,4.98,GRANITE,SAND,.25,12 if m.detail else 6)
        if m.detail:archway(w,k,h,r+.71,.19,.61,COCOA,SAND,.45,9)
        # Each gable now has a roof running back to the church wall.
        gable(w,k,r*2+2.3,h+r+.7,h+r+.7,h+r+3.2,4.7,GRANITE,PALE,.36,i==1)
        for side in (-1,1):
            a=k+side*(r+.47)
            w.box(a,.71,1.04,4.98,h-.71,RUST,-2.3)
            if m.detail:
                for off in (-.25,.25):
                    shaft(m,*w.xy(a+off,.31),.74,h-.78,.22)
                w.box(a,h-.52,1.21,.77,.52,SAND,.26)
        if m.detail:
            m.light(*w.xy(k,-1.45),4.92,9,"ffb061")
            m.light(*w.xy(k,.92),h+r,9,"ffab58")
    for sign in (-1,1):
        a=s+sign*6.51
        w.box(a,.71,5.14,4.93,1.41,SAND,-2.36)
        w.box(a,6.49,5.24,5.11,2.17,RUST,-2.34)
        for j in range(4):
            shaft(m,*w.xy(a+(j-1.5)*1.25,.063),2.12,4.4,.24,GRANITE)
        if m.detail:
            # Small blind arcade above the lintel.
            for j in range(5):w.arch(a+(j-2)*.92,6.95,.62,1.4,BORDER,.28,4)
    m.box(-32.45,-7.34,9.18,5.3,29.32,.62,PALE)
    # Arched ends towards Boylston and St James.
    for e in (m.wall((-30.2,7.28),(-34.9,7.28)),m.wall((-34.9,-21.9),(-30.2,-21.9))):
        e.arch(2.35,.75,3.1,6.3,GRANITE,.07,6 if m.detail else 4)
        e.arch(2.35,.75,2.3,5.75,"4b3630",.13,8 if m.detail else 4)
        band(e,2.35,8.45,4.7,.6,COCOA,.2)


# Parish house and cloister

def colonnade(m,a,b):
    """Raised brownstone columns below a checkered lintel."""
    w=m.wall(a,b)
    s=w.length/2
    w.box(s,0,w.length,.5,1.25,RUST,-.25)
    w.box(s,5,w.length,.5,2.3,RUST,-.25)
    checker(w,s,5.75,w.length,.5)
    n=max(2,round(w.length/(2.15 if m.detail else 2.8)))
    for i in range(n+1):
        shaft(m,*w.xy(.25+(w.length-.5)*i/n,-.25),1.2,3.85,.2,COCOA if i%2 else RUST)


def cloister(m):
    e=7.25
    # South and east walks turn one corner. The west walk meets the stair.
    m.quad((17.6,3,e),(31.95,3,e),(29.5,5.5,9.6),(17.6,5.5,9.6),SLATE)
    m.quad((27,7.85,e),(17.6,7.85,e),(17.6,5.5,9.6),(29.5,5.5,9.6),SLATE)
    m.quad((31.95,3,e),(31.95,16.6,e),(29.5,16.6,9.6),(29.5,5.5,9.6),SLATE)
    m.quad((27,16.6,e),(27,7.85,e),(29.5,5.5,9.6),(29.5,16.6,9.6),SLATE)
    m.quad((12.4,10.7,e),(12.4,21.6,e),(9.85,21.6,9.9),(9.85,10.7,9.9),SLATE)
    m.quad((7.3,21.6,e),(7.3,10.7,e),(9.85,10.7,9.9),(9.85,21.6,9.9),SLATE)
    m.tri((7.3,10.7,e),(12.4,10.7,e),(9.85,10.7,9.9),SAND)
    for a,b in (((18.1,3.2),(31.7,3.2)),((31.7,3.2),(31.7,16.6)),((27.2,7.6),(18.1,7.6)),
                ((27.2,16.6),(27.2,7.6)),((7.5,21.6),(7.5,10.7)),((12.2,11.9),(12.2,16.6))):
        colonnade(m,a,b)
    if m.detail:
        for p in (((17.6,5.5,9.7),(29.5,5.5,9.7)),((29.5,5.5,9.7),(29.5,16.6,9.7)),((9.85,10.7,10),(9.85,21.6,10))):
            m.beam(*p,.12,PATINA,4)
    # Planted court with its little eight-sided basin.
    m.cap([(12.6,12),(16.2,8),(26.7,8),(26.7,16.5),(12.6,16.5)],.16,leaf("6f9b55"))
    m.column(20.5,12.2,.16,1.35,.42,BORDER,8,cap=water("64b4bd"))
    if m.detail:
        for a,b,r in ((15,14.7,1),(17.2,10.1,.9),(24.9,14.8,1.05),(24.7,9.8,.9)):
            m.dome(a,b,.15,r,r*1.1,leaf("558547"),7,3)
        m.light(20.5,5.4,4.4,8,"ffb76b")
        m.light(29.5,11,4.4,8,"ffb76b")
        m.light(9.8,15,4.4,8,"ffb76b")


def stair(m):
    """The covered outdoor stair, stepping down the garden front."""
    x,r=7.5,2.6
    corner=[(x+r+r*cos(pi/2+pi/2*i/5),32.2-r+r*sin(pi/2+pi/2*i/5)) for i in range(6)]
    ring=[(x,21.6),(10.9,21.6),(10.9,32.2)]+corner
    m.prism(ring,0,12.1,SAND)
    m.quad((10.9,21.6,12.95),(10.9,32.3,12.95),(x-.2,29.6,12.15),(x-.2,21.5,12.15),SLATE)
    for w in m.walls(ring):
        if w.a[0]>10 and w.b[0]>10:continue
        band(w,w.length/2,0,w.length+.1,1.35,RUST,.12)
        band(w,w.length/2,11.4,w.length+.1,.75,COCOA,.24)
    m.column(x+r,32.2-r,12.1,2.3,2,SLATE,10 if m.detail else 6,0)
    for a,b in zip(corner,corner[1:]):
        # Open landing at the head of the stair.
        w=m.wall(a,b)
        w.panel(w.length/2,7.3,w.length,3.9,"42322f",.08)
        shaft(m,*w.xy(0,.12),7.2,4.1,.17,RUST)
    w=m.wall((x,32.2-r),(x,21.6))
    step=1.27
    for i in range(6):
        s=.15+(i+.5)*step
        z=7.2-.93*i
        top=11.1-.93*max(0,i-.6)
        w.panel(s,z-.5,step+.02,top-z+1.1,RUST,.07)
        w.panel(s,z,step+.02,top-z,"42322f",.13)
        shaft(m,*w.xy(s-step/2,.17),z,top-z,.15,RUST)
    casement(w,1.4,2.5,1.6,2.7,PANE)


def parish(m):
    house=[(10.8,16.6),(31.7,16.6),(31.7,36.6),(23.3,36.6),(23.3,32.2),(10.8,32.2)]
    m.prism(house,0,14.7,SAND,cap=False)
    hip(m,21.25,24.4,14.6,21.5,16.2,10.2,SLATE,12.1)
    e,p=14.6,20.5
    m.quad((32,24.5,e),(32,36.9,e),(27.5,32.2,p),(27.5,24.5,p),SLATE)
    m.quad((23,36.9,e),(23,24.5,e),(27.5,24.5,p),(27.5,32.2,p),SLATE)
    m.tri((32,36.9,e),(23,36.9,e),(27.5,32.2,p),SLATE)
    girdle(m,house,[(0,1.35,RUST,.12),(7.3,.4,RUST,.1),(14,.7,COCOA,.3)])
    south,east,north,inner,garden,west=m.walls(house)
    # Stone wall dormers with a round light above paired windows.
    for w,s,shoulder,peak,back in ((south,8.9,17.6,21.2,5),(west,7.75,17.4,21.2,3.6),
                                    (east,7.85,17.6,20.9,3.6),(garden,3.6,17,20.4,4.8)):
        gable(w,s,4.4,14,shoulder,peak,back)
        for d in (-.8,.8):casement(w,s+d,14.9,1.15,2,PANE if w is west and d<0 else SHADE,.2)
        roundel(w,s,shoulder+1.2,.55,.22)
    # Louvred gablets close both ends of the high ridge.
    for a,b in (((15.1,25.9),(15.1,23)),((27.3,23),(27.3,25.9))):
        gable(m.wall(a,b),1.45,2.9,23,23,25.1,1.5,COCOA,SLATE,.3)
    for w,stops in ((south,(2.8,6.9,10.9,15)),(east,(2.6,7.85,13,17)),(north,(2.3,6.1)),
                    (garden,(2.2,6,9.8)),(inner,(2.2,))):
        for j,s in enumerate(stops):
            for floor,z in enumerate((2.5,9)):
                if w is south and floor==0 and j==3:continue
                on=(3*j+5*floor+round(w.length))%7==0
                casement(w,s,z,1.95,3.2 if floor==0 else 3.6,PANE if on else SHADE)
    for x,y,a,b,z in ((22.95,17.2,1.8,1.1,22),(16.7,31.6,2.2,.8,19),(32.1,34.1,.9,3.2,17.2),(11.2,20.3,.9,1.8,18.4)):
        m.box(x,y,10,a,b,z-10,RUST)
        m.box(x,y,z,a+.3,b+.3,.35,COCOA)


def build(m):
    nave(m)
    transept(m)
    apse(m)
    annexes(m)
    front(m)
    west_tower(m,-18.85,6.5)
    west_tower(m,3.5,6.2)
    porch(m)
    crossing(m)
    parish(m)
    stair(m)
    cloister(m)
    if m.detail:
        for x in (-30,-19,-8,3):
            m.light(x,-27.6,5.5,12,"ffb76b")
