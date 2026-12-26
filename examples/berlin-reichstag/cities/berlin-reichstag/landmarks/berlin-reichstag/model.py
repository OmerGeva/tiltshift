"""Reichstag building, Berlin. Sandstone block with four corner towers and Foster's glass dome.

The 138 by 96 m plan, 24 m roof terrace, 38 by 23.5 m dome with 24 ribs, 47 m total height and
40 m platform are published. Wall levels, towers, portico and roofs are rounded estimates
judged by eye. Metres, with the west front on -Y, so +X points south and +Y east.
"""
from math import cos, pi, sin, sqrt, tau
from art import circle, clear_glass, glass, metal, mirror, pavers, rectangle, washed, window
from lettering import sign

TERRACE, CORNICE = 24, 25.4
DOME_R, DOME_TOP = 19, 47
LX, LY = 65.5, 43.5              # main walls
TX, TY = 57, 35.5                # tower centres
COURTS = [(-46, -22), (22, 46)]  # two courtyards, along X
COURT_Y = (-16, 15.5)

PLACE = dict(name="Reichstag Building", at=[13.376102, 52.518595], angle=-90.4,
             group="attraction", view=[0, 0, 18, 17.2, 60, 118], detail=60, anchor=[0, 0, 49],
             replace=[[-69.8, -53, 69.8, 52.5]],
             lot=dict(ground=[-70.5, -54, 70.5, 53], surface="plaza"))

STONE = washed("cfc4ad")
STONE_LIGHT = washed("dbd1bc")
STONE_DARK = washed("a89c86")
RUSTIC = washed("bfb39b")
WEATHERED = washed("837a69")
STATUE = "5b574e"
ROOF_WHITE = "e4e1d8"
ROOF_GREY = "8f9697"
SKYLIGHT = "8fb0ab"
SOLAR = "46586a"
PANE = glass("4e646e")
LIT = window("6d7a78")
FRAME = metal("a9b1b3")
STEEL = metal("c9ced0")
HALL_GLASS = glass("5b7885")
PAVING = pavers("c9c0ae")
FLAG = ("26262a", "c1272d", "f0b323")


def pane(*key):
    """About a third of the rooms are lit, the same ones at both levels of detail."""
    n = 0
    for k in key:
        n = (n*31+int(round(k))*17+7) % 1009
    return LIT if n % 3 == 0 else PANE


def classic_column(m, x, y, z, r, h, tint=STONE_LIGHT, n=10):
    if not m.detail:
        m.column(x, y, z, r, h, tint, 5, r*.9, cap=False)
        return
    m.box(x, y, z, 2.5*r, 2.5*r, .5*r, tint, bottom=False, top=tint)
    m.lathe(x, y, [(1.2*r, z+.5*r), (r, z+.9*r), (.88*r, z+h-2.2*r), (1.35*r, z+h-.4*r)], tint, n)
    m.box(x, y, z+h-.4*r, 2.5*r, 2.5*r, .4*r, tint, top=False)


def gable(wall, s, z, w, h, tint, out):
    """Small pediment over a window."""
    m = wall.model
    m.tri(wall.pt(s-w/2, z, out), wall.pt(s+w/2, z, out), wall.pt(s, z+h, out), tint)
    m.quad(wall.pt(s-w/2, z, 0), wall.pt(s-w/2, z, out), wall.pt(s, z+h, out), wall.pt(s, z+h, 0), tint)
    m.quad(wall.pt(s, z+h, 0), wall.pt(s, z+h, out), wall.pt(s+w/2, z, out), wall.pt(s+w/2, z, 0), tint)


def facade(m, a, b, bays, arched, seed):
    """One wing between the centre and a tower: rusticated base, giant order, cornice."""
    wall = m.wall(a, b)
    step = wall.length/bays
    wall.box(wall.length/2, 0, wall.length, 1.2, 4.6, RUSTIC, .3, top=STONE)
    wall.box(wall.length/2, 22.4, wall.length, 1.2, .8, STONE, .3)
    wall.box(wall.length/2, 24.3, wall.length, 2.8, 1.1, STONE_LIGHT, .4, top=STONE_DARK)
    wall.box(wall.length/2, 25.4, wall.length, 1.2, 1, STONE_DARK, .1)
    for i in range(bays):
        s = step*(i+.5)
        wall.panel(s, 1.2, 1.8, 2.1, pane(seed, i, 0), .95)
        if arched:
            wall.arch(s, 6.4, 2.9, 6.3, pane(seed, i, 1), .06, 8 if m.detail else 4)
            wall.panel(s, 15.7, 2, 3, pane(seed, i, 2), .06)
        else:
            for k, (z, h) in enumerate(((6.2, 3.2), (11, 2.7), (16, 3))):
                wall.panel(s, z, 1.9, h, pane(seed, i, k+1), .06)
        if m.detail:
            gable(wall, s, 19.3, 3.6, 1.2, STONE_LIGHT, .5)
            wall.box(s, 19, 3.4, .5, .3, STONE_LIGHT, .1)
            wall.box(s, 14.8, 3.6, .5, .3, STONE_LIGHT, .1)
            if arched:
                wall.box(s, 12.5, .7, .5, 1.1, STONE_LIGHT, .1)
                wall.panel(s, 6.4, .14, 6.1, FRAME, .1)
                wall.panel(s, 10, 2.8, .14, FRAME, .1)
            wall.box(s, 23.6, step*.34, .8, .6, STONE, .8)
    for i in range(1, bays):
        x, y = wall.xy(step*i, .75)
        classic_column(m, x, y, 5, .72, 17.4, n=8)
        if m.detail:
            x, y = wall.xy(step*i, .1)
            m.lathe(x, y, [(.7, 26.4), (.4, 27), (.6, 27.6), (.35, 28.4), (.1, 29.1)], STATUE, 6)


def body(m):
    ring = [(-LX, -LY), (LX, -LY), (LX, LY), (-LX, LY)]
    m.prism(ring, 0, TERRACE, STONE, cap=False)
    holes = [rectangle((x0+x1)/2, sum(COURT_Y)/2, x1-x0, COURT_Y[1]-COURT_Y[0])[::-1] for x0, x1 in COURTS]
    m.cap(ring, TERRACE, ROOF_WHITE, holes)
    for x0, x1 in COURTS:
        # Walls of a hole face inward, so the ring runs the other way.
        hole = rectangle((x0+x1)/2, sum(COURT_Y)/2, x1-x0, COURT_Y[1]-COURT_Y[0])[::-1]
        m.sides(hole, 2, hole, TERRACE+.9, STONE_DARK)
        m.cap(hole[::-1], 2, "8d8b80")
        for k, wall in enumerate(m.walls(hole)):
            n = 5
            for z in (5, 10, 15, 19.5) if m.detail else (10, 19.5):
                wall.row(n, z, 2.8, 2.1, lambda i: pane(k, i, z, x0), 1.5)
    # Glazed roofs over the four wings, solar panels on the south side.
    for s in (-1, 1):
        for y in (-33, 34.3):
            glazed(m, s*33.6, y, 27.4, 13.6, 25.6, SKYLIGHT)
        for t in (-1, 1):
            glazed(m, s*56, t*16.6, 12.6, 17.6, 25.6, SOLAR if s > 0 else SKYLIGHT)
        m.box(s*56, 0, TERRACE, 12.6, 14, 1.9, ROOF_GREY, bottom=False)


def glazed(m, x, y, w, d, z, tint):
    m.box(x, y, TERRACE, w, d, z-TERRACE, FRAME, top=tint, bottom=False)
    if m.detail:
        long = max(w, d)
        n = round(long/3.4)
        for i in range(n+1):
            t = -long/2+long*i/n
            m.box(*((x+t, y) if w > d else (x, y+t)), z, *((.16, d) if w > d else (w, .16)), .1, FRAME, bottom=False)


def tower(m, sx, sy, k):
    """Corner tower with paired giant columns, statues and an open upper storey."""
    x, y = sx*TX, sy*TY
    m.box(x, y, 0, 21.4, 21.4, 4.8, RUSTIC, top=STONE, bottom=False)
    m.box(x, y, 4.8, 20, 20, 18, STONE, top=False, bottom=False)
    m.box(x, y, 22.8, 20.6, 20.6, 1.5, STONE, top=False, bottom=False)
    m.box(x, y, 24.3, 22.6, 22.6, 1.3, STONE_LIGHT, top=STONE_DARK)
    m.box(x, y, 25.6, 17.6, 17.6, 4.4, WEATHERED, bottom=False)
    m.box(x, y, 30, 18.4, 18.4, .8, STONE_DARK, bottom=False)
    m.box(x, y, 30.8, 15.2, 15.2, 6, STONE, bottom=False)
    m.box(x, y, 36.8, 15.8, 15.8, 1, STONE, top=False, bottom=False)
    m.box(x, y, 37.8, 17.8, 17.8, .8, STONE_LIGHT, top="55575a")
    m.box(x, y, 38.6, 15.6, 15.6, .9, STONE_DARK, top="55575a", bottom=False)
    m.column(x, y, 39.5, 4.4, .5, STONE_LIGHT, 16 if m.detail else 8)
    m.lathe(x, y, [(3.6, 40), (2.4, 40.8), (0, 41.3)], SKYLIGHT, 12 if m.detail else 8)
    ring = rectangle(x, y, 20, 20)
    upper = rectangle(x, y, 15.2, 15.2)
    for i, (low, high) in enumerate(zip(m.walls(ring), m.walls(upper))):
        for t in range(3):
            high.arch(7.6+3.4*(t-1), 31.6, 1.7, 3.8, pane(k, i, t, 9), .06, 6 if m.detail else 2)
        # Two sides of each tower look outward. The others meet the wings.
        nx, ny = low.sn, -low.cs
        if nx*sx < -.5 or ny*sy < -.5:
            continue
        mid = 10
        low.box(mid, 0, 15.6, 1.8, 4.8, RUSTIC, .6, top=STONE)
        low.panel(mid, 1, 2.8, 2.6, pane(k, i, 0, 5), 1.55)
        low.arch(mid, 14, 5.6, 6.1, STONE_DARK, .05, 10 if m.detail else 4)
        low.arch(mid, 14.2, 4.2, 5, pane(k, i, 1, 5), .1, 10 if m.detail else 4)
        low.panel(mid, 6, 2.6, 5, pane(k, i, 2, 5), .1)
        if m.detail:
            gable(low, mid, 12.1, 5.4, 1.4, STONE_LIGHT, .9)
            low.box(mid, 11.4, 5.2, 1.4, .7, STONE_LIGHT, .2)
            for t in (-1, 1):
                low.box(mid+1.9*t, 5, .5, .9, 6.4, STONE_LIGHT, .3)
                low.panel(mid+.9*t, 14.2, .25, 4.6, STONE_LIGHT, .14)
                high.box(7.6+1.7*t, 30.8, .8, .9, 6, STONE_LIGHT, .1)
            low.box(mid, 19.6, 1.1, .8, 2, STONE_LIGHT, .1)
        for t in (-1, 1):
            px, py = low.xy(mid+6.3*t, 1.1)
            if m.detail:
                m.box(px, py, 4.6, 2.9, 2.9, 1.2, STONE, bottom=False)
                m.box(px, py, 22.8, 2.7, 2.7, 1.6, STONE, top=False, bottom=False)
                m.box(px, py, 25.6, 2, 2, .7, WEATHERED, bottom=False)
            classic_column(m, px, py, 5.8, 1, 17, n=9)
            m.box(px, py, 24.3, 4, 4, 1.35, STONE_LIGHT, top=STONE_DARK, bottom=m.detail)
            statue(m, px, py, 26.3, k*4+i*2+t)
        if m.detail:
            for t in range(5):
                low.box(2+4*t, 23.6, 1, .9, .7, STONE, .7)
    if m.detail:
        for a, b in ((p, q) for p, q in zip(rectangle(x, y, 15.4, 15.4), rectangle(x, y, 15.4, 15.4)[1:]+rectangle(x, y, 15.4, 15.4)[:1])):
            for t in range(4):
                u = (t+.5)/4
                m.column(a[0]+(b[0]-a[0])*u, a[1]+(b[1]-a[1])*u, 39.4, .42, .9, STATUE, 5, .15)


def statue(m, x, y, z, k):
    if not m.detail:
        m.column(x, y, z, .7, 3.2, STATUE, 3, .3, cap=False)
        return
    lean = .25*((k % 3)-1)
    m.lathe(x, y, [(.85, z), (.7, z+.8), (.55, z+1.8), (.65, z+2.5), (.25, z+2.9)], STATUE, 6)
    m.ellipsoid(x, y, z+3.2, .27, .27, .33, STATUE, 5, 4)
    m.beam((x+.5, y, z+2.6), (x+.9, y+lean, z+1.5), .18, STATUE, 4)
    m.beam((x-.5, y, z+2.6), (x-.8, y-lean, z+(3.4 if k % 2 else 1.6)), .18, STATUE, 4)


def west_portico(m):
    """Six columns under the pediment, a tall glass wall behind and two obelisks above."""
    m.box(0, -47.5, 0, 35, 10.6, 5, STONE, top=PAVING, bottom=False)
    # Pylons on both sides, tied by an attic, frame the recessed glass wall.
    for s in (-1, 1):
        m.box(s*14.2, -42.5, 5, 10.8, 5, 24.6, STONE, bottom=False)
        m.box(s*16.8, -42.2, 28.6, 6.4, 6.4, 1.1, STONE_LIGHT, top=STONE_DARK)
        m.box(s*16.8, -42.2, 29.7, 4.6, 4.6, 2, STONE, bottom=False)
        m.box(s*16.8, -42.2, 31.7, 5.4, 5.4, .6, STONE_DARK)
        if m.detail:
            m.box(s*16.8, -42.2, 32.3, 3.2, 3.2, 1.2, WEATHERED, bottom=False)
            m.lathe(s*16.8, -42.2, [(1.5, 33.5), (1.1, 34.2), (1.15, 36.4), (1.7, 37), (1.1, 37.5), (.5, 38.6), (.7, 39), (.1, 40)],
                    STATUE, 8)
            # Carved trees of coats of arms on the side bays.
            for i in range(7):
                m.ellipsoid(s*11.4, -45.05, 7.8+2*i, 1.1, .2, 1, STONE_DARK, 6, 3)
        else:
            m.column(s*16.8, -42.2, 32.3, 1.5, 7.6, STATUE, 5, .4)
        m.box(s*17.1, -49, 5, .9, 6.8, 16.6, STONE, bottom=False)
    front = m.wall((-8.9, -44), (8.9, -44))
    front.panel(8.9, 5, 17.8, 17, HALL_GLASS, 0)
    for i in range(3):
        front.panel(8.9+6*(i-1), 5.3, 4, 16, LIT, .05)
    if m.detail:
        for i in range(10):
            front.box(17.8*i/9, 5, .16, .2, 17, FRAME, .1)
        for z in (8.4, 12, 15.6, 19.2):
            front.box(8.9, z, 17.8, .2, .16, FRAME, .1)
    for i in range(6):
        x = 6.1*(i-2.5)
        m.box(x, -51, 5, 3, 3, 1.6, STONE, bottom=False)
        classic_column(m, x, -51, 6.6, 1.05, 15.4, n=14)
    # Entablature with the inscription, then the pediment.
    m.box(0, -48.3, 22, 34, 8.6, 2.6, STONE)
    m.box(0, -48.3, 24.6, 37, 10.6, 1, STONE_LIGHT, top=STONE_DARK)
    beam = m.wall((-17, -52.6), (17, -52.6))
    beam.panel(17, 22.5, 18.4, 1.7, "8c8272", .04)
    if m.detail:
        sign(beam, "DEM DEUTSCHEN VOLKE", 17, 22.95, .85, "2d2a26", .08, width=16.8, stroke=.12)
    low, peak, face, back = 25.6, 32.4, -52.6, -40
    half = 18.4
    m.tri((-half+1.2, face, low), (half-1.2, face, low), (0, face, peak-.6), STONE)
    for s in (-1, 1):
        a, b = (s*half, low), (0, peak)
        # Raking cornice, its soffit and the roof slope behind it.
        pts = [(a[0], -53.6, a[1]), (b[0], -53.6, b[1]), (b[0], back, b[1]), (a[0], back, a[1])]
        m.quad(*(pts if s > 0 else pts[::-1]), ROOF_GREY)
        drop = 1
        rake = [(a[0], -53.6, a[1]-.05), (b[0], -53.6, b[1]), (b[0], -53.6, b[1]-drop), (a[0]-s*2.6, -53.6, a[1]-.05)]
        m.quad(*(rake[::-1] if s > 0 else rake), STONE_LIGHT)
        under = [(a[0]-s*2.6, -53.6, a[1]), (b[0], -53.6, b[1]-drop), (b[0], face, b[1]-drop), (a[0]-s*2.6, face, a[1])]
        m.quad(*(under[::-1] if s > 0 else under), STONE_DARK)
    if not m.detail:
        m.tri((-9, face-.05, 26.2), (9, face-.05, 26.2), (0, face-.05, 30.2), WEATHERED)
    else:
        # Two standing figures hold the shield. Smaller ones fill the corners.
        m.ellipsoid(0, face-.1, 28.4, 1.5, .3, 1.9, WEATHERED, 8, 5)
        for s in (-1, 1):
            for x, h in ((2.6, 4), (4.6, 3.2), (6.6, 2.5), (8.7, 1.9), (10.8, 1.3), (12.8, .8)):
                m.beam((s*x, face-.1, 25.8), (s*(x-.35), face-.2, 25.8+h), .6, WEATHERED, 5, .4)
                m.ellipsoid(s*(x-.4), face-.2, 25.9+h, .3, .25, .32, WEATHERED, 5, 3)
        m.lathe(0, -52.6, [(1.1, 32.3), (.7, 33), (.9, 33.8), (.4, 34.6), (.1, 35.4)], STATUE, 7)
    # Hall roof between the portico and the dome.
    m.box(0, -31.2, TERRACE, 36.6, 16, 5.6, HALL_GLASS, top=SKYLIGHT, bottom=False)
    if m.detail:
        for i in range(12):
            m.box(-17.6+3.2*i, -31.2, 29.6, .16, 16, .12, FRAME, bottom=False)


def stairs(m):
    """Broad stair with a landing. Ramps for cars fall away on both sides."""
    n = 10 if m.detail else 4
    for i in range(n):
        d = 5.6*(n-i)/n
        m.box(0, -52.8-d/2, 3+2*i/n, 29, d, 2/n, STONE_LIGHT, bottom=False)
    for i in range(n):
        d = 6.4*(n-i)/n
        m.box(0, -67.6-d/2, 3*i/n, 29, d, 3/n, STONE_LIGHT, bottom=False)
    m.box(0, -63, 0, 32, 9.2, 3, STONE, top=PAVING, bottom=False)
    for s in (-1, 1):
        a, b = s*16, s*50
        top = [(a, -67.6, 3), (b, -67.6, .1), (b, -58.4, .1), (a, -58.4, 3)]
        m.quad(*(top if s > 0 else top[::-1]), PAVING)
        for y, turn in ((-67.6, s < 0), (-58.4, s > 0)):
            # Parapets run down beside the ramp.
            for out, flip in ((-.3, False), (.3, True)):
                q = [(a, y+out, 0), (b, y+out, 0), (b, y+out, 1.1), (a, y+out, 4.1)]
                m.quad(*(q if (s > 0) != flip else q[::-1]), STONE)
            q = [(a, y-.3, 4.1), (b, y-.3, 1.1), (b, y+.3, 1.1), (a, y+.3, 4.1)]
            m.quad(*(q if s > 0 else q[::-1]), STONE_LIGHT)
        m.box(s*15.4, -55.5, 0, 2.2, 5.8, 5.2, STONE, bottom=False)
        m.box(s*15.4, -71, 0, 2.2, 6.8, 3.4, STONE, bottom=False)


def east_front(m):
    """Three tall arches between four giant columns, with a plain attic."""
    m.box(0, 38, 0, 29.4, 27, 26, STONE, bottom=False)
    m.box(0, 38, 26, 31.6, 28.6, 1.4, STONE_LIGHT, top=STONE_DARK)
    m.box(0, 37.6, 27.4, 27, 26.4, 5.4, STONE, top=False, bottom=False)
    m.box(0, 37.6, 32.8, 28, 27.4, .9, STONE_LIGHT, top=ROOF_WHITE)
    for i in range(4):
        # Rows of roof lights over the hall.
        m.box(0, 27.6+5.2*i, 33.7, 21, 3.6, .3, FRAME, top=SKYLIGHT, bottom=False)
    wall = m.wall((14.7, 51.5), (-14.7, 51.5))
    for i in range(3):
        s = 14.7+8*(i-1)
        wall.arch(s, .3, 5.6, 16.4, STONE_DARK, .06, 12 if m.detail else 6)
        wall.arch(s, .3, 4.6, 15.4, HALL_GLASS, .12, 12 if m.detail else 6)
        wall.panel(s, .5, 3.6, 5.4, LIT, .16)
        for t in (-1, 0, 1):
            wall.panel(s+1.75*t, 18, 1.4, 5.4, pane(i, t+2, 3), .1)
        if m.detail:
            for z in (4.2, 8, 12):
                wall.box(s, z, 4.6, .1, .2, FRAME, .15)
    for i in range(4):
        x, y = wall.xy(14.7+8*(i-1.5), .7)
        m.box(x, y, 0, 2.9, 2.9, 7.4, RUSTIC, bottom=False)
        classic_column(m, x, y, 7.4, 1.05, 16.6)
        m.box(x, y, 24, 2.8, 2.8, 2, STONE, bottom=False)
        m.box(x, y, 26, 4.2, 4.2, 1.4, STONE_LIGHT, top=STONE_DARK)
        m.box(x, y-1, 27.4, 2.4, 2.4, 5.4, STONE, bottom=False)
    for s in (-1, 1):
        m.box(s*17, 35, TERRACE, 4.8, 14.6, 4, STONE_DARK, top=ROOF_GREY, bottom=False)


def side_front(m, s):
    """North and south centre bays with one arch and a low pediment."""
    x = s*66.4
    m.box(x, 0, 0, 3.4, 19, 4.8, RUSTIC, bottom=False)
    m.box(x-s*.4, 0, 4.8, 2.6, 18, 19.6, STONE, top=False, bottom=False)
    m.box(x, 0, 24.3, 4.4, 20.4, 1.2, STONE_LIGHT, top=STONE_DARK)
    ends = ((s*67.3, -s*9), (s*67.3, s*9))
    wall = m.wall(*ends)
    wall.arch(9, 5.4, 4.4, 8.2, pane(s+3, 1), .06, 10 if m.detail else 5)
    for t in (-1, 0, 1):
        wall.panel(9+1.7*t, 15.4, 1.3, 5.4, pane(s+3, t+4), .06)
    for t in (-7.6, -4.2, 4.2, 7.6):
        wall.box(9+t, 4.8, 1.6, .9, 18, STONE_LIGHT, .1)
        if m.detail:
            wall.box(9+t, 21, 2, 1.3, 1.8, STONE_LIGHT, .1)
    m.tri(wall.pt(3.4, 25.5, .6), wall.pt(14.6, 25.5, .6), wall.pt(9, 29.6, .6), STONE)
    for u, v in ((3, 9), (9, 15)):
        zu, zv = (25.4, 30) if u == 3 else (30, 25.4)
        m.quad(wall.pt(u, zu, 1), wall.pt(v, zv, 1), wall.pt(v, zv, -9), wall.pt(u, zu, -9), ROOF_GREY)
        m.quad(wall.pt(u, zu-.7, 1), wall.pt(v, zv-.7, 1), wall.pt(v, zv, 1), wall.pt(u, zu, 1), STONE_LIGHT)
    for t in (-7.6, 7.6):
        m.box(*wall.xy(9+t, -.8), 25.4, 3, 3, 3.2, STONE_DARK, bottom=False)


def dome(m):
    """Glass half ellipsoid on 24 ribs, with the mirrored cone and spiral ramps inside."""
    base = 23.6
    height = DOME_TOP-base

    def radius(z):
        return DOME_R*sqrt(max(0, 1-((z-base)/height)**2))
    m.lathe(0, 0, [(19.9, TERRACE), (19.9, 24.7), (19.2, 24.9)], STEEL, 40 if m.detail else 20)
    top = 45.8
    rows = [25+(top-25)*(1-(1-i/7)**1.35) for i in range(8)] if m.detail else [25, 33, 40, top]
    n = 40 if m.detail else 20
    m.lathe(0, 0, [(radius(z), z) for z in rows], clear_glass("bcd2d6"), n)
    ribs = 24 if m.detail else 8
    for i in range(ribs):
        a = tau*i/ribs
        for z, w in zip(rows, rows[1:]):
            p, q = radius(z)-.15, radius(w)-.15
            m.beam((p*cos(a), p*sin(a), z), (q*cos(a), q*sin(a), w), .17 if m.detail else .24, STEEL, 3)
    # Seventeen glass rows overlap like shingles, so each one casts a line.
    rings = 17 if m.detail else 5
    for i in range(1, rings):
        z = 25+(top-25)*(1-(1-i/rings)**1.35)
        r = radius(z)
        m.lathe(0, 0, [(r+.05, z-.16), (r+.2, z+.14)], STEEL, n)
    r = radius(top)
    m.lathe(0, 0, [(r, top), (r+.25, top+.25), (r-.5, top+.4), (r-.7, top-.2)], STEEL, n)
    # Cone of 360 mirrors flares up to the platform, 40 m above the ground.
    cone = [(1.4, 23.9), (1.9, 28), (3, 32), (4.9, 36), (7.4, 39.4)]
    m.lathe(0, 0, cone if m.detail else cone[::2], mirror("b9c6c9"), 24 if m.detail else 10)
    m.cap(circle(0, 0, 9, n), 40, "d8d6cd")
    m.lathe(0, 0, [(7.4, 39.4), (9, 39.4), (9, 41)], washed("e8e6dd"), n)
    turns = 28 if m.detail else 10
    for k in range(2):
        def at(i, inset):
            t = i/turns
            z = 24.6+15*t
            a = pi*k+tau*1.5*t*(1 if k else -1)
            r = radius(z)-1-inset
            return r*cos(a), r*sin(a), z
        for i in range(turns):
            a, b, c, d = at(i, 0), at(i+1, 0), at(i+1, 1.8), at(i, 1.8)
            quad = (a, b, c, d) if k else (d, c, b, a)
            m.quad(*quad, washed("eceae2"))
            m.quad(*quad[::-1], washed("eceae2"))


def flags(m):
    for sx, sy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        x, y = sx*TX, sy*TY
        m.beam((x, y, 40.5), (x, y, 50), .12, "e8e8e4", 3)
        for i, tint in enumerate(FLAG):
            z = 49.4-i*.75
            pts = [(x, y, z), (x+1.6, y+.35, z-.1), (x+3.6, y, z-.35)]
            if not m.detail:
                pts = pts[::2]
            for (a, b, c), (d, e, f) in zip(pts, pts[1:]):
                quad = [(a, b, c-.75), (d, e, f-.75), (d, e, f), (a, b, c)]
                m.quad(*quad, tint)
                m.quad(*quad[::-1], tint)


def lights(m):
    for i in range(8):
        a = tau*i/8
        m.light(11*cos(a), 11*sin(a), 31, 9, "fff0cf")
    m.light(0, 0, 41.5, 10, "fff3da")
    for x in (-12.2, -6.1, 0, 6.1, 12.2):
        m.light(x, -47.5, 6, 8, "ffd99a")
    for s in (-1, 1):
        for i in range(5):
            m.light(s*(22+5.4*i), -46.2, 1, 7, "ffd9a0")
            m.light(s*(22+5.4*i), 46.2, 1, 7, "ffd9a0")
        for t in (-22, -17, -12, 12, 17, 22):
            m.light(s*68.6, t, 1, 7, "ffd9a0")
        for t in (-1, 1):
            m.light(s*TX, t*49.4, 1, 9, "ffd9a0")
            m.light(s*70.6, t*TY, 1, 9, "ffd9a0")
            m.light(s*TX, t*TY, 31.5, 12, "ffdca6")
    for x in (-8, 0, 8):
        m.light(x, 50, 3, 7, "ffd99a")


def build(m):
    body(m)
    for k, (sx, sy) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))):
        tower(m, sx, sy, k)
    facade(m, (-47, -LY), (-19.6, -LY), 5, True, 1)
    facade(m, (19.6, -LY), (47, -LY), 5, True, 2)
    facade(m, (47, LY), (15.2, LY), 5, False, 3)
    facade(m, (-15.2, LY), (-47, LY), 5, False, 4)
    for s in (-1, 1):
        facade(m, (s*LX, -s*25.5), (s*LX, -s*9.6), 3, False, 5+s)
        facade(m, (s*LX, s*9.6), (s*LX, s*25.5), 3, False, 8+s)
        side_front(m, s)
    west_portico(m)
    stairs(m)
    east_front(m)
    dome(m)
    flags(m)
    lights(m)
