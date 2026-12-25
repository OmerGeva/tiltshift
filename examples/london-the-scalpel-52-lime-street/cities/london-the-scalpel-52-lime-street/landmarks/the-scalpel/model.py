"""The Scalpel, 52 Lime Street, City of London.

Every wall is one flat plane. Metres east and north of the plan centre, with
published heights and an original simplified arrangement of the folds.
"""
from math import hypot
from zlib import crc32
from art import along, glass, metal, silvered, warm, window

PLACE = dict(name="The Scalpel", at=[-0.0810968, 51.5132337], angle=0,
             group="building", view=[2, 0, 84, 16.75, 58, 152], detail=70,
             anchor=[-17, -1, 190],
             replace=[[[-33.9, 24.4], [-4.1, -23.9], [-.6, -21], [26, -22.4], [28, 18.4]],
                      [[26.4, -15.2], [43.4, -16], [43.8, -5.6], [26.9, -5.1]]],
             lot=dict(ground=[[-35.7, 25.7], [-5.9, -25.6], [-.3, -22.2], [27.2, -23.6],
                              [27.6, -16.3], [44.5, -17.1], [44.9, -4.7], [28.1, -4.1], [29.2, 19.5]], surface="plaza"))

TIP, SHOULDER, EAVE, PODIUM, LOBBY = 189.5, 163., 152., 44., 9.
FLOOR = (EAVE-LOBBY)/36

# Corners on the ground, then the points where the planes meet.
WEST, PRONG, NOTCH, SOUTH, NORTH = (-33.9, 24.4), (-4.1, -23.9), (-.6, -21.), (26., -22.4), (28., 18.4)
KNEE = (23.5, 18.84)
APEX = along(WEST, PRONG, .54)
PEAK = along(SOUTH, KNEE, .55)

SKIN = silvered("5f8fb4")
SHADE = silvered("527fa3")
LINE = metal("39566b")
JOINT = metal("90aabb")
FRAME = metal("e3e9ea")
LOUVRE = metal("d5dbdc")
GAP = "78868e"
DARK = glass("33495a")
ROOMS = (warm("6590b1"), warm("6d95b3"), window("7096b0"))


def at(p, z):
    return (*p, z)


class Facet:
    """A convex sheet of glass, its floor lines, upright joints and lit rooms."""

    def __init__(self, m, points, tint, seed):
        self.m, self.points, self.seed = m, points, seed
        # Newell normal. Corners run counterclockwise when seen from outside.
        n = [0, 0, 0]
        for a, b in zip(points, points[1:]+points[:1]):
            for i in range(3):
                j, k = (i+1) % 3, (i+2) % 3
                n[i] += (a[j]-b[j])*(a[k]+b[k])
        size = hypot(*n)
        self.n = [v/size for v in n]
        flat = hypot(self.n[0], self.n[1])
        self.t = (-self.n[1]/flat, self.n[0]/flat)
        for b, c in zip(points[1:], points[2:]):
            m.tri(points[0], b, c, tint)

    def u(self, p):
        return p[0]*self.t[0]+p[1]*self.t[1]

    def cut(self, value, height=True):
        """Where a storey line, or an upright joint, crosses the sheet."""
        measure = (lambda p: p[2]) if height else self.u
        found = []
        for a, b in zip(self.points, self.points[1:]+self.points[:1]):
            p, q = measure(a)-value, measure(b)-value
            if p*q < 0:
                found.append(along(a, b, p/(p-q)))
        return sorted(found, key=self.u if height else lambda p: p[2])[:2]

    def out(self, p, d):
        return tuple(v+d*k for v, k in zip(p, self.n))

    def patch(self, a, b, c, d, tint, depth):
        self.m.quad(*(self.out(p, depth) for p in (a, b, c, d)), tint)

    def band(self, z, h, tint, depth, trim=0):
        low, high = self.cut(z), self.cut(z+h)
        if len(low) == 2 and len(high) == 2 and self.u(low[1])-self.u(low[0]) > 1:
            self.patch(low[0], low[1], high[1], high[0], tint, depth)

    def joints(self, step, width):
        values = [self.u(p) for p in self.points]
        i = int(min(values)//step)+1
        while i*step < max(values)-.3:
            ends = self.cut(i*step, False)
            if len(ends) == 2 and ends[1][2]-ends[0][2] > 2:
                a, b = ends
                dx, dy = self.t[0]*width/2, self.t[1]*width/2
                self.patch((a[0]-dx, a[1]-dy, a[2]), (a[0]+dx, a[1]+dy, a[2]),
                           (b[0]+dx, b[1]+dy, b[2]), (b[0]-dx, b[1]-dy, b[2]), JOINT, .12)
            i += 1

    def rooms(self, start, stop, share, bay=3.):
        """The same rooms at both scales. A few neighbours share one long panel."""
        for f in range(start, stop):
            z = LOBBY+f*FLOOR
            low, high = self.cut(z+.75), self.cut(z+FLOOR-.75)
            if len(low) < 2 or len(high) < 2:
                continue
            left = max(self.u(low[0]), self.u(high[0]))+.5
            right = min(self.u(low[1]), self.u(high[1]))-.5
            i = int(left//bay)+1
            while (i+1)*bay < right:
                roll = crc32(f"{self.seed}/{f}/{i}".encode())
                busy = share*(1.6 if crc32(f"floor {f}".encode()) % 5 < 2 else .6)
                if roll % 1000 >= busy*1000:
                    i += 1
                    continue
                run = 1+(roll//1000) % 3
                while (i+run)*bay > right:
                    run -= 1
                a, b = i*bay+.17, (i+run)*bay-.17
                def spot(ends, u):
                    p, q = self.u(ends[0]), self.u(ends[1])
                    return along(ends[0], ends[1], (u-p)/(q-p))
                self.patch(spot(low, a), spot(low, b), spot(high, b), spot(high, a),
                           ROOMS[(roll//7000) % 3], .07)
                i += run+1

    def dress(self, start=0, stop=36, share=.16):
        if self.m.detail:
            for f in range(48):
                self.band(LOBBY+f*FLOOR-.2, .4, LINE, .07)
            self.joints(3., .13)
        else:
            for f in range(0, 48, 3):
                self.band(LOBBY+f*FLOOR-.25, .5, LINE, .12)
        self.rooms(start, stop, share)


def tower(m):
    knee, tip, peak = at(KNEE, PODIUM), at(APEX, TIP), at(PEAK, SHOULDER)
    west = at(WEST, 0)
    # Leadenhall Street: an upright triangle, then two planes that lean back.
    Facet(m, [at(NORTH, 0), west, knee, at(NORTH, PODIUM)], SHADE, "street").dress(0, 9, .2)
    Facet(m, [knee, west, tip], SKIN, "north").dress(0, 44)
    Facet(m, [knee, tip, peak], SHADE, "fold").dress(8, 44, .13)
    # Lime Street, the narrow stair and the core side stay upright.
    Facet(m, [west, at(PRONG, 0), at(PRONG, EAVE), tip], SKIN, "lime").dress(0, 44)
    Facet(m, [at(PRONG, 0), at(NOTCH, 0), at(NOTCH, EAVE), at(PRONG, EAVE)], SHADE, "stair")
    Facet(m, [at(NOTCH, 0), at(SOUTH, 0), at(SOUTH, EAVE), at(NOTCH, EAVE)], SKIN, "core").dress(4, 36, .07)
    Facet(m, [at(SOUTH, 0), at(NORTH, 0), at(NORTH, PODIUM), at(SOUTH, PODIUM)], SHADE, "yard").dress(5, 9, .1)
    Facet(m, [at(SOUTH, PODIUM), knee, peak, at(SOUTH, EAVE)], SHADE, "east").dress(9, 36, .12)
    m.tri(at(SOUTH, PODIUM), at(NORTH, PODIUM), knee, DARK)


def crown(m):
    """One big louvred triangle hides the plant. A dark glass one falls south."""
    tip, peak, prong = at(APEX, TIP), at(PEAK, SHOULDER), at(PRONG, EAVE)
    notch, south = at(NOTCH, EAVE), at(SOUTH, EAVE)
    louvre = Facet(m, [prong, peak, tip], LOUVRE, "louvre")
    m.tri(prong, notch, peak, DARK)
    lower = Facet(m, [notch, south, peak], DARK, "roof")
    n = 20 if m.detail else 10
    step = (TIP-EAVE)/n
    for i in range(n):
        louvre.band(EAVE+(i+.55)*step, step*.38, GAP, .14)
    for i in range(1, 4):
        lower.band(EAVE+i*2.75, .18, JOINT, .12)
    if m.detail:
        # Three round openings for the window cleaning cradle.
        for t in (.42, .5, .58):
            x, y, z = along(prong, peak, t)
            x, y, z = along((x, y, z), tip, .06)
            m.column(x, y, z-.4, .8, .75, DARK, 8)


def frame(m):
    tip, peak, knee = at(APEX, TIP), at(PEAK, SHOULDER), at(KNEE, PODIUM)
    prong, notch, south = at(PRONG, EAVE), at(NOTCH, EAVE), at(SOUTH, EAVE)
    n = 6 if m.detail else 4
    for a, b, r in ((at(WEST, 0), tip, .62), (tip, peak, .6), (tip, prong, .68), (prong, peak, .55),
                    (peak, south, .5), (notch, south, .42), (at(SOUTH, 0), south, .62),
                    (knee, peak, .42), (at(PRONG, 0), prong, .42), (at(NOTCH, 0), notch, .4),
                    (at(WEST, .4), knee, .32), (knee, tip, .3),
                    (at(NORTH, 0), at(NORTH, PODIUM), .36), (at(NORTH, PODIUM), knee, .34),
                    (at(NORTH, PODIUM), at(SOUTH, PODIUM), .3)):
        m.beam(a, b, r, FRAME, n)


def street(m):
    """A tall clear lobby on Lime Street under one long thin canopy."""
    lime = m.wall(WEST, PRONG)
    s = lime.length
    lime.box(s*.36, LOBBY-.72, s*.58, 3.1, .42, FRAME, .9)
    for i in range(8):
        t = 4.6+i*4.25
        lime.panel(t, .5, 3.9, 7.4, warm("a99a7c") if i % 3 != 2 else DARK, .2)
        if m.detail:
            lime.panel(t+2.12, .2, .16, 8, FRAME, .26)
            lime.panel(t, 3.25, 3.9, .16, FRAME, .26)
    if m.detail:
        for i in range(3):
            x, y = lime.xy(11+i*4.1, .3)
            m.column(x, y, .1, 1.35, 3.1, glass("50616a"), 12, cap=FRAME)
    lead = m.wall(NORTH, WEST)
    for i in range(8):
        t = 4+i*6
        lead.panel(t+3, .5, 5.2, 7.2, warm("9d947f") if i in (1, 2, 4, 6, 7) else DARK, .2)
        if m.detail:
            lead.panel(t, .1, .62, 8.4, FRAME, .24)
    m.light(*lime.xy(s*.36, 1.6), 5.4, 10, "ffd49a")
    m.light(*lead.xy(27, 1.2), 5, 9, "ffd49a")


def annex(m):
    """The low service wing behind Billiter Street."""
    ring = [(26.4, -15.2), (43.4, -16), (43.8, -5.6), (26.9, -5.1)]
    m.prism(ring, 0, 24, DARK, "7f8b90")
    walls = m.walls(ring)
    for j in (0, 1, 2):
        w = walls[j]
        for f in range(1, 6):
            if m.detail:
                w.panel(w.length/2, 4+f*4-.2, w.length, .36, JOINT, .08)
            for i in range(int(w.length//3)):
                if crc32(f"wing {j}/{f}/{i}".encode()) % 9 == 0:
                    w.panel(1.8+i*3, f*4+.8, 2.5, 2.4, ROOMS[i % 3], .13)
        w.panel(w.length/2, 23.2, w.length, .8, FRAME, .1)
    walls[1].panel(walls[1].length*.55, .2, 6, 4.6, metal("56636a"), .12)
    if m.detail:
        m.box(35, -10.5, 24, 7.5, 5, 1.7, metal("a4afb3"), top="8d999e", bottom=False)


def build(m):
    tower(m)
    crown(m)
    frame(m)
    street(m)
    annex(m)
