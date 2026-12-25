"""70-72 Mount Vernon Street with its former chapel at 27 Chestnut Street.

One property through the block. Two stone corner towers and an arcaded attic face
Mount Vernon Street, painted brick wings enclose a courtyard, and a Gothic
chapel range fronts Chestnut Street downhill. Outlines and roof heights come
from the Boston 3D survey. Facade rhythm is original and proportioned by eye.
"""
from math import cos, sin, pi
from zlib import crc32
from art import ashlar, brick, glass, standing_seam, warm
from details import archway

PLACE=dict(name="70–72 Mount Vernon Street",at=[-71.06768431,42.35781324],angle=15.2,
           group="building",view=[1.5,4,11,19.05,54,170],detail=92,
           # The survey record also holds neighboring houses. Cut out only this property.
           buildingCut=[[(-9.70,-24.95),(13.0,-24.95),(13.12,-11),(13.12,-3.2),(-9.70,-3.2)],
                        [(-9.70,-3.2),(12.76,-3.2),(12.98,26.0),(-9.60,26.6)]],
           clear=[[(-9.3,-24.6),(12.6,-24.6),(12.6,22.4),(-9.3,24.6)]])

STONE=ashlar("bda590")
QUOIN=ashlar("cbb49d")
UPPER=ashlar("ac8876")        # redder sandstone of the added storeys
TRIM="d2bfa9"
SHADE="8f7b6b"
CREAM=brick("dcceb0")
CHAPEL=ashlar("d3c3a5")
CHTRIM="e4d7bc"
BRICK=brick("a4553f")
ROOF="74787a"
CAP="b9b2a5"
COPPER=standing_seam("94aa99")
IRON="33383b"
SASH="3a3e40"
FRAME="4a4c4d"
DARK=glass("50646e")
ROOM=warm("50585c")
SKY=glass("a9c5c8")

FRONT=((12.78,22.64),(-9.42,24.84))
TOP=27.4                       # main roof
WING=27.15


def pane(key):
    """About one room in four is occupied, the same rooms at both scales."""
    return ROOM if crc32(b"room %d"%key)%100<27 else DARK


def window(w,s,z,wide,h,key,out=.05,rows=1,cols=1,sill=None):
    m=w.model
    if m.detail:
        w.panel(s,z-.1,wide+.22,h+.2,SASH,out)
    w.panel(s,z,wide,h,pane(key),out+.04)
    if m.detail:
        for i in range(cols):
            w.panel(s-wide/2+wide*(i+1)/(cols+1),z,.07,h,FRAME,out+.07)
        for i in range(rows):
            w.panel(s,z+h*(i+1)/(rows+1),wide,.07,FRAME,out+.075)
        if sill:
            w.box(s,z-.3,wide+.5,.34,.2,sill,out+.1)


def gothic(w,s,z,wide,h,tint,out,n=5):
    """Two-centred pointed arch above z, in the plane of the wall."""
    m=w.model
    def side(t):
        # Each side is an arc about the opposite springing point.
        a=t*pi/3
        return wide*(cos(a)-.5), wide*sin(a)*h/(wide*.866)
    base=w.pt(s,z,out)
    right=[side(i/n) for i in range(n+1)]
    path=[(u,v) for u,v in right]+[(-u,v) for u,v in right[-2::-1]]
    for (a,b),(c,d) in zip(path,path[1:]):
        m.tri(base,w.pt(s+a,z+b,out),w.pt(s+c,z+d,out),tint)


def hood(w,s,z,wide,tint,out=0):
    w.box(s,z,wide,.62,.26,tint,out+.24)
    if w.model.detail:
        for d in (-1,1):
            w.box(s+d*(wide/2-.24),z-.5,.24,.36,.5,tint,out+.13)


def balustrade(w,s,z,wide,depth,tint,out):
    m=w.model
    w.box(s,z,wide,depth,.3,tint,out+depth/2)
    w.box(s,z+1.0,wide,.24,.17,tint,out+depth-.16)
    for d in (-1,1):
        w.box(s+d*(wide/2-.16),z+.3,.32,.32,.8,tint,out+depth-.17)
    if m.detail:
        n=int(wide/.42)
        for i in range(1,n):
            w.box(s-wide/2+wide*i/n,z+.3,.15,.15,.7,tint,out+depth-.16,top=False)


def tower(m,w,s,key):
    """Corner pavilion: arched porch, stone balcony, three windows and a cornice."""
    out,wide=1.43,4.1
    a,b=s-wide/2,s+wide/2
    # Hollow porch at street level, solid shaft above it.
    ring=lambda p,q,d0,d1:[w.xy(p,d1),w.xy(q,d1),w.xy(q,d0),w.xy(p,d0)]
    for p,q in ((a,s-1.18),(s+1.18,b)):
        m.prism(ring(p,q,-.1,out),0,9.0,STONE,cap=False)
    m.prism(ring(a,b,-.1,out),9.0,23.35,STONE,cap=False)
    w.panel(s,3.0,2.36,6.0,"6f6259",.06)
    # Spandrels fill the square head around the half-round opening.
    n=8 if m.detail else 5
    for i in range(n):
        p,q=pi*i/n,pi*(i+1)/n
        m.quad(w.pt(s+1.18*cos(q),7.82+1.18*sin(q),out),w.pt(s+1.18*cos(p),7.82+1.18*sin(p),out),
               w.pt(s+1.18*cos(p),9.02,out),w.pt(s+1.18*cos(q),9.02,out),STONE)
    w.panel(s,4.1,1.7,2.6,SASH,.1)
    w.panel(s,4.2,1.44,2.4,ROOM,.14)
    w.panel(s,6.95,1.9,.75,DARK,.14)
    if m.detail:
        w.panel(s,4.2,.1,2.4,SASH,.18)
        archway(w,s,7.82,1.18,.42,.3,TRIM,QUOIN,out+.2,10)
        for d in (-1,1):
            m.column(*w.xy(s+d*1.42,out+.12),2.0,.27,5.5,TRIM,8)
            w.box(s+d*1.42,7.45,.74,.6,.36,TRIM,out+.12)
            w.box(s+d*1.42,1.5,.8,.7,.9,TRIM,out+.15)
        for i in range(5):
            w.box(s,2.2+i*.34,2.3,1.75-i*.3,.34,"a7aaa6",out+.65-i*.15)
        # Alternating corner blocks give the towers their serrated edge.
        for i in range(24):
            q=.62 if i%2 else .42
            for e,d in ((a,1),(b,-1)):
                w.box(e+d*q/2,3.2+i*.83,q,.14,.62,QUOIN,out+.05)
    else:
        for e,d in ((a,1),(b,-1)):
            w.panel(e+d*.27,3.2,.54,20,QUOIN,out+.05)
        w.box(s,2.0,2.3,1.5,1.9,"a7aaa6",out)
    balustrade(w,s,10.75,3.7,1.1,TRIM,out)
    for i,(z,h) in enumerate(((11.7,2.6),(16.55,2.05),(20.7,1.55))):
        window(w,s,z,1.25,h,key+i*5,out+.05,1 if h<2.2 else 2,1,TRIM if i else None)
        if i<2: hood(w,s,z+h+.35,2.25,TRIM,out)
    w.box(s,23.3,wide+.35,out+.35,.34,SHADE,out/2+.05)
    w.box(s,23.64,wide+.7,out+.7,.55,TRIM,out/2+.1,top=ROOF)


def front(m):
    w=m.wall(*FRONT)
    L=w.length
    lo,hi=4.15,L-4.15
    mid,wide=L/2,hi-lo
    # The top two storeys were added later in a redder stone.
    w.panel(mid,19.9,wide,TOP-19.9,UPPER,.04)
    w.box(mid,2.0,wide,1.4,2.05,SHADE,.6,top="8a8d86")
    for i in range(4):
        s=lo+wide*(i+.5)/4+(-.22 if i%2 else .22)
        window(w,s,5.3,1.35,4.3,i+2,.05,4,2,TRIM)
        window(w,s,16.85,1.4,1.9,i+31,.05,1,1,TRIM)
        hood(w,s,19.05,2.3,TRIM)
        window(w,s,20.55,1.4,1.75,i+47,.09,1,1)
    for i in (0,1):
        s=lo+wide*(.25+.5*i)
        if m.detail: w.panel(s,11.4,5.5,3.95,SASH,.05)
        for j,(d,ww) in enumerate(((-1.98,1.05),(0,2.45),(1.98,1.05))):
            window(w,s+d,11.6,ww,3.5,i*3+j+13,.06,4,3 if j==1 else 1)
    w.box(mid,10.55,wide,.42,.42,TRIM,.2)
    w.box(mid,19.75,wide,.24,.18,TRIM,.12)
    w.box(mid,22.75,wide,.62,.48,TRIM,.3)
    # Round-headed attic arcade.
    for i in range(8):
        s=lo+wide*(i+.5)/8
        if m.detail:
            w.arch(s,23.62,1.2,2.0,TRIM,.08,8)
            w.arch(s,23.72,.92,1.72,pane(i+60),.12,8)
        else:
            w.arch(s,23.72,.92,1.72,pane(i+60),.08,4)
    if m.detail:
        for i in range(34):
            w.box(lo+wide*(i+.5)/34,22.5,.2,.4,.26,TRIM,.2)
    w.box(mid,26.35,wide,.55,.3,SHADE,.28)
    w.box(mid,26.65,wide+.2,.95,.42,TRIM,.4,top=ROOF)
    for s,k in ((2.05,71),(L-2.05,84)):
        tower(m,w,s,k)
    # Iron railing across the front area.
    n=22 if m.detail else 0
    for h in (4.15,4.98):
        m.beam(w.pt(lo+.1,h,1.22),w.pt(hi-.1,h,1.22),.05,IRON,4)
    for i in range(n+1):
        if n: m.beam(w.pt(lo+.1+(wide-.2)*i/n,4.05,1.22),w.pt(lo+.1+(wide-.2)*i/n,5.02,1.22),.035,IRON,4)


def ordinary(m,a,b,count,floors,seed,wide=1.35,margin=.5,every=1):
    """Black sash in painted brick. Used on courtyard and party-line faces."""
    w=m.wall(a,b)
    for j,(z,h) in enumerate(floors):
        for i in range(count):
            s=margin+(w.length-2*margin)*(i+.5)/count
            window(w,s,z,wide,h,seed+i*3+j*7,.04,1,1,CREAM if every else None)
    return w


def fire_balcony(m,w,s,z,wide):
    """The black iron walkways slung across the courtyard walls."""
    w.box(s,z,wide,1.05,.12,IRON,.55)
    if not m.detail:return
    m.beam(w.pt(s-wide/2,z+1.05,1.05),w.pt(s+wide/2,z+1.05,1.05),.04,IRON,4)
    n=max(4,int(wide/.6))
    for i in range(n+1):
        p=s-wide/2+wide*i/n
        m.beam(w.pt(p,z+.1,1.05),w.pt(p,z+1.05,1.05),.025,IRON,3)


def wings(m):
    floors=[(1.35,2.0),(5.0,2.1),(9.3,2.3),(13.6,2.2),(17.8,2.0),(22.0,1.9)]
    body=[(-9.44,5.0),(12.70,5.0),FRONT[0],FRONT[1]]
    for i,(a,b) in enumerate(zip(body,body[1:]+body[:1])):
        m.quad((*a,0),(*b,0),(*b,TOP),(*a,TOP),STONE if i==2 else CREAM)
    m.cap(body,TOP,ROOF)
    m.prism([(-9.55,-7.54),(-1.80,-7.54),(-1.84,5.0),(-9.46,5.0)],0,WING,CREAM,cap=ROOF)
    m.prism([(5.06,-7.25),(12.66,-7.25),(12.70,5.0),(5.0,5.0)],0,WING,CREAM,cap=ROOF)
    rear=ordinary(m,(-1.84,5.0),(5.0,5.0),3,floors,101,1.35,.15)
    west=ordinary(m,(-1.80,-7.54),(-1.84,5.0),4,floors,140,1.45)
    ordinary(m,(5.0,5.0),(5.06,-7.25),4,floors,190,1.45)
    ordinary(m,(-8.57,-8.61),(-2.43,-8.61),2,[(14.7,2.0),(18.0,2.0),(21.2,1.8)],230)
    ordinary(m,(6.28,-8.82),(12.02,-8.82),2,[(18.1,2.0)],240)
    ordinary(m,(5.06,-7.25),(12.66,-7.25),2,floors[4:],250)
    # The outer faces clear the lower houses on each side.
    ordinary(m,(-9.46,5.0),(-9.55,-7.54),4,floors[2:],270)
    ordinary(m,(FRONT[1][0],24.0),(-9.44,5.0),4,floors[2:],310)
    ordinary(m,(12.66,-7.25),(12.70,5.0),4,floors[4:],350)
    for z in (4.55,8.8,13.1):
        fire_balcony(m,rear,3.4,z,6.4)
    for z in (13.1,17.3):
        fire_balcony(m,west,10.3,z,3.6)
    # Low parapets around the roofs.
    for a,b,z in (((-9.44,5.0),(-9.55,-7.54),WING),((-9.55,-7.54),(-1.8,-7.54),WING),
                  ((-1.8,-7.54),(-1.84,5.0),WING),((5.0,5.0),(5.06,-7.25),WING),
                  ((5.06,-7.25),(12.66,-7.25),WING),((12.66,-7.25),(12.70,5.0),WING),
                  ((12.70,5.0),FRONT[0],TOP),(FRONT[1],(-9.44,5.0),TOP)):
        q=m.wall(a,b)
        q.box(q.length/2,z-.12,q.length,.3,.42,CAP,-.14)
    # Terraced stubs at the south ends of the wings.
    m.box(-5.5,-8.08,0,6.15,1.06,24.1,CREAM,top=CAP)
    m.box(9.15,-8.04,0,5.75,1.56,21.2,CREAM,top=ROOF)
    m.box(9.18,-10.1,0,2.26,2.5,16.4,CREAM,top=ROOF)


def roofs(m):
    # Upper level setbacks and lift overruns.
    m.prism([(-9.46,5.1),(-6.59,5.1),(-6.58,10.49),(-4.71,10.5),(-4.61,13.17),(-9.46,13.22)],
            WING-.1,30.93,"a49b8b",cap=ROOF)
    m.prism([(10.2,5.1),(12.69,5.1),(12.72,13.1),(8.44,13.15),(8.39,10.67),(10.2,10.67)],
            WING-.1,30.33,"85817a",cap=ROOF)
    for x,y in ((-1.8,12.0),(5.15,12.05)):
        m.box(x,y,TOP,2.4,2.7,.35,CAP,top=False)
        ring=[(x-1.05,y-1.2),(x+1.05,y-1.2),(x+1.05,y+1.2),(x-1.05,y+1.2)]
        m.prism(ring,TOP+.35,28.33,SKY,roof=[(x+(a-x)*.12,y+(b-y)*.12) for a,b in ring])
    # The raised joint between the former pair of houses.
    m.box(1.75,18.4,TOP,.3,10.4,.28,CAP)
    # Timber deck on the west half and its guard rail.
    m.box(-4.3,16.4,TOP,6.4,5.6,.22,"c1ab8c")
    corners=[(-7.5,13.6),(-1.1,13.6),(-1.1,19.2),(-7.5,19.2)]
    m.edge(corners,TOP+1.2,.045,IRON,4)
    if m.detail:
        m.edge(corners,TOP+.72,.03,IRON,3)
        for a,b in zip(corners,corners[1:]+corners[:1]):
            for i in range(4):
                x,y=a[0]+(b[0]-a[0])*i/4,a[1]+(b[1]-a[1])*i/4
                m.beam((x,y,TOP+.2),(x,y,TOP+1.2),.04,IRON,4)
        for x,y in ((-5.6,17.9),(-3.0,17.9),(-2.1,15.6)):
            m.box(x,y,TOP+.22,1.7,.75,.55,"86b9aa")
    # Brick stacks, fan and small hatches along the rear of the main block.
    for x,y,w,d,z in ((2.7,5.75,2.6,.85,30.1),(-8.95,2.2,.8,1.5,29.3)):
        m.box(x,y,WING-.05,w,d,z-WING,BRICK,top=False)
        m.box(x,y,z,w+.2,d+.2,.22,CAP)
        if m.detail:
            for i in (-1,0,1):
                m.column(x+(i*.75 if w>d else 0),y+(i*.45 if d>w else 0),z+.22,.16,.4,"b5694e",6)
    m.column(7.3,6.2,WING,.95,1.0,"dfe0da",12 if m.detail else 8,cap="7b8283")
    m.box(-3.6,-1.2,WING,1.9,1.2,.42,CAP,top=SKY)
    for x,y,w,d,h in ((-6.9,1.6,1.0,1.0,.6),(-7.8,-3.2,.7,.7,.5),(9.0,1.0,1.0,.9,.55),(11.7,-2.2,.7,.9,.7)):
        m.box(x,y,WING,w,d,h,CAP if w<.95 else "787c7d")


def chapel(m):
    x0,x1=-9.03,12.99
    eave,ridge,back,rear=14.2,18.95,17.75,16.75
    y0,yr,yb,y1=-24.83,-19.5,-17.95,-14.03
    prof=[(y0,0),(y0,eave),(yr,ridge),(yb,back),(y1,rear),(y1,0)]
    # Side gables follow the asymmetrical roof section.
    for a,b in zip(prof[1:4],prof[2:5]):
        for x in (x0,x1):
            q=[(x,a[0],0),(x,b[0],0),(x,b[0],b[1]),(x,a[0],a[1])]
            m.quad(*(q if x>0 else q[::-1]),CHAPEL)
    m.quad((x0,y0,eave),(x1,y0,eave),(x1,yr,ridge),(x0,yr,ridge),COPPER)
    m.quad((x0,yr,ridge),(x1,yr,ridge),(x1,yb,back),(x0,yb,back),"51585b")
    m.quad((x0,yb,back),(x1,yb,back),(x1,y1,rear),(x0,y1,rear),ROOF)
    m.box((x0+x1)/2,yr,ridge-.1,x1-x0+.1,.45,.2,"d9dcd4")
    m.prism([(x1,y1),(x0,y1),(x0,y1-.05),(x1,y1-.05)][::-1],0,rear,CREAM,cap=False)
    # Four small rooflights in the slope and vents behind the ridge.
    slope=(ridge-eave)/(yr-y0)
    for i in range(4):
        x=x0+(x1-x0)*(i+1)/5
        a,b=y0+2.1,y0+2.95
        za,zb=eave+slope*2.1+.06,eave+slope*2.95+.06
        m.quad((x-.45,a,za),(x+.45,a,za),(x+.45,b,zb),(x-.45,b,zb),SKY)
    for x,h in ((-3.9,.8),(-.2,.9),(2.0,.9),(7.6,.6)):
        m.box(x,-16.2,17.1,.8,.8,h,"c9cbc4")
    w=m.wall((x0,y0),(x1,y0))
    L=w.length
    m.quad(w.pt(0,0),w.pt(L,0),w.pt(L,eave),w.pt(0,eave),CHAPEL)
    ends=2.35
    bay=(L-2*ends)/4
    centres=[ends/2+.15]+[ends+bay*(i+.5) for i in range(4)]+[L-ends/2-.15]
    for i,s in enumerate(centres):
        end=i in (0,5)
        wide=1.15 if end else 2.35
        # Three upper floors share each tall opening.
        if m.detail:
            w.panel(s,7.05,wide+.3,(5.75 if end else 4.55),SASH,.05)
            if not end: gothic(w,s,11.55,wide+.42,1.95,CHTRIM,.05)
        for j,(z,h) in enumerate(((7.2,1.75),(9.25,2.1),(11.6,1.1 if end else 1.75))):
            tint=pane(400+i*5+j*3)
            if j==2 and not end:
                gothic(w,s,z,wide,h,tint,.11)
            else:
                w.panel(s,z,wide,h,tint,.1)
            if m.detail:
                if end or j==2:
                    w.panel(s,z,.09,h-.05,FRAME,.14)
                else:
                    for k in (-1,0,1):w.panel(s+k*wide/4,z,.08,h,FRAME,.14)
                if j==1:w.panel(s,z+.55,wide,.08,FRAME,.145)
        # Cusped lancets on the principal floor.
        n=2 if end else 3
        for k in range(n):
            q=s+(k-(n-1)/2)*.98
            tint=pane(440+i*3)
            if m.detail:
                w.panel(q,2.95,.94,1.85,CHTRIM,.05)
                gothic(w,q,4.8,.94,.85,CHTRIM,.05,3)
            w.panel(q,3.1,.7,1.65,tint,.09)
            gothic(w,q,4.75,.7,.6,tint,.09,3)
            if m.detail:w.panel(q,3.95,.7,.06,FRAME,.13)
        if i:
            window(w,s,-.55,1.0 if end else 2.0,1.9,470+i,.06,2,1 if end else 3)
            if m.detail:w.box(s,1.5,1.4 if end else 2.4,.24,.16,CHTRIM,.1)
    for z,d,h in ((2.15,.34,.25),(6.25,.3,.22)):
        w.box(L/2,z,L,d,h,CHTRIM,d/2)
    w.box(L/2,13.45,L,.3,.25,"b5a68b",.15)
    w.box(L/2,13.72,L+.1,.62,.5,CHTRIM,.28)
    if m.detail:
        for i in range(30):w.box(L*(i+.5)/30,13.2,.24,.26,.28,CHTRIM,.13)
    # Stepped buttresses mark every bay.
    for s in [.28,L-.28]+[ends+bay*i for i in range(5)]:
        w.box(s,-1.9,.72,1.0,4.05,CHAPEL,.48,top=CHTRIM)
        w.box(s,2.15,.62,.72,6.4,CHAPEL,.34,top=CHTRIM)
        w.box(s,8.55,.54,.46,4.0,CHAPEL,.22,top=CHTRIM)
    # Arched porch at the west end, below a pierced parapet.
    s=centres[0]+.2
    for d in (-1,1):
        w.box(s+d*1.28,-2.4,.62,1.5,4.9,CHAPEL,.75,top=CHTRIM)
    w.panel(s,-2.3,1.95,3.4,"564c42",.1)
    gothic(w,s,.5,1.5,1.2,ROOM,.16,3)
    w.panel(s,-2.0,1.25,2.35,SASH,.16)
    if m.detail:
        archway(w,s,.6,.93,.42,1.3,CHAPEL,CHTRIM,1.46,8)
    w.box(s,1.75,3.2,1.5,.5,CHAPEL,.75,top=CHTRIM)
    balustrade(w,s,2.2,3.1,1.45,CHTRIM,.05)
    a=w.xy(s+1.28,1.1)
    m.column(*a,2.5,.42,1.1,CHTRIM,4,phase=pi/4)
    m.column(*a,3.6,.42,1.5,CHTRIM,4,0,phase=pi/4)


def galleries(m):
    """Open access galleries on the courtyard side of the chapel."""
    x0,x1,y=-1.35,13.1,-12.4
    m.box((x0+x1)/2,(y-14.03)/2,0,x1-x0,14.03+y,14.0,CREAM,top=ROOF)
    w=m.wall((x1,y),(x0,y))
    # The east end sits behind the wing's stair link.
    lo,hi=5.1,w.length
    mid,wide=(lo+hi)/2,hi-lo
    for j,z in enumerate((2.3,5.1,7.9,10.7,13.65)):
        w.box(mid,z,wide,1.1,.3,"e8dcc3",.55)
        if j<4:
            for i in range(3):
                window(w,lo+wide*(i+.5)/3,z+.45,1.5,1.75,520+j*5+i,.04,1,1)
            if m.detail:
                m.beam(w.pt(lo,z+1.3,1.06),w.pt(hi,z+1.3,1.06),.035,IRON,4)
                for i in range(17):
                    p=lo+wide*i/16
                    m.beam(w.pt(p,z+.3,1.06),w.pt(p,z+1.3,1.06),.02,IRON,3)
    for i in range(4):
        w.box(lo+.25+(wide-.5)*i/3,0,.42,.5,13.65,BRICK,.6)
    # Chapel stair tower and the low link to the west wing.
    m.box(-2.68,-12.5,0,2.66,3.85,18.73,CREAM,top=ROOF)
    m.box(-6.6,-11.3,0,5.5,5.46,13.55,CREAM,top=ROOF)
    m.box(-6.2,-10.6,13.55,1.0,1.2,.9,"d9dbd4")
    # Brick paving and planting beds in the courtyard.
    m.box(1.6,-3.1,-.2,6.75,16.3,1.0,brick("b0705a"))
    for x in (-1.2,4.4):
        m.box(x,-3.2,.75,1.05,13.5,.32,"63834f")
    for x,y,h in ((-1.0,-5.5,3.6),(4.3,-1.8,3.9),(-1.0,1.8,3.2)):
        m.tree(x,y,1.0,h,"maple")


def build(m):
    wings(m)
    front(m)
    roofs(m)
    chapel(m)
    galleries(m)
