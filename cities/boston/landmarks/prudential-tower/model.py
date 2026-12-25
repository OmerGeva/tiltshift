"""The Pru. Staggered spandrel curtain wall on white piers, a recessed terrace,
the oversailing glazed crown, cooling fans and the guyed radio mast."""
from art import rectangle, curtain, glass, lit, washed, metal, warm
from details import aerial

PLACE = dict(name="Prudential Tower", group="tower", order=3,
             at=[-71.0825274,42.3471586],angle=20.22,view=[0,0,133,16.78,61,-166],
             replace=[[0,0,55,61]],detail=38)
ALUMINIUM="cad3d2"
MULLION="cdd1cb"
SPANDREL="bdc4bb"
PIER="8f9795"
CHECK="858e88"
LOUVRE="3c464a"
STONE="dddcd1"
GLASS=curtain("6b8d97")
EDGE="465766"
LANTERN=lit("e1f9ff")
# The curtain material draws its rooms on this storey grid. Spandrels sit on
# the storey lines, so they never cut through a lit room.
STOREY=4.07
BAND=1.72
BELTS=(10,20,30,40)


def occupied(face,floor,bay):
    return (bay*7+floor*5+face*11+bay*bay*3)%10<4


def lobby(m,body):
    """Tall glazed base set back behind the perimeter piers."""
    m.box(0,0,0,39.6,48.4,16.1,glass("4b606b"))
    for i,w in enumerate(m.walls(body)):
        bays=4 if i%2==0 else 5
        for j in range(bays):
            w.box(.8+(w.length-1.6)*j/bays,0,1.5,1.5,16.1,STONE,-.8)
    for i,w in enumerate(m.walls(rectangle(0,0,39.6,48.4))):
        n=12 if i%2==0 else 15
        for j in range(n):
            if occupied(i,0,j):
                w.panel((j+.5)*w.length/n,.35,w.length/n-.35,4.3,warm("9bb0b3"),.06)
        if m.detail:
            w.panel(w.length/2,5.1,w.length,.55,STONE,.09)
            for j in range(n+1):
                w.panel(w.length*j/n,0,.2,16.1,ALUMINIUM,.12)


def shaft(m,body):
    m.prism(body,16,211,GLASS,cap=STONE,bottom=True)
    for i,w in enumerate(m.walls(body)):
        mid=w.length/2
        for k in range(4,52):
            z=max(16,k*STOREY-BAND/2)
            w.panel(mid,z,w.length,k*STOREY+BAND/2-z,SPANDREL,.06)
        for k in BELTS:
            w.panel(mid,k*STOREY+BAND/2,w.length,STOREY-BAND,LOUVRE,.07)
        # Three narrow lights make a module: one dark pier strip and two panes.
        count=21 if i%2==0 else 25
        step=w.length/count
        if m.detail:
            for j in range(count):
                s=(j+.5)*step
                w.panel(s,16,.62,194.4,PIER,.1)
                w.box(s+.38,16,.16,.26,195,MULLION,.08)
                for k in range(5,52):
                    w.panel(j*step+(.36 if j==0 else 0),k*STOREY-BAND/2,.72,BAND,CHECK,.1)
        else:
            n=count//2
            for j in range(n):
                w.panel((j+.5)*w.length/n,16,1.05,194.4,PIER,.12)
        w.box(0,16,.42,.42,195,MULLION,.02)
        w.box(mid,210.2,w.length+.2,.4,.75,STONE,.08)


def terrace(m,deck):
    # The outer walk is one level below the glazed viewing room.
    m.box(0,0,210.82,45.68,54.47,1.29,ALUMINIUM,top="bca993")
    m.box(0,0,212,34.9,43.5,5.56,glass("324d61"))
    m.sides(deck,212.1,deck,213.63,glass("90bdce"))
    m.edge(deck,213.63,.176,metal("d3f5fe"))
    if m.detail:
        for w in m.walls(deck):
            for j in range(14):
                w.box((j+.5)*w.length/14,212,.115,.14,1.76,EDGE)
                if j%2:m.light(*w.xy((j+.5)*w.length/14,-2.2),213,6.5,"81baff")


def crown(m):
    room=rectangle(0,0,41.91,50.26)
    m.prism(room,217.6,225.85,washed("5c8392"))
    # Pale slabs above and below, each with a slim continuous light.
    for z,h,w,d in ((216.89,.81,42.49,50.75),(225.7,.84,42.53,50.98)):
        m.box(0,0,z,w,d,h,STONE)
        for face in m.walls(rectangle(0,0,w,d)):
            face.panel(face.length/2,z+.27,face.length,.27,LANTERN,.05)
    for i,w in enumerate(m.walls(room)):
        n=20 if i%2==0 else 24
        step=w.length/n
        # Blank fascia above the viewing windows on the two long faces.
        long_side=i%2==1
        for j in range(n):
            if occupied(i,51,j):
                w.panel((j+.5)*step,217.85,step-.3,2.1 if long_side else 7.4,warm("8fb0b8"),.06)
        if m.detail:
            for j in range(n+1):
                w.box(w.length*j/n,217.6,.2,.28,8.2,"e0eeeb",.041)
            w.panel(w.length/2,220.05,w.length,.22,"e0eeeb",.2)
        if long_side:
            w.panel(w.length/2,220.27,37.6,5.1,glass("35505d"),.24)


def fan(m,x,y,z):
    m.box(x,y,z,5,5.2,.75,"c8c6b9")
    m.column(x,y,z+.75,2.12,.28,"3d4648",12 if m.detail else 8)
    if m.detail:
        for a in (.3,1.35,2.4):
            m.box(x,y,z+1.04,3.7,.5,.08,"dcd5b4",a)
        m.column(x,y,z+1.12,.45,.16,"e6e1cb",6)


def roof(m):
    m.box(0,0,226.5,40.4,48.8,.12,"98978f")
    m.box(0,-.47,226.49,22.54,34.14,4.16,"7f8a8e",top="9a9b95")
    # Long plant enclosures on the east and south, separate units on the west.
    m.box(14,0,226.55,4.1,22,2.8,"c9cac2")
    m.box(1,-20.6,226.55,17,3.7,2.5,"bfc1ba")
    m.box(-14.2,7.4,226.55,3.7,6.4,2.8,"d2d1c8")
    m.box(-14.2,-4.6,226.55,3.7,10.6,2.2,"a3a8a5")
    for y in (10.1,-11.3):
        for x in (-7.6,-1.9,3.8):
            fan(m,x,y,230.65)
    for s in (-1,1):
        m.column(10*s,-17.5,226.5,.29,13,ALUMINIUM,5)
    if m.detail:
        for x in range(6):
            for y in (18.9,21.3):
                m.box(-9.5+x*3.1,y,226.6,2.3,1.7,1.3,"d9d9d1",top="59615f")
        m.box(9.2,0,230.65,2.6,30,.55,"868983")
        for x in (-17,17):
            for y in (-21,21):
                m.column(x,y,226.5,.46,4.4,EDGE,6)
                m.light(x,y,231,5.2,"ff5752",True)
                m.wire((.68,-.46,259),(x,y,227.2),.035,"8f9a9d")
        for j in range(7):
            for x in (-19.6,19.6):
                m.column(x,-18+6*j,226.5,.09,2.2+(j*5%3)*.8,"d8dad5",4)
    aerial(m,0.68,-.46,230.36,46.14,2.38)


def build(m):
    body=rectangle(0,0,45.32,54.12)
    lobby(m,body)
    shaft(m,body)
    terrace(m,body)
    crown(m)
    roof(m)
