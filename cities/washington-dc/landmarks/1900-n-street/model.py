"""1900 N Street. A glass cube hung from a red truss over an open corner."""
from art import rectangle, lit, curtain, clear_glass, glass, metal, washed, ashlar, turf, pavers
from architecture import facade

PLACE = dict(
    name='1900 N Street',
    at=[-77.0441827, 38.9070244],
    angle=0,
    group='building',
    order=120,
    detail=62,
    replace=[[0, 0, 4, 4]],
    view=[9, 5, 19, 18.3, 61, 235],
)

# Survey roof statistics give the podium, the deck level and the highest glass.
PODIUM, SOFFIT, SETBACK, DECK, TOP = 6.8, 10.5, 36.5, 40.4, 45.5

red = metal("c3182b")
room = curtain("587588")
dark = curtain("40525e")
mullion = metal("a3b2ba")
slab = metal("8d9ca5")
grey = ashlar("8f8e89")
cream = washed("dcc29a")
steel = metal("7c868b")
green = turf("666650")
deck = pavers("99907f")
gravel = "b9b2a2"

# Plan notes: +Y is N Street and +X is 19th Street.
south = [(-47.7,-5.2),(-32.1,-5.2),(-32.1,-9.6),(-25.3,-9.6),(-25.3,-17.6),
         (24.5,-17.6),(24.5,-9.6),(30.9,-9.6)]
base = south+[(30.9,12.6),(-48.9,12.6),(-47.7,10.9)]
body = south+[(30.9,-.9),(17.9,-.9),(17.9,9.5),(9,9.5),(9,13),(-49.3,13),(-47.7,10.9)]
upper = [(-36.3,-5.2)]+south[1:]+[(30.9,-.9),(17.9,-.9),(17.9,9.5),(-21,9.5),(-21,13),(-49.3,13)]
north_house = [(-32.8,.2),(-25.8,.2),(-25.8,-3.2),(-10,-3.2),(-10,0),(5,0),(5,5),(-7,5),
               (-7,2.5),(-13.5,2.5),(-13.5,5),(-26.5,5),(-26.5,7.7),(-39.5,7.7)]
CUBE = (33.2,6.75,30.6,15.1)


def member(m, a, b, width, y, depth):
    """A flat-sided box girder between two (x, z) points, parallel to N Street."""
    dx, dz = b[0]-a[0], b[1]-a[1]
    n = (dx*dx+dz*dz)**.5
    u, v = -dz/n*width/2, dx/n*width/2
    path = [(a[0]-u,a[1]-v),(b[0]-u,b[1]-v),(b[0]+u,b[1]+v),(a[0]+u,a[1]+v)]
    front, back = [[(x,y+s*depth/2,z) for x,z in path] for s in (1,-1)]
    m.quad(*front[::-1],red)
    m.quad(*back,red)
    for i in range(4):
        j = (i+1)%4
        m.quad(back[j],back[i],front[i],front[j],red)


def trusses(m):
    y = 12.1
    # Mast in the recess, tying the lower truss to the one at the roof.
    m.box(9.75,y,PODIUM,1.3,1.3,37.3,red)
    member(m,(9.2,11.95),(17.95,11.95),1.3,y,1.1)
    for x in (19.2,28.4):
        m.box(x,y,PODIUM,1.25,1.1,SOFFIT-PODIUM,red)
    for a,b in ((9.9,19.2),(19.2,28.4)):
        c = (a+b)/2
        high = 11.6 if a<10 else SOFFIT
        member(m,(a+.5,PODIUM+.25),(c-.5,high),.95,y,.9)
        member(m,(c+.5,high),(b-.5,PODIUM+.25),.95,y,.9)
    # Bow-shaped roof truss, seen through the upper glass.
    for y,x in ((12.1,9.1),(1.9,9.1)):
        member(m,(x,43.55),(45.3,43.55),1.1,y,1.1)
        low = [(9.8,43.1),(22.4,37.6),(31.6,37.6),(44.8,43.1)]
        if y<5:
            m.box(9.75,y,DECK,1.2,1.1,3.7,red)
            continue
        for a,b in zip(low,low[1:]):
            member(m,a,b,1.05,y,1)
        for a,b in ((16.3,22.4),(27,22.4),(27,31.6),(37.7,31.6)):
            member(m,(a,43.3),(b,37.8),.8,y,.8)
    # Horizontal bracing over the planted terrace.
    m.beam((9.75,12.1,43.55),(9.75,1.9,43.55),.62,red,4)
    m.beam((9.9,11.9,43.55),(17.7,7,43.55),.55,red,4)
    m.beam((17.7,7,43.55),(9.9,2.1,43.55),.55,red,4)


def cube(m):
    x,y,w,d = CUBE
    plan = rectangle(*CUBE)
    facade(m,plan,SOFFIT,SETBACK,room,mullion,bay=1.53,pier=.12,floors=7,belt=.34,rail=slab,cap="b7a68c")
    m.box(x,y,SOFFIT-.22,w-.1,d-.1,.2,cream,top=False)
    # Two-storey roof room. Four clear sheets, with a solid room behind them.
    m.sides(plan,SETBACK,plan,TOP,clear_glass("9cc6da"))
    m.box(x,3.6,SETBACK,24.2,6.4,6.5,room,top="cbc4b6")
    for u in (20.5,29,37.5,46):
        m.column(u,9.8,SETBACK,.36,7.7,"e4e4de",8,cap=False)
    for face in m.walls(plan):
        n = round(face.length/1.53)
        for j in range(n+1):
            if m.detail or j in (0,n):
                face.panel(.06+(face.length-.12)*j/n,SETBACK,.12,TOP-SETBACK,mullion,.14)
        for z in (SETBACK-.17,40.9):
            face.panel(face.length/2,z,face.length,.34 if z<40 else .2,slab,.1)
        face.panel(face.length/2,TOP-.2,face.length,.24,mullion,.16)
    # Pale roof inside a glazed perimeter, as on the 2025 aerial photograph.
    inner = rectangle(33,7.1,25,9.2)
    m.prism(inner,44.25,44.85,"d8d2c2","e2dccb")
    m.cap(plan,44.6,glass("6f8a99"),[inner[::-1]])
    if m.detail:
        for a,b in zip(plan,plan[1:]+plan[:1]):
            face = m.wall(a,b)
            n = round(face.length/3.06)
            for j in range(1,n):
                p,q = face.xy(face.length*j/n,0),face.xy(face.length*j/n,-2.3)
                m.beam((*p,44.66),(*q,44.66),.06,mullion,4)
    for u in (25,33,41):
        m.column(u,10.2,44.85,.05,2.4,steel,5)


def street(m):
    m.prism(base,-3,PODIUM,grey,gravel)
    n_side = m.wall(base[8],base[9])
    n = 27
    step = n_side.length/n
    for j in range(n):
        s = step*(j+.5)
        entry = j in (4,8,11,17,22)
        n_side.panel(s,.12 if entry else .5,step-.22,4.6 if entry else 4.2,dark,.06)
        if m.detail:
            n_side.panel(s,5.25,step-.16,1.05,"5d6264",.06)
            for k in range(3):
                n_side.panel(s,5.45+k*.3,step-.2,.07,"9a9f9f",.09)
            n_side.panel(s,3.35,step-.22,.1,mullion,.1)
            if entry:
                n_side.panel(s,.12,.1,3.2,mullion,.12)
    n_side.box(n_side.length/2,PODIUM-.3,n_side.length+.2,.5,.34,metal("a4a7a5"),.1)
    # Return along 20th Street, estimated from the N Street treatment.
    for i in (9,10):
        w = m.walls(base)[i]
        if w.length>5:
            for j in range(5):
                w.panel(w.length*(j+.5)/5,.5,w.length/5-.35,4.2,dark,.06)
    # Shadow line and dark lip beneath the long glass block.
    m.box(-20.1,11.9,PODIUM+.02,57.9,2.3,.3,metal("4c565c"))
    m.box(24.4,3.2,PODIUM,12.9,8,SOFFIT-PODIUM,dark,top=False,bottom=False)
    # Three-storey lobby behind clear glass, below the suspended cube.
    m.box(37.35,-2.45,-3,12.9,3,SETBACK+3,ashlar("e3ddd0"),top=gravel)
    lobby = [(30.95,-.9),(43.4,-.9),(43.4,8.4),(30.95,8.4)]
    m.cap(lobby,.12,"c9bda8")
    m.box(31.1,3.7,.1,.2,9,SOFFIT-.35,cream)
    # Slim uplights on the lobby wall, kept in both levels of detail.
    for y in (.8,3.2,5.6,7.8):
        m.box(31.24,y,1,.08,.22,8.4,lit("ffd6a0"))
    glazing = clear_glass("b4d2da")
    for w in (m.wall(lobby[1],lobby[2]),m.wall(lobby[2],lobby[3])):
        w.panel(w.length/2,.12,w.length,SOFFIT-.35,glazing,0)
        k = round(w.length/1.55)
        for j in range(k+1):
            if m.detail or j in (0,k):
                w.panel(.05+(w.length-.1)*j/k,.12,.1,SOFFIT-.35,mullion,.05)
        if m.detail:
            for z in (3.4,6.9):
                w.panel(w.length/2,z,w.length,.1,mullion,.06)
    if m.detail:
        for j in range(12):
            m.box(32.2+j*.55,1.2,.12,.55,3.2,.45*(12-j),"ded4c0",bottom=False)
    m.light(38.5,5,2.2,8,"ffc98a")
    m.light(43.2,10.4,1.8,6,"ffc98a")
    m.light(22,12.9,8.2,6,"ff9d78")


def roofs(m):
    def patch(ring,z,paint):
        m.cap(ring,z+.07,paint)
    # The strip in front of the set-back storey and the triangle at 20th Street.
    patch([(-20.6,9.9),(8.6,9.9),(8.6,12.6),(-20.6,12.6)],SETBACK,green)
    patch([(-47.3,-4.8),(-37,-4.8),(-47.3,9.4)],SETBACK,green)
    patch(rectangle(13.6,5.6,7.4,6.8),DECK,green)
    patch(rectangle(27.2,-5.2,6.4,7.4),DECK,green)
    patch(rectangle(-10,-14.1,25,2.7),DECK,green)
    patch(rectangle(-27.8,-6.2,4.4,2.5),DECK,green)
    band = metal("aeb8bd")
    facade(m,north_house,DECK,44.5,dark,mullion,bay=3,pier=.16,crown=band,cap=band)
    facade(m,rectangle(7,-6.5,28,11),DECK,44.9,dark,mullion,bay=3,pier=.16,crown=band,cap=band)
    patch([(-31.9,.9),(-25.1,.9),(-25.1,-2.5),(-10.7,-2.5),(-10.7,.7),(4.3,.7),(4.3,4.3),(-6.3,4.3),
           (-6.3,1.8),(-14.2,1.8),(-14.2,4.3),(-27.2,4.3),(-27.2,7),(-37.7,7)],44.5,green)
    patch(rectangle(.8,-6.5,14.2,9.7),44.9,green)
    patch(rectangle(17.1,-6.5,6.6,9.7),44.9,green)
    m.box(11,-5.2,44.8,4.4,9.6,.65,"d5d2c9")
    # Screened cooling plant with six fans.
    well = rectangle(-13.9,-8.2,10.6,7.4)
    m.prism(well,DECK,43.4,steel,"4b5357")
    for i in range(3):
        for j in range(2):
            m.column(-15.3+i*2.7,-9.9+j*3,43.4,1.12,.35,"c5cbcc",10,cap="59666c")
    if m.detail:
        for w in m.walls(well):
            for k in range(1,5):
                w.panel(w.length/2,DECK+k*.6,w.length,.12,mullion,.08)
        for x,y in ((-43,10.3),(-41,8.1),(-39.4,5.8),(10,-14.3),(14,-14.3),(18,-14.3)):
            m.box(x,y,DECK,1.5,.75,.5,"685f55",-.95 if x<0 else 0)
    # Kerbs stay at a distance. Slim guards appear close up.
    for ring,z in ((body,SETBACK),(upper,DECK)):
        m.edge(ring,z+.08,.17,mullion,4)
        if m.detail and z==DECK:
            m.edge([(x*.996,y*.985) for x,y in ring],z+1.1,.045,mullion,4)


def build(m):
    street(m)
    facade(m,body,PODIUM+.02,SETBACK,room,mullion,bay=1.55,pier=.12,floors=8,belt=.34,rail=slab,cap=deck,
           sides=[0,1,2,3,4,5,6,7,10,11,12,13,14])
    facade(m,upper,SETBACK,DECK,room,mullion,bay=1.55,pier=.12,cap=deck,
           sides=[0,1,2,3,4,5,6,10,11,12,13])
    cube(m)
    trusses(m)
    roofs(m)
