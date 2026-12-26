"""Liverpool Street station, City of London. The train shed, concourse and two entrances.

Local +Y follows the platforms north. Zero is street level, with the tracks out of sight below.
"""
from math import cos, pi, sin, tau
from art import ashlar, brick, clear_glass, glass, metal, rectangle, standing_seam, warm, washed

W, S, N = 48.3, -104.3, 119.45      # half width, back of the concourse, Exchange Square end
EAST = 68.8                         # Bishopsgate gable
FRONT = -113.0                      # glazed concourse front
SOUTH_T, NORTH_T = (-104.3, -74.6), (-30.0, -3.2)
EAVE, RIDGE = 11.5, 19.5
NAVE, HALF = 16.8, 14.8             # nave ridges and half spans

PLACE = dict(name="Liverpool Street Station", at=[-0.0815267, 51.5186264], angle=-18.88,
             group="attraction", view=[2, -22, 8, 17.35, 52, 2], detail=60,
             replace=[[(-48.3, -119.45), (-20.4, -119.45), (-20.4, S), (EAST, S), (EAST, -74.6),
                       (W, -74.6), (W, N), (-W, N)],
                      [(75.2, -95.5), (91.2, -95.5), (91.2, -81.8), (75.2, -81.8)]],
             lot=dict(ground=[(-49.3, -132), (-20.2, -132), (-20.2, S-.4), (EAST+1, S-.4), (EAST+1, -96.5),
                              (92.2, -96.5), (92.2, -80.8), (EAST+1, -80.8), (EAST+1, -73.6),
                              (W+.5, -73.6), (W+.5, N+1), (-49.3, N+1)], surface="plaza"))

STOCK = brick("b99868")
AGED = brick("9c8263")
RED = brick("a4553f")
STONE = ashlar("ddcfb2")
SLATE = standing_seam("6d7580")
LEAD = metal("a3abb0")
IRON = metal("41484b")
WHITE = metal("eceeea")
SHEET = standing_seam("d9dbd5")
OLD_GLASS = glass("8b7d63")
NEW_GLASS = glass("8796a0")
PANE = glass("56666e")
DARK = metal("23282b")
LAMP = warm("ffd9a0")


def bays():
    """Cross gables along the shed, omitting the two transepts."""
    out = []
    for a, b, n in ((-113.4, S, 1), (SOUTH_T[1], NORTH_T[0], 5), (NORTH_T[1], N, 13)):
        out += [(a+(b-a)*i/n, a+(b-a)*(i+1)/n) for i in range(n)]
    return out


def lancet(m, wall, s, z, w, h, seed, old=True):
    tint = LAMP if seed % 9 == 2 else PANE
    n = 6 if m.detail else 2
    if m.detail:
        wall.arch(s, z-.2, w+.75, h+.6, RED, .05, n)
        wall.panel(s, z-.35, w+.8, .32, STONE, .12)
    wall.arch(s, z, w, h, tint, .1, n)
    if m.detail:
        wall.panel(s, z, .1, h-.1, WHITE, .15)
        for k in range(1, int(h/1.3)):
            wall.panel(s, z+k*1.3, w*.96, .09, WHITE, .15)


def gable(m, wall, top, tint):
    """Brick wall with a triangular head, wound to face out."""
    a, b, c = wall.pt(0, 0), wall.pt(wall.length, 0), wall.pt(wall.length, EAVE)
    d, e = wall.pt(wall.length/2, top), wall.pt(0, EAVE)
    m.quad(a, b, c, e, tint)
    m.tri(e, c, d, tint)
    if m.detail:
        for p, q in ((e, d), (d, c)):
            m.beam(p, q, .22, STONE, 4)


def side(m, west):
    x = -W if west else W
    face = (lambda a, b: m.wall((x, b), (x, a))) if west else (lambda a, b: m.wall((x, a), (x, b)))
    for i, (a, b) in enumerate(bays()):
        if not west and a < SOUTH_T[0]:
            continue
        old = a > NORTH_T[1]-1
        wall = face(a, b)
        mid = wall.length/2
        gable(m, wall, 15.2, AGED if old else STOCK)
        if not west and a > SOUTH_T[1]+1:      # Broadgate offices stand against this side
            continue
        lancet(m, wall, mid, 6.4, 1.75, 6.5, i*4+1)
        for k in (-1, 1):
            lancet(m, wall, mid+k*2.35, 6.4, 1.35, 3.3, i*4+2+k)
            if m.detail:
                wall.box(mid+k*(mid-.35), 0, .7, .5, 11, AGED if old else STOCK)
        if m.detail:
            wall.panel(mid, 0, wall.length, 1.5, RED, .04)
            wall.panel(mid, 5.1, wall.length, .28, STONE, .07)
    transept_end(m, face(*NORTH_T), 20.3, AGED, west)
    if west:
        transept_end(m, face(*SOUTH_T), 21.5, STOCK, True)


def transept_end(m, wall, top, tint, windows):
    gable(m, wall, top, tint)
    if not windows:
        return
    mid = wall.length/2
    for k, h in zip(range(-2, 3), (2.4, 3.3, 4.3, 3.3, 2.4)):
        lancet(m, wall, mid+k*2.15, 12.2, 1.35, h, k+int(top))
    if m.detail:
        wall.panel(mid, 11.75, 12, .3, STONE, .13)
    for k in (-1, 0, 1):
        s = mid+k*7.3
        if m.detail:
            wall.arch(s, .1, 6.6, 10.4, STONE, .03, 8)
            wall.arch(s, .1, 6.15, 10.1, tint, .06, 8)
        for q in (-1, 0, 1):
            lancet(m, wall, s+q*1.8, 4.9, 1.25, 4.6 if q == 0 else 3.4, k*5+q+int(top))
            if m.detail:
                wall.panel(s+q*1.8, 1.1, 1.25, 2.8, PANE, .1)
                wall.panel(s+q*1.8, 1.1, .1, 2.8, WHITE, .14)


def slope(x, z):
    """Where a cross roof of this height meets a nave, measured from the nave gutter."""
    return (z-EAVE)*HALF/(RIDGE-EAVE)


def nave(m, cx, a, b, tint, seed):
    for sign in (-1, 1):
        low, high = cx+sign*HALF, cx
        p = [(low, a, EAVE), (low, b, EAVE), (high, b, RIDGE), (high, a, RIDGE)]
        m.quad(*(p if sign > 0 else p[::-1]), tint)

        def on(t, y, up=.07):
            return (low+(high-low)*t, y, EAVE+(RIDGE-EAVE)*t+up)
        n = max(1, round((b-a)/9.2))
        for i in range(n):
            y = a+(b-a)*(i+.5)/n
            if (i*7+seed+sign) % 5 == 0:     # a little platform light through the glazing
                q = [on(.67, y-.8), on(.67, y+.8), on(.84, y+.8), on(.84, y-.8)]
                m.quad(*(q if sign > 0 else q[::-1]), warm(tint.color))
        if m.detail:
            count = max(2, round((b-a)/3.07))
            for i in range(count+1):
                y = a+(b-a)*i/count
                m.wire(on(.42, y, .13), on(.98, y, .13), .1 if i % 3 else .2, LEAD)
            for t in (.5, .72):
                m.wire(on(t, a, .13), on(t, b, .13), .1, LEAD)
    # The raised ridge is broad enough to hold the profile from far away.
    m.box(cx, (a+b)/2, RIDGE-.7, 2.0, b-a, 1.1, LEAD, top=metal("b4babb"), bottom=False)


def cross_roofs(m):
    for a, b in bays():
        mid = (a+b)/2
        if a < SOUTH_T[0]:
            continue
        for x0, x1, top in ((-W, -NAVE-HALF, 15.2), (NAVE+HALF, W, 15.2), (NAVE-HALF, HALF-NAVE, 14.2)):
            into = slope(0, top)
            if x0 == -W:
                r0, r1, v0, v1 = x0, x1+into, x0, x1
            elif x1 == W:
                r0, r1, v0, v1 = x0-into, x1, x0, x1
            else:
                v0, v1 = -(NAVE-HALF), NAVE-HALF
                r0, r1 = v0-into, v1+into
            m.quad((v0, a, EAVE), (v1, a, EAVE), (r1, mid, top), (r0, mid, top), SHEET)
            m.quad((v1, b, EAVE), (v0, b, EAVE), (r0, mid, top), (r1, mid, top), NEW_GLASS)
            if m.detail:
                m.wire((r0, mid, top+.1), (r1, mid, top+.1), .17, WHITE)
                for k in range(1, 5):
                    x = v0+(v1-v0)*k/5
                    m.wire((x, b, EAVE+.1), (x, mid, top+.1), .08, WHITE)


def transept(m, span, x1, top, tint, seed):
    a, b = span
    mid = (a+b)/2
    m.quad((-W, a, EAVE), (x1, a, EAVE), (x1, mid, top), (-W, mid, top), tint)
    m.quad((x1, b, EAVE), (-W, b, EAVE), (-W, mid, top), (x1, mid, top), tint)
    m.box((x1-W)/2, mid, top-.5, x1+W, 1.7, .85, LEAD, top=metal("b4babb"), bottom=False)
    if m.detail:
        n = round((x1+W)/4.2)
        for i in range(n+1):
            x = -W+(x1+W)*i/n
            for y in (a, b):
                m.wire((x, y, EAVE+.12), (x, mid, top+.12), .13, LEAD)
        for t in (.33, .66):
            for y in (a, b):
                q = y+(mid-y)*t
                z = EAVE+(top-EAVE)*t+.12
                m.wire((-W, q, z), (x1, q, z), .1, LEAD)


def north_end(m):
    """Timber valance over the opening to Exchange Square, with the shed behind."""
    back = N-11
    m.quad((W, back, 0), (-W, back, 0), (-W, back, EAVE), (W, back, EAVE), DARK)
    m.quad((-W, back, .04), (W, back, .04), (W, N, .04), (-W, N, .04), metal("4b4c49"))

    def top(x):
        return max(EAVE, RIDGE-abs(abs(x)-NAVE)*(RIDGE-EAVE)/HALF)

    def arch(x):
        d = abs(abs(x)-NAVE)
        if d < 15.4:
            return 6.2+10.4*(1-(d/15.4)**2)**.62
        c, r = (40.3, 7.4) if abs(x) > NAVE else (0, 1.4)
        t = min(1, abs(abs(x)-c)/r)
        return 6.2+(4.0 if c else 1.2)*(1-t*t)**.5

    n = 64 if m.detail else 16
    xs = sorted({round(-W+2*W*i/n, 3) for i in range(n+1)} | {-NAVE, NAVE, -31.6, 31.6, -2., 2.})
    for x, y in zip(xs, xs[1:]):
        m.quad((y, N, arch(y)), (x, N, arch(x)), (x, N, top(x)+.35), (y, N, top(y)+.35), WHITE)
        # Nave ends recede into shade above the back wall.
        if top(x) > EAVE or top(y) > EAVE:
            m.quad((y, back, EAVE), (x, back, EAVE), (x, back, top(x)-.1), (y, back, top(y)-.1), DARK)
        if m.detail:
            u, z = (x+y)/2, (arch(x)+arch(y))/2
            m.tri((u+.35, N+.03, z+.05), (u-.35, N+.03, z+.05), (u, N+.03, z-.75), WHITE)
    for x in (-32.6, -1.2, 1.2, 32.6):
        m.column(x, N-.7, 0, .42, 7, ashlar("cfb98c"), 8 if m.detail else 4, cap=False)
        if m.detail:
            m.column(x, N-.7, 6.0, .45, .9, STONE, 8, .8)
            for k in (4.2, 8.4):
                m.column(x, N-k, 0, .38, 9, ashlar("a99874"), 6, cap=False)
    for x in (-40, -NAVE, NAVE, 40):
        m.light(x, N-5, 5.5, 9, "ffc884")
        m.box(x, back+.25, 5.6, 2.6, .3, .7, LAMP)
    if m.detail:
        for x in (-24, -10, 10, 24):              # plain train ends at the buffers' far side
            m.box(x, N-7.8, .05, 2.8, 6, 2.9, metal("b9bec2"), top=metal("8c9296"))
            m.box(x, N-4.75, 1.4, 2.3, .12, 1.0, PANE)
        for z in (.55, 1.25):
            m.wire((-W, N+.3, z), (W, N+.3, z), .06, metal("2f4a48"))
        for i in range(25):
            x = -W+2*W*i/24
            m.wire((x, N+.3, 0), (x, N+.3, 1.4), .07, metal("2f4a48"))


def dial(m, wall, z, clock):
    s, r = wall.length/2, 1.45
    n = 16 if m.detail else 6

    def at(a, d, out):
        return wall.pt(s+d*sin(a), z+d*cos(a), out)
    for radius, tint, out in ((r, STONE, .1), (r*.8, washed("fff0cf") if clock else ashlar("c9b893"), .18)):
        for i in range(n):
            m.tri(at(0, 0, out), at(tau*(i+1)/n, radius, out), at(tau*i/n, radius, out), tint)
    if clock:
        for a, d in ((tau*.84, .65), (tau*.17, .95)):
            m.wire(at(a, -.1, .26), at(a, d, .26), .08, DARK)
        if m.detail:
            for i in range(12):
                m.wire(at(tau*i/12, .88, .24), at(tau*i/12, 1.08, .24), .05, DARK)


def tower(m, x, y, clock):
    w = 5.4
    ring = rectangle(x, y, w, w)
    m.prism(ring, 0, 26, STOCK, cap=False)
    for z, h, grow in ((0, 1.0, .35), (9.7, .32, .2), (13.2, .32, .12), (18.3, .42, .28)):
        if m.detail or z == 18.3:
            m.box(x, y, z, w+grow, w+grow, h, STONE)
    m.box(x, y, 25.5, w+.5, w+.5, .5, STONE)
    m.box(x, y, 26, w+1.1, w+1.1, .55, STONE)
    m.prism(rectangle(x, y, w+.5, w+.5), 26.55, 30.8, SLATE, cap=LEAD, roof=rectangle(x, y, 2.3, 2.3))
    m.box(x, y, 30.8, 2.5, 2.5, .25, LEAD)
    if m.detail:
        for i in (-1, 0, 1):
            for j in (-1, 0, 1):
                if i or j:
                    m.box(x+i*.9, y+j*.9, 31.05, .24, .24, 1.55, WHITE, top=False, bottom=False)
    else:
        m.box(x, y, 31.05, 1.7, 1.7, 1.55, LEAD, top=False, bottom=False)
    m.box(x, y, 32.6, 2.6, 2.6, .25, LEAD)
    m.column(x, y, 32.85, 1.15, 1.25, LEAD, 8 if m.detail else 4, .3, phase=pi/4)
    m.wire((x, y, 34.1), (x, y, 36.2), .11, LEAD)
    for wall in m.walls(ring):
        dial(m, wall, 22.2, clock)
        if m.detail:
            wall.panel(w/2, 5.2, 1.9, 3.9, STONE, .06)
            wall.panel(w/2, 5.4, 1.5, 3.5, DARK, .1)
            for k in range(7):
                wall.panel(w/2, 5.6+k*.47, 1.5, .16, metal("6d6a62"), .14)
            for z in (15.7, 20.0):
                wall.panel(w/2, z, w, .13, STONE, .05)


def glazed_wall(m, wall, height, seed):
    wall.panel(wall.length/2, 0, wall.length, height, PANE, 0)
    n = max(2, round(wall.length/2.4))
    step = wall.length/n
    for i in range(n):
        if (i+seed) % 3 != 1:
            wall.panel(step*(i+.5), .3, step*.62, 2.6, LAMP, .08)
    if m.detail:
        for i in range(n+1):
            wall.box(step*i, 0, .12, .16, height, LEAD, .06)
        for z in (3.3, 5.6, 7.9):
            wall.panel(wall.length/2, z, wall.length, .13, LEAD, .12)


def concourse(m):
    """Liverpool Street front: twin towers, arched canopy and side glazing."""
    x0, x1 = -W, -20.4
    m.quad((x0, FRONT, 9.8), (x1, FRONT, 9.8), (x1, S, EAVE), (x0, S, EAVE), NEW_GLASS)
    m.tri((x1, FRONT, 9.8), (x1, S, 9.8), (x1, S, EAVE), STOCK)
    m.quad((x1, FRONT, 0), (x1, S, 0), (x1, S, 9.8), (x1, FRONT, 9.8), STOCK)
    m.quad((x1, S, 0), (EAST, S, 0), (EAST, S, EAVE), (x1, S, EAVE), STOCK)
    glazed_wall(m, m.wall((x0, FRONT), (x1, FRONT)), 9.8, 0)
    if m.detail:
        for i in range(12):
            x = x0+(x1-x0)*i/11
            m.wire((x, FRONT, 10), (x, S, EAVE+.2), .12, WHITE)
        for y in (FRONT, -110, -107):
            z = 9.8+(y-FRONT)/(S-FRONT)*1.7
            m.wire((x0, y, z+.65), (x1, y, z+.65), .09, WHITE)
    tower(m, -45.6, -116.7, True)
    tower(m, -30.3, -116.7, False)
    # The canopy's low hipped glass roof sits on a curved iron portal.
    a, b, mid = -44.1, -31.8, -37.95
    y0, y1 = -123.4, FRONT
    m.quad((a, y1, 10.4), (a, y0, 10.4), (mid, y0+3, 12.9), (mid, y1, 12.9), NEW_GLASS)
    m.quad((b, y0, 10.4), (b, y1, 10.4), (mid, y1, 12.9), (mid, y0+3, 12.9), NEW_GLASS)
    m.tri((a, y0, 10.4), (b, y0, 10.4), (mid, y0+3, 12.9), NEW_GLASS)
    m.box(mid, y0, 10.1, b-a+.3, .3, .35, IRON)
    for x in (a, b):
        m.box(x, (y0+y1)/2, 10.1, .3, y1-y0, .35, IRON)
    n = 12 if m.detail else 6
    pts = [(mid-4.9*cos(pi*i/n), y0+.2, 5.2+4.7*sin(pi*i/n)) for i in range(n+1)]
    for p, q in zip(pts, pts[1:]):
        m.quad(p, q, (q[0], q[1], 10.15), (p[0], p[1], 10.15), IRON)
        m.quad(q, p, (p[0], p[1], 10.15), (q[0], q[1], 10.15), IRON)
    for x in (mid-4.9, mid+4.9):
        m.box(x, y0+3.6, 5.0, .4, 7.0, .4, IRON)
        if m.detail:
            m.column(x, -119.7, 1.0, .28, 4.2, STONE, 8)
    if m.detail:
        for i in range(1, 6):
            t = i/6
            m.wire((a+(mid-a)*t, y0+3*t, 10.55+2.5*t), (a+(mid-a)*t, y1, 10.55+2.5*t), .07, IRON)
            m.wire((b+(mid-b)*t, y0+3*t, 10.55+2.5*t), (b+(mid-b)*t, y1, 10.55+2.5*t), .07, IRON)
    m.light(mid, -118, 5, 11, "ffd09a")
    m.light(-24, -117, 4, 8, "ffd09a")
    forecourt(m)


def forecourt(m):
    """White light masts and stone gate piers on the station's own forecourt."""
    n = 12 if m.detail else 4
    for x, y, h in ((-44.5, -127.2, 11.6), (-38.6, -126.6, 9.2), (-33.0, -127.2, 11.6),
                    (-27.6, -126.6, 9.2), (-23.2, -124.2, 11.6), (-24.6, -119.6, 9.2)):
        m.column(x, y, 0, .24, h, WHITE, 6 if m.detail else 3, cap=False)
        m.column(x, y, h, .3, .32, LEAD, n, 2.0, cap=SHEET)
        if m.detail:
            m.column(x, y, h*.62, .35, .5, WHITE, 8, 1.05)
        m.light(x, y, h-.6, 3.2, "d7c6ff")
    for i, x in enumerate((-47.6, -40.8, -35.0, -28.4, -22.0)):
        m.box(x, -130.6, 0, 1.35, 1.35, 3.5, STONE)
        m.prism(rectangle(x, -130.6, 1.1, 1.1), 3.5, 4.4, STONE, roof=rectangle(x, -130.6, .5, .5))
        if m.detail:
            m.wire((x, -130.6, 4.4), (x, -130.6, 5.1), .09, IRON)
        m.light(x, -130.6, 5.35, 3.4, "ffdca8", True)
        if m.detail and i in (0, 2, 3):
            end = (-40.8, 0, -28.4, -22.0)[i]
            for z in (.35, 2.5):
                m.wire((x, -130.6, z), (end, -130.6, z), .06, IRON)
            for k in range(1, 14):
                u = x+(end-x)*k/14
                m.wire((u, -130.6, .1), (u, -130.6, 2.8), .035, IRON)


def bishopsgate(m):
    y0, y1 = SOUTH_T
    m.quad((EAST, y1, 0), (W, y1, 0), (W, y1, EAVE), (EAST, y1, EAVE), STOCK)
    transept_end(m, m.wall((EAST, y0), (EAST, y1)), 21.5, STOCK, True)
    tower(m, EAST-1.7, y0+2.75, False)
    tower(m, EAST-1.7, y1-2.75, True)
    # Barrel-vaulted glass entrance, wide eaves over plain glazed sides.
    x0, x1, mid, r = 75.2, 91.2, -88.65, 5.0
    n = 10 if m.detail else 6
    arc = [(mid-r*cos(pi*i/n), 4.6+r*sin(pi*i/n)) for i in range(n+1)]
    sheet = clear_glass("a8cbd6")
    for (a, z), (b, t) in zip(arc, arc[1:]):
        m.quad((x0, a, z), (x1, a, z), (x1, b, t), (x0, b, t), sheet)
        m.quad((x0, b, t), (x1, b, t), (x1, a, z), (x0, a, z), sheet)
    for i in range(6 if m.detail else 3):
        x = x0+(x1-x0)*i/(5 if m.detail else 2)
        for (a, z), (b, t) in zip(arc, arc[1:]):
            m.beam((x, a, z), (x, b, t), .24, WHITE, 4 if m.detail else 3)
        for y in (mid-r, mid+r):
            m.box(x, y, 0, .3, .3, 4.6, WHITE, top=False, bottom=False)
    for k in (-1, 1):
        m.box((x0+x1)/2, mid+k*(r+.9), 4.4, x1-x0, 1.9, .22, WHITE)
        m.quad((x0, mid+k*r, .1), (x1, mid+k*r, .1), (x1, mid+k*r, 4.4), (x0, mid+k*r, 4.4), sheet)
    m.box(x1-.2, mid, 4.4, .4, 2*r, .28, WHITE)
    for y in (mid-3.5, mid, mid+3.5):
        m.wire((x1, y, 4.6), (x1, mid, 9.6) if y == mid else (x1, mid+(1 if y > mid else -1)*3.5, 8.17), .12, WHITE)
    m.light(83, mid, 4, 10, "ffe0b5")


def build(m):
    side(m, True)
    side(m, False)
    for seed, cx in enumerate((-NAVE, NAVE)):
        nave(m, cx, SOUTH_T[1]-10, NORTH_T[0]+10, NEW_GLASS, seed)
        nave(m, cx, NORTH_T[1]-10, N, OLD_GLASS, seed+2)
    cross_roofs(m)
    transept(m, NORTH_T, W, 20.3, metal("9a988b"), 0)
    transept(m, SOUTH_T, EAST, 21.5, NEW_GLASS, 1)
    north_end(m)
    concourse(m)
    bishopsgate(m)
