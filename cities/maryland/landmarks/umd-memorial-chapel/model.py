"""Memorial Chapel, University of Maryland. A brick Georgian church on a rise
over the campus mall, with a white four-column portico and a tall steeple.

Local +X runs along the nave to the east front. Plan and roof levels were
measured from USGS lidar, less the 42.1 m ground level at the origin.
"""
from math import pi, sin, cos
from art import rectangle, circle, brick, shingle, metal, glass, warm, washed
from details import hip, sash, doric, roundel

PLACE = dict(name="Memorial Chapel", at=[-76.94080230, 38.98415264], angle=1.05,
             group="landmark", order=30, detail=80, replace=[],
             anchor=[20, 0, 50], view=[3, 0, 17, 18.85, 62, -125])

BRICK = brick("9a4d3c")
WHITE = "f4f1e8"
STEEPLE = washed("f6f3ea")
SHADE = "d6d3ca"
SLATE = shingle("555d66")
SPIRE = shingle("4c5055")
DARK = glass("3c4850")
LAMP = warm("56605f")
LOUVER = "8b9091"
IRON = metal("33383a")
STONE = "c6bba8"
DOOR = "e6e3da"

EAVE, RIDGE = 11.05, 16.5            # nave
WEST, EAST, HALF = -28., 22., 10.8
TX, TY, TW, TL = -12.6, -.3, 16.8, 34.6   # transept
FLOOR = .3
SX = 20.                             # steeple axis


def pane(n):
    """A few occupied bays, the same at both levels of detail."""
    return LAMP if n in (2, 7, 11, 18, 23) else DARK


def block(m, x, y, w, d, top, lip=.55):
    """Brick walls under a projecting white eaves cornice."""
    ring = rectangle(x, y, w-2*lip, d-2*lip)
    m.prism(ring, -1.6, top-.75, BRICK, cap=False)
    m.box(x, y, top-.75, w-lip*1.2, d-lip*1.2, .42, WHITE, top=False)
    m.box(x, y, top-.33, w, d, .33, WHITE, top=False)
    if m.detail:
        m.box(x, y, -.2, w-2*lip+.16, d-2*lip+.16, .5, STONE)
    return m.walls(ring)


def dentils(m, w, z, a, b, step=.62, out=.3, size=.26):
    if m.detail:
        n = max(1, round((b-a)/step))
        for i in range(n):
            s = a+(i+.5)*(b-a)/n
            w.panel(s, z, size, .2, SHADE, out)


def nave(m):
    south, east, north, west = block(m, (WEST+EAST)/2, 0, EAST-WEST, HALF*2, EAVE)
    a, b = WEST+HALF, EAST
    m.quad((WEST, -HALF, EAVE), (EAST, -HALF, EAVE), (b, 0, RIDGE), (a, 0, RIDGE), SLATE)
    m.quad((EAST, HALF, EAVE), (WEST, HALF, EAVE), (a, 0, RIDGE), (b, 0, RIDGE), SLATE)
    m.tri((WEST, HALF, EAVE), (WEST, -HALF, EAVE), (a, 0, RIDGE), SLATE)
    m.tri((EAST-.25, -HALF+.2, EAVE-.1), (EAST-.25, HALF-.2, EAVE-.1), (EAST-.25, 0, RIDGE-.1), WHITE)
    m.rail([(EAST-.1, -HALF+.1, EAVE-.12), (EAST-.1, 0, RIDGE-.14), (EAST-.1, HALF-.1, EAVE-.12)],
           .2, WHITE, 4)
    # Five tall arched bays between the transept and the front.
    x0, x1 = TX+TW/2, EAST-.9
    for side, w in enumerate((south, north)):
        def at(x):
            return x-WEST-.55 if side == 0 else EAST-.55-x
        for i in range(5):
            s = at(x0+(i+.5)*(x1-x0)/5)
            sash(w, s, 3.5, 1.75, 5.3, pane(i+side*5), WHITE)
            w.panel(s, .75, 1.05, 1.05, WHITE, .05)
            w.panel(s, .85, .85, .85, DARK, .08)
        sash(w, at(-24.6), 3.5, 1.5, 4.6, DARK, WHITE)
        dentils(m, w, EAVE-.62, *sorted((at(x0+.3), at(EAST-.6))))
    for s in (2.7, west.length-2.7):
        sash(west, s, 3.5, 1.5, 4.6, DARK, WHITE)
    return east


def transept(m):
    walls = block(m, TX, TY, TW, TL, EAVE)
    hip(m, TX, TY, EAVE, TW, TL, 4.3, SLATE, TL-TW)
    for k, w in enumerate((walls[0], walls[2])):
        c = w.length/2
        for i in (-1, 0, 1):
            sash(w, c+i*4.6, 3.5, 1.75, 5.3, pane(10+i+k*8), WHITE)
            if i:
                w.panel(c+i*4.6, .75, 1.05, 1.05, WHITE, .05)
                w.panel(c+i*4.6, .85, .85, .85, DARK, .08)
        # Side door at each arm.
        w.box(c, 0, 2.3, .3, 2.75, WHITE, .1)
        w.panel(c, .1, 1.45, 2.2, DOOR, .27)
        dentils(m, w, EAVE-.62, .3, w.length-.3)
    for w in (walls[1], walls[3]):
        for s in (3.1, w.length-3.1):
            sash(w, s, 3.5, 1.5, 5.3, DARK, WHITE)


def west_chapel(m):
    """Low chapel with a clipped west end and hipped roof."""
    def plan(g):
        x0, x1, h, c = -43.5+g, WEST+1, 5.6-g, 1.9-g*.4
        return [(x0+c, -h-.4), (x1, -h-.4), (x1, h-.4), (x0+c, h-.4), (x0, h-c-.4), (x0, -h+c-.4)]
    wall = plan(.4)
    m.prism(wall, -1.4, 4.8, BRICK, cap=False)
    m.prism(plan(.05), 4.75, 5.2, WHITE, cap=False, bottom=True)
    r = plan(0)
    p, q = (-37.9, -.4, 8.1), (WEST+1, -.4, 8.1)
    z = [(*v, 5.2) for v in r]
    m.quad(z[0], z[1], q, p, SLATE)
    m.quad(z[2], z[3], p, q, SLATE)
    for i, j in ((3, 4), (4, 5), (5, 0)):
        m.tri(z[i], z[j], p, SLATE)
    ws = m.walls(wall)
    for k, w in ((0, ws[0]), (1, ws[2])):
        for i in range(4):
            s = 2+i*3.2
            sash(w, s if k == 0 else w.length-s, 1.3, 1.15, 2.6, pane(20+i+k*3), WHITE)
    c = ws[4].length/2
    ws[4].box(c, 0, 2.5, .34, 3.1, WHITE, .1)
    ws[4].panel(c, .1, 1.7, 2.4, DOOR, .3)
    if m.detail:
        m.light(-44.2, -.4, 3, 4.5, "ffc488")


def portico(m, front):
    x0, x1, h = EAST-.6, 26.45, 8.
    top, peak = 11.2, 15.15
    # Paved floor and four broad steps down to the approach.
    m.box((x0+x1+.5)/2, 0, -1.7, x1+.5-x0, 17.2, FLOOR+1.7, STONE)
    for i in range(4):
        x = x1+.5+i*.48
        m.box(x+.24, 0, -1.7, .48, 13.8, 1.7+FLOOR-(i+1)*.21, STONE)
    for s in (-1, 1):
        m.box(x1+1.55, s*7.25, -1.6, 2.1, .6, 2.15, BRICK, top=STONE)
        if m.detail:
            for v in (6.75, 2.2):
                m.rail([(x1+.55, s*v, FLOOR), (x1+.55, s*v, 1.2), (x1+2.3, s*v, .3),
                        (x1+2.3, s*v, -.6)], .035, IRON, 4)
    # Entablature with a coffered porch ceiling behind it.
    mid, deep = (x0+x1)/2, x1-x0
    m.box(mid, 0, 9.35, deep-.25, 2*h-.5, 1.1, WHITE, top=False)
    m.box(mid, 0, 10.45, deep, 2*h, .22, SHADE, top=False)
    m.box(mid, 0, 10.67, deep+.3, 2*h+.35, .53, WHITE)
    # Roof and white pediment, with the ox-eye window.
    a, b = h+.17, x1+.15
    m.quad((x0, -a, top), (b, -a, top), (b, 0, peak), (x0, 0, peak), SLATE)
    m.quad((b, a, top), (x0, a, top), (x0, 0, peak), (b, 0, peak), SLATE)
    f = m.wall((x1-.15, -h), (x1-.15, h))
    m.tri(f.pt(.1, top), f.pt(2*h-.1, top), f.pt(h, peak-.05), WHITE)
    for s in (-1, 1):
        p, q = (x1, s*(a-.05), top+.0), (x1, 0, peak-.12)
        m.beam(p, q, .24, WHITE, 4)
        if m.detail:
            for i in range(17):
                t = (i+.6)/17.4
                f.panel(h+s*h*(1-t), top+(peak-top)*t-.5, .2, .19, SHADE, .06)
    roundel(f, h, 12.65, .88, DARK, WHITE, .1, .17, 20 if m.detail else 12)
    if m.detail:
        for d in (-.24, .24):
            f.panel(h+d, 12.05, .06, 1.2, WHITE, .14)
            f.panel(h, 12.62+d, 1.2, .06, WHITE, .145)
        g = m.wall((x1+.15, -h), (x1+.15, h))
        dentils(m, g, 10.47, 0, 2*h, .5, -.09, .24)
        for s in (h-2.75, h+2.75, .9, 2*h-.9):
            roundel(m.wall((x1-.12, -h), (x1-.12, h)), s, 9.98, .27, WHITE, SHADE, .03, .07, 10)
    # Four columns, wider in the centre, and pilasters against the brick.
    for y in (-7.05, -2.75, 2.75, 7.05):
        doric(m, 25.65, y, FLOOR, 9.05, .54, WHITE, WHITE)
        m.box(25.65, y, FLOOR, 1.35, 1.35, .2, WHITE)
    c = front.length/2
    for s in (-1, 1):
        front.box(c+s*7.05, FLOOR, .9, .4, 9.05, WHITE, .2)
    for i in (-1, 0, 1):
        s, w, t = c+i*4.65, 2.1 if i else 2.7, 3.35 if i else 4.0
        front.box(s, FLOOR, w, .24, t-.3, WHITE, .1)
        front.box(s, t, w+.4, .44, .35, WHITE, .2)
        front.panel(s, FLOOR+.02, 1.35 if i else 1.6, 2.5 if i else 2.75, DOOR, .25)
        sash(front, s, 5.35, 1.3 if i else 1.45, 2.75 if i else 3.1, DARK if i else LAMP, WHITE)
        if m.detail:
            front.panel(s, FLOOR+.02, .05, 2.5 if i else 2.75, "8f8e88", .27)
            for z in (.55, 1.4, 2.1):
                for d in (-.36, .36):
                    front.panel(s+d, FLOOR+z-.25, .4, .5, "cfccc3", .275)
        m.light(23.4, i*4.65, 5, 5.5, "ffc182")


def quarter(m, x, w, face):
    """Repeat work on the four faces of a square stage."""
    for wall in m.walls(rectangle(x, 0, w, w)):
        face(wall, w/2)


def steeple(m):
    x, d = SX, m.detail
    m.box(x, 0, 10, 7.2, 7.2, 7.4, BRICK, top=False, bottom=False)
    m.box(x, 0, 17.35, 7.45, 7.45, .5, STEEPLE)
    m.box(x, 0, 17.85, 8.0, 8.0, .6, STEEPLE)
    if d:
        quarter(m, x, 7.45, lambda w, c: dentils(m, w, 17.6, 0, w.length, .5, .04, .25))
    # Clock stage: a plinth, corner blocks and a round hood on every face.
    m.box(x, 0, 18.45, 6.5, 6.5, .5, STEEPLE)
    m.box(x, 0, 18.95, 5.8, 5.8, 2.3, STEEPLE)
    m.box(x, 0, 21.25, 6.25, 6.25, .3, STEEPLE)
    m.box(x, 0, 21.55, 5.45, 5.45, 1.35, STEEPLE)

    def clock(w, c):
        n = 14 if d else 8
        r, z, out = 1.42, 20.35, .32
        top = [(c+r*cos(pi*i/n), z+.35+r*sin(pi*i/n)) for i in range(n+1)]
        for (s, u), (t, v) in zip(top, top[1:]):
            m.tri(w.pt(c, z, out), w.pt(s, u, out), w.pt(t, v, out), STEEPLE)
            m.quad(w.pt(s, u, out), w.pt(s, u, -.3), w.pt(t, v, -.3), w.pt(t, v, out), SHADE)
        w.box(c, 18.95, 2*r, .33, z+.35-18.95, STEEPLE, .155)
        roundel(w, c, 20.3, 1.1, washed("dfe9e4"), "2b3236", .36, .3, 24 if d else 12)
        if d:
            for i in range(12):
                a = pi*i/6
                m.beam(w.pt(c+.86*sin(a), 20.3+.86*cos(a), .4),
                       w.pt(c+1.02*sin(a), 20.3+1.02*cos(a), .4), .03, WHITE, 3)
            for a, l in ((.9, .45), (3.1, .72)):
                m.beam(w.pt(c, 20.3, .41), w.pt(c+l*sin(a), 20.3+l*cos(a), .41), .045, "2b3236", 4)
            for s in (-1, 1):
                w.box(c+s*2.35, 18.95, .55, .25, 2.3, STEEPLE, .1)
    quarter(m, x, 5.8, clock)

    # Belfry: louvred arches between paired columns, a pediment each way.
    m.box(x, 0, 22.9, 5.0, 5.0, .3, STEEPLE)
    m.box(x, 0, 23.2, 4.15, 4.15, 4.3, STEEPLE, top=False)
    m.box(x, 0, 27.3, 4.75, 4.75, .55, STEEPLE)
    m.box(x, 0, 27.85, 5.25, 5.25, .35, STEEPLE)

    def belfry(w, c):
        w.arch(c, 23.45, 1.75, 3.55, STEEPLE, .05, 10 if d else 5)
        w.arch(c, 23.55, 1.45, 3.25, LOUVER, .09, 10 if d else 5)
        if d:
            for i in range(15):
                z = 23.65+i*.2
                rise = max(0, z+.07-26.075)
                w.panel(c, z, 2*(.7**2-rise**2)**.5, .07, SHADE, .12)
        for s in (-1.75, -1.12, 1.12, 1.75):
            if d:
                m.column(*w.xy(c+s, .14), 23.2, .17, 4.1, STEEPLE, 8, .14, cap=False)
            elif abs(s) < 1.5:
                w.box(c+s*1.28, 23.2, .8, .2, 4.1, STEEPLE, .1)
        out = .5
        a, b, p = w.pt(c-2.55, 28.2, out), w.pt(c+2.55, 28.2, out), w.pt(c, 29.4, out)
        e = w.pt(c, 29.4, -c)
        m.tri(a, b, p, STEEPLE)
        m.quad(b, w.pt(c+2.55, 28.2, -c), e, p, SHADE)
        m.quad(w.pt(c-2.55, 28.2, -c), a, p, e, SHADE)
        if d:
            m.rail([a, p, b], .1, STEEPLE, 4)
            dentils(m, w, 27.9, c-2.3, c+2.3, .4, .32, .18)
    quarter(m, x, 4.15, belfry)

    # Eight-sided lantern, then the smaller drum with oval vents.
    R, ph = 1/cos(pi/8), pi/8
    m.column(x, 0, 28.2, 2.1*R, 1.0, STEEPLE, 8, phase=ph)
    m.column(x, 0, 29.2, 1.8*R, 3.4, STEEPLE, 8, cap=False, phase=ph)
    m.column(x, 0, 32.55, 2.0*R, .35, STEEPLE, 8, phase=ph)
    m.column(x, 0, 32.9, 2.25*R, .4, STEEPLE, 8, phase=ph)
    for w in m.walls(circle(x, 0, 1.8*R, 8, ph)):
        c = w.length/2
        w.arch(c, 29.5, .92, 2.75, WHITE, .04, 8 if d else 4)
        w.arch(c, 29.58, .74, 2.55, DARK, .07, 8 if d else 4)
        if d:
            w.panel(c, 29.58, .05, 2.4, WHITE, .1)
            for z in (30.1, 30.6, 31.1, 31.6):
                w.panel(c, z, .74, .05, WHITE, .1)
            m.column(*w.xy(0, .08), 29.2, .17, 3.4, STEEPLE, 6, .14, cap=False)
    m.column(x, 0, 33.3, 1.62*R, 1.6, STEEPLE, 8, cap=False, phase=ph)
    m.column(x, 0, 34.9, 1.62*R, .35, STEEPLE, 8, 1.95*R, cap=False, phase=ph)
    if d:
        for w in m.walls(circle(x, 0, 1.62*R, 8, ph)):
            roundel(w, w.length/2, 34.1, .42, LOUVER, WHITE, .04, .1, 12)

    # Slate spire with bell-cast foot, and an open scrolled finial.
    m.lathe(x, 0, [(1.95*R, 35.25), (1.5*R, 36.1), (1.2*R, 37.6), (.13, 46.8)], SPIRE, 8)
    m.column(x, 0, 46.6, .2, .3, IRON, 6)
    m.column(x, 0, 46.8, .07, 2.4, IRON, 5)
    m.ellipsoid(x, 0, 47.15, .26, .26, .22, IRON, 6, 4)
    m.ellipsoid(x, 0, 49.05, .2, .2, .25, IRON, 6, 4)
    for a in (0, pi/2):
        for s in (-1, 1):
            u, v = s*cos(a), s*sin(a)
            path = [(.06, 47.4), (.42, 47.55), (.62, 47.95), (.4, 48.2), (.27, 47.95)]
            path = path if d else path[::2]
            m.rail([(x+u*r, v*r, z) for r, z in path], .05, IRON, 3)


def approach(m):
    """Brick landings and stone flights falling toward the mall."""
    with m.drape():
        m.box(31.6, 0, .05, 6.2, 10.5, .06, brick("a4614c"), bottom=False)
        for a, b in ((34.9, 37.1), (39.6, 41.9), (44.2, 46.6), (48.8, 51.0)):
            m.box((a+b)/2, 0, .05, b-a, 9.6, .08, STONE, bottom=False)
            if m.detail:
                for i in range(1, 5):
                    m.box(a+(b-a)*i/5, 0, .09, .07, 9.5, .06, "958b7b", bottom=False)
        for a, b in ((37.1, 39.6), (41.9, 44.2), (46.6, 48.8)):
            m.box((a+b)/2, 0, .05, b-a, 9.6, .06, brick("a4614c"), bottom=False)


def build(m):
    front = nave(m)
    transept(m)
    west_chapel(m)
    portico(m, front)
    steeple(m)
    approach(m)
