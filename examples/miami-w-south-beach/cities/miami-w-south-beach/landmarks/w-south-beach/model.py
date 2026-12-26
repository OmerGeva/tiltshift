"""Former W South Beach, 2201 Collins Avenue. Local +X runs along the long axis
toward the ocean, -Y faces Collins Park. Outline and levels come from USGS lidar."""
from art import clear_glass, glass, metal, warm, water

PLACE = dict(name="Former W South Beach", at=[-80.12762023, 25.797593808], angle=-20.4,
             group="hotel", view=[8, 10, 24, 18, 58, 52], detail=84,
             replace=[[(-52, 2), (-41.2, 2), (-41.2, -10.6), (5.5, -10.6), (12.8, -7.5),
                       (61.2, -7.5), (61.2, -2), (70.2, -2), (70.2, 18.2), (47, 18.2),
                       (47, 57.2), (-52, 57.2)]],
             lot=dict(ground=[(-53, 1), (-46.4, 1), (-46.4, -13.4), (6, -13.4), (13.5, -10.5),
                              (64.6, -10.5), (64.6, -3), (73.3, -3), (73.3, 21.2), (48, 21.2),
                              (48, 58.2), (-53, 58.2)], surface="plaza"))

WHITE = "f3f1eb"
SOFFIT = "d9d9d4"
STONE = "e2ded4"
ROOF = "d3d1ca"
DECK = "b9ab97"
PANE = glass("42606e")
TEAL = glass("557f8c")
DEEP = glass("2f444f")
RAIL = clear_glass("8db9c4")
STEEL = metal("a4adb0")
ROOM = warm("7d8b8e")
POOL = water("56bfc0")

# Balcony slab levels, then the main roof. Every level has its own survey peak.
LEVEL = [5.7, 8.7, 11.7, 14.7, 17.8, 20.8, 23.8, 26.8, 29.8, 32.7, 35.7, 38.7,
         41.7, 44.7, 47.6, 50.6, 53.6, 57.1, 60.8]
TOP, CAP = 18, 19
DECK_Z = 20.9
BODY = [(-41.2, -10.6), (5.5, -10.6), (3.6, -3), (10.5, -3), (12.8, -7.5), (61.2, -7.5),
        (61.2, -2), (70.2, -2), (70.2, 18.2), (7, 18.2), (7, 12.2), (-6, 12.2), (-6, 3.4),
        (-41.2, 3.4)]


def block(m, x0, x1, y0, y1, z0, z1, paint, top=None, bottom=False):
    m.box((x0+x1)/2, (y0+y1)/2, z0, x1-x0, y1-y0, z1-z0, paint, top=top, bottom=bottom)


def flat(m, x0, x1, y0, y1, z, paint):
    m.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), paint)


def height(i):
    return 64.75 if i == CAP else LEVEL[i]


class Wing:
    """A balcony front. Room fronts turn toward the sea, so each bay is a tooth."""
    def __init__(self, m, x0, x1, face, south, bays, seed):
        self.m, self.x0, self.x1, self.face, self.bays = m, x0, x1, face, bays
        self.s = -1 if south else 1
        self.step, self.seed = (x1-x0)/bays, seed

    def ring(self, points):
        return points if self.s < 0 else points[::-1]

    def out(self, d):
        return self.face+self.s*d

    def panel(self, a, b, z0, z1, d, paint):
        y = self.out(d)
        if self.s > 0:
            a, b = b, a
        self.m.quad((a, y, z0), (b, y, z0), (b, y, z1), (a, y, z1), paint)

    def floors(self, first=1):
        m, step = self.m, self.step
        for f in range(first, TOP+1):
            z = LEVEL[f]
            if m.detail:
                edge = []
                for b in range(self.bays):
                    u = self.x0+b*step
                    edge += [(u+.75, self.out(2)), (u+step, self.out(1.2))]
                front = [(self.x0, self.out(1.2))]+edge
                m.prism(self.ring([(self.x0, self.out(-.1))]+front+[(self.x1, self.out(-.1))]),
                        z-.3, z, WHITE, bottom=True)
                if f < TOP:
                    for a, b in zip(edge[::2], edge[1::2]):
                        if self.s > 0:
                            a, b = b, a
                        m.quad((*a, z+.05), (*b, z+.05), (*b, z+1.05), (*a, z+1.05), RAIL)
            else:
                y = sorted((self.out(-.1), self.out(1.4)))
                block(m, self.x0, self.x1, *y, z-.32, z, WHITE)
        for b in range(self.bays):
            u = self.x0+b*step
            if m.detail:
                # Curtained half, open half and the party wall between suites.
                self.panel(u+.45, u+step*.42, LEVEL[first-1], 60.4, .03, TEAL)
                self.panel(u-.09, u+.13, LEVEL[first-1], 60.4, .22, SOFFIT)
            for f in range(first-1, TOP):
                if (b*7+f*11+self.seed+b*f) % 17 < 3:
                    a = u+(.5 if (b+f) % 2 else step*.48)
                    self.panel(a, a+step*.42, LEVEL[f]+.12, LEVEL[f]+2.45, .07, ROOM)

    def fin(self, x, low, high, wide=.6):
        a, b = self.out(-.05), self.out(2.2)
        self.m.prism(self.ring([(x, a), (x+.85, b), (x+.85+wide, b), (x+wide, a)]),
                     height(low)-.42, height(high), WHITE, bottom=self.m.detail)

    def beam(self, x0, x1, i, back=-.05):
        a, b = self.out(back), self.out(2.16)
        shift = .85*(2.2+back)/2.25
        z = height(i)
        self.m.prism(self.ring([(x0+.85-shift, a), (x0+.85, b), (x1+1.45, b),
                                (x1+1.45-shift, a)]), z-.5, z+(.03 if i != CAP else 0),
                     WHITE, bottom=True)


def south_west(m):
    w = Wing(m, -38.2, 5.4, -10.6, True, 9, 3)
    w.floors()
    for fin in [(-32, 15, CAP), (-27.6, 15, CAP), (-16, 15, CAP), (-11.7, 9, CAP),
                (-1.5, 13, CAP), (-38, 11, 14), (-26.3, 7, 15), (3, 10, 13), (-38, 5, 7),
                (-16, 1, 9), (-1.5, 3, 10), (-32, 1, 5), (3, 1, 3)]:
        w.fin(*fin)
    for beam in [(-32, -16, CAP, -4), (-11.7, -1.5, CAP, -4), (-32, -11.7, 15), (-38, -26.3, 14),
                 (-38, -26.3, 11), (-11.7, 3, 13), (-1.5, 3, 10), (-26.3, -1.5, 9),
                 (-38, -16, 7), (-38, -16, 5), (-16, 3, 3), (-32, 3, 1)]:
        w.beam(*beam)


def south_east(m):
    w = Wing(m, 13, 57.6, -7.5, True, 9, 8)
    w.floors()
    for fin in [(22, 16, CAP), (31, 16, CAP), (37, 8, CAP), (45.4, 13, CAP), (51.7, 13, CAP),
                (16.8, 14, 16), (22, 7, 14), (55.6, 10, 13), (46.2, 1, 10), (31, 1, 8),
                (16.8, 4, 7), (22, 1, 4), (55.6, 2, 5)]:
        w.fin(*fin)
    for beam in [(22, 31, CAP, -2.5), (37, 51.7, CAP, -2.5), (16.8, 37, 16), (16.8, 37, 14),
                 (37, 55.6, 13), (37, 55.6, 10), (22, 46.2, 8), (16.8, 31, 7), (16.8, 31, 4),
                 (46.2, 55.6, 5), (22, 55.6, 1)]:
        w.beam(*beam)


def north(m):
    # Roof frames are surveyed. The lower stagger follows the documented south face.
    w = Wing(m, 12.4, 61.6, 18.2, False, 10, 5)
    w.floors(4)
    for z in LEVEL[1:4]:
        block(m, 47.1, 61.6, 18.1, 19.6, z-.3, z, WHITE, bottom=m.detail)
    for fin in [(22, 14, CAP), (30, 14, CAP), (36.7, 10, CAP), (41.6, 14, CAP), (48.6, 14, CAP),
                (55.6, 12, CAP), (16, 11, 14), (26, 7, 14), (46, 6, 14), (59.4, 9, 12),
                (36.7, 4, 8), (16, 6, 9), (55.6, 4, 9), (26, 4, 7)]:
        w.fin(*fin)
    for beam in [(22, 36.7, CAP, -2.2), (41.6, 55.6, CAP, -2.2), (16, 46, 14), (16, 26, 11),
                 (36.7, 59.4, 12), (26, 46, 10), (46, 59.4, 9), (16, 36.7, 8), (16, 46, 6)]:
        w.beam(*beam)


def curtain_wall(m, a, b, seed, bay=1.55, low=0, white=.16):
    """Flush glass at the ends, with fine mullions and slim floor edges."""
    w = m.wall(a, b)
    n = max(1, round(w.length/bay))
    for f in range(low, TOP+1):
        w.panel(w.length/2, LEVEL[f]-.3, w.length, .3 if m.detail else .36, WHITE if white > .2 else STEEL, .05)
    for i in range(n):
        s = (i+.5)*w.length/n
        if m.detail and i:
            w.panel(i*w.length/n, LEVEL[low], .09, 60.5-LEVEL[low], STEEL, .07)
        for f in range(low, TOP):
            if (i*5+f*7+seed+i*f) % 23 < 2:
                w.panel(s, LEVEL[f]+.15, w.length/n-.2, 2.4, ROOM, .06)


def tower(m):
    m.prism(BODY, 5.7, 60.8, PANE, cap=ROOF, bottom=True)
    # Glazed ground floor set back behind the piers.
    block(m, -40, 5, -9.2, 3, -.6, 5.7, DEEP, top=False)
    block(m, 5, 60, -6, 12, -.6, 5.7, DEEP, top=False)
    block(m, 46.8, 69, -1, 17.2, -.6, 5.7, DEEP, top=False)
    for x in range(-40, 6, 5):
        block(m, x, x+1, -10.5, -9.5, -.6, 5.7, WHITE, top=False)
        if x % 3 == 0:
            m.light(x+3, -11.4, 3.4, 5, "ffc985")
    for x in range(14, 62, 5):
        block(m, x, x+1, -7.4, -6.4, -.6, 5.7, WHITE, top=False)
        if x % 3 == 0:
            m.light(x+3, -8.4, 3.4, 5, "ffc985")
    for y in (-1.9, 4, 10, 17):
        block(m, 69, 70, y, y+1, -.6, 5.7, WHITE, top=False)
    south_west(m)
    south_east(m)
    north(m)
    curtain_wall(m, (-41.2, 3.4), (-41.2, -10.6), 4)
    curtain_wall(m, (-41.2, -10.6), (-38.2, -10.6), 9)
    curtain_wall(m, (57.6, -7.5), (61.2, -7.5), 6)
    curtain_wall(m, (61.2, -2), (70.2, -2), 13, bay=2.2)
    curtain_wall(m, (70.2, -2), (70.2, 18.2), 2, bay=3.4)
    curtain_wall(m, (70.2, 18.2), (61.6, 18.2), 7, bay=2.2)
    curtain_wall(m, (-6, 3.4), (-41.2, 3.4), 11, bay=4.4, low=5, white=.3)
    curtain_wall(m, (3.6, -3), (10.5, -3), 3, bay=1.7)
    curtain_wall(m, (5.5, -10.6), (3.6, -3), 8, bay=2)
    curtain_wall(m, (10.5, -3), (12.8, -7.5), 1, bay=1.7)
    curtain_wall(m, (7, 18.2), (7, 12.4), 5, bay=2, low=5)
    curtain_wall(m, (12.4, 18.2), (7, 18.2), 10, bay=1.8, low=5)
    # The windowless lift core rises from the garden.
    block(m, -6.1, 7.1, 11, 12.4, 20.9, 60.9, WHITE, top=False)
    block(m, -6.2, -5, 3.4, 12.4, 20.9, 60.9, WHITE, top=False)
    block(m, -37.3, -30, 3, 7.2, 20.9, 66.9, WHITE, top=ROOF)
    for f in range(TOP+1):
        z = LEVEL[f]
        # Ocean balconies and the narrow recess on the avenue.
        block(m, 70.1, 72.3, -1.9, 18, z-.28, z, WHITE, bottom=m.detail)
        block(m, 61.1, 63.7, -6, -1.9, z-.28, z, WHITE, bottom=m.detail)
        if m.detail:
            if f < TOP:
                block(m, -42, -41.1, -4.2, -2, z-.25, z, WHITE, bottom=True)
                m.wall((72.25, -1.9), (72.25, 18)).panel(9.95, z+.05, 19.9, 1, RAIL, 0)
                m.wall((61.2, -5.95), (63.7, -5.95)).panel(1.25, z+.05, 2.5, 1, RAIL, 0)
    m.wall((-41.2, 3.4), (-41.2, -10.6)).panel(6.5, 5.8, 1.8, 54.6, DEEP, .1)


def roof(m):
    z = 60.8
    for x0, x1, y0, y1, top in [(-37.3, -33, -7, 1.5, 66), (-33, 1, -.9, 1.5, 65.9),
                                (-6, 10.4, 3, 12.2, 68.8), (1, 10.4, .8, 3, 65.9),
                                (10.4, 20.4, 1.2, 12.2, 65.8), (20.4, 45.5, 3.1, 8.7, 65.7),
                                (45.5, 61, 3, 12.2, 65.9), (55.2, 58.2, 12.2, 16.5, 65.8),
                                (19.6, 22.8, -2.8, 3.1, 65.8), (30.6, 36.8, .9, 3.1, 65.4)]:
        block(m, x0, x1, y0, y1, z, top, WHITE, top=ROOF)
    # Lower private rooms and stairs between the open terraces.
    for x0, x1, y0, y1, top in [(-29, -25, -8, -.9, 63.7), (-24, -20, -6, -.9, 63.7),
                                (-13, -9, -5, -.9, 65.4), (14, 19.6, -2.6, 1.2, 63.6),
                                (30, 32, -5.4, .9, 64.4), (45.6, 46.4, -5.4, 3, 64.4),
                                (23, 26, 8.7, 15, 64.2), (42, 45.5, 8.7, 12, 64),
                                (61, 70, -1.8, 8.6, 63.5)]:
        block(m, x0, x1, y0, y1, z, top, STONE, top=ROOF)
    flat(m, -36, -30, -10.2, -7.4, z+.08, DECK)
    for x0, x1, y0, y1 in [(-20, -14, -9.8, -2), (-8, 2.6, -9.8, -2), (23.4, 29.6, -5, 2.6),
                           (37, 45, -5, 2.6), (26.6, 41.6, 9.2, 15.8), (47, 60, -7, -3.2),
                           (46, 54.6, 12.6, 15.8), (61.6, 69.8, 9.2, 17.6), (10.6, 19, 12.6, 17.8)]:
        flat(m, x0, x1, y0, y1, z+.08, DECK)
    for x0, x1, y0, y1 in [(47.6, 63.8, -2.6, .1), (55.6, 59.4, -5, -3.3), (42.4, 44.8, -.6, 2.8),
                           (62, 65.6, 11, 13.3), (38.2, 41.4, 9.4, 10.7), (21, 22.8, 11.2, 14.4),
                           (-29, -26.4, -10, -8.4), (-4, -.6, -3.8, -2.2)]:
        if m.detail:
            block(m, x0-.3, x1+.3, y0-.3, y1+.3, z, z+.3, WHITE)
        flat(m, x0, x1, y0, y1, z+.38, POOL)
    if m.detail:
        for a, b in zip(BODY, BODY[1:]+BODY[:1]):
            w = m.wall(a, b)
            w.panel(w.length/2, z+.05, w.length-.1, 1.05, RAIL, -.12)
        for x, y, w, d, h in [(-22, .3, 3, 1.6, .9), (-3, 7, 3.2, 3.2, 1.05), (3.5, 8.5, 4, 2.6, .9),
                              (13, 8, 2.8, 2.8, 1.1), (17, 5, 2.4, 2.4, .9), (28, 6, 4, 2, 1),
                              (37, 6, 4, 2, 1), (50, 8, 3, 3, 1.1)]:
            base = 68.8 if -6 < x < 10 else 65.75
            if base == 68.8:
                h = .25
            m.box(x, y, base, w, d, h, STEEL, bottom=False)
        for x, y, w, d in [(-14.4, -6, .8, 6.6), (22.9, -4, .8, 2.4), (36.6, 1.6, .7, 1.4),
                           (-31.2, -8.8, .8, 2.6), (68.6, 13.4, 1.2, 6)]:
            m.box(x, y, z, w, d, 1.1, "66834f", bottom=False)


def podium(m):
    # Three-storey range on Collins Avenue, then a step up to the courts.
    block(m, -52, -42.6, 13.3, 57.2, -.6, 14.6, WHITE, top=ROOF)
    block(m, -42.6, -38.3, 3.4, 57.2, -.6, 17.6, WHITE, top=ROOF)
    block(m, -38.3, 27, 0, 51.6, 5.8, DECK_Z, WHITE, top=ROOF)
    block(m, -38.3, 27, 3.4, 51.6, -.6, 5.8, WHITE, top=False)
    block(m, -38.3, -36, 51.6, 57.2, -.6, DECK_Z, WHITE, top=ROOF)
    block(m, -19, 27, 51.6, 57.2, -.6, DECK_Z, WHITE, top=ROOF)
    block(m, -36, -19, 51.6, 57.2, -.6, 14.8, WHITE, top=ROOF)
    block(m, -36, -19, 56.7, 57.2, 17.2, 17.9, WHITE, bottom=True)
    for x in (-32, -28, -24):
        block(m, x, x+.5, 51.6, 56.8, 17.2, 17.9, WHITE, bottom=True)
    # Blank portal framing at the avenue corner. No emblem or lettering.
    block(m, -52, -42.6, 2, 13.3, -.6, 6, WHITE, top=DECK)
    block(m, -52, -49.4, 2, 13.3, 13.3, 14.9, WHITE, bottom=True)
    block(m, -49.4, -42.6, 2, 5.5, 13.3, 14.9, WHITE, bottom=True)
    for x0, x1, y0, y1 in [(-52, -51.2, 2, 2.8), (-52, -51.2, 12.6, 13.3), (-43.4, -42.6, 2, 2.8)]:
        block(m, x0, x1, y0, y1, 6, 13.3, WHITE, top=False)
    m.wall((-49.4, 13.2), (-42.7, 13.2)).panel(3.35, 6.1, 6.6, 7.1, TEAL, .06)
    m.light(-46, 11, 8.6, 4, "ffd9a6")
    # Collins Avenue glazing in white framed bays.
    w = m.wall((-52, 57.2), (-52, 13.3))
    n = 9
    for i in range(n):
        s = (i+.5)*w.length/n
        for z, h, tint in [(.3, 4.5, DEEP), (6, 3.6, PANE), (10.3, 3.2, PANE)]:
            w.panel(s, z, w.length/n-.7, h, tint, .05)
            if (i*5+int(z)*3) % 7 < 2:
                w.panel(s-.9, z+.3, 1.7, 2.4, ROOM, .1)
        if m.detail:
            w.box(i*w.length/n+.05, 5.2, .45, .8, 8.9, WHITE, .35)
            w.panel(s, .3, .12, 13.2, STEEL, .1)
    w.box(w.length/2, 5, w.length, 1.5, .4, WHITE, .7)
    w.box(w.length/2, 13.9, w.length, 1, .7, WHITE, .45)
    # Long garage wall on the north lane, vented in shallow slots.
    lane = m.wall((47, 57.2), (-52, 57.2))
    for s0, s1, tops in [(1, 4.5, 2), (5.5, 9.5, 3), (10.5, 14.5, 4), (15.5, 19.5, 5),
                         (20.5, 65, 6), (66.5, 82, 4), (91, 98, 4)]:
        for k in range(tops):
            z = [1, 4.4, 7.4, 10.4, 13.4, 16.6][k]
            lane.panel((s0+s1)/2, z, s1-s0, 1.35, DEEP, .05)
    if m.detail:
        for s in range(24, 65, 5):
            lane.panel(s, 1, .6, 17, WHITE, .12)
    # Terraced suites descend toward the garden, three metres at a time.
    edge = [(27, 32, 17.8), (32, 37, 14.7), (37, 42, 11.7), (42, 47, 8.65)]
    rows = [56.6-4.64*i for i in range(9)]
    upper = DECK_Z
    for k, (x0, x1, z) in enumerate(edge+[(47, 52, 5.65)]):
        if k < 4:
            block(m, x0, x1, 12, 57.2, -.6, z, WHITE, top=DECK)
        front = m.wall((x0, 12), (x0, 57.2))
        front.panel(25.8, z+.1, 37.5, 2.3, PANE, .05)
        if m.detail:
            block(m, x0-.25, x0, 18.2, 57.2, upper, upper+.55, WHITE)
        for i, y in enumerate(rows):
            if k < 4:
                m.quad((x0, y-.13, z), (x1, y-.13, z), (x1, y-.13, z+1), (x0, y-.13, upper+.8), WHITE)
                m.quad((x1, y+.13, z), (x0, y+.13, z), (x0, y+.13, upper+.8), (x1, y+.13, z+1), WHITE)
                if m.detail:
                    m.quad((x0, y-.13, upper+.8), (x1, y-.13, z+1), (x1, y+.13, z+1), (x0, y+.13, upper+.8), WHITE)
            if i < 8 and (i*5+k*7) % 11 < 3:
                front.panel(y-12-2.3, z+.2, 2.2, 2.1, ROOM, .1)
        upper = z
    for y in rows:
        block(m, 5, 22, y-.13, y+.13, DECK_Z, 24, WHITE)
    for x0, x1, y0, y1, z in [(.4, 4.6, 49.4, 56.6, 25.9), (.4, 3.6, 43, 47, 24.8),
                              (11, 14.2, 52.4, 56.4, 24.8), (11, 14.2, 47.6, 51.6, 24.8),
                              (11, 14.2, 39, 45.2, 24.8), (11, 14.2, 29.4, 36, 24.8),
                              (11, 14.2, 23, 26.2, 24.8)]:
        block(m, x0, x1, y0, y1, DECK_Z, z, WHITE, top=STONE)
        m.wall((x1, y0), (x1, y1)).panel((y1-y0)/2, DECK_Z+.2, y1-y0-.7, 2.5, TEAL, .05)
    flat(m, 14.3, 26.6, 19.6, 56.4, DECK_Z+.07, DECK)


def garden(m):
    z = DECK_Z
    flat(m, -32.6, 4.4, 13.2, 46.8, z+.07, "547a78")
    flat(m, -28, -15.4, 17.5, 43.5, z+.13, "4c7286")
    flat(m, -11.4, 3, 18, 45.5, z+.13, "648a92")
    if m.detail:
        def line(x0, y0, x1, y1):
            flat(m, min(x0, x1)-.07, max(x0, x1)+.07, min(y0, y1)-.07, max(y0, y1)+.07, z+.2, "e8ece8")
        for x in (-26.2, -24.9, -18.5, -17.2):
            line(x, 18.6, x, 42.4)
        for y in (18.6, 24.1, 36.9, 42.4):
            line(-26.2, y, -17.2, y)
        line(-21.7, 24.1, -21.7, 36.9)
        block(m, -27, -16.4, 30.46, 30.54, z+.2, z+1.1, "44555b")
        for x in (-10.6, 2.2):
            line(x, 18.8, x, 44.7)
        for y in (18.8, 31.7, 44.7):
            line(-10.6, y, 2.2, y)
        for y, s in ((18.8, 1), (44.7, -1)):
            for x in (-6.6, -1.8):
                line(x, y, x, y+s*5.8)
            line(-6.6, y+s*5.8, -1.8, y+s*5.8)
            m.beam((-4.2, y-s*.6, z), (-4.2, y-s*.6, z+3.6), .09, STEEL, 4)
            m.box(-4.2, y-s*.1, z+2.9, 1.8, .1, 1.05, WHITE)
    # Slatted shade roof between the courts and the tower.
    top = 29.85
    for y in (3.7, 9.1):
        block(m, -29.4, -6.2, y-.15, y+.15, top-.45, top, WHITE, bottom=True)
        for x in (-29.2, -21.6, -14, -6.6) if m.detail else (-29.2, -6.6):
            block(m, x, x+.3, y-.15, y+.15, z, top-.45, WHITE, top=False)
    n = 22 if m.detail else 5
    for i in range(n):
        x = -29.3+22.8*i/(n-1)
        block(m, x-.14, x+.14, 3.6, 9.2, top-.2, top, WHITE, bottom=m.detail)
    for x, y, h in [(-35.7, 14, 7.2), (-35.9, 18.4, 7.6), (-35.6, 22.6, 6.6), (-35.8, 32, 4.3),
                    (-35.6, 37, 4.2), (-35.8, 46, 7.4), (-33, 49.4, 7.8), (-28, 49.2, 7.9),
                    (-22.5, 49.4, 8), (-17, 49, 8), (-12, 48.4, 8), (-8.4, 45.4, 8),
                    (-31, 11.2, 8.2), (-25, 11.3, 8.6), (-19, 11.2, 8.4), (-13, 11.3, 8.2)]:
        m.tree(x, y, z, h)


def entrance(m):
    # The long arrival canopy leans with the balconies above it.
    ring = [(13.4, -9.4), (20.4, -27.4), (42, -27.4), (36.4, -9.4)]
    m.prism(ring, 5.55, 6.2, WHITE, cap=ROOF, bottom=True)
    for x, y in [(21.6, -25.8), (39.8, -25.8), (19.8, -14), (35.4, -14)]:
        m.box(x, y, -.2, .9, .9, 5.75, WHITE, top=False, bottom=False)
    for x, y in [(23, -18), (29, -21), (35, -18)]:
        m.light(x, y, .8, 4.6, "ffcf92")
    block(m, -45.6, -41.2, -12.4, 1, 4.9, 5.5, WHITE, bottom=True)
    for y in (-12, .2) if not m.detail else (-12, -5.8, .2):
        block(m, -45.4, -44.9, y, y+.5, -.6, 4.9, WHITE, top=False)
    m.light(-43.6, -6, .6, 3.8, "ffcf92")


def build(m):
    tower(m)
    roof(m)
    podium(m)
    garden(m)
    entrance(m)
