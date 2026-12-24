"""Dupont Medical Building, 1234 19th Street NW.

A bronze-tinted curtain wall of sixteen bays in a pale stone frame. It is set
between party walls, over a recessed lobby and a dark projecting canopy.
Local axes run east and north. The street front faces east.
"""
from art import brick, glass, metal, warm, window, lit
from details import shrub

PLACE = dict(
    name="Dupont Medical Building",
    at=[-77.043744, 38.9068735],
    angle=0,
    group="building",
    order=140,
    detail=62,
    replace=[[0, 0, 3, 3]],
    view=[2, 1.2, 13.2, 19.15, 56, -62],
)

FOOT = -1.2                 # walls continue below the sloping walk
SOFFIT = 3.65               # underside of the curtain wall
ROOF = 26.83                # surveyed median
FLOORS = 8                  # above the lobby
STOREY = 2.86
BAYS = 16

stone = "cdc1ae"
stone_edge = "b9ad9b"
side = "8b7f74"
rear = brick("7d5f4e")
membrane = "b4b4af"
coping = metal("4a423d")
bronze = metal("857a6e")
spandrel = metal("41383a")
pane = [glass("8d8177"), glass("80766f"), glass("998c80")]
room = [warm("8d765c"), warm("7c6a58")]
dark = metal("2b2b2f")
steel = metal("aeb4b5")

# Occupied rooms on the street front as (floor, first bay, bays). They stay the
# same in both levels of detail.
ROOMS = [(0,2,2), (0,11,1), (1,7,1), (1,13,2), (2,0,1), (2,5,2), (3,10,1),
         (4,3,1), (4,14,1), (5,8,2), (6,1,1), (6,12,1), (7,6,1)]

PLAN = [(-13.45,-9.99), (8.62,-9.91), (8.40,12.74), (-3.16,12.55), (-3.16,7.18),
        (-7.66,7.15), (-7.63,-.82), (-13.48,-.84)]


def street(m):
    """Curtain wall, frame and coping on 19th Street."""
    w = m.wall((8.62,-9.91), (8.40,12.74))
    frame = .62
    left, span = frame, w.length-2*frame
    step = span/BAYS
    top = SOFFIT+FLOORS*STOREY
    for f in range(FLOORS):
        z = SOFFIT+f*STOREY
        # A tall pane stands above each dark spandrel.
        w.panel(w.length/2, z, span, .92, spandrel, .16)
        h = STOREY-.92
        if m.detail:
            for b in range(BAYS):
                tint = pane[(b*5+f*3+(b*f)%4)%3]
                w.panel(left+step*(b+.5), z+.92, step, h, tint, .10)
            for a in (.92, STOREY):
                w.panel(w.length/2, z+a-.04, span, .08, bronze, .20)
        else:
            w.panel(w.length/2, z+.92, span, h, pane[0], .10)
    for k, (f, b, n) in enumerate(ROOMS):
        for j in range(n):
            w.panel(left+step*(b+j+.5), SOFFIT+f*STOREY+1.0, step-.16,
                    STOREY-1.08, room[k%2], .15)
    for b in range(1, BAYS):
        s = left+step*b
        if m.detail:
            w.box(s, SOFFIT, .13, .34, top-SOFFIT, bronze, .25, top=False)
        else:
            w.panel(s, SOFFIT, .17, top-SOFFIT, bronze, .24)
    # Narrow stone returns rise from the walk to a stone head.
    for s in (frame/2, w.length-frame/2):
        w.box(s, FOOT, frame, .52, top-FOOT, stone, .24, top=False)
        if m.detail:
            for f in range(FLOORS+1):
                w.panel(s, SOFFIT+f*STOREY-.02, frame, .05, stone_edge, .512)
    w.box(w.length/2, top, w.length, .52, .55, stone, .24)
    w.box(w.length/2, top+.55, w.length+.12, .72, .34, coping, .2)
    # Soffit over the recessed lobby.
    a, b = w.pt(0,SOFFIT,.48), w.pt(w.length,SOFFIT,.48)
    c, d = w.pt(w.length,SOFFIT,-1.5), w.pt(0,SOFFIT,-1.5)
    m.quad(a, d, c, b, stone_edge)


def lobby(m):
    """Shopfront bays, canopy and entrance vestibule at the walk."""
    w = m.wall((7.42,-9.91), (7.20,12.72))
    ink = window("5b4d3f")
    # South shopfront, lobby and the small cafe at the north end.
    for s, width, tint in ((3.55,5.4,glass("4a4643")), (10.75,7.5,ink),
                           (18.95,5.9,warm("7c6349"))):
        w.panel(s, .22, width, 3.05, tint, .06)
        if m.detail:
            n = max(2, round(width/1.6))
            for i in range(n+1):
                w.box(s+width*(i/n-.5), .1, .09, .12, 3.3, bronze, .1, top=False)
            w.panel(s, 2.42, width, .09, bronze, .13)
    for s in (6.7, 15.35):
        w.box(s, FOOT, .72, .85, SOFFIT-FOOT, stone, .72, top=False)
    # The survey roof line carries this projection east of the wall.
    y = 1.19
    m.box(9.42, y, 2.62, 3.36, 8.3, .86, dark, top=False)
    m.box(9.42, y, 2.56, 3.42, 8.36, .10, steel, top=False)
    m.box(9.42, y, 3.44, 3.42, 8.36, .10, steel, top="4f5152")
    if m.detail:
        # Recessed ceiling lights below the canopy, without any lettering.
        for i in (-1,0,1):
            m.box(9.5, y+i*2.4, 2.50, .5, .5, .05, lit("ffd9a0"))
    for v in (-3.55, -1.15, 1.25, 3.55):
        m.box(10.25, y+v, FOOT, .62, .5, 2.58-FOOT, dark, top=False)
    m.box(9.1, y+.05, FOOT, .1, 6.7, 2.55-FOOT, dark, top=False)
    for v in (-2.35, .05, 2.4):
        m.quad((9.17,y+v-.95,.12), (9.17,y+v+.95,.12), (9.17,y+v+.95,2.5),
               (9.17,y+v-.95,2.5), warm("6b5a46"))
    if m.detail:
        for v in (-2.35, .05, 2.4):
            m.box(9.21, y+v, .05, .08, .09, 2.5, steel, top=False)
            for u in (-.17, .17):
                m.box(9.24, y+v+u, .85, .06, .05, .75, steel)
        for v in (-3.4, .1, 3.5):
            m.box(11.65, y+v, -.2, .82, 1.12, .92, "e2e1dc", top="5d5143")
            shrub(m, 11.65, y+v, .72, .3, "6c8d52", 7)
    m.light(11.9, y, .6, 4.2, "ffc37e")
    # Clipped planting beside the forecourt.
    for x, v, r in ((10.05,-8.7,.72), (10.35,-7.25,.82), (10.05,-5.8,.7),
                    (10.1,8.1,.62), (10.3,9.5,.76), (10.1,10.95,.7)):
        if m.detail or r > .75:
            shrub(m, x, v, -.12, r, "527849", 8)


def alley(m):
    """Brown brick rear wall over a garage door, seen across the court."""
    w = m.wall((-13.48,-.84), (-13.45,-9.99))
    lit_rooms = {(2,0), (5,1)}
    for f in range(FLOORS):
        z = SOFFIT+f*STOREY+.95
        for j, s in enumerate((2.35, 6.75)):
            wide = 2.05 if f == FLOORS-1 and j == 0 else 1.05
            tint = room[0] if (f,j) in lit_rooms else pane[1]
            w.panel(s, z, wide, 1.62, tint, .07)
            if m.detail:
                w.panel(s, z-.42, wide, .36, spandrel, .06)
                w.panel(s, z, .07, 1.62, bronze, .11)
                w.box(s, z-.08, wide+.16, .16, .08, stone_edge, .06)
    w.panel(6.45, .05, 4.3, 2.65, dark, .07)
    w.panel(2.5, .05, 1.9, 2.45, "35302d", .07)
    if m.detail:
        for k in range(1,6):
            w.panel(6.45, .05+k*.44, 4.3, .05, "5b5c5d", .10)
        w.box(4.05, FOOT, .35, .3, 3.0-FOOT, stone_edge, .16)
        w.box(5.2, 2.82, 7.0, .24, .32, stone_edge, .13)
    # The light courts have a few plain service windows.
    for a, b in (((-7.66,7.15),(-7.63,-.82)), ((-3.16,12.55),(-3.16,7.18))):
        c = m.wall(a, b)
        for f in range(FLOORS if m.detail else 0):
            c.panel(c.length/2, SOFFIT+f*STOREY+.95, 1.1, 1.5, pane[1], .06)


def roof(m):
    """Membrane, plant enclosure, exposed cooling units and window rigs."""
    # Slim raised kerb around the outer edge.
    for i, w in enumerate(m.walls(PLAN)):
        if i != 1:
            w.box(w.length/2, ROOF, w.length, .24, .3, "aaa89f", -.13)
    # Plant house beside the light court: roofed north, open to the sky south.
    x0, x1, y0, y1, ym = -6.35, 3.15, -.95, 7.0, 2.3
    h = 4.15
    cx, cy = (x0+x1)/2, (ym+y1)/2
    m.box(cx, cy, ROOF, x1-x0, y1-ym, h, brick("a8937c"), top="bdbdb8")
    for x, y, w, d in ((cx,y0+.13,x1-x0,.26), (x0+.13,(y0+ym)/2+.13,.26,ym-y0-.26),
                       (x1-.13,(y0+ym)/2+.13,.26,ym-y0-.26)):
        m.box(x, y, ROOF, w, d, h-.45, brick("a8937c"), top=stone)
    m.box(cx, (y0+ym)/2+.1, ROOF+.03, x1-x0-.56, ym-y0-.35, .12, "464a4d")
    for i in (0,1):
        x = -2.55+i*2.6
        m.box(x, .7, ROOF+.15, 1.75, 2.15, 2.35, "9ba3a5", top="c4cac9")
        if m.detail:
            m.column(x, .7, ROOF+2.5, .62, .16, "4c5458", 12)
            for k in range(4):
                m.box(x, .7, ROOF+.45+k*.5, 1.83, 2.23, .1, "71797b", top=False, bottom=False)
    if not m.detail:
        return
    for x in (-4.0, -1.55, .95):
        m.box(x, (y0+ym)/2+.1, ROOF+h-.68, .2, ym-y0-.4, .2, "77706a")
    for x, y, r in ((-3.05,6.05,.42), (-2.55,4.85,.46)):
        m.column(x, y, ROOF+h, r*.55, .42, steel, 10)
        m.dome(x, y, ROOF+h+.42, r, .36, steel, 10, 3)
    # Small condensers, hatches, vents and a duct along the plant house.
    for x, y in ((4.35,3.05), (2.45,-2.05)):
        m.box(x, y, ROOF+.1, 1.0, 1.0, .85, "d5d6d1")
        m.column(x, y, ROOF+.95, .36, .06, "42494d", 12)
    m.box(3.5, 3.9, ROOF+.02, .5, 3.0, .75, "9c5745")
    for x in (-.5, .75):
        m.box(x, -4.9, ROOF+.02, .95, .9, .55, "8d8f8c", top="5e6365")
    for x, y in ((-2.0,-4.9), (-2.4,-6.2), (-2.4,-7.9)):
        m.box(x, y, ROOF+.02, .62, .62, .3, "e1e2dd")
    for x, y in ((-7.1,-4.7), (1.05,-2.0), (5.6,4.5), (.4,9.4)):
        m.column(x, y, ROOF, .13, .7, steel, 7)
    # Window-cleaning davits face each open edge.
    def rig(x, y, dx, dy):
        z = ROOF+.62
        m.column(x, y, ROOF, .1, .72, "555b5d", 6)
        m.beam((x-dx*.75,y-dy*.75,z), (x+dx*.75,y+dy*.75,z), .075, "555b5d", 4)
    for y in (-8.8, -4.2, 1.35, 6.6, 11.4):
        rig(7.0, y, 1, 0)
    for y in (-7.9, -2.9):
        rig(-11.9, y, 1, 0)
    for x in (1.1, 5.2):
        rig(x, 11.1, 0, 1)
    rig(-10.2, -2.2, 0, 1)


def build(m):
    # Upper floors, then a shallower ground floor below the overhang.
    m.prism(PLAN, SOFFIT, ROOF, side, membrane)
    ground = list(PLAN)
    ground[1], ground[2] = (7.42,-9.91), (7.20,12.72)
    m.prism(ground, FOOT, SOFFIT, stone_edge, cap=False)
    # Brick on the open rear and light courts, just outside the plain shell.
    for a, b in ((3,4), (4,5), (5,6), (6,7), (7,0)):
        w = m.wall(PLAN[a], PLAN[b])
        w.panel(w.length/2, FOOT, w.length, ROOF-FOOT, rear, .025)
    street(m)
    lobby(m)
    alley(m)
    roof(m)
