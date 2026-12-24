"""601 West Fifth, a limestone bank with timber fins and a drive-through · Austin, Texas."""
from art import ashlar, glass, lit, metal, rectangle, window

PLACE = {'name': '601 West Fifth',
 'at': [-97.749054, 30.2685267],
 'angle': -18.1,
 'group': 'building',
 'order': 101,
 'view': [-.5, -1, 4, 20.15, 58, 100],
 'detail': 62,
 'replace': [[0, 0, 3, 3]],
 'anchor': [0, 5, 11.4],
 # Survey trees that no longer stand in the 2021 and 2025 references.
 'clear': [[-6, 18.6, 5, 5], [10.4, 8, 3.4, 3.4]]}

STONE = ashlar("d9c6a1")
COPING = "c9bda3"
FRAME = metal("cdd3cf")
STEEL = metal("a9afac")
SLATE = "596064"
TIMBER = "4b3a30"
SLAT = "705442"
DARK = glass("3f5555")
SOFFIT = "a99f8c"

# Survey outline in the building's own axes: a 11.9 x 19 m block with a stepped
# northwest corner, and a narrower canopy reaching south.
W, E, S, N = -6.1, 5.8, -4.35, 14.65
STEP_X, STEP_Y = -4.75, 11.2
DECK, TOP = 8.9, 10.2           # 2017 laser returns
STAIR_X, STAIR_Y = -4.3, 1.75   # recess behind the outside stair
PORCH_X, PORCH_Y = -2.8, 12.1   # open corner on Fifth Street
SOUTH, CAN_W, CAN_E, CAN_TOP = -19.6, -2.9, 3.15, 4.4


def glazing(m, wall, s, z, widths, rows, lights=(), out=.05):
    """One dark sheet with a pale grid. 'lights' are occupied (column, row) panes."""
    total, height = sum(widths), rows[-1]
    left = s-total/2
    edge = [left]
    for w in widths:
        edge.append(edge[-1]+w)
    wall.panel(s, z, total, height, DARK, out)
    for i, j in lights:
        a, b = edge[i], edge[i+1]
        wall.panel((a+b)/2, z+rows[j]+.1, b-a-.18, rows[j+1]-rows[j]-.2, window("6b6250"), out+.04)
    if m.detail:
        for u in edge:
            wall.box(u, z, .085, .16, height, FRAME, out+.06)
        for h in rows:
            wall.box(s, z+h-.04, total+.085, .14, .08, FRAME, out+.06)
    else:
        wall.panel(s, z+height-.12, total, .14, FRAME, out+.08)


def fin(m, x, y):
    """Slatted timber blade standing off the west wall."""
    z, h, deep, thick = 3.1, 5.55, 1.25, .34
    m.box(x-deep/2, y, z, deep, thick, h, TIMBER)
    if m.detail:
        n = 16
        for j in range(n):
            low = z+.08+j*h/n
            # Walk each edge with the outside on the right.
            for a, b in (((x-deep, y-thick/2), (x, y-thick/2)), ((x, y+thick/2), (x-deep, y+thick/2)),
                         ((x-deep, y+thick/2), (x-deep, y-thick/2))):
                w = m.wall(a, b)
                w.panel(w.length/2, low, w.length, .21, SLAT, .025)


def shell(m):
    low = [(STAIR_X, S), (E, S), (E, N), (PORCH_X, N), (PORCH_X, PORCH_Y), (STEP_X, PORCH_Y),
           (STEP_X, STEP_Y), (W, STEP_Y), (W, STAIR_Y), (STAIR_X, STAIR_Y)]
    middle = [(STAIR_X, S), (E, S), (E, N), (STEP_X, N), (STEP_X, STEP_Y), (W, STEP_Y),
              (W, STAIR_Y), (STAIR_X, STAIR_Y)]
    upper = [(W, S), (E, S), (E, N), (STEP_X, N), (STEP_X, STEP_Y), (W, STEP_Y)]
    t = .34
    inner = [(W+t, S+t), (E-t, S+t), (E-t, N-t), (STEP_X+t, N-t), (STEP_X+t, STEP_Y-t), (W+t, STEP_Y-t)]
    m.prism(low, -.7, 3.1, STONE, cap=False)
    m.prism(middle, 3.1, 7.9, STONE, cap=False)
    m.prism(upper, 7.9, TOP, STONE, cap=False)
    # Undersides of the two open corners.
    m.quad((STEP_X, PORCH_Y, 3.1), (STEP_X, N, 3.1), (PORCH_X, N, 3.1), (PORCH_X, PORCH_Y, 3.1), SOFFIT)
    m.quad((W, S, 7.9), (W, STAIR_Y, 7.9), (STAIR_X, STAIR_Y, 7.9), (STAIR_X, S, 7.9), SLATE)
    m.cap(inner, DECK, "e6e5dd")
    m.cap(upper, TOP, COPING, holes=[inner])
    m.sides(inner[::-1], DECK, inner[::-1], TOP, "cfcabd")
    # Limestone pier at the corner of the porch, and the pencil post by the stair.
    m.box(STEP_X+.43, N-.43, -.7, .86, .86, 3.8, STONE, top=False, bottom=False)
    m.column(W+.12, S+.12, -.6, .09, 8.5, STEEL, 6, cap=False)


def fifth_street(m):
    wall = m.wall((E, N), (STEP_X, N))
    glazing(m, wall, 1.95, .8, [1.5], [0, 2.75, 3.8, 4.9, 6.95, 8], lights=[(0, 3)])
    glazing(m, wall, wall.length-1.25, 3.3, [1.2], [0, 1.6, 2.7, 4.4, 5.4])
    porch = m.wall((PORCH_X, N), (PORCH_X, PORCH_Y))
    glazing(m, porch, porch.length/2, .05, [1.15, 1.15], [0, 1.4, 2.9])
    back = m.wall((PORCH_X, PORCH_Y), (STEP_X, PORCH_Y))
    back.panel(.98, 0, 1.05, 2.3, SLATE)
    m.light(-3.8, 13.3, 2.8, 3.6, "ffc888")


def parking_side(m):
    # The first bay sits on the stepped corner. Three more share the long wall.
    notch = m.wall((STEP_X, N), (STEP_X, STEP_Y))
    main = m.wall((W, STEP_Y), (W, STAIR_Y))
    rows = [0, 1.35, 2.5, 4.2, 5.1]
    glazing(m, notch, notch.length/2, 3.3, [1.2, 1.2], rows)
    for i in range(3):
        glazing(m, main, 1.7+3*i, 3.3, [1.22, 1.22], rows, lights=[(1, 2)] if i == 1 else [])
    for y in (14.3, 11.55):
        fin(m, STEP_X, y)
    for y in (11, 8, 5, 2):
        fin(m, W, y)
    # Glazed entry with a pair of white-framed doors.
    s, w = 2.55, 4.3
    main.panel(s, .02, w, 2.85, DARK, .05)
    main.panel(s-1.62, .5, .86, 1.6, window("7a6a50"), .09)
    main.box(s, 2.8, w+.1, .16, .12, FRAME, .1)
    if m.detail:
        for u in (-2.15, -1.05, 1.05, 2.15):
            main.box(s+u, 0, .09, .16, 2.85, FRAME, .1)
        for u in (-.52, .52):
            for side in (-.47, .47):
                main.panel(s+u+side, .05, .13, 2.25, "edf0eb", .13)
            for z, h in ((.05, .25), (2.15, .15)):
                main.panel(s+u, z, 1.05, h, "edf0eb", .125)
        main.box(s, 2.3, 2.1, .13, .1, FRAME, .1)
    m.light(-7.4, 8.6, 2.7, 4.2, "ffc888")


def stair(m):
    """Two flights rise south to a landing, then back north into the recess."""
    back = m.wall((STAIR_X, STAIR_Y), (STAIR_X, S))
    side = m.wall((W, STAIR_Y), (STAIR_X, STAIR_Y))
    for w in (back, side):
        w.panel(w.length/2, -.6, w.length, 8.5, SLATE, .03)
    back.panel(1.1, 4.7, 1.0, 2.2, "858b8b", .07)
    out, inn, turn, mid, head = -6.85, -5.25, -2.7, 2.6, 4.65
    m.box(-6.05, turn-.75, mid-.18, 2.7, 1.5, .18, "9aa19e")
    m.box(inn, 1.2, head-.18, 1.1, 1.1, .18, "9aa19e")

    def flight(x, y0, z0, y1, z1, width):
        d = .3
        for side in (-1, 1):
            u = x+side*width/2
            for a, b in ((u-.04, u-.04), (u+.04, u+.04)):
                quad = [(a, y0, z0-d), (a, y1, z1-d), (a, y1, z1), (a, y0, z0)]
                m.quad(*quad, STEEL)
                m.quad(*quad[::-1], STEEL)
            m.quad((u-.04, y0, z0), (u+.04, y0, z0), (u+.04, y1, z1), (u-.04, y1, z1), STEEL)
            m.quad((u-.04, y1, z1), (u+.04, y1, z1), (u+.04, y0, z0), (u-.04, y0, z0), STEEL)
            if m.detail:
                m.beam((u, y0, z0+.95), (u, y1, z1+.95), .035, STEEL, 4)
                m.beam((u, y0, z0+.5), (u, y1, z1+.5), .022, STEEL, 4)
                for j in range(4):
                    t = j/3
                    y, z = y0+(y1-y0)*t, z0+(z1-z0)*t
                    m.beam((u, y, z), (u, y, z+.95), .03, STEEL, 4)
        if m.detail:
            n = round((z1-z0)/.19)
            for j in range(n):
                m.box(x, y0+(y1-y0)*(j+.5)/n, z0+(z1-z0)*(j+.5)/n-.08, width-.1, .3, .07, "8d9391")
        else:
            m.quad((x-width/2, y0, z0-.05), (x+width/2, y0, z0-.05),
                   (x+width/2, y1, z1-.05), (x-width/2, y1, z1-.05), "8d9391")
            m.quad((x-width/2, y1, z1-.05), (x+width/2, y1, z1-.05),
                   (x+width/2, y0, z0-.05), (x-width/2, y0, z0-.05), "8d9391")

    flight(out, .95, .1, turn, mid, 1.05)
    flight(inn, turn, mid, .7, head, 1.05)
    if m.detail:
        path = [(-7.38, turn, mid), (-7.38, turn-1.48, mid), (-4.72, turn-1.48, mid)]
        for h in (.5, .95):
            m.rail([(x, y, z+h) for x, y, z in path], .033, STEEL, 4)
        for x, y, z in path:
            m.beam((x, y, z), (x, y, z+.95), .03, STEEL, 4)


def nueces_street(m):
    wall = m.wall((E, S), (E, N))
    s = 4.85-S
    glazing(m, wall, s, 3.15, [1.26]*5, [0, 2.05, 4.1, 5.05], lights=[(3, 1), (4, 1), (1, 0)])
    glazing(m, wall, s, .05, [1.26]*5, [0, 1.25, 2.75], lights=[(0, 1)])
    # Slim entrance canopy hung from two pairs of raking rods.
    wall.box(s, 2.86, 7.7, 1.45, .17, STEEL, .73)
    for u in (-.45, .45):
        m.beam(wall.pt(s+u, 8.75, .12), wall.pt(s+u, 3, 1.32), .045, "e3e5df", 5 if m.detail else 3)
        wall.box(s+u, 8.6, .16, .2, .34, STEEL, .1)
    if m.detail:
        wall.box(s+.1, .05, .12, .16, 2.75, FRAME, .16)
        wall.box(s-1.1, .05, .12, .16, 2.75, FRAME, .16)
        for j in range(7):
            # Little brackets that hold the coping over the frontage.
            wall.box(s-3.6+1.2*j, TOP, .06, .3, .14, "e3e5df", -.12)
    m.light(6.6, 4.8, 2.7, 4.6, "ffc888")


def drive_through(m):
    mid, wide = (CAN_W+CAN_E)/2, CAN_E-CAN_W
    glazed = SOUTH+1.2
    # Solid roof, then an open bay under pale translucent panels.
    m.box(mid, (S+glazed)/2, CAN_TOP-.34, wide, S-glazed, .34, "a4aaa7", top="dedcd2")
    for x in (CAN_W+.09, CAN_E-.09):
        m.box(x, (SOUTH+glazed)/2, CAN_TOP-.34, .18, 1.2, .34, STEEL)
    m.box(mid, SOUTH+.09, CAN_TOP-.34, wide-.36, .18, .34, STEEL)
    m.box(mid, (SOUTH+.18+glazed)/2, CAN_TOP-.14, wide-.36, 1.02, .07, "bfcac9")
    if m.detail:
        for j in range(1, 4):
            m.box(CAN_W+wide*j/4, (SOUTH+.18+glazed)/2, CAN_TOP-.07, .08, 1.02, .09, STEEL)
        for j in range(1, 6):
            m.box(mid, S-14*j/6, CAN_TOP, wide-.2, .05, .04, "c8c7be", bottom=False)
    # Upstand screen at the far end, seen above the roof.
    m.box(mid, SOUTH+.12, CAN_TOP, wide, .1, 1.05, "c3cac5")
    for y in (-11.9, SOUTH+.25):
        for x in (CAN_W+.15, CAN_E-.15):
            m.box(x, y, -.6, .24, .24, CAN_TOP+.28, STEEL, top=False, bottom=False)
    # Metal mesh closes the end bay between its posts.
    m.box(mid, SOUTH+.25, .75, wide-.5, .06, 2.9, "747d77")
    if m.detail:
        m.box(mid, SOUTH+.25, 2.1, wide-.5, .13, .11, STEEL)
        for j in range(1, 4):
            m.box(CAN_W+wide*j/4, SOUTH+.25, .1, .08, .13, 3.95, STEEL)
    # The lanes run across the canopy between raised islands.
    for j, y in enumerate((-8.1, -11.9, -15.7)):
        m.box(mid, y, -.5, 5.2, .95, .64, "bdb8aa")
        if j == 1:
            m.box(.6, y, .14, 1.35, .82, 2.35, "2e3b3a")
        elif m.detail:
            m.box(.6, y, .14, .6, .55, 1.4, "6f7977")
        if m.detail:
            for x in (CAN_W+.75, CAN_E-.75):
                m.column(x, y, .14, .09, .95, "a65f47", 6)
    west = m.wall((CAN_W, S), (CAN_W, SOUTH))
    for y in (-6.3, -10, -13.8):
        west.box(S-y, CAN_TOP-.31, .62, .1, .24, "2c3431", .06)
        west.panel(S-y, CAN_TOP-.26, .42, .13, lit("5fd488"), .13)
    if m.detail:
        for y in (-6.3, -10, -13.8, -17.2):
            m.light(mid, y, 1.5, 2.6, "ffdfae")
    # High window and shade over the canopy. The south wall is not in the photos.
    south = m.wall((STAIR_X, S), (E, S))
    glazing(m, south, 5.5, 5, [1.2]*3, [0, 2])
    south.box(5.5, 7.05, 4, .8, .12, STEEL, .4)


def roof(m):
    for x, y, w, d, h in ((-.15, 6.65, 2.3, 2.1, 1.2), (-3.6, -.9, 2.1, 2.3, 1.2)):
        m.box(x, y, DECK, w, d, h, "b9b4a6", top="cbc7ba", bottom=False)
        if m.detail:
            m.column(x-.35, y+.2, DECK+h, .55, .1, "656d6d", 12)
            for wall in m.walls(rectangle(x, y, w, d)):
                for z in (.35, .6, .85):
                    wall.panel(wall.length/2, DECK+z, wall.length*.72, .1, "8f8f86", .03)
    if m.detail:
        # Plumbing vents and curbs. Loosely placed.
        for x, y, r, h in ((1.5, 10.6, .26, .45), (.7, 10.2, .2, .55), (-3, 12.4, .22, .4),
                           (-2.4, 11.6, .13, .6), (-2.2, 2.7, .28, .45), (.4, 1.2, .12, .5)):
            m.column(x, y, DECK, r, h, "8b9190", 8)
        m.box(4.4, 9.4, DECK, .8, .8, .3, "d2d0c6", bottom=False)


def build(m):
    shell(m)
    fifth_street(m)
    parking_side(m)
    stair(m)
    nueces_street(m)
    drive_through(m)
    roof(m)
