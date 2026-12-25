"""Glass office block at 19th and M, with its folded front and roof lounge."""
from math import hypot
from art import edges, rectangle, glass, warm, metal, lit
from details import shrub

PLACE = dict(
    name='1200 19th Street',
    at=[-77.0438665, 38.9061169],
    angle=0,
    group='building',
    detail=60,
    replace=[[0, 0, 4, 4]],
    view=[2, -4, 19, 18.2, 58, -38],
)

# Survey roof outline. It follows the sunscreen, outside the glass.
ROOF = [(-20.2,-37.4),(20.5,-37.3),(20.4,-9.9),(19.5,-2.4),(20.4,7.6),
        (20.3,37.2),(12.4,37.1),(9.4,37.4),(-20.4,37.4),(-20.3,-17)]
BAYS = [13,9,2,3,10,3,1,10,18,7]
SHOPS = 5.0
TOP = 40.4
# Floors two to ten, then the taller, set-back eleventh.
FLOORS = [5.0,8.4]+[11.9+3.5*i for i in range(7)]
CROWN = 36.4

panes = [glass(c) for c in ("6d94a8","769db0","648a9f","7fa5b5")]
room = [warm("668ca4"),warm("7295a8")]
fritted = "93abb5"
silver = "a5b0b5"
frame = "84959e"
dark = metal("59646b")
stone = "d3cfc4"
sedum = "707850"


def inset(ring, d):
    """Move every side inward by d and intersect neighboring sides."""
    lines = []
    for (x,y),(u,v) in edges(ring):
        l = hypot(u-x,v-y)
        a,b = (v-y)/l,(x-u)/l
        lines.append((a,b,a*x+b*y-d))
    out = []
    for (a,b,c),(p,q,r) in zip(lines[-1:]+lines[:-1],lines):
        k = a*q-b*p
        out.append(((c*q-b*r)/k,(a*r-c*p)/k))
    return out


def ring(m, outer, inner, z, top, paint, under=True):
    """A flat band between two matching outlines."""
    m.sides(outer,z,outer,top,paint)
    m.sides(inner[::-1],z,inner[::-1],top,paint)
    for (a,b),(c,d) in zip(edges(outer),edges(inner)):
        m.quad((*a,top),(*b,top),(*d,top),(*c,top),paint)
        if under:
            m.quad((*c,z),(*d,z),(*b,z),(*a,z),paint)


def occupied(side, floor, bay):
    """Scattered rooms, two bays wide, the same at both scales."""
    k = (side*37+floor*61+(bay//2)*97+floor*(bay//2)*29) % 101
    return k < 13


def glazing(m, w, side, floor, z, h, n, out=0):
    """Panes share edges, so no second sheet lies behind them."""
    step = w.length/n
    def shade(j):
        return panes[(j*5+floor*3+side+j*floor) % 4]
    if m.detail:
        for j in range(n):
            p = room[(j+floor)%2] if occupied(side,floor,j) else shade(j)
            w.panel((j+.5)*step,z,step,h,p,out)
        return
    j = 0
    while j < n:
        on = occupied(side,floor,j)
        k = j+1
        while k < n and occupied(side,floor,k) == on:
            k += 1
        w.panel((j+k)*step/2,z,(k-j)*step,h,room[(j+floor)%2] if on else panes[floor%2],out)
        j = k


def post(m, w, s, z, h, width, depth, paint):
    """Three visible sides of a mullion against the glass."""
    a,b = s-width/2,s+width/2
    for p,q in (((a,0),(a,depth)),((a,depth),(b,depth)),((b,depth),(b,0))):
        m.quad(w.pt(p[0],z,p[1]),w.pt(q[0],z,q[1]),
               w.pt(q[0],z+h,q[1]),w.pt(p[0],z+h,p[1]),paint)


def curtain_wall(m, w, side, n):
    step = w.length/n
    for i,z in enumerate(FLOORS):
        top = FLOORS[i+1] if i+1 < len(FLOORS) else CROWN
        w.panel(w.length/2,z,w.length,.72,fritted,0)
        glazing(m,w,side,i,z+.72,top-z-.72,n)
        # Strong lines enclose floors in pairs above the second.
        if i in (0,1,3,5,7):
            w.box(w.length/2,z-.12,w.length,.44,.24,silver)
        elif m.detail:
            w.box(w.length/2,z-.05,w.length,.2,.16,frame,top=False)
    for j in range(n+1):
        if m.detail:
            post(m,w,j*step,SHOPS,CROWN-SHOPS,.15,.24,silver)
            if j < n:
                post(m,w,(j+.5)*step,SHOPS,CROWN-SHOPS,.09,.1,frame)
        elif j < n:
            w.panel(j*step,SHOPS,.2,CROWN-SHOPS,silver,.12)


def street(m, w, side, n):
    """Shop windows on the two streets, solid service walls at the alleys."""
    step = w.length/n
    w.panel(w.length/2,-2.8,w.length,3.1,stone,0)
    w.panel(w.length/2,4.05,w.length,.95,silver,0)
    for j in range(n):
        s = (j+.5)*step
        if side in (0,1,4):
            shop = (j*7+side*3) % 5
            p = warm("a69c83") if shop in (1,2) else glass(("546e78","5f7780")[j%2])
            w.panel(s,.3,step,3.75,p,0)
            if m.detail:
                w.panel(s,.3,.08,3.75,silver,.05)
                if j % 3 == 1:
                    w.panel(s+.55,.3,.9,2.4,dark,.06)
        elif side in (5,6,7,8,9):
            service = side == 8 and j in (4,5,11)
            w.panel(s,.3,step,3.75,"768085" if service else (stone if j%3 else glass("566a72")),0)
            if service and m.detail:
                for k in range(5):
                    w.panel(s,.7+k*.6,step-.5,.07,"59646b",.05)
    if side not in (2,3):
        for j in range(n+1):
            if m.detail:
                post(m,w,j*step,-.3,SHOPS+.18,.32,.2,silver)


def entrance(m, walls):
    """Two folded planes meet at a tall lobby, flanked by slots and fins."""
    for side in (2,3):
        w = walls[side]
        n = BAYS[side]
        for j in range(n):
            inner = j == n-1 if side == 2 else j == 0
            w.panel((j+.5)*w.length/n,.3,w.length/n,3.75,
                    warm("c7b696") if inner else glass("6f8990"),0)
    fold = walls[3]
    m.box(*fold.xy(.4,1.15),3.25,2.4,4.6,.22,silver)
    for w,s in ((walls[2],.42),(walls[3],walls[3].length-.42)):
        w.box(s,-1,.7,.16,CROWN+.85,dark,.1)
        t = s-.5 if w is walls[2] else s+.5
        w.box(t,-1,.26,1.1,CROWN+1.15,silver,.5)
    post(m,fold,0,SHOPS,CROWN-SHOPS,.2,.45,"c9d1d3")
    if m.detail:
        for s in (-1.1,.05,1.2):
            fold.box(s+.4,.05,.12,.2,3.1,silver,.12)
        for d in (-3.4,4.7):
            x,y = fold.xy(d,2)
            m.column(x,y,-.2,.42,.95,"a9aaa4",10,.66,"544c3e")
            shrub(m,x,y,1.15,.62,"53784c",7)


def crown(m, wall, deck):
    """The last floor sits back below a projecting metal sunscreen."""
    glassline = inset(ROOF,1.5)
    for a,b in zip(edges(wall),edges(glassline)):
        (p,q),(r,s) = a,b
        m.quad((*p,CROWN),(*q,CROWN),(*s,CROWN),(*r,CROWN),silver)
    for side,w in enumerate(m.walls(glassline)):
        n = BAYS[side]*2 if m.detail else BAYS[side]
        step = w.length/n
        for j in range(n):
            bay = j//2 if m.detail else j
            on = occupied(side,9,bay)
            w.panel((j+.5)*step,CROWN,step,3.35,
                    room[0] if on else panes[(bay+side)%4],0)
            if m.detail:
                post(m,w,j*step,CROWN,3.8,.11,.2,dark)
                x,y = w.xy(j*step,.75)
                m.box(x,y,39.98,.1,1.4,.16,dark,w.angle,bottom=False)
        w.panel(w.length/2,39.75,w.length,.65,"8b9698",0)
    ring(m,ROOF,inset(ROOF,.3),40.12,40.36,silver)
    if m.detail:
        for d in (.44,.76,1.08):
            ring(m,inset(ROOF,d),inset(ROOF,d+.2),40.18,40.28,"8f9a9f",False)
    else:
        for (a,b),(c,d) in zip(edges(inset(ROOF,.3)),edges(glassline)):
            m.quad((*a,40.26),(*b,40.26),(*d,40.26),(*c,40.26),"8f9a9f")
            m.quad((*c,40.14),(*d,40.14),(*b,40.14),(*a,40.14),dark)
    ring(m,glassline,deck,40.4,41.0,stone,False)
    m.cap(deck,TOP,"c5bfb1")


def bed(m, x, y, w, d, paint=sedum, h=.16):
    m.box(x,y,TOP,w,d,h,paint,bottom=False)


def roof(m):
    # Planted strips leave a pale walk at the parapet.
    bed(m,.2,32.1,34.6,6.3)
    bed(m,16.1,14.6,3.8,26.4)
    bed(m,-15.6,24.6,3.6,6.8)
    bed(m,-15.3,3,3.6,30,"979a96",.07)
    # Older mechanical penthouse. Two open equipment wells interrupt its lawn.
    shell = [(-13,-10),(13,-10),(13,15.4),(1,15.4),(1,28.2),(-13,28.2)]
    z,top = TOP,45.2
    m.prism(shell,z,top,"b9b8b0","c9c4b7")
    m.box(-2.6,.4,top,18.5,18.6,.14,sedum,bottom=False)
    m.box(9.2,3.9,top,5.9,20.6,.14,sedum,bottom=False)
    m.box(-6.1,18.6,top,11.6,13.2,.14,"7a7f56",bottom=False)
    # Cooling towers in the northeast well, behind screen walls.
    m.box(12.8,21.8,z,.4,12.8,4.8,"b9b8b0",bottom=False)
    m.box(6.95,28,z,12.1,.4,4.8,"b9b8b0",bottom=False)
    m.box(7,22.2,z,9,7.2,3.5,"9da6a9",bottom=False)
    for x in (4.8,9.2):
        n = 16 if m.detail else 8
        m.column(x,22.2,z+3.5,1.95,.55,"c4cbcc",n,cap="3f4b51")
        if m.detail:
            for a in range(3):
                m.box(x,22.2,z+4.08,3.5,.34,.08,"dce0df",a*1.047,bottom=False)
            m.column(x,22.2,z+4.16,.42,.14,"77858a",8)
    # Small equipment enclosure on the west side.
    for x,y,w,d in ((-9.8,8.6,6,.35),(-9.8,2.2,6,.35),(-12.65,5.4,.35,6.1),(-6.95,5.4,.35,6.1)):
        m.box(x,y,top,w,d,.75,stone,bottom=False)
    m.box(-9.8,5.4,top,5.4,6,.26,"59646a",bottom=False)
    if m.detail:
        for x,y in ((-11.1,4),(-8.7,4),(-9.6,6.9)):
            m.box(x,y,top+.26,1.6,1.3,.9,"c8cecd",bottom=False)
    condensers(m,-15.2,18.4,2.7,4.5)
    condensers(m,-3.8,30,6.2,1.5)
    # Glass pyramid by the front parapet.
    m.box(16,-1,TOP,3.1,3.1,.55,silver,bottom=False)
    m.prism(rectangle(16,-1,2.6,2.6),TOP+.55,TOP+1.45,glass("7899a3"),False,
            rectangle(16,-1,.08,.08))
    lounge(m)
    terrace(m)


def condensers(m, x, y, w, d):
    m.box(x,y,TOP+.2,w,d,1.55,"c2c8c7",bottom=False)
    if m.detail:
        nx,ny = (2,3) if d > w else (4,1)
        for i in range(nx):
            for j in range(ny):
                m.column(x+w*((i+.5)/nx-.5),y+d*((j+.5)/ny-.5),TOP+1.75,
                         .5,.09,"46535a",9)


def lounge(m):
    """The new white-roofed lounge wraps the south end of the penthouse."""
    white = "e9e9e4"
    z = TOP+.12
    plan = [(-13,-20.8),(13,-20.8),(13,-10),(-13,-10)]
    for side,w in enumerate(m.walls(plan)):
        if side == 2:
            continue
        n = 9 if side == 0 else 4
        step = w.length/n
        for j in range(n):
            bar = side == 0 and 3 <= j <= 5
            p = warm("a27b4d") if bar else (warm("8d948a") if (j+side)%4 == 1 else glass("60777f"))
            w.panel((j+.5)*step,z,step,3.5,p,0)
            if m.detail:
                post(m,w,j*step,z,3.5,.12,.12,dark)
        if side == 0:
            w.box(w.length/2,z,step*3,.7,1.1,"32363a",.35)
    m.prism([(-13.3,-21.1),(13.3,-21.1),(13.3,-9.9),(-13.3,-9.9)],z+3.5,z+4.4,
            "d4d6d2",white,bottom=True)
    m.box(9.8,-7.2,45.2,6.7,5.8,.3,white,bottom=False)
    # Slatted shade over the south and east edges.
    shade(m,0,-22.7,28.2,3.1,15)
    shade(m,14.3,-12.6,1.9,16.6,9)


def shade(m, x, y, w, d, posts):
    bronze = metal("8b8175")
    z = TOP+3.55
    if not m.detail:
        for dx,dy,a,b in ((0,d/2-.1,w,.2),(0,.1-d/2,w,.2),(w/2-.1,0,.2,d),(.1-w/2,0,.2,d)):
            m.box(x+dx,y+dy,z,a,b,.24,bronze)
        return
    for sign in (-1,1):
        m.box(x,y+sign*(d/2-.1),z,w,.2,.28,bronze)
        m.box(x+sign*(w/2-.1),y,z,.2,d,.28,bronze)
    n = round(max(w,d)/.72)
    for i in range(1,n):
        t = i/n-.5
        if w > d:
            m.box(x+w*t,y,z+.06,.16,d-.4,.16,bronze,bottom=False)
        else:
            m.box(x,y+d*t,z+.06,w-.4,.16,.16,bronze,bottom=False)
    for i in range(5):
        t = i/4-.5
        if w > d:
            m.box(x+(w-.3)*t,y-d/2+.15,TOP,.18,.18,3.55,bronze,bottom=False)
        else:
            m.box(x+w/2-.15,y+(d-.3)*t,TOP,.18,.18,3.55,bronze,bottom=False)


def terrace(m):
    """Pale paving, dark planters, three cabanas and seating toward M Street."""
    bed(m,0,-28.2,34,14.2,"d8d1c2",.1)
    leafy = "5f6847"
    for x,y,w,d in ((-15.6,-22.1,2.6,2.8),(15.6,-22.1,2.6,2.8),(-15.6,-32.7,2.7,3.8),
                    (15.6,-32.7,2.7,3.8),(-9.6,-31.4,7.2,2.4),(9.6,-31.4,7.2,2.4),
                    (-4.6,-28,3.1,4),(4.6,-28,3.1,4)):
        m.box(x,y,TOP+.1,w,d,.6,"7d7970",top=leafy,bottom=False)
        if m.detail:
            for t in (-.27,.27):
                shrub(m,x+(w*t if w > d else 0),y+(0 if w > d else d*t),TOP+.95,.52,leafy,6)
    for x in (-9.2,0,9.2):
        shade(m,x,-27.8,4.4,4.2,3)
        if m.detail:
            m.column(x,-27.8,TOP+2.75,.28,.45,lit("ffc98a"),8)
            for sign in (-1,1):
                m.box(x+sign*1.4,-27.8,TOP+.1,.75,2.6,.48,"b18d76",bottom=False)
        m.light(x,-27.8,TOP+2.4,5.5,"ffb974")
    if m.detail:
        for x in (-5,5):
            m.box(x,-34.1,TOP+.1,3.4,.75,.48,"e6e2d8",bottom=False)
            m.column(x,-33,TOP+.1,.45,.4,"4c4b48",8)
        rail = [(-17.4,-20.3),(-17.4,-35),(17.4,-35),(17.4,-4.5)]
        m.rail([(x,y,TOP+1.15) for x,y in rail],.045,silver,4)


def build(m):
    wall = inset(ROOF,.9)
    walls = m.walls(wall)
    for side,(w,n) in enumerate(zip(walls,BAYS)):
        curtain_wall(m,w,side,n)
        street(m,w,side,n)
    entrance(m,walls)
    crown(m,wall,inset(ROOF,1.95))
    roof(m)
    x,y = walls[3].xy(.4,2)
    m.light(x,y,2.7,8,"ffd6a0")
