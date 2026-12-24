"""John R. Park Building, 1914. Limestone wings, Ionic portico and central attic.

Local origin is survey metre (-152, 223). West (-X) faces Presidents Circle.
Plan edges and roof levels follow the 2 m lidar grid. Facade detail is by eye.
The detail threshold is low because the engine measures model distance from
sea level, and this campus stands about 1,410 m above it.
"""
from art import ashlar, brass, glass, pavers, rectangle, standing_seam, warm, washed, window

PLACE=dict(name="Park Building",group="civic",at=[-111.8488002,40.7650081],angle=0,
           view=[-3,0,8,18.75,49,42],detail=25,replace=[])

STONE=ashlar("eee7d9")
PLAIN="f1eadc"
TRIM="e5dac4"
SHADE="cdbd9c"
GRANITE=ashlar("a3a8ab")
STEP="b4b6b5"
ROOF=standing_seam("8f8876")
EDGE="a4a8a5"
CAP=standing_seam("747d84")
PANE=glass("3d4c5a")
BAR="2c3238"
ROOM=window("ffd9a0")
BRONZE=brass("6d4a31")

BASE=3.2      # granite top and portico floor
ORDER=12.0    # underside of the entablature
CORNICE=14.35
ATTIC=17.1


def pane(w,s,z,wide,high,seed,tall=False,out=.05):
    """One sash. The same deterministic rooms are lit at both scales."""
    lamp=(seed*7919^seed*seed*131)%101<13
    w.panel(s,z,wide,high,ROOM if lamp else PANE,out)
    if not w.model.detail:
        return
    w.panel(s,z-.2,wide+.4,.2,TRIM,out+.05)
    if tall:
        for u in (-.3,.3):
            w.panel(s+u*wide,z,.07,high,BAR,.08)
        for v in (.2,.5,.8):
            w.panel(s,z+v*high,wide,.07,BAR,.085)
    else:
        w.panel(s,z+high*.5,wide,.08,BAR,out+.03)


def bays(w,first,last,n,seed,basement=True,skip=()):
    """Basement light, square window and tall library window in each bay."""
    pitch=(last-first)/n
    for i in range(n):
        s=first+(i+.5)*pitch
        if basement and i not in skip:
            pane(w,s,1.05,1.05,1.35,seed+i,out=.3)
        if i not in skip:
            pane(w,s,4.45,1.3,1.95,seed+31+i)
        pane(w,s,7.85,1.6,3.35,seed+67+i,True)
    for i in range(n+1):
        w.box(first+i*pitch,7.45,.72,.24,ORDER-7.45,PLAIN,.12)
    w.box((first+last)/2,7.2,last-first+.7,.34,.25,TRIM,.17)


def dentils(w,first,last,z,out,pitch=1.05):
    n=round((last-first)/pitch)
    for i in range(n):
        s=first+(i+.5)*(last-first)/n
        w.panel(s,z,.5,.3,SHADE,out)


def ionic(m,x,y,z,top,r):
    """Shaft with swelling base, two side scrolls and a square abacus."""
    n=14 if m.detail else 7
    m.box(x,y,z,r*2.7,r*2.7,.42,TRIM)
    if m.detail:
        m.lathe(x,y,[(r*1.28,z+.42),(r*1.3,z+.58),(r*1.08,z+.74)],TRIM,n)
    m.column(x,y,z+.42,r,top-z-.95,PLAIN,n,r*.86,cap=False)
    if m.detail:
        for v in (-1,1):
            m.beam((x-r*1.08,y+v*r*.92,top-.38),(x+r*1.08,y+v*r*.92,top-.38),.24,TRIM,8)
    m.box(x,y,top-.55,r*2.05,r*2.1,.4,TRIM)
    m.box(x,y,top-.16,r*2.4,r*2.5,.16,TRIM)


def entablature(m,x,y,w,d):
    """Frieze and overhanging cornice. w,d are the finished cornice size."""
    m.box(x,y,ORDER,w-1.3,d-1.3,1.45,STONE)
    m.box(x,y,13.42,w-.75,d-.75,.4,TRIM)
    m.box(x,y,13.82,w,d,CORNICE-13.82,TRIM)


def wings(m):
    m.box(0,0,-.8,22.9,69.1,4,GRANITE,bottom=False)
    m.box(0,0,BASE,22.4,68.6,ORDER-BASE,STONE,top=False,bottom=False)
    m.box(0,0,6.75,22.62,68.82,.22,TRIM)
    entablature(m,0,0,24,70)
    m.box(0,0,CORNICE,22,68.2,2.4,PLAIN,top=False,bottom=False)
    m.box(0,0,16.72,22.4,68.6,ATTIC-16.72,TRIM)
    # A steep perimeter strip rises to two very shallow planes and a north-south ridge.
    low=rectangle(0,0,22,68.2)
    high=rectangle(0,0,19,62.6)
    m.sides(low,ATTIC+.02,high,18.3,EDGE)
    a,b,c,d=[(*p,18.3) for p in high]
    s,n=(0,-30,19.12),(0,30,19.12)
    m.quad(b,c,n,s,ROOF); m.quad(d,a,s,n,ROOF)
    m.tri(a,b,s,ROOF); m.tri(c,d,n,ROOF)
    if m.detail:
        m.beam((0,-30,19.12),(0,30,19.12),.09,EDGE,4)

    west=m.wall((-11.2,34.3),(-11.2,-34.3))
    east=m.wall((11.2,-34.3),(11.2,34.3))
    south=m.wall((-11.2,-34.3),(11.2,-34.3))
    north=m.wall((11.2,34.3),(-11.2,34.3))
    for a,b,k in ((9.8,26.0,1),(42.6,58.8,12)):
        bays(west,a,b,7,k)
    for a,b,k in ((6.7,26.0,40),(42.6,61.9,53)):
        bays(east,a,b,7,k)
    bays(south,2,20.4,5,80,skip=(1,2,3))
    bays(north,2,20.4,5,93,skip=(1,2,3))
    if m.detail:
        for w,size in ((west,68.6),(east,68.6),(south,22.4),(north,22.4)):
            dentils(w,-.2,size+.2,13.47,.46)


def pavilions(m):
    for q in (-1,1):
        y=q*29.9
        # Four free-standing columns, paired either side of one tall opening.
        m.box(-12.25,y,-.8,2.7,10.1,4,GRANITE)
        m.box(-12.15,y,ORDER,2.3,9.2,1.45,STONE)
        m.box(-12.3,y,13.42,2.4,9.7,.4,TRIM)
        m.box(-12.45,y,13.8,2.5,10.3,.6,TRIM)
        m.box(-11.45,y,14.4,1.5,8.9,2.45,PLAIN)
        m.box(-11.45,y,16.85,1.9,9.3,.42,TRIM)
        for v in (-3.85,-2.35,2.35,3.85):
            ionic(m,-12.55,y+v,BASE,ORDER,.53)
        w=m.wall((-11.2,y+5),(-11.2,y-5))
        pane(w,5,7.85,1.75,3.35,121+q,True)
        w.arch(5,4,1.45,2.6,PANE,.06,8 if m.detail else 4)
        w.box(5,7.2,2.7,.3,.25,TRIM,.15)
        g=m.wall((-13.6,y+5),(-13.6,y-5))
        pane(g,5,1.05,1.2,1.35,130+q)
        t=m.wall((-12.2,y+5),(-12.2,y-5))
        for s in (4.35,5.65):
            t.panel(s,15.05,.85,1.35,PANE,.05)
        if m.detail:
            dentils(m.wall((-13.5,y+5),(-13.5,y-5)),.5,9.5,13.47,.05)
            for s in (2.05,7.95):
                t.panel(s,15,1.7,1.45,TRIM,.05)
        # The survey also records a narrower projecting bay on the east side.
        m.box(12.15,q*31,-.8,2.1,4.6,12.8,STONE)
        m.box(12.2,q*31,ORDER,2.3,5,1.8,PLAIN)
        m.box(12.35,q*31,13.8,2.6,5.4,.6,TRIM)
        w=m.wall((13.2,q*31-2.3),(13.2,q*31+2.3))
        pane(w,2.3,7.85,1.6,3.35,140+q,True)
        pane(w,2.3,4.45,1.3,1.95,150+q)


def attic(m):
    """The central block, stepped up behind the pediment."""
    m.box(0,0,14.4,22.9,16.4,5.05,STONE,bottom=False)
    m.box(0,0,19.45,23.3,16.8,.3,TRIM)
    m.box(0,0,19.75,22.7,15.1,1.35,PLAIN,bottom=False)
    m.box(0,0,21.1,23.3,15.6,.25,TRIM)
    # Open parapet around the shallow well and its hipped roof.
    for y in (-7.25,7.25):
        m.box(0,y,21.35,23,.6,.8,TRIM)
    for x in (-11.2,11.2):
        m.box(x,0,21.35,.6,13.9,.8,TRIM)
    eave=rectangle(0,0,20.4,12.2)
    e=[(*p,21.75) for p in eave]
    w,o=(-5.2,0,25.4),(5.2,0,25.4)
    m.quad(e[0],e[1],o,w,CAP); m.quad(e[2],e[3],w,o,CAP)
    m.tri(e[1],e[2],o,CAP); m.tri(e[3],e[0],w,CAP)
    if m.detail:
        m.beam(w,o,.1,EDGE,4)
        for p,r in zip(e,(w,o,o,w)):
            m.beam(p,r,.08,EDGE,4)
        # A fine, low crest with corner accents. The carved pattern is not reproduced.
        for i in range(25):
            m.box(-11.25,-6.96+i*.58,22.13,.22,.3,.3 if i%6 else .55,TRIM)
        for y in (-7.25,7.25):
            for i in range(20):
                m.box(-10.2+i*1.1,y,22.13,.42,.22,.3 if i%6 else .5,TRIM)
        face=m.wall((-11.5,7.5),(-11.5,-7.5))
        for i in range(12):
            face.panel(1.2+i*1.145,21.5,.7,.48,SHADE,.05)


def portico(m):
    # Granite podium, wide front stair and flat cheek blocks.
    m.box(-14.75,0,-.9,7.1,15.2,BASE+.9,GRANITE,top=pavers("b7b9b8"),bottom=False)
    n=16 if m.detail else 5
    for i in range(n):
        x0=-18.3-5.4*i/n
        top=BASE-(i+1)*(BASE+.3)/(n+1)
        m.box(x0-2.7/n,0,-.9,5.4/n,10.4,top+.9,STEP,bottom=False)
    for y in (-6.4,6.4):
        m.box(-20.1,y,-.9,3.6,2.4,BASE+.8,GRANITE,bottom=False)
        m.box(-20.1,y,BASE-.1,3.8,2.6,.2,STEP)
    # Paired outer columns and two single inner columns.
    for y in (-6.75,-5.25,-2.05,2.05,5.25,6.75):
        ionic(m,-17.1,y,BASE,ORDER,.56)
    m.box(-14.35,0,ORDER,6.9,14.9,1.45,STONE)
    m.box(-14.5,0,13.42,7.2,15.4,.4,TRIM)
    m.box(-14.65,0,13.82,7.5,16.2,.55,TRIM)
    # Pediment, with a recessed face and its roof running back to the attic.
    m.tri((-17.65,7.2,14.37),(-17.65,-7.2,14.37),(-17.65,0,17.05),PLAIN)
    for q in (-1,1):
        a,b=(-18.4,q*8.1,14.62),(-18.4,0,17.65)
        c,d=(-11.4,0,17.65),(-11.4,q*8.1,14.62)
        m.quad(*((a,b,c,d) if q>0 else (d,c,b,a)),EDGE)
        # Raking cornice.
        f=lambda p,z:(p[0],p[1],p[2]-z)
        front=(a,f(a,.45),f(b,.45),b)
        m.quad(*(front if q>0 else front[::-1]),TRIM)
        lip=[f(a,.45),f(b,.45)]
        inner=[(-17.65,*lip[1][1:]),(-17.65,*lip[0][1:])]
        soffit=(lip[0],inner[1],inner[0],lip[1])
        m.quad(*(soffit if q>0 else soffit[::-1]),SHADE)
    if m.detail:
        m.box(-18.1,0,17.6,.5,.95,.75,TRIM)
        for y in (-7.75,7.75):
            m.box(-18.05,y,14.75,.5,.6,.6,TRIM)
        dentils(m.wall((-18.1,7.6),(-18.1,-7.6)),0,15.2,13.47,.04)
        dentils(m.wall((-18,-7.7),(-11.6,-7.7)),0,6.4,13.47,.04)
        dentils(m.wall((-11.6,7.7),(-18,7.7)),0,6.4,13.47,.04)
    # Rear wall of the porch: three tall windows above door and blank niches.
    w=m.wall((-11.2,7.5),(-11.2,-7.5))
    for i,s in enumerate((3.8,7.5,11.2)):
        pane(w,s,8,1.75,3.4,(8,3,14)[i],True)
    for s in (1.7,5.65,9.35,13.3):
        w.box(s,BASE,.85,.3,ORDER-BASE,PLAIN,.15)
    w.box(7.5,BASE,2.9,.3,3.65,PLAIN,.15)
    w.box(7.5,6.85,3.3,.6,.3,TRIM,.3)
    w.panel(7.5,BASE,1.9,3.0,BRONZE,.34)
    for s in (3.7,11.3):
        w.arch(s,BASE+.35,1.55,2.75,"b9b1a0",.06,8 if m.detail else 4)
    for s in (5.55,9.45):
        w.box(s,5.35,.32,.3,.4,warm("ffd9a0"),.48)
        m.light(-12.4,7.5-s,5.5,6.5,"ffd2a0")
    if m.detail:
        w.panel(7.5,BASE,.06,3.0,BAR,.36)
        for s in (3.8,11.2):
            w.panel(s,7.05,1.7,.45,SHADE,.06)
        for y in (-1.9,1.9):
            path=[(-18.5,y,BASE+.95),(-23.6,y,.85)]
            m.rail(path,.045,BAR,4)
            for t in (0,.33,.66,1):
                x=path[0][0]+t*(path[1][0]-path[0][0])
                z=path[0][2]+t*(path[1][2]-path[0][2])
                m.beam((x,y,z-1.05),(x,y,z),.035,BAR,4)


def extension(m):
    """The eastern arm shown by the survey, with a low east-west ridge."""
    m.box(17.6,0,-.8,12.8,15,4,GRANITE,bottom=False)
    m.box(17.5,0,BASE,12.6,14.8,13.7,STONE,top=False,bottom=False)
    m.box(17.7,0,16.75,13,15.4,.4,TRIM)
    e=[(*p,17.17) for p in rectangle(17.7,0,12.8,15.2)]
    a,b=(11.3,0,18.1),(24.1,0,18.1)
    m.quad(e[0],e[1],b,a,ROOF); m.quad(e[2],e[3],a,b,ROOF); m.tri(e[1],e[2],b,TRIM)
    m.box(17.6,0,6.75,12.9,15.1,.22,TRIM)
    for k,w in enumerate((m.wall((12.5,-7.4),(23.8,-7.4)),m.wall((23.8,7.4),(12.5,7.4)),
                          m.wall((23.8,-7.4),(23.8,7.4)))):
        c=4 if k==2 else 3
        for i in range(c):
            s=w.length*(i+.5)/c
            pane(w,s,4.45,1.3,1.95,160+k*9+i)
            pane(w,s,7.85,1.6,3.35,190+k*9+i,True)
            pane(w,s,13.1,1.3,1.8,220+k*9+i)


def ends(m):
    # The lidar shows an 8.1 m porch at the south end and a 3 m enclosure north.
    m.box(0,-35.6,-.8,12,2.6,1.2,GRANITE,bottom=False)
    for x in (-5.4,-1.9,1.9,5.4):
        m.box(x,-36.3,.4,.9,.9,6.5,PLAIN)
    m.box(0,-35.6,6.9,12,2.6,.8,STONE)
    m.box(0,-35.6,7.7,12.5,2.9,.4,TRIM)
    w=m.wall((-11.2,-34.6),(11.2,-34.6))
    w.panel(11.2,.4,2.1,2.8,BRONZE,.06)
    for s in (7.55,14.85):
        w.panel(s,1.2,1.5,2.2,PANE,.06)
    m.box(-1,35.6,-.8,10,2.6,3.8,GRANITE,bottom=False)


def build(m):
    wings(m)
    pavilions(m)
    attic(m)
    portico(m)
    extension(m)
    ends(m)
