"""351 California Street (J. Harold Dollar Building). Metres. See source.json."""
from art import ashlar, brick, clay, glass, metal, warm, window

PLACE = dict(name="351 California Street", at=[-122.40076355, 37.79288078], angle=8.98,
             group="building", view=[0, 0, 34, 18.4, 50, 121], detail=54,
             anchor=[0, 2, 78],
             replace=[[[-19.8, -13.1], [-4.9, -13.1], [-4.9, -.6], [12.9, -.6],
                       [12.9, -13.1], [20.5, -13.1], [20.5, 12.6], [-19.8, 12.6]]])

BRICK = brick("8c5949")
STONE = ashlar("ddd5c6")
TRIM = "d5cab7"
SHADE = "b1a591"
SASH = "d9d4c8"
DARK = glass("37434b")
BRONZE = metal("6b5236")
DECK = "cbcac4"

# Wall faces from the survey. The rear court opens south, above the podium
# next door. x0/x1 are Sansome and the east flank, y1 is California.
X0, X1, Y0, Y1 = -19., 20.65, -14.2, 12.85
BODY = [(X0, Y0), (-4.6, Y0), (-4.6, -.9), (12.5, -.9), (12.5, Y0), (X1, Y0), (X1, Y1), (X0, Y1)]
SILL, STOREY, FLOORS = 17.8, 3.81, 12
DECK_Z, TOP = 65.6, 66.75


def skirt(p):
    """A band on the three street-facing sides, p metres out from the brick."""
    return [(X1+p, Y0), (X1+p, Y1+p), (X0-p, Y1+p), (X0-p, Y0), (X0, Y0), (X0, Y1), (X1, Y1), (X1, Y0)]


def crown(p):
    """The main cornice stops soon after it turns onto the plain sides."""
    return [(X0-p, Y0-.65*p), (-16.4, Y0-.65*p), (-16.4, Y0), (X0, Y0), (X0, Y1), (X1, Y1),
            (X1, 11.15), (X1+p, 11.15), (X1+p, Y1+p), (X0-p, Y1+p)]


def pane(side, bay, floor):
    seed = (41*bay + 59*floor + 17*bay*floor + 23*floor*floor + 67*side) % 101
    return warm("7d6a50") if seed < 12 else window("68747a") if seed < 21 else DARK


def opening(m, wall, s, z, w, h, paint, sill=True):
    if m.detail:
        wall.panel(s, z-.06, w+.18, h+.12, SASH, .05)
        wall.panel(s, z, w, h, paint, .1)
        wall.panel(s, z+h*.5, w, .09, SASH, .15)
        if sill:
            wall.box(s, z-.26, w+.4, .4, .2, TRIM)
    else:
        wall.panel(s, z, w, h, paint, .1)


def bays(wall, n, margin):
    pitch = (wall.length-2*margin)/n
    return [margin+pitch*(i+.5) for i in range(n)]


def base(m, wall, side, n, margin):
    spots = bays(wall, n, margin)
    for i, s in enumerate(spots):
        if m.detail:
            wall.arch(s, .35, 3.65, 8.2, TRIM, .06, 10)
            wall.arch(s, .35, 3.2, 7.97, SHADE, .1, 10)
        # Shop lights are varied. The fanlights above the bronze bar stay dark.
        wall.arch(s, .35, 2.75, 7.7, DARK, .15, 8 if m.detail else 4)
        if (i*3+side) % 5 < 2:
            wall.panel(s, .7, 2.35, 3.5, warm("8c7350"), .2)
        if m.detail:
            wall.panel(s, 4.4, 2.75, .5, BRONZE, .25)
            for dx in (-.48, .48):
                wall.panel(s+dx, .35, .1, 6.7, BRONZE, .24)
        opening(m, wall, s, 9.75, 1.5, 1.95, pane(side+5, i, 1), False)
        opening(m, wall, s, 13.1, 1.5, 2.05, pane(side+5, i, 2), False)
    pitch = spots[1]-spots[0]
    for i in range(n+1):
        s = spots[0]+(i-.5)*pitch
        s = min(max(s, 1.05), wall.length-1.05)
        if m.detail:
            wall.panel(s, 6.05, pitch-3.65 if 0 < i < n else .9, .3, TRIM, .12)
            wall.panel(s, 13.1, 1.45, 2.05, SHADE, .06)
            wall.panel(s, 13.22, 1.21, 1.81, TRIM, .1)
            wall.panel(s, 13.62, .56, 1., SHADE, .14)


def tower(m, walls):
    for side, n, margin in ((6, 9, .8), (7, 6, .5)):
        wall = walls[side]
        for i, s in enumerate(bays(wall, n, margin)):
            for k in range(FLOORS):
                z = SILL+k*STOREY
                for j, dx in enumerate((-.86, .86)):
                    opening(m, wall, s+dx, z+.12, 1.15, 1.95, pane(side, 2*i+j, k), False)
                if m.detail:
                    wall.box(s, z-.1, 3.2, .36, .2, TRIM)
    # Plain party walls and light court: single windows.
    for side, n, margin, first in ((5, 5, 1.2, 0), (0, 3, 1.6, 1), (4, 2, 1., 1),
                                   (1, 3, .9, -1), (2, 4, 1.2, -1), (3, 3, .9, -1)):
        wall = walls[side]
        for i, s in enumerate(bays(wall, n, margin)):
            for k in range(first, FLOORS):
                opening(m, wall, s, SILL+k*STOREY+.12, 1.15, 1.95, pane(side, i, k), side == 5)


def cornice(m):
    m.prism(crown(.18), 62.7, 64.75, TRIM, bottom=True)
    m.prism(crown(.5), 64.75, 65.3, SHADE, bottom=True)
    m.prism(crown(1.2), 65.3, 66.1, TRIM, bottom=True)
    m.prism(crown(1.45), 66.1, TOP, "ddd3c1", bottom=True)
    if not m.detail:
        return
    for a, b, n in (((X1, Y1), (X0, Y1), 9), ((X0, Y1), (X0, Y0), 6)):
        wall = m.wall(a, b)
        count = round(wall.length/.92)
        for i in range(count):
            wall.box(wall.length*(i+.5)/count, 64.82, .4, .55, .48, "ddd3c1", .76)
        count = round(wall.length/1.85)
        for i in range(count):
            wall.box(wall.length*(i+.5)/count, TOP, .3, .22, .3, TRIM, 1.28)
        pitch = wall.length/n
        for i in range(n):
            wall.panel(pitch*(i+.5), 63.05, .62, 1.25, DARK, .24)
            for dx in (-.27, .27):
                wall.panel(pitch*(i+.5+dx), 63.05, 1.35, 1.25, SHADE, .23)


def roof(m):
    inner = [(X0+.55, Y0+.55), (-5.15, Y0+.55), (-5.15, -.35), (13.05, -.35),
             (13.05, Y0+.55), (X1-.55, Y0+.55), (X1-.55, Y1-.55), (X0+.55, Y1-.55)]
    hole = inner[::-1]
    m.cap(BODY, TOP, "c9c0b1", [hole])
    m.sides(hole, DECK_Z, hole, TOP, "a99d8d")
    m.cap(inner, DECK_Z, DECK)
    # Blue-gray L over the Sansome wing, pale box to the east, tiled hall between.
    west = [(-13.9, -10.5), (-7.9, -10.5), (-7.9, -.2), (-3.7, -.2), (-3.7, 6.4), (-13.9, 6.4)]
    m.prism(west, DECK_Z, 68.75, "aaa69b", cap=metal("6c7f8d"))
    m.prism([(5.5, -.2), (13., -.2), (13., 6.4), (5.5, 6.4)], DECK_Z, 68.77, "b5b0a5", cap="dddcd6")
    hall = [(-3.7, -.2), (5.5, -.2), (5.5, 6.4), (-3.7, 6.4)]
    m.prism(hall, DECK_Z, 74.6, brick("a1614c"), cap=False)
    a, b, c, d = [(x+(.3 if x > 0 else -.3), y+(.3 if y > 0 else -.3), 74.6) for x, y in hall]
    e, f = (-.2, 3.1, 76.4), (2., 3.1, 76.4)
    tile = clay("86594a")
    m.quad(a, b, f, e, tile)
    m.quad(c, d, e, f, tile)
    m.tri(b, c, f, tile)
    m.tri(d, a, e, tile)
    m.quad(d, c, b, a, SHADE)
    for i, (wall, n) in enumerate(zip(m.walls(hall), (4, 3, 4, 3))):
        for j, s in enumerate(bays(wall, n, .7)):
            wall.panel(s, 70.2, 1.05, 2.3, pane(i+11, j, 3), .1)
    m.box(-2., 9.05, DECK_Z, 5, 2.9, 4.3, metal("828b8f"))
    if m.detail:
        m.box(-7.3, 8.05, DECK_Z, 4.4, .9, 3.1, "9c6b59")
        m.box(-7.3, 10.05, DECK_Z, 4.4, .6, 2.2, "9c6b59")
        for x in (-3.3, -.7):
            m.column(x, 9.05, DECK_Z+4.3, .85, .3, metal("515b60"), 10)
        for x, y in ((16.6, 8.5), (17.4, -7.5), (15.2, 1.5)):
            m.box(x, y, DECK_Z, 1.1, 1.1, .9, metal("8b9294"))


def build(m):
    m.sides(BODY, -3, BODY, TOP, BRICK)
    m.box(3.95, -7.55, -3, 17.1, 13.3, 13, "8f8a80", top=DECK, bottom=False)
    m.prism(skirt(.2), -3, 16.55, STONE, cap=False)
    m.prism(skirt(.45), 16.55, 17., SHADE, bottom=True)
    m.prism(skirt(.75), 17., 17.5, TRIM, bottom=True)
    m.prism(skirt(.32), 12.35, 12.65, TRIM, bottom=True)
    if m.detail:
        m.prism(skirt(.3), 9.1, 9.3, TRIM, bottom=True)
    outer = skirt(.2)
    base(m, m.wall(outer[1], outer[2]), 0, 9, .9)
    base(m, m.wall(outer[2], outer[3]), 1, 6, .6)
    base(m, m.wall(outer[0], outer[1]), 2, 3, 1.5)
    tower(m, m.walls(BODY))
    cornice(m)
    roof(m)
