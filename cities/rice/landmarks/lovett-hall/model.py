"""Lovett Hall, Rice University, Houston.

Local x runs from the quadrangle front (negative) to the entrance front
(positive), and y runs north along the building. The plan, axis and roof
heights come from USGS lidar. Openings and ornament are estimates.
"""
from math import cos, pi, sin

from art import ashlar, brick, circle, earcut, glass, lit, metal, np, pavers, warm
from details import roundel

PLACE = dict(name="Lovett Hall", at=[-95.397825936, 29.719022325], angle=24.5,
             group="attraction", view=[0, 0, 8, 19.1, 57, -112], detail=62, replace=[],
             anchor=[0, 0, 23])

HALF, FACE = 44.9, 8.6          # measured half length and half width
TOWER, SHOULDER = 8.4, 19.9     # measured central block and its roof
BELT, EAVE, RAIL = 5.9, 14.2, 15.7
BAY, STEP = 4.3, 4.5
DECK = .4                       # paving clears the slight rise to the west
COURSES = [.95+.72*i for i in range(7)]

BRICK = brick("cb9478")
INNER = brick("b57f67")
STONE = ashlar("e6dccb")
RED, PALE, TRIM = "bd7d62", "f0e8d9", "e2d6c2"
ROOF, GREEN, MARBLE = "696c74", "71837b", "66675f"
DARK = metal("39403f")
VENT = glass("353c3f")


def pane(key):
    """The same few rooms stay occupied at both levels of detail."""
    return warm("45525a") if (key*37+key//5*11) % 23 in (2, 7, 13, 18) else glass("3f4d57")


def facing(m, points, normal, tint):
    """A quad whose front looks along the given direction."""
    a, b, c = [np.array(p) for p in points[:3]]
    if np.dot(np.cross(b-a, c-a), normal) < 0:
        points = points[::-1]
    m.quad(*points, tint)


class Front:
    """One long elevation addressed by north coordinate."""

    def __init__(self, m, side):
        self.m, self.side = m, side
        self.w = m.wall((side*FACE, -side*HALF), (side*FACE, side*HALF))

    def s(self, y):
        return HALF+self.side*y

    def xy(self, y, out=0.):
        return self.w.xy(self.s(y), out)

    def pt(self, y, z, out=0.):
        return self.w.pt(self.s(y), z, out)

    def panel(self, y, z, w, h, tint, out=0.):
        self.w.panel(self.s(y), z, w, h, tint, out)

    def span(self, a, b, z, top, tint, out=0.):
        self.panel((a+b)/2, z, abs(b-a), top-z, tint, out)

    def box(self, y, z, w, d, h, tint, out=0.):
        self.w.box(self.s(y), z, w, d, h, tint, out)

    def flat(self, a, b, z, near, far, tint, up=1):
        facing(self.m, [self.pt(a, z, near), self.pt(b, z, near), self.pt(b, z, far), self.pt(a, z, far)],
               (0, 0, up), tint)

    def cheek(self, y, z, top, near, far, tint, north):
        facing(self.m, [self.pt(y, z, near), self.pt(y, z, far), self.pt(y, top, far), self.pt(y, top, near)],
               (0, north, 0), tint)


def spandrel(f, a, b, spring, top, centres, r, tint, *, out=0., depth=.6, n=10):
    """Wall above a springline, cut by a row of real semicircular openings."""
    w = f.w
    lo, hi = sorted((f.s(a), f.s(b)))
    ring = [(lo, spring)]
    for c in sorted(f.s(y) for y in centres):
        arc = [(c-r*cos(pi*i/n), spring+r*sin(pi*i/n)) for i in range(n+1)]
        ring += arc
        if depth:
            for p, q in zip(arc, arc[1:]):
                w.model.quad(w.pt(*q, out), w.pt(*p, out), w.pt(*p, out-depth), w.pt(*q, out-depth), PALE)
    ring += [(hi, spring), (hi, top), (lo, top)]
    ring = [p for i, p in enumerate(ring) if abs(p[0]-ring[i-1][0])+abs(p[1]-ring[i-1][1]) > 1e-6]
    ends = np.array([len(ring)], dtype=np.uint32)
    for t in earcut.triangulate_float64(np.array(ring, dtype=np.float64), ends).reshape(-1, 3):
        w.model.tri(*[w.pt(*ring[i], out) for i in t], tint)


def voussoirs(f, y, z, r, wide, colors, out, n=11):
    def p(i, d):
        return f.w.pt(f.s(y)+d*cos(pi*i/n), z+d*sin(pi*i/n), out)
    for i in range(n):
        f.m.quad(p(i, r), p(i, r+wide), p(i+1, r+wide), p(i+1, r), colors[i % len(colors)])


def opening(w, s, z, width, h, key, out=.1, arched=True, bars=True):
    if not w.model.detail:
        w.panel(s, z, width, h-(width*.12 if arched else 0), pane(key), out)
        return
    draw = (lambda *a: w.arch(*a, 6)) if arched else w.panel
    draw(s, z-.12, width+.3, h+.27, PALE, out-.045)
    draw(s, z, width, h, pane(key), out)
    if bars:
        w.panel(s, z, .07, h-.08, DARK, out+.03)
        w.panel(s, z+h*.55, width, .07, DARK, out+.03)


def stripes(f, a, b, levels=COURSES, out=.045, h=.2):
    for z in levels:
        f.span(a, b, z, z+h, RED, out)


def balustrade(f, a, b, z, h, out=0., pitch=.62):
    mid, long = (a+b)/2, abs(b-a)
    f.box(mid, z+h-.2, long, .34, .2, PALE, out)
    if f.m.detail:
        f.box(mid, z, long, .3, .14, PALE, out)
        n = max(1, round(long/pitch))
        for i in range(n):
            f.m.box(*f.xy(a+(b-a)*(i+.5)/n, out), z+.14, .2, .2, h-.34, PALE, top=False, bottom=False)
    else:
        f.span(a, b, z, z+h-.2, TRIM, out)


def shaft(m, x, y, z, h, r, tint=PALE, capital=.42):
    if not m.detail:
        m.column(x, y, z, r, h, tint, 4, cap=False, phase=pi/4)
        return
    n = 10
    m.column(x, y, z, r, h-capital, tint, n, r*.9, cap=False)
    m.column(x, y, z+h-capital, r*.95, capital, TRIM, n, r*1.55)
    m.column(x, y, z, r*1.35, .2, TRIM, n)


def scroll(m, x, y, r):
    if m.detail:
        m.dome(x, y, RAIL+.12, r, r*1.2, TRIM, 8, 3)


def balcony(f, y, z, w, stone=False):
    if stone or f.m.detail:
        f.box(y, z-.16, w, .75, .16, PALE if stone else DARK, .4)
    if stone:
        f.box(y, z, w, .16, .85, PALE, .7)
    elif f.m.detail:
        f.box(y, z+.8, w, .06, .07, DARK, .72)
        for i in range(9):
            f.panel(y-w/2+w*(i+.5)/9, z, .06, .8, DARK, .74)
    else:
        f.panel(y, z, w, .8, DARK, .7)


def cornice(f, a, b):
    """Green tile frieze, brackets and coping below the balustrade."""
    mid, long = (a+b)/2, abs(b-a)
    f.span(a, b, EAVE-.62, EAVE-.12, GREEN, .05)
    f.box(mid, EAVE-.12, long, 1.2, .32, PALE, -.1)
    if f.m.detail:
        n = round(long/1.43)
        for i in range(n):
            f.box(a+(b-a)*(i+.5)/n, EAVE-.55, .26, .5, .43, TRIM, .22)
    balustrade(f, a, b, EAVE+.2, RAIL-EAVE-.2, .1)


def block(f, a, b, top, out, returns=True):
    """Shallow bay with a banded stone base and a coped brick parapet."""
    mid, long = (a+b)/2, abs(b-a)
    f.span(a, b, -.5, BELT, STONE, out)
    f.span(a, b, BELT, top-.25, BRICK, out)
    if returns:
        for y in (a, b):
            north = 1 if y == max(a, b) else -1
            f.cheek(y, -.5, BELT, out, -.7, STONE, north)
            f.cheek(y, BELT, top-.1, out, -.7, BRICK, north)
    f.box(mid, top-.28, long+.2, out+.95, .28, PALE, (out-.71)/2)
    f.box(mid, BELT-.12, long+.16, .5, .3, PALE, out+.04)
    f.span(a, b, 12.35, 12.65, PALE, out+.05)
    stripes(f, a, b, out=out+.045)


def arcade_wing(m, f, sign):
    """Seven open arches facing the quadrangle, under the brick upper floors."""
    a, b, north = sign*TOWER, sign*(TOWER+7*BAY), sign > 0
    back, spring, r = -3.6, 2.95, 1.76
    ys = [sign*(TOWER+BAY*(i+.5)) for i in range(7)]
    spandrel(f, a, b, spring, BELT, ys, r, STONE, depth=.75, n=10 if m.detail else 6)
    f.span(a, b, -.5, 5.3, INNER, back)
    f.flat(a, b, DECK, .2, back, pavers("c39a84"))
    f.flat(a, b, 5.3, 0, back, TRIM, -1)
    f.span(a, b, -.5, DECK, STONE, .2)
    f.cheek(b, 0, 5.3, 0, back, INNER, -sign)
    f.box(a+sign*.12, DECK, .26, .75, spring-DECK, STONE, -.37)
    f.box(b-sign*.12, DECK, .26, .75, spring-DECK, STONE, -.37)
    f.span(a, b, BELT, EAVE+.2, BRICK)
    count, gap, wide = (2, 1.15, .8) if north else (3, 1.08, .76)
    for i, y in enumerate(ys):
        s = f.s(y)
        for d in (-.5, .5):
            opening(f.w, s+d, 1.75, .68, 2.1, 11+i*3+int(d*2)+north*31, back+.12, bars=False)
        if m.detail:
            voussoirs(f, y, spring, r, .38, (PALE, RED), .045)
            f.panel(y, .6, 1.1, .6, VENT, back+.07)
            voussoirs(f, y, spring, r+.38, .14, (PALE,), .07, 9)
            if i % 3 == 1:
                m.box(*f.xy(y, -1.8), 4.1, .3, .3, .5, lit("ffd49a"))
                m.light(*f.pt(y, 3.2, -1.8), 6, "ffc890")
        if i:
            edge = y-sign*BAY/2
            x, v = f.xy(edge, -.36)
            shaft(m, x, v, DECK, spring-.12-DECK, .37, "d2b9ad", .5)
            m.box(x, v, spring-.12, .86, .84, .13, PALE)
            # Attached shaft and the pier that breaks through the balustrade.
            shaft(m, *f.xy(edge, .3), BELT+.18, 4.65, .25, PALE, .5)
            f.box(edge, 10.73, .7, .75, RAIL-10.6, PALE, .2)
            f.panel(edge, 12.1, .4, 1.5, GREEN, .61)
            scroll(m, *f.xy(edge, .15), .42)
        # The two halves have different window rhythms.
        f.panel(y, 9.95, count*gap+.2, .75, PALE, .05)
        for j in range(count):
            opening(f.w, s+(j-(count-1)/2)*gap, 10.75, wide, 2.45, 80+i*5+j+north*47)
        if north or i % 2:
            opening(f.w, s, 6.5, 1.15, 2.55, 150+i*3+north*7, arched=False)
            balcony(f, y, 6.45, 1.8)
        elif i < 6:
            f.panel(y, 7.05, .95, 1.65, PALE, .07)
            if m.detail:
                f.panel(y, 7.2, .67, 1.35, TRIM, .1)
        else:
            opening(f.w, s, 7.0, .75, 1.35, 199, arched=False)
    cornice(f, a, b)
    f.box((a+b)/2, BELT-.12, abs(b-a), .6, .3, PALE, .14)
    a, y = b, (b+sign*HALF)/2
    block(f, a, sign*HALF, 16.2, .25)
    opening(f.w, f.s(y), 10.6, .95, 2.75, 60+sign, .35)
    opening(f.w, f.s(y), 6.75, 1.1, 2.1, 66+sign, .35, False)
    opening(f.w, f.s(y), .5, 1.25, 3.2, 70+sign, .35)
    if not north:
        balcony(f, y, 10.35, 1.8, stone=True)


def entrance_wing(m, f, sign):
    """Paired double-height arches, a bay with a balcony, then the outer wing."""
    a, b, c, d = [sign*v for v in (TOWER, TOWER+3*STEP, 27.5, HALF)]
    floor, spring, back, north = 6.2, 11.9, -3.2, sign > 0
    f.span(a, b, -.5, floor, STONE)
    stripes(f, a, b)
    f.flat(a, b, floor, 0, back, pavers("b99b88"))
    f.flat(a, b, 13.5, 0, back, TRIM, -1)
    f.span(a, b, floor, 13.5, INNER, back)
    f.cheek(b, floor, 13.5, 0, back, INNER, -sign)
    ys = [sign*(TOWER+STEP*(i+.5)) for i in range(3)]
    spandrel(f, a, b, spring, EAVE+.2, [y+k*1.12 for y in ys for k in (-1, 1)], .98, BRICK,
             n=10 if m.detail else 6)
    for i, y in enumerate(ys):
        s = f.s(y)
        x, v = f.xy(y, -.3)
        shaft(m, x, v, floor, spring-floor-.05, .27, PALE, .55)
        m.box(x, v, spring-.07, .6, .3, .14, PALE)
        for k in (-1, 1):
            f.box(y+k*(STEP/2-.075), floor, .15, .6, spring-floor, BRICK, -.3)
            balustrade(f, y+k*.3, y+k*2.05, floor, 1.05, -.2, .36)
            opening(f.w, s+k*1.1, 1.55, 1.12, 2.6, 211+i*4+k+north*17)
            opening(f.w, s+k*1.0, 10.1, .78, 1.9, 251+i*4+k+north*13, back+.12, bars=False)
            f.panel(y+k*1.1, .2, .95, .55, VENT, .07)
            if m.detail:
                voussoirs(f, y+k*1.1, 3.6, .72, .27, (PALE, RED), .07, 7)
        opening(f.w, s, 6.35, 1.3, 2.55, 290+i+north*9, back+.12, arched=False)
        if i:
            edge = y-sign*STEP/2
            f.box(edge, 11.2, .62, .5, RAIL-11.05, PALE, .14)
            scroll(m, *f.xy(edge, .1), .36)
        if m.detail:
            m.light(*f.pt(y, 9.2, -1.7), 5, "ffc890")
    f.box((a+b)/2, 6.05, abs(b-a), .55, .24, PALE, .12)
    cornice(f, a, b)
    block(f, b, c, 16.2, .42)
    y = (b+c)/2
    s = f.s(y)
    opening(f.w, s, 10.6, .95, 2.75, 320+north, .52)
    balcony(f, y, 10.35, 1.9, stone=True)
    f.box(y, 9.6, .9, .5, .6, TRIM, .65)
    opening(f.w, s, 6.75, 1.15, 2.1, 325+north*6, .52, False)
    opening(f.w, s, 1.55, 1.12, 2.6, 330+north*3, .52)
    f.panel(y, .2, .95, .55, VENT, .5)
    block(f, c, d, RAIL, 0, returns=False)
    for i in range(3):
        y = c+(d-c)*(i+.5)/3
        s = f.s(y)
        count = 3 if i == 0 else 2
        f.panel(y, 10.35, count*1.05+.2, .25, PALE, .07)
        for j in range(count):
            opening(f.w, s+(j-(count-1)/2)*1.05, 10.75, .74, 2.2, 340+i*5+j+north*19)
        if i == 1:
            # Tall grouped light under one pale arch.
            f.w.arch(s, 3.2, 2.5, 5.7, PALE, .07, 8)
            for j in (-1, 0, 1):
                opening(f.w, s+j*.72, 3.5, .5, 3.9, 372+j, .13, bars=False)
        else:
            opening(f.w, s, 6.85, 1.2, 2.05, 380+i+north*5, arched=False)
        for k in (-1, 1):
            f.panel(y+k*1.25, .2, .95, .55, VENT, .07)
            if i != 1:
                opening(f.w, s+k*1.25, 1.55, 1.05, 2.5, 390+i*3+k+north*7)
                if m.detail:
                    voussoirs(f, y+k*1.25, 3.55, .7, .25, (PALE, RED), .07, 7)


def end_wall(m, sign):
    w = m.wall((-sign*-FACE, sign*HALF), (sign*-FACE, sign*HALF))
    s, long = w.length/2, w.length
    w.panel(s, -.5, long, BELT+.5, STONE, 0)
    w.panel(s, BELT, long, 16.3-BELT, BRICK, 0)
    for z in COURSES:
        w.panel(s, z, long, .2, RED, .045)
    w.box(s, BELT-.12, long+.2, .5, .3, PALE, .04)
    w.panel(s, 12.35, long, .3, PALE, .05)
    w.box(s, 16.2, long+.2, .9, .3, PALE, -.35)
    w.arch(s, 1.4, 3.7, 3.9, RED, .08, 9)
    for j in (-1, 0, 1):
        opening(w, s+j*1.2, 1.6, .8, 2.6, 410+j+sign*3, .15, bars=False)
        opening(w, s+j*1.2, 6.8, .8, 2.5, 415+j+sign*3)
    opening(w, s, 10.75, .8, 2.25, 420+sign)


def portal(m, f, out, spring, r):
    """Nested orders around the open passage."""
    n, s, inner = 16 if m.detail else 8, f.s(0), r
    orders = ((.36, .1), (.36, .24), (.42, .38)) if m.detail else ((1.14, .3),)
    for i, (wide, step) in enumerate(orders):
        voussoirs(f, 0, spring, inner, wide, (PALE, TRIM) if i == 1 else (PALE,), out+step, n)
        for k in (-1, 1):
            f.box(k*(inner+wide/2), -.5, wide, step+.12, spring+.5, TRIM if i == 1 else PALE, out+step/2-.06)
        for rad, flip in ((inner, 1), (inner+wide, -1)):
            for j in range(n):
                p, q = [(s+rad*cos(t), spring+rad*sin(t)) for t in (pi*j/n, pi*(j+1)/n)][::flip]
                m.quad(f.w.pt(*p, out+step), f.w.pt(*q, out+step), f.w.pt(*q, out), f.w.pt(*p, out), TRIM)
        inner += wide


def tower(m, west, east):
    r, spring, out, hw, x = 2.4, 6.1, .4, TOWER, FACE+.4
    for f in (west, east):
        spandrel(f, -hw, hw, spring, 10.0, [0], r, BRICK, out=out, depth=0, n=16 if m.detail else 8)
        for k in (-1, 1):
            f.span(k*r, k*hw, -.5, BELT, STONE, out)
            f.span(k*r, k*hw, BELT, spring, BRICK, out)
            stripes(f, k*4.1, k*hw, out=out+.045)
            f.box(k*(hw+4.1)/2, BELT-.12, hw-4.1, .5, .3, PALE, out+.06)
            f.box(k*3.95, -.5, .32, .25, 10.35, PALE, out+.08)
        portal(m, f, out, spring, r)
        f.box(0, 9.75, 8.2, .4, .28, PALE, out+.1)
    # Vaulted passage through the building.
    n = 14 if m.detail else 7
    ring = [(r, -.1), *[(r*cos(pi*i/n), spring+r*sin(pi*i/n)) for i in range(n+1)], (-r, -.1)]
    for (y, z), (u, v) in zip(ring, ring[1:]):
        m.quad((-x, y, z), (x, y, z), (x, u, v), (-x, u, v), ashlar("ddd0bd"))
    m.quad((-x, -r, DECK), (x, -r, DECK), (x, r, DECK), (-x, r, DECK), pavers("c8aa94"))
    if m.detail:
        for wall in (m.wall((-x, r), (x, r)), m.wall((x, -r), (-x, -r))):
            for i in range(5):
                wall.panel(x, .95+.95*i, 2*x, .2, RED, .04)
    for u in (-5, 0, 5):
        m.light(u, 0, 3.4, 7.5, "ffc27e")
    m.box(0, 0, 5.2, .5, .5, .85, lit("ffd49a"))
    if m.detail:
        m.box(0, 0, 6.05, .62, .62, .12, DARK)
        m.beam((0, 0, 6.1), (0, 0, 8.45), .04, DARK, 4)
    # Brick shaft above the wings.
    for wall in (m.wall((-x, -hw), (x, -hw)), m.wall((x, hw), (-x, hw))):
        wall.panel(x, -.5, 2*x, SHOULDER+.4, BRICK, 0)
        for z in (13.7, 17.9):
            wall.panel(x, z, 2*x, .3, PALE, .05)
        wall.box(x, SHOULDER-.25, 2*x+.2, .6, .35, PALE, -.18)
        for u in (3.5, 2*x-3.5):
            opening(wall, u, 16.0, .7, 1.6, 430)
    m.quad((-x, -hw, SHOULDER-.1), (x, -hw, SHOULDER-.1), (x, hw, SHOULDER-.1), (-x, hw, SHOULDER-.1), "d9d5cb")
    west_tower(m, west, out)
    east_tower(m, east, out)
    # Lidar shows two raised cross walls between lower shoulder roofs.
    for y, d in ((-4.75, 1.1), (3.85, 2.9)):
        m.box(-4.3, y, SHOULDER-.1, 8.6, d, 1.7, "ddd6c8", bottom=False)
        m.box(4.3, y, SHOULDER-.1, 8.6, d, 2.6, "e3dccf", bottom=False)
    for f, top in ((west, 21.6), (east, 22.5)):
        f.box(0, SHOULDER-.1, 10.6, .7, top-SHOULDER-.15, PALE, out-.3)
        f.box(0, top-.3, 11.1, 1.0, .3, TRIM, out-.3)
        f.panel(0, SHOULDER+.45, 6.6, top-SHOULDER-1.05, TRIM, out+.09)
        for k in (-1, 1):
            f.box(k*5.05, 17.9, 1.0, 1.0, top-17.75, PALE, out-.2)


def west_tower(m, f, out):
    hw, mid = TOWER, f.s(0)
    f.span(-hw, hw, 10.0, 14.6, BRICK, out)
    for i, y in enumerate((-2.75, -.62, .62, 2.75)):
        opening(f.w, mid+y, 10.45, .92, 2.3, 440+i, out+.1)
    if m.detail:
        for y, r in ((-2.75, .78), (0, 1.32), (2.75, .78)):
            voussoirs(f, y, 12.05 if y == 0 else 12.3, r, .2, (PALE,), out+.06, 12)
    for y, z in ((-6.4, 7.3), (6.4, 8.0)):
        opening(f.w, f.s(y), z, .6, 2.0, 450+int(y), out+.1, False, bars=False)
    f.box(0, 13.65, 2*hw, .3, .3, PALE, out+.05)
    # Open six-arch gallery on the top floor.
    floor, spring, half, back = 14.6, 16.85, 4.75, out-1.7
    for k in (-1, 1):
        f.span(k*half, k*hw, floor, SHOULDER-.1, BRICK, out)
        f.span(k*half, k*hw, 17.9, 18.2, PALE, out+.05)
        f.cheek(k*half, floor, 17.6, out, back, INNER, -k)
        opening(f.w, f.s(k*6.6), 15.2, .85, 2.1, 460+k, out+.1)
    ys = [(i-2.5)*1.55 for i in range(6)]
    spandrel(f, -half, half, spring, SHOULDER-.1, ys, .64, STONE, out=out, depth=.4, n=8 if m.detail else 5)
    f.span(-half, half, floor, 17.6, INNER, back)
    f.flat(-half, half, floor, out, back, TRIM)
    f.flat(-half, half, 17.55, out, back, TRIM, -1)
    for i in range(7):
        shaft(m, *f.xy((i-3)*1.55, out-.2), floor, spring-floor, .16, PALE, .3)
    for i, y in enumerate(ys):
        opening(f.w, f.s(y), 14.85, .8, 2.2, 470+i*2, back+.12, bars=False)
    if m.detail:
        for i in range(5):
            roundel(f.w, f.s((i-2)*1.55), 18.35, .24, MARBLE, TRIM, out+.05, .07, 8)
    f.box(0, floor-.12, 2*half+.4, .5, .2, PALE, out+.1)


def east_tower(m, f, out):
    hw = TOWER
    f.span(-hw, hw, 10.0, SHOULDER-.1, BRICK, out)
    for k in (-1, 1):
        # Pale quoined strips frame the central three bays.
        f.box(k*4.75, 10.0, .75, .3, 9.8, PALE, out+.08)
        if m.detail:
            stripes(f, k*4.4, k*5.1, [10.7+1.1*i for i in range(7)], out+.26, .28)
        opening(f.w, f.s(k*6.6), 11.2, .7, 2.3, 490+k, out+.1)
        opening(f.w, f.s(k*6.6), 15.45, .8, 2.1, 494+k, out+.1)
        f.span(k*5.15, k*hw, 10.0, 10.3, PALE, out+.06)
        f.span(k*5.15, k*hw, 17.9, 18.2, PALE, out+.06)
        # Slender dark marble columns beside the middle bay.
        shaft(m, *f.xy(k*1.45, out+.35), 10.3, 6.0, .25, MARBLE, .5)
        f.box(k*1.45, 10.0, .75, .85, .32, PALE, out+.32)
    f.span(-4.35, 4.35, 13.35, 14.5, "c89c80", out+.05)
    f.span(-4.35, 4.35, 18.35, 19.6, STONE, out+.05)
    for i, y in enumerate((-2.9, 0, 2.9)):
        for k in (-1, 1):
            opening(f.w, f.s(y+k*.52), 10.7, .72, 2.2, 500+i*3+k, out+.11)
            opening(f.w, f.s(y+k*.55), 14.75, .82, 2.3, 512+i*3+k, out+.14)
        if m.detail:
            roundel(f.w, f.s(y), 13.92, .4, GREEN, PALE, out+.1, .1, 12)
            roundel(f.w, f.s(y), 17.35, .24, GREEN, PALE, out+.16, .07, 8)
            voussoirs(f, y, 17.0, 1.02, .22, (PALE,), out+.08, 12)
    # Two small domed lanterns finish the entrance side.
    n = 8 if m.detail else 5
    for k in (-1, 1):
        x, y = f.xy(k*5.05, out-.2)
        m.column(x, y, 22.5, .52, .4, PALE, n)
        if m.detail:
            for u, v in circle(x, y, .36, 6):
                m.box(u, v, 22.9, .13, .13, .85, PALE, top=False, bottom=False)
        m.column(x, y, 22.9, .18 if m.detail else .38, .85, TRIM, n, cap=False)
        m.column(x, y, 23.75, .54, .16, PALE, n)
        m.dome(x, y, 23.91, .44, .62, MARBLE, n, 3 if m.detail else 2)


def roofs(m):
    """Low ridge falling to gutters inside the parapets, as measured."""
    section = [(-7.95, 14.45), (-5.3, 14.5), (0, 16.35), (5.3, 14.5), (7.95, 14.45)]
    for k in (-1, 1):
        a, b = sorted((k*TOWER, k*(HALF-.3)))
        for (u, z), (v, h) in zip(section, section[1:]):
            m.quad((u, a, z), (v, a, h), (v, b, h), (u, b, z), ROOF)
        for side in (-1, 1):
            # Solid backs only where the front has a solid parapet.
            for c, d, top in (((TOWER+7*BAY, HALF-.3, 16.0),) if side < 0 else
                              ((TOWER+3*STEP, 27.5, 16.0), (27.5, HALF-.3, RAIL-.1))):
                facing(m, [(side*7.92, k*c, 14.4), (side*7.92, k*d, 14.4), (side*7.92, k*d, top),
                           (side*7.92, k*c, top)], (-side, 0, 0), TRIM)
        facing(m, [(-FACE, k*(HALF-.45), 14.4), (FACE, k*(HALF-.45), 14.4), (FACE, k*(HALF-.45), 16.25),
                   (-FACE, k*(HALF-.45), 16.25)], (0, -k, 0), TRIM)


def build(m):
    west, east = Front(m, -1), Front(m, 1)
    for sign in (-1, 1):
        arcade_wing(m, west, sign)
        entrance_wing(m, east, sign)
        end_wall(m, sign)
        # Slanted flagpoles over both long fronts.
        for f, ys in ((west, [TOWER+BAY*(i+.5) for i in (0, 2, 4, 6)]),
                      (east, [TOWER+STEP*(i+.5) for i in range(3)])):
            for y in ys:
                m.wire(f.pt(sign*y, EAVE+.7, .3), f.pt(sign*y, EAVE+4.2, 3.2), .045, "57514b")
    tower(m, west, east)
    roofs(m)
