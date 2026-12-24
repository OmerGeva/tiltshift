"""Memorial Hall, University of Kentucky. Brick hall, white portico and spire.

+X runs from the portico (northwest) to the rear stage (southeast). The origin
is the tower centre and z=0 is 294.0 m in the USGS survey. Roof planes, eaves,
ridges and tower stages follow the lidar. Openings, mouldings and the spike
above the highest return are drawn by eye.
"""
from math import pi, sin, cos, tau
from art import (rectangle, circle, brick, ashlar, shingle, metal, glass, warm,
                 washed)
from details import sash, pediment, roundel

PLACE = dict(name="Memorial Hall", at=[-84.5065658, 38.0369924], angle=-48.85,
             group="civic", view=[9, 0, 14, 19.25, 60, 98], detail=80,
             anchor=[0, 0, 39.6], replace=[])

BRICK = brick("a2604e")
SHADE = "7f4236"
STONE = ashlar("d8cfbf")
WHITE = washed("f7f2e6")
TRIM = "f3eee2"
EAVE = "d5cec0"
SLATE = shingle("78818a")
COPPER = metal("6f8f86")
LOUVER = "6d7274"
DARK = glass("3f4d59")
ROOM = warm("5b5a50")
STEP = "bdb1a2"
SLOPE = .395
BASE = -2.9


def gable(m, x0, x1, half, eave, ridge, valley=0):
    """Two slate planes. `valley` pulls the ridge back into another roof."""
    for s in (-1, 1):
        a, b = (x0, s*half, eave), (x1, s*half, eave)
        c, d = (x1, 0, ridge), (x0-valley, 0, ridge)
        m.quad(*((a, b, c, d) if s < 0 else (b, a, d, c)), SLATE)


def cornice(m, x0, x1, half, eave):
    """Stepped white eaves. The top stays just under the slates."""
    x, w = (x0+x1)/2, x1-x0
    m.box(x, 0, eave-.27, w, half*2, .24, TRIM)
    m.box(x, 0, eave-.62, w-.5, half*2-.5, .35, EAVE, top=False)


def rake(m, x, half, eave, ridge, r=.17):
    m.rail([(x, -half, eave-.1), (x, 0, ridge-.1), (x, half, eave-.1)], r, TRIM, 4)


def door(m, w, s, z, width, h, out=.08):
    w.panel(s, z, width+.5, h+.3, TRIM, out)
    w.panel(s, z, width, h, "e6dfd0", out+.05)
    pediment(w, s, z+h+.28, width+.9, .55, WHITE, TRIM, .3)
    if m.detail:
        w.panel(s, z, .05, h, "9a9385", out+.08)
        for i in (-1, 1):
            for j in range(3):
                w.panel(s+i*width*.25, z+.2+j*h*.32, width*.3, h*.24, "cbc3b3", out+.08)


def corinthian(m, x, y, z, top):
    n = 14 if m.detail else 7
    h = top-z
    m.column(x, y, z+.22, .43, h-1.15, WHITE, n, .36, cap=False)
    m.column(x, y, top-.93, .37, .7, WHITE, n, .57, cap=False)
    m.box(x, y, top-.23, 1.12, 1.12, .23, TRIM, top=False)
    m.box(x, y, z, 1.08, 1.08, .22, TRIM, bottom=False)
    if m.detail:
        m.column(x, y, z+.22, .53, .2, TRIM, n, .46)
        m.column(x, y, top-.98, .41, .09, TRIM, n)
        for i in range(8):
            a = tau*(i+.5)/8
            for r, u, v in ((.40, .55, -.62), (.47, .64, -.33)):
                a += pi/8
                m.beam((x+r*cos(a), y+r*sin(a), top+v-.24),
                       (x+u*cos(a), y+u*sin(a), top+v), .07, EAVE, 3, .05)


def hall(m):
    body = rectangle(18.6, 0, 32.7, 19.2)
    m.prism(body, BASE, 9.2, BRICK, cap=False)
    x0, x1, half, eave, ridge = 1.75, 35.45, 10.1, 9.64, 13.63
    apex = 25.4
    cornice(m, x0, x1, half, eave)
    m.quad((x0, -half, eave), (x1, -half, eave), (apex, 0, ridge), (x0, 0, ridge), SLATE)
    m.quad((x1, half, eave), (x0, half, eave), (x0, 0, ridge), (apex, 0, ridge), SLATE)
    m.tri((x1, -half, eave), (x1, half, eave), (apex, 0, ridge), SLATE)
    m.tri((2.2, half-.2, eave), (2.2, -half+.2, eave), (2.2, 0, ridge-.1), BRICK)
    rake(m, x0+.12, half-.1, eave, ridge)
    walls = m.walls(body)
    for side in (0, 2):
        w = walls[side]
        def at(x):
            return x-2.25 if side == 0 else 34.95-x
        for i in range(5):
            fill = ROOM if (side, i) in ((0, 1), (0, 2), (2, 3)) else DARK
            sash(w, at(9.3+i*4.55), 3.2, 1.6, 4.9, fill, TRIM)
            if not m.detail:
                w.arch(at(9.3+i*4.55), 3.0, 1.95, 5.3, TRIM, .05, 6)
        door(m, w, at(4.9), .35, 1.5, 2.7)
        door(m, w, at(32.1), .35, 1.5, 2.7)
        w.box(w.length/2, .95, w.length+.1, .16, .24, STONE)
        if m.detail:
            for x in (4.9, 32.1):
                w.box(at(x), -.6, 2.6, 1.3, .92, STEP, .62)
            for i in range(65):
                w.box((i+.5)*w.length/65, 8.82, .2, .26, .2, TRIM, .1)
    # Rounded copper-hooded vents, three on each long slope.
    for x in (10.5, 18.9, 27.0):
        for s in (-1, 1):
            z = ridge-SLOPE*7.95
            ring = [(x-.62*cos(pi*i/6), z+.1+.62*sin(pi*i/6)) for i in range(7)]
            back = [(a, s*(ridge-b)/SLOPE, b) for a, b in ring]
            front = [(a, s*7.95, b) for a, b in ring]
            for i in range(6):
                q = (front[i], front[i+1], back[i+1], back[i])
                m.quad(*(q if s < 0 else q[::-1]), metal("5d666b"))
                t = ((x, s*7.95, z), front[i+1], front[i])
                m.tri(*(t if s < 0 else t[::-1]), "4c5154")


def rear(m):
    """Stage house with two low wings, facing the outdoor theatre."""
    x0, x1, half, eave, ridge = 35.1, 41.15, 6.75, 9.76, 12.35
    body = rectangle(37.6, 0, 6.2, 12.6)
    m.prism(body, BASE, 9.3, BRICK, cap=False)
    m.box((x0+x1)/2, 0, eave-.27, x1-x0, half*2, .24, TRIM)
    m.box((x0+x1)/2, 0, eave-.62, x1-x0-.4, half*2-.4, .35, EAVE, top=False)
    gable(m, x0, x1, half, eave, ridge, 6.45)
    m.tri((40.72, -half+.2, eave), (40.72, half-.2, eave), (40.72, 0, ridge-.1), BRICK)
    rake(m, 41.0, half-.05, eave, ridge, .16)
    w = m.wall((40.7, -6.3), (40.7, 6.3))
    c = w.length/2
    # Palladian window over a shallow balcony.
    w.panel(c, 3.0, 4.7, 3.2, TRIM, .07)
    w.arch(c, 3.0, 2.3, 5.0, TRIM, .09)
    w.arch(c, 3.2, 1.75, 4.5, DARK, .15)
    for s in (-1, 1):
        w.panel(c+s*1.72, 3.2, .8, 2.7, ROOM if s > 0 else DARK, .15)
        door(m, w, c+s*4.1, .42, 1.25, 1.95)
        w.box(c+s*6.0, BASE, .7, .3, 11.9, brick("955040"), .06)
    w.box(c, 2.6, 5.1, 1.2, .3, TRIM, .55)
    w.box(c, 3.6, 5.1, .16, .14, TRIM, 1.05)
    if m.detail:
        for j in range(1, 6):
            w.panel(c, 3.2+j*.62, 1.75, .06, TRIM, .2)
            if j < 5:
                for s in (-1, 1):
                    w.panel(c+s*1.72, 3.2+j*.55, .8, .05, TRIM, .2)
        for s in (-.45, 0, .45):
            w.panel(c+s, 3.2, .06, 3.7, TRIM, .2)
        for i in range(19):
            m.column(*w.xy(c-2.4+i*4.8/18, 1.05), 2.9, .055, .72, TRIM, 5)
        for s in (-1, 1):
            w.box(c+s*2.0, 1.9, .3, .8, .7, TRIM, .4)
    for s in (-1, 1):
        y = s*7.65
        m.prism(rectangle(37.7, y, 5.8, 2.7), BASE, 6.15, BRICK, cap=False)
        m.box(37.8, s*7.75, 5.95, 6.3, 3.2, .3, TRIM)
        a, b = (34.65, s*9.35, 6.3), (40.95, s*9.35, 6.3)
        e, d = (40.95, s*6.3, 7.45), (34.65, s*6.3, 7.45)
        m.quad(*((a, b, e, d) if s < 0 else (b, a, d, e)), SLATE)
        t = ((40.62, s*6.3, 6.2), (40.62, s*9.2, 6.2), (40.62, s*6.3, 7.35))
        m.tri(*(t if s > 0 else (t[1], t[0], t[2])), BRICK)
        m.beam((40.85, s*9.35, 6.25), (40.85, s*6.3, 7.4), .12, TRIM, 4)
        side = m.wall((34.95, -9), (40.6, -9)) if s < 0 else m.wall((40.6, 9), (34.95, 9))
        sash(side, 2.8, 1.5, .95, 1.6, DARK, TRIM, arched=False)
    # Paved half-round stage. The survey puts it at -2.1 m, but the pack's 32 m
    # ground mesh is flat here, so it sits just above the drawn grade.
    for r, z in ((6.9, .26), (6.45, .42)):
        ring = [(40.6+r*cos(-pi/2+pi*i/16), r*sin(-pi/2+pi*i/16)) for i in range(17)]
        m.prism(ring, -.6, z, STONE, cap="cfc6b6")


def portico(m):
    x0, x1, half, eave, ridge = -8.25, 2.1, 6.65, 9.72, 12.2
    floor, top = 1.4, 8.35
    back = -2.9
    # Vestibule behind the open porch.
    body = rectangle((back+2.4)/2, 0, 2.4-back, 12.3)
    m.prism(body, -1, 8.6, BRICK, cap=False)
    m.box((-7.95+back)/2, 0, -1, back+7.95, 12.9, 1+floor, STONE, top=STEP)
    m.box((-7.85+x1)/2, 0, top, x1+7.85, 12.5, .95, WHITE)
    m.box((x0+x1)/2, 0, 9.28, x1-x0, half*2, .4, TRIM)
    gable(m, x0, x1, half, eave, ridge)
    # Recessed tympanum. The carved ornament around the oculus is left out.
    m.tri((-7.8, half-.3, 9.66), (-7.8, -half+.3, 9.66), (-7.8, 0, ridge-.12), WHITE)
    rake(m, x0+.16, half-.08, eave, ridge, .19)
    w = m.wall((-7.8, 6.2), (-7.8, -6.2))
    roundel(w, 6.2, 10.6, .55, DARK, TRIM, .06)
    # Six columns across, then two more along each side.
    for i in range(6):
        corinthian(m, -7.35, -5.75+i*2.3, floor, top)
    for s in (-1, 1):
        corinthian(m, -5.25, s*5.75, floor, top)
        m.box(-3.05, s*5.75, floor, .4, .85, top-floor, WHITE, top=False)
    f = m.wall((back, 6.15), (back, -6.15))
    c = f.length/2
    f.panel(c, floor, 2.9, 4.6, WHITE, .06)
    f.panel(c, floor, 1.75, 3.1, "e2dac9", .14)
    f.box(c, floor+3.25, 2.7, .4, .28, TRIM, .16)
    pediment(f, c, floor+3.6, 2.7, .75, WHITE, TRIM, .35)
    for s in (-1, 1):
        sash(f, c+s*3.4, floor+.9, 1.1, 2.2, ROOM if s > 0 else DARK, TRIM, arched=False)
    for w in (m.wall((back, -6.15), (2.4, -6.15)), m.wall((2.4, 6.15), (back, 6.15))):
        sash(w, 2.4, 4.9, 1.1, 2.3, DARK, TRIM, arched=False)
        sash(w, 2.4, 1.9, .9, 1.1, DARK, TRIM, arched=False)
    # Steps between low stone cheeks.
    count = 7 if m.detail else 3
    for i in range(count):
        t = 2.35/count
        z = floor*(i+1)/(count+1)
        m.box(-10.3+t*(i+.5), 0, -.5, t, 10.9, z+.5, STEP, bottom=False)
    for s in (-1, 1):
        m.box(-9.0, s*5.95, -.5, 2.1, 1.0, 1.4, STONE)
    if m.detail:
        f.panel(c, floor, .06, 3.1, "9a9385", .17)
        for i in (-1, 1):
            for j in range(3):
                f.panel(c+i*.44, floor+.2+j*.97, .56, .76, "c7bead", .17)
        for i in range(36):
            m.box(-8.06, (i-17.5)*.36, 9.06, .26, .17, .2, TRIM)
        for s in (-1, 1):
            for i in range(28):
                m.box(-7.8+i*.36, s*6.38, 9.06, .17, .26, .2, TRIM)
            for i in range(1, 18):
                y = i*.36
                m.box(-8.0, s*y, ridge-.48-.373*y, .24, .17, .2, TRIM)
            m.beam((-10.2, s*1.9, .95), (-7.9, s*1.9, 2.3), .035, "5b5d5c", 5)
    m.light(-5.2, 0, 7.6, 7, "ffd9a0")
    for s in (-1, 1):
        m.light(-9.4, s*5.9, 1.8, 4.5, "ffcf94")


def tower(m):
    shaft = rectangle(0, 0, 6.7, 6.7)
    m.prism(shaft, 9, 18.6, BRICK, cap=False)
    m.box(0, 0, 13.35, 6.95, 6.95, .3, STONE)
    m.box(0, 0, 18.35, 7.0, 7.0, .4, TRIM)
    m.box(0, 0, 18.75, 7.35, 7.35, .22, EAVE)
    m.box(0, 0, 18.97, 7.7, 7.7, .33, TRIM)
    for w in m.walls(shaft):
        s = w.length/2
        roundel(w, s, 16.1, 1.5, "ece6d8", TRIM, .1, .32, 28 if m.detail else 14)
        for a, b, p, q in ((0, 1.5, .34, .4), (0, -1.5, .34, .4), (1.5, 0, .4, .34), (-1.5, 0, .4, .34)):
            w.box(s+a, 16.1+b-q/2, p, .28, q, TRIM, .1)
        if m.detail:
            w.clock(s, 16.1, 1.18, .17, washed("fbf6ea"), "2c3034", 10, 9)
            for i in range(19):
                w.box((i+.5)*w.length/19, 18.5, .17, .4, .22, TRIM, .24)
        else:
            w.panel(s, 16.05, .1, .8, "2c3034", .17)
            w.panel(s-.28, 16.08, .55, .1, "2c3034", .17)

    # Belfry: square, louvred arches, paired pilasters and four small gables.
    m.box(0, 0, 19.3, 5.9, 5.9, 1.25, WHITE)
    core = rectangle(0, 0, 4.55, 4.55)
    m.prism(core, 20.5, 24.5, WHITE, cap=False)
    m.box(0, 0, 24.35, 5.0, 5.0, .38, TRIM)
    m.box(0, 0, 24.73, 5.45, 5.45, .3, WHITE)
    for w in m.walls(core):
        s = w.length/2
        w.arch(s, 20.75, 2.15, 3.45, TRIM, .06, 10 if m.detail else 6)
        w.arch(s, 20.85, 1.75, 3.15, LOUVER, .11, 10 if m.detail else 6)
        for u in (-1, 1):
            w.box(s+u*1.55, 20.55, .42, .4, 3.8, WHITE, .1)
        pediment(w, s, 25.03, 3.9, 1.25, WHITE, TRIM, .3)
        if m.detail:
            for j in range(12):
                w.panel(s, 20.98+j*.2, 1.7, .07, "a5a8a5", .15)
            for i in range(13):
                w.box((i+.5)*w.length/13, 24.55, .15, .3, .16, TRIM, .2)
    for x, y in rectangle(0, 0, 4.6, 4.6):
        m.box(x, y, 20.5, .75, .75, 3.9, WHITE, top=False)
    for x, y in rectangle(0, 0, 6.7, 6.7):
        m.box(x, y, 19.3, .5, .5, .55, TRIM)
        m.lathe(x, y, [(.12, 19.85), (.3, 20.15), (.24, 20.4), (.05, 20.9)], TRIM, 7)
    if m.detail:
        for x, y in rectangle(0, 0, 4.8, 4.8):
            m.lathe(x, y, [(.14, 25.0), (.22, 25.25), (.04, 25.9)], TRIM, 6)

    def octagon(r):
        return circle(0, 0, r/cos(pi/8), 8, pi/8)

    # Eight-sided lantern with arched openings.
    m.prism(octagon(2.0), 25.0, 26.55, WHITE)
    m.prism(octagon(1.48), 26.5, 30.0, WHITE, cap=False)
    m.prism(octagon(1.68), 29.75, 30.05, TRIM)
    m.prism(octagon(1.88), 30.05, 30.32, WHITE)
    for w in m.walls(octagon(1.48)):
        s = w.length/2
        w.arch(s, 27.0, .82, 2.45, TRIM, .05, 6)
        w.arch(s, 27.05, .6, 2.25, LOUVER, .09, 6)
        m.beam(w.pt(0, 26.6, .06), w.pt(0, 29.75, .06), .13, TRIM, 4 if not m.detail else 6)
        if m.detail:
            m.lathe(*w.xy(0, .15), [(.08, 30.3), (.13, 30.5), (.02, 30.85)], TRIM, 5)
    # Slender upper lantern, copper dome and spike.
    m.prism(octagon(1.25), 30.3, 31.1, WHITE)
    m.prism(octagon(.88), 31.05, 33.65, WHITE, cap=False)
    for w in m.walls(octagon(.88)):
        w.panel(w.length/2, 31.4, .34, 1.95, LOUVER, .05)
        m.column(*w.xy(0, .09), 31.1, .12, 2.55, TRIM, 6 if m.detail else 4, cap=False)
    m.column(0, 0, 33.6, 1.16, .22, TRIM, 16)
    m.column(0, 0, 33.82, 1.32, .22, WHITE, 16)
    m.lathe(0, 0, [(1.13, 34.04), (1.1, 34.55), (.95, 35.1), (.66, 35.6),
                   (.3, 35.92), (.16, 36.05)], COPPER, 16 if m.detail else 10)
    m.lathe(0, 0, [(.13, 36.0), (.27, 36.35), (.1, 36.65), (.2, 36.95),
                   (.08, 37.25), (.05, 38.2), (0, 39.6)], metal("8a8f7d"), 7)
    m.light(0, 0, 32.4, 5, "ffe6c0")
    for s in (-1, 1):
        m.light(s*3.6, 0, 20.2, 5, "ffe2b8")
        m.light(0, s*3.6, 20.2, 5, "ffe2b8")


def build(m):
    hall(m)
    rear(m)
    portico(m)
    tower(m)
