"""UBS Arena, Elmont.

Local axes are the survey frame of the elmont pack, metres east and north of
the pack origin. Heights are written as survey elevations and shifted by Z().
Plan lines, roof levels and turret positions come from the USGS lidar grid.
Facade bays, openings and band heights are designed by eye.
"""
from math import cos, sin, hypot, radians
from art import (ashlar, brick, clear_glass, curtain, display, edges,
                 glass, lit_stone, metal, rectangle, scale, warm, window)

PLACE = dict(name="UBS Arena", at=[-73.726, 40.7118], angle=0, group="arena",
             view=[6, -6, 12, 17.35, 56, -38], anchor=[0, -5, 38], detail=110,
             replace=[])

GROUND = 22.0
def Z(elevation): return elevation - GROUND

BRICK = brick("9c5a45")
DEEP = brick("824a3a")
STONE = ashlar("dcc9a4")
GLOWSTONE = lit_stone("e6d3ab")
GREEN = metal("5b8f7f")
DARKGREEN = metal("3d6a60")
BLUE = metal("44616b")
PANE = glass("3d6c74")
LIT = window("a39a78")
ROOF = "e9e7df"
DECK = "dcdad1"
LOUVRE = "8d8674"
UNIT = "b9bdb9"

BASE, DOOR, SILL, CORNICE, DECKZ, TOP = 15.5, 30.6, 31.6, 42.4, 46.4, 48.2
SOUTH = radians(-18.4)   # south front, east front and their turrets
WEST = radians(-4.3)


def east(y, out=0):
    """The long east wall, measured at x = 48 + .319 (y + 98)."""
    return 48 + .319*(y+98) + out


SW, SE = (-76, -64.3), (46.4, -103.6)
NW, NE = (-66.4, 73), (64, 64.6)
KNEE, SHOULDER = (31, 77.8), (-36, 79.8)
# Everything with the 46.4 m deck, counterclockwise. It wraps the lower east deck.
MAIN = [SW, SE, (east(-52), -52), (50, -52), (50, 50), (64, 50), NE, KNEE,
        SHOULDER, (-36, 72.2), NW]
EAST = [(50, -52), (east(-52), -52), (east(-4), -4), (83, -4), (96.3, 38),
        (80, 43.4), (72, 50), (50, 50)]
DRUM = [(-67, -55), (-60, -58), (-42, -65.5), (-30, -70), (-16, -74.7), (-4, -77.6),
        (8, -78.6), (18, -77), (28, -72.4), (37, -66), (44, -57.5), (49, -48),
        (51.6, -38), (53.6, -10), (55, 20), (54.4, 34), (51, 45), (45, 52.5),
        (36, 59.5), (26, 64.4), (14, 67.4), (0, 68.5), (-35, 69), (-58, 69.4)]


def lights_on(*key):
    return (sum((i+3)*k*k + 7*k for i, k in enumerate(key)) % 11) < 4


def arched(w, s, z, width, h, key=0):
    w.arch(s, z-.35, width+.8, h+.75, STONE, .1, 7 if w.model.detail else 4)
    w.arch(s, z, width, h, LIT if lights_on(key, round(s)) else PANE, .16,
           8 if w.model.detail else 4)
    if w.model.detail:
        w.panel(s, z, .16, h-.3, GREEN, .21)
        for t in (.28, .54, .78):
            w.panel(s, z+h*t, width, .16, GREEN, .22)


def glazing(w, a, b, z, top, n, key=0, frame=GREEN, rows=3, share=.86):
    """Large framed windows with only some rooms lit."""
    w.panel((a+b)/2, z, b-a, top-z, frame, .09)
    step = (b-a)/n
    for i in range(n):
        s = a+step*(i+.5)
        on = lights_on(key, i)
        w.panel(s, z+.45, step*share, top-z-.9, curtain("5b8b91") if on else PANE, .15)
        if w.model.detail:
            for j in range(1, 4):
                w.panel(s+step*share*(j/4-.5), z+.45, .13, top-z-.9, frame, .21)
            for j in range(1, rows):
                w.panel(s, z+(top-z)*j/rows, step*share, .15, frame, .22)
            if i:
                w.box(a+step*i, z, .55, .7, top-z, frame, .4)


def belt(w, a, b, z, h, tint=STONE, depth=.5):
    w.box((a+b)/2, z, b-a, depth, h, tint, depth/2-.05)


def brickbay(w, a, b, n, key=0, base=True, screens=True):
    """Tall arches between perforated strips, over stone-framed shop windows."""
    s = (a+b)/2
    w.panel(s, Z(CORNICE+.95), b-a, 2.75, LOUVRE, .06)
    if w.model.detail:
        for j in range(1, 6):
            w.panel(s, Z(CORNICE+.95)+j*.46, b-a, .13, "686354", .11)
    if base:
        glazing(w, a+.7, b-.7, Z(24.1), Z(DOOR-.5), n, key+5, STONE, 2, .8)
    step = (b-a)/n
    for i in range(n):
        x = a+step*(i+.5)
        arched(w, x, Z(32.3), min(2.7, step*.45), 8.7, key+i)
        if screens and w.model.detail and i:
            for d in (-.75, .75):
                x = a+step*i+d
                w.panel(x, Z(33), .7, 7.2, STONE, .1)
                for j in range(6):
                    w.panel(x, Z(33.4)+j*1.13, .36, .62, DEEP, .15)


def pier(w, s, width, key=0, arch=False):
    """A projecting brick pier with a glowing stone cap."""
    w.box(s, Z(BASE), width, 1.5, TOP+.3-BASE, BRICK, .4)
    w.box(s, Z(TOP-1.4), width+.3, 1.8, 2.2, GLOWSTONE, .4)
    w.box(s, Z(CORNICE), width+.2, 1.7, .9, STONE, .4)
    if arch:
        # Offset the reveal beyond the face of the projecting pier.
        o = w.model.wall(w.xy(0, 1.15), w.xy(w.length, 1.15))
        arched(o, s, Z(24.6), 2.1, 16.4, key)


def central(w, a, b, n, key=0):
    """The big glazed concourse with a green metal attic above it."""
    s = (a+b)/2
    glazing(w, a, b, Z(SILL+.4), Z(CORNICE-.3), n, key, GREEN, 4)
    glazing(w, a, b, Z(24.1), Z(DOOR-.5), n, key+3, STONE, 2, .82)
    w.panel(s, Z(CORNICE+.95), b-a, TOP-CORNICE-1.4, GREEN, .08)
    if w.model.detail:
        for j in range(1, 3):
            w.panel(s, Z(CORNICE+.95)+j*1.5, b-a, .1, DARKGREEN, .12)
        for i in range(1, 2*n):
            w.panel(a+(b-a)*i/n/2, Z(CORNICE+.95), .1, TOP-CORNICE-1.4, DARKGREEN, .12)


def turret(m, x, y, angle, r, top, size, crown, foot=None):
    """Brick corner pylon, stepped green shoulders and a glazed lantern."""
    c, s = cos(angle), sin(angle)
    px, py = foot or (x, y)
    m.box(px, py, Z(BASE), size, size, TOP-1.2-BASE, BRICK, angle)
    m.box(px, py, Z(TOP-1.2), size+.5, size+.5, 2, GLOWSTONE, angle, top=DECK)
    if size > 8:
        plan = rectangle(px, py, size, size, angle)
        for w in m.walls(plan):
            w.panel(w.length/2, Z(TOP-5.8), size*.36, 4.4, GREEN, .09)
            w.panel(w.length/2, Z(TOP-6.7), size*.42, .75, STONE, .1)
            w.panel(w.length/2, Z(34.4), size*.42, .7, STONE, .1)
            w.panel(w.length/2, Z(29.8), size+.02, .7, STONE, .1)
    # Four blocks leave the corner notches seen around each lantern.
    for u, v in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        d = r+.35
        a, b = d*u, d*v
        m.box(x+a*c-b*s, y+a*s+b*c, Z(TOP+.8), 2.4, 2.4,
              crown-TOP-.8, GREEN, angle, top=DARKGREEN)
    n = 16 if m.detail else 10
    low, high = Z(TOP+.8), Z(top)
    m.column(x, y, low, r, high-low-.75, curtain("a9b4e8"), n, cap=False)
    m.column(x, y, high-.75, r+.28, .5, DARKGREEN, n)
    m.column(x, y, high-.25, r+.05, .45, DARKGREEN, n, upper=r*.55)
    m.light(x, y, high-2, 7, "a7b2ff")
    if m.detail:
        for z in (low+(high-low)*.45, low+(high-low)*.72):
            m.column(x, y, z, r+.07, .2, DARKGREEN, n, cap=False)
        for i in range(n):
            t = 6.28319*i/n
            m.beam((x+(r+.05)*cos(t), y+(r+.05)*sin(t), low),
                   (x+(r+.05)*cos(t), y+(r+.05)*sin(t), high-.7), .09, DARKGREEN, 3)


def parapet(m, a, b, deck, tint=BRICK):
    w = m.wall(a, b)
    s = w.length/2
    w.box(s, Z(deck), w.length, .8, TOP-.45-deck, tint, -.4)
    w.box(s, Z(TOP-.45), w.length, 1.25, .45, GLOWSTONE, -.3)


def rimmed(m, ring, low, deck, rim, side, cap):
    """A roof tray with one outer wall, a flat coping and a recessed deck."""
    cx = sum(p[0] for p in ring)/len(ring)
    cy = sum(p[1] for p in ring)/len(ring)
    inner = scale(ring, .984, cx, cy)
    m.sides(ring, Z(low), ring, Z(rim), side)
    for (a, b), (c, d) in zip(edges(ring), edges(inner)):
        m.quad((*a, Z(rim)), (*b, Z(rim)), (*d, Z(rim)), (*c, Z(rim)), DARKGREEN)
        m.quad((*d, Z(deck)), (*c, Z(deck)), (*c, Z(rim)), (*d, Z(rim)), side)
    m.cap(inner, Z(deck), cap)


# Barrel height against distance along its long axis, sampled from the lidar.
PROFILE = [(-53.4, 54.3), (-45, 55.3), (-34, 56.35), (-22, 57.15), (-10, 57.5),
           (2, 57.3), (14, 56.55), (26, 55.25), (38, 53.5), (53.4, 51.3)]


def barrel(m):
    ax, ay, t, half = -2.1, -4.8, radians(-3.8), 42.6
    c, s = cos(t), sin(t)
    def p(u, v, z): return (ax+u*c-v*s, ay+u*s+v*c, Z(z))
    knots = PROFILE if m.detail else PROFILE[::3]
    for (u, z), (q, y) in zip(knots, knots[1:]):
        m.quad(p(u, -half, z), p(q, -half, y), p(q, half, y), p(u, half, z), ROOF)
        for v in (-half, half):
            a, b = p(u, v, 50.3), p(q, v, 50.3)
            d, e = p(q, v, y+.8), p(u, v, z+.8)
            m.quad(*((a, b, d, e) if v < 0 else (b, a, e, d)), GREEN)
            k = v - .7*(1 if v > 0 else -1)
            g, h = p(u, k, z+.8), p(q, k, y+.8)
            m.quad(*((e, d, h, g) if v < 0 else (d, e, g, h)), DARKGREEN)
            i, j = p(u, k, z), p(q, k, y)
            m.quad(*((j, i, g, h) if v < 0 else (i, j, h, g)), DECK)
    for u, z in (PROFILE[0], PROFILE[-1]):
        a, b, d, e = p(u, half, 50.3), p(u, -half, 50.3), p(u, -half, z), p(u, half, z)
        m.quad(*((a, b, d, e) if u < 0 else (b, a, e, d)), GREEN)
    if m.detail:
        for i in range(1, 14):
            u = -53.4+106.8*i/14
            z = next(z+(y-z)*(u-a)/(b-a) for (a, z), (b, y)
                     in zip(PROFILE, PROFILE[1:]) if a <= u <= b)
            m.wire(p(u, -41.8, z+.06), p(u, 41.8, z+.06), .09, "b4b7b2")
        # Duct groups against both long eaves of the barrel.
        for side in (-1, 1):
            for u in (-15, -11, -4, 5, 9):
                m.box(*p(u, side*44.2, 0)[:2], Z(50.4), 1.5, 3, 2.7, UNIT, t)


def hall(m):
    """Three stepped levels at the main northeast entry."""
    low = [(83, -4), (91, -4), (104.2, 41), (85, 48.4), (80, 43.4)]
    mid = [(83, -4), (87.8, -4), (100.2, 38.6), (84.2, 44.8), (80, 43.4)]
    top = [(83, -4), (96.3, 38), (80, 43.4)]
    m.prism(mid, Z(BASE), Z(35.6), STONE, "a78f78")
    # A projecting blue canopy shelters the recessed doors.
    m.prism(low, Z(28.2), Z(29.3), BLUE, "5e7c78", bottom=True)
    for i in (1, 2):
        w = m.wall(mid[i], mid[i+1])
        n = 6 if i == 1 else 3
        step = w.length/n
        for j in range(n):
            s = step*(j+.5)
            w.panel(s, Z(23.2), step*.8, 4.7, warm("c99b5f") if j % 2 == 0 else glass("6b5a3e"), .1)
            w.panel(s, Z(30), step*.82, 4.6, BLUE, .1)
            w.panel(s, Z(30.2), step*.64, 3.4, LIT if lights_on(i, j) else PANE, .17)
            if m.detail:
                for k in range(1, 6):
                    w.panel(s+step*.8*(k/6-.5), Z(23.2), .16, 4.7, "4b3a2c", .16)
                w.panel(s, Z(26.1), step*.8, .2, "4b3a2c", .18)
                for k in range(1, 4):
                    w.panel(s+step*.64*(k/4-.5), Z(30.2), .12, 3.4, BLUE, .22)
                m.beam(w.pt(step*j, Z(33.4), .1), w.pt(step*j, Z(29.3), 3), .08, BLUE, 4)
        belt(w, 0, w.length, Z(35.2), .85)
        for j in range(0, n+1, 2):
            m.light(*w.xy(step*j, 1.8), Z(27.6), 8, "ffd08a")
        if m.detail:
            w.panel(w.length/2, Z(36.05), w.length, 1, clear_glass("9cc5c4"), -.2)
    # Upper lounge, glazed above the terrace and capped by a thin green roof.
    for i in (0, 1):
        w = m.wall(top[i], top[i+1])
        n = 9 if i == 0 else 4
        glazing(w, 0, w.length, Z(35.6), Z(43.6), n, 8+i, BLUE, 3, .92)
        for j in range(1, n, 3):
            w.panel(w.length*(j+.5)/n, Z(36.3), w.length/n*.8, 6.4, LIT, .18)
        if m.detail:
            for j in range(1, n, 2):
                path = [w.pt(w.length*(j+.5)/n+1.5*cos(k*.5236), Z(39.2)+1.5*sin(k*.5236), .3)
                        for k in range(7)]
                m.rail(path, .1, BLUE, 3)
        w.box(w.length/2, Z(43.7), w.length+.8, 1.2, 1, BLUE, .1)
    w = m.wall(top[0], top[1])
    m.box(*w.xy(w.length/2, -3), Z(43.7), w.length-2, 4.8, .9, DARKGREEN, w.angle)


def podium(m):
    """One-storey brick frontage and deck along the southeast plaza."""
    plan = [(east(-84), -84), (east(-86, 3.6), -86), (east(-54, 6.4), -54), (east(-52, 9), -52),
            (east(-6, 9.4), -6), (east(-4), -4)]
    m.prism(plan, Z(BASE), Z(31.1), BRICK, "a99c89")
    for i in (1, 3):
        w = m.wall(plan[i], plan[i+1])
        n = 5 if i == 1 else 8
        glazing(w, 1, w.length-1, Z(23.4), Z(29.3), n, 17+i, DARKGREEN, 2, .78)
        for j in range(n+1):
            w.box(1+(w.length-2)*j/n, Z(BASE), 1, .8, 31.2-BASE, STONE if i == 3 else BRICK, .2)
        w.box(w.length/2, Z(29.5), w.length, 2.4, .35, DARKGREEN, 1.1)
        w.box(w.length/2, Z(31.1), w.length, .5, .95, DEEP, -.25, top=STONE)
        for j in range(1, n, 3):
            m.light(*w.xy(w.length*j/n, 2.2), Z(28.8), 6.5, "ffc983")


def screen(m, a, b, z, h):
    """A blank roof-edge display. No advertising is represented."""
    w = m.wall(a, b)
    w.box(w.length/2, Z(z), w.length, .7, h, "39464b")
    w.panel(w.length/2, Z(z)+.35, w.length-.6, h-.7, display("31567d"), .4)
    if m.detail:
        for j in range(4):
            s = w.length*(j+.5)/4
            m.beam(w.pt(s, Z(z)+h-1, -.35), w.pt(s, Z(DECKZ), -3.4), .14, "4a5a5c", 4)


def build(m):
    m.prism(MAIN, Z(BASE), Z(DECKZ), BRICK, DECK)
    m.prism(EAST, Z(BASE), Z(43.7), BRICK, DECK)
    for a, b in ((SW, SE), (SE, (east(-52), -52)), (NE, KNEE), (KNEE, SHOULDER),
                 (SHOULDER, (-36, 72.2)), ((-36, 72.2), NW), (NW, SW), ((64, 50), NE)):
        parapet(m, a, b, DECKZ)
    parapet(m, (east(-52), -52), (east(-4), -4), 43.7)
    parapet(m, (72, 50), (64, 50), 43.7)

    # South front, from the club corner to the southeast corner.
    w = m.wall(SW, SE)
    n = w.length
    belt(w, 0, n, Z(CORNICE), .9)
    belt(w, 0, n, Z(DOOR), .9)
    brickbay(w, 11, 34, 3, 1)
    pier(w, 38, 7, 2, True)
    central(w, 42, 78, 6, 4)
    pier(w, 82, 7, 3, True)
    # The open upper terrace differs from the closed brick bays.
    glazing(w, 86, 107, Z(SILL+.4), Z(CORNICE-.3), 3, 9, GREEN, 3)
    glazing(w, 86, 107, Z(24.1), Z(DOOR-.5), 3, 6, STONE, 2, .82)
    w.panel(96.5, Z(CORNICE+.95), 21, 3.6, "57645f", .08)
    if m.detail:
        for j in range(8):
            w.panel(96.5, Z(CORNICE+1.15)+j*.43, 21, .13, LOUVRE, .13)
    arched(w, 112.5, Z(32.3), 2.5, 8.7, 5)

    # West front. The turrets divide it into five parts.
    w = m.wall(NW, SW)
    n = w.length
    belt(w, 0, n, Z(CORNICE), .9)
    belt(w, 0, n, Z(DOOR), .9)
    brickbay(w, 9, 37, 5, 6)
    central(w, 49, 87, 6, 7)
    brickbay(w, 101, 127, 4, 8)
    for s in (43, 94):
        pier(w, s-4.6, 2.3)
        pier(w, s+4.6, 2.3)
        arched(w, s, Z(24.6), 2.4, 16.4, round(s))

    # East front above the low plaza buildings.
    w = m.wall(SE, (east(-4), -4))
    n = w.length
    belt(w, 0, n, Z(CORNICE), .9)
    brickbay(w, 9, 37, 5, 3, False)
    pier(w, 40, 3)
    w.panel(51, Z(31.2), 18, CORNICE-31.2, STONE, .08)
    for j in range(3):
        arched(w, 45.6+5.4*j, Z(32.2), 3.1, 8.8, 9+j)
    w.panel(51, Z(CORNICE+.95), 18, 3.6, GREEN, .08)
    pier(w, 62, 3)
    brickbay(w, 65, n-7.5, 5, 10, False)
    pier(w, n-3.6, 6.4)

    # Quieter north side.
    for a, b, k in ((NE, KNEE, 3), (KNEE, SHOULDER, 5)):
        w = m.wall(a, b)
        belt(w, 0, w.length, Z(CORNICE), .9)
        belt(w, 0, w.length, Z(DOOR), .9)
        brickbay(w, 4, w.length-4, k, 12+k, False)
        for j in range(k+1):
            w.box(4+(w.length-8)*j/k, Z(BASE), .9, .6, DOOR-BASE, STONE, .2)
    w = m.wall((64, 50), NE)
    belt(w, 0, w.length, Z(CORNICE), .9)
    belt(w, 0, w.length, Z(DOOR), .9)
    arched(w, w.length*.62, Z(32.3), 2.6, 8.7, 4)
    pier(m.wall(NE, KNEE), 1.4, 2.8)
    w = m.wall((-36, 72.2), NW)
    belt(w, 0, w.length, Z(CORNICE), .9)
    brickbay(w, 2, w.length-7, 3, 5, False)

    podium(m)
    hall(m)

    # Northwest service terrace, above the loading ramp.
    terrace = [(-77.8, 41), (-68.7, 41), NW, (-36, 72.2), SHOULDER, (-33, 79.7),
               (-33, 91), (-77.8, 92.4)]
    m.prism(terrace, Z(BASE), Z(27.6), DEEP, "c9c2b2")
    for i in (6, 7):
        w = m.wall(terrace[i], terrace[(i+1) % len(terrace)])
        w.box(w.length/2, Z(27.6), w.length, .5, 1, STONE, -.25)
    m.box(-28.5, 83.4, Z(BASE), 8.8, 7.6, 34.9-BASE, BRICK, 0, top=GREEN)

    rimmed(m, DRUM, 43.7, 50.4, 51.9, GREEN, DECK)
    barrel(m)
    m.box(-56.5, 53.7, Z(50.4), 7, 15, 4.3, GREEN, WEST, top=UNIT)
    m.box(-59.5, 42.6, Z(50.4), 5.5, 6, 2.9, GREEN, WEST, top=UNIT)
    screen(m, (-68.3, -28.5), (-71.6, -51.5), 48.6, 5.6)
    screen(m, (-65.5, -68.1), (-47, -74.2), 48.6, 5.6)

    turret(m, -68.6, -60.4, radians(-11), 3.75, 56.4, 12, 51.2, (-70.9, -61))
    turret(m, 41.2, -97.8, SOUTH, 3.75, 56.3, 9.8, 51.1)
    turret(m, 77, 46, SOUTH, 3.75, 56.2, 9.8, 51)
    turret(m, -61.2, 68.8, WEST, 3.1, 55.6, 9.6, 50.9, (-62.3, 68.9))
    turret(m, -65.6, 30, WEST, 3.1, 53.3, 6.2, 50.3)
    turret(m, -69, -21, WEST, 3.1, 52.8, 6.2, 50.2)

    # Smaller doors and canopies at the southwest club corner and the southeast.
    for plan, i, s in ((rectangle(-70.9, -61, 12, 12, radians(-11)), 0, 6),
                       (rectangle(-70.9, -61, 12, 12, radians(-11)), 3, 6),
                       ([SW, SE], 0, 96.5)):
        w = m.wall(plan[i], plan[(i+1) % len(plan)])
        width = 6 if s == 6 else 19
        w.box(s, Z(27.3), width+1.4, 3.2, .4, DARKGREEN, 1.6)
        w.panel(s, Z(22.5), width, 3.9, glass("4d4435"), .3)
        for j in (-1, 1):
            w.panel(s+j*width*.25, Z(22.7), width*.2, 3.3, warm("a88c5e"), .36)
        m.light(*w.xy(s, 2), Z(26.8), 7, "ffd08a")

    # Service wells in the corners between the drum and brick perimeter.
    for x, y, a, b, h in ((57.5, 57, 7, 8, 1.7), (52, -61, 9, 8, 1.4), (-31, 73.5, 8, 4, 1),
                          (31, -84, 11, 9, 1.4)):
        m.box(x, y, Z(DECKZ), a, b, h, UNIT, SOUTH, top="8c9694")
        if m.detail:
            for u in (-1, 1):
                for v in (-1, 1):
                    cx = x+u*a*.24*cos(SOUTH)-v*b*.24*sin(SOUTH)
                    cy = y+u*a*.24*sin(SOUTH)+v*b*.24*cos(SOUTH)
                    m.column(cx, cy, Z(DECKZ)+h, 1.35, .35, "59666a", 10, cap="3f4a4e")
