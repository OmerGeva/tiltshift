"""Brickell on the River, North Tower, 31 SE 5th Street, Miami."""
from art import glass, metal, rectangle, warm


PLACE = dict(name="Brickell on the River North", at=[-80.1919562, 25.76964076],
             group="attraction", angle=1.85, view=[0, 0, 66, 17.95, 62, 222],
             detail=62, replace=[[-11.6, -25.4, 11.6, 25.4]],
             lot=dict(ground=[-12.7, -26.5, 12.7, 26.5], surface="plaza"))

WHITE = "eceeeb"
TRIM = "f8f8f5"
SHADE = "d5dad8"
PANE = glass("5b8b92")
DOOR = glass("56868d")
RAIL = glass("9bd8d1")
BAND = glass("b0ddd8")
FRAME = metal("e9efed")
DECK = "c9ccc7"
GREEN = "b4cec1"
PLANT = metal("9aa3a3")
DARK = metal("4c5557")
ROOM = (warm("94978f"), warm("8c9490"), warm("9c9a8c"))

# Metres over local ground. Slab edges above 34 m are read from the survey.
FLOORS = [5.6, 8.4, 11.2, 14, 16.7, 19.5, 22.5, 25.6, 28.4, 31.1,
          34, 36.75, 39.5, 42.25, 45, 47.75, 50.5, 53, 55.75, 58.5,
          61.25, 64, 66.75, 69.5, 72.25, 75, 77.75, 80.5, 83.25, 86,
          88.75, 91.75, 94.75, 98, 101, 104, 107, 110, 113, 116.25]
ROOF = 123.2
HX, WAIST, HY, STEP = 11.65, 10.9, 25.4, 16.2
WIDE = (3, 4, 7, 8, 9, 10)          # long bowed balconies, counted from the top
TALL = (3, 4, 5, 7, 8, 9, 10, 11)   # joined corner windows


def occupied(side, bay, floor):
    n = (side*37+bay*53+floor*29+side*bay*11+floor*floor*7+bay*floor*5) % 41
    return ROOM[n % 3] if n < 6 else None


def balcony(m, wall, z, path):
    """A white slab edge under a tinted glass guard, along an open path."""
    pts = [wall.xy(s, out) for s, out in path]
    if not m.detail:
        # One band per balcony. The mid tone stands for slab edge and guard.
        for a, b in zip(pts[1:-1], pts[2:-1]):
            m.quad((*a, z-.24), (*b, z-.24), (*b, z+1.12), (*a, z+1.12), BAND)
        return
    for (a, b) in zip(pts, pts[1:]):
        m.quad((*a, z-.24), (*b, z-.24), (*b, z+.1), (*a, z+.1), TRIM)
        m.quad((*a, z+.1), (*b, z+.1), (*b, z+1.12), (*a, z+1.12), RAIL)
    m.cap(pts, z+.1, SHADE)
    m.cap(pts[::-1], z-.24, WHITE)


def bay(m, wall, s, z, width, out):
    h = width/2
    balcony(m, wall, z, [(s-h, 0), (s-h, out), (s+h, out), (s+h, 0)])


def bow(m, wall, s, z, half, out, k):
    n = 6 if m.detail else 3
    arc = [(s+half*(2*i/n-1), out-k*(half*(2*i/n-1))**2) for i in range(n+1)]
    balcony(m, wall, z, [(s-half, 0)]+arc+[(s+half, 0)])


def pane(m, wall, side, j, floor, s, z, w, h):
    room = occupied(side, j, floor)
    if not m.detail and not room and w < 1:
        return
    wall.panel(s, z, w, h, room or PANE, .05)
    if m.detail:
        wall.panel(s, z, .07, h, FRAME, .08)
        if h > 1.3:
            wall.panel(s, z+h*.62, w, .07, FRAME, .08)


def doors(m, wall, side, j, s, w, first=0):
    """Dark sliding doors behind each stack, with occupied rooms picked out."""
    z0 = FLOORS[first]
    wall.panel(s, z0, w, FLOORS[-1]+2.6-z0, DOOR, .03)
    for i in range(first, len(FLOORS)):
        room = occupied(side, j, i)
        if room:
            wall.panel(s-w*.23 if (i+j) % 2 else s+w*.23, FLOORS[i]+.15, w*.42, 2.15, room, .06)
    if m.detail:
        wall.panel(s, z0, .16, FLOORS[-1]+2.6-z0, TRIM, .09)


def long_side(m, side, sign):
    def line(x):
        return m.wall((sign*x, -30*sign), (sign*x, 30*sign))
    end, waist = line(HX), line(WAIST)
    for q in (-1, 1):
        doors(m, end, side, 7+q, 30+q*18.3, 3.3)
        doors(m, waist, side, 11+q, 30+q*(10.5 if sign > 0 else 14.1), 3.1)
    doors(m, waist, side, 5, 30, 8.2)
    for i, z in enumerate(FLOORS):
        top = len(FLOORS)-1-i
        tall = top in TALL
        for q in (-1, 1):
            gap = (FLOORS[i+1] if tall else z+2.2)-z
            pane(m, end, side, q+1, i, 30+q*22.9, z+(0 if tall else .75), 2.1, gap-.12 if tall else 1.45)
            pane(m, waist, side, q+3, i, 30+q*(14.4 if sign > 0 else 10.2), z+.75, 1.75, 1.45)
            pane(m, waist, side, q+5, i, 30+q*7.35, z+.75, 1.3, 1.45)
            bay(m, end, 30+q*18.3, z, 4.1, 1.95)
            if sign > 0:
                bay(m, waist, 30+q*10.5, z, 4.2, 2.3)
            else:
                bay(m, waist, 30+q*14.1, z, 3.8, 1.1)
        bow(m, waist, 30, z, 6.9 if top in WIDE else 4.7, 2.5, .026)
    crown(m, waist, 5, 2.3, .05, 126.8)


def short_side(m, side, sign):
    wall = m.wall((30*sign, HY*sign), (-30*sign, HY*sign))
    doors(m, wall, side, 5, 30, 6.1)
    for i, z in enumerate(FLOORS):
        top = len(FLOORS)-1-i
        tall = top in TALL
        for q in (-1, 1):
            h = FLOORS[i+1]-z-.12 if tall else 1.45
            pane(m, wall, side, q+1, i, 30+q*9.75, z+(0 if tall else .75), 1.9, h)
            pane(m, wall, side, q+3, i, 30+q*5.5, z+.95, .85, 1.15)
            if z < 29:
                bay(m, wall, 30+q*9.75, z, 3.4, 1.7)
        bow(m, wall, 30, z, 6.6 if top in WIDE else 3.5, 2, .03)
    crown(m, wall, 4.2, 1.85, .045, 126.9)


def crown(m, wall, half, out, k, top):
    """The solid bowed panel over each balcony stack."""
    n = 6 if m.detail else 3
    pts = [wall.xy(30-half, 0)]
    pts += [wall.xy(30+half*(2*i/n-1), out-k*(half*(2*i/n-1))**2) for i in range(n+1)]
    pts += [wall.xy(30+half, 0)]
    m.prism(pts, 119.6, top, WHITE, cap=TRIM, bottom=True)


def slab(m, x0, y0, x1, y1, z, top, t=.32):
    """A straight parapet or fin on the roof."""
    if x0 == x1:
        m.box(x0, (y0+y1)/2, z, t, abs(y1-y0), top-z, WHITE, top=TRIM, bottom=False)
    else:
        m.box((x0+x1)/2, y0, z, abs(x1-x0), t, top-z, WHITE, top=TRIM, bottom=False)


def flare(m, wall, s, reach, top, t=.32):
    """The blade that peels away from the wall below a roof fin."""
    line = [(0, 113.5), (reach*.16, 117.5), (reach*.45, 121.5), (reach*.82, 125.5), (reach, top)]
    if not m.detail:
        line = [line[0], line[4]]
    for (a, z), (b, y) in zip(line, line[1:]):
        for e in (-1, 1):
            q = [wall.pt(s+e*t/2, z, 0), wall.pt(s+e*t/2, z, a), wall.pt(s+e*t/2, y, b), wall.pt(s+e*t/2, y, 0)]
            m.quad(*(q if e > 0 else q[::-1]), WHITE)
        m.quad(wall.pt(s-t/2, z, a), wall.pt(s+t/2, z, a), wall.pt(s+t/2, y, b), wall.pt(s-t/2, y, b), TRIM)
    if m.detail:
        m.quad(wall.pt(s-t/2, top, 0), wall.pt(s+t/2, top, 0), wall.pt(s+t/2, top, reach), wall.pt(s-t/2, top, reach), TRIM)


def fins(m):
    for q in (-1, 1):
        y = q*HY
        # parapets, stepped up toward the middle of each face
        slab(m, -5.85, y-q*.16, 5.85, y, ROOF, 129.2)
        for p in (-1, 1):
            slab(m, p*5.85, y-q*.16, p*HX, y, ROOF, 127.4)
            slab(m, p*(HX-.16), q*STEP, p*(HX-.16), y, ROOF, 127.4)
            slab(m, p*(WAIST-.16), q*8.35, p*(WAIST-.16), q*STEP, ROOF, 127.5 if p > 0 else 129.4)
            slab(m, p*8.25, q*20.2, p*HX, q*20.2, ROOF, 128.1)
            slab(m, p*8.25, q*20.2, p*8.25, y, ROOF, 128.1)
            slab(m, p*5.85, q*STEP, p*5.85, y, ROOF, 129.9)
        slab(m, -HX, q*STEP, HX, q*STEP, ROOF, 129.9)
        slab(m, 0, q*STEP, 0, y, ROOF, 130.9)
        slab(m, 8.2, q*8.35, WAIST, q*8.35, ROOF, 129.9)
        end = m.wall((30*q, y), (-30*q, y))
        for s, reach, top in ((0, 3.1, 130.9), (5.85, 1.4, 129.9), (-5.85, 1.4, 129.9),
                              (8.25, 1.35, 128.1), (-8.25, 1.35, 128.1)):
            flare(m, end, 30+s, reach, top)
    for p in (-1, 1):
        slab(m, p*(WAIST-.16), -8.35, p*(WAIST-.16), 8.35, ROOF, 129.4)
        slab(m, p*8.2, 0, p*WAIST, 0, ROOF, 130.9)
        side = m.wall((p*HX, -30*p), (p*HX, 30*p))
        inner = m.wall((p*WAIST, -30*p), (p*WAIST, 30*p))
        for y in (-20.2, 20.2):
            flare(m, side, 30+y, 1.3, 128.1)
        for y in (-16.36, 16.36):
            flare(m, side, 30+y, 1.3, 129.9)
        flare(m, inner, 30, 3, 130.9)
        if p > 0:
            for y in (-8.35, 8.35):
                flare(m, inner, 30+y, 2, 129.9)


def arc(y):
    return 135.2-.0088*y*y


def screen(m):
    """Arched roof screen, with two open equipment wells and a pointed cap."""
    ys = [-15.5, -13, -11, -9, -7, -5, -2.5, 2.5, 5, 7, 9, 11, 13, 15.5] if m.detail else [-15.5, -13, -9, -5, 5, 9, 13, 15.5]
    x, w = 5.9, 3.3
    for a, b in zip(ys, ys[1:]):
        well = 5 <= abs(a+b)/2 <= 13
        za, zb = arc(a), arc(b)
        for l, r in ([(-x, -w), (w, x)] if well else [(-x, x)]):
            m.quad((l, a, za), (r, a, za), (r, b, zb), (l, b, zb), GREEN)
        m.quad((x, a, ROOF), (x, b, ROOF), (x, b, zb), (x, a, za), WHITE)
        m.quad((-x, b, ROOF), (-x, a, ROOF), (-x, a, za), (-x, b, zb), WHITE)
        if well:
            m.quad((-w, a, 126.4), (-w, b, 126.4), (-w, b, zb), (-w, a, za), SHADE)
            m.quad((w, b, 126.4), (w, a, 126.4), (w, a, za), (w, b, zb), SHADE)
    for q in (-1, 1):
        y = 15.5*q
        m.quad((x*q, y, ROOF), (-x*q, y, ROOF), (-x*q, y, arc(y)), (x*q, y, arc(y)), WHITE)
        for y, f in ((5*q, q), (13*q, -q)):
            m.quad((w*f, y, 126.4), (-w*f, y, 126.4), (-w*f, y, arc(y)), (w*f, y, arc(y)), SHADE)
        m.quad(*[(*p, 126.4) for p in rectangle(0, 9*q, 2*w, 8)], DARK)
        m.box(-1.55, 9*q, 126.4, 3.3, 7.3, 2.4, PLANT, bottom=False)
        if m.detail:
            for y in (7.2, 9, 10.8):
                m.column(-1.55, y*q, 128.8, .72, .32, DARK, 10)
            for y in (6.7, 9.2, 11.4):
                m.box(1.75, y*q, 126.4, 1.4, 1.5, 2.1, PLANT, bottom=False)
        # lower curved shelves along both long sides
        s = q
        cut = (-12.5, -8, -4, 0, 4, 8, 12.5) if m.detail else (-12.5, -5, 5, 12.5)
        for a, b in zip(cut, cut[1:]):
            za, zb = arc(a)-2, arc(b)-2
            v = [(s*5.9, a, za), (s*7.9, a, za), (s*7.9, b, zb), (s*5.9, b, zb)]
            m.quad(*(v if s > 0 else v[::-1]), GREEN)
            v = [(s*7.9, a, za-1.1), (s*7.9, b, zb-1.1), (s*7.9, b, zb), (s*7.9, a, za)]
            m.quad(*(v if s > 0 else v[::-1]), TRIM)
            v = [(s*7.4, a, ROOF), (s*7.4, b, ROOF), (s*7.4, b, zb-.9), (s*7.4, a, za-.9)]
            m.quad(*(v if s > 0 else v[::-1]), SHADE)
        for y in (-12.5, 12.5):
            v = [(s*5.9, y, ROOF), (s*7.9, y, ROOF), (s*7.9, y, arc(y)-2), (s*5.9, y, arc(y)-2)]
            m.quad(*(v if s*y < 0 else v[::-1]), SHADE)
    m.prism(rectangle(0, 0, 4.7, 4.7), 135.1, 138, GREEN, roof=rectangle(0, 0, .5, .5))
    m.box(0, 0, 138, .5, .5, 1.1, TRIM, bottom=False)
    m.column(0, 0, 139.1, .11, 4.6, metal("cbd2d2"), 5, .05)


def base(m):
    """Glazed ground floor between white piers."""
    for j, wall in enumerate(m.walls(rectangle(0, 0, 2*HX, 2*HY))):
        n = 10 if j % 2 else 5
        step = wall.length/n
        for i in range(n):
            s = (i+.5)*step
            x, y = wall.xy(s)
            out = .06 if not j % 2 or abs(y) > STEP else .06-(HX-WAIST)
            if j % 2 and abs(abs(y)-STEP) < step/2:
                continue
            lit = (i*3+j) % 4 == 1
            wall.panel(s, .25, step-1.1, 4.1, ROOM[1] if lit else PANE, out)
            if m.detail:
                wall.panel(s, 3.1, step-1.1, .12, FRAME, out+.04)
                wall.panel(s, .25, .1, 4.1, FRAME, out+.04)
    m.light(0, -HY-1, 2.5, 8, "ffd6a0")
    m.light(0, HY+1, 2.5, 8, "ffd6a0")


def build(m):
    plan = [(-HX, -HY), (HX, -HY), (HX, -STEP), (WAIST, -STEP), (WAIST, STEP), (HX, STEP),
            (HX, HY), (-HX, HY), (-HX, STEP), (-WAIST, STEP), (-WAIST, -STEP), (-HX, -STEP)]
    m.prism(plan, 0, ROOF, WHITE, cap=DECK)
    m.quad(*[(*p, .06) for p in rectangle(0, 0, 25.4, 53)], "cfc3b4")
    long_side(m, 0, 1)
    long_side(m, 1, -1)
    short_side(m, 2, 1)
    short_side(m, 3, -1)
    base(m)
    fins(m)
    screen(m)
