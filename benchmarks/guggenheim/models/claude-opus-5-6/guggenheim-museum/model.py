"""Guggenheim Museum. Local +Y runs uptown, -X faces Fifth Avenue."""
from math import cos, pi, sin, tau
from art import circle, edges, glass, leaf, metal, pavers, rectangle, warm, window

FOOT = [(23.2,6.2), (23.2,-13.2), (19.6,-13.2), (19.5,-24.6), (3.8,-24.6),
        (-3.7,-23.2), (-10.1,-21.7), (-13.6,-19.1), (-15.4,-15.2), (-14.5,-12.7),
        (-15.8,-6), (-14.8,.8), (-11.5,6.7), (-11.6,36.1), (15.4,36.5), (18.5,36.4),
        (18.4,6.2)]
PLACE = dict(name="Solomon R. Guggenheim Museum", at=[-73.95896,40.78298],
             angle=-28.9, group="museum", replace=[FOOT], clear=[FOOT],
             view=[0,5,13,18.6,60,92], detail=90)

SHELL = "f8f1e2"
SOFFIT = "bdb6a8"
ROOF = "bdb9ae"
STONE = "ddd1bc"
JOINT = "c2b59f"
STRIP = "d2c5ae"
FRAME = metal("b9bdb9")
DARK = glass("3e4b50")
SKY = glass("86a0a5")
COPPER = metal("3f4e50")
PANE = window("7f7a68")

ROTUNDA = (3.5,-6)
MONITOR = (-3.5,27.7)
# Bottom radius and height, then top radius and height, of each spiral band.
BANDS = [(15.7,8.2,16.3,11), (16.7,11.9,17.3,14.6),
         (17.7,15.5,18.3,18.2), (18.6,19.2,19.3,24.3)]


def curve(points, steps):
    """Catmull-Rom path through hand-placed control points."""
    p = [points[0], *points, points[-1]]
    out = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        for i in range(steps):
            t = i/steps
            out.append(tuple(.5*(2*v+(w-u)*t+(2*u-5*v+4*w-x)*t*t+(3*v-u-3*w+x)*t**3)
                             for u, v, w, x in zip(a, b, c, d)))
    return out+[points[-1]]


def annulus(m, centre, r1, r2, z1, z2, tint, n, phase=0):
    """One ring of a revolved surface. The tint can vary by segment."""
    a, b = circle(*centre,r1,n,phase), circle(*centre,r2,n,phase)
    for i in range(n):
        j = (i+1)%n
        m.quad((*a[i],z1), (*a[j],z1), (*b[j],z2), (*b[i],z2),
               tint(i) if callable(tint) else tint)


def strip(m, path, low, high, tint):
    for a, b in zip(path, path[1:]):
        m.quad((*a,low), (*b,low), (*b,high), (*a,high), tint)


def rotunda(m):
    n = 108 if m.detail else 36
    for k, (r1,z1,r2,z2) in enumerate(BANDS):
        annulus(m,ROTUNDA,r1,r2,z1,z2,SHELL,n)
        if k == 3:
            break
        r3, z3 = BANDS[k+1][:2]
        inner = r3-1.25
        # Sloping ribbon skylight. A few short runs show the lit ramp at night.
        annulus(m,ROTUNDA,r2,r2-.3,z2,z2,SHELL,n)
        annulus(m,ROTUNDA,r2-.3,inner,z2,z3,
                lambda i: PANE if ((i*36//n)*7+k*5)%17 == 0 else DARK,n)
        annulus(m,ROTUNDA,inner,r3,z3,z3,SOFFIT,n)
    # Coping, inner parapet, gravel roof and the raised skylight kerb.
    annulus(m,ROTUNDA,19.3,18.85,24.3,24.3,SHELL,n)
    annulus(m,ROTUNDA,18.85,18.85,24.3,23.4,SOFFIT,n)
    annulus(m,ROTUNDA,18.85,13.2,23.4,23.4,ROOF,n)
    q = pi/12
    annulus(m,ROTUNDA,14,11.4,23.4,25.1,"a3aba6",12,q)
    annulus(m,ROTUNDA,11.4,11.2,25.1,25.95,SHELL,12,q)
    annulus(m,ROTUNDA,11.2,4.4,25.95,29.2,SKY,12,q)
    annulus(m,ROTUNDA,4.4,4.4,29.2,29.6,FRAME,12,q)
    annulus(m,ROTUNDA,4.4,.45,29.6,30.8,lambda i: warm("a9b5b0") if i%3 == 0 else SKY,12,q)
    m.column(*ROTUNDA,30.75,.5,.18,FRAME,12)
    m.light(*ROTUNDA,30.2,5,"ffdba8")
    def at(r, z, a):
        return (ROTUNDA[0]+r*cos(a), ROTUNDA[1]+r*sin(a), z)
    for i in range(12):
        a = q+tau*i/12
        m.beam(at(11.2,26,a),at(4.4,29.27,a),.15,SHELL,4)
        if m.detail:
            b = a+tau/12
            m.beam(at(4.4,29.65,a),at(.45,30.85,a),.07,FRAME,4)
            m.beam(at(14,23.48,a),at(11.4,25.18,a),.07,FRAME,4)
            for t in (.25,.5,.75):
                r, z = 11.2-6.8*t, 26+3.27*t
                m.beam(at(r,z,a),at(r,z,b),.045,FRAME,4)
            for t in (1/3,2/3):
                u = [x+(y-x)*t for x,y in zip(at(11.2,26,a),at(11.2,26,b))]
                v = [x+(y-x)*t for x,y in zip(at(4.4,29.27,a),at(4.4,29.27,b))]
                m.beam(u,v,.045,FRAME,4)


def base(m):
    steps = 5 if m.detail else 2
    # The long second-floor wall slides behind a taller curved corner.
    front = [(-11.5,27.7)] + curve([(-11.5,9),(-11.7,3.5),(-12.4,-3),(-13.1,-9)],steps)
    m.cap(front+[(6,-9),(6,14),(4.4,27.7)],8.6,ROOF)
    m.cap(front+[(6,-9),(6,14),(4.4,27.7)],3.7,SOFFIT)
    strip(m,front,3.7,9.3,SHELL)
    corner = curve([(-12.4,-7),(-14.5,-11.3),(-15.35,-14.8),(-14.7,-17.9),(-12.7,-20.4),
                    (-9.6,-22.1),(-5.4,-23.3),(-.6,-24.1),(4.4,-24.5),(9.5,-24.5)],steps)
    m.cap(corner+[(9.5,-7)],8.75,ROOF)
    m.cap(corner+[(9.5,-7)],3.7,SOFFIT)
    strip(m,corner,3.7,10,SHELL)
    # Recessed street level. Solid curved walls alternate with dark glazing.
    solid = curve([(-7,9),(-9.2,5),(-11,-2),(-11.9,-9),(-11.6,-15),(-9.4,-18.5)],steps)
    strip(m,solid,-.6,3.7,SHELL)
    shop, entry = [(-9.4,-18.5),(-4,-20.3),(2,-21.4),(9.5,-21.8)], [(-7,20.6),(-7,9)]
    for path in (shop,entry):
        strip(m,path,-.6,3.7,DARK)
        for j,(a,b) in enumerate(zip(path,path[1:])):
            wall = m.wall(a,b)
            count = round(wall.length/1.7)
            step = wall.length/count
            for i in range(count):
                if (i*5+j*3)%7 in (0,3):
                    wall.panel((i+.5)*step,.15,step*.9,2.7,PANE,.05)
                if m.detail:
                    wall.panel(i*step,-.2,.09,3.9,FRAME,.09)
            if m.detail:
                wall.panel(wall.length/2,2.9,wall.length,.09,FRAME,.09)
    for x,y in ((-9.6,18.4),(-9.6,11.2),(-6,-22),(1.5,-23)):
        m.prism([(x+u,y+v) for u,v in ((0,-1.05),(.55,0),(0,1.05),(-.55,0))],-.6,3.7,SHELL,cap=False)
    for x,y in ((-9,14.8),(-9.4,21),(-7,-21.9),(4,-23)):
        m.light(x,y,3.1,5.5,"ffd3a0")
        if m.detail:
            m.cap(circle(x,y,.22,8),3.66,warm("fff0d0"))
    # High gallery on 88th Street, rounded at both street corners.
    r = 1.9
    block = [(19.6,-13)]+[(9,-13)]
    block += [(9+r-r*cos(a),-24.55+r-r*sin(a)) for a in [pi/2*i/6 for i in range(7)]]
    block += [(18.7+.9*sin(a),-23.65-.9*cos(a)) for a in [pi/2*i/3 for i in range(4)]]
    m.sides(block,-.6,block,12,SHELL)
    m.cap(block,11.6,ROOF)
    m.box(21.4,-6.95,-.6,3.6,12.5,19.6,SHELL,top=ROOF,bottom=False)


def planting(m):
    with m.drape():
        m.cap([(-15.9,-26.2),(19.6,-26.2),(19.6,-20),(9,-12),(-5,0),(-5,28),(8,30),(8,38.2),
               (-15.9,38.2),(-15.9,10.6),(-17.7,10.6),(-17.7,6.6),(-15.9,6.6)],.1,pavers("c4bfb5"))
    def bed(ring, seed):
        m.sides(ring,-.6,ring,1.2,SHELL)
        m.cap(ring,1,"5d6d43")
        cx = sum(x for x,_ in ring)/len(ring)
        cy = sum(y for _,y in ring)/len(ring)
        if m.detail:
            for i,(x,y) in enumerate(ring[::2]):
                k = .62
                h = .75+.35*((i*3+seed)%4)/3
                m.ellipsoid(cx+(x-cx)*k,cy+(y-cy)*k,.85,.95,1.05,h,
                            leaf(("5f7d45","728c4f","536f41")[(i+seed)%3]),7,4,i)
    def oval(x, y, w, d):
        return [(x+w*cos(a),y+d*sin(a)) for a in [tau*i/20 for i in range(20)]]
    bed(oval(-12.8,27.5,1.75,6),0)
    bed(oval(-13.6,2,1.4,5.2),1)
    bed([(1,-24.4),(8.6,-24.6),(8.6,-22.9),(1,-22.7)],2)
    # Low rail wall around the sunken corner garden.
    rail = curve([(-13.2,-11),(-14,-15),(-12.5,-19.2),(-9,-21.5),(-4,-22.9),(1,-23.6)],4 if m.detail else 2)
    strip(m,rail,-.6,1.3,SHELL)


def monitor(m):
    n = 64 if m.detail else 24
    annulus(m,MONITOR,5.7,5.7,-.6,3.7,SHELL,n)
    annulus(m,MONITOR,5.7,7.65,3.7,3.7,SOFFIT,n)
    annulus(m,MONITOR,7.65,8,3.7,8.9,SHELL,n)
    annulus(m,MONITOR,8,6.9,8.9,8.8,SOFFIT,n)
    def windows(r, low, high, seed):
        q = pi/24
        annulus(m,MONITOR,r,r,low,high,lambda i: PANE if (i*5+seed)%11 in (0,4) else DARK,24,q)
        if not m.detail:
            return
        for (a,b) in edges(circle(*MONITOR,r,24,q)):
            wall = m.wall(a,b)
            wall.panel(0,low,.09,high-low,FRAME,.05)
            if seed == 3:   # Pendant half circles in the lower windows.
                x, w = wall.length/2, wall.length*.45
                arc = [wall.pt(x+w*cos(pi*k/6),high-.05-.85*sin(pi*k/6),.06) for k in range(7)]
                m.rail(arc,.04,FRAME,3)
    windows(6.9,8.8,10.05,3)
    windows(6.35,10.75,12.75,6)
    # The square terrace floats between two round window bands.
    x, y = -3.3, 27.6
    low, high = rectangle(x,y,14.5,14.5), rectangle(x,y,15.7,15.7)
    m.cap(low,10.0,SOFFIT)
    m.sides(low,10.0,high,11.75,SHELL)
    inside = rectangle(x,y,15.1,15.1)
    m.cap(high,11.75,SHELL,[inside[::-1]])
    m.sides(inside,10.75,inside,11.75,SHELL)
    m.cap(inside,10.75,ROOF)
    # Dark patterned crown.
    annulus(m,MONITOR,6.3,7.4,12.55,12.95,SOFFIT,n)
    annulus(m,MONITOR,7.4,7.7,12.95,14.15,COPPER,n)
    annulus(m,MONITOR,7.7,7.35,14.15,14.15,FRAME,n)
    m.cap(circle(*MONITOR,7.4,n),13.95,ROOF)
    if m.detail:
        for i in range(32):
            def at(r, z, j):
                a = tau*(i+j)/32
                return (MONITOR[0]+r*cos(a),MONITOR[1]+r*sin(a),z)
            for a,b in ((0,.5),(1,.5)):
                m.beam(at(7.43,12.98,a),at(7.74,14.1,b),.035,metal("71807e"),3)
                m.beam(at(7.74,14.1,a),at(7.43,12.98,b),.035,metal("71807e"),3)
    hexagon = circle(-3.85,27.35,4.05,6,pi/6)
    m.prism(hexagon,13.95,15.7,SKY,cap=FRAME,roof=circle(-3.85,27.35,1.4,6,pi/6))
    if m.detail:
        for a,b in zip(hexagon,circle(-3.85,27.35,1.4,6,pi/6)):
            m.beam((*a,14),(*b,15.75),.08,FRAME,4)
    m.prism([(-3.9,18),(-2.2,20.3),(-1.5,24),(-2.9,26.6),(-5,26.6),(-5.9,24.3),(-5.3,20)],
            8.6,15.75,SHELL,cap=ROOF)


def annex(m):
    # Circulation towers and links between the two rounded buildings.
    m.box(1.35,8.2,8.6,5.5,5.6,20.35,SHELL,top=ROOF,bottom=False)
    m.box(19.15,2.35,-.6,8.1,6.1,29.55,SHELL,top=ROOF,bottom=False)
    m.prism([(-1.4,4.6),(3.5,5),(10.8,1.4),(12.9,-1),(15.1,-.7),(15.1,5.4),(8,5.5),
             (8,11),(4,11),(4,5.6),(-1.4,5.4)],23.4,25.4,SHELL,cap=ROOF)
    m.box(4.45,19.4,-.6,7.3,16.8,15.5,SHELL,top=ROOF,bottom=False)
    m.box(-1.2,16.5,8.6,4,11,5.6,SHELL,top=ROOF,bottom=False)
    m.box(6.3,31.8,-.6,3.6,8,2.1,SHELL,top=ROOF,bottom=False)

    ring = [(8.1,5.45),(19,5.45),(19,36.4),(8.1,36.4)]
    top = 41.5
    m.sides(ring,-.6,ring,top,STONE)
    inside = [(8.5,5.85),(18.6,5.85),(18.6,36),(8.5,36)]
    m.cap(ring,top,STONE,[inside[::-1]])
    m.sides(inside,40.4,inside,top,STONE)
    m.cap(inside,40.4,ROOF)
    floor = 4.15
    walls = m.walls(ring)
    for wall in walls:
        n = round(wall.length/3.1)
        bay = wall.length/n
        for k in range(10):
            z = k*floor
            wall.panel(wall.length/2,z+.05,wall.length,.95,STRIP,.05)
            if m.detail:
                for h in (.05,1):
                    wall.panel(wall.length/2,z+h-.04,wall.length,.13,JOINT,.1)
        if m.detail:
            for j in range(n):
                for s in (j*bay+.04,j*bay+.82):
                    wall.panel(s,0,.13,top,JOINT,.12)
    west, north = walls[3], walls[2]
    # Four narrow office ribbons high above the small rotunda.
    for k in range(4):
        z = 24.4+3*k
        west.panel(23.2,z,6.9,.95,DARK,.16)
        for i in range(8):
            s = 20.2+.86*i
            if (i*3+k*5)%8 == 1:
                west.panel(s,z+.08,.75,.79,PANE,.2)
            if m.detail:
                west.panel(s+.43,z,.07,.95,FRAME,.24)
        if m.detail:
            west.box(23.2,z+.95,7,.24,.1,JOINT,.12)
    # Tall gridded studio window at the uptown corner.
    north.panel(8.5,26.5,3.4,11,DARK,.16)
    for j in range(4):
        for i in range(11):
            if (i*7+j*5)%13 == 2:
                north.panel(7.225+.85*j,26.55+i,.75,.9,PANE,.2)
    if m.detail:
        for j in range(5):
            north.panel(6.8+.85*j,26.5,.08,11,FRAME,.24)
        for i in range(12):
            north.panel(8.5,26.46+i,3.4,.08,FRAME,.25)


def build(m):
    base(m)
    rotunda(m)
    monitor(m)
    annex(m)
    planting(m)
