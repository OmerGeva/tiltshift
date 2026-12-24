"""Sutton Hall · Austin, Texas."""
from math import cos, pi, sin
from art import ashlar, brick, clay, glass, metal, rectangle, warm
from details import hip, roundel

PLACE = {'name': 'Sutton Hall',
 'at': [-97.7408073, 30.2849697],
 'angle': -4.77,
 'group': 'attraction',
 'view': [0, 0, 8, 19.15, 50, -148],
 'detail': 67,
 'replace': [[0, 0, 3, 3]],
 'anchor': [0, 0, 22]}

# Measured roof edge, and walls set back under the broad eaves.
ROOF_W, ROOF_D = 62.5, 24.5
W, D = 57.9, 19.9
BASE, BELT, EAVE, RIDGE = -1.6, 5.3, 14.65, 20.4
BAY, END_BAY = 3.65, 3.2

STONE, PALE, CREAM = ashlar("e3d5b4"), "efe2c2", "f0e1b8"
BRICK, TIMBER, SASH = brick("c99a62"), "5f4030", "70483a"
BLUE, IRON = "6687b8", metal("3f7d66")
DARK, DUSK, LIT = glass("33424b"), glass("57403a"), warm("6d5b45")
TILE = clay("b9553c")


def pane(side, floor, bay):
    """The same few occupied rooms at both scales."""
    k = (side*37+floor*17+bay*bay*5+bay*11) % 19
    return LIT if k in (2, 7, 11) else DUSK if k % 4 == 1 else DARK


def bars(f, s, z, w, h, out):
    for dx in (-.21*w, .21*w):
        f.panel(s+dx, z, .085, h, SASH, out)
    f.panel(s, z+h*.5, w, .1, SASH, out+.01)


def arched(f, s, tint):
    """Ground-floor window with a stone sill, close to the pavement."""
    d = f.model.detail
    if d:
        f.arch(s, .95, 2.24, 3.02, SASH, .04, 8)
        f.box(s, .78, 2.4, .3, .17, PALE, .06)
    f.arch(s, 1.04, 2.02, 2.82, tint, .07, 8 if d else 4)
    if d:
        bars(f, s, 1.04, 2.02, 2.05, .1)


def door(f, s):
    d = f.model.detail
    f.arch(s, -.2, 2.24, 4.15, SASH, .04, 8 if d else 4)
    f.panel(s, -.2, 2.0, 2.95, "6f9ba0", .08)
    if d:
        f.panel(s, -.2, .06, 2.95, "48696d", .11)
        for i in (-1, 1):
            f.panel(s+.5*i, 1.45, .7, 1.1, DARK, .11)
        for i in range(1, 6):
            a = pi*i/6
            f.model.beam(f.pt(s, 2.84, .1), f.pt(s+.92*cos(a), 2.84+.92*sin(a), .1), .03, "a2805e", 3)


def middle(f, s, tint, lattice=True):
    d = f.model.detail
    f.panel(s, 6.05, 1.8, 2.75, SASH if d else tint, .04)
    if d:
        f.panel(s, 6.13, 1.62, 2.59, tint, .07)
        bars(f, s, 6.13, 1.62, 2.59, .1)
    if lattice:
        f.panel(s, BELT+.17, 1.8, .48, BLUE, .05)
        if d:
            f.box(s, 5.95, 1.94, .24, .1, PALE, .05)
            roundel(f, s, BELT+.41, .19, PALE, CREAM, .08, .05, 8)
            for i in (-1, 1):
                for j in (0, 1):
                    a, b = s+i*(.25+.3*j), s+i*(.55+.3*j)
                    f.model.beam(f.pt(a, BELT+.19, .08), f.pt(b, BELT+.63, .08), .022, CREAM, 3)
                    f.model.beam(f.pt(a, BELT+.63, .08), f.pt(b, BELT+.19, .08), .022, CREAM, 3)


def balcony(f, s):
    f.box(s, 9.86, 1.95, .72, .09, IRON, .4)
    if not f.model.detail:
        return
    f.box(s, 10.68, 1.95, .05, .05, IRON, .73)
    for i in (-1, 1):
        f.box(s+.95*i, 10.68, .05, .7, .05, IRON, .38)
        f.model.beam(f.pt(s+.8*i, 9.35, .06), f.pt(s+.8*i, 9.86, .68), .03, IRON, 3)
    for i in range(8):
        f.panel(s-.95+1.9*i/7, 9.95, .04, .74, IRON, .74)


def upper(f, s, tint):
    d = f.model.detail
    f.panel(s, 9.95, 1.62, 2.72, SASH if d else tint, .16)
    if d:
        f.panel(s, 10.0, 1.46, 2.6, tint, .19)
        bars(f, s, 10.0, 1.46, 2.6, .22)
    balcony(f, s)


def pilasters(f, centres, pitch):
    """Pale terracotta wall between the upper windows."""
    a, b = centres[0]-pitch/2, centres[-1]+pitch/2
    f.box((a+b)/2, 9.55, b-a, .3, .34, PALE, .02)
    f.panel((a+b)/2, 9.6, b-a, .16, BLUE, .19)
    f.panel((a+b)/2, 9.89, b-a, 2.98, CREAM, .12)
    if not f.model.detail:
        return
    for i in range(len(centres)+1):
        s = a+i*pitch
        for dx in (-.56, .56):
            if a <= s+dx <= b:
                f.box(s+dx, 9.89, .3, .16, 2.8, PALE, .17)
                f.box(s+dx, 12.69, .42, .26, .18, PALE, .17)
        f.panel(s, 9.5, .3, .3, "c69b45", .23)


def aedicule(f, s):
    """The framed second-floor bay that marks each end pavilion."""
    for i in (-1, 1):
        f.box(s+1.18*i, BELT+.1, .34, .4, 3.7, CREAM, .1)
    f.box(s, 9.02, 3.1, .62, .3, PALE, .16)
    f.panel(s, 9.32, 1.7, .5, PALE, .08)
    if f.model.detail:
        f.box(s, 8.8, 2.7, .42, .22, BLUE, .1)
        f.panel(s, BELT+.15, 1.8, .5, "d8c184", .06)
        roundel(f, s, 9.57, .22, BLUE, CREAM, .12, .06, 8)


def loggia(m, f, first, count):
    """Three open arches in front of a recessed south entry."""
    r, spring, n = 1.27, 2.85, 10 if m.detail else 6
    depth = .75
    for i in range(count):
        s = first+i*BAY
        for level, sign in ((0, 1), (-depth, -1)):
            points = [(s+r*cos(pi*j/n), spring+r*sin(pi*j/n)) for j in range(n+1)]
            for (a, za), (b, zb) in zip(points, points[1:]):
                q = [f.pt(b, zb, level), f.pt(a, za, level), f.pt(a, BELT, level), f.pt(b, BELT, level)]
                m.quad(*(q if sign > 0 else q[::-1]), STONE)
                if sign > 0:
                    m.quad(f.pt(a, za, 0), f.pt(b, zb, 0), f.pt(b, zb, -depth), f.pt(a, za, -depth), PALE)
    side = BAY/2-r
    for i in range(count+1):
        s = first-BAY/2+i*BAY
        lo = 0 if i == 0 else -side
        hi = 0 if i == count else side
        f.box(s+(lo+hi)/2, BASE, hi-lo, depth, BELT-BASE, STONE, -depth/2)
        f.box(s+(lo+hi)/2, -.25, hi-lo+.08, .1, .55, PALE, .05)


def lantern(f, s):
    m = f.model
    f.box(s, 2.95, .34, .34, .75, IRON, .42)
    f.box(s, 3.05, .2, .38, .5, warm("d9b777"), .42)
    if m.detail:
        m.beam(f.pt(s, 2.35, .05), f.pt(s, 2.95, .4), .05, IRON, 4)
        for dx in (-.28, 0, .28):
            m.beam(f.pt(s+dx*.4, 3.7, .42), f.pt(s+dx, 4.35, .42), .035, IRON, 3, .01)
    m.light(*f.pt(s, 3.2, .75), 4.6, "ffcc88")


def build(m):
    plan = rectangle(0, 0, W, D)
    bays = [W/2+(i-5)*BAY for i in range(11)]
    a, b = -1.5*BAY, 1.5*BAY
    y, back = -D/2, -D/2+4.1
    # Stone ground floor, notched for the south loggia.
    ground = [(-W/2, y), (a, y), (a, back), (b, back), (b, y), (W/2, y), (W/2, D/2), (-W/2, D/2)]
    m.prism(ground, BASE, BELT, STONE, cap=False)
    m.box(0, (y+back)/2, -.3, b-a, back-y, .42, "a8604a", bottom=False)
    m.quad((a, back, BELT-.35), (b, back, BELT-.35), (b, y+.75, BELT-.35), (a, y+.75, BELT-.35), "5c7ba0")
    m.prism(plan, BELT, EAVE, BRICK, cap=False)
    loggia(m, m.wall(plan[0], plan[1]), bays[4], 3)
    inner = m.wall((a, back), (b, back))
    door(inner, inner.length/2)
    for i in (-1, 1):
        arched(inner, inner.length/2+i*BAY, LIT)
    m.light(0, y+2.2, 3.7, 6.2, "ffc985")

    for k, f in enumerate(m.walls(plan)):
        long = k % 2 == 0
        run = bays if long else [D/2+(i-2)*END_BAY for i in range(5)]
        ends = [4.45, W-4.45] if long else []
        half = f.length/2
        # Continuous courses return around all four corners.
        f.box(half, BELT-.62, f.length+.36, .18, .3, PALE, .09)
        f.box(half, BELT-.2, f.length+.62, .31, .32, PALE, .155)
        f.box(half, 12.87, f.length+.44, .22, .42, CREAM, .11)
        f.panel(half, 13.29, f.length, EAVE-13.29, "d9d3bd", .06)
        if k != 0:
            f.box(half, BASE, f.length+.2, .1, 1.95, PALE, .05)
        else:
            for s, w in ((half+a/2-W/4, W/2+a), (half+b/2+W/4, W/2-b)):
                f.box(s, BASE, w, .1, 1.95, PALE, .05)

        for i, s in enumerate(run):
            open_bay = k == 0 and i in (4, 5, 6)
            entry = (k == 2 and i in (5, 10)) or (not long and i == 2)
            if entry:
                door(f, s)
            elif not open_bay:
                arched(f, s, pane(k, 0, i))
            framed = not long and i == 2
            middle(f, s, pane(k, 1, i), not framed)
            if framed:
                aedicule(f, s)
        pilasters(f, run, BAY if long else END_BAY)
        for i, s in enumerate(run):
            upper(f, s, pane(k, 2, i))
        for i, s in enumerate(ends):
            arched(f, s, pane(k, 0, 20+i))
            middle(f, s, pane(k, 1, 20+i), False)
            aedicule(f, s)
            f.panel(s, 9.89, 2.7, 2.98, CREAM, .1)
            upper(f, s, pane(k, 2, 20+i))
            if m.detail:
                for j in (-1, 1):
                    f.box(s+1.12*j, 9.89, .34, .18, 2.98, PALE, .17)
        if long:
            for s in (bays[0]-BAY/2-.35, bays[-1]+BAY/2+.35):
                f.box(s, BELT+.12, .5, .1, 12.87-BELT-.12, BRICK, .05)
        if k == 0 or k == 2:
            for i in (-1, 1):
                lantern(f, half+i*BAY/2)
        if k == 0:
            # Terracotta shield above the old main entrance, left blank.
            f.panel(half, 8.95, 2.7, .68, PALE, .1)
            if m.detail:
                roundel(f, half, 9.28, .32, CREAM, "d3b064", .15, .07, 10)

        # Deep timber rafters and the blue and gold panels between them.
        n = 34 if long else 12
        for i in range(n+1):
            s = 0 if n == 0 else f.length*i/n
            if m.detail:
                f.box(s, EAVE-.42, .2, 2.0, .38, TIMBER, 1.02)
                if i < n:
                    c = s+f.length/n/2
                    f.box(c, 13.42, 1.05, .1, .72, BLUE if i % 2 else "e7dfc8", .08)
                    if i % 2:
                        roundel(f, c, 13.78, .28, CREAM, PALE, .15, .08, 8)
                    p = [f.pt(c-.42, EAVE-.03, .55), f.pt(c-.42, EAVE-.03, 1.75),
                         f.pt(c+.42, EAVE-.03, 1.75), f.pt(c+.42, EAVE-.03, .55)]
                    m.quad(*p[::-1], "b9a263")
        if m.detail:
            spots = (bays[0]-BAY/2-.9, bays[3]+BAY/2, bays[7]-BAY/2, bays[-1]+BAY/2+.9) if long else (1.2, D-1.2)
            for s in spots:
                f.box(s, -.2, .15, .16, 12.9, TIMBER, .3)
                m.beam(f.pt(s, 12.6, .3), f.pt(s, EAVE-.05, 2.0), .08, TIMBER, 4)

    # Broad hipped tile roof.
    m.box(0, 0, EAVE, ROOF_W, ROOF_D, .24, TIMBER, top=False)
    z = EAVE+.24
    rise = RIDGE-z
    hip(m, 0, 0, z, ROOF_W, ROOF_D, rise, TILE)
    ridge = (ROOF_W-ROOF_D)/2
    m.wire((-ridge, 0, RIDGE), (ridge, 0, RIDGE), .15, "cf7b57")
    for i in (-1, 1):
        for j in (-1, 1):
            m.wire((i*ridge, 0, RIDGE), (i*ROOF_W/2, j*ROOF_D/2, z), .13, "cf7b57")

    # Long studio monitor on the north slope. Its shallow glass roof meets
    # the tiles just below the ridge and ends in an upright glazed face.
    x0, x1, lo, hi, head, sill = -18, 20, 1.4, 8.0, 19.75, 18.65
    foot = RIDGE-rise*hi/(ROOF_D/2)-.05
    frame, skylight = metal("8c9aa2"), glass("4d6273")
    m.quad((x0, lo, head), (x1, lo, head), (x1, hi, sill), (x0, hi, sill), skylight)
    m.tri((x1, lo, head), (x1, hi, foot), (x1, hi, sill), "8d8c86")
    m.tri((x0, lo, head), (x0, hi, sill), (x0, hi, foot), "8d8c86")
    f = m.wall((x1, hi), (x0, hi))
    f.panel(f.length/2, foot, f.length, sill-foot, skylight, 0)
    f.box(f.length/2, sill-.08, f.length+.3, .22, .16, frame, .05)
    n = 19
    step = f.length/n
    for i in (2, 3, 8, 13, 16):
        f.panel((i+.5)*step, foot+.45, step-.2, sill-foot-.65, LIT, .05)
    if m.detail:
        f.panel(f.length/2, foot, f.length, .35, "8d8c86", .06)
        for i in range(n+1):
            u = x1-i*step
            f.panel(min(max(i*step, .06), f.length-.06), foot, .1, sill-foot, frame, .09)
            m.beam((u, lo, head+.04), (u, hi, sill+.04), .05, frame, 3)
        v, z1 = (lo+hi)/2, (head+sill)/2
        m.beam((x0, v, z1+.04), (x1, v, z1+.04), .05, frame, 3)
    for u in (-14, 13.2):
        m.box(u, 0, RIDGE-1, 1.5, 1.9, 2.7, "ddd8cc", bottom=False)
        m.box(u, 0, RIDGE+1.7, 1.75, 2.15, .18, "c2bcae")
    if m.detail:
        # Plain stone benches under the south windows.
        with m.drape():
            for i in (0, 1, 2, 3, 7, 8, 9, 10):
                x = bays[i]-W/2
                m.box(x, y-.5, .4, 2.0, .5, .13, PALE)
                for j in (-1, 1):
                    m.box(x+.72*j, y-.5, 0, .26, .42, .4, STONE, top=False, bottom=False)
