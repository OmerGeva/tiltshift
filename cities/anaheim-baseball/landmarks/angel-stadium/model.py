"""Angel Stadium. A three-tier bowl under a pale canopy ring, open to the outfield.

Survey numbers in this file are metres. Plan positions are local to PLACE.at,
heights are NAVD88 elevations from the USGS returns, converted by z() below.
"""
from math import sin, cos, pi, hypot
from art import along, circle, rectangle, seats, turf, clay, display, metal
from art import standing_seam, lit, warm, washed, pavers, cascade

PLACE=dict(name="Angel Stadium",group="sport",at=[-117.8827517,33.8003314],angle=0,
           order=1,view=[-8,-26,8,17.17,50,-38],detail=120,replace=[])

E=45.0            # drawn ground at the origin, close to the 45.0-45.2 m field
def z(h):return h-E

GREEN="2f6a60"; DARK="1f4744"; STEEL=metal("3c7a70"); TAN="dcbf97"; SAND="c9a67c"
CONC="cfc9ba"; SEAT="58757f"; SEAT2="4d6a76"; ROOF=standing_seam("e9ebe4")
RED="b9323c"; WHITE=washed("fff8e8"); LAMP=lit("fff1cf"); SHADE="33403f"

# Inner canopy edge x,y, outward normal, front of the lower bowl x,y and its height.
STATIONS=[
    (-35.7,98.6,-0.139,0.990,-28.0,73.0,47.5), (-46.2,95.7,-0.402,0.916,-31.1,66.1,47.2),
    (-55.4,89.9,-0.653,0.758,-32.9,63.2,47.0), (-62.6,81.8,-0.821,0.572,-34.1,61.2,47.0),
    (-68.0,72.3,-0.909,0.416,-36.5,57.2,46.9), (-71.9,62.1,-0.953,0.304,-39.2,51.3,46.7),
    (-74.7,51.5,-0.975,0.220,-40.0,43.4,46.4), (-76.8,40.8,-0.986,0.165,-41.3,34.6,46.3),
    (-78.4,30.0,-0.991,0.137,-43.1,24.9,46.4), (-79.9,19.2,-0.991,0.136,-44.6,14.1,46.4),
    (-81.5,8.4,-0.987,0.162,-46.2,2.5,46.4), (-83.5,-2.4,-0.980,0.197,-47.5,-9.3,46.4),
    (-85.6,-13.1,-0.981,0.196,-48.6,-20.1,46.3), (-87.6,-23.8,-0.987,0.159,-50.0,-29.5,46.4),
    (-89.0,-34.7,-0.996,0.086,-51.3,-37.7,46.5), (-89.4,-45.6,-1.000,-0.019,-52.7,-44.5,46.6),
    (-88.4,-56.4,-0.986,-0.166,-53.4,-50.0,46.7), (-85.6,-67.0,-0.932,-0.363,-52.4,-53.7,46.6),
    (-80.4,-76.6,-0.816,-0.578,-51.5,-55.9,46.6), (-73.0,-84.6,-0.641,-0.767,-49.9,-57.4,46.6),
    (-63.9,-90.6,-0.458,-0.889,-47.5,-59.6,46.6), (-53.8,-94.7,-0.293,-0.956,-43.3,-61.5,46.6),
    (-43.2,-97.0,-0.146,-0.989,-38.1,-63.4,46.5), (-32.3,-97.9,-0.007,-1.000,-31.9,-62.4,46.5),
    (-21.4,-97.3,0.111,-0.994,-25.1,-61.2,46.4), (-10.6,-95.6,0.191,-0.982,-17.3,-59.1,46.3),
    (0.1,-93.2,0.233,-0.972,-8.3,-56.6,46.2), (10.7,-90.6,0.239,-0.971,2.2,-54.6,46.2),
    (21.3,-88.2,0.209,-0.978,13.9,-53.0,46.2), (32.1,-86.1,0.168,-0.986,25.9,-52.0,46.3),
    (42.8,-84.4,0.161,-0.987,37.2,-51.8,46.5), (53.6,-82.5,0.189,-0.982,47.3,-51.5,46.7),
    (64.3,-80.1,0.253,-0.967,56.1,-50.0,47.0), (74.7,-76.8,0.356,-0.934,63.5,-48.4,47.4),
    (84.6,-72.2,0.491,-0.871,69.0,-45.3,47.7), (93.6,-66.0,0.645,-0.764,73.0,-42.4,47.9),
    (101.0,-58.1,0.809,-0.588,75.4,-39.8,48.3), (106.1,-48.4,0.942,-0.336,78.2,-36.6,48.8),
    (108.3,-37.8,0.998,-0.058,82.0,-30.0,49.7),
]
FIELD= [(-34.5,60.5), (-39.0,53.0), (-40.3,40.0), (-43.3,24.0), (-45.0,10.6), (-46.9,-2.3),
    (-48.3,-18.0), (-51.0,-36.0), (-53.6,-49.0), (-52.0,-55.5), (-47.5,-59.6), (-39.0,-63.5),
    (-26.0,-61.5), (-6.0,-56.0), (10.0,-53.3), (26.0,-52.0), (49.0,-51.5), (64.0,-48.3),
    (72.0,-43.5), (78.0,-37.0), (71.0,-31.0), (69.5,-18.0), (49.5,35.0), (38.0,48.5), (21.0,59.5),
    (7.0,64.7), (-23.0,64.2)]
GRASS= [(-32.0,55.6), (-34.4,51.1), (-35.7,39.2), (-38.7,23.2), (-42.2,-2.8), (-43.7,-18.7),
    (-46.4,-36.7), (-48.7,-48.6), (-47.9,-52.4), (-47.1,-53.6), (-44.5,-55.8), (-38.9,-58.4),
    (-37.4,-58.5), (-26.8,-56.8), (-6.8,-51.4), (9.2,-48.7), (25.9,-47.3), (48.7,-46.8),
    (62.1,-43.9), (69.1,-39.6), (69.7,-38.6), (69.8,-37.1), (69.4,-36.0), (67.3,-33.9),
    (66.5,-32.3), (64.8,-19.0), (45.6,32.1), (35.0,44.8), (18.9,55.3), (6.2,59.9), (-22.1,59.5),
    (-30.6,56.8)]
# Survey heights over the rock garden on a 4 m grid from (32,88), south then east.
ROCKS=[(50,55.5,58,58.5,54,54,53.4),(51,55,54,56.5,55,55.2,53.6),(51,54,52.6,55,54.6,54.8,53.8),
       (49.6,52.4,51.6,52.8,52.7,53.2,53),(48.6,50.6,49.8,51.6,51.2,52,52.2),
       (47.8,48.9,49.6,50.2,50,50.6,51.4),(47.4,48,48.6,49.4,49.4,50.6,51)]


def L(x,y):
    """Survey frame to the local frame."""
    return x+440,y+296


def pt(i,out):
    x,y,u,v,*_=STATIONS[i]
    return x+u*out,y+v*out


def ring(m,a,za,b,zb,paint,first=0,last=38):
    for i in range(first,last):
        m.quad((*pt(i,a),za),(*pt(i+1,a),za),(*pt(i+1,b),zb),(*pt(i,b),zb),paint)


def slab(m,line,z0,z1,paint,t=.5):
    """A thin upright wall along an open path."""
    for a,b in zip(line,line[1:]):
        w=m.wall(a,b)
        w.box(w.length/2,z0,w.length+t*.6,t,z1-z0,paint)


def field(m):
    hx,hy=-35.6,-43.9
    p=lambda u,v:(hx+u,hy+v)
    with m.drape():
        m.cap(FIELD,.10,clay("a8604a"))
        m.cap(GRASS,.17,turf("5e9a4d"))
        if m.detail:
            # Diagonal mowing bands, clipped to the grass edge.
            for j in range(-13,14,2):
                poly=GRASS
                for off,s in ((j*5.4,1),((j+1)*5.4,-1)):
                    buf=[]
                    for a,b in zip(poly,poly[1:]+poly[:1]):
                        u,v=(a[0]*.8-a[1]*.6-off)*s,(b[0]*.8-b[1]*.6-off)*s
                        if u>=0:buf.append(a)
                        if u*v<0:buf.append(along(a,b,u/(u-v)))
                    poly=buf
                if len(poly)>2:m.cap(poly,.23,turf("6eab59"))
        n=22 if m.detail else 12
        cx,cy=p(13.04,13.04)
        arc=[(cx+28.96*cos(t),cy+28.96*sin(t)) for t in ((-30+i/n*150)*pi/180 for i in range(n+1))]
        m.cap(arc+[p(-1.6,28.4),p(-1.6,-1.6),p(28.4,-1.6)],.30,clay("c98358"))
        c=3.4
        m.cap([p(1.5,1.5),p(26-c,1.5),p(26-c,4),p(26,c+1.5),p(26,26-c),p(26-c,26),
               p(c+1.5,26),p(1.5,26-c)],.36,turf("5e9a4d"))
        m.cap(circle(*p(0,0),4,18),.38,clay("c98358"))
        m.cap(circle(*p(13.04,13.04),2.75,16),.42,clay("c98358"))
        if m.detail:
            for a,b in ((p(1,0),p(98,0)),(p(0,1),p(0,98))):
                w=m.wall(a,b)
                m.quad(w.pt(0,.46,-.08),w.pt(w.length,.46,-.08),w.pt(w.length,.46,.08),
                       w.pt(0,.46,.08),WHITE)
            for u,v in ((27.4,0),(27.4,27.4),(0,27.4)):m.box(*p(u,v),.4,.6,.6,.12,WHITE)
        # Two bullpens, the green beside them and the gate between right field and the bowl.
        m.cap([(-34,61),(-23,64.7),(7,65.2),(21,60),(38,49),(50,35.6),(62,38),(74,60),(56,91),(13,97),(13,78.5),(-31,78.5)],.08,"4f8a52")
        for y in (67,72.5):
            m.cap(rectangle(-10,y+1.8,27,4),.2,turf("66a656"))
            m.cap(rectangle(-20.5,y+1.8,4,4),.26,clay("c98358"))
        m.cap([(71,-31),(69.6,-17),(105,-14.6),(97,-38),(82,-30),(78,-37)],.12,"b9ab93")
        # Padded outfield fence at its 2.4 m height over the drawn ground.
        fence=[(49.5,35),(38,48.5),(21,59.5),(7,64.7),(-23,64.2),(-34.5,60.5)]
        for a,b in zip(fence,fence[1:]):
            m.quad((*a,0),(*b,0),(*b,2.4),(*a,2.4),DARK)
    for x,y in ((65,-43.7),(-35.8,56.8)):
        m.column(x,y,z(44.5),.2,25.2,"f2c230",6)
        if m.detail:m.box(x+(.7 if x<0 else 0),y+(.7 if x>0 else 0),z(51),1.1 if x<0 else .1,
                          1.1 if x>0 else .1,17,"f2c230")


def tier(m,front,back,rows,paint,aisles=True):
    """Stepped seating between two functions of station index giving x,y,z."""
    for i in range(38):
        a,b,c,d=front(i),front(i+1),back(i),back(i+1)
        if not m.detail:
            m.quad(a,b,d,c,paint);continue
        for k in range(rows):
            u,v=k/rows,(k+1)/rows
            h=lambda q,t:(q[0],q[1],t)
            p,q,r,s=along(a,c,u),along(b,d,u),along(b,d,v),along(a,c,v)
            m.quad(p,q,h(q,r[2]),h(p,s[2]),DARK)
            m.quad(h(p,s[2]),h(q,r[2]),r,s,seats(paint))
        if aisles:
            t=.09
            up=lambda q:(q[0],q[1],q[2]+(back(i)[2]-a[2])/rows+.06)
            m.quad(up(a),up(along(a,b,t)),up(along(c,d,t)),up(c),"b5b3a5")


def bowl(m):
    low=lambda i:(*STATIONS[i][4:6],z(STATIONS[i][6]))
    # Lower deck, club deck and upper deck, each at its surveyed slope.
    tier(m,low,lambda i:(*pt(i,-9),z(50.2)),9,SEAT)
    tier(m,lambda i:(*pt(i,-14.5),z(55.8)),lambda i:(*pt(i,-7),z(58.4)),4,SEAT2)
    tier(m,lambda i:(*pt(i,-10),z(63.6)),lambda i:(*pt(i,13),z(77.6)),11,SEAT)
    for i in range(38):
        a,b=low(i),low(i+1)
        red=12<=i<=25
        m.quad((a[0],a[1],z(44)),(b[0],b[1],z(44)),b,a,RED if red else DARK)
    ring(m,-9,z(50.2),-9,z(54.6),SHADE)
    ring(m,-14.5,z(54.6),-14.5,z(56.5),GREEN)
    ring(m,-7,z(58.4),-7,z(62.4),SHADE)
    ring(m,-10,z(62.4),-10,z(64.5),GREEN)
    if m.detail:
        ring(m,-14.5,z(54.6),-9,z(54.6),DARK)
        ring(m,-10,z(62.4),-7,z(62.4),DARK)
        ring(m,-7,z(62.4),13,z(67.9),DARK)
        ring(m,-14.56,z(55.1),-14.56,z(55.9),display("9d3440"))
        ring(m,-1.1,z(69.35),-.1,z(69.4),"b5b3a5")
        for i in range(1,38,2):          # stair openings in the upper deck
            a,b=pt(i,-.4),pt(i,1.7)
            c=along(pt(i,-.4),pt(i+1,-.4),.2);d=along(pt(i,1.7),pt(i+1,1.7),.2)
            m.prism([c,a,b,d],z(69.2),z(71.6),"a9a698",cap=SHADE)
    # Suites and press rooms behind home plate, a fixed handful occupied.
    for i in range(4,34):
        for k in range(2):
            if (i*7+k*4)%9<(5 if 15<=i<=23 else 2):
                a,b=along(pt(i,-7.08),pt(i+1,-7.08),.12+.46*k),along(pt(i,-7.08),pt(i+1,-7.08),.44+.46*k)
                m.quad((*a,z(59.2)),(*b,z(59.2)),(*b,z(61.2)),(*a,z(61.2)),warm("c99a62"))
    # Pale canopy, high at the field edge and falling outward.
    ring(m,0,z(82.75),14.2,z(80.5),ROOF)
    ring(m,0,z(82.1),14.2,z(79.9 if m.detail else 80.5),DARK)
    ring(m,0,z(82.1),0,z(82.75),GREEN)
    if m.detail:ring(m,14.2,z(79.9),14.2,z(80.5),GREEN)
    # Outer frame, open concourses and the upper deck's back wall.
    ring(m,13,z(44),13,z(68),TAN)
    ring(m,13,z(68),13,z(77.6),GREEN)
    for i in range(38):
        for k,(lo,hi) in enumerate(((49.6,53.4),(56,59.6),(62.4,66))):
            a,b=along(pt(i,13.1),pt(i+1,13.1),.07),along(pt(i,13.1),pt(i+1,13.1),.93)
            m.quad((*a,z(lo)),(*b,z(lo)),(*b,z(hi)),(*a,z(hi)),SHADE)
            if (i*5+k*3)%8==0:
                a,b=along(pt(i,13.18),pt(i+1,13.18),.36),along(pt(i,13.18),pt(i+1,13.18),.64)
                m.quad((*a,z(lo+.7)),(*b,z(lo+.7)),(*b,z(hi-.7)),(*a,z(hi-.7)),warm("b98e5c"))
    for i in range(39):
        if m.detail or i%2==0:
            m.beam((*pt(i,13.6),z(44)),(*pt(i,13.6),z(80)),.42,GREEN,4 if m.detail else 3)
        if m.detail:
            m.beam((*pt(i,8),z(74.8)),(*pt(i,1),z(82.1)),.2,GREEN,3)
            m.beam((*pt(i,0),z(82.85)),(*pt(i,14.2),z(80.6)),.14,"a9b7ae",3)
    # Closed ends of the horseshoe.
    for i in (0,38):
        f=lambda o,h:(*pt(i,o),z(h))
        m.quad(f(-10.3,62.4),f(13,67.9),f(13,79.2),f(-10.3,65.2),GREEN)
        m.quad(f(-14.5,54.6),f(-7,54.6),f(-7,59.6),f(-14.5,56.9),GREEN)
        m.quad(f(-9,44),f(13,44),f(13,67.9),f(-9,62.4),TAN)
        m.quad(f(0,82.1),f(14.2,79.9),f(14.2,80.5),f(0,82.75),GREEN)
        s=low(i);m.tri((s[0],s[1],z(44)),(*pt(i,-9),z(50.2)),s,TAN)
        m.tri((s[0],s[1],z(44)),(*pt(i,-9),z(44)),(*pt(i,-9),z(50.2)),TAN)
    # Dugout roofs on both sides of the plate.
    for i,j in ((10,13),(24,27)):
        for k in range(i,j):
            a,b=low(k),low(k+1)
            n=STATIONS[k][2:4]
            q=lambda c,h,o:(c[0]-n[0]*o,c[1]-n[1]*o,z(h))
            m.quad(q(a,47.5,2.4),q(b,47.5,2.4),(b[0],b[1],z(47.6)),(a[0],a[1],z(47.6)),RED)
            m.quad(q(a,44,2.4),q(b,44,2.4),q(b,47.5,2.4),q(a,47.5,2.4),SHADE)


def rack(m,a,b,z0,z1,rows,cols,sill=None):
    """Stadium lamps on a steel frame. The lamp side is right of a to b."""
    w=m.wall(a,b)
    if not m.detail:rows=max(1,rows//3)      # fewer, taller strips stay steady far away
    dz=(z1-z0)/rows
    for r in range(rows):
        h=z0+dz*(r+.22)
        if m.detail:
            for c in range(cols):w.panel(w.length*(c+.5)/cols,h,w.length/cols*.62,dz*.56,LAMP,.3)
        else:w.panel(w.length/2,h,w.length*.98,dz*.4,LAMP,.3)
    for r in range(rows+1) if m.detail else (rows,):
        w.box(w.length/2,z0+dz*r-.12,w.length,.34,.2,STEEL)
    posts=max(3,round(w.length/6)) if m.detail else 3
    for c in range(posts):
        s=w.length*c/(posts-1)
        m.beam(w.pt(s,z0 if sill is None else sill),w.pt(s,z1),.17,STEEL,4 if m.detail else 3)
        if m.detail and sill is not None:m.beam(w.pt(s,sill-.4,-3),w.pt(s,z1-.8),.1,STEEL,3)


def lattice(m,x,y,w,d,z0,z1,n,top=1,angle=0):
    """Square steel tower with crossed bracing."""
    def c(k,t):
        u,v=((-1,-1),(1,-1),(1,1),(-1,1))[k%4]
        f=1+(top-1)*t
        a,b=u*w/2*f,v*d/2*f
        return x+a*cos(angle)-b*sin(angle),y+a*sin(angle)+b*cos(angle),z0+(z1-z0)*t
    for k in range(4):m.beam(c(k,0),c(k,1),.26,STEEL,4 if m.detail else 3)
    for i in range(n) if m.detail else range(0,n,2):
        s=1/n if m.detail else 2/n
        for k in range(4) if m.detail else (0,2):
            m.beam(c(k,i/n),c(k+1,min(1,i/n+s)),.12,STEEL,3)
            if m.detail:
                m.beam(c(k+1,i/n),c(k,i/n+s),.12,STEEL,3)
                m.beam(c(k,i/n+s),c(k+1,i/n+s),.12,STEEL,3)


def screen(m,a,b,z0,z1,split):
    """A video board with plain colour fields and no message."""
    w=m.wall(a,b);h=z1-z0
    w.box(w.length/2,z0,w.length,1.4,h,DARK)
    s=.6;span=w.length-1.2
    for f,c in split:
        w.panel(s+span*f/2,z0+.6,span*f-.25,h-1.2,display(c),.8);s+=span*f
    if m.detail:w.panel(w.length/2,z0+h*.2,span*.42,h*.07,display("d9b27a"),.86)


def lights(m):
    # Four rim racks measured above the canopy's field edge.
    for a,b,cols in (((-74.6,55.8),(-80.9,16),18),((-87.2,-19.8),(-89.8,-41),10),
                     ((-29.3,-94.9),(-9,-98.7),10),((27.8,-88.1),(69.5,-79.9),18)):
        w=m.wall(a,b)
        inward=w.xy(w.length/2,1)
        if hypot(*inward)>hypot(*w.xy(w.length/2,-1)):a,b=b,a
        rack(m,a,b,z(84.6),z(88.6),3,cols,z(82.6))
    # Left-field tower rises to the surveyed high point, 97.8 m elevation.
    lattice(m,11,111,6,5,z(56.8),z(86),7,.8)
    rack(m,(4,108.8),(18,108.8),z(85.6),z(97.6),7,9)
    # Right-field tower.
    lattice(m,103.4,14.8,13,5,z(60.4),z(82),5,1,1.92)
    rack(m,(98.9,22.4),(105,6),z(81.6),z(96.4),8,11)
    for x,y in ((-15,-25),(15,-25),(40,-25),(-10,10),(25,10),(-5,42),(30,38)):
        m.light(x,y,z(50),34,"ffedc8")


def outfield(m):
    # Left field concourse, the curved centre-field deck and its tan outer wall.
    deck=[L(*p) for p in ((-471,-199),(-424,-199.5),(-410,-204),(-384,-206),(-384,-221),(-366,-236),
        (-362,-252),(-350,-251),(-346,-238),(-341,-236),(-342,-228),(-347,-219),(-354,-207),
        (-362,-198),(-374,-190.5),(-384,-187.5),(-398,-189.5),(-471,-190.5))]
    m.prism(deck,z(44),z(53.3),TAN,cap="94979a")
    rim=deck[9:17]
    slab(m,rim,z(53.3),z(54.6),TAN,.5)
    if m.detail:
        for a,b in zip(rim,rim[1:]):
            w=m.wall(a,b)
            w.panel(w.length/2,z(47.6),w.length*.8,2.6,GREEN,.3)
            w.panel(w.length/2,z(52.6),w.length,.5,GREEN,.3)
    # Left-field bleachers.
    for (y0,h0),(y1,h1),n in (((79,48.5),(92,51.6),7),((92,51.6),(97,53.3),3)):
        k=n if m.detail else 1
        for i in range(k):
            a,b=along((y0,h0),(y1,h1),i/k),along((y0,h0),(y1,h1),(i+1)/k)
            if m.detail:
                m.quad((-30,a[0],z(a[1])),(13,a[0],z(a[1])),(13,a[0],z(b[1])),(-30,a[0],z(b[1])),DARK)
                m.quad((-30,a[0],z(b[1])),(13,a[0],z(b[1])),(13,b[0],z(b[1])),(-30,b[0],z(b[1])),seats(SEAT))
            else:m.quad((-30,a[0],z(a[1])),(13,a[0],z(a[1])),(13,b[0],z(b[1])),(-30,b[0],z(b[1])),SEAT)
        if m.detail:
            for x in (-20,-9,2):
                m.quad((x,y0,z(h0+.55)),(x+1.1,y0,z(h0+.55)),(x+1.1,y1,z(h1+.12)),(x,y1,z(h1+.12)),"b5b3a5")
    m.quad((-30,79,z(44)),(13,79,z(44)),(13,79,z(48.5)),(-30,79,z(48.5)),DARK)
    for x in (-30,13):
        m.quad((x,79,z(44)),(x,97,z(44)),(x,97,z(53.3)),(x,79,z(48.5)),TAN)
    # Service block below the left-field board and the long ramps behind it.
    m.box(-28.8,110,z(44),14,9,12.7,TAN,top="cfcbc0")
    m.box(11,110,z(44),62,9,12.7,TAN,top="cfcbc0")
    m.box(11,110,z(56.7),62.4,9.4,.5,GREEN,top="cfcbc0",bottom=False)
    for x0,x1,h0,h1,y in ((-26,16,53.4,50,117.5),(16,42,50,54,117.5)):
        for q in ((x0,y+2.6),(x1,y+2.6)),((x0,y-3),(x0,y+2.6)),((x1,y-3),(x1,y+2.6)):
            t=[(h0 if a[0]==x0 else h1)-1.2 for a in q]
            m.quad((*q[0],z(44)),(*q[1],z(44)),(*q[1],z(t[1])),(*q[0],z(t[0])),SHADE)
        for zz in (0,-1.2):
            m.quad((x0,y-3,z(h0+zz)),(x1,y-3,z(h1+zz)),(x1,y+3,z(h1+zz)),(x0,y+3,z(h0+zz)),CONC)
        for q in (y-3,y+3):
            m.quad((x0,q,z(h0-1.2)),(x1,q,z(h1-1.2)),(x1,q,z(h1+.9)),(x0,q,z(h0+.9)),CONC)
    screen(m,(-14.3,106.8),(22.1,106.8),z(57.2),z(71.2),((.72,"274b63"),(.28,"8d3a43")))
    for x in (-13,-4,13,21):
        m.beam((x,114,z(56.8)),(x,108,z(70.6)),.24,STEEL,4 if m.detail else 3)
        if m.detail:
            m.beam((x,108.2,z(57)),(x,112,z(61.6)),.14,STEEL,3)
            m.beam((x,111,z(63.8)),(x,107.6,z(63.8)),.14,STEEL,3)
    if m.detail:
        for a,b in ((-13,-4),(13,21)):
            m.beam((a,111,z(63.8)),(b,111,z(63.8)),.13,STEEL,3)
            m.beam((a,113.6,z(57.6)),(b,108.6,z(69.4)),.12,STEEL,3)
    # Batter's-eye lawn and the terraced rock garden with its falls.
    A,B,C,D,F=[(*L(x,y),z(h)) for x,y,h in ((-398,-247.5,49),(-389.5,-261.5,50),(-364,-253,54.1),
                                            (-366,-236,54.1),(-384,-220.5,53.9))]
    for a,b,c in ((A,B,C),(A,C,D),(A,D,F)):m.tri(a,b,c,turf("568f49"))
    m.quad((A[0],A[1],z(44)),(B[0],B[1],z(44)),B,A,DARK)
    tones=("d8b793","c79f7c","e3c9a6","b98f70")
    P=[[(32+(4-.32*j)*i+.9*sin(i*5+j*3),88-5.3*j+.9*sin(i*3+j*7),z(h)) for i,h in enumerate(row)] for j,row in enumerate(ROCKS)]
    for j in range(6):
        for i in range(6):
            a,b,c,d=P[j][i],P[j+1][i],P[j+1][i+1],P[j][i+1]
            t=(i*3+j*5)%4
            if (i,j) in ((3,1),(3,2),(3,3),(2,4)):m.quad(a,b,c,d,cascade("9fd0d8"))
            else:m.tri(a,b,c,tones[t]);m.tri(a,c,d,tones[(t+1)%4])
    edge=P[0]+[r[-1] for r in P[1:]]+P[-1][::-1][1:]+[r[0] for r in P[1:-1]][::-1]
    for a,b in zip(edge,edge[1:]+edge[:1]):
        m.quad((a[0],a[1],z(44)),(b[0],b[1],z(44)),b,a,"b08a6c")
    if m.detail:
        for i,(x,y,h,r) in enumerate(((37,85,57,2.6),(43,86,58.5,3),(48,83,55.5,2.4),(38,76,54,2.3),(53,78,55,2.5),
                                      (37,66,51.6,2.2),(43,64,51,2.4),(44,58.5,50,2),(41,55,48.6,2),(36,60,49,2),(49.5,70,53,2.2))):
            m.ellipsoid(x,y,z(h-.7),r*1.25,r,r*.75,tones[i%4],6,3,i*1.3)
        for x,y,h,r in ((30,80,50.5,2.7),(29,74,49.6,2.5),(30,68,48.6,2.2),(27,85,51,2.4)):
            m.ellipsoid(x,y,z(h),r,r,r*.95,leaf_green(x),7,4)
        for i in range(3):
            m.column(19+2.6*i,75,z(46),.11,15,"e9e6da",5,.06)
            m.quad((19+2.6*i,75,z(58.6)),(21.2+2.6*i,75.5,z(58.3)),(21.2+2.6*i,75.5,z(60.1)),
                   (19+2.6*i,75,z(60.6)),(RED,"e9e6da","3f5d80")[i])
    # Two food halls on the deck.
    m.box(74,62.5,z(53.3),13,21,4.3,TAN,-.17,"e8e6de")
    m.box(88.5,64,z(53.3),6,15,3.6,TAN,-.3,"d8d5ca")
    if m.detail:
        w=m.wall(*[rectangle(74,62.5,13.1,21.1,-.17)[k] for k in (3,0)])
        w.row(5,z(54),2.4,2.6,lambda i:warm("c99a62") if i%2 else SHADE,1)


def leaf_green(x):
    return ("4c7d46","5b8b4b")[int(x)%2]


def right_field(m):
    # Bleachers climb from the high wall to the foot of the board.
    f0,f1=(69.4,-17),(50.2,35.5)
    b0,b1=(105.5,-14.5),(89,44)
    n=9
    m.quad((*f0,z(44)),(*f1,z(44)),(*f1,z(51)),(*f0,z(51)),GREEN)
    w=m.wall(f1,f0)
    for q in ((.3,"9d3440"),(.76,"274b63")):
        w.panel(w.length*q[0],z(49.4),w.length*.38,1.2,display(q[1]),.15)
    for (u,h0),(v,h1),rows,c in (((0,51),(.46,54.4),8,SEAT2),((.5,55.2),(1,60.2),8,SEAT)):
        p=lambda t,s:along(along(f0,b0,t),along(f1,b1,t),s)
        k=rows if m.detail else 1
        for i in range(k):
            t0,t1=u+(v-u)*i/k,u+(v-u)*(i+1)/k
            g0,g1=h0+(h1-h0)*i/k,h0+(h1-h0)*(i+1)/k
            if m.detail:
                m.quad((*p(t0,0),z(g0)),(*p(t0,1),z(g0)),(*p(t0,1),z(g1)),(*p(t0,0),z(g1)),DARK)
                m.quad((*p(t0,0),z(g1)),(*p(t0,1),z(g1)),(*p(t1,1),z(g1)),(*p(t1,0),z(g1)),seats(c))
            else:m.quad((*p(t0,0),z(g0)),(*p(t0,1),z(g0)),(*p(t1,1),z(g1)),(*p(t1,0),z(g1)),c)
        if m.detail:
            for s in (.19,.39,.59,.79):
                m.quad((*p(u,s),z(h0+.6)),(*p(u,s+.02),z(h0+.6)),(*p(v,s+.02),z(h1+.12)),(*p(v,s),z(h1+.12)),"b5b3a5")
        for s in (0,1):
            m.quad((*p(u,s),z(44)),(*p(v,s),z(44)),(*p(v,s),z(h1)),(*p(u,s),z(h0)),TAN)
    p=lambda t,s:along(along(f0,b0,t),along(f1,b1,t),s)
    m.quad((*p(.46,0),z(54.4)),(*p(.46,1),z(54.4)),(*p(.5,1),z(54.4)),(*p(.5,0),z(54.4)),CONC)
    m.quad((*p(.5,0),z(54.4)),(*p(.5,1),z(54.4)),(*p(.5,1),z(55.2)),(*p(.5,0),z(55.2)),GREEN)
    # Concourse and ramp block behind them.
    body=[L(*q) for q in ((-351,-251),(-334.5,-311),(-344,-314),(-343,-333),(-316,-333),(-313,-310),
                          (-318,-285),(-323,-262),(-330,-238),(-346,-238))]
    m.prism(body,z(44),z(60.3),TAN,cap=CONC)
    for i in (4,5,6,7,8):
        w=m.wall(body[i],body[i+1])
        for k,h in enumerate((48.6,52.6,56.6)):
            w.panel(w.length/2,z(h),w.length*.94,2.3,SHADE,.12)
            if (i+k)%3==0:w.panel(w.length*.4,z(h+.3),2.6,1.7,warm("b98e5c"),.2)
        w.box(w.length/2,z(60.3),w.length,.5,1.5,GREEN)
    # The wide board and the open steel box that carries it.
    a,b=L(-350.2,-252),L(-333.2,-311)
    screen(m,a,b,z(64),z(78.4),((.22,"8d3a43"),(.56,"274b63"),(.22,"3e6d6a")))
    front=m.wall(a,b)
    k=6 if m.detail else 3
    for i in range(k+1):
        s=front.length*i/k
        m.beam(front.pt(s,z(60.3),-1.1),front.pt(s,z(78.4),-1.1),.32,STEEL,4 if m.detail else 3)
        m.beam(front.pt(s,z(60.3),-14.5),front.pt(s,z(78.2),-14.5),.32,STEEL,4 if m.detail else 3)
        m.beam(front.pt(s,z(78),-1.1),front.pt(s,z(78),-14.5),.28,STEEL,3)
        if m.detail:
            m.beam(front.pt(s,z(69),-1.1),front.pt(s,z(69),-14.5),.2,STEEL,3)
            m.beam(front.pt(s,z(61),-14.5),front.pt(s,z(77.6),-1.1),.16,STEEL,3)
            if i<k:
                e=front.length*(i+1)/k
                m.beam(front.pt(s,z(60.8 if i%2 else 77.8),-14.5),front.pt(e,z(77.8 if i%2 else 60.8),-14.5),.16,STEEL,3)
    for d in (-1.1,-7.8,-14.5):
        m.beam(front.pt(0,z(78),d),front.pt(front.length,z(78),d),.32,STEEL,4)
        if m.detail:m.beam(front.pt(0,z(69),d),front.pt(front.length,z(69),d),.2,STEEL,3)


def entry(m):
    # Curved tan wall, tapering to free-standing wings on both sides of the plaza.
    path=[L(*q) for q in ((-588.6,-371),(-574,-375),(-562,-379.6),(-552,-387.5),(-535.7,-400),(-524,-411),
                          (-515.7,-423),(-511.4,-429.3),(-506.4,-441.4),(-502,-454))]
    roof=path[2:8]+[L(*q) for q in ((-503,-410),(-512,-399),(-530,-382),(-543,-371.5))]
    m.prism(roof,z(44),z(65.7),TAN,cap="d6cdb9")
    for i,(a,b) in enumerate(zip(path,path[1:])):
        w=m.wall(a,b)
        w.box(w.length/2,z(44),w.length+.5,2.2,24,TAN)
        if i in (0,1,7,8):
            # Gate openings through the wings.
            for s in (.3,.7):
                for o in (1.16,-1.16):w.panel(w.length*s,z(47.4),w.length*.24,5,SHADE,o)
        elif i in (2,3,5,6):
            for s in (.27,.73) if w.length>12 else (.5,):
                w.panel(w.length*s,z(53),5.2,9.6,RED,1.18)       # blank banner fields
                w.panel(w.length*s,z(47.4),5.2,3.4,SHADE,1.18)
                if m.detail:w.panel(w.length*s,z(52.2),5.2,.5,"e4d9c4",1.22)
        else:
            g=w.length*.34
            w.panel(g,z(47),9.5,11.4,SHADE,1.18)
            w.panel(g,z(47.2),6,3.2,warm("d0a266"),1.26)
            if m.detail:
                for s in (-3.1,0,3.1):w.box(g+s,z(47),.5,.5,11.4,SAND,1.4)
    # Slatted canopy, its green arc fascia and plain slanting timber-coloured struts.
    arc=[L(*q) for q in ((-553,-387.5),(-551.5,-397),(-547,-405.7),(-540,-413),(-531.4,-418),(-521,-419),(-516.5,-421.5))]
    back=[along(path[3],path[6],i/6) for i in range(7)]
    fine=[along(arc[i],arc[i+1],k/2) for i in range(6) for k in (0,1)]+[arc[-1]]
    inner=[along(back[i],back[i+1],k/2) for i in range(6) for k in (0,1)]+[back[-1]]
    for a,b in zip(arc,arc[1:]):
        m.quad((*a,z(65)),(*b,z(65)),(*b,z(67.8)),(*a,z(67.8)),GREEN)
    for i in range(1,12) if m.detail else (2,4,6,8,10):
        m.beam((*fine[i],z(66.4)),(*inner[i],z(66.4)),.3,GREEN,4 if m.detail else 3)
    if m.detail:
        mid=[along(a,b,.45) for a,b in zip(fine,inner)]
        m.rail([(*q,z(66.7)) for q in mid[1:-1]],.2,GREEN,3)
    for base,tops in ((3.6,(1.2,2,2.9)),(5.5,(3.4,4.3,5.1))):
        i=2 if base<5 else 4
        foot=along(inner[2*i],fine[2*i],.2)
        for t in tops:
            k=int(t)
            m.beam((*foot,z(52.6)),(*along(arc[k],arc[min(6,k+1)],t-k),z(65.4)),.3,"c99250",6 if m.detail else 4,.62)
        m.column(*foot,z(45),.7,7.6,"e8dfcc",8)
    m.box(*L(-538.6,-388),z(65.7),7,11,5.4,TAN,.6,"d6cdb9")
    # Twin red cap pavilions, plain, with their brims and posts at survey size.
    for (x,y),turn in ((L(-579.6,-405.4),-pi/2),(L(-537.6,-446.4),pi)):
        n=20 if m.detail else 12
        m.dome(x,y,z(53.6),9.4,8.8,RED,n,5 if m.detail else 3)
        q=lambda u,v:(x+u*cos(turn)-v*sin(turn),y+u*sin(turn)+v*cos(turn))
        brim=[q(0,-8.6),q(11,-8.4),q(14.6,-6.6),q(16,-3),q(16,3),q(14.6,6.6),q(11,8.4),q(0,8.6)]
        m.prism(brim,z(53.2),z(53.6),RED,bottom=True)
        m.cap(circle(x,y,9.3,n),z(53.3),"8f2a35")
        for k in range(6):
            m.column(x+7.4*cos(k*pi/3),y+7.4*sin(k*pi/3),z(45),.5,8.4,"d9c6a2",6 if m.detail else 3,cap=False)
        if m.detail:
            m.dome(x,y,z(62.3),.7,.35,RED,8,2)
            for k in range(6):
                t=k*pi/3
                m.rail([(x+9.44*cos(t)*cos(e*pi/10),y+9.44*sin(t)*cos(e*pi/10),z(53.6)+8.85*sin(e*pi/10)) for e in range(6)],.09,"cf5a60",3)
        m.light(x,y,z(51),13,"ffb878")
    # Brick infield motif in the green plaza, with no emblem.
    with m.drape():
        curb=[L(*q) for q in ((-587,-373),(-562,-382),(-536,-402.5),(-514,-429),(-504,-453),(-528,-462),
                               (-560,-461),(-586,-449),(-599,-424),(-597,-392))]
        # Round the kerb corners, keeping the wall side straight.
        curb=curb[:5]+[along(a,b,t) for a,b in zip(curb[4:],curb[5:]+curb[:1]) for t in (.25,.75)]
        m.cap(curb,.1,pavers("a9b9a2"))
        c=L(-568,-434)
        arcs=[(c[0]+34*cos(t),c[1]+34*sin(t)) for t in (i*pi/16 for i in range(9))]
        m.cap([c]+arcs,.17,pavers("cf9478"))
        m.cap([(c[0]+2.5+s*17,c[1]+2.5+t*17) for s,t in ((0,0),(1,0),(1,1),(0,1))],.24,pavers("b9c4ab"))
        m.cap(circle(*c,4,14),.3,pavers("cf9478"))
    for q in ((-588.6,-387.4),(-577,-385.4),(-565.7,-388.6),(-522,-432.9),(-518.3,-444.6),(-518.9,-455.7)):
        m.tree(*L(*q),z(47.2),19,"washingtonia palm")


def edges_outside(m):
    # Four banded ramp towers set against the bowl.
    for a,b,out in ((3,8,22.5),(12,16,22.5),(21,26,22.5),(31,34,28)):
        outer=[pt(i,out) for i in range(a,b+1)];inside=[pt(i,13.2) for i in range(a,b+1)]
        block=outer+inside[::-1]
        if sum(p[0]*q[1]-q[0]*p[1] for p,q in zip(block,block[1:]+block[:1]))<0:block.reverse()
        m.prism(block,z(44),z(65),TAN,cap="bdb6a4")
        line=[inside[0]]+outer+[inside[-1]]
        side=.14 if sum(p[0]*q[1]-q[0]*p[1] for p,q in zip(line,line[1:]+line[:1]))<0 else -.14
        for i,(p,q) in enumerate(zip(line,line[1:])):
            for k,h in enumerate((49.6,54.4,59.2)):
                r=lambda s,o=side:(p[0]+(q[0]-p[0])*s+(p[1]-q[1])/hypot(p[0]-q[0],p[1]-q[1])*o,
                                  p[1]+(q[1]-p[1])*s+(q[0]-p[0])/hypot(p[0]-q[0],p[1]-q[1])*o)
                # Alternate slopes read as the switchback ramps inside.
                d=1.1*(1 if k%2 else -1) if 0<i<len(line)-2 else 0
                u,v=r(.03),r(.97)
                m.quad((*u,z(h-d/2)),(*v,z(h+d/2)),(*v,z(h+2.4+d/2)),(*u,z(h+2.4-d/2)),SHADE)
            if m.detail:
                m.beam((*p,z(44)),(*p,z(65.1)),.4,GREEN,4)
    # Round stair drums and white leaf-shaped gate canopies.
    for x,y,r in ((-97.5,12,8.4),(22.5,-105,8.2)):
        m.column(x,y,z(44),r,17,TAN,18 if m.detail else 8,cap="e9e6dc")
        for h in (50,55.4):m.column(x,y,z(h),r+.12,2.2,SHADE,18 if m.detail else 8,cap=False)
    for (x,y),t in ((L(-556.6,-316),1.26),(L(-447.5,-420),.4)):
        n=6 if m.detail else 4
        top=[(-20+40*i/n,-5.6*sin(pi*i/n)) for i in range(n+1)]
        leafs=top+[(u,-v) for u,v in top[1:-1][::-1]]
        poly=[(x+u*cos(t)-v*sin(t),y+u*sin(t)+v*cos(t)) for u,v in leafs]
        m.prism(poly,z(53.6),z(54.4),"f1f0ea",bottom=True)
        for u in (-12,0,12):
            m.column(x+u*cos(t),y+u*sin(t),z(45),.35,8.6,GREEN,6 if m.detail else 4,cap=False)
    # Attached club office building at the first-base corner.
    office=[L(*q) for q in ((-310,-401),(-284.3,-371.4),(-286,-353),(-310,-348.6),(-328.6,-368.6),(-331.4,-384),(-328,-398.6))]
    m.prism(office,z(44),z(59.6),TAN,cap="dad6cb")
    for i,(a,b) in enumerate(zip(office,office[1:]+office[:1])):
        w=m.wall(a,b)
        n=max(2,round(w.length/4))
        for k,h in enumerate((48.4,52.4,56)):
            if not m.detail:w.panel(w.length/2,z(h),w.length*.86,1.9,SHADE,.1)
            for j in range(n):
                on=(i*5+j*3+k*7)%8==0
                if m.detail or on:w.panel(w.length*(j+.5)/n,z(h),w.length/n*.68,1.9,warm("c2966a") if on else SHADE,.16)
        w.box(w.length/2,z(59.6),w.length,.4,.7,GREEN)
    for x,y,s in ((128,-77,7),(138,-68,5),(130,-90,5)):
        m.box(x,y,z(59.6),s,s*.7,1.9,"b9bcb7",.7,bottom=False)


def build(m):
    field(m)
    bowl(m)
    outfield(m)
    right_field(m)
    lights(m)
    entry(m)
    edges_outside(m)
