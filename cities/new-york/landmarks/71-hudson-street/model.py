"""71 Hudson Street, a through-block loft from Hudson Street to Staple Street."""
from math import cos, pi, sin

from art import brick, glass, metal, shingle, standing_seam, warm, window

PLACE = dict(name="71 Hudson Street", at=[-74.0092161, 40.7182587], angle=-7.7,
             group="building", view=[4, 0, 14, 20.05, 51, -128],
             anchor=[0, 0, 28], detail=60, replace=[[0, 0, 18, 4]],
             # Trim only the sliver of No. 73 that crosses the party line.
             buildingCut=[[11, 2.33, 10, 2]])

# Local X runs from Staple Street to Hudson Street. Y runs north to No. 73.
WEST, EAST, SOUTH, NORTH = -14.45, 14.55, -4.25, 3.34
MID = (SOUTH + NORTH) / 2
THICK = .45

RED = brick("b56a55")
SIDE = brick("927063")
REAR = brick("aa7061")
TRIM = "4d3530"
IRON = metal("2b2c30")
SASH = "25282c"
SLATE = shingle("7c8580")
SEAM = standing_seam("85868a")
DECK = "8b7969"
RAIL = metal("4a4c50")
PANES = ("3d5361", "4a6270", "344853")

# Distance from the gable centre and height, one side at a time.
FLEMISH = [(3.79, 23.0), (3.3, 23.0), (3.22, 23.45), (3.02, 23.95), (2.72, 24.35),
           (2.5, 24.6), (2.42, 25.1), (2.42, 25.75), (1.95, 25.8), (1.72, 26.0),
           (1.55, 26.35), (1.5, 26.7), (.8, 26.78), (.4, 26.95)]
STEPPED = [(3.79, 23.2), (3.25, 23.2), (3.25, 24.4), (2.65, 24.4), (2.65, 25.5),
           (2.05, 25.5), (2.05, 26.6)]
# Roof section from the south eave, over the flat deck, to the north gutter.
ROOF = [(SOUTH, 22.6), (-2.0, 25.83), (.65, 25.83), (2.45, 23.1), (NORTH, 23.1)]


def pane(floor, bay, side):
    """The same few occupied rooms are used at both levels of detail."""
    seed = (floor*47 + bay*29 + side*61 + floor*bay*13) % 97
    if seed % 6 == 0:
        return warm("7c8e94")
    return window("647985") if seed % 13 == 1 else glass(PANES[seed % 3])


def profile_wall(m, x0, x1, half, tint, coping):
    """A thin wall across the roof with the given outline."""
    line = [(MID-d, z) for d, z in half] + [(MID+d, z) for d, z in reversed(half)]
    for (a, u), (b, v) in zip(line, line[1:]):
        if b-a > .001:
            m.quad((x1, a, 0), (x1, b, 0), (x1, b, v), (x1, a, u), tint)
            m.quad((x0, b, 0), (x0, a, 0), (x0, a, u), (x0, b, v), tint)
        m.quad((x0, a, u), (x1, a, u), (x1, b, v), (x0, b, v), coping)
    for y, order in ((line[0][0], 1), (line[-1][0], -1)):
        z = line[0][1]
        a, b = (x0, x1) if order > 0 else (x1, x0)
        m.quad((a, y, 0), (b, y, 0), (b, y, z), (a, y, z), tint)
    return line


def arched(wall, s, z, w, h, rise, tint, out, n):
    """An opening with a shallow or round curved head."""
    spring = z+h-rise
    wall.panel(s, z, w, spring-z, tint, out)
    edge = [wall.pt(s+w/2*cos(pi*i/n), spring+rise*sin(pi*i/n), out) for i in range(n+1)]
    for a, b in zip(edge, edge[1:]):
        wall.model.tri(wall.pt(s, spring, out), a, b, tint)


def hood(wall, s, spring, w, rise, band, tint, out, n):
    def at(i, k):
        a = pi*i/n
        return wall.pt(s+(w/2+k)*cos(a), spring+(rise+k)*sin(a), out)
    for i in range(n):
        wall.model.quad(at(i, 0), at(i, band), at(i+1, band), at(i+1, 0), tint)


def anchor(wall, s, z, k=1):
    """Decorative iron masonry anchor."""
    wall.panel(s, z-.42*k, .1, .84*k, TRIM, .07)
    wall.panel(s, z+.08*k, .42*k, .1, TRIM, .08)


def hudson_front(m):
    wall = m.wall((EAST, SOUTH), (EAST, NORTH))
    c = wall.length/2
    bays = [c+(i-1.5)*1.73 for i in range(4)]
    n = 6 if m.detail else 4

    # Dark cast-iron shopfront with columns between the glazed bays.
    wall.panel(c, .25, wall.length-.1, 4.1, IRON, .05)
    for i, s in enumerate((1.35, c, wall.length-1.35)):
        wall.panel(s, .55, 1.9, 2.55, warm("807969") if i == 1 else glass("3b464c"), .12)
        wall.panel(s, 3.3, 1.9, .72, glass("4a575d"), .12)
    for s in (.2, 2.6, wall.length-2.6, wall.length-.2):
        if .5 < s < wall.length-.5:
            m.column(*wall.xy(s, .26), .3, .17, 3.95, IRON, 8 if m.detail else 5, cap=False)
            if m.detail:
                wall.box(s, 3.85, .5, .5, .4, IRON, .26)
                wall.box(s, .25, .5, .5, .35, IRON, .26)
        else:
            wall.box(s, .25, .4, .36, 4.05, IRON, .15)
    wall.box(c, 4.25, wall.length, .5, .38, IRON, .22)
    wall.box(c, 4.63, wall.length+.06, .8, .22, IRON, .35)
    if m.detail:
        for i in range(24):
            wall.box((i+.5)*wall.length/24, 4.47, .15, .16, .16, IRON, .54)
        for s in (1.35, c, wall.length-1.35):
            wall.panel(s, .55, .07, 2.55, SASH, .17)
        wall.box(c, 3.12, wall.length-.5, .12, .14, IRON, .15)
    # Former loading platform, with one step.
    wall.box(c, 0, wall.length-.1, 1.15, .27, metal("55575a"), .57)

    # Four 1880 floors, then the round-headed row and paired attic windows of 1896.
    for floor, sill, h in ((2, 5.55, 2.85), (3, 9.55, 2.6), (4, 13.4, 2.35), (5, 17.05, 2.1)):
        wall.box(c, sill-.2, wall.length, .16, .2, TRIM, .08)
        spring = sill+h-.24
        for i, s in enumerate(bays):
            arched(wall, s, sill, 1.24, h, .24, SASH, .045, n)
            wall.panel(s, sill+.07, 1.08, h-.36, pane(floor, i, 0), .085)
            hood(wall, s, spring, 1.24, .24, .23, TRIM, .11, n)
            if m.detail:
                wall.panel(s, sill+h*.48, 1.1, .08, SASH, .11)
                for j in (-1, 1):
                    wall.box(s+j*.77, sill, .13, .1, spring-sill, brick("9d5845"), .05)
        for i in range(5):
            s = c+(i-2)*1.73
            half = .22
            wall.panel(s, spring-.06, half*2 if 0 < i < 4 else .3, .2, TRIM, .1)
        if m.detail and floor > 2:
            for s in (.36, wall.length-.36):
                anchor(wall, s, sill+1.35)
    wall.box(c, 20.15, wall.length, .16, .19, TRIM, .08)
    for i, s in enumerate(bays):
        arched(wall, s, 20.34, 1.2, 2.3, .6, SASH, .045, n)
        arched(wall, s, 20.42, 1.04, 2.14, .52, pane(6, i, 0), .085, n)
        hood(wall, s, 22.04, 1.2, .6, .17, brick("9d5845"), .09, n)
        if m.detail:
            wall.panel(s, 21.35, 1.06, .08, SASH, .12)
            anchor(wall, s, 23.05, .62)
    wall.box(c, 23.32, 4.3, .14, .13, TRIM, .07)
    for i in (-1, 1):
        s = c+i*.85
        arched(wall, s, 23.45, 1.22, 1.3, .14, SASH, .045, 4)
        for j in (-1, 1):
            wall.panel(s+j*.28, 23.53, .48, 1.05, pane(7, i+1, 0), .085)
        hood(wall, s, 24.61, 1.22, .14, .15, TRIM, .1, 4)
    if m.detail:
        for s, z in ((c-1.75, 25.1), (c, 25.55), (c+1.75, 25.1)):
            anchor(wall, s, z, .7)
        wall.box(c, 25.62, 4.75, .1, .1, TRIM, .05)

    # Urns stand on the shoulders of the curved gable.
    for y in (SOUTH+.25, NORTH-.25):
        x, sides = EAST-.23, 8 if m.detail else 5
        m.box(x, y, 23.0, .42, .42, .2, TRIM)
        m.lathe(x, y, [(.1, 23.2), (.21, 23.42), (.18, 23.62), (.05, 23.7), (0, 23.92)], TRIM, sides)


def staple_front(m):
    wall = m.wall((WEST, NORTH), (WEST, SOUTH))
    c = wall.length/2
    for i in range(3):
        s = c+(i-1)*2.3
        wall.panel(s, .1, 1.75, 3.35, brick("7f4c42"), .035)
        if i == 1:
            wall.panel(s, .1, 1.15, 2.5, metal("3b3f43"), .08)
        else:
            wall.panel(s, 1.2, 1.35, 1.75, SASH, .06)
            wall.panel(s, 1.28, 1.2, 1.6, pane(1, i, 1), .09)
    wall.panel(c, 3.7, wall.length, .25, TRIM, .05)
    for floor, sill, h in ((2, 5.55, 2.2), (3, 9.45, 2.1), (4, 13.3, 1.95),
                           (5, 16.95, 1.85), (6, 20.4, 1.75), (7, 23.75, 1.3)):
        for i in range(3 if floor < 7 else 2):
            s = c+(i-1)*2.3 if floor < 7 else c+(i-.5)*2
            wall.panel(s, sill, 1.12, h, SASH, .045)
            wall.panel(s, sill+.07, .98, h-.14, pane(floor, i, 1), .085)
            if m.detail:
                wall.panel(s, sill+h*.48, 1, .07, SASH, .11)
                wall.box(s, sill-.14, 1.36, .14, .14, "9b8d80", .06)
                wall.panel(s, sill+h, 1.36, .18, "9b8d80", .06)
                for j in (-1, 1):
                    for z in (.3, h-.4):
                        wall.box(s+j*.66, sill+z, .07, .09, .16, TRIM, .05)


def south_wall(m):
    # The alley exposes this side. A steep slate band covers its sixth floor.
    wall = m.wall((WEST, SOUTH), (EAST, SOUTH))
    wall.panel(wall.length/2-.05, 19.9, wall.length-1.5, 2.68, SLATE, .06)
    for floor, sill in ((3, 9.7), (4, 13.5), (5, 16.8)):
        for i, s in enumerate((6.2, 17.4, 21.6)):
            wall.panel(s, sill, .95, 1.75, SASH, .04)
            wall.panel(s, sill+.07, .81, 1.61, pane(floor, i, 2), .08)
            if m.detail:
                wall.panel(s, sill+.84, .85, .07, SASH, .11)
                wall.box(s, sill-.13, 1.15, .12, .13, "867268", .05)


def rail(m, x0, y0, x1, y1, z):
    m.beam((x0, y0, z+1.02), (x1, y1, z+1.02), .035, RAIL, 4)
    count = max(1, round((abs(x1-x0)+abs(y1-y0))/(1.6 if m.detail else 4.5)))
    for i in range(count+1):
        t = i/count
        x, y = x0+(x1-x0)*t, y0+(y1-y0)*t
        m.beam((x, y, z), (x, y, z+1.02), .025, RAIL, 4)
    if m.detail:
        m.beam((x0, y0, z+.54), (x1, y1, z+.54), .018, RAIL, 4)


def roof(m):
    a, b = WEST+THICK, EAST-THICK
    for i, ((y, z), (v, w)) in enumerate(zip(ROOF, ROOF[1:])):
        m.quad((a, y, z), (b, y, z), (b, v, w), (a, v, w),
               (SLATE, DECK, shingle("59636b"), "777a7c")[i])
    # Slate cross gable near the middle of the alley side.
    x, w, y0, y1 = -7.5, 2, SOUTH+.02, -1.0
    front = [(x-w, y0), (x+w, y0)]
    m.quad((*front[0], 22.5), (*front[1], 22.5), (*front[1], 26.1), (*front[0], 26.1), SLATE)
    m.tri((*front[0], 26.1), (*front[1], 26.1), (x, y0, 27.15), SLATE)
    m.quad((x+w, y0, 22.5), (x+w, y1, 22.5), (x+w, y1, 26.1), (x+w, y0, 26.1), SLATE)
    m.quad((x-w, y1, 22.5), (x-w, y0, 22.5), (x-w, y0, 26.1), (x-w, y1, 26.1), SLATE)
    m.quad((x+w, y0, 26.1), (x+w, y1, 26.1), (x, y1, 27.15), (x, y0, 27.15), SLATE)
    m.quad((x-w, y1, 26.1), (x-w, y0, 26.1), (x, y0, 27.15), (x, y1, 27.15), SLATE)
    m.tri((x+w, y1, 26.1), (x-w, y1, 26.1), (x, y1, 27.15), SLATE)
    wall = m.wall(*front)
    wall.panel(w, 23.6, 1.15, 1.65, SASH, .04)
    wall.panel(w, 23.68, 1, 1.49, pane(7, 4, 2), .08)

    # Standing-seam enlargement behind the front gable.
    for x0, x1, top in ((.8, 4.6, 26.1), (4.6, 11.4, 26.62)):
        m.box((x0+x1)/2, -3.07, 22.5, x1-x0, 2.3, top-22.5, SEAM, top=DECK, bottom=False)
    if m.detail:
        m.box(8, -4.24, 26.55, 6.86, .08, .12, RAIL)
    rail(m, 4.7, -4.12, 11.3, -4.12, 26.62)

    # Stair enclosure, mechanical box, skylight and a masonry block at the rear.
    m.box(1.85, -1.1, 25.83, 2.7, 1.75, 2.12, metal("5d6266"), top="6f7274", bottom=False)
    m.box(-3.75, -.1, 25.83, 2.55, 1.5, 1.05, metal("c8c9c5"), top="d8d8d3", bottom=False)
    m.box(-13.25, -.75, 25.83, 1.2, 1.3, 1.6, REAR, top=TRIM, bottom=False)
    for i in range(2):
        x = -1.9+i*.85
        m.quad((x-.36, -3.6, 23.66), (x+.36, -3.6, 23.66),
               (x+.36, -2.3, 25.52), (x-.36, -2.3, 25.52), glass("aebfc3"))
    rail(m, -13.8, .6, 13.7, .6, 25.83)
    rail(m, -13.8, -1.95, -9.6, -1.95, 25.83)
    rail(m, -5.4, -1.95, .7, -1.95, 25.83)

    # Low evergreens and the small red tree that rises beside the gable.
    m.box(6.5, -3.85, 26.62, 3.1, .5, .45, "6c5646", bottom=False)
    for i in range(4):
        m.column(5.4+i*.74, -3.85, 27.07, .34, 1.05, "4c6247", 6, .08)
    m.box(11.2, -1.2, 25.83, .8, .8, .6, "6c5646", bottom=False)
    m.beam((11.2, -1.2, 26.4), (11.2, -1.2, 27.4), .05, "5a463b", 4)
    for x, y, z, r in ((11.2, -1.2, 27.65, .72), (11.65, -.85, 27.35, .48), (10.75, -1.55, 27.3, .5)):
        m.ellipsoid(x, y, z, r, r, r, "a85a50", 7 if m.detail else 5, 4 if m.detail else 3)
    if m.detail:
        for x, y in ((-11, -1), (-11, -.1), (5.6, -.6), (7.2, -.6)):
            m.box(x, y, 25.83, .65, .55, .45, "d9d5ca", bottom=False)
        m.box(6.4, -.6, 25.83, .6, .8, .7, "705d4d", bottom=False)


def build(m):
    a, b = WEST+THICK, EAST-THICK
    m.quad((a, SOUTH, 0), (b, SOUTH, 0), (b, SOUTH, 22.6), (a, SOUTH, 22.6), SIDE)
    m.quad((b, NORTH, 0), (a, NORTH, 0), (a, NORTH, 23.1), (b, NORTH, 23.1), SIDE)
    profile_wall(m, b, EAST, FLEMISH, RED, TRIM)
    profile_wall(m, WEST, a, STEPPED, REAR, "8a7a70")
    hudson_front(m)
    staple_front(m)
    south_wall(m)
    roof(m)
