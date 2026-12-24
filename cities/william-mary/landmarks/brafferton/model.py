"""The Brafferton, 1723. A two-storey brick house with a steep hipped roof."""
from math import cos, sin, pi
from art import brick, glass, rectangle, shingle, warm
from details import hip

PLACE = dict(name="The Brafferton", at=[-76.70828999827, 37.27046172705], angle=4.41,
             group="attraction", view=[0, 0, 6.8, 20.35, 58, 150], detail=60,
             anchor=[0, 0, 16.2], replace=[])

# Metres above the median lidar grade. Local +X follows the long axis.
W, D = 15.85, 10.4            # brick walls
EW, ED, EAVE = 16.84, 11.6, 8.33  # outer roof edge
RIDGE, SLOPE = 13.53, .9
LONG, SHORT = (-5.95, -3.0, 0, 3.0, 5.95), (-3.05, 3.05)

WALL = brick("b58c72")
RUBBED = "ad705b"             # orange-red gauged brick at openings and belt
CREAM = "ece4cf"
CREAM_SHADE = "d9cfb6"
SLATE = shingle("6c6865")
CAP = "5d5a59"
STEP = "9b9f9a"
PANE = glass("3f5560")
ROOM = warm("4b5552")


def window(f, s, z, w, h, rows, occupied):
    """Cream frame, small sash panes, projecting sill and a flat brick arch."""
    m = f.model
    pane = ROOM if occupied else PANE
    if not m.detail:
        f.panel(s, z, w, h, CREAM, .05)
        f.panel(s, z+.13, w-.28, h-.26, pane, .1)
        return
    f.panel(s, z-.06, w+.32, h+.38, RUBBED, .025)
    f.panel(s, z+.1, w-.2, h-.2, pane, .055)
    for sign in (-1, 1):
        f.box(s+sign*(w/2-.06), z, .13, .16, h, CREAM, .06)
    f.box(s, z+h-.13, w, .16, .13, CREAM, .062)
    f.box(s, z-.05, w+.14, .28, .14, CREAM, .07)
    for i in (1, 2, 3):
        f.panel(s+(i/4-.5)*(w-.24), z+.09, .035, h-.2, CREAM, .09)
    for j in range(1, rows):
        mid = j == rows//2
        f.panel(s, z+.1+(h-.23)*j/rows-(.04 if mid else .018),
                w-.24, .08 if mid else .036, CREAM, .095)


def dormer(m, x, y, out, occupied):
    """Gabled dormer. `out` is the outward normal of its eave."""
    ox, oy = out
    sx, sy = -oy, ox          # to the right when facing outward, counterclockwise
    ew = abs(ox) > 0
    half = (EW if ew else ED)/2
    face = 7.55 if ew else 4.95
    hw, plate, peak = .74, 10.72, 11.36

    def pt(side, dist, z):
        return (x*(not ew)+ox*dist+sx*side, y*ew+oy*dist+sy*side, z)

    def back(z):              # horizontal distance where the main roof reaches z
        return half-(z-EAVE)/SLOPE
    base = EAVE+(half-face)*SLOPE-.05
    # Front, triangular gable and the two flush-boarded cheeks.
    m.quad(pt(-hw, face, base), pt(hw, face, base), pt(hw, face, plate), pt(-hw, face, plate), CREAM)
    m.tri(pt(-hw, face, plate), pt(hw, face, plate), pt(0, face, peak-.06), CREAM_SHADE)
    m.tri(pt(hw, face, base), pt(hw, back(plate)-.05, plate), pt(hw, face, plate), CREAM)
    m.tri(pt(-hw, back(plate)-.05, plate), pt(-hw, face, base), pt(-hw, face, plate), CREAM)
    # Small roof with a slight projection beyond the face.
    k = (peak-plate)/hw
    e, ez, f = hw+.13, plate-.13*k+.05, face+.16
    top = peak+.05
    b0, b1 = back(ez)-.06, back(top)-.06
    m.quad(pt(e, f, ez), pt(e, b0, ez), pt(0, b1, top), pt(0, f, top), SLATE)
    m.quad(pt(-e, b0, ez), pt(-e, f, ez), pt(0, f, top), pt(0, b1, top), SLATE)
    # Cream barge boards, also closing the underside at the front.
    for s in (-1, 1):
        q = [pt(s*e, f, ez-.13), pt(0, f, top-.15), pt(0, f, top-.01), pt(s*e, f, ez-.01)]
        m.quad(*(q[::-1] if s > 0 else q), CREAM)
    if m.detail:
        m.quad(pt(-e, f, ez-.05), pt(e, f, ez-.05), pt(e, face, ez-.05), pt(-e, face, ez-.05), CREAM_SHADE)
    wall = m.wall(pt(-hw, face, 0)[:2], pt(hw, face, 0)[:2])
    pane = ROOM if occupied else PANE
    z, h = base+.2, plate-base-.28
    wall.panel(hw, z, .94, h, pane, .03)
    if m.detail:
        for i in (1, 2):
            wall.panel(hw+(i/3-.5)*.94, z, .035, h, CREAM, .055)
        for j in range(1, 6):
            wall.panel(hw, z+h*j/6-.02, .94, .07 if j == 3 else .035, CREAM, .06)
        wall.box(hw, z-.09, 1.2, .16, .09, CREAM, .06)


def chimney(m, x):
    """Rectangular stack with a corbelled brick cap."""
    m.box(x, 0, 12.2, 1.36, 1.3, 2.94, WALL, top=False, bottom=False)
    for i, (z, h) in enumerate(((15.1, .17), (15.27, .17), (15.44, .24))):
        g = .13*(i+1)
        m.box(x, 0, z, 1.36+g, 1.3+g, h, RUBBED if i == 1 else WALL)
    m.box(x, 0, 15.68, 1.5, 1.44, .2, WALL, top="4d4543")


def door(f, s, rear=False):
    """Panelled double door below a transom and a bracketed pediment."""
    m = f.model
    f.panel(s, 1.08, 1.86, 3.36, CREAM, .06)
    f.panel(s, 1.12, 1.4, 2.42, CREAM_SHADE, .1)
    f.panel(s, 3.72, 1.4, .58, ROOM, .1)
    if m.detail:
        f.panel(s, 1.12, .035, 2.42, "8d8570", .125)
        for sign in (-1, 1):
            f.box(s+sign*.83, 1.08, .2, .2, 3.36, CREAM, .08)
            for z, h in ((1.28, .62), (2.05, .72), (2.92, .46)):
                f.panel(s+sign*.35, z, .46, h, CREAM, .125)
        for i in range(1, 6):
            f.panel(s+(i/6-.5)*1.4, 3.72, .032, .58, CREAM, .12)
        f.panel(s, 4.0, 1.4, .032, CREAM, .125)
    f.box(s, 3.55, 1.7, .22, .13, CREAM, .1)
    f.box(s, 4.44, 1.94, .1, .3, RUBBED, .03)
    # Closed gable, a solid wedge reaching .7 m from the wall.
    z, half, rise, o = 4.92, 1.27, .56, .7
    f.box(s, z-.16, 2*half, o, .16, CREAM, o/2)
    a, b, c = (f.pt(s-half, z, o), f.pt(s+half, z, o), f.pt(s, z+rise, o))
    p, q, r = (f.pt(s-half, z, 0), f.pt(s+half, z, 0), f.pt(s, z+rise, 0))
    m.tri(a, b, c, CREAM_SHADE)
    m.quad(b, q, r, c, CREAM)
    m.quad(p, a, c, r, CREAM)
    if m.detail:
        m.rail([a, c, b], .055, CREAM, 4)
        for sign in (-1, 1):
            f.box(s+sign*.98, z-.5, .17, .44, .34, CREAM, .22)


def steps(m, y, side):
    """Semicircular stone treads in front of a door."""
    n = 14 if m.detail else 7
    for i in range(5):
        r = 1.02+.27*(4-i)
        arc = [(r*1.12*cos(pi*j/n), y+side*r*sin(pi*j/n)) for j in range(n+1)]
        m.prism(arc if side > 0 else arc[::-1], -.3 if i == 0 else .2*i,
                .2*(i+1), STEP, "b0b3ad")
    if m.detail:
        for x in (-1.06, 1.06):
            a, b = (x, y+side*.15), (x*1.2, y+side*1.75)
            m.rail([(*a, 1.93), (*b, 1.17)], .028, "4b4e4c", 4)
            for p, z0, z1 in ((a, .98, 1.93), (b, .2, 1.17)):
                m.beam((*p, z0), (*p, z1), .025, "4b4e4c", 4)


def west_porch(m):
    """Small gabled shelter found in the lidar beside the west wall."""
    x0, x1, y, hw = -9.98, -W/2, -1.05, 1.08
    ez, top = 2.12, 2.7
    for s in (-1, 1):
        m.box(x0+.16, y+s*.86, -.3, .15, .15, 2.42, CREAM)
    m.quad((x0, y-hw, ez), (x1, y-hw, ez), (x1, y, top), (x0, y, top), SLATE)
    m.quad((x1, y+hw, ez), (x0, y+hw, ez), (x0, y, top), (x1, y, top), SLATE)
    m.tri((x0+.02, y+hw, ez-.02), (x0+.02, y-hw, ez-.02), (x0+.02, y, top-.04), CREAM)
    m.box((x0+x1)/2, y, ez-.17, x1-x0-.06, 2*hw-.1, .15, CREAM)


def planter(m, x, y):
    """Clipped evergreen in a square black tub, one each side of the entry."""
    m.box(x, y, -.2, .95, .95, .95, "30383a", top="4c4032")
    m.column(x, y, .78, .54, 1.65, "3f6a40", 9 if m.detail else 6, .05)


def build(m):
    # Brick shell with a slightly proud foundation and a rubbed belt course.
    ring = rectangle(0, 0, W, D)
    m.prism(rectangle(0, 0, W+.12, D+.12), -.6, .98, WALL)
    m.prism(ring, .98, 8.05, WALL, cap=False)
    south, east, north, west = walls = m.walls(ring)
    m.prism(rectangle(0, 0, W+.09, D+.09), 4.84, 5.06, RUBBED)

    # Cornice, modillions and the main hipped roof.
    m.box(0, 0, 7.74, W+.12, D+.12, .28, CREAM, top=False)
    m.box(0, 0, 8.02, EW-.16, ED-.16, .17, CREAM, top=False)
    m.box(0, 0, 8.19, EW, ED, .14, CREAM_SHADE, top=False)
    hip(m, 0, 0, EAVE, EW, ED, RIDGE-EAVE, SLATE, 5.36)
    if m.detail:
        for f in walls:
            n = round(f.length/.62)
            for i in range(n+1):
                f.box(f.length*i/n, 7.88, .15, .34, .14, CREAM, .22)
        m.beam((-2.68, 0, RIDGE), (2.68, 0, RIDGE), .07, CAP, 5)
        for sx in (-1, 1):
            for sy in (-1, 1):
                m.beam((sx*EW/2, sy*ED/2, EAVE), (sx*2.68, 0, RIDGE), .05, CAP, 4)

    for x in (-2.25, 2.25):
        chimney(m, x)
    for i, x in enumerate((-2.95, 0, 2.95)):
        dormer(m, x, 0, (0, 1), i == 2)
        dormer(m, x, 0, (0, -1), i == 0)
    dormer(m, 0, -.12, (1, 0), False)
    dormer(m, 0, -.12, (-1, 0), False)

    # Five sash bays on each long front, two widely spaced bays at the ends.
    lit = {(0, 0, 1), (0, 1, 3), (1, 0, 0), (2, 0, 3), (2, 1, 0), (2, 1, 2), (3, 1, 1)}
    for k, f in enumerate(walls):
        bays = SHORT if k % 2 else LONG
        for i, x in enumerate(bays):
            s = f.length/2+x
            window(f, s, 5.45, 1.14, 2.02, 6, (k, 1, i) in lit)
            if k % 2 or i != 2:
                window(f, s, 1.72, 1.2, 2.78, 8, (k, 0, i) in lit)
    for f in (north, south):
        door(f, W/2)
    steps(m, D/2, 1)
    steps(m, -D/2, -1)
    west_porch(m)
    for x in (-3.95, 3.95):
        planter(m, x, 6.85)
    m.light(0, 6.6, 3.3, 4.5, "ffc488")

    # Brick apron at the yard entrance, laid on the actual slope.
    with m.drape():
        m.cap([(-5, 5.5), (5, 5.5), (5, 8.1), (1.5, 9.4), (-1.5, 9.4), (-5, 8.1)], .07, "b07a68")
