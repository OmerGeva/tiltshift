"""Horse Guards, Whitehall. Kent's Palladian ranges around a forecourt."""
from math import cos, sin, pi, tau
from art import ashlar, brass, glass, metal, rectangle, circle, setts, standing_seam, shingle, warm, washed

# Local -Y faces Whitehall, +Y faces the parade ground, +X runs north.
OUTLINE = [(-41.1, -20.7), (-14, -20.7), (-14, 4.7), (14, 4.7), (14, -20.7), (41.1, -20.7),
           (41.1, -9.3), (33.4, -9.3), (33.4, 9.6), (44.2, 9.6), (44.2, 27.5),
           (31.5, 27.5), (31.5, 20.4), (15.9, 20.4), (15.9, 27.5), (-15.9, 27.5), (-15.9, 20.4),
           (-31.5, 20.4), (-31.5, 27.5), (-44.2, 27.5), (-44.2, 9.6), (-33.4, 9.6), (-33.4, -9.3), (-41.1, -9.3)]
PLACE = dict(name="Horse Guards", at=[-0.1270007, 51.5048045], angle=101.4,
             group="attraction", view=[0, 3, 9, 18.6, 57, -62], detail=70,
             replace=[OUTLINE, [-9.9, -21.3, -4.9, -16.3], [4.9, -21.3, 9.9, -16.3]],
             lot=dict(ground=[-44.8, -21.7, 44.8, 28.4], surface="plaza"))

STONE = ashlar("d8cfbb")
RUSTIC = ashlar("c6bca6")
TRIM = "e6dfce"
SHADE = "b3a994"
DARK = glass("3d4853")
WARM = warm("a08a62")
SLATE = shingle("5f646b")
LEAD = standing_seam("86837c")
IRON = metal("25292c")
GOLD = brass("d3a542")
POT = "b8794f"


def lit_room(*key):
    a, b, c = (int(k*10) for k in key)
    return (a*7 + b*13 + c*5 + a*b) % 19 < 3


def east(m, x0, x1, y): return m.wall((x0, y), (x1, y))
def west(m, x0, x1, y): return m.wall((x1, y), (x0, y))


def outer(m, side, x, y0, y1):
    """The wall at side*x that looks away from the axis."""
    return m.wall((x, y0), (x, y1)) if side > 0 else m.wall((-x, y1), (-x, y0))


def inner(m, side, x, y0, y1):
    """The wall at side*x that looks toward the axis."""
    return m.wall((x, y1), (x, y0)) if side > 0 else m.wall((-x, y0), (-x, y1))


def block(m, x0, x1, y0, y1, z0, z1, tint, top=None):
    m.box((x0+x1)/2, (y0+y1)/2, z0, abs(x1-x0), y1-y0, z1-z0, tint, top=top, bottom=False)


def band(m, x0, x1, y0, y1, z, h=.42, out=.4, top=TRIM):
    m.box((x0+x1)/2, (y0+y1)/2, z, abs(x1-x0)+2*out, y1-y0+2*out, h, TRIM, top=top)


def sash(m, f, s, z, w, h, head=False):
    x, y = f.xy(s)
    f.panel(s, z, w, h, WARM if lit_room(x+60, z, y+40) else DARK, .06)
    if m.detail:
        f.panel(s, z, .07, h, TRIM, .1)
        f.panel(s, z+h*.5, w, .08, TRIM, .1)
        f.panel(s, z-.2, w+.34, .2, TRIM, .12)
        if head:
            f.panel(s, z+h+.1, w+.5, .2, TRIM, .16)
            m.tri(f.pt(s-w/2-.35, z+h+.3, .18), f.pt(s+w/2+.35, z+h+.3, .18), f.pt(s, z+h+.85, .18), SHADE)


def round_window(m, f, s, z=1.15, w=1.25, h=2.25):
    n = 6 if m.detail else 3
    if m.detail:
        f.arch(s, z-.35, w+.8, h+.75, SHADE, .05, n)
    x, y = f.xy(s)
    f.arch(s, z, w, h, WARM if lit_room(x+60, z, y+40) else DARK, .1, n)
    if m.detail:
        f.panel(s, z, .07, h, TRIM, .14)
        f.panel(s, z+h*.55, w, .08, TRIM, .14)


def venetian(m, f, s, z):
    """Three lights in a round-headed recess. The middle one is arched."""
    n = 10 if m.detail else 4
    f.arch(s, z-.35, 4.3, 5.25, SHADE, .05, n)
    x, y = f.xy(s)
    f.arch(s, z, 1.35, 3.7, WARM if lit_room(x+60, z, y+40) else DARK, .1, n)
    for t in (-1.25, 1.25):
        f.panel(s+t, z, .55, 2.75, DARK, .1)
    if m.detail:
        for t in (-1.68, -.82, .82, 1.68):
            f.box(s+t, z, .22, .2, 2.75, TRIM, .12)
        for t in (-1.25, 1.25):
            f.box(s+t, z+2.75, 1.15, .24, .24, TRIM, .12)
        f.panel(s, z, .07, 3.6, TRIM, .14)
        for q in (.95, 1.9, 2.8):
            f.panel(s, z+q, 1.35, .07, TRIM, .14)


def recessed(m, f, s, z):
    f.arch(s, z-.3, 2.7, 4.6, SHADE, .04, 8 if m.detail else 4)
    sash(m, f, s, z, 1.2, 2.2, True)


def balustrade(m, a, b, z):
    f = m.wall(a, b)
    f.box(f.length/2, z, f.length, .3, .2, TRIM)
    f.box(f.length/2, z+.86, f.length, .36, .18, TRIM)
    if m.detail:
        n = max(2, round(f.length/.62))
        for i in range(n+1):
            f.box(f.length*i/n, z+.2, .46 if i % 5 == 0 else .2, .22, .66, TRIM, top=False)
    else:
        f.box(f.length/2, z+.2, f.length, .12, .66, SHADE, top=False)


def gable(m, x0, x1, y0, y1, z, h, roof, out=.4):
    """Pediment facing the street and parade, with the ridge along Y."""
    x0, x1, y0, y1 = x0-out, x1+out, y0-out, y1+out
    c = (x0+x1)/2
    m.tri((x0, y0, z), (x1, y0, z), (c, y0, z+h), TRIM)
    m.tri((x1, y1, z), (x0, y1, z), (c, y1, z+h), TRIM)
    m.quad((x1, y0, z), (x1, y1, z), (c, y1, z+h), (c, y0, z+h), roof)
    m.quad((x0, y1, z), (x0, y0, z), (c, y0, z+h), (c, y1, z+h), roof)
    if m.detail:
        for y, d in ((y0, -.08), (y1, .08)):
            for x in (x0, x1):
                m.beam((x, y+d, z+.08), (c, y+d, z+h+.02), .16, TRIM, 4)
            # Blank tympanum, set back between the raking mouldings.
            t = [(x0+1.1, y+d*.4, z+.32), (x1-1.1, y+d*.4, z+.32), (c, y+d*.4, z+h-.38)]
            m.tri(*(t if d < 0 else (t[1], t[0], t[2])), STONE)


def hip(m, x0, x1, y0, y1, z, h, tint):
    r = min(x1-x0, y1-y0)/2-.12
    m.prism(rectangle((x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0), z, z+h, tint,
            roof=rectangle((x0+x1)/2, (y0+y1)/2, x1-x0-2*r, y1-y0-2*r))
    if m.detail:
        for sx in (-1, 1):
            for sy in (-1, 1):
                a = ((x0+x1)/2+sx*(x1-x0)/2, (y0+y1)/2+sy*(y1-y0)/2, z+.05)
                b = ((x0+x1)/2+sx*((x1-x0)/2-r), (y0+y1)/2+sy*.12, z+h+.05)
                m.beam(a, b, .1, LEAD, 4)


def chimney(m, x, y, z, h, w=.9, d=1.5):
    m.box(x, y, z, w, d, h, STONE, bottom=False)
    m.box(x, y, z+h, w+.28, d+.28, .26, TRIM)
    if m.detail:
        for t in (-.28, .28):
            m.column(x, y+t*d, z+h+.26, .17, .55, POT, 6, .13)


def arcade_wall(m, f, z1, openings, tint):
    """A wall with true arched openings, in order along its length."""
    n = 10 if m.detail else 6
    at = 0
    for s, w, h in openings:
        f.panel((at+s-w/2)/2, 0, s-w/2-at, z1, tint, 0)
        spring = h-w/2
        for i in range(n):
            a, b = pi*(1-i/n), pi*(1-(i+1)/n)
            p, q = (s+w/2*cos(a), spring+w/2*sin(a)), (s+w/2*cos(b), spring+w/2*sin(b))
            f.model.quad(f.pt(*p), f.pt(*q), f.pt(q[0], z1), f.pt(p[0], z1), tint)
        at = s+w/2
    f.panel((at+f.length)/2, 0, f.length-at, z1, tint, 0)


def vault(m, f, s, w, h, depth, tint):
    n = 10 if m.detail else 6
    spring = h-w/2
    l, r = s-w/2, s+w/2
    m.quad(f.pt(l, 0, -depth), f.pt(l, spring, -depth), f.pt(l, spring), f.pt(l, 0), tint)
    m.quad(f.pt(r, 0), f.pt(r, spring), f.pt(r, spring, -depth), f.pt(r, 0, -depth), tint)
    for i in range(n):
        a, b = pi*i/n, pi*(i+1)/n
        p, q = (s+w/2*cos(a), spring+w/2*sin(a)), (s+w/2*cos(b), spring+w/2*sin(b))
        m.quad(f.pt(*p, -depth), f.pt(*p), f.pt(*q), f.pt(*q, -depth), tint)


def flag(m, x, y, z, h, color):
    m.column(x, y, z, .1, h, "e9e7df", 5, .05)
    m.quad((x, y, z+h-1.5), (x+.7, y+1.5, z+h-1.65), (x+.7, y+1.5, z+h-.45), (x, y, z+h-.2), color)
    m.quad((x, y, z+h-.2), (x+.7, y+1.5, z+h-.45), (x+.7, y+1.5, z+h-1.65), (x, y, z+h-1.5), color)


def centre(m):
    openings = [(1.75, 1.45, 3.35), (5.7, 3.9, 4.75), (9.65, 1.45, 3.35)]
    fe, fw = east(m, -5.7, 5.7, 8.2), west(m, -5.7, 5.7, 27.2)
    for f in (fe, fw):
        arcade_wall(m, f, 5.3, openings, RUSTIC)
    for o in openings:
        vault(m, fe, *o, 19, SHADE)
    for s in (-1, 1):
        f = outer(m, s, 5.7, 8.2, 27.2)
        f.panel(f.length/2, 0, f.length, 5.3, RUSTIC, 0)
    block(m, -5.7, 5.7, 8.2, 27.2, 5.3, 13.8, STONE, LEAD)
    band(m, -5.7, 5.7, 8.2, 27.2, 5.25, .3, .14)
    band(m, -5.7, 5.7, 8.2, 27.2, 13.6, .45, .45, LEAD)
    gable(m, -5.7, 5.7, 8.2, 10.6, 14.05, 2.65, LEAD)
    for f in (fe, fw):
        for s in (1.75, 5.7, 9.65):
            sash(m, f, s, 11.35, 1.15, 1.2)
            if s != 5.7:
                sash(m, f, s, 6.75, 1.25, 2.55, True)
    recessed(m, fe, 5.7, 6.75)
    venetian(m, fw, 5.7, 6.45)
    for s in (-1, 1):
        a, b = sorted((s*5.7, s*9.3))
        block(m, a, b, 9.2, 26.9, 0, 5.3, RUSTIC, False)
        block(m, a, b, 9.2, 26.9, 5.3, 13.8, STONE, LEAD)
        for f in (east(m, a, b, 9.2), west(m, a, b, 26.9)):
            round_window(m, f, 1.8)
            sash(m, f, 1.8, 6.75, 1.25, 2.55, f.a[1] > 15)
            sash(m, f, 1.8, 11.35, 1.15, 1.2)
            for z, h, out in ((5.25, .3, .1), (13.6, .45, .34)):
                f.box(1.8, z, 3.6, .5, h, TRIM, out-.25)
        balustrade(m, (a, 9.25), (b, 9.25), 14.05)
        pavilion(m, s)
        chimney(m, s*5.2, 12.6, 14, 4.7, .95, .95)
        chimney(m, s*5.2, 20.6, 14, 4.7, .95, .95)
    balustrade(m, (9.3, 26.95), (-9.3, 26.95), 14.05)
    tower(m)
    flag(m, -3.6, 26, 14, 8.2, "8f3a40")
    flag(m, 3.6, 26, 14, 8.2, "34466f")


def pavilion(m, s):
    a, b = sorted((s*9.3, s*15.9))
    block(m, a, b, 4.7, 27.5, 0, 5.3, RUSTIC, False)
    block(m, a, b, 4.7, 27.5, 5.3, 13.8, STONE, LEAD)
    band(m, a, b, 4.7, 27.5, 5.25, .3, .12)
    band(m, a, b, 4.7, 27.5, 13.6, .45, .42, LEAD)
    fe, fw = east(m, a, b, 4.7), west(m, a, b, 27.5)
    for f in (fe, fw):
        round_window(m, f, 3.3)
    recessed(m, fe, 3.3, 6.75)
    sash(m, fe, 3.3, 11.55, 1.15, 1.2)
    venetian(m, fw, 3.3, 6.45)
    side = inner(m, s, 9.3, 4.7, 9.2)
    for t in (1.25, 3.2):
        sash(m, side, t, 6.75, 1.05, 2.4)
        sash(m, side, t, 11.35, 1.05, 1.2)
    for y0, y1 in ((4.7, 11.3), (20.9, 27.5)):
        block(m, a, b, y0, y1, 14.05, 17.5, STONE, False)
        band(m, a, b, y0, y1, 17.4, .4, .32)
        hip(m, a-.2, b+.2, y0-.2, y1+.2, 17.8, 1.85, SLATE)
        m.column(s*12.6, (y0+y1)/2, 19.6, .28, .75, STONE, 6, .1)
        for f in (east(m, a, b, y0), west(m, a, b, y1)):
            sash(m, f, 3.3, 15.15, 1.15, 1.25)
        for f in (inner(m, s, 9.3, y0, y1), outer(m, s, 15.9, y0, y1)):
            sash(m, f, 3.3, 15.15, 1.05, 1.25)
    for y in (13, 19.2):
        chimney(m, s*11, y, 14, 5.1, 2.6, 1)
        chimney(m, s*14.4, y, 14, 5.1, 2.3, 1)


def octagon(m, z, h, r, tint, upper=None, cap=None):
    # Flat faces look along both axes. r is the distance to a face.
    k = 1/cos(pi/8)
    m.column(0, 16.6, z, r*k, h, tint, 8, None if upper is None else upper*k, cap, pi/8)


def tower(m):
    octagon(m, 13.9, 3.6, 4.45, STONE)
    octagon(m, 17.5, .3, 4.65, TRIM)
    octagon(m, 17.8, 2.5, 4.1, STONE)
    octagon(m, 20.3, .28, 4.3, TRIM)
    octagon(m, 20.58, 4.15, 3.65, STONE)
    octagon(m, 24.73, .4, 4.05, TRIM)
    # Buttresses soften the change of width at the clock stage.
    for i in range(8):
        a = tau*(i+.5)/8
        m.box(4.3*cos(a), 16.6+4.3*sin(a), 17.8, .85, .8, 2.3, STONE, a, TRIM, False)
        if m.detail:
            m.box(3.85*cos(a), 16.6+3.85*sin(a), 20.58, .45, .6, 4.1, TRIM, a, bottom=False)
    ring = circle(0, 16.6, 3.65/cos(pi/8), 8, pi/8)
    for i, f in enumerate(m.walls(ring)):
        s = f.length/2
        if i % 2:        # Whitehall, parade and the two ends
            looks = abs(f.sn) < .5
            if looks:
                if m.detail:
                    f.clock(s, 22.6, 1.13, .1, washed("ddd3bd"), GOLD)
                else:
                    ring2 = [f.pt(s+1.13*cos(tau*j/10), 22.6+1.13*sin(tau*j/10), .1) for j in range(10)]
                    for j in range(1, 9):
                        m.tri(ring2[0], ring2[j], ring2[j+1], washed("cdb06a"))
            f.arch(s, 18.25, 1.9, 1.35, DARK, .52, 8 if m.detail else 4)
        if not i % 2 or not looks:
            n = 10 if m.detail else 6
            c = f.pt(s, 22.6, .08)
            for j in range(n):
                p, q = tau*j/n, tau*(j+1)/n
                m.tri(c, f.pt(s+.45*cos(p), 22.6+.6*sin(p), .08), f.pt(s+.45*cos(q), 22.6+.6*sin(q), .08), DARK)
    # Ribbed lead-grey stone dome, open lantern, small cap and gilded vane.
    dome = ashlar("aaa595")
    steps = 6 if m.detail else 3
    prev = (3.75, 25.13)
    for i in range(1, steps+1):
        t = pi/2*i/steps*.8
        r, z = 3.75*cos(t), 25.13+2.55*sin(t)/sin(pi*.4)
        octagon(m, prev[1], z-prev[1], prev[0], dome, r, None if i == steps else False)
        prev = (r, z)
    octagon(m, 27.6, .3, 1.62, TRIM)
    for i in range(8):
        a = tau*(i+.5)/8
        m.box(1.4*cos(a), 16.6+1.4*sin(a), 27.9, .36, .42, 2.05, STONE, a, False, False)
    octagon(m, 27.9, .5, 1.25, SHADE)
    m.column(0, 16.6, 28.55, .5, .75, brass("6f5b3a"), 8, .22)
    octagon(m, 29.9, .32, 1.75, TRIM)
    if m.detail:
        octagon(m, 30.22, .55, 1.5, dome, 1.15, False)
        octagon(m, 30.77, .4, 1.15, dome, .3)
    else:
        octagon(m, 30.22, .95, 1.5, dome, .3)
    m.column(0, 16.6, 31.1, .12, 1.9, GOLD, 5, .06)
    m.ellipsoid(0, 16.6, 31.65, .34, .34, .4, GOLD, 8, 4)
    for sgn in (1, -1):
        pts = [(-.7, 16.6, 32.55), (.85, 16.6, 32.4), (.85, 16.6, 32.85), (-.7, 16.6, 32.7)]
        m.quad(*(pts if sgn > 0 else pts[::-1]), GOLD)


def side(m, s):
    def X(a, b): return sorted((s*a, s*b))
    # Two-storey pavilion on the pavement line.
    a, b = X(14, 41.1)
    block(m, a, b, -20.4, -9.3, 0, 5, RUSTIC, False)
    block(m, a, b, -20.4, -9.3, 5, 10.5, STONE, False)
    band(m, a, b, -20.4, -9.3, 4.9, .28, .12)
    band(m, a, b, -20.4, -9.3, 10.3, .45, .38, LEAD)
    c0, c1 = X(21.9, 33.2)
    block(m, c0, c1, -20.7, -20.3, 0, 4.9, RUSTIC, False)
    block(m, c0, c1, -20.7, -20.3, 4.9, 10.4, STONE, False)
    gable(m, c0, c1, -20.55, -15.2, 10.75, 2.35, SLATE, .25)
    hip(m, a, b, -20.2, -9.5, 10.75, 3.2, SLATE)
    street = east(m, a, b, -20.4)
    for i in range(7):
        t = 27.1*(i+.5)/7
        f, q = street, t
        if 2 <= i <= 4:
            f, q = east(m, c0, c1, -20.7), t-(c0-a)
        round_window(m, f, q, .95, 1.5, 2.5)
        sash(m, f, q, 6.3, 1.25, 2.45, 2 <= i <= 4)
    f = inner(m, s, 14, -20.4, -9.3)
    for i in range(3):
        round_window(m, f, 11.1*(i+.5)/3, .95)
        sash(m, f, 11.1*(i+.5)/3, 6.3, 1.15, 2.3, i == 1)
    f = outer(m, s, 41.1, -20.4, -9.3)
    for i in range(3):
        sash(m, f, 11.1*(i+.5)/3, 6.3, 1.15, 2.3)
    m.box(s*17.6, -14.8, 11.9, 1.8, 1.9, 1.15, LEAD, bottom=False)
    flag(m, s*16.2, -14.8, 11.6, 8.4, "e6e1d6")
    for x, y in ((24.6, -10.5), (30.4, -10.5), (38.4, -11.2)):
        chimney(m, s*x, y, 10.75, 3.9)

    # Stable range: an open-looking arcade below, the upper storey set back.
    a, b = X(14, 16.6)
    block(m, a, b, -9.3, 4.7, 0, 5, RUSTIC, LEAD)
    f = inner(m, s, 14, -9.3, 4.7)
    f.box(f.length/2, 4.85, f.length, .3, .25, TRIM, 0)
    for i in range(4):
        f.arch(14*(i+.5)/4, 0, 2.35, 3.8, DARK if i % 2 else "57544d", .06, 8 if m.detail else 4)
    balustrade(m, (s*14.15, -9.3), (s*14.15, 4.7), 5.1)
    a, b = X(16.6, 33.4)
    block(m, a, b, -9.3, 4.9, 0, 9.7, STONE, LEAD)
    band(m, a, b, -9.3, 4.9, 9.55, .32, .2, LEAD)
    f = inner(m, s, 16.6, -9.3, 4.7)
    for i in range(4):
        sash(m, f, 14*(i+.5)/4, 6.1, 1.05, 2)
    f = outer(m, s, 33.4, -9.3, 9.6)
    for i in range(5):
        sash(m, f, 18.9*(i+.5)/5, 1.3, 1.1, 1.9)
        sash(m, f, 18.9*(i+.5)/5, 6.1, 1.1, 1.9)
    m.box(s*25, -2.4, 9.87, 7.5, 5.2, .7, LEAD, top=glass("59666c"), bottom=False)
    for x, y in ((18.4, -5), (18.4, 1.5), (31.8, -5), (31.8, 1.5)):
        chimney(m, s*x, y, 9.85, 3.2)

    # Three-storey link with its arcaded ground floor brought forward.
    a, b = X(15.9, 33.4)
    block(m, a, b, 4.8, 17, 0, 11.7, STONE, LEAD)
    band(m, a, b, 4.8, 17, 11.5, .4, .28, LEAD)
    a, b = X(15.9, 31.5)
    block(m, a, b, 16.9, 20.4, 0, 5.2, RUSTIC, LEAD)
    f, g = west(m, a, b, 20.4), west(m, a, b, 17)
    f.box(f.length/2, 5, f.length, .3, .28, TRIM, .05)
    for i in range(5):
        t = 15.6*(i+.5)/5
        if i == 2:
            f.arch(t, 0, 1.7, 3.4, "2b2f33", .1, 6 if m.detail else 3)
        else:
            round_window(m, f, t)
        sash(m, g, t, 6.6, 1.1, 1.75)
        sash(m, g, t, 9.4, 1.1, 1.4)
    balustrade(m, (b, 20.25), (a, 20.25), 5.25)
    f = east(m, *X(16.6, 33.4), 4.75)
    for i in range(5):
        sash(m, f, 16.8*(i+.5)/5, 10.2, 1.05, 1)
    for x, y in ((18, 9), (22.6, 13.7), (26.4, 7), (30.2, 13.7)):
        chimney(m, s*x, y, 11.85, 2.9)

    # Pedimented end wing toward the parade.
    a, b = X(31.5, 44.2)
    block(m, a, b, 9.6, 27.5, 0, 5.2, RUSTIC, False)
    block(m, a, b, 9.6, 27.5, 5.2, 12, STONE, False)
    band(m, a, b, 9.6, 27.5, 5.1, .3, .12)
    band(m, a, b, 9.6, 27.5, 11.8, .42, .42)
    gable(m, a, b, 9.6, 27.5, 12.22, 3.1, SLATE)
    f = west(m, a, b, 27.5)
    for t in (2.35, 10.35):
        round_window(m, f, t)
        recessed(m, f, t, 6.6)
    f.arch(6.35, 0, 1.7, 3.5, "2b2f33", .1, 6 if m.detail else 3)
    venetian(m, f, 6.35, 6.3)
    for g in (inner(m, s, 31.5, 20.4, 27.5), outer(m, s, 44.2, 9.6, 27.5)):
        n = 3 if g.length < 9 else 6
        for i in range(n):
            sash(m, g, g.length*(i+.5)/n, 6.8, 1.05, 2)
            sash(m, g, g.length*(i+.5)/n, 9.8, 1.05, 1.2)
    chimney(m, s*36.1, 12.4, 12.6, 4.3, 1, 1.9)
    chimney(m, s*40.4, 12.4, 12.6, 4.3, 1, 1.9)


def forecourt(m):
    m.quad((-14, -20.7, .04), (14, -20.7, .04), (14, 9.2, .04), (-14, 9.2, .04), setts("8e8a82"))
    for s in (-1, 1):
        if m.detail:
            m.box(s*1.35, -6.2, .05, .7, 28.6, .03, setts("aaa59a"), bottom=False)
        # Mounted sentry boxes with a real arched recess.
        x = s*7.4
        a, b = x-2.5, x+2.5
        f = east(m, a, b, -21.3)
        arcade_wall(m, f, 3.9, [(2.5, 2.3, 3.3)], RUSTIC)
        vault(m, f, 2.5, 2.3, 3.3, 4, SHADE)
        f.panel(2.5, 0, 2.3, 3.3, "4a4740", -3.95)
        for g in (m.wall((b, -21.3), (b, -16.3)), m.wall((a, -16.3), (a, -21.3)), m.wall((b, -16.3), (a, -16.3))):
            g.panel(g.length/2, 0, g.length, 3.9, RUSTIC, 0)
        band(m, a, b, -21.3, -16.3, 3.8, .28, .22)
        gable(m, a, b, -21.3, -16.3, 4.08, 1.45, SLATE, .2)
        # Iron gate piers, lamps and the fence beside them.
        m.box(s*2.5, -19.8, 0, .75, .75, 3.1, IRON)
        m.column(s*2.5, -19.8, 3.1, .1, .8, IRON, 5)
        m.column(s*2.5, -19.8, 3.9, .2, .6, WARM, 6, .32)
        m.column(s*2.5, -19.8, 4.5, .36, .35, IRON, 6, .05)
        m.light(s*2.5, -19.8, 4.2, 7, "ffc787")
        for x0, x1 in ((9.9, 14), (2.9, 4.9)):
            for z in (.35, 2.15):
                m.wire((s*x0, -19.8, z), (s*x1, -19.8, z), .04, IRON)
            if m.detail:
                n = round((x1-x0)/.3)
                for i in range(n+1):
                    q = s*(x0+(x1-x0)*i/n)
                    m.wire((q, -19.8, 0), (q, -19.8, 2.5), .025, IRON)
        m.light(s*12.6, 3.2, 1.5, 9, "ffd6a0")
        m.light(s*12.6, 28.3, 1.5, 9, "ffd6a0")
    m.light(0, 17, 2.5, 8, "ffc787")
    for y in (11.8, 21.4):
        m.light(0, y, 21.5, 7, "ffdcae")


def build(m):
    forecourt(m)
    centre(m)
    side(m, -1)
    side(m, 1)
