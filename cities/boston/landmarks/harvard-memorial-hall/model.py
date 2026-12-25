"""Ware and Van Brunt's Memorial Hall. +X runs along the hall to the theatre."""
from math import sin, cos, pi, radians, sqrt
from art import brick, ashlar, shingle, glass, warm, metal, circle, along, rectangle, edges
from details import lamp

# Tight around our own walls. The nearest neighbour stands 22 m away.
SITE = [(-61.8,-15.2),(-13,-15.2),(-13,-18.4),(17,-18.4),(28,-14.6),(34.2,-5.8),(34.2,5.8),
        (28,14.6),(17,18.4),(-13,18.4),(-16,20.8),(-26.5,28.4),(-32.3,39.4),(-42,35.4),(-54,27.2),
        (-54,15.2),(-61.8,15.2)]
PLACE = dict(name="Memorial Hall & Sanders Theatre", group="civic", order=40,
             at=[-71.11489473,42.37590266], angle=-9.94,
             view=[-9,0,20,18.05,61,34], anchor=[0,0,62], replace=[SITE], clear=[SITE], detail=95)
BRICK = brick("b4583f")
DEEP = brick("9a4736")
DARK = "4b3b3c"
STONE = ashlar("dcc79c")
TRIM = "d9c295"
SLATE = shingle("66727a")
GREY = shingle("98a39f")
BUFF = shingle("cdc39b")
ROSE = shingle("b9604f")
COPPER = metal("7fae9f")
IRON = "3c4346"
DIM = glass("37424f")
STAIN = glass("455c78")
GLOW = warm("a5703f")
ROOF = "7f8380"

HALL = [(0,.1,SLATE),(.1,.15,ROSE),(.15,.21,BUFF),(.21,.27,SLATE),(.27,.52,BUFF),(.52,.56,ROSE),
        (.56,.6,BUFF),(.6,.65,SLATE),(.65,.73,BUFF),(.73,.86,SLATE),(.86,.95,BUFF),(.95,1,ROSE)]
SPIRE = [(0,.1,SLATE),(.1,.17,BUFF),(.17,.35,ROSE),(.35,.4,GREY),(.4,.52,BUFF),(.52,.57,GREY),
         (.57,.68,ROSE),(.68,.73,GREY),(.73,.83,BUFF),(.83,1,GREY)]
MANSARD = [(0,.13,SLATE),(.13,.18,ROSE),(.18,.5,GREY),(.5,.56,SLATE),(.56,.61,GREY),(.61,.88,ROSE),(.88,1,SLATE)]
UPPER = [(0,.12,SLATE),(.12,.2,ROSE),(.2,.32,GREY),(.32,.62,BUFF),(.62,.74,ROSE),(.74,.84,SLATE),(.84,1,BUFF)]
LOWER = [(0,.2,SLATE),(.2,.4,ROSE),(.4,.6,GREY),(.6,.8,ROSE),(.8,1,GREY)]


def slope(m, a, b, c, d, bands):
    """Courses of coloured slate. A-B is the eave and D-C the upper edge."""
    for lo,hi,paint in bands:
        p,q = along(a,d,lo),along(b,c,lo)
        r,s = along(b,c,hi),along(a,d,hi)
        if max(abs(x-y) for x,y in zip(r,s))<.01: m.tri(p,q,r,paint)
        else: m.quad(p,q,r,s,paint)


def lancet(w, s, z, width, h, paint, out):
    """Pointed arch. Two arcs, each struck from the opposite springing."""
    n = 3 if w.model.detail else 1
    spring = z+h-.866*width
    right = [(s-width/2+width*cos(pi*i/3/n),spring+width*sin(pi*i/3/n)) for i in range(n+1)]
    path = [(s-width/2,z),(s+width/2,z)]+right+[(2*s-x,y) for x,y in right[-2::-1]]
    pts = [w.pt(x,y,out) for x,y in path]
    for i in range(1,len(pts)-1): w.model.tri(pts[0],pts[i],pts[i+1],paint)


def light(w, s, z, width, h, pane, lights=1, out=0, band=True):
    """Glazing with a stone frame, mullions and a dark brick hood."""
    m = w.model
    if m.detail:
        if band: lancet(w,s,z,width+.95,h+.7,DARK,out+.04)
        lancet(w,s,z-.12,width+.5,h+.42,TRIM,out+.09)
    lancet(w,s,z,width,h,pane,out+.15)
    if m.detail and lights>1:
        for i in range(1,lights):
            x = s-width/2+width*i/lights
            top = h-.866*width*(.62 if lights==2 else 1)
            w.panel(x,z,.17,top,TRIM,out+.2)
        disc(w,s,z+h-.8*width,width*.2,TRIM,out+.21,8)
        disc(w,s,z+h-.8*width,width*.13,pane,out+.25,8)


def disc(w, s, z, r, paint, out, n=12):
    c = w.pt(s,z,out)
    p = [w.pt(s+r*cos(2*pi*i/n),z+r*sin(2*pi*i/n),out) for i in range(n)]
    for i in range(n): w.model.tri(c,p[i],p[(i+1)%n],paint)


def gable(w, s, z, width, rise, paint, thick=.7, out=0, cope=.24):
    """Masonry gable standing just above the roof behind it."""
    m = w.model
    a,b,c = (w.pt(s+x,y,out) for x,y in ((-width/2,z),(width/2,z),(0,z+rise)))
    d,e,f = (w.pt(s+x,y,out-thick) for x,y in ((-width/2,z),(width/2,z),(0,z+rise)))
    m.tri(a,b,c,paint); m.tri(e,d,f,paint)
    m.quad(b,e,f,c,TRIM); m.quad(d,a,c,f,TRIM)
    if m.detail and cope:
        for p,q in ((a,c),(b,c)): m.beam(p,q,cope,TRIM,4)


def course(w, z, h, paint, out=.14, only=False):
    if w.model.detail or only: w.box(w.length/2,z,w.length+2*out,2*out,h,paint)


def hall(m):
    m.box(-34.2,0,-1,54.2,20.6,14.2,BRICK,top=False,bottom=False)
    for side in (-1,1):
        e = 10.75*side
        ends = [(-61.1,e,12.95),(-6.9,e,12.95),(-6.9,0,25.75),(-61.1,0,25.75)]
        if side>0: ends = [ends[1],ends[0],ends[3],ends[2]]
        slope(m,*ends,HALL)
        # The serrated red course high on the slope, one tooth every 1.6 m.
        n = 32
        if m.detail:
            lift = .05
            for i in range(n):
                x = -60+1.6*i
                def at(u,t): return (u,e*(1-t)+side*lift,12.95+12.8*t+lift)
                pts = [at(x,.735),at(x+1.6,.735),at(x+.8,.83)]
                if side>0: pts = [pts[1],pts[0],pts[2]]
                m.tri(*pts,ROSE)
        w = m.wall((-55.3,-10.3),(-12.4,-10.3)) if side<0 else m.wall((-12.4,10.3),(-55.3,10.3))
        w.box(w.length/2,12.35,w.length,.7,.6,TRIM,.1)
        course(w,11.95,.3,DARK,.09)
        course(w,5.35,.32,TRIM,.12)
        if side<0: course(w,.1,.9,STONE,.16)
        for i in range(9):
            s = w.length*(i+.5)/9
            light(w,s,6.1,2.7,5.5,GLOW if i in ((2,3,6) if side<0 else (1,5)) else STAIN,2)
            if side<0 and m.detail: w.panel(s,1.5,2.9,3.5,DEEP,.04)
        for i in range(1,9):
            s = w.length*i/9
            w.box(s,-1,1,1.7,6.3,BRICK,.2)
            w.box(s,5.3,.96,1.1,5.7,BRICK,.1,STONE)
            if m.detail:
                w.box(s,5.25,1.12,1.8,.32,STONE,.22)
                w.box(s,10.3,1.12,1.25,.85,STONE,.12)
    # West front, with the great window toward the Yard and a gable parapet.
    w = m.wall((-61.3,10.5),(-61.3,-10.5)); c = w.length/2
    gable(w,c,13.1,21.6,13.35,BRICK,.8,.1,.33)
    course(w,.1,.9,STONE,.16); course(w,5.3,.35,TRIM)
    light(w,c,6.6,6.7,11.2,STAIN,4,.12)
    if m.detail:
        for j in (-1,1): w.panel(c+j*.6,19.2,.5,2.2,DIM,.17)
        for j in range(5): light(w,c+(j-2)*1.5,1.6,.95,2.7,DIM,1,0,False)
        m.box(-61.3,0,26.4,.26,.26,1.8,TRIM); m.box(-61.3,0,27.3,.26,1,.25,TRIM)
    # Low gabled porches at the two western corners.
    for side in (-1,1):
        y = side*12.5
        m.box(-58.25,y,-1,6,4.4,8,BRICK,top=False,bottom=False)
        for q in (-1,1):
            e=(-58.25+q*3.2,side*10.3,6.8); f=(-58.25+q*3.2,side*14.7,6.8)
            g=(-58.25,side*14.7,10.6); h=(-58.25,side*10.3,10.6)
            slope(m,*((e,f,g,h) if q*side>0 else (f,e,h,g)),[(0,.3,SLATE),(.3,.55,ROSE),(.55,1,GREY)])
        w = m.wall((-61.25,-14.7),(-55.25,-14.7)) if side<0 else m.wall((-55.25,14.7),(-61.25,14.7))
        gable(w,3,6.9,6.2,4.2,BRICK,.5,.08)
        light(w,3,.4,2.2,4.6,DIM,1,.02)
        course(w,6.3,.3,TRIM)


def pavilion(m, sx, sy):
    x,y,r = 8.3*sx,13.55*sy,4.2
    ring = rectangle(x,y,2*r,2*r)
    m.prism(ring,-1,17,BRICK,cap=False)
    m.box(x,y,16.75,2*r+.7,2*r+.7,.65,DEEP,bottom=True)
    low,top = rectangle(x,y,2*r+.6,2*r+.6),rectangle(x,y,.9,.9)
    for (a,b),(d,c) in zip(edges(low),edges(top)):
        slope(m,(*a,17.4),(*b,17.4),(*c,30.7),(*d,30.7),SPIRE)
    m.box(x,y,30.6,1.15,1.15,.5,COPPER)
    if m.detail:
        for a,b in zip(low,top): m.beam((*a,17.4),(*b,30.7),.09,COPPER,4)
        m.column(x,y,31.1,.07,2,IRON,4)
        m.box(x,y,32.1,1,.09,.09,IRON); m.box(x,y,32.1,.09,1,.09,IRON)
    for i,w in enumerate(m.walls(ring)):
        front = i==(0 if sy<0 else 2)
        outer = i==(1 if sx>0 else 3)
        if not front and not outer: continue
        c = w.length/2
        course(w,11.4,.32,TRIM); course(w,16.1,.3,TRIM,.2)
        for j in range(5):
            light(w,c+(j-2)*1.25,12.9,.72,2.1,GLOW if front and j==(1 if sx>0 else 3) else DIM,1,0,False)
        if m.detail:
            w.box(c,12.55,6.6,.4,.25,TRIM); w.panel(c,14.45,8.2,.28,DARK,.03)
        # A tall brick lucarne on the lower slope of each spire.
        w.box(c,17.4,1.75,1.7,2.7,BRICK,-.45)
        gable(w,c,20.1,2.1,1.7,BRICK,1.9,.42,.12)
        light(w,c,17.9,.75,2.3,DIM,1,.4,False)
        if front or sx<0:
            course(w,.1,.9,STONE,.16); course(w,5.8,.4,TRIM,.17)
            for j in (-1,0,1):
                light(w,c+j*1.25,6.7,.95,3.7-.35*abs(j),GLOW if front and sx*sy<0 and j else DIM)
            for j in (-1,1): light(w,c+j*1.35,1.9,.95,2.3,DIM)


def transept(m):
    m.box(0,0,-1,16,19,21,BRICK,top=False,bottom=False)
    m.box(0,0,-1,8.6,35.2,20.9,BRICK,top=False,bottom=False)
    # The lead valleys sit between the spires, the tower and the hall.
    m.box(0,0,19.5,16.4,19,.4,ROOF,bottom=False)
    for side in (-1,1):
        w = m.wall((-4.1,-17.6),(4.1,-17.6)) if side<0 else m.wall((4.1,17.6),(-4.1,17.6))
        c = 4.1
        for q in (-1,1):
            e=(q*4.6,side*17.4,19.5); f=(q*4.6,side*9,19.5); g=(0,side*9,25.3); h=(0,side*17.4,25.3)
            slope(m,*((f,e,h,g) if q*side>0 else (e,f,g,h)),[(0,.25,GREY),(.25,.8,BUFF),(.8,1,SLATE)])
        gable(w,c,19.5,9,6.5,BRICK,.7,.25,.27)
        # Memorial window over the portal. Six petals and five tall lights.
        lancet(w,c,6.7,7.5,11.7,DARK,.27)
        lancet(w,c,6.7,7.1,11.3,TRIM,.32)
        lancet(w,c,6.9,6.2,10.3,STAIN,.38)
        n = 16 if m.detail else 8
        disc(w,c,13.35,2.72,TRIM,.45,n)
        disc(w,c,13.35,2.45,STAIN,.5,n)
        w.box(c,10.35,6.2,.25,.4,TRIM,.42)
        for j in range(1,5): w.panel(c-3.1+6.2*j/5,6.9,.26,3.5,TRIM,.45)
        if m.detail:
            for k in range(8):
                a = pi*k/4
                p,q = (w.pt(c+r*cos(a),13.35+r*sin(a),.53) for r in (.4,2.5))
                m.beam(p,q,.11,TRIM,4)
                disc(w,c+1.72*cos(a+pi/8),13.35+1.72*sin(a+pi/8),.43,glass("6a83b0"),.56,6)
            disc(w,c,13.35,.5,TRIM,.6,8)
            for z,width in ((19.65,8),(20.55,6.6)): w.panel(c,z,width,.62,STONE,.3)
            disc(w,c,22.35,.85,DARK,.3,12); disc(w,c,22.35,.58,DIM,.35,12)
        # Portal, blank flanking niches and a stone gallery.
        w.box(c,-1,8.2,1.3,6.9,BRICK,.4)
        w.box(c,5.75,8.4,1.6,.85,STONE,.4)
        lancet(w,c,.7,4.3,5.05,TRIM,1.1)
        lancet(w,c,.7,3.2,4.3,DARK,1.16)
        w.panel(c,.7,2.7,2.6,"7c4a32",1.21)
        if m.detail:
            disc(w,c,3.95,.52,GLOW,1.22,8)
            w.panel(c,.7,.09,2.6,DARK,1.25)
            for q in (-1,1):
                lancet(w,c+q*3.1,1,1.35,3.6,TRIM,1.1); lancet(w,c+q*3.1,1.2,.85,2.8,STONE,1.15)
                w.box(c+q*2.3,.4,.45,.5,5.6,STONE,1.25)
                lamp(m,*w.xy(c+q*5.6,5.2),.1,3.8)
            m.light(*w.xy(c,2.3),4.3,7,"ffb869")
        for j in range(4): w.box(c,-.5,9.4-.4*j,4.2-.8*j,.65+.18*j,STONE,2.4-.4*j)
        # Taller cross gable leaning against the tower.
        m.box(0,side*9,19,11,4.6,8.4,BRICK,top=False,bottom=False)
        w = m.wall((-5.5,-11.3),(5.5,-11.3)) if side<0 else m.wall((5.5,11.3),(-5.5,11.3))
        for q in (-1,1):
            e=(q*5.8,side*11.2,27.2); f=(q*5.8,side*6.8,27.2); g=(0,side*6.8,34.4); h=(0,side*11.2,34.4)
            slope(m,*((f,e,h,g) if q*side>0 else (e,f,g,h)),[(0,1,GREY)])
        gable(w,5.5,27.3,11.4,7.5,BRICK,.5,.12,.24)
        course(w,26.9,.45,TRIM,.2)
        light(w,5.5,27.7,1.5,4,DIM,1,.14)


def tower(m):
    r = 6.75
    ring = rectangle(0,0,2*r,2*r)
    m.prism(ring,18,42.4,BRICK,cap=ROOF)
    for w in m.walls(ring):
        c = w.length/2
        for z,h,paint,out in ((32.7,.4,TRIM,.16),(38.7,.3,DARK,.06),(39.7,.35,TRIM,.2),(41,.9,DEEP,.35),(41.9,.5,TRIM,.45)):
            course(w,z,h,paint,out,z>41)
        for j in range(6):
            s = c+(j-2.5)*1.62
            light(w,s,33.7,.95,3.4,DIM,1,.02,False)
            if m.detail:
                p,q,t = w.pt(s-.81,36.6,.2),w.pt(s+.81,36.6,.2),w.pt(s,38.45,.2)
                m.beam(p,t,.11,TRIM,4); m.beam(q,t,.11,TRIM,4)
        if m.detail:
            w.row(17,40.35,.6,.32,DARK,.6,.05)
            for j in (-1,0,1): light(w,c+j*2.7,28.6,.6,1.6,DIM,1,0,False)
    # Corner turrets with stone caps, then the banded mansard.
    n = 8 if m.detail else 4
    for x,y in ring:
        m.column(x,y,30.5,.4,2.3,TRIM,n,1.02,cap=False)
        m.column(x,y,32.8,1.02,11.2,BRICK,n)
        m.column(x,y,44,1.12,.45,TRIM,n)
        m.column(x,y,44.45,.85,3.6,STONE,n,.05)
        if m.detail:
            m.column(x,y,39.7,1.16,.4,TRIM,8)
            k = 1/sqrt(2)*(1 if x>0 else -1); l = 1/sqrt(2)*(1 if y>0 else -1)
            m.beam((x+.6*k,y+.6*l,42),(x+2.5*k,y+2.5*l,42.4),.3,COPPER,5,.12)
    low,top = rectangle(0,0,11.9,11.9),rectangle(0,0,6.6,6.6)
    for (a,b),(d,c) in zip(edges(low),edges(top)):
        slope(m,(*a,42.4),(*b,42.4),(*c,58),(*d,58),MANSARD)
        w = m.wall(a,b); s = w.length/2
        # Slim lucarnes, plus a pale zigzag in the red course.
        w.box(s,47.3,1.35,1.7,3.3,metal("6b4a42"),-1.75)
        gable(w,s,50.6,1.6,1.8,metal("6b4a42"),2,-.88,.08)
        w.panel(s,47.7,.75,2.5,DIM,-.84)
        if m.detail:
            wide = 3.6
            pts = [(s-wide+wide*i/4,.70+.07*(i%2)) for i in range(9)]
            out = lambda t: -2.65*t+.08
            for (u,t),(v,q) in zip(pts,pts[1:]):
                m.quad(w.pt(u,42.4+15.6*t,out(t)),w.pt(v,42.4+15.6*q,out(q)),
                       w.pt(v,42.4+15.6*(q+.04),out(q+.04)),w.pt(u,42.4+15.6*(t+.04),out(t+.04)),GREY)
    m.cap(top,58,ROOF)
    m.box(0,0,57.8,7,7,.35,IRON)
    for a,b in edges(rectangle(0,0,6.7,6.7)):
        m.beam((*a,60),(*b,60),.09,IRON,4)
        if m.detail:
            m.beam((*a,58.7),(*b,58.7),.06,IRON,4)
            for i in range(8):
                p,q = along(a,b,i/8),along(a,b,(i+1)/8)
                m.beam((*p,58.1),(*q,60),.045,IRON,3); m.beam((*q,58.1),(*p,60),.045,IRON,3)
        m.column(*a,58,.17,3,IRON,4)
        m.column(*a,61,.17,3,IRON,4,.03)
    if m.detail:
        # Iron spirelets step up along the four hips.
        for a,b in zip(low,top):
            m.beam((*a,42.4),(*b,58),.16,IRON,4)
            for t in (.14,.32,.5,.68):
                x,y = along(a,b,t)
                m.column(x*1.03,y*1.03,42.4+15.6*t,.17,2.5,metal("7a5048"),4,.03)


def shell(r, front=12):
    """Five sides of a decagon, joined to two short straight walls."""
    k = r/cos(radians(18))
    return [(front,-r),(17,-r)]+[(17+k*cos(radians(a)),k*sin(radians(a))) for a in (-54,-18,18,54)]+[(17,r),(front,r)]


def theatre(m):
    eave,drum,foot,deck = shell(16.35),shell(10.35),shell(10.15),shell(5.4,6.8)
    foot[0],foot[-1] = (6.8,-10.15),(6.8,10.15)
    m.prism(shell(16),-1,13,BRICK,cap=False)
    m.prism(shell(9.9,6.8),16,18.1,COPPER,cap=False)
    m.cap(deck,26.8,"c9cbc4")
    names = 0
    for i,((a,b),(d,c),(e,f),(h,g)) in enumerate(zip(*(edges(p) for p in (eave,drum,foot,deck)))):
        if i==7: continue
        slope(m,(*a,12.8),(*b,12.8),(*c,17.3),(*d,17.3),LOWER)
        slope(m,(*e,18),(*f,18),(*g,26.8),(*h,26.8),UPPER)
        if m.detail:
            m.beam((*b,12.8),(*c,17.3),.1,COPPER,4); m.beam((*f,18),(*g,26.8),.1,COPPER,4)
            m.beam((*h,27.6),(*g,27.6),.05,IRON,3); m.beam((*h,26.9),(*g,26.9),.16,COPPER,4)
            n = max(2,round(sqrt((g[0]-h[0])**2+(g[1]-h[1])**2)/.9))
            for j in range(n):
                x,y = along(h,g,j/n); m.column(x,y,26.9,.045,1.2,IRON,3,.01)
    walls = m.walls(shell(16))[:7]
    for i,w in enumerate(walls):
        c = w.length/2
        w.box(c,12.3,w.length,.6,.6,TRIM,.05)
        course(w,.1,.9,STONE,.16); course(w,6.1,.4,TRIM); course(w,11.6,.35,DARK,.08)
        if m.detail:
            for z in (3.2,8.6): w.panel(c,z,w.length,.22,DARK,.03)
        # Projecting bay, sash windows and an orator's gable left blank.
        w.box(c,-1,3.3,1,14.2,BRICK,.2)
        gable(w,c,13.2,3.9,3.7,BRICK,.7,.72,.18)
        x = 1.35
        for sign in (-1,1):
            p,q = w.pt(c+sign*1.95,13.1,.05),w.pt(c,16.7,.05)
            u,v = w.pt(c+sign*1.95,13.1,-1),w.pt(c,16.4,-5)
            slope(m,*((p,u,v,q) if sign>0 else (u,p,q,v)),[(0,1,ROSE)])
        for floor,z in enumerate((2.3,8)):
            if m.detail: w.panel(c,z-.25,2.05,3.25,TRIM,.76)
            w.panel(c,z,1.45,2.7,GLOW if (i,floor) in ((0,1),(3,1),(4,0),(6,1)) else DIM,.82)
            if m.detail: w.panel(c,z+1.3,1.45,.13,TRIM,.87)
        course2 = 12
        if m.detail:
            disc(w,c,13.7,.75,TRIM,.78,10); disc(w,c,13.7,.5,STONE,.83,10)
            w.box(c,course2,3.4,.3,.55,STONE,.72)
        if w.length>8 and m.detail:
            for sign in (-1,1): w.panel(c+sign*3.3,1.6,1.7,4,DEEP,.04); w.panel(c+sign*3.3,7,1.7,4,DEEP,.04)
    for w in walls[:-1]:
        x,y = w.b
        a = w.angle+(0 if w is walls[0] else radians(18))
        m.box(x,y,-1,1.25,2.6,7.2,BRICK,a,STONE)
        m.box(x,y,6.2,1.15,1.7,5.4,BRICK,a,STONE)
        if m.detail: m.box(x,y,5.9,1.4,2.8,.35,STONE,a)


def kitchens(m):
    """The low service wing built against the north side of the hall."""
    low = [(-51,20.2),(-28.7,20.2),(-28.7,27.6),(-26.9,28),(-32.3,38.8),(-42,34.9),(-50,29.2),(-53.6,26.8),(-51,26)]
    m.box(-33.8,15.3,-1,34.4,9.8,7.8,BRICK,top=ROOF,bottom=False)
    m.prism(low,-1,5.2,BRICK,cap=ROOF)
    m.box(-43.6,14.4,6.8,11.5,2.6,1,"8e938f")
    m.box(-42.2,18.2,6.8,9.5,2.2,1,"8e938f")
    m.box(-38.5,24.6,5.2,8,5,1.4,"858b89")
    m.box(-20,17,6.8,2.6,3.2,1.1,"969a94")
    ring = rectangle(-33.8,15.3,34.4,9.8)
    if m.detail:
        for a,b in list(edges(low))[1:]+[(ring[1],ring[2]),(ring[2],ring[3]),(ring[3],ring[0])]:
            w = m.wall(a,b)
            z = 5.2 if (a in low) else 6.8
            w.box(w.length/2,z-.35,w.length,.45,.7,TRIM)
            w.panel(w.length/2,3.95,w.length,.2,DARK,.03)
            n = int(w.length/4)
            if n: w.row(n,1.4,2,1.3,DIM,.5,.06)


def build(m):
    hall(m)
    kitchens(m)
    theatre(m)
    transept(m)
    for sx in (-1,1):
        for sy in (-1,1): pavilion(m,sx,sy)
    tower(m)
