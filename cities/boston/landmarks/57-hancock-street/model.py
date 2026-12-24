"""57 Hancock Street: brick bays, a high sandstone mansard and an octagonal cupola.

Local +X faces Hancock Street and +Y runs downhill toward the rear wing.
Zero is the map's ground at the middle of the main block.
"""
from math import hypot
from art import brick, ashlar, glass, window, metal, edges, rectangle, lit
from details import shrub

WEST = -3.7
# Outer edge of the surveyed flat roof, counterclockwise from the south-west.
ROOF = [(WEST,-6.6),(2.59,-6.57),(2.58,-5.85),(3.77,-5.06),(3.75,-3.78),(2.6,-2.57),
        (2.6,-1.41),(3.39,-.72),(3.37,.72),(2.59,1.19),(2.6,2.51),(3.66,3.75),
        (3.63,5.19),(2.6,6.36),(2.58,6.88),(WEST,6.89)]
CUPOLA = [(-1.83,-2.03),(.9,-2.02),(2.18,-.91),(2.22,.89),(1.26,1.93),(-1.95,1.9),
          (-3.1,1.11),(-3.09,-.66)]
ANNEX = [(-7.39,5.87),(-3.6,5.87),(-3.6,7.2),(1.74,7.2),(1.86,13.55),(-7.22,13.76)]

PLACE = dict(name="57 Hancock Street", group="building", at=[-71.0645201,42.3594509], angle=2.35,
             view=[0,0,9.5,20,52,-27], detail=60,
             # The annex is a separate survey solid. The main block is one end
             # of a longer Myrtle Street solid, so only that end is clipped.
             replace=[[(-7.5,5.8),(-3.6,5.8),(-3.6,7.5),(1.95,7.5),(1.95,13.8),(-7.4,13.9)]],
             buildingCut=[[(-3.69,-7.9),(4.9,-7.9),(4.9,7.7),(-3.69,7.7)]])

BRICK = brick("a65841")
REAR = brick("96604f")
STONE = "b58d70"
SLOPE = ashlar("b98f70")
DARK = "573d37"
SHADOW = "3e302e"
GLASS = glass("37434c")
LIT = window("6e5a45")
FLAT = "8b9090"
DECK = "c9bba5"
IRON = metal("343a3c")

EAVE, CREST, DECKING, TOP = 16.35, 19.75, 19.35, 22.2
BELTS = (4.95,8.95,12.25)
FLOORS = ((1.45,2.85),(5.3,2.7),(9.3,2.4),(12.6,2.1))


def offset(ring, d):
    """Move every edge out by d with mitred corners. The party wall stays put."""
    lines = []
    for (x1,y1),(x2,y2) in edges(ring):
        length = hypot(x2-x1,y2-y1)
        nx,ny = (y2-y1)/length,(x1-x2)/length
        k = 0 if x1 == x2 == WEST else d
        lines.append((nx,ny,nx*x1+ny*y1+k))
    out = []
    for i,(a,b,c) in enumerate(lines):
        p,q,r = lines[i-1]
        det = p*b-q*a
        out.append(((r*b-q*c)/det,(p*c-r*a)/det))
    return out


def band(m, outer, z, top, tint, cap=None, under=False):
    m.prism(outer,z,top,tint,cap)
    if under:
        m.cap(outer[::-1],z,tint)


def rim(m, outer, inner, z, top, tint):
    m.sides(outer,z,outer,top,tint)
    m.sides(inner[::-1],z,inner[::-1],top,tint)
    m.cap(outer,top,tint,[inner[::-1]])


def occupied(side, floor, i):
    return (side*5+floor*3+i*7+floor*i) % 9 in (0,4)


def opening(w, s, z, width, h, on, hood=False):
    """A dark sash in a shouldered sandstone surround."""
    d = w.model.detail
    w.panel(s,z-.12,width+.36,h+.36,STONE,.05)
    w.panel(s,z,width,h,LIT if on else GLASS,.09)
    if d:
        w.panel(s,z+h-.02,width+.56,.27,STONE,.1)
        w.box(s,z-.24,width+.5,.24,.16,STONE,.08)
        w.panel(s,z+h*.49,width,.08,SHADOW,.12)
        for side in (-1,1):
            w.panel(s+side*(width/2-.03),z,.06,h,SHADOW,.12)
    if hood:
        w.box(s,z+h+.24,width+.6,.38,.13,DARK,.15)
        if d:
            m = w.model
            a,b,c = (w.pt(s+u,z+h+.37+v,.32) for u,v in ((-width/2-.3,0),(width/2+.3,0),(0,.27)))
            e,f,g = (w.pt(s+u,z+h+.37+v,.02) for u,v in ((-width/2-.3,0),(width/2+.3,0),(0,.27)))
            m.tri(a,b,c,DARK)
            m.quad(b,f,g,c,DARK)
            m.quad(e,a,c,g,DARK)


def battered(w, s, z, h, foot, head, tint, out, back=0):
    """The windows narrow toward the top, one of the house's Egyptian motifs."""
    m = w.model
    a,b = w.pt(s-foot/2,z,out),w.pt(s+foot/2,z,out)
    c,d = w.pt(s+head/2,z+h,out),w.pt(s-head/2,z+h,out)
    m.quad(a,b,c,d,tint)
    if back:
        e,f = w.pt(s-foot/2,z,out-back),w.pt(s+foot/2,z,out-back)
        g,k = w.pt(s+head/2,z+h,out-back),w.pt(s-head/2,z+h,out-back)
        m.quad(b,f,g,c,tint)
        m.quad(e,a,d,k,tint)


def dormer(w, s, width, on):
    battered(w,s,EAVE,2.72,width+.72,width+.3,STONE,.06,.85)
    battered(w,s,EAVE+.42,2.05,width,width*.68,LIT if on else GLASS,.1)
    w.box(s,EAVE+2.7,width+.72,1.05,.2,DARK,-.3)
    if w.model.detail:
        w.box(s,EAVE+.26,width+.36,.2,.15,STONE,.08)
        w.panel(s,EAVE+1.4,width*.84,.07,SHADOW,.13)


def main_block(m):
    wall = offset(ROOF,.35)
    m.prism(offset(ROOF,.45),-2.3,.95,STONE)
    m.prism(wall,.95,15.5,BRICK,cap=False)
    # Belt courses follow every bay, and remain in the overview.
    for z in BELTS:
        band(m,offset(ROOF,.46),z,z+.2,STONE,under=m.detail)
    band(m,offset(ROOF,.44),15.05,15.5,STONE)
    band(m,offset(ROOF,.62),15.5,15.82,DARK,under=True)
    band(m,offset(ROOF,.85),15.82,EAVE,DARK,under=True)
    # The steep stone mansard and its smaller upper cornice.
    m.prism(offset(ROOF,.45),EAVE,DECKING,SLOPE,cap=FLAT,roof=ROOF)
    rim(m,offset(ROOF,.16),offset(ROOF,-.22),DECKING-.16,CREST,DARK)

    walls = m.walls(wall)
    # Edge number, window width, hood on the principal middle floors.
    street = [(2,.6,False),(3,1.02,True),(4,.6,False),(7,.98,True),
              (10,.6,False),(11,1.02,True),(12,.6,False)]
    for n,(edge,width,hood) in enumerate(street):
        w = walls[edge]
        for floor,(z,h) in enumerate(FLOORS):
            if edge == 7 and floor == 0:
                continue
            opening(w,w.length/2,z,width,h,occupied(1,floor,n),hood and floor in (1,2))
    for side,edge in ((2,0),(3,14)):
        w = walls[edge]
        for floor,(z,h) in enumerate(FLOORS):
            if edge == 14 and floor == 0:
                continue
            for i in range(3):
                s = w.length*(i+.5)/3
                # The rear link meets the lower part of the north wall.
                if edge == 14 and floor == 1:
                    continue
                opening(w,s,z,.9,h,occupied(side,floor,i),side == 2 and floor in (1,2))

    slope = m.walls(offset(ROOF,.45))
    for n,edge in enumerate((3,7,11)):
        w = slope[edge]
        dormer(w,w.length/2,.8,n == 1)
    for side,edge in ((4,0),(5,14)):
        w = slope[edge]
        for i,s in enumerate((.21,.79)):
            dormer(w,w.length*s,.8,side == 4 and i == 0)
    if m.detail:
        for ring,z,size in ((offset(ROOF,.62),15.62,.17),(offset(ROOF,.16),19.24,.1)):
            for w in m.walls(ring):
                if w.a[0] == w.b[0] == WEST or w.length < .5:
                    continue
                count = max(2,round(w.length/.42))
                for i in range(count):
                    w.box(w.length*(i+.5)/count,z,size,.16,.2,STONE,.07)


def party_wall(m):
    # Follow the adjoining gable so its clipped end is closed.
    line = [(-6.9,19.75),(-4.7,20.05),(-.94,21.35),(2.3,20.5),(6.9,19.95)]
    x,y = WEST-.02,WEST+.3
    for (a,za),(b,zb) in zip(line,line[1:]):
        m.quad((x,b,0),(x,a,0),(x,a,za),(x,b,zb),REAR)
        m.quad((y,a,DECKING),(y,b,DECKING),(y,b,zb),(y,a,za),REAR)
        m.quad((x,a,za),(y,a,za),(y,b,zb),(x,b,zb),STONE)
    for a,z,sign in ((line[0][0],line[0][1],1),(line[-1][0],line[-1][1],-1)):
        p,q = ((x,a),(y,a))[::sign]
        m.quad((*p,EAVE),(*q,EAVE),(*q,z),(*p,z),REAR)
    # Four measured masonry stacks, two on the party line and one at each end.
    for cx,cy,w,d,z,top in ((-3.5,-4.25,.7,1.6,18.8,21.15),(-3.5,2.6,.7,1.2,18.8,21.85),
                            (-.35,6.72,1.75,.6,18.5,21.15),(-.2,-6.45,1.3,.6,18.5,20.45)):
        m.box(cx,cy,z,w,d,top-z-.16,REAR,bottom=False)
        m.box(cx,cy,top-.16,w+.14,d+.14,.16,STONE)


def cupola(m):
    mid = [(x*.93-.03,y*.91) for x,y in CUPOLA]
    m.prism(mid,DECKING,21.72,SLOPE,cap=False)
    for i,w in enumerate(m.walls(mid)):
        width = min(1.05,w.length*.62)
        battered(w,w.length/2,20.02,1.42,width+.26,width*.8+.2,STONE,.05)
        battered(w,w.length/2,20.12,1.24,width,width*.8,LIT if i in (1,2,6) else GLASS,.09)
    band(m,[(x*.98,y*.97) for x,y in CUPOLA],21.68,21.9,DARK,under=True)
    band(m,[(x*1.03,y*1.03) for x,y in CUPOLA],21.9,TOP,DARK,"858c8f",under=True)


def roof_deck(m):
    south = [(-2.35,-5.95),(2.0,-5.95),(3.1,-4.95),(3.1,-3.95),(1.9,-2.6),(-2.35,-2.6)]
    north = [(-2.35,2.45),(2.1,2.45),(3.0,3.85),(3.0,5.05),(2.0,6.15),(-2.35,6.15)]
    for ring in (south,north):
        m.prism(ring,DECKING,19.5,DECK)
        if m.detail:
            m.edge(ring,20.4,.025,IRON,4)
            for a,b in edges(ring):
                n = max(1,round(hypot(b[0]-a[0],b[1]-a[1])/1.5))
                for i in range(n):
                    p = tuple(u+(v-u)*i/n for u,v in zip(a,b))
                    m.beam((*p,19.5),(*p,20.4),.022,IRON,4)
    for i in range(4):
        m.box(-2.93,-5.85+i*.88,DECKING,.55,.66,.75,"d3d6d3",bottom=False)
        if m.detail:
            m.box(-2.93,-5.85+i*.88,DECKING+.75,.38,.46,.03,"626b6e",bottom=False)
    m.box(-2.9,5.35,DECKING,.75,.85,.85,"a7a39b",bottom=False)


def porch(m):
    """Paired papyrus columns carry a stone balcony over the front door."""
    front = 5.42
    m.box(4.0,0,-1.6,1.35,3.5,2.5,STONE,bottom=False)
    for side in (-1,1):
        m.box(5.05,side*1.32,-1.6,.78,.86,2.55,STONE,bottom=False)
        for dy in (-.22,.22):
            y = side*1.32+dy
            shaft = 10 if m.detail else 6
            if m.detail:
                m.column(5.08,y,.95,.21,.13,STONE,shaft)
                m.lathe(5.08,y,[(.165,1.08),(.145,3.2),(.18,3.24),(.15,3.32),
                                (.175,3.5),(.255,3.72),(.265,3.78)],STONE,shaft)
                m.box(5.08,y,3.78,.42,.42,.12,STONE)
            else:
                m.column(5.08,y,.95,.16,2.95,STONE,shaft,cap=False)
    steps = 5 if m.detail else 3
    for i in range(steps):
        m.box(4.67+(i+.5)*1.15/steps,0,-1.6,1.15/steps,1.75,1.6+.9*(1-i/steps),STONE,bottom=False)
    m.box((front+3.1)/2,0,3.9,front-3.1,3.62,.42,STONE)
    m.box((front+3.24)/2,0,4.32,front-3.0,3.86,.18,DARK)
    # Double doors sit in shadow beneath the porch, below a small lit transom.
    m.box(3.86,0,.9,.26,1.9,3.0,DARK)
    door = m.wall((4.0,-.9),(4.0,.9))
    door.panel(.9,.95,1.5,2.05,SHADOW,.02)
    door.panel(.9,3.1,1.5,.42,LIT,.02)
    if m.detail:
        for s in (.52,1.28):
            door.panel(s,1.75,.44,1.1,GLASS,.05)
        for i in range(9):
            m.box(front,-1.68+i*.42,3.98,.14,.16,.24,STONE)
        for i in range(12):
            m.column(front-.12,-1.68+i*3.36/11,4.5,.065,.5,STONE,6,cap=False)
        for side in (-1,1):
            for i in range(5):
                m.column(3.95+i*.27,side*1.72,4.5,.065,.5,STONE,6,cap=False)
        m.light(4.9,0,3.45,3.6,"ffc27a")
        m.box(4.6,0,3.72,.22,.22,.18,lit("ffd493"))
    rail = [(3.75,1.72),(front-.12,1.72),(front-.12,-1.72),(3.75,-1.72)]
    for a,b in zip(rail,rail[1:]):
        cx,cy = (a[0]+b[0])/2,(a[1]+b[1])/2
        w,d = abs(a[0]-b[0])+.2,abs(a[1]-b[1])+.2
        if m.detail:
            m.box(cx,cy,5.0,w,d,.14,STONE)
        else:
            m.box(cx,cy,4.5,w,d,.64,STONE,bottom=False)


def rear(m):
    """Low rear annex. Current lidar corrects the older extrusion's height."""
    m.prism(ANNEX,-2.4,5.0,REAR,cap=FLAT)
    # The lot line continues as a low coping between the two flat roofs.
    m.box(-3.58,10.4,5.0,.28,6.4,.55,REAR,top=STONE,bottom=False)
    m.box(-.68,13.52,5.0,5.0,.24,.3,REAR,top=STONE,angle=-.02,bottom=False)
    m.box(1.68,11.2,5.0,.24,4.5,.3,REAR,top=STONE,angle=-.02,bottom=False)
    m.box(-.3,8.05,4.6,3.9,1.7,4.45,REAR,top=FLAT,bottom=False)
    m.box(-.3,8.8,9.05,3.9,.2,.28,STONE,bottom=False)
    m.box(-6.4,6.4,4.6,1.85,1.05,7.15,REAR,top=FLAT,bottom=False)
    for x in (-2.6,-1.5):
        m.box(x,12.65,5.0,.65,.65,.22,"d6ddda",bottom=False)
    north = m.wall((1.86,13.57),(-3.6,13.7))
    for floor,(z,h) in enumerate(((-.0,1.75),(2.75,1.6))):
        for i in range(3):
            opening(north,north.length*(i+.5)/3,z,.85,h,floor == 1 and i == 1)
    east = m.wall((1.76,8.95),(1.86,13.5))
    for floor,(z,h) in enumerate(((.2,1.75),(2.75,1.6))):
        for i in range(2):
            opening(east,east.length*(i+.5)/2,z,.85,h,floor == 0 and i == 1)
    link = m.wall((1.65,8.9),(-2.25,8.9))
    for i in range(2):
        opening(link,link.length*(i+.5)/2,6.05,.9,1.9,i == 0)


def build(m):
    main_block(m)
    party_wall(m)
    cupola(m)
    roof_deck(m)
    porch(m)
    rear(m)
    if m.detail:
        for y in (-2.45,2.55,3.3):
            shrub(m,4.55,y,-.15 if y > 0 else .1,.5,"4b6b45",7)
