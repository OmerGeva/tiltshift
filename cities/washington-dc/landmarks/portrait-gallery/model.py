"""The Patent Office: four Doric porticos, corner pavilions and the Kogod canopy."""
from math import pi, cos, sin, hypot
from art import rectangle, warm, glass, ashlar, washed, metal, standing_seam
from details import flag

PLACE = dict(
    name='National Portrait Gallery and Smithsonian American Art Museum',
    at=[-77.02295124, 38.89784893],
    angle=0,
    group='museum',
    order=28,
    detail=62,
    # The building, then the two stair pedestals on the G Street terrace.
    replace=[[-1.46, 1.78, 4, 4], [-18.1, 54.9, 3, 3], [14.75, 54.9, 3, 3]],
    clear=[[0.4, -43.2, 38, 13], [-1.7, 49.6, 38, 15.6], [-67, 3.2, 6, 24], [69.2, 2.7, 17, 25]],
    view=[-0.37, -3.98, 12.39, 17.724, 44, -26],
)

# Surveyed walls without the porticos, counterclockwise from the southwest corner.
PLAN = [(-64.2,-40.65),(-41.1,-40.65),(-41.1,-36.5),(37.75,-36.5),(37.75,-40.7),(60.85,-40.7),
        (60.85,45),(37.6,45),(37.6,41.8),(-40.95,41.8),(-40.95,45.35),(-64.2,45.35)]
SOUTH, EAST, NORTH, WEST = 2, 5, 8, 11
# Wall number: runs of (from, to, windows) either side of a portico.
RUNS = {0:[(0,23.1,5)], 4:[(0,23.1,5)], 6:[(0,23.25,5)], 10:[(0,23.25,5)],
        SOUTH:[(0,23.87,6),(55,78.85,6)], NORTH:[(0,24.07,6),(54.33,78.55,6)],
        EAST:[(0,31.9,8),(54.95,85.7,8)], WEST:[(0,30.6,8),(53.61,86,8)]}
FLOOR, CAPITAL, EAVE = 7.3, 18, 21.4

marble, sandstone = "dcd8cd", "d1b28f"
pale, tan = "eae6dc", "d9bb9d"
granite = "aeb0ab"
copper = standing_seam("7b928b")
lead = metal("8f9c98")
skylight = glass("93a5aa")
dark = [glass(c) for c in ("4d5f68","566a72","465760","607279")]


def pane(i, j, k):
    """About one room in six stays lit, in the same places at every distance."""
    n = (i*37+j*53+k*29+i*j*k*7+k*k*11) % 97
    return warm("6b6f69") if n < 16 else dark[n%4]


def offset(d):
    """The plan moved outwards, with mitred corners."""
    out = []
    for i,(x,y) in enumerate(PLAN):
        (a,b),(c,e) = PLAN[i-1],PLAN[(i+1)%len(PLAN)]
        p,q = hypot(x-a,y-b),hypot(c-x,e-y)
        out.append((x+d*((y-b)/p+(e-y)/q), y-d*((x-a)/p+(c-x)/q)))
    return out


def course(m, z, top, d, tint, south=None):
    """A continuous projecting band around the whole building."""
    ring, n = offset(d), len(PLAN)
    for i in range(n):
        j = (i+1)%n
        a,b,c,e = PLAN[i],PLAN[j],ring[j],ring[i]
        paint = south if south and i == SOUTH else tint
        m.quad((*e,z),(*c,z),(*c,top),(*e,top),paint)
        m.quad((*e,top),(*c,top),(*b,top),(*a,top),paint)
        m.quad((*a,z),(*b,z),(*c,z),(*e,z),paint)


def opening(w, s, z, width, h, paint, trim):
    w.panel(s,z,width,h,paint,.07)
    if w.model.detail:
        w.panel(s,z+h*.49,width,.12,trim,.1)
        w.panel(s,z,.09,h,trim,.1)
        w.box(s,z-.24,width+.4,.3,.24,trim,.12)


def facade(m, w, i):
    trim = tan if i == SOUTH else pale
    for run,(a,b,n) in enumerate(RUNS[i]):
        step = (b-a-1.1)/n
        for k in range(n):
            s = a+.55+step*(k+.5)
            # The middle window of each end pavilion is a broad triple sash.
            width = 2.05 if n == 5 and k == 2 else 1.38
            for j,(z,h) in enumerate([(4.15,2.05),(8.65,3.1),(13.35,3.1)]):
                opening(w,s,z,width,h,pane(i,j,k+run*9),trim if j else pale)
            if i in (0,NORTH,10,WEST):
                w.panel(s,.95,1.2,1.35,dark[k%4],.3)
            if m.detail:
                for u in (s-step*.5,s):
                    w.panel(u,19.3,.8,1.22,trim,.1)
        for k in range(n+1):
            s = a+.55+step*k
            if m.detail:
                w.box(s,FLOOR+.3,1.02,.32,CAPITAL-FLOOR-.75,trim,.14)
                w.box(s,CAPITAL-.45,1.3,.52,.45,trim,.2)
            else:
                w.panel(s,FLOOR+.3,1.02,CAPITAL-FLOOR-.3,trim,.05)


def column(m, x, y, r, paint, trim):
    h = CAPITAL-FLOOR
    if m.detail:
        m.column(x,y,FLOOR,r,h-.85,paint,14,r*.79,cap=False)
        m.column(x,y,CAPITAL-.85,r*.8,.45,trim,14,r*1.2,cap=False)
        m.box(x,y,CAPITAL-.4,r*2.5,r*2.5,.4,trim)
    else:
        m.column(x,y,FLOOR,r,h,paint,6,r*.86,cap=False)


def portico(m, w, a, b, depth, count, rise, back, stone, trim, ground, doors):
    """Doric temple front on a solid base. The gable runs back into the roof."""
    s, width = (a+b)/2, b-a
    wash = washed(trim)
    w.box(s,-1.5,width,depth,FLOOR+1.5,ashlar(marble),depth/2,top=trim)
    w.box(s,FLOOR-.42,width+.4,depth+.2,.36,pale,depth/2+.1)
    # Columns are nearly two metres thick, as at the Parthenon.
    r, gap = .94, (width-2.5)/(count-1)
    for k in range(count):
        for v in [depth-1.25]+([depth-5.2] if depth > 9 else []):
            if m.detail or v == depth-1.25:
                column(m,*w.xy(a+1.25+gap*k,v),r,wash,trim)
    for u in (a+.95,b-.95):
        w.box(u,FLOOR,1.7,1.7,CAPITAL-FLOOR,stone,.85)
    for k in range(1,count-2):
        u = a+1.25+gap*(k+.5)
        main = k == (count-2)//2
        w.panel(u,FLOOR+.05,1.9,4.1,warm("4c4a42") if main else dark[k%4],.08)
        w.panel(u,13.35,1.4,3.1,dark[(k+1)%4],.08)
        if doors is not None:
            w.panel(u,doors,1.75,3.1,warm("4b4840") if main else glass("39423f"),depth+.06)
            if m.detail:
                w.box(u,doors+3.1,2.3,.24,.26,pale,depth+.1)
        elif ground is not None:
            w.panel(u,ground,1.38,2.05,dark[k%4],depth+.06)
    # Entablature, triglyphs and cornice.
    w.box(s,CAPITAL,width,depth,2.7,stone,depth/2)
    if m.detail:
        w.box(s,CAPITAL+1.08,width+.24,depth+.12,.16,trim,depth/2+.06)
        for k in range(2*count-1):
            w.panel(a+1.25+gap*k/2,19.3,.8,1.22,trim,depth+.09)
    w.box(s,20.55,width+1.5,depth+.75,EAVE+.06-20.55,trim,depth/2+.375)
    # Gable. The tympanum sits behind the sloping cornice.
    z, half, front = EAVE+.06, width/2+.75, depth+.75
    m.tri(w.pt(s-half,z,depth),w.pt(s+half,z,depth),w.pt(s,z+rise,depth),stone)
    for e in (-1,1):
        p,q = (w.pt(s+e*half,z,front),w.pt(s,z+rise,front))
        lift = lambda pt,h=.55: (pt[0],pt[1],pt[2]+h)
        eave, ridge = w.pt(s+e*half,z,-back),w.pt(s,z+rise,-back)
        face = [p,q,lift(q),lift(p)]
        roof = [lift(p),lift(q),lift(ridge),lift(eave)]
        side = [p,lift(p),lift(eave),eave]
        soffit = [p,w.pt(s+e*half,z,depth),w.pt(s,z+rise,depth),q]
        for quad,paint in ((face,trim),(roof,copper),(side,trim),(soffit,trim)):
            m.quad(*(quad if e < 0 else quad[::-1]),paint)
    m.tri(w.pt(s+half,z+.55,-back),w.pt(s-half,z+.55,-back),w.pt(s,z+rise+.55,-back),copper)
    m.light(*w.xy(s,depth-2.6),FLOOR+1.2,8,"ffdfac")


def slope(m, x0, y0, x1, y1, a0, b0, a1, b1, top):
    """Shallow copper roof rising from the parapet to a flat or a ridge."""
    ring = [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
    m.prism(ring,EAVE+.12,top,copper,cap=lead,roof=[(a0,b0),(a1,b0),(a1,b1),(a0,b1)])


def monitor(m, x, y, w, d, z, rise, paint):
    """Raised roof light with a low hipped top."""
    m.box(x,y,z-.4,w,d,1.05,lead,top=False,bottom=False)
    inset = min(w,d)/2
    a,b,c,e = [(*p,z+.65) for p in rectangle(x,y,w+.3,d+.3)]
    if w > d:
        p,q = (x-w/2+inset,y,z+.65+rise),(x+w/2-inset,y,z+.65+rise)
        faces = [(a,b,q,p),(c,e,p,q)]; ends = [(b,c,q),(e,a,p)]
    else:
        p,q = (x,y-d/2+inset,z+.65+rise),(x,y+d/2-inset,z+.65+rise)
        faces = [(b,c,q,p),(e,a,p,q)]; ends = [(a,b,p),(c,e,q)]
    for f in faces: m.quad(*f,paint)
    for f in ends: m.tri(*f,paint)
    if m.detail and paint == skylight:
        for f in faces:
            n = round(max(w,d)/3.2)
            for k in range(1,n):
                t = k/n
                lo = tuple(f[0][i]+(f[1][i]-f[0][i])*t for i in range(3))
                hi = tuple(f[3][i]+(f[2][i]-f[3][i])*t for i in range(3))
                m.wire(lo,hi,.06,"e4e8e5")


def roofs(m):
    # East wing has a plain ridge. The west wing carries a long roof light.
    slope(m,-63.5,-39.95,-41.7,44.65,-57.2,-33.6,-49,38.3,24.2)
    slope(m,38.4,-40,60.15,44.3,49.2,-29.2,49.4,33.5,25.1)
    slope(m,-48.8,-35.8,46.5,-18.2,-48.8,-28.8,46.5,-21.2,24.1)
    slope(m,-48.8,21.9,46.5,41.1,-48.8,27.9,46.5,35.5,24.1)
    monitor(m,-53.1,-6.3,6.6,53,24.2,1.35,skylight)
    monitor(m,-53.1,31.6,6.6,12.5,24.2,1.35,skylight)
    for x in (-23.3,20):
        monitor(m,x,-25,30,6.2,24.1,1.25,skylight)
    monitor(m,-1.65,-25,6.4,6.6,24.1,2.4,skylight)
    monitor(m,-1.7,31.7,80,6.2,24.1,1.2,copper)
    if m.detail:
        # Louvred bays interrupt the north roof light, and the west one near G Street.
        for x,w in ((-28.5,10),(-1.7,18),(27,7)):
            m.box(x,31.7,24.3,w,6.8,1.75,metal("8d8f89"))
        m.box(-53.1,22.8,24,6.9,5,1.5,metal("8d8f89"))
        for x in (43.3,55.5):
            for y in (-17.5,24.5):
                m.column(x,y,22.3,1.35,1.5,"dfe2dd",8)
                m.column(x,y,23.8,1.5,.55,"eef0eb",8,.2)


def canopy(m):
    """Three soft vaults of glass on a diagonal steel grid."""
    x0,x1,y0,y1,rim = -44,40,-18,21.72,23.15
    def pt(i,j):
        u,v = i/nx,j/ny
        h = sin(pi*v)*min(1,5*u,5*(1-u))**.7*(3.1+1.7*cos(6*pi*(u-.5))+.8*sin(pi*u)**4)
        return x0+(x1-x0)*u,y0+(y1-y0)*v,rim+h
    nx,ny = (36,16) if m.detail else (18,6)
    paint = glass("8d9fa6")
    for i in range(nx):
        for j in range(ny):
            a,b,c,d = pt(i,j),pt(i+1,j),pt(i+1,j+1),pt(i,j+1)
            if (i+j)%2:
                a,b,c,d = b,c,d,a
            m.quad(a,b,c,d,paint)
            if m.detail:
                m.wire(a,c,.075,"eef0ec")
    # Slim gutter frame, clear of the older roofs around it.
    x,y,w,d = (x0+x1)/2,(y0+y1)/2,x1-x0,y1-y0
    for dx,dy,p,q in ((0,-d/2,w+.9,.9),(0,d/2,w+.9,.9),(-w/2,0,.9,d-.9),(w/2,0,.9,d-.9)):
        m.box(x+dx,y+dy,21.3,p,q,1.98,"dfe1db")
    # Plant well at the west edge.
    m.box(-41.4,4,22.6,7.2,13.2,1.95,"d3d6d0",top=metal("626b6b"))
    if m.detail:
        for y in (.9,7.1):
            m.box(-41.4,y,24.55,4.8,4.7,.6,metal("a4aca9"))


def grounds(m):
    # F Street has a few broad steps. The monumental stair went in 1936.
    for k in range(4):
        m.box(-2.1,-46.9-.33*(4-k),-.4,19,.66*(4-k),.72+.2*k+.4,pale)
    # Seventh Street: a pyramid of steps, a landing, then a steep flight.
    n = 12 if m.detail else 4
    for k in range(n):
        t = 1-k/(n-1)
        e = 71.5+5.7*t
        m.box((69.3+e)/2,2.6,1.6,e-69.3,11.8+11.6*t,1.4+(k+1)*1.95/n,pale)
    for k in range(n):
        run = 2.45*(1-k/n)
        m.box(66.6+run/2,2.65,2,run,10.1,2.95+(k+1)*2.3/n,pale)
    for y,d in ((-5.15,5.45),(10.6,5.75)):
        m.box(68.1,y,1.6,3,d,4.9,ashlar(marble),top=pale)
        m.box(68.1,y,6.5,3.25,d+.25,.35,pale)
    # G Street: a raised terrace between two pedestals.
    m.box(-1.7,47.3,-1.5,36.9,11,4.5,ashlar(granite),top="d4d0c4")
    for k in range(n):
        run = 4.2*(1-k/n)
        m.box(-1.63,52.8+run/2,-.4,28.9,run,1.15+(k+1)*1.8/n+.4,pale)
    for x,d in ((-18.1,4),(14.75,3.9)):
        m.box(x,54.9,-1,d,4.2,4.7,ashlar(granite),top="d4d0c4")
    if m.detail:
        flag(m,-21.5,-50.4,.4,13)


def build(m):
    walls = m.walls(PLAN)
    for i,w in enumerate(walls):
        upper = sandstone if i == SOUTH else marble
        for z,top,paint in ((-1.5,FLOOR,marble),(FLOOR,EAVE,upper)):
            m.quad(w.pt(0,z),w.pt(w.length,z),w.pt(w.length,top),w.pt(0,top),ashlar(paint))
        if i in RUNS:
            facade(m,w,i)
    m.cap(PLAN,EAVE,lead)
    course(m,-1.5,2.75,.22,granite)
    course(m,FLOOR-.1,FLOOR+.3,.24,pale)
    if m.detail:
        course(m,CAPITAL+1.08,CAPITAL+1.24,.16,pale,tan)
    course(m,20.6,EAVE,.85,pale,tan)
    course(m,EAVE,EAVE+.75,.12,pale,tan)
    brown, white = ashlar(sandstone), ashlar(marble)
    portico(m,walls[SOUTH],23.87,55,10.4,8,4.6,9,brown,tan,None,1.35)
    portico(m,walls[EAST],31.91,54.95,5.75,6,3.45,9,white,pale,None,None)
    portico(m,walls[NORTH],24.07,54.33,5.1,8,4.4,7.5,white,pale,None,3.05)
    portico(m,walls[WEST],30.6,53.61,5.3,6,3.45,7.5,white,pale,4.15,None)
    grounds(m)
    roofs(m)
    canopy(m)
