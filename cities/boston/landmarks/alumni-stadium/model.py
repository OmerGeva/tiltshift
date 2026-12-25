"""Alumni Stadium. A sunken-looking bench bowl with four raised decks.

Local +Y runs along the gridiron towards the curved north building. Heights
are metres above the ground at the centre of the field.
"""
from math import cos, sin, pi, hypot
from art import along, brick, display, glass, lit, metal, turf, warm, washed, window

TILT = 2.02
_c, _s = cos(TILT*pi/180), sin(TILT*pi/180)


def local(ring):
    """Masks are easiest to check in plain east, north survey metres."""
    return [(x*_c+y*_s, y*_c-x*_s) for x, y in ring]


# Each ring encloses the anchors of survey parts redrawn below. The garage,
# its ramp, Conte Forum and the wings beside it keep their survey meshes.
BOWL_MASK = [(-46.5, -67), (22, -84.5), (55.6, -67.4), (37.5, -40), (45, 65),
             (53, 80.5), (12, 111), (-4, 111), (-14, 87), (-48.6, 79), (-36, 50), (-36, -50)]
PLACE = dict(name="Alumni Stadium", group="sport", at=[-71.16650, 42.33511], angle=TILT,
             view=[4, 6, 7, 17.05, 50, -62], detail=112,
             replace=[local(BOWL_MASK), local([(-8, -91), (-4, -91), (-4, -86), (-8, -86)]),
                      local([(64, -18), (78, -18), (78, 27), (64, 27)]),
                      local([(-72, -4), (-69, -4), (-69, 1), (-72, 1)])],
             buildingCut=[[(-67, -41.65), (-48, -41.65), (-48, 43.65), (-67, 43.65)]],
             cut=[[(-29, -70), (37, -70), (44, -60), (44, 62), (38, 70), (-29, 70), (-37, 62), (-37, -62)]],
             clear=[[(-51, -66), (-37, -82), (46, -82), (57, -55), (57, 69), (45, 88),
                     (43, 106), (5, 115), (-34, 106), (-37, 86), (-51, 71)]])

BENCH = "d3d6d5"
RISER = "8f9696"
PLAIN = "bcc1c1"          # the two above, seen from far away
CONCRETE = "bdb7aa"
DECKING = "a39e94"
SHADE = "5b5d60"
NAVY = "2d3446"
MAROON = "7c2434"
STEEL = metal("aab3b7")
RAIL = metal("c9ced0")
STONE = "ddd5c5"
TAN = brick("d0b08c")
RED = brick("a37d6a")
PRECAST = "e2d9c3"
PANE = glass("41617a")
SUITE = glass("50707f")
ROOM = window("6f7f86")      # occupied, with the same grey pane by day
F0 = -.2                   # playing surface, measured

# Bowl corners: front x, y, back x, y, back height. Anticlockwise from SW.
FRONT = .95
RINGS = [((-25.5, -63.4), (-36.7, -83), 7.3), ((33.5, -63.4), (46.6, -83), 7.3),
         ((37, -60), (46.8, -62.9), 4.2), ((37, -54), (57.4, -54), 7.4),
         ((37, 57), (57.4, 57), 7.4), ((37.6, 60.6), (57.4, 69.5), 7.4),
         ((34.4, 64), (45.1, 84), 7.4), ((-25, 63.8), (-36.7, 84), 7.4),
         ((-30.4, 60.5), (-51, 71), 7.5), ((-30.4, -58.5), (-51, -67.5), 7.4)]


def rake(m, a, b, c, d, z, tc, td, rows, start=0.):
    """Benches from the front edge a-b back to c-d, with stepped treads."""
    def pt(u, v, h=0):
        p, q = along(a, c, v), along(b, d, v)
        zp, zq = z+(tc-z)*v, z+(td-z)*v
        return (*along(p, q, u), zp+(zq-zp)*u+h)
    if not m.detail:
        m.quad(pt(0, start), pt(1, start), pt(1, 1), pt(0, 1), PLAIN)
        return pt
    n = round(rows*(1-start))
    for i in range(n):
        v, w = start+(1-start)*i/n, start+(1-start)*(i+1)/n
        p, q, r, s = pt(0, v), pt(1, v), pt(1, w), pt(0, w)
        hi = [(s[0], s[1], s[2]), (r[0], r[1], r[2])]
        lo = [(p[0], p[1], s[2]), (q[0], q[1], r[2])]
        m.quad(p, q, lo[1], lo[0], RISER)
        m.quad(lo[0], lo[1], hi[1], hi[0], BENCH)
    return pt


def aisles(m, pt, length, count, rise, paint="8b8f90"):
    for i in range(1, count):
        u, e = i/count, .55/length
        m.quad(pt(u-e, .01, rise), pt(u+e, .01, rise), pt(u+e, .99, rise), pt(u-e, .99, rise), paint)


def tunnel(m, pt, u, v0, v1, length, rise, wide=2.9):
    """A dark stair opening framed by a pale guard rail."""
    e = wide/2/length
    m.quad(pt(u-e, v0, rise), pt(u+e, v0, rise), pt(u+e, v1, rise), pt(u-e, v1, rise), "3b3f43")
    if m.detail:
        k = [(u-e, v0), (u-e, v1), (u+e, v1), (u+e, v0)]
        for h in (.55, 1.05):
            for p, q in zip(k, k[1:]):
                m.beam(pt(*p, rise+h), pt(*q, rise+h), .045, RAIL, 3)
        for p in k:
            m.beam(pt(*p, rise), pt(*p, rise+1.05), .05, RAIL, 3)


def field(m):
    m.cap([(-25.7, -63.6), (33.7, -63.6), (37.2, -60.1), (37.2, 60.6), (34.4, 64.2),
           (-25.2, 64), (-30.6, 60.6), (-30.6, -58.6)], F0-.08, "85898b")
    m.cap([(-24, -60.3), (31, -60.3), (34.2, -57), (34.2, 58), (31, 61.2), (-24, 61.2),
           (-27.6, 57.6), (-27.6, -56.7)], F0, turf("4f8f4c"))
    x0, x1, y0, y1 = -20.88, 27.88, -54.36, 55.36
    chalk = washed("f7f6ee")
    def mark(a, b, c, d, z=.06, tint=chalk):
        m.quad((a, b, F0+z), (c, b, F0+z), (c, d, F0+z), (a, d, F0+z), tint)
    for a, b, c, d in ((x0-1.8, y0-1.8, x1+1.8, y0), (x0-1.8, y1, x1+1.8, y1+1.8),
                       (x0-1.8, y0, x0, y1), (x1, y0, x1+1.8, y1)):
        mark(a, b, c, d)
    mark(x0, y0, x1, y0+9.144, tint="84283a")
    mark(x0, y1-9.144, x1, y1, tint="84283a")
    if m.detail:
        for i in range(1, 20, 2):         # subtle ten-yard mowing bands
            mark(x0, y0+9.144+(i-1)*4.572, x1, y0+9.144+i*4.572, .03, turf("5a9b55"))
    for i in range(21):
        if m.detail or not i % 2:
            y = y0+9.144+i*4.572
            mark(x0, y-.09, x1, y+.09)
    if not m.detail:
        return
    for i in range(1, 100):
        if i % 5:
            y = y0+9.144+i*.9144
            for x in (x0+18.29, x1-18.29):
                mark(x-.31, y-.06, x+.31, y+.06)
    gold = metal("ecd34c")
    for y, s in ((y0, -1), (y1, 1)):
        m.beam((3.5, y+2*s, F0), (3.5, y+2*s, 2.4), .2, gold, 5)
        m.beam((3.5, y+2*s, 2.4), (3.5, y, 2.85), .16, gold, 4)
        m.beam((.68, y, 2.85), (6.32, y, 2.85), .13, gold, 4)
        for x in (.68, 6.32):
            m.beam((x, y, 2.85), (x, y, 10.5), .11, gold, 4)
        for x in (-5.5, 12.5):            # ball-net masts
            m.beam((x, y+4.5*s, F0), (x, y+4.5*s, 14), .12, "30353a", 4)
    for x, s in ((-24.7, 1), (31.4, -1)):  # team benches
        m.box(x, .5, F0+.1, .5, 30, .45, "b9bdbd", bottom=False)
        m.box(x-.3*s, .5, F0+.55, .08, 30, .45, "b9bdbd", bottom=False)


def bowl(m):
    # (section, tunnel positions along it). The tenth section closes the ring.
    ways = {0: (.13, .5, .87), 3: (.05, .24, .42, .57, .76, .95), 6: (.13, .5, .87),
            8: (.07, .25, .43, .57, .75, .93)}
    n = len(RINGS)
    for i in range(n):
        (a, c, tc), (b, d, td) = RINGS[i], RINGS[(i+1) % n]
        wide = hypot(a[0]-b[0], a[1]-b[1])
        slot = i == 5
        pt = rake(m, a, b, c, d, FRONT, tc, td, 26, .5 if slot else 0.)
        if slot:
            # A field-level ramp enters through the northeast corner.
            p, q, r, s = pt(0, 0), pt(1, 0), pt(1, .5), pt(0, .5)
            g = F0-.05
            m.quad((*p[:2], g), (*q[:2], g), (*r[:2], g), (*s[:2], g), "8d8c88")
            m.quad((*s[:2], g), (*r[:2], g), r, s, "33373b")
            m.quad((*p[:2], g), (*s[:2], g), s, p, CONCRETE)
            m.quad((*r[:2], g), (*q[:2], g), q, r, CONCRETE)
        else:
            m.quad((*b, F0-.6), (*a, F0-.6), (*a, FRONT), (*b, FRONT), "a58a6c")
            if wide > 40:
                rise = .33 if m.detail else .05
                if m.detail:
                    aisles(m, pt, wide, round(wide/9), rise-.05)
                for u in ways.get(i, ()):
                    tunnel(m, pt, u, .035, .2, wide, rise)
            if m.detail:
                m.beam((*a, FRONT+1), (*b, FRONT+1), .05, RAIL, 4)
                m.beam((*a, FRONT+.5), (*b, FRONT+.5), .035, RAIL, 3)
                for k in range(max(1, round(wide/4))):
                    p = along(a, b, k/max(1, round(wide/4)))
                    m.beam((*p, FRONT), (*p, FRONT+1), .05, RAIL, 3)
        # Outside face, down to the sloping street.
        m.quad((*c, -1), (*d, -1), (*d, td), (*c, tc), CONCRETE)


def deck(m, a, b, c, d, z, t, rows, ways, bays, thick=1.):
    """An upper stand on raking beams. a-b is its front edge."""
    wide = hypot(a[0]-b[0], a[1]-b[1])
    pt = rake(m, a, b, c, d, z, t, t, rows)
    rise = .4 if m.detail else .06
    if m.detail:
        aisles(m, pt, wide, bays, rise-.06)
    for u in ways:
        tunnel(m, pt, u, .36, .52, wide, rise)
    low = [(*a, z-thick), (*b, z-thick), (*d, t-thick), (*c, t-thick)]
    top = [(*a, z+.9), (*b, z+.9), (*d, t+1), (*c, t+1)]
    m.quad(*low[::-1], SHADE)
    for i, j, paint in ((1, 2, PRECAST), (3, 0, PRECAST), (2, 3, STEEL)):
        m.quad(low[i], low[j], top[j], top[i], paint)
        m.quad(top[i], top[j], low[j], low[i], paint)
    return pt


def fascia(m, a, b, z, out=.35, high=2.1):
    """Dark band with a slim ribbon board, no lettering."""
    w = m.wall(a, b)
    w.box(w.length/2, z, w.length+.4, .7, high, NAVY, out)
    w.panel(w.length/2, z+.65, w.length-1, .62, display("6d3140"), out+.4)


def board(m, x, y, z, w, h, facing):
    """Video board with an abstract field picture."""
    wall = m.wall((x-w/2*facing, y), (x+w/2*facing, y))
    wall.box(w/2, z, w, .9, h, "23272e", .2)
    wall.panel(w/2, z+.45, w-1, h-.9, display("35566f"), .7)
    if m.detail:
        wall.panel(w*.36, z+.9, w*.5, h-1.8, display("4f8d62"), .74)
        wall.panel(w*.8, z+.9, w*.23, h-1.8, display("8a3347"), .74)


def suites(m, a, b, z, h, bays, busy, base="7a5647"):
    """Glazed rooms below a deck. Only some of them are occupied at night."""
    w = m.wall(a, b)
    w.panel(w.length/2, z, w.length, h, SUITE, .05)
    w.panel(w.length/2, z, w.length, .8, base, .1)
    pitch = w.length/bays
    for i in range(bays):
        if i % busy[0] in busy[1:]:
            w.panel((i+.5)*pitch, z+1.05, pitch-.7, h-1.6, ROOM, .09)
        if m.detail:
            w.panel(i*pitch+.12, z+.8, .22, h-.8, "ccc6b8", .13)


def flood(m, x, y, z, top, yaw):
    """Short pole behind an end deck with a pair of lamps."""
    m.beam((x, y, z), (x, y, top), .13, STEEL, 4)
    m.box(x, y, top-.2, 1.9, .5, .75, lit("fff3d2"), yaw)


def ends(m):
    # South deck, open beneath to the drive behind it.
    a, b, c, d = (-36.6, -79.2), (45.4, -79.2), (45.4, -94), (-36.6, -94)
    # Reverse the edge so that every deck faces its own field side.
    deck(m, b, a, c, d, 14.4, 22.2, 19, [.157, .39, .6, .855], 9)
    m.box(4.4, -85.2, -1, 82, 4.5, 14.4, "b59a7c", top=False, bottom=False)
    suites(m, (45.4, -82.9), (-36.6, -82.9), 7.3, 5.6, 14, (7, 1, 4))
    fascia(m, b, a, 13.1)
    # North deck rests on the athletics building.
    a, b, c, d = (-36.6, 80.8), (45.3, 80.8), (45.3, 95.4), (-36.6, 95.4)
    deck(m, a, b, d, c, 14.4, 22.5, 19, [.155, .395, .6, .845], 9)
    suites(m, (-36.6, 84), (45.3, 84), 7.3, 5.6, 14, (6, 2, 5))
    fascia(m, a, b, 13.1)
    board(m, 4.4, -78.6, 10.7, 15, 6.4, -1)
    board(m, 4.4, 80.2, 10.7, 15, 6.4, 1)
    for x in (-24, -6, 14, 32):
        flood(m, x+1, 95.7, 21, 30, 0)
        flood(m, x+1, -94.3, 21, 30, 0)
    if m.detail:
        for x in (-35, -15, 4.4, 23, 43):
            m.beam((x, 95.6, 21), (x, 95.6, 29.5), .07, RAIL, 3, .04)
            m.beam((x, -94.2, 21), (x, -94.2, 29.5), .07, RAIL, 3, .04)
    # Street side of the south deck: piers, raking beams and a brick base.
    for i in range(10):
        x = -35.6+i*8.9
        m.box(x, -93, .2, .9, 1, 20.6, PRECAST, top=False, bottom=False)
        if m.detail:
            m.beam((x, -87.5, 8), (x, -93, 13.5), .28, CONCRETE, 4)
    w = m.wall((-36.6, -87.5), (45.4, -87.5))
    w.box(w.length/2, 6.7, w.length, .7, .7, PRECAST, .1)
    if m.detail:
        for i in range(9):
            u = 5.5+i*8.9
            w.panel(u, .8, 5.9, 5, glass("3d4a52") if i % 3 else ROOM, .06)
            w.panel(u, 5.8, 6.7, .4, PRECAST, .1)
            w.panel(u, 9, 5.4, 2.6, ROOM if i in (2, 7) else PANE, .06)


def east(m):
    # Survey leaves a hole in the garage roof below this stand.
    m.box(71.2, 2, -1, 23.7, 110.1, 10.25, "a9a499", top=DECKING, bottom=False)
    a, b, c, d = (59.3, -53), (59.3, 57), (83, 57), (83, -53)
    deck(m, b, a, c, d, 12.8, 23.8, 30, [.12, .27, .415, .565, .735, .89], 7)
    m.box(65.7, 2, 9.2, 8, 108, 5, "a4988a", top=False, bottom=False)
    suites(m, (61.5, 56), (61.5, -52), 7.4, 4.5, 18, (9, 2, 6, 7), MAROON)
    fascia(m, b, a, 11.6)
    # The long lamp bank stands clear of the back row.
    m.box(83, 2, 27.4, .9, 110, .35, STEEL)
    m.box(83, 2, 30.4, .7, 110, .3, STEEL)
    for i in range(12):
        y = -52+i*9.8
        for x in (82, 84):
            m.beam((x, y, 9.2 if x == 84 else 23), (83, y, 30.5), .15, STEEL, 4)
        if m.detail:
            m.box(82.2, y, 9.2, .7, .9, 13.6, CONCRETE, top=False, bottom=False)
            m.beam((70, y, 9.2), (78.5, y, 20.4), .3, CONCRETE, 4)
    w = m.wall((82.7, 56), (82.7, -52))
    lamps(m, w, 28.3, 36, .3, 1.7)


def lamps(m, w, z, n, out, h):
    """Discrete floodlight heads. Merged into short groups far away."""
    group = 1 if m.detail else 4
    step = w.length/n
    for i in range(0, n, group):
        w.panel((i+group/2)*step, z, (group-.42)*step, h, lit("fff2d0"), out)


def west(m):
    # The bowl continues beneath this stand; Conte Forum begins behind it.
    m.box(-60.5, 1, -1, 13, 84.8, 14.2, TAN, top=False, bottom=False)
    a, b, c, d = (-49.5, -41.4), (-49.5, 43.4), (-67.1, 43.4), (-67.1, -41.4)
    deck(m, a, b, d, c, 13, 21.2, 22, [.095, .32, .515, .675, .885], 7)
    # Solid closing walls under the ends of the deck.
    for y, h in ((-41.55, 14.7), (43.6, 17.8)):
        x = -49.5-(h-13)*17.6/8.2         # where the seats rise past the wing
        ring = [(-51.7, y, 7), (-67, y, 7), (-67, y, 20.6), (x, y, h), (-51.7, y, h)]
        for i in (1, 2, 3):
            m.tri(ring[0], ring[i], ring[i+1], PRECAST)
            m.tri(ring[0], ring[i+1], ring[i], PRECAST)
    suites(m, (-53.95, -41.4), (-53.95, 43.4), 7.4, 4.5, 16, (8, 1, 5), "a6705a")
    fascia(m, a, b, 11.8)
    # Press box: two window bands between solid end towers.
    m.box(-70.75, 1, 14, 7.5, 85.5, 17.7, PRECAST, bottom=False, top="4b5055")
    w = m.wall((-67, -41.5), (-67, 43.5))
    w.box(42.5, 21.4, 68, .3, 1.5, "6d6358", .1)
    for y in (-39.55, 41.55):
        m.box(-70.75, y, 31.7, 7.5, 4.4, 2.9, PRECAST, bottom=False)
    for z, h, busy in ((23.2, 2.3, (1, 6, 7, 11)), (27, 2.7, (3, 4, 8, 13, 14))):
        w.panel(42.5, z, 68, h, SUITE, .1)
        for i in range(17):
            if i in busy:
                w.panel(10.5+i*4, z+.2, 3.5, h-.4, ROOM, .15)
            if m.detail:
                w.panel(8.5+i*4, z, .16, h, "d9d4c6", .19)
        w.box(42.5, z+h, 69, .9, .45, PRECAST, .4)
    lamps(m, m.wall((-67, -36), (-67, 38)), 32, 28, .5, 1.1)
    m.box(-67, 1, 31.8, .5, 74, .2, "3b4045")
    if m.detail:
        for y in (-25, -8, 9, 26):
            m.beam((-68, y, 31.7), (-68, y, 34.6), .07, STEEL, 3)
        for x, y, u, v, h in ((-71, -20, 2.6, 2, 1.2), (-71.4, 6, 3, 2.2, 1.4), (-71, 24, 2, 3, 1)):
            m.box(x, y, 31.7, u, v, h, "a7adae", bottom=False)
    # Brick fronts of the two wings where they meet the top of the bowl.
    for y0, y1, h in ((43.6, 72.4, 17.9), (-68.4, -41.6, 16.1)):
        front = m.wall((-51.75, y0), (-51.75, y1))
        n = front.length
        front.box(n/2, 7, n, .5, h-7, TAN, .1)
        front.box(n/2, h, n, .8, .35, PRECAST, .1)
        bays = round(n/5.6)
        for i in range(bays):
            on = (i+int(h)) % 4 == 0
            front.panel(n*(i+.5)/bays, 9.6, 4.3, 2.4, ROOM if on else PANE, .4)
        front.panel(n/2, 7.4, n-.4, 1.4, RED, .38)


def screens(m):
    """Brick and precast walls close the corners beside the end decks."""
    # The southwest facing covers a survey parapet that sits on higher ground.
    for a, b, base, top in (((-36.5, 86.3), (-51.9, 71.3), -1, 14.2),
                            ((62.1, 70.6), (45.2, 86.9), -1, 14.2),
                            ((-53.2, -69.3), (-36.6, -85.6), 0, 16)):
        w = m.wall(a, b)
        n = w.length
        m.prism([w.xy(0, -.35), w.xy(n, -.35), w.xy(n, .45), w.xy(0, .45)], base, top, TAN, cap=PRECAST)
        for z, h in ((6.7, .6), (top, .6)):
            w.box(n/2, z, n+.2, 1.1, h, PRECAST, .05)
        bays = round(n/5.4)
        for i in range(bays):
            u = n*(i+.5)/bays
            for side in ((w, u), (m.wall(b, a), n-u)):
                shift = .5 if side[0] is w else .4
                side[0].panel(side[1], 8.6, 3.2, 4, glass("55646c"), shift)
            w.panel(u, .9, 3.4, 4.6, "4a4240", .5)
            if m.detail:
                w.box(n*i/bays+.4, 0, .75, .4, top, PRECAST, .6)
    # The brick curve above the garage ramp.
    outer = [(63.8, -56.2), (58.8, -57), (56.5, -58.1), (52.4, -61.2), (49.6, -65.4), (48.8, -67.8),
             (48.6, -81.1), (45.4, -84.4)]
    inner = [(45.4, -86.3), (49.8, -81.4), (49.7, -70), (51.1, -65.2), (55.9, -59.7), (58.7, -58.5), (63.7, -57.6)]
    m.prism((outer+inner), -1, 14.2, TAN, cap=PRECAST)
    if m.detail:
        m.edge(outer+inner, 14.3, .22, PRECAST, 4)


# Street front of the athletics building, west to east, from survey corners.
CURVE = [(-36.6, 96.3), (-35, 96.3), (-34.8, 104.9), (-33.4, 106.6), (-28.8, 106.6), (-21, 109.6),
         (-16.1, 110.9), (-4.4, 113), (1.5, 113.5), (7.6, 113.5), (11.9, 113.5), (24.8, 111),
         (36.7, 106.6), (43.6, 106.3), (43.5, 100.7), (46.1, 100.5), (45.9, 95.9)]


def yawkey(m):
    # The part below the seats stops short of the raking underside.
    m.prism([(-36.6, 84), (45.3, 84), (45.3, 95.9), (-36.6, 95.9)], -1, 14.2, RED, cap=False)
    back = CURVE[::-1]
    m.prism(back, -1, 18, RED, cap="a9acab")
    for a, b in zip(back, back[1:]):
        w = m.wall(a, b)
        w.box(w.length/2, 17.9, w.length+.15, .9, 2.6, STONE, -.2)
    # Metal wall closing the gap between the roof and the last row.
    m.box(4.35, 95.7, 18, 81.8, .4, 4.3, "b7bbba", bottom=False)
    # Set-back plant screens and roof units.
    m.box(19.3, 101.5, 18, 24, 7.4, 4.4, "c3c5c2", bottom=False)
    m.box(-15.5, 100.3, 18, 22, 3.6, 4, "cfd0cb", bottom=False)
    m.box(1.6, 99.4, 18, 4.8, 2.8, 7, "b9b6ad", bottom=False)
    if m.detail:
        for x, y, u, v in ((-23, 105, 5, 2), (-11, 106.5, 4, 2.4), (13, 108.8, 4, 2), (27, 107.4, 3, 1.8)):
            m.box(x, y, 18, u, v, 1.6, "9ba1a1", bottom=False)
    # Entrance drum.
    m.column(4.55, 112.6, 4.1, 3, 13.4, glass("4c7088"), 20 if m.detail else 10, cap=False)
    for z, r, h in ((3.5, 3.25, .65), (17.4, 3.2, 2.7)):
        m.column(4.55, 112.6, z, r, h, STONE, 20 if m.detail else 10)
    m.box(4.55, 113.4, .2, 4.6, 1.2, 3.1, warm("dca566"), bottom=False)
    if m.detail:
        for z in (6, 8, 10, 12, 14, 15.9):
            m.column(4.55, 112.6, z, 3.05, .13, "3a4a56", 20, cap=False)
        m.light(4.55, 117, 3.2, 8, "ffc582")
    # Window columns between brick piers follow the curve.
    faces = [(36.7, 106.6, 24.8, 111, 3), (24.8, 111, 11.9, 113.5, 3), (-4.4, 113, -16.1, 110.9, 3),
             (-16.1, 110.9, -21, 109.6, 1), (-21, 109.6, -28.8, 106.6, 2),
             (43.6, 106.3, 36.7, 106.6, 1), (-28.8, 106.6, -33.4, 106.6, 1)]
    for f, (ax, ay, bx, by, n) in enumerate(faces):
        w = m.wall((ax, ay), (bx, by))
        for i in range(n):
            u = w.length*(i+.5)/n
            wide = w.length/n-1.5
            for k, (z, h) in enumerate(((1, 2.5), (5.5, 6.2), (13.4, 3.6))):
                on = (f*5+i*3+k*4) % 7 in (0, 3)
                w.panel(u, z, wide, h, PANE, .06)
                if on:
                    w.panel(u-wide/4, z+.2, wide/2-.25, min(h, 2.9)-.4, ROOM, .1)
                if m.detail:
                    for s in (-.5, 0, .5):
                        w.panel(u+s*wide*.96, z, .12, h, "34434e", .13)
                    for j in range(1, round(h/1.2)):
                        w.panel(u, z+j*1.2, wide, .09, "34434e", .13)
                    w.box(u, z-.4, wide+.5, .3, .4, STONE, .1)
                    if k:
                        w.box(u, z+h, wide+.5, .3, .35, STONE, .1)
    # Paired limestone buttresses rise through the parapet.
    for x, y in ((-28.9, 106.8), (-23.8, 108.7), (-5.2, 113.1), (-.3, 113.7), (9.4, 113.8), (14.2, 113.3), (32, 108.6), (36.8, 106.9)):
        a = -.19*(x-4.4)/15
        m.box(x, y, -1, 1.5, 1.4, 14, RED, a, bottom=False, top=False)
        m.box(x, y, 13, 1.5, 1.4, 8.7, STONE, a, bottom=False)
        m.box(x, y-.4, 21.7, .9, .9, 1.1, STONE, a, bottom=False)
    # Returns beside the plaza, east and west.
    for a, b in (((45.35, 84.6), (45.35, 95.4)), ((-36.65, 95.4), (-36.65, 84.6))):
        w = m.wall(a, b)
        for i in range(2):
            u = w.length*(i+.5)/2
            w.panel(u, 5.4, 3.4, 6, PANE, .08)
            w.panel(u, .9, 3.4, 2.6, PANE, .08)
            if m.detail:
                w.box(u, 11.4, 4, .3, .4, STONE, .1)


def build(m):
    field(m)
    bowl(m)
    ends(m)
    east(m)
    west(m)
    screens(m)
    yawkey(m)
    for x, y in ((-12, -30), (19, -30), (-12, 31), (19, 31)):
        m.light(x, y, 12, 36, "bdb8a2")
