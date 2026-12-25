"""Cathedral Basilica of Saints Peter and Paul, Logan Square, Philadelphia.

Local -Y is the 18th Street front. The origin lies under the dome.
"""
from math import cos, sin, pi, tau, hypot
from art import (ashlar, brass, edges, glass, metal, rectangle, shingle,
                 standing_seam, warm)


def arc(cx, cy, r, a, b, n):
    return [(cx+r*cos(a+(b-a)*i/n), cy+r*sin(a+(b-a)*i/n)) for i in range(n+1)]


PLACE = dict(
    name="Cathedral Basilica of Saints Peter and Paul", at=[-75.16846112, 39.95742415],
    group="attraction", angle=-99.49, view=[0, -4, 25, 18.45, 58, 52], detail=70,
    replace=[
        [(-10.2, -47.4), (10.2, -47.4), (10.2, -43), (17.6, -43), (21, -39), (21, -34),
         (24.2, -31.5), (24.2, -26.3), (21, -23.8), (21, -10), (22, -10), (22, 10),
         (20.9, 10), (20.9, 21), (11, 21), (11, 28), (6, 33.5), (0, 34.6), (-6, 33.5),
         (-11, 28), (-11, 21.2), (-37.6, 21.2), (-37.6, 3), (-36.1, 3), (-36.1, -28.4),
         (-21, -28.4), (-21, -39), (-17.6, -43), (-10.2, -43)]],
    lot=dict(ground=[(-22, -48.4), (22, -48.4), (22, -33), (25.2, -33), (25.2, -25),
                     (23, -23), (23, 22), (12.5, 22), (12.5, 30), (6, 35.6), (-6, 35.6),
                     (-12.5, 30), (-12.5, 22.2), (-38.6, 22.2), (-38.6, -34.5), (-22, -34.5)],
             surface="plaza"))

STONE = ashlar("aa705b")      # dressed brownstone of the front
TRIM = ashlar("b98370")
SHADE = ashlar("7e5144")
RUBBLE = ashlar("94716a")     # coursed walls behind it
BAND = ashlar("9d6a59")
GRANITE = ashlar("b3b0a7")
STEP = ashlar("c6c1b5")
PAVING = "aaa59b"
COPPER = standing_seam("83b8a2")
PATINA = "76ad98"
RIB = "93c3ae"
DRUM = metal("414a48")
IRON = metal("303735")
SLATE = shingle("615e5b")
FLAT = "77746f"
BRICK = ashlar("8d5546")
PANE = glass("3b4c55")
BRONZE = metal("3a3a34")
STUD = brass("a58548")
GOLD = brass("e0ae3c")
GLOW = warm("c99a5c")

# Main walls, including both transepts and the rounded chancel.
HIGH = ([(-9.3, -41.8), (9.3, -41.8), (9.3, -9.3), (21.3, -9.3), (21.3, 9.3), (9.3, 9.3)]
        + arc(0, 23.2, 9.3, 0, pi, 18) + [(-9.3, 9.3), (-21.3, 9.3), (-21.3, -9.3), (-9.3, -9.3)])


def grow(ring, d):
    """Move each edge of a counterclockwise ring outward by d, mitred."""
    out = []
    for (ax, ay), (bx, by), (cx, cy) in zip(ring[-1:]+ring[:-1], ring, ring[1:]+ring[:1]):
        p, q = hypot(bx-ax, by-ay), hypot(cx-bx, cy-by)
        nx, ny = (by-ay)/p, (ax-bx)/p
        mx, my = (cy-by)/q, (bx-cx)/q
        k = d/(1+nx*mx+ny*my)
        out.append((bx+(nx+mx)*k, by+(ny+my)*k))
    return out


def arched(m, w, s, z, width, height, out, tint, back=0., n=8, rise=None):
    """A raised or recessed slab with a round head. Its sides run to `back`."""
    r = width/2
    rise = r if rise is None else rise
    line = [(s-r, z), (s+r, z)] + [(s+r*cos(pi*i/n), z+height-rise+rise*sin(pi*i/n)) for i in range(n+1)]
    front = [w.pt(a, b, out) for a, b in line]
    middle = w.pt(s, z+height-rise, out)
    for a, b in edges(front):
        m.tri(middle, a, b, tint)
    if back != out:
        rear = [w.pt(a, b, back) for a, b in line]
        for i in range(1, len(line)):
            j = (i+1) % len(line)
            m.quad(front[i], rear[i], rear[j], front[j], tint)


def pane(m, w, s, z, width, height, out, on=False, bars=3, rise=None):
    n = 8 if m.detail else 5
    arched(m, w, s, z, width, height, out, GLOW if on else PANE, out, n, rise)
    if m.detail:
        for i in range(1, bars):
            t = width*(i/bars-.5)
            m.wire(w.pt(s+t, z, out+.05), w.pt(s+t, z+height*.93, out+.05), .045, IRON)
        for i in range(1, max(2, int(height/1.1))):
            q = z+i*1.1
            half = width/2*(1 if q < z+height-width/2 else .8)
            m.wire(w.pt(s-half, q, out+.05), w.pt(s+half, q, out+.05), .035, IRON)


def pediment(m, w, s, z, width, h, out, tint):
    """Small gabled hood over a niche or door."""
    f = [w.pt(s-width/2, z, out), w.pt(s+width/2, z, out), w.pt(s, z+h, out)]
    b = [w.pt(s-width/2, z, 0), w.pt(s+width/2, z, 0), w.pt(s, z+h, 0)]
    m.tri(*f, tint)
    for i, j in ((0, 1), (1, 2), (2, 0)):
        m.quad(f[j], f[i], b[i], b[j], tint)


def pilaster(m, w, s, z, h, width=1.15, depth=.35):
    w.box(s, z, width, depth*2, h, STONE, top=False)
    if m.detail:
        w.box(s, z, width+.25, depth*2+.25, .5, TRIM)
        w.box(s, z+h-1.35, width+.12, depth*2+.18, .16, TRIM)
        w.box(s, z+h-.62, width+.36, depth*2+.36, .62, TRIM)


def giant(m, x, y):
    """One of the four fluted Corinthian columns, on its square pedestal."""
    n = 16 if m.detail else 8
    m.box(x, y, 1.35, 2.35, 2.35, 1.65, TRIM, bottom=False)
    if m.detail:
        m.lathe(x, y, [(1.15, 3), (1.18, 3.2), (1.0, 3.5), (.93, 3.62)], TRIM, n)
    m.column(x, y, 3.0, .93, 15.4, STONE, n, .8, cap=False)
    if m.detail:
        for i in range(n):
            a = tau*(i+.5)/n
            m.wire((x+.945*cos(a), y+.945*sin(a), 3.7), (x+.815*cos(a), y+.815*sin(a), 18.3), .04, SHADE)
        m.column(x, y, 18.32, .92, .16, TRIM, n)
        for tier, (r, z) in enumerate(((.98, 19.05), (1.12, 19.72))):
            for i in range(8):
                a = tau*(i+.5*tier)/8
                p = (x+.8*cos(a), y+.8*sin(a), z-.62)
                m.beam(p, (x+(r+.12)*cos(a), y+(r+.12)*sin(a), z), .17, TRIM, 3, .1)
    m.column(x, y, 18.4, .8, 1.95, TRIM, n, 1.12, cap=False)
    m.box(x, y, 20.35, 2.3, 2.3, .45, TRIM, top=False)


def slab(m, a, b, y0, y1, thick, tint):
    """A sloping course from (x,z) a to b, extruded along Y."""
    lo = [(a[0], a[1]-thick), (b[0], b[1]-thick)]
    v = [lo[0], lo[1], b, a]
    if a[0] > b[0]:
        v = v[::-1]
    front = [(p, y0, q) for p, q in v]
    back = [(p, y1, q) for p, q in v]
    m.quad(*front, tint)
    m.quad(*back[::-1], tint)
    for i in range(4):
        j = (i+1) % 4
        m.quad(front[j], front[i], back[i], back[j], tint)


def portico(m):
    # Pavement-to-door flight between granite end blocks.
    count = 8 if m.detail else 4
    for i in range(count):
        front = -47.3+i*2.6/count
        m.box(0, (front-41.8)/2, i*1.4/count, 17.8, -41.8-front, 1.4/count, STEP, bottom=False)
    for x in (-9.65, 9.65):
        m.box(x, -44, 0, 1.6, 4.5, 1.37, GRANITE, bottom=False)
    for x in (-8.15, -3.05, 3.05, 8.15):
        giant(m, x, -43.55)
        if m.detail and abs(x) < 4:
            m.rail([(x*.86, -44.9, 2.35), (x*.86, -47.2, 1)], .045, BRONZE, 4)

    wall = m.wall((-9.3, -41.8), (9.3, -41.8))
    mid = wall.length/2
    for x in (-8.15, 8.15):
        pilaster(m, wall, mid+x, 1.4, 19.4, 1.7)

    # Middle bay: bronze doors, plain panel and the great round-headed window.
    wall.box(mid, 1.4, 4.1, .5, 6.9, TRIM)
    wall.panel(mid, 1.45, 2.85, 6.05, BRONZE, .29)
    arched(m, wall, mid, 12.4, 4.1, 7.5, .32, TRIM, n=8 if m.detail else 5)
    arched(m, wall, mid, 12.8, 3.0, 6.1, .37, SHADE, .37)
    pane(m, wall, mid, 13.2, 2.25, 5.0, .42, True)
    wall.box(mid, 11.95, 4.4, 1.1, .5, TRIM)
    if m.detail:
        wall.box(mid, 9.3, 3.6, .24, 1.9, TRIM)
        wall.box(mid, 8.15, 4.4, .95, .3, TRIM)
        wall.box(mid, 18.6, .75, .9, 1.7, TRIM)
        for i in range(-2, 3):
            wall.box(mid+i*.75, 12.45, .32, .8, .8, TRIM)
        wall.box(mid, 13.25, 3.6, .95, .16, TRIM)
    for side in (-1, 1):
        s = mid+side*5.6
        wall.box(s, 1.4, 2.7, .4, 5.8, TRIM)
        wall.panel(s, 1.45, 1.95, 5.25, BRONZE, .24)
        wall.box(s, 7.15, 3.05, .8, .32, TRIM)
        # Niches are left empty. Their figures are not part of this model.
        wall.box(s, 11.1, 2.9, .75, .42, TRIM)
        arched(m, wall, s, 11.6, 1.75, 4.0, .07, SHADE, .07, 6)
        pediment(m, wall, s, 16.4, 3.4, .95, .65, TRIM)
        if m.detail:
            wall.box(s, 8.4, 2.1, .2, .9, TRIM)
            wall.box(s, 16.0, 3.1, .85, .38, TRIM)
            for t in (-1.2, 1.2):
                wall.box(s+t, 11.5, .4, .4, 4.5, TRIM)
    if m.detail:
        for s, width, rows in ((mid, 2.85, 6), (mid-5.6, 1.95, 6), (mid+5.6, 1.95, 6)):
            out = .32 if s == mid else .27
            wall.panel(s, 1.5, .07, 5.2, STUD, out)
            for i in range(rows):
                for t in (-width/4, width/4):
                    wall.box(s+t, 1.75+i*.82, width*.3, .06, .5, STUD, out-.02)

    # Entablature and temple gable.
    m.box(0, -41.8, 20.8, 19.1, 5.3, 1.05, TRIM, top=False)
    m.box(0, -41.8, 21.85, 18.8, 5.0, 1.75, STONE, top=False, bottom=False)
    m.box(0, -42.15, 23.6, 20.4, 6.3, .5, TRIM)
    m.box(0, -42.35, 24.1, 21.5, 6.7, .8, TRIM)
    for y, flip in ((-44.45, 0), (-39.02, 1)):
        p = [(-10.3, y, 24.9), (10.3, y, 24.9), (0, y, 30.3)]
        m.tri(*(p[::-1] if flip else p), STONE)
    for side in (-1, 1):
        slab(m, (side*10.75, 25.85), (0, 30.85), -45.7, -39, .82, TRIM)
        slab(m, (side*10.8, 25.95), (0, 30.95), -45.76, -45.1, .13, PATINA)
        slab(m, (side*10.8, 25.95), (side*9.9, 26.37), -45.1, -38.95, .13, PATINA)
        slab(m, (side*9.9, 26.34), (0, 30.92), -45.1, -38.95, .1, SLATE)
    if m.detail:
        for i in range(23):
            m.box(-10.12+i*.92, -45.05, 23.72, .4, .72, .38, TRIM, top=False)
        for x in (-10.25, 10.25):
            for i in range(6):
                m.box(x, -44.3+i*.92, 23.72, .72, .4, .38, TRIM, top=False)
        for side in (-1, 1):
            for i in range(10):
                x = 1.0+i*.96
                m.box(side*x, -44.9, 30.85-x*.465-1.2, .42, .85, .4, TRIM, top=False)
        # Running frieze as plain roundels, without carved artwork.
        face = m.wall((-9.4, -44.3), (9.4, -44.3))
        for i in range(19):
            face.box(.7+i*.967, 22.4, .58, .1, .58, TRIM)
    m.box(0, -43.9, 30.85, .8, .8, .7, PATINA)
    cross(m, 0, -43.9, 31.5, 2.75, .13)


def cross(m, x, y, z, h, r):
    """Arms run across the front, visible from Logan Square."""
    m.box(x, y, z, r*2, r*2, h, GOLD)
    m.box(x, y, z+h*.6, h*.62, r*1.9, r*2, GOLD)
    if m.detail:
        for a, b in ((-h*.31, z+h*.6+r), (h*.31, z+h*.6+r)):
            m.box(x+a, y, b-r*1.6, r*2.2, r*2.4, r*3.2, GOLD)


def wing(m, side):
    """Curved low pavilion beside the portico."""
    n = 7 if m.detail else 4
    ring = [(9.3, -42.2)] + arc(17.1, -38.7, 3.5, -pi/2, 0, n) + [(20.6, -35.9), (9.3, -35.9)]
    if side < 0:
        ring = [(-x, y) for x, y in ring[::-1]]
    m.prism(grow(ring, .3), 0, 1.4, GRANITE)
    m.prism(ring, 1.4, 12.3, STONE, cap=False)
    m.prism(grow(ring, .12), 12.3, 13.9, TRIM, bottom=True)
    m.prism(grow(ring, .45), 13.9, 14.3, TRIM, bottom=True)
    m.prism(grow(ring, .85), 14.3, 14.95, TRIM, bottom=True)
    m.prism(grow(ring, -.1), 14.95, 17.55, STONE, cap=False)
    m.prism(grow(ring, .02), 17.55, 17.8, PATINA, cap=FLAT, bottom=True)
    if m.detail:
        m.prism(grow(ring, .15), 1.4, 1.95, TRIM, cap=TRIM)
    a, b = ((9.3, -42.2), (17.1, -42.2)) if side > 0 else ((-17.1, -42.2), (-9.3, -42.2))
    w = m.wall(a, b)
    s = 3.9+side*.1
    for t in ((-3.0, 2.35, 3.55) if side > 0 else (-3.55, -2.35, 3.0)):
        pilaster(m, w, s+t, 1.4, 10.9, .95, .22)
    w.box(s, 3.55, 2.5, .8, .35, TRIM)
    arched(m, w, s, 3.95, 1.6, 3.8, .06, SHADE, .06, 6)
    pediment(m, w, s, 8.6, 3.2, .85, .6, TRIM)
    if m.detail:
        w.box(s, 8.25, 2.9, .8, .36, TRIM)
        for t in (-1.1, 1.1):
            w.box(s+t, 3.9, .38, .36, 4.4, TRIM)
            w.box(s+t*2.9, 15.0, .8, .3, 2.5, TRIM)
    # Engaged columns wrap the curved corner, with a slit window between.
    cx = side*17.1
    for deg in (-68, -22):
        a = deg*pi/180
        x, y = cx+side*3.55*cos(a), -38.7+3.55*sin(a)
        m.column(x, y, 1.95, .52, 9.2, STONE, 10 if m.detail else 6, .46, cap=False)
        m.column(x, y, 11.1, .48, 1.2, TRIM, 10 if m.detail else 6, .72, cap=False)
    a, r = -pi/4, 3.42
    x, y = cx+side*r*cos(a), -38.7+r*sin(a)
    for z in (3.6, 7.4):
        m.box(x, y, z, .5, .4, 2.9, PANE, side*pi/4)
    if side > 0:
        w = m.wall((20.6, -38.7), (20.6, -35.9))
    else:
        w = m.wall((-20.6, -35.9), (-20.6, -38.7))
    pilaster(m, w, 1.4, 1.4, 10.9, 1.2, .22)


def lean(m, side, y0, y1, bays):
    """Aisle with its copper roof falling away from the high wall."""
    x0, x1 = 9.3, 20.3
    def p(x, y, z): return (side*x, y, z)
    def quad(a, b, c, d, tint):
        m.quad(*((a, b, c, d) if side > 0 else (d, c, b, a)), tint)
    quad(p(x1, y0, 0), p(x1, y1, 0), p(x1, y1, 15), p(x1, y0, 15), RUBBLE)
    top = 18.05
    for y, a, b, flip in ((y0, x0, x1, 0), (y1, x1, x0, 1)):
        h = lambda x: 15.0 if x == x1 else top
        quad(p(a, y, 0), p(b, y, 0), p(b, y, h(b)), p(a, y, h(a)), RUBBLE)
    e = .25
    quad(p(x0, y0-e, top+.05), p(x1+.65, y0-e, 15.15), p(x1+.65, y1+e, 15.15), p(x0, y1+e, top+.05), COPPER)
    for y, flip in ((y0-e, 0), (y1+e, 1)):
        q = [p(x0, y, top-.3), p(x1+.65, y, 14.75), p(x1+.65, y, 15.15), p(x0, y, top+.05)]
        quad(*(q[::-1] if flip else q), PATINA)
    m.box(side*(x1+.33), (y0+y1)/2, 14.35, .66, y1-y0+.5, .4, BAND)
    quad(p(x1+.65, y0-e, 14.75), p(x1+.65, y1+e, 14.75), p(x1+.65, y1+e, 15.15), p(x1+.65, y0-e, 15.15), PATINA)
    w = m.wall((x1, y0), (x1, y1)) if side > 0 else m.wall((-x1, y1), (-x1, y0))
    if m.detail:
        w.box(w.length/2, 0, w.length, .3, 1.4, GRANITE)
        for i in range(1, bays*4):
            y = y0+(y1-y0)*i/(bays*4)
            m.wire(p(x0+.2, y, top+.04), p(x1+.6, y, 15.24), .05, RIB)
        for s in ((y+.5)*w.length/bays for y in range(bays)):
            arched(m, w, s, 10.2, 3.1, 1.75, .13, TRIM, n=8, rise=1.5)
            arched(m, w, s, 10.4, 2.5, 1.3, .17, SHADE, .17, 8, 1.2)


def body(m):
    m.prism(HIGH, 0, 24.0, RUBBLE, cap=False)
    # The portico gable covers the front end, so the eaves start behind it.
    eaves = [(-9.3, -39.1), (9.3, -39.1)] + HIGH[2:]
    m.prism(grow(eaves, .35), 23.55, 24.1, BAND, bottom=True)
    m.prism(grow(eaves, .72), 24.1, 24.85, BAND, bottom=True)
    m.prism(grow(eaves, .08), 24.85, 26.35, RUBBLE, cap=False)
    m.prism(grow(eaves, .22), 26.35, 26.8, PATINA, cap=COPPER, bottom=True)

    # Low-pitched slate roofs. The transepts finish in hips and the chancel in a half cone.
    e, z, ridge = 8.55, 26.78, 30.85
    m.quad((e, -39.1, z), (e, 23.2, z), (0, 23.2, ridge), (0, -39.1, ridge), SLATE)
    m.quad((-e, 23.2, z), (-e, -39.1, z), (0, -39.1, ridge), (0, 23.2, ridge), SLATE)
    for (ax, ay), (bx, by) in zip(arc(0, 23.2, e, 0, pi, 18), arc(0, 23.2, e, 0, pi, 18)[1:]):
        m.tri((ax, ay, z), (bx, by, z), (0, 23.2, ridge), SLATE)
    for s in (-1, 1):
        a, b, c, d = (s*20.6, -s*e, z), (s*20.6, s*e, z), (s*13.6, 0, ridge), (0, 0, ridge)
        m.tri(a, b, c, SLATE)
        m.quad(b, (0, s*e, z), d, c, SLATE)
        m.quad((0, -s*e, z), a, c, d, SLATE)
        if m.detail:
            for corner in (a, b):
                m.beam(tuple(v+(.05 if i == 2 else 0) for i, v in enumerate(corner)), (c[0], 0, ridge+.05), .13, PATINA, 4)
            m.beam((c[0], 0, ridge+.04), (s*10, 0, ridge+.04), .13, PATINA, 4)

    # Lunettes high in the nave, transept ends and chancel.
    n = 0
    for s in (-1, 1):
        for y in (-32.4, -25.9, -19.4, -12.9, 15.2):
            w = m.wall((9.3, y-3), (9.3, y+3)) if s > 0 else m.wall((-9.3, y+3), (-9.3, y-3))
            pane(m, w, 3, 19.2, 3.9, 2.15, .08, n in (1, 6), 4, 1.85)
            if m.detail and y < 0:
                w.box(5.9, 18.2, .9, .3, 5.4, BAND)
            n += 1
        w = m.wall((21.3, -9.3), (21.3, 9.3)) if s > 0 else m.wall((-21.3, 9.3), (-21.3, -9.3))
        pane(m, w, 9.3, 18.7, 4.6, 2.5, .08, s > 0, 5, 2.2)
        if m.detail:
            for t in (1.0, 17.6):
                w.box(t, 0, 1.9, .3, 23.6, RUBBLE, top=False)
    # Two tall apse windows flank a blank stone panel. Low sacristy passage below.
    for side in (-1, 1):
        a = pi/2+side*35*pi/180
        x, y = 9.24*cos(a), 23.2+9.24*sin(a)
        t = (-sin(a), cos(a))
        w = m.wall((x-2*t[0], y-2*t[1]), (x+2*t[0], y+2*t[1]))
        arched(m, w, 2, 6.0, 3.9, 8.2, .24, TRIM, back=-.35)
        pane(m, w, 2, 6.2, 2.1, 6.6, .3, side > 0)
        if m.detail:
            w.box(2, 13.5, .6, .9, 1.2, TRIM)
    if m.detail:
        w = m.wall((3, 32.35), (-3, 32.35))
        w.box(3, 17.1, 5.4, .46, 2.2, BAND)
    low = arc(0, 23.2, 11.1, -.14, pi+.14, 16 if m.detail else 10)
    m.prism(low, 0, 5.3, BAND, cap=FLAT)
    m.prism(grow(low, .14), 5.3, 5.6, TRIM, cap=FLAT, bottom=True)

    # South baptistery apse with its shallow copper cone.
    n = 20 if m.detail else 10
    m.column(19.5, -28.9, 0, 4.35, 14.85, RUBBLE, n, cap=False)
    m.column(19.5, -28.9, 14.45, 4.7, .75, PATINA, n)
    m.column(19.5, -28.9, 15.2, 4.7, 1.25, COPPER, n, 0)
    w = m.wall((23.8, -30.9), (23.8, -26.9))
    arched(m, w, 2, 3.7, 3.0, 8.3, .16, TRIM, back=-.6)
    pane(m, w, 2, 4.0, 1.7, 6.9, .22, True)
    if m.detail:
        m.column(19.5, -28.9, 0, 4.5, 1.4, GRANITE, n)

    # Roof lights on the south nave slope, chancel vents and the bell cupola.
    for y in (-36.5, -31.9, -27.3, -22.7, -17.9, -13.3):
        m.box(2.5, y, 29.4, 1.25, 1.35, 1.05, PATINA, top=PANE, bottom=False)
    for x in (-6.4, 6.4):
        m.box(x, 14.3, 27.3, 1.6, 1.6, 1.3, PATINA, bottom=False)
    k = 14 if m.detail else 7
    m.lathe(0, 23.3, [(2.3, 30.0), (1.85, 31.05), (1.5, 31.2), (1.5, 32.3)], PATINA, k)
    m.column(0, 23.3, 32.3, 1.72, .5, IRON, k)
    m.column(0, 23.3, 32.8, 1.72, .5, PATINA, k, .1)
    m.box(0, 23.3, 33.2, .12, .12, 1.45, GOLD)
    m.box(0, 23.3, 34.05, .75, .1, .12, GOLD)


# Radius and height read as a smooth curve through the survey returns.
SHELL = [(10.15, 35.35), (10.12, 37.2), (9.95, 39.1), (9.6, 41.1), (9.0, 43.0), (8.0, 44.95),
         (7.0, 46.25), (6.0, 47.2), (5.0, 48.05), (4.0, 48.75), (3.35, 49.1)]


def dome(m):
    n = 36 if m.detail else 18
    m.lathe(0, 0, [(11.05, 26.8), (11.05, 30.9), (11.3, 31.0), (11.3, 31.35), (10.95, 31.45),
                   (10.95, 34.5), (11.5, 34.8), (11.5, 35.3), (10.1, 35.36)], DRUM, n)
    m.lathe(0, 0, SHELL if m.detail else SHELL[:1]+SHELL[2::2], COPPER, n)
    if m.detail:
        for i in range(36):
            a = tau*i/36
            m.wire((11.1*cos(a), 11.1*sin(a), 27), (11.1*cos(a), 11.1*sin(a), 30.9), .06, IRON)
            m.wire((11*cos(a), 11*sin(a), 31.5), (11*cos(a), 11*sin(a), 34.4), .06, IRON)
    for i in range(12):
        a = tau*(i+.5)/12
        # Paired ribs rise between the windows.
        for off in ((-.055, .055) if m.detail else (0,)):
            q = a+pi/12+off
            path = SHELL[::2] if m.detail else SHELL[::5]
            points = [((r+.05)*cos(q), (r+.05)*sin(q), z+.04) for r, z in path]
            m.rail(points, .17 if m.detail else .3, RIB, 4 if m.detail else 3)
        t = (-sin(a), cos(a))
        r = 10.5
        w = m.wall((r*cos(a)-2*t[0], r*sin(a)-2*t[1]), (r*cos(a)+2*t[0], r*sin(a)+2*t[1]))
        arched(m, w, 2, 35.35, 3.15, 4.9, 0, PATINA, -1.3, 8 if m.detail else 4)
        arched(m, w, 2, 35.4, 2.7, 4.5, .05, IRON, .05, 8 if m.detail else 4)
        pane(m, w, 2, 35.55, 2.15, 4.0, .1, i % 12 in (0, 3, 7, 8), 3)
    # Copper finial, ball and 11-foot cross.
    m.lathe(0, 0, [(3.4, 49.0), (3.35, 50.0), (3.0, 50.6), (2.55, 50.9), (2.65, 51.5), (2.75, 52.3),
                   (2.3, 53.1), (1.6, 53.7), (1.1, 54.4), (.85, 55.6), (1.15, 55.75), (1.1, 56.0),
                   (.7, 56.4), (.55, 58.2)], PATINA, 24 if m.detail else 10)
    m.ellipsoid(0, 0, 59.2, 1.02, 1.02, 1.02, GOLD, 16 if m.detail else 7, 10 if m.detail else 4)
    cross(m, 0, 0, 60.15, 3.4, .22)


def chapel(m):
    """Blessed Sacrament chapel and its low service range, joined on the north."""
    w0, e0, y0, y1, zc = -35.8, -20.3, -28.2, 9.8, 14.6
    ring = rectangle((w0+e0)/2, (y0+y1)/2, e0-w0, y1-y0)
    m.prism(ring, 0, 11.7, BAND, cap=False)
    x = -27.9
    for y, flip in ((y0, 0), (y1, 1)):
        p = [(w0, y, 11.7), (e0, y, 11.7), (e0, y, 11.8), (x, y, zc-.05), (w0, y, 11.8)]
        if flip:
            p = p[::-1]
        for i in range(1, 4):
            m.tri(p[0], p[i], p[i+1], STONE)
    m.quad((e0, y0-.3, 11.85), (e0, y1+.2, 11.85), (x, y1+.2, zc), (x, y0-.3, zc), SLATE)
    m.quad((w0-.35, y1+.2, 11.7), (w0-.35, y0-.3, 11.7), (x, y0-.3, zc), (x, y1+.2, zc), SLATE)
    m.box(w0-.12, (y0+y1)/2, 11.1, .55, y1-y0+.4, .6, PATINA)
    for a, b in (((w0-.35, 11.75), (x, zc+.05)), ((e0, 11.9), (x, zc+.05))):
        slab(m, a, b, y0-.45, y0+.1, .55, TRIM)
    front = m.wall((w0, y0), (e0, y0))
    s = x-w0
    front.box(s, 9.9, 13.9, .5, .55, TRIM)
    arched(m, front, s, .5, 5.6, 8.9, .14, TRIM, n=10 if m.detail else 6)
    arched(m, front, s, .5, 4.6, 8.3, .19, STONE, .19)
    front.panel(s, .7, 2.1, 3.3, ashlar("8a5a35"), .3)
    # Round window over the chapel door.
    c, r, k = front.pt(s, 6.6, .3), 1.05, 14 if m.detail else 7
    for i in range(k):
        a, b = tau*i/k, tau*(i+1)/k
        m.tri(c, front.pt(s+r*cos(a), 6.6+r*sin(a), .3), front.pt(s+r*cos(b), 6.6+r*sin(b), .3), GLOW)
    m.box(x, -30.8, 0, 11, 5.2, .6, STEP, bottom=False)
    north = m.wall((w0, y1), (w0, y0))
    for i in range(7):
        t = 9.5+i*4.3
        pane(m, north, t, 3.8, 1.35, 5.0, .08, i in (2, 5), 2)
        if m.detail:
            north.box(t, 3.45, 1.9, .3, .28, TRIM)
    # Service range at the northeast corner.
    m.box(-28.5, 15.2, 0, 16.4, 11.2, 8.45, BRICK, top=FLAT, bottom=False)
    m.box(-36.7, 11.9, 0, 1.6, 17.8, 4.4, BRICK, top=FLAT, bottom=False)
    for w, k in ((m.wall((-20.3, 20.8), (-36.7, 20.8)), 5),):
        w.box(w.length/2, 8.45, w.length+.2, .3, .35, TRIM)
        for i in range(k):
            for f in range(2):
                on = (i, f) in ((1, 0), (3, 1))
                w.panel(1.8+i*3.1, 1.6+f*3.5, 1.15, 1.9, GLOW if on else PANE, .06)
                if m.detail:
                    w.box(1.8+i*3.1, 1.4+f*3.5, 1.5, .25, .18, TRIM)
    for a, b, c in ((-24, 14.5, 2.2), (-28.5, 14.5, 2.2), (-32.6, 16.5, 1.7)):
        m.box(a, b, 8.45, c, c, .8, metal("8b918f"), bottom=False)
    m.box(-22, 11.2, 8.45, 1.2, 1.2, 5.4, BRICK, bottom=False)


def build(m):
    m.cap(PLACE["lot"]["ground"], .03, PAVING)
    body(m)
    for side in (-1, 1):
        wing(m, side)
        lean(m, side, -35.9, -9.3, 4)
        lean(m, side, 9.3, 20.7, 2)
    chapel(m)
    portico(m)
    dome(m)
    for x in (-5.6, 0, 5.6):
        m.light(x, -44.6, 4.5, 6.5, "ffc98d")
    m.light(-27.9, -30, 3.5, 4.5, "ffc98d")
