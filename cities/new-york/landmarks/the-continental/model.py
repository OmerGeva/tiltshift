"""The Continental, with the avenue at local +X and 32nd Street at +Y."""
from random import Random
from art import glass, metal, window, leaf, rectangle

PLACE = dict(name="The Continental", at=[-73.989247, 40.748483], angle=-29,
             group="building", view=[-2, 0, 83, 17.48, 54, -105],
             replace=[[-3.4, -6.9, 8, 8]], detail=72)

SILL = metal("98afb9")
JOINT = metal("3f6178")
SASH = metal("567f96")
STEEL = metal("385362")
SILVER = metal("dae3e5")
SCREEN = metal("eceeec")
BAND = glass("9fbcb8")
DARK = glass("263c47")
GRAVEL = "bdb5a5"
WELL = "5f6260"
BASE = [(-21,-45), (-8,-45), (-8,-15), (22,-15), (22,13.6), (-21,13.6)]
NORTH = [(-21,-7.8), (-16,-7.8), (-16,7.3), (5,7.3), (5,9.4), (-21,9.4)]
SOUTH = [(-6.3,-15), (12,-15), (12,-4.6), (10,-4.6), (10,-7.8), (-6.3,-7.8)]
CORE = [(-16,-7.8), (10,-7.8), (10,7.3), (-16,7.3)]
BANDS = (4.9, 10.5, 14.9, 19.3)
FLOOR = 3.22


def rim(m, ring, z, h, tint, faces=None, width=.35):
    """Parapet drawn inside the wall line, so it never leaves the survey outline."""
    for i,w in enumerate(m.walls(ring)):
        if faces is None or i in faces:
            w.box(w.length/2, z, w.length, width, h, tint, -width/2+.03)


def podium(m):
    m.prism(BASE, 0, 21.1, DARK, cap=GRAVEL)
    rooms = Random(885)
    for i,w in enumerate(m.walls(BASE)):
        mid = w.length/2
        if i in (1,5):
            w.panel(mid, 0, w.length, 21.1, metal("787d7d"), .06)
            continue
        bays = round(w.length/2.6)
        step = w.length/bays
        # Four pale glass bands separate the dark shop and office floors.
        for z in BANDS:
            w.box(mid, z, w.length, .24, 1.35, BAND, 0)
            if m.detail:
                for j in range(1,bays*2):
                    w.panel(j*step/2, z, .07, 1.35, STEEL, .15)
        for j in range(bays):
            s = (j+.5)*step
            if j%4 != 1:
                w.panel(s, .5, step-.3, 4.2, window("4d6a74"), .06)
            for z in (6.4, 12, 16.4):
                if rooms.random() < .16:
                    w.panel(s, z+.35, step-.3, 2.2, window("34505c"), .06)
            if m.detail:
                w.panel(j*step, 0, .13, 20.3, STEEL, .1)
    m.box(.5, .8, 21.1, 43, 25.6, 1.1, DARK, top=GRAVEL, bottom=False)

    # The avenue half rises through two more dark floors to a thin coping.
    upper = rectangle(13.3,.8,17.4,25.6)
    m.prism(upper, 22.2, 27.85, DARK, cap=GRAVEL)
    rim(m, upper, 27.85, .5, SILL)
    for w in m.walls(upper):
        n = round(w.length/2.6)
        step = w.length/n
        for j in range(n):
            if rooms.random() < .14:
                w.panel((j+.5)*step, 24.95, step-.3, 2.3, window("34505c"), .06)
        if m.detail:
            w.panel(w.length/2, 24.5, w.length, .14, STEEL, .09)
            w.row(n+1, 22.2, 5.65, .1, STEEL, -step/2, out=.08)
    m.box(-9, 15, 4.3, 10, 3.4, .45, STEEL, top=SILL)
    if m.detail:
        for y in (-7.5,-2.5,3):
            m.box(17, y, 27.85, 9.4, .35, .25, "8f8a80")
        m.box(18, 8.6, 27.85, 1.5, 2.6, 1.1, SILL)
        m.box(19.6, .2, 27.85, 1.2, 1.8, .9, STEEL, top=SILL)
        for x in (-13,-5):
            m.column(x, 16.2, 0, .14, 4.3, SILVER, 8)
        for y in range(-42,-16,4):
            m.box(-19.7,y,21.1, .4,3.9,2.5,metal("966c50"))
            m.box(-18.6,y,21.1,1.3,3.4,.6,STEEL)
            m.box(-18.6,y,21.7,1,3,1.1,leaf("51734a"))


def facade(m, w, start, end, seed):
    n = max(1, round(w.length/2.35))
    step = w.length/n
    mid = w.length/2
    rooms = Random(seed*101 + start)
    for floor in range(start,end):
        z = 28.3+FLOOR*floor
        w.panel(mid,z,w.length,.62,glass("628a9f"),.055)
        if m.detail:
            w.panel(mid,z+.62,w.length,.07,JOINT,.09)
        for j in range(n):
            key = rooms.randrange(100)
            if key < 18 or (m.detail and key < 40):
                tint = window("719db6") if key < 18 else glass("88afc5")
                w.panel((j+.5)*step,z+.69,step-.12,2.46,tint,.075)
    if m.detail:
        z, h = 28.3+start*FLOOR, (end-start)*FLOOR
        for j in range(n):
            w.panel(j*step,z,.09,h,JOINT,.12)
            # The narrow opening sash sits to one side of each fixed pane.
            w.panel((j+.7)*step,z,.06,h,SASH,.12)


def fan(m, x, y, z, r):
    m.column(x,y,z,r,.35,SILL,16,cap=STEEL)
    for a in (0,1.0472,2.0944):
        m.box(x,y,z+.37,1.8*r,.24,.05,SILVER,a)
    m.column(x,y,z+.42,.25,.1,STEEL,8)


def crown(m):
    """Six roof bays behind one white screen, divided on the survey roof lines."""
    z, top = 164, 170.3
    for w in m.walls(CORE):
        w.box(w.length/2,z,w.length,.32,top-z,SCREEN,.18)
        if m.detail:
            w.row(round(w.length/1.3),z+.2,5.9,.06,SILL,out=.36)
            w.panel(w.length/2,z+3.1,w.length,.07,SILL,.37)
    m.box(-.85,-4.6,z,9.3,6.4,5.8,SCREEN,top=GRAVEL)
    m.box(-10.75,2.95,z,10.5,8.7,5.8,SCREEN,top=GRAVEL)
    m.box(-.85,3.5,z,9.3,7.1,2.6,STEEL,top=GRAVEL)
    m.box(-3,-1.4,z,26,.36,top-z-.02,SCREEN)
    for x in (-5.5,3.8):
        m.box(x,-.25,z,.36,15.1,top-z-.04,SCREEN)
    # Cooling tower, round water tank and a low plant room in the open bays.
    m.box(-10.8,-4.6,z,7.6,3.9,4,SILL)
    m.column(6.95,2.95,z,2.65,4.3,"857361",20 if m.detail else 10)
    m.column(6.95,2.95,z+4.3,2.75,.55,"a3917b",20 if m.detail else 10,upper=.2)
    m.box(7,-4.9,z,3,3.2,2.2,STEEL,top=SILL)
    # Window-washing rig, folded across the deck.
    m.box(1.4,-4.4,169.8,2.3,2.2,1.5,SILVER)
    m.beam((2.6,-3.6,171.5),(-6.3,1.6,171.5),.26,SILVER,4)
    if m.detail:
        for x in (-12.7,-8.9):
            fan(m,x,-4.6,z+4,1.55)
        m.beam((-6.3,1.6,171.5),(-13.6,5.6,170.4),.13,STEEL,4)
        m.box(-2.6,-4.6,169.8,1.1,1.9,.7,STEEL)
        m.box(-.6,5,166.6,2.2,1.6,1,SILL)


def build(m):
    podium(m)
    for ring,h,faces in [
        (NORTH,115.5,[0,3,4,5]),
        (SOUTH,142.9,[0,1,2,5]),
        (CORE,164,[])]:
        m.prism(ring,21.1,h,glass("7ba3bb"),cap=WELL if ring is CORE else GRAVEL)
        for i,w in enumerate(m.walls(ring)):
            if i in faces:
                # Only the walls clear of the avenue block reach the low roof.
                low = -2 if (ring is NORTH and i != 3) or (ring is SOUTH and i in (0,5)) else 0
                facade(m,w,low,round((h-28.3)/FLOOR),i+len(faces)+int(h))
        rim(m,ring,h,.55,SILVER,faces,.24)
    # Split the main walls at the returns of the two projecting wings.
    for i,(a,b,start) in enumerate([
        ((-16,-7.8),(-6.3,-7.8),-2), ((-6.3,-7.8),(10,-7.8),36),
        ((10,-7.8),(10,-4.6),36), ((10,-4.6),(10,7.3),0),
        ((10,7.3),(5,7.3),0), ((5,7.3),(-16,7.3),27),
        ((-16,7.3),(-16,-7.8),27)]):
        facade(m,m.wall(a,b),start,42,i+17)
    crown(m)
    if m.detail:
        m.box(-3.6,-11.6,142.9,3.6,4.2,1.5,STEEL,top=SILL)
        for x in (1.5,7.6):
            m.box(x,-12.6,142.9,1.6,1.3,.9,"9b7a66")
