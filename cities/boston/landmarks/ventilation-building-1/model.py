"""I-90 tunnel ventilation building on Dorchester Avenue at Fort Point Channel.

Local axes follow the building, x along its short faces toward the channel and
y north along the avenue. Levels are metres above the survey's ground plane.
"""
from math import hypot
from art import edges, glass, glow, metal, rectangle, window

# Outside walls, counterclockwise. The unnotched outline also carries the mask.
PLAN = [(-25.6,-40.3),(-4.6,-40.3),(-4.6,-27.9),(0,-27.9),(0,-12.4),(15.8,-12.4),
        (15.8,16.4),(37.8,16.4),(37.8,31.5),(-9.8,31.5),(-9.8,4),(-25.6,4)]

PLACE = dict(name="Ventilation Building 1", at=[-71.0566262,42.3465073], angle=13.85,
             group="building", view=[3,-4,16,18.35,60,-46], anchor=[0,0,43],
             detail=60, replace=[PLAN])

BASE, SILL, LEDGE, ROOF, RAIL = 7.6, 16., 24.9, 25.2, 26.3
CONCRETE = "adaaa1"
STACK = "b3b0a7"
FOOT = "b5b2aa"
PANEL = "ced3d6"
SEAM = "a3abb1"
BAND = metal("6f8496")
MEMBRANE = "dcdcd7"
PAD = "b9bab8"
PIT = "24282b"
PANE = glass("34434f")
ROOM = window("8d9ca4")
BAR = "d5d9da"
LOUVRE = "6c7274"
STEEL = metal("87929a")
ACCENTS = "d9ac3c", "45a3aa"

# x0, x1, y0, y1, side of the tall lip, number of flues, wall notch y0, y1
STACKS = [(-7.9,-2.1,15.7,24.1,-1,2,16.6,18.9), (8.1,13.8,8.8,16.9,1,2,9.6,12.4),
          (-7.9,-2.1,4.8,9.3,-1,1,None,None), (-24.2,-18.3,-12.1,-3.9,-1,2,-11.2,-8.5),
          (-7.6,-2.,-20.8,-12.8,1,2,-16.,-13.3), (-24.2,-18.3,-27.5,-19.2,-1,2,-26.4,-23.9)]

# Stepped intake shafts on the south faces: x0, x1, wall y, outer y, top
SHAFTS = [(-22.9,-19.2,-40.3,-43.3,10.3),(-19.2,-14.2,-40.3,-43.3,19.3),(-14.2,-9.7,-40.3,-43.3,10.3),
          (2.4,6.1,-12.4,-16.1,10.3),(6.1,11.,-12.4,-16.1,19.3),
          (17.3,21.,16.4,12.9,10.3),(21.,25.9,16.4,12.9,19.3),
          (25.9,30.1,16.4,12.9,10.3),(30.1,34.6,16.4,12.9,19.3)]

# Roof units resolved in the point cloud: x, y, width, depth, height
UNITS = [(-16,-15,2.7,2.7,2.2),(-16,.5,2.7,2.7,2.1),(-12.2,-11.5,3.1,2.7,2.2),
         (-10.2,-.3,2.2,2.2,1.6),(-9.7,-13.8,2.2,2.2,1.6),(-7.5,-6.5,1.7,1.7,1.7),
         (-5,-6.5,1.7,1.7,1.6),(-5,.5,1.7,3.7,1.5),(-1.2,-9.6,4.6,3.2,2.),
         (-2,-6.5,1.7,1.7,1.6),(-2.2,-.5,1.4,1.7,1.3),(0,19.5,1.8,1.8,1.6),
         (1,-.5,1.7,1.7,1.7),(3.5,22.7,2.7,3.,2.),(3.2,-6.5,1.5,1.8,1.7),
         (3.2,-3,1.5,1.8,1.7),(5,2.2,1.7,2.2,1.6),(7.5,23.2,1.8,1.4,1.2),
         (8.2,2,1.5,1.8,1.3),(9.5,6.8,1.7,1.7,1.4),(11,2,1.7,1.7,1.2),(13,6.2,2.2,2.6,1.6)]


def inset(ring, d):
    """Offset an axis-aligned counterclockwise ring toward its middle."""
    out = []
    for i, (x,y) in enumerate(ring):
        for u, v in ((ring[i-1],(x,y)), ((x,y),ring[(i+1)%len(ring)])):
            n = hypot(v[0]-u[0],v[1]-u[1])
            x -= d*(v[1]-u[1])/n
            y += d*(v[0]-u[0])/n
        out.append((x,y))
    return out


def notched():
    """The upper walls step back where a flue comes down through the facade."""
    ring = []
    for a, b in edges(PLAN):
        ring.append(a)
        if a[0] != b[0]:
            continue
        up = b[1] > a[1]
        for x0,x1,_,_,side,_,y0,y1 in STACKS:
            back = x1 if side > 0 else x0
            if y0 is None or (side > 0) != up or not 0 < abs(a[0]-back) < 2.6:
                continue
            if min(a[1],b[1]) < y0 and max(a[1],b[1]) > y1:
                p, q = (y0,y1) if up else (y1,y0)
                ring += [(a[0],p),(back,p),(back,q),(a[0],q)]
    return ring


def shell(m):
    m.prism(PLAN,-.5,BASE,FOOT,cap=False)
    m.prism(PLAN,BASE,SILL,PANEL,cap=False)
    ring = notched()
    m.prism(ring,SILL,LEDGE,PANEL,cap=False)
    for x0,x1,_,_,side,_,y0,y1 in STACKS:
        if y0 is not None:
            wall = min((x for x,_ in PLAN), key=lambda x: abs(x-(x1 if side > 0 else x0))
                       if (x > x1 if side > 0 else x < x0) else 99)
            back = x1 if side > 0 else x0
            m.box((wall+back)/2,(y0+y1)/2,SILL-.1,abs(wall-back),y1-y0,.14,PAD,bottom=False)
    lip, inner = inset(ring,-.12), inset(ring,.35)
    m.sides(lip,LEDGE,lip,RAIL,BAND)
    for (a,b),(c,d) in zip(edges(lip),edges(inner)):
        m.quad((*a,RAIL),(*b,RAIL),(*d,RAIL),(*c,RAIL),BAND)
        if m.detail:
            m.quad((*d,ROOF),(*c,ROOF),(*c,RAIL),(*d,RAIL),PAD)
    m.cap(inner,ROOF,MEMBRANE)


def stack(m, x0, x1, y0, y1, side, flues, *_):
    low, high = 35.7, 41.5
    def top(x):
        t = (x-x0)/(x1-x0)
        return low+(high-low)*(t if side > 0 else 1-t)
    ring = [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
    for a, b in edges(ring):
        m.quad((*a,SILL),(*b,SILL),(*b,top(b[0])),(*a,top(a[0])),STACK)
    xs = [x0,x0+.75,x1-.75,x1]
    mid = (y0+y1)/2
    ys = [y0,y0+.75,y1-.75,y1] if flues == 1 else [y0,y0+.75,mid-.75,mid+.75,y1-.75,y1]
    for i in range(3):
        for j in range(len(ys)-1):
            a, b, c, d = xs[i], xs[i+1], ys[j], ys[j+1]
            if i == 1 and j % 2:
                for p, q in edges([(a,d),(b,d),(b,c),(a,c)]):
                    m.quad((*p,33.2),(*q,33.2),(*q,top(q[0])),(*p,top(p[0])),PIT)
                m.quad((a,c,33.2),(b,c,33.2),(b,d,33.2),(a,d,33.2),PIT)
            else:
                m.quad((a,c,top(a)),(b,c,top(b)),(b,d,top(b)),(a,d,top(a)),CONCRETE)
    if flues == 2:
        # A shadowed joint separates each pair.
        for w in (m.wall((x1,y0),(x1,y1)),m.wall((x0,y1),(x0,y0))):
            h = top(w.a[0])
            w.panel(w.length/2,ROOF,.55,h-ROOF,"77756f",.07)
    if m.detail:
        for w in m.walls(ring):
            for z in (28.6,32.):
                w.panel(w.length/2,z,w.length,.11,"8e8b83",.05)


def shaft(m, x0, x1, wall, out, top):
    ring = [(x0,out),(x1,out),(x1,wall),(x0,wall)]
    z = [top-.9,top-.9,top,top]
    for i in (0,1,3):
        j = (i+1)%4
        m.quad((*ring[i],-.5),(*ring[j],-.5),(*ring[j],z[j]),(*ring[i],z[i]),CONCRETE)
    m.quad(*[(*p,h) for p,h in zip(ring,z)],FOOT)
    if m.detail:
        w = m.wall(*ring[:2])
        for h in (3.4,6.8,10.2,13.6,17.):
            if h < top-1.5:
                w.panel(w.length/2,h,w.length,.1,"8e8b83",.05)


def grid(m, w, a, b, z, h, seed):
    """One gridded bay. A lit cluster is the same small panel at both levels."""
    if a > b:
        a, b = b, a
    width = b-a
    s = (a+b)/2
    w.panel(s,z,width,h,PANE,.06)
    nx, ny = max(1,round(width/2.1)), 3
    dx, dy = width/nx, h/ny
    for i in range(nx):
        for j in range(ny):
            if (i*73856093 ^ j*19349663 ^ seed*83492791) % 101 < 27:
                w.panel(a+(i+.5)*dx,z+j*dy+.1,dx-.25,dy-.2,ROOM,.1)
    if m.detail:
        for i in range(nx*2+1):
            w.panel(a+i*dx/2,z,.17,h,BAR,.15)
        for j in range(ny*2+1):
            w.panel(s,z+j*dy/2-.08,width+.17,.17,BAR,.17)


def facades(m):
    walls = m.walls(PLAN)
    south, corner, inner_s, inner, front, east, wing_s, end, north, west_n, court, west = walls
    seed = 0
    # Wall, lower span list, upper span list, measured along each wall.
    for w, below, above in (
            (south,[(1.6,6.1),(12.,19.4)],[(1.6,19.4)]),
            (corner,[(1.1,4.7)],[(1.1,4.7)]),
            (front,[(1.3,2.2),(11.4,14.6)],[(1.3,14.6)]),
            (east,[(1.3,10.4)],[(1.3,10.4)]),
            (wing_s,[(1.4,4.9),(10.5,14.),(19.2,20.8)],[(1.4,20.8)]),
            (end,[(1.3,13.8)],[(1.3,13.8)]),
            (north,[(1.3,13.8)],[(1.3,13.8)]),
            (west_n,[(1.3,9.5)],[(1.3,9.5)]),
            (west,[(32.9,42.9)],[(32.9,42.9)])):
        for a, b in below:
            seed += 1
            grid(m,w,a,b,8.9,5.7,seed)
        for a, b in above:
            seed += 1
            grid(m,w,a,b,16.9,6.6,seed)
    # Plain cladding runs: courses, joints and a scattering of coloured panels.
    runs = [(inner,.4,11.6),(east,11.4,21.7),(east,25.1,28.5),(north,15,22.4),(north,31.7,47.2),
            (west_n,15.1,27.1),(court,.6,15.2),(west,.4,7.5),(west,15.6,27.5)]
    tint = 0
    for n,(w,a,b) in enumerate(runs):
        if m.detail:
            for k in range(1,10):
                w.panel((a+b)/2,BASE+k*1.72,b-a,.09,SEAM,.05)
        columns = max(1,int((b-a)/3.7))
        step = (b-a)/columns
        for i in range(columns):
            if m.detail and i:
                w.panel(a+i*step,BASE,.09,LEDGE-BASE,SEAM,.06)
            for row in ((n*2+i*5)%4+1,(n+i*3)%4+5):
                if (n+i+row) % 5 < 4:
                    w.panel(a+(i+.5)*step,BASE+row*1.72+.14,step*.72,1.35,ACCENTS[tint%2],.1)
                    tint += 1
    # Service openings at the foot of the building.
    for w, a, b in ((corner,.8,4.6),(inner,2,5),(inner,7.6,10.6),(east,2,7),(east,13,17),
                    (end,2,6),(end,8.4,13),(north,3,9),(north,33,38),(west_n,3,9),
                    (west,4,9),(west,17,23),(west,34,41)):
        w.panel((a+b)/2,.2,b-a,4.6,LOUVRE,.07)
        if m.detail:
            for k in range(7):
                w.panel((a+b)/2,.65+k*.6,b-a-.2,.16,"9aa0a1",.12)
    for w, s in ((corner,2.7),(inner,6.3),(east,10),(east,20),(end,7.2),(west,13)):
        if m.detail:
            w.box(s,5.35,.6,.3,.3,STEEL,.2)
        m.light(*w.xy(s,1.6),4.9,4.8,"dfe9ff")


def rooftop(m):
    for x0,x1,y0,y1,top in ((6.6,15.,31.3,34.1,29.9),(-6.4,-2.1,-35.,-27.4,30.1)):
        ring = [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
        m.prism(ring,-.5,top,CONCRETE)
        x, y, w, d = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
        m.box(x,y,top,w*.42,d*.42,.35,LOUVRE,bottom=False)
        if m.detail:
            m.edge(rectangle(x,y,w-.3,d-.3),top+.15,.12,BAND,4)
    for i,(x,y,w,d,h) in enumerate(UNITS):
        if m.detail or h > 1.9:
            m.box(x,y,ROOF,w,d,h,"c3c7c8" if i%3 else "aeb5b8",bottom=False)
    if m.detail:
        # Service walks are simplified from the overhead view.
        for x,y,w,d in ((-14.2,-19,.95,37),(-1,24.6,.95,12.4),(15.5,24.9,30,.95),
                        (5.7,-1.2,.95,17),(-10,-34,.95,9)):
            m.box(x,y,ROOF,w,d,.05,PAD,bottom=False)
    # Red marker lamps on four tall lips.
    for i in (0,1,4,5):
        x0,x1,y0,y1,side,*_ = STACKS[i]
        x, y = (x1-.35 if side > 0 else x0+.35), y1-.35
        if m.detail:
            m.beam((x,y,41.1),(x,y,42.5),.06,STEEL,4)
        m.box(x,y,42.4,.38,.38,.42,glow("ff4a35"))
    for x,y in ((-12,-23),(3,12)):
        m.light(x,y,ROOF+.6,4.5,"d9e8ff")


def frame(m):
    """Open steel grid in the west court, 16 m above the pavement."""
    x0,x1,y0,y1 = -17.1,-9.9,4.1,10.5
    r = .16
    for x in (x0,-13.5):
        m.box(x,(y0+y1)/2,15.8,2*r,y1-y0,.36,STEEL)
        m.box(x,y1,-.4,2*r,2*r,16.2,STEEL,bottom=False)
    for y in (7.3,y1):
        m.box((x0+x1)/2,y,15.8,x1-x0,2*r,.36,STEEL)


def build(m):
    shell(m)
    for item in STACKS:
        stack(m,*item)
    for item in SHAFTS:
        shaft(m,*item)
    facades(m)
    rooftop(m)
    frame(m)
