"""799 Market Street. Metres above local ground. See source.json.

+Y faces Market Street and -X faces Fourth Street before the turn in PLACE.
Both street walls start at the corner. On a Run, s goes along the wall away
from the start and o points out from the stone face.
"""
from math import cos, sin, pi, radians
from art import glass, metal, warm, window

PLACE = dict(name="799 Market Street", at=[-122.4052763, 37.7856538], angle=44.8,
             group="building", view=[-3, 2, 19, 18.3, 58, 82], detail=60,
             replace=[[(14.3, -26.2), (14.3, 26.1), (-13.4, 26.9), (-15.0, 25.0), (-14.4, 22.2), (-14.4, -26.2)]])

W, E, S, N = -15.15, 14.55, -26.55, 25.7   # stone faces
C, R = (-13.55, 24.3), 2.55                # corner bow
DEEP = .36                                 # glass behind the stone
BOW, ROOF, TOP = 10.1, 41.4, 42.8
SHOP = 5.1
FLOORS = [(11.4+5.03*i, 15.1+5.03*i) for i in range(5)]+[(36.5, 39.5)]
STONE, SHADE, PARTY = "e6e1d6", "cfc9bc", "d8d2c5"
FRAME, DARK = "e9ebe6", "2e3538"
PANE = glass("35696c")
AWNING, BLADE = "2c5fae", "27405f"
LAMPS = "b8a478", "a99a78", "c2ad82"


class Flip:
    """Reverses face winding, so a wall can be laid out from its other end."""
    def __init__(self, m):
        self.m, self.detail = m, m.detail

    def quad(self, a, b, c, d, tint):
        self.m.quad(d, c, b, a, tint)

    def tri(self, a, b, c, tint):
        self.m.tri(c, b, a, tint)


class Run:
    def __init__(self, m, a, d, out=None):
        self.m, self.a, self.d = m, a, d
        self.out = out or (d[1], -d[0])

    def pt(self, s, z, o=0):
        (x, y), (u, v), (i, j) = self.a, self.d, self.out
        return x+u*s+i*o, y+v*s+j*o, z

    def face(self, a, b, z, y, o, tint):
        self.m.quad(self.pt(a, z, o), self.pt(b, z, o), self.pt(b, y, o), self.pt(a, y, o), tint)

    def flat(self, a, b, z, back, out, tint, up=True):
        q = [self.pt(a, z, out), self.pt(b, z, out), self.pt(b, z, back), self.pt(a, z, back)]
        self.m.quad(*(q if up else q[::-1]), tint)

    def slab(self, a, b, z, y, back, out, tint, ends=True, under=True):
        p = self.pt
        self.face(a, b, z, y, out, tint)
        self.flat(a, b, y, back, out, tint)
        if under:
            self.flat(a, b, z, back, out, tint, False)
        if ends:
            self.m.quad(p(a, z, back), p(a, z, out), p(a, y, out), p(a, y, back), tint)
            self.m.quad(p(b, z, out), p(b, z, back), p(b, y, back), p(b, y, out), tint)

    def tier(self, start, end, openings, z, y):
        """Full-height piers left between openings, with their reveals."""
        p, at = self.pt, start
        for a, b in openings+[(end, end)]:
            if a-at > .01:
                self.face(at, a, z, y, 0, STONE)
            if b > a:
                self.m.quad(p(a, z, 0), p(a, z, -DEEP), p(a, y, -DEEP), p(a, y, 0), SHADE)
                self.m.quad(p(b, z, -DEEP), p(b, z, 0), p(b, y, 0), p(b, y, -DEEP), SHADE)
            at = b

    def fill(self, a, b, z, y, za=None, zb=None):
        """Stone between two windows. The lower edge can rise toward a pair."""
        za, zb, p = za or z, zb or z, self.pt
        self.m.quad(p(a, za), p(b, zb), p(b, y), p(a, y), STONE)
        self.flat(a, b, y, -DEEP, 0, STONE)
        if self.m.detail:
            self.m.quad(p(a, za, -DEEP), p(b, zb, -DEEP), p(b, zb), p(a, za), SHADE)


def occupied(seed, bay, row):
    return (bay*7+row*5+seed*3+bay*row) % 13 in (0, 4)


def lamp(bay, row):
    return window(LAMPS[(bay+row*2) % 3])


def sash(r, a, b, z, y, inner):
    """Pale frame with a high transom and an off-centre upright."""
    if r.m.detail:
        o, t = -DEEP+.1, y-1.12
        r.slab(a, b, t-.05, t+.07, -DEEP, o, FRAME, ends=False, under=False)
        s = a+(b-a)*(.3 if inner else .7)
        r.face(s-.045, s+.045, z, y, o-.02, FRAME)
        r.face(a, a+.08, z, y, o-.03, FRAME)
        r.face(b-.08, b, z, y, o-.03, FRAME)


def street(r, seed, end, corner, groups, single, shops, entry, blades):
    """One street wall. corner is where the bow meets the wall."""
    m = r.m
    pairs, upper = [], [(*single, 0)]
    for a, b, c, d in groups:
        upper += [(a, b, 1), (c, d, -1)]
        pairs.append((a, d))
    low = [(1.0, corner+.15, 1)]+upper
    cut = lambda items: [(a, b) for a, b, _ in items]
    r.tier(0, end, shops, -1.2, SHOP)
    r.tier(0, end, cut(low), SHOP, BOW)
    r.tier(corner, end, cut(upper), BOW, ROOF)
    for i, (a, b, turn) in enumerate(low):
        # The shallow arch is shared by both windows of a pair.
        def rise(z):
            return (z+(.42 if turn < 0 else 0 if turn else .2), z+(.42 if turn > 0 else 0 if turn else .2))
        r.fill(a, b, SHOP, 6.35)
        r.fill(a, b, 9.6, BOW if not i else FLOORS[0][0], *rise(9.55))
        if occupied(seed, i, 0):
            r.face(a+.12, b-.12, 6.45, 9.45, -DEEP+.04, lamp(i, 0))
        sash(r, a, b, 6.35, 9.6, turn > 0)
        if not i:
            continue
        for row, (z, y) in enumerate(FLOORS):
            if row < 5:
                r.fill(a, b, y, FLOORS[row+1][0])
            else:
                r.fill(a, b, y, ROOF, *rise(y))
            sash(r, a, b, z, y, turn > 0)
            if occupied(seed, i, row+1):
                r.face(a+.12, b-.12, z+.1, y-.12, -DEEP+.04, lamp(i, row))
    r.slab(corner, end, 11.18, 11.4, 0, .13, STONE, ends=False)

    for i, (a, b) in enumerate(shops):
        r.flat(a, b, SHOP, -DEEP, 0, SHADE, False)
        door = i == entry
        if door:
            r.face(a, b, 3.5, SHOP, -DEEP+.05, "5b5f5d")          # blank panel over the lobby
            r.face(a+1.5, b-1.5, .15, 3.3, -DEEP+.05, warm("d9bd8c"))
        else:
            r.face(a, b, -1.2, .45, -DEEP+.12, DARK)
            if (i+seed) % 3 != 1:
                r.face(a+.15, a+(b-a)*.48, .6, 3.25, -DEEP+.05, warm("cdb58a"))
            # Blank fabric awning with a rounded front.
            n = 4 if m.detail else 2
            arc = [(1.18*sin(pi/2*k/n), 3.85+1.2*cos(pi/2*k/n)) for k in range(n+1)]+[(1.18, 3.5)]
            p, u, v = r.pt, a+.02, b-.02
            for (o, z), (q, y) in zip(arc, arc[1:]):
                m.quad(p(u, y, q), p(v, y, q), p(v, z, o), p(u, z, o), AWNING)
                m.tri(p(u, 3.5, .02), p(u, y, q), p(u, z, o), AWNING)
                m.tri(p(v, 3.5, .02), p(v, z, o), p(v, y, q), AWNING)
            r.flat(u, v, 3.5, .02, 1.18, "234c8c", False)
        if m.detail:
            for k in range(5):
                s = a+.05+(b-a-.1)*k/4
                r.face(s-.05, s+.05, 0, 3.6, -DEEP+.14, DARK)
            r.face(a, b, 2.75, 2.87, -DEEP+.15, DARK)
    for s in blades:                                                # blank sign blades
        r.slab(s-.09, s+.09, 5.95, 10.25, .18, 1.12, BLADE)
        if m.detail:
            for z in (6.4, 9.8):
                r.slab(s-.03, s+.03, z, z+.08, 0, .18, DARK, ends=False)
    if m.detail:
        # Rusticated edges beside the lowest and highest window pairs.
        for a, b in pairs:
            for z0 in (6.45, 36.55):
                for k in range(5):
                    z = z0+k*.68
                    for u, v in ((a-.62, a-.04), (b+.04, b+.62)):
                        r.slab(u, min(v, end), z, z+.42, 0, .07, STONE, ends=False)
        # Fine upright joints on the broad piers.
        marks = [single[1]]+[s for p in pairs for s in p]
        for a, b in zip(marks[::2], marks[1::2]):
            for s in (a+(b-a)*.36, a+(b-a)*.64):
                r.face(s-.035, s+.035, 11.5, 36.3, .02, SHADE)


def arc(r, a, b, n):
    return [(C[0]+r*cos(radians(a+(b-a)*i/n)), C[1]+r*sin(radians(a+(b-a)*i/n))) for i in range(n+1)]


def ribbon(m, path, z, y, tint):
    for a, b in zip(path, path[1:]):
        m.quad((*a, z), (*b, z), (*b, y), (*a, y), tint)


def ledge(m, inner, outer, z, tint, up=True):
    for (a, b), (c, d) in zip(zip(outer, outer[1:]), zip(inner, inner[1:])):
        q = [(*a, z), (*b, z), (*d, z), (*c, z)]
        m.quad(*(q if up else q[::-1]), tint)


def bow(m):
    """The rounded corner, hung over a square stone base."""
    n = 18 if m.detail else 10
    out, back = arc(R, 33, 231.2, n), arc(R-DEEP, 25, 239, n)
    ribbon(m, back, BOW, ROOF, PANE)
    heads = [BOW]+[y for _, y in FLOORS[:5]]+[40.1]
    sills = [z for z, _ in FLOORS]+[ROOF]
    for z, y in zip(heads, sills):
        ribbon(m, out, z, y, STONE)
        ledge(m, back, out, y, STONE)
        if z > BOW and m.detail:
            ledge(m, back, out, z, SHADE, False)
    for a, b in zip(out[1:], out[2:]):              # underside
        m.tri((*b, BOW), (*a, BOW), (*out[0], BOW), SHADE)
    for i in range(6):
        z, y = FLOORS[i][0], heads[i+1]
        if m.detail:
            ribbon(m, arc(R-DEEP+.07, 27, 237, n), y-1.18, y-1.06, FRAME)
            for t in (57, 95, 132, 169, 207):
                ribbon(m, arc(R-DEEP+.08, t-1.3, t+1.3, 1), z, y, FRAME)
        if i in (1, 4):
            t = 59 if i == 1 else 134
            ribbon(m, arc(R-DEEP+.045, t, t+33, 3), z+.1, y-.12, lamp(i, i))


def crown(o, n):
    """The wall line around both streets, eased where it swells into the bow."""
    return ([(E, N+o), (-10.5, N+o)]+arc(R+o, 48, 217, n)
            + [(W-o, 21.2), (W-o, S)])


def cornice(m):
    n = 16 if m.detail else 10
    wall, neck, lip, cap, inner = (crown(o, n) for o in (0, -.14, .2, .45, -.4))
    ribbon(m, lip, 41.35, 41.62, STONE)
    ledge(m, neck, lip, 41.62, STONE)
    ledge(m, neck, lip, 41.35, SHADE, False)
    ribbon(m, neck, 41.62, 42.45, SHADE)
    ledge(m, neck, cap, 42.45, SHADE, False)
    ribbon(m, cap, 42.45, TOP, STONE)
    ledge(m, inner, cap, TOP, STONE)
    ribbon(m, inner[::-1], ROOF, TOP, PARTY)
    if m.detail:                                    # small blocks between the two bands
        for k in range(20):
            m.box(E-.7-k*1.27, N, 41.62, .3, .36, .83, STONE, top=False, bottom=False)
        for k in range(37):
            m.box(W, S+.7+k*1.27, 41.62, .36, .3, .83, STONE, top=False, bottom=False)
        for t in range(50, 220, 24):
            x, y = arc(R, t, t+1, 1)[0]
            m.box(x, y, 41.62, .3, .36, .83, STONE, radians(t-90), top=False, bottom=False)
    return inner


def rear(m):
    """Plain south wall with four window columns and a loading door."""
    r = Run(m, (W, S), (1, 0))
    r.face(0, E-W, -1.2, TOP, 0, PARTY)
    m.quad((E, S, -1.2), (E, N, -1.2), (E, N, TOP), (E, S, TOP), PARTY)
    for i, x in enumerate((-12.95, -9.3, -5.65, -1.75)):
        for row in range(6):
            z, s = 11.65+5.03*row, x-W
            r.face(s-1.05, s+1.05, z, z+2.25, .035, lamp(i, row) if occupied(5, i, row) else PANE)
            if m.detail:
                r.slab(s-1.2, s+1.2, z-.16, z, 0, .12, STONE, under=False)
                r.face(s-.04, s+.04, z, z+2.25, .06, FRAME)
    r.face(8.1-W, 14.2-W, 0, 4.6, .035, "7b7f7d")
    if m.detail:
        for z in range(1, 5):
            r.face(8.1-W, 14.2-W, z-.05, z, .06, "626664")


def roof(m, inner):
    deck, duct = "e4e3de", metal("c3c8c8")
    y0 = S+1.15
    wells = [(.8, y0, 7.2, -19.6), (7.9, y0, E-.35, -17.2)]
    holes = [[(a, b), (a, d), (c, d), (c, b)] for a, b, c, d in wells]
    m.cap(inner[:-1]+[(W+.4, y0), (E, y0)], ROOF, deck, holes)
    m.quad((W+.1, S, TOP), (E, S, TOP), (E, y0, TOP), (W+.1, y0, TOP), STONE)
    m.quad((E, y0, ROOF), (W+.4, y0, ROOF), (W+.4, y0, TOP), (E, y0, TOP), PARTY)
    for hole in holes:
        ribbon(m, hole+hole[:1], 36.3, ROOF, "aaa9a3")
        m.cap(hole[::-1], 36.3, "77797a")
    # Lift penthouse beside the taller neighbour.
    m.box(9.65, -.4, ROOF, 9.8, 8.2, 4.1, "d9d7d0", top="eceae5", bottom=False)
    m.box(6.7, 1.3, 45.5, .8, 1.1, 1.3, duct, bottom=False)
    # Twin-fan cooling tower in the east well.
    m.box(10.75, -22.4, 36.3, 5.5, 3.8, 4.7, metal("9aa2a3"), bottom=False)
    for x in (9.4, 12.1):
        m.column(x, -22.4, 41.0, 1.1, .3, metal("d1d5d4"), 14 if m.detail else 8, cap=DARK)
    m.box(12.6, -7.7, ROOF, 1.5, 4.6, .7, PARTY, top=DARK, bottom=False)
    m.box(13.7, 21, ROOF, 1.1, 5.2, .06, DARK, bottom=False)
    # Ducts and plant. Boxes are x0, y0, x1, y1, top.
    for x0, y1, x1, y2, z in ((-4.9, -12.9, 8.2, -11.6, 43), (-4.9, -15.2, 4.6, -13.9, 43),
                              (8.2, -17.1, 9.6, -11.6, 43.4), (2, -19.1, 3.4, -15.2, 43.5),
                              (4.6, -19.5, 6, -13.9, 43.5), (-.1, -21.3, 3.4, -19.1, 44),
                              (-8.4, -24.8, 0, -23.7, 42.6), (6.2, -8.8, 9.3, -7.5, 43.3)):
        m.box((x0+x1)/2, (y1+y2)/2, ROOF, x1-x0, y2-y1, z-ROOF, duct, bottom=False)
    if m.detail:
        for x, y, w, d, h in ((7.6, 16.8, 2.4, 1.3, 1.2), (12.5, 11, 1, 2.3, 1.2), (12.8, 21.7, 1.6, 1.2, .8)):
            m.box(x, y, ROOF, w, d, h, duct, bottom=False)
        for y in (-17.4, -18.5):
            m.beam((-8.2, y, 41.8), (.4, y, 41.8), .13, "a9adab", 4)
        for k in range(7):
            m.box(-7.9+1.3*k, -17.95, ROOF, .14, 1.4, .3, "8d9190", bottom=False)


def build(m):
    # A single glass plane sits behind every street opening.
    ribbon(m, [(E, N-DEEP), (W+DEEP, N-DEEP), (W+DEEP, S)], -1.2, ROOF, PANE)

    pair = lambda c, inside, wide: (c-wide, c-inside, c+inside, c+wide)
    street(Run(Flip(m), (W, N), (1, 0), (0, 1)), 2, E-W, -11.4-W, [pair(x-W, .45, 2.35) for x in (-3.4, 4.15, 11.7)],
           (-10.6-W, -8.5-W), [(-13.6-W, -8.35-W)]+[(x-2.55-W, x+2.55-W) for x in (-3.4, 4.15)]+[(9.45-W, 14.0-W)],
           3, (-7.25-W, 8.0-W))
    street(Run(m, (W, N), (0, -1)), 1, N-S, N-22.3, [pair(N-y, .32, 2.47) for y in (14.3, 6.9, -.5, -7.9, -15.3, -22.7)],
           (N-21.55, N-19.25), [(N-24.15, N-19.25)]+[(N-y-2.5, N-y+2.5) for y in (14.3, 6.9, -.5, -7.9, -15.3, -22.7)],
           None, (N-18.1, N-3.25, N+25.75))
    bow(m)
    inner = cornice(m)
    rear(m)
    roof(m, inner)
