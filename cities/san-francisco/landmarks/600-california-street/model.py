"""600 California Street. Original geometry in local metres. See source.json.

+X runs along California Street towards Kearny, +Y along Kearny towards
Sacramento. Zero is the map terrain at the tower centre, 15.6 m NAVD88.
"""
from art import glass, leaf, metal, pavers, warm, window

X0, X1 = -12.9, 13.05                   # pier faces
Y0, Y1, Y2, Y3 = -26.3, 25.0, 45.7, 57.7  # California, tower, wing, Sacramento
PW, PS = -26.5, 19.4                    # podium west and south faces

SOFFIT, BELT, UPPER = 10.2, 15.35, 59.15
DECK, RIM = 73.35, 73.95
WING, WING_RIM = 36.8, 37.3
PODIUM, PODIUM_RIM = 14.85, 15.35
STOREY, SILL, PANE = 3.66, .55, 1.83

BAYS = [(-8.0, -2.7), (2.6, 7.9)]       # California and north fronts, by x
SLOTS = [-10.6, -.05, 10.5]
OUT = .62


def tower_ring(k=0.):
    """Pier face with every projecting bay, grown by k."""
    r = [(X0-k, Y0-k)]
    for a, b in BAYS:
        r += [(a-k, Y0-k), (a-k, Y0-OUT-k), (b+k, Y0-OUT-k), (b+k, Y0-k)]
    r.append((X1+k, Y0-k))
    for a, b in ((-20.0, -14.2), (12.7, 18.6)):
        r += [(X1+k, a-k), (X1+OUT+k, a-k), (X1+OUT+k, b+k), (X1+k, b+k)]
    r.append((X1+k, Y1+k))
    for a, b in BAYS[::-1]:
        r += [(b+k, Y1+k), (b+k, Y1+OUT+k), (a-k, Y1+OUT+k), (a-k, Y1+k)]
    r.append((X0-k, Y1+k))
    for a, b in ((13.4, 18.7), (-19.6, -14.5)):
        r += [(X0-k, b+k), (X0-OUT-k, b+k), (X0-OUT-k, a-k), (X0-k, a-k)]
    return r


NORTH = [(PW, PS), (X0, PS), (X0, Y1), (X1, Y1), (X1, 46.0), (13.7, 46.0),
         (13.7, 51.6), (X1, 51.6), (X1, 58.4), (PW, 58.4)]
PLACE = dict(name='600 California Street', at=[-122.4047733, 37.7929646], angle=9.05,
             group='building', order=90, view=[0, 14, 34, 18.0, 52, 212], detail=54,
             replace=[tower_ring(), NORTH])

STONE = 'b9b0aa'
JOINT = 'a59b95'
TRIM = 'cbc2bb'
SHADE = '8e8682'
SLOT = '4b4f52'
FRAME = metal('b4bcb9')
VISION = glass('46637c')
SPANDREL = glass('587389')
SHOP = glass('34434e')
ROOMS = [window(c) for c in ('62707a', '6b7276', '596b78')]
LOBBY = warm('75695a')
GRAVEL = 'a89a8a'
WHITE = 'dedfdc'


def busy(*key):
    """Stable scatter of occupied rooms, the same at both detail levels."""
    n = 2166136261
    for k in key:
        n = ((n ^ (int(k)+61)) * 16777619) & 0xffffffff
    n = ((n ^ n >> 15) * 2246822519) & 0xffffffff
    return ((n ^ n >> 13) & 1023) / 1024


class Front:
    """A wall addressed by world x or y, so opposite fronts share dimensions."""
    def __init__(self, m, side, a, b):
        self.m, self.side, self.w = m, side, m.wall(a, b)
        self.a = a
        self.axis = 0 if side in 'SN' else 1
        self.sign = 1 if side in 'SE' else -1
        self.seed = 'SENW'.index(side)

    def s(self, v):
        return (v - self.a[self.axis]) * self.sign

    def span(self, a, b, z, top, paint, out=.06):
        a, b = sorted((self.s(a), self.s(b)))
        self.w.panel((a+b)/2, z, b-a, top-z, paint, out)

    def sill(self, a, b, z, depth, height, paint):
        a, b = sorted((self.s(a), self.s(b)))
        self.w.box((a+b)/2, z, b-a, depth, height, paint, depth/2)


def floors(lo, hi):
    """Glazed storeys that fit between two levels."""
    for k in range(-4, 17):
        z = PODIUM + STOREY*k + SILL
        if z > lo-.1 and z+PANE < hi+.1:
            yield k, z


def glazing(f, a, b, lo, hi, lights, depth):
    """Metal framed glass, flush or as a shallow bay with glazed returns."""
    m, w = f.m, f.w
    a, b = sorted((f.s(a), f.s(b)))
    p = [w.xy(a), w.xy(a, depth), w.xy(b, depth), w.xy(b)]
    for i, (u, v) in enumerate(zip(p, p[1:])):
        if i == 1 or depth > .3:
            m.quad((*u, lo), (*v, lo), (*v, hi), (*u, hi), VISION)
    if depth > .3:
        for s in (a-.24, b+.24):
            w.panel(s, lo, .48, hi-lo, SLOT, .06)
    step = (b-a)/lights
    face = depth+.03
    tops = []
    for k, z in floors(lo, hi):
        top = min(hi, z+STOREY)
        tops += [z, z+PANE]
        if top - z - PANE > .4:
            w.panel((a+b)/2, z+PANE, b-a, top-z-PANE, SPANDREL, face)
        # Rooms are two lights wide and never fill a whole run.
        for r in range(lights//2):
            if busy(f.seed, k, a*3, r) < .17:
                w.panel(a+(2*r+1)*step, z+.06, 2*step-.12, PANE-.12,
                        ROOMS[(k+r+f.seed) % 3], face)
    if m.detail:
        for i in range(lights+1):
            s = min(b-.05, max(a+.05, a+i*step))
            w.panel(s, lo, .1, hi-lo, FRAME, face+.035)
        for z in tops:
            w.panel((a+b)/2, z-.05, b-a, .1, FRAME, face+.045)
            if depth > .3:
                for s, t in (((a, 0), (a, depth)), ((b, depth), (b, 0))):
                    u, v = w.xy(*s), w.xy(*t)
                    k = -.03 if s[0] == a else .03
                    u, v = [(x+k*w.cs, y+k*w.sn) for x, y in (u, v)]
                    m.quad((*u, z-.05), (*v, z-.05), (*v, z+.05), (*u, z+.05), FRAME)


def punched(f, v, wide, lo, hi):
    """Single windows set in the granite piers."""
    for k, z in floors(lo, hi):
        lit = busy(f.seed, k, v*7, 5) < .16
        f.span(v-wide/2, v+wide/2, z, z+PANE, ROOMS[k % 3] if lit else VISION)
        if f.m.detail:
            f.span(v-.04, v+.04, z, z+PANE, FRAME, .1)
            f.span(v-wide/2-.08, v+wide/2+.08, z-.14, z, SHADE, .1)


def strip(f, v, wide, lo, hi):
    """Tall paired lights in the top four storeys of each pier."""
    f.span(v-wide/2, v+wide/2, lo, hi, VISION)
    for k, z in floors(lo, hi):
        if busy(f.seed, k, v*7, 5) < .16:
            f.span(v-wide/2+.06, v+wide/2-.06, z, z+PANE, ROOMS[k % 3], .09)
        if f.m.detail:
            for y in (z, z+PANE):
                f.span(v-wide/2, v+wide/2, y-.05, y+.05, FRAME, .16)
    if f.m.detail:
        for t in (-wide/2+.05, 0, wide/2-.05):
            f.span(v+t-.05, v+t+.05, lo, hi, FRAME, .14)


def joints(f, lo, hi):
    """Panel joints on the granite, level with each sill and window head."""
    if f.m.detail:
        for k, z in floors(lo, hi):
            for y in (z-.17, z+PANE+.1):
                f.w.panel(f.w.length/2, y, f.w.length, .06, JOINT, .03)


def ledge(m, ring, z, h, paint):
    m.sides(ring, z, ring, z+h, paint)
    m.cap(ring, z+h, paint)
    m.cap(ring[::-1], z, SHADE)


def rim(m, ring, inner, deck, top, floor, paint=TRIM):
    """Parapet top, inner faces and the roof behind it."""
    m.cap(ring, top, paint, [inner[::-1]])
    m.sides(inner[::-1], deck, inner[::-1], top, SHADE)
    m.cap(inner, deck, floor)


def rect(a, b, c, d):
    return [(a, c), (b, c), (b, d), (a, d)]


def tower(m):
    shaft = rect(X0, X1, Y0, Y1)
    m.sides(shaft, SOFFIT, shaft, RIM-.35, STONE)
    m.cap(shaft[::-1], SOFFIT, 'a79e98')
    south = Front(m, 'S', (X0, Y0), (X1, Y0))
    east = Front(m, 'E', (X1, Y0), (X1, Y1))
    north = Front(m, 'N', (X1, Y1), (X0, Y1))
    west = Front(m, 'W', (X0, Y1), (X0, Y0))
    top = RIM-.35
    for f, low in ((south, 11), (east, 11), (west, 11), (north, WING_RIM)):
        joints(f, low, UPPER-.6)
        joints(f, UPPER, top)

    for f, low in ((south, BELT), (north, WING+.6)):
        for v in SLOTS:
            punched(f, v, 1.7, low, UPPER-.6)
            strip(f, v, 1.75, UPPER+.6, 72.6)
        for a, b in BAYS:
            glazing(f, a, b, low, UPPER-.55, 4, OUT)
            glazing(f, a, b, UPPER, top, 4, OUT)
    for f, windows, bays in ((east, (-23.3, -11.1, 9.5, 21.7), ((-20.0, -14.2), (12.7, 18.6))),
                             (west, (-23.3, 21.9), ((-19.6, -14.5), (13.4, 18.7)))):
        for v in windows:
            punched(f, v, 2.1, BELT, UPPER-.6)
            strip(f, v, 2.1, UPPER+.6, 72.6)
        for a, b in bays:
            glazing(f, a, b, BELT, UPPER-.55, 4, OUT)
            glazing(f, a, b, UPPER, top, 4, OUT)
    # The wide Kearny window is broken by granite bands every four storeys.
    for lo, hi in ((BELT, 28.3), (29.9, 43.0), (44.6, UPPER-.55), (UPPER, top)):
        glazing(east, -8.0, 6.5, lo, hi, 10, .1)
    # Lift core on the west side has only two narrow windows per floor.
    for v in (4.2, -5.3):
        punched(west, v, 1.1, BELT, UPPER-.6)
    # First upper storey sits between the portico and the lower belt.
    for f, windows, wide in ((south, SLOTS, BAYS), (east, (-23.3, -11.1), ((-20.0, -14.2), (-8, 6.5)))):
        for v in windows:
            punched(f, v, 1.7 if f is south else 2.1, 11.5, 14.0)
        for a, b in wide:
            glazing(f, a, b, 11.7, 14.55, 10 if b-a > 9 else 4, .1)

    ledge(m, tower_ring(.24), BELT-.55, .55, TRIM)
    ledge(m, tower_ring(.24), UPPER-.55, .55, TRIM)
    ring, inner = tower_ring(.12), rect(X0+.6, X1-.6, Y0+.6, Y1-.6)
    m.sides(ring, RIM-.35, ring, RIM, TRIM)
    m.cap(ring[::-1], RIM-.35, SHADE, [inner])
    rim(m, ring, inner, DECK, RIM, GRAVEL)
    # Broad white walkway around the open sides of the plant rooms.
    m.cap([(-9.5, -23.4), (8.6, -23.4), (8.6, 21.8), (-9.5, 21.8), (-9.5, 17.6), (3.2, 17.6),
           (3.2, -19.2), (-9.5, -19.2)], DECK+.08, WHITE)
    return east


def portico(m, east):
    """Corner arcade on square granite piers, with the lobby glass set back."""
    x, y, z = 9.2, -19.5, -13.6
    low = [(X0, y), (x, y), (x, z), (X1, z), (X1, Y1), (X0, Y1)]
    m.sides(low, -4, low, SOFFIT, STONE)
    for a, b in ((X0, -11.45), (-9.75, -8.0), (-2.7, -.9), (.8, 2.6), (7.9, 9.65)):
        m.prism(rect(a, b, Y0, Y0+1.9), -4, SOFFIT, STONE, cap=False)
    m.prism(rect(11.35, X1, Y0, Y0+1.9), -4, SOFFIT, STONE, cap=False)
    m.prism(rect(11.15, X1, -22.2, -20.0), -4, SOFFIT, STONE, cap=False)
    m.prism(rect(X0, -11.0, -22.2, y), -4, SOFFIT, STONE, cap=False)
    with m.drape():
        m.cap(rect(X0, X1, Y0, z), .05, pavers('a39b95'))
    lobby = Front(m, 'S', (X0, y), (x, y))
    side = Front(m, 'E', (x, y), (x, z))
    lobby.span(-10.6, 8.6, 0, 9.5, SHOP)
    side.span(y+.5, z-.5, -.6, 9.5, SHOP)
    for a, b in ((-7.6, -4.4), (-1.2, 2.0), (5.2, 8.4)):
        lobby.span(a, b, .4, 5.0, LOBBY, .1)
    side.span(-18.8, -16.6, -.3, 5.0, LOBBY, .1)
    if m.detail:
        for i in range(13):
            v = -10.6+i*1.6
            lobby.span(v-.05, v+.05, 0, 9.5, FRAME, .14)
        for i in range(4):
            v = y+.5+i*4.9/3
            side.span(v-.05, v+.05, -.6, 9.5, FRAME, .14)
        for h in (3.0, 5.1, 7.3):
            lobby.span(-10.6, 8.6, h-.05, h+.05, FRAME, .16)
            side.span(y+.5, z-.5, h-.05, h+.05, FRAME, .16)
        for a in (-5.4, 5.2):
            m.light(a, -22.8, 9.6, 5, 'ffc78c')
        m.light(11.0, -17.0, 9.6, 5, 'ffc78c')

    # Kearny Street between the arcade and the north wing.
    for v in (-11.1, 9.5, 21.7):
        punched(east, v, 2.1, 4.3, 14.0 if v > 0 else 10.2)
        east.span(v-1.05, v+1.05, -.2 if v < 0 else -.8, 2.45, SHOP)
    glazing(east, -8.0, 6.5, .75, SOFFIT, 10, .1)
    glazing(east, 12.7, 18.6, 4.4, BELT-.55, 4, OUT)
    door = (13.0, 18.3)
    east.span(*door, -2.2, 3.7, SHOP)
    east.span(14.2, 17.1, -1.4, 2.0, LOBBY, .1)
    if m.detail:
        for v in (13.05, 14.2, 15.65, 17.1, 18.25):
            east.span(v-.05, v+.05, -2.2, 3.7, FRAME, .14)
        east.span(*door, 2.0, 2.15, FRAME, .16)


def wing(m):
    body = rect(X0, X1, Y1, Y2)
    m.sides(body, -4, body, WING_RIM-.3, STONE)
    east = Front(m, 'E', (X1, Y1), (X1, Y2))
    north = Front(m, 'N', (X1, Y2), (X0, Y2))
    west = Front(m, 'W', (X0, Y2), (X0, Y1))
    for f in (east, north, west):
        joints(f, 4 if f is east else BELT, WING)
    for f in (east, west):
        punched(f, 42.3, 2.1, BELT, WING-.3)
        for lo, hi in ((BELT, 28.3), (29.9, 36.4)):
            glazing(f, 25.4, 39.3, lo, hi, 10, .1)
    for v in SLOTS:
        punched(north, v, 1.7, BELT, WING-.3)
    for a, b in BAYS:
        glazing(north, a, b, PODIUM_RIM, WING-.1, 4, OUT)
    punched(east, 42.3, 2.1, 4.3, 14.0)
    east.span(41.25, 43.35, -1.0, 2.45, SHOP)
    glazing(east, 25.4, 39.3, 4.4, BELT-.55, 10, .1)
    east.span(25.4, 39.3, -2.4, 2.8, SHOP)
    for a, b in ((28.3, 30.9), (36.6, 39.1)):
        east.span(a, b, -1.0, 1.9, LOBBY, .1)
    if m.detail:
        for i in range(11):
            v = 25.45+i*1.38
            east.span(v-.05, v+.05, -2.4, 2.8, FRAME, .14)
        east.span(25.4, 39.3, 2.0, 2.12, FRAME, .16)

    k = .12
    ring = [(X1+k, Y1), (X1+k, Y2+k)]
    for a, b in BAYS[::-1]:
        ring += [(b+k, Y2+k), (b+k, Y2+OUT+k), (a-k, Y2+OUT+k), (a-k, Y2+k)]
    ring += [(X0-k, Y2+k), (X0-k, Y1)]
    m.sides(ring, WING_RIM-.45, ring, WING_RIM, TRIM)
    inner = rect(X0+.6, X1-.6, Y1+.05, Y2-.6)
    m.cap(ring[::-1], WING_RIM-.45, SHADE, [inner])
    rim(m, ring, inner, WING, WING_RIM, GRAVEL)
    m.cap(rect(-9.8, 9.6, 26.6, 43.2), WING+.08, WHITE)
    # Tenant terrace added over the eleventh floor.
    m.box(2.3, 33.8, WING, 12.6, 13.4, .5, 'c4c3bf', top='d3d2cc', bottom=False)
    for x, y, w, d in ((2.3, 40.2, 12.4, .5), (-3.7, 33.6, .5, 12.4), (8.3, 33.6, .5, 12.4)):
        m.box(x, y, WING+.5, w, d, .5, 'a9a8a4', bottom=False)
    if m.detail:
        for x, y in ((.2, 30.2), (3.4, 30.8), (6.2, 29.8), (.8, 34.2), (4.6, 34.8), (6.4, 37.6), (1.6, 38.0)):
            m.box(x, y, WING+.5, 1.5, .9, .5, '5c5a58', bottom=False)


def podium(m):
    body = [(PW, PS), (X0, PS), (X0, Y1), (X0, Y2), (X1, Y2), (X1, Y3), (PW, Y3)]
    m.sides(body, -4, body, PODIUM_RIM-.3, STONE)
    north = Front(m, 'N', (X1, Y3), (PW, Y3))
    east = Front(m, 'E', (X1, Y2), (X1, Y3))
    south = Front(m, 'S', (PW, PS), (X0, PS))
    for f in (north, east, south):
        joints(f, 4, PODIUM)
    bays = [(-18.4, -13.4), *BAYS]
    for i, (a, b) in enumerate(bays):
        glazing(north, a, b, 4.4, PODIUM_RIM-.3, 4, OUT)
        g = -.3 if i == 0 else -.8 if i == 1 else -1.6
        north.span(a+.2, b-.2, g, 3.7, SHOP)
        north.span(a+1.4, b-1.4, g+.3, 2.3, LOBBY, .1)
        if m.detail:
            for v in (a+.25, a+1.4, (a+b)/2, b-1.4, b-.25):
                north.span(v-.05, v+.05, g, 3.7, FRAME, .14)
            north.span(a+.2, b-.2, 2.35, 2.47, FRAME, .16)
    for v in SLOTS:
        punched(north, v, 1.7, 11.5, 14.0)
        north.span(v-.85, v+.85, 2.6, 9.8, SHOP)
        if m.detail:
            north.span(v-.04, v+.04, 2.6, 9.8, FRAME, .1)
    # Garage entrance at the uphill end.
    north.span(-25.2, -20.2, -.6, 4.2, '2b2e30')
    north.span(-24.4, -21.0, 3.2, 3.5, LOBBY, .1)

    glazing(east, 46.0, 51.4, 4.4, PODIUM_RIM-.3, 4, OUT)
    east.span(46.2, 51.2, -2.4, 3.7, SHOP)
    east.span(47.4, 49.9, -1.5, 1.6, LOBBY, .1)
    punched(east, 54.6, 2.1, 11.5, 14.0)
    east.span(53.55, 55.65, 2.6, 9.8, SHOP)
    if m.detail:
        for v in (46.25, 47.4, 48.7, 49.95, 51.15):
            east.span(v-.05, v+.05, -2.4, 3.7, FRAME, .14)
        east.span(54.56, 54.64, 2.6, 9.8, FRAME, .1)
    for v in (-23.2, -19.7, -16.2):
        punched(south, v, 2.1, 7.9, 14.0)

    k = .12
    ring = [(PW, PS-k), (X0, PS-k), (X0, Y2), (X1+k, Y2), (X1+k, 46.0-k), (X1+OUT+k, 46.0-k),
            (X1+OUT+k, 51.4+k), (X1+k, 51.4+k), (X1+k, Y3+k)]
    for a, b in bays[::-1]:
        ring += [(b+k, Y3+k), (b+k, Y3+OUT+k), (a-k, Y3+OUT+k), (a-k, Y3+k)]
    ring.append((PW, Y3+k))
    m.sides(ring, PODIUM_RIM-.45, ring, PODIUM_RIM, TRIM)
    inner = [(PW+.5, PS+.5), (X0-.05, PS+.5), (X0-.05, Y2+.05), (X1-.6, Y2+.05), (X1-.6, Y3-.6), (PW+.5, Y3-.6)]
    m.cap(ring[::-1], PODIUM_RIM-.45, SHADE, [inner])
    rim(m, ring, inner, PODIUM, PODIUM_RIM, 'ada191')


def plaza(m):
    """Raised court beside the tower, stepping down to California Street."""
    a = -17.3
    m.prism(rect(PW, X0, 14.3, PS), -3, 7.15, STONE, cap=pavers('aaa39b'))
    m.box(-16.2, 17.6, 7.15, 5.6, 1.5, .8, STONE, top=leaf('6f8259'), bottom=False)
    levels = [(-14.0, 14.3, 6.85), (-19.6, -17.0, 5.25), (Y0, -22.0, 3.4)]
    for hi, lo, top, under, n in ((-14.0, -17.0, 6.85, 5.25, 5), (-19.6, -22.0, 5.25, 3.4, 5)):
        n = n if m.detail else 2
        for i in range(n):
            levels.append((hi-(i+1)*(hi-lo)/n, hi-i*(hi-lo)/n, top-(i+1)*(top-under)/(n+1)))
    for c, d, z in levels:
        m.prism(rect(a, X0, c, d), -3, z, STONE, cap=pavers('aaa39b'))


def penthouse(m):
    """Lift overrun and plant, a taller screened room inside a lower one."""
    low = rect(X0, -.4, -14.2, 13.2)
    high = [(-12.4, -12.0), (-2.9, -12.0), (-2.9, -4.7), (-.55, -4.7), (-.55, 3.7),
            (-2.9, 3.7), (-2.9, 10.7), (-12.4, 10.7)]
    wells = [rect(-2.6, -1.1, 5.0, 10.4), rect(-2.6, -1.1, -11.4, -5.6)]
    m.sides(low, DECK, low, 79.4, STONE)
    m.cap(low, 79.4, TRIM, [w[::-1] for w in wells])
    for w in wells:
        m.sides(w[::-1], 76.8, w[::-1], 79.4, SHADE)
        m.cap(w, 76.8, '5f5d5b')
    room = [(-12.05, -4.9), (-3.25, -4.9), (-3.25, -4.35), (-.9, -4.35), (-.9, 3.35),
            (-3.25, 3.35), (-3.25, 10.35), (-12.05, 10.35)]
    pit = rect(-12.05, -3.25, -11.65, -5.25)
    m.sides(high, 79.4, high, 80.75, TRIM)
    m.cap(high, 80.75, TRIM, [room[::-1], pit[::-1]])
    m.sides(room[::-1], 80.4, room[::-1], 80.75, SHADE)
    m.cap(room, 80.4, 'b9bfc0')
    m.sides(pit[::-1], 77.0, pit[::-1], 80.75, SHADE)
    m.cap(pit, 77.0, '5f5d5b')
    # Cooling tower standing in the open well.
    m.box(-7.5, -8.3, 77.0, 4.9, 5.2, 5.0, metal('a7aca9'), bottom=False)
    for y in (-9.5, -7.1):
        m.column(-7.5, y, 82.0, .95, 1.2, metal('8f9593'), 12 if m.detail else 8, cap='4b4f50')
    # Raised screen wall at the middle of the core.
    m.sides(rect(X0, -.4, -4.9, 3.9), 79.4, rect(X0, -.4, -4.9, 3.9), 81.5, STONE)
    hole = rect(-12.4, -.9, -4.4, 3.4)
    m.cap(rect(X0, -.4, -4.9, 3.9), 81.5, TRIM, [hole[::-1]])
    m.sides(hole[::-1], 80.4, hole[::-1], 81.5, SHADE)
    if m.detail:
        for x, y in ((-10.3, 8.5), (-6.0, 9.0), (-5.2, 5.8)):
            m.box(x, y, 80.4, 1.1, .9, .7, metal('a9aeab'), bottom=False)


def build(m):
    east = tower(m)
    portico(m, east)
    wing(m)
    podium(m)
    plaza(m)
    penthouse(m)
