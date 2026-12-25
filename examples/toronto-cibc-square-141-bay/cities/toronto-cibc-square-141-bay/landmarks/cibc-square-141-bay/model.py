"""141 Bay Street, the north tower of CIBC Square, Toronto.

Two offset glass bays share a core. Each long face folds along a lattice of
half-width diamonds, ten storeys tall, and rises past the roof as a screen.
Local X runs along the building, 9.3 degrees north of east.
"""
from math import hypot
from art import along, curtain, edges, glass, metal, pavers, warm

PODIUM = [(35.2,-12.62), (48.62,-12.62), (48.62,-24.62), (95.63,-24.62), (94.03,-13.06),
          (90.8,-13.06), (90.8,-2.41), (93.28,-2.41), (93.28,15.58), (48.57,15.58),
          (48.57,12.48), (43.94,12.48), (43.94,13.72), (35.2,13.72)]
SHAFT = [(-36.5,-15), (-34.38,-20.1), (34.69,-20.3), (36.83,-15), (36.8,14.6),
         (34.66,20.05), (-34.4,19.88), (-36.5,14.97)]
# The entry canopy projects over the forecourt. The gap admits the station bridge.
CANOPY = [[-51,-21,-36.9,-8], [-51,5,-36.9,20.7]]
LOT = [(-51.8,-21.8), (35.7,-21.4), (37.9,-15.2), (37.9,-13.7), (47.6,-13.7),
       (47.6,-25.7), (96.9,-25.7), (95,-12), (91.9,-12), (91.9,-3.5), (94.4,-3.5),
       (94.4,16.7), (47.5,16.7), (47.5,14.8), (37.9,14.8), (35.7,21.5), (-51.8,21.5)]

PLACE = dict(name="CIBC Square, 141 Bay", at=[-79.378, 43.64548], angle=9.3,
             group="tower", detail=95, view=[12, 0, 108, 16.85, 58, 38],
             anchor=[-19, 0, 243], replace=[SHAFT, PODIUM, *CANOPY],
             lot=dict(ground=LOT, surface="plaza"))

# Ends and roofline crease of each face, walked with the outside on the right.
WEST = [((-34.36,-20.09), (-19.3,-18.52), (-4.39,-20.1)),
        ((-2.14,-15.02), (-3.6,-.5), (-2.2,14.94)),
        ((-4.37,19.88), (-19.36,18.41), (-34.4,19.86)),
        ((-36.51,14.97), (-35.07,-.14), (-36.47,-14.99))]
EAST = [((3.3,-20.32), (19.7,-18.6), (34.69,-20.06)),
        ((36.83,-15.01), (35.4,-.43), (36.8,14.6)),
        ((34.66,20.04), (20.26,18.46), (3.37,20.07))]
BASE, STEP = 17.3, 22
WEST_TOP, EAST_TOP = 241.3, 220.8
WEST_ROOF, EAST_ROOF = 230.4, 210.6

BRIGHT = [curtain("6fa3bd"), curtain("78a9bf")]
DEEP = [curtain("275672"), curtain("2d5f7a")]
MIDDLE = [curtain("47809d"), curtain("4e87a2")]
# Lit rooms take the colour of the glass around them by day.
DAY = {(True,False): "85b1c8", (False,True): "406e8a", (False,False): "5f91ad"}
RECESS = curtain("2b5067")
SCREEN = glass("8dbccc")
BACK = glass("6d97a7")
FRAME = metal("d9e2e5")
STEEL = metal("5c656a")
ROOF = "8b9293"


def wall(m, a, b, z, top, paint):
    m.quad((*a,z), (*b,z), (*b,top), (*a,top), paint)


def points(face, crease):
    """The two alternating sections of a folded face."""
    a, c, b = face
    return [a, c, b] if crease else [a, along(a,b,.25), along(a,b,.75), b]


def section(face, z, top):
    """The facade line partway between a creased and a flat storey."""
    k = (z-BASE)/STEP
    lower = int(k)
    t = k-lower if (top-lower)%2 == 0 else 1-k+lower
    a, c, b = face
    q, r = along(a,b,.25), along(a,b,.75)
    return [a, along(a,q,t), along(c,q,t), along(c,r,t), along(b,r,t), b]


def room(m, facet, count, paint):
    """One occupied office on a sloped facet, the same at every distance.

    Panes follow the 2.08 by 4.07 m grid that the curtain material draws.
    """
    a, b, c = facet
    u, v = [[q-p for p, q in zip(a,t)] for t in (b,c)]
    n = [u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0]]
    size = hypot(*n)
    n = [i/size for i in n]
    flat = hypot(n[0],n[1])
    h = (-n[1]/flat, n[0]/flat, 0)
    up = (-n[2]*h[1], n[2]*h[0], flat)
    mid = [sum(p)/3 for p in zip(a,b,c)]
    here = h[0]*mid[0]+h[1]*mid[1]
    z = (int(mid[2]/4.07)+.5)*4.07
    first = round(here/2.08-count/2)

    def at(s, t):
        k = (t-mid[2])/flat
        return tuple(mid[i]+(s-here)*h[i]+k*up[i]+.06*n[i] for i in range(3))

    def within(p):
        for q, r in ((a,b), (b,c), (c,a)):
            e, f = [y-x for x, y in zip(q,r)], [y-x for x, y in zip(q,p)]
            cross = (e[1]*f[2]-e[2]*f[1], e[2]*f[0]-e[0]*f[2], e[0]*f[1]-e[1]*f[0])
            if sum(x*y for x, y in zip(cross,n)) < 0:
                return False
        return True

    panes = []
    for k in range(count):
        s, t = (first+k+.03)*2.08, (first+k+.97)*2.08
        if all(within(at(x,y)) for x in (s,t) for y in (z-1.5,z+1.5)):
            panes.append((s,t))
    if panes and not m.detail:
        panes = [(panes[0][0],panes[-1][1])]
    for s, t in panes:
        m.quad(at(s,z-1.5), at(t,z-1.5), at(t,z+1.5), at(s,z+1.5), paint)


def folded(m, face, top, start, side):
    """Triangular facets. Row `top` is creased and matches the roof outline."""
    up, down, edge = BRIGHT[side%2], DEEP[side%2], MIDDLE[side%2]
    a, _, b = face
    n = hypot(b[0]-a[0], b[1]-a[1])
    out = ((b[1]-a[1])/n*.13, (a[0]-b[0])/n*.13)
    for k in range(start, top):
        z, h = BASE+k*STEP, BASE+(k+1)*STEP
        creased = (top-k)%2 == 0
        low = [(*p,z) for p in points(face, creased)]
        high = [(*p,h) for p in points(face, not creased)]
        if creased:
            (l, c, r), (u, p, q, v) = low, high
            facets = [(l,c,p,up), (c,r,q,up), (c,q,p,down), (l,p,u,edge), (r,v,q,edge)]
            lines = (l,p), (c,p), (c,q), (r,q)
        else:
            (l, p, q, r), (u, c, v) = low, high
            facets = [(p,c,u,down), (q,v,c,down), (p,q,c,up), (l,p,u,edge), (q,r,v,edge)]
            lines = (p,u), (p,c), (q,c), (q,v)
        for i, facet in enumerate(facets):
            m.tri(*facet)
            if (i*3+k*4+side*5+k*side)%7 < 4:
                room(m,facet[:3],2 if facet[3] is edge else 4,
                     warm(DAY[facet[3] is up, facet[3] is down]))
        for i, j in lines:
            m.wire((i[0]+out[0],i[1]+out[1],i[2]), (j[0]+out[0],j[1]+out[1],j[2]), .15, FRAME)


def screen(m, face, z, top, deck):
    """The glass continues above the roof, open at the corners."""
    a, c, b = face
    n = hypot(b[0]-a[0], b[1]-a[1])
    inset = (-(b[1]-a[1])/n*.42, (b[0]-a[0])/n*.42)
    inner = [(x+inset[0], y+inset[1]) for x, y in face]
    for i in (0,1):
        p, q, s, t = face[i], face[i+1], inner[i], inner[i+1]
        wall(m,p,q,z,top,SCREEN)
        wall(m,t,s,deck,top,BACK)
        m.quad((*p,top),(*q,top),(*t,top),(*s,top),FRAME)
        if m.detail:
            for j in range(1,8):
                u = along(p,q,j/8)
                m.wire((u[0]-inset[0]*.2,u[1]-inset[1]*.2,z), (u[0]-inset[0]*.2,u[1]-inset[1]*.2,top),.055,FRAME)
    for p, s in ((a,inner[0]), (b,inner[2])):
        wall(m,p,s,deck,top,FRAME)
        wall(m,s,p,deck,top,FRAME)


def fins(m, faces, bottom, top):
    for a, _, b in faces:
        n = hypot(b[0]-a[0], b[1]-a[1])
        dx, dy = (b[0]-a[0])/n, (b[1]-a[1])/n
        for (x, y), s in ((a,1), (b,-1)):
            w, d = (.34,.8) if abs(dx) > .5 else (.8,.34)
            m.box(x+dx*s*.17-dy*.2, y+dy*s*.17+dx*.2, bottom, w, d, top-bottom, FRAME, bottom=False)


def corner(m, a, core, b, deck, top):
    """Recessed glass, then exposed steel between two free-standing screens."""
    wall(m,a,core,BASE,deck,RECESS)
    wall(m,core,b,BASE,deck,RECESS)
    m.beam((*core,deck),(*core,top-1.2),.3,STEEL,4)
    for i in range(3):
        z = deck+1.9+i*(top-deck-3.4)/2
        for p in (a,b):
            m.beam((*along(core,p,.04),z),(*along(core,p,.93),z),.19,STEEL,4)
    if m.detail:
        for p in (a,b):
            m.beam((*core,deck+1.9),(*along(core,p,.93),top-1.5),.14,STEEL,4)


def west_bay(m):
    for i, face in enumerate(WEST):
        folded(m,face,10,8 if i == 1 else 0,i)
        screen(m,face,BASE+10*STEP,WEST_TOP,WEST_ROOF)
    fins(m,[WEST[0],WEST[2],WEST[3]],BASE,WEST_TOP)
    fins(m,[WEST[1]],EAST_ROOF,WEST_TOP)
    s, e, n, w = WEST
    cores = (-4.38,-15.02), (-4.42,14.95), (-34.37,14.97), (-34.37,-15)
    ring = []
    for face, after, core in zip(WEST, (e,n,w,s), cores):
        corner(m,face[2],core,after[0],WEST_ROOF,WEST_TOP)
        ring += section(face,WEST_ROOF,10)+[core]
    m.cap(ring,WEST_ROOF,ROOF)
    # Plant stays below the screen.
    m.box(-19.3,0,WEST_ROOF,17,15.5,5.6,"aab2b3",top="7c8587",bottom=False)
    m.box(-19.3,-11.7,WEST_ROOF,13,4,3.1,"bac1c1",bottom=False)
    m.box(-19.3,11.7,WEST_ROOF,13,4,3.1,"bac1c1",bottom=False)
    if m.detail:
        for x in (-25,-19.3,-13.6):
            for y in (-3.8,3.8):
                m.column(x,y,WEST_ROOF+5.6,2.05,.9,"939d9f",14,cap="454f54")
        # Folded facade-maintenance arm.
        m.box(-29.7,-1,WEST_ROOF,2.7,2.7,4.2,STEEL,bottom=False)
        m.beam((-29.7,-1,WEST_ROOF+4.6),(-29.7,11.5,WEST_ROOF+6.4),.35,FRAME,5)


def east_bay(m):
    for i, face in enumerate(EAST):
        folded(m,face,9,0,i+1)
        screen(m,face,BASE+9*STEP,EAST_TOP,EAST_ROOF)
    fins(m,EAST,BASE,EAST_TOP)
    s, e, n = EAST
    corner(m,s[2],(34.37,-15),e[0],EAST_ROOF,EAST_TOP)
    corner(m,e[2],(34.37,14.6),n[0],EAST_ROOF,EAST_TOP)
    # A plain vertical slot separates the bays on both long elevations.
    south, north = [(-4.38,-18.04),(3.32,-18.04)], [(3.35,17.84),(-4.42,17.84)]
    for line in (south,north):
        wall(m,*line,BASE,EAST_ROOF+3.6,RECESS)
        wall(m,*line[::-1],EAST_ROOF,EAST_ROOF+3.6,BACK)
    for a, b in ((s[0],south[1]), (north[0],n[2])):
        wall(m,b,a,BASE,EAST_TOP,RECESS)
        wall(m,a,b,BASE,EAST_TOP,RECESS)
    m.cap(south+section(s,EAST_ROOF,9)+[(34.37,-15)]+section(e,EAST_ROOF,9)+[(34.37,14.6)]+
          section(n,EAST_ROOF,9)+north,EAST_ROOF,ROOF)
    m.box(18.5,0,EAST_ROOF,18,14.5,5.3,"a5aeaf",top="788285",bottom=False)
    m.box(18.5,-11.5,EAST_ROOF,15,3.6,2.7,"b9c0c0",bottom=False)
    if m.detail:
        for x in (12.7,18.5,24.3):
            for y in (-3.4,3.4):
                m.column(x,y,EAST_ROOF+5.3,1.9,.8,"939d9f",14,cap="454f54")


def base(m):
    lobby = [(-33.6,-16.6),(34,-16.6),(34,16.6),(-33.6,16.6)]
    m.prism(lobby,0,16.4,curtain("5f8697"),cap=False)
    # Pale edge at the foot of the diamond glass, extending over the Bay entry.
    m.box(.16,-.1,16.4,74.6,41.9,.9,FRAME)
    m.box(-44.1,-.1,16.55,13.9,41.9,.45,metal("b9cbd2"))
    for y in (-18.5,18.3):
        m.column(-49,y,0,.34,16.55,FRAME,8,cap=False)
    for y in (-15.3,-5.1,5.1,15.3):
        m.beam((-34.2,y,12.2),(-47.4,y,16.5),.24,FRAME,4)
    for i in range(9):
        x = -33+i*8.4
        for y in (-18.9,18.7):
            m.box(x,y,0,.95,.95,16.4,"c9d0d1",top=False,bottom=False)
    for y in (-9.5,0,9.5):
        m.box(-35.2,y,0,.95,.95,16.4,"c9d0d1",top=False,bottom=False)
    for i, face in enumerate(m.walls(lobby)):
        if i == 1:
            continue
        n = 14 if i != 3 else 7
        bay = face.length/n
        for j in range(n):
            if (j*5+i*3)%7 < 2:
                face.panel((j+.5)*bay,.6,bay*.72,3.5,warm("a9b2ad"),.07)
            if m.detail:
                face.box(j*bay,0,.16,.42,16.4,FRAME,.1,top=False)
        if m.detail:
            for z in (4.7,8.7,12.7):
                face.box(face.length/2,z,face.length,.3,.3,FRAME,.12)
    m.light(-37,0,3,13,"ffd7a0")
    m.light(-6,-19,3,11,"ffd7a0")


def podium(m):
    m.prism(PODIUM,0,40.4,curtain("44697c"),"747c7e")
    # Nine storeys read as even bands below the rooftop pavilion.
    n = len(PODIUM)
    for i, face in enumerate(m.walls(PODIUM)):
        if i in (n-1,):
            continue
        for k in range(1,10):
            if m.detail or k in (1,3,5,7,9):
                z = k*4.44
                face.panel(face.length/2,z-.42,face.length,.84,FRAME if k in (1,9) else metal("9eaeb4"),.12)
        if m.detail and face.length > 8:
            count = round(face.length/3.1)
            for j in range(1,count):
                face.box(face.length*j/count,.2,.12,.34,39.2,metal("829298"),.13,top=False)
        wall(m,face.b,face.a,40.4,41.5,"a3abac")
        wall(m,face.a,face.b,40.4,41.5,FRAME)
    x, y, w, d = 67.44, -6.14, 33.93, 28.25
    m.box(x,y,40.4,w,d,4.1,metal("7f8c91"),top="98948a",bottom=False)
    m.box(x-6,y+6,44.5,13,8.4,2.6,"a9b0b0",bottom=False)
    m.box(x+8.4,y-5,44.5,10,9.4,2.2,"b7bdbc",bottom=False)
    if m.detail:
        for face in m.walls([(x-w/2,y-d/2),(x+w/2,y-d/2),(x+w/2,y+d/2),(x-w/2,y+d/2)]):
            for k in range(6):
                face.panel(face.length/2,40.9+k*.57,face.length-.8,.2,metal("5e6b70"),.06)
        for i in range(3):
            for j in range(2):
                m.column(x-9.7+i*3.7,y+4+j*4,47.1,1.3,.5,"8d9697",12,cap="4c5559")
            m.box(x-10+i*5.6,y-8,44.5,3.4,5.6,1.5,"c1c6c4",bottom=False)


def build(m):
    m.cap(LOT,.05,pavers("bdbdb7"))
    base(m)
    west_bay(m)
    east_bay(m)
    podium(m)
