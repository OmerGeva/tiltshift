"""Samuel Appleton Building, 1 Liberty Square. A limestone office block that rounds the square.

The survey gives the cornice outline, roof levels and rooftop volumes. Two straight
streets meet a true arc, so the plan is three lines and one circle. Every wall is drawn
from a distance u along the frontage and an offset d outward from the wall line.
"""
from bisect import bisect
from math import atan2, ceil, cos, hypot, sin, tau
from zlib import crc32
from art import ashlar, brass, glass, lit, metal, rectangle, warm, window

PLACE = dict(name="Samuel Appleton Building", at=[-71.0549208, 42.3576507], angle=0,
             group="building", view=[-3, 2, 25, 18.8, 48, 122], detail=46,
             replace=[[(27.6, 1.1), (-5.6, 19), (-12, 19.8), (-18.5, 17), (-22.6, 10),
                       (-22.3, 3), (-20.2, -.6), (2.5, -24.5)]])

STONE = ashlar("ddd2bf")
TRIM = "e8dfcd"
PANEL = "d3c7b3"
SHADE = "b9ad9a"
GRANITE = ashlar("c3b5a3")
IRON = metal("50565a")
BAR = metal("3e4549")
GLASS = glass("45596a")
COPPER = metal("7fae9f")
PATINA = "a9b9aa"
ROOF = "d6d6cf"
DECK = "dfded7"
PLANT = "d2d3cd"
GOLD = brass("c79a4e")
BRONZE = metal("76603f")

# Survey outline as outward normals and distances. The walls stand .72 m inside it.
SETBACK = .72
NORTH, SOUTH, MILK = ((.47595, .87947), 15.084), ((-.72656, -.6871), 16.028), ((.70299, -.7112), 20.213)
CENTRE, RADIUS = (-10.365, 7.353), 13.55
A0 = atan2(NORTH[0][1], NORTH[0][0])
A1 = atan2(SOUTH[0][1], SOUTH[0][0]) % tau


def meet(p, q, d):
    (a, b), c = p
    (e, f), g = q
    c, g = c+d-SETBACK, g+d-SETBACK
    k = a*f-b*e
    return (c*f-b*g)/k, (a*g-c*e)/k


def on_arc(a, d):
    r = RADIUS-SETBACK+d
    return CENTRE[0]+r*cos(a), CENTRE[1]+r*sin(a)


def ring(d, n=21):
    """The whole plan, counterclockwise from the Batterymarch and Milk corner."""
    return ([meet(NORTH, MILK, d)] + [on_arc(A0+(A1-A0)*i/n, d) for i in range(n+1)] +
            [meet(SOUTH, MILK, d)])


class Front:
    """A frontage measured along the wall line, straight or curved."""
    def __init__(self, m, legs, bays, margin=.9):
        self.m, self.legs = m, legs
        self.at = [0]
        for leg in legs:
            self.at.append(self.at[-1]+leg[0])
        self.length = self.at[-1]
        self.pitch = (self.length-2*margin)/bays
        self.mid = [margin+self.pitch*(i+.5) for i in range(bays)]

    def pt(self, u, z, d=0):
        i = max(0, min(len(self.legs)-1, bisect(self.at, u)-1))
        length, p, q = self.legs[i]
        t = (u-self.at[i])/length
        if q is None:
            return (*on_arc(p+(A1-A0)*t, d), z)
        dx, dy = (q[0]-p[0])/length, (q[1]-p[1])/length
        return (p[0]+dx*t*length+dy*d, p[1]+dy*t*length-dx*d, z)

    def cuts(self, a, b):
        """Split a run where it turns the corner and along the curve."""
        out = [a]
        for i, (_, _, q) in enumerate(self.legs):
            lo, hi = max(a, self.at[i]), min(b, self.at[i+1])
            if hi-lo > .01:
                n = 1 if q else ceil((hi-lo)/2.1)
                out += [lo+(hi-lo)*(j+1)/n for j in range(n)]
        return out

    def panel(self, a, b, z, top, tint, d=0):
        self.m.quad(self.pt(a, z, d), self.pt(b, z, d), self.pt(b, top, d), self.pt(a, top, d), tint)

    def sheet(self, a, b, z, top, tint, d=0):
        c = self.cuts(a, b)
        for p, q in zip(c, c[1:]):
            self.panel(p, q, z, top, tint, d)

    def slab(self, a, b, z, top, tint, d, back=0):
        """A raised course that follows the wall, without a hidden back."""
        c = self.cuts(a, b)
        for p, q in zip(c, c[1:]):
            self.panel(p, q, z, top, tint, d)
            self.m.quad(self.pt(p, top, d), self.pt(q, top, d), self.pt(q, top, back), self.pt(p, top, back), tint)
            self.m.quad(self.pt(p, z, back), self.pt(q, z, back), self.pt(q, z, d), self.pt(p, z, d), tint)
        self.m.quad(self.pt(a, z, back), self.pt(a, z, d), self.pt(a, top, d), self.pt(a, top, back), tint)
        self.m.quad(self.pt(b, z, d), self.pt(b, z, back), self.pt(b, top, back), self.pt(b, top, d), tint)

    def reveal(self, a, b, z, top, d):
        """Four stone returns around a recessed window."""
        p, m = self.pt, self.m
        m.quad(p(a, z), p(a, z, d), p(a, top, d), p(a, top), SHADE)
        m.quad(p(b, z, d), p(b, z), p(b, top), p(b, top, d), SHADE)
        m.quad(p(a, z), p(b, z), p(b, z, d), p(a, z, d), TRIM)
        m.quad(p(a, top, d), p(b, top, d), p(b, top), p(a, top), SHADE)

    def masonry(self, z, top, holes, depth=-.36):
        """Stone from z to top with real openings, given as (a, b, [(z, top)...])."""
        u = 0
        for a, b, gaps in holes:
            self.sheet(u, a, z, top, STONE)
            low = z
            for lo, hi in gaps:
                if lo-low > .01:
                    self.panel(a, b, low, lo, STONE)
                self.reveal(a, b, lo, hi, depth)
                low = hi
            self.panel(a, b, low, top, STONE)
            u = b
        self.sheet(u, self.length, z, top, STONE)


def occupied(side, bay, floor):
    """A few late rooms, scattered by street, bay and storey. Shared by both levels."""
    n = crc32(f"{side}/{bay}/{floor}".encode()) % 100
    return n < (20 if floor < 3 else 14)


def pane(side, bay, floor):
    if occupied(side, bay, floor):
        return (warm if (bay+floor) % 3 else window)("586873")
    return GLASS


FIVE, NINE, THIRTEEN = (17.05, 18.95), (30.95, 32.55), (44.05, 45.6)
# Paired storeys share an opening. Each entry is floor, bottom, top.
LOWER = ((3, 10.1, 12.2), (4, 13.2, 15.3))
STREET = ((1, 1, 4.9), (2, 5.9, 8.7))
MIDDLE = ((6, 20.5, 22.8), (7, 23.8, 26.1))
UPPER = ((10, 34.15, 36.3), (11, 37.25, 39.4))
SINGLES = ((8, 27.35, 29.25), (12, 40.7, 42.4))
BELTS = ((16.1, 16.85, .2), (19.25, 19.9, .2), (29.85, 30.5, .18), (33, 33.6, .18), (43.35, 43.75, .13))


def opening(w, side, bay, a, b, floors):
    """One recessed opening, one or two storeys tall. Dark frame, three lights."""
    m = w.m
    if not m.detail:
        w.panel(a, b, floors[0][1], floors[-1][2], GLASS, .06)
        for floor, z, top in floors:
            if occupied(side, bay, floor):
                w.panel(a, b, z, top, pane(side, bay, floor), .14)
        return
    # Panes meet behind the spandrel, so no gap opens from above.
    split = (floors[0][2]+floors[-1][1])/2
    for k, (floor, z, top) in enumerate(floors):
        w.panel(a, b, split if k else z, top if k or len(floors) == 1 else split, pane(side, bay, floor), -.36)
    for (_, _, z), (_, top, _) in zip(floors, floors[1:]):
        w.panel(a, b, z, top, IRON, -.24)
        c = (a+b)/2
        w.panel(c-.27, c+.27, z+.24, top-.24, metal("6b7274"), -.2)
    for t in (.24, .76):
        c = a+(b-a)*t
        w.panel(c-.08, c+.08, floors[0][1], floors[-1][2], BAR, -.18)


def small_row(w, side, z, top, floor, base, head):
    """The attic-like storeys between belts, two small windows to a bay."""
    m = w.m
    spots = [(i, j, c+j*w.pitch/4) for i, c in enumerate(w.mid) for j in (-1, 1)]
    if m.detail:
        w.masonry(base, head, [(u-.63, u+.63, [(z, top)]) for _, _, u in spots], -.3)
        for (_, _, u), (_, _, v) in zip(spots, spots[1:]):
            c = (u+v)/2
            w.panel(c-.4, c+.4, z+.1, top-.1, PANEL, .04)
    for i, j, u in spots:
        busy = occupied(side, i*2+(j > 0)+5, floor)
        tint = pane(side, i*2+(j > 0)+5, floor)
        w.panel(u-.63, u+.63, z, top, tint, -.3 if m.detail else .14 if busy else .06)


def walls(m):
    corner, south = meet(NORTH, MILK, 0), meet(SOUTH, MILK, 0)
    t1, t2 = on_arc(A0, 0), on_arc(A1, 0)
    arc = (RADIUS-SETBACK)*(A1-A0)
    square = Front(m, [(hypot(t1[0]-corner[0], t1[1]-corner[1]), corner, t1), (arc, A0, None),
                       (hypot(south[0]-t2[0], south[1]-t2[1]), t2, south)], 20)
    milk = Front(m, [(hypot(corner[0]-south[0], corner[1]-south[1]), south, corner)], 7)
    if not m.detail:
        m.prism(ring(0, 14), -1.5, 46.3, STONE, cap=False)
    for side, w in enumerate((square, milk)):
        door = 3 if side else 10
        half = 1.46
        base = []
        for i, u in enumerate(w.mid):
            front = side == 0 and 7 <= i <= 13
            if i == door:
                low, high = ((.1, 4.7), (6, 8.3)) if side else ((.1, 6.3), None)
                gaps = [low]+([high] if high else [])+[(11.3 if not side else 10.1, 15.3)]
            else:
                gaps = [(1.2, 6.7) if front else (1, 8.7), (10.1, 15.3)]
            base.append((u-half, u+half, gaps))
        if m.detail:
            w.masonry(0, 16.1, base)
            for z, top, pair, single in ((19.9, 29.85, MIDDLE, SINGLES[0]), (33.6, 43.35, UPPER, SINGLES[1])):
                w.masonry(z, top, [(u-1.3, u+1.3, [(pair[0][1], pair[1][2]), single[1:]]) for u in w.mid])
        for i, u in enumerate(w.mid):
            a, b = u-half, u+half
            if i == door:
                (milk_door if side else main_door)(m, w, u, half)
                opening(w, side, i, a, b, LOWER if side else ((3, 11.3, 12.2), LOWER[1]))
                if side:
                    opening(w, side, i, a, b, ((2, 6, 8.3),))
            else:
                if side == 0 and 7 <= i <= 13:
                    banking(m, w, i, u, a, b)
                else:
                    opening(w, side, i, a, b, STREET)
                opening(w, side, i, a, b, LOWER)
            for pair in (MIDDLE, UPPER):
                opening(w, side, i, u-1.3, u+1.3, pair)
            for single in SINGLES:
                opening(w, side, i, u-1.3, u+1.3, (single,))
            if m.detail:
                for z, r in ((9.86, half), (20.28, 1.3), (27.12, 1.3), (33.95, 1.3), (40.48, 1.3)):
                    if z > 10 or i != door:
                        w.slab(u-r-.14, u+r+.14, z, z+.22, TRIM, .13)
        small_row(w, side, *FIVE, 5, 16.1, 19.9)
        small_row(w, side, *NINE, 9, 29.85, 33.6)
        small_row(w, side, *THIRTEEN, 13, 43.35, 46.3)
        # A granite foot, broken only by the two doorways.
        u = w.mid[door]
        for a, b in ((0, u-half), (u+half, w.length)):
            w.slab(a, b, -1.5, .85, GRANITE, .16)
    return square, milk


def banking(m, w, i, u, a, b):
    """The tall grilled windows of the ground floor on Liberty Square."""
    w.panel(a, b, 1.2, 6.7, warm("6c6a62") if i in (8, 11, 12) else GLASS, -.36 if m.detail else .1)
    if not m.detail:
        return
    w.panel(a, b, 5.95, 6.7, IRON, -.25)
    for j in range(5):
        c = a+(b-a)*(j+.5)/5
        w.panel(c-.045, c+.045, 1.2, 5.95, BAR, -.2)
    for z in (1.2, 3.4):
        w.panel(a, b, z, z+.16, BAR, -.18)
    w.panel(a, b, 7.35, 8.35, SHADE, .03)
    w.panel(a+.42, b-.42, 7.55, 8.15, TRIM, .07)
    w.slab(a-.1, b+.1, 8.42, 8.62, TRIM, .15)


def lantern(m, w, u, z):
    if m.detail:
        m.beam(w.pt(u, z-.8, .1), w.pt(u, z, .5), .06, COPPER, 4)
        x, y, _ = w.pt(u, 0, .52)
        m.column(x, y, z, .17, .62, lit("ffd494"), 6, .24)
        m.column(x, y, z+.62, .3, .3, COPPER, 6, 0)
    m.light(*w.pt(u, z+.3, .8), 5.5, "ffbf7a")


def main_door(m, w, u, half):
    """The curved front door on the square, with a carved stone frame and blank cartouche."""
    d = -.36 if m.detail else .08
    w.panel(u-half, u+half, .1, 6.3, BRONZE, d)
    w.slab(u-2.75, u+2.75, 9.15, 9.6, TRIM, .5)
    if m.detail:
        w.panel(u-half, u+half, 4.75, 6.3, IRON, d+.05)
        w.panel(u-.95, u+.95, .1, 2.95, GOLD, d+.08)
        w.panel(u-.95, u+.95, 3.45, 4.2, warm("8a7754"), d+.08)
        for s in (-1, 1):
            w.panel(u+s*.45-.33, u+s*.45+.33, .45, 2.75, warm("77694d"), d+.12)
            w.slab(u+s*2.3-.4, u+s*2.3+.4, .85, 9.15, STONE, .14)
        w.slab(u-2.7, u+2.7, 6.75, 9.15, STONE, .24)
        for c, r in ((-2.15, .3), (-1.05, .4), (0, .4), (1.05, .4), (2.15, .3)):
            w.panel(u+c-r, u+c+r, 7.45, 8.45, PANEL, .29)
        w.slab(u-.75, u+.75, 9.6, 10.15, TRIM, .29)
        # Shell-topped oval between two scrolls. The figure carving is left blank.
        oval = [(cos(tau*j/12), sin(tau*j/12)) for j in range(12)]
        for rx, rz, out, tint in ((.95, 1.32, .3, TRIM), (.64, 1, .36, PANEL)):
            for (p, q), (r, s) in zip(oval, oval[1:]+oval[:1]):
                m.tri(w.pt(u, 10.9, out), w.pt(u+rx*p, 10.9+rz*q, out), w.pt(u+rx*r, 10.9+rz*s, out), tint)
        for s in (-1, 1):
            tri = [w.pt(u+s*.7, 9.6, .3), w.pt(u+s*2.5, 9.6, .3), w.pt(u+s*.75, 10.9, .3)]
            m.tri(*(tri if s > 0 else tri[::-1]), TRIM)
            w.slab(u+s*1.72-.17, u+s*1.72+.17, 13, 15.7, TRIM, .16)
            foot, tip = w.pt(u+s*2.6, 12.7, .15), w.pt(u+s*2.75, 17.3, 3.1)
            m.beam(foot, tip, .07, BAR, 5, .045)
            m.beam(w.pt(u+s*2.6, 12.2, .12), w.pt(u+s*2.6, 13.3, .12), .15, COPPER, 5)
        w.slab(u-1.89, u+1.89, 15.55, 15.85, TRIM, .18)
    for s in (-1, 1):
        lantern(m, w, u+s*2.25, 3.9)
    m.light(*w.pt(u, 3.4, 1), 7, "ffc37d")


def milk_door(m, w, u, half):
    d = -.36 if m.detail else .08
    w.panel(u-half, u+half, .1, 4.7, BRONZE, d)
    if m.detail:
        w.panel(u-.9, u+.9, .1, 3, GOLD, d+.06)
        for s in (-1, 1):
            w.panel(u+s*.43-.31, u+s*.43+.31, .4, 2.8, warm("77694d"), d+.1)
            w.slab(u+s*1.75-.2, u+s*1.75+.2, .85, 9.1, STONE, .15)
        w.panel(u-1.3, u+1.3, 4.95, 5.75, PANEL, .04)
        w.slab(u-2.15, u+2.15, 9.1, 9.5, TRIM, .36)
        m.beam(w.pt(u, 13.4, .1), w.pt(u, 17, 3), .07, BAR, 5, .045)
    for s in (-1, 1):
        lantern(m, w, u+s*2.1, 3.6)


def sweep(m, steps, n):
    """Run a moulding profile of (offset, height, paint) all the way round."""
    for (d, z, _), (e, top, tint) in zip(steps, steps[1:]):
        m.sides(ring(d, n), z, ring(e, n), top, tint)


def crown(m, fronts):
    n = 21 if m.detail else 14
    for z, top, d in BELTS:
        if m.detail:
            sweep(m, [(0, z, None), (d, z+.05, SHADE), (d, top, TRIM), (0, top+.05, TRIM)], n)
        else:
            sweep(m, [(0, z, None), (d, top, TRIM)], n)
    # The outermost edge of the cornice is the survey outline at 48.8 m.
    if m.detail:
        steps = [(0, 46.2, None), (.12, 46.3, SHADE), (.12, 46.95, TRIM), (.24, 47.05, SHADE),
                 (.24, 47.6, SHADE), (.62, 47.75, SHADE), (.62, 48.3, TRIM), (.72, 48.8, TRIM), (-.4, 48.95, TRIM)]
    else:
        steps = [(0, 46.2, None), (.24, 47.6, TRIM), (.72, 47.9, SHADE), (.72, 48.8, TRIM), (-.4, 48.95, TRIM)]
    sweep(m, steps, n)
    sweep(m, [(-.4, 48.95, None), (-.4, 50.75, STONE), (-.34, 50.8, COPPER), (-.34, 51.1, COPPER), (-.8, 51.1, COPPER),
              (-.8, 48.8, PLANT)], n)
    if m.detail:
        for w in fronts:
            count = round(w.length/.98)
            for i in range(count):
                u = w.length*(i+.5)/count
                w.panel(u-.24, u+.24, 47.08, 47.56, TRIM, .42)
                m.quad(w.pt(u-.24, 47.08, .22), w.pt(u+.24, 47.08, .22),
                       w.pt(u+.24, 47.08, .42), w.pt(u-.24, 47.08, .42), SHADE)
            # Upright palmettes stand along the cornice edge, drawn as plain wedges.
            count = round(w.length/1.3)
            for i in range(count):
                u = w.length*(i+.5)/count
                a, b, c, e = w.pt(u-.36, 48.78, .69), w.pt(u+.36, 48.78, .69), w.pt(u, 49.16, .62), w.pt(u, 48.8, .3)
                for tri in ((a, b, c), (b, e, c), (e, a, c)):
                    m.tri(*tri, PATINA)


def roof(m):
    n = 21 if m.detail else 14
    m.cap(ring(-.8, n), 48.8, ROOF)
    # The rounded end stands about two metres above the main roof.
    curve = [on_arc(A0+(A1-A0)*i/n, -.8) for i in range(n+1)]
    m.prism(curve+[(-12.2, 9.3), (-9.7, 8.2), (-6.9, 13.8), (-8.3, 14.5)], 48.8, 50.95, PLANT, DECK)
    boxes = [
        ([(-3.3, -1.3), (-10.5, 6.1), (-14.9, 1.8), (-7.7, -5.5)], 48.8, 50.9),
        ([(-2.3, 11.5), (-6.9, 13.8), (-9.9, 7.8), (-5.4, 5.5)], 48.8, 55.1),
        ([(14, -5.2), (8.5, .4), (-1.9, -9.8), (3.6, -15.4)], 48.8, 55),
        ([(16, -7.2), (14, -5.2), (3.6, -15.4), (5.6, -17.4)], 48.8, 53.2),
        ([(23.5, -3.3), (16.3, -.5), (12.8, -3.9), (16, -7.2), (5.6, -17.4), (7.3, -19.2)], 48.8, 51.5)]
    for shape, z, top in boxes:
        m.prism(shape, z, top, PLANT, DECK)
        if m.detail:
            m.edge(shape, top+.04, .09, metal("b9bfbd"), 4)
    # Cooling tower above the Kilby Street parapet: one open fan, one louvred cell.
    a = atan2(5.3, -5.2)
    x, y = -7.85, -8.45
    m.box(x, y, 50.2, 7.4, 3.5, 4.5, metal("a4adb0"), a, metal("8d979b"))
    m.box(x, y, 48.8, 6.6, 2.6, 1.4, BAR, a, False, False)
    if m.detail:
        fx, fy = x+1.75*cos(a+tau/2), y+1.75*sin(a+tau/2)
        m.column(fx, fy, 54.7, 1.5, .5, metal("bdc5c6"), 14, cap=BAR)
        for j in range(3):
            c, s = 1.45*cos(a+j*tau/6), 1.45*sin(a+j*tau/6)
            m.beam((fx-c, fy-s, 55.24), (fx+c, fy+s, 55.24), .09, metal("d4d9d8"), 4)
        for z in (51, 51.8, 52.6, 53.4):
            m.box(x, y, z, 7.5, 3.6, .22, metal("7d878b"), a, bottom=False)
        # Small curbs and vents noted on the 2025 overhead photo.
        k = .496
        for u, v, z, w, d, h in ((-2.2, 2.2, 48.8, 1.4, 1.2, 1.0), (-.3, 1, 48.8, 1.4, 1.2, .8), (-4.4, 2, 48.8, 1, 1, .7),
                                 (.8, 12.8, 48.8, 2.1, 2, .6), (8.6, 10, 48.8, 1.2, 1, .4)):
            m.box(u, v, z, w, d, h, metal("8f999c"), -k, bottom=False)
        m.box(-8.9, 15.9, 50.95, 2.6, 1.5, 1.1, metal("929b9c"), 1.08, bottom=False)
        m.box(-9.9, 14, 50.95, 1.1, .9, .7, PLANT, 1.08, bottom=False)
        m.light(-2.2, 7.6, 50.4, 4.5, "ffbd80")


def build(m):
    fronts = walls(m)
    crown(m, fronts)
    roof(m)
