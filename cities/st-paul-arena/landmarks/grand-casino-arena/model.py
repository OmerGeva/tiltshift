"""Downtown Saint Paul hockey arena: a glass bow, a brick wall and a shallow arched roof.

The local frame follows the roof, 6.5 degrees clockwise from north. X runs
across the arched roof, Y along its curve. Heights are above the site origin.
"""
from math import cos, sin, radians
from zlib import crc32
from art import ashlar, brick, display, glass, metal, warm, window

PLACE = dict(
    name="Grand Casino Arena",
    at=[-93.101, 44.945],
    angle=-6.5,
    group="stadium",
    order=1,
    detail=62,
    replace=[],
    view=[-14, -26, 10, 17.62, 57, 74],
)

CREAM = ashlar("d9c8a6")
PLASTER = "dccfb4"
GOLD = ashlar("d6c298")
BRICK = brick("a65f50")
BRONZE = metal("6b635e")
BROW = metal("77736f")
MULLION = metal("a08d72")
PANE = glass("43545f")
DARK = glass("2b343c")
ROOF = "e4e2da"
TERRACE = "d6d4cc"
GREY = "a9a69d"

FOOT = -3.2                     # below the lowest sidewalk, 1.4 m down
CENTRE, OUTER, INNER = (-4.1, -21.4), 77.4, 65.7
BOW, UPPER, EAST, SOUTH, ENTRY = 21.4, 25.1, 22.2, 16.4, 11.2
TOWER = 30.2

# Median surveyed roof height at each station along the arch.
CROWN = [(-55, 31.7), (-48, 32.8), (-41, 33.55), (-34, 34.05), (-27, 34.35),
         (-20, 34.4), (-13, 34.15), (-6, 33.8), (2, 33.0), (11, 31.6)]
NORTH_END = [(11, 30.9), (18, 29.8), (25, 28.3), (31, 27.1)]
SOUTH_END = [(-75, 27.1), (-68, 28.6), (-61, 30.1), (-55, 31.1)]


def polar(r, degrees):
    a = radians(degrees)
    return CENTRE[0]+r*cos(a), CENTRE[1]+r*sin(a)


def arc(r, a, b, n):
    return [polar(r, a+(b-a)*i/n) for i in range(n+1)]


def arch(m, x0, x1, line, base):
    """Roof strips over a wall, with a thin dark eave on all four sides."""
    over, lip = .55, .42
    for (y0, z0), (y1, z1) in zip(line, line[1:]):
        m.quad((x0-over, y0, z0), (x1+over, y0, z0), (x1+over, y1, z1), (x0-over, y1, z1), ROOF)
        for x, side in ((x0, -1), (x1, 1)):
            a, b = ((y1, z1), (y0, z0)) if side < 0 else ((y0, z0), (y1, z1))
            m.quad((x, a[0], base), (x, b[0], base), (x, b[0], b[1]-lip), (x, a[0], a[1]-lip), PLASTER)
            e = x+side*over
            m.quad((e, a[0], a[1]-lip), (e, b[0], b[1]-lip), (e, *b), (e, *a), BROW)
            m.quad((x, a[0], a[1]-lip), (x, b[0], b[1]-lip), (e, b[0], b[1]-lip), (e, a[0], a[1]-lip), BROW)
    (ya, za), (yb, zb) = line[0], line[-1]
    m.quad((x0, ya, base), (x1, ya, base), (x1, ya, za), (x0, ya, za), PLASTER)
    m.quad((x1, yb, base), (x0, yb, base), (x0, yb, zb), (x1, yb, zb), PLASTER)
    if m.detail:
        # Raised membrane seams across the roof.
        for (y0, z0), (y1, z1) in zip(line, line[1:]):
            m.wire((x0, y0, z0+.05), (x1, y0, z0+.05), .07, "b9b8b1")


def grid(m, wall, s0, s1, z0, z1, nx, nz, frame=MULLION, pane=DARK, out=.06, lamps=()):
    """One pane of glass behind a light frame. Lamps are individual bays."""
    w, h = s1-s0, z1-z0
    wall.panel((s0+s1)/2, z0, w, h, pane, out)
    for i, j in lamps:
        wall.panel(s0+w*(i+.5)/nx, z0+h*j/nz+.12, w/nx-.24, h/nz-.24, warm("7a7263"), out+.05)
    if m.detail:
        for i in range(nx+1):
            wall.panel(s0+w*i/nx, z0, .14, h, frame, out+.1)
        for j in range(nz+1):
            wall.panel((s0+s1)/2, z0+h*j/nz-.06, w, .12, frame, out+.1)


def bow(m):
    """Curved lobby: seven rows of glass, a metal band, two rows, then the brow."""
    n = 42
    shell = arc(OUTER-.75, 95, 205, n)
    rim = arc(OUTER, 95, 205, n)
    # The terrace runs on behind the tower until it meets the upper deck.
    inside = ([(-60, -65), (-56, -62)] + arc(INNER-2, 118, 205, n//3)[::-1] +
              [(-27, 33), (-16.5, 29.8), (-11, 29.8)])
    m.cap(rim+inside, BOW, TERRACE)
    rows = [.6+2.08*i for i in range(8)]
    rows += [16.35, 18.3, 20.2]
    for i, (a, b) in enumerate(zip(shell, shell[1:])):
        w = m.wall(a, b)
        c = w.length/2
        w.panel(c, FOOT, w.length, .6-FOOT, "8d877c", 0)
        w.panel(c, .6, w.length, 19.6, PANE, 0)
        w.panel(c, rows[7], w.length, rows[8]-rows[7], BRONZE, .08)
        # Rooms at the concourses keep the same pattern at both scales.
        for j in range(10):
            if j == 7:
                continue
            seed = crc32(f"{i}/{j}".encode()) % 100
            if seed < (30 if j in (1, 4, 8) else 9):
                w.panel(c, rows[j]+.14, w.length-.3, rows[j+1]-rows[j]-.28,
                        window("5f6a6b") if seed % 3 else warm("6a675c"), .04)
        if m.detail:
            w.panel(.07, .6, .14, 19.6, MULLION, .13)
            for z in rows[:8]+rows[8:10]:
                w.panel(c, z-.06, w.length, .12, MULLION, .11)
        o, p = rim[i], rim[i+1]
        m.quad((*o, 20.2), (*p, 20.2), (*p, BOW), (*o, BOW), BROW)
        m.quad((*a, 20.2), (*b, 20.2), (*p, 20.2), (*o, 20.2), BRONZE)
    # North tip closes against the lower concourse.
    tip = m.wall((-10.8, 39.2), shell[0])
    tip.panel(tip.length/2, FOOT, tip.length, BOW-FOOT, CREAM, 0)
    grid(m, tip, 2.2, tip.length-1.2, .6, 20.0, 4, 9, lamps=((1, 1), (2, 1), (0, 4), (3, 8)))
    m.quad((*rim[0], 20.2), (*shell[0], 20.2), (*shell[0], BOW), (*rim[0], BOW), BROW)


def tiers(m):
    """Stepped decks around the seating bowl, from the surveyed plateaus."""
    ring = arc(INNER, 117, 214, 26 if m.detail else 18)
    upper = ring + [(-60.7, -70.6), (-4.6, -105), (-4.6, -90), (4, -88.5), (14, -85.5),
                    (23, -82.5), (30, -79), (38, -75), (44, -68), (51.5, -59), (55, -52),
                    (59, -43), (60.5, -34), (60.5, -18.5), (77.7, -18.5), (77.7, 11.5),
                    (53, 11.5), (47.2, 15.5), (46.6, 21), (48.5, 24.5), (54.4, 27),
                    (54.4, 35), (39, 35), (39, 30.4), (-17.5, 30.4), (-17.5, 37), (-24, 37)]
    m.prism(upper, FOOT, UPPER, PLASTER, TERRACE)
    # The 22 m shoulder tucks under the upper deck and steps toward RiverCentre.
    m.prism([(40, -72.5), (47.5, -70.5), (52, -65.5), (57, -56.5), (62, -49), (66, -42),
             (71, -33.5), (76.5, -24.5), (77.3, -18.9), (58, -18.9), (50, -45), (38, -66)],
            FOOT, EAST, CREAM, TERRACE)
    m.prism([(-4.2, -103.8), (46.5, -101.5), (48, -90), (49, -78), (49.5, -68.8),
             (38, -66), (20, -76), (-4.2, -80)], FOOT, SOUTH, CREAM, TERRACE)
    # Low service court in the northeast corner.
    m.prism([(46.8, 12), (77.2, 12), (77.2, 36.5), (54.9, 36.5), (54.9, 26), (46.8, 24)],
            FOOT, 8.2, CREAM, TERRACE)
    m.box(66, 35, 8.2, 21, 2.4, 2.1, CREAM, top=TERRACE)
    # Concourse behind the north sidewalk.
    north = [(-11, 39.2), (-11, 29.8), (38.4, 29.8), (38.4, 39.2)]
    m.prism(north, FOOT, 21.4, CREAM, TERRACE)
    m.box(22.5, 34.3, 21.4, 11, 7.8, 3.7, PLASTER, top=TERRACE)
    m.box(13, 33, 21.4, 7, 4.6, 2.7, GREY, top=TERRACE)


def corners(m):
    """Lower shoulders on either side of the arch, with louvred clerestories."""
    blocks = [([(-48.7, 10.8), (-43.2, 10.8), (-43.2, 21), (-46, 22), (-52, 16.2)], 28.4, 3),
              ([(-56.5, -52), (-55.5, -58), (-49.5, -64), (-46, -63), (-46, -54.8), (-48.7, -54.8)], 28.3, 0),
              ([(38.2, -64), (43, -62.4), (50, -54), (47, -50), (42, -50), (38.2, -54)], 28.6, 1),
              ([(38.2, 20.4), (38.2, 10.8), (42.5, 8), (47, 8), (47.4, 13), (43, 20.4)], 27.9, 5)]
    for ring, z, _ in blocks:
        m.prism(ring, UPPER-.1, z, PLASTER, ROOF)
        for w in m.walls(ring):
            if w.length > 6:
                w.panel(w.length/2, z-2.2, w.length-1, 1.55, DARK, .06)


def roof(m):
    arch(m, -43, 38, NORTH_END, 21)
    arch(m, -45.6, 38, SOUTH_END, UPPER-.1)
    arch(m, -48.5, 41.5, CROWN, UPPER-.1)
    # Wide dark louvre below the crown of the arch, on both broad faces.
    for a, b, wide in (((-48.5, 11), (-48.5, -55), 22), ((41.5, -55), (41.5, 11), 18)):
        w = m.wall(a, b)
        w.panel(33, 27.7, wide, 4.7, DARK, .07)
        if m.detail:
            for i in range(9):
                w.panel(33+wide*(i/8-.5), 27.7, .16, 4.7, BRONZE, .14)
            w.panel(33, 30, wide, .14, BRONZE, .14)
            for s in (6, 14, 52, 60):
                w.panel(s, 25.1, .12, 6.1, "c4b699", .06)
    # Equipment, mostly on the east deck.
    for x, y, w, d, h in ((68, 1.5, 11, 6, 1.7), (69, -14, 5, 4, 1.5), (52, -29, 3, 7, 1.3)):
        m.box(x, y, UPPER, w, d, h, GREY, top="c6c5bf", bottom=False)
        if m.detail:
            for i in (-1, 1):
                m.column(x+i*w*.25, y, UPPER+h, min(w*.2, d*.3), .25, "646b6e", 10)
    if m.detail:
        for x, y in ((-61, -10), (-60, -34), (55, -8), (54, -40), (64, 7), (12, -82), (-14, -90)):
            m.box(x, y, UPPER, 2.2, 1.7, 1.1, GREY, top="c6c5bf", bottom=False)
        for y in (-34, -20, -6):
            m.box(-57, y, UPPER, .5, 8, .45, "b4b3ac", bottom=False)


def brick_wall(m):
    """Kellogg Boulevard: brick between a tall cream tower and a cream end pier."""
    a, b = (-78, -59.6), (-4.6, -105)
    w = m.wall(a, b)
    n = w.length
    # Tower footprint follows the wall and rises above the roof decks.
    side = [w.xy(0, .25), w.xy(20.5, .25), w.xy(20.5, -6.8), w.xy(0, -6.8)]
    m.prism(side, FOOT, TOWER, CREAM, TERRACE)
    m.box(*w.xy(10.2, -3.3), TOWER, 1.6, 1.6, .7, GREY, w.angle, bottom=False)
    # The wall stands slightly proud of the stepped deck behind it.
    w.box((n+4)/2, FOOT, n-4, .9, 25.6-FOOT, GOLD, .15, top=TERRACE)
    w.panel((4+n-9)/2, -.4, n-13, 22.3, BRICK, .68)
    w.panel((4+n-9)/2, FOOT, n-13, -.4-FOOT, GOLD, .68)
    w.box(n-4.6, FOOT, 9, .7, 25.8-FOOT, CREAM, .6)
    for i in range(6):
        z = 9.2+2.05*i
        w.panel(8.3, z, 7.4, .34, GOLD, .73)
        w.panel(n-15.3, z-3.2, 9, .34, GOLD, .73)
    for i in range(5):
        w.panel(37, 11+2.15*i, 2.6, 1.75, GOLD, .73)
    w.panel((4+n-9)/2, 21.9, n-13, .3, CREAM, .75)
    # Tower joints, service doors and a run of small framed cases by the end.
    for s in (13, 28):
        w.panel(s, -1.2, 2.4, 2.7, DARK, .74)
    if m.detail:
        for z in (26.4, 28.3):
            w.panel(10.2, z, 20.4, .1, "b9a988", .3)
        for i in range(8):
            s = 48+3.4*i
            w.panel(s, .2, 1.7, 1.8, "e6dfcd", .73)
            w.panel(s, .35, 1.4, 1.5, glass("39534c"), .77)
        for i in range(5):
            s = 44+6*i
            w.box(s, 5.1, .35, .5, .3, BRONZE, .95)
            m.light(*w.xy(s, 1.5), 4.6, 4.5, "ffcf94")
    end = m.wall((-4.6, -105), (-4.6, -90))
    end.panel(7.5, SOUTH, 15, 25.1-SOUTH, CREAM, .05)


def pavilion(m):
    """Southwest entrance, a low glazed box turned to face the intersection."""
    ring = [(-79.3, -39.8), (-92, -52.6), (-87.4, -63), (-76.6, -60.2), (-74, -50)]
    m.prism(ring, FOOT, 11.2, "8c867d", TERRACE)
    west, front, south = m.walls(ring)[:3]
    n = west.length
    grid(m, west, 1.2, n-1.4, 4.1, 10.1, 8, 4, lamps=((1, 1), (2, 1), (5, 2), (6, 0)))
    grid(m, south, 1.2, south.length-1, 4.5, 10, 5, 4, lamps=((1, 1), (3, 2)))
    for w, s, count in ((west, n*.62, 4), (south, south.length*.52, 3)):
        # Recessed doors read as a dark portal with lit vestibules.
        w.panel(s, -1.1, count*2.35+.7, 4.5, "4c4843", .05)
        for i in range(count):
            q = s+(i-(count-1)/2)*2.35
            w.panel(q, -1, 1.9, 2.7, warm("a48c66") if i % 2 else DARK, .1)
            if m.detail:
                w.panel(q, -1, .1, 2.7, MULLION, .15)
        w.box(s, 3.45, count*2.35+1.6, 1.8, .4, BRONZE, .95)
        m.light(*w.xy(s, 2.2), 3, 7, "ffd29a")
    # Blank screen in a curved-looking surround. No advertising.
    k = front.length/2
    front.box(k, FOOT, 10.4, 1.1, 14.6, BRONZE, .55)
    front.panel(k, 3.4, 8.8, 6.6, display("49616b"), 1.14)
    front.panel(k, .4, 8.8, 2.3, DARK, 1.14)


def north_side(m):
    """Restrained estimate of the less documented Fifth Street elevation."""
    w = m.wall((38.4, 39.2), (-11, 39.2))
    n = w.length
    w.panel(n/2, .4, n-4, 16.4, BRICK, .05)
    w.panel(n/2, 17.6, n-4, .3, GOLD, .08)
    for i in range(5):
        s = 6.4+i*9.15
        grid(m, w, s-2.8, s+2.8, 4.8, 13.6, 3, 4, out=.09, lamps=((i % 3, 1),) if i % 2 else ())
        w.panel(s, -.4, 4.8, 3.1, DARK, .1)
    # Low canopy at the northwest doors beside the prow.
    m.box(-4.6, 48.2, 6.3, 11.2, 9.4, .7, BRONZE, top=GREY)
    for x in (-8.8, .2):
        for y in (44.4, 52):
            m.box(x, y, -1, .55, .55, 7.3, CREAM, top=False, bottom=False)
    m.light(-4.6, 48.2, 5, 9, "ffd29a")
    # Service openings around the northeast court.
    e = m.wall((77.2, 12), (77.2, 36.5))
    for s in (5, 11, 17):
        e.panel(s, -1, 4, 4.6, "656b6c", .06)
    f = m.wall((54.4, 35), (39, 35))
    f.panel(7.7, .4, 12.4, 19, BRICK, .05)
    east = m.wall((77.7, -18.5), (77.7, 11.5))
    east.panel(15, 9.4, 27, 11.6, BRICK, .05)
    for z in (13, 17):
        east.panel(15, z, 27, .3, GOLD, .08)


def south_entry(m):
    """Glazed Kellogg entrance wrapping the foot of the brick wall."""
    ring = [(-18.5, -98.2), (-18.5, -102.2), (-13, -106.6), (-7, -108.8), (33.4, -108.8),
            (33.4, -100), (-8, -100)]
    m.prism(ring, FOOT, ENTRY, "8c867d", TERRACE)
    walls = m.walls(ring)
    for w, nx in ((walls[1], 2), (walls[2], 2), (walls[3], 12)):
        n = w.length
        lamps = ((1, 0), (2, 1), (5, 0), (6, 0), (9, 1), (10, 2)) if nx > 2 else ((1, 1),)
        grid(m, w, .5, n-.5, 3.4, 10.2, nx, 3, lamps=lamps)
        for i in range(nx):
            w.panel((i+.5)*n/nx, -.8, n/nx-.7, 3.6, warm("a48c66") if i % 4 == 1 else DARK, .07)
    walls[3].box(20, 2.9, 34, 1.7, .4, BRONZE, .9)
    for s in (8, 24):
        m.light(*walls[3].xy(s, 2.5), 3, 7, "ffd29a")


def sign_frame(m):
    """The open rooftop sign, left as blank bars on its curved support."""
    pts = arc(OUTER-1.6, 153, 170, 8)
    for a, b in zip(pts, pts[1:]):
        w = m.wall(a, b)
        w.box(w.length/2, 22.7, w.length, .3, 2.1, metal("8e3b37"))
        if m.detail:
            for s in (.5, w.length-.5):
                m.beam(w.pt(s, BOW), w.pt(s, 22.7), .07, BRONZE, 4)
                m.beam(w.pt(s, BOW, -1.4), w.pt(s, 24.3, -.15), .06, BRONZE, 4)


def build(m):
    tiers(m)
    bow(m)
    corners(m)
    roof(m)
    brick_wall(m)
    pavilion(m)
    north_side(m)
    south_entry(m)
    sign_frame(m)
