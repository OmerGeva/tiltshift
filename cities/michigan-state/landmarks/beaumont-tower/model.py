"""Beaumont Tower · Michigan State University, East Lansing.

Local origin is the centre of the shaft. The door faces north, the stair
turret stands on the west side and the tall finial on the northeast corner.
"""
from math import acos, cos, pi, sin, tau
from art import brass, brick, circle, glass, lit_stone, metal, rectangle, window
from details import roundel

# The renderer's detail test measures from sea level and this ground is at 259 m,
# so the threshold is lower than usual to load the full tower at close range.
PLACE = dict(name="Beaumont Tower", at=[-84.48228583, 42.73194711], angle=0,
             group="attraction", view=[0, 0, 15, 20.1, 58, 148],
             anchor=[0, 0, 32.5], detail=18, replace=[])

BRICK = brick("a9634a")
STONE = "d8cbb0"
TRIM = "e6dbc3"
CROWN = lit_stone("e2d6bd")
DARK = glass("26323a")
LOUVRE = "3f7262"
SHADE = "1f2f2d"
GOLD = brass("e2b550")
WOOD = "7b3f28"

# Lidar levels above local grade.
SETOFF, SHOULDER, ROOF = 19.5, 24.2, 26.0
CORE = 3.12       # recessed wall plane between the corner piers
INNER = 1.68      # inner edge of a corner pier


def lancet(s, z, w, h, n=5):
    """Pointed-arch outline, counterclockwise from the lower left."""
    r = w*.95
    rise = (r*r-(r-w/2)**2)**.5
    end = acos((r-w/2)/r)
    spring = z+h-rise
    right = [(s+w/2-r+r*cos(end*i/n), spring+r*sin(end*i/n)) for i in range(n+1)]
    left = [(2*s-x, y) for x, y in right[-2::-1]]
    return [(s-w/2, z), (s+w/2, z)]+right+left


def pointed(wall, s, z, w, h, tint, out, n=5):
    ring = lancet(s, z, w, h, n)
    points = [wall.pt(x, y, out) for x, y in ring]
    middle = wall.pt(s, z+h*.5, out)
    for a, b in zip(points, points[1:]+points[:1]):
        if a != b:
            wall.model.tri(middle, a, b, tint)


def hood(wall, s, z, w, h, r, tint, out, n=5):
    """Projecting moulding over the head of an opening."""
    ring = lancet(s, z, w, h, n)[2:]
    wall.model.rail([wall.pt(x, y, out) for x, y in ring], r, tint, 4)


def pier(m, sx, sy, r, z, top, tint, upper=None, notch=.34, cap=False):
    """Corner pier with a re-entrant outer angle. An upper radius slopes it."""
    def ring(q):
        k = q-notch
        p = [(INNER, INNER), (q, INNER), (q, k), (k, k), (k, q), (INNER, q)]
        p = [(sx*x, sy*y) for x, y in p]
        return p if sx*sy > 0 else p[::-1]
    m.prism(ring(r), z, top, tint, cap=cap, roof=ring(upper or r))


def slit(m, w, s, z, width, h, tint=DARK):
    """Narrow window in a toothed limestone surround."""
    pointed(w, s, z-.24, width+.5, h+.55, TRIM, .05, 4)
    if m.detail:
        for i in range(3):
            w.panel(s, z+.05+i*h*.31, width+.86, h*.15, TRIM, .045)
    pointed(w, s, z, width, h, tint, .09, 4)


def shaft(m):
    m.box(0, 0, -1.5, 2*CORE, 2*CORE, 7.9, STONE, top=False, bottom=False)
    m.box(0, 0, 6.4, 2*CORE, 2*CORE, SETOFF-6.4, BRICK, top=False, bottom=False)
    m.box(0, 0, SETOFF, 2*CORE, 2*CORE, ROOF-SETOFF, STONE, top="aaa596", bottom=False)
    for sx in (-1, 1):
        for sy in (-1, 1):
            def p(*a, **k):
                pier(m, sx, sy, *a, **k)
            p(4.0, -1.5, .95, STONE)
            p(4.0, .95, 1.2, TRIM, 3.83)
            p(3.83, 1.2, 7.7, STONE)
            p(3.83, 7.7, 8.7, TRIM, 3.62)
            p(3.62, 8.7, 9.15, STONE)
            p(3.62, 9.15, 18.35, BRICK)
            p(3.62, 18.35, 19.05, STONE)
            p(3.62, 19.05, SETOFF, TRIM, 3.42)
            p(3.42, SETOFF, 23.1, BRICK)
            p(3.42, 23.1, 23.8, STONE)
            p(3.42, 23.8, SHOULDER, TRIM, 3.25)
            p(3.25, SHOULDER, 25.6, BRICK)
            p(3.25, 25.6, 26.3, CROWN, cap=CROWN)
            crown(m, sx, sy)


def crown(m, sx, sy):
    """Three clustered stone turrets and the one tall northeast finial."""
    n = 8
    x, y = sx*2.5, sy*2.5
    tall = sx > 0 and sy > 0
    m.column(x, y, 26.3, .79, 2.3, CROWN, n, cap=False, phase=pi/8)
    if m.detail:
        for i in range(n):
            a = tau*i/n+pi/8
            m.beam((x+.77*cos(a), y+.77*sin(a), 26.3),
                   (x+.77*cos(a), y+.77*sin(a), 28.5 if not tall else 28.95), .1, TRIM, 4)
    if tall:
        m.lathe(x, y, [(.79, 28.6), (.76, 29.0), (.55, 29.55), (.5, 30.55),
                       (.58, 30.62), (.5, 30.95), (.29, 31.45), (0, 31.77)], CROWN, n)
        if m.detail:
            for i in range(4):
                a = tau*i/4+pi/4
                m.column(x+.58*cos(a), y+.58*sin(a), 29.0, .13, 1.05, TRIM, 4, 0)
    else:
        m.lathe(x, y, [(.79, 28.6), (.84, 28.66), (.8, 28.78), (0, 28.95)], CROWN, n)


def belfry(m, w):
    c = w.length/2
    # Sill at the set-off, paired louvres and the pier between them.
    w.box(c, 19.32, 3.36, .34, .24, TRIM, .08)
    for i in (-1, 1):
        s = c+i*.82
        pointed(w, s, 19.6, 1.34, 5.25, TRIM, .04)
        pointed(w, s, 19.6, .92, 4.85, SHADE if m.detail else "2c4b43", .08)
        if m.detail:
            hood(w, s, 19.6, 1.4, 5.3, .075, TRIM, .09)
            for k in range(11):
                z = 19.72+k*.36
                m.quad(w.pt(s-.44, z, .19), w.pt(s+.44, z, .19),
                       w.pt(s+.44, z+.2, .1), w.pt(s-.44, z+.2, .1), LOUVRE)
            # Blank shield panels below the parapet, with no carving.
            for d in (-.4, .4):
                w.panel(s+d, 25.12, .5, .6, TRIM, .07)
    w.box(c, 18.75, .26, .36, 9.4, TRIM, .1)
    m.column(*w.xy(c, .1), 28.15, .18, .55, TRIM, 4, 0, phase=w.angle+pi/4)


def parapet(m, w):
    c, width = w.length/2, 3.3
    if m.detail:
        w.box(c, 25.95, width, .3, .62, CROWN, -.02)
        w.box(c, 27.32, width, .34, .3, CROWN, -.02)
        for i in range(13):
            w.box(c-width/2+width*i/12, 26.57, .1, .22, .75, CROWN, -.02)
    else:
        w.box(c, 25.95, width, .3, 1.67, CROWN, -.02)
    for d in (-.82, .82):
        w.box(c+d, 24.95, .2, .34, 2.95, TRIM, .1)
        m.column(*w.xy(c+d, .1), 27.9, .16, .48, TRIM, 4, 0, phase=w.angle+pi/4)


def clock(m, w):
    """Open gilded dial standing in front of two small windows."""
    c = w.length/2
    w.box(c, 15.65, 3.36, .36, .22, TRIM, .08)
    for i in (-1, 1):
        w.panel(c+i*1.62, 15.8, .2, 3.6, TRIM, .05)
        pointed(w, c+i*.86, 15.95, .5, 1.55, DARK, .05, 3)
    w.box(c, 15.9, .2, .3, 2.9, TRIM, .1)
    if m.detail:
        w.clock(c, 17.45, .98, .4, metal("34332c"), GOLD, 10, 9)
        w.panel(c, 16.05, .3, .5, TRIM, .3)
    else:
        roundel(w, c, 17.45, .92, metal("5a4c2d"), GOLD, .4, .13, 12)


def base(m, w, side):
    c = w.length/2
    # Limestone climbs in steps toward the corner piers.
    for i in (-1, 1):
        for j, (d, h) in enumerate(((1.0, .45), (1.28, .95), (1.5, 1.55))):
            if m.detail or j == 1:
                width = 2*(INNER-d)
                w.panel(c+i*(INNER-width/2), 6.4, width, h, STONE, .02+.006*(2-j))
    w.box(c, 5.15, 3.36, .3, .22, TRIM, .06)
    if side == 2:
        # Deep pointed portal and paired timber doors on the north.
        pointed(w, c, -.4, 2.75, 5.0, TRIM, .06, 6)
        pointed(w, c, -.4, 2.25, 4.7, "b7aa91", .1, 6)
        pointed(w, c, 0, 1.86, 4.05, DARK, .14, 6)
        hood(w, c, -.4, 2.8, 5.05, .1, TRIM, .12, 6)
        w.panel(c, 0, 1.86, 2.62, WOOD, .18)
        if m.detail:
            hood(w, c, -.4, 2.28, 4.72, .07, TRIM, .14, 6)
            w.panel(c, 2.62, 1.86, .15, STONE, .2)
            w.panel(c, 0, .045, 2.6, "3b2119", .205)
            for d in (-.68, -.46, -.24, .24, .46, .68):
                w.panel(c+d, .08, .025, 2.45, "532b1d", .2)
            for d in (-.46, .46):
                w.panel(c+d, 1.5, .22, .42, DARK, .21)
                w.panel(c+d*1.0, 2.7, .05, .85, TRIM, .2)
            for d in (-.13, .13):
                w.panel(c+d, 1.12, .05, .26, GOLD, .22)
        w.box(c, -1.5, 3.0, .75, 1.54, TRIM, .45)
    elif side != 3:
        # Two-light traceried window, repeated on the south and east.
        pointed(w, c, 1.6, 1.85, 2.75, TRIM, .04, 6)
        pointed(w, c, 1.8, 1.42, 2.3, DARK, .08, 6)
        if m.detail:
            hood(w, c, 1.6, 1.95, 2.83, .085, TRIM, .1, 6)
            w.panel(c, 1.8, .1, 1.5, TRIM, .12)
            for i in (-1, 1):
                hood(w, c+i*.36, 1.8, .66, 1.72, .045, TRIM, .11, 4)
            m.rail([w.pt(c+.2*cos(tau*i/8), 3.62+.2*sin(tau*i/8), .12) for i in range(8)],
                   .04, TRIM, 4, True)
            w.box(c, 1.42, 2.0, .24, .18, TRIM, .06)
    if m.detail:
        w.box(c, .95, 3.36, .24, .2, TRIM, .04)


def turret(m):
    """Low polygonal stair turret against the western wall."""
    x, y, r = -4.0, 1.7, 1.78
    def ring(q):
        return circle(x, y, q, 8, pi/8)
    m.prism(ring(r+.14), -1.5, .95, STONE, cap=TRIM)
    m.prism(ring(r), .95, 4.9, STONE, cap=False)
    m.prism(ring(r), 4.9, 11.35, BRICK, cap=False)
    m.prism(ring(r+.07), 11.35, 11.6, TRIM)
    m.prism(ring(r), 11.6, 12.95, BRICK, cap=False)
    m.prism(ring(r+.07), 12.95, 13.15, TRIM, cap=False)
    # Coping surrounds the roof measured about 0.6 m lower.
    m.cap(ring(r+.07), 13.15, TRIM, holes=[ring(r-.25)[::-1]])
    inner = ring(r-.25)[::-1]
    m.prism(inner, 12.52, 13.15, STONE, cap=False)
    m.cap(ring(r-.25), 12.52, "aaa596")
    walls = m.walls(ring(r))
    for i, w in enumerate(walls):
        c = w.length/2
        if i in (2, 3, 5):        # facets clear of the corner piers
            z = {2: 7.4, 3: 6.2, 5: 5.6}[i]
            slit(m, w, c, z, .3, 1.25, window("d7a65f") if i == 2 else DARK)
        if i in (2, 4) and m.detail:
            slit(m, w, c, 2.2, .36, 1.35)


def build(m):
    shaft(m)
    # Walls run south, east, north, west.
    for side, w in enumerate(m.walls(rectangle(0, 0, 2*CORE, 2*CORE))):
        c = w.length/2
        base(m, w, side)
        if side != 2:             # the north wall above the door is plain brick
            slit(m, w, c, 7.35, .48, 1.55)
            slit(m, w, c, 11.65, .48, 2.05, window("d9ab68") if side == 0 else DARK)
        clock(m, w)
        belfry(m, w)
        parapet(m, w)
    if m.detail:
        # Scattered limestone blocks bonded into the brick piers.
        for side, w in enumerate(m.walls(rectangle(0, 0, 7.24, 7.24))):
            for s, z in ((.98, 9.15), (6.3, 9.15), (.72, 11.1), (6.52, 12.9), (6.3, 17.9), (.98, 17.9)):
                w.panel(s, z, .85 if z in (9.15, 17.9) else .62, .48, STONE, .02)
        for w in m.walls(rectangle(0, 0, 6.84, 6.84)):
            for s, z in ((.8, 21.1), (6.0, 22.65), (.8, 22.65), (6.04, 21.7)):
                w.panel(s, z, .55, .45, STONE, .02)
    turret(m)
    # Low, warm pools echo the ground floodlighting of the limestone.
    for x, y in ((0, 6.2), (0, -6.2), (6.2, 0)):
        m.light(x, y, .3, 6, "ffbf84")
