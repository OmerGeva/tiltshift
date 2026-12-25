"""Citi Field, Flushing. The bowl, its brick arcade and the steel outfield.

Local metres, X east and Y north. Plan points follow the city footprint and
the public laser survey. Heights are above the sidewalk. See source.json.
"""
from math import atan2, cos, hypot, pi, radians, sin

from architecture import stand
from art import (along, ashlar, brick, circle, clay, display, edges, glass, lit,
                 metal, pavers, rectangle, standing_seam, turf, warm, washed)

SITE = [(111.9,59.5),(130.1,12.7),(103.3,1.5),(97.5,0),(102.8,-5.7),(108.7,-.5),(113.4,-6),
        (88.7,-28.1),(-23,-126.6),(-28.1,-130.1),(-34,-132.2),(-40.3,-132.7),(-46.4,-131.7),
        (-52.1,-129.2),(-57,-125.3),(-60.8,-120.3),(-62.4,-116.9),(-116.6,21.7),(-110.3,24.4),
        (-136.2,90.6),(-126.1,94.4),(-122.1,83.6),(-96.9,93.6),(-93,99.2),(-87.9,101.4),
        (-88.6,103.1),(-14.3,132.5),(-13.5,130.7),(-.7,135.8),(-6.2,149.9),(24.9,162.1),
        (21.7,170.5),(45.3,179.8),(48.2,172.9),(65.4,179.7)]

PLACE = dict(name="Citi Field", at=[-73.8458,40.7568], angle=0, group="sport", order=30,
             view=[0,5,12,16.72,56,24], detail=150, anchor=[-39,-108,34],
             replace=[SITE], clear=[SITE])

BRICK = brick("b0644a")
RED = brick("9a4f3c")
TAN = brick("cf9f7d")
STONE = ashlar("ecdcbd")
COPING = "e9d9bd"
STEEL = metal("34465a")
DARK = "2b3a4a"
SEAT = "37705a"
CONCRETE = "cfc6b6"
DECK = pavers("d2c6b3")
ROOF = standing_seam("3d5478")
PANE = glass("35505f")
VOID = "26323a"
ROOM = warm("7c8a8a")
BLUE = "2f5fa8"
ORANGE = "f07d3a"
RUST = metal("b5573f")
WHITE = washed("fff8ea")
GRASS = .9

# The bowl, counterclockwise from its left-field end to the right-field end.
# Columns: field wall, back of the lower stand, front of the upper deck,
# then the front and back edges of the roof.
BOWL = [((-17.3,92.2),(-19,97.9),(-20,100.8),(-25.5,113.8),(-29,122.6)),
        ((-37.4,84.9),(-41.5,89.3),(-42.6,92),(-48.2,105),(-51.6,114)),
        ((-57.6,78.4),(-63.6,80.4),(-65.7,82.5),(-76.2,94.6),(-82,102.6)),
        ((-67,69.9),(-74.1,75.2),(-76.5,77),(-89.1,87.4),(-95.3,94)),
        ((-73.4,61.9),(-80.4,66.6),(-82.3,67.6),(-96.8,75.2),(-104.6,79)),
        ((-64.5,48),(-81.2,53),(-82.8,53.4),(-98.3,57.8),(-107,60)),
        ((-53.8,30),(-80.3,31),(-82.3,31.2),(-98,32.4),(-106.6,33)),
        ((-53.3,9.8),(-79.7,9),(-81.6,8.4),(-96.8,3.4),(-105.6,.4)),
        ((-49,-1.5),(-74.7,-10.3),(-76.3,-11.4),(-89.6,-20.3),(-96.8,-25)),
        ((-45,-12),(-66.4,-31.3),(-67.7,-32.8),(-78.6,-45.8),(-85.1,-53.5)),
        ((-41,-23),(-57.6,-45),(-58.8,-46.8),(-67.3,-61),(-72.3,-69)),
        ((-33.5,-31.8),(-45,-57.4),(-46,-59.4),(-51.5,-74.6),(-54.6,-83.2)),
        ((-24,-36.6),(-29.4,-63.8),(-29.9,-66),(-32.2,-81.8),(-33.7,-91)),
        ((-12,-38),(-12.5,-65.4),(-12.5,-67.8),(-12.4,-83.2),(-12.3,-92.6)),
        ((0,-35),(4.8,-60.8),(5.3,-63.4),(8.2,-78.4),(10.1,-87.6)),
        ((13,-25),(21.2,-51.3),(22.1,-53.4),(28.9,-68.2),(33,-76.4)),
        ((23,-15.4),(39.6,-35.1),(40.9,-36.6),(51.2,-48.9),(56.8,-55.6)),
        ((31.5,-5.5),(52.5,-19),(54.1,-20.2),(67,-30.4),(74.2,-36)),
        ((38,9),(60.2,-5),(61.9,-6),(75.8,-14.3),(83.4,-18.6)),
        ((46,14),(65.5,5.4),(67.6,4.2),(81.5,-1.7),(89,-4.6))]

WALL = [(.6,98),(-28.8,86),(-56,77.6),(-64,71),(-72.4,61.8),(-53.6,30.4),(-53.3,9.8),(-49,-1.5),
        (-45,-12),(-41,-23),(-33.5,-31.8),(-24,-36.6),(-12,-38),(0,-35),(13,-25),(23,-15.4),
        (31.5,-5.5),(38,9),(46,14),(67.4,27.8),(63.2,41),(54.8,62),(45,67),(36.5,78.5),(28,89.4),(18,93.4)]
LAWN = [(4.6,91.6),(-30.4,79.4),(-56.8,70.6),(-66.2,60.2),(-49.2,32),(-48.8,9),(-41.6,-7),
        (-36.8,-20.4),(-28.8,-30.2),(-19.2,-34.2),(-9.6,-33.4),(0,-29.2),(25.6,-5.4),(34.4,10.6),
        (60.4,27.4),(57.4,41),(49.8,57.6),(41.8,62.6),(31.6,73.6),(23.4,84),(17,87)]


def poly(ring):
    """Give a polygon a positive winding for its roof and outside faces."""
    area = sum(a*d-b*c for (a,b),(c,d) in edges(ring))
    return ring if area > 0 else ring[::-1]


def field(m):
    m.cap(poly(WALL), GRASS, clay("b56a4e"))
    m.cap(poly(LAWN), GRASS+.07, turf("5fa052"))
    home, turn = (-18.4,-24.6), radians(32.3)
    ca, sa = cos(turn), sin(turn)
    def at(u,v): return (home[0]+u*ca-v*sa, home[1]+u*sa+v*ca)
    if m.detail:
        # Broad mowing stripes, clipped to the grass.
        for j in range(-15,16,2):
            ring = LAWN
            for x,side in ((j*6.1,1),((j+1)*6.1,-1)):
                keep = []
                for a,b in edges(ring):
                    p,q = [((k[0]-home[0])*sa*-1+(k[1]-home[1])*ca-60-x)*side for k in (a,b)]
                    if p >= 0: keep.append(a)
                    if p*q < 0: keep.append(along(a,b,p/(p-q)))
                ring = keep
                if not ring: break
            if len(ring) > 2: m.cap(poly(ring), GRASS+.13, turf("70b15f"))
    dirt = clay("cf8d63")
    n = 28 if m.detail else 12
    rubber = (13.04,13.04)
    arc = []
    for i in range(n+1):
        t = radians(-19.3+128.6*i/n)
        arc.append(at(rubber[0]+28.96*cos(t),rubber[1]+28.96*sin(t)))
    m.cap(arc+[at(-1.1,27.4),at(-1.1,-1.1),at(27.4,-1.1)], GRASS+.2, dirt)
    m.cap([at(*p) for p in ((1.3,1.3),(26.2,1.3),(26.2,26.2),(1.3,26.2))], GRASS+.27, turf("66a957"))
    m.cap(circle(*home,3.96,n), GRASS+.34, dirt)
    m.column(*at(12.9,12.9),GRASS+.27,2.74,.25,dirt,n//2,1.4)
    for p,length in (((1,0),100.6),((0,1),102.1)):
        w = m.wall(at(1.2*p[0],1.2*p[1]),at(length*p[0],length*p[1]))
        a,b = w.a,w.b
        dx,dy = -w.sn*.14,w.cs*.14
        m.quad((a[0]-dx,a[1]-dy,GRASS+.4),(b[0]-dx,b[1]-dy,GRASS+.4),
               (b[0]+dx,b[1]+dy,GRASS+.4),(a[0]+dx,a[1]+dy,GRASS+.4),WHITE)
        # Orange foul poles.
        m.column(*b,GRASS,.24,24,washed(ORANGE),6)
        if m.detail:
            for k in range(7):
                m.box(b[0]+.5,b[1],8+k*2.4,1,.07,.12,ORANGE)
    if m.detail:
        for p in ((27.43,0),(27.43,27.43),(0,27.43)):
            m.box(*at(*p),GRASS+.27,.6,.6,.18,WHITE,turn)
        m.box(*at(13,13),GRASS+.52,.2,.7,.06,WHITE,turn+pi/4)
        m.cap(circle(*home,.42,5),GRASS+.42,WHITE)
        for s in (-1,1):
            u,v = (0,1.1) if s < 0 else (1.1,0)
            m.edge(rectangle(*at(u,v),1.2,1.2,turn),GRASS+.42,.05,WHITE,3)
    # Padded walls. The outfield fence is eight feet high with an orange cap.
    ring = poly(WALL)
    for a,b in edges(ring):
        middle = along(a,b,.5)
        outfield = middle[0]*.21+middle[1] > 45 or (middle[0] > 48 and middle[1] > 24)
        h = 2.44 if outfield else 1.15
        m.quad((*b,GRASS),(*a,GRASS),(*a,GRASS+h),(*b,GRASS+h),BLUE)
        if m.detail and outfield:
            m.quad((*b,GRASS+h-.17),(*a,GRASS+h-.17),(*a,GRASS+h),(*b,GRASS+h),ORANGE)
    # Dugouts are cut into the front rows.
    for a,b in (((-46.4,-13),(-52.7,5.8)),((35.8,-1),(23.6,-15.8))):
        w = m.wall(a,b)
        w.box(w.length/2,GRASS,w.length,3,1.5,VOID,1.6,top=False)
        w.box(w.length/2,GRASS+1.5,w.length+1,3.5,.24,BLUE,1.6)


def bowl(m):
    col = list(zip(*BOWL))
    front,lower,upper,eave,rear = [list(c)[::-1] for c in col]
    # A small setback keeps the padded wall clear of the first row.
    front = [along(a,b,.018) for a,b in zip(front,lower)]
    # Lower stand. The outfield rows start above the higher wall.
    n = len(BOWL)
    split = n-5
    for a,b,z in ((0,split,1.75),(split-1,n,3.7)):
        stand(m,front[a:b],lower[a:b],z,6.3,8,SEAT,CONCRETE,base=.2,aisle=1.3)
    # Two seating tiers and their long glazed club fronts.
    lip = [along(p,q,-.12) for p,q in zip(lower,upper)]
    stand(m,lip,upper,13.7,15.4,2,SEAT,CONCRETE,base=12.7,aisle=1.1)
    back = [along(p,q,.93) for p,q in zip(upper,rear)]
    stand(m,upper,back,22.3,32.8,11,SEAT,CONCRETE,base=21.2,aisle=1.3)
    for i,(a,b) in enumerate(zip(lower,lower[1:])):
        w = m.wall(a,b)
        lift = .81 if m.detail else 0  # Clear the near stand's rear lip.
        w.panel(w.length/2,6.3+lift,w.length,6.4-lift,VOID,0)
        w.panel(w.length/2,9,w.length,.55,COPING,.12)
        u = m.wall(upper[i],upper[i+1])
        u.panel(u.length/2,15.4+lift,u.length,5.8-lift,PANE,0)
        # A row of separate suites. Only occupied rooms are bright.
        for s,z,seed in ((w,9.8,3),(u,16.5,5)):
            count = max(2,round(s.length/4.4))
            for k in range(count):
                x = s.length*(k+.5)/count
                if (i*7+k*seed+seed)%6 == 0:
                    s.panel(x,z,s.length/count*.72,2.1,ROOM,.09)
                if m.detail and k:
                    s.panel(s.length*k/count,z-.6,.22,3.2,CONCRETE,.13)
        # Continuous dark ribbon-board fascia, without messages.
        for s,z,h in ((m.wall(lip[i],lip[i+1]),12.75,.95),(u,21.25,1)):
            s.panel(s.length/2,z,s.length,h,display("294a78"),.08)
    # Roof plate, dark underside, back wall and the exposed truss structure.
    ring = eave+rear[::-1]
    m.prism(poly(ring),39.55,40.25,DARK,cap=ROOF,bottom=True)
    for i,(a,b) in enumerate(zip(rear,rear[1:])):
        m.quad((*a,20),(*b,20),(*b,33.6),(*a,33.6),TAN)
        p,q = eave[i],eave[i+1]
        w = m.wall(a,b)
        count = max(1,round(w.length/9.2))
        for k in range(0,count+(i == n-2),1 if m.detail else 2):
            t = k/count
            r,e = along(a,b,t),along(p,q,t)
            m.column(*along(r,e,.03),33,.3,6.6,STEEL,4 if m.detail else 3,cap=False)
            if m.detail:
                m.wire((*along(r,e,.08),33),(*along(r,e,.62),39.4),.18,STEEL)
                if k < count: m.wire((*along(r,e,.03),33.8),(*along(along(a,b,(k+1)/count),along(p,q,(k+1)/count),.03),39.3),.12,DARK)
        if m.detail:
            m.wire((*a,36.6),(*b,36.6),.13,STEEL)
            f = m.wall(p,q)
            f.panel(f.length/2,39.5,f.length,.8,"5b7498",.05)
            if i%2 == 0:
                m.light(*along(p,q,.5),33,9,"ffd9a0")
                # Small plain pennants stand along the roof edge.
                x,y = along(a,b,.5)
                m.column(x,y,40.25,.07,4.4,"e8e3d8",4)
                m.tri((x,y,44.5),(x,y,43.2),(x+2.1,y+.5,43.9),ORANGE if i%4 else BLUE)
                m.tri((x,y,44.5),(x+2.1,y+.5,43.9),(x,y,43.2),ORANGE if i%4 else BLUE)


# The public front is one continuous line: west side, round corner, south side.
CORNER, R = (-39.3,-107.9), 24.8
W0, W1, E0, E1 = (-116.6,21.7), (-62.4,-116.9), (-23,-126.6), (88.7,-28.1)
SIDE = hypot(W1[0]-W0[0],W1[1]-W0[1])
A0, A1 = radians(201.3), radians(311.1)
BEND = R*(A1-A0)
SOUTH = hypot(E1[0]-E0[0],E1[1]-E0[1])


def front(s, out=0):
    if s < SIDE:
        a,b,t = W0,W1,s/SIDE
    elif s > SIDE+BEND:
        a,b,t = E0,E1,(s-SIDE-BEND)/SOUTH
    else:
        t = A0+(s-SIDE)/R
        return (CORNER[0]+(R+out)*cos(t),CORNER[1]+(R+out)*sin(t))
    dx,dy = b[0]-a[0],b[1]-a[1]
    k = hypot(dx,dy)
    return (a[0]+dx*t+dy/k*out,a[1]+dy*t-dx/k*out)


def grandstand(m):
    """Brick arches around the rotunda, then square stone bays to both ends."""
    def face(a, b, z, h, tint, out=0, tilt=0):
        m.quad((*front(a,out),z),(*front(b,out),z),(*front(b,out+tilt),h),(*front(a,out+tilt),h),tint)
    def ledge(a, b, z, h, tint, out):
        face(a,b,z,h,tint,out)
        m.quad((*front(a,out),h),(*front(b,out),h),(*front(b,-.8),h),(*front(a,-.8),h),tint)
        if m.detail:
            m.quad((*front(a,-.8),z),(*front(b,-.8),z),(*front(b,out),z),(*front(a,out),z),tint)
    def arch(a, b, z, spring, width, top, tint, pane, far=4):
        """A real recessed opening with a shared spandrel and two piers."""
        mid,r = (a+b)/2,width/2
        steps = 8 if m.detail else far
        curve = [(mid-r*cos(pi*i/steps),spring+r*sin(pi*i/steps)) for i in range(steps+1)]
        depth = -.75
        face(mid-r,mid+r,z,spring+r,pane,depth)
        face(a,mid-r,z,top,tint)
        face(mid+r,b,z,top,tint)
        for (u,h),(v,k) in zip(curve,curve[1:]):
            m.quad((*front(u),h),(*front(v),k),(*front(v),top),(*front(u),top),tint)
            if m.detail:
                m.quad((*front(u,depth),h),(*front(v,depth),k),(*front(v),k),(*front(u),h),RED)
        if m.detail:
            for x,s in ((mid-r,1),(mid+r,-1)):
                p,q = (0,depth) if s > 0 else (depth,0)
                m.quad((*front(x,p),z),(*front(x,q),z),(*front(x,q),spring),(*front(x,p),spring),RED)
            # Contrasting brick archivolt.
            for (u,h),(v,k) in zip(curve,curve[1:]):
                def outer(x,y): return (mid+(x-mid)*1.17,spring+(y-spring)*1.17)
                (c,d),(e,f) = outer(u,h),outer(v,k)
                m.quad((*front(u,.1),h),(*front(v,.1),k),(*front(e,.1),f),(*front(c,.1),d),RED)
            face(mid-.38,mid+.38,spring+r-.1,top+.25,STONE,.24)

    # Continuous bands share one face along each straight side. The curve
    # needs two facets for each entrance bay. The wall starts below grade.
    turns = 16 if m.detail else 8
    runs = [(0,SIDE),(SIDE+BEND,SIDE+BEND+SOUTH)]
    runs += [(SIDE+BEND*i/turns,SIDE+BEND*(i+1)/turns) for i in range(turns)]
    for a,b in runs:
        face(a,b,-2.4,.25,STONE,.12)
        ledge(a,b,7.4,8.25,STONE,.45)
        ledge(a,b,22.35,24.2,STONE,.35)
        face(a,b,24.2,28.4,TAN)
        if m.detail: ledge(a,b,28.15,28.5,COPING,.18)
    for a,b in ((0,SIDE*.8),(SIDE+BEND+SOUTH*.2,SIDE+BEND+SOUTH)):
        face(a,b,.25,7.4,TAN)
        face(a,b,8.25,22.35,PANE,-.1)
        face(a,b,8.25,10.9,TAN,.02)
        face(a,b,18.2,20,DARK,.02)
    bays = [(SIDE*i/25,SIDE*(i+1)/25) for i in range(25)]
    bays += [(SIDE+BEND*i/8,SIDE+BEND*(i+1)/8) for i in range(8)]
    bays += [(SIDE+BEND+SOUTH*i/25,SIDE+BEND+SOUTH*(i+1)/25) for i in range(25)]
    for i,(a,b) in enumerate(bays):
        mid,w = (a+b)/2,b-a
        rotunda = 25 <= i < 33
        arcade = 20 <= i < 38
        busy = (i*11+4)%7 < 2
        body = BRICK if arcade else TAN
        if arcade:
            arch(a,b,.25,3.95,3.7,7.4,body,VOID,2)
            arch(a,b,8.25,19.6,4.5,22.35,body,VOID if rotunda else PANE)
            r = 2.25
            if rotunda:
                # Open air below, a steel beam and the club windows above.
                face(mid-r,mid+r,17.2,19.6,PANE,-.68)
                face(mid-r,mid+r,16,17.25,STEEL,-.5)
                if i%2: face(mid-1.7,mid+1.7,1,3.1,ROOM,-.66)
            elif busy:
                face(mid-r+.2,mid+r-.2,9.2,12.4,ROOM,-.66)
            if m.detail:
                for x in (-r/3,r/3):
                    face(mid+x-.07,mid+x+.07,8.25 if not rotunda else 17.2,21.4,STEEL,-.6)
                for z in ((12.5,15.6,19.5) if not rotunda else (19.5,)):
                    face(mid-r,mid+r,z,z+.17,STEEL,-.58)
                for x in (-.9,.9):
                    face(mid+x-.06,mid+x+.06,.25,5.2,STEEL,-.6)
        else:
            r = w*.37
            face(mid-r*.86,mid+r*.86,.45,5.7,VOID if i%4 else PANE,.06)
            if busy: face(mid-r,mid+r,11.3,14.5,ROOM,.02)
            if m.detail:
                face(mid-.07,mid+.07,10.9,22.35,STEEL,.05)
                face(mid-r,mid+r,14.6,14.85,STEEL,.05)
                face(mid-r*.95,mid+r*.95,5.7,6.1,STONE,.16)
            # Full-height stone piers separate the square bays.
            e,f,o = a-w*.115,a+w*.115,.62
            if i not in (0,38):
                face(e,f,8.25,22.35,STONE,o)
                if m.detail:
                    for x,p,q in ((e,-.1,o),(f,o,-.1)):
                        m.quad((*front(x,p),8.25),(*front(x,q),8.25),(*front(x,q),22.35),(*front(x,p),22.35),STONE)
            if m.detail and i%2 == 0:
                m.light(*front(a,1.4),9.6,5.5,"ffbd74")
        if m.detail and arcade:
            face(a-.55,a+.55,6.5,7.6,STONE,.5)
            if i%2 == 0: m.light(*front(mid,2.5),4.4,7,"ffc27c")
    # Two warm pools show the depth of the rotunda behind its open arches.
    for i in (2,4,6):
        m.light(*front(SIDE+BEND*i/8,.2),12,8,"ffb765")
    # A low steel canopy follows the seven main entrance openings.
    lo,hi = SIDE-1,SIDE+BEND+1
    n = 16 if m.detail else 8
    for k in range(n):
        a,b = lo+(hi-lo)*k/n,lo+(hi-lo)*(k+1)/n
        p,q,r,s = front(a,.1),front(a,4.6),front(b,4.6),front(b,.1)
        m.prism([p,q,r,s],5.25,5.6,STEEL,bottom=True)
        if m.detail:
            m.wire((*front(a,4.4),5.6),(*front(a,.1),7.9),.07,DARK)
            x,y = front(a,3.6)
            m.ellipsoid(x,y,4.75,.3,.3,.3,lit("fff0cf"),5,4)


def terrace(m):
    """The stepped roof between the bowl and the arcade parapet."""
    rear = [r[4] for r in BOWL]
    inner = [(CORNER[0]+17*cos(A0+(A1-A0)*i/8),CORNER[1]+17*sin(A0+(A1-A0)*i/8)) for i in range(9)]
    well = [(-67.3,-81)]+inner+[(4,-94)]+[(-12,-96.4),(-34.4,-94.4),(-56.4,-86)]
    outer = [W0,W1]+[front(SIDE+BEND*i/16) for i in range(1,17)]+[E1]
    # Keep the solid parapet close to the rear of the bowl without touching it.
    back = [along(r[4],r[3],.12) for r in BOWL[7:]]
    ring = outer+[(92.6,-7.4)]+back[::-1]+[(-108,26)]
    m.cap(poly(ring),28.4,"d9cbb6",holes=[poly(well)[::-1]])
    well = poly(well)
    m.cap(well,24.8,DECK)
    for a,b in edges(well):
        m.quad((*b,24.8),(*a,24.8),(*a,28.4),(*b,28.4),TAN)
    m.box(-39,-109,24.8,6.2,6.2,2.6,DARK,.64,top=False,bottom=False)
    m.prism(rectangle(-39,-109,8,8,.64),27.4,29.8,STEEL,roof=rectangle(-39,-109,1.2,1.2,.64))
    # Close the west facade where it returns to the ramp wing.
    w = m.wall((-108,26),W0)
    w.panel(w.length/2,-2.4,w.length,30.8,TAN,0)
    # The south-east end wall and its taller stair.
    end = [E1,(98.6,-9.4),(92.6,-3),(83,-12)]
    block(m,end,28.4,TAN,sides=(0,1),bay=5.8)
    m.box(93.4,-8.6,28,8.2,8.2,5.8,TAN,.72,COPING)


def block(m, ring, top, surface, *, bay=6, sides=None, floors=2, z=.3, cap="cfc4b2", seed=2, base=-2.4):
    """A quieter service wing with stone belts and individual rooms."""
    ring = poly(ring)
    m.prism(ring,base,top,surface,cap)
    for i,w in enumerate(m.walls(ring)):
        if (sides is not None and i not in sides) or w.length < 3: continue
        n = max(1,round(w.length/bay))
        storey = (top-z)/floors
        for j in range(floors):
            y = z+j*storey
            for k in range(n):
                on = (k*5+j*3+i+seed)%8 == 0
                if not m.detail and not on: continue
                w.panel((k+.5)*w.length/n,y+storey*.2,w.length/n*.62,storey*.54,ROOM if on else PANE if j else VOID,.07)
            if not m.detail:
                w.panel(w.length/2,y+storey*.2,w.length-1.5,storey*.54,PANE if j else VOID,.035)
            w.panel(w.length/2,y+storey-.75,w.length,.6,STONE,.12)
        if m.detail:
            for k in range(n+1):
                size = min(1,w.length*.1)
                w.panel(size/2+(w.length-size)*k/n,z,size,top-z-.8,STONE if k%n == 0 else surface,.16)


def leftfield(m):
    # Rear wall of the left-field stand.
    ring = [(-88.6,103.1),(-14.3,132.5),(-11.6,125),(-29,119.2),(-51.6,110.6),(-80,98.4),(-93,99.2)]
    block(m,ring,28.4,TAN,bay=5.9,floors=3,sides=(0,) if poly(ring) is ring else (6,5),seed=4)
    # Shoulder building, open steel ramp frame and low western wing.
    block(m,[(-121,84),(-96.9,93.6),(-92,98),(-84,99),(-103,79),(-107,60),(-107.5,25),(-111,24.5)],23.6,TAN,bay=5.6,floors=3)
    ramp = poly([(-136.2,90.6),(-110.3,24.4),(-104.5,26.7),(-126.1,94.4)])
    m.prism(ramp,-2.4,1,CONCRETE)
    for z in (6.4,11.8,17.2,22.8) if m.detail else (11.8,22.8):
        m.prism(ramp,z,z+.65,"7d8790",cap=CONCRETE,bottom=True)
    for w in m.walls(ramp):
        n = max(1,round(w.length/6.6))
        for k in range(0,n,1 if m.detail else 3):
            x = k*w.length/n
            m.box(*w.xy(x,-.35),1,.5,.5,22,STEEL,w.angle,top=False,bottom=False)
            if m.detail:
                for j in range(4):
                    z = 1+j*5.45
                    m.wire(w.pt(x,z,-.2),w.pt(x+w.length/n,z+5.2,-.2),.1,DARK)
    # The stepped end of the lower decks, beside the scoreboard.
    end = [(-17.3,92.2),(.6,99),(1.6,113),(-3,125),(-13.5,130.7),(-29,122.6),(-25.5,113.8),(-20,100.8),(-19,97.9)]
    m.prism(poly(end),0,3.7,CONCRETE)
    stand(m,[(-2,98.2),(-17.3,92.2)],[(-4.2,104),(-19,98)],3.7,6.3,5,SEAT,CONCRETE,base=.5,aisle=1.2)
    stand(m,[(-3.8,104),(-19,98)],[(-6.6,111.8),(-22,105.8)],13.7,18.6,5,SEAT,CONCRETE,base=12.7,aisle=1.2)
    m.prism(poly([(-6.6,111.8),(-22,105.8),(-28,121),(-13,127)]),3.7,18.7,TAN,cap=DECK)
    m.prism(poly([(-4.4,104.4),(-19.2,98.4),(-22,105.8),(-6.6,111.8)]),3.7,12.7,PANE)


def outfield(m):
    # Raised public plaza behind center field, with small food buildings.
    plaza = poly([(-14.3,132.5),(-.7,135.8),(-6.2,149.9),(24.9,162.1),(21.7,170.5),(45.3,179.8),(48.2,172.9),
                  (65.4,179.7),(80,142),(76,69),(68.6,63.6),(57.4,66.4),(53,84),(48.4,99),(24.4,109),(1.4,113)])
    block(m,plaza,9.1,TAN,bay=5.8,floors=1,cap=DECK)
    block(m,[(-5.4,148),(27,160.6),(29.6,154),(-2.2,141.4)],13.4,BRICK,floors=1,z=9.1,base=8.8,bay=4)
    m.box(37.5,131,9.1,9,9,2.7,BRICK,.35,top=False,bottom=False)
    m.prism(rectangle(37.5,131,10,10,.35),11.8,14.3,STEEL,roof=rectangle(37.5,131,.6,.6,.35))
    arc = [(16.5+9.6*cos(-.23+pi*i/8),120+8.4*sin(-.23+pi*i/8)) for i in range(9)]
    m.prism(arc,9.1,13.2,TAN,cap="a9b8bd")
    # Black batter's eye, apple and center-field seats.
    eye = poly([(.8,98.2),(18,93.6),(23.4,106.6),(24.4,109),(1.4,113.5)])
    m.prism(eye,0,3.4,"24312f")
    m.box(12.5,109.8,3.4,23,1,13,"22302f",-.22)
    m.column(11.2,100.5,3.4,2.9,1.5,"26323a",12 if m.detail else 7)
    m.ellipsoid(11.2,100.5,6.6,2.35,2.35,2.1,washed("d8393a"),12 if m.detail else 7,6 if m.detail else 4)
    m.box(11.7,100.5,8.55,1.3,.5,.3,"5c9f4a",.5)
    stand(m,[(42.6,82.6),(36.5,79.4),(28,89.6),(19.4,94)],[(50.4,96.4),(47.6,99.2),(36,106),(24.6,108.8)],3.5,9.2,7,SEAT,CONCRETE,base=0,aisle=1.3)
    # Bullpens below the steel footbridge.
    m.prism(poly([(36.5,78.5),(45,67),(55,62.4),(57.4,66.4),(53,84),(48.4,97)]),0,1.1,clay("b56a4e"),cap=turf("67a758"))
    a,b = (52.2,99.4),(65,64.6)
    w = m.wall(a,b)
    w.box(w.length/2,8.5,w.length+3,8.6,.62,RUST,top=DECK)
    for side in (-4.2,4.2):
        def rise(t): return 10.4+5.6*sin(pi*t)
        n = 10 if m.detail else 4
        for i in range(n):
            s,t = i/n,(i+1)/n
            m.beam(w.pt(s*w.length,rise(s),side),w.pt(t*w.length,rise(t),side),.3,RUST,4)
            if m.detail:
                m.beam(w.pt(s*w.length,9.1,side),w.pt(s*w.length,rise(s),side),.15,RUST,4)
                m.wire(w.pt(s*w.length,9.2,side),w.pt(t*w.length,rise(t),side),.1,RUST)
    # The two-storey porch overhangs the right-field wall.
    porch = [(55.5,60),(73.6,12.8)]
    behind = [(65.8,64),(83.8,16.8)]
    stand(m,porch,behind,13.7,19.4,8,SEAT,CONCRETE,base=12.3,aisle=1.3)
    m.prism(poly([(56.5,60.4),(74.6,13.2),(83.8,16.8),(65.8,64)]),0,12.3,VOID)
    m.prism(poly([(65.8,64),(83.8,16.8),(98,22.4),(94.4,26),(79.4,67.6),(76,69)]),0,19.8,TAN,cap=DECK)
    p = m.wall(porch[1],porch[0])
    p.panel(p.length/2,12.35,p.length,1.3,display("294a78"),.05)
    # Steel columns carry the front of the porch.
    f = m.wall((74.2,13.5),(56.1,60.7))
    for k in range(8 if m.detail else 0):
        f.box((k+.5)*f.length/8,2.6,.5,.5,9.7,STEEL,-.1)
    # The lower wedge closes the bowl at the right-field corner.
    stand(m,[(67.2,27.4),(46,14)],[(73.2,13.4),(65.5,5.4)],1.8,6.3,8,SEAT,CONCRETE,base=.2,aisle=1.3)
    m.prism(poly([(65.5,5.4),(73.2,13.4),(83.8,16.8),(97,20),(103.3,1.5),(97.5,0),(92,-4.6),(89,-4.6),(67.6,4.2)]),0,9.1,TAN,cap=DECK)
    # Brick service building along Seaver Way, with its upper steel roof.
    wing = [(49.4,138.4),(76,69),(79.4,67.6),(94.4,26),(121.5,34.8),(111.9,59.5),(77.4,148.9)]
    block(m,wing,20.4,BRICK,bay=6.1,floors=3)
    m.edge(poly(wing),20.6,.35,COPING,4)
    block(m,[(90.9,69.3),(97.4,72.2),(112.8,37.8),(101.4,33.6)],27.4,STEEL,floors=1,z=21,base=20.3,bay=5,cap=ROOF)
    block(m,[(119.4,33),(130.1,12.7),(118.6,7.8),(109.6,30.6)],13.3,BRICK,floors=2,bay=5.4)
    m.prism(poly([(97,20),(110,29.6),(119,7.9),(103.3,1.5)]),-2.4,9.1,TAN,cap=DECK)
    # A narrow elevated walk connects the two upper concourses.
    path = [(90,3),(101.6,8.2),(107.4,15),(112.4,31)]
    for q,r in zip(path,path[1:]):
        w = m.wall(q,r)
        w.box(w.length/2,18.6,w.length+1.4,4.4,1.4,STEEL,top=CONCRETE)
    for q in path[1:3]: m.column(*q,9,.5,9.6,STEEL,6)
    m.prism(poly([(97.5,0),(102.8,-5.7),(113.4,-6),(98.6,-19.2),(98.6,-9.4),(92.6,-3)]),-2.4,3.8,TAN,cap=DECK)
    # Rooftop plant.
    for x,y,h in ((72,133,2.1),(78,121,2.6),(83,108,2),(90,92,2.4)):
        m.box(x,y,20.4,4.6,7.4,h,"aeb7b8",.37,bottom=False)
        if m.detail: m.box(x,y,20.4+h,3.4,1.2,.35,"7f8d92",.37)


def board(m, a, b, z, top, tint, *, frame=1.2, rear=False):
    """An unlettered screen on an open steel frame."""
    w = m.wall(a,b)
    w.box(w.length/2,z-.5,w.length+1,frame,top-z+1,DARK,-frame/2)
    x = 0
    for color,share in tint:
        wide = w.length*share
        w.panel(x+wide/2,z,wide-.6,top-z,display(color),.12)
        x += wide
    if rear:
        m.wall(b,a).panel(w.length/2,z+7,w.length*.62,top-z-13,display("34598a"),frame+.1)
    return w


def scoreboards(m):
    left,right = (.8,118.6),(50.8,106.4)
    # Screen area follows the published total. Colors are a blank test card.
    w = board(m,left,right,13.2,44.2,[("274e86",.27),("4f86bd",.46),("274e86",.27)],frame=2.4,rear=True)
    w.box(w.length/2,45,w.length*.56,1.6,6.6,DARK,-1.2)
    if m.detail:
        w.box(w.length/2,51.6,w.length*.56,1.9,.4,STEEL,-1.2)
        for z in (20.6,36.6):
            w.panel(w.length/2,z,w.length*.44,.14,display("dbeaf2"),.18)
    for k in range(8 if m.detail else 4):
        n = 8 if m.detail else 4
        x = w.length*(k+.5)/n
        m.beam(w.pt(x,9,-3.2),w.pt(x,43,-3.2),.42,STEEL,4)
        if m.detail:
            m.wire(w.pt(x,11,-3.2),w.pt(min(w.length,x+w.length/n),25,-3.2),.16,DARK)
            m.wire(w.pt(x,27,-3.2),w.pt(min(w.length,x+w.length/n),42,-3.2),.16,DARK)
    m.light(*w.xy(w.length/2,9),22,34,"7fb2e0")
    # Right-field screens face home plate from the service roof.
    for a,b,z,h,c in (((72.2,110.6),(82.8,84),29,41,[("5a8cbd",1)]),
                      ((83.6,82.2),(90.4,65.4),29,41,[("365f94",1)]),
                      ((98.4,60.4),(107.4,37.6),31.6,41,[("3f6fa3",1)])):
        w = board(m,a,b,z,h,c)
        for k in (range(4) if m.detail else (0,3)):
            m.beam(w.pt((k+.5)*w.length/4,20,-1.4),w.pt((k+.5)*w.length/4,z+1,-1.4),.3,STEEL,4)


def gantry(m, a, b, base, facing):
    """Four lattice masts share a deep arched lighting truss."""
    w = m.wall(a,b)
    L = w.length
    top = 56.6
    for k in range(4):
        x = 1+(L-2)*k/3
        if not m.detail:
            m.box(*w.xy(x),base,1.7,1.7,top-base,STEEL,w.angle,bottom=False)
            continue
        pts = [(x+u,v) for u,v in ((-.95,-.95),(.95,-.95),(.95,.95),(-.95,.95))]
        for u,v in pts: m.beam(w.pt(u,base,v),w.pt(u,top,v),.19,STEEL,4)
        rows = round((top-base)/3.2)
        for j in range(rows):
            z,t = base+(top-base)*j/rows,base+(top-base)*(j+1)/rows
            for n,((u,v),(p,q)) in enumerate(edges(pts)):
                if (j+n)%2: u,v,p,q = p,q,u,v
                m.wire(w.pt(u,z,v),w.pt(p,t,q),.1,STEEL)
    for v in (-.9,.9) if m.detail else (0,):
        for z in (53.4,top):
            m.beam(w.pt(0,z,v),w.pt(L,z,v),.24,STEEL,4)
    for k in range(3):
        s,t = 1+(L-2)*k/3,1+(L-2)*(k+1)/3
        n = 6 if m.detail else 3
        for i in range(n):
            u,v = s+(t-s)*i/n,s+(t-s)*(i+1)/n
            def y(q): return 50.8+1.8*sin(pi*(q-s)/(t-s))
            o = facing*1.05
            p,q = ((u,v) if facing > 0 else (v,u))
            # Individual lamp panels follow the arched bottom chord.
            g = .14*(q-p)
            m.quad(w.pt(p+g,y(p),o),w.pt(q-g,y(q),o),w.pt(q-g,y(q)+1.5,o),w.pt(p+g,y(p)+1.5,o),lit("fff6df"))
            if m.detail: m.quad(w.pt(q-g,y(q),o-.12*facing),w.pt(p+g,y(p),o-.12*facing),w.pt(p+g,y(p)+1.5,o-.12*facing),w.pt(q-g,y(q)+1.5,o-.12*facing),DARK)
            if m.detail:
                m.wire(w.pt(u,53.4,.9),w.pt(v,top,.9),.1,STEEL)
        if m.detail:
            m.wire(w.pt(s,base+6,0),w.pt(t,50,0),.07,STEEL)
            m.wire(w.pt(t,base+6,0),w.pt(s,50,0),.07,STEEL)
        m.light(*w.xy((s+t)/2,facing*2),52,13,"fff1d2")
    m.light(*w.xy(L/2,facing*38),16,42,"e9e2c4")


def build(m):
    field(m)
    bowl(m)
    grandstand(m)
    terrace(m)
    leftfield(m)
    outfield(m)
    scoreboards(m)
    # Surveyed end points. The walls run with the field on the chosen side.
    gantry(m,(-32,120.7),(-55.7,111.4),28.4,-1)
    gantry(m,(-90.3,-37.9),(-103.9,-3.2),28.4,1)
    gantry(m,(66.5,-44.3),(38.8,-68.9),28.4,1)
    gantry(m,(73.4,113.2),(83.6,86),20.4,1)
