"""Austin Central Library · Austin, Texas."""
from art import along, ashlar, curtain, glass, metal, pavers, rectangle, standing_seam, turf, window

PLACE = {'name': 'Austin Central Library',
 'at': [-97.75175218, 30.26595391],
 'angle': -17.8,
 'group': 'building',
 'order': 10,
 'view': [1, -1, 14, 18.5, 55, -34],
 'detail': 67,
 'replace': [[-4.43, 1.72, 3, 3]],
 'anchor': [3, 3, 37]}

# Heights are lidar elevations less the map's 138.19 m grade at the origin.
STONE = ashlar("f0d29c")
MAROON = metal("67393d")
SLAT = metal("8a4f50")
SILVER = metal("bcc2c3")
RIB = metal("dce0df")
GREY = metal("7d8588")
SOFFIT = metal("93897e")
MEMBRANE = "dcded9"
GREEN = curtain("3f8478")
DARK = glass("38535c")
LIT = window("66797a")
SOLAR = glass("304152")


def eave(y):
    """The south roof falls 2.4 m toward the lake. The north roof is level."""
    return 30.35 - max(0, 8-y)*.0545


def pane(k):
    return LIT if k*7 % 11 < 3 else DARK


def louvers(m, wall, a, b, z, top, out=.1, tint=MAROON, slat=SLAT, step=.98):
    """A screen panel. Close views add its horizontal blades."""
    wall.panel((a+b)/2, z, b-a, top-z, tint, out)
    if m.detail:
        n = max(1, round((top-z)/step))
        for j in range(n):
            wall.panel((a+b)/2, z+(j+.32)*(top-z)/n, b-a, .37*(top-z)/n, slat, out+.07)


def sheet(m, ring, z, paint, edge, depth=.22):
    """Thin plate with one elevation per corner. Counterclockwise from above."""
    p = [(*xy, h) for xy, h in zip(ring, z)]
    q = [(x, y, h-depth) for x, y, h in p]
    m.quad(*p, paint)
    m.quad(*q[::-1], edge)
    for i in range(4):
        m.quad(q[i-1], q[i], p[i], p[i-1], edge)


def solar(m, x0, x1, y0, y1, z0, z1, nx, ny):
    """Tilted array. Elevations are at the south and north edges."""
    sheet(m, [(x0,y0),(x1,y0),(x1,y1),(x0,y1)], [z0,z0,z1,z1], SOLAR, GREY)
    if not m.detail:
        return
    for i in range(1, nx):
        x = x0+(x1-x0)*i/nx
        m.quad((x-.05,y0,z0+.05),(x+.05,y0,z0+.05),(x+.05,y1,z1+.05),(x-.05,y1,z1+.05),"8898a3")
    for j in range(1, ny):
        y, z = y0+(y1-y0)*j/ny, z0+(z1-z0)*j/ny+.06
        m.quad((x0,y-.05,z),(x1,y-.05,z),(x1,y+.05,z),(x0,y+.05,z),"8898a3")


def eaves(m):
    """Broad thin roof, sloping soffits and the raised inner membrane."""
    south = [(-38,-36.3),(5,-32.6),(5,-9.8),(16.5,-9.8),(16.5,8),(-38,8)]
    north = [(-38,8),(16.5,8),(16.5,4.6),(29.4,4.6),(38.1,28.6),(16.7,36.3),(-38,36.3)]
    # The falling roof is one plane, so convex pieces need no extra seams.
    for ring in ([south[0],south[1],(5,8),south[5]], [(5,-9.8),(16.5,-9.8),(16.5,8),(5,8)]):
        m.quad(*[(x,y,eave(y)) for x,y in ring], MEMBRANE)
    m.cap(north, 30.35, MEMBRANE)
    path = [((-38,8),(-33.4,8)), ((-38,-36.3),(-33.4,-31.7)), ((5,-32.6),(3.2,-28.3)),
            ((5,-9.8),(3.2,-7.8)), ((16.5,-9.8),(16.5,-7.6))]
    tab = [((16.5,4.6),(16.5,7)), ((29.4,4.6),(26.2,7.4)), ((38.1,28.6),(31.7,24)),
           ((16.7,36.3),(17.8,30.4)), ((-38,36.3),(-33.4,30.4)), ((-38,8),(-33.4,8))]
    for line, level in ((path, None), (tab, 30.35)):
        for (a,c),(b,d) in zip(line, line[1:]):
            u, v = (level or eave(a[1])), (level or eave(b[1]))
            m.quad((*a,u-.48),(*b,v-.48),(*b,v),(*a,u),SILVER)
            m.quad((*a,u-.48),(*c,u-1.35),(*d,v-1.35),(*b,v-.48),SOFFIT)
    inner = [(-34.6,-31),(3.1,-29.4),(3.1,8),(-34.6,8)]
    top = [(x,y,eave(y)+.75) for x,y in inner]
    m.quad(*top, "e8e9e4")
    for i in (0,1,3):
        a, b = top[i], top[(i+1)%4]
        m.quad((*a[:2],a[2]-.75),(*b[:2],b[2]-.75),b,a,"c4c9c8")
    m.prism([(-34.6,8),(26,8),(33.4,26.6),(16,32.8),(-34.6,32.8)],30.35,31.1,"c4c9c8","e8e9e4")
    # Four arrays follow the falling roof beside the garden.
    for j in range(4):
        x = -32.2+j*7.9
        solar(m,x,x+6.8,-27,-9.4,eave(-27)+1.12,eave(-9.4)+1.12,6,11)


def atrium(m):
    """Asymmetric folded roof: a solar north wing, glass ridge and dark south wing."""
    a, b = -21.8, 22.3
    # North clerestory, valley walls and the metal ends below the fold.
    for x, y, u, v in ((a,20,a,10.5),(b,10.5,b,20),(a,3.8,a,-7.2),(18.5,-7.2,19.6,3.8)):
        z = {20:36.3, 10.5:32.75, 3.8:32.15, -7.2:35}
        m.quad((x,y,29),(u,v,29),(u,v,z[v]),(x,y,z[y]),SILVER)
    m.quad((b,20,31.1),(a,20,31.1),(a,20,36.3),(b,20,36.3),curtain("7896a0"))
    m.quad((a,-7.2,29),(18.5,-7.2,29),(18.5,-7.2,35),(a,-7.2,35),curtain("7896a0"))
    if m.detail:
        for x0, y0, x1, y1, z, h in ((b,20,a,20,31.1,5.1),(a,-7.2,18.5,-7.2,29.6,5.3)):
            w = m.wall((x0,y0),(x1,y1))
            for j in range(15):
                w.panel(.2+(w.length-.4)*j/14, z, .17, h, RIB, .06)
    sheet(m,[(-22.3,10.3),(22.8,10.3),(24.2,20.5),(-22.3,20.5)],[33,33,36.6,36.6],MEMBRANE,SILVER,.32)
    solar(m,-19.3,19.7,11.8,18.7,33.78,36.22,26,4)
    m.box(.2,9.5,31,41.8,1.8,1.9,MEMBRANE,bottom=False)
    m.box(-.8,6.5,29,41.6,4.7,6.1,RIB,bottom=False)
    m.box(-.8,6.5,35.1,40.6,3.5,.17,glass("6faaa5"),bottom=False)
    if m.detail:
        for j in range(1,20):
            m.box(-21.1+j*2.03,6.5,35.28,.13,3.5,.07,RIB,bottom=False)
    sheet(m,[(-20.8,-7.8),(18.3,-7.8),(20,4),(-22.2,4)],[35.4,35.4,32.4,32.4],
          standing_seam("687176"),SILVER,.32)


def north(m):
    """Limestone wing, recessed top floor and the glass room over the creek."""
    ring = [(-33.8,-19.5),(3.2,-19.5),(3.2,5.9),(28.3,5.9),(35.3,25.1),(18.4,31.2),(-33.8,31.2)]
    m.prism(ring,-5,25.9,STONE,pavers("b9b0a0"))
    attic = [(-33.3,-19.5),(16,-19.5),(16,7.6),(26,7.6),(31.5,23.7),(17.8,30.2),(-33.3,30.2)]
    m.prism(attic,25.9,29.05,GREY,False)
    walls, high = m.walls(ring), m.walls(attic)
    for i, bays in ((3,6),(4,5),(5,15),(6,14)):
        w = high[i]
        step = w.length/bays
        for j in range(bays):
            if i in (3,4) or j%5!=3:
                w.panel((j+.5)*step,26.15,step-.42,2.6,pane(j+3*i),.07)
                if m.detail:
                    w.panel((j+.5)*step,26.15,.12,2.6,RIB,.12)
    # Tall staggered slots, with smaller windows between them.
    for i, slots in ((5,((5,18.7,6.2),(9.8,10.8,12.2),(16,19,5.2),(21.5,10.8,8.4),(27,17,7.4),
                         (32.5,10.8,12.2),(38.4,19.2,4.4),(43.6,10.8,9.4),(49,19,5.2))),
                     (6,((4.8,10.8,12.2),(10.6,18.6,5.5),(16.2,10.6,7.4),(22,16.8,7.5),(27.9,10.8,12.2),
                         (33.5,19.4,4.4),(39.2,10.4,8.2),(45,18.5,6),(48.9,8.9,16.8)))):
        for k,(s,z,h) in enumerate(slots):
            w = walls[i]
            w.panel(s,z,1.85,h,pane(k+i),.08)
            if m.detail:
                w.panel(s,z,.12,h,GREY,.13)
                for d in range(1,round(h/2.4)):
                    w.panel(s,z+d*2.4,1.85,.17,GREY,.14)
                w.panel(s,z-.2,2.15,.2,SILVER,.17)
    for i, count in ((5,8),(6,8)):
        w = walls[i]
        step = w.length/count
        for j in range(count):
            w.panel((j+.5)*step,2.8,step*.52,3.9,pane(j+2*i),.08)
    w = walls[4]
    w.panel(12.3,20.8,9.2,2.6,LIT,.08)
    if m.detail:
        for j in range(1,5):
            w.panel(7.7+j*1.84,20.8,.12,2.6,GREY,.13)
    walls[3].panel(3.2,6.4,1.65,18.1,DARK,.08)
    # Terrace beneath, columns, then the green box and its perforated shade.
    deck = [(28.3,5.9),(32.6,7),(37.9,22),(38.2,29.3),(27,33.2),(24.6,29)]
    m.prism(deck,-5,3.6,STONE,pavers("cdc5b4"))
    for a, b in zip(deck[1:4],deck[2:5]):
        m.wall(a,b).panel(m.wall(a,b).length/2,2.95,m.wall(a,b).length,.65,SILVER,.09)
        if m.detail:
            for h in (.55,1.05):
                m.beam((*a,3.6+h),(*b,3.6+h),.05,RIB,4)
            for j in range(6):
                p = along(a,b,j/5)
                m.beam((*p,3.6),(*p,4.65),.05,RIB,4)
    for x,y in ((34.6,15.2),(37.4,24.5),(31.5,27.4)):
        m.column(x,y,3.6,.42,2.5,"c7c0b1",9)
    box = [(31,13.6),(36.1,13.6),(40.4,25.3),(26.5,30.4),(25.8,28.4)]
    m.prism(box,5.9,17.55,GREEN,"c7cbc8",bottom=True)
    faces = m.walls(box)
    for w in faces[:4]:
        w.panel(w.length/2,5.9,w.length,.95,SILVER,.09)
        w.panel(w.length/2,16.95,w.length,.6,SILVER,.09)
        if m.detail:
            for j in range(1,round(w.length/1.75)):
                w.panel(j*w.length/round(w.length/1.75),6.85,.12,10.1,GREY,.07)
            for z in (9.8,13.2):
                w.panel(w.length/2,z,w.length,.16,GREY,.08)
    louvers(m,faces[1],3,10.6,6.1,18.1,.32,step=1.5)
    for x,y in ((28.7,5.9),(31.4,14)):
        m.box(x,y,25.9,.35,.35,3.2,SILVER,bottom=False)
    if m.detail:
        for h in (.5,1.05):
            m.beam((28.5,6.4,25.9+h),(35,24.9,25.9+h),.055,RIB,4)


def south(m):
    """Silver scrim, red corner screen, creek porch and roof garden."""
    m.prism([(-26,-29),(28,-27),(28,6),(-26,6)],-5,6.3,STONE,False)
    m.prism([(-35.1,-32.2),(5,-28.7),(5,-19.5),(-35.1,-19.5)],6.3,27.3,SILVER,False,bottom=True)
    ground = m.wall((-26,-29),(28,-27))
    for j in range(9):
        ground.panel(3+j*6,-.4,3.5,5.8,pane(j+4),.09)
        if m.detail:
            ground.panel(3+j*6,-.4,.14,5.8,GREY,.15)
    # The long scrim stands ahead of the facade. Windows punch through it.
    a, b = (-37.8,-33.8), (5,-30.1)
    w = m.wall(a,b)
    w.box(w.length/2,6.3,w.length,.22,20.6,SILVER,-.12)
    louvers(m,w,0,4.9,6.3,26.9,.05)
    if m.detail:
        for j in range(21):
            w.panel((w.length+4.9)/2,6.5+j*.98,w.length-4.9,.4,RIB,.06)
    k = 0
    for j,z in enumerate((8.1,12.8,17.5,22.2)):
        for i in range(7):
            s = 7.7+i*5.15+(j%2)*1.9
            tall = (i+j)%3!=1
            width = 1.75 if tall else 2.8
            w.panel(s,z,width,3.4 if tall else 2.05,pane(k),.12)
            if m.detail:
                w.panel(s,z,.12,3.4 if tall else 2.05,GREY,.17)
            k += 1
    # West: four suspended bands in front of a metal bay, above the open corner.
    bay = m.wall((-35.1,-19.5),(-35.1,-32.2))
    for j,z in enumerate((10.1,15.3,20.5)):
        for i,s in enumerate((3.2,9.4)):
            bay.panel(s,z,4.2,2.3,pane(2*j+i+1),.08)
    shade = m.wall((-37.8,-19.6),(-37.8,-33.8))
    for z in (6.4,11.7,16.9,22.4):
        h = 3.5 if z<22 else 4.2
        shade.box(shade.length/2,z,shade.length,.16,h,MAROON,-.1)
        louvers(m,shade,0,shade.length,z,z+h,.03,step=.86)
    for s in (4.3,9.9):
        shade.box(s,6.4,1.1,.12,20.2,MAROON,-.28)
    for x,y in ((-35.6,-31.2),(-35.4,-21),(-24,-30.5),(-12,-29.8),(0,-28.8)):
        m.column(x,y,-4,.5,10.4,"c7c0b1",10)
    # Garden block and recessed atrium front. Dark blades cover the creek side.
    block = [(3.2,-28.3),(29,-27.7),(29,-5.5),(26.3,-5.5),(26.3,5.9),(3.2,5.9)]
    m.prism(block,6.3,24.8,MAROON,pavers("c4ad8b"),bottom=True)
    front, creek, _, recess = m.walls(block)[:4]
    louvers(m,front,1.8,front.length,19.3,24.8,.05,SILVER,RIB)
    louvers(m,creek,0,creek.length-3.4,19.3,24.8,.05)
    louvers(m,creek,16.3,creek.length-3.4,6.3,19.3,.05)
    louvers(m,recess,0,recess.length,6.3,24.8,.05)
    for j in range(4):
        front.panel(5+j*5.7,20.6,2.7,2.3,pane(j+2),.18)
        recess.panel(4.3 if j%2 else 6.5,8.2+j*4.3,5.6,1.9,pane(j+6),.18)
    creek.panel(7,20.7,4.5,2.2,LIT,.18)
    creek.panel(13.4,20.7,3.2,2.2,DARK,.18)
    m.wall((26.35,5.9),(26.35,-5.5)).box(5,-4,8.6,.2,10,DARK,-.1)
    m.box(27.8,-7.1,-4,3.1,3.5,28.9,GREY,bottom=False)
    # Two screened reading porches wrap the southeast corner.
    porch = [(5.1,-30.9),(31,-33.2),(31,-11.5),(29,-11.5),(29,-27.7),(5.1,-28.3)]
    m.prism(porch,5.6,19.25,glass("5d4a45"),"d4d5cf",bottom=True)
    for w in m.walls(porch)[:3]:
        n = max(1,round(w.length/2.2))
        for z,h in ((5.6,3),(11,2.85),(16.3,2.95)):
            w.box(w.length/2,z,w.length+.3,.3,h,MAROON,.13)
            louvers(m,w,-.15,w.length+.15,z,z+h,.31,step=.74)
        for j in range(n):
            s = (j+.5)*w.length/n
            for f,z in enumerate((8.6,13.85)):
                if (j*5+f*3)%7<2:
                    w.panel(s,z+.1,w.length/n-.25,2.2,LIT,.06)
                if m.detail:
                    w.panel(j*w.length/n+.1,z,.17,2.5,"c9b28f",.1)
    for x,y in ((30.4,-32),(24.5,-31.6),(18.5,-31),(12.5,-30.5),(30.4,-25.5),(30.4,-19),(30.4,-12.6)):
        m.column(x,y,-5,.24,10.7,GREY,7)
    # Planted terrace below the L-shaped solar pergola.
    m.box(10.5,-14.7,24.8,9.6,12.5,.45,STONE,top=turf("73995a"),bottom=False)
    for x,y,h in ((8.6,-12.6,6.2),(12.7,-17.9,3.4),(13,-10.9,3),(7,-18.3,2.6)):
        m.tree(x,y,25.2,h,"oak")
    for i in (0,1):
        w = m.walls(block)[i]
        w.panel(w.length/2,24.8,w.length,.85,glass("8fb0ad"),-.08)
        w.box(w.length/2,25.65,w.length,.12,.1,RIB,-.1)
    z = lambda y: 29.52+(y+6)*.0445
    for x0,x1,y0,y1,nx,ny in ((5.6,26.7,-28.3,-21.2,14,5),(16,26.7,-21.2,-5.2,7,11)):
        solar(m,x0,x1,y0,y1,z(y0),z(y1),nx,ny)
    for x,y in ((6.5,-27),(13,-27),(19.5,-27),(26,-27),(6.5,-22),(13,-22),(19.5,-20.5),
                (26,-20.5),(19.5,-13.5),(26,-13.5),(19.5,-6.5),(26,-6.5)):
        m.box(x,y,24.8,.26,.26,z(y)-25,GREY,bottom=False)
    if m.detail:
        for x in (19.5,26):
            m.beam((x,-28.8,z(-28.8)-.45),(x,-5,z(-5)-.45),.15,GREY,4)
        for j in range(9):
            y = -27.6+j*2.6
            m.beam((26.7,y,z(y)-.15),(28.5,y,z(y)-.15),.08,SILVER,4)


def canopies(m):
    """Folded entrance shades at the lake, creek, West Avenue and Second Street."""
    steel = metal("5d4248")
    for ring,z in (([(-37.9,0),(-33.8,0),(-33.8,30.9),(-37.9,30.9)],[7.65]*4),
                   ([(-8.4,31.2),(17,31.2),(17,36.9),(-8.4,36.9)],[9.1,9.1,8.55,8.55]),
                   ([(-20.4,-33.5),(-7,-33.5),(-7,-29.6),(-20.4,-29.6)],[5.2,5.2,6.2,6.2]),
                   ([(-20.4,-37.5),(-7,-37.5),(-7,-33.5),(-20.4,-33.5)],[4.75,5,5.2,5.2]),
                   ([(26.4,-3.6),(33.6,-3.6),(35.2,5.7),(28.2,5.7)],[5.65,5.4,5.4,5.65])):
        sheet(m,ring,z,steel,GREY,.2)
    for x in (-19,-8.4):
        m.beam((x,-33.6,-1),(x,-33.6,5),.15,GREY,6)
    for x,y in ((32.7,-2.5),(34,4.6)):
        m.beam((x,y,-3),(x,y,5.3),.14,GREY,6)
    if m.detail:
        for j in range(8):
            m.beam((-33.8,1.4+j*4,9.6),(-37.2,1.4+j*4,7.65),.07,GREY,4)
        for j in range(6):
            m.beam((-6.9+j*4.5,31.2,11),(-6.9+j*4.5,36.2,8.6),.07,GREY,4)
        for y in (-2.4,1,4.4):
            m.wire((26.4,y,14.5),(33,y,5.6),.06,SILVER)


def build(m):
    north(m)
    south(m)
    eaves(m)
    atrium(m)
    canopies(m)
    for x,y in ((-29,-31.5),(-14,-31),(10,-31),(30.5,1),(4,33.5)):
        m.light(x,y,4.5,10,"ffbd76")
