"""725 Third Avenue, a two-storey glass-fronted shop in the avenue wall.

Local +X runs south along Third Avenue and -Y faces the street.
"""
from art import brick, glass, metal, warm, window

# Survey footprint with the narrow leg behind 203 East 45th Street.
PLAN = [(-5.78, -7.37), (6.44, -7.37), (6.44, 6.11),
        (-3.84, 6.11), (-3.84, 12.03), (-5.78, 12.03)]
INNER = [(-5.5, -7.05), (6.16, -7.05), (6.16, 5.83),
         (-4.12, 5.83), (-4.12, 11.75), (-5.5, 11.75)]
PLACE = dict(name="725 Third Avenue", at=[-73.9726468, 40.7528167],
             angle=-118.77, group="building", detail=52,
             replace=[[(-5.5, -7.1), (6.2, -7.1), (6.2, 5.8), (-5.5, 5.8)]],
             view=[0, -5, 4.2, 20.6, 47, 72], anchor=[0, -1, 10.5])

ROOF, PARAPET = 8.23, 8.62
FRONT = -7.37
FLOOR = 3.72                        # estimated spandrel between storeys
FRAME = metal("77716a")
SILL = metal("a39b8e")
STONE = "cbc3b4"
WALL = brick("8c6f61")
DECK = "b9ae9b"
UNIT = metal("bfc1bd")
STEEL = metal("9aa5aa")
DARK = metal("34393b")
PANE = glass("344850")
PALE = glass("8b9a9b")
LEFT, RIGHT, BAYS = -5.46, 6.12, 6
STEP = (RIGHT-LEFT)/BAYS
# Occupied panes, identical at both levels of detail.
ROOMS = {(0, 2): warm("8a6749"), (0, 4): warm("7b6250"), (1, 3): warm("715b4b")}


def front(m):
    wall = m.wall((LEFT, FRONT+.2), (RIGHT, FRONT+.2))
    mid = wall.length/2
    # Dark glass sheets sit behind the frame; lit rooms are single bays.
    wall.panel(mid, .3, wall.length, FLOOR-.3, PANE, 0)
    wall.panel(mid, FLOOR, wall.length, 2.75, PANE, 0)
    wall.panel(mid, FLOOR+2.75, wall.length, ROOF-FLOOR-2.75, PALE, 0)
    for (floor, bay), tint in ROOMS.items():
        z, h = ((.42, 3.1), (FLOOR+.3, 2.3))[floor]
        wall.panel((bay+.5)*STEP, z, STEP-.2, h, tint, .03)
    # Timber entrance panel at the north end.
    wall.box(STEP/2, 0, STEP-.12, .1, FLOOR-.1, "80583c", .05)
    for x in (LEFT-.16, RIGHT+.16):
        m.box(x, FRONT+.16, 0, .32, .32, ROOF, STONE, top=False, bottom=False)
    wall.box(mid+STEP/2, 0, wall.length-STEP, .16, .3, DARK, .06)
    wall.box(mid, FLOOR-.15, wall.length, .2, .32, FRAME, .1)
    for i in range(BAYS+1):
        s = min(wall.length-.045, max(.045, i*STEP))
        wall.box(s, .3, .09, .17, ROOF-.3, FRAME, .1)
    if not m.detail:
        return
    wall.box(mid, FLOOR+2.72, wall.length, .1, .07, FRAME, .07)
    # Paired glazed doors in the southern bay.
    s = 5.5*STEP
    wall.panel(s, .06, STEP-.24, 2.36, glass("40565d"), .15)
    wall.box(s, 2.42, STEP-.1, .12, .08, FRAME, .16)
    for d in (-.8, 0, .8):
        wall.box(s+d, .06, .055, .06, 2.36, FRAME, .17)
    for d in (-.11, .11):
        wall.box(s+d, .85, .035, .07, .65, SILL, .22)
    # Joints and pull on the timber entrance.
    for d in (-.48, 0, .48):
        wall.panel(STEP/2+d, .1, .025, FLOOR-.45, "563b2a", .112)
    wall.box(STEP/2+.38, .95, .05, .08, .7, SILL, .14)
    # Low tables behind the glass read through slim sill rails.
    for i in range(1, 5):
        wall.box((i+.5)*STEP, .98, STEP-.1, .06, .045, FRAME, .05)
    for i in (2, 4):
        m.light(*wall.xy((i+.5)*STEP, .8), 1.7, 3, "ffc891", False)


def roof(m):
    m.cap(INNER, ROOF, DECK)
    m.sides(INNER[::-1], ROOF, INNER[::-1], PARAPET, STONE)
    m.cap(PLAN, PARAPET, SILL, holes=(INNER,))
    # Condenser on its platform, placed from the municipal survey.
    x, y = -1.49, .58
    m.box(x, y, ROOF, 3.3, 3.5, .28, "8b6555", bottom=False)
    m.box(x, y, ROOF+.28, 2.3, 2.6, 1.35, UNIT, top="d0cbbd", bottom=False)
    for d in (-.58, .58):
        m.column(x+d, y, ROOF+1.63, .47, .1, DARK, 12 if m.detail else 6)
    # Silver duct that turns around the north side of the condenser.
    m.box(-4.4, -.8, ROOF+.3, .48, 4.4, .5, STEEL)
    m.box(-2.7, -2.76, ROOF+.3, 2.92, .48, .5, STEEL)
    m.box(-2.75, 3.15, ROOF, 1.1, .9, .85, UNIT, bottom=False)
    if not m.detail:
        return
    for i in range(5):
        m.box(x, y-1.31, ROOF+.5+i*.2, 1.9, .03, .07, DARK)
    for d in (-.58, .58):
        m.box(x+d, y, ROOF+1.73, .8, .06, .025, UNIT)
        m.box(x+d, y, ROOF+1.73, .06, .8, .02, UNIT)
    for y in (-2.2, -.8, .6):
        m.box(-4.4, y, ROOF+.29, .54, .07, .54, UNIT)
        m.box(-4.4, y, ROOF, .4, .1, .3, DARK, top=False, bottom=False)
    m.box(-2, -2.76, ROOF, .1, .4, .3, DARK, top=False, bottom=False)
    # Pipe run crossing the southern half on short feet.
    a, b = (4.54, -4.12), (.96, -.5)
    m.beam((*a, ROOF+.3), (*b, ROOF+.3), .08, STEEL, 6)
    for t in (.08, .5, .85):
        m.box(a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, ROOF, .16, .16, .24, DARK, bottom=False)
    # Membrane seams, a small hatch and two vents.
    for s in (-5.2, 3.95):
        m.box(.33, s, ROOF, 11.4, .05, .025, "a49a89", bottom=False)
    m.box(4.4, 2.6, ROOF, 1, 1, .4, STONE, top=SILL, bottom=False)
    for x, y in ((2.7, 4.8), (-4.8, 8.6)):
        m.column(x, y, ROOF, .13, .6, STEEL, 8)
    # Slim rail behind the avenue parapet.
    for z in (.5, .95):
        m.box(.33, -6.72, PARAPET+z-.4, 11.4, .04, .04, FRAME)
    for i in range(7):
        m.box(-5.37+i*1.9, -6.72, ROOF, .05, .05, .94, FRAME, bottom=False)


def build(m):
    # The recessed front leaves the survey line for frames and end piers.
    shell = [(-5.78, FRONT+.21), (6.44, FRONT+.21)] + PLAN[2:]
    for i, (a, b) in enumerate(zip(shell, shell[1:]+shell[:1])):
        if i:
            m.quad((*a, 0), (*b, 0), (*b, PARAPET), (*a, PARAPET), WALL)
    front(m)
    # Coping band across the avenue, with a soffit over the glass.
    m.box(.33, FRONT+.16, ROOF, 12.22, .32, PARAPET-ROOF, STONE, top=False)
    roof(m)
