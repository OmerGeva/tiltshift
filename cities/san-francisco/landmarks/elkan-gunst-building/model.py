"""Elkan Gunst Building, 301-323 Geary Street. Local metres. See source.json.

Local +X runs along Geary towards Powell, +Y across Geary. The two street
fronts and the quarter-round corner are unrolled into one distance S, from
the south end of Powell to the west end of Geary.
"""
from math import cos, pi, sin
from art import ashlar, glass, metal, warm, window

W, E, S, N = -15.5, 12.45, -15.3, 10.45      # street and party walls
R = 3.55                                    # rounded corner
CX, CY = E-R, N-R
POWELL, ARC, GEARY = CY-S, R*pi/2, CX-W
TURN, END = POWELL+ARC, POWELL+ARC+GEARY
BASE, ROOF, TOP = -3.5, 33.0, 33.45
CW, CE, CN = -10.6, -1.25, -3.3              # light court, open to the south

PLACE = dict(name="Elkan Gunst Building", at=[-122.4084552, 37.7871432], angle=9.1,
             group="building", view=[0, 0, 18, 18.55, 56, 222], detail=54,
             replace=[[(-15.3, -14.3), (11.2, -14.7), (14, -15.6), (14, 9), (12, 11.7),
                       (8, 12.6), (-16.2, 12.4), (-16.2, 9.7), (-15.3, 9.5)]])

STONE, PALE, BASEMENT = ashlar("cdb4a5"), "d2b7a8", ashlar("b19689")
TRIM, CORNICE, DARK = "d9c6b5", "8c776f", "7a6059"
PARTY, WHITE, STEEL = "c9c1b6", "dddbd4", metal("8d9294")
PANE, SHOP = glass("4f6a7c"), glass("39454d")

# (first, last, paired sashes). The remaining lengths are piers.
BAYS = [(1.1, 6.77, 2), (7.87, 13.53, 2), (14.63, 20.3, 2),
        (POWELL+.12, TURN-.12, 3),
        *[(TURN+a, TURN+b, n) for a, b, n in
          ((1.9, 7.3, 2), (8.4, 13.8, 2), (14.9, 20.3, 2), (21.4, 23.5, 1))]]
PIERS = [(a, b) for a, b in zip([0]+[b for _, b, _ in BAYS], [a for a, _, _ in BAYS]+[END])]
FLOORS = [(10.95, 13.05), (14.65, 16.75), (18.2, 20.3), (21.75, 23.85), (25.3, 27.45), (28.75, 30.75)]


class Front:
    def __init__(self, m):
        self.m = m
        self.steps = 6 if m.detail else 4

    def pt(self, s, z, out):
        if s <= POWELL:
            return (E+out, S+s, z)
        if s >= TURN:
            return (CX-(s-TURN), N+out, z)
        a = (s-POWELL)/R
        return (CX+(R+out)*cos(a), CY+(R+out)*sin(a), z)

    def cuts(self, a, b):
        turns = [POWELL+ARC*i/self.steps for i in range(self.steps+1)]
        return [a]+[s for s in turns if a+.03 < s < b-.03]+[b]

    def panel(self, a, b, z, top, tint, out=.05, lean=0):
        p = self.pt
        cuts = self.cuts(a, b)
        for i, j in zip(cuts, cuts[1:]):
            self.m.quad(p(i, z, out), p(j, z, out), p(j, top, out+lean), p(i, top, out+lean), tint)

    def block(self, a, b, z, top, out, tint, lean=0, cap=None, under=True, ends=True):
        """A moulding standing off the wall, optionally leaning outward."""
        p, m = self.pt, self.m
        self.panel(a, b, z, top, tint, out, lean)
        cuts = self.cuts(a, b)
        for i, j in zip(cuts, cuts[1:]):
            m.quad(p(i, top, out+lean), p(j, top, out+lean), p(j, top, 0), p(i, top, 0), cap or tint)
            if under:
                m.quad(p(i, z, 0), p(j, z, 0), p(j, z, out), p(i, z, out), tint)
        if ends:
            m.quad(p(a, z, 0), p(a, z, out), p(a, top, out+lean), p(a, top, 0), tint)
            m.quad(p(b, z, out), p(b, z, 0), p(b, top, 0), p(b, top, out+lean), tint)

    def arch(self, a, b, z, rise, top, tint, out):
        """Wall above a segmental opening, with a pale rim along its curve."""
        n = 8 if self.m.detail else 4
        p, m = self.pt, self.m
        at = [(a+(b-a)*i/n, z+rise*(1-(2*i/n-1)**2)) for i in range(n+1)]
        for (s, h), (t, k) in zip(at, at[1:]):
            m.quad(p(s, h, out), p(t, k, out), p(t, top, out), p(s, top, out), tint)
            if m.detail:
                m.quad(p(s, h, 0), p(t, k, 0), p(t, k, out), p(s, h, out), DARK)
                m.quad(p(s, h, out+.03), p(t, k, out+.03), p(t, k+.24, out+.03),
                       p(s, h+.24, out+.03), TRIM)


def occupied(floor, bay, pane):
    return (floor*37+bay*23+pane*41+floor*bay*11) % 19 < 4


def openings(f, floor, z, top, arched=False):
    m = f.m
    for k, (a, b, pairs) in enumerate(BAYS):
        a, b = a+.18, b-.18
        f.panel(a, b, z, top, PANE)
        wide, gap = (b-a)/pairs, .34 if pairs > 1 else 0
        for i in range(pairs):
            lo, hi = a+i*wide+(gap/2 if i else 0), a+(i+1)*wide-(gap/2 if i < pairs-1 else 0)
            mid = (lo+hi)/2
            for j, (p, q) in enumerate(((lo+.07, mid-.07), (mid+.07, hi-.07))):
                if occupied(floor, k, i*2+j):
                    f.panel(p, q, z+.1, top-.1, window("8b8c82"), .075)
            if not m.detail:
                continue
            f.panel(mid-.07, mid+.07, z, top, TRIM, .11)
            f.panel(lo, hi, z+(top-z)*.51, z+(top-z)*.51+.09, TRIM, .1)
            if i:
                f.block(lo-gap, lo, z, top, .2, TRIM, under=False)
        if m.detail:
            f.block(a-.1, b+.1, z-.2, z, .34, TRIM)
        if arched:
            f.arch(a-.18, b+.18, top-.55, .5, top+.45, PALE, .2)


def shell(m, f):
    corner = [f.pt(s, 0, 0)[:2] for s in f.cuts(POWELL, TURN)]
    # A U-shaped roof around the court. The open side meets the next building.
    roof = [(W, S), (CW, S), (CW, CN), (CE, CN), (CE, S), (E, S), *corner, (W, N)]
    m.cap(roof, ROOF, WHITE)
    f.panel(0, END, BASE, 10, BASEMENT, 0)
    f.panel(0, END, 10, TOP, STONE, 0)

    def wall(a, b, z, top, tint):
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)
    rim = 33.75
    wall((W, N), (W, S), BASE, rim, PARTY)
    wall((W, S), (CW, S), BASE, rim, PARTY)
    wall((CE, S), (E, S), BASE, rim, PARTY)
    wall((CW, S), (CW, CN), 7.2, rim, PALE)
    wall((CW, CN), (CE, CN), 7.2, rim, PALE)
    wall((CE, CN), (CE, S), 7.2, rim, PALE)
    # Inner face and coping of the low parapets.
    t = .3
    for x, y, w, d in (((W+t/2), (S+N)/2, t, N-S), ((W+CW)/2, S+t/2, CW-W-2*t, t),
                       ((CE+E)/2, S+t/2, E-CE-2*t, t), (CW-t/2, (S+CN+t)/2, t, CN+t-S),
                       ((CW+CE)/2, CN+t/2, CE-CW, t), (CE+t/2, (S+CN+t)/2, t, CN+t-S)):
        m.box(x, y, ROOF, w, d, rim-ROOF, PARTY, bottom=False)
    # Lower roofs at the foot of the court.
    m.box((CW+CE)/2, (S+CN)/2, 7, CE-CW, CN-S, .2, "9c948a", bottom=False)
    m.box((CW+CE)/2, -13.1, 7.2, CE-CW, 4.4, 3.4, "aaa196", bottom=False)
    m.box((CW+CE)/2, -14.85, 10.6, CE-CW, .9, 7, PARTY, bottom=False)
    east, west, back = m.wall((CE, CN), (CE, S)), m.wall((CW, S), (CW, CN)), m.wall((CW, CN), (CE, CN))
    for side, (w, n) in enumerate(((east, 5), (west, 4), (back, 4))):
        for floor, (z, top) in enumerate(FLOORS):
            for i in range(n):
                on = occupied(floor+side+3, side+2, i)
                if m.detail or on:
                    s = w.length*(i+.5)/n
                    w.panel(s, z, 1.15, top-z, window("8b8c82") if on else PANE)


def fronts(m, f):
    # Shopfronts, their deep blank sign band and the arched upper sales floor.
    for k, (a, b, pairs) in enumerate(BAYS):
        f.panel(a+.1, b-.1, BASE, 4.75, SHOP)
        if k in (0, 2, 3, 5, 6):
            width = (b-a-.6)/pairs
            for i in range(pairs):
                if (k+i) % 3:
                    f.panel(a+.4+i*width, a+.2+(i+1)*width, 1.6, 3.9, warm("a58d70"), .08)
        f.block(a, b, 4.75, 5.85, .22, PALE, under=m.detail, ends=False)
        f.panel(a+.18, b-.18, 5.95, 9.0, PANE)
        f.arch(a, b, 8.25, .65, 9.55, PALE, .2)
        if m.detail:
            f.panel(a+.1, b-.1, 3.95, 4.05, DARK, .1)
            for i in range(1, pairs*2 if pairs == 1 else pairs+1):
                s = a+(b-a)*i/(2 if pairs == 1 else pairs+1)
                f.block(s-.06, s+.06, 5.95, 8.75, .16, TRIM, under=False)
                f.panel(s-.05, s+.05, BASE, 4.75, DARK, .1)
    for floor, (z, top) in enumerate(FLOORS):
        openings(f, floor, z, top, floor == 4)
    # Raised spandrels. The curved corner has the fullest bands.
    for z, top in zip([16.85, 20.4, 23.95], [17.95, 21.5, 25.05]):
        for k, (a, b, _) in enumerate(BAYS):
            f.block(a, b, z+.12, top, .3 if k == 3 else .16, PALE, under=m.detail, ends=False)

    for a, b in PIERS:
        f.block(a, b, BASE, 9.55, .38, BASEMENT, under=False)
        f.block(a+.05, b-.05, 10.3, 28.0, .34, STONE, under=False)
        if m.detail:
            f.block(a-.06, b+.06, 8.35, 9.5, .5, PALE)
            f.block(a-.04, b+.04, 26.3, 27.5, .48, PALE)
    # Three horizontal courses divide base, shaft and attic.
    f.block(0, END, 9.55, 9.95, .5, STONE)
    f.block(0, END, 9.95, 10.3, .8, TRIM)
    f.block(0, END, 13.35, 14.15, .46, PALE)
    f.block(0, END, 14.15, 14.35, .7, TRIM)
    f.block(0, END, 27.98, 28.35, .5, TRIM)
    if m.detail:
        # Plain relief blocks stand in for the original running ornament.
        n = 72
        for i in range(n):
            s = (i+.5)*END/n
            f.panel(s-.22, s+.22, 13.5, 14.0, "aa8d80", .49)

    # Paired scroll brackets rise through the attic to a very deep cornice.
    f.block(0, END, 31.0, 31.5, .45, CORNICE)
    f.block(0, END, 31.5, 32.45, .7, DARK)
    f.block(0, END, 32.45, 33.0, 1.55, CORNICE, .1)
    f.block(0, END, 33.0, TOP, 1.75, CORNICE, .05, cap="a39a93")
    for a, b in PIERS:
        middle, half = (a+b)/2, min(.42, (b-a)*.4)
        f.block(middle-half, middle+half, 28.9, 32.45, .42, CORNICE, .85, under=m.detail)
        if m.detail:
            f.block(middle-half-.08, middle+half+.08, 31.75, 32.4, 1.4, DARK)
            f.block(middle-half-.05, middle+half+.05, 28.6, 29.2, .58, CORNICE)
    if m.detail:
        n = 58
        for i in range(n):
            s = (i+.5)*END/n
            f.block(s-.17, s+.17, 32.0, 32.44, 1.32, CORNICE)
    # The Geary cornice turns the corner over the lower neighbour.
    m.box(W-.45, N+.4, 32.45, .9, 2.7, TOP-32.45, CORNICE, top="a39a93")


def rooftop(m):
    # Stair and lift house on the west wall, with a lean-to.
    m.box(-13.75, .75, ROOF, 3.3, 8.3, 4.5, PARTY, top=WHITE, bottom=False)
    m.box(-11.45, -.5, ROOF, 1, 2, 2.6, PARTY, top=WHITE, bottom=False)
    # Plant to its south, and the packaged units beside the light court.
    m.box(-13.4, -9.8, ROOF, 2.3, 4.8, 2.7, metal("8a8780"), bottom=False)
    m.box(1.6, -13.2, ROOF, 5, 3.4, 1.0, PARTY, top=WHITE, bottom=False)
    m.box(5.0, -12.3, ROOF, 1.6, 5, 2.15, metal("8b8b86"), bottom=False)
    if m.detail:
        for y in (-11.1, -8.6):
            m.column(-13.4, y, ROOF+2.7, .82, .3, "565b5d", 12)
        for i in range(4):
            m.box(5, -14.1+i*1.2, ROOF+2.15, 1.1, .72, .12, "565b5d", bottom=False)
        m.box(-13.5, 4.96, ROOF, 1, .12, 2.1, DARK, bottom=False)
        m.box(-9.2, -1.6, ROOF, 1.8, .7, .8, STEEL, bottom=False)
        m.box(-8.3, -.4, ROOF, .7, .7, .6, STEEL, bottom=False)
        for y in (-3, 1.5):
            m.column(8.8, y, ROOF, .22, .8, STEEL, 8)

    # The surveyed diagonal billboard, left blank, on its braced steel frame.
    a, b = (5.42, 10.05), (12.2, 3.47)
    face = m.wall(b, a)
    lo, hi = 35.1, 44.85
    face.box(face.length/2, lo, face.length, .22, hi-lo, "b9b8b2")
    # Struts fall back to the southwest, away from Union Square.
    n = 5 if m.detail else 3
    for i in range(n):
        s = .35+(face.length-.7)*i/(n-1)
        r = .08 if m.detail else .11
        foot, mid = face.pt(s, ROOF, -5), face.pt(s, 38.5, -2.6)
        m.beam(foot, face.pt(s, hi-.4, -.16), r, STEEL, 4)
        m.beam(face.pt(s, ROOF, -.2), face.pt(s, lo+.2, -.2), r, STEEL, 4)
        if m.detail:
            m.beam(mid, face.pt(s, 38.5, -.16), .06, STEEL, 4)
            m.beam(mid, face.pt(s, ROOF, -.2), .06, STEEL, 4)
    if m.detail:
        for z, out in ((35.8, -3.85), (38.5, -2.6), (41.5, -1.45)):
            m.beam(face.pt(.35, z, out), face.pt(face.length-.35, z, out), .06, STEEL, 4)
        rim = metal("6f7476")
        for z in (lo, hi-.2):
            face.box(face.length/2, z, face.length+.1, .1, .2, rim, .13)
        for s in (.1, face.length-.1):
            face.box(s, lo+.2, .2, .1, hi-lo-.4, rim, .13)
        face.box(face.length/2, lo-.15, face.length, .8, .08, STEEL, .5)


def build(m):
    f = Front(m)
    shell(m, f)
    fronts(m, f)
    rooftop(m)
