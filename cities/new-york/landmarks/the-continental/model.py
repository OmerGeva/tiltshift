"""The Continental, with the avenue at local +X and 32nd Street at +Y."""
from random import Random
from art import glass, metal, window, leaf, rectangle

PLACE = dict(name="The Continental", at=[-73.989247, 40.748483], angle=-29,
             group="building", view=[-2, 0, 83, 17.48, 54, -105],
             replace=[[-3.4, -6.9, 8, 8]], detail=72)

SILL = metal("98afb9")
STEEL = metal("385362")
SILVER = metal("dae3e5")
DECK = "888983"
BASE = [(-21,-45), (-8,-45), (-8,-15), (22,-15), (22,13.6), (-21,13.6)]
NORTH = [(-21,-7.8), (-16,-7.8), (-16,7.3), (5,7.3), (5,9.4), (-21,9.4)]
SOUTH = [(-6.3,-15), (12,-15), (12,-4.6), (10,-4.6), (10,-7.8), (-6.3,-7.8)]
CORE = [(-16,-7.8), (10,-7.8), (10,7.3), (-16,7.3)]


def podium(m):
    m.prism(BASE, 0, 21.1, glass("334954"), cap=DECK)
    for i,w in enumerate(m.walls(BASE)):
        mid = w.length/2
        if i in (1,5):
            w.panel(mid, 0, w.length, 21.1, metal("787d7d"), .06)
            continue
        for z in (5.6, 10.8, 15.6, 20.3):
            w.panel(mid, z, w.length, .8, SILL, .08)
            if m.detail:
                w.box(mid, z+.74, w.length, .32, .1, SILVER, .1)
        bays = round(w.length/2.6)
        for j in range(bays):
            s = (j+.5)*w.length/bays
            if j%4 != 1:
                w.panel(s, .4, 2.24, 4.8, window("5c777f"), .06)
            if m.detail:
                w.panel(s-w.length/bays/2, 0, .13, 20.3, STEEL, .14)
    m.box(.5, .8, 21.1, 43, 25.6, 1.1, STEEL, top=DECK)
    m.box(13.3, .8, 22.2, 17.4, 25.6, 6.1, glass("49616d"), top=DECK)
    m.box(13.3, .8, 27.9, 17.7, 25.9, .4, SILL)
    m.box(-9, 15, 4.3, 10, 3.4, .45, STEEL, top=SILL)
    if m.detail:
        for x in (-13,-5):
            m.column(x, 16.2, 0, .14, 4.3, SILVER, 8)
        for y in range(-42,-16,4):
            m.box(-19.7,y,21.1, .4,3.9,2.5,metal("966c50"))
            m.box(-18.6,y,21.1,1.3,3.4,.6,STEEL)
            m.box(-18.6,y,21.7,1,3,1.1,leaf("51734a"))
        for w in m.walls(rectangle(13.3,.8,17.4,25.6)):
            w.box(w.length/2,28.3,w.length,.2,.55,STEEL,top=SILL)
            w.row(round(w.length/1.6),22.2,5.7,.09,SILL)


def facade(m, w, start, end, seed):
    n = max(1, round(w.length/2.35))
    step = w.length/n
    mid = w.length/2
    rooms = Random(seed*101 + start)
    for floor in range(start,end):
        z = 28.3+3.22*floor
        w.panel(mid,z,w.length,.57,glass("496878"),.055)
        if m.detail:
            w.panel(mid,z+.55,w.length,.075,SILL,.09)
        for j in range(n):
            key = rooms.randrange(100)
            if key < 18 or (m.detail and key < 47):
                tint = window("7897a5") if key < 18 else glass("668b9d")
                w.panel((j+.5)*step,z+.65,step-.16,2.44,tint,.075)
    if m.detail:
        for j in range(2*n):
            w.panel(j*step/2,28.3+start*3.22,.085 if j%2==0 else .045,
                    (end-start)*3.22,SILL if j%2==0 else STEEL,.12)


def build(m):
    podium(m)
    for ring,h,tint,faces in [
        (NORTH,115.5,"54798c",[0,3,4,5]),
        (SOUTH,142.9,"648a9f",[0,1,2]),
        (CORE,164,"7399af",[])]:
        m.prism(ring,21.1,h,glass(tint),cap=DECK)
        for i,w in enumerate(m.walls(ring)):
            if i in faces:
                facade(m,w,0,round((h-28.3)/3.22),i+len(faces)+int(h))
                w.box(w.length/2,h-.35,w.length,.24,.72,SILL,.14,top=SILVER)
    # Split the main walls at the returns of the two projecting wings.
    for i,(a,b,start) in enumerate([
        ((-16,-7.8),(-6.3,-7.8),0), ((-6.3,-7.8),(10,-7.8),36),
        ((10,-7.8),(10,-4.6),36), ((10,-4.6),(10,7.3),0),
        ((10,7.3),(5,7.3),0), ((5,7.3),(-16,7.3),27),
        ((-16,7.3),(-16,-7.8),27)]):
        facade(m,m.wall(a,b),start,42,i+17)
    # Screen walls around two sunken equipment wells.
    m.box(-.85,-4.6,164,9.3,6.4,6.3,SILVER)
    m.box(-10.75,2.95,164,10.5,8.7,6.3,SILVER)
    m.box(-.85,3.5,164,9.3,7.1,2.6,STEEL,top=DECK)
    for w in m.walls(CORE):
        w.box(w.length/2,164,w.length,.32,6.3,SILVER,.18)
        if m.detail:
            w.row(round(w.length/.65),164.2,5.9,.075,SILL,out=.39)
            for z in (164.3,169.85):
                w.panel(w.length/2,z,w.length,.14,SILL,.4)
    if m.detail:
        for y in (-5,-1,3):
            m.box(7,y,164,3.8,3,2.1,SILL)
            m.column(7,y,166.1,1.2,.2,STEEL,12)
