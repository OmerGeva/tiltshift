"""Shaw Tower, 100 Beach Road. Two glazed office volumes above open garden decks.

Local -Y faces Beach Road and +X runs south-west to the Middle Road corner.
"""
from math import cos, hypot, pi, sin
from art import glass, metal, silvered, turf, warm

SITE = [(-43, -17), (41, -17), (50.9, -12.9), (55, -3), (55, 41), (30, 41), (30, 20), (-43, 20)]
# About a metre of paving around the podium, plus the inner angle of the drop-off court.
LOT = [(-44, -18), (41, -18), (51.6, -13.6), (56, -3), (56, 42), (29, 42), (20, 24), (10, 21), (-44, 21)]
PLACE = dict(name="Shaw Tower", at=[103.85686111, 1.29672222], angle=226.1,
             group="attraction", view=[4, 0, 96, 17.55, 58, 98], detail=80,
             replace=[SITE],
             lot=dict(ground=LOT, surface="plaza"))

WHITE = metal("e9ecec")
RIM = "d3d8d8"
SOFFIT = "cfccc4"
PANE = silvered("3f6c93")
LOW_PANE = silvered("37597a")
DRUM = glass("5d8c91")
LOBBY = glass("47585c")
MULLION = metal("7792a6")
ROOM = warm("4c779c")
STUDIO = warm("64908f")
CORE = "b4b8b8"
LOUVRE = metal("6e767b")
SLAT = metal("a9b0b3")
STONE = "bdbab0"
GREEN = turf("66834f")
HEDGE = "4d7148"
PLANT = metal("8f979a")
SOLAR = metal("27354a")

FLOOR = 4.75
DECK, SKY, TOP = 24, 100, 200


def ease(x, a, b, low, high):
    t = min(1, max(0, (x-a)/(b-a)))
    return low+(high-low)*t*t*(3-2*t)


class Volume:
    """A rounded bar with an optional step in each long side.

    Heights of its soffit and rim vary only along X.
    """
    def __init__(self, m, x0, x1, front, back, step, r, soffit, rim, bends):
        self.x0, self.x1, self.front, self.back = x0, x1, front, back
        self.step, self.r, self.soffit, self.rim = step, r, soffit, rim
        n = 5 if m.detail else 2
        self.angles = [pi/2*i/n for i in range(n+1)]
        self.mid = sorted({x for a, b in bends for x in
                           ((a, a+(b-a)/4, (a+b)/2, b-(b-a)/4, b) if m.detail else (a, (a+b)/2, b))}
                          | {step, step+.3})

    def ring(self, out=0):
        """Counterclockwise outline. Every offset has the same vertex count."""
        r = self.r
        (f0, f1), (b0, b1) = self.front, self.back
        front, back = [], []
        for a in self.angles:
            x = self.x0+r-(r+out)*cos(a)
            front.append((x, f0+r-(r+out)*sin(a)))
            back.append((x, b0-r+(r+out)*sin(a)))
        for x in self.mid:
            left = x <= self.step
            front.append((x, (f0 if left else f1)-out))
            back.append((x, (b0 if left else b1)+out))
        for a in self.angles[::-1]:
            x = self.x1-r+(r+out)*cos(a)
            front.append((x, f1+r-(r+out)*sin(a)))
            back.append((x, b1-r+(r+out)*sin(a)))
        return front+back[::-1]

    def slab(self, m, z, tint, out=0, up=True):
        """Horizontal strips from front to back. Z may be a function of X."""
        p = self.ring(out)
        n = len(p)
        h = z if callable(z) else lambda x: z
        for i in range(n//2-1):
            q = [(*p[j], h(p[j][0])) for j in (i, i+1, n-2-i, n-1-i)]
            m.quad(*(q if up else q[::-1]), tint)

    def skin(self, m, low, high, tint, out=0, inward=False):
        p = self.ring(out)
        for a, b in zip(p, p[1:]+p[:1]):
            q = [(*a, low(a[0])), (*b, low(b[0])), (*b, high(b[0])), (*a, high(a[0]))]
            m.quad(*(q[::-1] if inward else q), tint)

    def collar(self, m, low, h, tint, out, keep=lambda x: True, lips=True):
        """A projecting white sill around the volume."""
        inner, outer = self.ring(), self.ring(out)
        if not lips:
            # Straight runs need no intermediate points in the overview.
            c = len(self.angles)
            path = [i for i, (x, y) in enumerate(inner)
                    if min(i % (len(inner)//2), len(inner)//2-1-i % (len(inner)//2)) < c
                    or x in (self.step, self.step+.3)]
            if all(keep(inner[i][0]) for i in path):
                inner, outer = [inner[i] for i in path], [outer[i] for i in path]
        n = len(inner)
        for i in range(n):
            j = (i+1) % n
            a, b, c, d = outer[i], outer[j], inner[j], inner[i]
            if not (keep(d[0]) and keep(c[0])):
                continue
            za, zb = low(d[0]), low(c[0])
            m.quad((*a, za), (*b, zb), (*b, zb+h), (*a, za+h), tint)
            if lips:
                m.quad((*a, za+h), (*b, zb+h), (*c, zb+h), (*d, za+h), tint)
                m.quad((*d, za), (*c, zb), (*b, zb), (*a, za), tint)


def offices(m, v, base, floors, pane, seed):
    v.skin(m, v.soffit, v.rim, pane)
    v.slab(m, v.soffit, SOFFIT, up=False)
    v.collar(m, lambda x: v.soffit(x)-.2, 1.05, WHITE, .55, lips=True)
    for f in range(1, floors):
        z = base+f*FLOOR
        v.collar(m, lambda x: z, .62, WHITE, .5, lambda x: z < v.rim(x)-2.2, m.detail)
    # The facade modules stay identical at both levels, including the lit rooms.
    ring = v.ring()
    for side, (a, b) in enumerate(zip(ring, ring[1:]+ring[:1])):
        length = hypot(b[0]-a[0], b[1]-a[1])
        face = m.wall(a, b)
        if m.detail and length > 1.7:
            n = round(length/1.9)
            for i in range(n):
                s = length*(i+.5)/n
                x = face.xy(s)[0]
                low, high = v.soffit(x)+.9, v.rim(x)-.7
                face.panel(s, low, .13, high-low, MULLION, .09)
    x0, x1, r, t = v.x0, v.x1, v.r, v.step
    (f0, f1), (b0, b1) = v.front, v.back
    walls = [((x0+r, f0), (t-.3, f0)), ((t+.6, f1), (x1-r, f1)), ((x1, f1+r), (x1, b1-r)),
             ((x1-r, b1), (t+.6, b1)), ((t-.3, b0), (x0+r, b0)), ((x0, b0-r), (x0, f0+r))]
    for j, (a, b) in enumerate(walls):
        face = m.wall(a, b)
        n = max(1, round(face.length/3.8))
        for f in range(floors):
            z = base+f*FLOOR+.9
            for i in range(n):
                s = face.length*(i+.5)/n
                if ((i*73+f*151+j*37+seed)**2 >> 3) % 101 < 14 and v.soffit(face.xy(s)[0])+.8 < z < v.rim(face.xy(s)[0])-4.4:
                    face.panel(s, z, face.length/n-.35, 3.35, ROOM, .06)


def terrace(m, z, top, trees):
    """Tall round columns in front of the grey core wall."""
    n = 14 if m.detail else 6
    spots = [(-33.6+9.6*i, -7) for i in range(8)]+[(x, y) for x in (-33.6, 33.6) for y in (5, 12.5)]
    for x, y in spots:
        m.column(x, y, z, 1.12, top(x)-z+.05, WHITE, n, cap=False)
    # The side core sits toward Nicoll Highway and is taller below the main bay.
    for x, w in ((-17, 16), (8, 34)):
        m.box(x, 9.5, z, w, 9.6, top(x)-z+.05, CORE, top=False, bottom=False)
    front = m.wall((-25, 4.7), (25, 4.7))
    front.panel(41, z+1, 13, top(16)-z-3, HEDGE, .12)
    if m.detail:
        for i in range(17):
            front.panel(1.5+i*2, z+.4, .1, top(-20)-z-1, PLANT, .06)
    for x, y, h in trees:
        m.tree(x, y, z+.7, h)
    for x in (-28, -2, 24):
        m.light(x, -3, z+2.5, 11, "ffd9a6")


def frontage(m):
    """Samples along Beach Road, around the corner drum and into Middle Road.

    Each holds the base point, its outward normal and the inward lean above it.
    """
    bend = [4+14*i/10 for i in range(10)] if m.detail else [4, 7.5, 11, 14.5]
    out = [(x, -17, 0, -1, ease(x, 4, 18, 5.2, 0)) for x in (-43, -20, 0, *bend, 18, 25, 33, 41)]
    n = 10 if m.detail else 5
    out += [(41+14*sin(a), -3-14*cos(a), sin(a), -cos(a), 0)
            for a in (pi/2*i/n for i in range(1, n+1))]
    return out+[(55, 5, 1, 0, 0), (55, 12, 1, 0, 0), (55, 20, 1, 0, 0)]


def podium(m):
    path = frontage(m)
    low, high = 13.2, DECK

    def at(p, f, out=0):
        x, y, u, v, lean = p
        k = out-lean*f
        return (x+u*k, y+v*k, low+(high-low)*f)

    def strip(a, b, fa, fb, tint, out=.06):
        m.quad(at(a, fa[0], out), at(b, fb[0], out), at(b, fb[1], out), at(a, fa[1], out), tint)

    body = [(p[0], p[1]) for p in path]
    whole = body+[(55, 41), (30, 41), (30, 20), (-43, 20)]
    lobby = [(-39, -10), (35, -10), (44, -1), (48, 9), (48, 38), (33, 38), (33, 17), (-39, 17)]
    m.sides(lobby, 0, lobby, 6.6, LOBBY)
    m.cap(whole[::-1], 6.5, SOFFIT)
    # Two pale rings and a glazed ribbon wrap the whole first storey.
    m.sides(whole, 6.5, whole, low, LOBBY)
    for z, h in ((6.4, 1.7), (11.7, 1.6)):
        for a, b in zip(path, path[1:]):
            p, q = [(c[0]+c[2]*.6, c[1]+c[3]*.6) for c in (a, b)]
            m.quad((*p, z), (*q, z), (*q, z+h), (*p, z+h), WHITE)
            m.quad((*p, z+h), (*q, z+h), (b[0], b[1], z+h), (a[0], a[1], z+h), WHITE)
            if m.detail:
                m.quad((a[0], a[1], z), (b[0], b[1], z), (*q, z), (*p, z), RIM)
        for a, b in (((55, 20), (55, 41)), ((55, 41), (30, 41)), ((30, 20), (-43, 20)), ((-43, 20), (-43, -17))):
            m.wall(a, b).panel(hypot(b[0]-a[0], b[1]-a[1])/2, z, hypot(b[0]-a[0], b[1]-a[1]), h, WHITE, .3)
    # Louvred slope, white wave and the glazed corner drum above.
    drum = [i for i, p in enumerate(path) if p[0] >= 33 and p[1] <= 5]
    for i, (a, b) in enumerate(zip(path, path[1:])):
        glazed = i in drum and i+1 in drum
        strip(a, b, (0, 1), (0, 1), DRUM if glazed else LOUVRE, 0)
        if glazed:
            strip(a, b, (.93, 1.05), (.93, 1.05), WHITE, .3)
            if m.detail:
                strip(a, b, (.45, .48), (.45, .48), RIM, .12)
                face = m.wall(a[:2], b[:2])
                for k in range(2):
                    face.panel(face.length*(k+.5)/2, low, .12, high-low-.7, RIM, .1)
            if i % 4 == 1 or i % 4 == 2:
                face = m.wall(a[:2], b[:2])
                face.panel(face.length/2, low+.5, face.length*.82, 4, STUDIO, .05)
        else:
            for f in (.12, .27, .42, .57, .72, .87) if m.detail else (.27, .57, .87):
                strip(a, b, (f, f+.055), (f, f+.055), SLAT, .2)

        def wave(p):
            f = ease(p[0], 0, 18, .07, .8) if p[1] < -5 else ease(p[1], 5, 20, .8, .5)
            return f, f+.2
        if not glazed:
            strip(a, b, wave(a), wave(b), WHITE, .5)
    # Vertical white returns frame the glass drum.
    for i in (drum[0], drum[-1]):
        x, y, u, v, _ = path[i]
        m.box(x+u*.2, y+v*.2, low, 1.7, 1.7, high-low+.5, WHITE)
    tops = [at(p, 1)[:2] for p in path]
    m.cap(tops+[(30, 20), (-43, 20)], DECK, STONE)
    m.quad((-43, 20, low), (-43, -17, low), (*tops[0], DECK), (-43, 20, DECK), LOUVRE)
    m.quad((30, 20, low), (-43, 20, low), (-43, 20, DECK), (30, 20, DECK), CORE)
    m.quad((55, 20, low), (30, 20, low), (30, 20, DECK), (55, 20, DECK), CORE)
    # Middle Road arm steps down in planted terraces behind a folded white fascia.
    m.cap([(30, 20), (55, 20), (55, 41), (30, 41)], low, STONE)
    for y, h in ((22, 8), (26, 5.4), (30, 2.8)):
        m.box(42.7, y, low, 23, 4, h, CORE, top=GREEN, bottom=False)
    for x, back in ((55.35, False), (54.85, True)):
        q = [(x, 20, low), (x, 41, low), (x, 41, low+1.3), (x, 34, low+1.3), (x, 20, DECK+.4)]
        for i in (1, 2, 3):
            t = (q[0], q[i], q[i+1])
            m.tri(*(t[::-1] if back else t), WHITE)
    for a, b in (((41, low+1.3), (34, low+1.3)), ((34, low+1.3), (20, DECK+.4))):
        m.quad((54.85, *b), (55.35, *b), (55.35, *a), (54.85, *a), WHITE)
    m.box(42, 36.6, low, 15, 5.5, .5, GREEN, bottom=False)
    # Columns, garden beds and a low rail on the podium roof.
    for x in (-38, -28.4, -18.8, -9.2, .4, 10, 19.6, 29.2):
        m.column(x, -14.6, 0, .72, 6.5, WHITE, 10 if m.detail else 5, cap=False)
    for x, y in ((45, -10), (51.5, -2), (52, 12), (52, 24), (52, 36)):
        m.column(x, y, 0, .72, 6.5, WHITE, 10 if m.detail else 5, cap=False)
    for x, y, w, d in ((47, 11, 11, 13), (46, -5, 9, 8), (0, 17.8, 44, 2.6)):
        m.box(x, y, DECK, w, d, .65, GREEN, bottom=False)
    if m.detail:
        for a, b in zip(path, path[1:]):
            strip(a, b, (1.05, 1.15), (1.05, 1.15), DRUM, -.35)
        # Slanted street canopies keep inside the lot.
        for i in range(9):
            x = -38+i*7.6
            q = [(x-2.6, -17.2), (x+1.4, -19.2), (x+4.2, -19.2), (x+2.6, -17.2)]
            m.cap(q, 5.55, DRUM)
            m.cap(q[::-1], 5.5, DRUM)
            for a, b in zip(q, q[1:]+q[:1]):
                m.beam((*a, 5.5), (*b, 5.5), .17, WHITE, 4)
    for x in (-30, -10, 10, 30):
        m.light(x, -12, 2.5, 9, "ffcf94")
    m.light(45, -6, 3, 13, "ffd9a6")
    m.light(45, -7, 18, 9, "ffe2b8")
    for x, y, h in ((44, 9, 7), (49, 13, 6), (46, -5, 5.5), (45, 15, 5)):
        m.tree(x, y, DECK+.6, h)
    for x, y, h in ((37, 22, 5), (47, 26, 5), (38, 36.5, 5), (46, 37, 4)):
        m.tree(x, y, low+(8 if y < 24 else 5.4 if y < 28 else .5), h)


def roof(m, v):
    """The rim falls in one curve from the plant screen to the planted south-west end."""
    floor = 189.9
    v.skin(m, lambda x: floor, lambda x: v.rim(x)+.35, CORE, -.7, inward=True)
    wall, outer, inner = v.ring(), v.ring(.5), v.ring(-.7)
    n = len(outer)
    for i in range(n):
        j = (i+1) % n
        z, w = v.rim(wall[i][0]), v.rim(wall[j][0])
        m.quad((*outer[i], z+.35), (*outer[j], w+.35), (*inner[j], w+.35), (*inner[i], z+.35), WHITE)
        m.quad((*outer[i], z-.6), (*outer[j], w-.6), (*outer[j], w+.35), (*outer[i], z+.35), WHITE)
    v.slab(m, floor, STONE, -.7)
    # Plant and one lift overrun keep behind the tall screen. The garden faces Beach Road.
    m.box(-21, 4, floor, 29, 16, 4.3, PLANT, top=LOUVRE, bottom=False)
    for x in (-31, -24, -17, -10):
        m.box(x, 4, floor+4.3, 4.6, 11, 3, CORE, bottom=False)
        if m.detail:
            for y in (1, 7):
                m.column(x, y, floor+7.3, 1.6, .35, LOUVRE, 12)
    m.box(16, 11, floor, 8, 8, 9.4, CORE, top=PLANT, bottom=False)
    m.box(16, -7, floor, 38, 4.5, .7, GREEN, bottom=False)
    # Rooftop restaurant, with solar panels over its canopy.
    m.box(28, 7.5, floor, 13, 13, 4.2, LOBBY, top=False, bottom=False)
    m.box(28, 7.5, floor+4.2, 15, 15.5, .5, WHITE)
    for x in (24.5, 31.5):
        m.box(x, 7.5, floor+4.7, 5.6, 11, .18, SOLAR, bottom=False)
    for x in (24, 28, 32):
        m.wall((21.5, 1), (34.5, 1)).panel(x-21.5, floor+.5, 3, 3.2, ROOM, .06)
    m.light(24, -3, floor+2, 10, "ffd6a0")
    for x, h in ((3, 4), (10, 4.6), (17, 4), (24, 4.8), (31, 4)):
        m.tree(x, -7, floor+.6, h)


def build(m):
    low = Volume(m, -39.5, 39.5, (-14, -9.8), (16.5, 16.5), -3, 5.5,
                 lambda x: ease(x, -10, -3, 38.4, 43), lambda x: ease(x, -10, -3, 104, SKY), [(-10, -3)])
    high = Volume(m, -39.5, 39.5, (-10.6, -10.6), (15, 19), -7, 5.5,
                  lambda x: ease(x, -10, -3, 118.6, 121), lambda x: ease(x, 0, 14, TOP-.35, 191.2),
                  [(-10, -3), (0, 14)])
    podium(m)
    terrace(m, DECK, low.soffit, [(-20, -4, 8), (-4, -4, 9), (12, -3, 9), (28, 2, 7)])
    offices(m, low, 38.25, 13, LOW_PANE, 5)
    # Open sky garden on the lower roof, with a pale continuous edge.
    low.slab(m, lambda x: low.rim(x)-.1, STONE)
    low.collar(m, lambda x: low.rim(x)-.55, .85, WHITE, .55)
    for x, y, w in ((-22, -10.5, 22), (12, -7, 24)):
        m.box(x, y, low.rim(x)-.1, w, 2.8, .8, GREEN, bottom=False)
    terrace(m, SKY-.1, high.soffit, [(-24, -10, 6), (-14, -10, 5), (6, -7, 6.5), (19, -6, 7)])
    offices(m, high, 119.2, 17, PANE, 11)
    roof(m, high)
