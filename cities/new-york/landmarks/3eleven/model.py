"""3ELEVEN at West 29th. Street-aligned metres, avenue to the right."""
from random import Random
from art import glass, metal, glow, water, rectangle, leaf

SITE = [(-105,-31), (15.5,-31), (15.5,30), (-16,30), (-16,0), (-105,0)]
PLACE = dict(name="3ELEVEN", at=[-74.00436,40.75309], angle=-29, group="tower",
             view=[-8,-4,107,17.27,57,-27], detail=75, replace=[SITE])

INK = metal("24394d")
PEARL = metal("d3e0e4")
SLATE = metal("566778")
STONE = "dbd2bf"
WARM = glow("d29453")
COOL = glow("81b5d8")


def grid(m, a, b, base, top, bays, pairs, pale=False):
    """Primary two-storey frames over continuous glazing and thinner floor edges."""
    w = m.wall(a,b)
    lights = Random(int(a[0]*117+a[1]*91+base*10))
    span = w.length / bays
    step = (top-base) / pairs
    frame = PEARL if pale else INK
    for i in range(bays+1):
        s = max(.24,min(w.length-.24,i*span))
        if m.detail:
            w.box(s,base,.47,.32,top-base,frame,.13)
        else:
            w.panel(s,base,.55,top-base,frame,.17)
    if m.detail:
        for i in range(bays):
            for j in range(1,5):
                w.panel((i+j/5)*span,base,.095,top-base,SLATE,.09)
    for k in range(pairs):
        z = base+k*step
        w.panel(w.length/2,z,w.length,.55,frame,.21)
        if m.detail:
            w.panel(w.length/2,z+step/2,w.length,.37,
                    metal("90afbf") if pale else SLATE,.12)
        for i in range(bays):
            # An apartment can occupy several contiguous panes within a bay.
            seed = lights.randrange(101)
            if seed < 46:
                width = 2 if seed%3 else 3
                s = (i+(seed%(6-width)+width/2)/5)*span
                w.panel(s,z+.73+(seed%2)*step/2,width*span/5-.34,2.05,
                        (COOL, WARM, glow("819ba2"), glow("ecbe8f"))[seed%4],.065)


def podium(m):
    m.prism(SITE,-.6,19,glass("344b5b"),cap="b7aa96")
    for w,n in zip(m.walls(SITE),[14,7,3,3,10,3]):
        width = w.length/n
        for i in range(n):
            s = (i+.5)*width
            w.box(s-width/2+.38,0,.76,.65,19,STONE,.23)
            if m.detail:
                for j in range(1,4):
                    w.panel(s+width*(j-2)/4+.35,0,.15,19,INK,.12)
                for z in (9.6,15.8):
                    w.panel(s,z,width,.64,INK,.17)
            w.panel(s+.36,.55,width-.99,4.85,WARM if i%3 else COOL,.07)
        for z in (6,12,18.35):
            w.box(w.length/2,z,w.length,.66,.65,STONE,.25)
    # Corner lobby and the low shelter over its doors.
    m.box(5.3,-21,6.6,22,22,.7,INK)
    m.box(6.2,-21.3,7.3,20.4,21,11.75,glass("86afc4"),bottom=False)
    grid(m,(16.4,-31.8),(16.4,-10.8),7.3,19,2,2,True)
    grid(m,(-4,-31.8),(16.4,-31.8),7.3,19,2,2,True)
    m.box(16.6,-17,3.6,3.2,9,.36,INK)
    m.box(17,-17,3.46,2.6,8.8,.14,WARM)
    if m.detail:
        for y in (-21,-18.3,-15.7,-13):
            m.column(16.4,y,0,.14,3.46,INK,8)
        m.light(17,-17,3.2,8,"ffc782",False)


def deck(m):
    m.box(-75,-20,19,25,9,.24,PEARL)
    m.box(-75,-20,19.24,24,8,.1,water("34bace"))
    m.box(-78,-6,19,38,8,.24,"799052")
    for w in m.walls(rectangle(-75,-15.5,59,30)):
        w.box(w.length/2,19,w.length,.26,1,SLATE)
    if m.detail:
        for i in range(9):
            x = -93+4*i
            m.box(x,-11,19,3.7,1.4,.7,STONE)
            m.box(x,-11,19.7,3.4,1.2,.8,leaf("57763d"))
            m.box(x,-27,19,1.3,2.8,.46,"fff2d7")
        for x in (-95,-89,-83,-77):
            m.box(x,-6,22.3,5,4,.25,STONE)
            for dx in (-2.3,2.3):
                for dy in (-1.8,1.8):
                    m.box(x+dx,-6+dy,19.24,.16,.16,3.06,PEARL)


def build(m):
    podium(m)
    deck(m)
    # A recessed apron under the dark shaft and a projecting silver return.
    m.box(-1,1,19,23,49,2.8,glass("233749"),top=False,bottom=False)
    tower = rectangle(-1,1,26,54)
    m.prism(tower,21.8,194.2,glass("547d99"),cap=False,bottom=True)
    wing = [(-45,-30),(15,-30),(15,-11),(-14,-11),(-14,-4),(-45,-4)]
    m.prism(wing,19,131,glass("86afc4"),cap="b8bcb9")
    for a,b,n in [(wing[0],wing[1],7),(wing[1],wing[2],2),
                  (wing[2],(12,-11),1),(wing[4],wing[5],4),(wing[5],wing[0],3)]:
        grid(m,a,b,19,131,n,18,True)
    # Below the terrace, only the exposed portions of the tall slab need frames.
    grid(m,(12,-11),(12,28),21.8,131,4,17)
    grid(m,(-14,28),(-14,-4),21.8,131,4,17)
    grid(m,(12,28),(-14,28),21.8,131,3,17)
    for w,n in zip(m.walls(tower),(3,6,3,6)):
        grid(m,w.a,w.b,131,194.2,n,10)
        w.box(w.length/2,130.5,w.length,.65,.65,INK,.22)
    # Rail follows the exposed terrace, returning to the shaft on each side.
    terrace = [(-14,-4),(-45,-4),(-45,-30),(15,-30),(15,-11),(12,-11)]
    for a,b in zip(terrace,terrace[1:]):
        w = m.wall(a,b)
        w.box(w.length/2,131,w.length,.35,1.1,PEARL)
    m.box(-30,-17,131,19,14,.23,"b89778")
    for x in (-40,-21):
        m.box(x,-17,131,2,18,.76,STONE)
        m.box(x,-17,131.76,1.7,17,.75,leaf("65834c"))
    if m.detail:
        for x in (-36,-32,-28,-24):
            m.box(x,-21,131.23,1.8,3,.58,"e7dbca")
        for y in (-9,-15,-21):
            m.light(-16,y,132,5,"ffbf78",True)
    # Inset mechanical court behind a continuous screened crown.
    m.prism(tower,194.2,210.7,metal("638299"),cap="394959")
    for w,n in zip(m.walls(tower),(3,6,3,6)):
        for i in range(n+1):
            w.panel(max(.24,min(w.length-.24,i*w.length/n)),194.2,.48,16.5,INK,.14)
        for j in range(1 if not m.detail else 12):
            w.panel(w.length/2,195+j*1.23,w.length,.22,SLATE,.09)
        w.box(w.length/2,209.3,w.length,.6,1,INK,.18)
        w.box(w.length/2,210.7,w.length,.5,1,SLATE)
    m.box(-2,3,210.7,14,26,1.5,SLATE,top="93a1a6")
    if m.detail:
        for y in (-6,1,8):
            m.box(-2,y,212.2,11,4,.23,SLATE)
            for i in range(6):
                m.box(-2,y-1.7+i*.65,212.43,11,.27,.15,PEARL)
        for y in (-19,21):
            for x in (-7,4):
                m.box(x,y,210.7,8,7,.65,metal("89989f"))
                m.column(x,y,211.35,2.7,.25,INK,12)
