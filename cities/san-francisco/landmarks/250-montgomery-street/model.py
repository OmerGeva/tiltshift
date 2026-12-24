"""250 Montgomery Street. Original geometry in local metres. See source.json."""
from art import glass, metal, window

PLACE = dict(
    name='250 Montgomery Street', at=[-122.402309, 37.791697], angle=9.1,
    group='building', view=[0, 0, 40, 19.0, 44, 128], detail=54,
    replace=[[[-7.9, -17.7], [10.6, -17.7], [11.4, -14.4], [11.4, 17.1], [8.3, 17.6],
              [-7.8, 17.5], [-10.4, 17.1], [-10.8, 10.7], [-10.8, -14.7], [-7.9, -14.8]]])

STONE, PIER, TRIM, SHADE = 'e8dfd0', 'f0e8db', 'f3ecdf', 'cbbfad'
DECK, PAVED = 'aaa9a2', 'c9bfb0'
MARBLE = '41705e'
DARK, SHOP = glass('303c47'), glass('41545c')
ROOM, STORE = window('5c6b70'), window('77807a')

# Three stacked outlines: corner terraces, stepped shoulders and the arched top.
LOW = [(-8.1, -17.85), (10.65, -17.85), (10.65, -14.8), (10.95, -14.8), (10.95, 17.2),
       (-10.4, 17.2), (-10.4, -14.8), (-8.1, -14.8)]
MID = [(-8.1, -17.85), (10.65, -17.85), (10.65, -14.8), (10.95, -14.8), (10.95, 14.5),
       (8.3, 14.5), (8.3, 17.2), (-7.8, 17.2), (-7.8, 14.5), (-10.4, 14.5),
       (-10.4, -12.3), (-8.1, -12.3)]
TOP = [(-5.2, -16.9), (8.9, -16.9), (8.9, -10.2), (10.95, -10.2), (10.95, 12.4), (-8, 12.4),
       (-8, 11), (-10.4, 11), (-10.4, -8.6), (-8.4, -8.6), (-8.4, -10.2), (-5.2, -10.2)]
WELL = [(-4, -15.4), (3, -15.4), (3, -11.5), (-4, -11.5)]
SILLS = [12.0] + [15.9 + 3.96*i for i in range(8)] + [47.55, 51.5, 55.5]


class Side:
    """A facade. s runs rightward as seen from the street, o is outward."""
    def __init__(self, m, normal, plane):
        self.m, self.n, self.p = m, normal, plane

    def at(self, s, z, o):
        a, b = self.n
        return (a*(self.p+o) - b*s, b*(self.p+o) + a*s, z)

    def pane(self, s, z, w, h, tint, o=.09):
        self.m.quad(self.at(s-w/2, z, o), self.at(s+w/2, z, o),
                    self.at(s+w/2, z+h, o), self.at(s-w/2, z+h, o), tint)

    def slab(self, s, z, w, h, o, tint, bottom=True, top=True):
        a, b, t, q = s-w/2, s+w/2, z+h, self.at
        self.m.quad(q(a, z, o), q(b, z, o), q(b, t, o), q(a, t, o), tint)
        self.m.quad(q(b, z, o), q(b, z, 0), q(b, t, 0), q(b, t, o), tint)
        self.m.quad(q(a, z, 0), q(a, z, o), q(a, t, o), q(a, t, 0), tint)
        if top:
            self.m.quad(q(a, t, o), q(b, t, o), q(b, t, 0), q(a, t, 0), tint)
        if bottom:
            self.m.quad(q(a, z, 0), q(b, z, 0), q(b, z, o), q(a, z, o), tint)

    def disc(self, s, z, r, o, tint):
        p = [(0, 1), (-.71, .71), (-1, 0), (-.71, -.71), (0, -1), (.71, -.71), (1, 0), (.71, .71)]
        p = [self.at(s+u*r, z+v*r, o) for u, v in p]
        for i in range(1, 7):
            self.m.tri(p[0], p[i], p[i+1], tint)


def occupied(face, bay, floor):
    return (face*47 + bay*29 + floor*61 + bay*floor*13 + floor*floor*7) % 17 < 4


def parapet(m, a, b, z, top, tint):
    """Straight coping, inward of a counterclockwise edge."""
    (x, y), (u, v) = a, b
    if abs(x-u) < .01:
        inward = -.18 if v > y else .18
        m.box(x+inward, (y+v)/2, z, .36, abs(v-y), top-z, tint, bottom=False)
    else:
        inward = .18 if u > x else -.18
        m.box((x+u)/2, y+inward, z, abs(u-x), .36, top-z, tint, bottom=False)


def ends(m, f, k, s, width, base=True):
    """Punched windows in the plain corner strips."""
    for floor, z in enumerate(SILLS):
        if m.detail:
            f.pane(s, z-.18, width+.4, 2.6, SHADE, .05)
        f.pane(s, z, width, 2.25, ROOM if occupied(k, 11 + (s > 0), floor) else DARK)
    if base:
        f.pane(s, .6, 1.65, 5.5, STORE if s > 0 else SHOP)
        f.pane(s, 7.2, 1.65, 2.8, SHOP)


def facade(m, f, k, piers, arch=None, entry=None):
    # arch is the pier where the six-bay top window begins.
    first = 99 if arch is None else arch
    left, right = piers[0], piers[-1]
    width, middle = right-left, (left+right)/2
    for z, h, o in ((45.35, .9, .78), (15.0, .65, .66), (11.5, .3, .5)):
        f.slab(middle, z, width+.8, h, o, TRIM)
    for i, s in enumerate(piers):
        fin = first < i < first+6
        crown = i in (first, first+6)
        f.slab(s, 46.25, .82, (69.0 if crown else 63.0 if fin else 63.55)-46.25, .42, PIER, bottom=False)
        if fin:
            f.slab(s, 63.0, .5, .9, .3, TRIM, bottom=False)
        f.slab(s, 15.65, .62, 29.7, .32, PIER, bottom=False, top=False)
        f.slab(s, 11.8, .9, 3.2, .4, PIER, bottom=False, top=False)
        if i == entry:
            f.slab(s, 10, .95, 1.5, .4, PIER, top=False)
            continue
        f.slab(s, 6.4, 1.05, 5.1, .46, PIER, top=False)
        f.slab(s, 4.0, .66, 2.4, .32, TRIM, top=False)
        if m.detail:
            f.slab(s, 45.05, .52, 1.75, .98, TRIM)
            f.slab(s, 39.9, .48, 1.0, .6, TRIM)
            f.slab(s, 14.4, .5, 1.5, .82, TRIM)
            f.slab(s, 11.0, .5, 1.1, .7, TRIM)
    for i, (a, b) in enumerate(zip(piers, piers[1:])):
        s = (a+b)/2
        for floor, z in enumerate(SILLS):
            tint = ROOM if occupied(k, i, floor) else DARK
            if 1 <= floor <= 8:
                if m.detail:
                    f.pane(s-.57, z, .68, 2.25, tint)
                    f.pane(s+.57, z, .68, 2.25, tint)
                    f.slab(s, z-.45, .26, 2.95, .16, PIER, bottom=False, top=False)
                else:
                    f.pane(s, z, 1.36, 2.25, tint)
            else:
                w = 1.4 if not floor else 1.65
                if m.detail:
                    f.pane(s, z-.18, w+.32, 2.6, SHADE, .05)
                f.pane(s, z, w, 2.6 if not floor else 2.25, tint)
                if m.detail and floor:
                    f.pane(s, z, .07, 2.25, '4d5558', .13)
        if not first <= i < first+6:
            f.pane(s, 59.2, 1.65, 2.75, ROOM if occupied(k, i, 13) else DARK)
        if m.detail:
            f.disc(s, 10.75, .46, .1, SHADE)
            f.disc(s, 10.75, .34, .16, TRIM)
        if entry is not None and entry-1 <= i <= entry:
            continue
        f.pane(s, .6, 1.8, 5.5, STORE if (i*5+k) % 4 == 1 else SHOP)
        f.pane(s, 7.2, 1.8, 2.8, STORE if (i*3+k) % 5 == 2 else SHOP)
        if m.detail:
            f.pane(s, 3.6, 1.8, .12, '2e4a40', .13)
    if entry is not None:
        s = piers[entry]
        f.pane(s, .05, 4.5, 5.7, glass('2b383a'))
        f.pane(s, 7.2, 4.5, 2.6, STORE)
        f.pane(s, .05, 1.9, 2.7, STORE, .14)
    if arch is not None:
        a, b = piers[first], piers[first+6]
        n = 12
        curve = [(a+(b-a)*i/n, 67.1-1.8*(2*i/n-1)**2) for i in range(n+1)]
        for (s, z), (t, q) in zip(curve, curve[1:]):
            m.quad(f.at(s, 59.1, .06), f.at(t, 59.1, .06), f.at(t, q, .06), f.at(s, z, .06), DARK)
            m.quad(f.at(s, z, .42), f.at(t, q, .42), f.at(t, 69, .42), f.at(s, 69, .42), PIER)
            m.quad(f.at(s, z, 0), f.at(t, q, 0), f.at(t, q, .42), f.at(s, z, .42), SHADE)
        m.quad(f.at(a, 69, .42), f.at(b, 69, .42), f.at(b, 69, 0), f.at(a, 69, 0), PIER)
        for i in range(first, first+6):
            s = (piers[i]+piers[i+1])/2
            for floor, z, h in ((13, 59.3, 2.8), (14, 63.0, 2.2)):
                if occupied(k, i, floor):
                    f.pane(s, z, 1.8, h, ROOM, .11)
            if m.detail:
                f.pane(s, 59.1, .09, 6.2, '56636b', .17)
        f.pane((a+b)/2, 62.3, b-a, .3, '56636b', .17)


def build(m):
    # Green stone base and precast shaft.
    m.sides(LOW, -3, LOW, 10.2, MARBLE)
    m.sides(LOW, 10.2, LOW, 58.8, STONE)
    for x, y, w, d in ((-9.1, 15.85, 2.6, 2.7), (9.62, 15.85, 2.66, 2.7), (-9.25, -13.55, 2.3, 2.5)):
        m.box(x, y, 58.65, w, d, .16, PAVED, bottom=False)
    m.sides(MID, 58.8, MID, 62.9, STONE)
    m.cap(MID, 62.9, PAVED)
    m.sides(TOP, 62.9, TOP, 68.2, STONE)
    m.cap(TOP, 68.2, DECK, [WELL])
    m.sides(WELL[::-1], 66.9, WELL[::-1], 68.2, SHADE)
    m.cap(WELL, 66.9, '8e918f')

    # Copings follow only the exposed edges of each step.
    for a, b in ((LOW[4], (8.3, 17.2)), ((-7.8, 17.2), LOW[5]), ((10.95, 14.5), LOW[4]),
                 (LOW[5], (-10.4, 14.5)), ((-10.4, -12.3), LOW[6]), (LOW[6], LOW[7])):
        parapet(m, a, b, 58.8, 59.65, TRIM)
    for a, b in ((MID[0], MID[1]), (MID[1], MID[2]), ((10.95, -14.8), (10.95, -10.2)),
                 ((10.95, 12.4), MID[4]), (MID[4], MID[5]), (MID[5], MID[6]), (MID[6], MID[7]),
                 (MID[7], MID[8]), (MID[8], MID[9]), (MID[9], (-10.4, 11)),
                 ((-10.4, -8.6), MID[10]), (MID[10], MID[11]), (MID[11], MID[0])):
        parapet(m, a, b, 62.9, 63.6, TRIM)
    for a, b in zip(TOP, TOP[1:]+TOP[:1]):
        parapet(m, a, b, 68.2, 69.0, TRIM)
    for x, y in ((-10.12, 16.92), (10.67, 16.92), (-8.1, 16.92), (8.6, 16.92),
                 (-10.12, 14.8), (10.67, 14.8), (-10.12, -14.52), (-10.12, -12.6)):
        m.box(x, y, 58.8, .54, .54, 1.15, TRIM, bottom=False)

    west = Side(m, (-1, 0), 10.4)
    east = Side(m, (1, 0), 10.95)
    north = Side(m, (0, 1), 17.2)
    facade(m, west, 0, [-13.75+3.08*i for i in range(9)], 1, 6)
    facade(m, east, 1, [-14.03+3.07*i for i in range(10)], 2)
    facade(m, north, 2, [-8.0+3.07*i for i in range(6)])
    ends(m, west, 3, -15.55, 1.75)
    ends(m, west, 4, 12.9, 1.45)
    ends(m, north, 5, -9.7, 1.1)
    ends(m, north, 6, 9.0, 1.1)
    ends(m, east, 7, 15.4, 1.5)

    # White corner posts step down over the marble.
    for x, y in ((-9.95, 16.75), (10.5, 16.75), (-9.95, -14.35)):
        m.box(x, y, 6.2, 1.15, 1.15, 5.6, PIER)

    # Top-floor terrace doors. No windows were found on the south party wall.
    back = Side(m, (0, 1), 12.4)
    for i in range(5):
        back.pane(-6.4+3.07*i, 63.15, 2.0, 2.5, ROOM if i in (1, 4) else DARK)

    if m.detail:
        for f, a, b in ((west, -17.2, 14.8), (east, -14.0, 17.2), (north, -10.95, 10.4)):
            for z in SILLS[1:]:
                f.pane((a+b)/2, z-.95, b-a, .1, SHADE, .09)

    # Rooftop plant, simplified but at the same heights in both versions.
    unit, dark = metal('b8bbb6'), metal('858b8b')
    m.box(0, -10.0, 68.2, 3, 2.1, 2.25, unit, bottom=False)
    m.box(-1.8, -13.4, 66.9, 3.8, 3.4, .42, dark, bottom=False)
    m.box(-3.9, -1.9, 68.2, 1.2, 1.3, 3.7, unit, bottom=False)
    m.box(-2.6, -2.1, 68.2, 1.1, 1.8, 2.7, dark, bottom=False)
    m.box(-3.9, -1.9, 71.9, .3, .3, .6, dark, bottom=False)
    m.box(-9.0, 1.5, 68.2, 1.7, 5.6, 1.05, unit, bottom=False)
    for x, y, w, d, h in ((-2.1, 7.1, 1, 1.3, 2.05), (-3.2, -7.2, .9, .9, 1.9),
                          (1.5, .4, 1.8, 1.9, 1.1), (3.2, -4.1, 2.6, 1.0, 1.1),
                          (8, 0, 1.7, 1.8, .8), (4.3, -5.2, .35, .35, 3.1)):
        m.box(x, y, 68.2, w, d, h, unit, bottom=False)
