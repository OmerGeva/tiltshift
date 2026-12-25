"""The Octagon: an irregular brick hexagon with a round entrance bay.

The surveyed roof edge gives the plan. Walls sit inside its broad eaves.
"""
from math import acos, atan2, cos, hypot, pi, sin
from art import along, ashlar, brick, edges, glass, shingle, warm
from architecture import pillar, steps
from details import lamp

PLACE = dict(
    name='The Octagon House',
    at=[-77.04143806, 38.89635374],
    angle=-0.86,
    group='landmark',
    order=71,
    detail=62,
    replace=[[-1.33, -0.13, 4, 4]],
    view=[-0.8, -1.2, 6.2, 19.95, 52, 34],
)

red = brick("a45943")
stone = ashlar("c1a887")
slate = shingle("68635d")
# Plain paint keeps the joinery from glowing after dark.
trim = "eee5d2"
tablet = "ddd2bb"
iron = "2f3536"
door = "46332a"
dark = glass("394447")
room = warm("454b4b")

# Roof edge in local metres: west, front, New York Avenue, east, garden, north.
EAVE = [(-10.43,8.83),(-10.43,-1.35),(1.07,-8.90),(10.43,-5.41),(7.76,1.62),(-2.61,8.90)]
BAY = (-4.2,-4.25)
RADIUS = 3.9
OVERHANG = .55
FRONT = atan2(-11.50,-7.55)       # outward from the front, toward the corner
OUT = (cos(FRONT),sin(FRONT))
ALONG = (-OUT[1],OUT[0])          # left to right for a viewer in the street
BELT, EAVES, RIDGE, TOP = 5.62, 12.62, 14.5, 15.72


def inset(ring, d):
    lines = []
    for a,b in edges(ring):
        n = hypot(b[0]-a[0],b[1]-a[1])
        u,v = (b[0]-a[0])/n,(b[1]-a[1])/n
        lines.append((a[0]-v*d,a[1]+u*d,u,v))
    out = []
    for i,(x,y,u,v) in enumerate(lines):
        p,q,r,s = lines[i-1]
        t = ((x-p)*v-(y-q)*u)/(r*v-s*u)
        out.append((p+r*t,q+s*t))
    return out


def outline(d, n):
    """Hexagon and bay joined into one outline, d metres inside the eaves."""
    h = inset(EAVE,d)
    depth = (h[1][0]-BAY[0])*OUT[0]+(h[1][1]-BAY[1])*OUT[1]
    r = RADIUS-d
    t = acos(depth/r)
    arc = [(BAY[0]+r*cos(FRONT-t+2*t*i/n),BAY[1]+r*sin(FRONT-t+2*t*i/n)) for i in range(n+1)]
    return h,arc,h[:2]+arc+h[2:]


def window(m, w, s, z, width, h, lit, rows, sill=True):
    w.panel(s,z-.08,width+.22,h+.17,trim,.07)
    w.panel(s,z,width,h,room if lit else dark,.13)
    if m.detail:
        if sill:
            w.box(s,z-.17,width+.34,.24,.13,trim,.1)
        w.panel(s,z+h*(.5 if rows!=3 else .62)-.035,width,.07,trim,.18)
        for i in (-1,1):
            w.panel(s+i*width/6,z,.04,h,trim,.165)
        for i in range(1,2*rows if rows<3 else 5):
            w.panel(s,z+h*i/(4 if rows==2 else 5 if rows==3 else 2)-.02,width,.04,trim,.165)


def balcony(m, w, s, z):
    """Shallow elliptical ironwork at a drawing-room window."""
    if not m.detail:
        return
    pts = [(s-.86*cos(pi*i/6),.08+.5*sin(pi*i/6)) for i in range(7)]
    for h in (.06,.82):
        m.rail([w.pt(a,z+h,b) for a,b in pts],.028,iron,3)
    for (a,b),(c,d) in zip(pts,pts[1:]):
        for t in (.25,.75):
            u,v = a+(c-a)*t,b+(d-b)*t
            m.beam(w.pt(u,z+.06,v),w.pt(u,z+.82,v),.018,iron,3)
    m.cap([w.xy(a,b) for a,b in pts],z+.04,iron)


def street_bay(m, w, s, lit, entrance=False):
    """One window on each floor, with a stone tablet below the third."""
    if not entrance:
        window(m,w,s,2.62,1.14,2.16,1 in lit,2)
        if m.detail:
            w.panel(s,.72,1.0,.72,dark,.08)
    window(m,w,s,5.92,1.14,2.6,2 in lit,3,False)
    w.panel(s,9.13,1.16,.5,tablet,.08)
    window(m,w,s,10.18,1.14,1.3,3 in lit,1)
    if not entrance:
        balcony(m,w,s,BELT+.13)


def entrance(m, w, s):
    """Two Ionic columns carry the porch, above a broad stone stair."""
    floor,top,deep,wide = 1.82,4.72,1.85,3.0
    w.box(s,-1.4,wide+.3,deep+.55,floor+1.4,stone,deep/2-.28)
    steps(w,s,floor,2.7,2.65,1.95,stone,count=9,out=deep,base=-1.4)
    w.arch(s,floor,1.92,2.8,trim,.09,10 if m.detail else 6)
    w.arch(s,floor,1.36,2.5,room,.15,10 if m.detail else 6)
    w.panel(s,floor,1.36,1.78,door,.2)
    if m.detail:
        w.panel(s,floor,.035,1.78,"261d19",.235)
        for i in (-1,0,1):
            a = pi/2+i*.72
            m.beam(w.pt(s,floor+1.82,.2),w.pt(s+.65*cos(a),floor+1.82+.65*sin(a),.2),.02,trim,3)
    for side in (-1,1):
        u = s+side*(wide/2-.24)
        pillar(m,*w.xy(u,deep-.32),floor,top-floor,.2,trim,trim,n=12)
        w.box(u,floor,.32,.5,top-floor,trim,.0)
        if m.detail:
            # Paired volutes, simplified to short horizontal rolls.
            for q in (-.19,.19):
                m.beam(w.pt(u+q,top-.13,deep-.52),w.pt(u+q,top-.13,deep-.1),.1,trim,7)
            r = s+side*1.32
            for h in (.12,.86):
                m.rail([w.pt(r,floor+h,deep-.05),w.pt(r,floor-1.95+h+.2,deep+2.6)],.03,iron,4)
            for i in range(8):
                v = deep-.05+2.65*i/7
                z = floor-1.75*i/7
                m.beam(w.pt(r,z-.1,v),w.pt(r,z+.86,v),.02,iron,3)
        lamp(m,*w.xy(s+side*1.62,deep+2.55),-.1,2.75,iron)
    w.box(s,top,wide+.04,deep+.5,.42,trim,deep/2-.25)
    w.box(s,top+.42,wide+.48,deep+.72,.2,trim,deep/2-.14)
    w.box(s,top+.62,wide+.3,deep+.6,.07,"6b6963",deep/2-.16)


def garden(m, w):
    """Quiet rear face with the stair lit by special windows on its axis."""
    c = w.length/2
    for k,p in enumerate((-4.7,-2.75,2.75,4.7)):
        window(m,w,c+p,2.62,1.08,1.98,k==3,2)
        window(m,w,c+p,6.32,1.08,1.98,k==1,2)
        window(m,w,c+p,10.18,1.08,1.3,False,1)
    n = 10 if m.detail else 6
    # Broad low-arched garden door with side lights.
    w.panel(c,1.3,2.5,2.75,trim,.08)
    head = [w.pt(c+1.25*cos(pi*i/6),4.04+.42*sin(pi*i/6),.08) for i in range(7)]
    for a,b in zip(head,head[1:]):
        m.tri(w.pt(c,4.04,.08),a,b,trim)
    w.panel(c,1.3,1.12,2.25,door,.15)
    for side in (-1,1):
        w.panel(c+side*.88,1.95,.34,1.6,dark,.14)
        w.panel(c+side*.93,6.12,.46,1.72,dark,.14)
    steps(w,c,1.3,2.3,1.25,1.3,stone,count=5,base=-1.2)
    # Palladian window at the landing.
    w.panel(c,5.98,2.55,2.05,trim,.08)
    w.arch(c,5.98,1.5,3.05,trim,.1,n)
    w.arch(c,6.12,1.1,2.7,room,.15,n)
    w.box(c,5.84,2.8,.26,.14,trim,.1)
    # Lunette on the top floor.
    w.arch(c,10.05,2.5,1.4,trim,.08,n)
    w.arch(c,10.17,2.16,1.11,dark,.14,n)
    if m.detail:
        w.panel(c,6.12,.05,2.65,trim,.19)
        for i in (1,2,3):
            w.panel(c,6.12+.52*i,1.1,.045,trim,.19)
        for side in (-1,1):
            w.panel(c+side*.5,10.17,.1,.94,trim,.18)


def chimney(m, x, y, w, d, angle, bottom):
    m.box(x,y,bottom,w,d,TOP-.32-bottom,red,angle,bottom=False)
    m.box(x,y,TOP-.32,w+.16,d+.16,.18,red,angle)
    m.box(x,y,TOP-.14,w+.04,d+.04,.14,"6d625a",angle)


def build(m):
    n = 20 if m.detail else 12
    h,arc,walls = outline(OVERHANG,n)
    m.prism(walls,-2,1.88,stone,cap=False)
    m.prism(walls,1.88,12.3,red,cap=False)
    west,front,avenue,east,rear,north = m.walls(h)

    # Occupied rooms use the same pattern at both scales.
    for w,rooms in ((west,((),(2,),())),(avenue,((1,),(),(3,)))):
        for k,p in enumerate((.2,.5,.8)):
            street_bay(m,w,w.length*p,rooms[k])
    ends = [(p[0]-front.a[0])*front.cs+(p[1]-front.a[1])*front.sn for p in (arc[0],arc[-1])]
    street_bay(m,front,ends[0]/2+.04,())
    street_bay(m,front,(ends[1]+front.length)/2-.04,(2,))
    r = RADIUS-OVERHANG
    for a,rooms in ((-.93,(1,)),(0,(2,)),(.93,())):
        t = FRONT+a
        x,y = BAY[0]+r*cos(t),BAY[1]+r*sin(t)
        w = m.wall((x+sin(t),y-cos(t)),(x-sin(t),y+cos(t)))
        street_bay(m,w,1,rooms,a==0)
        if a==0:
            entrance(m,w,1)
    garden(m,rear)

    # The belt follows the street sides and stops at the plainer garden fronts.
    street = [h[0],h[1],*arc,h[2],h[3]]
    for a,b in zip(street,street[1:]):
        w = m.wall(a,b)
        w.panel(w.length/2,BELT,w.length,.2,stone,.05)

    # A pale frieze and deep cornice around the entire roof.
    _,_,frieze = outline(OVERHANG-.12,n)
    _,_,cornice = outline(0,n)
    _,_,shelf = outline(.13,n)
    m.prism(frieze,11.98,12.3,trim,cap=False,bottom=True)
    m.prism(shelf,12.3,12.42,trim,cap=False,bottom=True)
    m.prism(cornice,12.42,EAVES,trim,bottom=True)
    if m.detail:
        for w in m.walls(h):
            count = round(w.length/.82)
            for i in range(count):
                s = w.length*(i+.5)/count
                if w.a==front.a and ends[0]-.35<s<ends[1]+.35:
                    continue
                w.box(s,12.13,.2,.32,.17,trim,.27)
        for i in range(12):
            t = FRONT+(i-5.5)*.232
            m.box(BAY[0]+3.62*cos(t),BAY[1]+3.62*sin(t),12.13,.32,.2,.17,trim,t)
        for p,side in ((arc[0],-1),(arc[-1],1)):
            q = [p[k]+OUT[k]*.1+ALONG[k]*side*.1 for k in (0,1)]
            m.beam((*q,.2),(*q,12.05),.055,iron,5)

    # Low hips, set back behind the pale gutter. The bay joins the front slope.
    e,rim,_ = outline(.32,n)
    z = EAVES+.03
    p = (*along(e[5],e[1],.36),RIDGE)
    q = (*along(e[4],e[2],.36),RIDGE)
    a,b,c,d,f,g = [(*v,z) for v in e]
    m.tri(a,b,p,slate)
    m.quad(b,c,q,p,slate)
    m.tri(c,d,q,slate)
    m.tri(d,f,q,slate)
    m.quad(f,g,p,q,slate)
    m.tri(g,a,p,slate)

    def front_height(x, y):
        """Height on the main front slope, from its ridge and lower edge."""
        depth = lambda u,v: (e[1][0]-u)*OUT[0]+(e[1][1]-v)*OUT[1]
        return z+(RIDGE-z)*depth(x,y)/((depth(*p[:2])+depth(*q[:2]))/2)

    x,y = [BAY[k]-OUT[k]*2.7 for k in (0,1)]
    apex = (x,y,front_height(x,y)+.05)
    for u,v in zip(rim,rim[1:]):
        m.tri((*u,z),(*v,z),apex,slate)

    # Inner stacks turn with the two wings. Outer stacks rise from the end walls.
    for side,w in ((-1,west),(1,avenue)):
        x,y = [BAY[k]-OUT[k]*2.15+ALONG[k]*side*2.7 for k in (0,1)]
        chimney(m,x,y,1.65,.85,w.angle+pi/2,12.8)
    chimney(m,*north.xy(north.length*.5,-.28),2.25,.9,north.angle,12.5)
    chimney(m,*east.xy(east.length*.5,-.28),2.05,.9,east.angle,12.5)
    x,y = [BAY[k]-OUT[k]*3.6 for k in (0,1)]
    m.box(x,y,13.0,.85,.85,front_height(x,y)+.3-13,"8c8b84",front.angle,bottom=False)
