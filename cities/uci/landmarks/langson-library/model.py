"""Langson Library, University of California, Irvine.

Heights below are elevations read from the USGS 2011 lidar. up() moves them to
the local frame. X follows the long side to the north-east, Y to the north-west.
"""
from art import glass, metal, pavers, rectangle, warm, window

PLACE = dict(name="Langson Library", at=[-117.8410812, 33.64712697], angle=52.9,
             group="building", order=10, view=[-3, 1, 5, 19.0, 62, 108],
             detail=60, anchor=[0, 0, 19], replace=[])

GRADE = 27.64                 # pack terrain at the centre
CREAM = "e6d9c4"
WHITE = "f1ece1"
PEACH = "cfab8c"
PEBBLE = "8d8071"
ROOF = "ad917c"
DARK = glass("29313a")
HX, HY = 31.3, 21.05          # parapet face, half sizes
END = .75                     # half of each corner cluster


def up(z):
    return z-GRADE


# Projection from the parapet face, elevation, share of a bay covered.
FIN = [(1.10, 33.20, 1.0), (.86, 33.46, .74), (.62, 33.95, .47),
       (.50, 34.75, .31), (.45, 35.9, .26), (.45, 42.9, .26)]
FIN_FAR = [FIN[0], FIN[3], FIN[5]]
PIER = [(-.25, 29.9, .30), (-.18, 31.05, .32), (.12, 31.75, .43),
        (.60, 32.3, .68), (1.10, 32.65, 1.0)]
PIER_FAR = [PIER[0], PIER[4]]


def rib(m, w, s, bay, rows, back, face, side):
    """One moulded upright. The front swells to meet its neighbours."""
    for (o1, z1, k1), (o2, z2, k2) in zip(rows, rows[1:]):
        a, b = bay*k1/2, bay*k2/2
        z1, z2 = up(z1), up(z2)
        m.quad(w.pt(s-a, z1, o1), w.pt(s+a, z1, o1), w.pt(s+b, z2, o2), w.pt(s-b, z2, o2), face)
        m.quad(w.pt(s+a, z1, o1), w.pt(s+a, z1, back), w.pt(s+b, z2, back), w.pt(s+b, z2, o2), side)
        m.quad(w.pt(s-a, z1, back), w.pt(s-a, z1, o1), w.pt(s-b, z2, o2), w.pt(s-b, z2, back), side)


def slot(m, w, s, z1, z2, width, tint, out):
    """A tall opening with rounded ends."""
    r = width/2
    p = [(-r, z1+r), (-r*.6, z1+r*.2), (r*.6, z1+r*.2), (r, z1+r),
         (r, z2-r), (r*.6, z2-r*.2), (-r*.6, z2-r*.2), (-r, z2-r)]
    q = [w.pt(s+x, z, out) for x, z in p]
    for i in range(1, 7):
        m.tri(q[0], q[i], q[i+1], tint)


def facade(m, w, bays, seed):
    bay = (w.length-2*END)/bays
    wall = -.35
    # Pebbled field, arcade soffit and the glass line behind the walk.
    w.panel(w.length/2, up(33.2), w.length, 8.6, PEBBLE, wall)
    w.panel(w.length/2, up(29.9), w.length-2, 2.8, DARK, -1.6)
    # Parapet between the uprights.
    w.panel(w.length/2, up(41.75), w.length-1, .93, WHITE, .14)
    m.quad(w.pt(.4, up(42.68), .14), w.pt(w.length-.4, up(42.68), .14),
           w.pt(w.length-.4, up(42.68), wall), w.pt(.4, up(42.68), wall), WHITE)
    m.quad(w.pt(w.length-.4, up(41.7), wall), w.pt(.4, up(41.7), wall),
           w.pt(.4, up(42.68), wall), w.pt(w.length-.4, up(42.68), wall), WHITE)
    w.panel(w.length/2, up(41.33), w.length-1, .46, CREAM, .34)
    m.quad(w.pt(.5, up(41.79), .34), w.pt(w.length-.5, up(41.79), .34),
           w.pt(w.length-.5, up(41.79), .14), w.pt(.5, up(41.79), .14), CREAM)
    for i in range(1, bays):
        s = END+i*bay
        rib(m, w, s, bay, FIN if m.detail else FIN_FAR, wall, CREAM, CREAM)
        rib(m, w, s, bay, PIER if m.detail else PIER_FAR, -1.5, PEACH, PEACH)
        h = bay*.13
        m.quad(w.pt(s-h, up(42.9), .45), w.pt(s+h, up(42.9), .45),
               w.pt(s+h, up(42.9), wall), w.pt(s-h, up(42.9), wall), CREAM)
        if m.detail:
            m.quad(w.pt(s+h, up(42.68), wall), w.pt(s-h, up(42.68), wall),
                   w.pt(s-h, up(42.9), wall), w.pt(s+h, up(42.9), wall), CREAM)
            w.panel(s, up(34.9), .055, 7.85, "a99b87", .49)
    for i in range(bays):
        s = END+(i+.5)*bay
        # Scalloped lip and the sill behind it.
        if m.detail:
            lobe = [(-.5, 1.10), (-.31, 1.32), (.31, 1.32), (.5, 1.10)]
            for (a, o), (b, p) in zip(lobe, lobe[1:]):
                m.quad(w.pt(s+a*bay, up(32.6), o), w.pt(s+b*bay, up(32.6), p),
                       w.pt(s+b*bay, up(33.2), p), w.pt(s+a*bay, up(33.2), o), CREAM)
            m.quad(*[w.pt(s+a*bay, up(33.2), o) for a, o in lobe], CREAM)
            # Curved shoulders under the cornice.
            for d in (-1, 1):
                e = s+d*bay*.37
                a, b, c = w.pt(e, up(41.34), .30), w.pt(e, up(40.86), .30), w.pt(e-d*.42, up(41.34), .30)
                m.tri(*((a, b, c) if d < 0 else (a, c, b)), CREAM)
        m.quad(w.pt(s-bay/2, up(33.2), 1.1), w.pt(s+bay/2, up(33.2), 1.1),
               w.pt(s+bay/2, up(33.3), wall), w.pt(s-bay/2, up(33.3), wall), CREAM)
        # Two storeys share each slot, so either half can be occupied.
        key = (i*37+seed*53+i*i*11) % 29
        if m.detail:
            slot(m, w, s, up(34.15), up(40.75), .70, CREAM, -.27)
            slot(m, w, s, up(34.34), up(40.56), .36, DARK, -.23)
        else:
            w.panel(s, up(34.3), .62, 6.35, CREAM, -.27)
            w.panel(s, up(34.45), .36, 6.05, DARK, -.21)
        if key in (3, 8, 14, 22, 27):
            w.panel(s, up(34.6 if key % 2 else 37.75), .34, 2.65,
                    window("56524a"), -.18)
        if (i*5+seed*3) % 7 in (1, 4):
            w.panel(s, up(30.05), bay*.62, 2.2, warm("665947"), -1.55)
    if not m.detail:
        w.panel(w.length/2, up(32.6), w.length+2.2, .6, CREAM, 1.12)


def corner(m, sx, sy):
    """Four grouped uprights make a solid post with the same flare."""
    rows = [(o, z) for o, z, _ in PIER[:-1]]+[(1.12, 32.62), (1.12, 33.2)]+[(o, z) for o, z, _ in FIN[1:]]
    if not m.detail:
        rows = [rows[0], rows[2], (1.12, 32.62), (1.12, 33.2), rows[7], rows[9], rows[10]]
    inner = .78

    def ring(o):
        x = sorted((sx*(HX-inner), sx*(HX+o)))
        y = sorted((sy*(HY-inner), sy*(HY+o)))
        return [(x[0], y[0]), (x[1], y[0]), (x[1], y[1]), (x[0], y[1])]
    for (o1, z1), (o2, z2) in zip(rows, rows[1:]):
        m.sides(ring(o1), up(z1), ring(o2), up(z2), CREAM)
    m.cap(ring(rows[-1][0]), up(42.9), CREAM)
    if m.detail:
        # Shadow joints divide the post into ribs.
        for d in (.02, .62):
            m.box(sx*(HX-d), sy*(HY+.455), up(35.9), .07, .05, 6.95, "a99b87", top=False, bottom=False)
            m.box(sx*(HX+.455), sy*(HY-d), up(35.9), .05, .07, 6.95, "a99b87", top=False, bottom=False)


def attic(m):
    """Set-back top storey, scalloped eaves, two hipped roofs and a light court."""
    core = rectangle(0, 0, 48.6, 34.9)
    m.prism(core, up(41.7), up(43.9), DARK, cap=False)
    eave = rectangle(0, 0, 51.3, 37.4)
    court = rectangle(0, 0, 3.3, 30.8)
    m.cap(eave, up(44.8), WHITE, holes=[court[::-1]])
    m.sides(court[::-1], up(41.7), court[::-1], up(44.8), WHITE)
    for k, w in enumerate(m.walls(eave)):
        n = round(w.length/1.71)
        bay = w.length/n
        w.panel(w.length/2, up(43.8), w.length, 1, CREAM, 0)
        for i in range(n):
            s = (i+.5)*bay
            if m.detail:
                lobe = [(-.47, 0), (-.27, .28), (.27, .28), (.47, 0)]
                for (a, o), (b, p) in zip(lobe, lobe[1:]):
                    m.quad(w.pt(s+a*bay, up(43.75), o), w.pt(s+b*bay, up(43.75), p),
                           w.pt(s+b*bay, up(44.8), p), w.pt(s+a*bay, up(44.8), o), CREAM)
                m.quad(*[w.pt(s+a*bay, up(44.8), o) for a, o in lobe], WHITE)
    for k, w in enumerate(m.walls(core)):
        n = round(w.length/1.71)
        for i in range(n):
            s = w.length*(i+.5)/n
            if (i*7+k*5) % 11 in (2, 6):
                w.panel(s, up(42.1), 1.05, 1.5, window("665f52"), .05)
            if m.detail and i:
                w.box(w.length*i/n, up(41.7), .34, .5, 2.1, PEACH, .24, top=False)
    for sx in (-1, 1):
        base = rectangle(sx*13.9, 0, 21.9, 34.6)
        foot = rectangle(sx*13.9, 0, 21.3, 34)
        m.prism(base, up(44.8), up(45.2), WHITE, cap=False, roof=foot)
        x1, x2 = sx*13.9-10.65, sx*13.9+10.65
        a, b, c, d = [(x, y, up(45.2)) for x, y in ((x1, -17), (x2, -17), (x2, 17), (x1, 17))]
        p, q = (sx*13.9, -6.4, up(46.95)), (sx*13.9, 6.4, up(46.95))
        m.tri(a, b, p, ROOF)
        m.tri(c, d, q, ROOF)
        m.quad(b, c, q, p, ROOF)
        m.quad(d, a, p, q, ROOF)
        # A few returns just above each ridge suggest a small roof curb.
        m.box(sx*12.2, sx*1.2, up(46.4), 1.2, 1.5, .77, "b9a595", bottom=False)


def terrace(m):
    """Tiled walk carried beyond the walls on bracketed supports."""
    X, Y = 34.6, 24.35
    deck = rectangle(0, 0, 2*X, 2*Y)
    m.prism(rectangle(0, 0, 61, 40.4), up(23.6), up(29.05), "6f675d", cap=False)
    m.sides(rectangle(0, 0, 2*X-2.6, 2*Y-2.6), up(28.65), deck, up(29.2), "c3b7a5")
    m.prism(deck, up(29.2), up(29.9), WHITE, cap=pavers("b9795f"))
    # Service landing to the south-east, landing at the north-west stairs.
    m.box(.5, -25.1, up(26.2), 21, 1.6, 3.68, "cbbfae", top=pavers("b7aa98"), bottom=False)
    m.box(0, 24.85, up(25.9), 21.2, 1.1, 3.98, WHITE, top=pavers("b9795f"), bottom=False)
    # Columns only appear where the grade falls away from the walk.
    spots = [(x, sy*22.1, 0, sy) for x in (-30.55, -23.76, -16.97, -10.18, 16.97, 23.76, 30.55) for sy in (-1, 1)]
    spots += [(sx*32.1, y, sx, 0) for y in (-16.92, -10.15, -3.38, 3.38, 10.15, 16.92) for sx in (-1, 1)]
    for x, y, dx, dy in spots:
        m.box(x, y, up(23.6), .85, .85, 5.1, "b3a48f", top=False, bottom=False)
        if m.detail:
            t, k = .42, 1.5
            nx, ny = -dy, dx
            for e in (-t, t):
                tri = [(x+nx*e+dx*.42, y+ny*e+dy*.42, up(27.2)),
                       (x+nx*e+dx*k, y+ny*e+dy*k, up(28.7)),
                       (x+nx*e+dx*.42, y+ny*e+dy*.42, up(28.7))]
                m.tri(*(tri if e < 0 else tri[::-1]), "b3a48f")
            m.quad((x-nx*t+dx*.42, y-ny*t+dy*.42, up(27.2)), (x+nx*t+dx*.42, y+ny*t+dy*.42, up(27.2)),
                   (x+nx*t+dx*k, y+ny*t+dy*k, up(28.7)), (x-nx*t+dx*k, y-ny*t+dy*k, up(28.7)), "b3a48f")
    # Open balustrade. It stops at the stairs and the service landing.
    def rail(a, b):
        w = m.wall(a, b)
        w.box(w.length/2, up(30.72), w.length, .42, .28, WHITE, -.21)
        w.box(w.length/2, up(29.9), w.length, .24, .28, WHITE, -.16)
        if m.detail:
            n = max(1, round(w.length/1.7))
            for i in range(n+1):
                w.box(.16+(w.length-.32)*i/n, up(30.18), .3, .22, .54, WHITE, -.17, top=False)
    rail((-X, -Y), (-10, -Y))
    rail((11, -Y), (X, -Y))
    rail((X, -Y), (X, Y))
    rail((X, Y), (10.6, Y))
    rail((-10.6, Y), (-X, Y))
    rail((-X, Y), (-X, -Y))
    # Two broad flights and their splayed white cheeks.
    for x in (-7, 7):
        # The pack terrain is about 1 m under the paved court here, so the
        # flights continue at the surveyed pitch until they reach it.
        n = 17 if m.detail else 2
        for i in range(n):
            tread = up(29.88)-2.72*(i+1)/(n+.5)
            # The renderer drapes vertices within 0.1 m of zero onto terrain.
            if abs(tread) < .12:
                tread = .12 if tread > .04 else -.12
            run = 5.6/n
            m.box(x, 25.4+run*(i+.5), up(25.9), 6.3, run, tread-up(25.9), "b9795f", bottom=False)
        for sx in (-1, 1):
            a, b = x+sx*3.4-.25, x+sx*3.4+.25
            y1, y2 = 25.4, 31.2
            hi, lo, bot = up(30.75), up(27.95), up(25.9)
            m.quad((a, y1, hi), (b, y1, hi), (b, y2, lo), (a, y2, lo), WHITE)
            m.quad((b, y1, bot), (b, y2, bot), (b, y2, lo), (b, y1, hi), WHITE)
            m.quad((a, y2, bot), (a, y1, bot), (a, y1, hi), (a, y2, lo), WHITE)
            m.quad((b, y2, bot), (a, y2, bot), (a, y2, lo), (b, y2, lo), WHITE)
        if m.detail:
            for dx in (-1.05, 1.05):
                m.beam((x+dx, 25.5, up(30.8)), (x+dx, 30.8, up(28.2)), .05, metal("5b4a3f"), 4)
                for y, z in ((25.6, 29.7), (30.7, 27.2)):
                    m.beam((x+dx, y, up(z)), (x+dx, y, up(z+1.05)), .035, metal("5b4a3f"), 4)


def build(m):
    terrace(m)
    ring = rectangle(0, 0, 2*HX, 2*HY)
    m.cap(rectangle(0, 0, 2*HX-.7, 2*HY-.7), up(41.7), "d8cdbd")
    for k, w in enumerate(m.walls(ring)):
        facade(m, w, 24 if k % 2 else 36, k)
    for sx in (-1, 1):
        for sy in (-1, 1):
            corner(m, sx, sy)
    attic(m)
    # Soft light from the arcade reaches the walk.
    for x in (-24, -12, 0, 12, 24):
        for sy in (-1, 1):
            m.light(x, sy*22.6, up(30.1), 5, "ffc88a")
    for y in (-12, 0, 12):
        for sx in (-1, 1):
            m.light(sx*32.9, y, up(30.1), 5, "ffc88a")
