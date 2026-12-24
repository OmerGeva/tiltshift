"""Whole Foods Market flagship store and headquarters · Austin, Texas.

An L-shaped office block and a planted plaza on the roof of the market.
Elevations below are written above the survey base, then shifted to the
local ground datum by `up`. The site falls about four metres to the east.
"""
from math import cos, pi, radians, sin
from art import along, ashlar, brick, clear_glass, glass, metal, pavers, warm, window

PLACE = {'name': 'Whole Foods Market Headquarters',
 'at': [-97.7532849, 30.2706049],
 'angle': -25.2,
 'group': 'building',
 'order': 96,
 'view': [-3, 1, 15, 17.72, 56, 82],
 'detail': 67,
 'replace': [[0.92, -0.72, 3, 3]],
 'anchor': [8, 18, 42]}

DATUM = 3.24
DECK = 12.5
FLOOR = 4.25
ROOF = 38.0

# Outside of the store and terrace, counterclockwise from the southwest.
PODIUM = [(-24.5,-51),(-9,-51),(-9,-53.8),(8.7,-53.8),(8.7,-56.4),(37.1,-56.3),
          (38.9,-49),(39.4,-43),(39.4,36.9),(35.6,39),(29.2,43.6),(24.5,50.8),
          (21.5,53.6),(16,55),(6.9,54.8),(5,51.5),(-2,53.2),(-5,54.8),(-34,54.5),
          (-39,47.5),(-42,40),(-43.6,30.2),(-30.5,24.5),(-32.5,19),(-34.2,8),
          (-34.4,-10),(-32.6,-21),(-27,-23.6),(-27,-35),(-25.6,-47)]
TOWER = [(8.5,-29.6),(11.5,-30.3),(37,-30.3),(39.4,-28.8),(39.4,35.4),(31.4,38.5),
         (27,39.6),(27,43.2),(-10,43.2),(-10,41.9),(-23,41.9),(-24.4,40.3),
         (-24.4,11.8),(-23,9.6),(-19.5,8.8),(1.8,8.8),(6.7,2),(6.7,-26)]

STUCCO = "ddd3c0"
BAND = "dcc6a3"
CLAY = "c4704f"
STEEL = metal("858d90")
TIMBER = "87513a"


def up(z):
    return z-DATUM


def occupied(wall, floor, bay):
    """The same scattered rooms are lit at either detail level."""
    return (wall*5+floor*11+bay*7+wall*bay*3+floor*bay) % 17 < 5


def screen(m, x0, y0, x1, y1, z, top, paint, t=.28):
    """Four thin walls around open roof plant."""
    for x,y,w,d in [((x0+x1)/2,y0,x1-x0,t),((x0+x1)/2,y1,x1-x0,t),
                    (x0,(y0+y1)/2,t,y1-y0-t),(x1,(y0+y1)/2,t,y1-y0-t)]:
        m.box(x,y,up(z),w,d,top-z,paint,bottom=False)


def block(m, x0, y0, x1, y1, z, top, paint, cap=None):
    m.box((x0+x1)/2,(y0+y1)/2,up(z),x1-x0,y1-y0,top-z,paint,top=cap,bottom=False)


def parasol(m, x, y, z, r, foot):
    """A dished lattice of cedar poles on a clustered steel post."""
    n = 14 if m.detail else 8
    cedar = "8a776b"
    m.column(x,y,up(z-.55),r*.28,.55,cedar,n,r,cap=False)
    m.column(x,y,up(z),r,-.42,"9b887b",n,r*.24,cap=False)
    m.column(x,y,up(foot),.24,z-.5-foot,"6d3330",5,cap=False)
    if m.detail:
        for i in range(n):
            a = 2*pi*i/n
            m.beam((x+r*.25*cos(a),y+r*.25*sin(a),up(z-.38)),
                   (x+r*1.05*cos(a),y+r*1.05*sin(a),up(z+.05)),.055,"695246",3)


def tower(m):
    m.prism([*TOWER],up(DECK),up(ROOF),glass("465f6e"),"e8e6df")
    for k,w in enumerate(m.walls(TOWER)):
        n = max(1,round(w.length/3.05))
        step = w.length/n
        solid = w.length > 11
        if solid:
            w.box(w.length/2,up(DECK),w.length-2*step,.7,4*FLOOR+.5,brick(CLAY),0,top=BAND)
        for j in range(6):
            z = up(DECK+FLOOR*j)
            w.panel(w.length/2,z,w.length,1.02,BAND,.14)
            for i in range(n):
                s = (i+.5)*step
                on = occupied(k,j,i)
                if j < 4 and solid and 0 < i < n-1:
                    if m.detail:
                        w.panel(s,z+1.12,1.92,2.36,"a5583f",.375)
                    w.panel(s,z+1.24,1.66,2.12,(warm if on else glass)("475a64"),.4)
                    if m.detail:
                        w.panel(s,z+1.24,.09,2.12,"3f4648",.43)
                        w.panel(s,z+1.13,1.95,.13,BAND,.44)
                elif on:
                    w.panel(s,z+1.12,step-.42,2.7,warm("5d7480"),.07)
            if m.detail:
                if solid and j < 4:
                    if j:
                        w.panel(w.length/2,z+.22,w.length-2*step,.1,"a5583f",.385)
                    ends = (step*.5,w.length-step*.5)
                else:
                    ends = ()
                    w.panel(w.length/2,z+3.02,w.length,.09,STEEL,.1)
                for s in ends:
                    w.panel(s,z+3.02,step,.09,STEEL,.1)
        # Pale columns interrupt the upper ribbons every few rooms.
        for i in range(n+1):
            major = solid and i%3 == 1
            low = 4 if solid and 1 < i < n-1 else 0
            if major or m.detail:
                w.panel(min(max(i*step,.12),w.length-.12),up(DECK+low*FLOOR+(.55 if low else 0)),
                        .62 if major else .13,(6-low)*FLOOR-1,"9a9c9a" if major else STEEL,
                        .125 if major else .11)
        w.box(w.length/2,up(ROOF-.62),w.length+.25,.5,1.07,BAND,.02)
        if solid:
            w.box(w.length/2,up(ROOF+.12),w.length-step*2,1.5,.2,metal("70777a"),.98)
            if m.detail:
                for i in range(1,n,2):
                    w.box(i*step,up(ROOF-.3),.14,1.2,.42,STEEL,.85)


def roof(m):
    cream = "ded6c6"
    # Northeast corner rises above the main roof as a canted stone wing.
    wing = [(27.2,30.5),(40.6,30.5),(40.6,35),(31.5,38.8),(27.2,39.8)]
    m.prism(wing,up(ROOF),up(40.6),cream,"efede6")
    for a,b in [((16.4,29.5),(16.4,39.5)),((16.4,39.5),(27.2,39.5))]:
        w = m.wall(a,b)
        w.box(w.length/2,up(ROOF),w.length,.42,2.85,cream)
    block(m,19.8,18.8,27,30.4,ROOF,42.7,cream,"efede6")
    block(m,19.8,10.8,27,18.7,ROOF,41.3,"c9c6bd","dddad2")
    m.box(22.9,21.8,up(42.7),1.3,1.3,1,STEEL)
    screen(m,-17.4,22.6,19.4,29,ROOF,39.75,"c8c5bc")
    screen(m,20.6,-23.4,27.2,10.4,ROOF,39.75,"c8c5bc")
    for x,y,w,d,h in [(-8,26.5,4.6,3,2.85),(3.6,27.6,4.6,2.4,2.7),(-2.2,24.4,4.6,2.8,2.5),
                      (12.6,27.4,4.2,2.4,2.7),(8,24.2,3.2,2.4,2.8),(14,24.2,3.4,2.4,2.9),
                      (22.4,7,2.8,5.4,2.7),(24.9,-13.8,3,4.8,2.9),(23.8,-21.8,4.6,1.8,2.2),
                      (23.8,-4,2.6,5,1.4)]:
        m.box(x,y,up(ROOF),w,d,h,metal("a9afaf"),bottom=False)
        if m.detail:
            m.column(x,y,up(ROOF+h),min(w,d)*.33,.18,"596368",9)


def market(m):
    """Store walls, frontage canopies and the shuttered market hall."""
    m.prism(PODIUM,up(-1.6),up(DECK),STUCCO,pavers("d2c1a6"))
    face = m.walls(PODIUM)
    stone = ashlar("c7ad82")
    for k,w in enumerate(face):
        w.box(w.length/2,up(DECK-.35),w.length+.1,.36,.95,"e7ddca",-.08)
        ground = 5.3 if 18 <= k or k == 0 else 1.4
        if k in (0,2,4,7,8,9,10,11,12,13,17):
            # Rough limestone follows the lower street edges.
            w.panel(w.length/2,up(-1.6),w.length,7.4,stone,.09)
        if w.length < 6 or k in (26,27,28,29):
            continue
        n = max(1,round(w.length/5.1))
        step = w.length/n
        west = 18 <= k <= 25
        for i in range(n):
            s = (i+.5)*step
            on = west and (i+k)%3 != 1 or not west and occupied(k,1,i)
            low = ground+.3 if west else 2.1 if k in (6,7) else 3.3
            w.panel(s,up(low),step*.72,2.55,window("6a6251") if on else glass("40515a"),.13)
            if k != 21:
                w.panel(s,up(9.25),step*.62,1.15,
                        warm("65706e") if (i*3+k)%4 == 1 else glass("4f646e"),.13)
            if m.detail:
                for q in (-.36,-.12,.12,.36):
                    w.panel(s+q*step,up(low),.09,2.55,STEEL,.17)
                if not west:
                    w.panel(s,up(low+2.55),step*.8,.2,"e3d5b8",.2)
    # Office entrance on Bowie Street, under the tower.
    w = face[7]
    w.box(47,up(.2),13,.8,7.6,stone,.3,top="e3d5b8")
    w.panel(47,up(1),8.2,5,window("6c7067"),.75)
    w.box(47,up(6.1),10.4,2.2,.3,STEEL,1.7)
    if m.detail:
        for q in range(5):
            w.panel(43+q*2,up(1),.11,5,STEEL,.79)
    # Low metal canopies follow both concave storefronts.
    outer = [(-36.2,54.4),(-41.3,46.9),(-44.2,40.6),(-46,27.6),(-33.2,20.7)]
    inner = [(-34,54.5),(-39,47.5),(-42,40),(-43.6,30.2),(-30.5,24.5)]
    canopy(m,outer,inner,8.45,9)
    outer = [(-34,19.6),(-36.6,8),(-37.7,-6),(-37.7,-14),(-37.3,-21)]
    inner = [(-32.5,19),(-34.2,8),(-34.4,-6),(-34.1,-12),(-32.6,-21)]
    canopy(m,outer,inner,8.2,8.85)
    if m.detail:
        for x,y in [(-38,10),(-38.6,4),(-39,-2),(-38.9,-8)]:
            m.box(x,y,up(7.95),1.7,4.6,.13,"828c8e",radians(3))
    # Curved market-hall roof. Its loggia opens to the car park.
    outer = [(-37.4,-21),(-37.2,-29.2),(-35.5,-39),(-33.4,-47.5),(-31.7,-53.4)]
    inner = [(-32.6,-21),(-27,-29.2),(-26.7,-38),(-25.6,-47),(-24.6,-51)]
    steps = 6 if m.detail else 3
    ribs = [[(*along(a,b,t/steps),up(8.3+2.15*sin(pi/2*t/steps))) for t in range(steps+1)]
            for a,b in zip(outer,inner)]
    for p,q in zip(ribs,ribs[1:]):
        for t in range(steps):
            sheet = [p[t],q[t],q[t+1],p[t+1]]
            m.quad(*sheet,"98a1a2")
            m.quad(*[(x,y,z-.2) for x,y,z in sheet[::-1]],"7b6756")
    for k,(a,b) in enumerate(zip(outer,outer[1:])):
        w = m.wall(a,b)
        w.box(w.length/2,up(7.85),w.length,.3,.5,STEEL,-.1)
        n = 3
        for i in range(n):
            s = w.length*(i+.5)/n
            w.panel(s,up(4.6),w.length/n-.5,3.2,window("6d5a42") if (i+k)%3 else "6b4938",-1.6)
            w.box(w.length*i/n,up(4.4),.22,.22,3.5,STEEL,-.15)
        if m.detail:
            m.light(*w.xy(w.length/2,.6),up(6),2.2,"ffc37d",True)
    a,b = ribs[-1][0],ribs[-1][-1]
    m.quad((a[0],a[1],up(4)),(b[0],b[1],up(4)),b,a,STUCCO)
    dormer(m)


def canopy(m, outer, inner, low, high):
    for a,b,c,d in zip(outer,outer[1:],inner[1:],inner):
        m.quad((*a,up(low)),(*b,up(low)),(*c,up(high)),(*d,up(high)),"8f9a9c")
        m.quad((*d,up(high-.16)),(*c,up(high-.16)),(*b,up(low-.16)),(*a,up(low-.16)),"6a7071")
        w = m.wall(a,b)
        w.panel(w.length/2,up(low-.24),w.length,.26,"737d80",.02)
        n = max(1,round(w.length/4.4))
        for i in range(n):
            x,y = w.xy(w.length*(i+.5)/n,-.35)
            if m.detail:
                m.column(x,y,up(4.6),.1,low-4.7,STEEL,5,cap=False)
                m.light(x,y,up(6.2),2,"ffc887")


def dormer(m):
    """Raised roof with three branch-filled shutters and a blank fascia."""
    a,b = (-35.5,-38.7),(-33.3,-47.6)
    front = m.wall(a,b)
    size = front.length
    profile = [(.5,12.72),(-1.2,12.5),(-3.1,12.05),(-5,11.35),(-7.2,10.3)]
    for (o,z),(p,y) in zip(profile,profile[1:]):
        q = [front.pt(-.3,up(z),o),front.pt(size+.3,up(z),o),front.pt(size+.3,up(y),p),front.pt(-.3,up(y),p)]
        m.quad(*q,"9ca5a6")
        m.quad(*[(x,y1,h-.18) for x,y1,h in q[::-1]],"858d8e")
    for s in (0,size):
        for (o,z),(p,y) in zip(profile[1:],profile[2:]):
            o,p = min(o,0),min(p,0)
            q = [front.pt(s,up(8.4),o),front.pt(s,up(8.4),p),front.pt(s,up(y-.12),p),front.pt(s,up(z-.12),o)]
            m.quad(*(q if s else q[::-1]),TIMBER)
        q = [front.pt(s,up(8.4),0),front.pt(s,up(8.4),-1.2),front.pt(s,up(12.38),-1.2),front.pt(s,up(12.5),0)]
        m.quad(*(q if s else q[::-1]),TIMBER)
        front.box(s,up(4.4),.34,.34,8.1,STEEL,.05)
    front.panel(size/2,up(8.4),size,4.1,"4d443d",-.02)
    front.box(size/2,up(7.95),size+1.2,.34,.92,metal("b9c0c0"),.42)
    for i in range(3):
        s = size*(i+.5)/3
        front.panel(s,up(9.05),size/3-.45,3.1,"93613d",.07)
        if m.detail:
            for j in range(8):
                front.panel(s,up(9.15+j*.38),size/3-.55,.13,"bd8757" if j%2 else "6b432c",.1)
            front.panel(s,up(9.05),.09,3.1,STEEL,.14)


def garden(m):
    """The public roof plaza within the angle of the office block."""
    z = up(DECK)
    lawn = "6c8449"
    beds = [[(-32,16.5),(-28.4,17.5),(-26,8),(-27,-4),(-30.4,-16),(-33.2,-9),(-33,8)],
            [(-22,3),(-17,3.6),(-13,-3),(-12.4,-11),(-19,-13.2),(-23.6,-7)],
            [(-25.6,-25),(-20,-28.4),(-10,-32),(3,-29.5),(9,-33.8),(22,-34.2),(22,-36.8),(-15,-37),(-17,-46),(-23.8,-46)]]
    for ring in beds:
        m.prism(ring,z,z+.42,ashlar("cdb78e"),lawn)
    # Slatted oval performance canopy.
    a = radians(-20)
    def oval(r,n=28 if m.detail else 14):
        return [(-11.5+12*r*cos(t)*cos(a)-7*r*sin(t)*sin(a),
                 -21+12*r*cos(t)*sin(a)+7*r*sin(t)*cos(a)) for t in [2*pi*i/n for i in range(n)]]
    m.prism(oval(1),up(15.72),up(15.98),"6b6260","7d7774",bottom=True)
    if m.detail:
        for i in range(1,16):
            q = -1+i/8
            half = 7*(1-q*q)**.5*.96
            x,y = -11.5+12*q*cos(a),-21+12*q*sin(a)
            m.box(x,y,up(15.98),.16,2*half,.1,"625b59",a,bottom=False)
    for i in range(6):
        t = pi/6+i*pi/3
        x = -11.5+9.4*cos(t)*cos(a)-5*sin(t)*sin(a)
        y = -21+9.4*cos(t)*sin(a)+5*sin(t)*cos(a)
        m.column(x,y,z,.17,3.3,"6d3330",5,cap=False)
    m.light(-11.5,-21,up(14.9),7,"ffc487")
    for x,y,h,r in [(-14,5.2,15.95,3.2),(-8.7,3,15.7,3.1),(-2,4.9,16.45,3.3),(-10.4,-.9,15.4,2.6),
                    (-9,-6.6,15.65,3),(.7,-2.2,16.05,3.2),(3.6,-7.4,15.7,2.8),(3.7,-12.7,15.95,2.8),
                    (1.2,-15.8,15.55,2.6),(3.4,-20,16.4,3)]:
        parasol(m,x,y,h,r,DECK)
    if m.detail:
        for x,y in [(-5,-1),(-4,-7),(-3,-11),(-37,46),(-35,40),(-32,45),(-34,34),(-29,38),(-29,31)]:
            m.column(x,y,z,.7,.72,"8b6a50",8)
        for x,y in [(-4,-4),(-1,-10),(-33,48),(-37,35)]:
            m.light(x,y,z+2.4,4.2,"ffc27a",True)
    for x,y,h in [(-28.8,5,4.6),(-29.6,.6,4.3),(-29.6,-6.6,3.7),(-18,-2.4,4.8),(-16,-7.4,5.2),
                  (-19.4,-10.4,4.4),(-24.6,-28,4.3),(-20.8,-43.5,4.7),(-22,-39,4.2),
                  (-8,-33.6,4.8),(-5,-35.6,4.2),(5,-34.8,4),(9.6,-35.4,4.2),(19,-35.2,3.7)]:
        m.tree(x,y,z+.35,h,"oak")


def services(m):
    # Stone stair head on Sixth Street.
    stone = ashlar("c7ad82")
    block(m,-26,49,-20.5,54,DECK,18.4,stone,"d9d1bf")
    block(m,-25.4,46,-21,49,DECK,16.1,stone,"d9d1bf")
    # South kitchens and plant are screened from the garden.
    for x0,y0,x1,y1 in [(-15.5,-38,27.4,-38.3),(-15.5,-48.3,-15.2,-38.3),
                        (-15.5,-48.6,-9,-48.3),(-9,-50.6,38.2,-50.3)]:
        a,b = sorted((y0,y1))
        block(m,x0,a,x1,b,DECK,14.85,STUCCO)
    m.quad((-15.2,-48.3,up(DECK)+.05),(27.4,-48.3,up(DECK)+.05),
           (27.4,-38.3,up(DECK)+.05),(-15.2,-38.3,up(DECK)+.05),"e6e3da")
    block(m,27.5,-44,35.4,-38,DECK,14.8,STUCCO,"e3dfd4")
    block(m,35.4,-44,39.2,-36.6,DECK,16,STUCCO,"e3dfd4")
    for x,y,w,d,h in [(-5.7,-44,3.4,7.4,1.95),(11.3,-44,3.4,7.6,1.95),(-12,-44.4,2.4,4.6,1.1),
                      (3,-46,2.8,3.6,1.1),(33,-46.8,4.8,2.2,1.1)]:
        m.box(x,y,up(DECK),w,d,h,metal("a4abab"),bottom=False)
        if m.detail:
            for q in (-.24,.24):
                m.column(x,y+d*q,up(DECK+h),min(w,d)*.3,.16,"566166",8)
    # Later footbridge to the east block. Height and width are estimates.
    span = m.wall((39.4,-33.8),(60.5,-31.6))
    c = span.length/2
    span.box(c,up(11.6),span.length,3.3,.75,"c4beb0")
    for o in (-1.6,1.6):
        span.box(c,up(12.35),span.length,.07,1.05,clear_glass("9fc0c8"),o)
        span.box(c,up(13.4),span.length,.12,.1,STEEL,o)
    # Clustered shade structures over the corner cafe.
    for x,y,h,r in [(-54,43.6,9.1,3.5),(-48.8,43.4,8.7,3.2),(-47.4,51.4,9,3.4),(-42.9,50.2,8.6,2.8)]:
        parasol(m,x,y,h,r,4.6)


def build(m):
    market(m)
    tower(m)
    roof(m)
    garden(m)
    services(m)
