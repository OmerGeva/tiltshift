from math import cos, sin, pi, sqrt

from art import ashlar, brick, glass, metal, shingle, window

# Metres from the dome axis. +Y is the rear, the portico faces -Y.
PLACE = dict(name="Dallas Hall", at=[-96.784891, 32.845263], angle=-1.8,
             group="landmark", view=[0, -3, 10, 18.9, 58, 24],
             anchor=[0, 0, 29], replace=[])

RED = brick("956250")
STONE = ashlar("ddd3c0")
TRIM = "e8dfcf"
WHITE = "f0ebdf"
SLATE = shingle("7d8b95")
COPPER = metal("86a99b")
DARK = glass("34434d")
ROOM = window("86765c")
LEAD = "b9b8ae"

WEST, EAST = -36.6, 35.6      # wing end walls
HALF = 9.9                    # wing half depth
EAVE, RIDGE = 14.8, 17.7


def chamfered(half, c):
    """Counterclockwise square with cut corners, starting on the south side."""
    return [(-c, -half), (c, -half), (half, -c), (half, c),
            (c, half), (-c, half), (-half, c), (-half, -c)]


def opening(m, w, s, z, width, height, on, arched=False, stone=True):
    """One sash. The occupied rooms match in the near and far models."""
    paint = ROOM if on else DARK
    if arched:
        w.arch(s, z-.12, width+.34, height+.29, WHITE, .05, 8 if m.detail else 4)
        w.arch(s, z, width, height, paint, .11, 8 if m.detail else 4)
    else:
        w.panel(s, z-.12, width+.34, height+.24, WHITE, .05)
        w.panel(s, z, width, height, paint, .11)
    if not m.detail:
        return
    w.panel(s, z, .07, height, WHITE, .15)
    w.panel(s, z+height*.5-.05, width, .1, WHITE, .16)
    w.box(s, z-.3, width+.55, .3, .18, TRIM, .12)
    if stone:
        if not arched:
            w.box(s, z+height+.12, width+.7, .2, .28, TRIM, .08)
        w.box(s, z+height+.12, .34, .3, .52, TRIM, .12)


def occupied(bay, floor, face):
    return (bay*7+floor*5+face*11+bay*floor*3) % 9 in (1, 5)


def facade(m, a, b, n, face, margin=1.1, basement=True):
    w = m.wall(a, b)
    for i in range(n):
        s = margin+(w.length-2*margin)*(i+.5)/n
        if basement:
            opening(m, w, s, 1.0, 1.15, 1.15, occupied(i, 0, face), stone=False)
        opening(m, w, s, 3.95, 1.3, 2.65, occupied(i, 1, face), True)
        opening(m, w, s, 7.65, 1.25, 2.1, occupied(i, 2, face))
        opening(m, w, s, 11.0, 1.25, 1.95, occupied(i, 3, face))
    return w


def band(m, a, b, z, h, out, paint=TRIM):
    w = m.wall(a, b)
    w.box(w.length/2, z, w.length, out, h, paint, out/2)


def rail(m, a, b, z):
    """Stone balustrade: solid far away, separate balusters nearby."""
    w = m.wall(a, b)
    s = w.length/2
    if not m.detail:
        w.box(s, z, w.length, .3, 1.15, TRIM, -.3)
        return
    w.box(s, z, w.length, .42, .2, TRIM, -.3)
    w.box(s, z+.95, w.length, .42, .2, TRIM, -.3)
    n = max(3, int(w.length/.62))
    for i in range(n):
        w.box(w.length*(i+.5)/n, z+.2, .22, .22, .75, TRIM, -.3)
    for s in (.25, w.length-.25):
        w.box(s, z, .5, .5, 1.25, TRIM, -.3)


def column(m, x, y, z, top, r):
    """Tapered shaft with a simplified two-tier Corinthian capital."""
    n = 14 if m.detail else 8
    if m.detail:
        m.box(x, y, z, r*2.7, r*2.7, .24, TRIM, bottom=False)
        m.column(x, y, z+.24, r*1.22, .28, TRIM, n)
    m.column(x, y, z+(.5 if m.detail else 0), r, top-z-1.7*r-(.5 if m.detail else 0),
             STONE, n, r*.86, cap=False)
    base = top-1.7*r
    if m.detail:
        m.column(x, y, base, r*.92, r*.75, TRIM, n, r*1.18)
        m.column(x, y, base+r*.75, r*.95, r*.7, TRIM, n, r*1.36, cap=False)
    else:
        m.column(x, y, base, r*.88, r*1.45, TRIM, n, r*1.3, cap=False)
    m.box(x, y, top-r*.25, r*2.7, r*2.7, r*.25, TRIM, top=False)


def gable(m, x0, x1, half, eave, ridge, paint, along_x=True, y0=0, over=.55):
    """Two roof slopes. The ends are closed separately."""
    def p(u, v, z):
        return (u, v, z) if along_x else (v, u, z)
    h = half+over
    if along_x:
        m.quad(p(x0, -h, eave), p(x1, -h, eave), p(x1, 0, ridge), p(x0, 0, ridge), paint)
        m.quad(p(x1, h, eave), p(x0, h, eave), p(x0, 0, ridge), p(x1, 0, ridge), paint)
    else:
        m.quad(p(x1, -h, eave), p(x0, -h, eave), p(x0, 0, ridge), p(x1, 0, ridge), paint)
        m.quad(p(x0, h, eave), p(x1, h, eave), p(x1, 0, ridge), p(x0, 0, ridge), paint)


def wing(m, x0, x1, side):
    ring = [(x0, -HALF), (x1, -HALF), (x1, HALF), (x0, HALF)]
    m.prism(ring, -.7, 3.05, STONE, cap=False)
    m.prism(ring, 3.05, EAVE-.75, RED, cap=False)
    west = side < 0
    south = ((WEST, -HALF), (-14.3, -HALF)) if west else ((14.3, -HALF), (EAST, -HALF))
    north = ((-14.3, HALF), (WEST, HALF)) if west else ((EAST, HALF), (14.3, HALF))
    end = ((WEST, HALF), (WEST, -HALF)) if west else ((EAST, -HALF), (EAST, HALF))
    for k, (a, b) in enumerate((south, north)):
        facade(m, a, b, 6, k+(2 if west else 0))
    for a, b in (south, north, end):
        band(m, a, b, 2.95, .3, .22)
        band(m, a, b, 10.35, .26, .16)
        band(m, a, b, EAVE-.8, .42, .3)
        band(m, a, b, EAVE-.38, .38, .6)
    # Low end gable with a stone coping under the slate line.
    x = WEST if west else EAST
    d = -.05 if west else .05
    a, b, c = (x+d, -HALF, EAVE), (x+d, HALF, EAVE), (x+d, 0, RIDGE-.2)
    if west:
        m.tri(b, a, c, RED)
    else:
        m.tri(a, b, c, RED)
    edge = x+side*.3
    for y in (-HALF-.5, HALF+.5):
        m.beam((edge, y, EAVE-.02), (edge, 0, RIDGE-.08), .2, TRIM, 4)
    gable(m, min(x0, edge), max(x1, edge), HALF, EAVE, RIDGE, SLATE)
    # Outer bays stay clear of the bowed porch.
    w = m.wall(*end)
    for i, s in enumerate((1.7, 6.9, 9.9, 12.9, 18.1)):
        side_bay = i in (0, 4)
        if side_bay:
            opening(m, w, s, 1.0, 1.1, 1.15, False, stone=False)
        opening(m, w, s, 3.95, 1.3, 2.65, occupied(i, 1, 7+side), True)
        opening(m, w, s, 7.65, 1.25, 2.1, occupied(i, 2, 7+side))
        opening(m, w, s, 12.4 if not side_bay else 11.0, 1.15, 1.1 if not side_bay else 1.95,
                occupied(i, 3, 7+side))
    porch(m, x, side)


def porch(m, x, side):
    """Bowed end portico on a raised stone terrace."""
    n = 14 if m.detail else 8

    def bow(rx, ry):
        ring = [(x+side*rx*cos(-pi/2+pi*i/n), ry*sin(-pi/2+pi*i/n)) for i in range(n+1)]
        return ring if side > 0 else ring[::-1]
    m.prism(bow(4.1, 6.3), -.7, 3.05, STONE)
    m.prism(bow(3.9, 6.1), 9.9, 11.0, STONE, bottom=True, cap=False)
    m.prism(bow(4.3, 6.5), 11.0, 11.35, TRIM, bottom=True)
    # A parapet surrounds the lower deck, as in the lidar returns.
    outer, inner = bow(3.9, 6.1), bow(3.5, 5.7)
    m.cap(inner, 11.4, LEAD)
    for (a, b), (c, d) in zip(zip(outer, outer[1:]), zip(inner, inner[1:])):
        m.quad((*a, 11.35), (*b, 11.35), (*b, 12.3), (*a, 12.3), TRIM)
        m.quad((*d, 11.4), (*c, 11.4), (*c, 12.3), (*d, 12.3), TRIM)
        m.quad((*a, 12.3), (*b, 12.3), (*d, 12.3), (*c, 12.3), TRIM)
    for i in range(6):
        t = -pi/2+pi*(i+.5)/6
        column(m, x+side*3.35*cos(t), 5.5*sin(t), 3.05, 9.9, .43)


def centre(m):
    # Main chamfered block. Its deck sits above the wing eaves.
    ring = chamfered(14.3, 8.3)
    m.prism(ring, -.7, 3.05, STONE, cap=False)
    m.prism(ring, 3.05, 13.9, RED, cap=False)
    m.prism(chamfered(14.45, 8.36), 13.9, 15.7, STONE, cap=False)
    m.prism(chamfered(15.0, 8.6), 15.7, 16.45, TRIM, LEAD, bottom=True)
    for i, (a, b) in enumerate(zip(ring, ring[1:]+ring[:1])):
        if i % 2:
            facade(m, a, b, 1, 9+i)
            band(m, a, b, 2.95, .3, .22)
            band(m, a, b, 10.35, .26, .16)
    deck = chamfered(14.7, 8.5)
    for i, (a, b) in enumerate(zip(deck, deck[1:]+deck[:1])):
        if i % 2:
            rail(m, a, b, 16.45)
    # Octagonal brick attic, small lunettes, then the round stepped drum.
    attic = chamfered(12.75, 6.0)
    m.prism(attic, 16.45, 19.5, RED, cap=False)
    m.prism(chamfered(13.0, 6.1), 19.5, 20.35, TRIM, LEAD, bottom=True)
    for i, (a, b) in enumerate(zip(attic, attic[1:]+attic[:1])):
        if i % 2:
            w = m.wall(a, b)
            w.arch(w.length/2, 16.9, 2.0, 1.9, WHITE, .06, 10 if m.detail else 5)
            w.arch(w.length/2, 17.05, 1.55, 1.52, DARK, .12, 10 if m.detail else 5)
    n = 48 if m.detail else 28
    m.column(0, 0, 20.35, 11.45, 1.25, RED, n, cap=False)
    m.column(0, 0, 21.6, 11.65, .28, TRIM, n)
    m.column(0, 0, 21.88, 11.1, .55, TRIM, n)
    # Shallow copper cap fitted to the lidar profile: 10.6 m radius, 5 m rise.
    radius, rise = 10.6, 5.0
    big = (radius**2+rise**2)/(2*rise)
    steps = 9 if m.detail else 6
    rings = [radius-(radius-1.7)*i/steps for i in range(steps+1)]
    profile = [(r, 22.4+rise-big+sqrt(big*big-r*r)) for r in rings]
    m.lathe(0, 0, profile, COPPER, n)
    if m.detail:
        for k in range(24):
            t = 2*pi*k/24
            path = [(r*cos(t), r*sin(t), z+.04) for r, z in profile]
            m.rail(path, .06, metal("769b8d"), 3)
    # Crown ring and palmette cresting, simplified to pointed blocks.
    m.column(0, 0, 27.05, 1.95, .75, metal("668f82"), 20 if m.detail else 12)
    m.column(0, 0, 27.8, 1.35, .35, glass("6d8d8b"), 20 if m.detail else 12)
    for k in range(16 if m.detail else 8):
        t = 2*pi*k/(16 if m.detail else 8)
        m.column(1.75*cos(t), 1.75*sin(t), 27.75, .24, .85, metal("5d8478"), 4, 0, phase=t)


def portico(m):
    front, back = -16.9, -14.3
    half = 9.2
    floor, top = 2.25, 14.1
    # Podium carries the colonnade in front of the recessed brick wall.
    m.box(0, (front-.25+back)/2, -.7, half*2+.6, back-front+.25, floor+.7, STONE, top=TRIM)
    xs = [-8.35+3.34*i for i in range(6)]
    for x in xs:
        column(m, x, front+.95, floor, top, .74)
    for x in (xs[0], xs[-1]):
        m.box(x, back-.1, floor, 1.35, .5, top-floor, STONE, top=False, bottom=False)
    # Entablature, dentils and pediment.
    m.box(0, (front+back)/2, top, half*2, back-front, 1.75, STONE, top=False)
    m.box(0, (front-.35+back)/2, 15.85, half*2+.9, back-front+.35, .6, TRIM)
    if m.detail:
        for i in range(38):
            m.box(-half+.25+(2*half-.5)*i/37, front-.13, 15.55, .26, .26, .3, TRIM, bottom=False)
    lip, eave, ridge = front-.35, 16.45, 19.65
    m.tri((-half, front, eave), (half, front, eave), (0, front, ridge-.25), STONE)
    for sx in (-1, 1):
        m.beam((sx*(half+.35), lip+.28, eave+.1), (0, lip+.28, ridge-.1), .3, TRIM, 4)
    gable(m, lip+.05, -11.8, half, eave, ridge, COPPER, along_x=False, over=.45)
    # Entrance wall: five bays, with a tall ornamental doorway in the middle.
    w = m.wall((-8.3, back), (8.3, back))
    for i in range(5):
        s = w.length/2+(i-2)*3.34
        if i != 2:
            opening(m, w, s, 3.3, 1.45, 2.8, i in (0, 3), True)
            opening(m, w, s, 7.35, 1.45, 2.3, i == 1)
        opening(m, w, s, 11.0, 1.5, 1.95, i == 3)
    s = w.length/2
    w.box(s, floor, 2.8, .24, 7.4, TRIM, .12)
    w.panel(s, floor+.1, 1.8, 2.9, ROOM, .3)
    w.panel(s, 6.0, 1.8, 2.6, DARK, .3)
    w.box(s, 9.65, 3.6, .8, .35, TRIM, .4)
    if m.detail:
        w.panel(s, floor+.1, .1, 2.9, "453f36", .34)
        for z in (3.9, 6.8, 7.7):
            w.panel(s, z, 1.8, .1, "453f36", .34)
        w.box(s, 5.2, 2.2, .3, .7, "57524a", .2)
        rail(m, (-1.7, back-.6), (1.7, back-.6), 9.98)
    m.light(0, back-1.6, 5.2, 7, "ffc98a")
    # The flight drops about 2.2 m between the columns and the plaza.
    steps = 14 if m.detail else 5
    landing, run = 2.2, 5.2
    y0 = front-.25-landing
    m.box(0, y0+landing/2, -.7, 16.2, landing, floor+.62, TRIM, bottom=False)
    for i in range(steps):
        y = y0-run*(i+.5)/steps
        z = floor*(1-(i+1)/(steps+1))
        m.box(0, y, -.7, 16.2, run/steps, z+.7, TRIM if i % 2 else "d8cebc", bottom=False)
    for sx in (-1, 1):
        x = sx*8.65
        m.prism([(x-.45, y0-1.5), (x+.45, y0-1.5), (x+.45, y0+landing), (x-.45, y0+landing)], -.7, 2.25, STONE)
        m.prism([(x-.45, y0-run-.2), (x+.45, y0-run-.2), (x+.45, y0-1.5), (x-.45, y0-1.5)],
                -.7, 1.1, STONE)
    if m.detail:
        for x in (-3.1, 3.1):
            m.beam((x, y0, 3.15), (x, y0-run, 1.0), .05, metal("34393b"), 4)
            for t in (0, .33, .67, 1):
                y, z = y0-run*t, 3.15-2.15*t
                m.beam((x, y, z-1), (x, y, z), .045, metal("34393b"), 4)


def rear(m):
    half, y0, y1 = 8.9, 13.0, 21.2
    ring = [(-half, y0), (half, y0), (half, y1), (-half, y1)]
    m.prism(ring, -.7, 3.05, STONE, cap=False)
    m.prism(ring, 3.05, 14.2, RED, cap=False)
    walls = (((half, 14.3), (half, y1)), ((half, y1), (-half, y1)), ((-half, y1), (-half, 14.3)))
    for k, (a, b) in enumerate(walls):
        w = facade(m, a, b, 5 if k == 1 else 2, 16+k, basement=k != 1)
        band(m, a, b, 2.95, .3, .22)
        band(m, a, b, 10.35, .26, .16)
        band(m, a, b, 14.2, .42, .3)
        band(m, a, b, 14.62, .38, .55)
        if k == 1:
            w.box(w.length/2, 0, 2.7, .2, 2.75, TRIM, .1)
            w.panel(w.length/2, .1, 1.8, 2.3, ROOM, .24)
    m.tri((half, y1+.05, 15), (-half, y1+.05, 15), (0, y1+.05, 17.5), RED)
    for sx in (-1, 1):
        m.beam((sx*(half+.5), y1+.3, 14.98), (0, y1+.3, 17.6), .2, TRIM, 4)
    gable(m, 12.6, y1+.3, half, 15.0, 17.7, SLATE, along_x=False)


def build(m):
    wing(m, WEST, -13.5, -1)
    wing(m, 13.5, EAST, 1)
    centre(m)
    portico(m)
    rear(m)
