"""Appleton-Parker Houses, 39 and 40 Beacon Street.

Twin 1821 bowfront town houses by Alexander Parris, with a later fourth floor,
rear wings and roof decks. +X runs east along the facade and +Y north to the
lane. Heights below are survey elevations (NAVD 88). `up` moves them to the
pavement at the party wall.
"""
from math import asin, cos, pi, sin, sqrt
from art import brick, glass, lit, metal, rectangle, warm, window
from details import planter, shrub

PLACE=dict(name="Appleton–Parker Houses",group="building",
           at=[-71.06624122,42.35700537],angle=16.06,
           view=[0,5,9,19.55,57,-38],detail=88,
           # Three survey volumes: shared front block, then the wings of 40 and 39.
           replace=[[0,7.6,26.8,15.4],[-4.8,25.6,8.6,20.4],[11.1,25.6,6.5,20.6]],
           clear=[[0,-1.2,26.8,2.4],[3.9,25.6,7.6,20.4]])

GROUND=15.95
BRICK=brick("b86f5c")
REAR=brick("ab6d5b")
STACK=brick("9a5546")
TRIM="efe7d6"
CORNICE="d8ccb5"
SHADE="b9ab94"
WHITE="f8f4e9"
IRON="2c3235"
GRATE="737a7b"
SASH="252b2f"
PANE=glass("44525d")
ROOF="6d7275"
SLATE="5b6165"
COPPER="8dbba5"
WOOD="b5a48b"
TEAK="82664f"
PAVING="c9b397"
HVAC="aeb4b4"
GRANITE="b5b0a6"
LEAF="5d8a4c"

W=13.4                     # half of the shared front
BOW,SPAN,SAG=10.05,2.65,1.15
RAD=(SPAN**2+SAG**2)/(2*SAG)
DOOR,WINDOW=5.5,2.1        # bays, mirrored about the party wall
BALCONY=(21.45,25.75,29.72)


def up(z): return z-GROUND


def bow(x,out=0,n=8):
    """Points along one curved bay, west to east."""
    r=RAD+out
    a=asin(min(1,sqrt(r*r-(RAD-SAG+out)**2)/r))
    return [(x+r*sin(-a+2*a*i/n),RAD-SAG-r*cos(-a+2*a*i/n)) for i in range(n+1)]


def front(out=0,n=8):
    return [(-W,-out),*bow(-BOW,out,n),*bow(BOW,out,n),(W,-out)]


def band(m,z,h,out,paint,back=.25):
    """A string course that follows both bows. The wall hides its back."""
    m.prism(front(out,8 if m.detail else 5)+[(W,back),(-W,back)],up(z),up(z+h),paint,bottom=True)


def block(m,x0,x1,y0,y1,z,top,paint,cap=None):
    m.box((x0+x1)/2,(y0+y1)/2,up(z),x1-x0,y1-y0,top-z,paint,top=cap,bottom=False)


def coping(m,x0,x1,y0,y1,z,top,paint=BRICK):
    block(m,x0,x1,y0,y1,z,top,paint,GRANITE)


def tangent(m,x,a):
    """A short wall touching a bow at angle a from its crown."""
    px,py=x+RAD*sin(a),RAD-SAG-RAD*cos(a)
    return m.wall((px-cos(a),py-sin(a)),(px+cos(a),py+sin(a)))


def sash(w,s,z,wide,high,lamp=None,stone=True,fret=False,bars=True):
    """Six-over-six sash. A few rooms are lit, the same at both scales."""
    m=w.model
    z=up(z)
    w.panel(s,z,wide,high,lamp or PANE,.075)
    if stone and not m.detail:
        w.panel(s,z+high+.05,wide+.34,.24,TRIM,.1)
        w.panel(s,z-.14,wide+.3,.14,TRIM,.1)
    elif stone:
        w.box(s,z+high+.05,wide+.34,.12,.24,TRIM,.06)
        w.box(s,z-.14,wide+.3,.2,.14,TRIM,.1)
    if not m.detail:
        return
    for d in (-1,1):
        w.box(s+d*(wide/2+.03),z,.09,.11,high,SASH,.055)
    w.box(s,z+high-.03,wide+.15,.11,.08,SASH,.055)
    w.panel(s,z+high/2-.045,wide,.09,SASH,.1)
    if bars:
        for d in (-1,1):
            w.panel(s+d*wide/6,z,.035,high,SASH,.092)
            w.panel(s,z+high*(.5+d*.25)-.018,wide,.036,SASH,.09)
    if fret:
        # Shouldered ends and a raised centre suggest the carved Greek key.
        for d in (-1,1):
            w.box(s+d*(wide/2+.1),z+high-.05,.17,.16,.4,TRIM,.08)
        w.box(s,z+high+.1,.42,.17,.24,TRIM,.085)


def facade(m):
    wall=m.wall((-W,0),(W,0))
    floors=[(18.05,2.25,1.12),(21.78,2.72,1.1),(26.05,2.12,1.06),(30.1,2.02,1.04)]
    occupied={(0,3):"ffd79a",(1,0):"ffcf8d",(1,5):"ffdca8",(2,2):"ffc988",(3,6):"ffd598",(2,7):"ffd091"}
    for level,(z,h,w) in enumerate(floors):
        bays=[(tangent(m,-BOW,-.36),1),(tangent(m,-BOW,.36),1)]
        bays+=[(wall,W+x) for x in (-DOOR,-WINDOW,WINDOW,DOOR)]
        bays+=[(tangent(m,BOW,a),1) for a in (-.47,0,.47)]
        for i,(face,s) in enumerate(bays):
            if level==0 and i in (2,5):
                continue
            tint=occupied.get((level,i))
            sash(face,s,z,w,h,warm(tint) if tint else None,fret=level in (0,1,2))
    # Low windows of the raised basement.
    for x in (-WINDOW,WINDOW):
        wall.panel(W+x,up(16.85),1.05,.5,PANE,.06)

    band(m,17.42,.2,.07,TRIM)
    # Parris's original cornice became the sill of the later fourth floor.
    band(m,28.86,.2,.1,CORNICE)
    band(m,29.3,.22,.42,CORNICE)
    band(m,32.4,.55,.09,TRIM)
    band(m,32.95,.17,.3,CORNICE)
    band(m,33.12,.16,.5,TRIM)
    if m.detail:
        path=front(.22)
        for (x0,y0),(x1,y1) in zip(path,path[1:]):
            face=m.wall((x0,y0),(x1,y1))
            n=max(1,round(face.length/.62))
            for i in range(n):
                face.box(face.length*(i+.5)/n,up(29.06),.17,.36,.24,SHADE,0)
    # Rainwater pipe and the stone pier at the shared fire wall.
    m.box(0,-.09,up(17),.15,.18,15.3,IRON)
    m.box(0,-.3,up(32.4),.5,.7,2.25,TRIM)
    if m.detail:
        for x in (-.42,.42):
            m.box(x,-.2,up(31.7),.34,.36,.4,COPPER)
        m.box(0,-.2,up(28.45),.5,.38,.5,IRON)


def balustrade(m):
    path=front(.12,8 if m.detail else 5)
    band(m,33.28,.18,.24,COPPER)
    # Only the handrail: the bows stay open behind it.
    k=8 if m.detail else 5
    m.prism(front(.24,k)+front(-.04,k)[::-1],up(34.24),up(34.4),COPPER,bottom=True)
    for (x0,y0),(x1,y1) in zip(path,path[1:]):
        face=m.wall((x0,y0),(x1,y1))
        L=face.length
        if L>4:
            # Straight bays alternate solid copper panels and open balusters.
            cuts=[(0,.05,1),(.05,.28,0),(.28,.38,1),(.38,.62,0),(.62,.72,1),(.72,.95,0),(.95,1,1)]
        else:
            cuts=[(0,1,0)] if L>.5 else [(0,1,1)]
        for a,b,solid in cuts:
            s,width=L*(a+b)/2,L*(b-a)
            if solid:
                face.box(s,up(33.44),width,.24,.82,COPPER)
            elif m.detail:
                n=max(2,round(width/.27))
                for i in range(n):
                    x,y=face.xy(L*a+width*(i+.5)/n)
                    m.column(x,y,up(33.44),.075,.82,WHITE,4,cap=False)
            else:
                face.box(s,up(33.44),width,.1,.82,"d9e0d5")
    for x in (-W+.25,-BOW-SPAN-.05,-BOW+SPAN+.05,BOW-SPAN-.05,BOW+SPAN+.05,W-.25):
        m.box(x,-.14,up(33.3),.42,.42,1.14,COPPER)


def iron(m):
    """Three continuous cast-iron galleries across both houses."""
    for k,z in enumerate(BALCONY):
        out=.95 if k<2 else .62
        band(m,z-.05,.05,out,GRATE)
        path=front(out-.05,8 if m.detail else 5)
        pts=[(-W+.05,0),(-W+.05,path[0][1]),*path[1:-1],(W-.05,path[-1][1]),(W-.05,0)]
        rail=[(*p,up(z+.98)) for p in pts]
        m.rail(rail,.024,IRON,4 if m.detail else 3)
        if not m.detail:
            continue
        m.rail([(x,y,up(z+.12)) for x,y in pts],.018,IRON,3)
        m.rail([(x,y,up(z+.8)) for x,y in pts],.014,IRON,3)
        for a,b in zip(pts,pts[1:]):
            L=sqrt((b[0]-a[0])**2+(b[1]-a[1])**2)
            n=max(1,round(L/.36))
            for i in range(n):
                t=(i+.5)/n
                x,y=a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t
                m.wire((x,y,up(z)),(x,y,up(z+.97)),.009,IRON)
        if k<2:
            for (x0,y0),(x1,y1) in zip(front(0)[::2],front(out-.12)[::2]):
                m.beam((x0,y0,up(z-.62)),(x1,y1,up(z-.1)),.035,IRON,4)
            for x in (-DOOR,-WINDOW,WINDOW,DOOR):
                for d in (-.75,.75):
                    m.beam((x+d,0,up(z-.62)),(x+d,-out+.12,up(z-.1)),.035,IRON,4)


def portico(m,x,door):
    """Flat-roofed Ionic porch, two round columns between square posts."""
    floor,top=17.38,20.55
    pavement=15.72 if x<0 else 16.1
    block(m,x-1.62,x+1.62,-1.66,0,15.2,floor,GRANITE)
    n=7
    for i in range(n):
        z=floor-(floor-pavement)*(i+1)/n
        if i<n-1:
            block(m,x-.95,x+.95,-1.66-.21*(i+1),-1.66-.21*i,15.1,z,GRANITE)
    wall=m.wall((-W,0),(W,0))
    s=W+x
    wall.panel(s,up(floor),2.5,3.12,WHITE,.04)
    wall.panel(s,up(floor),1.04,2.25,door,.09)
    for d in (-1,1):
        wall.panel(s+d*.86,up(floor+.35),.34,1.9,glass("6d7a80"),.09)
    # Segmental leaded fanlight.
    c=wall.pt(s,up(floor+2.36),.09)
    arc=[wall.pt(s+1.02*cos(pi*i/8),up(floor+2.36+.56*sin(pi*i/8)),.09) for i in range(9)]
    for a,b in zip(arc,arc[1:]):
        m.tri(c,a,b,warm("ffdda3"))
    k=12 if m.detail else 6
    for d in (-1,1):
        m.box(x+d*1.38,-1.36,up(floor),.34,.34,top-floor,WHITE)
        m.box(x+d*1.38,-.12,up(floor),.34,.24,top-floor,WHITE)
        m.column(x+d*.8,-1.36,up(floor),.18,top-floor-.12,WHITE,k,.15)
        if m.detail:
            m.box(x+d*.8,-1.36,up(floor),.46,.46,.14,WHITE)
            m.box(x+d*.8,-1.36,up(top-.12),.42,.36,.12,WHITE)
            for e in (-1,1):
                # Volutes of the Ionic capital.
                m.beam((x+d*.8+e*.2,-1.56,up(top-.21)),(x+d*.8+e*.2,-1.16,up(top-.21)),.09,WHITE,7)
    block(m,x-1.62,x+1.62,-1.6,0,top,top+.42,WHITE)
    m.box(x,-.86,up(top+.42),3.6,1.84,.18,WHITE)
    m.quad(*[(*p,up(top)) for p in rectangle(x,-.8,3.24,1.6)[::-1]],WHITE)
    m.light(x,-1,up(top-.35),4.6,"ffc887")
    if m.detail:
        m.box(x,-.8,up(top-.42),.2,.2,.32,lit("ffe2ad"))
        for d in (-1.02,1.02):
            low,high=(x+d,-3.0,up(pavement+.92)),(x+d,-1.66,up(floor+.92))
            m.beam(low,high,.03,IRON,5)
            for t in (0,.5,1):
                p=[a+(b-a)*t for a,b in zip(low,high)]
                m.beam((p[0],p[1],p[2]-.92),tuple(p),.025,IRON,4)


def garden(m):
    """Raised planting beds, low stone wall and iron fence."""
    spans=[(-W,-DOOR-1.62),(-DOOR+1.62,DOOR-1.62),(DOOR+1.62,W)]
    for a,b in spans:
        block(m,a,b,-2.4,0,14.6,16.72,"6f7b52")
        block(m,a,b,-2.55,-2.33,14.6,16.95,GRANITE)
        y=-2.44
        m.beam((a,y,up(17.85)),(b,y,up(17.85)),.028,IRON,4)
        if m.detail:
            m.beam((a,y,up(17.08)),(b,y,up(17.08)),.02,IRON,3)
            n=round((b-a)/.24)
            for i in range(n):
                x=a+(b-a)*(i+.5)/n
                m.wire((x,y,up(16.95)),(x,y,up(17.98)),.012,IRON)
            for x in (a+.06,b-.06):
                m.box(x,y,up(16.95),.12,.12,1.15,IRON)
    if m.detail:
        for x in (-12.8,-7.6,-3.3,-.9,1.1,3.2,7.7,12.8):
            shrub(m,x,-1.75,up(16.7),.42,LEAF,7)
    # Small flowering trees stand in both front gardens. Sizes are illustrative.
    m.tree(-3.1,-1.5,up(16.7),3.3,"dogwood")
    m.tree(2.9,-1.5,up(16.7),4.3,"magnolia")


def pots(m,x,y0,y1,z,n,h=.42):
    if not m.detail:
        m.box(x,(y0+y1)/2,up(z),.2,(y1-y0)*.8,h,"b9785c",bottom=False)
        return
    for i in range(n):
        m.column(x,y0+(y1-y0)*(i+.5)/n,up(z),.15,h,"b9785c",7,.12)


def roof(m):
    deck=33.48
    m.cap(front(0)+[(W,15.35),(-W,15.35)],up(deck),ROOF)
    # Fire walls, chimneys and rear coping.
    for x0,x1 in ((-W,-W+.45),(-.3,.3),(W-.4,W)):
        coping(m,x0,x1,.3,15.35,deck,34.55)
    for x0,x1 in ((-W+.45,-10.3),(-2.7,-.3),(.3,W-.4)):
        coping(m,x0,x1,15.05,15.35,deck,34.5,REAR)
    for x0,x1,y0,y1,z,n in ((-W,-12.55,3.2,5.2,35.75,3),(-W,-12.5,10.2,12.9,35.85,4),
                            (-.42,.42,3,5,35.75,3),(-.42,.42,10.8,13.3,35.75,4),
                            (12.75,W,3.3,5.4,36.5,3),(12.75,W,9.9,12.2,36.5,3)):
        block(m,x0,x1,y0,y1,deck,z,STACK,CORNICE)
        pots(m,(x0+x1)/2,y0,y1,z,n)
        if m.detail:
            block(m,x0-.07,x1+.07,y0-.07,y1+.07,z-.3,z-.12,CORNICE)

    # Number 40: broad roof house, sloping skylight, timber terrace.
    block(m,-10.3,-2.7,9.8,15.35,deck,36.25,"8d9291",ROOF)
    back=m.wall((-10.3,9.8),(-2.7,9.8))
    for i,s in enumerate((2.9,4.5,6.1)):
        back.panel(s,up(33.65),1.35,2.1,window("ffd9a0") if i==1 else PANE,.06)
    a,b,c,d=(-10.2,5.9),(-8.1,5.9),(-8.1,9.78),(-10.2,9.78)
    lo,hi=up(33.95),up(35.3)
    m.quad((*a,lo),(*b,lo),(*c,hi),(*d,hi),glass("9db6bd"))
    m.quad((*a,up(deck)),(*b,up(deck)),(*b,lo),(*a,lo),SLATE)
    m.quad((*b,up(deck)),(*c,up(deck)),(*c,hi),(*b,lo),SLATE)
    m.quad((*d,up(deck)),(*a,up(deck)),(*a,lo),(*d,hi),SLATE)
    block(m,-7.7,-.7,3.1,9.5,deck,33.58,TEAK)
    block(m,-12.4,-10.7,13,14.7,deck,35.4,HVAC)
    block(m,-2.2,-.9,11.4,13.9,deck,34.7,HVAC)

    # Number 39: raised pale deck, round skylight, copper-green stair house.
    block(m,.3,W-.4,3.2,10,deck,34.02,WOOD)
    block(m,.3,W-.4,10,15.05,deck,34.25,ROOF)
    m.column(3.9,7.8,up(34.02),1.2,.42,SLATE,14)
    m.column(3.9,7.8,up(34.44),1.14,.76,glass("8fb3ae"),14,.1)
    block(m,5.7,9.2,10,12.5,34.02,36.35,"7ba792","8fbaa5")
    block(m,5.7,9.2,12.5,13.9,34.02,35.5,"749e8b","88b29e")
    for a,b,c,d in ((.4,.95,5.3,9.9),(12.1,12.7,5.6,9.9),(1.1,11.9,3.4,3.85)):
        block(m,a,b,c,d,34.02,34.6,LEAF)
    stair=m.wall((5.7,10),(9.2,10))
    stair.panel(1.75,up(34.05),1.9,2.0,PANE,.06)
    block(m,9.6,10.5,10.4,13,34.2,35.4,HVAC)
    for y0,x0,x1,z in ((3.25,.4,W-.5,34.02),(3.15,-12.8,-.5,deck)):
        m.beam((x0,y0,up(z+1.05)),(x1,y0,up(z+1.05)),.03,IRON,4)
        if m.detail:
            n=round((x1-x0)/1.2)
            for i in range(n+1):
                x=x0+(x1-x0)*i/n
                m.beam((x,y0,up(z)),(x,y0,up(z+1.05)),.025,IRON,4)
            for h in (.35,.7):
                m.wire((x0,y0,up(z+h)),(x1,y0,up(z+h)),.01,IRON)
    if m.detail:
        for i in range(3):
            m.beam((-10.2+.7*i+.35,5.9,lo+.03),(-10.2+.7*i+.35,9.78,hi+.03),.03,SLATE,4)
        for x,y in ((-1.4,4.2),(-1.4,8.6),(-7.1,4.1)):
            planter(m,x,y,up(33.58),.4)
        for x,y,z in ((8,6,34.02),(-4.2,6.2,33.58)):
            m.box(x,y,up(z)+.66,1.9,.95,.08,TEAK)
            m.box(x,y,up(z),.9,.4,.66,TEAK)
            for d in (-1,1):
                m.box(x,y+d*.85,up(z),1.8,.42,.45,"d9d2c2")


def wings(m):
    # Number 39: long two-storey ballroom wing with its roof plant.
    x0,x1,y0,y1=7.9,14.35,15.35,35.95
    block(m,x0,x1,y0,y1,15.2,26.42,REAR,ROOF)
    for a,b,c,d in ((x0,x0+.28,y0,y1),(x1-.28,x1,y0+1.05,y1),(x0+.28,x1-.28,y1-.28,y1)):
        coping(m,a,b,c,d,26.42,26.78,REAR)
    west=m.wall((x0,y1),(x0,y0))
    for i in range(5):
        s=2.2+i*4.05
        sash(west,s,19.15,1.35,2.15,warm("ffd193") if i==3 else None)
        sash(west,s,22.85,1.35,2.75,window("ffdca6") if i in (1,2) else None)
    north=m.wall((x1,y1),(x0,y1))
    for i,s in enumerate((1.5,4.95)):
        sash(north,s,22.95,1.15,2.2,window("ffd291") if i else None)
    north.panel(3.2,up(18.4),2.5,2.4,"4b5450",.06)
    # Kitchen stack on the inner corner is the highest point.
    block(m,13.68,14.35,15.35,16.4,26.4,38.45,STACK,CORNICE)
    m.column(14.01,15.88,up(38.45),.24,.8,"b9785c",8,.19)
    block(m,10.4,11.7,35.25,35.95,26.4,32.2,STACK,CORNICE)
    for x in (10.75,11.35):
        m.column(x,35.6,up(32.2),.17,.55,"b9785c",7,.14)
    for y,w,h in ((27.6,1.5,2),(29.6,1.2,1.35),(31.4,1.5,1.25)):
        block(m,11.6-w/2,11.6+w/2,y-.75,y+.75,26.42,26.42+h,HVAC)
    m.column(10.6,24.6,up(26.42),.72,.62,HVAC,12)

    # Number 40: stepped wing, later stair tower and low rear terrace.
    block(m,-9.1,-4.35,15.35,26.8,15.2,22.08,REAR,ROOF)
    block(m,-4.35,-.4,15.35,24,15.2,22.08,REAR,ROOF)
    block(m,-9.1,-6.95,15.35,23.2,22.08,25,"928f89",SLATE)
    block(m,-8.2,-4.15,15.35,18.1,22.08,34,"8f8a82",ROOF)
    for a,b,c,d in ((-9.1,-4.35,26.5,26.8),(-4.35,-.4,23.7,24),(-.7,-.4,15.35,23.7),(-4.65,-4.35,24,26.5)):
        coping(m,a,b,c,d,22.08,23.45,REAR)
    block(m,-4.35,-.4,24,26,15.2,19,REAR,ROOF)
    block(m,-4.9,-2.3,18.6,21.2,22.08,22.5,SLATE)
    m.prism(rectangle(-3.6,19.9,2.5,2.5),up(22.5),up(23),glass("93b1bb"),roof=rectangle(-3.6,19.9,.5,.5))
    court=m.wall((-.4,15.35),(-.4,24))
    for i,s in enumerate((2,4.4,6.8)):
        sash(court,s,19.4,1.15,1.95,warm("ffce8c") if i==1 else None)
    n40=m.wall((-4.35,26.8),(-9.1,26.8))
    for i,s in enumerate((1.3,3.5)):
        sash(n40,s,19.6,1.15,1.75,window("ffd598") if i else None)
    block(m,-9.1,-4.35,26.8,35.95,15.2,18.7,REAR,TEAK)
    for a,b,c,d in ((-9.1,-8.85,26.8,35.95),(-4.6,-4.35,26.8,35.95),(-8.85,-4.6,35.7,35.95)):
        coping(m,a,b,c,d,18.7,19.35,REAR)

    # Garden terrace of 39 between its wing and the rear drive.
    block(m,-.4,7.9,15.35,35.95,15.2,18.62,REAR,PAVING)
    for a,b,c,d in ((-.4,-.1,24,35.95),(-.1,7.9,35.65,35.95)):
        coping(m,a,b,c,d,18.62,19.6,REAR)
    # Formal beds around a cross path, seen in the 2025 overhead photo.
    for a,b,c,d in ((1.5,4.4,26.6,31.3),(5.7,7.6,26.6,31.3),(1.5,4.4,18,23.6),(5.7,7.6,18,23.6)):
        block(m,a,b,c,d,18.62,18.7,"7ba35b")
    if m.detail:
        for y in (17.4,20.2,25.5,28.8,32.2):
            shrub(m,.65,y,up(18.62),.62,LEAF,8)
        for x,y in ((2,34.6),(6.9,34.6),(6.9,23)):
            planter(m,x,y,up(18.62),.45)
        m.box(4.2,33.4,up(19.3),1.9,1,.08,"ded6c4")
        m.box(4.2,33.4,up(18.62),.8,.4,.68,"b8ad98")
        for x,y in ((3.2,32.4),(5.2,32.4),(3.2,34.4),(5.2,34.4)):
            m.box(x,y,up(18.62),.55,.55,.45,"ded6c4")
    m.light(4,20,up(20.8),5.5,"ffbf7d")


def rear(m):
    """Plain sashes on the garden side of the main block."""
    wall=m.wall((W,15.35),(-W,15.35))
    for level,z in enumerate((19.4,23,26.8,30.6)):
        for i,x in enumerate((6.2,2.3,-2.2)):
            if x<0 and level==0:
                continue
            sash(wall,W-x,z,1.12,1.95,warm("ffd294") if (level,i) in ((1,1),(3,0),(2,2)) else None)
    for level,z in enumerate((27.6,30.8)):
        sash(wall,W-10.9,z,1.12,1.8,window("ffd8a0") if level else None)


def build(m):
    m.prism(front(0)+[(W,15.35),(-W,15.35)],up(14.4),up(33.48),BRICK,cap=False)
    facade(m)
    iron(m)
    balustrade(m)
    portico(m,-DOOR,"e9e5da")
    portico(m,DOOR,"24352f")
    garden(m)
    roof(m)
    wings(m)
    rear(m)
    # Bare staff over the entrance of 39.
    m.beam((7.05,-.05,up(22.7)),(7.05,-2.5,up(25.5)),.055,WHITE,6,.035)
    m.ellipsoid(7.05,-2.52,up(25.54),.1,.1,.1,metal("d9b45f"),6,4)
