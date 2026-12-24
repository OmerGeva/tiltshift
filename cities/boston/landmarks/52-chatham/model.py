"""52-54 Chatham Street. A 1986 electric substation dressed as a market block.

Pink stone wraps the base, attic and cornice on three street fronts. Blind
window reveals mark the brick between them. The alley side is brick to the top.
Heights are metres above the surrounding street, fitted to 2021 lidar.
"""
from math import hypot
from art import brick, ashlar, glass, metal, warm

PLACE=dict(name="52–54 Chatham Street",group="detail",at=[-71.0549352,42.3594821],angle=10.16,
           view=[0,0,12,18.95,50,214],replace=[[0,0,20,7]],detail=40)
BRICK=brick("9d6552")
BLIND=brick("875544")
JOINT="6f4436"
STONE=ashlar("cbb2a6")
TRIM="dbc7ba"
COPING="e5d5c9"
SHADE="a98f86"
ROOF="d9d8d3"
VOID=glass("2d343b")
FRAME=metal("5b5350")
VENT=metal("c9cac5")
DARK=metal("5d666c")

# Street wall corners in the rotated frame. South, east, north, west edges.
WALLS=[(-17.01,-8.66),(18.72,-6.97),(18.62,7.06),(-16.96,8.73)]
BELT,SILL,LEDGE,DECK,TOP=8.12,19.3,23.9,24.8,25.42


def offset(ring,distances):
    """Move each edge outward by its own distance and mitre the corners."""
    lines=[]
    for i,(x,y) in enumerate(ring):
        u,v=ring[(i+1)%len(ring)]
        n=hypot(u-x,v-y)
        a,b=(v-y)/n,(x-u)/n
        lines.append((a,b,a*x+b*y+distances[i]))
    out=[]
    for i,(c,d,q) in enumerate(lines):
        a,b,p=lines[i-1]
        k=a*d-b*c
        out.append(((p*d-b*q)/k,(a*q-p*c)/k))
    return out


INNER=offset(WALLS,[-.42]*4)


def slab(m,side,a,b,z,top,paint,cap=None,bottom=False):
    """A piece of thick wall. Its ends meet the next wall on a mitre."""
    w=m.wall(WALLS[side],WALLS[(side+1)%4])
    inner_a=INNER[side] if a<=0 else w.xy(a,-.42)
    inner_b=INNER[(side+1)%4] if b>=w.length else w.xy(b,-.42)
    m.prism([w.xy(max(0,a)),w.xy(min(w.length,b)),inner_b,inner_a],z,top,paint,cap,bottom=bottom)


def openings(side,length):
    """Centres, widths and whether each opening is one of the large ones."""
    mid=length/2
    if side==1:
        return [(2.62,1.3,0),(mid-2.5,1.95,1),(mid,1.95,1),(mid+2.5,1.95,1),(length-2.62,1.3,0)]
    if side==3:
        return [(3.15,1.9,0),(mid-2.35,1.9,1),(mid,1.9,1),(mid+2.35,1.9,1),(length-3.15,1.9,0)]
    bay=(length-5.3)/4
    return [(2.65+(i+.5)*bay+k*2.32,1.86,1) for i in range(4) for k in (-1,0,1)]


def band(m,side,holes,z,top,paint):
    """Solid wall between a row of openings."""
    w=m.wall(WALLS[side],WALLS[(side+1)%4])
    a=0
    for s,width,_ in holes+[(w.length+1,2,0)]:
        slab(m,side,a,min(w.length,s-width/2),z,top,paint,cap=False)
        a=s+width/2


def street_front(m,side):
    w=m.wall(WALLS[side],WALLS[(side+1)%4])
    holes=openings(side,w.length)
    mid=w.length/2
    # Base with tall openings split by a stone spandrel.
    slab(m,side,0,w.length,-.6,.55,SHADE)
    band(m,side,holes,.55,7.2,STONE)
    slab(m,side,0,w.length,7.2,BELT,STONE,TRIM,True)
    w.box(mid,7.92,w.length+.12,.3,.22,TRIM)
    # Attic, with a deeper stone apron below the central openings.
    left,right=holes[0][0]-holes[0][1]/2,holes[-1][0]+holes[-1][1]/2
    w.box(mid,18.35,right-left+.5,.12,.86,STONE,.02)
    slab(m,side,0,w.length,SILL-.1,SILL+.14,TRIM)
    band(m,side,holes,SILL+.14,22.35,STONE)
    slab(m,side,0,w.length,22.35,TOP-.2,STONE,bottom=True)
    lamp={1:(4,),2:(7,),3:(0,)}[side]
    for i,(s,width,large) in enumerate(holes):
        slab(m,side,s-width/2,s+width/2,3.18,3.7,STONE,TRIM,True)
        # Blind window reveals continue the rhythm over the brick storeys.
        for z in (8.95,12.15,15.35):
            w.panel(s,z,width-.12,2.15,BLIND,.03)
            if m.detail:
                w.panel(s,z-.09,width+.06,.09,JOINT,.045)
                w.panel(s,z+2.15,width+.06,.07,JOINT,.045)
        if not large:
            slab(m,side,s-width/2,s+width/2,SILL+.14,SILL+.75,STONE,TRIM)
        if i in lamp:
            w.panel(s,SILL+.8 if not large else 3.75,width-.16,2.1 if not large else 1.5,warm("6a5b4a"),-.36)
        if m.detail:
            w.panel(s,3.78,.07,3.4,FRAME,-.33)
            for z in (1.35,2.25):
                w.panel(s,z,width,.07,FRAME,-.33)
            if large:
                w.panel(s,SILL+.16,.07,3.03,FRAME,-.33)
    if m.detail:
        for (a,u,_),(b,v,_) in zip(holes,holes[1:]):
            s=(a+u/2+b-v/2)/2
            w.panel(s,BELT+.05,.08,18.3-BELT,JOINT,.028)
            w.box(s,SILL+.16,.2,.1,3.05,TRIM,.02)
        for s in (left-.24,right+.24):
            w.panel(s,BELT+.05,.08,SILL-BELT-.2,JOINT,.028)
        # Coursed corner blocks and panel joints over the attic.
        for a,b in ((.03,left-.3),(right+.3,w.length-.03)):
            for j in range(5):
                w.panel((a+b)/2,SILL+.62+j*.58,b-a,.055,SHADE,.025)
        n=round(w.length/2.35)
        for j in range(1,n):
            w.panel(j*w.length/n,LEDGE+.03,.045,TOP-LEDGE-.25,SHADE,.025)
            w.panel(j*w.length/n,22.45,.045,.86,SHADE,.025)


def alley_front(m):
    w=m.wall(WALLS[0],WALLS[1])
    slab(m,0,0,w.length,-.6,BELT,BRICK)
    slab(m,0,0,w.length,SILL,TOP-.2,BRICK)
    for z in (BELT-.2,SILL-.12):
        w.box(w.length/2,z,w.length,.26,.2,TRIM,.02)
    bay=(w.length-5.3)/4
    for i in range(4):
        middle=2.65+(i+.5)*bay
        for k in (-1,0,1):
            s=middle+k*1.86
            a,b=s-.82,s+.82
            for z in (9.1,12.3,15.5):
                w.panel(s,z,1.64,2.25,BLIND,.03)
            # Three lights share one shallow arch under the parapet.
            crown=lambda x:22.62-.062*(x-middle)**2
            for j in range(4 if m.detail else 1):
                n=4 if m.detail else 1
                p,q=a+(b-a)*j/n,a+(b-a)*(j+1)/n
                m.quad(w.pt(p,SILL+.45,.03),w.pt(q,SILL+.45,.03),w.pt(q,crown(q),.03),w.pt(p,crown(p),.03),BLIND)
                if m.detail:
                    m.quad(w.pt(p,crown(p),.045),w.pt(q,crown(q),.045),w.pt(q,crown(q)+.09,.045),w.pt(p,crown(p)+.09,.045),JOINT)
        if m.detail:
            w.box(middle,24.25,.42,.3,.16,VENT,.12)
    if m.detail:
        for i in range(5):
            w.panel(2.65+i*bay,BELT+.05,.08,TOP-BELT-.3,JOINT,.028)
    # The cornice returns around each corner and stops.
    for s in (1.05,w.length-1.05):
        w.box(s,23.36,2.1,.6,.54,TRIM,.29)


def roof(m):
    m.cap(offset(WALLS,[-.4]*4),DECK,ROOF)
    outer,inner=offset(WALLS,[.12]*4),offset(WALLS,[-.72]*4)
    m.sides(outer,TOP-.2,outer,TOP,COPING)
    m.cap(outer,TOP,COPING,[inner[::-1]])
    m.sides(inner[::-1],DECK,inner[::-1],TOP,TRIM)
    # Small capped vents, two taller exhausts and a low twin-fan unit.
    for x,y,w,d,h,paint in (
            (-15.26,5.99,1.25,1.25,.9,VENT),(-11.62,6.05,1.25,1.25,.88,VENT),
            (-12.5,2.24,1.45,2.7,.9,VENT),(-15.28,-1.33,1.2,1.2,.87,VENT),
            (-11.6,-1.27,1.2,1.2,.81,VENT),(-15.2,-6.87,1.15,1.15,.74,VENT),
            (-7.94,-7.0,1.05,1.05,.87,VENT),(-5.57,3.54,1.4,1.4,1.44,DARK),
            (1.74,2.33,1.4,1.4,1.46,DARK),(2.04,-5.65,1.0,1.0,.84,DARK),
            (12.77,-5.85,1.15,1.15,.89,VENT),(-12.7,-5.65,1.0,2.6,.32,VENT)):
        if m.detail and h>.4:
            m.box(x,y,DECK,w*.8,d*.8,h-.32,"d9d9d3",top=False,bottom=False)
            m.box(x,y,DECK+h-.32,w,d,.32,paint)
        else:
            m.box(x,y,DECK,w,d,h,paint,bottom=False)
    if m.detail:
        for y in (1.62,2.86):
            m.column(-12.5,y,DECK+.9,.5,.05,DARK,12)
            m.column(-12.5,y,DECK+.95,.14,.05,VENT,8)


def build(m):
    # A dark recessed core sits behind every opening.
    m.sides(INNER,0,INNER,BELT,VOID)
    m.sides(INNER,SILL,INNER,22.6,VOID)
    m.sides(WALLS,BELT,WALLS,SILL,BRICK)
    for side in (1,2,3):
        street_front(m,side)
    alley_front(m)
    low=offset(WALLS,[-.2,.06,.06,.06])
    lip=offset(WALLS,[-.2,.58,.58,.58])
    m.prism(low,23.36,23.66,TRIM,False,lip)
    m.prism(lip,23.66,LEDGE,TRIM)
    roof(m)
    # Shaded wall lamps on the street piers.
    for side in (1,2,3):
        w=m.wall(WALLS[side],WALLS[(side+1)%4])
        spots=(1.2,w.length/2,w.length-1.2) if side==2 else (w.length-.95,)
        for s in spots:
            if m.detail:
                w.box(s,3.3,.2,.24,.42,DARK,.12)
            m.light(*w.xy(s,.7),3.2,4.2,"ffc68a")
