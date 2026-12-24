"""Whiting House, a white brick wedge between New Hampshire Avenue and 20th Street."""
from math import pi, cos, sin
from art import brick, ashlar, shingle, metal, standing_seam, warm, glass, edges
from architecture import steps
from details import lamp, shrub, roundel

PLACE = dict(
    name='Guy F. Whiting House',
    at=[-77.0451048, 38.907535],
    angle=0,
    group='landmark',
    order=72,
    detail=62,
    replace=[[-.6, -.4, 7, 9]],
    view=[.4, 1.4, 6.2, 20.1, 54, 203],
)

BASE, EAVE, DECK, TOP = 1.3, 8.9, 12.3, 13.9
white = brick("e9e7df")
trim = "efece3"
hollow = "aaa69c"
relief = "d2cec3"
stone = ashlar("72605b")
slate = shingle("62666a")
membrane = standing_seam("e4e4de")
frame = "4a3d37"
dark = glass("39444b")
room = warm("4b463f")
LIT = {2, 9, 17, 24, 31}

# Straight New Hampshire Avenue frontage, walked from the northern prow.
A, B = (1.66, 11.97), (-7.99, -1.30)
WEST, REAR = (-7.60, -2.37), (.14, -8.10)
RECESS = 1.0


class House:
    def __init__(self, m):
        self.m, self.count = m, 0

    def window(self, w, s, z, width, height, arch=False, out=.05):
        """One sash. Occupied rooms are identical at both scales."""
        pane = room if self.count in LIT else dark
        self.count += 1
        if arch:
            n = 8 if self.m.detail else 4
            if self.m.detail:
                w.arch(s, z-.06, width+.2, height+.16, frame, out, n)
            w.arch(s, z, width, height, pane, out+.04, n)
        else:
            if self.m.detail:
                w.panel(s, z-.07, width+.18, height+.14, frame, out)
            w.panel(s, z, width, height, pane, out+.04)
        if self.m.detail:
            w.panel(s, z+height*.55, width, .09, frame, out+.075)
            w.panel(s, z-.2, width+.3, .13, trim, out+.075)

    def lattice(self, w, a, b, out=.05):
        """Open brick checkerwork below the attic storey."""
        c, width = (a+b)/2, b-a
        if not self.m.detail:
            w.panel(c, 7.1, width, .58, "cfccc3", out)
            return
        for z in (6.97, 7.72):
            w.panel(c, z, width, .1, trim, out+.05)
        n = max(2, round(width/.36))
        for row in range(3):
            for i in range(n):
                w.panel(a+width*(i+.5)/n, 7.12+row*.2, .17, .12, hollow, out)

    def cornice(self, w, a, b, z, out=0):
        w.box((a+b)/2, z-.2, b-a, .34, .24, trim, out+.12)
        if self.m.detail:
            w.panel((a+b)/2, z-.34, b-a, .09, hollow, out+.045)

    def broad_arch(self, w, a, b, spring, crown, top):
        """Shallow arch carrying the eave over a recessed wall."""
        n = 12 if self.m.detail else 6
        def curve(i):
            t = pi*i/n
            return (a+b)/2-(b-a)/2*cos(t), spring+(crown-spring)*sin(t)
        for i in range(n):
            (s, z), (u, v) = curve(i), curve(i+1)
            self.m.quad(w.pt(s, z), w.pt(u, v), w.pt(u, top), w.pt(s, top), white)
            self.m.quad(w.pt(s, z, -RECESS), w.pt(u, v, -RECESS),
                        w.pt(u, v), w.pt(s, z), trim)


def chimney(m, x, y, z, top, w, d, angle=0):
    m.box(x, y, z, w, d, top-z-.3, white, angle, bottom=False)
    m.box(x, y, top-.3, w+.2, d+.2, .3, trim, angle)
    if m.detail:
        m.box(x, y, top-.75, w+.11, d+.11, .13, trim, angle)
        m.box(x, y, top-.005, w*.55, d*.55, .005, "45413f", angle, bottom=False)


def build(m):
    h = House(m)
    nw = m.wall(A, B)
    at = nw.xy
    turn = float(nw.angle)

    # Occupied walls, with deep shadows beneath the wide arches.
    ring = [REAR, (4.95, -8.43), (4.95, 3.84), (4.76, 4.05), (4.76, 8.45), (5.75, 9.4),
            (5.73, 10.6), (4.65, 12.1), (3.28, 12.55), A,
            at(3.1), at(3.85, -RECESS), at(6.9, -RECESS), at(6.9), at(10.7),
            at(10.7, -RECESS), at(12.1, -RECESS), at(12.95), B, WEST]
    m.prism(ring, -1.5, BASE, stone, cap=False)
    m.prism(ring, BASE, 8.3, white, cap=False)
    eaves = [REAR, (4.95, -8.43), (4.95, -.6), (5.75, -.6), (5.75, 9.4), at(3.1), B, WEST]
    m.prism(eaves, 8.3, EAVE, white, cap=False)
    m.cap(eaves[::-1], 8.3, trim)

    # Slate slopes rise to a triangular deck and end in the white north gable.
    g, k = (5.75, 9.4), at(3.1)
    d = [(-4.55, -2.1), (.3, -5.75), (2.95, -5.75), (2.95, 9.4), (2.75, 9.4)]
    def face(*pts, tint=slate):
        for i in range(1, len(pts)-1):
            m.tri(pts[0], pts[i], pts[i+1], tint)
    lo = lambda p: (*p, EAVE)
    hi = lambda p: (*p, DECK)
    face(lo(k), lo(B), hi(d[0]), hi(d[4]))
    face(lo(B), lo(WEST), hi(d[0]))
    face(lo(WEST), lo(REAR), hi(d[1]), hi(d[0]))
    face(lo(REAR), lo((4.95, -8.43)), hi(d[2]), hi(d[1]))
    face(lo((4.95, -8.43)), lo((4.95, -.6)), hi((2.95, -.6)), hi(d[2]))
    face(lo((5.75, -.6)), lo(g), hi(d[3]), hi((2.95, -.6)))
    face(lo(g), lo(k), hi(d[4]), hi(d[3]), tint=white)
    m.cap(d, DECK, membrane)
    for a, b in edges(d[:4]):
        w = m.wall(a, b)
        w.box(w.length/2, DECK-.12, w.length+.1, .22, .24, trim)
    north = m.wall(g, k)
    m.beam((*g, EAVE), (*d[3], DECK), .17, trim, 4)
    m.beam((*k, EAVE), (*d[4], DECK), .17, trim, 4)
    c = north.length/2
    h.window(north, c-.05, 9.1, 2.0, 1.35, True)
    if m.detail:
        roundel(north, c-.05, 11.25, .3, hollow, trim, .05, .07, 10)

    # Polygonal northern prow, its terrace and low pierced parapet.
    prow = [g, (5.73, 10.6), (4.65, 12.1), (3.28, 12.55), A, k]
    m.cap(prow, 8.94, "c7c0b2")
    for i, (a, b) in enumerate(list(edges(prow))[:-1]):
        w = m.wall(a, b)
        c, n = w.length/2, w.length
        w.box(c, 8.3, n+.08, .2, 1.18, white, -.1)
        w.box(c, 9.42, n+.16, .34, .16, trim, -.04)
        h.lattice(w, .04, n-.04)
        if m.detail:
            for q in ([.3, .7] if n > 1.35 else [.5]):
                w.panel(n*q, 8.82, .5, .24, hollow, .04)
        if i in (1, 3, 4):
            x = .72 if i == 4 else c
            for z, height in [(1.55, 2.85), (4.95, 1.8)]:
                h.window(w, x, z, 1.05, height)

    # New Hampshire Avenue recesses and west bay.
    h.broad_arch(nw, 3.1, 6.9, 6.25, 8.2, 8.3)
    h.broad_arch(nw, 10.7, 12.95, 6.45, 8.2, 8.3)
    h.cornice(nw, 3.1, 6.7, EAVE)
    h.cornice(nw, 10.9, nw.length, EAVE)
    back = m.wall(at(3.85, -RECESS), at(6.9, -RECESS))
    h.lattice(back, 0, back.length)
    for z, height in [(1.55, 2.55), (4.95, 1.8)]:
        h.window(back, 1.15, z, .95, height)
    if m.detail:
        back.arch(1.15, 4.18, 1.0, .51, relief, .05, 8)
    small = m.wall(at(10.7, -RECESS), at(12.1, -RECESS))
    h.lattice(small, 0, small.length)
    roundel(small, .65, 5.75, .36, dark, frame, .05, .07, 10 if m.detail else 6)
    side = m.wall(at(12.1, -RECESS), at(12.95))
    for z, height in [(1.55, 2.6), (4.95, 1.8)]:
        h.window(side, side.length/2, z, .5, height)
    h.lattice(side, 0, side.length)
    h.lattice(nw, 12.95, nw.length)
    for z, width, height in [(1.55, 1.35, 2.4), (4.95, 1.35, 1.9), (7.92, 1.35, .5)]:
        h.window(nw, 14.7, z, width, height)
    if m.detail:
        nw.arch(14.7, 4.03, 1.3, .66, relief, .05, 8)
    end = m.wall(B, WEST)
    h.lattice(end, 0, end.length)
    for z, height in [(1.55, 2.6), (4.95, 1.8), (7.92, .5)]:
        h.window(end, end.length/2, z, .5, height)

    # Entrance pavilion. The gable's ridge runs back into the mansard.
    mid, half, front = 8.8, 1.95, .3
    p = [at(mid-half, front), at(mid+half, front), at(mid+half, -1.05), at(mid-half, -1.05)]
    m.prism(p, -1.5, BASE, stone, cap=False)
    m.prism(p, BASE, EAVE, white, cap=False)
    peak, ridge = nw.pt(mid, 12.2, front), nw.pt(mid, 12.2, -2.5)
    left, right = nw.pt(mid-half, EAVE, front), nw.pt(mid+half, EAVE, front)
    m.tri(left, right, peak, white)
    m.quad(nw.pt(mid-half, EAVE, -2.5), left, peak, ridge, slate)
    m.quad(right, nw.pt(mid+half, EAVE, -2.5), ridge, peak, slate)
    m.beam(left, peak, .15, trim, 4)
    m.beam(right, peak, .15, trim, 4)
    h.lattice(nw, mid-half, mid+half, front+.04)
    h.window(nw, mid, 8.35, 1.6, .98, True, front+.05)
    h.window(nw, mid, 4.95, 1.5, 1.8, False, front+.05)
    if m.detail:
        roundel(nw, mid, 11.0, .24, hollow, trim, front+.05, .07, 10)
    nw.box(mid, -1.5, 2.6, 1.05, BASE+1.5, stone, front+.5)
    nw.panel(mid, BASE, 1.3, 2.25, "51382e", front+.05)
    for j in (-1, 1):
        m.column(*at(mid+j*.98, front+.75), BASE, .15, 2.4, trim, 8 if m.detail else 5)
        nw.box(mid+j*.98, 3.7, .5, 1.0, .25, trim, front+.5)
    n = 10 if m.detail else 5
    for i in range(n):
        t, u = pi*i/n, pi*(i+1)/n
        q = [(mid-1.24*cos(v), 3.93+.62*sin(v)) for v in (t, u)]
        (s, z), (r, y) = q
        m.quad(nw.pt(s, z, front+1.0), nw.pt(r, y, front+1.0),
               nw.pt(r, y, front), nw.pt(s, z, front), trim)
        m.tri(nw.pt(s, 3.93, front+.96), nw.pt(r, 3.93, front+.96), nw.pt(r, y, front+.96), trim)
        m.tri(nw.pt(s, 3.93, front+.96), nw.pt(r, y, front+.96), nw.pt(s, z, front+.96), trim)
    steps(nw, mid, BASE, 2.3, 1.75, BASE-.12, stone, count=6, out=front+1.02, base=-1.2)
    for j in (-1, 1):
        # Plain national colours only, without the central emblem.
        a = nw.pt(mid+j*1.45, 3.65, front)
        b = nw.pt(mid+j*1.45, 5.0, front+1.75)
        m.beam(a, b, .045, metal("d2cec2"), 5 if m.detail else 3)
        if j < 0:
            f = lambda t, z: nw.pt(mid-1.45, 3.65+1.35*t-z, front+1.75*t)
            for i, color in enumerate(("bd303a", "f1eee5", "292a2d")):
                q = [f(.5, i*.27), f(.98, i*.27), f(.98, i*.27+.27), f(.5, i*.27+.27)]
                m.quad(*q, color)
                m.quad(*q[::-1], color)
        if m.detail:
            lamp(m, *at(mid+j*1.5, front+2.55), 0, 2.2)
        for s in (2.35, 3.55):
            shrub(m, *at(mid+j*s, 1.35), 0, .72, "48693f", 8 if m.detail else 5)

    # Twentieth Street: recessed arch, chimney and polygonal stair bay.
    east = m.wall((5.75, 3.84), (5.75, 9.4))
    h.broad_arch(east, .1, east.length, 6.1, 8.15, 8.3)
    h.cornice(east, 0, east.length, EAVE)
    inner = m.wall((4.76, 4.05), (4.76, 8.45))
    h.lattice(inner, 0, inner.length)
    h.window(inner, 2.45, 1.55, 1.15, 2.65)
    h.window(inner, 2.45, 5.55, 1.15, .7, True)
    if m.detail:
        inner.arch(2.45, 4.28, 1.15, .58, relief, .05, 8)
    dormer = m.wall((5.35, 6.1), (5.35, 7.6))
    dormer.box(.75, EAVE+.1, 1.35, 1.5, 1.5, trim, -.75, top=slate)
    h.window(dormer, .75, EAVE+.35, .85, 1.1)
    apex, inside = dormer.pt(.75, 11.45, .15), dormer.pt(.75, 11.45, -1.7)
    l, r = dormer.pt(-.15, 10.45, .15), dormer.pt(1.65, 10.45, .15)
    m.tri(l, r, apex, trim)
    m.quad(dormer.pt(-.15, 10.45, -1.7), l, apex, inside, slate)
    m.quad(r, dormer.pt(1.65, 10.45, -1.7), inside, apex, slate)
    chimney(m, 4.55, 4.75, 8.8, TOP, .85, .95)

    tower = [(3.2, -.62), (5.81, -.66), (6.5, .01), (6.55, 3.18), (5.91, 3.84), (3.2, 3.88)]
    m.prism(tower, -1.5, BASE, stone, cap=False)
    m.prism(tower, BASE, 9.75, white, cap=False)
    m.prism(tower, 9.75, 13.62, slate, cap=False, roof=[(4.25, 1.6)]*6)
    m.column(4.25, 1.6, 13.38, .24, TOP-13.38, trim, 6, .02)
    for i, w in enumerate(m.walls(tower)):
        if i > 3 or i == 0 and not m.detail:
            continue
        a = 1.8 if i == 0 else 0
        h.cornice(w, a, w.length, 9.75)
        if m.detail:
            w.panel((a+w.length)/2, 7.55, w.length-a, .13, trim, .06)
    w = m.wall(tower[2], tower[3])
    c = w.length/2
    h.window(w, c, 1.55, 1.55, 1.35)
    h.window(w, c, 3.95, 1.55, 2.45)
    h.window(w, c, 7.0, 1.45, 2.3, True)

    south = m.wall((4.95, -8.43), (4.95, -.66))
    h.lattice(south, 0, south.length)
    h.cornice(south, 0, south.length, EAVE)
    for s in (1.35, 2.75, 4.15):
        h.window(south, s, 1.55, .78, 2.7, True)
    for s in (1.35, 3.45, 6.65):
        h.window(south, s, 4.95, .92, 1.75)
    for s in (1.4, 2.4, 3.75, 4.75, 6.65):
        h.window(south, s, 7.95, .75, .5)

    # Lower southwest wing, with slate toward the avenue and a pale roof.
    wing = [WEST, (-8.99, -4.28), (-6.43, -6.15), (-7.10, -7.06), (-1.80, -10.92), REAR]
    m.prism(wing, -1.5, BASE, stone, cap=False)
    m.prism(wing, BASE, EAVE, white, cap=False)
    upper = [(-5.95, -3.45), (-7.15, -5.1), (-6.0, -5.95), (-6.72, -6.93), (-1.80, -10.92), REAR]
    face(lo(wing[0]), lo(wing[1]), (*upper[1], 10.7), (*upper[0], 10.7))
    for i in range(1, 5):
        face(lo(wing[i]), lo(wing[i+1]), (*upper[i+1], 10.7), (*upper[i], 10.7), tint=white)
    m.cap(upper, 10.7, membrane)
    short = m.wall(wing[0], wing[1])
    h.lattice(short, 0, short.length)
    h.cornice(short, 0, short.length, EAVE)
    h.window(short, short.length/2, 7.92, 1.1, .5)
    rear = m.wall(wing[3], wing[4])
    rear.box(rear.length/2, 10.62, rear.length+.1, .24, .3, trim, -.1)
    for s in (1.25, 3.3, 5.3):
        for z, height in [(1.6, 2.2), (4.95, 1.75), (7.75, 1.15)]:
            h.window(rear, s, z, .9, height)
    if m.detail:
        # Fire escape: rails and landings, simplified from the rear frontage.
        for z in (4.65, 7.45):
            rear.box(2.3, z, 3.2, .95, .1, metal("d6d5cf"), .5)
            m.rail([rear.pt(.7, z+.95), rear.pt(.7, z+.95, .97),
                    rear.pt(3.9, z+.95, .97), rear.pt(3.9, z+.95)], .03, metal("d6d5cf"), 4)
        for q in (.35, .92):
            m.beam(rear.pt(3.9, 7.5, q), rear.pt(.8, 4.7, q), .04, metal("d6d5cf"), 4)
    # Slate cross-dormer between the rear roof and the main slope.
    x, y = -3.55, -5.55
    ux, uy = cos(turn), sin(turn)
    def cross(a, b, z):
        return (x+a*ux+b*uy, y+a*uy-b*ux, z)
    q = [cross(1.35, .75, 10.7), cross(1.35, -.75, 10.7), cross(-1.7, -.75, 10.7), cross(-1.7, .75, 10.7)]
    tip, tail = cross(1.35, 0, 11.75), cross(-1.7, 0, 11.75)
    m.tri(q[1], q[0], tip, white)
    m.tri(q[0], q[1], tip, white)
    m.quad(q[0], q[3], tail, tip, slate)
    m.quad(q[2], q[1], tip, tail, slate)
    chimney(m, *at(6.35, -1.45), 9.2, 13.7, .85, 1.0, turn)
    chimney(m, -7.05, -5.0, 8.6, 13.25, .8, 1.0, turn)
    chimney(m, -4.75, -8.45, 10.4, 12.15, .6, .8, turn)

    # Low rounded service bay at the rear, following the survey outline.
    bump = [(.14, -8.25), (.87, -9.09), (1.54, -9.5), (2.21, -9.62), (2.88, -9.47),
            (3.41, -9.17), (4.04, -8.43)]
    m.prism(bump, -1.5, 6.3, white, "d8d5cb")
    # Modest deck equipment keeps the same silhouette in the overview.
    m.box(.35, -2.7, DECK, .95, .7, .38, metal("d8d8d2"), turn)
    for x, y in [(1.95, 6.7), (-1.6, -2.9), (1.9, -3.1), (1.7, -4.9)]:
        m.column(x, y, DECK, .13, .5, metal("a7aaa7"), 7 if m.detail else 4)
