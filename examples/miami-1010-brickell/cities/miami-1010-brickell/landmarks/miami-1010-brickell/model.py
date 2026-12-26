"""1010 Brickell, a balcony-lined residential tower on SE 10th Street, Miami.

Local frame: -Y faces SE 10th Street, +X faces the elevated transit line.
"""
from math import pi, sin
from art import clear_glass, glass, leaf, metal, rectangle, turf, warm, water


PLACE = dict(name="1010 Brickell", at=[-80.192232079, 25.764043627],
             group="attraction", angle=166.75, view=[0, 0, 84, 17.35, 60, 132],
             detail=62, replace=[[-18.73, -29.6, 25, 35.35]],
             lot=dict(ground=[-19.0, -30.4, 25.4, 35.7], surface="plaza"))

WHITE = "eeece5"
SHADE = "d9d8d2"
SOFFIT = "bdbcb7"
DECK = "b9b2a7"
PALE = "dedbd3"
GLASS = glass("2f4150")
LOUVRE = metal("4b4e52")
MULLION = metal("51606b")
RAIL = clear_glass("a9c6d0")
RAIL_TOP = metal("aab2b5")
FAN = metal("6e7478")
HEDGE = leaf("5d7f3f")
POOL = water("4fb9d0")
ROOM = warm("8f8370")

DECK_Z, ROOF = 30.85, 151.05
HALF, END, BALCONY = 14.1, 26.35, 24.4
FINS = (-13.7, -4.95, 4.95, 13.7)
# Laser returns off the balcony floors. Two taller storeys, then the terrace.
FLOORS = [39.9+3.009*i for i in range(24)]+[112.4+3*i for i in range(10)]+[142.9, 146.4]


def edge(y):
    """The long sides bow inward, 1.6 m deeper at the middle than at the ends."""
    return 16.08+1.62*(y/BALCONY)**2


def fin(y, z):
    """Fins swell out of the lower balconies, sink behind the slabs, and return at the crown."""
    base = edge(y)-1.1
    if 36 < z < 84:
        return max(base, 16.05+1.72*sin(pi*(z-36)/48)**.8)
    if z > 131:
        return max(base, 16.35+1.6*min(1, (z-131)/20)**.75)
    return base


def occupied(side, f, bay):
    return (side*37+f*29+bay*17+f*bay*5+(f//3)*(bay+side)*11) % 31 < 6


def long_side(m, sg):
    def p(x, y, z):
        return sg*x, sg*y, z
    n = 8 if m.detail else 4
    ys = [-BALCONY+2*BALCONY*i/n for i in range(n+1)]
    for f, z in enumerate(FLOORS):
        low = z-.42
        for a, b in zip(ys, ys[1:]):
            c, d = edge(a), edge(b)
            m.quad(p(c, a, low), p(d, b, low), p(d, b, z), p(c, a, z), WHITE)
            m.quad(p(HALF, a, z), p(c, a, z), p(d, b, z), p(HALF, b, z), PALE)
            if m.detail:
                m.quad(p(HALF, b, low), p(d, b, low), p(c, a, low), p(HALF, a, low), SOFFIT)
                m.quad(p(c-.08, a, z), p(d-.08, b, z), p(d-.08, b, z+1.06), p(c-.08, a, z+1.06), RAIL)
        if m.detail:
            for y, s in ((-BALCONY, 1), (BALCONY, -1)):
                u, v = (HALF, edge(y)) if s > 0 else (edge(y), HALF)
                m.quad(p(u, y, low), p(v, y, low), p(v, y, z), p(u, y, z), WHITE)
        for bay in range(10):
            if occupied(sg, f, bay):
                y = -21.9+4.86*bay
                m.quad(p(HALF+.05, y-1.35, z+.12), p(HALF+.05, y+1.35, z+.12),
                       p(HALF+.05, y+1.35, z+2.42), p(HALF+.05, y-1.35, z+2.42), ROOM)
    if m.detail:
        for i in range(21):
            y = -24+2.4*i
            m.quad(p(HALF+.04, y-.07, 39.9), p(HALF+.04, y+.07, 39.9),
                   p(HALF+.04, y+.07, 150.6), p(HALF+.04, y-.07, 150.6), MULLION)
    step = 4 if m.detail else 8
    zs = [DECK_Z]+list(range(36, 84, step))+[84, 131]+list(range(135, 152, step))+[153.15]
    t = .27
    for y in FINS:
        for a, b in zip(zs, zs[1:]):
            c, d = fin(y, a), fin(y, b)
            m.quad(p(c, y-t, a), p(c, y+t, a), p(d, y+t, b), p(d, y-t, b), WHITE)
            m.quad(p(HALF, y-t, a), p(c, y-t, a), p(d, y-t, b), p(HALF, y-t, b), WHITE)
            m.quad(p(c, y+t, a), p(HALF, y+t, a), p(HALF, y+t, b), p(d, y+t, b), WHITE)
        d = fin(y, 153.15)
        m.quad(p(HALF, y-t, 153.15), p(d, y-t, 153.15), p(d, y+t, 153.15), p(HALF, y+t, 153.15), WHITE)
        # The upper blade also shows a face toward the terrace.
        m.quad(p(HALF, y+t, ROOF), p(HALF, y-t, ROOF), p(HALF, y-t, 153.15), p(HALF, y+t, 153.15), WHITE)
    # Terrace floor and its low white kerb.
    for a, b in zip(ys, ys[1:]):
        c, d = edge(a), edge(b)
        m.quad(p(c, a, 149.6), p(d, b, 149.6), p(d, b, ROOF+.12), p(c, a, ROOF+.12), WHITE)
        m.quad(p(HALF, a, ROOF), p(c, a, ROOF), p(d, b, ROOF), p(HALF, b, ROOF), PALE)
        if m.detail:
            m.quad(p(HALF, b, 149.6), p(d, b, 149.6), p(c, a, 149.6), p(HALF, a, 149.6), SOFFIT)
            m.quad(p(c-.1, a, ROOF), p(d-.1, b, ROOF), p(d-.1, b, ROOF+1.15), p(c-.1, a, ROOF+1.15), RAIL)
            m.beam(p(c-.1, a, ROOF+1.18), p(d-.1, b, ROOF+1.18), .05, RAIL_TOP, 3)
    for y, s in ((-BALCONY, 1), (BALCONY, -1)):
        u, v = (HALF, edge(y)) if s > 0 else (edge(y), HALF)
        m.quad(p(u, y, 149.6), p(v, y, 149.6), p(v, y, ROOF+.12), p(u, y, ROOF+.12), WHITE)


def narrow_end(m, sg):
    """Dark glass with two broad and two slim white blades, tied by a deep band."""
    def pane(x0, x1, z0, z1, tint, out=.06):
        y = -END-out
        m.quad((sg*x0, sg*y, z0), (sg*x1, sg*y, z0), (sg*x1, sg*y, z1), (sg*x0, sg*y, z1), tint)
    top = 154.3 if sg > 0 else 152.7
    band = 146.2 if sg > 0 else 145.6
    for a, b, foot in ((4.95, 8.6, DECK_Z), (2.05, 3.55, 38.4)):
        for s in (-1, 1):
            x0, x1 = sorted((s*a, s*b))
            if m.detail:
                m.box(sg*(x0+x1)/2, -sg*(END+.12), foot, x1-x0, .3, band-foot, WHITE, top=False)
            else:
                pane(x0, x1, foot, band, WHITE, .27)
    m.box(0, -sg*(END-.1), band, 2*HALF+.1, .72, top-band, WHITE)
    openings = ((-14.1, -8.6), (-4.95, -3.55), (-2.05, 2.05), (3.55, 4.95), (8.6, 14.1))
    for f, z in enumerate(FLOORS[:-1]):
        for i, (a, b) in enumerate(openings):
            if m.detail:
                pane(a, b, z-.2, z+.04, MULLION)
            if i in (0, 2, 4) and (f*13+i*7+(sg+1)*4+f*i*3) % 29 < 5:
                w = 1.25
                x = (a+b)/2+(-1.3 if (f+i) % 2 else 1.3)*(.55 if i == 2 else 1)
                pane(x-w, x+w, z+.3, z+2.55, ROOM, .08)
    if m.detail:
        for x in (-11.4, 0, 11.4):
            pane(x-.07, x+.07, 39, band, MULLION, .07)


def podium(m):
    """Garage plinth. The street face bows gently and frames one broad window."""
    west, east, back = 25., -18.73, 35.35
    def front(x):
        return -29.95+.72*((x-3.1)/21.9)**2
    core = [(east+.05, -28.4), (west-.05, -28.4), (west-.05, back), (east+.05, back)]
    m.prism(core, 5.6, DECK_Z, WHITE, cap=DECK)
    m.prism([(east+.5, -26.6), (west-.5, -26.6), (west-.5, back-.05), (east+.5, back-.05)],
            0, 5.6, GLASS, cap=False)
    m.box((west+east)/2, 20.5, 0, west-east-.1, 29.6, 5.6, SHADE, top=False, bottom=False)
    m.quad((east, -28.4, 5.6), (east, -26, 5.6), (west, -26, 5.6), (west, -28.4, 5.6), SOFFIT)

    def strip(x0, x1, low, high, tint, back_y=-28.4, n=None):
        """A curved panel on the street face, with its reveal."""
        n = n or max(1, round((x1-x0)/(4 if m.detail else 8)))
        xs = [x0+(x1-x0)*i/n for i in range(n+1)]
        for a, b in zip(xs, xs[1:]):
            u, v, q, r = front(a), front(b), low(a), low(b)
            m.quad((a, u, q), (b, v, r), (b, v, high), (a, u, high), tint)
            m.quad((a, back_y, q), (b, back_y, r), (b, v, r), (a, u, q), SOFFIT)
        m.quad((x0, back_y, low(x0)), (x0, front(x0), low(x0)),
               (x0, front(x0), high), (x0, back_y, high), tint)
        m.quad((x1, front(x1), low(x1)), (x1, back_y, low(x1)), (x1, back_y, high), (x1, front(x1), high), tint)

    wl, wr, sill = -16.2, 8.2, 9.2
    def arch(x):
        t = (x-wl)/(wr-wl)
        return 29.6-3.5*t**1.7
    level = lambda z: (lambda x: z)
    strip(east, wl, level(5.4), 32.08, WHITE)
    strip(wl, wr, arch, 32.08, WHITE, n=8 if m.detail else 4)
    strip(wl, wr, level(5.4), sill, WHITE)
    strip(wr, west, level(5.4), 32.08, WHITE)
    # The ledge below the window needs a top, as do the parapets.
    m.quad((wl, front(wl), sill), (wr, front(wr), sill), (wr, -28.4, sill), (wl, -28.4, sill), WHITE)
    n = 8 if m.detail else 4
    xs = [wl+(wr-wl)*i/n for i in range(n+1)]
    for a, b in zip(xs, xs[1:]):
        m.quad((a, -28.46, sill), (b, -28.46, sill), (b, -28.46, arch(b)), (a, -28.46, arch(a)), GLASS)
    if m.detail:
        for z in (12.5, 15.8, 19.1, 22.4, 25.7):
            m.quad((wl, -28.5, z), (wr, -28.5, z), (wr, -28.5, z+.22), (wl, -28.5, z+.22), MULLION)
        for x in xs[1:-1]:
            m.quad((x-.05, -28.5, sill), (x+.05, -28.5, sill), (x+.05, -28.5, arch(x)-.05),
                   (x-.05, -28.5, arch(x)-.05), MULLION)
    # Ventilated garage screen beside the window.
    m.quad((13.2, front(13.2)-.06, 9.2), (20.2, front(20.2)-.06, 9.2), (20.2, front(20.2)-.06, 27.2),
           (13.2, front(13.2)-.06, 27.2), LOUVRE)
    # Screened bays on the two long sides, facing the transit line and the drive.
    for x, sg, bays in ((west, 1, (-20, -7.5, 5, 17.5, 29)), (east, -1, (22, 11, 0, -11, -22))):
        for y in bays:
            w = 4.1 if y != 29 else 3.6
            m.quad((x+sg*.07, y-sg*w, 9.2), (x+sg*.07, y+sg*w, 9.2), (x+sg*.07, y+sg*w, 27.2),
                   (x+sg*.07, y-sg*w, 27.2), LOUVRE)
            if m.detail:
                for z in (12.2, 15.2, 18.2, 21.2, 24.2):
                    m.quad((x+sg*.1, y-sg*w, z), (x+sg*.1, y+sg*w, z), (x+sg*.1, y+sg*w, z+.16),
                           (x+sg*.1, y-sg*w, z+.16), MULLION)
    # Parapets around the amenity deck.
    m.box(west-.25, 3.1, DECK_Z, .5, 64.4, 1.23, WHITE, bottom=False)
    m.box(east+.25, 3.1, DECK_Z, .5, 64.4, 1.23, WHITE, bottom=False)
    m.box((west+east)/2, back-.25, DECK_Z, west-east, .5, 1.23, WHITE, bottom=False)
    n = 8 if m.detail else 4
    xs = [east+(west-east)*i/n for i in range(n+1)]
    for a, b in zip(xs, xs[1:]):
        m.quad((a, front(a), 32.08), (b, front(b), 32.08), (b, front(b)+.6, 32.08), (a, front(a)+.6, 32.08), WHITE)
        m.quad((b, front(b)+.6, DECK_Z), (a, front(a)+.6, DECK_Z), (a, front(a)+.6, 32.08), (b, front(b)+.6, 32.08), WHITE)
        m.quad((a, front(a)+.55, DECK_Z), (b, front(b)+.55, DECK_Z), (b, -28.4, DECK_Z), (a, -28.4, DECK_Z), DECK)
    for x in (-17.4, -8.6, .2, 9, 17.4, 23.8):
        m.box(x, -28.1, 0, .9, .9, 5.6, WHITE, top=False, bottom=False)
    # Shop rooms at pavement level, not one glowing strip.
    for x, w in ((-13, 2.7), (-4.2, 1.7), (4.6, 2.9), (20.6, 1.6)):
        m.quad((x-w, -26.66, .5), (x+w, -26.66, .5), (x+w, -26.66, 3.9), (x-w, -26.66, 3.9), ROOM)
        m.light(x, -28.2, 2.6, 5.5, "ffcf94")
    # Planting along the transit side and a plain play court.
    m.box(22.2, -22.9, DECK_Z, 3.7, 6.6, .06, "6d8296", bottom=False)
    for y, d in ((-13.5, 8), (-1.5, 9), (11.5, 8), (28.5, 7)):
        m.box(22.3, y, DECK_Z, 2.8, d, 1, HEDGE, bottom=False)


def roof_box(m, x0, x1, y0, y1, base, floor, rim, t=.4):
    """An open-topped parapet box. The roof lies below its rim."""
    m.prism([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], base, rim, WHITE, cap=False)
    m.quad((x0, y0, floor), (x1, y0, floor), (x1, y1, floor), (x0, y1, floor), SHADE)
    inner = [(x0+t, y0+t), (x1-t, y0+t), (x1-t, y1-t), (x0+t, y1-t)]
    outer = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    for i in range(4):
        a, b, c, d = outer[i], outer[(i+1) % 4], inner[(i+1) % 4], inner[i]
        m.quad((*a, rim), (*b, rim), (*c, rim), (*d, rim), WHITE)
        m.quad((*c, floor), (*d, floor), (*d, rim), (*c, rim), SHADE)


def tree(m, x, y, z, r=1.35):
    m.ellipsoid(x, y, z+2.25, r, r, 1.15, HEDGE, 7 if m.detail else 5, 4 if m.detail else 3)


def crown(m):
    # Cooling plant, sunk behind the street parapet.
    roof_box(m, -14.1, 14.1, -24.35, -13.1, 146.4, 146.5, 154.3, .5)
    m.quad((-14.1, -26.3, 146.5), (14.1, -26.3, 146.5), (14.1, -24.35, 146.5), (-14.1, -24.35, 146.5), SHADE)
    for x in (-13.85, -5, 5, 13.85):
        m.box(x, -25.2, 146.4, .5, 1.6, 7.9, WHITE, bottom=False)
    m.box(-8.1, -19.3, 146.5, 6.3, 7.7, 7.6, SHADE, bottom=False)
    for y in (-21.2, -17.4):
        m.column(-8.1, y, 154.1, 1.62, .38, FAN, 14 if m.detail else 8, cap=LOUVRE)
        if m.detail:
            for a in (0, pi/3, 2*pi/3):
                m.box(-8.1, y, 154.49, 2.9, .3, .05, SHADE, a, bottom=False)
    m.box(1.2, -18.7, 146.5, 4.2, 5.4, 1.5, SHADE, bottom=False)
    m.box(8.2, -18.7, 146.5, 3.4, 7.2, 2.6, SHADE, bottom=False)
    # Lift and stair core, with its inner machine room. The outside stays plain.
    roof_box(m, -6.1, 6.15, -14.2, 5.5, ROOF, 157.8, 161.82)
    m.box(1.1, -10.9, 157.8, 9.2, 5.6, 3.1, PALE, bottom=False)
    m.box(1.7, -1, 157.8, 7.9, 6.4, 3.9, PALE, bottom=False)
    # Bar and its pale canopy, open toward the pool.
    m.box(4.4, 8, ROOF, 3.4, 5, 4.45, WHITE, bottom=False)
    m.box(-2.4, 9, 154.2, 10.2, 7, .36, WHITE)
    m.box(-2.4, 7, ROOF, 9.8, 2.8, 3.15, metal("5a5550"), top=False, bottom=False)
    for x in (-7, -2.4, 2.2):
        m.box(x, 12.1, ROOF, .3, .3, 3.15, WHITE, top=False, bottom=False)
    if m.detail:
        for i in range(12):
            m.box(-7+.84*i, 12.9, 154.05, .13, 1.6, .2, "a4703f")
        for x in (-5, -1, 3):
            m.box(-x-2.4, 5.62, 158.9, 1, .08, 1.5, LOUVRE)
    m.light(-2.4, 10.6, 153.4, 6, "ffd09a")


def terrace(m):
    m.box(0, 18.55, ROOF, 23, 7.1, .2, POOL, bottom=False)
    m.box(12.45, -.3, ROOF, 2, 3.7, .2, POOL, bottom=False)
    for x in (-8.4, -2.9, 2.6, 8.1):
        m.box(x, 15.75, ROOF, 2.1, 1.9, .35, "77736d", bottom=False)
    m.box(0, 24.3, ROOF, 28, 3.8, .04, DECK, bottom=False)
    for x in (-11.3, 0, 11.3):
        m.box(x, 25.5, ROOF, 3.8, 1, 1.35, HEDGE, bottom=False)
    m.box(-10.6, -2.4, ROOF, 7.4, 11.6, .06, turf("7d9d4d"), bottom=False)
    m.box(10.5, -9, ROOF, 7.4, 5.4, .06, turf("7d9d4d"), bottom=False)
    for x, y in ((-13.2, -9.6), (-10.5, -9.6), (-7.8, -9.6), (-13.6, 3), (-11, 3),
                 (8.4, -9.5), (11, -9.5), (13.5, -9.5)):
        tree(m, x, y, ROOF)
        if m.detail:
            m.box(x, y, ROOF, 1.8, 1.8, 1.1, WHITE, bottom=False)
    for y in (17, 20, 23):
        m.box(14.9, y, 153.05, 2.3, 2.2, .2, WHITE)
        if m.detail:
            m.box(14.9, y, ROOF, 2, 1.9, .5, "8a857d", bottom=False)
    for x, y in ((0, 18.5), (-9, 18.5), (9, 18.5)):
        m.light(x, y, ROOF+.5, 5, "8fdcec")
    if m.detail:
        for i in range(8):
            m.box(-9.6+2.7*i, 23.4, ROOF, .8, 1.9, .42, "8a857d", bottom=False)
        for i in range(5):
            m.box(-15.2, 14.6+1.9*i, ROOF, 1.9, .75, .42, WHITE, bottom=False)
            m.box(12.2, 6+1.6*i, ROOF, 1.9, .7, .42, "8a857d", bottom=False)
        for i in range(7):
            x, y = -9.4-2.5*(i % 3), 6.6+2.3*(i//3)
            m.column(x, y, ROOF, .5, .75, WHITE, 6)


def build(m):
    podium(m)
    m.prism(rectangle(0, 0, 2*HALF, 2*END), DECK_Z, ROOF, GLASS, cap=False)
    # The mechanical bay is open below terrace level.
    m.box(0, 6.65, ROOF-.05, 2*HALF, 39.4, .05, PALE, bottom=False)
    for sg in (1, -1):
        narrow_end(m, sg)
        long_side(m, sg)
    crown(m)
    terrace(m)
