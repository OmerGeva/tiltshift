"""360 Condominiums · Austin, Texas."""
from math import cos, pi, sin
from art import curtain, glass, lit, metal, mirror, pavers, rectangle, turf, warm, water
from architecture import arcade, facade

PLACE = {'name': '360 Condominiums',
 'at': [-97.74971081, 30.26744007],
 'angle': -16.96,
 'group': 'building',
 'order': 85,
 'view': [9.08, -5.71, 73.54, 17.58, 46, 80.96],
 'detail': 67,
 'replace': [[4.85, -3.45, 3, 3]],
 'anchor': [13.9, -39.8, 177.1]}

DECK = 28.1      # garage roof and pool deck
ROOF = 142.3     # main roof slab
FLOOR = (ROOF-DECK)/35
SHOULDER = DECK+8*FLOOR
CREST = 145.2    # tops of the concrete blades
BAY = 8.4        # one balcony stack and its pair of blades
FIRST = -29.2    # centre of the southernmost stack

PODIUM = [(-29.3,-41.4),(-10.1,-41.5),(-10.1,-38.9),(-2.3,-38.9),(-2.3,-35.5),(10.2,-35.5),
          (10.2,-36.7),(19.1,-36.7),(19.1,-39.3),(29.4,-39.3),(29.3,16),(28.1,35.9),(3,35.9),
          (3,33.8),(-9.3,33.8),(-9.4,19.3),(-12.7,19.3),(-12.7,10.7),(-11.1,10.7),
          (-11.3,-4.6),(-29,-4.6)]
BOW = [(2.2,-34),(3.7,-36.2),(4.9,-39.4),(8.9,-41.8),(13,-42.6),(15.9,-42.6),(19.9,-41.8),
       (22.8,-39.4),(24.1,-36.2),(25.8,-34)]
LOWER = BOW+[(26.6,32.6),(23.5,35.9),(19.3,35.9),(19.3,38.6),(10.8,39.5),(10.8,35.9),(4.9,35.9),(3,32.6)]
UPPER = BOW+[(26.3,2.6),(24.6,5.2),(22.3,10.6),(20.1,13.6),(17.7,16.7),(11.7,16.7),(8.9,13.6),
             (6.9,10.6),(4.4,5.2),(2.5,2.6)]


def garage(m, plan, z, top, rows, *, least=5, sides=None):
    """Deep parking slots in pale precast. The few lit bays match at both scales."""
    dark=glass("4a5357")
    rise=(top-z)/rows
    for i,w in enumerate(m.walls(plan)):
        if w.length<least or (sides is not None and i not in sides):
            continue
        n=max(1,round(w.length/4.3))
        step=w.length/n
        for j in range(rows):
            low=z+j*rise+.95
            if not m.detail:
                w.panel(w.length/2,low,w.length-1.5,1.42,dark,.06)
            for k in range(n):
                on=(i*5+j*7+k*3)%17==0
                if on or m.detail:
                    w.panel((k+.5)*step,low,step-1.25,1.42,warm("77746a") if on else dark,.09)


def blade(w, s, z, top, stone, wide=.78):
    """A concrete fin that wraps from the facade over the parapet."""
    w.box(s,z,wide,2.3,top-z,stone,-.2)


def balconies(w, s, z, floors, slab, rail, width=5, deep=1.62):
    """Canted slabs with open space between floors and a light metal guard."""
    m=w.model
    back,front=width/2,width*.3
    for j in range(1,floors):
        h=z+j*FLOOR
        if not m.detail:
            if j%2:
                w.panel(s,h-.1,width*.8,.62,slab,deep*.62)
            continue
        path=[(s-back,.03),(s-front,deep),(s+front,deep),(s+back,.03)]
        ring=[w.xy(*p) for p in path]
        m.quad(*[(*p,h+.02) for p in ring],slab)
        m.quad(*[(*p,h-.24) for p in ring[::-1]],slab)
        for a,b in zip(ring,ring[1:]):
            m.quad((*a,h-.24),(*b,h-.24),(*b,h+.06),(*a,h+.06),slab)
            m.quad((*a,h+.2),(*b,h+.2),(*b,h+1.08),(*a,h+1.08),rail)


def parapet(m, walls, z, top, stone):
    for w in walls:
        w.box(w.length/2,z,w.length+.1,.38,top-z,stone,-.13)


def wing(m, x, stone):
    """A sloping wall that climbs south toward the lantern."""
    a,b=x-.36,x+.36
    south,north,z,high,low=-41.7,-26.4,145.8,152.2,146.9
    for u,s in ((a,1),(b,-1)):
        face=[(u,north,z),(u,south,z),(u,south,high),(u,north,low)]
        m.quad(*(face if s>0 else face[::-1]),stone)
    m.quad((a,south,high),(b,south,high),(b,north,low),(a,north,low),stone)
    m.quad((a,south,z),(b,south,z),(b,south,high),(a,south,high),stone)
    m.quad((b,north,z),(a,north,z),(a,north,low),(b,north,low),stone)


def oval(x, y, rx, ry, angle, n=16):
    return [(x+rx*cos(t)*cos(angle)-ry*sin(t)*sin(angle),y+rx*cos(t)*sin(angle)+ry*sin(t)*cos(angle))
            for t in (2*pi*i/n for i in range(n))]


def pool_deck(m, stone):
    x,y,w,d=-19.75,-19.3,5.5,21.6
    m.box(x,y,DECK,w+1.1,d+1.1,.22,stone,top=water("4fb5bd"),bottom=False)
    for a,b,u,v in ((x-w/2-.27,y,.55,d+1.1),(x+w/2+.27,y,.55,d+1.1),
                    (x,y-d/2-.27,w,.55),(x,y+d/2+.27,w,.55)):
        m.box(a,b,DECK+.2,u,v,.16,"d8bd98",bottom=False)
    if m.detail:
        for i in range(9):
            for side in (-1,1):
                m.box(x+side*4.9,y-9.2+i*2.3,DECK+.28,1.9,.72,.24,"efe9dc",bottom=False)
    for i in range(5):
        for side in (-1,1):
            m.tree(x+side*6.8,y-9+i*4.5,DECK+.1,6.2+(i*3+side)%3*.6,"palm")
    # Raised beds screen the residences from the pool and continue north.
    for x,y,w,d,n in ((-5.8,-19.5,4.2,27,6),(-4.8,8,4.4,20,5),(-4.6,26.5,5.4,10,3)):
        m.box(x,y,DECK,w,d,.8,stone,top=turf("6f9552"),bottom=False)
        for i in range(n):
            m.tree(x+(i%2-.5)*1.3,y+((i+.5)/n-.5)*d,DECK+.75,3.8+i*7%4*.55,"oak")


def garden(m, stone):
    """Curving beds on the north shoulder, open to the sky."""
    z=SHOULDER
    m.prism(oval(12.1,24.6,8.2,5.9,1.05),z,z+.24,stone,turf("55803f"))
    m.prism(oval(20.8,22.2,7,3.5,1.25),z,z+.42,stone,turf("456f37"))
    m.prism(oval(20.1,22.6,4.6,1.35,1.25),z+.42,z+.5,"e6dcc6")
    m.box(15.1,35.9,z,5,2.8,.18,"cbb595",bottom=False)
    for x,y,h in ((8.6,27.6,3.1),(10.6,20.8,2.7),(12.8,29.8,3.4),(22.4,27.7,2.8),(21.4,16.8,2.6)):
        m.tree(x,y,z+.24,h,"dogwood")


def lantern(m, x, y, frame):
    """Two square glass tiers, a pyramid and a mast."""
    pane=warm("a9c6cc")
    a=pi/4
    m.column(x,y,145.8,2.75,11.2,pane,4,cap=False,phase=a)
    m.column(x,y,157,2.75,2.3,frame,4,upper=2.02,cap=False,phase=a)
    m.column(x,y,159.3,2.02,6.2,pane,4,cap=False,phase=a)
    m.column(x,y,165.5,2.2,2.1,frame,4,upper=.2,phase=a)
    m.column(x,y,167.5,.2,9.35,frame,5,upper=.07)
    for r,low,top,steps in ((2.75,145.8,157,4),(2.02,159.3,165.5,3)):
        for i in range(4):
            t=a+i*pi/2
            m.beam((x+r*cos(t),y+r*sin(t),low),(x+r*cos(t),y+r*sin(t),top),.17,frame,4)
        for j in range(steps+1 if m.detail else 0):
            ring=[(x+(r+.03)*cos(a+i*pi/2),y+(r+.03)*sin(a+i*pi/2)) for i in range(4)]
            for w in m.walls(ring):
                w.panel(w.length/2,low+j*(top-low)/steps-.11,w.length,.22,frame,.05)
                if j<steps:
                    w.panel(w.length/2,low+j*(top-low)/steps,.13,(top-low)/steps,frame,.04)
    m.column(x,y,176.8,.16,.3,lit("ff9776"),6)
    m.light(x,y,177.1,6,"ff7c59",True)
    m.light(x,y,161,9,"d9efe2")


def build(m):
    stone="e2dacb"
    cream="d6c9b2"
    pale=metal("c3ccca")
    rail=metal("939c9e")
    sky=mirror("5685a0")
    roof="dbd8ce"

    # Street level and seven parking levels.
    arcade(m,PODIUM,6.34,cream,curtain("49657a"),base=-3.3,bay=6.2)
    m.prism(PODIUM,6.34,DECK,cream,pavers("dccbb0"))
    garage(m,PODIUM,6.34,DECK,7)
    parapet(m,m.walls(PODIUM),DECK,29.35,stone)
    # Lower blocks step down to the corner on the north street.
    for x,y,w,d,top,rows in ((-3.2,35.5,12.2,3.4,13,2),(6.9,37.1,7.8,2.4,21.5,5),
                             (21.3,37.1,4,2.4,21.5,5),(15.05,37.6,8.5,3.4,DECK,7)):
        plan=rectangle(x,y,w,d)
        arcade(m,plan,6.34,cream,curtain("49657a"),base=-3.3,bay=4.2,sides={2})
        m.prism(plan,6.34,top,cream,roof)
        garage(m,plan,6.34,top,rows,least=3.5,sides={2})
    # The curved south face reaches the pavement on either side of the stair.
    arcade(m,BOW,6.34,cream,curtain("49657a"),base=-3.3,bay=4.2,sides=set(range(9))-{4})
    m.prism(BOW,6.34,DECK,cream,cap=False)
    garage(m,BOW,6.34,DECK,7,least=3,sides=set(range(9))-{4})
    # A shallow curved canopy shelters the corner entrance. No sign is drawn.
    canopy=[(6.2,-38.8),(8.4,-43),(12.7,-44.3),(16.2,-44.3),(20.5,-43),(24.1,-40.2),(23.4,-38.8)]
    m.prism(canopy,5.35,5.75,metal("8b9291"),bottom=True)
    pool_deck(m,stone)

    # One continuous glazed body to the shoulder, then the tapering tower.
    facade(m,LOWER,DECK,SHOULDER,sky,pale,bay=2.8,pier=.13,floors=8,belt=.3,cap=pavers("d5c7ae"))
    facade(m,UPPER,SHOULDER,ROOF,sky,pale,bay=2.8,pier=.13,floors=27,belt=.3,crown=stone,cap=roof)
    low,high=m.walls(LOWER),m.walls(UPPER)
    parapet(m,low[10:],SHOULDER,SHOULDER+1.2,stone)

    # Paired blades and canted balconies share an 8.4 m rhythm on both long faces.
    for k in range(8):
        top=CREST if k<4 else SHOULDER+2
        floors=35 if k<4 else 8
        y=FIRST+k*BAY
        for w,s in ((low[9],y+34),(low[-1],32.6-y)):
            for side in (-1,1):
                if y+side*3.05<32:
                    blade(w,s+side*3.05,DECK,top,stone)
            balconies(w,s,DECK,floors,stone,rail)
    # Broad blades frame the glazed north end.
    for w,s in ((high[12],.45),(high[12],high[12].length-.2),(high[14],.4),(high[14],high[14].length-.4),
                (high[16],.2),(high[16],high[16].length-.45)):
        blade(w,s,SHOULDER,CREST,stone,.95)
    for j in (13,15):
        balconies(high[j],high[j].length/2,SHOULDER,27,stone,rail,2.9,1.1)
    face=low[13]
    for s in (1.6,face.length-1.6):
        blade(face,s,DECK,SHOULDER+2,stone,.95)
    balconies(face,face.length/2,DECK,8,stone,rail,4,1.3)
    garden(m,stone)

    # Roof edge, raised south deck and the two rising walls.
    parapet(m,[m.wall((26.02,-22.6),UPPER[10]),high[10],high[18],m.wall(UPPER[19],(2.32,-22.6))],ROOF,143.4,stone)
    parapet(m,high[11:18],ROOF,144.7,stone)
    m.prism(BOW+[(26.02,-22.6),(2.32,-22.6)],ROOF,145.8,stone,roof)
    parapet(m,high[:3]+high[6:9],145.8,146.7,stone)
    for x in (9.2,18.9):
        wing(m,x,stone)
    for j in (3,5):
        w=high[j]
        w.box(w.length/2,145.8,w.length,.5,6.3,stone,-.27)

    # The glazed stair makes a slim lit prow below the lantern.
    prow=[(13,-42.55),(14.45,-44.2),(15.9,-42.55)]
    m.prism(prow,-3.3,152.2,glass("6f8f9b"),stone)
    for w in m.walls(prow)[:2]:
        for j in range(42):
            w.panel(w.length/2,5.6+j*3.45,w.length-.45,2.2,warm("aab5ac"),.05)
    lantern(m,14.1,-39.4,pale)

    # Penthouse, air handler and duct, following their survey heights.
    m.box(11.5,-8.1,ROOF,7.9,14,6.1,"e4e0d5",bottom=False)
    m.box(22.3,-4.8,ROOF,3,13.6,2.7,metal("c2b8a5"),bottom=False)
    m.box(18.7,-3.6,ROOF,1.3,14.6,1.7,metal("a9b3b6"),bottom=False)
    if m.detail:
        m.box(20.1,-11.2,ROOF+.2,1.6,1.3,1.4,metal("a9b3b6"),bottom=False)
        for x,y in ((9.9,-3.6),(12.4,-11)):
            m.box(x,y,148.4,1.5,1.5,.45,metal("8e999c"))
        for i in range(4):
            m.box(22.3,-9.9+i*3.4,ROOF+2.7,1.9,1.9,.3,metal("7f8b8f"),bottom=False)
