"""The Science Museum, from its Exhibition Road front to the Wellcome Wing.

Site notes use u (metres east along the museum) and v (metres north). The
street front faces local -Y, so P() turns the pair into model coordinates.
"""
from math import cos, pi, sin
from art import ashlar, brick, glass, metal, shingle, standing_seam, warm


def P(u, v):
    return (v, -(u+9))


# East Block, centre block, then the wider Wellcome Wing.
OUTLINE = [(24.5, -34), (24.5, 32), (5, 32), (5, 28), (-59, 28), (-59, 0),
           (-201, 0), (-201, 14.5), (-263, 14.5), (-263, -29), (-185, -29), (-185, -31), (-110, -31), (-110, -34)]
GROUND = [(25.8, -34.9), (25.8, 32.9), (4.1, 32.9), (4.1, 28.9), (-59.9, 28.9), (-59.9, .8),
          (-200.3, .8), (-200.3, 15.2), (-263.7, 15.2), (-263.7, -29.7),
          (-185.7, -29.7), (-185.7, -31.7), (-110.7, -31.7), (-110.7, -34.9)]

PLACE = dict(name="Science Museum", at=[-0.1746288, 51.4974896], angle=97.4,
             group="attraction", view=[0, 0, 13, 17.75, 56, -52], detail=170,
             replace=[[P(*p) for p in OUTLINE]],
             lot=dict(ground=[P(*p) for p in GROUND], surface="plaza"))

STONE = ashlar("ddd6c6")
TRIM = "ebe5d7"
SHADE = "b9b1a0"
GROOVE = "c4bcab"
SLATE = shingle("7d8378")
LEAD = standing_seam("727a82")
ROOF = "85847f"
PALE = standing_seam("c9ced0")
STEEL = metal("9ba2a7")
FRAME = metal("2c3233")
SPANDREL = metal("3a3f3c")
PANE = glass("3a4a54")
RED = brick("98503f")
ORANGE = brick("b25a3c")
YELLOW = brick("b78d56")
BROWN = brick("7c6250")
COPPER = standing_seam("8fc9a5")
DOME = standing_seam("7dbd9e")
CLAD = standing_seam("8a9198")
WHITE = metal("d9dcdb")
SOLAR = glass("29364f")
BLUE = glass("2a5796")
ROOM = ("9c8260", "8a7458", "ab8c63")


def block(m, u0, u1, v0, v1, z0, z1, tint, top=None, bottom=False):
    x, y = P((u0+u1)/2, (v0+v1)/2)
    m.box(x, y, z0, v1-v0, u1-u0, z1-z0, tint, top=top, bottom=bottom)


def face(m, a, b):
    return m.wall(P(*a), P(*b))


def pane(m, w, s, z, wide, high, key, out=.05, bars=3, rows=(.5,)):
    """One window. The same few rooms are lit at both detail levels."""
    w.panel(s, z, wide, high, PANE, out)
    if key % 11 in (2, 7):
        side = -.25 if key % 2 else .25
        w.panel(s+side*wide, z+.12*high, wide*.42, high*.62, warm(ROOM[key % 3]), out+.04)
    if m.detail:
        for i in range(1, bars):
            w.panel(s+wide*(i/bars-.5), z, .11, high, FRAME, out+.09)
        for r in rows:
            w.panel(s, z+high*r, wide, .13, FRAME, out+.1)


FIRST, BAYS, STEP = 8, 13, 50/13      # end pavilion, then thirteen window bays


def entrance(m, w, s):
    w.box(s, 0, 5.5, 1.5, 7.7, STONE, .2)
    w.box(s, 7.7, 6.3, 1.9, .45, TRIM, .3)
    w.box(s, 8.15, 5.2, 1.3, 1.35, STONE, .2)
    w.panel(s, 8.4, 3.8, .75, TRIM, .92)       # blank sign panel
    w.panel(s, .1, 2.6, 5.1, FRAME, 1.0)
    w.panel(s, .1, 1.9, 2.9, warm("b98f57"), 1.04)
    m.light(*w.xy(s, 2), 3.2, 6, "ffd29a")
    if m.detail:
        w.box(s, 5.2, 3.3, .3, .35, TRIM, 1)
        w.panel(s, .1, .09, 4.9, FRAME, 1.09)
        for i in range(7):
            w.panel(s+(i-3)*.48, 5.6, .06, 1.3, GROOVE, .99)
        for d in (-2.2, 2.2):
            for k in range(6):
                w.panel(s+d, 1.1+k*.9, .9, .07, GROOVE, .99)


def street_front(m):
    # Rusticated ground floor, a giant Ionic order, then the main cornice.
    block(m, 22.9, 24.5, -34, 32, 0, 9.2, STONE, TRIM)
    for v in ((-34, -26), (24, 32)):
        block(m, 22.9, 24.5, *v, 9.2, 19.4, STONE, False)
    block(m, 22.9, 24.6, -34, 32, 19.4, 21.6, TRIM, False, True)
    low = face(m, (24.5, -34), (24.5, 32))
    high = face(m, (22.9, -34), (22.9, 32))
    low.box(33, 0, 66.2, .4, 1, SHADE, .1)
    low.box(33, 7.5, 66.4, .7, .4, TRIM, .2)
    for i in range(BAYS):
        s = FIRST+(i+.5)*STEP
        if i in (2, 10):
            entrance(m, low, s)
        else:
            pane(m, low, s, 1.6, 2.0, 4.5, i*7+3, rows=(.36, .7))
            if m.detail:
                low.box(s, 1.3, 2.4, .3, .25, TRIM, .1)
                low.box(s, 6.1, 2.6, .25, .5, TRIM, .08)
        # Two floors behind the order, split by a dark metal spandrel.
        high.panel(s, 9.2, 3.1, 10.2, FRAME, .04)
        pane(m, high, s, 9.45, 2.8, 3.6, i*5+4, .09, 4, (.68,))
        pane(m, high, s, 14.35, 2.8, 4.75, i*3+9, .09, 4, (.25, .78))
        if m.detail:
            high.box(s, 13.2, 3.1, .3, .95, SPANDREL, .12)
            high.panel(s, 13.4, 2.9, .12, metal("8b4a50"), .3)
    for i in range(BAYS+1):
        s = FIRST+i*STEP
        x, y = low.xy(s, -.78)
        edge = i in (0, BAYS)
        if edge:
            low.box(s, 9.2, .8, 1.3, 10.2, TRIM, -.75)
        elif m.detail:
            m.column(x, y, 9.2, .84, .35, TRIM, 12)
            m.column(x, y, 9.55, .66, 9.1, TRIM, 14, .56, False)
            low.box(s, 18.75, 1.5, 1.15, .65, TRIM, -.78)
            for d in (-.66, .66):
                a, b = low.pt(s+d, 18.72, -.2), low.pt(s+d, 18.72, -1.36)
                m.beam(a, b, .29, TRIM, 6)
        else:
            m.column(x, y, 9.2, .67, 10.2, TRIM, 6, .6, False)
        if m.detail and not edge:
            for k in range(7):
                if not {i-1, i} & {2, 10}:
                    low.panel(s, 1.1+k*.9, 1.7, .07, GROOVE, .06)
    if m.detail:
        for s in (4, 62):
            low.box(s, 10.4, 4.6, .14, 7.9, TRIM, .04)
            low.panel(s, 10.7, 4.0, 7.3, STONE, .15)
            for k in range(7):
                low.panel(s, 1.1+k*.9, 7.8, .07, GROOVE, .05)
        low.box(33, 8.95, 66.2, .35, .25, TRIM, .1)
        low.panel(33, 20.2, 66, .1, SHADE, .16)


def side_returns(m):
    south = face(m, (-5.7, -34), (24.5, -34))
    south.box(15.1, 0, 30.3, .3, 1, SHADE, .1)
    south.box(15.1, 7.5, 30.4, .6, .4, TRIM, .15)
    for i in range(4):
        s = 6.3+i*3.7
        south.panel(s, 9.3, 2.7, 9.9, FRAME, .05)
        pane(m, south, s, 9.5, 2.5, 3.6, i*4+1, .1, 3)
        pane(m, south, s, 14.3, 2.5, 4.7, i*3+4, .1, 3)
        pane(m, south, s, 1.6, 1.8, 4.4, i*5+3, .06, 3)
        if m.detail:
            south.box(s, 13.2, 2.7, .25, .9, SPANDREL, .12)
    for i in range(5):
        south.box(4.45+i*3.7, 9.2, .95, .8, 10.2, TRIM, .2)
    # The corner window has a small stone surround and pediment.
    pane(m, south, 25.6, 10.6, 1.7, 4.7, 5, .06, 3)
    pane(m, south, 25.6, 2.2, 1.6, 3.6, 8, .06, 3)
    if m.detail:
        for d in (-1.25, 1.25):
            south.box(25.6+d, 10, .5, .5, 5.6, TRIM, .15)
        south.box(25.6, 15.6, 3.5, .7, .4, TRIM, .2)
        m.tri(south.pt(23.8, 16, .5), south.pt(27.4, 16, .5), south.pt(25.6, 16.9, .5), TRIM)
        south.box(25.6, 9.5, 3.3, .7, .5, TRIM, .2)
        for k in range(7):
            south.panel(25.6, 1.1+k*.9, 8.6, .06, GROOVE, .045)
    north = face(m, (24.5, 32), (5, 32))
    for z in (10.6, 13.9, 17.2):
        pane(m, north, 7.2, z, 1.1, 1.8, int(z), .06, 2)

    # Rear galleries in red brick, with stone bands around the windows.
    red = face(m, (-59, -33.4), (-5.7, -33.4))
    red.box(26.6, 0, 53, .3, 1.2, SHADE, .1)
    for z in (6.7, 19.7):
        red.box(26.6, z, 53.2, .45, .5, TRIM, .12)
    for i in range(12):
        s = 2.6+i*4.38
        for f, (z, h) in enumerate(((2, 3.9), (8.1, 4.3), (14.1, 4.4))):
            pane(m, red, s, z, 2.7, h, i*7+f*4+1, .06, 3)
            if m.detail:
                red.box(s, z-.25, 3.1, .3, .25, TRIM, .08)
                red.box(s, z+h, 3.1, .22, .3, TRIM, .06)
    back = face(m, (5, 28), (-59, 28))
    for i in range(12):
        s = 3+i*5.2
        for f, z in enumerate((2.2, 8.2, 14.4)):
            pane(m, back, s, z, 2.6, 3.7, i*3+f*7+5, .06, 3)
    west = face(m, (-59, 28), (-59, 0))
    for i in range(5):
        for f, z in enumerate((2.2, 8.2, 14.4)):
            pane(m, west, 3.2+i*5.4, z, 2.6, 3.7, i*5+f*3+1, .06, 3)


def arch(m, u0, u1, v0, v1, z, rise, tint, ends, n):
    """A roof curved across v and running along u."""
    mid, half = (v0+v1)/2, (v1-v0)/2
    pts = [(mid+half*cos(pi*i/n), z+rise*sin(pi*i/n)) for i in range(n+1)]
    for (a, za), (b, zb) in zip(pts, pts[1:]):
        m.quad((*P(u0, a), za), (*P(u1, a), za), (*P(u1, b), zb), (*P(u0, b), zb), tint)
        m.tri((*P(u1, mid), z), (*P(u1, a), za), (*P(u1, b), zb), ends)
        m.tri((*P(u0, mid), z), (*P(u0, b), zb), (*P(u0, a), za), ends)
    return pts


def east_roof(m):
    # Cornice all round the stone block, plainer round the brick one.
    block(m, -5.7, 25.4, -34.9, 32.6, 21.6, 22.3, TRIM, bottom=True)
    block(m, -59.4, -5.7, -33.9, 28.4, 21.6, 22.3, TRIM, bottom=True)
    block(m, 24, 24.6, -34.1, 32.1, 22.3, 23.7, TRIM)
    for v in (-34.1, 31.6):
        block(m, 4 if v > 0 else -5.7, 24, v, v+.5, 22.3, 23.7, TRIM)
    top = face(m, (24.6, -34), (24.6, 32))
    if m.detail:
        for i in range(66):
            top.box(.5+i, 21.15, .36, .6, .42, TRIM, .3)
        for i in range(BAYS):
            s = FIRST+(i+.5)*STEP
            top.panel(s, 22.65, 2.5, .72, SHADE, .04)
            for k in range(7):
                top.panel(s+(k-3)*.36, 22.65, .17, .72, TRIM, .09)
        south = face(m, (-5.7, -34), (24.5, -34))
        for i in range(30):
            south.box(.6+i, 21.15, .36, .6, .42, TRIM, .3)
    # Slate slopes around a flat lead roof.
    base = [(23.2, -33.2), (23.2, 31.2), (5.4, 31.2), (5.4, 27.4), (-58.4, 27.4), (-58.4, -33.2)]
    crown = [(20.4, -30.4), (20.4, 28.4), (2.6, 28.4), (2.6, 24.6), (-55.6, 24.6), (-55.6, -30.4)]
    m.prism([P(*p) for p in base], 22.3, 26.4, SLATE, LEAD, [P(*p) for p in crown])
    if m.detail:
        m.edge([P(*p) for p in crown], 26.45, .14, STEEL, 4)
        for i in range(9):       # rooflights in the south slope
            u = -53+i*5.6
            a, b = -32.45, -31.15
            m.quad((*P(u, a), 23.55), (*P(u+3.6, a), 23.55),
                   (*P(u+3.6, b), 25.45), (*P(u, b), 25.45), glass("8fa7b0"))
    # Long plant and gallery roof on the north side.
    block(m, -44, 3, 2.5, 22.5, 26.4, 28.2, FRAME, False)
    block(m, -45, 4, 1.5, 23.5, 28.2, 30.4, PALE, ROOF, True)
    # Low curved roof with solar panels on the south side.
    block(m, -42, 4, -20.5, -3, 26.4, 27.3, WHITE, False)
    n = 8
    pts = arch(m, -42, 4, -20.5, -3, 27.3, 1.7, PALE, WHITE, n)
    for u0, u1 in ((-38, -20), (-17.5, -8.5), (-5, 1)):
        for (a, za), (b, zb) in list(zip(pts, pts[1:]))[4:7]:
            m.quad((*P(u0, a), za+.1), (*P(u1, a), za+.1),
                   (*P(u1, b), zb+.1), (*P(u0, b), zb+.1), SOLAR)
    # Gabled rooflight at the west end and a small pyramid at the south corner.
    for a, b in ((-49.4, -52.2), (-55, -52.2)):
        ends = ((-14, 12) if a > b else (12, -14))
        m.quad((*P(a, ends[0]), 26.5), (*P(a, ends[1]), 26.5),
               (*P(b, ends[1]), 28.9), (*P(b, ends[0]), 28.9), glass("a9bcc2"))
    for v, sign in ((-14, 1), (12, -1)):
        e = [(*P(-55, v), 26.5), (*P(-49.4, v), 26.5), (*P(-52.2, v), 28.9)]
        m.tri(*(e if sign > 0 else e[::-1]), WHITE)
    m.prism([P(*p) for p in ((12, -28), (18, -28), (18, -22), (12, -22))], 26.4, 28.2,
            glass("c1ccce"), roof=[P(15+a, -25+b) for a, b in ((-.1, -.1), (.1, -.1), (.1, .1), (-.1, .1))])
    # Stair tower with its dark cap and green lantern.
    x, y = P(-46, 21)
    m.box(x, y, 26.4, 7, 7, 5, YELLOW, top=TRIM, bottom=False)
    m.prism([(x+a, y+b) for a, b in ((-3, -3), (3, -3), (3, 3), (-3, 3))], 31.4, 34.6, SLATE,
            roof=[(x+a, y+b) for a, b in ((-1.1, -1.1), (1.1, -1.1), (1.1, 1.1), (-1.1, 1.1))])
    m.column(x, y, 34.6, .8, 1, DOME, 8, cap=False)
    m.dome(x, y, 35.6, 1.1, 1, DOME, 8, 3)
    # Brick plant tower and its handrail beside the north pavilion.
    block(m, 5.5, 12.5, 24, 30, 24, 29.6, BROWN, ROOF)
    rail = [P(*p) for p in ((5.7, 24.2), (12.3, 24.2), (12.3, 29.8), (5.7, 29.8))]
    for z in ((30.2, 30.8) if m.detail else (30.8,)):
        for a, b in zip(rail, rail[1:]+rail[:1]):
            m.wire((*a, z), (*b, z), .05, FRAME)
    for a in rail:
        m.wire((*a, 29.6), (*a, 30.8), .05, FRAME)
    # Front flagpole with a plain flag.
    x, y = P(23.6, -1)
    m.beam((x, y, 22.3), (x, y, 35.2), .12, WHITE, 5, .07)
    for sgn in (1, -1):
        q = [(x, y, 33.4), (x+2.7, y+.3, 33.2), (x+2.7, y+.3, 34.7), (x, y, 34.9)]
        m.quad(*q[::sgn], "8d4b52")
    if m.detail:
        for i, (u, v) in enumerate(((9, 8), (-52, 18), (-30, -26), (-14, -26))):
            block(m, u, u+2.6, v, v+3.2, 26.4, 27.6+(i % 3)*.3, STEEL)


def centre(m):
    # Brick gallery beside the East Block.
    block(m, -90, -59, -33.6, 0, 0, 20.4, ORANGE, False)
    block(m, -90, -59, -33.9, .2, 20.4, 22.6, STEEL, ROOF, True)
    s = face(m, (-90, -33.6), (-59, -33.6))
    s.box(15.5, 7.4, 31, .4, .5, TRIM, .1)
    s.panel(15.5, 0, 31, 7.4, RED, .04)
    for i in range(8):
        pane(m, s, 2.1+i*3.85, 2.1, 2.3, 4.2, i*5+2, .09, 3)
    block(m, -88, -62, -21, -13, 22.6, 25, WHITE, PALE)
    if m.detail:
        for i in range(5):
            block(m, -87+i*5, -84+i*5, -28, -25, 22.6, 23.9, STEEL)
            block(m, -87+i*5, -83.6+i*5, -9, -4.5, 22.6, 23.6, PALE)
        for z in (11.7, 16):
            s.panel(15.5, z, 31, .08, RED, .04)
    n = face(m, (-59, 0), (-90, 0))
    for i in range(7):
        for f, z in enumerate((2.4, 8.4, 14.4)):
            pane(m, n, 2.4+i*4.35, z, 2.8, 3, i*4+f*5, .06, 3)

    # Yellow brick stair and lift tower.
    block(m, -110, -90, -34, 0, 0, 26.6, YELLOW, ROOF)
    t = face(m, (-110, -34), (-90, -34))
    for i, s0 in enumerate((4, 13.6)):
        t.panel(s0, 3, 1.9, 21.6, SPANDREL, .05)
        for f in range(6):
            pane(m, t, s0, 3.4+f*3.6, 1.7, 2.1, i*5+f*4+2, .1, 2, ())
    x, y = P(-94, -8)
    m.column(x, y, 26.6, 2.6, .9, TRIM, 12)
    m.dome(x, y, 27.5, 2.5, 2.4, DOME, 14 if m.detail else 10, 5 if m.detail else 3)
    block(m, -107, -99, -25, -14, 26.6, 29, STEEL, PALE)

    # Long flight gallery under a green barrel roof.
    block(m, -185, -110, -30.5, 0, 0, 22.6, "aaa59a", ROOF)
    block(m, -185, -110, -31.1, .4, 22.2, 23.2, TRIM, bottom=True)
    arch(m, -184, -111, -30.6, -.2, 23.2, 7.6, COPPER, PANE, 14 if m.detail else 10)
    for a, b, k in (((-185, -30.5), (-110, -30.5), 1), ((-110, 0), (-185, 0), 6)):
        w = face(m, a, b)
        for i in range(15):
            s = 2.5+i*5
            if m.detail:
                for f, z in enumerate((2.2, 8.6, 15)):
                    pane(m, w, s, z, 3.7, 4.6, i*7+f*5+k, .06, 4)
            else:
                w.panel(s, 2.2, 3.7, 17.4, PANE, .06)
                for f, z in enumerate((2.2, 8.6, 15)):
                    key = i*7+f*5+k
                    if key % 11 in (2, 7):
                        side = -.25 if key % 2 else .25
                        w.panel(s+side*3.7, z+.55, 1.55, 2.85, warm(ROOM[key % 3]), .1)
        if m.detail:
            for i in range(16):
                w.box(min(74.6, max(.4, i*5)), 0, .8, .8, 22.2, TRIM, .15)
            for z in (7, 13.4):
                w.panel(37.5, z, 75, 1.4, "aaa59a", .2)
    if m.detail:
        pts = [(-15.4+15.3*cos(pi*i/14), 23.2+7.68*sin(pi*i/14)) for i in range(15)]
        for k in range(13):
            u = -183.8+k*6.05
            for (a, za), (b, zb) in zip(pts, pts[1:]):
                m.wire((*P(u, a), za), (*P(u, b), zb), .07, DOME)
        for i in range(1, 8):
            v = -30.6+i*3.8
            h = 7.6*(1-((v+15.4)/15.2)**2)**.5
            x, y = P(-110.9, v)
            m.box(x, y, 23.2, .16, .16, max(.3, h-.1), TRIM, bottom=False)
    block(m, -201, -185, -29, 0, 0, 19, STEEL, ROOF)


def wellcome(m):
    """A plain metal-clad hall with a blue glass wall at the far end."""
    block(m, -263, -201, -29, 14.5, 0, 30.4, CLAD, ROOF)
    block(m, -236, -203, -27, 8, 30.4, 32, WHITE, PALE)
    w = face(m, (-263, 14.5), (-263, -29))
    w.panel(21.75, 1.2, 40.5, 28, BLUE, .06)
    south, north = face(m, (-263, -29), (-201, -29)), face(m, (-201, 14.5), (-263, 14.5))
    east = face(m, (-201, -29), (-201, 14.5))
    for u in (-259, -248):
        block(m, u, u+8, -23, -9, 30.4, 32, STEEL, ROOF)
        block(m, u, u+8, -4, 9, 30.4, 31.7, WHITE, PALE)
    if m.detail:
        for z in range(4, 29, 4):
            w.box(21.75, z, 40.6, .3, .14, STEEL, .2)
        for i in range(1, 12):
            w.panel(1.5+i*3.4, 1.2, .12, 28, FRAME, .1)
        for f in (south, north):
            for i in range(1, 11):
                f.panel(i*5.64, .4, .12, 29.4, STEEL, .045)
            for z in (7.6, 15.2, 22.8):
                f.panel(31, z, 61.6, .16, STEEL, .06)
        for i in range(1, 8):
            east.panel(i*5.4, 19.2, .12, 11, STEEL, .045)
        for u in (-257, -246):
            for v in (-20, -14):
                m.column(*P(u+2, v), 32, 1.1, .35, FRAME, 10)
    block(m, -263.1, -200.9, -29.1, -28.7, 30.4, 31, STEEL)
    block(m, -263.1, -200.9, 14.1, 14.6, 30.4, 31, STEEL)


def build(m):
    block(m, -5.7, 22.9, -34, 32, 0, 21.6, STONE, False)
    block(m, -59, -5.7, -33.4, 28, 0, 21.6, RED, False)
    street_front(m)
    side_returns(m)
    east_roof(m)
    centre(m)
    wellcome(m)
