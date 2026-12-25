"""73 Dartmouth Street, the brick and mansard end house at Appleton Street.

Local +X runs up Appleton Street from Dartmouth, local +Y faces Appleton.
Zero is the Appleton Street pavement. The rear yard is about 1.5 m lower.
"""
from art import brick, ashlar, shingle, metal, glass, warm, pavers

W,E,S,N=-9.17,3.0,-3.42,2.48          # corner house
BAY=[(W,2.44),(-10.2,1.77),(-10.2,-.44),(W,-1.37)]
ORIEL=[(-1.23,N),(-2.05,3.55),(-4.09,3.55),(-4.6,N)]
WING=[(E,-3.12),(11.04,-3.12),(11.04,1.5),(10.03,N),(E,N)]

PLACE=dict(name="73 Dartmouth Street",at=[-71.07457913,42.3450665],angle=20.3,
           group="building",order=60,view=[-2,0,6.2,19.9,56,112],detail=60,
           anchor=[-3,-.4,14.6],
           replace=[[(W-1.2,S),(11.04,S),(11.04,N+.3),(-1,3.8),(-5,3.8),(W-1.2,N+.3)]],
           # The survey volume of 69-71 Dartmouth also runs across this corner.
           buildingCut=[[(-10.6,S),(3.5,S),(3.5,3.4),(-10.6,3.4)]])

BRICK=brick("b27c69")
STONE=ashlar("b39478")
TRIM="c6aa8c"
SLATE=shingle("5e666f")
TAR="6d747a"
IRON=metal("3b4144")
WOOD="4d3a35"
FRAME="ded5c5"
PANE=glass("46545f")
ROOM=warm("5b5a56")
EAVE,CURB,RIDGE=10.42,12.86,13.24


def pane(m,w,s,z,wide,h,on=False,out=.05):
    """Same rooms are lit at both levels of detail."""
    if m.detail:
        w.panel(s,z-.05,wide+.2,h+.1,FRAME,out)
    w.panel(s,z,wide,h,ROOM if on else PANE,out+.03)
    if m.detail:
        w.panel(s,z+h*.49,wide,.07,FRAME,out+.055)
        w.box(s,z-.24,wide+.4,.2,.19,TRIM,out)
        w.box(s,z+h+.03,wide+.44,.18,.3,TRIM,out)


def gable(m,y,sign):
    """A brick end wall follows the mansard profile."""
    ring=[(W,-1.6),(E,-1.6),(E,EAVE),(2.36,CURB-.04),(-2.4,RIDGE),(-8.47,CURB),(W,EAVE)]
    p=[(x,y,z) for x,z in ring]
    for i in range(1,len(p)-1):
        a,b,c=p[0],p[i],p[i+1]
        m.tri(*((a,b,c) if sign<0 else (a,c,b)),BRICK)


def shared_wall(m):
    """Close the end of the trimmed survey volume next door, blind brick only."""
    m.box((-8.47+2.9)/2,S-.12,11.5,11.37,.2,14.3-11.5,BRICK,bottom=False)


def chimney(m,x,y,w,d,top):
    m.box(x,y,12.2,w,d,top-12.42,BRICK,bottom=False)
    m.box(x,y,top-.22,w+.16,d+.16,.22,TRIM)
    if m.detail:
        for k in (-.27,.27):
            m.column(x+k*w,y,top,.11,.12,"9c5c48",7)


def corner_house(m):
    front,back=m.wall((W,N),(W,S)),m.wall((E,S),(E,N))
    gable(m,S,-1)
    gable(m,N,1)
    m.quad((W,N,-.3),(W,S,-.3),(W,S,EAVE),(W,N,EAVE),BRICK)
    m.quad((E,S,6.8),(E,N,6.8),(E,N,EAVE),(E,S,EAVE),BRICK)
    # Slate slopes and a nearly flat roof with a shallow ridge.
    m.quad((W,N,EAVE),(W,S,EAVE),(-8.47,S,CURB),(-8.47,N,CURB),SLATE)
    m.quad((E,S,EAVE),(E,N,EAVE),(2.36,N,CURB-.04),(2.36,S,CURB-.04),SLATE)
    m.quad((-8.47,S,CURB),(-2.4,S,RIDGE),(-2.4,N,RIDGE),(-8.47,N,CURB),TAR)
    m.quad((-2.4,S,RIDGE),(2.36,S,CURB-.04),(2.36,N,CURB-.04),(-2.4,N,RIDGE),TAR)
    side=m.wall((E,N),(W,N))
    # Side elevation. The bay fills the middle of the lower floors.
    for x,row in ((-7.35,(0,1,0,0)),(1.35,(0,0,1,0))):
        for (z,h),on in zip(((.45,1.05),(2.85,2.15),(6.35,1.6),(8.52,1.42)),row):
            pane(m,side,E-x,z,1.02,h,on)
    for d in (-.72,.72):
        pane(m,side,E+2.91+d,7.0,.92,1.35,False)
        pane(m,side,E+2.91+d,8.9,.92,1.12,d<0)
    pane(m,side,E+7.0,11.05,.86,1.22,True)
    pane(m,side,E+2.91,11.05,.86,1.22)
    # Dartmouth Street door bay, windows over the door, cornice.
    s=N+2.42
    pane(m,front,s,6.72,.94,1.4,True)
    pane(m,front,s,8.62,.94,1.3)
    front.box(s,2.05,1.72,.42,3.6,STONE,.14)
    front.panel(s,2.1,1.12,2.45,WOOD,.37)
    front.panel(s,4.62,1.12,.62,ROOM,.37)
    front.box(s,5.62,1.98,.72,.34,TRIM,.26)
    front.box(s,5.96,1.6,.5,.5,STONE,.18)
    for z,h,out in ((EAVE-.34,.2,.12),(EAVE-.14,.22,.26)):
        front.box((N+S)/-2+N,z,N-S,.3+out,h,TRIM,out/2)
        back.box((N-S)/2,z,N-S,.2+out,h,TRIM,out/2)
    # A stone foot, with a string course above the garden windows.
    for w,a in ((front,N-S),(side,E-W)):
        w.box(a/2,-.3,a,.16,.62,STONE,.03)
    side.box((E+1.23)/2,1.9,E+1.23,.13,.2,TRIM,.03)
    side.box((E+4.6+E-W)/2,1.9,-W-4.6,.13,.2,TRIM,.03)
    # The rear windows look across the roof deck.
    pane(m,back,1.35,7.15,1.0,2.1,True)
    pane(m,back,4.35,7.75,1.0,1.5)


def bays(m):
    # Full height on Dartmouth Street.
    m.prism(BAY+[(W+.1,-1.37),(W+.1,2.44)],-.3,EAVE,BRICK,cap=False)
    walls=[m.wall(a,b) for a,b in zip(BAY,BAY[1:])]
    lit=((0,1,1,0),(1,0,0,0),(0,0,1,0))
    for i,w in enumerate(walls):
        s=w.length/2
        for k,(z,h) in enumerate(((.45,1.05),(2.75,2.3),(6.1,1.7),(8.45,1.42))):
            wide=1.25 if i==1 else .68
            pane(m,w,s,z,wide,h,lit[i][k])
        for z,h in ((-.3,.62),(1.9,.2),(5.42,.24)):
            w.box(s,z,w.length+.07,.14,h,STONE if z<0 else TRIM,.03)
    out=[(W,2.6),(-10.38,1.86),(-10.38,-.53),(W,-1.55)]
    m.prism(out+[(W+.1,-1.55),(W+.1,2.6)],EAVE-.3,EAVE+.12,TRIM,TAR,bottom=True)
    # Appleton Street, two storeys with a flat crown.
    m.prism(ORIEL,-.3,6.05,BRICK,cap=False)
    for i,(a,b) in enumerate(zip(ORIEL,ORIEL[1:])):
        w=m.wall(a,b)
        s=w.length/2
        for k,(z,h) in enumerate(((.45,1.05),(2.75,2.3))):
            if i==1:
                for j,d in enumerate((-.48,.48)):
                    pane(m,w,s+d,z,.76,h,k==1 and j==0)
            else:
                pane(m,w,s,z,.66,h,k==1 and i==0)
        for z,h in ((-.3,.62),(1.9,.2),(5.42,.24)):
            w.box(s,z,w.length+.07,.14,h,STONE if z<0 else TRIM,.03)
    m.prism([(-1.02,N),(-1.93,3.72),(-4.21,3.72),(-4.81,N)],6.05,6.5,TRIM,TAR,bottom=True)


def dormers(m):
    front=m.wall((-9.02,N),(-9.02,S))
    for y,wide,n in ((.62,2.05,2),(-2.42,1.12,1)):
        m.box(-8.42,y,10.5,1.2,wide,1.98,WOOD,bottom=False)
        m.box(-8.46,y,12.48,1.42,wide+.24,.2,TRIM)
        for i in range(n):
            pane(m,front,N-y+(i-(n-1)/2)*.94,10.86,.7,1.36,y>0 and i==1,.02)
    back=m.wall((2.94,S),(2.94,N))
    for y in (-1.8,1.05):
        m.box(2.4,y,10.5,1.08,1.2,1.98,WOOD,bottom=False)
        m.box(2.42,y,12.48,1.26,1.42,.2,TRIM)
        pane(m,back,y-S,10.86,.78,1.36,y<0,.02)


def roof(m):
    # Chimneys at both end walls. These mark the maximum height.
    chimney(m,-5.6,2.2,1.4,.52,14.26)
    chimney(m,.35,2.2,1.25,.52,14.26)
    chimney(m,-5.05,-2.7,1.2,1.05,14.3)
    # Two skylights and a scuttle, simplified but present in the overview.
    for x,y,w,d in ((-4.75,.75,.85,1.55),(-3.55,-.75,.8,.75)):
        m.box(x,y,12.95,w+.18,d+.18,.34,FRAME,bottom=False)
        m.box(x,y,13.29,w,d,.05,PANE)
    m.box(-3.1,-2.35,12.95,.75,.75,.55,metal("a9b0b2"),bottom=False)
    if m.detail:
        for x,y in ((-.8,-.9),(1.2,-2.2)):
            m.column(x,y,12.9,.07,.62,metal("a9b0b2"),6)


def stoop(m):
    n=9
    if m.detail:
        for i in range(n):
            x=-12.0+i*.215
            m.box((x-W-.0)/2+W,-2.42,-.1 if i==0 else i*2.05/n,W-x,1.62,2.05/n+(.1 if i==0 else 0),STONE,bottom=False)
    else:
        a,b,z=-3.23,-1.61,2.05
        m.quad((-12,b,0),(-12,a,0),(-10.2,a,z),(-10.2,b,z),STONE)
        m.quad((-10.2,b,z),(-10.2,a,z),(W,a,z),(W,b,z),STONE)
        for y,flip in ((a,0),(b,1)):
            p=[(-12,y,0),(W,y,0),(W,y,z),(-10.2,y,z)]
            m.quad(*(p[::-1] if flip else p),STONE)
    if m.detail:
        for y in (-3.18,-1.66):
            m.rail([(-11.9,y,.2),(-11.9,y,1.12),(-10.2,y,2.95),(W,y,2.95)],.035,IRON,4)
            for i in range(1,7):
                x=-11.9+i*.4
                foot=min(2.05,(x+12)/.215*2.05/n)
                m.beam((x,y,foot),(x,y,min(2.95,1.12+(x+11.9)*1.076)),.018,IRON,3)
        m.light(-9.7,-2.42,4.4,3.6,"ffc58a")


def wing(m):
    deck=7.05
    m.prism(WING,-1.6,deck,BRICK,cap=pavers("a08f7d"))
    walls=m.walls(WING)
    street,yard,angle=walls[3],walls[0],walls[2]
    for j in range(4):
        s=.95+j*1.7
        if j==2:
            street.box(s,.12,1.42,.2,2.95,STONE,.06)
            street.panel(s,.15,1.0,2.15,WOOD,.18)
            street.panel(s,2.4,1.0,.45,ROOM,.18)
            street.box(s,-.1,1.55,.8,.22,STONE,.4)
        else:
            pane(m,street,s,.95,.94,1.75,j==1)
        pane(m,street,s,4.25,.94,1.65,j==3)
    pane(m,angle,angle.length/2,4.25,.74,1.65)
    pane(m,angle,angle.length/2,.95,.74,1.75)
    for j in range(4):
        pane(m,yard,1.05+j*1.95,.95,1.0,1.7,j==2)
        pane(m,yard,1.05+j*1.95,4.25,1.0,1.65,j==0)
    for w in (walls[0],walls[2],walls[3]):
        w.box(w.length/2,3.48,w.length,.12,.18,TRIM,.03)
        w.box(w.length/2,deck-.26,w.length+.1,.34,.56,TRIM,-.02)
    # Low brick kerb against the next house, then a light railing.
    walls[1].box(walls[1].length/2,deck,walls[1].length,.24,.3,TRIM,-.14)
    loop=[(3.12,2.33),(9.97,2.33),(10.89,1.43),(10.89,-2.97),(3.12,-2.97)]
    if m.detail:
        for z in (7.72,8.06):
            m.rail([(*p,z) for p in loop],.03,IRON,4)
        for a,b in zip(loop,loop[1:]):
            n=max(2,round(((a[0]-b[0])**2+(a[1]-b[1])**2)**.5/.62))
            for i in range(n):
                x,y=(a[k]+(b[k]-a[k])*i/n for k in (0,1))
                m.beam((x,y,7.3),(x,y,8.06),.02,IRON,3)
    else:
        for a,b in zip(loop,loop[1:]):
            m.beam((*a,8.02),(*b,8.02),.045,IRON,3)
    # The timber screen splits the roof into two decks. Planters edge the yard.
    m.box(7.02,-.32,deck,.1,5.2,1.78,"8c7055",bottom=False)
    for x,w in ((4.6,1.7),(8.7,2.0)):
        m.box(x,-2.55,deck,w,.5,.55,"6d5c4c",bottom=False)
        m.box(x,-2.55,deck+.55,w-.12,.4,.62,"5f8050",bottom=False)
    if m.detail:
        for x,y in ((4.9,.4),(9.0,-.2)):
            m.column(x,y,deck+.66,.52,.06,"d9d0bf",10)
            m.column(x,y,deck,.06,.66,IRON,5)
            for k in (-.86,.86):
                m.box(x+k,y,deck,.46,.5,.44,"d9d0bf",bottom=False)


def build(m):
    corner_house(m)
    shared_wall(m)
    bays(m)
    dormers(m)
    roof(m)
    stoop(m)
    wing(m)
