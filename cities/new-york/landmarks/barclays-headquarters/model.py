"""Seventh Avenue trading floors and a framed glass lantern."""
from art import ashlar, curtain, glass, lit, metal, rectangle

PLACE = dict(name="Barclays Headquarters", at=[-73.98296, 40.760565],
             angle=-28.93, group="tower", detail=95, replace=[[1.4, .4, 8, 8]],
             anchor=[8, -2, 175.2], view=[1, 0, 87, 17.47, 52, 95])

STONE = ashlar("c2b6a4")
FRAME = metal("9caeb8")
DARK = metal("364957")
DECK = "8d9699"
BASE = [(-35,-29.3),(36.5,-29.3),(36.5,-24),(37.5,-24),(37.5,0),
        (39,0),(39,24),(36.5,24),(36.5,29.8),(-35,29.8)]
# Each terrace runs along the exposed edge, returning along the next tier.
LOW = [(-19,17),(-29,17),(-29,-27),(27,-27),(27,-25),(-5,-25),
       (-5,-21),(-15,-21),(-15,-13),(-19,-13)]
NORTH = [(37.5,0),(39,0),(39,24),(-7,24),(-7,21),(27,21),
         (27,17),(32,17),(32,12),(37.5,12)]
SOUTH = [(-5,-21),(-5,-25),(37.5,-25),(37.5,12),(32,12),(32,-21)]
WEST = [(27,17),(27,21),(-19,21),(-19,-13),(-15,-13),(-15,17)]
CORE = rectangle(8.5,-2,47,38)


def elevation(w, bottom, top, stone=True):
    length = w.length
    h = top-bottom
    w.panel(length/2, bottom, length, h, curtain("48677b" if stone else "63869c"), 0)
    n = max(1, round(length/3.25))
    step = length/n
    for i in range(n+1):
        width = .69 if stone else .21
        s = width/2 + (length-width)*i/n
        if w.model.detail and stone:
            w.box(s, bottom, width, .48, h, STONE, .12)
        else:
            w.panel(s, bottom, width, h, STONE if stone else FRAME, .18)
        if i < n and w.model.detail:
            w.panel((i+.5)*step, bottom, .09, h, FRAME, .09)
    if w.model.detail:
        z = 18
        while z < top-.6:
            if z >= bottom:
                w.panel(length/2, z, length, .48, DARK, .05)
            z += 4.6
    w.panel(length/2, top-.55, length, .55, FRAME, .11)


def build(m):
    m.prism(BASE, 0, 18, glass("294859"), DECK)
    for w in m.walls(BASE):
        if w.length < 5:
            continue
        n = round(w.length/5)
        for i in range(n):
            s = (i+.5)*w.length/n
            w.box(s, 0, .8, .8, 8, STONE, .15)
            if m.detail:
                w.panel(s, 8, .31, 10, FRAME)
        w.box(w.length/2, 7.6, w.length, .95, .65, FRAME)
        w.panel(w.length/2, 17, w.length, 1, DARK)
    # Unlettered segmented display faces Seventh Avenue.
    m.box(-35.6, .25, 8.3, 1.35, 59, 8.6, DARK)
    for i in range(12):
        m.box(-36.34, -26.7+i*4.9, 8.7, .18, 4.78, 7.8,
              lit("287bac" if i%4 else "359ec4"))
    m.box(-36, 0, 5.8, 5, 18, .48, FRAME)
    for y in (-6,0,6):
        m.box(-35.4, y, .1, 1.2, 4, 4.9, glass("658999"))
    # Exposed runs only, so long piers continue past the lower terraces.
    for ring, height, starts in [
        (LOW,36.9,[18]*4),
        (NORTH,109.6,[18]*4),
        (SOUTH,123.1,[36.9,None,None,109.6]),
        (WEST,134.8,[109.6,None,None,36.9])]:
        m.cap(ring, height, DECK)
        for w, start in zip(m.walls(ring), starts):
            if start is not None:
                elevation(w, start, height)
    # Split the longer faces where the adjacent terrace changes height.
    for a,b,z,h in [
        ((27,-25),(37.5,-25),18,123.1),
        ((-5,-25),(27,-25),36.9,123.1),
        ((37.5,-25),(37.5,0),18,123.1),
        ((37.5,0),(37.5,12),109.6,123.1),
        ((27,21),(-7,21),109.6,134.8),
        ((-7,21),(-19,21),18,134.8),
        ((-19,21),(-19,17),18,134.8),
        ((-19,17),(-19,-13),36.9,134.8),
        ((-15,-21),(-5,-21),36.9,134.8),
        ((-15,-13),(-15,-21),36.9,134.8),
        ((-5,-21),(32,-21),123.1,134.8),
        ((32,-21),(32,12),123.1,134.8),
        ((32,12),(32,17),109.6,134.8),
        ((32,17),(27,17),109.6,134.8)]:
        elevation(m.wall(a,b), z, h)
    for w in m.walls(CORE):
        elevation(w,134.8,145)
        elevation(w,145,160.9,False)
    m.cap(CORE,160.9,DECK)
    m.box(8.5,-2,160.9,30.5,21.5,9.5,DARK,bottom=False)
    m.box(8.5,-2,170.4,29,20,.2,FRAME,bottom=False)
    for w in m.walls(CORE):
        w.panel(w.length/2,160.9,w.length,14.3,glass("7799ab"),0)
        for j in range(4):
            w.box(w.length/2,160.9+j*4.6,w.length,.48,.5,DARK)
        bays = round(w.length/8)
        for i in range(bays+1):
            w.box(.2+(w.length-.4)*i/bays,160.9,.36,.55,14.3,FRAME)
        if m.detail:
            w.row(bays*4,160.9,14.3,.12,FRAME,out=.11)
    if m.detail:
        for y in (-8,0,8):
            m.box(-24,y,36.9,6,6,2.1,FRAME,bottom=False)
            m.column(-24,y,39,2,.4,DARK,12)
