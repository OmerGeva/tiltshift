"""The Lauren, a 1973 brick apartment house at 20th and N Streets NW."""
from math import cos, pi, sin
from zlib import crc32
from art import brick, brass, glass, metal, pavers, warm, water
from details import planter, shrub

PLACE = dict(
    name='The Lauren',
    at=[-77.0446178, 38.9075818],
    angle=0,
    group='building',
    detail=62,
    replace=[[0, 1, 5, 9]],
    view=[0, 0, 12, 18.75, 57, 42],
)

# Survey outline, squared to a common grid. Counterclockwise from the entrance bay.
PLAN = [(-11.2,-12.17),(-11.2,-19.13),(-9.95,-19.13),(-9.95,-25.32),(-3.47,-25.32),
        (-3.47,-24.25),(-.87,-24.25),(-.87,-25.43),(2.75,-25.43),(2.75,-24.16),
        (12.67,-24.16),(12.67,-7.44),(10.65,-7.44),(10.65,4.99),(8.5,4.99),(8.5,27.97),
        (0,27.97),(0,26.58),(-2.66,26.58),(-2.66,25.91),(-11.2,25.91),(-11.2,22.12),
        (-9.95,22.12),(-9.95,15.5),(-11.2,15.5),(-11.2,8.58),(-9.95,8.58),(-9.95,1.62),
        (-11.2,1.62),(-11.2,-5.3),(-9.95,-5.3),(-9.95,-12.17)]
ROOF = 27.73
FLOORS = 10
PITCH = 2.72

red = brick("b27560")
buff = brick("cbab7e")
stone = "d3c4ac"
frame = "35383a"
gravel = "b9a88c"
canvas = "bd3a32"

# Wall number: (centre along the wall, width, number of sashes).
WINDOWS = {
    0: [(3.48,6.2,2)], 28: [(3.46,6.2,2)], 24: [(3.46,6.2,2)], 20: [(1.9,3.05,1)],
    30: [(.95,1.35,1),(5.92,1.35,1)], 26: [(.95,1.35,1),(6.01,1.35,1)],
    22: [(.95,1.35,1),(5.67,1.35,1)],
    3: [(2.3,1.3,1),(4.65,1.3,1)], 7: [(1.81,2.65,1)], 9: [(3.7,1.3,1),(7.3,2.65,1)],
    # Alley and Sunderland Place elevations are inferred from the street sides.
    10: [(2.4,2.65,1),(6.4,1.35,1),(10.3,2.65,1),(14.3,1.35,1)],
    12: [(2.4,2.65,1),(6.2,1.35,1),(10,2.65,1)],
    14: [(2.5,2.65,1),(6.6,1.35,1),(10.7,2.65,1),(14.8,1.35,1),(19.4,2.65,1)],
    15: [(4.25,1.35,1)],
}


def pane(*key):
    r = crc32(repr(key).encode()) % 100
    if r < 9: return warm("8a7a62")
    if r < 14: return warm("71706a")
    return glass(("4d5d66","586971","65757b")[r % 3])


def stack(m, w, i, s, width, count):
    top = FLOORS*PITCH-.42
    w.panel(s,.72,width,top-.72,buff,.05)
    for k in range(FLOORS):
        z = .82+k*PITCH
        if i == 0 and k == 0:
            # The entrance takes the north half of the bay.
            z0, spans = z, [(s+width/4,width/2)]
        else:
            z0, spans = z, [(s+(j-(count-1)/2)*width/count,width/count) for j in range(count)]
        for j,(c,span) in enumerate(spans):
            if m.detail:
                w.panel(c,z0,span-.04,1.58,frame,.09)
            sashes = 1 if span < 1.6 else 2
            for q in range(sashes):
                u = c+(q-(sashes-1)/2)*(span/sashes)
                w.panel(u,z0+.08,span/sashes-.16,1.42,pane(i,round(s,1),k,j,q),.13)
            if m.detail and span/sashes > 1.2:
                w.panel(c-span/4 if sashes > 1 else c,z0+.08,.06,1.42,frame,.17)
                if sashes > 1:
                    w.panel(c+span/4,z0+.08,.06,1.42,frame,.17)
        if m.detail:
            if not (i == 0 and k == 0):
                w.box(s,z-.12,width+.04,.12,.1,stone,.06)
            if k < FLOORS-1:
                w.box(s,z+1.6,width+.04,.12,.1,stone,.06)


def entrance(m):
    y, x0, x1 = -13.9, -11.3, -16.3
    w = m.wall(PLAN[0],PLAN[1])
    s = -12.17-y
    w.panel(s,.02,2.95,2.66,frame,.1)
    for q in (-1,0,1):
        w.panel(s+q*.94,.1,.84,2.3,warm("756b59") if q == 0 else glass("4e5658"),.15)
    n = 8 if m.detail else 5
    arc = [(y-1.75*cos(pi*j/n),2.72+.95*sin(pi*j/n)) for j in range(n+1)]
    # Closed canvas shell with a shallow valance.
    ring = [(y-1.75,2.4)]+arc+[(y+1.75,2.4)]
    for (a,za),(b,zb) in zip(ring,ring[1:]):
        m.quad((x0,a,za),(x1,a,za),(x1,b,zb),(x0,b,zb),canvas)
        m.quad((x0,a,za-.04),(x0,b,zb-.04),(x1,b,zb-.04),(x1,a,za-.04),"8f2e29")
    for a,b in zip(ring,ring[1:]):
        m.tri((x1,y,2.4),(x1,b[0],b[1]),(x1,a[0],a[1]),canvas)
        m.tri((x1+.04,y,2.4),(x1+.04,a[0],a[1]),(x1+.04,b[0],b[1]),"8f2e29")
    for x in ((x1+.12,-13.8) if m.detail else (x1+.12,)):
        for v in (-1.68,1.68):
            m.column(x,y+v,-.3,.055,2.75,brass("c39a4b"),6)
    m.light(-13.2,y,2.2,3.6,"ffc88b")


def roof(m):
    # Pavers on the west terrace, ballast on the east. Both share one level.
    m.cap(PLAN,ROOF-.22,gravel)
    deck = [(-4,-25),(-4,18.2),(-.2,18.2),(-.2,25.6),(-10.8,25.6),(-10.8,22.4),(-9.6,22.4),
            (-9.6,-25)]
    m.cap(deck,ROOF-.13,pavers("c2a88a"))
    for w in m.walls(PLAN):
        w.box(w.length/2,ROOF-.22,w.length+.1,.34,.34,stone,-.1)
    # Brick penthouse, stair, cooling enclosure and lower south rooms.
    z = ROOF-.22
    def block(x0,x1,y0,y1,h,tint=red):
        m.box((x0+x1)/2,(y0+y1)/2,z,x1-x0,y1-y0,h,tint,top=gravel,bottom=False)
        if m.detail:
            for x in (x0,x1):
                m.box(x,(y0+y1)/2,z+h,.24,y1-y0+.24,.16,stone,bottom=False)
            for y in (y0,y1):
                m.box((x0+x1)/2,y,z+h,x1-x0-.24,.24,.16,stone,bottom=False)
    block(-4,3.4,4.3,18,4.9)
    block(-3.8,3.1,-2.8,4.3,4.4)
    block(1.6,3.1,-9.4,-2.8,4.4)
    block(-3.8,1.6,-16.6,-9.4,4.6)
    block(-3.6,-.6,-21.4,-16.6,2.9)
    # An open well holds the fan. Its street side is a pale pierced screen.
    m.box(-3.72,-6.1,z,.2,6.6,2.6,red,bottom=False)
    m.box(-3.72,-6.1,z+2.6,.2,6.6,1.9,"cfc5b2",bottom=False)
    m.box(-1,-6.1,z,3.7,4.2,2.9,metal("8d9290"),bottom=False)
    m.column(-1,-6.1,z+2.9,1.35,.45,"d8d9d5",16 if m.detail else 8,cap="3c4143")
    if m.detail:
        m.column(-1,-6.1,z+3.36,.28,.09,"c7c9c5",8)
        for a in range(5):
            t = 2*pi*a/5
            m.beam((-1,-6.1,z+3.42),(-1+1.2*cos(t),-6.1+1.2*sin(t),z+3.42),.07,"9da19e",4)
        w = m.wall((-3.82,-2.8),(-3.82,-9.4))
        for r in range(4):
            for q in range(14):
                w.panel(.3+q*.46,z+2.75+r*.42,.25,.25,"766e62",.05)
        m.box(.9,15.6,z+4.9,1.2,1.2,.18,glass("9db6c2"),bottom=False)
    # Pool below the enclosure.
    m.box(-7,-5.7,z+.09,4.1,8,.14,"dfdbce",bottom=False)
    m.quad((-8.7,-9.4,z+.27),(-5.3,-9.4,z+.27),(-5.3,-2,z+.27),(-8.7,-2,z+.27),water("3aa3cf"))
    # Mushroom vents run down the ballast roof.
    for x,y in ((1.9,23.2),(4.7,15.5),(7,-2.2),(8.3,-9.7),(2.6,-17.3)):
        m.column(x,y,z,.24,.75,"9fa19c",8)
        m.column(x,y,z+.7,.48,.26,"b4b6b0",8,.3)
    if m.detail:
        for j in range(16):
            m.box(5.7,-16.8+j*2.45,z+.02,.75,1.5,.06,"cdbb9e",bottom=False)
        for y in (13,16.5,-1,2.5):
            m.beam((-4,y,z+2.6),(-6.6,y,z+2.6),.08,"8c7459",4)
        for x in (-4.6,-5.4,-6.3):
            m.beam((x,-1.4,z+2.75),(x,2.9,z+2.75),.06,"8c7459",4)
            m.beam((x,12.6,z+2.75),(x,16.9,z+2.75),.06,"8c7459",4)
        for y in (-1,2.5,13,16.5):
            m.beam((-6.5,y,z),(-6.5,y,z+2.6),.07,"8c7459",4)
        for i,(x,y) in enumerate(((-8.7,-24.2),(-5.2,-24.1),(-8.8,-20.6),(-9.1,-13),(-8.7,4.8),
                                  (-8.8,9.7),(-8.6,18.6),(-9.8,24.4),(-6,24.6),(-1.4,24.4),
                                  (-1.4,20.2),(-4.9,-17.8))):
            planter(m,x,y,z+.1,.55,"a99d8a",("5f8a4a","527d48","74934e")[i%3])
        for x,y in ((-7.2,-22),(-7.4,-15.4),(-7.4,11.4),(-7.6,21.6)):
            m.column(x,y,z+.72,.62,.07,"a2968a",10)
            m.column(x,y,z+.09,.09,.65,"857a6f",6)
    # Terrace rail follows only the west and southwest edges.
    path = [(-3.6,-25.1),(-9.75,-25.1),(-9.75,-18.9),(-11,-18.9),(-11,-12.4),(-9.75,-12.4),
            (-9.75,-5.1),(-11,-5.1),(-11,1.4),(-9.75,1.4),(-9.75,8.8),(-11,8.8),(-11,15.3),
            (-9.75,15.3),(-9.75,22.3),(-11,22.3),(-11,25.7),(-2.9,25.7)]
    if m.detail:
        for a,b in zip(path,path[1:]):
            m.beam((*a,ROOF+.95),(*b,ROOF+.95),.055,"d8cdb9",4)
            m.beam((*a,ROOF+.32),(*b,ROOF+.32),.035,"d8cdb9",4)
            length = abs(a[0]-b[0])+abs(a[1]-b[1])
            n = max(1,round(length/.85))
            for j in range(n):
                p = [u+(v-u)*j/n for u,v in zip(a,b)]
                m.wire((*p,ROOF+.1),(*p,ROOF+.95),.035,"d8cdb9")


def build(m):
    m.prism(PLAN,-1.6,ROOF-.2,red,cap=False)
    walls = m.walls(PLAN)
    for i,rows in WINDOWS.items():
        for s,width,count in rows:
            stack(m,walls[i],i,s,width,count)
    entrance(m)
    roof(m)
    if m.detail:
        for x,y,r in ((-12.1,-17.8,.65),(-11.4,-20.6,.8),(-11.5,-22.6,.7),(-11.4,-24.4,.75),
                      (-8.6,-26.5,.65),(-6.2,-26.5,.7),(-11.3,-10.4,.7),(-11.2,-8.3,.65),
                      (-11.3,-6.5,.7),(-11.3,3.2,.7),(-11.2,5.2,.65),(-11.3,7.1,.7)):
            shrub(m,x,y,-.05,r,"527a48")
