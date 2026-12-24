"""217 Second Street, the McMillan Building of 1912. Metres. See source.json.

Local -Y faces 2nd Street, +X faces Tehama Street and +Y faces the alley.
"""
from art import brick, glass, metal, warm, window

PLACE = dict(name="217 Second Street", at=[-122.39761585, 37.78659770], angle=-44.8,
             group="building", order=95, view=[0, -2, 8, 19.55, 51, 6], detail=56,
             replace=[[[-8.6, -13.1], [8.8, -13.1], [8.8, 13.1], [-8.6, 13.1]]])

X0, X1, Y0, Y1 = -8.85, 9.1, -13.4, 12.95
ROOF, TOP = 16.15, 17.45
FACE = .2                              # depth of the recessed window bays
SILLS = (6.8, 9.95, 13.15)
TALL = 2.15
BAYS = [2.6 + 4.25*i for i in range(4)]
WIDE = 3.0
SIDE = (9.7, 14.1, 18.4, 22.8)         # single openings along Tehama
# Occupied sashes as (floor, bay, sash). Both levels of detail share them.
FRONT_LIT = {(0, 1, 0), (0, 1, 1), (0, 3, 2), (1, 2, 1), (1, 2, 2), (2, 0, 1), (2, 3, 0)}
CORNER_LIT = {(0, 2), (2, 0), (2, 1)}
SIDE_LIT = {(0, 1), (1, 3), (2, 0)}
REAR_LIT = {(0, 2), (2, 1)}

RED = brick("9a5140")
DEEP = brick("81443a")
SOLDIER = brick("ab6350")
FRAME = metal("3d3835")
PANE = glass("4b5c66")
ROOM = window("776b59")
CORNICE = metal("77604e")
SHADE = metal("5a493e")
BELT = metal("46524e")
IRON = metal("54423a")
UNIT = metal("a9aeab")


def shell(m):
    plan = [(X0, Y0+FACE), (X1, Y0+FACE), (X1, Y1), (X0, Y1)]
    inner = [(X0+.45, Y0+.72), (X1-.45, Y0+.72), (X1-.45, Y1-.45), (X0+.45, Y1-.45)]
    m.sides(plan, -1.4, plan, TOP, RED)
    m.sides(inner[::-1], ROOF, inner[::-1], TOP, DEEP)
    m.cap(plan, TOP, metal("b9b4a8"), [inner[::-1]])
    m.cap(inner, ROOF, "c3c4be")


def triple(m, wall, s, z, lit, out):
    """Three double-hung sashes. A lit sash keeps its own pane at any scale."""
    wall.panel(s, z, WIDE, TALL, PANE, out)
    step = WIDE/3
    for j in range(3):
        if j in lit:
            wall.panel(s+(j-1)*step, z+.1, step-.24, TALL-.2, ROOM, out+.03)
    if m.detail:
        for j in range(4):
            wall.box(s+(j-1.5)*(step-.045), z, .16, .12, TALL, FRAME, out+.05)
        wall.box(s, z+TALL*.49, WIDE, .08, .09, FRAME, out+.05)
        wall.box(s, z+TALL-.1, WIDE, .1, .1, FRAME, out+.05)


def single(m, wall, s, z, w, h, lit):
    wall.panel(s, z, w, h, PANE, .04)
    if lit:
        wall.panel(s, z+.1, w-.22, h-.2, ROOM, .07)
    if m.detail:
        wall.box(s, z+h*.49, w, .08, .09, FRAME, .07)
        for side in (-1, 1):
            wall.box(s+side*(w/2-.04), z, .09, .08, h, FRAME, .07)
        wall.box(s, z-.16, w+.24, .22, .16, SOLDIER, .09)
        wall.box(s, z+h, w+.3, .12, .3, SOLDIER, .04)


def front(m, wall):
    length = wall.length
    # Full-height brick piers stand proud of the three upper window rows.
    limits = [0] + [v for s in BAYS for v in (s-WIDE/2-.08, s+WIDE/2+.08)] + [length]
    for a, b in zip(limits[::2], limits[1::2]):
        wall.box((a+b)/2, 6.45, b-a, FACE, 9.25, RED, FACE/2)
    for a, b in zip(limits[::2], limits[1::2]):
        wall.box((a+b)/2, -1.4, b-a-.12, FACE, 7.05, RED, FACE/2)
    wall.box(length/2, 5.65, length, FACE, .8, RED, FACE/2)
    wall.box(length/2, 15.7, length, FACE, 1.4, RED, FACE/2)
    for f, z in enumerate(SILLS):
        for i, s in enumerate(BAYS):
            triple(m, wall, s, z, [j for j in range(3) if (f, i, j) in FRONT_LIT], .03)
            if m.detail:
                wall.box(s, z-.15, WIDE+.14, .26, .15, SOLDIER, .13)
                if f < 2:
                    # Patterned brick spandrels, simplified to a raised frame and field.
                    low = z+TALL+.12
                    high = SILLS[f+1]-.24
                    wall.box(s, low, WIDE-.1, .1, high-low, SOLDIER, .04)
                    wall.box(s, low+.12, WIDE-.36, .1, high-low-.24, DEEP, .07)
                else:
                    wall.box(s, z+TALL, WIDE+.1, .12, .34, SOLDIER, .06)
                    for k in (-1, 0, 1):
                        wall.box(s+k*.3, 15.36, .2, .12, .55+.12*(k == 0), SOLDIER, FACE+.03)
    # Restored shopfront. The left bay is the building entrance.
    for i, s in enumerate(BAYS):
        w = WIDE+.16
        wall.panel(s, -.55, w, 6.15, PANE, .03)
        if i in (1, 3):
            wall.panel(s+(.52 if i == 1 else -.52), .85, .9, 3.0, warm("8f7354"), .06)
        if i == 0:
            wall.panel(s, .1, 1.05, 2.45, warm("8f7354"), .06)
        wall.box(s, 4.15, w, .16, .2, FRAME, .08)
        wall.box(s, -1.4, w, .16, 1.75 if i else 1.45, FRAME, .08)
        if m.detail:
            for j in range(4):
                wall.box(s+(j-1.5)*(w-.12)/3, .3, .12, .16, 5.35, FRAME, .085)
            wall.box(s, 5.5, w, .16, .15, FRAME, .08)


def tehama(m, wall):
    for f, z in enumerate(SILLS):
        triple(m, wall, 3.0, z, [j for j in range(3) if (f, j) in CORNER_LIT], .04)
        if m.detail:
            wall.box(3.0, z-.16, WIDE+.2, .22, .16, SOLDIER, .1)
            wall.box(3.0, z+TALL, WIDE+.2, .12, .3, SOLDIER, .05)
        for i, s in enumerate(SIDE):
            single(m, wall, s, z, 1.35, 2.1, (f, i) in SIDE_LIT)
    # Shop glass turns the corner, then small windows sit above taller openings.
    wall.panel(3.0, .75, 3.9, 4.8, PANE, .04)
    wall.panel(3.65, .95, 1.15, 2.95, warm("8f7354"), .07)
    wall.box(3.0, 4.15, 3.9, .14, .2, FRAME, .08)
    if m.detail:
        for j in range(4):
            wall.box(3.0+(j-1.5)*1.26, .75, .12, .14, 4.8, FRAME, .08)
        wall.box(3.0, .6, 4.0, .16, .17, FRAME, .08)
        wall.box(3.0, 5.42, 3.9, .14, .15, FRAME, .08)
    for i, s in enumerate(SIDE):
        single(m, wall, s, 4.2, 1.2, 1.0, False)
        wall.panel(s, .35, 1.2, 2.55, FRAME if i == 2 else PANE, .04)
    if m.detail:
        m.beam(wall.pt(16.3, .2, .12), wall.pt(16.3, 16.6, .12), .07, IRON, 5)


def cornice(m, wall, tall):
    """The deep front cornice returns for about six metres along Tehama."""
    back = 5.8
    # Front runs past the corner. The return starts at the wall plane.
    for z, h, out, paint in ((15.85, .42, .1, CORNICE), (16.72, .33, .86, SHADE),
                             (17.05, .4, 1.06, CORNICE)):
        y = Y0-out/2
        # The top moulding also covers the pier depth behind the wall line.
        inside = FACE if z > 17 else 0
        m.box((X0+X1+out)/2, y+inside/2, z, X1-X0+out, out+inside, h, paint)
        m.box(X1+out/2, Y0+(back+inside)/2, z, out, back-inside, h, paint)
    # Continuous bed mould under the brackets.
    m.box((X0+X1+.3)/2, Y0-.15, 16.27, X1-X0+.3, .3, .45, SHADE)
    m.box(X1+.15, Y0+back/2-.1, 16.27, .3, back-.2, .45, SHADE)
    if m.detail:
        for i in range(21):
            x = X0+.3+(X1-X0-.6)*i/20
            m.box(x, Y0-.53, 16.4, .24, .5, .32, CORNICE)
        for i in range(7):
            m.box(X1+.53, Y0+.35+i*.84, 16.4, .5, .24, .32, CORNICE)
        for i in range(44):
            m.box(X0+.2+(X1-X0-.4)*i/43, Y0-.17, 15.98, .19, .15, .22, CORNICE)
    # Belt course above the shops.
    m.box((X0+X1+.34)/2, Y0-.17, 6.02, X1-X0+.34, .34, .38, BELT)
    m.box(X1+.17, Y0+back/2, 6.02, .34, back, .38, BELT)
    # A thin coping line carries the plain brick parapet to the alley.
    tall.box((back+tall.length)/2, 16.78, tall.length-back, .16, .22, SOLDIER, .06)


def fire_escape(m):
    x = X0+BAYS[0]
    y = Y0-.56
    levels = (6.55, 9.72, 12.95)
    for k, z in enumerate(levels):
        m.box(x, y, z, 3.3, .98, .1, IRON)
        m.box(x, y-.46, z+.88, 3.3, .06, .07, IRON)
        if k < 2:
            a, b = (x+1.1, y, z+.1), (x-.9, y, levels[k+1])
            for d in (-.24, .24):
                if m.detail or d < 0:
                    m.beam((a[0], y+d, a[2]), (b[0], y+d, b[2]), .055, IRON, 4)
            if m.detail:
                for j in range(1, 10):
                    t = j/10
                    m.box(a[0]+(b[0]-a[0])*t, y, a[2]+(b[2]-a[2])*t, .24, .46, .035, IRON)
        if m.detail:
            for j in range(8):
                m.box(x-1.62+j*3.24/7, y-.46, z+.1, .045, .045, .78, IRON)
            for s in (-1, 1):
                m.box(x+s*1.62, y, z+.88, .05, .92, .06, IRON)
                m.beam((x+s*1.3, y-.35, z), (x+s*1.3, Y0, z-.75), .045, IRON, 4)
    if m.detail:
        # Gooseneck ladder over the cornice and drop stair over the entrance.
        for d in (-.2, .2):
            m.beam((x+1.2+d, Y0-1.12, 13.05), (x+1.2+d, Y0-1.12, 18.1), .035, IRON, 4)
            m.beam((x+1.2+d, Y0-1.12, 18.1), (x+1.2+d, Y0+.6, 18.1), .035, IRON, 4)
        for j in range(13):
            m.box(x+1.2, Y0-1.12, 13.4+j*.36, .4, .035, .035, IRON)
        m.beam((x-1.2, y, 6.5), (x+1.2, y, 3.8), .05, IRON, 4)


def rooftop(m):
    # Rear stair house, flush with the Tehama corner.
    m.box(7.28, 10.88, ROOF, 3.6, 3.7, 2.62, metal("85827c"), top="b5b4ad")
    m.box(7.28, 10.88, 18.77, 3.78, 3.88, .18, metal("65635f"), top="b5b4ad")
    # Four and six heat pumps in one line, as seen in the laser survey.
    m.box(-4.1, -7.5, ROOF, 5.4, 6.8, .07, "8f908c")
    for y in (-9.7, -8.05, -6.85, -5.25, 2.2, 3.65, 5.4, 6.95, 8.45, 9.9):
        m.box(-4.1, y, ROOF+.12, 1.2, 1.0, 1.12, UNIT, top="c0c3bf")
        if m.detail:
            m.column(-4.1, y, ROOF+1.24, .38, .06, metal("50565a"), 10)
            m.box(-4.1, y-.51, ROOF+.35, .95, .04, .65, metal("747b7c"))
    m.box(-7.05, -.85, ROOF, 2.35, 3.6, .72, "a9a69d", top="bcbab2")
    m.box(-4.9, -2.2, ROOF, 1.85, 1.75, 1.2, UNIT, top="b9bcb8")
    m.box(3.35, -1.75, ROOF, 1.7, 1.8, 1.2, UNIT, top="b9bcb8")
    m.column(-1.5, -6.05, ROOF, .28, 1.05, metal("8d9190"), 8)
    # Flue on the Tehama parapet.
    m.column(8.72, -2.2, ROOF, .2, 2.6, metal("9a6a52"), 8)
    if m.detail:
        m.column(8.72, -2.2, ROOF+2.4, .27, .2, metal("845844"), 8)
        for a, b in ((-9.2, -5.4), (2.0, 10.2)):
            m.box(-3.3, (a+b)/2, ROOF+.1, .16, b-a, .14, metal("d0d2ce"))


def build(m):
    shell(m)
    face = m.wall((X0, Y0+FACE), (X1, Y0+FACE))
    side = m.wall((X1, Y0), (X1, Y1))
    rear = m.wall((X1, Y1), (X0, Y1))
    front(m, face)
    tehama(m, side)
    cornice(m, face, side)
    for f, z in enumerate((3.2,)+SILLS):
        for i in range(4):
            single(m, rear, 2.6+i*4.25, z, 1.35, 2.0, (f-1, i) in REAR_LIT)
    fire_escape(m)
    rooftop(m)
