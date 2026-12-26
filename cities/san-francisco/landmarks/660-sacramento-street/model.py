"""660 Sacramento Street, a through-block office of 1907. Metres, see source.json.

Local -Y faces Sacramento Street and local +Y faces Commercial Street. Zero is
street level. Heights and roof positions come from the laser survey, the outline
from the city footprint.
"""
from math import cos, hypot, pi, sin
from art import clear_glass, glass, metal, warm, window

S, N = -18.6, 18.6
BACK = S+.25                    # recessed plane of the Sacramento Street bays
DECK, TOP = 13.1, 13.5          # main roof and street parapets
UPPER, CREST = 16.6, 17.8       # set-back fourth floor and its parapet
SCREEN = 15.0

WELL_N = [(5.35, 5.5), (4.25, 5.5), (4.25, 8.5), (5.34, 8.5)]
WELL_S = [(5.37, -8.2), (4.25, -8.2), (4.25, -5.0), (5.36, -5.0)]
WEST_N = [(-5.26, 8.77), (-3.98, 8.77), (-3.98, 5.02), (-5.24, 5.02)]
WEST_S = [(-5.22, -4.27), (-4.12, -4.27), (-4.12, -9.19), (-5.21, -9.19)]
JOG = [(-5.21, -10.11), (-5.55, -10.11)]
RING = [(-5.39, BACK), (5.38, BACK)]+WELL_S+WELL_N+[(5.32, N), (-5.31, N)]+WEST_N+WEST_S+JOG
LOFT = ([(-4.3, -15), (5.37, -15)]+WELL_S+[(5.35, 1.5), (2.6, 1.5), (2.6, 5.4), (-3.98, 5.4)]
        + WEST_N[2:]+WEST_S+JOG+[(-5.5, -14.2), (-4.3, -14.2)])
NORTH_DECK = [(2.6, 1.5), (5.35, 1.5)]+WELL_N+[(5.32, N), (-5.31, N)]+WEST_N[:2]+[(-3.98, 5.4), (2.6, 5.4)]
TERRACE = [(-5.39, BACK), (5.38, BACK), (5.37, -15), (-4.3, -15), (-4.3, -14.2), (-5.5, -14.2)]

PLACE = dict(name="660 Sacramento Street", at=[-122.404005, 37.793901], angle=9.2,
             group="building", order=90, view=[0, 5, 9, 19.8, 47, 204], detail=60,
             replace=[[0, 0, 8, 34]])

PINK, PINK_DEEP = "cfa59d", "bd928b"
CREAM, TRIM, PARTY = "ddd5bb", "e8e1ca", "cbc4b0"
LOFT_WALL = "c9c8c1"
ROOF, ROOF_HIGH = "c3c4c1", "b9bbb8"
DARK, FRAME = glass("35434b"), metal("4b4b4a")
LIT = window("83735c")
CASING, GREY = metal("b4b9b8"), metal("858c8d")
BLUE = glass("3f7fb0")
AWNING, VALANCE = "2f8a72", "25705d"
IRON = "b5ae98"
BAYS = ((-3.45, 2.35), (0, 2.35), (3.45, 2.35))
ROWS = ((5.75, 1.9), (9.05, 1.9))


def parapet(m, path, z, top, tint, t=.24, loop=False):
    """A mitred parapet just inside a counterclockwise line."""
    n, inner = len(path), []
    for i, (x, y) in enumerate(path):
        normals = []
        for j in ((i-1, i), (i, i+1)):
            if loop or (j[0] >= 0 and j[1] < n):
                (x0, y0), (x1, y1) = path[j[0] % n], path[j[1] % n]
                d = hypot(x1-x0, y1-y0)
                normals.append(((y0-y1)/d, (x1-x0)/d))
        p, q = normals[0], normals[-1]
        k = t/(1+p[0]*q[0]+p[1]*q[1])
        inner.append((x+(p[0]+q[0])*k, y+(p[1]+q[1])*k))
    for i in range(n if loop else n-1):
        j = (i+1) % n
        a, b, c, d = path[i], path[j], inner[j], inner[i]
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)
        m.quad((*c, z), (*d, z), (*d, top), (*c, top), tint)
        m.quad((*a, top), (*b, top), (*c, top), (*d, top), tint)


def pane(m, w, s, z, wide, h, on, out=.03):
    """A two-part window. on lists the halves with a lit room."""
    w.panel(s, z, wide, h, DARK, out)
    for i in on:
        w.panel(s+(i-.5)*wide/2, z+.06, wide/2-.14, h-.12, LIT, out+.04)
    if m.detail:
        w.panel(s, z, .09, h, FRAME, out+.08)
        w.panel(s, z+h*.68, wide, .07, FRAME, out+.07)


def awning(m, x, wide, deep):
    """A quarter-round canvas hood over a shopfront opening."""
    n = 4 if m.detail else 2
    a, b, z = x-wide/2, x+wide/2, 2.95
    arc = [(S-deep*cos(pi*i/2/n), z+.8*sin(pi*i/2/n)) for i in range(n+1)]
    for (y0, z0), (y1, z1) in zip(arc, arc[1:]):
        m.quad((a, y0, z0), (b, y0, z0), (b, y1, z1), (a, y1, z1), AWNING)
        m.tri((a, S, z), (a, y0, z0), (a, y1, z1), AWNING)
        m.tri((b, S, z), (b, y1, z1), (b, y0, z0), AWNING)
    y = S-deep
    m.quad((a, y, z-.28), (b, y, z-.28), (b, y, z), (a, y, z), VALANCE)
    m.quad((a, S, z-.28), (a, y, z-.28), (a, y, z), (a, S, z), VALANCE)
    m.quad((b, y, z-.28), (b, S, z-.28), (b, S, z), (b, y, z), VALANCE)
    m.quad((a, y, z-.28), (a, S, z-.28), (b, S, z-.28), (b, y, z-.28), VALANCE)


def sacramento(m):
    """Flat piers stand in front of three tall recessed bays."""
    wall = m.wall((-5.39, BACK), (5.38, BACK))
    mid = wall.length/2
    lines = [0]+[v for c, w in BAYS for v in (mid+c-w/2, mid+c+w/2)]+[wall.length]
    for a, b in zip(lines[::2], lines[1::2]):
        wall.box((a+b)/2, -1, b-a, .25, TOP+1, PINK, .125)
    lamps = {(0, 1): (1,), (1, 2): (0, 1)}
    for i, (c, w) in enumerate(BAYS):
        s = mid+c
        wall.box(s, 3.05, w, .25, 1.6, PINK, .125)          # above the shopfront
        wall.box(s, 12.75, w, .25, TOP-12.75, PINK, .125)   # head of the recess
        wall.panel(s, 4.65, w, 8.1, PINK_DEEP, .01)
        for f, (z, h) in enumerate(ROWS):
            pane(m, wall, s, z, w-.1, h, lamps.get((f, i), ()))
            if m.detail:
                wall.box(s, z-.12, w, .12, .12, PINK, .06)
        # Shopfronts at the sides, the entrance in the middle.
        wall.panel(s, 0, w, 3.05, glass("2f3a3f"), .02)
        if i == 1:
            wall.panel(s, .1, 1.5, 2.3, warm("a88a62"), .05)
        if m.detail:
            for j in ((-.75, 0, .75) if i == 1 else (-.4, .4)):
                wall.panel(s+j, 0, .08, 3.05, FRAME, .1)
            wall.panel(s, 2.4, w, .1, FRAME, .11)
            if i != 1:
                wall.box(s, -.6, w, .16, 1.05, PINK_DEEP, .08)
    awning(m, -3.45, 2.7, .85)
    awning(m, 0, 2.5, 1.35)
    awning(m, 3.45, 2.7, .85)


def commercial(m):
    """Plain cream wall under a projecting cornice, with an iron fire escape."""
    wall = m.wall((5.32, N), (-5.31, N))
    n = 4
    unit = (wall.length-.7)/n
    lamps = {(0, 2): (0, 1), (1, 0): (1,)}
    for f, (z, h) in enumerate(((5.35, 2.35), (8.85, 2.35))):
        for i in range(n):
            s = .35+unit*(i+.5)
            pane(m, wall, s, z, 1.5, h, lamps.get((f, i), ()))
            if m.detail:
                wall.box(s, z-.16, 1.8, .16, .16, TRIM, .08)
                wall.box(s, z+h, 1.8, .14, .22, TRIM, .07)
    wall.box(wall.length/2, 12.55, wall.length, .5, .3, TRIM, .25)
    wall.box(wall.length/2, 4.1, wall.length, .16, .3, TRIM, .08)
    for i, tint in enumerate((metal("8b8d88"), DARK, glass("4a3f38"), DARK)):
        s = .35+unit*(i+.5)
        wall.panel(s, 0, 1.9 if i != 2 else 1.2, 3.1 if i != 2 else 2.5, tint, .03)
        if m.detail:
            wall.panel(s, 2.45, 1.9 if i != 2 else 1.2, .09, TRIM, .07)
    # The survey shows the landings across the eastern half, one ladder above.
    a, b, out = .9, 6.2, .95
    for z in (4.75, 8.0):
        wall.box((a+b)/2, z, b-a, out-.05, .1, IRON, out/2)
        if m.detail:
            for top in (z+.5, z+.95):
                m.rail([wall.pt(a, top, .05), wall.pt(a, top, out), wall.pt(b, top, out),
                        wall.pt(b, top, .05)], .025, IRON, 3)
            for i in range(12):
                p = a+(b-a)*i/11
                m.beam(wall.pt(p, z+.1, out), wall.pt(p, z+.95, out), .018, IRON, 3)
        else:
            wall.box((a+b)/2, z+.88, b-a, .06, .07, IRON, out)
    if m.detail:
        for dx in (-.24, .24):
            m.beam(wall.pt(2.2+dx, 4.85, .5), wall.pt(4.6+dx, 8.0, .5), .035, IRON, 3)
            m.rail([wall.pt(3.1+dx, 8.1, .72), wall.pt(3.1+dx, 14.05, .72),
                    wall.pt(3.1+dx, 14.05, -.3)], .03, IRON, 3)
        for i in range(1, 9):
            t = i/9
            m.beam(wall.pt(1.96+2.4*t, 4.85+3.15*t, .5), wall.pt(2.44+2.4*t, 4.85+3.15*t, .5), .02, IRON, 3)
        for i in range(13):
            m.beam(wall.pt(2.86, 8.5+i*.45, .72), wall.pt(3.34, 8.5+i*.45, .72), .02, IRON, 3)
    else:
        wall.box(3.1, 8.1, .4, .05, 5.9, IRON, .72)


def loft(m):
    """The set-back top floor, glazed towards the terrace."""
    m.prism(LOFT, DECK, UPPER, LOFT_WALL, cap=ROOF_HIGH)
    parapet(m, LOFT, UPPER, CREST, LOFT_WALL, loop=True)
    front = m.wall((-4.3, -15), (5.37, -15))
    unit = (front.length-.8)/6
    for i in range(6):
        s = .4+unit*(i+.5)
        front.panel(s, DECK+.12, unit-.12, 2.45, LIT if i in (1, 4) else DARK, .04)
    if m.detail:
        front.box(front.length/2, DECK+2.62, front.length, .3, .12, "c4c4be", .15)
    rear = m.wall((2.6, 5.4), (-3.98, 5.4))
    for i, s in enumerate((1.3, 3.3, 5.3)):
        rear.panel(s, DECK+.75, 1.35, 1.6, LIT if i == 2 else DARK, .04)


def roof(m):
    m.cap(NORTH_DECK, DECK, ROOF)
    m.cap(TERRACE, DECK, "b1ada4")
    # Street parapet and glass wind screen around the terrace.
    for x0, x1 in ((-5.05, -3.6), (-3.4, -.6), (-.4, 3.4), (3.6, 5.1)):
        m.box((x0+x1)/2, S+.13, TOP, x1-x0, .05, SCREEN-TOP, clear_glass("b5cbd0"))
    m.box(5.2, -17.2, TOP, .05, 2.5, SCREEN-TOP, clear_glass("b5cbd0"))
    if m.detail:
        for x in (-5.15, -3.5, -.5, 3.5, 5.2):
            m.box(x, S+.13, TOP, .07, .07, SCREEN-TOP, FRAME, bottom=False)
    parapet(m, [(5.38, BACK), (5.37, -15)], DECK, TOP, PARTY)
    parapet(m, [(-5.5, -14.2), (-5.39, BACK)], DECK, TOP, PARTY)
    parapet(m, [(5.35, 1.5)]+WELL_N+[(5.32, N), (-5.31, N)]+WEST_N[:2]+[(-3.98, 5.4)], DECK, TOP, TRIM)
    # Shafts between the party walls: two covered, two open.
    for ring, z in ((WEST_N, 12.35), (WEST_S, 15.3), (WELL_N, 5.4), (WELL_S, 5.4)):
        x0, x1 = min(p[0] for p in ring), max(p[0] for p in ring)
        y0, y1 = min(p[1] for p in ring), max(p[1] for p in ring)
        m.cap([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], z, GREY)
    # Stair house and a low irregular platform on the northern roof.
    m.box(-4.1, 10.45, DECK, 2.35, 3.3, 15.5-DECK, LOFT_WALL, bottom=False, top=ROOF)
    m.wall((-2.925, 8.8), (-2.925, 12.1)).panel(1.1, DECK+.1, 1.8, 2.0, BLUE, .04)
    m.prism([(-1.2, 9.4), (.3, 9.4), (.3, 10.6), (1.2, 11.2), (1.2, 14.4), (.6, 15), (-.9, 15),
             (-1.2, 14.7), (-2.75, 14.7), (-2.75, 12.3), (-1.2, 12)], DECK, 14, "aebcc3", cap="c5d2d8")
    # Equipment on the upper roof.
    m.box(-3.55, -10.05, UPPER, 3.5, 1.9, 18.9-UPPER, LOFT_WALL, bottom=False, top=ROOF)
    m.wall((-1.8, -11), (-1.8, -9.1)).panel(.95, UPPER+.1, 1.5, 1.9, BLUE, .04)
    m.box(-3.05, -6.85, UPPER, 1.9, 1.4, 19-UPPER, CASING, bottom=False)
    m.box(-2.2, -5.6, UPPER, 3.1, .9, 18-UPPER, GREY, bottom=False)
    m.box(-1.15, -7.6, UPPER, .9, 2.6, 18-UPPER, GREY, bottom=False)
    m.box(4.4, -9.4, UPPER, 1.2, 2, 18.3-UPPER, CASING, bottom=False)
    if m.detail:
        m.box(-4.3, -12, UPPER, 1.7, 1.4, .9, GREY, bottom=False)
        m.column(-3.05, -6.85, 19, .5, .12, "5d6566", 10)
        for x, y, h in ((1.75, 3.1, 1), (1.6, -3, .5), (.4, -12.2, .45)):
            m.column(x, y, UPPER, .13, h, GREY, 7)
        for y in (13.6, 11.9, 10.4):
            m.box(-.3, y, 14, 1.1, .08, .05, CASING, bottom=False)


def build(m):
    m.prism(RING, -1, DECK, PARTY, cap=False)
    # The outer skins cover the plain shell on both streets.
    rear = m.wall((5.32, N), (-5.31, N))
    rear.panel(rear.length/2, -1, rear.length, DECK+1, CREAM, .01)
    m.box(0, BACK+.12, DECK, 10.7, .24, TOP-DECK, PINK, bottom=False)
    sacramento(m)
    commercial(m)
    loft(m)
    roof(m)
