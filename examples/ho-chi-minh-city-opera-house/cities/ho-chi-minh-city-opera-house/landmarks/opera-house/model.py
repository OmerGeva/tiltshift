"""Saigon Opera House, Ho Chi Minh City. Arched porch, corner pavilions and slate mansards.

The plan follows an Open Buildings outline. Heights, bays and ornament are rounded
estimates judged by eye. Metres, with the Lam Son Square front on -Y.
"""
from math import cos, pi, sin
from art import glass, lit_stone, pavers, rectangle, shingle, warm, washed
from details import archway

PORCH = 10.0                     # half width of the central block
WING = 15.6                      # half width across the corner pavilions
FRONT, SHOULDER, BODY, BACK = -30.6, -27.3, -18.9, 33.6
HALL, TERRACE = 11.7, 14.3       # half widths of the hall and of the terrace beside it
FLOOR, CORNICE, TOP = 2.2, 12.3, 13.8
SPRING, OPEN, RIM = 11.0, 4.4, 1.75

PLACE = dict(name="Saigon Opera House", at=[106.70318481, 10.77668196], angle=-45.5,
             group="attraction", view=[0, -6, 8, 17.7, 60, 18], detail=62,
             replace=[[[-WING, SHOULDER], [-PORCH, SHOULDER], [-PORCH, FRONT], [PORCH, FRONT],
                       [PORCH, SHOULDER], [WING, SHOULDER], [WING, BODY], [TERRACE, BODY],
                       [TERRACE, BACK], [-TERRACE, BACK], [-TERRACE, BODY], [-WING, BODY]]],
             lot=dict(ground=[-16.4, -36.3, 16.4, 34.4], surface="plaza"))

WALL = washed("e8d0b0")
PIER = washed("d0b48f")
TRIM = lit_stone("f6e8cf")
BASE = "b0937a"
STEP = "a9a39b"
SLATE = shingle("565b65")
DARK = glass("3b3233")
MOSAIC = washed("a9c3bd")
IRON = "3d3a3a"


def lamp_or_dark(i):
    return warm("8a6748") if (i*7+2) % 5 < 2 else DARK


def block(m, x0, x1, y0, y1, top):
    """Brown base, pale moulding, wall and cornice."""
    x, y, w, d = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
    m.box(x, y, 0, w+.5, d+.5, 2.5, BASE, bottom=False, top=TRIM)
    m.box(x, y, 2.5, w+.24, d+.24, 1.3, TRIM, bottom=False)
    m.box(x, y, 3.8, w, d, top-4.7, WALL, top=False, bottom=False)
    m.box(x, y, top-.9, w+.2, d+.2, .5, TRIM, top=False)
    m.box(x, y, top-.4, w+1.1, d+1.1, .4, TRIM)


def parapet(m, x0, x1, y0, y1, z):
    x, y, w, d = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
    m.box(x, y, z, w-.1, d-.1, 1.45, TRIM, bottom=False)
    if m.detail:
        for wall in m.walls(rectangle(x, y, w-.1, d-.1)):
            n = round(wall.length/.62)
            wall.row(n, z+.3, .8, .26, PIER, margin=.5, out=.03)


def window(m, wall, s, z, w, h, i):
    if m.detail:
        wall.arch(s, z-.3, w+.9, h+.75, TRIM, .07)
        wall.box(s, z-.45, w+1.1, .5, .3, TRIM, .1)
    wall.arch(s, z, w, h, lamp_or_dark(i), .13, 10 if m.detail else 5)
    if m.detail:
        wall.panel(s, z, .12, h, IRON, .17)
        wall.panel(s, z+h*.5, w, .12, IRON, .17)


def mansard(m, a, b, z, h, paint=SLATE):
    """Four steep slopes between two boxes given as x0, x1, y0, y1."""
    def ring(r):
        return [(r[0], r[2]), (r[1], r[2]), (r[1], r[3]), (r[0], r[3])]
    m.prism(ring(a), z, z+h, paint, cap=paint, roof=ring(b))


def dormer(m, x, y, z, side):
    """Round zinc window with a scalloped rim, facing outward along X or -Y."""
    if not m.detail:
        return
    out = {1: (1, 0), -1: (-1, 0), 0: (0, -1)}[side]
    along = (-out[1], out[0])
    def pt(r, a, d):
        return (x+along[0]*r*cos(a)+out[0]*d, y+along[1]*r*cos(a)+out[1]*d, z+r*sin(a))
    for r, d, paint in ((.85, .5, "3e424a"), (.45, .56, DARK)):
        for i in range(8):
            m.tri(pt(0, 0, d), pt(r, pi*i/4, d), pt(r, pi*(i+1)/4, d), paint)
    m.box(x-out[0]*.4, y-out[1]*.4, z-.6, .9+abs(out[0])*.9, .9+abs(out[1])*.9, 1.2, "3e424a", bottom=False)


def porch(m):
    # Two solid flanks and the great arch between them.
    for s in (-1, 1):
        block(m, *sorted((s*(OPEN+.05), s*PORCH)), FRONT, -24.5, CORNICE)
        parapet(m, *sorted((s*(OPEN+2.1), s*PORCH)), FRONT, -24.5, CORNICE)
        # Paired columns and a carved panel on each flank.
        for x in (5.25, 6.75):
            m.box(s*x, FRONT-.15, 3.8, 1.25, 1.2, .4, TRIM, bottom=False)
            m.column(s*x, FRONT-.2, 4.2, .5, 6.3, PIER, 12 if m.detail else 6, .43, cap=False)
            m.column(s*x, FRONT-.2, 10.5, .45, .9, TRIM, 10 if m.detail else 6, .74)
        front = m.wall((-PORCH, FRONT), (PORCH, FRONT))
        c = PORCH+s*8.7
        front.panel(c, 4.3, 1.9, 7, TRIM, .06)
        if m.detail:
            front.panel(c, 4.6, 1.5, 1.9, PIER, .1)
            front.panel(c, 7, 1.5, 4, WALL, .1)
            for dz, r in ((5.5, .52), (8.7, .5), (9.7, .34), (7.8, .3)):
                m.ellipsoid(-PORCH+c, FRONT-.12, dz-.6, r, .16, .6, TRIM, 8, 4)
            for dx in (-.6, 0, .6):
                front.box(c+dx, 11.55, .42, .3, .55, TRIM, .12)
    front = m.wall((-PORCH, FRONT-.1), (PORCH, FRONT-.1))
    n = 20 if m.detail else 10
    archway(front, PORCH, SPRING, OPEN, RIM*.42, 6.2, TRIM, WALL, .1, n)
    archway(front, PORCH, SPRING, OPEN+RIM*.42, RIM*.58, 5.6, WALL, TRIM, .35, n)
    if m.detail:
        for i in range(17):
            a = pi*(i+.5)/17
            r = OPEN+RIM*.72
            m.ellipsoid(r*cos(a), FRONT-.5, SPRING+r*sin(a)-.2, .26, .16, .22, TRIM, 6, 4)

    # Recess: doors, balcony, three windows and the mosaic half circle.
    back = m.wall((-OPEN-.1, -25), (OPEN+.1, -25))
    mid = back.length/2
    m.box(0, -27.8, 0, 2*OPEN+.1, 5.7, FLOOR, STEP, bottom=False)
    back.panel(mid, FLOOR, back.length, SPRING-FLOOR, WALL, .02)
    back.arch(mid, SPRING-.4, 2*OPEN, OPEN+.4, MOSAIC, .03, n)
    back.arch(mid, SPRING-.3, 2*OPEN*.72, OPEN*.72+.3, TRIM, .08, n)
    back.arch(mid, SPRING-.2, 2*OPEN*.6, OPEN*.6+.2, MOSAIC, .12, n)
    for i, dx in enumerate((-2.8, 0, 2.8)):
        back.panel(mid+dx, FLOOR, 2.1, 3.7, warm("8a6748") if i != 1 else DARK, .06)
        back.panel(mid+dx, 7, 2.1, 3.4, warm("8a6748") if i == 1 else DARK, .06)
    if m.detail:
        for dx in (-1.4, 1.4):
            m.column(dx, -25.4, 7, .3, 3.4, TRIM, 8, .26)
    m.box(0, FRONT+2.1, 6.2, 2*OPEN, 4.6, .65, TRIM)
    if m.detail:
        y = FRONT-.1
        m.beam((-OPEN, y, 8), (OPEN, y, 8), .07, IRON, 4)
        for i in range(23):
            x = -OPEN+.2+i*(2*OPEN-.4)/22
            m.beam((x, y, 6.85), (x, y, 8), .035, IRON, 3)
    # Two standing figures carry the balcony.
    for s in (-1, 1):
        x, y = s*1.65, FRONT+.55
        m.box(x, y, FLOOR, 1, 1, 1.15, STEP, bottom=False)
        m.lathe(x, y, [(.42, 3.35), (.3, 4.3), (.33, 4.9), (.2, 5.45)], TRIM, 8 if m.detail else 5)
        m.ellipsoid(x, y, 5.45, .2, .2, .5, TRIM, 6, 4)
        if m.detail:
            for t in (-1, 1):
                m.beam((x+t*.28, y, 5.2), (x+t*.42, y, 5.75), .09, TRIM, 4)
                m.beam((x+t*.42, y, 5.75), (x+t*.2, y, 6.2), .08, TRIM, 4)
    # Crest: a lyre between two winged figures.
    z = SPRING+OPEN+RIM
    y = FRONT-.1
    m.ellipsoid(0, y, z-.7, .75, .5, 1.9, TRIM, 10 if m.detail else 6, 6 if m.detail else 4)
    for s in (-1, 1):
        m.ellipsoid(s*1.15, y, z-.6, .42, .4, 1.7, TRIM, 7, 4)
        m.tri((s*1.2, y, z+.2), (s*2.6, y+.2, z+1.9), (s*1.5, y, z+1.1), TRIM)
        m.tri((s*1.2, y, z+.2), (s*2.4, y+.2, z+.9), (s*2.6, y+.2, z+1.9), TRIM)
        if m.detail:
            m.beam((s*.35, y, z+1), (s*.55, y, z+2.4), .11, TRIM, 4)
            m.ellipsoid(s*1.05, y-.1, z+1, .22, .22, .5, TRIM, 6, 4)
            m.ellipsoid(s*2, y, z-1, .7, .3, .55, TRIM, 6, 4)

    # Steps spread toward the square.
    n = 11 if m.detail else 4
    for i in range(n):
        t = (i+1)/n
        depth = 5.2*(1-i/n)
        half = 5.2+5.6*(1-i/n)
        m.box(0, FRONT-.25-depth/2, 2.2*i/n, 2*half, depth, 2.2/n, STEP, bottom=False)


def pavilions(m):
    for s in (-1, 1):
        x0, x1 = sorted((s*(PORCH-.2), s*WING))
        block(m, x0, x1, SHOULDER, BODY, CORNICE)
        parapet(m, x0, x1, SHOULDER, BODY, CORNICE)
        front = m.wall((x0, SHOULDER), (x1, SHOULDER))
        window(m, front, front.length/2, 5.1, 2.5, 4.8, 1+s)
        side = m.wall((WING, SHOULDER), (WING, BODY)) if s > 0 else m.wall((-WING, BODY), (-WING, SHOULDER))
        window(m, side, side.length/2, 5.1, 2.7, 4.8, 3+s)
        for wall in (front, side):
            for e in (.55, wall.length-.55):
                wall.box(e, 3.8, .95, .3, CORNICE-4.7, PIER, .1)
        edge = s*(PORCH-1)
        a = (*sorted((edge, s*(WING-.7))), SHOULDER+.7, BODY-.1)
        b = (*sorted((edge, s*(WING-2.6))), SHOULDER+2.4, BODY-.1)
        mansard(m, a, b, TOP, 3.3)
        dormer(m, s*12.7, SHOULDER+1.2, TOP+1.5, 0)
        dormer(m, s*(WING-1.2), (SHOULDER+BODY)/2, TOP+1.5, s)
    m.box(0, -21.6, 0, 2*PORCH, 6, TOP, WALL, bottom=False)
    mansard(m, (-9.4, 9.4, -25.6, -12), (-6.6, 6.6, -23.4, -14), TOP, 6.6)


def hall(m):
    y, d = (BODY+BACK)/2, BACK-BODY
    m.box(0, y, 0, 2*TERRACE, d, 2.9, BASE, bottom=False, top=pavers("b98f7c"))
    m.box(0, y, 2.9, 2*TERRACE+.2, d, .6, TRIM, bottom=False, top=pavers("b98f7c"))
    m.box(0, y, 3.5, 2*HALL, d, 8.1, WALL, top=False, bottom=False)
    m.box(0, y, 11.6, 2*HALL+1, d+.5, .5, TRIM)
    m.box(0, y, 12.1, 2*HALL-.1, d-.1, 1.1, TRIM, bottom=False)
    # Steep slate edge with a gentler roof above, and two raised ventilators.
    a = (-HALL+.4, HALL-.4, BODY-.5, BACK-.6)
    b = (-HALL+2.2, HALL-2.2, BODY-.5, BACK-2.4)
    mansard(m, a, b, 13.2, 3.1)
    mansard(m, b, (-.6, .6, BODY-.5, BACK-9), 16.3, 2.2)
    for v in (3, 20):
        m.box(0, v, 17.4, 7.5, 11, 1.6, SLATE, bottom=False)
    bays = [BODY+2.5+4.15*i for i in range(5)]
    centre = BODY+2.5+4.15*5+.7
    bays += [centre+4.85+4.15*i for i in range(6)]
    for s in (-1, 1):
        wall = m.wall((s*HALL, BODY), (s*HALL, BACK)) if s > 0 else m.wall((s*HALL, BACK), (s*HALL, BODY))
        low = m.wall((s*TERRACE, BODY), (s*TERRACE, BACK)) if s > 0 else m.wall((s*TERRACE, BACK), (s*TERRACE, BODY))
        def at(v):
            return v-BODY if s > 0 else BACK-v
        for i, v in enumerate(bays):
            wall.panel(at(v), 3.7, 2.1, 2.5, lamp_or_dark(i*2+s), .05)
            wall.arch(at(v), 7, 2.2, 2.4, lamp_or_dark(i*3+1+s), .06, 8 if m.detail else 4)
            low.arch(at(v), .3, 2, 2.1, DARK, .05, 6 if m.detail else 3)
            if m.detail:
                wall.box(at(v), 6.4, 2.7, .7, .55, TRIM, .2)
                wall.box(at(v)+2.05, 3.5, .7, .25, 8.1, PIER, .08)
                for dx in (-.4, .4):
                    wall.panel(at(v)+dx, 10.1, .55, .95, DARK, .05)
            dormer(m, s*(HALL-1.1), v, 14.6, s)
        # Middle bay with a tall window under a curved gable.
        wall.box(at(centre), 3.5, 4.6, .9, 9.2, TRIM, .3)
        wall.arch(at(centre), 6.6, 2, 4.9, warm("8a6748"), .8, 8)
        wall.arch(at(centre), 12.2, 5, 1.9, TRIM, .85, 10 if m.detail else 5)
        wall.box(at(centre), 5.9, 3, 1.5, .5, TRIM, .6)
    rear = m.wall((HALL, BACK), (-HALL, BACK))
    for i in range(5):
        rear.panel(rear.length*(i+.5)/5, 6.8, 1.8, 3, lamp_or_dark(i+4), .05)
        rear.panel(rear.length*(i+.5)/5, 3.8, 1.8, 2.2, DARK, .05)
        if m.detail:
            rear.box(rear.length*i/5+.4, 3.5, .8, .25, 8.1, PIER, .08)


def build(m):
    porch(m)
    pavilions(m)
    hall(m)
    # Uplights on the porch and along both sides, as in night photographs.
    for x, y, z, r in ((0, -30, 8, 5), (-7.5, -33, 3, 6), (7.5, -33, 3, 6), (-13, -30, 3, 6), (13, -30, 3, 6)):
        m.light(x, y, z, r, "ffdba6")
    for y in (-10, 4, 18):
        for s in (-1, 1):
            m.light(s*15.5, y, 4, 7, "ffdba6")
