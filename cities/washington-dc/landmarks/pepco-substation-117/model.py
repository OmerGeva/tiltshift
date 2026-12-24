"""Pepco Substation 117, 8th Street NW.

A windowless 1957 substation behind a street wall of salvaged facades.
The fragments are finished with ruled joints and blind sashes, so this is
a building without lit rooms. South is s = 0 on the street wall.
"""
from math import cos, sin, pi
from art import brick, glass, lit, metal, shingle

PLACE = dict(
    name="Pepco Substation 117",
    at=[-77.0232947, 38.8956316],
    angle=0,
    group="landmark",
    order=140,
    detail=54,
    replace=[[0, 0, 4, 4]],
    view=[15, 0, 8, 19.6, 60, -150],
)

SOUTH, NORTH, WEST, FACE = -27.4, 27.2, -15.5, 15.3
ROOF = 14.23                       # surveyed median
LOW, MID, HIGH = 14.7, 16.4, 18.3  # screen tops, estimated

cream, blank, joint = "e6dcd0", "f0e8dc", "8d837b"
blue, coping = "8da5bf", "e9e6df"
red, buff = brick("a45a47"), "d8cbbb"
wine, wine2 = "643039", "7a3f46"
brown, sand = "7b5d52", "80584c"
iron, louver, black = "2e353b", "3c4145", "252b30"
gravel, gravel2 = "c9b48c", "b7a07c"
steel = metal("8a9194")


def s(y):
    return y-SOUTH


class Front:
    """The street wall. Horizontal positions are local northings."""
    def __init__(self, m):
        self.m, self.w = m, m.wall((FACE, SOUTH), (FACE, NORTH))

    def block(self, a, b, z, top, tint, out, back=0, cap=None):
        self.w.box(s((a+b)/2), z, b-a, out-back, top-z, tint, (out+back)/2, cap)

    def pane(self, y, z, w, h, tint, out):
        self.w.panel(s(y), z, w, h, tint, out)

    def face(self, pts, tint, out):
        """A convex shape on the wall, counterclockwise from the street."""
        p = [self.w.pt(s(y), z, out) for y, z in pts]
        for i in range(1, len(p)-1):
            self.m.tri(p[0], p[i], p[i+1], tint)

    def line(self, y, z, w, h, out):
        if self.m.detail:
            self.pane(y, z, w, h, joint, out)

    def blind(self, y, z, w, h, out, arch=False, rows=2):
        """A false window with its sash ruled onto the stucco."""
        (self.w.arch if arch else self.w.panel)(
            s(y), z, w, h, blank, out, **({"n": 8 if self.m.detail else 4} if arch else {}))
        if self.m.detail:
            top = h-(w/2 if arch else .12)
            for q in (-1, 1):
                self.line(y+q*(w/2-.12), z+.12, .05, top-.12, out+.035)
            for k in range(rows+(1 if arch else 0)):
                self.line(y, z+.12+(top-.17)*k/rows, w-.24, .05, out+.035)
            if not arch:
                self.line(y, z+top-.05, w-.24, .05, out+.035)

    def band(self, y, z, r0, r1, lo, hi, tint, n=10, rise=1.):
        """A raised half ring over an opening, with its two soffits."""
        if not self.m.detail:
            n = max(4, n//2)
        def at(r, i, out):
            t = pi*i/n
            return self.w.pt(s(y)+r*cos(t), z+r*sin(t)*rise, out)
        q = self.m.quad
        for i in range(n):
            j = i+1
            q(at(r0, i, hi), at(r1, i, hi), at(r1, j, hi), at(r0, j, hi), tint)
            if self.m.detail:
                q(at(r1, i, hi), at(r1, i, lo), at(r1, j, lo), at(r1, j, hi), tint)
                q(at(r0, i, lo), at(r0, i, hi), at(r0, j, hi), at(r0, j, lo), tint)

    def hood(self, y, z, w, h, t, lo, hi, tint, sill=True):
        """Jambs, round head and sill around an arched opening."""
        r = w/2
        for q in (-1, 1):
            c = y+q*(r+t/2)
            self.block(c-t/2, c+t/2, z, z+h-r, tint, hi, lo)
        self.band(y, z+h-r, r, r+t, lo, hi, tint, 8)
        if sill:
            self.block(y-r-t-.1, y+r+t+.1, z-.2, z, tint, hi+.1, lo)

    def louvers(self, y, z, w, h, out, step=.36):
        self.pane(y, z, w, h, louver, out)
        if self.m.detail:
            for k in range(1, int(h/step)):
                self.pane(y, z+k*step, w, .07, black, out+.035)


def body(m):
    west, east, a, b = WEST, FACE, -2.7, 2.1
    ring = [(west, SOUTH), (east, SOUTH), (east, NORTH), (west, NORTH)]
    m.sides(ring, -2, ring, ROOF, "b9aca0")
    u, v = -12.8, 12.4
    for box, tint in (((west, b, east, NORTH), gravel), ((west, SOUTH, east, a), gravel2),
                      ((west, a, u, b), gravel2), ((v, a, east, b), gravel2)):
        x, y, X, Y = box
        m.cap([(x, y), (X, y), (X, Y), (x, Y)], ROOF, tint)
    # The central ventilation well is open below a light steel grid.
    well = [(u, a), (v, a), (v, b), (u, b)]
    m.cap(well, 10.6, "302c2c")
    m.sides(well[::-1], 10.6, well[::-1], ROOF, "6a605b")
    for y in (a-.12, b+.12):
        m.box((u+v)/2, y, ROOF, v-u+2.4, .24, .42, coping, bottom=False)
    for x in (u-.55, v+.55):
        m.box(x, (a+b)/2, ROOF, .8, b-a, .5, "aaa59d", bottom=False)
    for i in range(1, 15 if m.detail else 5):
        x = u+(v-u)*i/(15 if m.detail else 5)
        m.box(x, (a+b)/2, ROOF-.2, .13, b-a, .14, "9b8772", bottom=False)
    if m.detail:
        for i in (1, 2):
            m.box((u+v)/2, a+(b-a)*i/3, ROOF-.2, v-u, .13, .13, "9b8772", bottom=False)
    # Copings and the small green roof vents.
    m.box(west+.15, 0, ROOF, .3, NORTH-SOUTH, .42, coping, bottom=False)
    for y in (SOUTH+.15, NORTH-.15):
        m.box((west+east)/2, y, ROOF, east-west-.6, .3, .42, coping, bottom=False)
    for y in (8.6, 14.4, 20.2):
        for x in (-14.7, -5.7, 5.7):
            m.box(x, y, ROOF, .7, .7, .45, "b9d0c0", bottom=False)
    m.box(11.2, 25.2, ROOF, 6.4, 2.8, .85, "c3ad86", bottom=False)
    if m.detail:
        m.box(11.6, 15.2, ROOF+.12, .13, 16.6, .12, "887f70")
    # Radio mast beside the well.
    x, y = 13.1, 5.5
    m.box(x, y, ROOF, 2.5, 2.5, .3, "7b7f80", bottom=False)
    legs = [(x+.32*cos(2*pi*i/3), y+.32*sin(2*pi*i/3)) for i in range(3)]
    top = 25.4
    for p in legs:
        m.beam((*p, ROOF+.3), (*p, top), .05, steel, 4)
    if m.detail:
        for k in range(12):
            z = ROOF+.4+k*.9
            for i in range(3):
                m.beam((*legs[i], z), (*legs[(i+1) % 3], z+.85), .025, steel, 3)
        for z in (15.8, 18.8, 22, 25):
            m.beam((x, y, z), (x, y-1.1, z+.12), .04, steel, 4)
            m.beam((x, y-1.1, z-.2), (x, y-1.1, z+1.05), .035, steel, 4)


def north_pair(f):
    """Burgundy cast bay and the pale round-headed front under one cornice."""
    m, A, B, C, o = f.m, 11.9, 19.4, NORTH, .45
    f.block(A, C, -2, 16.7, cream, o, cap="cfc5b9")
    f.block(A, C, 16.7, 17.9, wine, o+.1)
    f.block(A-.1, C, 17.55, 17.85, wine2, 1.0, .5)
    f.block(A-.2, C, 17.85, HIGH, wine, 1.25, -.05, coping)
    f.block(A, C, 16.62, 16.8, wine2, .72, .4)
    if m.detail:
        for i in range(26):
            y = A+.35+i*(C-A-.7)/25
            f.block(y-.11, y+.11, 17.22, 17.55, wine2, .9, .5)
        for i in range(13):
            y = A+.6+i*(C-A-1.2)/12
            f.block(y-.41, y+.41, 16.88, 17.14, wine2, .63, .5)
    # The projecting bay has three broad lights and an attic of four.
    a, b, p = 20.4, 26.1, .95
    f.block(a, b, 5.05, 13, wine, p-.12, .3)
    for z, t, over, q in ((4.85, 5.25, .1, 1.05), (8.45, 9.1, .05, 1.02), (9.1, 9.45, .3, 1.35),
                    (9.45, 9.8, .1, 1.1), (12.45, 13.05, .05, 1.02), (13.05, 13.45, .35, 1.4)):
        f.block(a-over, min(b+over, C-.02), z, t, wine if over < .3 else wine2, q, .3)
    f.block(B, C, 13.45, 13.85, wine, .72, .4)
    edges = (a+.22, a+1.75, b-1.75, b-.22)
    for z, h in ((5.3, 3.1), (9.85, 2.55)):
        for l, r in zip(edges, edges[1:]):
            f.blind((l+r)/2, z+.05, r-l-.32, h-.1, p-.05)
        for y in edges:
            f.block(y-.16, y+.16, z, z+h, wine2, p+.12, .7)
    for i in range(5):
        y = a+.2+i*(b-a-.4)/4
        f.block(y-.16, y+.16, 13.85, 16.65, wine, .72, .4)
        if i:
            f.blind(y-(b-a-.4)/8, 14.02, 1.05, 2.4, o+.05)
    # Ruled masonry on the pale front.
    for k in range(18):
        z = 5.5+k*.62
        f.line((A+B)/2, z, B-A, .045, o+.035)
        for i in range(4):
            f.line(A+.9+(k % 2)*.9+i*1.8, z, .045, .62, o+.035)
    # One louvered vent among the blind windows, as on the street.
    for row, (z, h) in enumerate(((5.75, 3.55), (10.75, 2.8), (14, 2.25))):
        for i, y in enumerate((13.15, 15.03, 16.17, 18.2)):
            w = .82
            f.hood(y, z, w, h, .16, .4, .72, brown, row < 2)
            if row == 1 and i == 0:
                f.w.arch(s(y), z, w, h, black, .51, n=8)
            else:
                f.blind(y, z, w, h, .51, True)
    f.band(15.6, 8.72, 1.05, 1.28, .4, .85, brown, 10, .72)
    f.block(12.6, B-.3, 13.62, 13.82, brown, .72, .4)
    # Ground floor: brownstone porch, dark arched portal, ruled shopfront.
    f.block(11.3, 14.8, -2, 5.1, sand, 1.05, .2)
    f.w.arch(s(13.05), 0, 1.7, 4.2, black, 1.1, n=10)
    f.band(13.05, 3.35, .85, 1.2, 1, 1.22, "94695a", 10)
    for q in (-1, 1):
        f.block(13.05+q*1.03-.17, 13.05+q*1.03+.17, 0, 3.35, "94695a", 1.22, 1)
    f.block(15.85, 19.2, -2, 3.45, "454a4e", .72, .3)
    f.w.arch(s(17.52), 3.3, 2.7, 1.85, "454a4e", .72, n=12)
    f.band(17.52, 3.8, 1.35, 1.6, .4, .82, black, 12)
    f.pane(17.52, 0, 1.9, 2.75, blank, .78)
    f.line(17.52, .1, .05, 2.55, .83)
    f.block(19.5, C, 4.35, 4.5, buff, .55, .4)
    f.pane(25.5, 0, 1.15, 2.45, buff, .52)
    for y in (20, 20.4, 23.2, 23.6, 24.5, 26.4, 26.8):
        f.line(y, .3, .045, 3.7, .5)
    for z in (.3, 3.2, 3.95):
        f.line(21.8, z, 3.4, .045, .5)


def brick_arcade(f):
    m, a, b, o = f.m, 4.2, 11.9, .4
    f.block(a, b, 5.2, MID, red, o, cap=coping)
    f.block(a, b, -2, 5.2, cream, o-.05)
    f.block(a, b, 5.05, 5.35, coping, .65, .3)
    f.block(a, b, MID, MID+.14, coping, .5, -.15)
    f.block(a, b, 14.85, 15.05, red, .62, .35)
    if m.detail:
        for i in range(17):
            y = a+.3+i*(b-a-.6)/16
            f.block(y-.12, y+.12, 14.4, 14.85, red, .58, .35)
    f.block(a, b, 10.3, 10.55, buff, .55, .35)
    f.block(a, b, 12.45, 12.7, buff, .46, .35)
    for i in range(4):
        y = a+1.35+i*1.67
        f.w.arch(s(y), 10.6, 1.0, 3.05, black, .5, n=10 if m.detail else 5)
        f.band(y, 13.15, .5, .8, .35, .66, brick("93503f"), 10)
        if m.detail:
            for k in range(6):
                f.pane(y, 10.8+k*.38, .9, .07, "41474a", .54)
    # Three steel shop bays: pale transoms over dark sash.
    c, w = (a+b)/2, 5.7
    f.block(c-w/2, c+w/2, 5.5, 9.75, black, .5, .3)
    for i in range(3):
        y = c+(i-1)*w/3
        f.pane(y, 8.05, w/3-.2, 1.55, blank, .54)
        f.pane(y, 5.65, w/3-.2, 2.25, blank if i == 1 else glass("394247"), .54)
        f.line(y, 5.65, .06, 2.25, .58)
        f.line(y, 6.75, w/3-.2, .06, .58)
    for i in range(3):
        f.louvers(a+1.35+i*2.3, 0, 1.55, 4.1, .41)
    if m.detail:
        for i in range(12):
            f.pane(a+.45+i*.62, 4.55, .13, .13, joint, .39)


def turret_front(f):
    """Brick wing, corner turret, chimney and the great arched gable."""
    m, o = f.m, .4
    f.block(-14.2, 4.2, -2, 10.3, cream, .3)
    f.block(-14.2, 4.2, 10.3, LOW-.15, blue, .3)
    f.block(-1.9, 4.2, 9.35, 10.35, cream, .34, .1)
    # Wing over the roller door.
    f.block(-1.9, 4.2, 7.15, 9.35, red, o, .1)
    for y in (-.1, 2.1):
        f.blind(y, 4.85, 1.1, 3.15, o+.05, True)
        f.band(y, 7.45, .55, .92, .35, .5, brick("93503f"), 10)
    f.block(-1.75, 1.35, -2, 4.6, buff, .36, .1)
    f.pane(-.2, 0, 2.5, 4.35, "c8c0b1", .4)
    if m.detail:
        for k in range(1, 14):
            f.pane(-.2, k*.31, 2.5, .06, "8f897f", .44)
        for y in (2.6, 3.5):
            f.line(y, .4, .05, 3.7, .34)
    # Turret, with a wall that carries it back to the chimney.
    y, x, r = -4.75, FACE+.35, 1.72
    n = 20 if m.detail else 10
    f.block(-7.0, -1.9, 4.6, 12.3, red, o, .1)
    f.block(-2.6, -1.9, 4.6, 13.95, red, .62, -.1)
    f.block(-2.6, -1.95, -2, 4.6, red, .62, .1)
    f.block(-7.1, -6.55, -2, 4.6, red, .62, .1)
    m.column(x, y, 3.45, r, 9.05, red, n, cap=False)
    m.column(x, y, 12.42, r+.08, .16, iron, n, r+.3)
    m.column(x, y, 12.58, r+.32, 2.2, shingle("a9806d"), n, 0, cap=False)
    m.cap([(x+(r+.32)*cos(-2*pi*i/n), y+(r+.32)*sin(-2*pi*i/n)) for i in range(n)], 12.57, iron)
    for z, h in ((3.2, .3), (4.62, .3)):
        m.box(FACE+1.12, y, z, 2.1, 3.9, h, coping)
    m.box(FACE+1.05, y, 3.5, 1.9, 3.7, 1.12, red, top=False, bottom=False)
    for q in (-1.4, 0, 1.4):
        f.pane(y+q, 0, 1.15, 3, buff, .36)
        f.line(y+q, .3, .05, 2.5, .4)
    # Openings are tangent slabs on the round wall.
    def tangent(t, z, w, h, arch):
        cx, cy = x+(r+.05)*cos(t), y+(r+.05)*sin(t)
        d = (-sin(t)*w/2, cos(t)*w/2)
        g = m.wall((cx-d[0], cy-d[1]), (cx+d[0], cy+d[1]))
        if arch:
            g.arch(w/2, z, w, h, blank, .04, n=8)
        else:
            g.panel(w/2, z, w, h, blank, .04)
        if m.detail:
            for u in (.09, w-.09):
                g.panel(u, z+.08, .045, h-(w/2 if arch else .16), joint, .075)
            g.panel(w/2, z+h*.4, w-.18, .045, joint, .075)
    tangent(0, 5.05, 1.15, 3, True)
    for t in (-.42, .42):
        tangent(t, 9.35, .72, 1.4, False)
        tangent(t, 10.92, .72, .42, True)
    # Gable. The rake is a single pentagonal brick plate.
    a, b, c, e = -14.2, -6.9, -10.1, 10.25
    f.block(a, b, 4.8, e, red, o, .1)
    f.block(a, a+.95, -2, 4.8, red, o, .1)
    f.face([(a+.7, e), (b, e), (b, 11), (c+.75, 12.4), (c-.75, 12.4)], red, o)
    top = [(a+.7, e), (c-.75, 12.4), (c+.75, 12.4), (b, 11)]
    for (y0, z0), (y1, z1) in zip(top, top[1:]):
        m.beam(f.w.pt(s(y0), z0, .38), f.w.pt(s(y1), z1, .38), .17, iron, 4)
    f.block(a, a+.75, e, e+.25, iron, .55, .1)
    f.pane(c, 9.95, 2.0, .5, cream, o+.05)
    c = -10.15
    f.w.arch(s(c), 4.9, 4.9, 4.45, cream, o+.05, n=16 if m.detail else 8)
    f.band(c, 6.9, 2.45, 2.95, .35, .62, brick("93503f"), 16)
    f.block(c-2.95, c-2.45, 4.9, 6.9, red, .62, .35)
    f.block(c+2.45, c+2.95, 4.9, 6.9, red, .62, .35)
    for i in range(4):
        q = c+(i-1.5)*1.2
        f.blind(q, 4.95, .72, 2.75, o+.1, True)
        f.band(q, 7.34, .36, .6, .42, .62, red, 8)
    for i in range(5):
        q = c+(i-2)*1.2
        f.block(q-.18, q+.18, 4.9, 7.35, red, .6, .4)
    f.block(-13.2, -7.1, 4.65, 4.85, buff, .5, .2)
    for q in (-12.4, -10.9, -9.4, -7.9):
        f.line(q, .3, .05, 2.7, .34)
    for z in (.3, 3, 3.3):
        f.line(-10.15, z, 5.6, .05, .34)


def iron_fronts(f):
    """Two cast-iron fragments at the south end."""
    m, a, b = f.m, -19.8, -14.2
    f.block(SOUTH, b, -2, LOW-.15, cream, .3)
    for z in (13.65, 13.85, 14.1):
        f.line((a+b)/2, z, b-a-.2, .045, .34)
    # Black front: two tiers of three arches between slender colonnettes.
    f.block(a+.15, b-.1, 3.5, 13.25, iron, .55, .2)
    f.block(a+.05, b, 13.05, 13.4, black, .9, .2)
    f.block(a+.15, b-.1, 7.95, 8.4, black, .75, .3)
    f.block(a, b, 3.15, 3.5, coping, .8, .2)
    for z, h in ((4.05, 3.65), (8.55, 3.75)):
        for i in range(3):
            y = (a+b)/2+(i-1)*1.55
            f.w.arch(s(y), z, .95, h, "b9b4aa", .6, n=8 if m.detail else 4)
            f.pane(y-.2, z+.1, .4, h-.6, louver, .64)
            f.band(y, z+h-.475, .475, .67, .5, .75, black, 8)
        for i in range(4):
            y = (a+b)/2+(i-1.5)*1.55
            m.column(*f.w.xy(s(y), .72), z-.1, .13, h-.35, black, 8 if m.detail else 5)
    if m.detail:
        m.rail([f.w.pt(s(a+.2), 4.05, 1), f.w.pt(s(b-.2), 4.05, 1)], .05, black, 4)
    f.pane(-17.6, 0, 2.3, 3, "a69d90", .35)
    if m.detail:
        for k in range(1, 9):
            f.pane(-17.6, k*.33, 2.3, .06, "7d766c", .39)
    # Pale front: arched hoods in a black louver lattice, peaked parapet.
    a, b = SOUTH, -19.8
    c = (a+b)/2
    for z, t in ((LOW-.15, 15),):
        f.block(a, b, z, t, cream, .4, -.05, coping)
    f.face([(c-2.3, 15), (c+2.3, 15), (c, 16)], cream, .4)
    m.tri(f.w.pt(s(c+2.3), 15, -.05), f.w.pt(s(c-2.3), 15, -.05), f.w.pt(s(c), 16, -.05), cream)
    for q in (-1, 1):
        m.beam(f.w.pt(s(c+q*2.3), 15, .18), f.w.pt(s(c), 16, .18), .28, coping, 4)
    f.block(c-.3, c+.3, 15.8, 16.3, coping, .46, -.1)
    for q in (-.35, 0, .35):
        f.line(c+q, 13.4, .05, 1.9, .44)
    f.block(a+.5, b-.5, 3.7, 12.3, "d8d2c7", .5, .2)
    for row in range(3):
        z = 3.85+row*2.95
        f.louvers(c, z+1.15, 6.4, 1.1, .54, .3)
        for i in range(3):
            y = c+(i-1)*2.3
            f.w.arch(s(y), z, 1.15, 2.7, louver, .58, n=8 if m.detail else 4)
            f.pane(y+.25, z+.1, .42, 1.75, "c9c3b8", .62)
            f.hood(y, z, 1.15, 2.7, .15, .5, .92, black)
    f.block(a, b, 3.35, 3.6, buff, .5, .2)
    for q in (-26, -24.4, -22.8, -21.2):
        f.line(q, .3, .05, 2.5, .34)
    f.line(c, 2.8, 6.4, .05, .34)
    f.line(c, .3, 6.4, .05, .34)


def build(m):
    body(m)
    f = Front(m)
    north_pair(f)
    brick_arcade(f)
    turret_front(f)
    iron_fronts(f)
    # Coping on the low south screen, then the few service lamps.
    f.block(SOUTH, 4.2, LOW-.15, LOW, coping, .38, -.15)
    for y, z, out in ((21.7, 13.9, 1.3), (25.2, 13.9, 1.3), (13.05, 4.45, 1.3), (-.2, 4.75, .55)):
        f.block(y-.16, y+.16, z, z+.18, lit("ffd49a"), out+.2, out-.05)
    m.light(FACE+1.7, 23.4, 14.2, 6, "ffc98c")
    m.light(FACE+1.6, 13, 3.8, 5, "ffbf80")
    m.light(FACE+1.2, -.2, 4.3, 5, "ffbf80")
