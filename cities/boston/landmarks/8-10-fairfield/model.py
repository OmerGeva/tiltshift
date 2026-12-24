"""8–10 Fairfield Street, a mirrored pair of 1879–80 houses by Sturgis and
Brigham behind one shared entrance arch. Local +X runs from the street to the
rear and +Y north to the alley. The plan, eaves, deck, ridges, dormers,
penthouse and chimney follow Boston 3D. Facade spacing is estimated by eye.
"""
from math import sin, cos, pi, sqrt
from art import brick, ashlar, shingle, metal, glass, warm, rectangle

W, N, S = -6.15, 9.07, -9.3            # street front, alley side, party wall
EAVE, DECK, RIDGE = 13.7, 17.7, 18.6
BACK = -4.41                           # top of the front slope
MID = -.58                             # centre of the entrance bay

PLACE = dict(name="8–10 Fairfield Street", at=[-71.08312357, 42.35199657], angle=19.328,
             group="building", view=[0, -.4, 8.2, 20.05, 57, 104], detail=74,
             anchor=[0, 0, 21.4],
             # The old flat slab carries this address but also spans other lots.
             # Its anchor sits in the light court behind No. 10.
             replace=[[7.71, -1.51, 1, 1]],
             # The connected row stays. Only the pair is clipped out of it.
             buildingCut=[[(-6.8, 1.92), (8.26, 1.92), (8.26, 9.6), (-6.8, 9.6)],
                          [(-6.8, -3.72), (6.28, -3.72), (6.28, 1.92), (-6.8, 1.92)],
                          [(-6.8, -9.36), (5.42, -9.36), (5.42, -3.72), (-6.8, -3.72)]])

BRICK = brick("ad5644")
SHADE = brick("8d4437")
STONE = ashlar("b39478")
CARVED = "9c7e65"
BASE = "4c4a4b"
SLATE = shingle("87958f")
COPPER = metal("7c9d90")
TAR = "62676a"
FRAME = "2f3436"
IRON = "2b2e30"
DARK = glass("414c55")
LIGHT = warm("59636a")

FULL = [(W, S), (5.25, S), (5.25, -3.54), (6.11, -3.54), (6.11, 2.1), (8.1, 2.1), (8.1, N), (W, N)]
PORCH = [(W, MID+2.1), (-4.05, MID+2.1), (-4.05, MID-2.1), (W, MID-2.1)]


def f(y):
    """Distance along the street wall, walking north to south."""
    return N-y


def bow(w, s, z, width, h, rise, paint, out, n=8):
    """An opening with a shallow segmental head."""
    n = n if w.model.detail else 4
    r = (width*width/4+rise*rise)/(2*rise)
    top = [(s-width/2+width*i/n) for i in range(n+1)]
    top = [(u, z+h-r+sqrt(max(0, r*r-(u-s)**2))) for u in top]
    for (a, p), (b, q) in zip(top, top[1:]):
        w.model.quad(w.pt(a, z, out), w.pt(b, z, out), w.pt(b, q, out), w.pt(a, p, out), paint)


def pane(w, s, z, width, h, on=False, rise=0, lights=1, sill=True):
    """Dark painted sash. Rooms keep the same light at both scales."""
    fill = LIGHT if on else DARK
    def face(wd, ht, z0, paint, out):
        if rise:
            bow(w, s, z0, wd, ht, rise, paint, out)
        else:
            w.panel(s, z0, wd, ht, paint, out)
    if not w.model.detail:
        split = on and lights > 1
        face(width, h, z, DARK if split else fill, .06)
        if split:
            u = (lights//2-(lights-1)/2)*width/lights
            w.panel(s+u, z+.1, width/lights-.12, h-.15-rise, fill, .1)
        return
    face(width+.3, h+.2, z-.05, SHADE, .03)
    face(width, h, z, FRAME, .06)
    span = (width-.1)/lights
    for i in range(lights):
        u = s+(i-(lights-1)/2)*span
        wd = span-.12
        top = h-.1-rise*(1.05 if lights == 1 else 1)
        # One bright room does not spread over the whole window group.
        paint = fill if i == lights//2 or not on else DARK
        w.panel(u, z+.1, wd, top*.5-.1, paint, .1)
        w.panel(u, z+.05+top*.5, wd, top*.5-.05, paint, .1)
        if wd > .5:
            w.panel(u, z+.05+top*.5, .04, top*.5-.05, FRAME, .125)
    if sill:
        w.box(s, z-.17, width+.36, .3, .17, STONE, .1)


def shell(m):
    # The base is notched for the porch. Upper floors bridge across it.
    m.prism(FULL+PORCH, 0, 6.3, BRICK, cap=False)
    m.prism(FULL, 6.3, EAVE, BRICK, cap=False)
    w = m.wall((W, N), (W, S))
    n = 14 if m.detail else 6
    c, r, spring = f(MID), 2.1, 4.05
    def arch(i, out=0):
        a = pi*i/n
        return w.pt(c-r*cos(a), spring+1.95*sin(a), out)
    for i in range(n):
        a, b = arch(i), arch(i+1)
        m.quad(a, b, (b[0], b[1], 6.3), (a[0], a[1], 6.3), BRICK)
        a, b, d, e = arch(i), arch(i, -.42), arch(i+1, -.42), arch(i+1)
        m.quad(a, b, d, e, SHADE)
    m.quad((W, MID+2.1, 6.02), (-4.05, MID+2.1, 6.02), (-4.05, MID-2.1, 6.02), (W, MID-2.1, 6.02), SHADE)
    m.box(-4.98, MID, .02, 1.84, 4.18, 1.78, STONE)
    steps = 7 if m.detail else 3
    for i in range(steps):
        d = 1.55*(steps-i)/steps
        m.box(-5.9-d/2, MID+.62, 0, d, 1.95, 1.8*(i+1)/steps, STONE, bottom=False)
    back = m.wall((-4.05, MID+2.1), (-4.05, MID-2.1))
    for k, side in enumerate((-1, 1)):
        pane(back, 2.1+side*1.1, 2.6, .62, 2.35, k == 0, sill=False)
        back.panel(2.1+side*.0, 2.5, .9, 2.3, SHADE, .02)
    # The two front doors face one another across the landing.
    for wall in (m.wall((W, MID+2.1), (-4.05, MID+2.1)), m.wall((-4.05, MID-2.1), (W, MID-2.1))):
        wall.panel(1.05, 1.82, 1.15, 2.6, "3f2c27", .04)
    if m.detail:
        for side in (-1, 1):
            m.box(-5.65, MID+side*1.36, 1.8, .2, .2, 3.35, BRICK)
            m.box(-5.65, MID+side*1.36, 2.75, .28, .28, .14, STONE)
        for y in (MID-.4, MID+1.64):
            m.beam((W-1.28, y, 1.2), (W+.2, y, 2.75), .035, IRON, 4)
            for i in range(4):
                x = W-1.28+i*.45
                m.beam((x, y, .28+i*.45), (x, y, 1.2+i*.47), .025, IRON, 3)
        w.panel(f(MID-1.42), .1, 1.05, 1.35, IRON, .06)
    m.light(-5.2, MID, 4.6, 3.6, "ffc07c")


def street(m):
    w = m.wall((W, N), (W, S))
    for a, b in ((N, MID+2.1), (MID-2.1, S)):
        w.box(f((a+b)/2), 0, a-b, .12, .5, BASE, .03)
    # Stone courses. The cornice wraps to the alley chimney.
    w.box(f((N+S)/2), 13.28, N-S, .5, .22, STONE, .2)
    w.box(f((N+S)/2), 13.5, N-S, .72, .2, CARVED, .3)
    w.box(f((N+S)/2), 12.72, N-S, .14, .12, STONE, .04)
    w.box(f(MID), 6.42, 5.15, .5, .26, STONE, .2)
    w.box(f(MID), 7.05, 5.0, .16, .12, STONE, .05)
    if m.detail:
        for i in range(17):
            w.box(f(MID)+(i-8)*.29, 6.27, .14, .32, .16, CARVED, .14)
        for y in (1.98, -3.14):
            w.box(f(y), .5, .32, .16, 12.7, BRICK, .05)
    # North house: paired openings. South house: broad triple windows.
    for c, triple in ((5.55, False), (-6.2, True)):
        s = f(c)
        pane(w, s, 2.75, 3.15, 3.1, triple, rise=.72, lights=3)
        if m.detail:
            w.panel(s, 5.0, 3.05, .09, FRAME, .13)
        for u in (-.95, .95):
            pane(w, s+u, .62, 1.15, 1.0, u < 0 and not triple, rise=.25, sill=False)
        w.box(s, 6.72, 3.95, .42, .3, STONE, .16)
        w.box(s, 12.12, 3.95, .5, .26, STONE, .2)
        w.box(s, 12.38, 3.6, .3, .16, CARVED, .12)
        if m.detail:
            w.panel(s, 12.52, 1.5, .28, CARVED, .13)
            w.box(s, 12.72, .85, .22, .26, STONE, .1)
        if triple:
            pane(w, s, 7.12, 3.1, 1.95, False, lights=3)
            pane(w, s, 9.95, 3.1, 1.95, True, lights=3)
            pane(w, s, 14.25, 1.85, 1.55, False, lights=2)
        else:
            for u in (-1.27, 1.27):
                pane(w, s+u, 7.12, 1.12, 2.0, u > 0)
                pane(w, s+u, 9.95, 1.12, 1.95, False)
            w.panel(s, 10.05, .85, 1.75, SHADE, .025)
            for u in (-.55, .55):
                pane(w, s+u, 14.25, .82, 1.6, u < 0)
    # Narrow stair windows and shallow stone balconies between the gables.
    for k, y in enumerate((.87, -1.48)):
        s = f(y)
        if m.detail:
            w.arch(s, 7.25, 1.12, 2.1, STONE, .03, 8)
            w.arch(s, 7.3, .84, 1.88, FRAME, .06, 8)
        w.arch(s, 7.36, .7, 1.74, LIGHT if k else DARK, .1, 6 if m.detail else 3)
        pane(w, s, 9.9, .98, 2.1, k == 0, sill=False)
        w.box(s, 12.06, 1.25, .2, .32, CARVED, .07)
        n = 9 if m.detail else 4
        for r1, z1, r2, z2 in ((.18, 9.0, .62, 9.42), (.62, 9.42, .8, 9.78)):
            for i in range(n):
                a, b = pi*i/n, pi*(i+1)/n
                m.quad(w.pt(s-r1*cos(a), z1, r1*sin(a)), w.pt(s-r1*cos(b), z1, r1*sin(b)),
                       w.pt(s-r2*cos(b), z2, r2*sin(b)), w.pt(s-r2*cos(a), z2, r2*sin(a)), STONE)
        for i in range(n):
            a, b = pi*i/n, pi*(i+1)/n
            p, q = [w.pt(s-.8*cos(t), 9.78, .8*sin(t)) for t in (a, b)]
            m.tri(w.pt(s, 9.78, 0), p, q, STONE)
            if m.detail:
                up = lambda v: (v[0], v[1], 10.58)
                m.beam(up(p), up(q), .035, IRON, 4)
                m.beam(p, up(p), .025, IRON, 3)


def gable(m, y, k):
    """A stepped, curved Dutch parapet with a carved block and round crown."""
    side = [(3.5, 13.7), (3.44, 14.12), (3.02, 14.4), (2.6, 14.92), (2.3, 15.55),
            (2.02, 16.15), (1.62, 16.6), (1.48, 16.72), (1.48, 17.52), (1.16, 17.56)]
    n = 6 if m.detail else 3
    side = [(a*k, z) for a, z in side]
    side += [(1.16*k*cos(pi*i/2/n), 17.56+1.34*sin(pi*i/2/n)) for i in range(1, n+1)]
    x, b = W-.02, W+.42
    for (p, z), (q, t) in zip(side, side[1:]):
        paint = STONE if 16.7 < z < 17.5 else BRICK
        m.quad((x, y+p, z), (x, y-p, z), (x, y-q, t), (x, y+q, t), paint)
        m.quad((b, y-p, z), (b, y+p, z), (b, y+q, t), (b, y-q, t), SHADE)
        for d in (1, -1):
            # Pale coping projects slightly beyond the brick face.
            e = [(x-.13, y+d*p, z), (b+.05, y+d*p, z), (b+.05, y+d*q, t), (x-.13, y+d*q, t)]
            if d < 0:
                e.reverse()
            m.quad(*e, STONE)
            if m.detail:
                o = .15
                e = [(x-.13, y+d*p, z), (x-.13, y+d*q, t),
                     (x-.13, y+d*max(0, q-o), t-(.15 if q < .3*k else 0)), (x-.13, y+d*max(0, p-o), z)]
                if d < 0:
                    e.reverse()
                m.quad(*e, STONE)
    w = m.wall((W, N), (W, S))
    s = f(y)
    w.box(s, 16.62, 3.25*k, .42, .16, STONE, .14)
    w.box(s, 17.44, 3.25*k, .46, .16, STONE, .16)
    m.column(W+.2, y, 18.88, .13, .42, CARVED, 6, .05)
    if m.detail:
        for u in (-.7, .7):
            w.panel(s+u*k, 16.86, 1.05*k, .44, CARVED, .07)
        for u in (-1, 1):
            m.column(W+.18, y+u*3.3*k, 14.1, .16, .5, STONE, 6, .06)


def roof(m):
    ys = -6.12
    north, south, low = 5.56, ys, -3.12
    a = (BACK, 4.94)
    q = (BACK, -5.08)
    x = W+.06
    # Front mansard and the roofs that run back from the two gables.
    m.quad((x, 2.01, EAVE), (x, low, EAVE), (*q, DECK), (*a, DECK), SLATE)
    m.tri((x+.3, north, RIDGE), (x, 2.01, EAVE), (*a, DECK), SLATE)
    m.quad((8.1, N, EAVE), (x, N, EAVE), (x+.3, north, RIDGE), (8.1, north, RIDGE), SLATE)
    m.quad((*a, DECK), (8.1, 4.94, DECK), (8.1, north, RIDGE), (x+.3, north, RIDGE), SLATE)
    peak, end = (x+.3, south, RIDGE-.1), (-1.45, south, RIDGE-.1)
    m.tri((x, low, EAVE), peak, (*q, DECK), SLATE)
    m.quad(peak, end, (-1.45, -5.08, DECK), (*q, DECK), SLATE)
    m.tri((x, S, EAVE), (BACK, S, DECK), (BACK, -7.1, DECK), SLATE)
    m.tri((x, S, EAVE), (BACK, -7.1, DECK), peak, SLATE)
    m.quad((BACK, -7.1, DECK), (-1.45, -7.1, DECK), end, peak, SLATE)
    m.tri((-1.45, -7.1, DECK), (-1.45, -5.08, DECK), end, SLATE)
    m.cap([(BACK, S), (5.25, S), (5.25, -3.54), (6.11, -3.54), (6.11, 2.1), (8.1, 2.1),
           (8.1, 4.94), (BACK, 4.94)], DECK, TAR)
    # Masonry ends between the eave and the deck.
    m.quad((x, S, EAVE), (5.25, S, EAVE), (5.25, S, DECK), (BACK, S, DECK), BRICK)
    rear = [(5.25, S), (5.25, -3.54), (6.11, -3.54), (6.11, 2.1), (8.1, 2.1), (8.1, 4.94)]
    for p, r in zip(rear, rear[1:]):
        m.quad((*p, EAVE), (*r, EAVE), (*r, DECK), (*p, DECK), BRICK)
    m.quad((8.1, 4.94, EAVE), (8.1, N, EAVE), (8.1, north, RIDGE), (8.1, 4.94, DECK), BRICK)
    # Weathered copper marks the slope break and the alley gutter.
    m.box(BACK, (4.2-4.4)/2, DECK-.1, .3, 6.6, .3, COPPER)
    m.box(1.0, N+.08, EAVE-.18, 14.2, .34, .24, COPPER)
    m.box(1.0, north, RIDGE-.05, 14.0, .2, .14, COPPER)
    # Party-wall upstand toward No. 12.
    m.box(.45, S+.16, DECK, 9.6, .3, .3, CARVED)
    for y, k in ((5.55, 1), (ys, .89)):
        gable(m, y, k)


def dormer(m, wall, s, z, width, eave, peak, reach, stone, on):
    """A gabled dormer, open to its own roof slope behind."""
    h = width/2
    cheek = CARVED if stone else BASE
    def p(u, z, d):
        return wall.pt(s+u, z, d)
    front = .06
    m.quad(p(-h, z, front), p(h, z, front), p(h, eave, front), p(-h, eave, front), BRICK if stone else BASE)
    m.tri(p(-h, eave, front), p(h, eave, front), p(0, peak, front), STONE if stone else BASE)
    m.quad(p(-h, z, -reach), p(-h, z, front), p(-h, eave, front), p(-h, eave, -reach), cheek)
    m.quad(p(h, z, front), p(h, z, -reach), p(h, eave, -reach), p(h, eave, front), cheek)
    o = .12
    m.quad(p(-h-o, eave-.08, front+o), p(0, peak+.06, front+o), p(0, peak+.06, -reach), p(-h-o, eave-.08, -reach), SLATE)
    m.quad(p(0, peak+.06, front+o), p(h+o, eave-.08, front+o), p(h+o, eave-.08, -reach), p(0, peak+.06, -reach), SLATE)
    fill = LIGHT if on else DARK
    wd = width-.75
    if m.detail:
        wall.panel(s, z+.3, wd+.16, eave-z-.42, FRAME, front+.03)
        wall.panel(s, z+.38, wd, (eave-z-.6)*.48, fill, front+.06)
        wall.panel(s, z+.42+(eave-z-.6)*.5, wd, (eave-z-.6)*.48, fill, front+.06)
        rim = STONE if stone else COPPER
        for a, b in ((-h-.1, 0), (0, h+.1)):
            za, zb = (eave, peak+.05) if a < 0 else (peak+.05, eave)
            m.beam(p(a, za, front+.12), p(b, zb, front+.12), .08, rim, 4)
        if stone:
            wall.box(s, eave-.1, width+.15, .26, .16, STONE, front+.08)
            wall.panel(s, eave+.14, width*.34, .26, CARVED, front+.03)
    else:
        wall.panel(s, z+.35, wd, eave-z-.55, fill, front+.04)


def alley(m):
    w = m.wall((8.1, N), (W, N))
    t = lambda x: 8.1-x
    w.box(t(1), 0, 14.0, .12, .5, BASE, .03)
    # A ribbed chimney breast climbs from the second floor to the survey top.
    s = t(-3.4)
    w.box(s, 6.9, 2.18, .3, 6.9, BRICK, .12)
    w.box(s, 6.6, 2.4, .36, .32, STONE, .14)
    m.box(-3.4, 8.62, EAVE-.1, 2.18, 1.1, 6.05, BRICK)
    m.box(-3.4, 8.62, 19.65, 2.4, 1.3, .35, SHADE, top=IRON)
    if m.detail:
        for u in (-.72, -.24, .24, .72):
            w.box(s+u, 7.2, .2, .14, 12.0, SHADE, .32)
    for i, z in enumerate((2.9, 7.2, 10.2)):
        pane(w, t(-5.35), z, .62, 2.1, i == 1, rise=.24)
        for j, x in enumerate((-.35, 2.2, 5.7)):
            pane(w, t(x), z, 1.02, 2.15, (i*2+j) % 5 == 1, rise=.3)
    for j, x in enumerate((-.35, 2.2, 5.7)):
        pane(w, t(x), .6, .95, .9, False, rise=.22, sill=False)
    for j, x in enumerate((.6, 4.9)):
        dormer(m, w, t(x), EAVE+.05, 2.0, 16.9, 18.1, 2.9, False, j == 1)
    if m.detail:
        for x in (-2.0, -4.85):
            m.beam((x, N+.13, .4), (x, N+.13, 13.5), .06, IRON, 5)
    front = m.wall((W, N), (W, S))
    for j, y in enumerate((.87, -1.48)):
        dormer(m, front, f(y), EAVE+.02, 1.7, 16.2, 17.35, 1.55, True, j == 1)


def rear(m):
    # Meets the low rear roof of the next lot after the mask trims its old wall.
    m.box(8.19, 5.6, 0, .18, 6.95, 6.2, BRICK, bottom=False)
    # Estimated openings on the narrow court. Kept plain because it is hidden.
    for a, b, spots in (((5.25, S), (5.25, -3.54), (1.5, 4.0)), ((6.11, -3.54), (6.11, 2.1), (1.5, 4.1)),
                        ((8.1, 2.1), (8.1, N), (1.8, 5.2))):
        w = m.wall(a, b)
        for i, z in enumerate((7.2, 10.2, 14.3)):
            for j, s in enumerate(spots):
                if z > 14 and s > 5:
                    continue
                pane(w, s, z, 1.0, 1.85, (i+j+round(a[0])) % 4 == 0)


def rooftop(m):
    # Gabled stair penthouse at the centre, measured by Boston 3D.
    x, y, w, d = -.13, -1.91, 4.4, 3.8
    r = rectangle(x, y, w, d)
    m.prism(r, DECK, 19.6, "8b8d8c", cap=False)
    x0, x1, y0, y1 = x-w/2-.1, x+w/2+.1, y-d/2-.1, y+d/2+.1
    top = "a8aba8"
    m.quad((x0, y0, 19.56), (x1, y0, 19.56), (x1, y, 20.4), (x0, y, 20.4), top)
    m.quad((x1, y1, 19.56), (x0, y1, 19.56), (x0, y, 20.4), (x1, y, 20.4), top)
    m.tri((x0+.1, y1-.1, 19.6), (x0+.1, y0+.1, 19.6), (x0+.1, y, 20.4), "8b8d8c")
    m.tri((x1-.1, y0+.1, 19.6), (x1-.1, y1-.1, 19.6), (x1-.1, y, 20.4), "8b8d8c")
    # Positions of the smaller fixtures are approximate.
    m.box(7.72, 6.3, 16.9, .7, 1.5, 2.6, BRICK, top=IRON)
    m.box(-1.5, 2.1, DECK, 2.2, 1.35, 1.0, "5a5f61")
    m.box(3.4, 2.5, DECK, 1.9, 1.3, 1.0, "5a5f61")
    if m.detail:
        for x, y in ((3.6, .1), (3.75, -1.05), (3.9, -2.2)):
            m.box(x, y, DECK+.15, .85, .8, .85, "d5d8d5")
            m.column(x, y, DECK+1.0, .3, .04, "6a6f70", 10)
        m.box(1.9, -5.4, DECK, 1.0, .8, .28, "c9ccca", top=glass("8ea5ad"))
        m.box(-3.2, 2.9, DECK, .5, .5, .6, "b3b6b3")


def build(m):
    shell(m)
    street(m)
    roof(m)
    alley(m)
    rear(m)
    rooftop(m)
