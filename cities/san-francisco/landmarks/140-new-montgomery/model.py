"""140 New Montgomery. Local measurements in metres. See source.json.

-Y faces New Montgomery Street and +X faces the alley to the northwest. Tier
edges, tier heights and the 4 m storeys follow the laser survey.
"""
from math import cos, hypot, pi, sin
from art import ashlar, edges, glass, lit, metal, washed, window

PLACE = {'name': '140 New Montgomery',
 'at': [-122.40000546, 37.7866259],
 'angle': 135.853,
 'group': 'building',
 'order': 80,
 'view': [0, 0, 69, 17.45, 52, 254],
 'detail': 54,
 # Deliberately covers the light courts. The survey building's anchor lies in
 # one of them, so a mask that follows the notches leaves the old tower behind.
 'replace': [[[-24.5, -21.4], [24.5, -22.8], [24.5, 22.4], [9.2, 22.4], [9.2, 3.9], [-5.5, 3.9],
              [-5.5, -3.3], [-24.5, -3.3]]]}

STONE = ashlar('e8e2d5')      # pale speckled terra cotta
PANEL = ashlar('cdc7ba')      # recessed spandrels
TRIM = 'e6e0d3'
ORNAMENT = 'd9d3c6'
ROOF = metal('a9aaa6')
DARK = glass('40525e')
STRIP = glass('6b7980')         # distant windows and spandrels averaged
ROOM = window('536772')
CROWN = washed('e6e2d8')

FLOORS = [(11 + 4*k, 2.45, 0) for k in range(16)]              # sills 11 to 71 m
UPPER = [(75, 2.45, 0), (79, 2.45, 0), (83, 2.7, 1), (87.6, 4.1, 0)]
THIRD = [(96.2, 2.7, 1), (100.6, 4.1, 0), (106.3, 3, 1)]
ATTIC = [(113.1, 2.4, 1)]


def front(x, inset=0):
    """The New Montgomery frontage is 1.5 degrees out of square."""
    return (x, -21.8 - .027*x + inset)


COURT = [(9.4, -7.9), (5.2, -7.9), (5.2, 1.3), (-5.4, 1.3), (-5.4, -7.9), (-9, -7.9)]
# bottom, top, outline, rows, {outline edge: paired-window bays}
TIERS = [
    (0, 75, [front(-24.2), front(-18.8), front(17.9), front(24.2), (24.2, -16.2), (24.2, 16.8),
             (24.2, 22.4), (18, 22.4), (9.4, 22.4), *COURT, (-9, -3.4), (-24.2, -3.4), (-24.2, -15.6)],
     FLOORS, {0: 1, 1: 7, 2: 1, 3: 1, 4: 6, 5: 1, 6: 1, 7: 2, 8: 6, 11: 2, 15: 3, 16: 2, 17: 1}),
    (75, 94, [(-24.2, -15.6), (-18.8, -15.75), front(-18.8), front(17.9), (17.9, -16.03), (24.2, -16.2),
              (24.2, 16.8), (18, 16.8), (18, 22.4), (9.4, 22.4), *COURT, (-9, -3.4), (-24.2, -3.4)],
     UPPER, {2: 7, 5: 6, 8: 2, 9: 6, 12: 2, 16: 3, 17: 2}),
    (94, 112, [(-22.1, -15.7), (-18.6, -15.8), front(-18.6, 2.7), front(17.6, 2.7), (17.6, -16.1),
               (21.4, -16.2), (21.4, 16.6), (17.8, 16.6), (17.8, 20.6), (9.4, 20.6), *COURT,
               (-9, -3.4), (-22.1, -3.4)],
     THIRD, {2: 7, 5: 6, 8: 2, 9: 6, 12: 2, 16: 3, 17: 2}),
    (112, 117.3, [(-20.7, -14), front(-18.1, 4.8), front(17.3, 4.8), (20, -14.7), (20, 14.6), (18, 16.5),
                  (16.8, 18.9), (9.4, 18.9), *COURT, (-9, -3.4), (-20.7, -3.4)],
     ATTIC, {1: 7, 3: 6, 6: 2, 7: 5, 14: 3, 15: 2}),
]
WELLS = [[(12.3, -.8), (16.8, -.8), (16.8, 14.6), (12.3, 14.6)],
         [(-17.2, -13), (-6.6, -13), (-6.6, -8.6), (-17.2, -8.6)]]


class Face:
    """One flat wall. t runs along it in metres and out is away from it."""
    def __init__(self, m, a, b):
        self.m, self.a = m, a
        self.length = hypot(b[0]-a[0], b[1]-a[1])
        self.u = ((b[0]-a[0])/self.length, (b[1]-a[1])/self.length)

    def at(self, t, z, out=0):
        (x, y), (u, v) = self.a, self.u
        return (x + t*u + out*v, y + t*v - out*u, z)

    def pane(self, t, w, z, h, paint, out=.06):
        self.m.quad(self.at(t-w/2, z, out), self.at(t+w/2, z, out),
                    self.at(t+w/2, z+h, out), self.at(t-w/2, z+h, out), paint)

    def arched(self, t, w, z, h, paint, out=.06):
        k = w*.36
        self.pane(t, w, z, h-k, paint, out)
        self.m.quad(self.at(t-w/2, z+h-k, out), self.at(t+w/2, z+h-k, out),
                    self.at(t+w*.22, z+h, out), self.at(t-w*.22, z+h, out), paint)

    def rib(self, lo, hi, z, top, out, paint):
        """A pier without its hidden back and foot. Give its two edges."""
        p = self.at
        self.m.quad(p(lo, z, out), p(hi, z, out), p(hi, top, out), p(lo, top, out), paint)
        self.m.quad(p(lo, z), p(lo, z, out), p(lo, top, out), p(lo, top), paint)
        self.m.quad(p(hi, z, out), p(hi, z), p(hi, top), p(hi, top, out), paint)
        self.m.quad(p(lo, top), p(lo, top, out), p(hi, top, out), p(hi, top), paint)


def occupied(tier, side, row, col):
    """The same scattered rooms at both levels of detail."""
    n = (tier*7919 + side*3571 + row*1933 + (col//2)*877 + 1289) & 0xffff
    n = (n ^ (n >> 7))*40503 & 0xffff
    n = (n ^ (n >> 5))*30011 & 0xffff
    return (n >> 4) % 100 < 15 and not (n >> 11) % 3 == col % 2


def facade(m, tier, side, a, b, lo, hi, rows, bays):
    f = Face(m, a, b)
    pitch = f.length/bays
    wide = min(1.4, pitch*.27)
    gap = pitch*.20                                   # window axis from the bay centre
    # A lower neighbour stands against the end of the long wing.
    buried = tier == 0 and side in (6, 7)
    street = tier == 0 and side in (0, 1, 2, 3, 4, 5, 16, 17)
    seen = [r for r in rows if not buried or r[0] > 26]
    for col in range(2*bays):
        bay = col//2
        t = (bay + .5)*pitch + (gap if col % 2 else -gap)
        entrance = tier == 0 and side == 1 and bay == 3
        if not m.detail:
            start = 17 if entrance else seen[0][0]
            f.pane(t, wide*.86, start, seen[-1][0] + seen[-1][1] - start, STRIP, .08)
        for row, (z, h, arch) in enumerate(rows):
            if (z, h, arch) not in seen or entrance and z < 18:
                continue
            on = occupied(tier, side, row, col)
            if m.detail:
                (f.arched if arch else f.pane)(t, wide, z, h, ROOM if on else DARK)
            elif on:
                f.pane(t, wide, z, h, ROOM, .3)
        if street and not entrance:
            f.pane(t, wide, 1.6, 7.4, DARK, .06 if m.detail else .08)
    if not m.detail:
        return
    foot = 26 if buried else lo
    half = (pitch - 2*gap - wide)/2
    for bay in range(bays + 1):                       # broad piers between bays
        t = bay*pitch
        f.rib(max(0, t-half), min(f.length, t+half), foot, hi + .25, .42, STONE)
    for bay in range(bays):                           # slim pier inside each pair
        t = (bay + .5)*pitch
        z = 20 if tier == 0 and side == 1 and bay == 3 else foot
        f.rib(t-gap+wide/2, t+gap-wide/2, z, hi - .5, .3, STONE)
        if tier:                                      # flared terra cotta finials
            for s in (-1, 1):
                x, y, _ = f.at(t + s*gap, 0, .3)
                m.column(x, y, hi - 2.2, .2, 2.1, ORNAMENT, 5, .5, False)
                m.column(x, y, hi - .1, .5, .75, ORNAMENT, 5, .24)
    if street:
        for bay in range(bays):
            if side == 1 and bay == 3:
                continue
            t = (bay + .5)*pitch
            f.pane(t, 2*gap + wide, 14, .5, TRIM, .36)


def entrance(m):
    """The tall arched portal with a plain round boss over it."""
    f = Face(m, front(-18.8), front(17.9))
    t, r, spring = f.length/2, 2.85, 8.6
    n = 10 if m.detail else 6
    def arc(radius, i, out):
        a = pi*i/n
        return f.at(t + radius*cos(a), spring + radius*sin(a), out)
    f.pane(t, 2*r, .15, spring - .15, glass('5a4a38'), .5)
    for i in range(n):
        m.tri(f.at(t, spring, .5), arc(r, i, .5), arc(r, i+1, .5), glass('5a4a38'))
        m.quad(arc(r, i, .62), arc(r+.75, i, .62), arc(r+.75, i+1, .62), arc(r, i+1, .62), TRIM)
    for s in (-1, 1):
        f.pane(t + s*(r+.375), .75, 0, spring, TRIM, .62)
    f.pane(t, 1.9, .2, 2.7, lit('ffd49a'), .56)
    if m.detail:
        for k in (-3, -2, -1, 0, 1, 2, 3):
            top = spring + (r*r - (k*.7)**2)**.5
            f.pane(t + k*.7, .13, 3.1, top - 3.1, TRIM, .58)
        for z in (3.1, 5.4, 7.7):
            f.pane(t, 2*r, z, .16, TRIM, .6)
        for i in range(12):
            a, b = 2*pi*i/12, 2*pi*(i+1)/12
            m.tri(f.at(t, 15.7, .75), f.at(t + 1.5*cos(a), 15.7 + 1.5*sin(a), .62),
                  f.at(t + 1.5*cos(b), 15.7 + 1.5*sin(b), .62), TRIM)


def eagle(m, f, t):
    """A perched bird in a few folded planes: perch, breast, head, half-open wings."""
    x, y, _ = f.at(t, 0, .6)
    m.column(x, y, 122.7, .12, 1.7, CROWN, 5, .5, False)
    m.column(x, y, 124.4, .5, 1.7, CROWN, 6, .74, False)
    m.column(x, y, 126.1, .74, 1.5, CROWN, 6, .34, False)
    m.column(x, y, 127.6, .34, .85, CROWN, 5, .24)
    m.beam(f.at(t, 128.15, .8), f.at(t, 127.95, 1.45), .17, CROWN, 4, .04)
    for s in (-1, 1):
        wing = [f.at(t + s*u, z, out) for u, z, out in
                ((.3, 127.4, .75), (.42, 124.7, .7), (1.05, 125.3, .38), (1.2, 128.9, .4), (.82, 129.1, .5))]
        for a, b in zip(wing[1:], wing[2:]):
            m.tri(wing[0], a, b, CROWN)
            m.tri(wing[0], b, a, CROWN)


def crown(m):
    ring = [(-5.4, -9.4), (5.2, -9.4), (5.2, 1.3), (-5.4, 1.3)]
    m.prism(ring, 117.3, 128, CROWN, ROOF)
    for a, b in edges(ring):
        f = Face(m, a, b)
        mid = f.length/2
        for s in (-1, 1):
            f.pane(mid + s*1.25, 1.15, 118.6, 3.2, DARK, .08)
        if m.detail:
            for lo, hi in ((0, 1.1), (1.9, 2.7), (f.length-2.7, f.length-1.9), (f.length-1.1, f.length)):
                f.rib(lo, hi, 117.3, 128.7, .3, CROWN)
            f.rib(mid-.28, mid+.28, 117.3, 128.5, .3, CROWN)
            for s in (-1, 1):
                eagle(m, f, mid + s*1.25)
    m.column(-.1, -4.2, 128, 1.45, 3.1, TRIM, 8, 1.3, ROOF)
    m.beam((-.1, -4.2, 131), (-.1, -4.2, 147.4), .11, TRIM, 4, .06)


def roofscape(m):
    """Sunken plant wells inside the broad roof walk."""
    for ring in WELLS:
        m.cap(ring, 113.4, metal('80858a'))
        m.sides(ring[::-1], 113.4, ring[::-1], 117.3, PANEL)
    m.box(11.9, -3.8, 117.3, 4.8, 4.6, 3.6, PANEL, top=ROOF, bottom=False)
    if m.detail:
        gear = metal('c5c8c7')
        m.box(14.5, 3.6, 113.4, 3.2, 3.6, 4.3, gear, bottom=False)
        for y in (7.6, 11.2):
            m.box(14.5, y, 113.4, 2.9, 2.5, 2, gear, bottom=False)
            m.column(14.5, y, 115.4, .9, .35, metal('62696e'), 8)
        for x in (-14.9, -11.9, -8.9):
            m.box(x, -10.8, 113.4, 2.3, 3, 3.6, gear, bottom=False)
            m.column(x, -10.8, 117, .85, .35, metal('62696e'), 8)


def build(m):
    for tier, (lo, hi, ring, rows, bays) in enumerate(TIERS):
        m.sides(ring, lo if lo else -3, ring, hi, PANEL if m.detail else STONE)
        m.cap(ring, hi, ROOF, WELLS if tier == 3 else ())
        for side, (a, b) in enumerate(edges(ring)):
            if side in bays:
                facade(m, tier, side, a, b, lo, hi, rows, bays[side])
    entrance(m)
    crown(m)
    roofscape(m)
