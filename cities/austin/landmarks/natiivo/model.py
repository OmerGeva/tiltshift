"""Natiivo Austin · Austin, Texas."""
from math import pi, sin
from art import curtain, glass, metal, pavers, rectangle, turf, water, window

PLACE = {'name': 'Natiivo Austin',
 'at': [-97.73887492, 30.25640282],
 'angle': -16.74,
 'group': 'building',
 'order': 96,
 'view': [1.5, -1, 53, 18.05, 60, -101],
 'detail': 67,
 'replace': [[-0.0, -0.0, 3, 3]],
 'anchor': [-4, 5, 103.8]}

DECK=28.85      # tenth-floor garden
LOW=33.49       # underside of the residential floors
ROOF=98.34      # pool terrace
FLOORS=22
RISE=(ROOF-LOW)/FLOORS

BROWN="54443f"
TAUPE="98877a"
TAN="cbb49c"
WHITE="eef0ee"
CONCRETE="cfccc3"
TIMBER="a87d5b"
RAIL=glass("b7cfd6")


def box(m,x0,x1,y0,y1,z0,z1,tint,top=None,bottom=False):
    m.box((x0+x1)/2,(y0+y1)/2,z0,x1-x0,y1-y0,z1-z0,tint,top=top,bottom=bottom)


def balconies(m,wall,a,b,deep,ends=True):
    """Pale slab edges with a glass guard, one per floor between a and b."""
    s,w=(a+b)/2,b-a
    for j in range(FLOORS):
        z=LOW+j*RISE
        if not m.detail:
            wall.panel(s,z,w,.95,"c3cbcc",deep)
            continue
        wall.box(s,z,w,deep,.26,WHITE,deep/2)
        wall.panel(s,z+.26,w,.86,RAIL,deep-.06)
        wall.panel(s,z+1.12,w,.1,WHITE,deep-.03)
        if ends:
            for q in (a,b):
                p=[wall.xy(q,.05),wall.xy(q,deep-.06)]
                if q==b:
                    p.reverse()
                m.wall(*p).panel(deep/2,z+.26,deep-.12,.96,RAIL,0)


def white_grid(m,wall,a,b,out,bay=1.5):
    """Window wall with bright floor lines and slim uprights."""
    s,w=(a+b)/2,b-a
    for j in range(FLOORS+1):
        if m.detail or not j%2:
            wall.panel(s,LOW+j*RISE-(.56 if j==FLOORS else 0),w,.56,WHITE,out+.12)
    n=round(w/bay)
    for j in range(n+1):
        if m.detail or j in (0,n):
            wall.panel(a+.09+(w-.18)*j/n,LOW,.18,ROOF-LOW,WHITE,out+.07)


def stagger(m,wall,a,b,z,rows,rise,tint,seed=0):
    """Opaque panels that step sideways from floor to floor."""
    unit=(b-a)/8
    shift=(4,4,3,4,5,5,4,3,4,5,4,4,5,3)
    size=(2,3,3,2,2,1,3,3,2,2,3,2,1,3)
    for j in range(rows):
        k=(j+seed)%14
        n=min(size[k],7-shift[k])
        wall.panel(a+unit*(shift[k]+n/2),z+j*rise,unit*n,rise,tint,.12)


def ripple(m,wall,a,b,z,top):
    """Bent metal fins over the garage. Openings travel along the wall in waves."""
    wall.panel((a+b)/2,z,b-a,top-z,"5d5049",.05)
    n=round((b-a)/(.62 if m.detail else 1.9))
    step=(b-a)/n
    rows=7 if m.detail else 2
    h=(top-z)/rows
    def twist(i,j):
        s=i*step
        wave=sin(s*.83+j*.35)+.75*sin(s*.31-j*.8+1.2)
        return max(0,min(1,.42*wave+.12))
    for i in range(n):
        for j in range(rows):
            low,high=twist(i,j),twist(i,j+1)
            u=a+i*step
            v,w=u+step*(.96-.56*low),u+step*(.96-.56*high)
            m.quad(wall.pt(u,z+j*h,.12),wall.pt(v,z+j*h,.12+.42*low),
                   wall.pt(w,z+(j+1)*h-.07,.12+.42*high),wall.pt(u,z+(j+1)*h-.07,.12),
                   TAN if (i+j)%5 else "bda48b")


def awning(m,wall,a,b,z,deep):
    """Folded, ribbed canopy over a shopfront."""
    mid=a+(b-a)*.6
    p,q,r=wall.pt(a,z+.9,.1),wall.pt(mid,z+1.1,.1),wall.pt(b,z+.55,.1)
    u,v,w=wall.pt(a+.5,z+.35,deep*.8),wall.pt(mid,z,deep),wall.pt(b,z+.3,deep*.62)
    drop=lambda k:(k[0],k[1],k[2]-.18)
    for c,d,e,f in ((p,u,v,q),(q,v,w,r)):
        m.quad(c,d,e,f,"7b6352")
        m.quad(*map(drop,(f,e,d,c)),TIMBER)
        m.quad(drop(d),drop(e),e,d,BROWN)


def podium(m):
    base=rectangle(-.08,.1,37.27,39.71)
    m.prism(base,-3.4,DECK,TAUPE,cap=pavers("c5b9a6"))
    south,east,north,west=m.walls(base)
    # East Avenue: rippled screen on either side of the brown shaft.
    ripple(m,east,1.1,25.0,6.9,27.35)
    ripple(m,east,37.45,39.0,6.9,27.35)
    # Lobby, café and garage entry below it.
    east.panel(19.85,.1,39.5,5.35,"5a4d47",.06)
    east.panel(4.1,.1,6.0,4.1,"302f31",.12)
    lobby,dark=window("a08a70"),glass("48575d")
    for a,b,n in ((9.3,24.3,8),(27.0,36.0,5)):
        w=(b-a)/n
        for j in range(n):
            east.panel(a+(j+.5)*w,.3,w-.14,4.1,lobby if j in (1,2,5) else dark,.14)
    for s in (8.4,25.3,37.4):
        east.panel(s,.1,1.3,5.1,TIMBER,.16)
    awning(m,east,13.8,24.6,4.75,2.5)
    awning(m,east,26.6,37.0,4.75,3.0)
    if m.detail:
        for s in (12,17,22,29,34):
            m.light(*east.xy(s,1.3),3.9,3.2,"ffc689")
    # Plain metal corner facing the garden court, then open parking decks.
    for wall,panel,decks in ((south,(20.2,37.0),(1.2,19.2)),
                             (north,(.3,7.4),(8.6,35.8)),(west,None,(1.4,38.2))):
        if panel:
            a,b=panel
            wall.panel((a+b)/2,5.6,b-a,DECK-6.3,TAN,.09)
            if m.detail:
                for j in range(1,6):
                    wall.panel(a+(b-a)*j/6,5.6,.07,DECK-6.3,TAUPE,.13)
                for z in (11.3,17,22.7):
                    wall.panel((a+b)/2,z,b-a,.07,TAUPE,.13)
        a,b=decks
        wall.panel((a+b)/2,-3.3,b-a+1.8,DECK+3.2,CONCRETE,.09)
        for j in range(8):
            wall.panel((a+b)/2,5.0+j*2.93,b-a,1.42,"4b4e52",.15)
        if m.detail:
            n=round((b-a)/8.5)
            for j in range(1,n):
                wall.panel(a+(b-a)*j/n,3.4,.65,DECK-4.6,CONCRETE,.21)
    # Continuous parapet and glass guard.
    for i,w in enumerate((south,east,north,west)):
        runs=((0,25.4),(37.1,w.length)) if i==1 else ((0,w.length),)
        for a,b in runs:
            w.box((a+b)/2,DECK-.5,b-a,.3,.85,TAUPE,-.05)
            w.panel((a+b)/2,DECK+.35,b-a,.8,RAIL,-.05)
            if m.detail:
                w.box((a+b)/2,DECK+1.13,b-a,.09,.09,WHITE,-.05)


def garden(m):
    """Lawns and planters south and west of the tenth-floor lounge."""
    lawn=turf("7fa457")
    for x0,x1,y0,y1 in ((-16.6,-5.2,-18.1,-11.2),(-1.8,11.6,-18.1,-13.0)):
        box(m,x0,x1,y0,y1,DECK,DECK+.18,"b8ad9d",top=lawn)
    box(m,-17.2,-15.4,-7.5,15.5,DECK,DECK+.6,"8e8274",top=turf("6b9150"))
    for i,(x,y) in enumerate(((-14.6,-16.4),(-9.1,-17),(-6.8,-12.8),(1.2,-16.9),(7.3,-17.2),
                              (-16.3,-4),(-16.3,4.5),(-16.3,12.5))):
        m.tree(x,y,DECK+.18,2.7+i*7%4*.4,"oak")
    box(m,-4.9,-2.1,-18,-12.6,DECK+2.7,DECK+2.9,BROWN,bottom=True)
    if m.detail:
        for x in (-4.7,-2.3):
            for y in (-17.8,-12.8):
                m.box(x,y,DECK,.16,.16,2.7,BROWN)


def tower(m):
    pane=curtain("456a7e")
    recess=curtain("3c4b55")
    # Timber and glass lounge under the overhang, with exposed columns.
    lounge=rectangle(.8,2.6,23.2,21.6)
    m.prism(lounge,DECK,LOW,glass("455a64"),cap=False)
    for w in m.walls(lounge):
        n=round(w.length/5.2)
        for j in range(n):
            w.panel(w.length*(j+.3)/n,DECK,1.9,LOW-DECK,TIMBER,.09)
    for x,y in ((14.6,-9.3),(14.6,-1.5),(9,-9.3),(4,-9.3),(-10,-8),(-10,.5),(-10,8.6),(-10,14.8)):
        m.column(x,y,DECK,.42,LOW-DECK,CONCRETE,8 if m.detail else 5,cap=False)

    # Brown-framed body behind the street volumes.
    body=rectangle(1.4,3.5,24.8,25.0)
    m.prism(body,LOW,ROOF,recess,cap=pavers("d5cbbb"))
    m.cap(body[::-1],LOW,"b9ad9c")
    south,_,north,west=m.walls(body)
    tall=ROOF-LOW
    def strip(w,a,b,tint,out=.08):
        w.panel((a+b)/2,LOW,b-a,tall,tint,out)
    def pier(w,s,width,deep=1.15):
        w.box(s,LOW,width,deep,tall+.5,BROWN,deep/2)
    for w,glazed,tans,loggias,piers in (
        (south,(0,3.8),(3.8,6.0),((6.5,9.1),(9.6,12.2)),(6.25,9.35,12.9)),
        (north,(21,24.8),(18.6,21),((12.7,15.2),(15.7,18.2)),(12.45,15.45,18.4)),
        (west,(9.6,15.4),(0,3.4),((4.1,9.1),(15.9,20.9)),(3.75,9.35,15.65,21.25))):
        strip(w,*glazed,pane)
        strip(w,*tans,TAN,.16)
        if w is west:
            strip(w,21.6,25,TAN,.16)
        for s in piers:
            pier(w,s,1.1 if s==12.9 else .5)
        for a,b in loggias:
            balconies(m,w,a,b,1.0,ends=False)
        if m.detail:
            for j in range(1,FLOORS):
                z=LOW+j*RISE
                w.panel(sum(glazed)/2,z,glazed[1]-glazed[0],.28,TAUPE,.15)
                w.panel(sum(tans)/2,z,tans[1]-tans[0],.13,TAUPE,.22)
                if w is west:
                    w.panel(23.3,z,3.4,.13,TAUPE,.22)
    if m.detail:
        for j in range(1,FLOORS):
            north.panel(9.3,LOW+j*RISE,5.8,.28,TAUPE,.15)
        for s in (7.8,9.3,10.8):
            north.panel(s,LOW,.1,tall,TAUPE,.13)
    # Small open balconies turn the lakeward corners.
    balconies(m,south,.1,2.5,1.15)
    balconies(m,north,22.3,24.7,1.15)

    # Glassy south-east volume. Its balcony stack and window bay share one line.
    light=rectangle(9.05,-3.65,11.9,13.7)
    m.prism(light,LOW,ROOF,pane,cap=pavers("d5cbbb"))
    m.cap(light[::-1],LOW,"d9d5cb")
    s,e,_,w=m.walls(light)
    white_grid(m,s,0,11.9,0)
    white_grid(m,w,12.1,13.7,0)
    e.box(10.4,LOW,6.6,1.4,tall,pane,.7,top=WHITE)
    white_grid(m,e,7.1,13.7,1.4,1.1)
    balconies(m,e,.05,7.1,1.4)
    # Shadowed balcony slot between the pale volume and the street shaft.
    front=m.wall((14.95,3.2),(14.95,5.9))
    m.box(13.9,4.55,LOW,2.0,2.7,tall,recess,top=TAUPE)
    front.panel(.35,LOW,.7,tall,TIMBER,.08)
    balconies(m,front,.02,2.68,1.2,ends=False)

    # The brown shaft meets East Avenue and interrupts the garage screen.
    top=ROOF+1.3
    shaft=rectangle(13.1,11.45,11.4,11.1)
    m.prism(shaft,5.45,top,BROWN,cap="cbc6bb")
    m.cap(shaft[::-1],5.45,BROWN)
    e=m.walls(shaft)[1]
    rows=30
    z=ROOF-rows*RISE+.35
    a,b=1.35,9.75
    e.panel((a+b)/2,z,b-a,rows*RISE,curtain("527990"),.06)
    stagger(m,e,a,b,z,rows,RISE,TAN)
    for j in range(rows+1):
        if m.detail or not j%2:
            e.panel((a+b)/2,z+j*RISE-.17,b-a,.34,BROWN,.2)
    if m.detail:
        for j in range(1,8):
            e.panel(a+(b-a)*j/8,z,.08,rows*RISE,BROWN,.17)
    # Its return above the podium carries a last stack of balconies.
    n=m.walls(shaft)[2]
    n.panel(7.7,LOW,4.8,tall,recess,.07)
    balconies(m,n,5.4,10,1.3)


def crown(m):
    """Pool deck, timber penthouse and the open steel corner frame."""
    # Guard follows the exposed roof edges.
    for p,q in (((-11,16),(-11,-9)),((-11,-9),(3.1,-9)),((3.1,-10.5),(15,-10.5)),
                ((15,-10.5),(15,3.2)),((7.4,16),(-11,16))):
        w=m.wall(p,q)
        w.box(w.length/2,ROOF,w.length,.16,.3,WHITE,-.12)
        w.box(w.length/2,ROOF+.3,w.length,.07,.85,RAIL,-.12,top=WHITE)
    # Pool runs north to south on the western half.
    box(m,-7.5,-1.7,-2.4,7.4,ROOF,ROOF+.22,"e9e2d3")
    box(m,-6.7,-2.5,-1.5,6.5,ROOF+.22,ROOF+.4,"f3efe4",top=water("55bfc9"))
    m.light(-4.6,2.5,ROOF+1.4,6,"7edcee")
    box(m,-10.5,-9.7,-7.5,14.5,ROOF,ROOF+.6,"8e8274",top=turf("6f9552"))
    if m.detail:
        for j in range(6):
            y=-1.1+j*1.45
            m.box(-8.6,y,ROOF+.02,1.8,.7,.34,"f4eee0")
            m.box(-9.25,y,ROOF+.36,.5,.7,.28,"f4eee0")
        for x in (-7.6,-4.5,-1.4):
            box(m,x-1.2,x+1.2,10.8,13.4,ROOF+2.5,ROOF+2.64,WHITE,bottom=True)
            for dx in (-1.05,1.05):
                for y in (10.95,13.25):
                    m.box(x+dx,y,ROOF,.12,.12,2.5,BROWN,bottom=False)
            m.box(x,12.3,ROOF,1.8,1.3,.45,"efe6d5",bottom=False)
    # Club room and lift overrun.
    room=rectangle(6.2,4.2,11.0,14.8)
    head=ROOF+4.35
    m.prism(room,ROOF,head,TIMBER,cap="e4e1d9")
    for w,a,b in zip(m.walls(room),(1.2,1,.8,2),(6.4,5.6,5,11)):
        w.panel((a+b)/2,ROOF+.25,b-a,3.0,curtain("4c6673"),.1)
        if m.detail:
            n=round((b-a)/1.5)
            for j in range(n+1):
                w.panel(a+(b-a)*j/n,ROOF+.25,.1,3.0,BROWN,.16)
    box(m,-1.1,1.0,-1.8,9.6,ROOF+3.2,ROOF+3.45,BROWN,bottom=True)
    # Rooftop plant sits on the shaft behind its parapet.
    screen=metal("a7aaa7")
    box(m,12.6,17.6,7.2,11.4,ROOF+1.3,ROOF+2.5,screen,top="8b9090")
    if m.detail:
        for x,y in ((13.9,9.3),(16.3,9.3)):
            m.column(x,y,ROOF+2.5,.8,.2,"5b6365",10)
        for x in (13.4,15.2,17):
            m.box(x,14.2,ROOF+1.3,1.2,2.1,.8,screen,top="8b9090",bottom=False)
    # Open trellis at the south-east corner, carried by tall blades.
    steel=metal("4b4441")
    z=103.36
    for y in (-10.3,-3.4):
        box(m,3.3,14.9,y-.16,y+.16,z,z+.38,steel,bottom=True)
    for x in (3.45,14.75):
        box(m,x-.16,x+.16,-10.14,-3.56,z,z+.38,steel,bottom=True)
    n=6 if m.detail else 3
    for j in range(n):
        x=3.45+j*(6.6/(n-1))
        m.box(x,-10.62,ROOF-4.4,.2,.42,z-ROOF+4.4,steel)
    m.box(14.75,-10.3,ROOF,.26,.26,z-ROOF,steel,bottom=False)
    m.box(14.75,-3.4,ROOF,.26,.26,z-ROOF,steel,bottom=False)
    for j in range(11 if m.detail else 4):
        y=-9.75+j*(5.8/(10 if m.detail else 3))
        box(m,3.61,14.59,y-.07,y+.07,z+.06,z+.3,steel,bottom=True)


def build(m):
    podium(m)
    garden(m)
    tower(m)
    crown(m)
    with m.drape():
        for y in (-7.6,-.4,6.4):
            m.tree(22.3,y,0,5.1,"oak")
