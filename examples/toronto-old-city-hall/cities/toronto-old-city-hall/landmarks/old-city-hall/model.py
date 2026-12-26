"""Old City Hall, Toronto, 1899. A courtyard block with an off-centre clock tower.

The plan follows City Planning massing record 2651. The origin is the middle
of the block, with Queen Street on the negative Y side and Bay Street on
negative X. Only the overall height is surveyed. Other heights are by eye.
"""
from math import cos, pi, sin

from art import (ashlar, circle, edges, glass, metal, rectangle,
                 standing_seam, warm, washed)

PLACE = dict(
    name="Old City Hall",
    at=[-79.3817607, 43.6526415],
    angle=16.14,
    group="attraction",
    view=[-3, -6, 34, 17.9, 60, 24],
    detail=60,
    replace=[[[-43.5, -41.3], [-27.7, -41.3], [-27.7, -39.1], [-14.9, -39.1], [-14.9, -43.6],
              [-7, -43.6], [-7, -48.6], [10.6, -48.6], [10.6, -43.9], [13, -43.9], [16.8, -39.1], [28.9, -39.1],
              [28.9, -41.3], [44.7, -41.3], [44.7, -23.2], [40, -23.2], [40, -11.5], [43.5, -11.5],
              [43.5, 12.5], [40, 12.5], [40, 25.1], [43.6, 25.1], [43.6, 44.2], [26.9, 44.2],
              [26.9, 40.4], [7.9, 40.4], [7.9, 44.2], [-9.9, 44.2], [-9.9, 40.4], [-27.8, 40.4],
              [-27.8, 44.3], [-44.1, 44.3], [-44.1, 25.2], [-40, 25.2], [-40, 12.5], [-44.1, 12.5],
              [-44.1, -11.5], [-40, -11.5], [-40, -23.2], [-43.5, -23.2]]],
    lot=dict(ground=[[-45.2, -42.4], [-15.9, -42.4], [-15.9, -44.6], [-7.2, -44.6], [-7.2, -49], [10.7, -49],
                     [10.7, -45], [17, -45], [17, -42.4], [45.8, -42.4], [45.8, 45.4], [-45.2, 45.4]],
             surface="plaza"),
)

STONE = ashlar("b39a7d")
TRIM = "856456"
PALE = "c6b297"
ROOF = standing_seam("625b57")
CAP = "524c49"
IRON = metal("3b3836")
PANE = glass("33424c")
LAMP = warm("3b4852")
VOID = "3d302b"
STEP = "a88f82"

EAVE, RIDGE = 20.5, 33.0          # the four ranges
CROWN, PEAK = 25.0, 38.5          # the corner pavilions
WEST, EAST, SOUTH, NORTH = -40, 40, -39.1, 40.4
CW, CE, CS, CN = -16, 16, -14.1, 25   # courtyard walls
TX, TY = -10.5, -39.15            # clock tower
LANDING = 2.1
TOP = 89.3


def pane(w, s, z):
    """A scattered, repeatable choice of occupied rooms, equal at both levels."""
    k = int(abs(w.a[0]*3.1+w.a[1]*7.3+s*5.7)*1.9+z*2.3)
    return LAMP if k*2654435761 % 97 < 15 else PANE


def rect(m, w, s, z, wd, h, lights=2):
    p = pane(w, s, z)
    if m.detail:
        w.panel(s, z-.3, wd+.5, h+.75, TRIM, .05)
    w.panel(s, z, wd, h, p, .1)
    if m.detail:
        for i in range(1, lights):
            w.panel(s-wd/2+wd*i/lights, z, .2, h, PALE, .15)
        w.panel(s, z+h*.64, wd, .16, TRIM, .14)


def arched(m, w, s, z, wd, h, lights=1, ring=.4):
    p = pane(w, s, z)
    n = (8 if wd > 2 else 5) if m.detail else 3
    if m.detail:
        w.arch(s, z-.2, wd+2*ring, h+.2+ring, TRIM, .05, n)
    w.arch(s, z, wd, h, p, .1, n)
    if m.detail and lights > 1:
        for i in range(1, lights):
            w.panel(s-wd/2+wd*i/lights, z, .2, h-wd/2, PALE, .15)
        w.panel(s, z+h-wd/2-.1, wd, .22, TRIM, .16)


def arcade(m, w, s, z, n, step, h, wd=None):
    """Grouped round arches, with one dark sheet behind them from afar."""
    wd = wd or step*.68
    if m.detail:
        w.panel(s, z-.3, n*step, h+.5, TRIM, .04)
        for i in range(n):
            t = s+(i-(n-1)/2)*step
            w.arch(t, z, wd, h, pane(w, t, z), .1, 5)
    else:
        w.panel(s, z, n*step-.3, h, PANE, .1)
        for i in range(n):
            t = s+(i-(n-1)/2)*step
            if pane(w, t, z) == LAMP:
                w.panel(t, z, wd, h*.85, LAMP, .16)


def band(m, x0, y0, x1, y1, z, h, out, tint=TRIM):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0+2*out, y1-y0+2*out, h, tint, bottom=out > .3)


def corbels(m, w, z, tint=TRIM):
    n = round(w.length/1.35)
    for i in range(n):
        w.panel((i+.5)*w.length/n, z, .55, .6, tint, .13)


def finial(m, x, y, z, h, r=.16):
    m.column(x, y, z, r, h, IRON, 5, .03, cap=False)
    if m.detail:
        m.ellipsoid(x, y, z+h*.42, r*2, r*2, r*2, IRON, 6, 4)


def gabled(m, w, z0, ze, zr, depth, lift=.7, skin=STONE):
    """A stone gable on the wall line with a roof running back from it."""
    L, mid = w.length, w.length/2
    m.quad(w.pt(0, z0), w.pt(L, z0), w.pt(L, ze), w.pt(0, ze), skin)
    a, b, c = (0, ze), (L, ze), (mid, zr+lift)
    m.tri(w.pt(*a), w.pt(*b), w.pt(*c), skin)
    m.tri(w.pt(L, ze, -.5), w.pt(0, ze, -.5), w.pt(mid, zr+lift, -.5), TRIM)
    for p, q in ((a, c), (c, b)):
        m.quad(w.pt(*p), w.pt(*q), w.pt(*q, -.5), w.pt(*p, -.5), PALE)
        if m.detail:
            drop = min(.55, L*.09)
            m.quad(w.pt(p[0], p[1]-drop, .1), w.pt(q[0], q[1]-drop, .1), w.pt(*q, .1), w.pt(*p, .1), TRIM)
    m.quad(w.pt(0, z0, -depth), w.pt(0, z0), w.pt(0, ze), w.pt(0, ze, -depth), skin)
    m.quad(w.pt(L, z0), w.pt(L, z0, -depth), w.pt(L, ze, -depth), w.pt(L, ze), skin)
    m.quad(w.pt(-.2, ze-.1, -depth), w.pt(-.2, ze-.1, -.45), w.pt(mid, zr, -.45), w.pt(mid, zr, -depth), ROOF)
    m.quad(w.pt(L+.2, ze-.1, -.45), w.pt(L+.2, ze-.1, -depth), w.pt(mid, zr, -depth), w.pt(mid, zr, -.45), ROOF)


def dormer(m, w, s, z0, wd, ze, zr, depth, out=.15, arches=0):
    d = m.wall(w.xy(s-wd/2, out), w.xy(s+wd/2, out))
    gabled(m, d, z0, ze, zr, depth, .3)
    if arches:
        arcade(m, d, wd/2, z0+1.5, arches, 1.3, ze-z0-1.3)
    elif wd > 4:
        rect(m, d, wd/2, z0+1, wd*.52, ze-z0-1.1, 3)
        if m.detail:
            d.panel(wd/2, z0+1+(ze-z0-1.1)*.3, wd*.52, .14, TRIM, .14)
    else:
        arched(m, d, wd/2, z0+.7, wd*.4, ze-z0-.4, ring=.28)
    if m.detail:
        for e in (.12, wd-.12):
            x, y = d.xy(e, .1)
            m.column(x, y, z0, .2, ze-z0+.8, TRIM, 5, cap=False)
            m.column(x, y, ze+.8, .2, .9, TRIM, 5, 0)
        x, y = d.xy(wd/2, -.2)
        m.column(x, y, zr+.2, .13, 1.1, TRIM, 5, 0)


def pavilion(m, x0, y0, x1, y1, faces):
    cx, cy = (x0+x1)/2, (y0+y1)/2
    m.box(cx, cy, 0, x1-x0, y1-y0, CROWN, STONE, top=False, bottom=False)
    band(m, x0, y0, x1, y1, 3.3, .45, .18)
    band(m, x0, y0, x1, y1, 18.7, .5, .2)
    band(m, x0, y0, x1, y1, CROWN-.75, .75, .7)
    if m.detail:
        band(m, x0, y0, x1, y1, 0, .9, .12, TRIM)
        band(m, x0, y0, x1, y1, 10.7, .3, .12)
        band(m, x0, y0, x1, y1, 23.7, .25, .1)
    a = rectangle(cx, cy, x1-x0+1.4, y1-y0+1.4)
    b = rectangle(cx, cy, x1-x0-1.6, y1-y0-1.6)
    c = rectangle(cx, cy, .5, 4.2)
    m.prism(a, CROWN, CROWN+1.7, ROOF, cap=False, roof=b)
    m.prism(b, CROWN+1.7, PEAK, ROOF, cap=CAP, roof=c)
    for y in (cy-2, cy+2):
        finial(m, cx, y, PEAK, 1.2, .14)
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    walls = dict(zip("SENW", m.walls(ring)))
    for side, kind in faces.items():
        w = walls[side]
        L, mid = w.length, w.length/2
        for t in (.2, .5, .8):
            rect(m, w, L*t, 4.5, 2.5, 4.1)
            if m.detail:
                w.panel(L*t, 1.1, 1.8, 1.5, PANE, .13)
        if kind == "triple":
            for t in (-4.7, 0, 4.7):
                arched(m, w, mid+t, 11.6, 3.3, 6.2, 3, .55)
        elif kind == "oriel":
            for t in (-6, 6):
                arched(m, w, mid+t, 13.6, 1.7, 3.6)
                rect(m, w, mid+t, 11.3, 1.7, 1.7, 1)
            ring2 = [w.xy(mid+s, o) for s, o in ((-3, 0), (-2, 1), (2, 1), (3, 0))]
            m.prism(ring2, 10, 18.3, STONE, cap=TRIM, bottom=True)
            for v in m.walls(ring2)[:3]:
                arched(m, v, v.length/2, 14, min(1.5, v.length*.62), 3.2, ring=.2)
                rect(m, v, v.length/2, 11, min(1.5, v.length*.62), 2, 1)
            if m.detail:
                m.prism([w.xy(mid+s, o) for s, o in ((-3.2, 0), (-2.1, 1.2), (2.1, 1.2), (3.2, 0))],
                        18.3, 18.8, TRIM)
        else:
            for t in (.24, .76):
                arched(m, w, L*t, 11.6, 3.1, 6.2, 2, .75)
            if m.detail:
                w.panel(mid, 14, 2.8, 1.8, TRIM, .05)
                w.panel(mid, 14.2, 2.4, 1.4, PALE, .09)
        for t in (-5.3, 0, 5.3):
            if kind == "oriel" and t == 0:
                continue
            arcade(m, w, mid+t, 20, 3, 1.3, 3)
        dormer(m, w, mid, 24.6 if kind != "oriel" else 19, 5, 30, 33.4, 7, .25,
               3 if kind == "oriel" else 0)
        if m.detail:
            corbels(m, w, 23.65)
            for i in range(round(L/.8)):
                w.panel((i+.5)*.8, 9.6+.42*(i % 2), .8, .42, TRIM, .06)


def bays(m, a, b, n, small=True):
    """The plainer ranges between pavilions."""
    w = m.wall(a, b)
    L = w.length
    for i in range(n):
        s = L*(i+.5)/n
        rect(m, w, s, 4.5, 2.1, 3.7)
        arched(m, w, s, 9.8, 2, 3.5, 2)
        rect(m, w, s, 15.4, 2.1, 2.7)
        if m.detail:
            w.panel(s, 1.1, 1.5, 1.5, PANE, .1)
    if m.detail:
        corbels(m, w, EAVE-1.35)
        for z in (3.3, 8.9, 14.3):
            w.panel(L/2, z, L, .4, TRIM, .055)
    if small:
        dormer(m, w, L/2, EAVE-.3, 3.6, 25.3, 28.2, 6, .3)


def ranges(m):
    outer = [(WEST, SOUTH), (EAST, SOUTH), (EAST, NORTH), (WEST, NORTH)]
    court = [(CW, CS), (CE, CS), (CE, CN), (CW, CN)]
    mid = [((a+c)/2, (b+d)/2) for (a, b), (c, d) in zip(outer, court)]

    def grow(ring, k):
        return [(x+k*(1 if x > 0 else -1), y+k*(1 if y > 0 else -1)) for x, y in ring]
    m.sides(outer, 0, outer, EAVE, STONE)
    lip, inner = grow(outer, .55), grow(court, -.4)
    m.prism(lip, EAVE-.6, EAVE, TRIM, cap=False)
    m.sides(lip, EAVE, mid, RIDGE, ROOF)
    m.sides(mid, RIDGE, inner, EAVE, ROOF)
    for a, b in edges(court):
        w = m.wall(b, a)
        m.quad(w.pt(0, 0), w.pt(w.length, 0), w.pt(w.length, EAVE), w.pt(0, EAVE), STONE)
        n = round(w.length/4)
        for i in range(n):
            s = w.length*(i+.5)/n
            for z, h in ((9.6, 3.2), (14.7, 3.2)):
                if m.detail:
                    w.panel(s, z, 1.4, h, pane(w, s, z), .08)
                elif i % 2:
                    w.panel(s, z, 1.4, h, pane(w, s, z), .08)
        w.panel(w.length/2, EAVE-.6, w.length, .6, TRIM, .12)
    if m.detail:
        for a, b in edges(mid):
            m.beam((*a, RIDGE), (*b, RIDGE), .16, CAP, 4)
    bays(m, (-27.7, SOUTH), (-14.9, SOUTH), 3)
    bays(m, (16.8, SOUTH), (28.9, SOUTH), 3)
    bays(m, (EAST, -23.2), (EAST, -11.5), 3)
    bays(m, (EAST, 12.5), (EAST, 25.1), 3)
    bays(m, (26.9, NORTH), (7.9, NORTH), 4)
    bays(m, (-9.9, NORTH), (-27.8, NORTH), 4)
    bays(m, (WEST, 25.2), (WEST, 12.5), 3)
    bays(m, (WEST, -11.5), (WEST, -23.2), 3)


def frontispiece(m, w, depth, door=True):
    """The gabled centre of a side."""
    L, mid = w.length, w.length/2
    gabled(m, w, 0, 24.5, 32.8, depth)
    n = 5 if L < 16 else 6
    arcade(m, w, mid, 20.7, n, L*.86/n, 3.1)
    k = 4
    for i in range(k):
        s = mid+(i-(k-1)/2)*L*.88/k
        rect(m, w, s, 10.6, L*.88/k*.72, 5.3, 2)
        if m.detail:
            w.arch(s, 16.9, L*.88/k*.72, 1.4, PANE, .1, 6)
    arcade(m, w, mid, 26.8, 3, 1.35, 2.3)
    for z in (19.6, 24.4):
        w.panel(mid, z, L, .45, TRIM, .07)
    if door:
        if m.detail:
            w.arch(mid, 0, 5.4, 7.6, TRIM, .07, 10)
        w.arch(mid, 0, 3.7, 6.6, VOID, .12, 8 if m.detail else 4)
        w.panel(mid, .2, 2.6, 3.3, LAMP, .16)
        for t in (-1, 1):
            arched(m, w, mid+t*L*.33, 4, 1.7, 3.6)
    if m.detail:
        w.panel(mid, 9.1, L, .4, TRIM, .055)
        w.panel(mid, 3.3, L, .4, TRIM, .055)
        finial(m, *w.xy(mid, -.25), 33.5, 1.1, .13)


def side_turret(m, x, y, out):
    """One of the square towers that flank the Bay Street and east gables."""
    m.box(x, y, 0, 6, 6.1, 29.6, STONE, top=False, bottom=False)
    m.box(x, y, 18.8, 6.3, 6.4, .45, TRIM)
    m.box(x, y, 27.4, 6.5, 6.6, 1, TRIM)
    m.box(x, y, 29.1, 7.1, 7.2, .5, TRIM)
    m.prism(rectangle(x, y, 7.1, 7.2), 29.6, 37.6, ROOF, cap=False, roof=rectangle(x, y, .2, .2))
    finial(m, x, y, 37.4, 1.6)
    walls = m.walls(rectangle(x, y, 6, 6.1))
    front = walls[3] if out < 0 else walls[1]
    for w in walls:
        rect(m, w, w.length/2, 23.3, 2.8, 3.4, 3)
    w, s = front, front.length/2
    arched(m, w, s, 14.6, 2, 3.2, 2)
    arched(m, w, s, 9.8, 1.9, 3.4)
    rect(m, w, s, 4.4, 1.9, 3.7)
    if m.detail:
        for z in (3.3, 8.9, 13.7):
            m.box(x, y, z, 6.16, 6.26, .4, TRIM, bottom=False)


def round_turret(m, x, y):
    n = 12
    ring = circle(x, y, 3.8, n, pi/12)
    m.prism(ring, 0, 24.5, STONE, cap=False)
    for z, h, r in ((3.3, .4, 4), (8.9, .5, 4.05), (14, .4, 4), (19, .5, 4.05), (23.8, .8, 4.35)):
        if m.detail or z > 15:
            m.column(x, y, z, r, h, TRIM, n, phase=pi/12)
    m.column(x, y, 24.6, 4.35, 8, ROOF, n, .1, cap=False, phase=pi/12)
    finial(m, x, y, 32.3, 2)
    for i, w in enumerate(m.walls(ring)):
        if i in (6, 7, 8, 9, 10):
            s = w.length/2
            rect(m, w, s, 20.1, 1.35, 3, 1)
            arched(m, w, s, 15, 1.2, 3.1, ring=.22)
            rect(m, w, s, 9.9, 1.2, 3.3, 1)
            if i % 2 == 0:
                arched(m, w, s, 4.6, 1.2, 3.1, ring=.22)


def porch(m):
    """Three open arches on short piers, ahead of the Queen Street doors."""
    x0, x1, y, back, top = -5.9, 9.4, -44.2, -40.45, 9.2
    mid = (x0+x1)/2
    doors = [(mid-4.9, 1.35, 4.7), (mid, 1.9, 4.9), (mid+4.9, 1.35, 4.7)]
    n = 10 if m.detail else 4
    cuts = [x0]+[e for x, r, _ in doors for e in (x-r, x+r)]+[x1]
    for a, b in zip(cuts[::2], cuts[1::2]):
        m.quad((a, y, 0), (b, y, 0), (b, y, top), (a, y, top), TRIM)
    for x, r, spring in doors:
        m.quad((x-r, y, 0), (x+r, y, 0), (x+r, y, LANDING), (x-r, y, LANDING), STEP)
        arc = [(x+r*cos(pi*i/n), spring+r*sin(pi*i/n)) for i in range(n+1)]
        for (a, za), (b, zb) in zip(arc, arc[1:]):
            m.quad((b, y, zb), (a, y, za), (a, y, top), (b, y, top), TRIM)
            m.quad((a, y, za), (b, y, zb), (b, y+.9, zb), (a, y+.9, za), PALE)
            if m.detail:
                o = [(x+(p-x)*1.22, spring+(q-spring)*1.22) for p, q in ((a, za), (b, zb))]
                m.quad((b, y-.06, zb), (a, y-.06, za), (o[0][0], y-.06, o[0][1]), (o[1][0], y-.06, o[1][1]), PALE)
        for e, side in ((x-r, 0), (x+r, 1)):
            p = [(e, y, LANDING), (e, y+.9, LANDING), (e, y+.9, spring), (e, y, spring)]
            m.quad(*(p[::-1] if side else p), PALE)
        w = m.wall((x-r-.4, back-.25), (x+r+.4, back-.25))
        w.arch(w.length/2, LANDING, 2*r, 4.6, warm("5a4030"), .06, n)
    m.quad((x0, y, LANDING), (x1, y, LANDING), (x1, back, LANDING), (x0, back, LANDING), STEP)
    m.quad((x0, back-.25, LANDING), (x1, back-.25, LANDING), (x1, back-.25, top), (x0, back-.25, top), VOID)
    m.quad((x0, back, 0), (x0, y, 0), (x0, y, top), (x0, back, top), TRIM)
    m.quad((x1, y, 0), (x1, back, 0), (x1, back, top), (x1, y, top), TRIM)
    m.box(mid, (y+back)/2, top, x1-x0+.5, back-y+.5, .5, PALE)
    if m.detail:
        m.box(mid, y+.1, top+.5, x1-x0+.3, .35, .9, TRIM, bottom=False)
    for x in (x0+.1, x1-.1):
        m.box(x, y, 0, 1, 1, top+2.2, STONE, bottom=False)
    steps = 12 if m.detail else 3
    for i in range(steps):
        z = LANDING*(i+1)/(steps+1)
        a, b = y-4.2*(1-i/steps), y-4.2*(1-(i+1)/steps)
        m.quad((x0-.2, a, z-LANDING/(steps+1)), (x1+.2, a, z-LANDING/(steps+1)), (x1+.2, a, z), (x0-.2, a, z), PALE)
        m.quad((x0-.2, a, z), (x1+.2, a, z), (x1+.2, b, z), (x0-.2, b, z), STEP)
    m.quad((x0-.2, y, LANDING*steps/(steps+1)), (x1+.2, y, LANDING*steps/(steps+1)),
           (x1+.2, y, LANDING), (x0-.2, y, LANDING), PALE)
    for x in (x0-.4, x1+.4):
        m.box(x, y-2.1, 0, .9, 4.4, 1.5, STONE, bottom=False)
        if m.detail:
            m.column(x, y-3.7, 1.5, .09, 2.6, IRON, 6, cap=False)
            for d in (-.4, .4):
                m.ellipsoid(x+d, y-3.7, 4, .24, .24, .26, warm("eee2c6"), 6, 4)
            m.light(x, y-3.7, 4, 5, "ffc78a")
    m.light(mid, y-.4, 4.6, 7, "ffc78a")


def dial(m, w, z, r):
    s = w.length/2
    n = 24 if m.detail else 12

    def disc(rad, tint, out):
        c = w.pt(s, z, out)
        p = [w.pt(s+rad*cos(2*pi*i/n), z+rad*sin(2*pi*i/n), out) for i in range(n)]
        for a, b in edges(p):
            m.tri(c, a, b, tint)
    if m.detail:
        disc(r+.5, TRIM, .05)
    disc(r+.12, "2f3a3b", .1)
    disc(r*.93, washed("bcd3c8"), .16)

    def hand(a, i, o, t):
        dx, dz = sin(a), cos(a)
        p = [(i, t), (i, -t), (o, -t), (o, t)]
        m.quad(*[w.pt(s+q*dx-k*dz, z+q*dz+k*dx, .22) for q, k in p][::1], "26302f")
    if m.detail:
        for i in range(12):
            hand(pi*i/6, r*.68, r*.9, .13)
    hand(pi*2*(10+9/60)/12, -.3, r*.5, .15)
    hand(pi*2*9/60, -.4, r*.78, .11)


def clock_tower(m):
    base, w0 = 21, 8.9
    m.box(TX, TY, 0, w0, w0, base, STONE, top=False, bottom=False)
    shaft = 8.5
    m.prism(rectangle(TX, TY, w0, w0), base, base+1, TRIM, cap=False, roof=rectangle(TX, TY, shaft, shaft))
    m.box(TX, TY, base+1, shaft, shaft, 45, STONE, top=False, bottom=False)
    for z, h, k in ((9, .5, .25), (51, .6, .3), (61, .45, .25)):
        m.box(TX, TY, z, (w0 if z < base else shaft)+k, (w0 if z < base else shaft)+k, h, TRIM)
    m.box(TX, TY, 65.7, 9.1, 9.1, .6, TRIM)
    m.box(TX, TY, 66.3, 9.7, 9.7, .6, TRIM)
    m.box(TX, TY, 66.9, 8.3, 8.3, 7.1, STONE, top=False, bottom=False)
    m.box(TX, TY, 73.8, 9.1, 9.1, .6, TRIM)
    if m.detail:
        m.box(TX, TY, 73.3, 8.6, 8.6, .5, TRIM, top=False)
        for z in (27, 33, 39, 45):
            m.box(TX, TY, z, shaft+.12, shaft+.12, .3, TRIM, bottom=False)
        m.box(TX, TY, 0, 9.2, 9.2, 1.2, TRIM, bottom=False)
        m.box(TX, TY, 3.3, 9.1, 9.1, .4, TRIM, bottom=False)
    spire = rectangle(TX, TY, 9.3, 9.3)
    m.prism(spire, 74.4, 86.4, ROOF, cap=False, roof=rectangle(TX, TY, .5, .5))
    m.column(TX, TY, 86.2, .42, .5, IRON, 6)
    m.column(TX, TY, 86.7, .22, TOP-86.7, IRON, 6, .03, cap=False)
    if m.detail:
        m.ellipsoid(TX, TY, 87.5, .42, .42, .32, IRON, 6, 4)
        m.beam((TX-.5, TY, 88.3), (TX+.5, TY, 88.3), .06, IRON, 4)
    for i, w in enumerate(m.walls(rectangle(TX, TY, shaft, shaft))):
        c = shaft/2
        for s in (.45, 3.05, 5.45, 8.05):
            wide = .9 if s in (.45, 8.05) else .42
            w.box(s, base+1, wide, .3, (29 if wide < .5 else 39), STONE, .05)
        if m.detail:
            for z in (24, 30, 36, 42, 47.5):
                for s in (1.75, c, 6.75):
                    w.panel(s, z, .24, 1.9, VOID, .06)
        for s in (-2.4, 0, 2.4):
            arched(m, w, c+s, 52.2, 1.6, 8, 2, .3)
        arcade(m, w, c, 62.2, 4, 1.6, 2.9, 1.05)
        if m.detail:
            corbels(m, w, 65.1)
    for i, w in enumerate(m.walls(rectangle(TX, TY, w0, w0))):
        for s in (-1.1, 1.1):
            if i != 2:
                arched(m, w, w0/2+s, 10.8, 1.2, 3.6, ring=.25)
                w.panel(w0/2+s, 16.4, .8, 2.6, PANE, .1)
        if i in (0, 3):
            rect(m, w, w0/2, 4.6, 1.7, 3.3, 1)
    for w in m.walls(rectangle(TX, TY, 8.3, 8.3)):
        dial(m, w, 70.4, 2.75)
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = TX+sx*4.25, TY+sy*4.25
            n = 8 if m.detail else 5
            m.column(x, y, 66.9, .85, 3.8, STONE, n, cap=False)
            m.column(x, y, 70.7, 1, 1.7, "c9c4ba", n, .08, cap=False)
            # Plain projecting spouts mark the four corners.
            m.beam((x, y, 66.4), (x+sx*1.9, y+sy*1.9, 66.7), .33, IRON, 5 if m.detail else 3, .2)


def chimney(m, x, y, base, top, w=1.1, d=2.2):
    m.box(x, y, base, w, d, top-base, STONE, top=False, bottom=False)
    m.box(x, y, top, w+.3, d+.3, .35, "cfcac0", bottom=m.detail)


def courtyard(m):
    # Two tall ventilation towers stand in the north corners.
    for x in (-17.4, 17.4):
        y = 26.4
        m.box(x, y, 0, 4.7, 4.7, 38, STONE, top=False, bottom=False)
        m.box(x, y, 33.2, 4.9, 4.9, .3, TRIM)
        m.box(x, y, 38, 5.3, 5.3, .5, TRIM)
        m.prism(rectangle(x, y, 5.3, 5.3), 38.5, 40.6, "7b665a", cap=False, roof=rectangle(x, y, 1.5, 1.5))
        m.column(x, y, 40.4, .65, .9, IRON, 8)
        for w in m.walls(rectangle(x, y, 4.7, 4.7)):
            if m.detail:
                for i in range(4):
                    w.panel(.9+i*.97, 34, .5, 3.2, VOID, .06)
            else:
                w.panel(2.35, 34, 3.2, 3.2, VOID, .06)
    n = 12 if m.detail else 8
    m.column(-5.5, 25, 0, 3, EAVE+1, STONE, n, cap=False)
    m.column(-5.5, 25, EAVE+.5, 3.3, .6, TRIM, n)
    m.column(-5.5, 25, EAVE+1.1, 3.4, 5.5, ROOF, n, .1, cap=False)
    m.box(-11.2, 19.5, 0, 9.6, 11, 5, STONE, top="8f8a82", bottom=False)
    m.box(11.7, 20, 0, 8.6, 10, 5.5, STONE, top="8f8a82", bottom=False)
    if m.detail:
        m.box(-11, 21, 5, 3, 2, 1.1, metal("7fa39a"), bottom=False)
    # The front range has a second gable that looks into the court.
    g = m.wall((9.7, CS+.15), (-6.7, CS+.15))
    gabled(m, g, EAVE-.8, EAVE+.6, 32.7, 12.4)
    arcade(m, g, g.length/2, 23.5, 3, 1.7, 3.4)
    for a, b in (((CW, 5), (CW, 9)), ((CE, 9), (CE, 5))):
        d = m.wall(a, b)
        dormer(m, d, 2, EAVE-.5, 3.8, 24.6, 27.6, 6.5, .1)
    d = m.wall((3, CN), (7, CN))
    dormer(m, d, 2, EAVE-.5, 3.8, 24.6, 27.4, 5, .1)


def build(m):
    ranges(m)
    pavilion(m, -43.5, -41.3, -27.7, -23.2, dict(S="triple", W="pair"))
    pavilion(m, 28.9, -41.3, 44.7, -23.2, dict(S="oriel", E="pair"))
    pavilion(m, 26.9, 25.1, 43.6, 44.2, dict(N="pair", E="pair"))
    pavilion(m, -44.1, 25.2, -27.8, 44.3, dict(N="pair", W="pair"))
    frontispiece(m, m.wall((-5.9, -40.6), (9.5, -40.6)), 13.6, door=False)
    frontispiece(m, m.wall((7.9, 44.2), (-9.9, 44.2)), 11.4)
    frontispiece(m, m.wall((-44.1, 6.4), (-44.1, -5.4)), 16)
    frontispiece(m, m.wall((43.5, -5.4), (43.5, 6.4)), 15.4)
    for y in (-8.45, 9.45):
        side_turret(m, -41.35, y, -1)
        side_turret(m, 40.75, y, 1)
    round_turret(m, 13, -40.1)
    porch(m)
    clock_tower(m)
    courtyard(m)
    for x, y in ((-26, -30.5), (24.5, -30.5), (-33, -20.5), (-33, 18), (33, -17), (33, 1), (33, 20), (22, -21), (-22, -17)):
        chimney(m, x, y, 24, 35)
    for x, y in ((-24.5, 37), (22, 37)):
        chimney(m, x, y, 24, 34.5, 2.2, 1.1)
