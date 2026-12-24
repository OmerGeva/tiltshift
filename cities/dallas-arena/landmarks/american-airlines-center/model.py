"""American Airlines Center · Victory Park, Dallas.

Two barrel vaults cross over a brick hall. Local +X follows the long vault
(35 degrees north of east), and -Y faces the plaza.
"""
from math import cos, sin, pi, sqrt
from art import (ashlar, brick, brass, display, edges, glass, lit, metal,
                 rectangle, window)

PLACE = dict(name="American Airlines Center", at=[-96.81027756, 32.79048692],
             angle=35, group="attraction", view=[0, -6, 13, 17.75, 57, -8],
             anchor=[0, 0, 39], replace=[])

BRICK, DEEP = brick("b4633f"), brick("96502f")
STONE, PALE = ashlar("ddd2ba"), "e8dfca"
GABLE, RIB = "bdb8a9", "e3decf"
ROOF, DECK = "d4d6d1", "c9c4b6"
PANE = glass("43606d")
FRAME = metal("d8d2c1")
STEEL = metal("aeb4b5")
ROOMS = [window("ffd08c"), window("ffc071"), window("ffdca8")]

LOW, HIGH = 22.2, 28.4             # Corner decks, pavilion decks.
BX, BY = 55.9, 71.3                # Half sizes of the brick hall.
GX, GY = 50.2, 65.6                # Outer faces of the vault gables.


def arc(d, crown, sag, half):
    """Height of a circular vault at distance d from its ridge."""
    r = (half*half+sag*sag)/(2*sag)
    return crown-r+sqrt(max(0, r*r-d*d))


def cross(y): return arc(y, 36.97, 14.77, 58.4)   # Ridge along X.
def nave(x): return arc(x, 35.42, 13.22, 42)      # Ridge along Y.


def nave_x(z):
    r = (42**2+13.22**2)/(2*13.22)
    return sqrt(max(0, r*r-(z-35.42+r)**2))


def occupied(a, b, c, share=3):
    """The same scattered rooms are lit at each level of detail."""
    return (a*37+b*61+c*23+a*b*7) % 11 < share


def slab(m, w, s, z, width, depth, h, tint, out, top=None):
    """A projecting course up close, only its street face at a distance."""
    if m.detail:
        w.box(s, z, width, depth, h, tint, out, top)
    else:
        w.panel(s, z, width, h, tint, out+depth/2)


def vaults(m):
    ex, ey = GX-1.2, GY-1.2
    ys = [58.4, 54, 49, 44, 39, 34, 29, 25]
    top = [(y, nave_x(cross(y))) for y in ys]
    r = (58.4**2+14.77**2)/(2*14.77)
    y0 = sqrt(r*r-(35.42-36.97+r)**2)         # Where the lower ridge meets.
    top += [(sqrt(r*r-(nave(x)-36.97+r)**2), x) for x in (9, 4.5, 0)]
    for sx in (-1, 1):
        for sy in (-1, 1):
            def face(*p):
                p = [(sx*x, sy*y, z) for x, y, z in p]
                m.quad(*(p if sx*sy > 0 else p[::-1]), ROOF)
            for (ya, xa), (yb, xb) in zip(top, top[1:]):
                za, zb = cross(ya), cross(yb)
                face((ex, ya, za), (ex, yb, zb), (xb, yb, zb), (xa, ya, za))
                face((xa, ya, za), (xb, yb, zb), (xb, ey, zb), (xa, ey, za))
    ridge = [-y0, -14, -7, 0, 7, 14, y0]
    for a, b in zip(ridge, ridge[1:]):
        m.quad((-ex, a, cross(a)), (ex, a, cross(a)),
               (ex, b, cross(b)), (-ex, b, cross(b)), ROOF)


def gable(m, w, half, height, lift, deck):
    """Curved screen wall standing above the vault, ribbed on its outer face."""
    c, n, t = w.length/2, 22 if m.detail else 14, 1.2
    cut = [-half+2*half*i/n for i in range(n+1)]
    for a, b in zip(cut, cut[1:]):
        p, q = height(a)+lift, height(b)+lift
        m.quad(w.pt(c+a, LOW), w.pt(c+b, LOW), w.pt(c+b, q), w.pt(c+a, p), GABLE)
        m.quad(w.pt(c+a, p, .22), w.pt(c+b, q, .22), w.pt(c+b, q, -t), w.pt(c+a, p, -t), PALE)
        m.quad(w.pt(c+a, p-.95, .22), w.pt(c+b, q-.95, .22), w.pt(c+b, q, .22), w.pt(c+a, p, .22), PALE)
        m.quad(w.pt(c+b, height(b)-.3, -t), w.pt(c+a, height(a)-.3, -t),
               w.pt(c+a, p, -t), w.pt(c+b, q, -t), PALE)
    for s in (-1, 1):
        z = height(half)+lift
        ends = [w.pt(c+s*half, LOW, -t), w.pt(c+s*half, LOW), w.pt(c+s*half, z), w.pt(c+s*half, z, -t)]
        m.quad(*(ends if s < 0 else ends[::-1]), PALE)
    count = round(half*2/3.1)
    for i in range(count):
        s = (i+.5)*2*half/count-half
        z = deck if abs(s) < w.length/2 else LOW
        tall = min(height(s-.8), height(s+.8))+lift-1-z
        if tall > .4:
            w.panel(c+s, z, 1.6, tall, RIB, .09)
            if m.detail:                       # Pierced screen beside each rib.
                h = height(s+1.55)+lift-1.5-z
                for j in range(int(h/1.25)):
                    w.panel(c+s+1.55, z+.5+j*1.25, .62, .62, "8f8c82", .05)


def stack(m, w, s, width, z, top, floors, key, back=0):
    """A tall window with stone panels at each floor."""
    w.panel(s, z, width, top-z, PANE, back+.04)
    step = (top-z)/floors
    for j in range(floors):
        y = z+j*step
        if occupied(key, j, round(width*3)):
            w.panel(s, y+.12, width-.14, step-.95, ROOMS[(key+j) % 3], back+.08)
        if j:
            w.panel(s, y-.85, width, .85, STONE, back+.10)
        if m.detail:
            w.panel(s, y+(step-.85)*.62, width, .11, FRAME, back+.13)
            if width > 1.7:
                w.panel(s, y, .1, step-.85, FRAME, back+.13)


def base_course(m, w, a, b, key, bays=0, stone=6.7):
    """Limestone ground floor and the paired stripes that wrap the hall."""
    mid, wide = (a+b)/2, b-a
    slab(m, w, mid, 0, wide, .34, stone, STONE, .17)
    slab(m, w, mid, 7.75, wide, .26, .8, STONE, .13)
    for i in range(bays):
        s = a+wide*(i+.5)/bays
        room = occupied(key, i, 4, 4)
        if m.detail or room:
            w.panel(s, .7, wide/bays*.58, 2.5, PANE, .38)
            w.panel(s, 3.9, wide/bays*.58, 1.9, ROOMS[(i+key) % 3] if room else PANE, .38)
        else:                                  # One dark pane at a distance.
            w.panel(s, .7, wide/bays*.58, 5.1, PANE, .38)
        if m.detail:
            w.panel(s, .7, .1, 2.5, FRAME, .43)
            w.panel(s, 3.9, .1, 1.9, FRAME, .43)


def pavilion(m, a, b, radius, spring, key, side=False, screen=False, balcony=0):
    """Great arched entry. The brick face is open, with a glazed wall behind."""
    w = m.wall(a, b)
    c, deep, n = w.length/2, 2.5, 20 if m.detail else 12
    bow = [(radius*cos(pi*i/n), spring+radius*sin(pi*i/n)) for i in range(n+1)]
    for s in (-1, 1):
        w.panel(c+s*(c+radius)/2, 0, c-radius, HIGH, BRICK, 0)
        lo, hi = (0, c-radius) if s < 0 else (c+radius, w.length)
        base_course(m, w, lo, hi, key+s, 3 if side else 0)
        p = [w.pt(c+s*radius, 0), w.pt(c+s*radius, 0, -deep),
             w.pt(c+s*radius, spring, -deep), w.pt(c+s*radius, spring)]
        m.quad(*(p if s < 0 else p[::-1]), STONE)
    for (x, z), (u, v) in zip(bow, bow[1:]):
        m.quad(w.pt(c+u, v), w.pt(c+x, z), w.pt(c+x, HIGH), w.pt(c+u, HIGH), BRICK)
        m.quad(w.pt(c+u, v, -deep), w.pt(c+x, z, -deep), w.pt(c+x, z), w.pt(c+u, v), DEEP)
    # Concentric brick mouldings catch the light around the opening.
    for grow, out in ((1.35, .16), (.65, .32)):
        if not m.detail and grow < 1:
            continue
        for i in range(n):
            t, q = pi*i/n, pi*(i+1)/n
            def pt(t, r, o): return w.pt(c+r*cos(t), spring+r*sin(t), o)
            r = radius+grow
            m.quad(pt(q, radius, out), pt(t, radius, out), pt(t, r, out), pt(q, r, out),
                   DEEP if grow > 1 else BRICK)
            if m.detail:
                m.quad(pt(q, r, out), pt(t, r, out), pt(t, r, 0), pt(q, r, 0), DEEP)
    for s in (-1, 1):
        slab(m, w, c+s*(radius+.72), 7.65, 1.5, .76, 1, STONE, .38)
    # Glazing sits behind brick piers. Seven bays, wide at the centre.
    back = -deep+.05
    w.panel(c, 0, 2*radius, spring+radius, PANE, back)
    unit = radius/4.15
    bays = [(i*unit*1.18, unit*(.98 if i % 2 == 0 else .72)) for i in range(-3, 4)]
    floors, step = 4 if radius > 15 else 3, 4.1
    for j in range(floors+1):
        w.panel(c, spring+.9+j*step-1, 2*radius, 1, STONE, back+.06)
    for i, (s, width) in enumerate(bays):
        for j in range(floors):
            z = spring+.9+j*step
            if (abs(s)-width*.3)**2+(z+.7-spring)**2 > radius**2:
                continue
            if occupied(i+key, j, key, 5):
                w.panel(c+s, z+.1, width-.2, step-1.2, ROOMS[(i+j) % 3], back+.05)
            if m.detail:
                w.panel(c+s, z+1.95, width, .1, FRAME, back+.09)
                for t in ((-.17, .17) if i % 2 else (0,)):
                    w.panel(c+s+t*width, z, .1, step-1, FRAME, back+.09)
    for (s, width), (t, wide) in zip(bays, bays[1:]):
        lo, hi = s+width/2, t-wide/2
        mid = (lo+hi)/2
        slab(m, w, c+mid, spring, hi-lo, .5, sqrt(max(1, radius**2-mid*mid))+.2, DEEP, back+.25, False)
    # Stone storefront with separate door bays.
    slab(m, w, c, 0, 2*radius-.1, .5, spring-1.2, STONE, back+.2)
    for i in range(-4, 5):
        s, width = i*radius/4.7, radius/4.7*.68
        w.panel(c+s, .15, width, 2.7, ROOMS[1] if i % 2 == 0 else PANE, back+.5)
        w.panel(c+s, 3.6, width, 2.2, ROOMS[(i+4) % 3] if occupied(i+4, key, 2, 4) else PANE, back+.5)
        if m.detail:
            w.panel(c+s, .15, .1, 2.7, FRAME, back+.55)
            w.panel(c+s, 2.85, width+.3, .18, FRAME, back+.55)
            w.panel(c+s, 3.6, .1, 2.2, FRAME, back+.55)
    # Shallow or bowed balcony over the doors.
    k = (10 if m.detail else 6) if balcony else 1
    lip = [w.xy(c-radius+2*radius*i/k, .3+balcony*(1-(2*i/k-1)**2)) for i in range(k+1)]
    m.prism([w.xy(c+radius, back), w.xy(c-radius, back)]+lip, spring-1.25, spring+.05, PALE, DECK, bottom=True)
    if balcony:
        for p, q in zip(lip, lip[1:]):
            if m.detail:
                m.beam((*p, spring+1.1), (*q, spring+1.1), .07, FRAME, 4)
                r = m.wall(p, q)
                for t in range(1, max(2, int(r.length/.62))):
                    r.panel(t*.62, spring+.05, .16, 1, FRAME, 0)
    # Limestone reeds lengthen away from the crown.
    count = int((radius+.9)/1.85)
    for i in range(-count, count+1):
        if not m.detail and i % 2:
            continue
        s = i*1.85
        low = spring+sqrt(max(0, (radius+1.35)**2-s*s))+.75
        low = max(low, HIGH-2.1-abs(i)*(.95 if radius > 15 else 1.05))
        if HIGH-1.5-low > .3:
            w.panel(c+s, low, .24, HIGH-1.5-low, PALE, .06)
    if side:
        for t in (-1, 1):
            for i in (-1, 0, 1):
                stack(m, w, c+t*(c+radius+1.35)/2+i*2.95, 1.55, 9.9, 24.3, 4, key+i*3+t+6)
                w.panel(c+t*(c+radius+1.35)/2+i*2.95, 25.2, .3, 1.4, PALE, .06)
    if screen:
        w.box(c, 11.3, 15.6, .7, 9.3, "24282c", -.7)
        w.panel(c, 11.8, 14.8, 8.3, display("4f86ad"), -.32)
    w.box(c, HIGH-.75, w.length, .5, 1.1, PALE, .1)
    slab(m, w, c, HIGH-1.35, w.length, .22, .3, PALE, .11)
    for s in (-.72, 0, .72):
        m.light(*w.xy(c+s*radius, 1.6+balcony*(1-s*s)), 5.2, 9, "ffbd78")
    for s in (-1, 1):
        m.light(*w.xy(c+s*radius*.88, -.9), spring+1.7, 7, "ff9d55")


def hollow(m, ring, hole, z, top, floor, tint, cap):
    """A tower parapet around a sunken roof."""
    m.sides(ring, z, ring, top, tint)
    m.cap(ring, top, cap, [hole])
    m.sides(hole[::-1], floor, hole[::-1], top, PALE)
    m.cap(hole, floor, DECK)


def pylon(m, x0, x1, y0, y1, hole, top, faces, key):
    """Stepped entry tower with a pierced stone panel in the street face."""
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    x, y, w, d = (x0+x1)/2, (y0+y1)/2, x1-x0-1, y1-y0-1
    crown = rectangle(x, y, w, d)
    m.sides(ring, 0, ring, top-1, BRICK)
    m.cap(ring, top-1, PALE, [crown])
    hollow(m, crown, hole, top-1, top, HIGH, PALE, PALE)
    for i, wall in enumerate(m.walls(ring)):
        c = wall.length/2
        if i not in faces:
            continue
        base_course(m, wall, 0, wall.length, key)
        if i != faces[0]:
            if m.detail:
                for s in (-1.5, 0, 1.5):
                    wall.panel(c+s, top-4.1, .42, 2.3, PALE, .06)
            continue
        wall.box(c, 0, 4.3, 1, 9.2, STONE, .5)
        wall.panel(c, 1.2, 1.7, 5.7, "6f6c65", 1.04)
        wall.panel(c, 9.2, 2.2, 10.6, PALE, .08)
        wall.panel(c, 9.5, 1.6, 10, "77736a", .12)
        slab(m, wall, c, 21, 3.7, 1, .95, STONE, .5)
        wall.panel(c, 22.2, 1.8, 2.5, PANE, .07)
        slab(m, wall, c, 24.8, 3, .5, .45, PALE, .25)
        for s in (-2.9, -.9, 0, .9, 2.9) if m.detail else (-2, 0, 2):
            wall.panel(c+s, top-4.1, .36, 2 if abs(s) > 1 else 1.4, PALE, .06)
        if m.detail:
            for z0, h, n in ((9.5, 10, 9), (1.2, 5.7, 5)):
                out = .16 if z0 > 5 else 1.09
                for j in range(n):
                    wall.panel(c, z0+h*(j+.5)/n-.12, 1.6, .24, PALE, out)
                for s in (-.32, .32):
                    wall.panel(c+s, z0, .16, h, PALE, out+.02)
        m.light(*wall.xy(c, 1.4), 9.8, 5, "ffb06a")


def corner(m, sx, sy, key):
    """Low corner tower with an arched window toward each street."""
    x, y = sx*51.6, sy*66.95
    ring = rectangle(x, y, 11.8, 12.3)
    crown = rectangle(x, y, 11, 11.5)
    m.sides(ring, 0, ring, 24.9, BRICK)
    m.cap(ring, 24.9, PALE, [crown])
    hollow(m, crown, rectangle(x, y, 8, 8.5), 24.9, 25.95, LOW+.05, PALE, PALE)
    for i, w in enumerate(m.walls(ring)):
        c = w.length/2
        if i not in ((1 if sx > 0 else 3), (2 if sy > 0 else 0)):
            if m.detail:
                w.box(c, 22.4, w.length, .3, .5, PALE, .15)
            continue
        base_course(m, w, 0, w.length, key+i, 1)
        if m.detail:
            w.arch(c, 9.3, 5.6, 11.3, DEEP, .08, 12)
        w.arch(c, 9.3, 4.6, 10.7, PANE, .14, 12 if m.detail else 6)
        for j in range(3):
            if occupied(key+i, j, key, 4):
                w.panel(c, 9.5+j*3.1, 1.9, 2.15, ROOMS[(j+key) % 3], .2)
            w.panel(c, 11.8+j*3.1, 4.6, .65, STONE, .18)
        for s in (-1.15, 1.15):
            w.panel(c+s, 9.3, .32, 9.5, PALE, .24)
        slab(m, w, c, 21.2, 7.4, .36, 1.1, STONE, .18)
        for s in range(-3, 4) if m.detail else (-2, 0, 2):
            w.panel(c+s*1.5, 22.8, .38, 1.4, PALE, .06)
        if m.detail:
            w.panel(c, 9.3, .09, 10.4, FRAME, .22)
        m.light(*w.xy(c, 1.8), 9.6, 5.5, "ffb06a")
    # Low equipment inside the parapet reaches 23.6 m in the survey.
    m.box(x-1.4, y+.8, LOW+.05, 2.6, 3.4, 1.3, STEEL, bottom=False)
    m.box(x+1.7, y-1.5, LOW+.05, 2, 2.2, 1, STEEL, bottom=False)


def hall(m):
    m.cap(rectangle(0, 0, 2*BX, 2*BY), LOW, DECK)
    for sx in (-1, 1):
        for sy in (-1, 1):
            runs = [((sx*BX, sy*41.5), (sx*BX, sy*60.8), sx*sy > 0),
                    ((sx*45.7, sy*BY), (sx*27.9, sy*BY), sx*sy > 0)]
            for r, (a, b, forward) in enumerate(runs):
                w = m.wall(a, b) if forward else m.wall(b, a)
                key = 3+sx+sy*2+r*4
                w.panel(w.length/2, 0, w.length, LOW, BRICK, 0)
                base_course(m, w, 0, w.length, key, 4)
                for i in range(4):
                    s = w.length*(i+.5)/4
                    stack(m, w, s, 1.6 if i in (0, 3) else 3, 9.5, 18.8, 3, key+i*2)
                    w.panel(s, 19.6, .32, 1.1, PALE, .06)
                w.box(w.length/2, LOW-.8, w.length, .44, 1.05, PALE, .1)


def plaza_wings(m):
    """Single-storey stone wings beside the south entry."""
    for sx in (-1, 1):
        ring = rectangle(sx*37, -73.65, 18, 4.6)
        m.prism(ring, 0, 8, STONE, DECK)
        w = m.wall((sx*37-9, -75.95), (sx*37+9, -75.95))
        w.box(9, 7.7, 18, .4, 1.4, PALE, -.1)
        if sx > 0:                              # Broad steps down to the plaza.
            for j in range(5):
                m.box(36, -76.5-j*1.05, 0, 15, 1.05, 6.1-j*.5, STONE, top=PALE, bottom=False)
        else:
            m.box(-38, -78.5, 0, 16, 5, 4.45, STONE, top=DECK, bottom=False)
            m.box(-52.4, -77.5, 0, 11, 8.7, 3.45, STONE, top=DECK, bottom=False)


def build(m):
    hall(m)
    vaults(m)
    for s in (-1, 1):
        x, y = s*GX, s*GY
        gable(m, m.wall((x, -s*33), (x, s*33)), 58.4, cross, 1.98, HIGH)
        gable(m, m.wall((s*18.5, y), (-s*18.5, y)), 42, nave, 1.38, HIGH)
        # Long sides have window bays beside a wider arch.
        m.cap(rectangle(s*(GX+60.2)/2, 0, 60.2-GX, 65), HIGH, DECK)
        pavilion(m, (s*60.2, -s*32.4), (s*60.2, s*32.4), 16.4, 8.2, 5+s, side=True)
        front = 77 if s > 0 else 79.2
        m.cap(rectangle(0, s*(GY+front)/2, 37.2, front-GY), HIGH, DECK)
        pavilion(m, (s*18.5, s*front), (-s*18.5, s*front), 14.6, 8.2, 8+s,
                 screen=s < 0, balcony=2.6)
        for t in (-1, 1):
            x0, x1 = sorted((s*GX, s*60.8))
            y0, y1 = sorted((t*32.2, t*41.5))
            pylon(m, x0, x1, y0, y1, rectangle(s*54.6, t*36.9, 5.8, 5.8), 30.8,
                  [1 if s > 0 else 3, 2 if t > 0 else 0], 2+s+t*3)
            x0, x1 = sorted((t*18.3, t*27.9))
            y0, y1 = sorted((s*66.6, s*(78.4 if s > 0 else 80.3)))
            pylon(m, x0, x1, y0, y1, rectangle(t*23.3, s*(75 if s > 0 else 76), 5.2, 4), 31.1,
                  [2 if s > 0 else 0, 1 if t > 0 else 3], 7+s*2+t)
            corner(m, s, t, 6+s+t*2)
            # Four bare flagpoles stand just inside the long-side towers.
            m.column(s*52.1, t*37.1, HIGH, .24, 17.1, STEEL, 6, .13)
            m.column(s*52.1, t*37.1, 45.5, .24, .3, brass("d9b25f"), 6)
    plaza_wings(m)
