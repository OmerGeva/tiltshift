"""509 Fifth Avenue. Local west faces Fifth, both long sides are party walls."""
from art import ashlar, brick, glass, metal, rectangle, warm, window

PLACE = dict(name="509 Fifth Avenue", at=[-73.9802378, 40.7537431],
             angle=-28.935, group="building", detail=80,
             replace=[[0, 0, 6, 6]], anchor=[-9, 0, 53.2],
             view=[-8, 0, 27, 19.45, 50, 138])

WEST, EAST, REAR = -18.58, 18.55, 9.0
SOUTH, NORTH = -5.46, 5.44
WIDE = NORTH-SOUTH
TILE = ashlar("dccbad")
TRIM = "eadbbd"
SHADE = "b39f81"
STUCCO = "c5b394"
YARD = brick("9c8a73")
GRANITE = "7a4038"
GRANITE_DARK = "5c302c"
IRON = metal("563b3a")
FRAME = metal("463b40")
ROOF = "77736e"
GEAR = metal("a4a8a6")
DARK = glass("394b58")
SHOP = warm("8a6f55")

RECESS = .42            # glass line behind the terra-cotta piers
# Street bays as (centre, width), from the 511 side to the 505 side.
OUTER, MIDDLE = 1.56, 1.45
BAYS = [(1.88, OUTER), (3.92, MIDDLE), (5.45, MIDDLE), (6.98, MIDDLE), (9.02, OUTER)]
PIERS = [(.55, 1.1), (2.9, .48), (8.0, .48), (10.35, 1.1)]
ON = {(0, 3), (2, 1), (3, 4), (4, 0), (5, 2), (5, 3), (7, 1), (9, 4), (10, 2)}


def pane(floor, bay):
    if (floor, bay) in ON:
        return warm("756451") if (floor+bay) % 2 else window("66696a")
    return DARK


def sash(m, wall, s, z, w, h, paint, frame=FRAME):
    wall.panel(s, z, w, h, paint, .05)
    if m.detail:
        wall.panel(s, z+h*.45, w, .09, frame, .1)
        for side in (-1, 1):
            wall.panel(s+side*(w/2-.04), z, .08, h, frame, .1)


def base(m, wall):
    """Later red stone front with a shop, a side door and three arches."""
    for s, w in ((.42, .84), (WIDE-.42, .84)):
        wall.box(s, -1, w, .5, 10.6, GRANITE, .25)
    wall.box(WIDE/2, 8.75, WIDE-1.68, .46, .85, GRANITE, .23)
    wall.panel(WIDE/2, 4.1, WIDE-1.68, 4.65, GRANITE, .1)
    for s, w, h in ((1.95, .95, 2.15), (WIDE/2, 2.5, 2.6), (WIDE-1.95, .95, 2.15)):
        if m.detail:
            wall.arch(s, 5.65, w+.24, h+.13, GRANITE_DARK, .14, 10)
        wall.arch(s, 5.75, w, h, DARK, .18, 10 if m.detail else 5)
        if m.detail:
            wall.panel(s, 6.75, w, .1, FRAME, .22)
    if m.detail:
        wall.panel(WIDE/2, 5.75, .1, 2.6, FRAME, .22)
    # Shop glass, lit as two separate displays beside a dark lobby door.
    for s, w, paint in ((2.05, 2.1, SHOP), (4.15, 1.75, DARK), (6.2, 2.05, SHOP)):
        wall.panel(s, .35, w, 3.5, paint, .12)
        if m.detail:
            wall.panel(s, 2.85, w, .1, FRAME, .17)
    wall.panel(8.75, 0, 2.2, 3.85, GRANITE_DARK, .12)
    wall.panel(8.75, 0, 1.55, 2.8, DARK, .17)
    wall.box(4.4, 3.15, 4.9, 1.25, .14, GEAR, .9)
    if m.detail:
        wall.panel(8.75, 0, .08, 2.8, GEAR, .21)
        for s in (2.6, 3.8, 5.0, 6.2):
            m.beam(wall.pt(s, 4.35, .12), wall.pt(s, 3.29, 1.3), .035, GEAR, 4)


def iron_floors(m, wall):
    """Two tall floors of grouped windows between plain stone piers."""
    for s in (.5, WIDE-.5):
        wall.box(s, 9.6, 1, RECESS, 7.05, TILE, RECESS/2)
        wall.box(s, 15.75, 1.08, .52, .75, SHADE, .26)
    wall.panel(WIDE/2, 9.6, WIDE-2, 7.05, IRON, .02)
    pitch = (WIDE-2)/5
    for j, z in enumerate((9.95, 13.65)):
        for i in range(5):
            sash(m, wall, 1+pitch*(i+.5), z, pitch-.3, 2.7, pane(j, i), GEAR)
    if m.detail:
        for i in range(6):
            wall.box(min(max(1+pitch*i, 1.08), WIDE-1.08), 9.6, .16, .2, 7.05, IRON, .12)
        for z in (12.75, 13.35):
            wall.panel(WIDE/2, z, WIDE-2, .1, GRANITE, .09)
    wall.box(WIDE/2, 16.65, WIDE, .56, 1.15, TILE, .28)
    wall.box(WIDE/2, 17.8, WIDE, .74, .3, TRIM, .37)
    if m.detail:
        for i in range(17):
            wall.panel(1.3+i*(WIDE-2.6)/16, 16.95, .3, .45, SHADE, .59)
        for s in (.55, WIDE-.55):
            wall.box(s, 16.72, .8, .2, 1, TRIM, .62)


def shaft(m, wall):
    pitch = 3.36
    for s, w in PIERS:
        wall.box(s, 18.1, w, RECESS, 23.5, TILE, RECESS/2)
    for j in range(7):
        z = 18.1+j*pitch
        for i, (s, w) in enumerate(BAYS):
            sash(m, wall, s, z+.08, w, 2.32, pane(j+2, i))
        if j == 6:
            continue
        for s, w in ((1.88, OUTER), (5.45, 4.62), (9.02, OUTER)):
            # Shallow terra-cotta apron with a raised key pattern.
            if m.detail:
                wall.box(s, z+2.42, w, .3, .92, TILE, .15)
                wall.box(s, z+3.22, w, .42, .13, TRIM, .21)
                n = max(3, round(w/.52))
                for k in range(n):
                    wall.panel(s-w/2+w*(k+.5)/n, z+2.62, .3, .36, SHADE, .325)
            else:
                wall.panel(s, z+2.4, w, .95, TILE, .3)
    if m.detail:
        for s in (4.68, 6.22):
            wall.box(s, 18.1, .13, .22, 23.4, FRAME, .11)
    # Corbels carry the balcony line below the two-storey crown.
    for s, w in PIERS:
        wall.box(s, 39.9, min(w, .72), .34, 1.7, TRIM, .55)
        if m.detail:
            wall.box(s, 39.45, min(w, .72)*.6, .22, .45, SHADE, .5)


def crown(m, wall):
    wall.box(WIDE/2, 41.6, WIDE, 1.0, .34, TRIM, .5)
    wall.box(WIDE/2, 41.94, WIDE, .74, .56, TILE, .37)
    if m.detail:
        for i in range(30):
            wall.panel(.45+i*(WIDE-.9)/29, 42.06, .2, .28, SHADE, .765)
        for i in range(36):
            wall.panel(.3+i*(WIDE-.6)/35, 41.66, .13, .19, SHADE, 1.02)
    for s in (.5, WIDE-.5):
        wall.box(s, 42.5, 1, RECESS, 5.25, TILE, RECESS/2)
        if m.detail:
            wall.box(s, 46.35, .56, .14, 1, TRIM, .48)
            wall.box(s, 46.05, .3, .1, .3, SHADE, .47)
    for s in (1.05, 2.9, 8.0, WIDE-1.05):
        x, y = wall.xy(s, .22)
        m.column(x, y, 42.5, .27, 4.85, TRIM, 12 if m.detail else 6, .24, cap=False)
        wall.box(s, 47.3, .68, .62, .45, TRIM, .31)
        if m.detail:
            m.column(x, y, 42.5, .34, .22, SHADE, 12)
            m.column(x, y, 47.02, .32, .1, SHADE, 12)
    for i, (s, w) in enumerate(BAYS):
        sash(m, wall, s, 42.55, w, 1.95, pane(9, i))
        wall.panel(s, 44.56, w, .76, "77746a", .08)
        sash(m, wall, s, 45.38, w, 2.0, pane(10, i))
        if m.detail:
            wall.box(s, 45.24, w, .22, .13, TRIM, .11)
            wall.box(s, 44.48, w, .18, .1, TRIM, .09)
    if m.detail:
        for s in (4.68, 6.22):
            wall.box(s, 42.5, .13, .22, 5, FRAME, .11)
    # Entablature, modillions and projecting cornice.
    wall.box(WIDE/2, 47.75, WIDE, .56, 1.2, TILE, .28)
    wall.box(WIDE/2, 48.95, WIDE, .82, .36, TRIM, .41)
    wall.box(WIDE/2, 49.31, WIDE, 1.3, .59, TRIM, .65)
    if m.detail:
        wall.box(WIDE/2, 47.75, WIDE, .7, .16, TRIM, .35)
        for i in range(14):
            wall.panel(1.1+i*(WIDE-2.2)/13, 48.22, .48, .34, SHADE, .585)
        for i in range(16):
            wall.box(.3+i*(WIDE-.6)/15, 48.93, .3, .36, .38, SHADE, 1.0)


def rear(m):
    """The city floor area leaves the upper floors short of the lot depth."""
    wall = m.wall((REAR, SOUTH), (REAR, NORTH))
    for j in range(11):
        z = 11.0+j*3.42
        for i in range(3):
            s = 2.1+i*3.35
            if m.detail:
                wall.panel(s, z-.14, 2.1, .14, TRIM, .09)
            lit = (j*5+i*7) % 13 == 3
            wall.panel(s, z, 1.9, 1.95, warm("6b5c4c") if lit else DARK, .06)
            if m.detail:
                wall.panel(s, z+.92, 1.9, .08, FRAME, .1)
                wall.panel(s, z, .08, 1.95, FRAME, .1)


def rooftop(m):
    # Low parapets stand clear of the street cornice.
    for y in (SOUTH+.15, NORTH-.15):
        m.box((WEST+REAR)/2, y, 49.05, REAR-WEST, .3, .85, STUCCO, bottom=False)
    m.box(REAR-.15, SOUTH+WIDE/2, 49.05, .3, WIDE-.6, .85, STUCCO, bottom=False)
    # Lift and stair bulkheads, with separate coping lines.
    for x, y, w, d, h in ((-9.8, .4, 6.1, 3.4, 3.1), (-1.4, .1, 4.1, 3.9, 2.6)):
        m.box(x, y, 49.05, w, d, h, YARD, top=False, bottom=False)
        m.box(x, y, 49.05+h, w+.24, d+.24, .16, "918d85")
    m.box(4.8, 2, 49.35, 2.2, 1.5, 1.35, GEAR)
    m.box(5.1, -2.2, 49.35, 1.7, 1.7, 1.1, GEAR)
    if m.detail:
        m.wall((-6.75, -1.3), (-6.75, 2.1)).panel(1.7, 49.05, .95, 2.05, FRAME, .03)
        m.column(5.1, -2.2, 50.45, .6, .14, FRAME, 12)
        for y in (1.55, 2.45):
            m.box(4.8, y, 49.05, 2.3, .14, .3, FRAME)
        m.box(5.1, -2.2, 49.05, 1.2, 1.2, .3, FRAME)
        for x, y in ((-14.8, -2.7), (-14.8, 3), (2.4, 3.6), (1.9, -3.4)):
            m.column(x, y, 49.05, .17, .75, GEAR, 8)
    # Skylight and small plant on the low rear roof.
    m.box(13.8, 1.7, 9.05, 3.4, 2.1, .55, GEAR, top=glass("566a72"), bottom=False)
    m.box(13.8, -2.5, 9.05, 2.4, 1.7, 1.25, GEAR, bottom=False)


def build(m):
    front = WEST+RECESS
    tower = rectangle((front+REAR)/2, SOUTH+WIDE/2, REAR-front, WIDE)
    m.prism(tower, -1, 49.05, STUCCO, cap=ROOF)
    low = rectangle((REAR+EAST)/2, SOUTH+WIDE/2, EAST-REAR, WIDE)
    m.prism(low, -1, 9.05, YARD, cap=ROOF)
    for y in (SOUTH+.13, NORTH-.13):
        m.box((REAR+EAST)/2, y, 9.05, EAST-REAR, .26, .55, STUCCO, bottom=False)
    m.box(EAST-.13, SOUTH+WIDE/2, 9.05, .26, WIDE-.52, .55, STUCCO, bottom=False)
    street = m.wall((front, NORTH), (front, SOUTH))
    base(m, street)
    iron_floors(m, street)
    shaft(m, street)
    crown(m, street)
    rear(m)
    rooftop(m)
