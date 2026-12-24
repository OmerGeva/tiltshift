"""9 East 45th Street. A one-bay grey brick loft held between two towers."""
from math import pi, cos, sin
from art import brick, ashlar, glass, metal, window, warm

PLACE = dict(name="9 East 45th Street", at=[-73.9785181, 40.7552548], angle=-28.97,
             group="tower", view=[0, -7, 30, 20.0, 30, 25],
             detail=60, anchor=[0, 0, 46], replace=[[0, 0, 6, 18]])

grey = brick("817b77")
side = brick("8b817a")
stone = ashlar("bdb8ac")
shade = ashlar("918d84")
frame = metal("27302f")
pane = glass("4b626c")
roof = "b5b0a7"
light = metal("c3c5c1")
wood = "a78a69"

W, FRONT, REAR, BACK = 7.76, -14.97, 11.2, 14.97
CORE = FRONT+.34           # plane of the recessed street windows
ROOF = 36.45               # municipal survey
FLOORS = [9.05+3.9*i for i in range(7)]   # third to ninth storey
LIT = {0: (3,), 2: (0, 1), 3: (4,), 5: (2, 3)}


def street(m):
    y = (FRONT+CORE)/2
    depth = CORE-FRONT
    face = m.wall((-W/2, CORE), (W/2, CORE))
    mid, wide = W/2, 5.3
    # Two brick piers, then the spandrels between one broad opening per floor.
    for x in (-1, 1):
        m.box(x*(wide+W)/4, y, 8.7, (W-wide)/2, depth, ROOF-8.7, grey, top=False, bottom=False)
    edges = [8.7]
    for z in FLOORS:
        edges += [z+.8, z+3.32]
    edges.append(ROOF)
    for a, b in zip(edges[::2], edges[1::2]):
        m.box(0, y, a, wide, depth, b-a, grey)
    for f, z in enumerate(FLOORS):
        face.panel(mid, z+.8, wide, 2.52, pane, .02)
        step = wide/5
        for j in LIT.get(f, ()):
            face.panel(mid+(j-2)*step, z+.88, step-.16, 1.7,
                       (warm if (f+j)%2 else window)("8d9688"), .05)
        m.box(0, FRONT-.07, z+.6, wide+.5, .3, .2, stone)
        if m.detail:
            for j in range(6):
                face.box(mid+(j-2.5)*step*.985, z+.8, .1, .1, 2.52, frame, .07, top=False)
            for h in (.8, 2.62, 3.22):
                face.box(mid, z+h, wide, .08, .1, frame, .06)
    # The deep bracketed cornice sits over the sixth floor, below three more.
    z = FLOORS[4]
    m.box(0, FRONT-.12, z-.62, W, .24, .55, stone)
    m.box(0, FRONT-.55, z-.07, W, 1.1, .2, shade)
    m.box(0, FRONT-.65, z+.13, W, 1.3, .3, stone)
    for x in (-1, 1):
        m.box(x*3.62, FRONT-.4, z-.95, .42, .8, .88, stone)
    if m.detail:
        for i in range(13):
            m.box((i-6)*.52, FRONT-.55, z-.25, .22, .72, .18, stone)


def base(m):
    face = m.wall((-W/2, CORE), (W/2, CORE))
    mid = W/2
    y, depth = (FRONT+CORE)/2, CORE-FRONT
    for x in (-3.55, 3.55):
        m.box(x, y, 0, .7, depth, 8.7, shade, top=False, bottom=False)
    m.box(0, y, 4.35, 6.4, depth, .85, shade)
    m.box(0, y, 8.05, 6.4, depth, .65, shade)
    face.panel(mid, 0, 6.4, 4.35, pane, .02)
    face.panel(mid, 5.2, 6.4, 2.85, pane, .02)
    face.panel(mid-.55, .65, 3.4, 2.5, warm("a59272"), .04)
    m.box(0, FRONT-.27, 8.45, 6.7, .54, .25, stone)
    if m.detail:
        m.box(0, FRONT-.12, 8.25, 6.3, .24, .2, shade)
        for s in (-3.13, -2.3, 1.2, 2.2, 3.13):
            face.box(mid+s, 0, .12, .12, 4.35, frame, .08, top=False)
        face.box(mid, 3.2, 6.4, .12, .14, frame, .08)
        face.box(mid-.55, 0, 3.4, .1, .6, frame, .08)
        for j in range(5):
            face.box(mid+(j-2)*1.56, 5.2, .1, .1, 2.85, frame, .07, top=False)
        face.box(mid, 7.2, 6.4, .08, .1, frame, .06)


def rear(m):
    # Plain sash openings above the low back extension.
    wall = m.wall((W/2, REAR), (-W/2, REAR))
    for f in range(5):
        z = 17+3.9*f
        for j, s in enumerate((1.45, 3.9, 6.35)):
            wall.panel(s, z, 1.35, 2.1, warm("8d9688") if (f, j) in ((1, 0), (3, 2)) else pane, .04)
            if m.detail:
                wall.box(s, z-.14, 1.6, .16, .14, stone, .08)
                wall.panel(s, z+1.02, 1.35, .07, frame, .07)
    wall = m.wall((W/2, BACK), (-W/2, BACK))
    for f in range(3):
        for j, s in enumerate((1.45, 3.9, 6.35)):
            wall.panel(s, 1.7+4.6*f, 1.35, 2.1, warm("8d9688") if (f, j) == (1, 1) else pane, .04)


def parapet(m):
    t, h = .28, .75
    for x in (-1, 1):
        m.box(x*(W-t)/2, (CORE+REAR)/2, ROOF, t, REAR-CORE, h, side, top=stone, bottom=False)
    m.box(0, REAR-t/2, ROOF, W-2*t, t, h, side, top=stone, bottom=False)
    # Low curved centre in the front parapet.
    y = (FRONT+CORE)/2
    m.box(0, y, ROOF, W, CORE-FRONT, .85, grey, top=stone, bottom=False)
    n = 8 if m.detail else 4
    arc = [(2.3*cos(pi*i/n), ROOF+.85+.6*sin(pi*i/n)) for i in range(n+1)]
    for (x, z), (u, v) in zip(arc, arc[1:]):
        m.quad((x, FRONT, ROOF+.85), (x, FRONT, z), (u, FRONT, v), (u, FRONT, ROOF+.85), stone)
        m.quad((u, CORE, ROOF+.85), (u, CORE, v), (x, CORE, z), (x, CORE, ROOF+.85), stone)
        m.quad((x, FRONT, z), (x, CORE, z), (u, CORE, v), (u, FRONT, v), stone)


def equipment(m):
    # Ridged skylight at the street end.
    m.box(-.75, -9.2, ROOF, 2.5, 3.5, .65, light)
    m.box(-.75, -9.2, ROOF+.65, 2.1, 3.1, .12, glass("7e999f"))
    if m.detail:
        for i in range(5):
            m.box(-.75+(i-2)*.51, -9.2, ROOF+.77, .07, 3.1, .07, light, bottom=False)
    # Stair and lift housings step along the east party wall.
    m.box(2.2, -7.5, ROOF, 2.3, 3.0, 2.7, side, top="c6c1b8", bottom=False)
    m.box(2.2, -4.6, ROOF, 2.3, 2.8, 3.5, side, top="aaa69e", bottom=False)
    m.box(2.2, -2.3, ROOF, 2.3, 1.8, 2.6, side, top="c6c1b8", bottom=False)
    m.box(-1.55, 1.0, ROOF, 2.9, 3.4, .35, "aaa8a2", bottom=False)
    m.box(1.7, 1.2, ROOF, 1.7, 2.6, 1.35, metal("6f7779"), bottom=False)
    m.box(3.0, 2.6, ROOF, .8, 1.9, 1.5, light, bottom=False)
    # Timber tank on a short steel stand near the rear.
    x, y, z, r = -1.65, 5.5, ROOF+2.3, 1.5
    for a in (-1, 1):
        for b in (-1, 1):
            m.box(x+a*.95, y+b*.95, ROOF, .18, .18, 2.05, frame, top=False, bottom=False)
    m.box(x, y, ROOF+2.05, 2.5, 2.5, .25, frame)
    n = 16 if m.detail else 10
    m.column(x, y, z, r, 3.3, wood, n, cap=False)
    m.column(x, y, z+3.3, r+.12, 1.0, "b9a07d", n, upper=.08)
    if m.detail:
        for h in (.3, .85, 1.45, 2.1, 2.8):
            m.column(x, y, z+h, r+.025, .06, frame, n, cap=False)
        for a in (-1, 1):
            m.beam((x-.95, y+a*.95, ROOF+.1), (x+.95, y+a*.95, ROOF+2), .045, frame, 4)
            m.beam((x+a*.95, y-.95, ROOF+.1), (x+a*.95, y+.95, ROOF+2), .045, frame, 4)
        m.beam((1.6, 4.2, ROOF+.35), (1.6, 10.2, ROOF+.35), .13, light, 5)
        m.beam((1.6, 4.2, ROOF), (1.6, 4.2, ROOF+.35), .13, light, 5)
        m.box(1.9, 8.2, ROOF, 1.5, 1.2, 1.1, light, bottom=False)


def build(m):
    m.box(0, (CORE+REAR)/2, 0, W, REAR-CORE, ROOF, side, top=roof, bottom=False)
    m.box(0, (REAR+BACK)/2, 0, W, BACK-REAR, 15.5, side, top=roof, bottom=False)
    base(m)
    street(m)
    rear(m)
    parapet(m)
    equipment(m)
