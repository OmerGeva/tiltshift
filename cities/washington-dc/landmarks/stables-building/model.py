"""Painted brick block of 1906 with three shopfronts under a dormered mansard."""
from math import cos, sin, pi
from art import rectangle, brick, glass, warm, lit, metal, shingle

PLACE = dict(
    name="Stables Building",
    at=[-77.0232911, 38.8952798],
    angle=0,
    group="civic",
    detail=52,
    replace=[[0, 0, 6, 6]],
    view=[8, 0, 11, 19.35, 54, -148],
)

FRONT, SOUTH, NORTH = 15.3, -11.72, 11.68
RIDGE = 13.95                 # back edge of the front mansard
ROOF, REAR, EAVE = 22.66, 19.45, 18.95
PARAPET = 23.02
cream = brick("ebe4d0")
weathered = brick("a39d90")
trim = "ddd6c3"
sill = "aeb2ac"
taupe = "81776b"
cornice = "675f55"
white = "dedcd3"
felt = "4e5458"
dark = glass("3d4a52")
room = warm("4b4a43")

# Three brick sections, three, four and three windows wide, south to north.
SECTIONS = ((0, 7.35, 3), (7.35, 16.05, 4), (16.05, 23.4, 3))
OCCUPIED = {(0, 1), (0, 6), (1, 4), (1, 5), (1, 9), (2, 2), (2, 8), (3, 7)}


def faces(m, path, z, top, tint):
    for a, b in zip(path, path[1:]):
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)


def vault(m, x, y, z, length, width, across=False):
    """A cream barrel skylight on a low curb."""
    n = 6 if m.detail else 3
    w, d = (width, length) if across else (length, width)
    m.box(x, y, z, w, d, .3, white, top=False, bottom=False)

    def at(j, end):
        u = width/2*cos(pi*j/n)
        h = z+.3+.62*sin(pi*j/n)
        return (x-u, y+end*length/2, h) if across else (x+end*length/2, y+u, h)
    for j in range(n):
        m.quad(at(j, -1), at(j, 1), at(j+1, 1), at(j+1, -1), "ddd6b9")
        if 0 < j < n-1 or j == n-1:
            m.tri(at(0, 1), at(j+1, 1), at(j, 1), "cfc8ad")
            m.tri(at(0, -1), at(j, -1), at(j+1, -1), "cfc8ad")
    if m.detail:
        for t in (-.5, 0, .5):
            for j in range(n):
                p, q = at(j, t), at(j+1, t)
                m.beam((*p[:2], p[2]+.02), (*q[:2], q[2]+.02), .045, "b7b198", 3)


def condenser(m, x, y, z, w=1.35, d=1.05, fans=2, across=False):
    if across:
        w, d = d, w
    m.box(x, y, z, w, d, 1.05, "b4b9b7", bottom=False)
    if m.detail:
        for j in range(fans):
            t = (j+.5)/fans-.5
            m.column(x+(0 if across else t*w), y+(t*d if across else 0),
                     z+1.05, .27, .07, "414b50", 8)


def shell(m):
    a, b = RIDGE, .6
    # The rear wing sits a storey lower, beside a west light well.
    high = [(b, SOUTH), (a, SOUTH), (a, NORTH), (-15.78, 11.64), (-15.78, 3.9),
            (-13.5, 3.9), (-13.5, -4.4), (b, -4.4)]
    low = [(-15.77, -11.74), (b, SOUTH), (b, -4.4), (-13.5, -4.4), (-15.78, -4.4)]
    m.cap(high, ROOF, felt)
    m.cap(low, REAR, "596064")
    m.cap([(-15.78, -4.4), (-13.5, -4.4), (-13.5, 3.9), (-15.78, 3.9)], 3.4, "555b5c")
    faces(m, high[:2], -3, ROOF, weathered)
    faces(m, high[2:4], -3, ROOF, weathered)
    faces(m, high[3:5], -3, ROOF, weathered)
    faces(m, high[4:7], 3.4, ROOF, weathered)
    faces(m, high[6:]+high[:1], REAR, ROOF, weathered)
    faces(m, [low[4], low[0], low[1]], -3, REAR, weathered)
    faces(m, low[3:5], 3.4, REAR, weathered)
    faces(m, [(a, SOUTH), (FRONT, SOUTH)], -3, EAVE, weathered)
    faces(m, [(FRONT, SOUTH), (FRONT, NORTH)], -3, EAVE, cream)
    faces(m, [(FRONT, NORTH), (a, NORTH)], -3, EAVE, weathered)
    # Light coping traces the roof edge, light well and change in level.
    h = PARAPET-ROOF
    for x, y, w, d in ((-.92, 11.5, 29.74, .3), (7.27, -11.55, 13.36, .3),
                       (a-.17, -.02, .34, 22.74), (-15.63, 7.62, .3, 7.46),
                       (-14.5, 4.05, 1.96, .3), (-13.35, -.25, .3, 8.3),
                       (-6.3, -4.25, 13.8, .3), (.75, -7.9, .3, 7.0)):
        m.box(x, y, ROOF, w, d, h, white, bottom=False)
    for x, y, w, d in ((-7.6, -11.6, 16.3, .25), (-15.65, -8.0, .25, 6.95)):
        m.box(x, y, REAR, w, d, .28, "a4a6a0", bottom=False)


def mansard(m, wall):
    y, d = (SOUTH+NORTH)/2, NORTH-SOUTH
    foot = rectangle((RIDGE+15.22)/2, y, 15.22-RIDGE, d-.6)
    peak = rectangle(RIDGE+.09, y, .18, d-.6)
    m.prism(foot, EAVE, PARAPET, shingle("776f61"), white, roof=peak)
    # Party walls stand just proud of the slope at both ends.
    for v in (SOUTH+.16, NORTH-.16):
        foot = rectangle((RIDGE+15.42)/2, v, 15.42-RIDGE, .32)
        peak = rectangle(RIDGE+.19, v, .38, .32)
        m.prism(foot, EAVE, PARAPET+.12, weathered, white, roof=peak)
    for j in range(6):
        s = wall.length*(j+.5)/6
        z = 19.55
        wall.box(s, z, 1.42, 1.0, 1.95, "b6bbb6", -.62)
        wall.panel(s, z+.28, .88, 1.45, room if j == 4 else dark, -.07)
        # Small pediment, open to the slope behind.
        l, r, t = s-.86, s+.86, z+2.58
        front = [wall.pt(l, z+1.95, 0), wall.pt(r, z+1.95, 0), wall.pt(s, t, 0)]
        back = [wall.pt(l, z+1.95, -1.15), wall.pt(r, z+1.95, -1.15), wall.pt(s, t, -1.15)]
        m.tri(*front, "c5c8c1")
        m.quad(front[1], back[1], back[2], front[2], "8d918b")
        m.quad(back[0], front[0], front[2], back[2], "8d918b")
        m.quad(back[0], back[1], front[1], front[0], "9a9e98")
        if m.detail:
            wall.panel(s, z+.97, .88, .07, white, -.03)
            wall.panel(s, z+.28, .06, 1.45, white, -.04)
            wall.box(s, z+.14, 1.6, .22, .13, white, -.04)


def windows(m, wall):
    pitch = 3.42
    bay = 0
    for a, b, count in SECTIONS:
        inset = .95 if count == 3 else .7
        step = (b-a-2*inset)/count
        for k in range(count):
            s = a+inset+step*(k+.5)
            for floor in range(4):
                z = 5.55+floor*pitch
                pane = room if (floor, bay) in OCCUPIED else dark
                if floor == 3:
                    # Round-headed windows belong to the top brick storey.
                    if m.detail:
                        wall.arch(s, z-.05, 1.34, 2.32, trim, .045, 8)
                    wall.arch(s, z, 1.06, 2.12, pane, .08, 8 if m.detail else 4)
                else:
                    wall.panel(s, z, 1.06, 2.05, pane, .08)
                    if m.detail:
                        wall.box(s, z+2.05, 1.36, .12, .2, trim, .06)
                if m.detail:
                    wall.box(s, z-.17, 1.36, .24, .16, sill, .1)
                    wall.panel(s, z+1.0, 1.06, .075, sill, .12)
                    wall.panel(s, z, .05, 1.98, sill, .11)
            bay += 1
        # Corbelled head to each recessed brick field.
        wall.box((a+b)/2, 18.02, b-a-.75, .16, .17, trim, .06)
        if m.detail:
            wall.box((a+b)/2, 17.86, b-a-1.05, .1, .13, trim, .04)
    if m.detail:
        for s in (7.35, 16.05):
            wall.box(s, 4.8, .13, .13, 13.3, "c9c2b0", .09)


def shopfronts(m, wall):
    for i, (a, b, count) in enumerate(SECTIONS):
        c, w = (a+b)/2, b-a-1.55
        wall.panel(c, .1, w, 4.15, taupe, .05)
        wall.box(c, 4.22, w+.55, .42, .4, taupe, .2)
        parts = 2 if count == 3 else 3
        step = (w-.4)/parts
        for j in range(parts):
            s = c+step*(j+.5-parts/2)
            door = j == (1 if parts == 3 or i == 0 else 0)
            z = .15 if door else .95
            wall.panel(s, z, step-.42, 2.98-z, room if door and i == 1 else dark, .09)
            wall.panel(s, 3.42, step-.42, .52, dark, .09)
            if m.detail:
                wall.panel(s, z, .1, 2.98-z, "302f2c" if door else taupe, .12)
                if not door:
                    wall.panel(s, .3, step-.62, .48, "938a7d", .08)
        if m.detail:
            wall.box(c, 4.55, w+.75, .56, .1, "9b9184", .24)
            for e in (-1, 1):
                wall.box(c+e*(w/2-.1), .1, .24, .16, 4.1, "938a7d", .08)
    # A narrow blank canopy marks the central school entrance.
    wall.box(11.7, 3.08, 4.4, .95, .16, metal("a9aeab"), .5)
    for s in (.45, 7.0, 16.4, 22.95):
        x, y = wall.xy(s, .3)
        if m.detail:
            wall.box(s, 2.35, .1, .34, .1, "343736", .17)
            m.ellipsoid(x, y, 2.66, .22, .22, .22, lit("ffe9bd"), 8, 5)
        m.light(x, y, 2.65, 4.2, "ffc27a")


def cornices(m, wall):
    # The roof edge in the survey is this projecting shelf.
    c = wall.length/2
    wall.box(c, 18.32, wall.length, .32, .34, cornice, .14)
    wall.box(c, 18.66, wall.length, .76, .3, cornice, .22, top="8a8478")
    if m.detail:
        n = 40
        for j in range(n):
            wall.box(wall.length*(j+.5)/n, 18.42, .2, .3, .24, "7d7468", .4)


def rooftop(m):
    # Stair and lift head.
    m.box(6.9, -2.2, ROOF, 3.5, 4.9, 2.25, "8d9290", top="555c60", bottom=False)
    for x, y, w, d in ((6.9, .13, 3.74, .24), (6.9, -4.53, 3.74, .24),
                       (5.15, -2.2, .24, 4.42), (8.65, -2.2, .24, 4.42)):
        m.box(x, y, ROOF+2.25, w, d, .2, white)
    if m.detail:
        m.box(7.1, -3.4, ROOF+2.25, 1.0, .8, .25, "a7685c")
    for x, y in ((-10.1, 7.7), (10.0, 7.4), (-9.1, .1)):
        vault(m, x, y, ROOF, 4.0, 1.9)
    vault(m, -.4, 2.0, ROOF, 2.4, 1.7, True)
    vault(m, -11.2, -8.0, REAR, 4.0, 1.8)
    for x, y, w in ((-5.3, 9.0, 1.6), (-.7, 9.1, 2.3), (-13.7, 6.2, 1.5),
                    (-5.6, 3.9, 1.6), (-5.4, -1.9, 1.6), (-3.0, -1.9, 1.6), (0, -1.9, 1.6)):
        condenser(m, x, y, ROOF, w)
    condenser(m, -8.5, -6.2, REAR, 2.3, 1.1, 3)
    condenser(m, -7.0, -8.6, REAR, 2.3, 1.1, 3, True)
    # Air handler and long exhaust housings.
    m.box(-1.8, 3.85, ROOF, 3.6, .95, .9, "6fa493", bottom=False)
    m.box(-7.1, 6.6, ROOF, .75, 3.0, .7, "9da3a2", bottom=False)
    m.box(6.7, 8.6, ROOF, .75, 3.0, .7, "9da3a2", bottom=False)
    # Two low stacks rise behind the mansard at the section walls.
    for y in (-4.1, 3.9):
        m.box(13.15, y, ROOF, 1.25, .5, 1.05, "756d63", top=white, bottom=False)
    if m.detail:
        m.column(2.4, -2.0, ROOF, .4, .65, white, 10)
        m.column(1.5, 7.7, ROOF, .28, .5, white, 8)
        m.column(-14, -9.6, REAR, .34, .5, white, 8)
        m.box(-4.7, -6.0, REAR, .8, .8, .4, "969b98", pi/4)
        m.box(5.4, -10.0, ROOF, .3, 2.7, .35, white)


def build(m):
    wall = m.wall((FRONT, SOUTH), (FRONT, NORTH))
    shell(m)
    mansard(m, wall)
    windows(m, wall)
    shopfronts(m, wall)
    cornices(m, wall)
    rooftop(m)
    # A single high window looks north over the garage.
    side = m.wall((RIDGE, NORTH), (-15.78, 11.64))
    side.panel(4.4, 19.6, 1.1, 1.7, dark, .06)
