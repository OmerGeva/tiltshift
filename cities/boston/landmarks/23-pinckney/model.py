"""23 Pinckney Street, a mansarded brick rowhouse on the north side of the street.

Outline, eaves, roof planes, bulkhead and chimney follow the Boston 3D survey.
Openings, ironwork, rear decks and small roof fittings are drawn by eye.
"""
from art import ashlar, brick, glass, shingle, warm

PLACE=dict(name="23 Pinckney Street",group="building",
           at=[-71.0660040469,42.3589472116],angle=-.29,
           view=[0,-4,10.5,19.75,43,-24],detail=70,replace=[[0,0,5,9]])

W,E,S,N=-4.64,4.6,-8.,8.01
EAVE,FRONT,BACK=17.34,20.51,19.81      # front eave, top of mansard, rear roof edge
SET=-7.08                              # the mansard leans back to this line
BRICK=brick("a9675a")
QUOIN="8f5349"
STONE="b27d6b"
GRANITE=ashlar("b9b2a8")
CREAM="efe5d0"
SASH="33343a"
IRON="2b2d33"
SLATE=shingle("5b606b")
ROOF="666a70"
PANE=glass("48586a")
LIT=warm("59606a")
WOOD="71402a"
IVY=("8a9866","97a572","7e8d5b")


def deck(y):
    return FRONT+(BACK-FRONT)*(y-SET)/(N-SET)


def sash(w,s,z,wide,h,on=False,rail=.52):
    """A cream frame, one pane and a dark meeting rail."""
    w.panel(s,z,wide+.24,h+.14,CREAM,.05)
    w.panel(s,z+.05,wide,h,LIT if on else PANE,.085)
    if w.model.detail:
        w.panel(s,z+.05+h*rail,wide,.08,SASH,.11)
        for d in (-1,1):
            w.panel(s+d*(wide/2-.03),z+.05,.06,h,SASH,.11)


def opening(w,s,z,wide,h,on=False):
    sash(w,s,z,wide,h,on)
    w.box(s,z-.17,wide+.42,.2,.17,STONE,.09)
    w.box(s,z+h+.14,wide+.5,.14,.32,STONE,.06)


def pair(w,s,z,wide,h,lit=(0,0)):
    for d,on in zip((-1,1),lit):
        sash(w,s+d*(wide/2+.1),z,wide,h,on)
    w.box(s,z-.17,2*wide+.7,.2,.17,STONE,.09)
    w.box(s,z+h+.14,2*wide+.75,.14,.36,STONE,.06)


def shell(m):
    # Mansard section: front wall, slate slope, gently falling flat roof.
    def side(x,flip):
        p=[(x,S,-1.6),(x,N,-1.6),(x,N,BACK),(x,SET,FRONT),(x,S,EAVE)]
        for i in range(1,4):
            t=(p[0],p[i],p[i+1])
            m.tri(*(t if flip else t[::-1]),BRICK)
    side(E,True)
    side(W,False)
    m.quad((W,S,-1.6),(E,S,-1.6),(E,S,EAVE),(W,S,EAVE),BRICK)
    m.quad((E,N,-1.6),(W,N,-1.6),(W,N,BACK),(E,N,BACK),BRICK)
    m.quad((W,S,EAVE),(E,S,EAVE),(E,SET,FRONT),(W,SET,FRONT),SLATE)
    m.quad((W,SET,FRONT),(E,SET,FRONT),(E,N,BACK),(W,N,BACK),ROOF)


def front(m):
    w=m.wall((W,S),(E,S))
    mid=w.length/2
    w.box(mid,-1.6,w.length+.1,.22,2.5,GRANITE,.02)
    # Shopfront-sized paired sash either side of the deep central entry.
    pair(w,2.02,1.62,1.13,2.28,(0,0))
    pair(w,7.35,1.62,1.02,2.28,(1,0))
    for s,wide in ((2.02,1.13),(7.35,1.02)):
        for d in (-1,1):
            w.box(s+d*(wide/2+.1),1.42,wide,.3,.24,IRON,.24)
            if m.detail:
                w.panel(s+d*(wide/2+.1),1.67,.055,2.28,SASH,.115)
    door=4.82
    w.panel(door,.45,1.36,3.55,CREAM,.14)
    w.panel(door-.15,.5,.86,2.35,WOOD,.17)
    w.panel(door-.15,1.45,.5,1.2,glass("4d4640"),.19)
    w.panel(door-.15,3.02,.86,.5,LIT,.17)
    w.box(door,-.4,1.7,.62,.62,GRANITE,.34)
    w.box(door,.22,1.36,.36,.24,GRANITE,.24)
    for d in (-1,1):
        w.box(door+d*.92,3.35,.4,.42,.78,STONE,.2)
    w.box(door,4.05,2.24,.46,.3,STONE,.22)
    if m.detail:
        for d in (-1,1):
            w.box(door+d*.56,3.78,.34,.4,.28,STONE,.2)
        w.box(door,4.0,.34,.56,.52,STONE,.26)
        w.box(door+.05,3.36,.17,.17,.32,warm("e8bd78"),.5)
    m.light(*w.xy(door,.7),3.3,2.6,"ffbf84")

    floors=((5.42,2.3),(9.35,2.15),(13.02,1.95))
    lit={(0,0),(1,3),(2,2)}
    for f,(z,h) in enumerate(floors):
        opening(w,1.28,z,.92,h,(f,0) in lit)
        pair(w,4.1,z,.95,h,((f,1) in lit,(f,2) in lit))
        opening(w,7.55,z,1.,h,(f,3) in lit)

    # Bracketed cornice under the slate.
    w.box(mid,16.05,w.length+.06,.16,.62,CREAM,.08)
    w.box(mid,16.95,w.length+.2,.72,.2,CREAM,.3)
    w.box(mid,17.15,w.length+.3,.86,.19,CREAM,.36)
    n=13 if m.detail else 7
    for i in range(n):
        w.box(.3+(w.length-.6)*i/(n-1),16.45,.17,.5,.5,CREAM,.26)

    for i,s in enumerate((1.45,4.62,7.79)):
        # Dormer cheeks run back into the slope.
        w.box(s,17.42,1.5,.86,2.36,CREAM,-.4)
        w.box(s,19.78,1.78,1.08,.17,CREAM,-.42,top="d9d3c4")
        w.panel(s,17.78,1.02,1.72,LIT if i==1 else PANE,.055)
        if m.detail:
            w.panel(s,18.62,1.02,.08,SASH,.08)

    if m.detail:
        for j in range(24):
            z=1.0+j*.62
            if z<15.7:
                for s in (.0,w.length):
                    a=.27 if j%2 else .19
                    w.box(s+(a if s==0 else -a),z,2*a,.12,.52,QUOIN,.05)
        for s in (2.02,7.35):
            for d in (-.6,.6):
                w.panel(s+d,.3,.66,.36,IRON,.15)
    escapes(m,w)
    return w


def escapes(m,w):
    """Iron landings across the west and middle bays, one at every upper floor."""
    lo,hi=.32,5.68
    for z,start in ((5.02,.1),(8.95,.1),(12.62,.1),(17.36,.12)):
        d=1.02 if z<17 else 1.2
        w.box((lo+hi)/2,z,hi-lo,d-start,.09,"555960",(d+start)/2)
        w.box((lo+hi)/2,z+.95,hi-lo,.05,.05,IRON,d)
        for s in (lo,hi):
            w.box(s,z+.95,.05,d-start,.05,IRON,(d+start)/2)
            w.box(s,z,.05,.05,.95,IRON,d)
        for i in range(4):
            s=lo+.25+(hi-lo-.5)*i/3
            if z<17:
                m.beam(w.pt(s,z-.75,.08),w.pt(s,z,d-.12),.035,IRON,4)
        n=36 if m.detail else 9
        for i in range(1,n):
            s=lo+(hi-lo)*i/n
            m.wire(w.pt(s,z+.09,d),w.pt(s,z+.95,d),.013 if m.detail else .02,IRON)
        if m.detail:
            for s in (lo,hi):
                for i in range(1,6):
                    q=start+(d-start)*i/6
                    m.wire(w.pt(s,z+.09,q),w.pt(s,z+.95,q),.013,IRON)


def ivy(m,front):
    """Creeper on the blank east wall, turning the corner around the windows."""
    e=m.wall((E,S),(E,N))
    edge=((0,15.6),(1.3,16.4),(2.1,15.3),(3.4,15.9),(4.3,14.1),(5.6,14.6),(6.5,12.4),
          (7.7,12.9),(8.6,10.1),(9.9,9.3),(10.7,6.6),(11.9,5.7),(12.8,2.4))
    for (a,p),(b,q) in zip(edge,edge[1:]):
        m.quad(e.pt(a,.2,.09),e.pt(b,.2,.09),e.pt(b,q,.09),e.pt(a,p,.09),IVY[0])
    # Loose clumps break up the sheet without a regular pattern.
    for i in range(64 if m.detail else 24):
        s=.75+(i*4.17)%10.6
        z=1.3+(i*5.83)%(14.6-s*.92)
        r=.3+.3*((i*7)%5)/4
        ring=[(s+r*x*(1+.25*((i+j)%3)),z+r*y*1.3) for j,(x,y) in
              enumerate(((.9,-.3),(.35,.8),(-.6,.65),(-.85,-.25),(-.1,-.9)))]
        c=e.pt(s,z,.15)
        for u,v in zip(ring,ring[1:]+ring[:1]):
            m.tri(c,e.pt(*v,.12),e.pt(*u,.12),IVY[1+i%2])
    L=front.length
    # The corner strip keeps clear of the east windows, with a few runners above the sills.
    inner=((3.95,8.95),(4.8,8.5),(7.2,8.62),(8.6,8.42),(11.3,8.64),(12.5,8.45),(14.6,8.62),(15.7,9.0))
    for (z,s),(y,t) in zip(inner,inner[1:]):
        m.quad(front.pt(s,z,.13),front.pt(L,z,.13),front.pt(L,y,.13),front.pt(t,y,.13),IVY[0])
    for s,z,r in ((6.35,5.1,.5),(6.2,6.3,.34),(6.5,8.35,.62),(7.3,8.5,.42),(8.05,8.45,.5),
                  (6.3,9.9,.4),(6.45,12.1,.5),(7.6,12.15,.36),(8.2,12.1,.4)):
        ring=[front.pt(s+r*x,z+r*y,.03) for x,y in ((-.95,-.2),(-.2,-.65),(.9,-.35),(.75,.5),(-.35,.7))]
        for i in range(1,4):
            m.tri(ring[0],ring[i],ring[i+1],IVY[1])


def rear(m):
    w=m.wall((E,N),(W,N))
    lit={1,4}
    for f,z in enumerate((1.0,4.95,8.85,12.6,16.25)):
        h=2.2
        w.panel(3.0,z,2.9,h+.14,CREAM,.05)
        for d in (-1,1):
            w.panel(3.0+d*.68,z+.05,1.26,h,LIT if f in lit and d<0 else PANE,.085)
        opening(w,7.3,z+.7,1.,1.55,f==2)
        if f:
            # Private decks, about 14 by 5 feet.
            w.box(3.0,z-.24,4.27,1.52,.16,"8a7a68",.8)
            w.box(3.0,z+.82,4.27,.06,.06,IRON,1.53)
            for s in (.9,5.1):
                w.box(s,z+.82,.06,1.5,.06,IRON,.78)
                w.box(s,z-.24,.09,.09,1.1,IRON,1.5)
                m.beam(w.pt(s,z-1.2,.05),w.pt(s,z-.24,1.3),.05,IRON,4)
            n=25 if m.detail else 9
            for i in range(1,n):
                s=.9+4.2*i/n
                m.wire(w.pt(s,z-.08,1.53),w.pt(s,z+.82,1.53),.013 if m.detail else .02,IRON)


def skylight(m,x,y,w,d):
    z=deck(y)-.05
    m.box(x,y,z,w,d,.27,"c9ccca",top=glass("8199a8"),bottom=False)


def roof(m):
    # Stair bulkhead: level at the west, sloping down toward the east wall.
    x0,x1,x2,y0,y1=-.39,.93,4.22,-.34,3.12
    top,low=22.29,20.72
    base=19.9
    side="7a7c7e"
    m.quad((x0,y0,top),(x1,y0,top),(x1,y1,top),(x0,y1,top),ROOF)
    m.quad((x1,y0,top),(x2,y0,low),(x2,y1,low),(x1,y1,top),ROOF)
    m.quad((x0,y1,base),(x0,y0,base),(x0,y0,top),(x0,y1,top),side)
    m.quad((x2,y0,base),(x2,y1,base),(x2,y1,low),(x2,y0,low),side)
    for y,flip in ((y0,False),(y1,True)):
        p=[(x0,y,base),(x2,y,base),(x2,y,low),(x1,y,top),(x0,y,top)]
        for i in range(1,4):
            t=(p[0],p[i],p[i+1])
            m.tri(*(t[::-1] if flip else t),side)
    def slope(x):return top+(low-top)*(x-x1)/(x2-x1)
    for y in (.62,2.12):
        for a,b,u,c in ((1.6,2.95,.5,"d6d8d5"),(1.72,2.83,.39,glass("8199a8"))):
            g=.05 if u==.5 else .08
            m.quad((a,y-u,slope(a)+g),(b,y-u,slope(b)+g),(b,y+u,slope(b)+g),(a,y+u,slope(a)+g),c)

    # East chimney, measured. Pots stay below the bulkhead.
    m.box(4.31,-4.37,20.2,.57,1.32,1.12,BRICK,bottom=False)
    m.box(4.31,-4.37,21.32,.68,1.42,.12,STONE)
    if m.detail:
        for y in (-4.75,-4.37,-3.99):
            m.column(4.31,y,21.44,.12,.3,"a9664e",7)

    skylight(m,-2.75,2.35,.8,1.35)
    skylight(m,-1.25,5.75,.9,1.7)
    m.box(-1.2,7.25,deck(7.25)-.05,1.9,.8,.3,"4b4641",bottom=False)
    # Condensers beside the rear edge and along the west side.
    for x,y in ((2.45,5.75),(3.2,5.75),(2.85,4.65),(-4.1,5.5),(-4.1,6.55)):
        z=deck(y)
        m.box(x,y,z-.05,.62,.78,.92,"a9aeb0",bottom=False)
        if m.detail:
            m.column(x,y,z+.875,.24,.03,"5b6064",10)
    for x,y in ((-3.6,.2),(-.75,.9),(3.35,-2.)):
        m.box(x,y,deck(y)-.05,.42,.42,.5,"a9aeb0",bottom=False)
    # Low metal edge around the membrane.
    for x in (W+.08,E-.08):
        m.beam((x,SET,FRONT+.05),(x,N,BACK+.05),.1,"8d9091",4)
    m.box(0,N-.08,BACK-.05,E-W,.18,.17,"8d9091",bottom=False)
    m.box(0,SET+.05,FRONT-.06,E-W,.2,.17,"8d9091",bottom=False)


def build(m):
    shell(m)
    w=front(m)
    ivy(m,w)
    rear(m)
    roof(m)
