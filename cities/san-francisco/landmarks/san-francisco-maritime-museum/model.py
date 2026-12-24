"""San Francisco Maritime Museum, the 1939 Aquatic Park Bathhouse.

Local measurements in metres, +X along Beach Street, +Y to the bay. Z is NAVD88
height less 5.78 m, the map ground at the origin. See source.json.
"""
from math import cos, floor, pi, sin
from art import glass, lit, metal, pavers, window

PLACE = {'name': 'San Francisco Maritime Museum',
 'at': [-122.42389724, 37.80640466],
 'angle': 9.184,
 'group': 'attraction',
 'order': 36,
 'view': [0, 0, 5.5, 18.85, 61, 211],
 'detail': 54,
 'replace': [[[6.03, -9.16], [6.37, -7.57], [31.8, -7.56], [36.4, -5.46], [38.75, -0.8], [37.58, 5.24],
              [35.49, 7.95], [32.8, 9.13], [-31.48, 9.28], [-34.26, 8.41], [-37.09, 5.76], [-38.82, 2.05],
              [-38.46, -1.61], [-36.31, -5.22], [-32.6, -7.34], [-6.83, -7.58], [-6.28, -9.14]]]}

WHITE = 'f3f0e7'
TRIM = 'dcd9cf'
SLATE = '66756f'
GREEN = '4c8066'
SAGE = '9db3a0'
FRAME = 'c6ccc9'
STEEL = 'aab1b2'
DARK = glass('33454f')
LIT = window('4b5a60')
TILE = pavers('c39585')
GREY = 'b4b3ac'
N = 24  # Chords in each rounded end. Both detail levels share them.

DECK, UPPER, BRIDGE = 9.22, 13.5, 17.07
LOW, HIGH = 2.2, 6.65          # Main floor openings
WEST, EAST = -14., 16.         # Five open bays, centred on the flagstaff


class Hull:
    """A long plan with two semicircular ends, anticlockwise from the south-east."""
    def __init__(self, west, east, y, r):
        self.w, self.e, self.y, self.r = west, east, y, r

    def at(self, end, t, out=0):
        """A point on the chords of one end. t runs from 0 to N."""
        def corner(k):
            a = (-pi/2 if end == 'e' else pi/2) + pi*k/N
            return ((self.e if end == 'e' else self.w)+(self.r+out)*cos(a), self.y+(self.r+out)*sin(a))
        k = min(N-1, floor(t))
        (x, y), (u, v) = corner(k), corner(k+1)
        return (x+(u-x)*(t-k), y+(v-y)*(t-k))

    def arc(self, end, a, b, out=0):
        return [self.at(end, t, out) for t in [a, *(k for k in range(N+1) if a+1e-6 < k < b-1e-6), b]]

    def ring(self, out=0):
        return self.arc('e', 0, N, out)+self.arc('w', 0, N, out)

    def north(self, a, b, out=0):
        """Straight north wall, east to west."""
        return [(b, self.y+self.r+out), (a, self.y+self.r+out)]

    def south(self, a, b, out=0):
        return [(a, self.y-self.r-out), (b, self.y-self.r-out)]


MAIN = Hull(-29.2, 31.25, .2, 8.55)
SECOND = Hull(-10.8, 12.6, .3, 6.7)


def strip(m, path, lo, hi, paint):
    for a, b in zip(path, path[1:]):
        m.quad((*a, lo), (*b, lo), (*b, hi), (*a, hi), paint)


def between(m, inner, outer, z, paint, down=False):
    """A flat shelf between two matching paths."""
    for a, b, c, d in zip(inner, inner[1:], outer[1:], outer):
        q = [(*d, z), (*c, z), (*b, z), (*a, z)]
        m.quad(*(q[::-1] if down else q), paint)


def frames(m, path, lo, hi, rows, posts):
    """Ship-like glazing: strong horizontal bars and a few uprights."""
    for i in range(rows+1):
        z = lo+(hi-lo)*i/rows
        strip(m, path, z-.045, z+.045, FRAME)
    for x, y, u, v in posts:
        strip(m, [(x-.05*u, y-.05*v), (x+.05*u, y+.05*v)], lo, hi, FRAME)


def flat(m, face, a, b, lo, hi, cols, rows, on=()):
    """Glazing on a straight wall. face is Hull.north or Hull.south."""
    for i in range(cols):
        s, t = a+(b-a)*i/cols, a+(b-a)*(i+1)/cols
        strip(m, face(s, t, .05), lo, hi, LIT if i in on else DARK)
    if m.detail:
        way = -1 if face(0, 1)[0][0] == 1 else 1
        y = face(0, 1, .09)[0][1]
        frames(m, face(a, b, .09), lo, hi, rows,
               [(a+(b-a)*i/cols, y, way, 0) for i in range(cols+1)])


def curve(m, hull, end, a, b, lo, hi, cols, rows, on=()):
    for i in range(cols):
        s, t = a+(b-a)*i/cols, a+(b-a)*(i+1)/cols
        strip(m, hull.arc(end, s, t, .05), lo, hi, LIT if i in on else DARK)
    if m.detail:
        posts = []
        for i in range(cols+1):
            t = a+(b-a)*i/cols
            angle = (-pi/2 if end == 'e' else pi/2)+pi*t/N
            posts.append((*hull.at(end, t, .09), -sin(angle), cos(angle)))
        frames(m, hull.arc(end, a, b, .09), lo, hi, rows, posts)


def deck(m, hull, z, paint):
    """White coping with the roof surface just inside it."""
    outer, inner = hull.ring(), hull.ring(-.38)
    m.cap(inner, z, paint)
    between(m, inner+inner[:1], outer+outer[:1], z+.16, WHITE)
    if m.detail:
        strip(m, (inner+inner[:1])[::-1], z, z+.16, TRIM)


def railing(m, path, z, step, loop=False):
    """Four slim rails between evenly spaced posts, as on a ship."""
    path = path+path[:1] if loop else path
    spans = [((b[0]-a[0])**2+(b[1]-a[1])**2)**.5 for a, b in zip(path, path[1:])]
    count = max(1, round(sum(spans)/step))
    gap, due, s, posts = sum(spans)/count, 0, 0, 0
    for a, b, length in zip(path, path[1:], spans):
        for h in (.3, .54, .78, 1.02):
            m.wire((*a, z+h), (*b, z+h), .032 if h > 1 else .022, STEEL)
        while length and posts < count+(not loop) and due <= s+length+1e-6:
            x, y = (a[j]+(b[j]-a[j])*(due-s)/length for j in (0, 1))
            m.beam((x, y, z), (x, y, z+1.04), .038, STEEL, 3)
            posts, due = posts+1, due+gap
        s += length


def main_floor(m):
    ring = MAIN.ring()
    top = DECK+.16
    # The north side is split around the open gallery.
    strip(m, ring[N+1:]+ring[:N+1], -3, top, WHITE)
    strip(m, MAIN.north(EAST, MAIN.e), -3, top, WHITE)
    strip(m, MAIN.north(MAIN.w, WEST), -3, top, WHITE)
    strip(m, MAIN.north(WEST, EAST), -3, LOW, WHITE)
    strip(m, MAIN.north(WEST, EAST), HIGH, top, WHITE)
    deck(m, MAIN, DECK, TILE)

    # Gallery behind five openings. Plain green stands in for the tiled wall.
    y, back = MAIN.y+MAIN.r, 4.1
    m.quad((WEST, back, LOW), (EAST, back, LOW), (EAST, y, LOW), (WEST, y, LOW), GREY)
    m.quad((WEST, y, HIGH), (EAST, y, HIGH), (EAST, back, HIGH), (WEST, back, HIGH), 'e6e0cd')
    strip(m, [(EAST, back), (WEST, back)], LOW, HIGH, GREEN)
    strip(m, [(WEST, back), (WEST, y)], LOW, HIGH, GREEN)
    strip(m, [(EAST, y), (EAST, back)], LOW, HIGH, GREEN)
    bay = (EAST-WEST)/5
    for i in range(1, 5):
        m.box(WEST+i*bay, y-.4, LOW, .8, .8, HIGH-LOW, WHITE, top=False, bottom=False)
    for i in range(5):
        x = WEST+(i+.5)*bay
        if i in (1, 2, 3):
            strip(m, [(x+1.5, back+.05), (x-1.5, back+.05)], LOW, LOW+3.1, LIT if i == 2 else DARK)
        if m.detail:
            m.wire((x, 6.6, HIGH), (x, 6.6, 5.95), .03, STEEL)
            m.column(x, 6.6, 5.7, .42, .26, lit('ffd9a0') if i in (0, 2, 3) else SAGE, 8, .42)
    if m.detail:
        for i in range(5):
            a, b = WEST+i*bay+.4*(i > 0), WEST+(i+1)*bay-.4*(i < 4)
            railing(m, [(b, y-.12), (a, y-.12)], LOW, 1.9)

    # Rounded glass ends: four broad windows apiece, a pier on the long axis.
    for end, on in (('e', {1: (1,), 2: (0, 1)}), ('w', {1: (2,), 3: (0,)})):
        for i in range(4):
            curve(m, MAIN, end, i*6+.45, i*6+5.55, LOW, HIGH, 3, 5, on.get(i, ()))
    flat(m, MAIN.north, 27.7, 29.6, LOW, HIGH, 1, 5)
    flat(m, MAIN.north, -27.6, -25.7, LOW, HIGH, 1, 5)

    # Beach Street: three tall windows, then three portholes, on each side.
    for side in (-1, 1):
        for i in range(3):
            x = 1+side*(9.1+i*1.65)
            flat(m, MAIN.south, x-.42, x+.42, 3.1, 6.95, 1, 4 if m.detail else 1,
                 (0,) if (side, i) in ((-1, 1), (1, 2)) else ())
            porthole(m, 1+side*(17.7+i*2.75), 5.35, (side, i) in ((1, 0), (-1, 2)))
        if m.detail:
            for k in range(3):
                strip(m, MAIN.south(1+side*15.1-.7, 1+side*15.1+.7, .05), 6.35+k*.24, 6.45+k*.24, '8f918b')
    if m.detail:
        # Paired string lines tie the openings together below the parapet.
        for z in (7.02, 7.3):
            loop = MAIN.ring(.055)
            strip(m, loop+loop[:1], z, z+.09, TRIM)
        railing(m, MAIN.ring(-.18), DECK+.16, 2.6, True)


def porthole(m, x, z, on):
    y, n = MAIN.y-MAIN.r, 14 if m.detail else 8
    def ring(r, out):
        return [(x+r*cos(2*pi*i/n), y-out, z+r*sin(2*pi*i/n)) for i in range(n)]
    pane, rim = ring(.76, .06), ring(.95, .12)
    for i in range(1, n-1):
        m.tri(pane[0], pane[i], pane[i+1], LIT if on else DARK)
    if m.detail:
        for i in range(n):
            j = (i+1) % n
            m.quad(pane[i], rim[i], rim[j], pane[j], TRIM)


def promenade(m):
    """Bay entrance under the long, thin ledge."""
    lo, hi, a, b, r = 1.3, 1.92, -27.2, 29.2, .8
    y, out = MAIN.y+MAIN.r, 10.4
    def corner(x, start):
        return [(x+r*cos(start+pi*k/8), out-r+r*sin(start+pi*k/8)) for k in range(0, 5, 1 if m.detail else 4)]
    edge = [(b, y), *corner(b-r, 0), *corner(a+r, pi/2), (a, y)]
    strip(m, edge, lo, hi, WHITE)
    m.cap(edge, hi, TRIM)
    m.cap(edge[::-1], lo, SAGE)
    # Three glazed bays each side of the doors, over green tile.
    for side in (-1, 1):
        for i in range(3):
            c = 1+side*(7.1+i*7.1)
            # Keep every vertex off z = 0 +- .1, which the map drops to the terrain.
            strip(m, MAIN.north(c-3, c+3, .06), -2.6, -.3, SAGE)
            flat(m, MAIN.north, c-3, c+3, -.22, 1.12, 8 if m.detail else 1, 1,
                 () if not m.detail else {(1, 0): (2, 3, 4), (-1, 1): (5, 6)}.get((side, i), ()))
            if m.detail:
                x = 1+side*(3.55+i*7.1)
                m.box(x, y+.17, -3, .5, .34, 4.3, WHITE, top=False, bottom=False)
    flat(m, MAIN.north, -1.9, 3.9, -2.6, 1.12, 6 if m.detail else 1, 1, (2, 3) if m.detail else ())
    if m.detail:
        flat(m, MAIN.north, 25.75, 28.35, -2.6, 1.12, 4, 1)
        # Clock on the ledge, between two grilles.
        w = m.wall((3, out), (-1, out))
        for s in (.75, 3.25):
            w.panel(s, lo+.12, 1.1, .38, 'a9aca5', .04)
        w.clock(2, 1.68, .5, .06, face=metal('28425c'), ink='f3f0e7', hour=2, minute=43)


def beach_street(m):
    """Slate entrance, left without its carved artwork."""
    y = MAIN.y-MAIN.r
    for half, top, deep in ((8.2, 5., .2), (7.1, 6., .32), (6., 6.75, .46)):
        m.box(1, y-deep/2, -1, half*2, deep, top+1, SLATE, bottom=False)
    a, b, out, r = -5.4, 7.5, 1.55, 1.1
    n = 4 if m.detail else 2
    def corner(x, start):
        return [(x+r*cos(start+pi/2*k/n), y-out+r+r*sin(start+pi/2*k/n)) for k in range(n+1)]
    edge = [(a, y), *corner(a+r, pi), *corner(b-r, -pi/2), (b, y)]
    strip(m, edge, 6.7, 8.32, '5b6a65')
    m.cap(edge, 8.32, GREY)
    m.cap(edge[::-1], 6.7, GREEN)
    front = Hull(0, 0, y-.46, 0)
    flat(m, front.south, -1.7, 3.7, 2.45, 6.45, 3, 1, (1,))
    if m.detail:
        strip(m, front.south(-1.7, 3.7, .1), 4.85, 5.0, FRAME)
        for s in range(3):
            x = -.8+s*1.8
            strip(m, front.south(x-.03, x+.03, .1), 2.45, 4.9, FRAME)
    # Steps reach down to the smoothed map ground.
    for i in range(5):
        m.box(1, y-.9-i*.18, -1, 8.4+i*.5, 1.8+i*.36, 3.42-i*.32, 'c9c8c0' if i % 2 else 'd3d1c8', bottom=False)
    # The fabric awning wraps the south-east door.
    canvas = '587568'
    near, far = MAIN.arc('e', 1, 8.5, .03), MAIN.arc('e', 1, 8.5, 1.5)
    strip(m, [near[0], *far, near[-1]], 5.5, 6.9, canvas)
    between(m, near, far, 6.9, canvas)
    between(m, near, far, 5.5, canvas, True)


def second_floor(m):
    ring = SECOND.ring()
    strip(m, ring+ring[:1], DECK, UPPER+.16, WHITE)
    deck(m, SECOND, UPPER, TILE)
    lo, hi = DECK+.35, 11.95
    for i, x in enumerate((-6.1, .95, 8.)):
        flat(m, SECOND.north, x-3.1, x+3.1, lo, hi, 3, 3, (1,) if i == 2 else ())
    curve(m, SECOND, 'w', .5, 11.5, lo, hi, 4, 3, (1,))
    curve(m, SECOND, 'w', 12.5, 23.5, lo, hi, 4, 3)
    curve(m, SECOND, 'e', .5, 6.4, lo, hi, 2, 3, (0,))
    curve(m, SECOND, 'e', 17.8, 23.5, lo, hi, 2, 3)
    # Lower solarium to the east, with a grey roof.
    lobe = Hull(18, 21.65, .15, 4.15)
    path = lobe.south(17.2, 21.65)[:1]+lobe.arc('e', 0, N)+[(17.2, 4.3)]
    strip(m, path, DECK, 13.32, WHITE)
    m.cap(path, 13.3, GREY)
    curve(m, lobe, 'e', .5, 11, lo, hi, 4, 3, (2,))
    flat(m, lobe.south, 19.2, 21.4, lo, hi, 1, 3)
    if not m.detail:
        return
    for x in (-4.7, 6.7):
        for k in range(3):
            strip(m, SECOND.south(x-.75, x+.75, .05), 11.65+k*.26, 11.77+k*.26, '8f918b')
    railing(m, SECOND.ring(-.18), UPPER+.16, 2.6, True)
    # Fluted lamp brackets on the bay side.
    for x in (-2.55, 4.45):
        m.column(x, 7.1, 12.45, .14, .95, WHITE, 8, .72, TRIM)
        for dx in (-.35, .35):
            lamp(m, x+dx, 7.15, 13.4)


def lamp(m, x, y, z):
    m.beam((x, y, z), (x, y, z+.35), .05, STEEL, 3)
    m.ellipsoid(x, y+.05, z+.3, .28, .24, .5, STEEL, 6, 4)


def cowl(m, x, y, z, way):
    """Ship's funnel vent, turned away from the wall."""
    m.column(x, y, z, .3, 1.35, WHITE, 8, cap=False)
    m.beam((x, y-.25*way, z+1.4), (x, y+.38*way, z+1.62), .34, WHITE, 8, .5)
    m.beam((x, y+.385*way, z+1.62), (x, y+.40*way, z+1.625), .4, '4a5254', 8, .01)


def bridge(m):
    plan = Hull(-.2, 2.2, .2, 5.05)
    ring = plan.ring()
    strip(m, ring+ring[:1], UPPER, BRIDGE+.16, WHITE)
    deck(m, plan, BRIDGE, GREY)
    lo, hi = 14.25, 15.6
    curve(m, plan, 'e', 14, 23.5, lo, hi, 4, 2)
    curve(m, plan, 'w', .5, 10, lo, hi, 4, 2, (1,))
    # Tall staff at the surveyed centre, with a yard and four small masts.
    m.beam((1, .2, BRIDGE), (1, .2, 28.9), .13, WHITE, 6 if m.detail else 4, .06)
    if not m.detail:
        return
    m.beam((-.7, .2, 24.6), (2.7, .2, 24.6), .05, WHITE, 4)
    for x in (-.7, 2.7):
        m.wire((x, .2, 24.6), (1, .2, 26.9), .018, STEEL)
        m.wire((x, .2, 24.6), (1, .2, BRIDGE+.4), .018, STEEL)
    m.column(1, .2, BRIDGE, .75, .35, WHITE, 10, .6)
    for x in (-3, 5):
        for y in (-2.3, 2.7):
            m.beam((x, y, BRIDGE), (x, y, 20.6), .05, WHITE, 4, .03)
    for x in (-1.1, 0, 2, 3.1):
        lamp(m, x, 4.75, BRIDGE+.16)


def build(m):
    main_floor(m)
    promenade(m)
    beach_street(m)
    second_floor(m)
    bridge(m)
    if m.detail:
        for x, y, z, way in ((-6.7, -7.45, DECK, -1), (8.8, -7.45, DECK, -1), (18.6, .4, 13.3, 1)):
            cowl(m, x, y, z, way)
        m.box(-27.3, -6.7, DECK, 1.3, 1.1, .9, GREY)
        m.box(-18.4, .2, DECK, .9, 1.4, .85, WHITE)
