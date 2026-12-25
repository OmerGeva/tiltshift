"""Devlin Hall, the granite and limestone science building of 1924 on the
Boston College quad. +Y is the quad front, -X the long gabled wing.

Heights come from the airborne survey, less the map's ground at the origin.
"""
from math import pi
from zlib import crc32
from art import ashlar, glass, metal, shingle, warm, circle, rectangle

G = 60.65  # survey elevation of local zero
PLACE = dict(name="Devlin Hall", group="civic", at=[-71.16962333, 42.33520349], angle=15.695,
             view=[-3, 2, 10, 18.75, 57, 141], detail=70, replace=[[0, 3, 20, 12]])

GRANITE = ashlar("aaa292")
STONE = "d9d0bc"
PANEL = "cbc2ae"
SLATE = shingle("66825f")
LEAD = metal("5e6b66")
FLAT = "63676a"
PALE = "b9bfbc"
PANE = glass("46545f")
ROOM = warm("6d5a45")
DEEP = "3a332e"

BASE = -3.4
MAIN = 14.75        # eave of the ranges
DECK = 20.95        # flat roof between them
WING = 16.85        # eave of the long wing
RIDGE = 24.2
N, S, W, E = 18.0, -8.2, -26.5, 24.4
MID = -20.6         # ridge line of the wing
INNER = -14.7       # its east wall
FLOORS = ((6.7, 10.0), (11.3, 14.25))


def occupied(key):
    """A fixed fifth of the rooms, the same at both levels of detail."""
    return crc32(key.encode()) % 11 < 2


def lights(w, s, z, top, n, width, key, out=.05):
    """Mullioned window. One dark pane from afar, but the same lit rooms."""
    on = occupied(key)
    m = w.model
    w.panel(s, z-.2, width+.5, top-z+.42, STONE, out)
    if not m.detail:
        w.panel(s, z, width, top-z, ROOM if on else PANE, out+.06)
        return
    pitch = width/n
    for i in range(n):
        w.panel(s+(i-(n-1)/2)*pitch, z, pitch-.17, top-z, ROOM if on else PANE, out+.06)
    # A single meeting rail crosses all sashes.
    w.panel(s, (z+top)/2-.04, width, .09, "8b8a82", out+.1)


def outline(s, z, width, h):
    """Points of a four-centred arch, starting at the lower left."""
    r = width/2
    spring = z+h-width*.55
    left = [(s-r, z), (s-r, spring), (s-r*.86, spring+width*.27),
            (s-r*.5, spring+width*.45), (s, z+h)]
    return left+[(2*s-a, b) for a, b in left[-2::-1]]


def pointed(w, s, z, width, h, paint, out):
    p = outline(s, z, width, h)[::-1]
    for a, b in zip(p[1:], p[2:]):
        w.model.tri(w.pt(*p[0], out), w.pt(*a, out), w.pt(*b, out), paint)


def arched(w, s, z, width, h, key, out=.05):
    pointed(w, s, z-.15, width+.75, h+.5, STONE, out)
    pointed(w, s, z, width, h, ROOM if occupied(key) else PANE, out+.06)
    if w.model.detail:
        for d in (-1, 1):
            w.panel(s+d*width/6, z, .15, h*.84, STONE, out+.1)
        w.panel(s, z+h*.52, width*.99, .15, STONE, out+.1)


def buttress(w, s, top=13.2):
    """Three weathered stages with limestone offsets."""
    if not w.model.detail:
        w.box(s, BASE, .95, .8, top-BASE, GRANITE, .3)
        return
    for z, h, d in ((BASE, 6.3-BASE, .95), (6.3, 4.4, .66), (10.7, top-10.7, .38)):
        w.box(s, z, .95, d, h, GRANITE, d/2, top=False)
        q = [w.pt(s-.5, z+h, d+.05), w.pt(s+.5, z+h, d+.05), w.pt(s+.5, z+h+.42, 0), w.pt(s-.5, z+h+.42, 0)]
        w.model.quad(*q, STONE)


def parapet(w, points, back=.5, front=.08, face=GRANITE):
    """An upright gable wall with a limestone coping, from (s,z) points
    running left to right along its top."""
    m = w.model
    lo = min(z for _, z in points)
    foot = [(points[0][0], lo-1.75), (points[-1][0], lo-1.75)]
    ring = foot+points[::-1]
    for i in range(1, len(ring)-1):
        a, b, c = ring[0], ring[i], ring[i+1]
        m.tri(w.pt(*a, front), w.pt(*b, front), w.pt(*c, front), face)
        m.tri(w.pt(*a, -back), w.pt(*c, -back), w.pt(*b, -back), face)
    for (a, z), (b, y) in zip(points, points[1:]):
        f, k = front+.1, -back-.1
        m.quad(w.pt(a, z+.16, f), w.pt(b, y+.16, f), w.pt(b, y+.16, k), w.pt(a, z+.16, k), STONE)
        m.quad(w.pt(a, z-.16, f), w.pt(b, y-.16, f), w.pt(b, y+.16, f), w.pt(a, z+.16, f), STONE)
        m.quad(w.pt(b, y-.16, k), w.pt(a, z-.16, k), w.pt(a, z+.16, k), w.pt(b, y+.16, k), STONE)
    for s, z in (points[0], points[-1]):
        w.box(s, lo-.6, .3, back+front+.2, z-lo+.76, STONE, (front-back)/2)


def cross_gable(w, s, width, eave, peak, depth):
    """Stair bay. Stone front in the wall plane, slate running back."""
    m = w.model
    r = width/2
    w.box(s, BASE, width, .55, eave-BASE, GRANITE, .22, top=False)
    for d in (-1, 1):
        q = [w.pt(s+d*r, eave, .45), w.pt(s, peak-.25, .45), w.pt(s, peak-.25, -depth), w.pt(s+d*r, eave, -.9)]
        m.quad(*(q[::-1] if d < 0 else q), SLATE)
    parapet(w, [(s-r, eave+.25), (s-r+.35, eave+.25), (s, peak), (s+r-.35, eave+.25), (s+r, eave+.25)], .0, .5)


def dormer(w, s, z, out, key, wall=False):
    """Little lead-roofed dormers. Those on the wing rise from the wall."""
    m = w.model
    width, h, deep = (1.55, 2.0, 1.9) if wall else (1.25, 1.35, 1.5)
    face = STONE if wall else LEAD
    w.box(s, z, width, deep, h, face, out-deep/2, top=False)
    w.panel(s, z+.28, width-.5, h-.5, ROOM if occupied(key) else PANE, out+.05)
    a, b = w.pt(s-width/2-.1, z+h, out+.12), w.pt(s+width/2+.1, z+h, out+.12)
    c, d = w.pt(s+width/2+.1, z+h, out-deep), w.pt(s-width/2-.1, z+h, out-deep)
    p, q = w.pt(s, z+h+.75, out-.5), w.pt(s, z+h+.75, out-deep)
    m.tri(a, b, p, LEAD)
    m.quad(b, c, q, p, LEAD)
    m.quad(d, a, p, q, LEAD)


def oriel(w, s, width, bottom, top, key):
    m = w.model
    d, r, t = .95, width/2, width/2-.62
    plan = [w.xy(s-r, 0), w.xy(s-t, d), w.xy(s+t, d), w.xy(s+r, 0)]
    foot = [w.xy(s-r*.45, 0), w.xy(s-t*.45, .2), w.xy(s+t*.45, .2), w.xy(s+r*.45, 0)]
    m.sides(foot, bottom-1.25, plan, bottom, STONE)
    m.prism(plan, bottom, top, PANEL, STONE)
    front = m.wall(plan[0+1], plan[2])
    for i, (z, y) in enumerate(FLOORS):
        lights(front, front.length/2, z, y, 3, front.length-.45, f"{key}{i}", .03)
        if m.detail:
            for side in (m.wall(plan[0], plan[1]), m.wall(plan[2], plan[3])):
                side.panel(side.length/2, z, side.length-.45, y-z, PANE, .05)


def bay(w, s, key, n=3, width=3.25, ground=True):
    """Arched ground floor with two tall upper floors in one stone frame."""
    if n == 3:
        w.panel(s, FLOORS[0][1], width+.5, FLOORS[1][0]-FLOORS[0][1], PANEL, .05)
        if w.model.detail:
            for d in (-1, 0, 1):
                w.panel(s+d*width/3, FLOORS[0][1]+.35, width/3-.3, .6, STONE, .09)
    for i, (z, y) in enumerate(FLOORS):
        lights(w, s, z, y, n, width, f"{key}{i}")
    if ground:
        arched(w, s, 2.15, 3.05, 3.5, key+"g")


def wing(m):
    west = m.wall((W, 23.4), (W, -18.9))
    north = m.wall((INNER, 23.4), (W, 23.4))
    south = m.wall((W, -18.9), (INNER, -18.9))
    east = m.wall((INNER, -18.9), (INNER, 23.4))
    m.prism(rectangle((W+INNER)/2, 2.25, INNER-W, 42.3), BASE, WING, GRANITE, cap=False)
    a, b = -18.5, 23.0
    m.quad((W-.3, b, WING-.38), (W-.3, a, WING-.38), (MID, a, RIDGE), (MID, b, RIDGE), SLATE)
    m.quad((INNER+.3, a, WING-.38), (INNER+.3, b, WING-.38), (MID, b, RIDGE), (MID, a, RIDGE), SLATE)
    if m.detail:
        m.beam((MID, a, RIDGE), (MID, b, RIDGE), .14, "566f52", 4)

    ys = [(20.5, 2), (15.5, 2), (6., 3), (1., 3), (-4.2, 3), (-8.9, 3), (-13.9, 3)]
    for y, n in ys:
        s = 23.4-y
        bay(west, s, f"west{y}", n, 3.25 if n == 3 else 2.3)
        dormer(west, s, 15.55, .42, f"attic{y}", True)
    for y in (23., 18., 3.5, -1.6, -6.5, -11.4, -16.4, -18.5):
        buttress(west, 23.4-y)
    s = 23.4-11.1
    cross_gable(west, s, 5.2, 17.4, 20.95, 4.6)
    face = m.wall(west.xy(0, .5), west.xy(42.3, .5))
    arched(face, s, 14.2, 1.7, 3.6, "westtop")
    lights(face, s, 9.6, 12.2, 2, 1.7, "weststair")
    lights(face, s, 6.1, 7.6, 2, 1.3, "westlow")
    lights(face, s, 2.4, 4.1, 2, 1.4, "westdoor")
    for d in (-1, 1):
        buttress(west, s+d*2.75, 14.4)
    if m.detail:
        # Courses, gutter and the three studio skylights.
        west.box(21.15, WING-.62, 42.2, .3, .24, LEAD, .2)
        for w in (west, north, south):
            w.box(w.length/2, 5.95, w.length, .16, .22, STONE, .07)
    for y in (-4.4, -6.9, -9.4):
        def at(x, v):
            return (x, v, RIDGE-1.25*(x-MID)+.32)
        m.quad(at(-16.6, y-1.1), at(-16.6, y+1.1), at(-19.6, y+1.1), at(-19.6, y-1.1), glass("8ea3a6"))
    for w, name in ((north, "north"), (south, "south")):
        L = w.length
        c = L/2
        parapet(w, [(0, WING+.65), (.55, WING+.65), (c, RIDGE+.75), (L-.55, WING+.65), (L, WING+.65)])
        lights(w, c, 15.3, 18.1, 4, 3.5, name+"attic", .12)
        w.panel(c, 20.7, .45, 1.5, PANE, .13)
        oriel(w, c, 4.0 if name == "north" else 3.7, 5.8, 14.75, name)
        for d in (-1, 1):
            lights(w, c+d*2.75, 6.9, 9.5, 1, .75, f"{name}{d}")
            if m.detail:
                pointed(w, c+d*(2.9 if name == "north" else 2.3), 2.2, 1.15, 2.6, STONE, .05)
                pointed(w, c+d*(2.9 if name == "north" else 2.3), 2.35, .8, 2.2, PANE, .1)
    pointed(south, south.length/2, .1, 2.6, 3.9, STONE, .06)
    pointed(south, south.length/2, .1, 1.8, 3.3, "694a35", .11)
    m.box(MID, -19.7, -1.2, 3.4, 1.6, 1.32, STONE)
    # East return, above the porch and beside the quad roof.
    lights(east, 41.0, 11.3, 13.9, 2, 2.0, "return2")
    lights(east, 41.0, 8.1, 10.0, 2, 2.0, "return1")
    for y in (20.4, -14.):
        dormer(east, y+18.9, 15.55, .42, f"back{y}", True)


def annex(m):
    """The flat-topped bay in the south corner."""
    x, y, w, d = -12.35, -13.2, 4.7, 10.
    m.box(x, y, BASE, w, d, 14.25-BASE, GRANITE, top=FLAT)
    r = [(-14.7, -18.2), (-10., -18.2), (-10., -8.2)]
    for a, b in zip(r, r[1:]):
        k = m.wall(a, b)
        k.box(k.length/2, 14.25, k.length, .4, 1.4, GRANITE, -.2)
        k.box(k.length/2, 15.65, k.length+.15, .6, .18, STONE, -.2)
        for i, (z, y1) in enumerate(((2.3, 4.4), *FLOORS)):
            for j in range(1 if k.length < 6 else 2):
                s = k.length*(j+.5)/(1 if k.length < 6 else 2)
                lights(k, s, z, y1-.6, 2 if k.length > 6 else 1, 1.9 if k.length > 6 else .8, f"annex{k.length:.0f}{i}{j}")


def ranges(m):
    """North, east and south ranges with one flat roof between their slopes."""
    foot = [(INNER, S), (14.2, S), (14.2, -9.2), (E, -9.2), (E, 7.3), (27., 7.3), (27., N), (INNER, N)]
    m.prism(foot, BASE, MAIN, GRANITE, cap=False)
    low = MAIN-.4
    top = 12.6
    # Slates. Upper edges at one level, with valleys at each junction.
    m.quad((26.6, N+.3, low), (INNER, N+.3, low), (-18, top, DECK), (26.6, top, DECK), SLATE)
    m.quad((E+.3, 7.0, low), (26.6, 7.0, low), (26.6, top, DECK), (18.8, top, DECK), SLATE)
    m.quad((E+.3, -8.9, low), (E+.3, 7.0, low), (18.8, top, DECK), (18.8, -8.9, DECK), SLATE)
    m.quad((14.2, -7.4, 15.4), (14.2, -8.9, 15.4), (18.8, -8.9, DECK), (18.8, -2.7, DECK), SLATE)
    m.quad((INNER, S-.3, low), (14.2, S-.3, low), (18.8, -2.7, DECK), (-18, -2.7, DECK), SLATE)
    m.quad((-18, -2.7, DECK), (18.8, -2.7, DECK), (18.8, top, DECK), (-18, top, DECK), FLAT)
    # Low monitor on the flat roof, lift housing and air handlers.
    m.prism([(-13.9, -.8), (18, -.8), (18, 11), (-13.9, 11)], DECK, 22.5, PALE, FLAT,
            roof=[(-13.9, .8), (16.7, .8), (16.7, 9.7), (-13.9, 9.7)])
    m.box(-12.7, 5.8, 21, 2.7, 3.7, 2.65, "8d908d")
    if m.detail:
        m.box(-12.6, 1.6, 21, 2., 1.5, 2.2, "a9adab")
        m.box(-12.6, 9.1, 21, 2.2, 1.7, 2.2, "a9adab")
        m.box(-8.6, 3.6, 22.5, 2.4, 2.6, .5, glass("4d5a62"))
        m.box(1.5, 5.4, 22.5, 7, 2.7, .06, "787c7e")
        for x, y in ((9, 7), (12.5, 4), (5, 8.5)):
            m.column(x, y, 22.5, .2, .8, PALE, 7)

    north = m.wall((27., N), (INNER, N))
    south = m.wall((INNER, S), (14.2, S))
    at = lambda x: 27.-x
    for x in (-7.9, -3., 1.9, 6.8, 11.6):
        bay(north, at(x), f"n{x}")
        bay(south, x-INNER, f"s{x}")
        dormer(south, x-INNER, 15.95, -.9, f"sd{x}")
    for x in (-8., -3., 1.9, 6.8, 11.5, 22.5):
        dormer(north, at(x), 16.05, -.9, f"nd{x}")
    for x in (-5.45, -.55, 4.35, 9.2):
        buttress(north, at(x))
        buttress(south, x-INNER)
    lights(south, 11.6-INNER, -.6, 1., 2, 1.8, "basement")
    for x in (19.4, 26.6):
        buttress(north, at(x))
    for i, (z, y) in enumerate(FLOORS):
        lights(north, at(23.), z, y-.5, 2, 1.9, f"end{i}")
    cross_gable(north, at(16.6), 4.7, 15.4, 18.1, 3.4)
    k = m.wall(north.xy(0, .5), north.xy(41.7, .5))
    for z, y, n, wide in ((14.1, 16.0, 2, 1.3), (10.1, 12.7, 2, 1.4), (6.7, 7.9, 1, .8), (2.4, 3.8, 2, 1.5)):
        lights(k, at(16.6), z, y, n, wide, f"stair{z}")
    for d in (-1, 1):
        buttress(north, at(16.6)+d*2.55, 13.8)

    # South-east gable. Four floors of paired windows over the falling ground.
    g = m.wall((14.2, -9.2), (E, -9.2))
    parapet(g, [(0, 16.4), (.5, 16.4), (4.6, 21.4), (9.6, 16.4), (10.2, 16.4)])
    lights(g, 4.8, 15.6, 17.6, 3, 2.3, "segable", .12)
    for i, (z, y) in enumerate(((-.7, 1.0), (2.6, 4.8), *FLOORS)):
        for x in (2.6, 7.4):
            lights(g, x, z, y-(.6 if i > 1 else 0), 2, 1.7, f"se{i}{x}")
    for x in (.3, 9.9):
        buttress(g, x)
    # East front. Window spacing here is an estimate.
    e = m.wall((E, -9.2), (E, 7.3))
    for j, y in enumerate((-6.6, -1.7)):
        for i, (z, t) in enumerate(((2.4, 4.8), *FLOORS)):
            lights(e, y+9.2, z, t-.3, 2, 2.1, f"e{i}{j}")
    for y in (-4., .8):
        dormer(e, y+9.2, 15.95, -.9, f"ed{y}")
    cross_gable(e, 14., 4.4, 15.4, 18.9, 3.6)
    k = m.wall(e.xy(0, .5), e.xy(16.5, .5))
    for z, y in ((14.2, 16.2), (9.6, 12.1), (5.8, 7.8)):
        lights(k, 14., z, y, 2, 1.4, f"estair{z}")
    p = m.wall((27., 7.3), (27., N))
    parapet(p, [(0, 15.6), (.5, 15.6), (5.3, 21.75), (10.2, 15.6), (10.7, 15.6)])
    lights(p, 5.35, 15.2, 17.3, 3, 2.2, "negable", .12)
    for i, (z, t) in enumerate(FLOORS):
        lights(p, 5.35, z, t-.2, 3, 3.0, f"ne{i}")
    pointed(p, 5.35, 1.95, 2.3, 3.3, STONE, .05)
    pointed(p, 5.35, 1.95, 1.6, 2.8, DEEP, .1)
    for x in (.4, 10.3):
        buttress(p, x)
    # Raised entry court outside the east door, with its retaining wall.
    m.box(27.7, 10.4, BASE, 6.6, 14.8, 1.95-BASE, GRANITE, top="b9b2a4")
    for x, y, w, d in ((30.8, 10.4, .4, 14.8), (27.7, 3.2, 6.6, .4)):
        m.box(x, y, 1.95, w, d, .75, GRANITE)
        m.box(x, y, 2.7, w+.15, d+.15, .14, STONE)
    if m.detail:
        for w in (north, south, e):
            w.box(w.length/2, MAIN-.58, w.length, .26, .22, LEAD, .2)
        south.box(south.length/2, 1.6, south.length, .16, .2, STONE, .07)


def spire(m):
    """Stair tower in the angle of the quad front, with an open lantern."""
    x, y = -12.8, 16.3
    m.box(-12.35, 16.45, 14., 4.7, 4.1, 6.4, GRANITE, top=False)
    # Gabled shoulders face east and west.
    r, z, p = 2.05, 20.4, 22.6
    for a in (-14.7, -10.):
        q = [(a, 16.45-r, z), (a, 16.45+r, z), (a, 16.45, p)]
        m.tri(*(q if a > -12 else q[::-1]), GRANITE)
    m.quad((-14.8, 14.3, z), (-9.9, 14.3, z), (-9.9, 16.45, p+.1), (-14.8, 16.45, p+.1), STONE)
    m.quad((-9.9, 18.6, z), (-14.8, 18.6, z), (-14.8, 16.45, p+.1), (-9.9, 16.45, p+.1), STONE)
    f = m.wall((-10., 18.5), (-14.7, 18.5))
    f.box(2.35, 7., 4.7, .5, 13.4, GRANITE, -.25)
    f.box(2.8, 7.2, 2.5, .3, 15., PANEL, .1)
    k = m.wall(f.xy(0, .25), f.xy(4.7, .25))
    for z0, h in ((8.3, 3.1), (12.4, 3.2), (17., 2.7)):
        for d in (-.48, .48):
            pointed(k, 2.8+d, z0, .74, h, PANE, .05)
    for d in (.35, 4.4):
        f.box(d, 7., .6, .6, 14.2, GRANITE, .15)
        if m.detail:
            m.column(*f.xy(d, .15), 21.2, .3, 1.7, STONE, 4, 0, phase=pi/4)
    ph = pi/8
    m.column(x, y, 21., 1.75, 2.6, STONE, 8, 1.62, phase=ph)
    if m.detail:
        ring = circle(x, y, 1.35, 8, ph)
        for a, b in ring:
            m.column(a, b, 23.6, .24, 4.3, STONE, 5)
            m.column(a, b, 28.9, .17, 1.05, STONE, 4, 0)
        m.column(x, y, 26.9, 1.4, .95, STONE, 8, phase=ph, cap=False)
        for w in m.walls(circle(x, y, 1.42, 8, ph)):
            w.panel(w.length/2, 26.35, w.length, .55, STONE, .02)
    else:
        m.column(x, y, 23.6, 1.05, 4.3, "8f897d", 8, phase=ph)
    m.column(x, y, 27.85, 1.6, .32, STONE, 8, phase=ph)
    m.column(x, y, 28.17, 1.3, 1.1, PANEL, 8, 1.12, phase=ph)
    m.column(x, y, 29.27, 1.2, 4., STONE, 8, .13, phase=ph)
    if m.detail:
        for i in range(6):
            t = (i+.5)/6.4
            for a, b in circle(x, y, 1.2-1.07*t+.07, 4, ph):
                m.box(a, b, 29.2+4*t, .2, .2, .22, STONE)
    m.column(x, y, 33.2, .22, .25, STONE, 6)
    m.box(x, y, 33.4, .13, .13, 1.4, LEAD)
    m.box(x, y, 34.15, .85, .13, .14, LEAD)


def porch(m):
    x0, x1, y1 = INNER, -9.5, 23.5
    n = m.wall((x1, y1), (x0, y1))
    e = m.wall((x1, N), (x1, y1))
    m.prism(rectangle((x0+x1)/2, (N+y1)/2, x1-x0, y1-N), BASE, 7.1, GRANITE, FLAT)
    for w, r in ((n, 3.0), (e, 2.7)):
        L = w.length
        w.box(L/2, 7.1, L, .4, .35, GRANITE, -.2)
        w.box(L/2, 7.4, L+.2, .6, .2, STONE, -.1)
        w.panel(L/2, 5.85, L-.5, 1., PANEL, .05)
        pointed(w, L/2, 1.75, r+1.2, 4.1, STONE, .08)
        pointed(w, L/2, 1.75, r, 3.5, DEEP, .14)
        if m.detail:
            pointed(w, L/2, 1.75, r-.75, 3.0, warm("7a5638"), .18)
            for d in (.3, L-.3):
                w.box(d, BASE, .7, .7, 6.9-BASE, STONE, .2)
                m.column(*w.xy(d, .2), 6.9, .34, 1.7, STONE, 4, 0, phase=pi/4)
            for j in range(5):
                w.box(L/2, -.6+.47*j, r+1.6, .42, .47, STONE, 2.0-.4*j)
    m.light(-12.1, 24.9, 4.4, 9, "ffbd78")
    m.light(-7.8, 20.8, 4.4, 7, "ffbd78")


def build(m):
    wing(m)
    annex(m)
    ranges(m)
    spire(m)
    porch(m)
