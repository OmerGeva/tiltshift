"""Bovard Auditorium: brick hall, tiled wings and entrance tower. +X is the front.

Plan and roof levels come from a fit to the USGS lidar grid (see source.json).
Bays, openings and ornament are original, simplified estimates.
"""
from math import pi, sin, cos, tau
from art import brick, clay, glass, window, washed, metal, pavers, lit
from details import hip

PLACE = dict(
    name="Bovard Auditorium",
    at=[-118.28556152, 34.02097841],
    angle=-26.81,
    group="attraction",
    replace=[],
    view=[4, 0, 13, 18.75, 60, -36],
)

WALL = brick("a9614d")
DARKER = brick("8f4f41")
STONE = washed("dcc9a6")
SHADE = washed("b79f7b")
TILE = clay("b8694b")
FLAT = washed("c3c8cb")
VOID = "2c2527"
PANES = [glass("4a5d68"), glass("3d4e5a"), glass("596c74"), glass("44545f")]
ROOM = window("8b7454")

# Survey fit, metres above grade.
WEST, FRONT, END = -23.0, 25.2, 38.55       # wall planes
EAVE, LOW_EAVE = 14.54, 12.53               # wing and front-range eaves
TOWER_X, HALF, TOWER_EAVE, APEX = 15.8, 5.75, 31.2, 34.7


def pane(key):
    """The same scattered occupied rooms in both levels of detail."""
    return ROOM if (key*37+key*key*11) % 23 in (3, 8, 14, 19) else PANES[key*7 % 4]


def arch(w, s, z, width, h, paint, trim=.2, out=.06, sill=True):
    m = w.model
    if m.detail and trim:
        w.arch(s, z-.02, width+2*trim, h+trim, STONE, out, 8)
        if sill:
            w.box(s, z-.2, width+2*trim+.2, .3, .2, STONE, .1)
    w.arch(s, z, width, h, paint, out+.05, 8 if m.detail else 4)


def sash(w, s, z, width, h, key):
    if w.model.detail:
        w.panel(s, z-.18, width+.34, h+.36, STONE, .05)
    w.panel(s, z, width, h, pane(key), .1)
    if w.model.detail:
        w.panel(s, z+h*.5, width, .08, STONE, .13)
        w.panel(s, z, .07, h, STONE, .13)


def disc(w, s, z, r, paint, out, n=10):
    c = w.pt(s, z, out)
    for i in range(n):
        a, b = tau*i/n, tau*(i+1)/n
        w.model.tri(c, w.pt(s+r*cos(a), z+r*sin(a), out), w.pt(s+r*cos(b), z+r*sin(b), out), paint)


def twin(w, s, z, width, h, key):
    """Large round arch over two lights and a plain, blank roundel."""
    m = w.model
    if m.detail:
        w.arch(s, z-.05, width+.75, h+.4, DARKER, .05, 10)
    w.arch(s, z, width, h, STONE, .1, 10 if m.detail else 6)
    lw = width*.36
    for i in (-1, 1):
        w.arch(s+i*width*.225, z+.15, lw, h-width*.5+lw*.2, pane(key+(i > 0)), .15,
               7 if m.detail else 4)
    if m.detail:
        disc(w, s, z+h-width*.3, width*.15, SHADE, .15)
        w.box(s, z-.25, width+.5, .4, .25, STONE, .12)


def cornice(w, top, h=1.0, step=1.05):
    """Pale arcaded band directly below the eaves."""
    w.panel(w.length/2, top-h, w.length, h, STONE, .06)
    if w.model.detail:
        n = max(1, round(w.length/step))
        for i in range(n):
            w.arch(w.length*(i+.5)/n, top-h-.02, w.length/n*.62, h*.74, SHADE, .09, 4)


def pavilion(w, start, length, key, bays=3):
    for i in range(bays):
        s, k = start+length*(i+.5)/bays, key+i*5
        arch(w, s, .9, 2.1, 3.3, pane(k), .24)
        for j in (-.72, .72):
            sash(w, s+j, 5.9, 1.05, 2.1, k+(2 if j > 0 else 1))
        twin(w, s, 9.35, 2.35, 3.75, k+3)


def long_range(w, start, length, key):
    """Continuous upper arcade over square-headed offices and ground arches."""
    for i in range(12):
        s = start+length*(i+.5)/12
        arch(w, s, 9.4, 1.16, 2.9, pane(key+i), .19, sill=False)
        sash(w, s, 5.9, 1.05, 2.1, key+20+i)
    if w.model.detail:
        w.box(start+length/2, 9.16, length, .28, .22, STONE, .1)
    for i in range(5):
        arch(w, start+length*(i+.5)/5, .9, 2.4, 2.9, pane(key+40+i), .22)


def wing(m, sign):
    def turn(ring):
        return ring if sign > 0 else [(x, -y) for x, y in ring[::-1]]
    ring = turn([(WEST, 17), (-8.85, 17), (-8.85, 27), (FRONT, 27), (FRONT, END), (WEST, END)])
    m.prism(ring, -1, EAVE, WALL, False)
    lip = turn([(WEST-.42, 16.55), (-8.4, 16.55), (-8.4, 26.52), (FRONT+.45, 26.52),
                (FRONT+.45, END+.46), (WEST-.42, END+.46)])
    m.prism(lip, EAVE-.24, EAVE, STONE, False, bottom=True)
    # The west pavilion ridge runs across the long wing.
    hip(m, -15.91, sign*27.78, EAVE, 15.06, 22.48, 4.2, TILE)
    hip(m, 1.84, sign*32.76, EAVE, 47.68, 12.5, 3.13, TILE)

    walls = m.walls(ring)
    for w in walls:
        cornice(w, EAVE-.24)
        if m.detail:
            w.panel(w.length/2, -.6, w.length, 1.2, STONE, .05)
    key = 3 if sign > 0 else 61
    for w in walls:
        nx, ny = w.sn, -w.cs
        if ny*sign > .9 and w.length > 40:     # broad outer facade
            west, east = 14.15, 11.5
            a, b = (east, west) if sign > 0 else (west, east)
            pavilion(w, 0, a, key)
            long_range(w, a, w.length-a-b, key+7)
            pavilion(w, w.length-b, b, key+22)
        elif nx > .9 and w.length < 12 and w.a[0] > 20:
            pavilion(w, 0, w.length, key+31)
        elif nx < -.9:
            pavilion(w, 0, w.length, key+44, 4)
        elif w.length > 30:                    # exposed return beside the arcade
            s = 3.75 if w.a[0] > 0 else w.length-3.75
            arch(w, s, .9, 2.1, 3.3, pane(key+50), .24)
            for j in (-.72, .72):
                sash(w, s+j, 5.9, 1.05, 2.1, key+52+(j > 0))
            twin(w, s, 9.35, 2.35, 3.75, key+55)


def arcade(m, sign):
    """Five open ground arches, paired windows and an upper row on each side."""
    a, b = (17.95, 5.75), (17.95, 27)
    w = m.wall(a, b) if sign > 0 else m.wall((17.95, -27), (17.95, -5.75))
    cornice(w, LOW_EAVE-.2, .85)
    key = 9 if sign > 0 else 83
    for i in range(5):
        s = w.length*(i+.5)/5
        arch(w, s, .45, 2.45, 3.75, VOID, .3, sill=False)
        if i % 2 == 0:                         # small lamps within the loggia
            w.panel(s, 2.7, .34, .5, lit("ffd08a"), .14)
            m.light(*w.xy(s, 1.6), 1.4, 4.2, "ffb968")
        for j in (-.62, .62):
            arch(w, s+j, 5.75, .95, 1.95, pane(key+i*3+(j > 0)), .17)
        for j in (-1.3, 0, 1.3):
            arch(w, s+j, 8.75, .92, 2.0, pane(key+30+i*4+round(j)), .17, sill=False)
    if m.detail:
        w.box(w.length/2, 8.52, w.length, .28, .2, STONE, .1)


def figure(m, w, s, z):
    """Generic draped figure, about three metres high. No likeness or lettering."""
    x, y = w.xy(s, .42)
    if not m.detail:
        m.column(x, y, z, .48, 3.0, STONE, 5, .25)
        return
    m.lathe(x, y, [(.5, z), (.4, z+1.3), (.52, z+2.2), (.17, z+2.5), (.23, z+2.72),
                   (.19, z+2.94), (0, z+3.05)], STONE, 7)
    m.beam((*w.xy(s-.42, .45), z+2.2), (*w.xy(s-.3, .8), z+1.35), .13, STONE, 4)
    m.beam((*w.xy(s+.42, .45), z+2.2), (*w.xy(s+.48, .6), z+1.2), .13, STONE, 4)


def tower(m):
    x0, x1 = TOWER_X-HALF, TOWER_X+HALF
    ring = [(x0, -HALF), (x1, -HALF), (x1, HALF), (x0, HALF)]
    m.prism(ring, -1, TOWER_EAVE, WALL, False)
    m.box(TOWER_X, 0, TOWER_EAVE-.3, 12.2, 12.2, .3, STONE, top=False)
    hip(m, TOWER_X, 0, TOWER_EAVE, 12.3, 12.3, APEX-TOWER_EAVE, TILE)
    for f, w in enumerate(m.walls(ring)):
        c, front = w.length/2, f == 1
        cornice(w, TOWER_EAVE-.3, 1.55, 1.15)
        base = -.3 if front else 13
        if f == 3:
            base = 18
        for s in (1.5, w.length-1.5):          # engaged piers carrying figures
            x, y = w.xy(s, .12)
            foot = -.3 if x > 18.5 else base       # clear of the front range
            m.column(x, y, foot, .5, 24.9-foot, WALL, 8 if m.detail else 5, cap=False)
            m.column(x, y, 24.9, .62, .5, STONE, 8 if m.detail else 5)
            figure(m, w, s, 25.4)
        if f == 3:                             # auditorium roof meets the back
            w.arch(c, 18.7, 5.0, 5.5, STONE, .1, 8)
            for j in (-1.1, 1.1):
                w.arch(c+j, 18.8, 1.65, 3.9, PANES[1], .15, 6)
        else:
            twin(w, c, 16.4, 5.0, 7.7, 101+f*6)
        # Belfry: five dark openings divided by pale colonnettes.
        w.panel(c, 25.5, 6.5, .28, STONE, .12)
        for i in range(5):
            s = c+(i-2)*1.27
            w.arch(s, 25.78, 1.22, 2.95, STONE, .07, 8 if m.detail else 4)
            w.arch(s, 25.78, .94, 2.78, VOID, .12, 8 if m.detail else 4)
        if m.detail:
            for i in range(6):
                m.column(*w.xy(c+(i-2.5)*1.27, .16), 25.78, .13, 2.2, STONE, 6, cap=False)
        if front:
            for j in (-1, 1):
                arch(w, c+j*1.0, 9.3, 1.55, 4.1, pane(120+j), .2)
            w.panel(c, 7.05, 5.2, 1.15, SHADE, .08)          # deliberately blank
            for k, (width, h, paint) in enumerate([(5.7, 6.45, STONE), (4.9, 6.0, SHADE),
                                                  (4.2, 5.6, STONE), (3.5, 5.2, SHADE),
                                                  (2.85, 4.8, VOID)]):
                if m.detail or k in (0, 3, 4):
                    w.arch(c, .45, width, h, paint, .07+.05*k, 12 if m.detail else 6)
            for j in (-3.55, 3.55):            # lanterns flank the portal
                w.box(c+j, 2.9, .34, .34, .7, lit("ffd08a"), .75)
            m.light(x1+2.5, 0, 1.2, 7, "ffb968")


def hall(m):
    # Narrow open slots at the west pavilions follow empty survey cells.
    # Auditorium box, lower rear range and the connecting service roofs.
    parts = [(-17.45, 9, -14, 14.95, 17.9), (WEST, -17.45, -14, 14.95, 14.2),
             (-8.85, 7.3, 14.95, 23.5, 8.1), (-8.85, 7.3, 23.5, 27, 13.4),
             (-8.85, 7.3, -27, -14, 14.6)]
    for x0, x1, y0, y1, z in parts:
        m.box((x0+x1)/2, (y0+y1)/2, -1, x1-x0, y1-y0, z+1, WALL, top=FLAT, bottom=False)
    for (x0, x1, y0, y1, z), t in ((parts[0], .5), (parts[1], .4)):
        for x, y, w, d in (((x0+x1)/2, y0+.18, x1-x0, .36), ((x0+x1)/2, y1-.18, x1-x0, .36),
                           (x0+.18, (y0+y1)/2, .36, y1-y0-.72), (x1-.18, (y0+y1)/2, .36, y1-y0-.72)):
            m.box(x, y, z, w, d, t, STONE, bottom=False)
    # Lidar shows the raised roof room to 21.6 m and south equipment to about 17.2 m.
    m.box(-.3, 2.2, 17.9, 6.2, 6.0, 3.7, washed("d5d6d2"), top=FLAT, bottom=False)
    m.box(-2, -19.2, 14.6, 10.5, 6.6, 2.5, metal("aeb8bc"), bottom=False)
    if m.detail:
        for i in range(4):
            m.column(-5.75+i*2.5, -19.2, 17.1, .85, .16, "59656c", 10)
        for x, y, w, d, h in [(-11, -8, 2.2, 1.7, .9), (-10, 9, 1.8, 1.8, .8), (5.4, -8, 1.7, 2.4, .8)]:
            m.box(x, y, 17.9, w, d, h, metal("9ca7ac"), bottom=False)
        for i in range(3):
            m.box(-5+i*4, 19.2, 8.1, 2.2, 2.6, 1.1, metal("a4afb3"), bottom=False)
    # Plain rear service elevation: quantity and spacing of openings are estimated.
    w = m.wall((WEST, 14.95), (WEST, -14))
    for i in range(6):
        s = w.length*(i+.5)/6
        w.arch(s, 6.4, 2.2, 5.0, DARKER, .06, 8 if m.detail else 4)
    for s in (7.2, 21.7):
        w.panel(s, .1, 2.4, 2.9, VOID, .1)
        w.box(s, 3.1, 3, .8, .2, STONE, .3)


def build(m):
    hall(m)
    m.box(12.65, 0, -1, 10.6, 54, LOW_EAVE+1, WALL, top=False, bottom=False)
    m.box(12.69, 0, LOW_EAVE-.2, 11.5, 53, .2, STONE, top=False)
    hip(m, 12.69, 0, LOW_EAVE, 11.55, 59, 3.35, TILE, ridge=59)
    for sign in (-1, 1):
        wing(m, sign)
        arcade(m, sign)
        # Low entrance terrace and broad steps on each side of the tower.
        for k in range(3):
            m.box(19.9+.2*k, sign*16.4, -.6, 3.9+.4*k, 21.2, 1.05-.15*k,
                  pavers("c9b193"), bottom=False)
    for k in range(3):
        m.box(23+.2*k, 0, -.6, 3+.4*k, 9.5+.6*k, 1.05-.15*k, pavers("c9b193"), bottom=False)
    tower(m)
