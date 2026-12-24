"""Johnson Chapel: a brick temple front with a white two-stage clock tower.

Local +X runs from the west portico to the 1933 east front. Z = 0 is the
survey ground at the middle of the plan, 106.75 m in the USGS point cloud.
"""
from math import pi, sin, cos, tau

from art import (ashlar, brick, glass, metal, rectangle,
                 shingle, warm, window)

PLACE = dict(
    name="Johnson Chapel",
    at=[-72.5179795, 42.3708627],
    angle=.85,
    group="landmark",
    order=90,
    detail=60,
    view=[-3, 0, 14, 19.1, 60, 52],
    replace=[],
)

WHITE = "f1efe7"
SHADE = "dcdad2"
WALL = brick("a4553f")
STONE = ashlar("b9b3a5")
SILL = "a8967a"
ROOF = shingle("4c5257")
DARK = glass("3b4750")
DOOR = "24382f"
BLACK = "1d2023"
GOLD = "d9b766"
ROOMS = [window("6b6456"), warm("6e6250")]

HALF = 8.35                 # brick wall, half width
BACK = -15.6                # brick wall behind the west columns
FRONT = 19.05               # east wall
EAVE, RIDGE, WIDE, LONG = 13.41, 17.65, 9.55, 19.83
COLUMNS = (-7.55, -2.52, 2.52, 7.55)
TOWER = -12.95


def pane(m, wall, s, z, w, h, key, sill=True):
    """One sash window. The same rooms are lit at both levels of detail."""
    wall.panel(s, z-.1, w+.26, h+.2, WHITE, .04)
    room = (key*7+key//5*3) % 13
    wall.panel(s, z, w, h, ROOMS[key % 2] if room in (2, 8) else DARK, .08)
    if m.detail:
        wall.panel(s, z+h/2-.035, w, .07, WHITE, .11)
        for k in (-1, 1):
            wall.panel(s+k*w/6, z, .035, h, WHITE, .1)
        if sill:
            wall.panel(s, z+h+.1, w+.5, .26, SILL, .05)


def roof(m):
    """Two measured slopes with white raking cornices at both gables."""
    drop = .32
    for y in (-1, 1):
        a, b = (-LONG, y*WIDE), (LONG, y*WIDE)
        if y > 0:
            a, b = b, a
        m.quad((*a, EAVE), (*b, EAVE), (b[0], 0, RIDGE), (a[0], 0, RIDGE), ROOF)
        m.quad((*a, EAVE-drop), (*b, EAVE-drop), (*b, EAVE), (*a, EAVE), SHADE)
    for x in (-1, 1):
        # Raking cornice, then the recessed pediment field.
        for low, high, out in ((0, .22, LONG), (.22, .6, LONG-.22)):
            for y in (-1, 1):
                q = [(x*out, y*WIDE, EAVE-high), (x*out, 0, RIDGE-high),
                     (x*out, 0, RIDGE-low), (x*out, y*WIDE, EAVE-low)]
                m.quad(*(q if x*y < 0 else q[::-1]), WHITE)
                # Underside returns to the field.
                r = [(x*out, y*WIDE, EAVE-high), (x*out, 0, RIDGE-high),
                     (x*(out-.5), 0, RIDGE-high), (x*(out-.5), y*WIDE, EAVE-high)]
                m.quad(*(r if x*y > 0 else r[::-1]), SHADE)
        u = x*(FRONT+.1)
        t = [(u, -WIDE+.2, 12.9), (u, WIDE-.2, 12.9), (u, 0, RIDGE-.4)]
        m.tri(*(t if x > 0 else (t[1], t[0], t[2])), WHITE)
    m.box(0, 0, 12.78, 2*LONG-.24, 2*WIDE-.24, .36, WHITE)


def body(m):
    mid, length = (BACK+FRONT)/2, FRONT-BACK
    m.box(mid, 0, 1.35, length, 2*HALF, 11.45, WALL, top=False, bottom=False)
    m.box(mid+.04, 0, -2.7, length+.08, 2*HALF+.16, 4.05, STONE, bottom=False)
    # Entablature above the portico and a shallow one across the east front.
    m.box((-19.1+BACK)/2, 0, 10.7, 19.1+BACK, 2*HALF, 2.1, WHITE, top=False)
    m.box(FRONT+.2, 0, 10.7, .4, 2*HALF+.06, 2.1, WHITE, top=False)
    if m.detail:
        for x, side in ((-19.13, -1), (FRONT+.43, 1)):
            m.box(x, 0, 11.62, .1, 2*HALF+.12, .13, SHADE)
    south = m.wall((BACK, -HALF), (FRONT, -HALF))
    north = m.wall((FRONT, HALF), (BACK, HALF))
    n = 11
    for side, wall in enumerate((south, north)):
        for i in range(n):
            s = (i+.5)*wall.length/n
            x = BACK+s if side == 0 else FRONT-s
            for floor, (z, h) in enumerate(((2.6, 1.9), (6, 1.9), (9.45, 1.5))):
                pane(m, wall, s, z, 1.12, h, 3+i*5+floor*17+side*41)
            if x > 3:
                wall.panel(s, -.42, 1.24, 1.3, WHITE, .12)
                wall.panel(s, -.32, 1.0, 1.1, DARK, .16)


def west(m):
    """Four round columns, steps, paired windows, tall door and round light."""
    m.box(-17.75, 0, -.6, 4.3, 17.7, 2.05, STONE, bottom=False)
    for i in range(4):
        top = 1.28-.17*i
        m.box(-20.07-.34*i, 0, -.6, .34, 14.6, top+.6, STONE, bottom=False)
    for y in (-8.05, 8.05):
        m.box(-20.6, y, -.6, 1.4, 1.5, 1.95, STONE, bottom=False)
    sides = 20 if m.detail else 10
    for y in COLUMNS:
        m.box(-18.3, y, 1.45, 1.62, 1.62, .16, STONE, bottom=False)
        m.column(-18.3, y, 1.61, .71, 8.55, WHITE, sides, .6, False)
        m.column(-18.3, y, 10.16, .6, .28, WHITE, sides, .79, False)
        m.box(-18.3, y, 10.44, 1.62, 1.62, .26, WHITE, top=False)
    for y in (-7.7, 7.7):
        m.box(BACK-.2, y, 1.45, .4, 1.25, 9.25, WHITE, top=False, bottom=False)
    wall = m.wall((BACK, HALF), (BACK, -HALF))
    for k, s in enumerate((HALF-5, HALF+5)):
        pane(m, wall, s, 2.6, 1.15, 1.9, 5+k*9)
        pane(m, wall, s, 6, 1.15, 1.9, 7+k*8)
        pane(m, wall, s, 9.45, 1.15, .95, 14+k, False)
    wall.panel(HALF, 1.45, 2.7, 4.35, WHITE, .06)
    wall.panel(HALF, 1.45, 2, 3.95, DOOR, .1)
    wall.panel(HALF, 5.8, 3.3, .32, SILL, .06)
    disc(m, wall, HALF, 7.35, .62, WHITE, .06)
    disc(m, wall, HALF, 7.35, .48, DARK, .1)
    if m.detail:
        wall.panel(HALF, 1.45, .05, 3.95, BLACK, .13)
        for s in (-.5, .5):
            for z in (1.75, 2.7, 3.65, 4.6):
                wall.panel(HALF+s, z, .66, .62, "304a3e", .13)
        for i in range(4):
            a = pi*i/4
            m.beam(wall.pt(HALF-.5*cos(a), 7.35-.5*sin(a), .13),
                   wall.pt(HALF+.5*cos(a), 7.35+.5*sin(a), .13), .025, WHITE, 4)
        for y in (-1.7, 1.7):
            m.rail([(-19.9, y, 2.3), (-21.35, y, 1.5)], .035, BLACK, 4)
            for x, z in ((-19.9, 1.45), (-21.35, .7)):
                m.beam((x, y, z), (x, y, z+.85), .03, BLACK, 4)
    m.light(-17.2, 0, 9.9, 6, "ffc98c")


def east(m):
    """Granite basement and four flat pilasters on the 1933 extension."""
    for y in COLUMNS:
        m.box(FRONT+.2, y, 1.35, .4, 1.25, 9.05, WHITE, top=False, bottom=False)
        m.box(FRONT+.25, y, 10.4, .5, 1.45, .3, WHITE, top=False)
    wall = m.wall((FRONT, -HALF), (FRONT, HALF))
    for k, s in enumerate((HALF-5.03, HALF+5.03)):
        pane(m, wall, s, 2.6, 1.3, 2, 8+k*13)
        pane(m, wall, s, 6.2, 1.3, 2, 15+k*6)
        wall.panel(s, -.62, 1.44, 1.5, WHITE, .12)
        wall.panel(s, -.5, 1.2, 1.26, DARK, .16)
    # Central door, balcony window and blank stone tablet.
    wall.panel(HALF, -1.6, 2.1, 2.7, WHITE, .12)
    wall.panel(HALF, -1.6, 1.6, 2.4, DOOR, .16)
    wall.panel(HALF, 1.75, 2.1, 3.5, STONE, .05)
    wall.panel(HALF, 1.85, 1.4, 2.95, DARK, .1)
    wall.panel(HALF, 6.45, 1.7, 1.45, STONE, .05)
    m.box(FRONT+.45, 0, 1.4, .9, 2.7, .2, STONE)
    if m.detail:
        x = FRONT+.85
        m.beam((x, -1.3, 2.55), (x, 1.3, 2.55), .035, BLACK, 4)
        for i in range(9):
            y = -1.3+i*.325
            m.beam((x, y, 1.6), (x, y, 2.55), .02, BLACK, 3)
        for z in (2.8, 3.8):
            wall.panel(HALF, z, 1.4, .06, WHITE, .13)
        wall.panel(HALF, 1.85, .06, 2.95, WHITE, .13)
    m.light(FRONT+1.2, 0, 1.1, 5, "ffc98c")


def disc(m, wall, s, z, r, tint, out):
    n = 24 if m.detail else 12
    ring = [wall.pt(s+r*cos(tau*i/n), z+r*sin(tau*i/n), out) for i in range(n)]
    for i in range(1, n-1):
        m.tri(ring[0], ring[i], ring[i+1], tint)


def clock(m, wall, s, z, r):
    """Black dial, gold hour marks. Plain strokes stand in for the numerals."""
    disc(m, wall, s, z, r+.09, BLACK, .08)
    disc(m, wall, s, z, r, "2a2e31", .12)

    def bar(a, near, far, w, out):
        def at(t, k):
            return wall.pt(s+t*sin(a)+k*cos(a), z+t*cos(a)-k*sin(a), out)
        m.quad(at(near, -w), at(near, w), at(far, w), at(far, -w), GOLD)
    for i in range(12):
        if m.detail or i % 3 == 0:
            bar(tau*i/12, r*.7, r*.92, .055, .16)
    bar(tau*(10+1/6)/12, -.12, r*.48, .06, .2)
    bar(tau/6, -.15, r*.72, .045, .22)


def tower(m):
    x = TOWER
    # Louvred belfry, measured as a 5.7 m square.
    m.box(x, 0, 15, 5.7, 5.7, 8, WHITE, top=False, bottom=False)
    for wall in m.walls(rectangle(x, 0, 5.7, 5.7)):
        c = wall.length/2
        wall.panel(c, 18.45, 2.1, 3.45, SHADE, .05)
        wall.panel(c, 18.6, 1.65, 3, BLACK, .09)
        if m.detail:
            for i in range(9):
                wall.panel(c, 18.78+i*.32, 1.65, .09, "464a4c", .12)
            for s in (.33, wall.length-.33):
                wall.panel(s, 15.4, .62, 7.3, SHADE, .04)
                wall.panel(s, 15.4, .54, 7.3, WHITE, .07)
    m.prism(rectangle(x, 0, 6.1, 6.1), 22.45, 22.95, WHITE, cap=False,
            roof=rectangle(x, 0, 7.2, 7.2))
    m.box(x, 0, 22.95, 7.5, 7.5, .2, WHITE, top=False)
    m.prism(rectangle(x, 0, 7.5, 7.5), 23.15, 23.42, metal("8d9390"),
            roof=rectangle(x, 0, 5.1, 5.1))
    # Clock stage.
    m.box(x, 0, 23.3, 5.05, 5.05, 5.6, WHITE, top=False, bottom=False)
    for wall in m.walls(rectangle(x, 0, 5.05, 5.05)):
        for s in (.42, wall.length-.42):
            wall.box(s, 23.42, .8, .16, 4.75, WHITE)
        wall.box(wall.length/2, 28.17, 5.25, .24, .22, SHADE)
        clock(m, wall, wall.length/2, 26.35, 1.28)
    m.prism(rectangle(x, 0, 5.4, 5.4), 28.6, 29.05, WHITE, cap=False,
            roof=rectangle(x, 0, 6.3, 6.3))
    m.box(x, 0, 29.05, 6.5, 6.5, .22, WHITE, top=False)
    m.prism(rectangle(x, 0, 6.5, 6.5), 29.27, 29.47, "c9cbc6",
            roof=rectangle(x, 0, 5.6, 5.6))
    # Roof balustrade, corner blocks and their thin points.
    for wall in m.walls(rectangle(x, 0, 5.1, 5.1)):
        c = wall.length/2
        wall.box(c, 29.47, 3.6, .22, .17, WHITE)
        wall.box(c, 30.4, 3.6, .24, .17, WHITE)
        if m.detail:
            for i in range(11):
                wall.box(c+(i-5)*.31, 29.64, .13, .13, .76, WHITE, top=False)
        else:
            for i in range(5):
                wall.box(c+(i-2)*.66, 29.64, .3, .13, .76, WHITE, top=False)
    for u in (-1, 1):
        for v in (-1, 1):
            m.box(x+u*2.2, v*2.2, 29.47, 1.0, 1.0, 1.3, WHITE, bottom=False)
            m.box(x+u*2.2, v*2.2, 30.72, 1.12, 1.12, .15, WHITE)
            m.column(x+u*2.2, v*2.2, 30.87, .045, 1.4, SHADE, 4, .015)
    # Flagpole and a simplified flag streaming south, as in the survey.
    m.column(x, 0, 29.4, .085, 9, WHITE, 8 if m.detail else 5, .05)
    m.box(x, 0, 38.35, .16, .16, .15, GOLD)
    flag(m, x)


def flag(m, x):
    top, tall, wide = 37.5, 1.6, 2.9
    rows = 7
    cuts = 4
    for j in range(rows):
        z, up = top-tall*(j+1)/rows, top-tall*j/rows
        for i in range(cuts):
            def at(k, h):
                t = k/cuts
                return (x+.17*sin(t*5), -.06-wide*t, h-.18*t)
            if i < 2 and j < 4:
                tint = "2f3d66"
            else:
                tint = "a83a40" if j % 2 == 0 else WHITE
            q = [at(i, z), at(i+1, z), at(i+1, up), at(i, up)]
            m.quad(*q, tint)
            m.quad(*q[::-1], tint)


def rooftop(m):
    # South slope chimney, low brick curb and the ridge ventilator.
    m.box(-9.25, -5.46, 14.4, 1.6, 1.1, 3.65, WALL, bottom=False)
    m.box(-9.25, -5.46, 18.05, 1.72, 1.22, .17, STONE)
    m.box(-7.85, -2.13, 16, 1.9, .9, 1.15, WALL, bottom=False)
    m.box(5.28, -.08, 17, 2, 1.5, 1.4, metal("5a6063"), bottom=False)


def build(m):
    body(m)
    roof(m)
    west(m)
    east(m)
    tower(m)
    rooftop(m)
