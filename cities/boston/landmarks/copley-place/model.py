"""Copley Place. Four linked office blocks around a glass atrium, on a retail podium.

Outlines and heights are rounded from the Boston 3D survey (PDDL). Bands, bays,
storefronts and the open underside of the bridge are original estimates.
The adjoining Marriott, Westin and garage stay in the city survey.
"""
from math import atan2, cos, sin
from art import glass, metal, warm, scale

PLACE = dict(name="Copley Place", at=[-71.0776932,42.3472646], angle=0, group="building",
             view=[22,-6,20,17.2,55,312], detail=60,
             # Selected by survey representative points. Leaves the Marriott (west),
             # the garage (south), the Huntington arcade and both other bridges.
             replace=[[(-60,-48),(-10,-82),(6,-93),(14,-93),(62,-47),(95,-22),(112,-3),
                       (122,24),(106,62),(80,80),(48,82),(22,56),(-30,54),(-60,30)]])

STONE="b9aa9b"
BAND="98887b"
TRIM="cabdaf"
PANE=glass("33424a")
SHOP=glass("3d5358")
GREEN=glass("4a7272")
ROOM=warm("53544c")
ATRIUM=glass("6f9c9d")
STEEL=metal("c3cbcb")
DARK="4b5054"
PALE="cfcec7"
GRAVEL="a19b91"

OFFICE=[(6.9,35.9),(-1.4,35.5),(-11.2,44.2),(-66.4,41.2),(-84.4,21.1),(-64.8,2.6),(-46.9,3.6),
        (-46,-13.2),(-63.4,-32.8),(-43.4,-50.9),(-6.2,-48.9),(2.5,-39.5),(10.9,-39),(20.4,-47.4),
        (57.7,-45.4),(75.9,-25.2),(56.3,-7.1),(55.3,9.9),(73,29.5),(53.2,47.9),(15.6,45.7)]
PODIUM=[(-128.2,-30.5),(-109.2,-47.6),(-108.2,-46.4),(-101.8,-46.1),(-100.8,-47),(-83.8,-27.9),
        (-75.9,-27.4),(-66.5,-35.9),(-69,-38.8),(-4.1,-96.4),(-.4,-92.3),(12.8,-93.3),(13.9,-94.1),
        (22.5,-82.3),(56.5,-44.3),(40,0),(-55,39),(-72.1,40.9),(-102.1,7.5),(-101.6,-.8)]
STORE=[(62.5,39.2),(73,29.5),(55.3,9.9),(56.3,-7.1),(74.8,-24.2),(91.2,-6),(93.1,-6.1),(92.7,-1.4),
       (97.6,-1.1),(119.2,23),(105.7,59.9),(79.2,58.4)]
ANNEX=[(92.3,-7),(108.9,-6.9),(115,.1),(110.4,13.2),(97.6,-1.1),(92.7,-1.4)]
TERRACE=[(-30.1,43.2),(-11.2,44.2),(-1.4,35.5),(6.9,35.9),(15.6,45.7),(34,46.7),(26.9,52.9),(-23.3,50.1)]
DOME=[(-12,7.4),(-11.3,-3.6),(.2,-14.1),(11.4,-13.3),(21.2,-1.5),(20.5,9.5),(9.2,19.3),(-1.9,18.6)]

ROOF=51.8
TOP=53.3
FLOOR=25.35
RISE=3.72
TILT=.053


def ccw(ring):
    s=sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(ring,ring[1:]+ring[:1]))
    return ring if s>0 else ring[::-1]


def parapet(m,w,z,top,tint=STONE,thick=.55):
    w.box(w.length/2,z,w.length,thick,top-z,tint,-thick/2,TRIM)


def bands(m,w,z0,z1,step=3.7):
    """Alternating light and dark aggregate, as deep courses on the blank podium."""
    n=max(1,round((z1-z0)/step))
    for i in range(n):
        z=z0+(z1-z0)*i/n
        w.panel(w.length/2,z+.18,w.length,1.15,BAND,.05)
        if m.detail:
            w.panel(w.length/2,z+2.12,w.length,.26,BAND,.05)


def shops(m,w,z,h,seed,margin=1.5):
    """Dark street glazing. A minority of bays is occupied at night."""
    n=max(1,round((w.length-2*margin)/5.4))
    pitch=(w.length-2*margin)/n
    w.panel(w.length/2,z,w.length-2*margin,h,SHOP,.09)
    for i in range(n):
        s=margin+pitch*(i+.5)
        if (i*5+seed)%4==0:
            w.panel(s,z+.25,pitch-.7,h-.6,ROOM,.14)
    for i in range(n+1):
        w.box(margin+pitch*i,z-.3,.55 if m.detail else .8,.5,h+.5,STONE,.2)


def offices(m):
    ring=ccw(OFFICE)
    m.prism(ring,-1.5,ROOF,STONE,cap=False)
    # The west roof has been resurfaced white, the east is still ballast.
    # Split on the line x=0 through the two reentrant bays.
    # Seam points are interpolated on the two edges that cross x=0.
    halves=([],[])
    for p,q in zip(ring,ring[1:]+ring[:1]):
        halves[p[0]>0].append(p)
        if (p[0]>0)!=(q[0]>0):
            t=p[0]/(p[0]-q[0])
            cut=(0,p[1]+(q[1]-p[1])*t)
            for half in halves:
                half.append(cut)
    for half,tint in zip(halves,(PALE,GRAVEL)):
        m.cap(half,ROOF,tint)
    for i,w in enumerate(m.walls(ring)):
        parapet(m,w,ROOF,TOP)
        bays=max(1,round((w.length-1.2)/3.05))
        pitch=(w.length-1.2)/bays
        for k in range(7):
            z=FLOOR+k*RISE
            w.panel(w.length/2,z+1.35,w.length-1.0,1.82,PANE,.07)
            for j in range(bays):
                # Small clusters, never a complete floor.
                g=j//2
                if ((i*73+k*151+g*199+(i+3)*(k+5)*(g+7)*31)%1009)%13<2 and (j+k+i)%4:
                    w.panel(.6+pitch*(j+.5),z+1.43,pitch-.34,1.64,ROOM,.12)
            w.panel(w.length/2,z+.32,w.length,.36,BAND,.055)
            if m.detail:
                w.panel(w.length/2,z+3.26,w.length,.17,TRIM,.1)
                for j in range(1,bays):
                    w.panel(.6+pitch*j,z+1.35,.16,1.82,DARK if j%2 else STONE,.15)
        w.panel(w.length/2,52.1,w.length,.4,BAND,.055)
        # Huntington Avenue and one corridor face run down past the podium roof.
        mid=((w.a[0]+w.b[0])/2,(w.a[1]+w.b[1])/2)
        if (mid[1]>40 and w.length>30) or w.a==(57.7,-45.4):
            lower(m,w,i)


def lower(m,w,i):
    n=max(2,round(w.length/7.6))
    for z in (6.4,12.2,18.2):
        w.panel(w.length/2,z+1.9,w.length-1.4,2.1,PANE,.07)
        w.panel(w.length/2,z+.2,w.length,.7,BAND,.055)
        for j in range(n):
            if (j*3+round(z)+i)%7==0:
                w.panel(w.length*(j+.5)/n,z+2.02,w.length/n*.42,1.84,ROOM,.12)
    w.panel(w.length/2,.4,w.length-1.4,4.9,SHOP,.07)
    for j in range(n+1):
        w.box(.7+(w.length-1.4)*j/n,-1,.9,.55,25.2,STONE,.2)


def skylight(m,x,y,z,r,rise,tint=ATRIUM,phase=.4457,ribs=True):
    m.column(x,y,z-.02,r*1.06,.5,STEEL,8,cap=False,phase=phase)
    m.column(x,y,z+.4,r,rise,tint,8,upper=0,phase=phase)
    if m.detail and ribs:
        for i in range(8):
            a=phase+i*.785398
            m.beam((x+r*cos(a),y+r*sin(a),z+.44),(x,y,z+rise+.44),.08,STEEL,4)


def atrium(m):
    base=ccw(DOME)
    m.prism(base,ROOF,53.9,TRIM)
    mid=(4.6,2.75)
    foot=scale(base,.875,*mid)
    # Four gables rise from the octagon to a square lantern over the court.
    square=ccw([(.3,-2.1),(9.5,-1.5),(8.9,7.8),(-.3,7.2)])
    m.sides(foot,53.9,foot,55.2,STEEL)
    m.sides(square,60.4,[mid]*4,63.2,ATRIUM)
    near=lambda p:min(range(4),key=lambda k:(square[k][0]-p[0])**2+(square[k][1]-p[1])**2)
    for p,q in zip(foot,foot[1:]+foot[:1]):
        a,b=square[near(p)],square[near(q)]
        if a==b:
            m.tri((*p,55.2),(*q,55.2),(*a,60.4),ATRIUM)
        else:
            m.quad((*p,55.2),(*q,55.2),(*b,60.4),(*a,60.4),ATRIUM)
        if m.detail:
            m.beam((*p,55.24),(*a,60.44),.13,STEEL,4)
            m.beam((*p,55.24),(*q,55.24),.13,STEEL,4)
            for t in (.25,.5,.75):
                u=tuple(p[k]+(q[k]-p[k])*t for k in (0,1))
                v=tuple(a[k]+(b[k]-a[k])*t for k in (0,1))
                m.beam((*u,55.24),(*v,60.44),.05,STEEL,3)
            for t in (.33,.66):
                u=tuple(p[k]+(a[k]-p[k])*t for k in (0,1))
                v=tuple(q[k]+(b[k]-q[k])*t for k in (0,1))
                m.beam((*u,55.24+5.2*t),(*v,55.24+5.2*t),.05,STEEL,3)
    if m.detail:
        for k in range(4):
            m.beam((*square[k],60.44),(*mid,63.24),.12,STEEL,4)
            m.beam((*square[k],60.44),(*square[(k+1)%4],60.44),.12,STEEL,4)
    m.light(*mid,57,15,"ffd9a0")


def plant(m):
    """Four dark stepped lift houses, the cooling towers and minor units."""
    def unit(x,y,w,d,top,tint=DARK):
        m.box(x,y,ROOF,w,d,top-ROOF,tint,TILT,"64696b",False)
    unit(-30.2,26.8,8.6,8.2,59)
    unit(-23.6,27.0,4.6,8.2,56.4)
    unit(-21.1,20.0,14.5,7.6,56.4)
    unit(-39.7,22.0,3.8,16.6,56.3)
    unit(-27.1,-34.0,8.6,7.6,59.4)
    unit(-18.0,-34.1,9.2,6.5,56.5)
    unit(-15.6,-27.2,8.3,7.8,59.4)
    unit(-23.0,-25.8,6.2,8.4,56.5)
    unit(36.7,30.3,8.5,8.0,59)
    unit(30.0,30.7,4.7,6.7,56.7)
    unit(28.3,23.5,14.3,6.6,56.7)
    unit(39.9,-30.0,8.4,7.5,59.4)
    unit(31.0,-24.4,14.6,7.8,56.7)
    unit(33.3,-31.4,4.6,6,56.65)
    unit(34.7,-37.4,6.5,6.1,57.7)
    unit(-47.2,24.0,7.7,2.3,55.2,GRAVEL)
    for x,y in ((-27.7,4.2),(-26.7,-11.1)):
        m.box(x,y,ROOF,13,6.7,8.2,"b4b9b7",TILT,"90989a",False)
        for j in (-1,0,1):
            u=x+j*4.25*cos(TILT)
            v=y+j*4.25*sin(TILT)
            m.column(u,v,60,1.86,1,"d5d8d4",12 if m.detail else 8,cap="4c5558")
            if m.detail:
                m.column(u,v,61.01,.42,.16,"d5d8d4",6)
                for a in (.4,1.97):
                    m.box(u,v,61.03,3.3,.18,.07,"aeb6b6",a,bottom=False)
        if m.detail:
            for j in (-1,1):
                m.box(x,y+j*3.4,54,12,.12,3.8,"717c7f",TILT)
    skylight(m,46.8,31.5,ROOF,2.9,1.9)
    if m.detail:
        m.box(53.6,-18.8,ROOF,3,3,1.3,"8e9a9a",TILT)
        # The insulated pipe loop beside the towers.
        m.rail([(-36,7,52.7),(-36.6,-18,52.7),(-28,-17.6,52.7),(-27.5,-21,52.7)],.38,"d7d5c9",6)
        for x,y in ((-60,31),(-54,-32),(-10,-37),(18,38),(26,4),(31,3.8),(46,8),(62,-24),(17,-38),(-5,39)):
            m.box(x,y,ROOF,1.7,1.4,.95,"8e9492",TILT)


def podium(m):
    ring=ccw(PODIUM)
    m.prism(ring,-1.5,24.9,STONE,cap=PALE)
    for i,w in enumerate(m.walls(ring)):
        a,b=w.a,w.b
        huntington=a==(-72.1,40.9)
        park=b==(56.5,-44.3)
        south=a==(-.4,-92.3) or a==(13.9,-94.1)
        if huntington or south:
            parapet(m,w,24.9,26.1)
            bands(m,w,6.2,24.6)
        if huntington:
            shops(m,w,.5,4.7,2)
        if park:
            parapet(m,w,24.9,25.5)
    bays(m,(23.7,-83.4),(57.7,-45.4),4)
    # Large octagonal light over the south mall, and the hotel court skylight.
    skylight(m,7.8,-56.8,24.9,9.6,5.9)
    p=[(-115.3,-37.1),(-105.1,-46.3),(-95.6,-35.8)]
    for u,v in zip(p,p[1:]+p[:1]):
        m.tri((*u,24.96),(*v,24.96),(-105.4,-40.6,27.4),ATRIUM)
    m.box(-3.8,-76.6,24.9,2.8,16.4,4.5,"c3c5bf",TILT)
    m.box(1.7,-79.2,24.9,2.6,10.6,4,"b1b6b2",TILT)
    m.prism(ccw([(9.9,-92.8),(16.2,-85.6),(13.7,-83.2),(8.7,-88.9),(3.1,-89.3),(1.2,-93.1)]),24.9,29,STONE)
    m.box(-59.8,-6.5,24.9,11.2,6.7,2.1,"545c5e",TILT)
    if m.detail:
        m.rail([(-1,-68,26),(12,-79.8,26),(18.5,-81.8,26)],.62,"9da3a1",6)
        for x,y in ((-40,-59),(-25,-66),(-12,-70),(25,-63),(33,-58),(-82,14),(-87,4)):
            m.box(x,y,24.9,2,1.6,1,"9ea4a0",TILT)
    # North terrace beside the entrance hall.
    t=ccw(TERRACE)
    m.prism(t,-1.5,26,STONE,cap="7f8380")
    for i,w in enumerate(m.walls(t)):
        # Only the long outer edge is clear of the office wings.
        if min(w.a[1],w.b[1])>50 or w.a==(34,46.7) or w.b==(-30.1,43.2):
            bands(m,w,6.2,25.2)
            shops(m,w,.5,4.7,1)
    for x in (-13.4,-7.6,-1.9,6.6,10.5,14.2,18.1):
        m.box(x,46.0+.053*x,26,3,3.3,.5,STEEL,TILT,GREEN,False)
    m.box(2.6,41.2,26,4.4,10.8,5.2,STONE,TILT)


def bays(m,a,b,n):
    """Folded glazed bays stepping along the Southwest Corridor."""
    w=m.wall(a,b)
    pitch=w.length/n
    for i in range(n):
        s=pitch*(i+.5)
        half=pitch/2-.55
        p=[w.xy(s-half,-1.7),w.xy(s-half+1.3,0),w.xy(s+half-1.3,0),w.xy(s+half,-1.7)]
        q=[w.xy(s-half,-1.7),w.xy(s-half+1.6,-1.45),w.xy(s+half-1.6,-1.45),w.xy(s+half,-1.7)]
        m.prism(p,-1.5,5.6,SHOP,cap=False)
        m.prism(p,5.6,22.6,STONE,cap=False)
        for k in range(3):
            face=m.wall(p[1],p[2])
            face.panel(face.length/2,7.4+k*5.1,face.length-.7,2.7,PANE,.07)
            if (i*2+k)%5==1:
                face.panel(face.length*.3,7.55+k*5.1,2.3,2.4,ROOM,.12)
            if m.detail:
                face.panel(face.length/2,11.0+k*5.1,face.length,.6,BAND,.06)
                for j in range(1,4):
                    face.panel(face.length*j/4,7.4+k*5.1,.16,2.7,STONE,.14)
        for j in range(3):
            m.quad((*p[j],22.6),(*p[j+1],22.6),(*q[j+1],23.9),(*q[j],23.9),GREEN)
        if m.detail:
            face=m.wall(p[1],p[2])
            face.box(face.length/2,5.3,face.length,.7,.45,TRIM,.2)
            if i%2:
                face.panel(face.length/2,.5,3.1,4.1,ROOM,.1)


def store(m):
    ring=ccw(STORE)
    m.prism(ring,-1.5,24.5,STONE,cap="dcdbd4")
    for i,w in enumerate(m.walls(ring)):
        mid=((w.a[0]+w.b[0])/2,(w.a[1]+w.b[1])/2)
        if mid[1]<20 and mid[0]<92 or w.length<6:
            continue                    # office party walls and annex returns
        if mid==((62.5+73)/2,(39.2+29.5)/2):
            continue
        parapet(m,w,24.5,26.2)
        bands(m,w,5.9,24.3,3.1)
        if mid[0]>85:
            shops(m,w,.45,4.1,3)
            w.box(w.length/2,4.75,w.length,1,.7,TRIM,.35)
    bays(m,(75.9,-25.2),(92.3,-7),2)
    skylight(m,88.4,31.7,24.5,4.4,2)
    m.box(77.3,-3.2,24.5,4.6,11.6,2.9,DARK,TILT)
    if m.detail:
        # Pale roof seams, with the small units seen on the white membrane.
        for x,y,w,d in ((93,46,.45,24),(82,46,.45,20),(100,31.6,25,.4),(92,13,.45,24)):
            m.box(x,y,24.5,w,d,.1,"c7c8c3",TILT,bottom=False)
        for x,y,w,d in ((86,50,4.6,2.1),(108,36.7,2.8,2.4),(90,11,2.7,2.5),(83,2,4.4,3.6),(100,8,4.5,3.3)):
            m.box(x,y,24.5,w,d,1.3,"b7bcb9",TILT)
    ring=ccw(ANNEX)
    m.prism(ring,-1.5,19.2,STONE,cap="dcdbd4")
    for w in m.walls(ring):
        if w.a in ((92.3,-7),(108.9,-6.9),(115,.1)):
            bands(m,w,5.9,18.9,3.25)
            shops(m,w,.45,4.1,2,.9)
            w.box(w.length/2,4.75,w.length,1,.7,TRIM,.35)
    # Low glazed entrance along the corridor path.
    low=ccw([(68.3,-33.8),(78,-26.3),(92.7,-9.9),(92.3,-7.2),(76.3,-25)])
    m.prism(low,-1.5,8.3,GREEN,cap=False)
    m.prism(low,8.3,9,TRIM)


def entrance(m):
    """Sloped glass hall on the Dartmouth Street plaza and the Westin bridge."""
    hall=ccw([(31.2,49.1),(50.6,71.2),(55.8,71.4),(75.3,53.9),(70.2,48.1),(53.7,47.3),(34,46.7)])
    m.prism(hall,-1.5,18.8,STONE,cap="a5a39c")
    outer=[(26.9,52.9),(49.7,78.9),(56.1,79.2),(79.2,58.4)]
    inner=[(31.2,49.1),(50.6,71.2),(55.8,71.4),(75.3,53.9)]
    for j in range(3):
        a,b=outer[j],outer[j+1]
        c,d=inner[j],inner[j+1]
        m.quad((*b,-1.5),(*a,-1.5),(*a,12.1),(*b,12.1),GREEN)
        m.quad((*b,12.1),(*a,12.1),(*c,15.3),(*d,15.3),GREEN)
        w=m.wall(b,a)
        crown=m.wall(d,c)
        crown.box(crown.length/2,15.3,crown.length,.6,5,STONE,-.3,TRIM)
        crown.panel(crown.length/2,16.5,crown.length,1.1,BAND,.05)
        if j!=1:
            w.box(w.length/2,4.5,w.length,.7,.6,TRIM,.2)
            for s in (.24,.52,.8):
                w.panel(w.length*s,.4,3.2,3.7,ROOM,.09)
        n=10 if m.detail else 0
        for k in range(n+1 if n and j!=1 else 0):
            t=k/n
            p=tuple(a[i]+(b[i]-a[i])*t for i in (0,1))
            q=tuple(c[i]+(d[i]-c[i])*t for i in (0,1))
            m.beam((*p,0),(*p,12.14),.1,STEEL,4)
            m.beam((*p,12.14),(*q,15.34),.1,STEEL,4)
        if m.detail:
            for z in (8.3,12.1):
                m.beam((*a,z),(*b,z),.13,STEEL,4)
    # Infill block tying the hall to the store and the offices.
    m.prism(ccw([(62.5,39.2),(70.4,48.4),(53.5,47.5)]),18,22.9,STONE,cap=GRAVEL)
    # Rounded canopies at the plaza doors.
    for x,y in ((65.5,72.2),(75,64)):
        m.box(x,y,3.4,8.6,3.4,.45,"d9b65c",-.735)
        if m.detail:
            for j in (-1,1):
                m.column(x+j*3*cos(-.735)+.8,y+j*3*sin(-.735)+.9,-.5,.1,4,STEEL,6)
    bridge(m)


def bridge(m):
    """Glazed bridge to the Westin, open to the street below."""
    a,b=(52.9,79),(52.2,113.2)
    dx,dy=b[0]-a[0],b[1]-a[1]
    turn=atan2(dy,dx)
    length=(dx*dx+dy*dy)**.5
    cx,cy=(a[0]+b[0])/2,(a[1]+b[1])/2
    m.box(cx,cy,7.1,length,6.2,.8,PALE,turn)
    m.box(cx,cy,7.9,length,5.7,3.6,glass("4a6466"),turn,False,False)
    m.box(cx,cy,11.5,length,6.2,.6,PALE,turn)
    for side in (-1,1):
        w=m.wall(a,b) if side==1 else m.wall(b,a)
        # Shallow pitched glass over the walk.
        p,q=w.xy(0,3.1),w.xy(w.length,3.1)
        r,s=w.xy(0,1.3),w.xy(w.length,1.3)
        m.quad((*p,12.1),(*q,12.1),(*s,14.4),(*r,14.4),GREEN)
        if m.detail:
            n=9
            for j in range(n):
                u,v=w.length*j/n,w.length*(j+1)/n
                m.beam(w.pt(u,7.9,3),w.pt(v,11.5,3),.1,PALE,4)
                m.beam(w.pt(u,7.9,3),w.pt(u,11.5,3),.1,PALE,4)
        if side==1:
            for j in (2,6):
                w.panel(w.length*(j+.5)/9,8.4,2.5,2.5,ROOM,2.92)
        else:
            w.panel(w.length*.4,8.4,2.5,2.5,ROOM,2.92)
    w=m.wall(a,b)
    m.quad(w.pt(0,14.4,1.3),w.pt(w.length,14.4,1.3),w.pt(w.length,14.4,-1.3),w.pt(0,14.4,-1.3),PALE)
    m.tri(w.pt(w.length,12.1,3.1),w.pt(w.length,12.1,-3.1),w.pt(w.length,14.4,0),PALE)


def build(m):
    offices(m)
    atrium(m)
    plant(m)
    podium(m)
    store(m)
    entrance(m)
    if m.detail:
        for x,y in ((92,-13),(112,-2),(118,30),(112,49),(72,69),(38,71),(46,-62)):
            m.light(x,y,3.6,7,"ffcf95")
