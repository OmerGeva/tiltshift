"""The Beverly Hills Hotel: Elmer Grey's 1912 wings and the 1949 Crescent Wing.

+X runs along the northeast wing and -Y faces Sunset Boulevard. Zero is the
forecourt. The 1912 wings meet at a right angle, with the entrance towers and
canopy on the diagonal between them. The Crescent Wing has its own axes.
"""
from math import cos, hypot, pi, radians, sin, tau

from art import (ceramic, glass, lit_stone, metal, shingle, warm, washed)

PLACE = dict(
    name="The Beverly Hills Hotel",
    at=[-118.41405, 34.08125], angle=39.3, group="attraction",
    view=[21, 3, 5, 18.15, 57, -50], detail=110,
    replace=[
        [[-58.7, 36.4], [-55.7, 31.5], [-55.4, 22.5], [-53.5, 7.5], [-49.4, -2.5], [-45, -7.5], [-37.5, -11.2],
         [-26.5, -12.1], [-26.5, -39.4], [-4.4, -39.4], [-4.4, -8], [0, -3.5], [4, 1.5], [70.8, 1.5], [70.8, 19.4],
         [5, 19.4], [5, 29], [1.6, 39], [1.6, 65], [-28.5, 65], [-28.5, 36.4]],
        [[73.1, 41.9], [77, 7], [80.1, -20.6], [84.6, -20.1], [85.5, -28.1], [92.9, -27.2], [93.7, -20.7], [98.3, -20.1],
         [91.1, 43.9]],
    ],
    lot=dict(
        ground=[[-61, 37.8], [-29.3, 37.8], [-29.3, 67], [4, 67], [4, 40], [8, 30], [8, 23.5], [66, 23.5],
                [69, 44.5], [94.5, 47.5], [101, 46], [108.5, -20], [105, -28.5], [95, -30], [85, -30.1],
                [83.2, -28], [79, -22.6], [74, -20], [66, -14.8], [58, -11.2], [48, -7.7], [38, -5.4], [28, -7], [18.6, -14.5],
                [10.1, -23], [0, -33], [-3, -42], [-28.5, -42], [-39, -26], [-39, -14],
                [-47, -10], [-57, 5]],
    ),
)

PINK = "ecbca9"
ROSE = "dfa791"
CREAM = "f6eee1"
TILE = shingle("b9694b")
FLAT = "a87f74"
SAGE = "93a68c"
GREEN = "2f6a4e"
FERN = "5c7f4a"
JADE = ceramic("a9c7b7")
PANE = glass("40515a")
LAMP = warm("56544d")
ROOF_KIT = metal("a9a7a1")
DECK = "bda793"
IRON = metal("49534d")

EAVE, RIDGE = 11.65, 14.5
FLOORS = (.75, 4.45, 8.1)


def lit(seed, i, f):
    return (seed * 7 + i * 5 + f * 11 + i * f * 3) % 13 < 3


def sash(m, w, s, z, width, h, on, awning=False):
    """A pair of casements in a pale surround."""
    if m.detail:
        w.panel(s, z - .12, width + .34, h + .28, CREAM, .035)
    w.panel(s, z, width, h, LAMP if on else PANE, .07)
    if m.detail:
        w.panel(s, z, .09, h, CREAM, .1)
        if awning:
            a, b = s - width / 2 - .15, s + width / 2 + .15
            top, low = z + h + .2, z + h - .65
            n = 5
            for i in range(n):
                p, q = a + (b - a) * i / n, a + (b - a) * (i + 1) / n
                m.quad(w.pt(p, low, .95), w.pt(q, low, .95), w.pt(q, top, .08), w.pt(p, top, .08),
                       CREAM if i % 2 else GREEN)


def windows(m, a, b, n, seed, floors=FLOORS, width=1.55, h=2.05, margin=.6, skip=(), awning=False):
    w = m.wall(a, b)
    for f, z in enumerate(floors):
        for i in range(n):
            s = margin + (w.length - 2 * margin) * (i + .5) / n
            if (i, f) not in skip:
                sash(m, w, s, z, width, h, lit(seed, i, f), awning and f == len(floors) - 1)
    return w


def strip(w, s, z, width, depth, h, tint, out=0, top=None):
    """A wall-aligned box without its hidden underside."""
    w.model.box(*w.xy(s, out), z, width, depth, h, tint, w.angle, top, bottom=False)


def coping(m, path, z, t=.34, h=.32):
    """Pale parapet cap along an open run of flat roof edge."""
    for a, b in zip(path, path[1:]):
        w = m.wall(a, b)
        strip(w, w.length / 2, z, w.length, t, h, CREAM, -t / 2)


def mission(m, w, s, half, base, shoulder, peak):
    """A curved Mission gable standing on the wall head."""
    shape = [(-1, 0), (-.7, .02), (-.52, .3), (-.34, .5), (-.2, .86), (0, 1),
             (.2, .86), (.34, .5), (.52, .3), (.7, .02), (1, 0)]
    if not m.detail:
        shape = [shape[i] for i in (0, 1, 3, 5, 7, 9, 10)]
    p = [(s + half * x, shoulder + (peak - shoulder) * y) for x, y in shape]
    for (s0, z0), (s1, z1) in zip(p, p[1:]):
        m.quad(w.pt(s0, base, .03), w.pt(s1, base, .03), w.pt(s1, z1, .03), w.pt(s0, z0, .03), PINK)
        m.quad(w.pt(s1, base, -.4), w.pt(s0, base, -.4), w.pt(s0, z0, -.4), w.pt(s1, z1, -.4), ROSE)
        m.quad(w.pt(s0, z0, .15), w.pt(s1, z1, .15), w.pt(s1, z1, -.5), w.pt(s0, z0, -.5), CREAM)
        if m.detail:
            m.quad(w.pt(s0, z0 - .28, .15), w.pt(s1, z1 - .28, .15), w.pt(s1, z1, .15), w.pt(s0, z0, .15), CREAM)
    if m.detail:
        w.arch(s, shoulder - .55, .95, 1.25, CREAM, .08, 6)
        w.arch(s, shoulder - .42, .65, .98, PANE, .11, 6)


def dome(m, x, y, z, r, h, n=12):
    m.dome(x, y, z, r, h, JADE, n if m.detail else 8, 5 if m.detail else 3)


def bay(m, x, y, side, depth, axis, seed):
    """One gabled projection. `side` is the outward sign on `axis`."""
    half = 6.0
    if axis == "y":
        m.box(x, y - side * depth / 2, 0, 2 * half, depth, 12.4, PINK, top=TILE, bottom=False)
        a, b = ((x - half, y), (x + half, y)) if side < 0 else ((x + half, y), (x - half, y))
    else:
        m.box(x + depth / 2, y, 0, depth, 2 * half, 12.4, PINK, top=TILE, bottom=False)
        a, b = (x, y + half), (x, y - half)
    w = m.wall(a, b)
    for f, z in enumerate(FLOORS):
        for i, s in enumerate((2.1, 6.0, 9.9)):
            wide = 2.5 if i == 1 else 1.4
            sash(m, w, s, z, wide, 2.1, lit(seed, i, f), f == 2 and i != 1)
        if m.detail and f:
            strip(w, 6.0, z - .3, 3.3, .95, .2, CREAM, .47)
            strip(w, 6.0, z - .1, 3.3, .1, .85, IRON, .9)
    mission(m, w, half, half, 12.4, 12.55, 14.3)


def slope(m, a, b, c, d):
    m.quad(a, b, c, d, TILE)


def main_wings(m):
    w0, w1, rx, wx1 = -23.25, -8.35, -15.8, 70.8
    s0, n0, s1, n1, ry = -34.9, 58., 4.1, 19.35, 11.6
    m.prism([(w0, s0), (w1, s0), (w1, n0), (w0, n0)], 0, EAVE, PINK, cap=False)
    m.prism([(rx, s1), (wx1, s1), (wx1, n1), (rx, n1)], 0, EAVE, PINK, cap=False)
    # The diagonal entrance bay carries the tile roof out between the towers.
    m.prism([(-8.4, -5.7), (1.4, 4.12), (-8.4, 4.12)], 0, EAVE, PINK, cap=False)
    lo = EAVE - .05
    e0, e1, f0, f1 = w0 - .3, w1 + .3, s1 - .3, n1 + .3
    k = (RIDGE - lo) / (rx - e0)
    well = (-17.2, -13.0, 30.6, 49.4)
    for a, b, cut in ((s0, well[2], 0), (well[2], well[3], 1), (well[3], n0, 0)):
        ux, vx = (well[0], well[1]) if cut else (rx, rx)
        slope(m, (e0, b, lo), (e0, a, lo), (ux, a, lo + k * (ux - e0)), (ux, b, lo + k * (ux - e0)))
        slope(m, (e1, a, lo), (e1, b, lo), (vx, b, lo + k * (e1 - vx)), (vx, a, lo + k * (e1 - vx)))
    slope(m, (rx, f0, lo), (wx1, f0, lo), (wx1, ry, RIDGE), (rx, ry, RIDGE))
    slope(m, (wx1, f1, lo), (rx, f1, lo), (rx, ry, RIDGE), (wx1, ry, RIDGE))
    tilt = 12.65
    m.tri((-8.1, -5.45, lo), (1.65, 4.3, lo), (-8.1, 4.3, tilt), TILE)
    # Sunken plant well along the north ridge.
    x0, x1, y0, y1 = well
    m.quad((x0, y0, 12.6), (x1, y0, 12.6), (x1, y1, 12.6), (x0, y1, 12.6), FLAT)
    for x, y, a, b in (((x0 + x1) / 2, y0, x1 - x0, .3), ((x0 + x1) / 2, y1, x1 - x0, .3),
                       (x0, (y0 + y1) / 2, .3, y1 - y0), (x1, (y0 + y1) / 2, .3, y1 - y0)):
        m.box(x, y, 12.5, a, b, 2.1, CREAM, bottom=False)
    for i, y in enumerate((33.5, 38, 42.5, 46.8)):
        m.box(-15.1, y, 12.6, 1.8, 2.3 + i % 2, .95, ROOF_KIT, bottom=False)
    # North stair and plant block, flat behind a tall parapet.
    ring = [(-23.6, 57.9), (-8.1, 57.9), (-8.1, 65.6), (-23.6, 65.6)]
    m.prism(ring, 0, 15.7, PINK, FLAT)
    for a, b in zip(ring, ring[1:] + ring[:1]):
        w = m.wall(a, b)
        strip(w, w.length / 2, 15.7, w.length, .3, 1.4, CREAM, -.15)
    for x in (-19, -15.7, -12.2):
        m.box(x, 61.8, 15.7, 2.1, 3.4, 1.15, ROOF_KIT, bottom=False)
    windows(m, ring[2], ring[3], 4, 3, FLOORS + (12.2,))
    m.box(-16.2, 56.3, 12.4, 6.4, 2.9, 2.6, CREAM, top=FLAT, bottom=False)
    # Rooftop boxes and chimneys on the northeast wing.
    m.box(8.95, 15.3, 11.8, 3.3, 6.2, 2.5, CREAM, top=FLAT, bottom=False)
    m.box(15.8, 8.7, 11.8, 5.5, 3., 2.45, CREAM, top=TILE, bottom=False)
    for x, y in ((20.2, 11.6), (34, 11.7), (47.7, 11.8), (-9.3, 14.0)):
        m.box(x, y, 13.4, 1.6, 1.6, 1.75, CREAM, top=ROSE, bottom=False)
    # Plain wall bays between the gables.
    for a, b, n, seed in (((26, s1), (42, s1), 5, 1), ((54, s1), (70, s1), 5, 2), ((2.4, s1), (14, s1), 3, 4)):
        windows(m, a, b, n, seed, FLOORS[1:], awning=seed == 1)
    for a, b, n, seed in (((42, n1), (25.5, n1), 5, 5), ((70, n1), (54, n1), 5, 6), ((13.5, n1), (5, n1), 2, 7)):
        windows(m, a, b, n, seed)
    windows(m, (w1, s0 + 2), (w1, -7.4), 7, 8, FLOORS[1:], awning=True)
    windows(m, (w1, 20), (w1, 57), 10, 9, FLOORS[1:])
    windows(m, (w0, -4.2), (w0, -33), 8, 10, FLOORS[1:])
    windows(m, (w0, 57), (w0, 31.5), 7, 11, FLOORS[1:])
    windows(m, (w0, 18.5), (w0, 9), 2, 12, FLOORS[1:])
    for x, y, side in ((20, 2.75, -1), (48, 2.75, -1), (19.5, 20.55, 1), (48, 20.55, 1)):
        bay(m, x, y, side, 5.0, "y", int(x) + side)
    for y in (2.5, 25):
        bay(m, -24.45, y, -1, 5.0, "x", int(y))
    # Gabled wing ends between small domed corner piers.
    for a, b, seed in (((w0, s0 - .4), (w1, s0 - .4), 14), ((wx1 + .5, s1), (wx1 + .5, n1), 15)):
        w = m.wall(a, b)
        strip(w, w.length / 2, 0, w.length, 1.1, 12.7, PINK, -.55, top=CREAM)
        mission(m, w, w.length / 2, w.length / 2, 12.7, 12.8, 14.8)
        if seed == 14:
            for f, z in enumerate(FLOORS[1:]):
                for i in range(3):
                    sash(m, w, 3.6 + i * 3.85, z, 2.1, 2.2, lit(seed, i, f))
                if m.detail:
                    strip(w, w.length / 2, z - .3, 10.6, 1.3, .2, CREAM, .65)
                    strip(w, w.length / 2, z - .1, 10.6, .1, .85, IRON, 1.25)
        for s in (.7, w.length - .7):
            x, y = w.xy(s, .05)
            m.column(x, y, 0, 1.25, 12.75, PINK, 8, cap=False, phase=pi / 8)
            m.column(x, y, 12.55, 1.42, .3, CREAM, 8, phase=pi / 8)
            dome(m, x, y, 12.8, 1.15, 1.15, 8)


def arcade(m, a, b, n, z, h, seed, width=2.5):
    w = m.wall(a, b)
    for i in range(n):
        s = w.length * (i + .5) / n
        if m.detail:
            w.arch(s, z, width + .4, h + .2, CREAM, .035, 8)
        w.arch(s, z, width, h, LAMP if lit(seed, i, 1) else PANE, .07, 8 if m.detail else 3)
    return w


def low_roofs(m):
    # Ballroom and dining wing with its broad curve toward the pool.
    hall = [(-58.7, 36.4), (-58.7, 32), (-55.7, 31.5), (-55.4, 22.5), (-53.5, 7.5), (-51.9, 2), (-49.4, -2.5), (-45, -7.5),
            (-41.4, -9.8), (-37.5, -11.2), (-32.5, -12.05), (-23.4, -12.1), (-23.4, 36.4)]
    m.prism(hall, 0, 6.35, PINK, FLAT)
    coping(m, hall[:-1], 6.35)
    m.box(-39.2, 25.3, 6.35, 14.4, 22.2, .6, CREAM, top=FLAT, bottom=False)
    for i, (a, b) in enumerate(zip(hall[2:11], hall[3:12])):
        n = max(1, round(hypot(b[0] - a[0], b[1] - a[1]) / 3.6))
        arcade(m, a, b, n, .35, 4.6, 20 + i, 2.2)
    if m.detail:
        for x, y in ((-49, 26), (-48.2, 17), (-38, 2), (-37, -.5), (-46, 8)):
            m.box(x, y, 6.35, 1.3, 1.3, .8, ROOF_KIT, bottom=False)
        for i in range(9):
            m.box(-28.4, 11 + i * 2.7, 6.4, 5.4, .28, .3, CREAM, bottom=False)
    # Round dining pavilion.
    n = 24 if m.detail else 12
    m.column(-31.3, -19, 0, 5., 6.75, PINK, n, cap=FLAT)
    m.lathe(-31.3, -19, [(5., 6.35), (5.3, 6.45), (5.3, 7.0), (4.7, 7.0)], CREAM, n)
    for i in range(12):
        a = tau * i / 12
        x, y = -31.3 + 5 * cos(a), -19 + 5 * sin(a)
        if x < -27.6 or y < -20:
            t = (-sin(a) * .9, cos(a) * .9)
            m.wall((x - t[0], y - t[1]), (x + t[0], y + t[1])).panel(.9, .5, 1.7, 4.4, LAMP if i % 5 == 1 else PANE, .22)
    # Raised garden terrace around the south wing, over an arcade.
    deck = [(-26.5, -39.4), (-6.4, -39.4), (-4.4, -37.4), (-4.4, -9.4), (-8.4, -5.6), (-26.5, -5.6)]
    m.prism(deck, 0, 5.05, PINK, "d9c9b8")
    for a, b in zip(deck[:4], deck[1:5]):
        w = m.wall(a, b)
        strip(w, w.length / 2, 5.05, w.length, .22, .85, CREAM, -.12)
    w = m.wall((-26.5, -12.2), deck[0])
    strip(w, w.length / 2, 5.05, w.length, .22, .85, CREAM, -.12)
    arcade(m, deck[0], deck[1], 5, .3, 4.1, 31)
    arcade(m, deck[2], deck[3], 7, .3, 4.1, 32)
    arcade(m, (-26.5, -12.2), deck[0], 7, .3, 4.1, 33)
    # Green and white striped shades over the terrace.
    for x0, x1, y0, y1, k, along in ((-26.2, -23.5, -34, -16, 16, 1), (-22.6, -9, -39, -36.9, 14, 0)):
        if m.detail:
            for i in range(k):
                if along:
                    a, b = y0 + (y1 - y0) * i / k, y0 + (y1 - y0) * (i + 1) / k
                    q = [(x0, a, 7.3), (x1, a, 7.9), (x1, b, 7.9), (x0, b, 7.3)]
                else:
                    a, b = x0 + (x1 - x0) * i / k, x0 + (x1 - x0) * (i + 1) / k
                    q = [(a, y0, 7.3), (b, y0, 7.3), (b, y1, 7.9), (a, y1, 7.9)]
                m.quad(*q, GREEN if i % 2 else CREAM)
        elif along:
            m.quad((x0, y0, 7.3), (x1, y0, 7.9), (x1, y1, 7.9), (x0, y1, 7.3), "9ab39f")
        else:
            m.quad((x0, y0, 7.3), (x1, y0, 7.3), (x1, y1, 7.9), (x0, y1, 7.9), "9ab39f")
    # Low garden rooms on either side of the north wing.
    ring = [(-8.4, 19), (5, 19), (5, 26.5), (.6, 34.8), (.6, 39.2), (1.6, 39.2), (1.6, 65), (-8.4, 65)]
    m.prism(ring, 0, 5.65, PINK, FLAT)
    coping(m, ring[1:-1], 5.65)
    arcade(m, ring[5], ring[6], 7, .3, 4.1, 34)
    arcade(m, ring[1], ring[2], 2, .3, 4.1, 35)
    m.prism([(-28.5, 36.4), (-23.4, 36.4), (-23.4, 65), (-28.5, 65)], 0, 5.95, PINK, FLAT)
    w = arcade(m, (-28.5, 65), (-28.5, 36.4), 8, .3, 4.1, 36, 2.1)
    strip(w, w.length / 2, 5.95, w.length, .3, .5, CREAM, -.15)
    m.box(-26.2, 58.2, 5.95, 4.4, 5.8, 2.5, PINK, top=CREAM, bottom=False)
    # Ground floor loggia along the front of the northeast wing.
    m.box(38.2, 3, 0, 65.2, 3., 4.05, PINK, top="cdb8a6", bottom=False)
    w = m.wall((5.6, 1.5), (70.8, 1.5))
    strip(w, w.length / 2, 4.05, w.length, .22, .7, CREAM, -.12)
    arcade(m, (5.6, 1.5), (70.8, 1.5), 18, .3, 3.3, 37, 2.2)


class Skew:
    """A local frame inside the model, turned in degrees."""

    def __init__(self, m, x, y, degrees):
        self.m, self.x, self.y, self.a = m, x, y, radians(degrees)

    def __call__(self, u, v):
        c, s = cos(self.a), sin(self.a)
        return self.x + u * c - v * s, self.y + u * s + v * c

    def box(self, x0, x1, y0, y1, z, h, tint, top=None, bottom=False):
        self.m.box(*self((x0 + x1) / 2, (y0 + y1) / 2), z, x1 - x0, y1 - y0, h, tint, self.a, top, bottom)

    def wall(self, a, b):
        return self.m.wall(self(*a), self(*b))

    def quad(self, pts, tint):
        self.m.quad(*[(*self(x, y), z) for x, y, z in pts], tint)


def flag(m, x, y, z, top, size):
    """A plain striped flag on a pole."""
    if m.detail:
        m.column(x, y, z, .07, top - z, CREAM, 5)
    else:
        m.beam((x, y, z), (x, y, top), .07, CREAM, 3)
    n = 5 if m.detail else 1
    h = size * .55
    for i in range(n):
        lo, hi = top - .1 - h * (i + 1) / n, top - .1 - h * i / n
        a, b = (x, y, lo), (x + size * .8, y + size * .55, lo)
        q = a, b, (b[0], b[1], hi), (x, y, hi)
        tint = "f3ece2" if i % 2 else "b9434a"
        m.quad(*q, tint)
        m.quad(*q[::-1], tint)


def entrance(m):
    """Three domed bell towers over the diagonal entry and striped canopy."""
    turn = pi / 4
    d = Skew(m, -4, -.35, -45)          # local +X leads out along the canopy
    for x, y, half, stage, crown, r, rise, tip, pole in (
            (-5.75, 1.5, 2.0, 15.3, 18.0, 1.48, 1.55, 20.3, 22.85),
            (.95, 4.5, 1.4, 12.9, 15.05, 1.22, 1.2, 16.75, 19.6),
            (-8.9, -5.3, 1.4, 12.9, 15.05, 1.22, 1.2, 16.75, 19.6)):
        main = half == 2.0
        upper = half - .45 if main else half - .12
        m.box(x, y, 0, 2 * half, 2 * half, stage, washed(PINK), turn, top=CREAM, bottom=False)
        m.box(x, y, stage - .2, 2 * half + .5, 2 * half + .5, .32, CREAM, turn)
        m.box(x, y, stage + .12, 2 * upper, 2 * upper, crown - stage - .12, washed(PINK), turn, bottom=False)
        m.box(x, y, crown - .15, 2 * upper + .35, 2 * upper + .35, .28, CREAM, turn)
        ring = [(x + upper * 2 ** .5 * cos(tau * i / 4 - pi / 2), y + upper * 2 ** .5 * sin(tau * i / 4 - pi / 2))
                for i in range(4)]
        for w in m.walls(ring):
            w.arch(upper, stage + .35, upper * .9, crown - stage - .75, LAMP if main else PANE, .04, 8 if m.detail else 3)
        dome(m, x, y, crown + .13, r, rise)
        top = crown + .13 + rise
        m.column(x, y, top - .12, .34 if main else .2, tip - top + .12, CREAM, 6, .1)
        flag(m, x, y, tip - .1, pole, 1.9 if main else 1.3)
    face = d.wall((.98, -6.), (.98, 6.))
    for f, z in enumerate(FLOORS[1:]):
        for i, s in enumerate((3.3, 6, 8.7)):
            sash(m, face, s, z + (1.3 if f == 0 else .4), 1.45, 1.75, i == 1 or lit(3, i, f))
    # Upper terrace, then the porte-cochere.
    d.box(.6, 14, -5.2, 5.2, 4.3, 1.1, CREAM, top="bd7a5f", bottom=True)
    for y in (-5.1, 5.1):
        d.box(.6, 14, y - .12, y + .12, 5.4, .55, CREAM)
    d.box(13.8, 14.05, -5.2, 5.2, 5.4, .55, CREAM)
    d.box(14, 38.9, -5.5, 5.5, 3.85, .5, CREAM, top="bb6f52")
    n = 15 if m.detail else 5
    for i in range(0, n, 2 if m.detail else 1):
        a, b = -5.2 + 10.4 * i / n, -5.2 + 10.4 * (i + 1) / n
        if m.detail or i % 2:
            d.quad([(38.6, a, 3.82), (3.5, a, 3.82), (3.5, b, 3.82), (38.6, b, 3.82)], GREEN)
    for x in (9.5, 17, 25, 37.4):       # the last span clears the arrival lane
        for y in (-4.3, 4.3):
            d.box(x - .55, x + .55, y - .55, y + .55, 0, 3.86, lit_stone(PINK))
    d.box(4.6, 25.5, -2.3, 2.3, .02, .06, "b63f38")
    d.box(1., 4.6, -4.1, 4.1, 0, .62, "e6d8c8", top="b63f38")
    door = d.wall((1.05, -3), (1.05, 3))
    door.panel(3, .65, 5.8, 3.05, CREAM, .02)
    for i in range(4):
        door.panel(.95 + i * 1.37, .7, 1.12, 2.75, warm("9b7d53"), .06)
    for x in (12, 21, 30):
        m.light(*d(x, 0), 3.3, 8.5, "ffd2a0")
    m.light(*d(3.4, 0), 8.5, 9, "ffc692")


def crescent(m):
    """Paul Williams's 1949 wing: flat roof, long balconies and a sage end wall."""
    c = Skew(m, 0, 0, 6.45)
    roof = 15.55
    floors = (.8, 4.65, 8.5, 12.25)
    body = [(77.3, -29.5), (81.8, -29.5), (81.8, -37.5), (89.3, -37.5), (89.3, -31), (95.45, -31),
            (95.45, 33.4), (77.3, 33.4)]
    ring = [c(*p) for p in body]
    m.prism(ring, 0, roof, PINK, FLAT)
    coping(m, ring + ring[:1], roof, .4, .4)
    # The blank painted panel that faces the drive. No lettering.
    w = c.wall((81.8, -37.5), (89.3, -37.5))
    strip(w, 3.75, 0, 7.5, .3, 16.3, SAGE, .1)
    side = c.wall((81.8, -29.5), (81.8, -37.5))
    strip(side, 4, 0, 8, .3, 16.3, SAGE, .1)
    # Continuous rows of private balconies on Crescent Drive.
    def rail(x0, x1, y0, y1, z, sign, seed):
        if not m.detail:
            c.box(x0, x1, y0, y1, z - .28, 1.2, "50675a")
            return
        c.box(x0, x1, y0, y1, z - .28, .28, CREAM, top=DECK, bottom=True)
        out = x1 if sign > 0 else x0
        c.box(out - .08, out + .08, y0, y1, z, .95, "50675a")
        if m.detail:
            for y in (y0, y1):
                c.box(x0, x1, y - .06, y + .06, z, .95, "50675a")
            c.box(out - .24, out + .24, y0 + .3, y1 - .3, z + .85, .3, FERN if seed % 3 else "c9576a")
    east = c.wall((95.45, -30), (95.45, 32.4))
    for i in range(10):
        y0 = -29.8 + i * 6.24
        for f, z in enumerate(floors):
            if f:
                rail(95.45, 97.65, y0 + .35, y0 + 5.85, z - .15, 1, i + f)
            for j, s in enumerate((1.65, 4.55)):
                on = lit(17 + j, i, f)
                east.panel(y0 + 30 + s, z, 2.1, 2.45, LAMP if on else PANE, .06)
                if m.detail:
                    east.panel(y0 + 30 + s, z, .09, 2.45, CREAM, .09)
    # Striped top-floor shades recall the painted awnings.
    d0, d1 = 95.45, 97.4
    for i in range(10):
        y0 = -29.8 + i * 6.24
        k = 6 if m.detail else 1
        for j in range(k):
            a, b = y0 + .35 + 5.5 * j / k, y0 + .35 + 5.5 * (j + 1) / k
            c.quad([(d1, a, 14.85), (d1, b, 14.85), (d0, b, 15.45), (d0, a, 15.45)],
                   (GREEN if j % 2 else CREAM) if m.detail else "9ab39f")
    west = c.wall((77.3, 32.6), (77.3, -29))
    for i in range(14):
        s = 61.6 * (i + .5) / 14
        y = 32.6 - s
        if -3 < y < 10.5:
            continue
        for f, z in enumerate(floors):
            sash(m, west, s, z, 1.9, 2.2, lit(23, i, f))
    for y0, y1 in ((16.7, 24.4), (25.0, 32.8), (-16.9, -8.4), (-25.8, -17.5)):
        for f, z in enumerate(floors[1:]):
            rail(75.25, 77.3, y0, y1, z - .15, -1, f + int(y0))
    # Broad corner balconies beside the sage wall.
    for f, z in enumerate(floors[1:] + (15.6,)):
        z -= .15
        if f < 3:
            c.box(89.3, 97.65, -36.6, -31, z - .28, .28, CREAM, top=DECK, bottom=True)
            c.box(89.3, 97.65, -36.68, -36.52, z, .95, "50675a")
            c.box(97.57, 97.73, -36.6, -31, z, .95, "50675a")
            if m.detail:
                c.box(89.6, 97.4, -36.85, -36.4, z + .85, .32, FERN)
        else:
            c.box(89.3, 97.2, -36.2, -31, z - 1.15, .3, CREAM, bottom=True)
    south = c.wall((89.3, -31), (95.45, -31))
    north = c.wall((95.45, 33.4), (77.3, 33.4))
    for f, z in enumerate(floors):
        for i, s in enumerate((1.65, 4.5)):
            south.panel(s, z, 2.3, 2.45, LAMP if lit(41, i, f) else PANE, .06)
        for i, s in enumerate((2.6, 6.2, 15.3)):
            sash(m, north, s, z, 1.8, 2.2, lit(43, i, f))
    # Stair heads, lift house and roof plant.
    c.box(80.7, 86, 30.7, 35.9, 0, 17.75, PINK, top=FLAT)
    c.box(82.8, 86.2, -36.6, -32.1, roof, 2.2, PINK, top=FLAT)
    c.box(77.4, 84.7, -.8, 8.4, roof, 7.75, PINK, top=FLAT)
    for a, b in (((77.4, 8.4), (77.4, -.8)), ((77.4, -.8), (84.7, -.8)), ((84.7, -.8), (84.7, 8.4)), ((84.7, 8.4), (77.4, 8.4))):
        w = c.wall(a, b)
        strip(w, w.length / 2, 23.0, w.length + .3, .4, .35, CREAM, -.05)
    for x, y, a, b, h in ((88.4, 25.5, 2.6, 6.2, 1.3), (84.5, 20.5, 4.2, 5.4, 1.1), (86.3, 12.7, 3.4, 6.6, 1.5),
                          (86.4, -24.5, 4.4, 4.4, 1.4), (92, 31.7, 2.6, 1., 1.9), (91.7, 19.8, 2.5, 1.2, 2.),
                          (88, -9., 3., 1., 1.6), (87.4, 12, 1, 3.4, 2.1), (89, -30.7, 2.8, 1., 1.8)):
        c.box(x - a / 2, x + a / 2, y - b / 2, y + b / 2, roof, h, ROOF_KIT if h < 1.55 else CREAM)
    # Glazed stair link to the 1912 wing.
    c.box(71.6, 77.4, -.8, 8.4, 0, 15.9, PINK, top=FLAT)
    link = c.wall((72.3, -.8), (77.3, -.8))
    for f, z in enumerate(floors):
        link.panel(link.length / 2 + .8, z, 2.2, 2.3, LAMP if f == 1 else PANE, .06)


def garden(m):
    # Surveyed palm positions. The shared crown is broad, so they stand shorter here.
    for x, y, h in ((37.6, -4.2, 17), (48.6, -7.3, 18), (57.8, -10.7, 16), (65.6, -14.3, 18), (73.2, -19.5, 17),
                    (102.8, -8.8, 15), (6.3, -21.8, 14), (-2.9, -29.4, 15), (91.4, -29.3, 13)):
        m.tree(x, y, 0, h, "Washingtonia palm")
    # Clipped planting softens the front walls. Extent is estimated.
    for x in range(8, 70, 5):
        m.tree(x + (x % 3) * .5, -1.6 - x % 2, 0, 2.6 + x % 3 * .7, "palm" if x % 4 == 0 else "")
    for x, y in ((12, -5), (18, -5), (3, -14), (7, -12), (-1, -20), (-1, -33), (-14, -41), (-22, -41)):
        m.tree(x, y, 0, 4.2, "palm" if x % 2 else "")


def build(m):
    main_wings(m)
    low_roofs(m)
    entrance(m)
    crescent(m)
    garden(m)
