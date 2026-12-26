"""Arch Street United Methodist Church, Addison Hutton, 1864-1870.

The origin is under the nave ridge. Broad Street is on the negative Y side and
Arch Street on the negative X side, so the spire stands at the -X, -Y corner.
Heights and extents follow the 2024 federal lidar.
"""
from math import atan2, cos, hypot, pi, sin, sqrt, tau

import mapbox_earcut as earcut
import numpy as np

from art import ashlar, circle, edges, glass, metal, rectangle, shingle, warm

PLACE = dict(
    name="Arch Street United Methodist Church",
    at=[-75.16289125, 39.95408001],
    angle=-99.45,
    group="attraction",
    view=[-3, -2, 25, 18.75, 62, 128],
    detail=60,
    replace=[[[-22.4, -12.5], [19.85, -12.5], [19.85, 11.35], [-20.6, 11.35], [-20.6, 3], [-22.4, 3]]],
    lot=dict(ground=[[-23.8, -13.9], [19.9, -13.9], [19.9, 11.5], [-21.6, 11.5], [-21.6, 3.4], [-23.8, 3.4]],
             surface="plaza"),
)

STONE = ashlar("cdc8bb")
TRIM = "e0dccf"
SHADE = "a9a598"
BASE = ashlar("b3b1aa")
STEP = "bdbab0"
SLATE = shingle("665f5a")
COPPER = metal("86ad9b")
PANE = glass("39434d")
LAMP = warm("39434d")                # the same glass by day, lit at night
DOOR = "4a3529"
VOID = "2b2d30"

RIDGE, EAVE, SLOPE = 23.91, 10.05, 1.30
WEST, EAST, NORTH, SOUTH = -10.63, 11.2, -20.2, 19.7
GABLE = 13.85                        # centre of the cross gables
TX, TY = -18.0, -8.18                # spire axis
BAYS = [-12.75, -8.0, -3.3, 1.4, 6.15]
PIERS = [-10.35, -5.6, -.85, 3.8]


# --- pointed openings -------------------------------------------------------

def arc(s, spring, half, rise, n):
    """Two-centred arch from the right springing over the apex to the left."""
    c = (rise * rise - half * half) / (2 * half)
    r, end = half + c, atan2(rise, c)
    right = [(s - c + r * cos(end * i / n), spring + r * sin(end * i / n)) for i in range(n + 1)]
    return right + [(2 * s - x, z) for x, z in right[-2::-1]]


def lancet(s, z, w, h, n=4, k=1.75):
    rise = w / 2 * k
    return [(s - w / 2, z), (s + w / 2, z)] + arc(s, z + h - rise, w / 2, rise, n)


def tidy(ring):
    out = []
    for p in ring:
        if not out or hypot(p[0] - out[-1][0], p[1] - out[-1][1]) > 1e-4:
            out.append(p)
    if hypot(out[0][0] - out[-1][0], out[0][1] - out[-1][1]) < 1e-4:
        out.pop()
    return out


def fill(w, ring, tint, out=0., holes=()):
    pts = list(ring) + [p for h in holes for p in h]
    ends = np.cumsum([len(ring)] + [len(h) for h in holes], dtype=np.uint32)
    at = [w.pt(s, z, out) for s, z in pts]
    for i, j, k in earcut.triangulate_float64(np.array(pts, dtype=np.float64), ends).reshape(-1, 3):
        w.model.tri(at[i], at[j], at[k], tint)


def strip(w, outer, inner, out, tint, depth=0.):
    """The face between two open curves that run the same way, with its outer edge."""
    for a, b, c, d in zip(outer, outer[1:], inner[1:], inner):
        w.model.quad(w.pt(*a, out), w.pt(*b, out), w.pt(*c, out), w.pt(*d, out), tint)
        if depth:
            w.model.quad(w.pt(*a, out - depth), w.pt(*b, out - depth), w.pt(*b, out), w.pt(*a, out), tint)


def reveal(w, ring, front, back, tint):
    for a, b in edges(ring):
        w.model.quad(w.pt(*a, front), w.pt(*b, front), w.pt(*b, back), w.pt(*a, back), tint)


def bar(w, a, b, t, out, tint=TRIM):
    dx, dz = b[0] - a[0], b[1] - a[1]
    r = t / 2 / hypot(dx, dz)
    u, v = -dz * r, dx * r
    w.model.quad(w.pt(a[0] - u, a[1] - v, out), w.pt(b[0] - u, b[1] - v, out),
                 w.pt(b[0] + u, b[1] + v, out), w.pt(a[0] + u, a[1] + v, out), tint)


def ringlet(w, s, z, r, t, out, n=12, tint=TRIM):
    pts = [(s + cos(tau * i / n), z + sin(tau * i / n)) for i in range(n + 1)]
    strip(w, [(s + (x - s) * r, z + (y - z) * r) for x, y in pts],
          [(s + (x - s) * (r - t), z + (y - z) * (r - t)) for x, y in pts], out, tint)


def quatrefoil(w, s, z, r, out, tint=VOID, n=6):
    for i in range(4):
        a = tau * i / 4
        ring = [(s + r * .5 * cos(a) + r * .52 * cos(tau * j / n), z + r * .5 * sin(a) + r * .52 * sin(tau * j / n))
                for j in range(n)]
        fill(w, ring, tint, out + .002 * i)


class Face:
    """A stone wall with real openings up close and flat panes from afar."""

    def __init__(self, m, a, b, tint=STONE):
        self.m, self.w, self.tint, self.holes = m, m.wall(a, b), tint, []

    def opening(self, s, z, w, h, tint=PANE, depth=.35, hood=.2, k=1.75, n=5):
        if self.m.detail:
            ring = tidy(lancet(s, z, w, h, n, k))
            self.holes.append(ring)
            reveal(self.w, ring, 0, -depth, SHADE)
            fill(self.w, ring, tint, -depth)
            rise = w / 2 * k
            if hood:
                strip(self.w, arc(s, z + h - rise, w / 2 + hood, rise + hood * 1.35, n),
                      arc(s, z + h - rise, w / 2, rise, n), .1, TRIM, .1)
                self.w.box(s, z - .16, w + .3, .3, .16, TRIM)
        else:
            fill(self.w, tidy(lancet(s, z, w, h, 2 if w < 3 else 4, k)), tint, .05)

    def finish(self, outline):
        fill(self.w, outline, self.tint, 0, self.holes)


def tracery(f, s, z, w, h, k, lights, back, head):
    """Mullions, small lancet heads and an original pattern in the arch."""
    if not f.m.detail:
        return
    o, step = back + .1, w / lights
    for i in range(1, lights):
        bar(f.w, (s - w / 2 + i * step, z), (s - w / 2 + i * step, head), .11, o)
    for i in range(lights):
        c = s - w / 2 + (i + .5) * step
        strip(f.w, arc(c, head - step * .45, step / 2, step * .8, 3),
              arc(c, head - step * .45, step / 2 - .08, step * .8 - .12, 3), o + .01, TRIM)


# --- solids -----------------------------------------------------------------

def slope(m, a, b, across, thick, tint):
    """A thin coping along a rake. a to b is the outer edge."""
    c, d = [tuple(p + q for p, q in zip(e, across)) for e in (b, a)]
    low = lambda p: (p[0], p[1], p[2] - thick)
    m.quad(a, b, c, d, tint)
    m.quad(d, c, b, a, tint)
    m.quad(low(a), low(b), b, a, tint)
    m.quad(low(c), low(d), d, c, tint)


def pier(m, x, y, a, width, inner, outer, z, top, cap, tint=STONE):
    """A buttress along direction a, from radius inner to outer, weathered on top."""
    ux, uy = cos(a), sin(a)

    def ring(o):
        pts = [(inner, -width / 2), (o, -width / 2), (o, width / 2), (inner, width / 2)]
        return [(x + r * ux - t * uy, y + r * uy + t * ux) for r, t in pts]
    m.prism(ring(outer), z, top, tint, cap=False)
    m.prism(ring(outer), top, top + cap, TRIM, roof=ring(inner + (outer - inner) * .12))


def spirelet(m, x, y, z, r, shaft, cone, phase=pi / 8):
    n = 8 if m.detail else 4
    if not m.detail:
        phase = pi / 4
    m.column(x, y, z, r, shaft, STONE, n, cap=False, phase=phase)
    if m.detail:
        m.column(x, y, z + shaft - .12, r * 1.2, .24, TRIM, n, phase=phase)
        m.column(x, y, z, r * 1.2, .22, TRIM, n, phase=phase)
    m.column(x, y, z + shaft, r * 1.12, cone, STONE, n, upper=0 if not m.detail else .07, phase=phase)
    if m.detail:
        m.column(x, y, z + shaft + cone - .16, .15, .16, TRIM, 6)


def gablet(w, s, z, half, rise, out, tint=TRIM, depth=.2):
    m = w.model
    a, b, c = (s - half, z), (s + half, z), (s, z + rise)
    m.tri(w.pt(*a, out), w.pt(*b, out), w.pt(*c, out), tint)
    for p, q in ((b, c), (c, a)):
        m.quad(w.pt(*p, out - depth), w.pt(*q, out - depth), w.pt(*q, out), w.pt(*p, out), tint)


# --- church -----------------------------------------------------------------

def portal(m, w, s, floor, half, crown, spread, base, apex, out, door=1.2):
    """A gabled porch with a stepped pointed arch around a pair of doors."""
    n = 6 if m.detail else 3
    k = 1.55
    foot = floor
    hole = tidy(lancet(s, foot, 2 * half, crown - foot, n, k))
    # Porch front: jambs, then a steep gable over the arch.
    j = half + .42
    outline = [(s - j, foot), (s + j, foot), (s + j, base), (s + spread, base), (s, apex), (s - spread, base), (s - j, base)]
    if m.detail:
        fill(w, outline, STONE, out, [hole])
        prev, at = hole, out
        for i in range(1, 4):
            inner = tidy(lancet(s, foot, 2 * (half - .16 * i), crown - foot - .2 * i, n, k))
            reveal(w, prev, at, at - .22, SHADE)
            at -= .22
            for a, b, c, d in zip(prev[1:], prev[2:] + prev[:1], inner[2:] + inner[:1], inner[1:]):
                m.quad(w.pt(*a, at), w.pt(*b, at), w.pt(*c, at), w.pt(*d, at), TRIM if i % 2 else STONE)
            prev = inner
        fill(w, prev, DOOR, at - .02)
        w.panel(s, foot, .07, (crown - foot) * .7, VOID, at + .02)
        bar(w, (s - half + .5, foot + (crown - foot) * .56), (s + half - .5, foot + (crown - foot) * .56), .16, at + .03, "6a5140")
        rise = half * k
        strip(w, arc(s, crown - rise, half + .2, rise + .28, n), arc(s, crown - rise, half, rise, n), out + .08, TRIM, .08)
        # Three small foils in the gable.
        t = crown + (apex - crown) * .3
        for ds, dz in ((-.42, 0), (.42, 0), (0, .8)):
            ringlet(w, s + ds, t + dz, .3, .09, out + .05, 8)
        for side in (-1, 1):
            for i in range(1, 6):
                q = i / 6
                w.box(s + side * (spread + .06) * (1 - q), base + (apex - base) * q + .06, .2, .24, .24, TRIM, out - .06)
            x, y = w.xy(s + side * (half + .3), out + .06)
            m.column(x, y, foot, .11, crown - rise - foot, TRIM, 6)
    else:
        fill(w, outline, STONE, out)
        fill(w, hole, DOOR, out + .04)
    # Sides and coping of the porch.
    for a, b in (((s + spread, base), (s, apex)), ((s, apex), (s - spread, base))):
        m.quad(w.pt(*a, 0), w.pt(*b, 0), w.pt(*b, out), w.pt(*a, out), TRIM)
        if m.detail:
            bar(w, a, b, .3, out + .06)
    for a, b in (((s + j, foot), (s + j, base)), ((s - j, base), (s - j, foot))):
        m.quad(w.pt(*a, 0), w.pt(*b, 0), w.pt(*b, out), w.pt(*a, out), STONE)
    x, y = w.xy(s, out - .1)
    m.column(x, y, apex - .05, .16, .55, TRIM, 6 if m.detail else 4)
    m.light(*w.xy(s, out + .3), foot + 2.6, 4.2, "ffc987")


def steps(m, w, s, top, width, out, n=5, tread=.3):
    for i in range(n if m.detail else 3):
        q = n if m.detail else 3
        h = top * (i + 1) / q
        reach = out + tread * n * (q - 1 - i) / q
        w.box(s, 0, width + (reach - out) * 1.6, reach, h, STEP, reach / 2)


def nave(m):
    x0, x1 = -19.6, SOUTH - .3
    e = (RIDGE - EAVE + .1) / SLOPE
    z = RIDGE - SLOPE * e
    m.quad((x0, -e, z), (x1, -e, z), (x1, 0, RIDGE), (x0, 0, RIDGE), SLATE)
    # The east slope stops short beside the stair block.
    for a, b, y in ((x0, -14.92, 10.2), (-14.92, x1, e)):
        m.quad((a, 0, RIDGE), (b, 0, RIDGE), (b, y, RIDGE - SLOPE * y), (a, y, RIDGE - SLOPE * y), SLATE)
    m.box(-3.5, e + .3, EAVE - .35, 22.7, .75, .3, TRIM)
    m.box(-3.5, -e - .02, EAVE - .35, 22.6, .3, .26, TRIM)
    m.beam((x0, 0, RIDGE + .02), (x1, 0, RIDGE + .02), .11, COPPER, 4)
    # Cross gables over the transepts.
    for side, edge, top in ((-1, -11.4, 18.72), (1, EAST - .05, 18.85)):
        inner = side * (RIDGE - top) / SLOPE
        low, run = side * (RIDGE - 10.05) / SLOPE, 6.0
        for d in (-1, 1):
            p = [(GABLE + d * run, edge, 10.05), (GABLE + d * run, low, 10.05), (GABLE, inner, top), (GABLE, edge, top)]
            m.quad(*(p if d * side < 0 else p[::-1]), SLATE)
            if m.detail:
                m.beam((GABLE + d * run, low, 10.09), (GABLE, inner, top + .04), .07, COPPER, 4)
        m.beam((GABLE, edge, top + .03), (GABLE, inner, top + .03), .09, COPPER, 4)
    # Triangular roof vents, three to a side.
    for side, spots in ((-1, (-10.35, -.95, 8.2)), (1, (-10.25, -.85, 8.3))):
        for x in spots:
            f, b = side * 5.85, side * 3.86
            foot = RIDGE - SLOPE * abs(f)
            apex, half = 18.9, .78
            l, r, t, k = (x - half, f, foot), (x + half, f, foot), (x, f, apex), (x, b, apex)
            sides = [(l, r, t), (r, k, t), (l, t, k)]
            for i, tri in enumerate(sides):
                m.tri(*(tri if side < 0 else tri[::-1]), "8f8c86" if i == 0 else metal("bdbdb4"))
            if m.detail:
                g = f + side * .03
                tri = [(x - .34, g, foot + .35), (x + .34, g, foot + .35), (x, g, foot + 1.45)]
                m.tri(*(tri if side < 0 else tri[::-1]), VOID)
    # Ridge stacks with small gabled caps.
    for x, w, d, top in ((7.72, .95, 1.4, 26.7), (19.35, .9, .95, 25.15), (-19.85, .85, 1.25, 26.83)):
        m.box(x, 0, 23, w, d, top - 23.75, STONE, bottom=False)
        cap = rectangle(x, 0, w + .22, d + .3)
        m.prism(cap, top - .75, top, TRIM, roof=[(cap[i][0], 0) for i in range(4)], cap=False)


def flank(m):
    """The Broad Street wall between the spire and the chapel gable."""
    f = Face(m, (-14.8, WEST), (7.85, WEST))
    for i, x in enumerate(BAYS):
        s = x + 14.8
        f.opening(s, 2.1, 1.5, 6.0, LAMP if i in (1, 4) else PANE, .4)
        if m.detail:
            bar(f.w, (s, 2.1), (s, 6.9), .1, -.28)
            for d in (-.375, .375):
                strip(f.w, arc(s + d, 6.35, .375, .62, 3), arc(s + d, 6.35, .3, .5, 3), -.27, TRIM)
            ringlet(f.w, s, 7.28, .27, .08, -.27, 8)
            bar(f.w, (s - .75, 4.4), (s + .75, 4.4), .07, -.28)
    f.finish([(0, 0), (22.65, 0), (22.65, EAVE), (0, EAVE)])
    f.w.box(11.3, 0, 22.65, .3, 1.1, BASE)
    for x in PIERS + [-14.6]:
        pier(m, x, WEST, -pi / 2, .85, -.1, .95, 0, 3.4, .7)
        pier(m, x, WEST, -pi / 2, .75, -.1, .62, 3.4 if m.detail else 3.9, 7.2, .8)
        if m.detail:
            w = m.wall((x - 1, WEST), (x + 1, WEST))
            gablet(w, 1, 3.1, .42, .85, 1.0)
    # The east wall, close against the garage.
    f = Face(m, (GABLE - 6, EAST), (-14.9, EAST))
    for i, x in enumerate(BAYS):
        f.opening(GABLE - 6 - x, 3.2, 1.5, 4.9, LAMP if i == 2 else PANE, .3, 0)
    f.finish([(0, 0), (22.75, 0), (22.75, EAVE), (0, EAVE)])


def coped(m, w, ring, tint=TRIM, out=.14, back=.75, thick=.38):
    """Raised stone copings along an open list of (s, z) points."""
    for a, b in zip(ring, ring[1:]):
        p, q = w.pt(*a, out), w.pt(*b, out)
        d = [u - v for u, v in zip(w.pt(0, 0, -back), w.pt(0, 0, 0))]
        slope(m, p, q, d, thick, tint)


def chapel(m):
    """The Broad Street gable of the first chapel."""
    y, a, b = -11.6, 7.85, SOUTH
    f = Face(m, (a, y), (b, y))
    c = GABLE - a
    f.opening(c, 5.5, 4.0, 7.7, LAMP, .55, .5, 1.75, 8)
    for d in (-4.3, 4.3):
        f.opening(c + d, 1.0, 1.15, 3.1, DOOR if d < 0 else PANE, .4, .2)
        if m.detail:
            f.w.panel(c + d * .93, 7.0, .3, 2.6, VOID, .03)
            f.w.panel(c + d * .93, 6.9, .5, 2.8, TRIM, .015)
    f.finish([(0, 0), (b - a, 0), (b - a, 10.2), (c, 19.0), (0, 10.2)])
    tracery(f, c, 5.5, 4.0, 7.7, 1.75, 6, -.55, 10.2)
    if m.detail:
        # Transom, then rows of foils that narrow into the arch.
        bar(f.w, (c - 2, 8.0), (c + 2, 8.0), .3, -.4)
        for z, xs in ((10.75, (-1.25, -.42, .42, 1.25)), (11.45, (-.84, 0, .84)), (12.1, (-.42, .42)), (12.68, (0,))):
            for x in xs:
                ringlet(f.w, c + x, z, .38, .08, -.44, 8)
    ringlet(f.w, c, 15.2, .72, .16, .06, 12) if m.detail else None
    quatrefoil(f.w, c, 15.2, .55, .04)
    coped(m, f.w, [(b - a + .1, 10.0), (c, 19.15), (-.1, 10.0)])
    f.w.box(c, 5.0, b - a, .34, .26, TRIM)
    f.w.box(c, 0, b - a, .3, 1.0, BASE)
    portal(m, f.w, c, .45, 1.15, 4.75, 1.65, 4.1, 7.9, 1.25)
    steps(m, f.w, c, .45, 2.4, 1.4, 2)
    for d in (-1.95, 1.95):
        x, py = f.w.xy(c + d, .55)
        m.box(x, py, 0, .65, .95, 4.6, STONE, bottom=False)
        spirelet(m, x, py, 4.6, .3, .9, 1.5)
    for d in (-5.6, 5.45):
        pier(m, GABLE + d, y, -pi / 2, .8, -.1, .8, 0, 3.4, .7)
        pier(m, GABLE + d, y, -pi / 2, .7, -.1, .45, 3.4, 5.6, .7)
    # Returns of the transept.
    m.quad((a, WEST, 0), (a, y, 0), (a, y, 10.1), (a, WEST, 10.1), STONE)


def south(m):
    f = Face(m, (SOUTH, -11.6), (SOUTH, EAST))
    for i, s in enumerate((2.2, 6.2)):
        f.opening(s, 5.8, 1.15, 3.4, LAMP if i else PANE, .3, .16)
        f.w.panel(s, 1.6, 1.25, 1.8, PANE, .04)
    f.opening(11.6, 8.6, 3.8, 7.2, LAMP, .45, .4, 1.75, 6)
    f.opening(17.6, 5.8, 1.15, 3.4, PANE, .3, .16)
    tracery(f, 11.6, 8.6, 3.8, 7.2, 1.75, 4, -.45, 13.2)
    if m.detail:
        ringlet(f.w, 11.6, 14.0, .75, .13, -.33, 12)
    f.finish([(0, 0), (22.8, 0), (22.8, 9.7), (22.3, 9.9), (11.6, 23.9), (.9, 9.95), (0, 9.95)])
    coped(m, f.w, [(22.5, 9.8), (11.6, 24.05), (.75, 9.95)], COPPER, .08, .4, .2)
    # The rear transept faces the garage.
    f = Face(m, (SOUTH, EAST), (GABLE - 6, EAST))
    f.opening(5.85, 6.2, 3.2, 7.0, PANE, .4, 0, 1.75, 5)
    f.finish([(0, 0), (11.85, 0), (11.85, 10.1), (5.85, 18.9), (0, 10.1)])
    coped(m, f.w, [(11.85, 10.1), (5.85, 19.0), (0, 10.1)], TRIM, .08, .4, .25)


def north(m):
    """The Arch Street gable with the great window."""
    y0, y1 = 6.1, -4.9
    f = Face(m, (NORTH, y0), (NORTH, y1))
    c = y0
    z = 8.4
    f.opening(c, z, 4.6, 9.1, LAMP, .6, .45, 1.6, 9)
    f.finish([(0, 0), (y0 - y1, 0), (y0 - y1, 24.2 - 1.3 * 4.9), (c, 24.2), (0, 24.2 - 1.3 * 6.1)])
    tracery(f, c, z, 4.6, 9.1, 1.6, 4, -.6, 13.0)
    if m.detail:
        o = -.48
        ringlet(f.w, c, 14.9, 1.42, .15, o, 20)
        ringlet(f.w, c, 14.9, .4, .1, o, 10)
        for i in range(8):
            a = tau * (i + .5) / 8
            ringlet(f.w, c + .9 * cos(a), 14.9 + .9 * sin(a), .37, .08, o + .01, 8)
        for d in (-1.55, 1.55):
            ringlet(f.w, c + d, 13.35, .33, .08, o, 8)
        bar(f.w, (c - 2.3, 10.7), (c + 2.3, 10.7), .1, o)
        ringlet(f.w, c, 20.4, .78, .16, .06, 12)
    quatrefoil(f.w, c, 20.4, .6, .04)
    coped(m, f.w, [(-.1, 24.35 - 1.3 * 6.2), (c, 24.35), (y0 - y1, 24.35 - 1.3 * 4.9)][::-1], back=.85)
    f.w.box((y0 - y1) / 2, 7.3, y0 - y1, .4, .3, TRIM)
    f.w.box((y0 - y1) / 2, 0, y0 - y1, .3, 1.0, BASE)
    portal(m, f.w, c, 1.0, 1.35, 6.2, 2.15, 5.2, 9.75, .95)
    steps(m, f.w, c, 1.0, 3.4, 1.1)
    for d in (-2.45, 2.45):
        x, y = f.w.xy(c + d, .5)
        m.box(x, y, 0, .95, .75, 7.1, STONE, bottom=False)
        spirelet(m, x, y, 7.1, .34, 1.0, 1.7)


def turret(m):
    """The stair block beside the garage, with crossed gable roofs."""
    x0, x1, y0, y1 = -20.45, -14.9, 5.9, 10.55
    f = Face(m, (x0, y1), (x0, y0))
    c = y1 - 7.95
    for i, d in enumerate((-.95, 0, .95)):
        f.opening(c + d, 8.4, .6, 3.3, LAMP if i == 1 else PANE, .3, .1, 1.75, 3)
    f.opening(c, 1.6, 1.2, 3.2, PANE, .35, .18)
    f.finish([(0, 0), (y1 - y0, 0), (y1 - y0, 16.9), (c + 1.6, 16.9), (c, 20.2), (c - 1.6, 16.9), (0, 16.9)])
    ring = [(c - .5, 17.5), (c + .5, 17.5), (c, 19.0)]
    fill(f.w, ring, VOID, .04)
    coped(m, f.w, [(c + 1.75, 16.85), (c, 20.4), (c - 1.75, 16.85)], back=.5, thick=.3)
    for z, h in ((7.3, .3), (13.1, .25), (15.5, .28), (16.8, .25)):
        f.w.box((y1 - y0) / 2, z, y1 - y0 + .1, .34, h, TRIM)
    f.w.box((y1 - y0) / 2, 0, y1 - y0, .3, 1.0, BASE)
    if m.detail:
        for i in range(8):
            f.w.box(.4 + i * .55, 15.15, .24, .24, .35, TRIM)
    m.quad((x0 + .5, y0, 16.9), (x0 + .5, y1, 16.9), (x0 + .5, y1, 15.6), (x0 + .5, y0, 15.6), STONE)
    m.box((x0 + .25), (y0 + y1) / 2, 16.88, .5, y1 - y0, .06, TRIM)
    # East wall with its gable, then the south side.
    r, half = -17.55, 2.05
    e = Face(m, (x1, y1), (x0, y1))
    s = x1 - r
    e.finish([(0, 0), (x1 - x0, 0), (x1 - x0, 16.9), (s + 1.5, 16.9), (s, 20.3), (s - half, 15.6), (s - half, 14.3), (0, 14.3)])
    coped(m, e.w, [(s + 1.5, 16.95), (s, 20.45), (s - half, 15.7)], back=.45, thick=.28)
    m.quad((x1, y0, 9), (x1, y1, 9), (x1, y1, 14.3), (x1, y0, 14.3), STONE)
    m.quad((x1, y0 + 4, 0), (x1, y1, 0), (x1, y1, 9), (x1, y0 + 4, 9), STONE)
    m.quad((r + half, 6.2, 14.3), (x1, 6.2, 14.3), (x1, y1, 14.3), (r + half, y1, 14.3), "8b8983")
    m.quad((r + half, y1, 14.3), (r + half, y1, 15.6), (r + half, 5, 15.6), (r + half, 5, 14.3), STONE)
    inner = (RIDGE - 20.2) / SLOPE
    m.quad((x0 + .4, 5, 15.0), (x0 + .4, y1, 15.0), (r, y1, 20.2), (r, inner, 20.2), SLATE)
    m.quad((r, inner, 20.2), (r, y1, 20.2), (r + half, y1, 15.6), (r + half, 5.8, 15.6), SLATE)
    for d in (-1, 1):
        p = [(x0 + .2, 7.95 + d * 1.6, 16.9), (x0 + .2, 7.95, 20.2), (r, 7.95, 20.2), (r - 1.45, 7.95 + d * 1.6, 16.9)]
        m.quad(*(p if d > 0 else p[::-1]), SLATE)
    m.beam((r, inner, 20.22), (r, y1, 20.22), .08, COPPER, 4)
    m.beam((r, 7.95, 20.22), (x0 + .3, 7.95, 20.22), .08, COPPER, 4)
    # Corner stubs and pinnacles, at their surveyed heights.
    m.box(-15.15, 10.1, 14.3, 1.0, 1.0, 3.6, STONE, bottom=False)
    m.prism(rectangle(-15.15, 10.1, 1.15, 1.15), 17.9, 19.4, TRIM, roof=rectangle(-15.15, 10.1, .12, .12))
    pier(m, x0, y1 - .5, pi, .95, -.3, .55, 0, 12.5, .8)
    pier(m, x0, y0 + .15, pi, .8, -.3, .5, 0, 12.5, .8)
    m.box(x0 + .1, 10.1, 16.9, .8, .85, .55, STONE, bottom=False)
    m.prism(rectangle(x0 + .1, 10.1, .95, .95), 17.45, 17.95, TRIM, roof=rectangle(x0 + .1, 10.1, .1, .1))
    spirelet(m, x0 + .15, 5.9, 16.6, .33, 1.2, 1.8)


def tower(m):
    low, mid, top = 3.42, 3.3, 3.08
    ring = lambda h: rectangle(TX, TY, 2 * h, 2 * h)
    walls = list(edges(ring(low)))       # -Y, +X, +Y, -X
    # The two street fronts, with the doors and the tall paired windows.
    for k in (0, 3):
        f = Face(m, *walls[k])
        c = low
        for i, d in enumerate((-.98, .98)):
            f.opening(c + d, 12.75, 1.1, 4.75, PANE, .55, .3)
            if m.detail:
                bar(f.w, (c + d - .5, 14.7), (c + d + .5, 14.7), .1, -.45)
        if m.detail:                     # the doors stand behind the wall face
            f.holes.append(tidy(lancet(c, 1.25, 3.4, 5.45, 6, 1.55)))
        f.finish([(0, 0), (2 * low, 0), (2 * low, 19.3), (0, 19.3)])
        portal(m, f.w, c, 1.0, 1.7, 6.7, 2.55, 5.2, 10.5, .5)
        steps(m, f.w, c, 1.0, 3.9, .85, 5, .3)
        f.w.box(c, 0, 2 * low, .4, 1.2, BASE)
        f.w.box(c, 12.1, 2 * low, .5, .3, TRIM)
        f.w.box(c, 11.2, 2 * low, .24, .2, TRIM)
        if m.detail:
            f.w.box(c, 12.4, 4.2, .3, .35, TRIM)
    for k in (1, 2):
        f = Face(m, *walls[k])
        f.finish([(0, 0), (2 * low, 0), (2 * low, 19.3), (0, 19.3)])
    # Set-back, then the belfry with four lancets and a blind arcade.
    m.prism(ring(low + .12), 19.2, 19.5, TRIM, roof=ring(low + .12), cap=False)
    m.prism(ring(low + .12), 19.5, 20.0, TRIM, roof=ring(top), cap=False)
    for a, b in edges(ring(top)):
        f = Face(m, a, b)
        for i in range(4):
            s = top + (i - 1.5) * .86
            if m.detail:
                f.opening(s, 20.95, .56, 3.85, VOID, .4, .13, 1.75, 3)
                gablet(f.w, s, 20.05, .4, .62, .16)
            else:
                f.w.panel(s, 20.95, .56, 3.6, VOID, .05)
        f.finish([(0, 19.6), (2 * top, 19.6), (2 * top, 26.6), (0, 26.6)])
        f.w.box(top, 20.72, 4.0, .36, .2, TRIM)
        # Parapet of small gables over trefoils, leaning slightly inward.
        f.w.box(top, 27.0, 2 * top, .22, .55, STONE)
        for i in range(5):
            s = top + (i - 2) * .92
            gablet(f.w, s, 27.45, .46, 1.2, .14, STONE, .3)
            if m.detail:
                f.w.panel(s, 26.98, .5, .12, SHADE, .14)
                for j in range(3):
                    t = pi / 2 + tau * j / 3
                    p = [(s + .15 * cos(t) + .15 * cos(tau * q / 5), 27.72 + .15 * sin(t) + .15 * sin(tau * q / 5)) for q in range(5)]
                    fill(f.w, p, VOID, .16 + .002 * j)
    m.prism(ring(top + .28), 26.6, 27.0, TRIM, bottom=True)
    # Diagonal corner buttresses carry small tabernacles, then the tall pinnacles.
    for i in range(4):
        a = pi / 4 + pi / 2 * i
        ux, uy = cos(a), sin(a)
        inside = ux > 0 and uy > 0 or ux > 0 and uy < 0
        outer = not (ux > 0 and uy > 0)  # the corner inside the roof has none
        if outer:
            pier(m, TX, TY, a, 1.75, 3.5, 5.75, 0, 1.2, .2, BASE)
            pier(m, TX, TY, a, 1.5, 3.5, 5.62, 1.2, 6.3, .5)
            pier(m, TX, TY, a, 1.35, 3.5, 5.4, 6.3, 12.2, .7)
            x, y = TX + 5.05 * ux, TY + 5.05 * uy
            spirelet(m, x, y, 12.6, .42, 2.3, 2.1)
            if m.detail:
                w = m.wall((TX + 5.62 * ux + uy, TY + 5.62 * uy - ux), (TX + 5.62 * ux - uy, TY + 5.62 * uy + ux))
                gablet(w, 1, 5.9, .75, 1.3, .06, TRIM, .5)
                gablet(w, 1, 12.0, .62, 1.1, -.16, TRIM, .5)
        pier(m, TX, TY, a, 1.35, 3.2, 4.95, 12.2, 18.9, .8)
        pier(m, TX, TY, a, 1.2, 3.0, 4.62, 18.9, 26.6, .2)
        x, y = TX + 4.2 * ux, TY + 4.2 * uy
        m.column(x, y, 26.6, .66, 2.9, STONE, 8 if m.detail else 4, cap=False, phase=a + (pi / 8 if m.detail else pi / 4))
        for j in range(4) if m.detail else ():
            b = a + pi / 2 * j
            w = m.wall((x + .6 * cos(b) + .45 * sin(b), y + .6 * sin(b) - .45 * cos(b)),
                       (x + .6 * cos(b) - .45 * sin(b), y + .6 * sin(b) + .45 * cos(b)))
            gablet(w, .45, 28.9, .45, 1.1, .06, TRIM, .4)
        m.column(x, y, 29.5, .62, 2.4, STONE, 8 if m.detail else 4, upper=.12, phase=a + (pi / 8 if m.detail else pi / 4))
        if m.detail:
            m.column(x, y, 29.42, .72, .14, TRIM, 8, phase=a + pi / 8)
            # A flying arc from each pinnacle to the spire.
            pts = [(3.75, 29.3), (3.3, 30.0), (2.95, 30.75), (2.7, 31.6)]
            for (r, z), (q, t) in zip(pts, pts[1:]):
                m.beam((TX + r * ux, TY + r * uy, z), (TX + q * ux, TY + q * uy, t), .13, TRIM, 4)
    spire(m)


def spire(m):
    k = 1 / cos(pi / 8)
    apothem = lambda z: 2.15 - (z - 38) * .0755
    at = lambda z0, z1: m.column(TX, TY, z0, apothem(z0) * k, z1 - z0, STONE, 8, upper=apothem(z1) * k, cap=False, phase=pi / 8)
    levels = [27, 38, 50, 61.4] if m.detail else [27, 61.4]
    for a, b in zip(levels, levels[1:]):
        at(a, b)
    for a, b in edges(rectangle(TX, TY, 6.6, 6.6)):
        m.quad((*a, 27), (*b, 27), (TX + (b[0] - TX) * .8, TY + (b[1] - TY) * .8, 28.3),
               (TX + (a[0] - TX) * .8, TY + (a[1] - TY) * .8, 28.3), STONE)
    # Four gabled openings at the foot of the spire.
    for i in range(4):
        a = pi / 2 * i
        ux, uy = cos(a), sin(a)
        r, half = 2.92, .92
        p = lambda s, q=r: (TX + q * ux - s * uy, TY + q * uy + s * ux)
        f = Face(m, p(-half), p(half))
        f.opening(half, 30.4, .95, 3.5, VOID, .14, .14, 1.75, 4)
        f.finish([(0, 28.3), (2 * half, 28.3), (2 * half, 33.4), (half, 36.6), (0, 33.4)])
        for s, sign in ((-half, 1), (half, -1)):
            wall = [(*p(s, 1.8), 28.3), (*p(s), 28.3), (*p(s), 33.4), (*p(s, 1.8), 33.4)]
            roof = [(*p(s, 1.8), 33.4), (*p(s), 33.4), (*p(0), 36.6), (*p(0, 1.8), 36.6)]
            m.quad(*(wall if sign > 0 else wall[::-1]), STONE)
            m.quad(*(roof if sign > 0 else roof[::-1]), STONE)
        if m.detail:
            f.w.box(half, 30.0, 2.0, .3, .22, TRIM)
            for d in (-.45, 0, .45):
                quatrefoil(f.w, half + d, 29.45, .17, .03, SHADE, 5)
            bar(f.w, (2 * half + .08, 33.35), (half, 36.75), .2, .06)
            bar(f.w, (half, 36.75), (-.08, 33.35), .2, .06)
            for sgn in (-1, 1):
                for j in range(1, 5):
                    f.w.box(half + sgn * (half + .1) * (1 - j / 5), 33.4 + 3.3 * j / 5, .16, .3, .2, TRIM)
            x, y = p(0, r - .1)
            m.column(x, y, 36.5, .1, .55, TRIM, 6)
            # The long diamond and the small foil higher up each cardinal face.
            on = lambda s, z: (*p(s, apothem(z) + .02), z)
            for sgn in (-1, 1):
                m.beam(on(0, 40.8), on(sgn * .42, 43.3), .055, TRIM, 4)
                m.beam(on(sgn * .42, 43.3), on(0, 45.8), .055, TRIM, 4)
                for z, off in ((42.05, .21), (43.3, .42), (44.55, .21)):
                    m.box(*p(sgn * (off + .06), apothem(z) + .04), z - .1, .17, .17, .2, TRIM, a)
            for z in (40.8, 45.8):
                m.box(*p(0, apothem(z) + .04), z - .12, .17, .22, .24, TRIM, a)
        for z, size in ((43.3, .24), (50.6, .3)) if m.detail else ((50.6, .3),):
            q = apothem(z) + .05
            quatrefoil(m.wall(p(-1, q), p(1, q)), 1, z, size, 0, VOID, 5 if m.detail else 4)
    # Finial and the leafed marble cross.
    n = 8 if m.detail else 4
    if m.detail:
        m.lathe(TX, TY, [(.43, 61.3), (.6, 61.65), (.42, 62.0), (.5, 62.25), (.24, 62.7), (.17, 63.4)], TRIM, n)
    else:
        m.column(TX, TY, 61.4, .5, 2.0, TRIM, 4, upper=.17, cap=False)
    m.box(TX, TY, 63.3, .26, .26, 1.75, TRIM)
    m.box(TX, TY, 63.95, 1.1, .24, .26, TRIM)
    m.box(TX, TY, 63.95, .24, 1.1, .26, TRIM)
    if m.detail:
        for x, y, z in ((.55, 0, 64.08), (-.55, 0, 64.08), (0, .55, 64.08), (0, -.55, 64.08), (0, 0, 64.98)):
            m.ellipsoid(TX + x, TY + y, z, .19, .19, .2, TRIM, 6, 4)


def build(m):
    nave(m)
    flank(m)
    chapel(m)
    south(m)
    north(m)
    turret(m)
    tower(m)
