"""The western gabled warehouse at 184-194 West First Street, Boston.

A free-standing metal shed with a single-slope storage wing on its northwest
corner. Local +Y runs up the shed from West First Street to New Cypher Street.
Zero is 3.1 m NAVD88. A narrow open slot separates the neighbouring shed.
"""
from art import glass, warm, lit

PLACE=dict(name="184–194 West First Street",at=[-71.0506249,42.3425349],angle=-40.9,
           group="building",view=[-3,-3,4,18.45,54,18],detail=60,
           replace=[[(-7.6,-37.1),(11.9,-37.1),(11.9,30.4),(-29.2,30.4),
                     (-29.2,22.1),(-7.6,22.1)]])

W,E,S,N=-7.13,11.73,-36.7,30.0      # shed walls, survey outline
RIDGE,EAST,TOP=2.3,11.83,8.86       # lidar ridge line and slot-side eave
WEST,LOW=-7.28,5.40                 # yard-side eave
AW,AS=-28.75,22.5                   # storage wing
BASE=-1.3

SIDING="8d9a8e"
RIB="78867b"
ROOF="a4aaa8"
SEAM="989f9d"
CAP="b4bab7"
TRIM="c9cec9"
CONCRETE="a9a89f"
DOOR="a9afab"
GROOVE="8b9290"
DARK="39424a"
PANE=glass("3f505c")
STEEL="7d8887"


def roof_z(x):
    end,z=(WEST,LOW) if x<RIDGE else (EAST,5.41)
    return z+(TOP-z)*(x-end)/(RIDGE-end)


def wing_z(y):
    return 5.03-.088*(y-AS)


def gable(m,y,front):
    """One end wall. Its top follows the roof planes."""
    p=[(W,y,BASE),(E,y,BASE),(E,y,roof_z(E)),(RIDGE,y,TOP),(W,y,roof_z(W))]
    if not front:
        p=p[::-1]
    for i in range(1,4):
        m.tri(p[0],p[i],p[i+1],SIDING)


def shed(m):
    gable(m,S,True)
    gable(m,N,False)
    m.quad((W,N,BASE),(W,S,BASE),(W,S,roof_z(W)),(W,N,roof_z(W)),SIDING)
    m.quad((E,S,BASE),(E,N,BASE),(E,N,roof_z(E)),(E,S,roof_z(E)),SIDING)
    s,n=S-.16,N+.16
    m.quad((WEST,n,LOW),(WEST,s,LOW),(RIDGE,s,TOP),(RIDGE,n,TOP),ROOF)
    m.quad((EAST,s,5.41),(EAST,n,5.41),(RIDGE,n,TOP),(RIDGE,s,TOP),ROOF)
    # Pale rake boards make the shallow gable read from the street.
    for y,out in ((s,-1),(n,1)):
        for a,b in ((WEST,RIDGE),(RIDGE,EAST)):
            q=[(a,y,roof_z(a)-.30),(b,y,roof_z(b)-.30),(b,y,roof_z(b)+.02),(a,y,roof_z(a)+.02)]
            m.quad(*(q if out<0 else q[::-1]),TRIM)
    m.quad((WEST,n,LOW-.26),(WEST,s,LOW-.26),(WEST,s,LOW+.02),(WEST,n,LOW+.02),TRIM)
    m.quad((EAST,s,5.15),(EAST,n,5.15),(EAST,n,5.43),(EAST,s,5.43),TRIM)


def wing(m):
    """Three walls and a roof falling away from the yard. Bays are estimated."""
    hi,lo=wing_z(AS),wing_z(N)
    m.quad((W,N,BASE),(AW,N,BASE),(AW,N,lo),(W,N,lo),SIDING)
    m.quad((AW,N,BASE),(AW,AS,BASE),(AW,AS,hi),(AW,N,lo),SIDING)
    # Recessed bay wall, so the open front has depth without an interior.
    m.quad((AW,AS+1.7,BASE),(W,AS+1.7,BASE),(W,AS+1.7,wing_z(AS+1.7)),(AW,AS+1.7,wing_z(AS+1.7)),DARK)
    m.quad((AW,AS+1.7,BASE),(AW,AS+1.7,wing_z(AS+1.7)),(AW,AS,hi),(AW,AS,BASE),DARK)
    y0,y1=AS-.12,N+.28
    z0,z1=wing_z(y0),wing_z(y1)
    x0=AW-.12
    m.quad((x0,y0,z0),(W,y0,z0),(W,y1,z1),(x0,y1,z1),ROOF)
    m.quad((x0,y0,z0-.42),(W,y0,z0-.42),(W,y0,z0),(x0,y0,z0),TRIM)
    m.quad((x0,y1,z1-.26),(x0,y0,z0-.26),(x0,y0,z0),(x0,y1,z1),TRIM)
    m.quad((W,y1,z1-.26),(x0,y1,z1-.26),(x0,y1,z1),(W,y1,z1),TRIM)
    bay=(W-AW)/4
    for i in range(4):
        m.box(AW+.15+i*bay,AS+.12,BASE,.28,.28,hi-.42-BASE,STEEL,top=False,bottom=False)


def door(m,wall,s,w,h,z=0):
    """Overhead door in a pale frame with a concrete threshold."""
    wall.panel(s,z,w+.36,h+.2,TRIM,.04)
    wall.panel(s,z,w,h,DOOR,.08)
    if m.detail:
        for i in range(1,int(h/.62)):
            wall.panel(s,z+i*.62,w,.05,GROOVE,.10)
        for t in (-1,1):
            wall.box(s+t*(w/2+.42),z-.5,.2,.2,1.5,"d0ae49",.42)


def office(m,wall,s,z,w,h,on):
    wall.panel(s,z,w+.18,h+.18,TRIM,.04)
    wall.panel(s,z+.09,w,h,warm("d6ad75") if on else PANE,.08)
    if m.detail:
        wall.panel(s,z+.09,.07,h,TRIM,.11)


def lamp(m,wall,s,z):
    wall.box(s,z,.42,.2,.2,lit("ffd9a0"),.12)
    x,y=wall.xy(s,1.3)
    m.light(x,y,.3,5.2,"ffc98a")


def build(m):
    shed(m)
    wing(m)
    front,rear=m.wall((W,S),(E,S)),m.wall((E,N),(W,N))
    yard=m.wall((W,AS),(W,S))
    # A low concrete kerb below the siding.
    for w in (front,rear,yard):
        w.panel(w.length/2,BASE,w.length,.62-BASE,CONCRETE,.025)

    # West First Street: loading door, small office and the flat door canopy.
    door(m,front,13.2,4.3,4.0,.2)
    front.panel(7.25,.2,1.05,2.2,DARK,.06)
    for i,s in enumerate((1.9,4.4)):
        office(m,front,s,1.35,1.55,1.15,i==1)
    front.box(5.0,3.15,6.2,1.25,.17,STEEL,.62)
    lamp(m,front,13.2,4.55)
    # New Cypher Street and the yard.
    door(m,rear,5.0,4.3,4.0)
    lamp(m,rear,5.0,4.35)
    door(m,yard,13.0,6.1,4.27,-.25)
    lamp(m,yard,13.0,4.45)
    office(m,yard,51.5,1.35,1.5,1.1,False)
    office(m,yard,54.8,1.35,1.5,1.1,True)

    # Small roof flue seen on the yard slope near New Cypher Street.
    z=roof_z(-1.7)
    m.column(-1.7,26,z-.2,.13,.72,STEEL,8 if m.detail else 5)
    # Ridge cap, held below the lidar maximum.
    for a,b in ((RIDGE-.3,RIDGE),(RIDGE,RIDGE+.3)):
        m.quad((a,S-.16,roof_z(a)+.045),(b,S-.16,roof_z(b)+.045),
               (b,N+.16,roof_z(b)+.045),(a,N+.16,roof_z(a)+.045),CAP)

    if m.detail:
        # Ribs every 1.5 m give the plain siding its steel panel rhythm.
        def ribs(w,x_of,top,skip):
            n=round(w.length/1.5)
            for i in range(1,n):
                s=w.length*i/n
                if any(a<s<b for a,b in skip):
                    continue
                w.panel(s,.62,.09,top(x_of(s))-.95,RIB,.03)
        ribs(front,lambda s:W+s,roof_z,((.9,8.1),(10.6,15.8)))
        ribs(rear,lambda s:E-s,roof_z,((2.5,7.5),))
        ribs(yard,lambda s:W,roof_z,((9.4,16.6),(50.5,55.9)))
        back=m.wall((W,N),(AW,N))
        ribs(back,lambda s:N,wing_z,())
        side=m.wall((AW,N),(AW,AS))
        ribs(side,lambda s:N-s,wing_z,())
        # Standing seams run down both slopes, every 3 m.
        for i in range(1,22):
            y=S+(N-S)*i/22
            for a,b in ((WEST+.05,RIDGE-.32),(RIDGE+.32,EAST-.05)):
                m.quad((a,y-.05,roof_z(a)+.03),(b,y-.05,roof_z(b)+.03),
                       (b,y+.05,roof_z(b)+.03),(a,y+.05,roof_z(a)+.03),SEAM)
        # Downpipes along the long yard elevation.
        for y in (18,3,-12,-27,-36.2):
            m.beam((W-.1,y,LOW-.1),(W-.1,y,-.2),.05,TRIM,4)
