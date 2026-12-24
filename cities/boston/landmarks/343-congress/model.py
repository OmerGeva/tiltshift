"""343 Congress Street, the former American Express stable of 1888. The street
front reads wide, wide, narrow, wide, wide on each side of a central entrance.
Envelope, ledge, roof and plant sizes come from Boston 3D. Bay widths, openings
and trim are original estimates. +y faces Congress Street.
"""
from math import pi, sin, tau
from art import brick, glass, lit, metal, warm, rectangle

PLACE = dict(name="343 Congress Street", at=[-71.0493787, 42.35059186], angle=-40.667,
             group="building", view=[-2, 6, 11, 18.7, 55, 170], detail=96,
             anchor=[0, 0, 29.6], replace=[[0, 0, 24, 14]])

BRICK = brick("9f6b60")
PIER = brick("a87368")
SHADE = brick("85574e")
STONE = "9a7463"
GRANITE = "a39c95"
COPING = "8c8582"
FRAME = "33414f"
SLATE = "465260"
WALL5 = "7f878c"
FASCIA = "a3a9ab"
ROOF = "566067"
UNIT = "dcdcd5"
FAN = "555c60"
DARK = glass("42525f")
ROOM = warm("5d666f")

X0, X1, Y0, Y1 = -31.05, 30.85, -19.45, 18.65   # brick faces, front field
DECK, PARAPET = 19.58, 21.39
SOFFIT, ROOFTOP = 26.2, 26.83
WIDE, NARROW, MIDDLE = 5.9, 4.1, 6.5
KINDS = "WWNWWCWWNWW"
SPAN = dict(W=WIDE, N=NARROW, C=MIDDLE)
# Survey roof units: x0, x1, y0, y1, top, fan end (-1, 1) along the long side.
PLANT = [(-20.46, -11.12, -4.74, -1.88, 29.34, 1), (-17.28, -7.82, .12, 3.4, 29.34, -1),
         (1.69, 4.85, -4.68, 4.44, 29.34, 1), (9.33, 18.76, -4.82, -1.83, 29.34, 1),
         (12.03, 22.16, .72, 2.99, 29.34, -1), (-5.25, -1.19, -1.62, -.21, 29.34, 0),
         (-22.4, -20.1, -14.48, -11.28, 28.99, 2), (-16.74, -14.71, -14.52, -11.37, 28.99, 2),
         (9.86, 11.5, 5.63, 7.25, 28.23, 0), (15.29, 16.87, 4.25, 5.83, 28.23, 0)]


def busy(side, floor, bay):
    return (bay*bay*3+bay*floor*2+floor*5+side*3) % 11 in (0, 4)


def segment(w, s, z, width, h, rise, tint, out, lo=-.5, hi=.5, n=6):
    """A slice of a segmental-headed opening, between two fractions of its width."""
    def top(t):
        return z+h-rise*(4*t*t)
    for i in range(n):
        a, b = lo+(hi-lo)*i/n, lo+(hi-lo)*(i+1)/n
        w.model.quad(w.pt(s+a*width, z, out), w.pt(s+b*width, z, out),
                     w.pt(s+b*width, top(b), out), w.pt(s+a*width, top(a), out), tint)


def hood(w, s, z, width, rise, thick, tint, out, n=6):
    """Brick voussoirs over the opening whose crown is at z."""
    for i in range(n):
        a, b = i/n-.5, (i+1)/n-.5
        za, zb = z-rise*4*a*a, z-rise*4*b*b
        w.model.quad(w.pt(s+a*width, za, out), w.pt(s+b*width, zb, out),
                     w.pt(s+b*width, zb+thick, out), w.pt(s+a*width, za+thick, out), tint)


def group(w, s, z, width, h, rise, lights, on, mullion=.3, tint=PIER):
    """Two or three sashes separated by brick piers under one shallow head."""
    pane = ROOM if on else DARK
    if not w.model.detail:
        each = (width-mullion*(lights-1))/lights
        for i in range(lights):
            u = s-width/2+each/2+i*(each+mullion)
            w.panel(u, z, each, h-rise*.6, pane, .05)
        return
    step = (width+mullion)/lights
    each = step-mullion
    for i in range(lights):
        lo = (-width/2+i*step)/width
        hi = lo+each/width
        segment(w, s, z, width, h, rise, FRAME, .03, lo, hi, 2 if rise else 1)
        g = .075/width
        segment(w, s, z+.08, width, h-.16, rise, pane, .055, lo+g, hi-g, 2 if rise else 1)
        w.panel(s+(lo+hi)/2*width, z+h*.53, each, .07, FRAME, .075)
    w.box(s, z-.17, width+.3, .24, .17, STONE, .1)
    if rise:
        hood(w, s, z+h, width+.12, rise, .3, SHADE, .06)


def round_window(w, s, z, width, h, on, sill=True):
    n = 10 if w.model.detail else 5
    if w.model.detail:
        w.arch(s, z, width+.56, h+.28, SHADE, .03, n)
        w.arch(s, z, width, h, FRAME, .05, n)
        if sill:
            w.box(s, z-.17, width+.4, .24, .17, STONE, .1)
    w.arch(s, z+.07, width-.15, h-.14, ROOM if on else DARK, .075, n)
    if w.model.detail:
        w.panel(s, z+h-width/2-.03, width, .07, FRAME, .095)


def shopfront(w, s, width, on):
    m = w.model
    pane = ROOM if on else DARK
    if not m.detail:
        w.panel(s, .6, width, 3.65, pane, .06)
        w.box(s, 4.3, width+.5, 1, .3, SLATE, .5)
        return
    w.panel(s, .45, width, 3.95, FRAME, .03)
    for i in range(3):
        u = s+(i-1)*width/3
        w.panel(u, .62, width/3-.13, 2.5, pane, .055)
        w.panel(u, 3.25, width/3-.13, .97, DARK, .055)
    w.box(s, 4.36, width+.6, 1.15, .24, SLATE, .55)
    w.box(s, 4.6, width+.5, .3, .42, SLATE, .14)
    if on:
        m.light(*w.pt(s, 3.5, .8), 4.2, "ffc27d")


def entrance(w, s):
    m = w.model
    for side in (-1, 1):
        w.box(s+side*2.55, 0, .8, .7, 4.1, SLATE, .35)
    w.box(s, 4.1, 5.9, .8, 1.1, SLATE, .4)
    w.panel(s, .1, 4.3, 4, FRAME, .05)
    w.box(s, 3.95, 5.6, 1.5, .17, "303a45", .95)
    for i in range(4):
        u = s+(i-1.5)*1.02
        w.panel(u, .2, .88, 2.75, ROOM if i in (1, 2) else DARK, .09)
        if m.detail:
            w.panel(u, 3.05, .88, .75, DARK, .09)
    if m.detail:
        for t in (-1.4, 0, 1.4):
            w.box(s+t, 3.9, .22, .22, .05, lit("ffe2b0"), 1.1)
        m.light(*w.pt(s, 3.7, 1.2), 6.5, "ffc98a")


def front(m):
    w = m.wall((X1, Y1), (X0, Y1))
    s = 0
    stops = [0]
    for i, kind in enumerate(KINDS):
        span = SPAN[kind]
        c = s+span/2
        s += span
        stops.append(s)
        lit_up = [busy(0, f, i) for f in range(4)]
        if kind == "W":
            if i > 1:
                shopfront(w, c, 4.1, lit_up[0] or i in (3, 7))
            elif m.detail:   # the two east openings are bricked up
                w.panel(c, .5, 3.9, 3.8, SHADE, .02)
                w.box(c, 4.3, 4.2, .2, .24, STONE, .06)
            group(w, c, 6.55, 3.9, 2.6, .5, 3, lit_up[1], .14)
            group(w, c, 10.75, 3.7, 2.05, 0, 3, lit_up[2], .5)
            group(w, c, 15.35, 3.9, 3, .55, 3, lit_up[3], .42)
            if m.detail:
                w.panel(c, 14.55, 3.7, .55, SHADE, .02)
                for d in (-1, 1):   # stepped brick frame at the second storey
                    w.box(c+d*2.2, 6.2, .22, .13, 3.35, PIER, .065)
                w.box(c, 9.45, 4.62, .13, .24, PIER, .065)
        elif kind == "N":
            round_window(w, c, .55, 1.9, 3.75, lit_up[0], False)
            for d in (-.72, .72):
                round_window(w, c+d, 6.55, .98, 2.45, lit_up[1])
            group(w, c, 10.75, 2.35, 2.05, 0, 2, lit_up[2], .5)
            group(w, c, 15.35, 2.45, 3, .42, 2, lit_up[3], .42)
            if m.detail:
                w.panel(c, 14.55, 2.3, .55, SHADE, .02)
        else:
            entrance(w, c)
            for f, z, h, rise in ((1, 6.55, 2.35, 0), (2, 10.75, 2.05, 0), (3, 15.35, 2.9, .18)):
                for d in (-1.45, 1.45):
                    group(w, c+d, z, 1.15, h, rise, 1, lit_up[f] and d < 0)
            if m.detail:
                w.box(c, 9.55, 2.1, .14, .62, STONE, .07)
    # The replacement door sits in the pier between the closed openings.
    w.panel(WIDE, .1, 1.5, 3.1, FRAME, .24)
    w.panel(WIDE, .2, 1.26, 2.8, DARK, .265)
    # Projecting piers bring the face to the survey line.
    for i, p in enumerate(stops):
        width = 1.05 if i in (0, len(stops)-1) else .8
        at = min(max(p, width/2), w.length-width/2)
        w.box(at, .5, width, .2, 13.1, PIER, .1)
        w.box(at, 14.25, width, .2, 4.95, PIER, .1)
    middle = w.length/2
    w.box(middle, 5.55, w.length, .28, .2, STONE, .14)
    w.box(middle, 13.6, w.length, .32, .65, PIER, .16)
    w.box(middle, 19.2, w.length, .3, DECK-19.2, PIER, .15)
    if m.detail:
        w.box(middle, 13.42, w.length, .22, .18, SHADE, .11)
        n = 82
        for i in range(n):
            w.box((i+.5)*w.length/n, 18.8, .34, .24, .4, PIER, .12)


def plain(m, side, a, b, bays, heads):
    """Lot-line walls with single segmental sashes on every storey."""
    w = m.wall(a, b)
    step = w.length/bays
    for f, (z, h) in enumerate(((1.1, 2.9), (6.5, 2.55), (10.75, 2.15), (15.7, 2.45))):
        for i in range(bays):
            s = (i+.5)*step
            pane = ROOM if busy(side, f, i) else DARK
            if not m.detail:
                w.panel(s, z, 1.65, h-.1, pane, .05)
                continue
            segment(w, s, z, 1.75, h, .2, FRAME, .03, n=4)
            segment(w, s, z+.08, 1.59, h-.16, .17, pane, .055, n=4)
            w.panel(s, z+h*.5, 1.7, .075, FRAME, .075)
            w.box(s, z-.16, 2, .2, .16, STONE, .08)
            if heads:
                hood(w, s, z+h, 1.95, .2, .26, SHADE, .04, 4)


def parapet(m):
    t = .42
    xc, yc = (X0+X1)/2, (Y0+Y1)/2
    face = Y1+.2
    h = PARAPET-DECK
    for x, y, wide, deep in ((xc, face-t/2, X1-X0, t), (xc, Y0+t/2, X1-X0, t),
                             (X0+t/2, (Y0+face)/2, t, face-Y0-2*t),
                             (X1-t/2, (Y0+face)/2, t, face-Y0-2*t)):
        m.box(x, y, DECK, wide, deep, h, BRICK, top=COPING, bottom=False)
        if m.detail:
            along = wide > deep
            m.box(x, y, PARAPET, wide+.1,
                  deep+.1 if along else deep-.1, .1, COPING)
    # The low central gable, rebuilt in the garage conversion.
    y0, y1 = face-t-.07, face+.07
    line = [(-6.6, PARAPET), (-6.6, 21.95), (-5.1, 21.95), (0, 22.95),
            (5.1, 21.95), (6.6, 21.95), (6.6, PARAPET)]
    line = [(x+xc, z) for x, z in line]
    base = (xc, PARAPET)
    for (a, za), (b, zb) in zip(line, line[1:]):
        m.tri((base[0], y1, base[1]), (b, y1, zb), (a, y1, za), PIER)
        m.tri((base[0], y0, base[1]), (a, y0, za), (b, y0, zb), PIER)
        m.quad((a, y1, za), (b, y1, zb), (b, y0, zb), (a, y0, za), COPING)


def top_floor(m):
    ring = rectangle(0, 0, 57.8, 33.2)
    m.prism(ring, DECK, SOFFIT, WALL5, cap=False)
    for k, w in enumerate(m.walls(ring)):
        n = 11 if k % 2 == 0 else 7
        step = w.length/n
        for i in range(n):
            s = (i+.5)*step
            pane = ROOM if busy(k+4, 4, i) else DARK
            wide = step-.75
            if m.detail:
                w.panel(s, 22.1, wide, 3.15, FRAME, .03)
                w.panel(s, 22.2, wide-.14, 2.95, pane, .055)
                for j in range(1, 5):
                    w.panel(s+wide*(j/5-.5), 22.1, .07, 3.15, FRAME, .075)
                w.panel(s, 24.2, wide, .07, FRAME, .08)
            else:
                w.panel(s, 22.2, wide, 2.95, pane, .05)
    # A thin overhanging roof with a tapered soffit.
    eave = rectangle(0, 0, 60.4, 35.66)
    m.sides(ring, SOFFIT-.08, eave, 26.5, FASCIA)
    m.prism(eave, 26.5, ROOFTOP, FASCIA, cap=ROOF)


def plant(m):
    for x0, x1, y0, y1, top, fan in PLANT:
        x, y, wx, wy = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
        low = ROOFTOP+(.3 if m.detail else 0)
        m.box(x, y, low, wx, wy, top-low, UNIT, bottom=False)
        if not m.detail:
            continue
        m.box(x, y, ROOFTOP, wx-.3, wy-.3, .3, FAN, top=False, bottom=False)
        if not fan:
            continue
        long, short = max(wx, wy), min(wx, wy)
        spots = ([(-.8, -short*.24), (-.8, short*.24), (.8, -short*.24), (.8, short*.24)] if fan == 2
                 else [(fan*(long/2-.75-1.15*i), d*short*.24) for i in range(3) for d in (-1, 1)])
        for u, v in spots:
            px, py = (x+u, y+v) if wx > wy else (x+v, y+u)
            m.column(px, py, top, .42, .07, UNIT, 10, cap=FAN)
        if fan != 2:
            for i in range(1, 5):   # access panel joints
                u = (i/5-.5)*long
                if wx > wy:
                    m.box(x+u, y, low+.12, .05, wy+.05, top-low-.3, "b9bbb6", top=False, bottom=False)
                else:
                    m.box(x, y+u, low+.12, wx+.05, .05, top-low-.3, "b9bbb6", top=False, bottom=False)
    if not m.detail:
        return
    # Smaller pieces seen in the 2025 overhead photograph, placed by eye.
    m.box(-12.6, 5.6, ROOFTOP, 1.5, 1.5, 1.2, UNIT, bottom=False)
    for x, y, r, h in ((-9.1, -.9, .55, .9), (13.9, -.6, .5, .8), (9.2, 9.3, .55, .8),
                       (6.8, 6.6, .55, .8), (-25.4, 4.2, .3, .5), (18.6, 10.2, .4, .5),
                       (-4.7, 13.2, .5, .5), (-19, 13.2, .4, .5)):
        m.column(x, y, ROOFTOP, r, h, UNIT, 9, cap="aeb3b2")
    for i in range(8):               # ring of small condensers
        a = tau*i/8
        m.box(9.7+1.9*sin(a), -8.6+1.9*sin(a+pi/2), ROOFTOP, .85, .55, .85, UNIT, -a, bottom=False)
    for y in (-17.2, -15.6):         # steel dunnage by the rear ledge
        m.box(-18.6, y, ROOFTOP+.35, 7.6, .16, .2, FASCIA)
    for i in range(6):
        m.box(-22.2+i*1.44, -16.4, ROOFTOP+.36, .14, 1.45, .18, FASCIA)
        m.box(-22.2+i*1.44, -15.6, ROOFTOP, .14, .14, .35, FASCIA)


def build(m):
    shell = [(X0, Y0), (X1, Y0), (X1, Y1), (X0, Y1)]
    m.prism(shell, -1, DECK, BRICK, cap=ROOF)
    if m.detail:
        for i, w in enumerate(m.walls(shell)):
            if i != 2:
                w.box(w.length/2, -.6, w.length, .1, 1.1, GRANITE, .05)
                continue
            side = (w.length-4.3)/2      # leave the central doors clear
            for s in (side/2, w.length-side/2):
                w.box(s, -.6, side, .1, 1.1, GRANITE, .05)
    front(m)
    plain(m, 1, (X0, Y1), (X0, Y0), 10, True)
    plain(m, 2, (X1, Y0), (X1, Y1), 10, False)
    plain(m, 3, (X0, Y0), (X1, Y0), 16, False)
    parapet(m)
    top_floor(m)
    plant(m)
