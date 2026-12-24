"""Klauder's limestone skyscraper. Four stepped arms climb a square Gothic shaft.

Local +X faces the northeast lawn, +Y faces Fifth Avenue. Levels are lidar
returns above 280.0 m, the grade at the lawn entrance. The southern ground is
3 to 6 m lower, so the lowest walls run below it.
"""
from math import cos, sin, pi
from art import ashlar, masonry, glass, metal, window, warm, lit, glow

PLACE = dict(name="Cathedral of Learning", at=[-79.95310215, 40.444364], angle=43.6,
             group="attraction", view=[-4, 0, 74, 17.3, 62, 14],
             replace=[], detail=60)

STONE = "e9dbba"
PALE = "f2e4c4"
SHADE = "d2c29f"
SPANDREL = "918d87"
ROOF = "aaa092"
GRAVEL = "c2beb4"
DARK = glass("46535c")
FLOOR = 3.7
FOOT = -7


def room(key, floor, pane):
    """The same quarter of the rooms is occupied at both levels of detail."""
    n = key*7919+floor*104729+pane*1299709
    n = (n ^ (n >> 7))*2654435761 & 0xffffffff
    return (n >> 11) % 100 < 21


def block(m, x0, x1, y0, y1, z, roof, top, deck=GRAVEL, rim=.65):
    """A mass with an open parapet. Roof and coping are separate survey levels."""
    a = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    b = [(x0+rim, y0+rim), (x1-rim, y0+rim), (x1-rim, y1-rim), (x0+rim, y1-rim)]
    stone = ashlar(STONE) if m.detail else masonry(STONE)
    m.prism(a, z, top, stone, cap=False)
    m.cap(a, top, PALE, [b])
    m.sides(b[::-1], roof, b[::-1], top, SHADE)
    m.cap(b, roof, deck)
    return m.walls(a)


def pier(m, wall, s, w, out, z, top, point=1.6):
    """A buttress with a gabled cap. The back is embedded in its wall."""
    p, q, r, t = [wall.xy(s-w/2), wall.xy(s-w/2, out), wall.xy(s+w/2, out), wall.xy(s+w/2)]
    ring = [p, q, r, t]
    peak = top-point
    for a, b in ((p, q), (q, r), (r, t)):
        m.quad((*a, z), (*b, z), (*b, peak), (*a, peak), PALE)
    if point:
        tip = wall.pt(s, top, out*.35)
        for a, b in ((p, q), (q, r), (r, t), (t, p)):
            m.tri((*a, peak), (*b, peak), tip, PALE)
    else:
        m.cap(ring, peak, PALE)


def ogive(w, h, n=4):
    """Half profile of a pointed arch as width and height pairs."""
    return [(w/2*(1-(i/n)**1.75), h*(i/n)**.86) for i in range(n+1)]


def head(m, wall, s, z, w, h, tint, out):
    pts = ogive(w, h, 4 if m.detail else 2)
    for (a, b), (c, d) in zip(pts, pts[1:]):
        if c > .001:
            m.quad(wall.pt(s-a, z+b, out), wall.pt(s+a, z+b, out),
                   wall.pt(s+c, z+d, out), wall.pt(s-c, z+d, out), tint)
        else:
            m.tri(wall.pt(s-a, z+b, out), wall.pt(s+a, z+b, out), wall.pt(s, z+d, out), tint)


def bay(m, wall, key, off, w, panes, z, apex, jamb=.5, depth=.5):
    """One continuous window slot, floor spandrels, mullions and a Gothic head."""
    s = wall.length/2+off
    h = min(w*1.25, 6.4)
    spring = apex-h
    wall.panel(s, z, w, spring-z, DARK, .06)
    head(m, wall, s, spring, w, h, DARK, .06)
    count = max(1, int((spring-z)/FLOOR))
    step = (spring-z)/count
    pw = w/panes
    for f in range(count):
        base = z+f*step
        if m.detail or w > 3:
            wall.panel(s, base, w, 1.2, SPANDREL, .1)
        for i in range(panes):
            if room(key, f, i):
                wall.panel(s-w/2+pw*(i+.5), base+1.34, pw*.74, step-1.55, window("8b8a78"), .14)
    if not m.detail:
        return
    for i in range(1, panes):
        x = s-w/2+pw*i
        wall.panel(x, z, .24 if panes > 2 else .18, spring-z+h*.4, PALE, .2)
    if w > 3:
        # Simplified branching tracery, original rather than a copied pattern.
        rise = h*.4
        for i in range(panes):
            x = s-w/2+pw*(i+.5)
            tip = wall.pt(x, spring+rise+pw*.85, .2)
            m.beam(wall.pt(x-pw/2, spring+rise*.75, .2), tip, .1, PALE, 3)
            m.beam(wall.pt(x+pw/2, spring+rise*.75, .2), tip, .1, PALE, 3)
    pts = ogive(w+.25, h+.2, 3)
    for sign in (-1, 1):
        for (a, b), (c, d) in zip(pts, pts[1:]):
            m.beam(wall.pt(s+sign*a, spring+b, .12), wall.pt(s+sign*c, spring+d, .12), .15, PALE, 3)
        if jamb:
            pier(m, wall, s+sign*(w/2+jamb/2), jamb, depth, z, spring+h*.45, 1.3)


def corners(m, walls, z, top, w=1.5, out=.45, which=None):
    for i, wall in enumerate(walls):
        if which is None or i in which:
            for s in (w/2, wall.length-w/2):
                pier(m, wall, s, w, out, z, top, .5)


def build(m):
    podium(m)
    arms(m)
    shaft(m)
    crown(m)
    portals(m)
    if m.detail:
        roofs(m)


def podium(m):
    # Tall Commons block, with lower aisles on all four sides.
    outer = block(m, -40, 24.9, -34.3, 34.3, FOOT, 13.4, 14.9, ROOF)
    aisle = block(m, -45.5, -39.6, -18.5, 18.5, FOOT, 13.4, 14.9, ROOF)
    upper = block(m, -40.3, 20.9, -30.3, 30.3, 13.3, 17.1, 17.35, ROOF)
    for sign in (-1, 1):
        y = sign*17
        m.box(-22, y, 17.1, 26, 14.4, .75, ROOF, bottom=False)
        # Raised crossing spines end in the Fifth and Forbes entrance bays.
        a, b = sorted((sign*24.4, sign*35.8))
        block(m, -4.3, 4.3, a, b, FOOT, 17.5, 18.3, ROOF)
    block(m, -46.2, -35, -4.2, 4.2, FOOT, 17.4, 17.9, ROOF)
    # Southwest pavilions embrace the raised terrace.
    west = block(m, -54.8, -39.8, 18.7, 33, FOOT, 14.4, 15.1, GRAVEL)
    south = block(m, -54.8, -39.8, -32.3, -18.3, FOOT, 14.4, 15.1, ROOF)
    for y in (24.1, 28.4):
        m.box(-47.5, y, 14.4, 7, 2.7, 2, "b2b5b3", bottom=False)
    # One-storey projections beside the lawn.
    north = block(m, 14.2, 25.2, 34, 51.2, FOOT, 10.2, 10.8, GRAVEL)
    east = block(m, 13.2, 24.8, -51.8, -34, FOOT, 10.2, 10.8, ROOF)
    m.box(-50.2, .2, -6, 9.4, 37, 6.3, SHADE, top="dccfb2", bottom=False)
    for i in range(6 if m.detail else 2):
        n = 6 if m.detail else 2
        m.box(-55.2-i*3.4/n, 0, -6, 3.4/n+.01, 10, 6-(i+1)*3.4/(n+1), PALE, bottom=False)
    # Broad stone buttresses set the rhythm of the lower facade at street level.
    key = 500
    aisles = [-37, -31.1, -25.2, -19.2, -13.2, -7.3]
    for wall, spots, gap in (
            (outer[0], [x+7.55 for x in (*aisles, 8.8)], 5.9),
            (outer[2], [-7.55-x for x in (*aisles, 8.8)], 5.9),
            (outer[1], [-31.3, -25.8, -20.3, -14.8, 14.8, 20.3, 25.8, 31.3], 5.5),
            (aisle[3], [-14, -8.5, 8.5, 14], 5.5),
            *((w, [-4.4, 0, 4.4], 4.4) for w in (west[3], south[3], west[2], south[0])),
            *((w, [-5.4, 0, 5.4], 5.4) for w in (north[1], north[3], east[1], east[3])),
            (north[2], [-2.6, 2.6], 5.2), (east[0], [-2.6, 2.6], 5.2)):
        low = wall in north or wall in east
        ribs = set()
        for off in spots:
            key += 1
            bay(m, wall, key, off, 2.5, 2, 1.1, 9 if low else 11.6, 0)
            ribs.update((round(off-gap/2, 1), round(off+gap/2, 1)))
        if m.detail:
            for off in sorted(ribs):
                s = min(wall.length-.5, max(.5, wall.length/2+off))
                pier(m, wall, s, .9, .7, FOOT, 10.6 if low else 14.7, 1.1)
    if m.detail:
        for wall in (*outer, *upper, *west, *south, aisle[3]):
            wall.box(wall.length/2, 16.6 if wall in upper else 12.9,
                     wall.length, .3, .28, PALE, .1)


def arms(m):
    # Each arm stops at its own measured roof. Walls continue behind the aisles.
    ne = block(m, 12.5, 25.2, -8.6, 8.6, FOOT, 44.2, 45.6)
    nw = block(m, -8.6, 8.6, 12.5, 24.2, 13.4, 58.9, 60.3)
    se = block(m, -8.6, 8.6, -24.2, -12.5, 13.4, 58.9, 60.3)
    low = block(m, -35.2, -24, -8.6, 8.6, 13.4, 36.6, 37.8, "6f787b")
    high = block(m, -24.4, -12.5, -8.6, 8.6, 13.4, 93.1, 94.6)

    bay(m, ne[1], 1, 0, 5.2, 3, 16.8, 42.6)
    for off in (-5, 5):
        bay(m, ne[1], 2+(off > 0), off, 1.35, 1, 3, 37.6, .4)
    for i, wall in ((4, nw[2]), (5, se[0])):
        bay(m, wall, i, 0, 5.2, 3, 19.6, 56.4)
        for off in (-5.2, 5.2):
            bay(m, wall, i*10+(off > 0), off, 1.1, 1, 19.6, 49, .35)
    bay(m, low[3], 6, 0, 5.2, 3, 19.6, 34.4)
    bay(m, high[3], 7, 0, 5.2, 3, 38.6, 91)
    # Paired bays return around the sides, broad enough to read from Oakland.
    key = 20
    for walls, first, top, off in ((nw, 17.7, 56.4, 1), (se, 17.7, 56.4, -1)):
        for i in (1, 3):
            for d in (-2.3, 2.1):
                key += 1
                bay(m, walls[i], key, d+(off*.3 if i == 1 else -off*.3), 2.1, 2, first, top, .42)
    for walls, top in ((low, 34.4), (high, 90.7), (ne, 41.6)):
        for i in (0, 2):
            for d in (-2.3, 2.1):
                key += 1
                bay(m, walls[i], key, d, 2.1, 2, 17.8, top, .42)
    for walls, z, top, which in ((ne, FOOT, 46, None), (nw, 13.4, 60.8, None),
                                (se, 13.4, 60.8, None), (low, 13.4, 38, None),
                                (high, 13.4, 95, None)):
        corners(m, walls, z, top, 1.65, .5, which)
    # Gabled crests over the four principal end bays.
    for wall, z in ((ne[1], 45.6), (nw[2], 60.3), (se[0], 60.3), (low[3], 37.8), (high[3], 94.6)):
        crest(m, wall, z, 5.8)
        for off in (-3.35, 3.35):
            pier(m, wall, wall.length/2+off, .8, .75, z-28 if z > 40 else 17, z+.7, 1.7)


def crest(m, wall, z, w, h=.7):
    s = wall.length/2
    a, b, c = wall.pt(s-w/2, z, .08), wall.pt(s+w/2, z, .08), wall.pt(s, z+h, .08)
    m.tri(a, b, c, PALE)
    d, e, f = wall.pt(s-w/2, z, -.6), wall.pt(s+w/2, z, -.6), wall.pt(s, z+h, -.6)
    m.tri(e, d, f, PALE)
    m.quad(b, e, f, c, PALE)
    m.quad(d, a, c, f, PALE)


def shaft(m):
    # A cruciform shaft leaves room for the four tapering corner buttresses.
    ew = block(m, -12.75, 12.75, -8.9, 8.9, 13.4, 120.5, 121.8)
    ns = block(m, -8.9, 8.9, -12.8, 12.8, 13.4, 120.4, 121.7)
    stone = ashlar(STONE) if m.detail else masonry(STONE)
    for sx in (-1, 1):
        for sy in (-1, 1):
            z = 13.4
            for reach, top in ((13.15, 86), (12.45, 97), (11.9, 105.5), (11.1, 112.2), (10.1, 118)):
                a, b = sorted((sx*8.6, sx*reach))
                c, d = sorted((sy*8.6, sy*reach))
                m.prism([(a, c), (b, c), (b, d), (a, d)], z, top, stone, cap=PALE)
                if top < 118:
                    # Small turrets soften every retreat of the corner.
                    for px, py in ((reach-.55, reach-.55), (reach-.5, 9.5), (9.5, reach-.5)):
                        spire(m, sx*px, sy*py, top-.1, .5, 4.2 if px == py else 3.2)
                z = top
            if m.detail:
                corner_ribs(m, sx, sy)
    for i, wall in ((1, ew[1]), (3, ew[3])):
        first = 48.2 if i == 1 else 97.4
        bay(m, wall, 60+i, 0, 5.2, 3, first, 120, .65, .6)
        for off in (-5.2, 5.2):
            bay(m, wall, 70+i*2+(off > 0), off, 2.2, 2, first, 117.6, .5)
    for i, wall in ((0, ns[0]), (2, ns[2])):
        bay(m, wall, 80+i, 0, 5.4, 3, 63, 117.8, .65, .6)
        for off in (-5.1, 5.1):
            bay(m, wall, 90+i*2+(off > 0), off, 1.35, 1, 63, 110, .5)
        crest(m, wall, 121.7, 6.4, .6)
    for walls in (ew, ns):
        for i in ((1, 3) if walls is ew else (0, 2)):
            z = 45.6 if walls is ew and i == 1 else 94 if walls is ew else 59
            for off in (-8.1, -3.55, 3.55, 8.1):
                pier(m, walls[i], walls[i].length/2+off, .85 if abs(off) < 4 else 1.25,
                     .75, z, 122.4, 1.6)


def corner_ribs(m, sx, sy):
    """Slender blind lancets on the two exposed faces of each corner."""
    for z, top, reach in ((62, 84, 13.15), (87, 95.5, 12.45), (98, 104, 11.9)):
        a, b = (sx*8.7, sy*reach), (sx*reach, sy*reach)
        c, d = (sx*reach, sy*reach), (sx*reach, sy*8.7)
        for p, q in ((a, b), (c, d)):
            if sx*sy > 0:
                p, q = q, p
            wall = m.wall(p, q)
            mid = wall.length/2
            wall.panel(mid, z, .75, top-z-1.4, SHADE, .05)
            for off in (-.85, .85):
                pier(m, wall, mid+off, .42, .35, z-2, top, 1.2)


def spire(m, x, y, z, r, h):
    if m.detail:
        m.column(x, y, z, r, h*.55, PALE, 5, cap=False)
        m.column(x, y, z+h*.55, r*1.15, h*.45, PALE, 5, upper=0)
    else:
        m.column(x, y, z, r, h, PALE, 4, upper=0, phase=pi/4)


def crown(m):
    # Upper square, two high shoulder bays, then four towers around open galleries.
    top = block(m, -8.45, 8.45, -8.45, 8.45, 120.4, 148.1, 149.2)
    for x0, x1, i in ((-12.75, -8, 3), (8, 12.75, 1)):
        side = block(m, x0, x1, -4.5, 4.5, 120.4, 143.4, 144.6)
        bay(m, side[i], 100+i, 0, 4.9, 3, 123, 141.8, .6, .55)
        crest(m, side[i], 144.6, 5.6)
        corners(m, side, 120.5, 145.2, 1.1, .4, (i,))
    for i in (0, 2):
        bay(m, top[i], 100+i, 0, 4.9, 3, 123, 141.8, .65, .6)
        for off in (-3.35, 3.35):
            pier(m, top[i], top[i].length/2+off, .8, .65, 121.7, 144.8, 1.8)
    # Setback top-room walls behind the balustrades.
    def notched(a, b, c):
        return [(-b, -c), (b, -c), (b, -a), (a, -a), (a, -b), (c, -b), (c, b), (a, b), (a, a), (b, a),
                (b, c), (-b, c), (-b, a), (-a, a), (-a, b), (-c, b), (-c, -b), (-a, -b), (-a, -a), (-b, -a)]
    ring, inside = notched(8.8, 3.3, 6.4), notched(8.25, 3.85, 5.85)
    m.prism(ring, 148.1, 155.1, ashlar(STONE) if m.detail else masonry(STONE), cap=False)
    m.cap(ring, 155.1, PALE, [inside])
    m.sides(inside[::-1], 153.2, inside[::-1], 155.1, SHADE)
    m.cap(inside, 153.2, GRAVEL)
    heart = m.walls([(-6.4, -6.4), (6.4, -6.4), (6.4, 6.4), (-6.4, 6.4)])
    for i, wall in enumerate(heart):
        mid = wall.length/2
        wall.panel(mid, 149.7, 4.6, 1.5, glass("8eb0b4"), .06)
        for j in (-1, 0, 1):
            if m.detail:
                wall.panel(mid+j*1.25, 152.1, .75, 1.1, warm("5d5148"), .06)
                head(m, wall, mid+j*1.25, 153.2, .75, .75, warm("5d5148"), .06)
            elif j == 0:
                wall.panel(mid, 152.1, 2.6, .8, warm("5d5148"), .06)
    for sx in (-1, 1):
        for sy in (-1, 1):
            a, b = sorted((sx*3.3, sx*8.8))
            c, d = sorted((sy*3.3, sy*8.8))
            tower = [(a, c), (b, c), (b, d), (a, d)]
            m.prism(tower, 120.4, 148.1, ashlar(STONE) if m.detail else masonry(STONE), cap=False)
            walls = m.walls(tower)
            for i, wall in enumerate(walls):
                outside = (i == 0 and sy < 0) or (i == 2 and sy > 0) or (i == 1 and sx > 0) or (i == 3 and sx < 0)
                if outside:
                    for s in (.7, wall.length-.7):
                        pier(m, wall, s, 1.15, .38, 121.7, 155.7, 1)
                    if m.detail:
                        wall.panel(2.75, 145.2, .65, 5.2, DARK, .06)
                        head(m, wall, 2.75, 150.4, .65, .9, DARK, .06)
                        wall.panel(2.75, 127, .65, 11, DARK, .06)
                        head(m, wall, 2.75, 138, .65, .9, DARK, .06)
    # Slim radio mast, topped at the highest coherent return.
    m.beam((.2, -.7, 153.2), (.2, -.7, 167.2), .24, metal("9ba2a4"), 5, .09)
    if m.detail:
        for z in (156.5, 159.5, 162.5, 165):
            m.beam((-.7, -.7, z), (1.1, -.7, z), .06, metal("9ba2a4"), 3)
            m.beam((.2, -1.4, z+.3), (.2, 0, z+.3), .06, metal("9ba2a4"), 3)
        m.column(.2, -.7, 153.2, 2.1, .7, "d8d7cf", 16)
        m.column(2.7, 2.2, 153.2, 1.35, .9, "eeeae0", 14)
        for x, y, h in ((-7.6, 7.7, 2.2), (7.5, 7.5, 1.8), (7.6, -7.4, 2.4)):
            m.beam((x, y, 154), (x, y, 156+h), .055, metal("9ba2a4"), 3)
        for i, wall in enumerate(top):
            for j in range(-3, 4):
                wall.panel(wall.length/2+j*.82, 148.25, .42, .65, SHADE, .07)


def portal(m, wall, z, w, h, out, tall):
    """An original shallow porch: warm doorway, deep reveal and paired spires."""
    s = wall.length/2
    spring = z+h*.58
    wall.panel(s, z, w, spring-z, glass("2e2925"), .1)
    head(m, wall, s, spring, w, h*.42, glass("2e2925"), .1)
    for sign in (-1, 1):
        pier(m, wall, s+sign*(w/2+.75), 1.25, out, z-3, tall, 3)
    if not m.detail:
        wall.panel(s, spring+.1, w*.55, 1, warm("bd8a55"), .16)
        return
    for sign in (-1, 1):
        wall.panel(s+sign*w*.21, z+.1, w*.32, h*.32, "5a3728", .16)
        pier(m, wall, s+sign*(w/2+.1), .32, out*.6, z, spring, 0)
        pier(m, wall, s+sign*(w/2+1.9), .7, out*.6, z-3, tall-2.7, 2)
    wall.panel(s, z+h*.36, w*.75, h*.24, warm("bd8a55"), .16)
    pts = ogive(w+.5, h*.42+.35, 6)
    for sign in (-1, 1):
        for (a, b), (c, d) in zip(pts, pts[1:]):
            m.beam(wall.pt(s+sign*a, spring+b, out*.6), wall.pt(s+sign*c, spring+d, out*.6), .3, PALE, 5)
    # Blank stone panels, without copied shields, statues or lettering.
    for j in (-1, 0, 1):
        wall.box(s+j*w*.28, z+h+.7, w*.2, .3, 2.1, SHADE, .15)
    m.light(*wall.xy(s, 3), z+3.5, 11, "ffc37d")


def portals(m):
    portal(m, m.wall((25.2, -8.6), (25.2, 8.6)), .1, 4.2, 10.2, 1.7, 16)
    portal(m, m.wall((4.3, 35.8), (-4.3, 35.8)), .1, 3.6, 8, 1, 16.6)
    portal(m, m.wall((-4.3, -35.8), (4.3, -35.8)), -3.1, 3.6, 8.7, 1, 16.6)
    portal(m, m.wall((-46.2, 4.2), (-46.2, -4.2)), .1, 3.6, 8, .9, 15.4)


def roofs(m):
    # The three long roof houses are survey masses. Skylights are smaller estimates.
    for x, y, w, d in ((-18.2, 16.3, 4.2, 8), (-18.2, -15.8, 4.2, 8.6), (-28.5, -15.8, 3.6, 8.6)):
        m.box(x, y, 17.8, w, d, 2, STONE, top="e1dccf", bottom=False)
    for x, y in ((-31, 27), (-22, 27), (-13, 27), (-31, -27), (-22, -27), (-13, -27), (13, 27), (14, -27)):
        m.box(x, y, 17.1, 3.6, 1.7, .5, "a5aaa7", top=glass("9fb7bd"), bottom=False)
    # Four circular fans fill the lowest southwest roof.
    for x in (-32.2, -27.4):
        for y in (-3.2, 2.6):
            m.column(x, y, 36.6, 1.65, .75, "87969a", 14, cap="566569")
            m.column(x, y, 37.36, .45, .12, "aeb9ba", 8)
    for y in (18.5, -18.5):
        m.box(3.5, y, 58.9, 2.6, 3.4, 1, "b7b8b1", bottom=False)
