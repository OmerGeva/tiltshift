"""Bras Basah Complex: two staggered slab blocks over an arcaded podium.

Local axes: +X faces Bain Street, -Y faces North Bridge Road.
"""
from art import glass, leaf, metal, pavers, warm

W, S, E, N = -33.7, -49, 35, 62
PLACE = dict(name="Bras Basah Complex", at=[103.853672, 1.2968], angle=51.4,
             group="attraction", view=[0, 4, 26, 17.45, 57, -10], detail=74,
             replace=[[W, S, E, N]],
             lot=dict(ground=[W-1, S-1, E+1.6, N+1], surface="plaza"))

WHITE, STONE, TRIM = "e9e8e4", "d3cfc6", "f3f2ee"
ENDS, SEAM = "bcc3cb", "eceeef"
RED, SHADE = "b5414c", "5f6264"
DECK, PLANT = pavers("b3aca0"), leaf("5d8148")
GLASS, SHOP = glass("394650"), glass("4b5558")
ROOM, STORE = warm("a29478"), warm("b49c74")
STEEL = metal("9ba1a5")

TOWER, STEP, FLOORS = 18.0, 2.65, 20
TOP = TOWER+STEP*FLOORS
LENGTH = 61
# Projecting laundry bays, then the remaining window stacks (centre, width).
BAYS = [(5.5, 15.5), (28, 37), (44, 53)]
STACKS = [(2.9, 3.4), (24.2, 2.5), (26.6, 1.7), (39, 2), (42, 2), (56.6, 3.6)]
STAIR = (19.4, 4.4)


def occupied(a, b, c):
    return (a*37+b*61+c*23+a*b*7+b*c*5) % 29 < 5


def block(m, x0, y0, x1, y1, z, top, tint, cap=None, bottom=True):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, tint, top=cap, bottom=bottom)


class Slab:
    """One block, drawn from its street end. The twin is a half turn of the first."""
    def __init__(self, m, x, y, turn, key):
        self.m, self.x, self.y, self.t, self.key = m, x, y, turn, key

    def at(self, d, s):
        return self.x+self.t*d, self.y+self.t*s

    def box(self, d0, s0, d1, s1, z, top, tint, cap=None, bottom=True):
        a, b = self.at(d0, s0), self.at(d1, s1)
        block(self.m, min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1]),
              z, top, tint, cap, bottom)

    def outer(self, d):
        return self.m.wall(self.at(d, 0), self.at(d, LENGTH))

    def court(self, d):
        return self.m.wall(self.at(d, LENGTH), self.at(d, 0))

    def shell(self):
        m = self.m
        ring = [(1.4, 0), (11.2, 0)]
        for a, b in BAYS:
            ring += [(11.2, a), (13.3, a), (13.3, b), (11.2, b)]
        ring += [(11.2, LENGTH), (1.4, LENGTH)]
        m.prism([self.at(*p) for p in ring], TOWER, TOP+1, WHITE, cap="c4c4bf", bottom=True)
        # Open void deck between the podium garden and the first flats.
        self.box(3.2, 1, 9.5, LENGTH-1, 14.8, TOWER, SHADE, False, False)
        for s in ((0, 9.5, 19.5, 30, 40.5, 50.5, LENGTH-.7) if m.detail else (0, 30, LENGTH-.7)):
            self.box(1.4, s, 11.2, s+.7, 14.8, TOWER, STONE, False, False)
        for s in (0, LENGTH):
            a, b = ((1.4, s), (11.2, s)) if not s else ((11.2, s), (1.4, s))
            wall = m.wall(self.at(*a), self.at(*b))
            wall.panel(4.9, 14.8, 9.6, TOP-14.2, ENDS, .05)
            for f in range(FLOORS+1):
                if m.detail or f % 4 == 0:
                    wall.panel(4.9, TOWER+f*STEP-.1, 9.6, .22, SEAM, .1)

    def end_details(self):
        # Four boxed hoods on Victoria Street and slit windows on the other ends.
        for s in (0, LENGTH):
            a, b = ((1.4, s), (11.2, s)) if not s else ((11.2, s), (1.4, s))
            wall = self.m.wall(self.at(*a), self.at(*b))
            if self.key and not s:
                for u in (3.3, 6.5):
                    for k in range(4):
                        z = TOP-1.7-k*STEP
                        wall.box(u, z-1.1, 2.7, 1.1, 2.2, RED, .55)
                        wall.panel(u, z-.75, 2.1, 1.5, GLASS, 1.14)
            else:
                for k in range(4):
                    for u in (3.2, 6.6):
                        wall.panel(u, TOP-1.9-k*STEP, 2.2, .62, GLASS, .14)

    def outer_face(self):
        m, face, back = self.m, self.outer(13.3), self.outer(11.2)
        for i, (a, b) in enumerate(BAYS):
            mid, w = (a+b)/2, b-a-2.2
            face.panel(mid, TOWER+.3, w, TOP-TOWER-.5, RED, .05)
            for f in range(FLOORS):
                z = TOWER+f*STEP+1.02
                rooms = [occupied(f, i*2+j, self.key) for j in (0, 1)]
                if not m.detail:
                    face.panel(mid, z, w, 1.3, GLASS, .16)
                for j, on in enumerate(rooms):
                    s = mid+(-w/4 if j == 0 else w/4)
                    if m.detail:
                        face.panel(s, z, w/2-.75, 1.3, ROOM if on else GLASS, .11)
                        face.panel(s+(w/4-.18)*(1 if j == 0 else -1), z, .36, 1.3, TRIM, .11)
                    elif on:
                        face.panel(s, z, w/2-.75, 1.3, ROOM, .3)
                if m.detail:
                    for s, turn in ((a, 1), (b, -1)):
                        p, q = self.at(11.2, s), self.at(13.3, s)
                        side = m.wall(p, q) if turn == 1 else m.wall(q, p)
                        side.panel(1.05, z+.45, .5, .6, GLASS, .04)
                    if f % 3 != 1:
                        for s in (mid-w/4, mid+w/4):
                            m.wire(face.pt(s, z-.1, .1), face.pt(s, z+.25, 2.3), .035, STEEL)
        for i, (s, w) in enumerate(STACKS):
            for f in range(FLOORS):
                z, on = TOWER+f*STEP+1.02, occupied(f, i+9, self.key)
                if m.detail or on:
                    back.panel(s, z, w, 1.25, ROOM if on else GLASS, .06 if m.detail else .2)
                if m.detail:
                    if w > 2.2 and (f+i) % 4:
                        back.box(s+w*.28, z-.72, .85, .4, .58, "c6c8c6", .24)
            if not m.detail:
                back.panel(s, TOWER+.8, w, TOP-TOWER-1.2, glass("7b8389"), .06)
        # Red stair landings in the first deep recess.
        s, w = STAIR
        back.panel(s, TOWER, w, TOP-TOWER-.2, "4b4748", .05)
        for f in range(FLOORS):
            z = TOWER+f*STEP
            if m.detail:
                back.box(s, z, w, 1.1, 1.12, RED, .6)
                m.quad(back.pt(s-w/2, z+1.12, 1.17), back.pt(s, z+1.12, 1.17),
                       back.pt(s, z+1.75, 1.17), back.pt(s-w/2, z+1.12, 1.17), RED)
            else:
                back.panel(s, z, w, 1.25, RED, .6)

    def court_face(self):
        m, face = self.m, self.court(1.4)
        # Access galleries repeat every fourth floor, with flats between them.
        for f in range(FLOORS):
            z = TOWER+f*STEP
            if f % 4 == 0:
                self.box(0, 1, 1.4, LENGTH-1, z-.1, z+1.05, TRIM)
                face.panel(LENGTH/2, z+1.05, LENGTH-3, 1.35, "55595b", .06)
                for k in range(4):
                    if (k+f+self.key) % 3 == 0:
                        face.panel(9+k*14.2, z+1.75, 1.3, .55, ROOM, .18)
                continue
            for i in range(6):
                s = 6.2+i*9.72
                on = [occupied(f, i*2+j+17, self.key) for j in (0, 1)]
                if not m.detail and i % 2 == 0:
                    # Two flats share one quiet dark band in the overview.
                    face.panel(s+4.86, z+1.05, 15.9, 1.2, glass("707a80"), .06)
                for j, u in enumerate((-1.75, 1.75)):
                    if m.detail or on[j]:
                        face.panel(s+u, z+1.05, 2.5, 1.2, ROOM if on[j] else GLASS, .08 if m.detail else .2)
                    if m.detail:
                        face.panel(s+u, z+.88, 2.7, .13, SEAM, .13)
        for s in (11.1, 30.5, 49.9):
            face.panel(s, TOWER+3.6, 2.3, TOP-TOWER-4.4, "504a4b", .22)
            for f in range(1, FLOORS):
                if f % 4 and m.detail:
                    face.box(s, TOWER+f*STEP, 2.4, .9, 1, RED, .5)
                elif f % 4:
                    face.panel(s, TOWER+f*STEP, 2.4, 1.1, RED, .9)

    def roof(self):
        m = self.m
        for s, w in ((12, 7), (30.5, 9), (49, 7)):
            self.box(1.4, s-w/2, 6.4, s+w/2, TOP+1, TOP+3.4, TRIM, "b7b9b7", False)
            if m.detail:
                self.box(1.9, s-1.6, 4.7, s+1.6, TOP+3.4, TOP+4.0, "a9adae", None, False)
        for d, s, h in ((8.7, 9, 3.6), (8.7, 33, 3.9), (8.7, 51, 3.4)):
            x, y = self.at(d, s)
            m.wire((x, y, TOP+1), (x, y, TOP+1+h), .07, STEEL)
            if m.detail:
                for k in (.55, .8, 1):
                    m.wire((x-.9, y, TOP+1+h*k), (x+.9, y, TOP+1+h*k), .035, STEEL)

    def build(self):
        self.shell()
        self.end_details()
        self.outer_face()
        self.court_face()
        self.roof()


def shops(m, wall, a, b, n, key):
    """Dark glazed bays behind the arcades, with a few individual shops lit."""
    step = (b-a)/n
    for level, z in enumerate((1.0, 5.4)):
        if not m.detail:
            wall.panel((a+b)/2, z, b-a-.8, 2.5, SHOP, .06)
        for i in range(n):
            on = (i*5+level*7+key*3) % 11 < 4
            if m.detail or on:
                wall.panel(a+(i+.5)*step, z, step-.9, 2.5, STORE if on else SHOP, .08 if m.detail else .16)


def railing(m, wall, a, b, z, out):
    if m.detail:
        for h in (.35, .7, 1.05):
            m.wire(wall.pt(a, z+h, out), wall.pt(b, z+h, out), .04, STEEL)


def podium(m):
    k = 2.4
    core = [(W+k, S+k), (0, S+k), (0, -42), (8.7, -42), (8.7, S+k), (E-k, S+k), (E-k, N-k), (W+k, N-k)]
    m.prism(core, 0, 14.8, SHADE, cap=DECK)
    block(m, W, S, E, N, 0, .8, STONE, "aa7566", False)

    # Bain Street: two shopping levels, two open decks and a full parapet.
    for z, top in ((4.0, 5.4), (7.7, 9.1), (11.1, 12.4), (14.3, 15.8)):
        block(m, E-k, S+.5, E, N-.5, z, top, WHITE)
    bain = m.wall((E, S), (E, N))
    inner = m.wall((E-k, S), (E-k, N))
    shops(m, inner, 3, 108, 14, 1)
    for i in range(16):
        s = .9+i*7.28
        bain.box(s, .8, .7, .7, 13.6, STONE, -.45, False)
        if m.detail and 0 < i < 15:
            m.light(*bain.xy(s, -1), 3.5, 4.2, "ffd6a0")
    railing(m, bain, 2, 110, 5.4, -.12)
    # Low street canopy, broken at the middle entrance.
    for a, b in ((11, 47), (60, 96)):
        bain.box((a+b)/2, 3.55, b-a, 1.3, .22, "8b8178", .7)
        if m.detail:
            for i in range(6):
                s = a+(i+.5)*(b-a)/6
                m.wire(bain.pt(s, 3.75, 1.2), bain.pt(s, 6.8, .05), .05, STEEL)

    # Blank corner screen. It has no posters or lettering.
    for z in (8.4, 15.45):
        bain.box(5, z, 9.6, 1, .35, TRIM, .5)
    for s in (.4, 9.6):
        bain.box(s, 8.7, .4, 1, 6.8, TRIM, .5)
    for level, z in enumerate((9.35, 12.7)):
        for i in range(4):
            bain.panel(1.7+i*2.1, z, 1.45, 1.4, ("bd5b63", "c98a55", "8b7195", "759b86")[(i+level) % 4], .4)

    # North Bridge Road: Bain corner, Block 233 pier, entrance and office wing.
    street = m.wall((W, S), (E, S))
    front = m.wall((W, S+k), (E, S+k))
    x = lambda v: v-W
    block(m, 18.9, S, E, S+.5, 7.7, 15.8, WHITE)
    block(m, 19.9, S+.5, E-k, S+k, 7.7, 15.8, WHITE)
    block(m, 19.9, S, E, S+.5, 4.0, 5.4, WHITE)
    block(m, 19.9, S+.5, E-k, S+k, 4.0, 5.4, WHITE)
    for u in (24.8, 29.8):
        street.box(x(u), .8, .7, .7, 6.9, STONE, -.45, False)
    for i in range(5):
        street.panel(x(21.7+i*2.65), 9.4, 2.15, 2.75, TRIM if m.detail else "f7f6f3", .12)
    street.box(x(27.2), 15.8, 15.8, 1.1, .3, TRIM, .1)
    block(m, 10.1, S, 19.9, S+k, 0, 14.8, ENDS, False, False)
    # The entrance opens below a planted terrace and an empty lattice sign frame.
    block(m, 0, S, 10.1, -42, 7.4, 10.9, WHITE, DECK)
    block(m, 0, S, 10.1, S+k, 4.0, 5.2, WHITE)
    block(m, .5, S+.5, 9.6, S+2.3, 10.9, 12.5, PLANT, None, False)
    m.wall((0, -42), (10.1, -42)).panel(4.35, 10.9, 8.7, 3.9, WHITE, .05)
    m.wall((0, S+k), (0, -42)).panel(2.3, 10.9, 4.6, 3.9, WHITE, .05)
    m.wall((8.7, -42), (8.7, S+k)).panel(2.3, 10.9, 4.6, 3.9, WHITE, .05)
    for z in (10.4, 11.4, 12.4):
        street.box(x(6.4), z, 13.4, .16, .16, STEEL, .75)
    for u in (0, 4.3, 8.6, 12.9):
        street.box(x(u), 10.4, .15, .16, 2.1, STEEL, .75)
    if m.detail:
        for i in range(4):
            street.box(x(5), .8-(i+1)*.2, 9, .3, .2, "a65a48", .15+i*.3)

    block(m, W, S, 0, -7, 7.6, 18.6, WHITE, "bcbab3")
    block(m, W+.4, S+.4, -.4, -7.4, 18.62, 18.9, "aaa9a4", None, False)
    block(m, W, S, 0, S+k, 4.0, 5.3, WHITE)
    block(m, W, S+k, W+k, -7, 4.0, 5.3, WHITE)
    side = m.wall((W, -7), (W, S))
    side_core = m.wall((W+k, N), (W+k, S))
    shops(m, front, 3, 32, 5, 2)
    shops(m, front, 55, 65, 2, 4)
    shops(m, front, 34.5, 42, 1, 1)
    shops(m, side_core, 70, 108, 6, 3)
    railing(m, street, .5, 33, 5.3, -.12)
    railing(m, side, .5, 41.5, 5.3, -.12)
    for wall, n in ((street, 4), (side, 5)):
        length = 33.7 if wall is street else 42
        step = length/n
        for i in range(n+1):
            wall.box(min(length-.45, max(.45, i*step)), .8, .85, .85, 6.8, STONE, -.48, False)
        for level in range(3):
            z = 8.4+level*3.35
            for i in range(n):
                s, on = (i+.5)*step, (i*3+level*5+n) % 8 < 2
                wall.panel(s, z, step-1.1, 1.75, GLASS, .06)
                if on:
                    wall.panel(s-step/5, z+.06, step*.32, 1.63, ROOM, .16)
                if m.detail:
                    for j in range(1, 5):
                        wall.panel(s-(step-1.1)/2+j*(step-1.1)/5, z, .09, 1.75, STEEL, .2)
                    wall.panel(s, z-.17, step-.9, .17, SEAM, .13)

    # Cashin and Miller Street side, plain above the service arcade.
    block(m, W, -7, W+k, N, 7.6, 15.6, STONE)
    block(m, W, -7, W+k, N, 4.0, 5.3, WHITE)
    lane = m.wall((W, N), (W, -7))
    for i in range(9):
        lane.box(.45+i*8.51, .8, .75, .75, 6.8, STONE, -.45, False)
    if not m.detail:
        lane.panel(34.5, 11.4, 65, 1.6, glass("5c666c"), .06)
    for i in range(8):
        if m.detail:
            lane.panel(4.7+i*8.51, 11.4, 6.2, 1.6, GLASS, .06)
            lane.panel(4.7+i*8.51, 8.6, 6.2, .8, "6e7273", .06)
    shops(m, side_core, 3, 68, 8, 5)

    # Victoria Street: broad blank panel, planted balconies, then the solid corner.
    block(m, W+k, N-k, -11, N, 4.2, 15.6, STONE)
    block(m, W, N-k, W+k, N, 0, 4.2, STONE, False)
    block(m, 15, N-k, E-k, N, 4.0, 15.8, WHITE)
    block(m, E-k, N-.5, E, N, 4.0, 15.8, WHITE)
    victoria = m.wall((E, N), (W, N))
    v = lambda u: E-u
    for i in range(5):
        victoria.panel(v(-15.2-i*3.6), 9.7, 2.5, 2.5, TRIM, .12)
    victoria.panel(v(-20.5), 5.2, 9.5, 2.5, GLASS, .07)
    victoria.panel(v(-18.2), 5.3, 2.4, 2.3, STORE, .15)
    victoria.box(v(-20.5), 3.7, 12, 1, .28, "8c4c4b", .5)
    for z, top in ((4.0, 5.3), (7.7, 9.0), (11.1, 12.4), (14.3, 15.6)):
        block(m, -11, N-k, 15, N, z, top, WHITE)
        if z > 7:
            victoria.box(v(2), top, 23, .8, .65, PLANT, -.6)
    for u in (-11, -2.4, 6.3, 15, 25, 34.3):
        victoria.box(v(u), .8, .7, .7, 13.4 if u < 15 else 3.2, STONE, -.45, False)
    shops(m, m.wall((E, N-k), (W, N-k)), 4, 65, 7, 6)


def garden(m):
    # Low translucent canopy over the event atrium. Its exact plan is estimated.
    y0, y1, x0, x1, z = 17, 43, -7.5, 7.5, 15.9
    ridge = z+2.2
    roof = "c3d2d1"
    m.quad((x0, y1, z), (x0, y0, z), (0, y0, ridge), (0, y1, ridge), roof)
    m.quad((0, y1, ridge), (0, y0, ridge), (x1, y0, z), (x1, y1, z), roof)
    m.tri((x0, y0, z), (x1, y0, z), (0, y0, ridge), roof)
    m.tri((x1, y1, z), (x0, y1, z), (0, y1, ridge), roof)
    block(m, x0+.3, y0+.3, x1-.3, y1-.3, 14.8, z, STONE, False, False)
    if m.detail:
        for i in range(8):
            y = y0+.2+i*(y1-y0-.4)/7
            for a in (x0, x1):
                m.wire((a, y, z+.08), (0, y, ridge+.08), .06, STEEL)
    for x, y, w, d in ((28, 5, 5, 13), (28, 38, 5, 15), (14, 32, 6, 4), (14, 52, 9, 3), (-3, 4, 9, 3), (28, -30, 4, 14)):
        m.box(x, y, 14.8, w, d, .9, PLANT, bottom=False)
    for i, (x, y) in enumerate(((28, 2), (28, 36), (28, 42), (14, 52), (-3, 4), (28, -30))):
        m.tree(x, y, 15.6, 4.2+i % 3*.6)
    # Office wing plant.
    for x, y, w, d, h in ((-25, -38, 6, 5, 2.2), (-14, -22, 8, 5, 2.6)):
        m.box(x, y, 18.9, w, d, h, "b9bcbb", bottom=False)
    if m.detail:
        for i in range(5):
            m.box(-29+i*2.5, -14, 18.9, 1.6, 1.6, 1.3, "a4a9aa", bottom=False)


def build(m):
    podium(m)
    garden(m)
    Slab(m, 8.7, S, 1, 0).build()
    Slab(m, -11.5, N, -1, 1).build()
    for x in (-27, -13, 5, 27):
        m.light(x, S+1.2, 3.6, 6, "ffd6a0")
    for x in (-22, 2, 25):
        m.light(x, N-1.2, 3.6, 6, "ffd6a0")
