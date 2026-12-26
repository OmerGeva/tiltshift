"""Old Vic, Victoria College, Toronto. W. G. Storm, 1891.

The south entrance is on the negative Y side. The outline, both porches, the
north apse, the orientation and the 48 m top follow the City's massing record.
Storey heights, roof pitches and openings are estimates.
"""
from math import cos, pi, sin, tau
from zlib import crc32

from art import ashlar, circle, glass, leaf, metal, shingle, warm

PLACE = dict(
    name="Old Vic, Victoria College",
    at=[-79.39194963, 43.66692164],
    angle=16.2,
    group="attraction",
    view=[0, -1, 20, 18.35, 58, -14],
    detail=70,
    replace=[[[-20.86, -16.37], [-11.27, -16.41], [-11.12, -14.49], [-6.95, -14.52], [-6.94, -16.33],
              [11.93, -16.41], [11.95, -12.7], [20.69, -12.53], [21.32, -4.14], [23.3, -3.07],
              [24.8, -.74], [24.92, 1.64], [23.94, 3.79], [22.68, 4.93], [20.91, 5.62], [20.86, 16.3],
              [4.85, 16.49], [4.17, 18.57], [2.98, 20.19], [.81, 21.61], [-1.82, 21.89], [-3.72, 21.49],
              [-5.97, 19.98], [-6.83, 18.8], [-7.64, 16.46], [-20.83, 16.44]]],
    lot=dict(ground=[[-22, -20.8], [28.2, -20.8], [28.2, 10], [22, 17.4], [5.8, 17.4], [4.2, 20], [.3, 21.96],
                     [-3, 21.96], [-7, 20], [-8.6, 17.4], [-22, 17.4], [-22, 5], [-23.2, 3], [-23.2, -1.4],
                     [-22, -3.4]]),
)

BROWN = ashlar("8d5c4b")
TRIM = "7b4b3e"
DARK = "5f3b33"
BUFF = ashlar("c6b494")
PALE = "d2c19c"
SLATE = shingle("59626d")
TILE = shingle("b9573b")
DECK = "8f979b"
COPPER = metal("72ad98")
CORNICE = "31483f"
PANE = glass("43525d")
LAMP = warm("43525d")
IRON = "2b2d2f"
STEP = "95695a"

WEST, EAST, SOUTH, NORTH = -20.85, 20.75, -12.6, 16.4
PORCH = -16.4
BASE = 1.8                      # top of the raised basement
BAND = 8.2                      # brown stone below, buff stone above
THIRD = 13.3
EAVE = 17.2
ROOF = 22.2                     # flat deck behind the slate slopes
INSET = 6.2


def occupied(w, s, z):
    """The same quarter of the rooms glow at both detail levels."""
    x, y = w.xy(s)
    return crc32(f"{round(x)}/{round(y)}/{round(z)}".encode()) % 100 < 26


def pane(m, w, s, z, wide, high, arched=False, out=.12, tint=None):
    tint = tint or (LAMP if occupied(w, s, z) else PANE)
    if arched:
        w.arch(s, z, wide, high, tint, out, 8 if m.detail else 4)
    else:
        w.panel(s, z, wide, high, tint, out)
    if m.detail:
        w.panel(s, z + high * (.5 if arched else .58), wide, .11, TRIM, out + .03)


def group(m, w, s, z, n, wide, high, gap=.35, sill=True):
    """A row of sashes sharing one brown stone surround."""
    pitch = wide + gap
    w.panel(s, z - .3, n * pitch + .5, high + .75, TRIM, .06)
    at = [s + (i - (n - 1) / 2) * pitch for i in range(n)]
    if m.detail:
        for t in at:
            pane(m, w, t, z, wide, high)
    else:                                        # one dark sheet, with the same rooms lit
        w.panel(s, z, n * pitch - gap, high, PANE, .1)
        for t in at:
            if occupied(w, t, z):
                w.panel(t, z, wide, high, LAMP, .14)
    if sill and m.detail:
        w.box(s, z - .35, n * pitch + .8, .35, .22, DARK, out=.05)


def fan(m, w, s, z, r):
    """A large round-headed window split by two heavy mullions."""
    n = 14 if m.detail else 7
    w.arch(s, z - .35, 2 * r + 1.7, r + 1.2, TRIM, .16, n)
    third = 2 * r / 3
    tint = LAMP if occupied(w, s, z) else PANE
    w.arch(s, z, 2 * r, r + .02, tint, .2, n)
    for d in (-third / 2, third / 2):
        w.panel(s + d, z, .3, r * .94, TRIM, .25)
    if m.detail:
        w.panel(s, z + r * .56, third, .16, TRIM, .25)
        for i in range(9):                       # radiating voussoir joints
            a = pi * (i + .5) / 9
            p, q = r + .12, r + .78
            m.beam(w.pt(s + p * cos(a), z + p * sin(a), .17), w.pt(s + q * cos(a), z + q * sin(a), .17), .03, DARK, 3)


def triplet(m, w, s, z, wide=1.25, high=2.7, n=3, gap=.4):
    pitch = wide + gap
    for i in range(n):
        t = s + (i - (n - 1) / 2) * pitch
        w.arch(t, z - .2, wide + .8, high + .6, TRIM, .13 + .01 * (i % 2), 8 if m.detail else 4)
    for i in range(n):
        pane(m, w, s + (i - (n - 1) / 2) * pitch, z, wide, high, True, .19)


def gable(m, w, s, half, apex, depth, low=EAVE, out=.12, tint=BUFF, knob=True, slits=True, closed=True):
    """A stone gable in the wall plane, with its own slate roof running back."""
    m.tri(w.pt(s - half, low, out), w.pt(s + half, low, out), w.pt(s, apex, out), tint)
    drop = .2
    a0, a1 = w.pt(s, apex - drop, out - .05), w.pt(s, apex - drop, -depth)
    l0, l1 = w.pt(s - half, low - drop, out - .05), w.pt(s - half, low - drop, -depth)
    r0, r1 = w.pt(s + half, low - drop, out - .05), w.pt(s + half, low - drop, -depth)
    m.quad(l1, l0, a0, a1, SLATE)
    m.quad(r0, r1, a1, a0, SLATE)
    if closed:
        m.tri(r1, l1, a1, SLATE)
    for side in (-1, 1):
        m.beam(w.pt(s + side * half, low, out - .1), w.pt(s, apex + .05, out - .1), .26, TRIM, 4 if m.detail else 3)
    if slits and m.detail:
        for d in (-.75, 0, .75):
            w.panel(s + d, low + (apex - low) * .63, .36, .95 + (.25 if not d else 0), DARK, out + .03)
    if knob:
        w.box(s, apex, .4, .4, .55, TRIM)
        if not m.detail:
            w.box(s, apex + .5, .9, .4, .95, TRIM)
            return
        a, b = w.pt(s, apex + .95, .22), w.pt(s, apex + .95, -.22)
        n = 9
        m.beam(a, b, .52, TRIM, n)
        m.beam(a, w.pt(s, apex + .95, .26), .52, TRIM, n, .02)
        m.beam(w.pt(s, apex + .95, -.26), b, .02, TRIM, n, .52)


def pinnacle(m, x, y, z=13.4, r=.72, top=22.6):
    """A corbelled round corner turret under a stone candle-snuffer."""
    n = 8 if m.detail else 4
    cone = top - 3.3
    if not m.detail:
        m.column(x, y, z, r, cone - z, BUFF, n, cap=False)
        m.column(x, y, z - 1.1, .12, 1.1, TRIM, n, r, cap=False)
        m.column(x, y, cone, r + .16, top - cone, TRIM, n, .1, cap=False)
        return
    m.lathe(x, y, [(.12, z - 1.1), (r, z)], TRIM, n)
    m.column(x, y, z, r, cone - z, BUFF, n, cap=False)
    m.lathe(x, y, [(r, cone - .25), (r + .16, cone), (.2, top - .5), (.24, top), (.02, top + .1)], TRIM, n)
    if m.detail:
        for k in (.0, .5):
            m.column(x, y, z + (cone - z) * k, r + .07, .24, TRIM, n)


def courses(m, w, z=BAND, start=0, end=None):
    """The buff band that divides the brown ground floor from the upper wall."""
    end = w.length if end is None else end
    mid, span = (start + end) / 2, end - start
    if not m.detail:
        w.panel(mid, z, span, .32, TRIM, .15)
        w.panel(mid, THIRD, span, .28, TRIM, .11)
    if m.detail:
        w.box(mid, z, span, .3, .32, TRIM)
        w.box(mid, z + .95, span, .22, .16, TRIM)
        w.box(mid, THIRD, span, .22, .28, TRIM)
        w.box(mid, 0, span, .4, BASE - .2, BROWN)


def cornice(m, w, spans):
    for a, b in spans:
        w.box((a + b) / 2, EAVE - .75, b - a, .7, .8, CORNICE)


def shell(m, ring, cap=None):
    m.prism(ring, 0, BAND, BROWN, cap=False)
    m.prism(ring, BAND, EAVE, BUFF, cap=cap or False)


def main_roof(m):
    o = .04
    low = [(WEST - o, SOUTH - o), (EAST + o, SOUTH - o), (EAST + o, NORTH + o), (WEST - o, NORTH + o)]
    high = [(WEST + INSET + 1.2, SOUTH + INSET), (EAST - INSET, SOUTH + INSET),
            (EAST - INSET, NORTH - INSET), (WEST + INSET + 1.2, NORTH - INSET)]
    m.prism(low, EAVE, ROOF, SLATE, cap=DECK, roof=high)
    m.edge(high, ROOF + .05, .13, "6f777b", 4 if m.detail else 3)
    if m.detail:
        for i in range(1, 9):                    # standing seams on the deck
            x = high[0][0] + (high[1][0] - high[0][0]) * i / 9
            m.box(x, (high[0][1] + high[2][1]) / 2, ROOF, .07, high[2][1] - high[0][1], .06, "7d868a")
    # Air handler, condensers, skylight and hatches seen from overhead.
    m.box(-8.4, -1.2, ROOF, 2.4, 5.2, 1.5, "d4d6d3")
    m.box(-4.6, -.3, ROOF, 4.2, 1.5, 1.1, "9aa1a3")
    m.box(1.0, 1.6, ROOF, 3.8, 2.1, 1.2, "c3c6c4")
    m.box(4.0, 5.2, ROOF, 1.3, 3.8, 1.9, "737b7e")
    for x, y in ((-7.2, 6.9), (-4.2, 8.6), (11.7, 8.9), (11.5, 4.6)):
        m.box(x, y, ROOF, 1.5, 1.1, .5, "dadcd8", bottom=False)
    if m.detail:
        for x in (-6, -4.6, -3.2):
            m.column(x, -.3, ROOF + 1.1, .5, .12, IRON, 8)
        m.rail([(1, 2.8, ROOF + .3), (6, 6.5, ROOF + .3), (12.5, 6.2, ROOF + .3)], .08, "c9ccca", 4)
    for x, y, h in ((-11.6, 8.4, 25.6), (-10.4, -8.7, 26)):       # brown chimneys
        m.box(x, y, 19, 1.5, 1.9, h - 19, BROWN)
        m.box(x, y, h - .7, 1.9, 2.3, .45, TRIM)
        m.box(x, y, h - .25, 1.3, 1.7, .35, DARK)
    # Flagpole.
    m.beam((-7.6, -4.7, ROOF), (-7.6, -4.7, 30.6), .09, "e4e4df", 5 if m.detail else 3)
    for a, b, tint in ((0, .5, "c8372d"), (.5, 1.5, "f0eee8"), (1.5, 2, "c8372d")):
        p = [(-7.6 + a, -4.7, 29.1), (-7.6 + b, -4.7, 29.1), (-7.6 + b, -4.7, 30.4), (-7.6 + a, -4.7, 30.4)]
        m.quad(*p, tint)
        m.quad(*p[::-1], tint)


def pavilion(m):
    """The southwest pavilion: canted below, square and corbelled above."""
    e, c = -11.2, 1.7
    canted = [(WEST, SOUTH), (WEST, PORCH + c), (WEST + c, PORCH), (e - c, PORCH), (e, PORCH + c), (e, SOUTH)]
    ring = canted
    for a, b in zip(ring, ring[1:]):
        for z, h, t in ((0, BAND, BROWN), (BAND, THIRD, BUFF)):
            m.quad((*a, z), (*b, z), (*b, h), (*a, h), t)
        w = m.wall(a, b)
        w.box(w.length / 2, BAND, w.length, .3, .32, TRIM)
        if m.detail:
            w.box(w.length / 2, 0, w.length, .36, BASE - .2, BROWN)
    square = [(WEST, SOUTH), (WEST, PORCH), (e, PORCH), (e, SOUTH)]
    m.cap([(WEST, SOUTH), (e, SOUTH), (e, PORCH), (WEST, PORCH)][::-1], THIRD, DARK)
    for a, b in zip(square, square[1:]):
        m.quad((*a, THIRD), (*b, THIRD), (*b, EAVE), (*a, EAVE), BUFF)
        w = m.wall(a, b)
        w.box(w.length / 2, THIRD, w.length, .3, .5, TRIM)
    for x, side in ((WEST, 1), (e, -1)):         # stepped stone corbels
        for k in range(3):
            m.box(x + side * (.35 + .15 * k), PORCH + .35 + .15 * k, THIRD - .5 * (k + 1), .7 - .1 * k, .7 - .1 * k, .5, TRIM)
    w = m.wall((WEST + c, PORCH), (e - c, PORCH))
    s = w.length / 2
    group(m, w, s, 2.9, 2, 1.55, 3.4, .9)
    group(m, w, s, 9.5, 2, 1.5, 3.1, .8)
    for a, b in ((canted[1], canted[2]), (canted[3], canted[4])):
        w = m.wall(a, b)
        group(m, w, w.length / 2, 2.9, 1, 1.25, 3.4)
        group(m, w, w.length / 2, 9.5, 1, 1.25, 3.1)
    w = m.wall((WEST, PORCH), (e, PORCH))
    s = w.length / 2
    gable(m, w, s, s - .1, 24.6, 13)
    triplet(m, w, s, 14.6, 1.45, 3.0)
    pinnacle(m, WEST + .1, PORCH + .1, top=24)
    pinnacle(m, e - .1, PORCH + .1, top=24)
    # A second gable just behind, falling to a pinnacle beside the porch.
    y = -14.5
    m.quad((e, y, 0), (-6.95, y, 0), (-6.95, y, BAND), (e, y, BAND), BROWN)
    m.quad((e, y, BAND), (-6.95, y, BAND), (-6.95, y, EAVE), (e, y, EAVE), BUFF)
    m.quad((-6.95, y, 0), (-6.95, SOUTH, 0), (-6.95, SOUTH, EAVE), (-6.95, y, EAVE), BUFF)
    w = m.wall((-17.4, y), (-6.95, y))
    gable(m, w, 5.22, 5.2, 24.3, 11, knob=False)
    near = w.length - 2.1
    courses(m, w, start=6.2)
    group(m, w, near, 2.9, 1, 1.5, 3.4)
    group(m, w, near, 9.5, 2, 1.1, 3.1)
    triplet(m, w, near, 14.7, .72, 1.9, gap=.3)
    pinnacle(m, -7.0, y + .1, top=23.4)


def recess(m):
    """The slim gabled bay between the pavilion and the tower."""
    y = -13.3
    a, b = -4.6, 1.2
    m.quad((a, y, 0), (b, y, 0), (b, y, EAVE), (a, y, EAVE), BUFF)
    m.quad((b, y, 0), (b, SOUTH, 0), (b, SOUTH, EAVE), (b, y, EAVE), BUFF)
    m.quad((a, SOUTH, 0), (a, y, 0), (a, y, EAVE), (a, SOUTH, EAVE), BUFF)
    w = m.wall((a, y), (b, y))
    gable(m, w, 2.9, 2.9, 22.7, 7.5, knob=False, slits=False)
    fan_top = 15.0
    w.arch(2.9, fan_top - .4, 4.1, 4.4, TRIM, .16, 12 if m.detail else 6)
    for d in (-.75, .75):
        pane(m, w, 2.9 + d, fan_top, 1.2, 2.1, out=.21)
    pane(m, w, 2.9, fan_top + 2.25, 2.7, 1.3, True, .21, PANE)
    w.panel(2.9, 13.35, 4.4, .9, PALE, .1)
    if m.detail:                                 # plain leaf-like relief, no copied carving
        for i in range(9):
            w.box(1.1 + i * .45, 13.6, .22, .1, .38, "aa9672", out=.1)
    group(m, w, 2.9, 9.5, 3, 1.05, 2.9)
    for x in (a, b):
        m.box(x, y - .05, 9, .55, .5, 9.2, TRIM)


def porch(m):
    """South entrance: one broad arch in a projecting single-storey front."""
    w0, w1 = -6.95, 11.95
    cx, half, spring, top = -1.4, 3.05, 3.8, 8.0
    n = 18 if m.detail else 9
    y, back = PORCH, PORCH + 2.6
    for a, b in ((w0, cx - half), (cx + half, w1)):
        m.quad((a, y, 0), (b, y, 0), (b, y, top), (a, y, top), BROWN)
    arc = [(cx + half * cos(pi * i / n), spring + half * sin(pi * i / n)) for i in range(n + 1)]
    for (a, za), (b, zb) in zip(arc, arc[1:]):
        m.quad((b, y, zb), (a, y, za), (a, y, top), (b, y, top), BROWN)
        m.quad((a, y, za), (b, y, zb), (b, back, zb), (a, back, za), TRIM)
    for r, d, tint in ((half + .95, .16, TRIM), (half + .3, .26, STEP)):
        for i in range(n):                       # moulded arch rings
            p, q = pi * i / n, pi * (i + 1) / n
            inner = half if r < half + .5 else half + .28
            m.quad((cx + r * cos(q), y - d, spring + r * sin(q)), (cx + inner * cos(q), y - d, spring + inner * sin(q)),
                   (cx + inner * cos(p), y - d, spring + inner * sin(p)), (cx + r * cos(p), y - d, spring + r * sin(p)), tint)
    for side in (-1, 1):
        x = cx + side * half
        p = [(x, y, BASE), (x, back, BASE), (x, back, spring), (x, y, spring)]
        m.quad(*(p if side < 0 else p[::-1]), TRIM)
        m.box(cx + side * (half + .55), y - .1, 0, 1.15, .7, spring - .1, BROWN)
        m.box(cx + side * (half + .55), y - .1, spring - .1, 1.35, .85, .35, TRIM)
        # Patterned spandrel framed by a slim shaft.
        w = m.wall((w0, y), (w1, y))
        s = cx - w0 + side * (half + 1.62)
        w.panel(s, spring + .5, .95, 2.6, PALE, .06)
        if m.detail:
            for i in range(6):
                for j in range(2):
                    if (i + j) % 2:
                        w.panel(s - .24 + .48 * j, spring + .55 + i * .42, .46, .38, TRIM, .09)
            m.column(cx + side * (half + 2.3), y - .1, 1.6, .16, top - 1.8, TRIM, 6)
    m.quad((cx - half, y, BASE), (cx + half, y, BASE), (cx + half, back, BASE), (cx - half, back, BASE), STEP)
    w = m.wall((cx - half, back), (cx + half, back))
    w.arch(half, BASE, 2 * half, spring + half - BASE, DARK, 0, n)
    w.panel(half, BASE, 1.9, 3, "8a5330", .06)
    w.panel(half, BASE + 3.2, 1.9, .8, LAMP, .06)
    for d in (-1.75, 1.75):
        w.panel(half + d, BASE + .8, .75, 2.2, LAMP, .06)
    if m.detail:
        w.panel(half, BASE, .07, 3, DARK, .08)
        for d in (-1.15, 1.15):
            m.box(cx + d, back - .1, BASE, .22, .2, 4.2, TRIM)
    m.beam((cx, y + 1.2, 6.5), (cx, y + 1.2, 5.6), .03, IRON, 3)
    m.box(cx, y + 1.2, 5.1, .36, .36, .5, warm("e8c88f"))
    m.light(cx, y + .6, 4.6, 5, "ffc27c")
    # East half of the porch front, below the tower.
    w = m.wall((w0, y), (w1, y))
    group(m, w, 14.6, 2.9, 2, 1.45, 3.4, .55)
    if m.detail:
        for a, b in ((0, cx - half - w0 - 1.1), (cx + half - w0 + 1.1, w.length)):
            w.box((a + b) / 2, 0, b - a, .36, BASE - .2, BROWN)
    # Flat terrace with a low stone parapet.
    m.quad((w0, y, top), (w1, y, top), (w1, SOUTH, top), (w0, SOUTH, top), "a8a49b")
    for side, x in ((-1, w0), (1, w1)):
        p = [(x, y, 0), (x, SOUTH, 0), (x, SOUTH, top), (x, y, top)]
        m.quad(*(p if side > 0 else p[::-1]), BROWN)
        m.box(x, (y + SOUTH) / 2, top - .3, .4, SOUTH - y, 1.1, TRIM)
    m.box((w0 + w1) / 2, y, top - .3, w1 - w0 + .4, .5, 1.1, TRIM)
    if m.detail:
        m.box((w0 + w1) / 2, y - .08, top - .42, w1 - w0 + .5, .5, .14, DARK)
    # Entrance steps with sloping stone cheeks.
    n = 10 if m.detail else 4
    for i in range(n):
        d = 3.9 * (i + 1) / n
        m.box(cx, y - d / 2, 0, 5.5, d, BASE * (1 - i / n), STEP, bottom=False)
    for side in (-1, 1):
        x = cx + side * 2.95
        a, b = y - .4, y - 4.1
        for u, flip in ((x - .27, 0), (x + .27, 1)):
            p = [(u, a, 0), (u, b, 0), (u, b, .4), (u, a, 2.1)]
            m.quad(*(p[::-1] if flip else p), TRIM)
        m.quad((x - .27, b, .4), (x + .27, b, .4), (x + .27, a, 2.1), (x - .27, a, 2.1), STEP)
        m.quad((x - .27, b, 0), (x + .27, b, 0), (x + .27, b, .4), (x - .27, b, .4), TRIM)
    if m.detail:
        for x in (cx + .2, cx + .5):
            m.beam((x, y - .2, BASE + .9), (x, y - 3.9, .95), .04, IRON, 4)
            for k in range(4):
                t = k / 3
                m.beam((x, y - .2 - 3.7 * t, 1.6 - 1.55 * t), (x, y - .2 - 3.7 * t, 2.7 - 1.75 * t), .03, IRON, 3)


def tower(m):
    """The square entrance tower with round corner turrets and a tiled spire."""
    x, y, h = 7.1, -10.7, 3.9
    ring = [(x - h, y - h), (x + h, y - h), (x + h, y + h), (x - h, y + h)]
    m.prism(ring, 7.5, 31.6, BUFF, cap=DECK)
    n = 9 if m.detail else 5
    for cx, cy in ring:
        m.column(cx, cy, 7.5, 1.12, 27.3, BUFF, n, cap=False)
        if m.detail:
            m.lathe(cx, cy, [(1.12, 34.5), (1.34, 34.9), (.24, 38.7), (.3, 39.4), (.02, 39.6)], TRIM, n)
        else:
            m.column(cx, cy, 34.8, 1.34, 4.8, TRIM, n, .12, cap=False)
        for z in (8.3, 13.2, 16.8, 20.6, 24.6, 28.4, 31.9) if m.detail else (13.2, 20.6, 28.4):
            m.column(cx, cy, z, 1.24, .32, TRIM, n, cap=TRIM if m.detail else False)
    for k, w in enumerate(m.walls(ring)):
        s = h
        for z in (13.2, 20.6, 28.0):
            w.box(s, z, 2 * h, .4, .4, TRIM)
        if k in (0, 1, 3):
            if not k:
                group(m, w, s, 9.5, 3, 1.15, 3.1)
            # Tall arched stage with narrow side lights.
            w.arch(s, 15.4, 3.7, 10.2, TRIM, .1, 12 if m.detail else 6)
            pane(m, w, s, 15.7, 2.5, 4.4, out=.16)
            w.arch(s, 20.9, 2.5, 3.9, DARK, .16, 10 if m.detail else 5)
            for d in (-2.3, 2.3):
                pane(m, w, s + d, 15.7, .65, 6.6, True, .14)
            if m.detail:
                w.box(s, 20.4, 3.0, .4, .3, TRIM)
                for d in (-1.45, 1.45):
                    a = w.xy(s + d, .22)
                    m.column(*a, 15.2, .2, 7.4, TRIM, 6)
        # Belfry openings under a gablet that breaks into the spire.
        w.box(s, 28.0, 4.6, 1.1, .5, TRIM)
        w.box(s, 28.5, 4.1, .5, 4.2, TRIM)
        for d in (-1.1, 0, 1.1):
            w.arch(s + d, 29, .72, 3.0, "33363a", .29, 8 if m.detail else 4)
        gable(m, w, s, 2.35, 37.2, 3.1, low=32.4, out=.3, knob=False, slits=False, closed=False)
        w.box(s, 37.1, .34, .34, 1.4, TRIM)
        c = w.pt(s, 34.4, .36)
        k = 9 if m.detail else 4
        for i in range(k):
            a, b = tau * i / k, tau * (i + 1) / k
            m.tri(c, w.pt(s + .5 * cos(a), 34.4 + .5 * sin(a), .36), w.pt(s + .5 * cos(b), 34.4 + .5 * sin(b), .36), PANE)
        for d in (-2.75, 2.75):
            w.box(s + d, 31, 1.2, .6, .75, CORNICE)
    q = 8
    p = pi / 8
    rings = [(4.25, 31.6), (2.55, 37.2), (.42, 44.6)]
    for (r0, z0), (r1, z1) in zip(rings, rings[1:]):
        m.prism(circle(x, y, r0, q, p), z0, z1, TILE, cap=False, roof=circle(x, y, r1, q, p))
    if m.detail:
        for i in range(q):
            a = p + tau * i / q
            pts = [(x + r * cos(a), y + r * sin(a), z) for r, z in rings]
            m.rail(pts, .09, "9d452d", 4)
    k = 8 if m.detail else 5
    # Copper cap and a plain abstract finial.
    m.lathe(x, y, [(.52, 44.4), (.3, 45.7), (.42, 45.8), (.2, 46.3), (.5, 46.9), (.32, 47.5), (.02, 48)], COPPER, k)


def drum(m, x, y, r, a0, a1, n, z, top, tint):
    p = [(x + r * cos(a0 + (a1 - a0) * i / n), y + r * sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]
    for a, b in zip(p, p[1:]):
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)
    return [m.wall(a, b) for a, b in zip(p, p[1:])]


def east_tower(m):
    """Octagonal tower over a round, three-arched porch facing the lawn."""
    x, y, r = 20.3, .8, 3.75
    ring = circle(x, y, r, 8, pi / 8)
    m.prism(ring, 7.6, 21.2, BUFF, cap=False)
    m.prism(ring, 21.2, 25, "4a4038" if m.detail else "8f8269", cap=False)
    for w in m.walls(ring):
        s = w.length / 2
        cx, cy = w.xy(s)
        w.box(s, 21, w.length + .1, .5, .4, TRIM)
        w.box(s, 24.7, w.length + .3, .6, .75, CORNICE)
        if cx > EAST - 1.2:
            w.panel(s, 8.6, 2.5, 8.2, TRIM, .04)
            pane(m, w, s, 9.4, 1.5, 3.0, out=.1)
            w.panel(s, 12.95, 1.9, 1.2, PALE, .1)
            w.arch(s, 14.4, 2.5, 5.7, TRIM, .07, 10 if m.detail else 5)
            pane(m, w, s, 14.7, 1.6, 4.5, True, .12)
            if m.detail:
                for i in range(5):
                    w.box(s - .6 + i * .3, 13.35, .15, .08, .4, "aa9672", out=.1)
        for i in range(5 if m.detail else 0):    # timber louvre posts
            w.panel(s + (i - 2) * .46, 21.4, .24, 3.3, PALE, .1)
    n = 7 if m.detail else 3
    for cx, cy in ring:
        if not m.detail:
            m.column(cx, cy, 20.4, .5, 6, BUFF, n, cap=False)
            m.column(cx, cy, 26.4, .62, 2.8, TRIM, n, .06, cap=False)
            continue
        m.lathe(cx, cy, [(.1, 20), (.44, 20.9)], TRIM, n)
        m.column(cx, cy, 20.9, .44, 5.5, BUFF, n, cap=False)
        m.lathe(cx, cy, [(.44, 26.2), (.58, 26.5), (.12, 28.9), (.02, 29.2)], TRIM, n)
    roof = [(4.05, 25.4), (.4, 37.4)]
    m.prism(circle(x, y, 4.05, 8, pi / 8), 25.4, 37.4, TILE, cap=False, roof=circle(x, y, .4, 8, pi / 8))
    if m.detail:
        for i in range(8):
            a = pi / 8 + tau * i / 8
            m.beam(*[(x + q * cos(a), y + q * sin(a), z) for q, z in roof], .09, "9d452d", 4)
    m.lathe(x, y, [(.52, 37.2), (.12, 39.0), (.02, 39.6)], COPPER, n)
    # Porch: three arches between stout columns.
    R, spring, top = 4.62, 4.3, 7.4
    half, n = pi / 8.2, 8 if m.detail else 4
    centres = [-pi / 3.3, 0, pi / 3.3]
    p = lambda a, z, q=R: (x + q * cos(a), y + q * sin(a), z)
    rise = R * half
    marks = [-pi / 2]
    for c in centres:
        marks += [c - half, c + half]
    marks.append(pi / 2)
    for a, b in zip(marks[::2], marks[1::2]):    # solid stone above each pier
        m.quad(p(a, spring), p(b, spring), p(b, top), p(a, top), BROWN)
        mid = (a + b) / 2
        cx, cy, _ = p(mid, 0, R - .25)
        m.column(cx, cy, 0, .85, BASE + .5, TRIM, n)
        m.column(cx, cy, BASE + .5, .5, spring - BASE - .5, STEP, n, cap=False)
        if m.detail:
            m.column(cx, cy, spring - .35, .55, .4, TRIM, n, .85)
    for c in centres:
        arc = [(c - half * cos(pi * i / n), spring + rise * sin(pi * i / n)) for i in range(n + 1)]
        for (a, za), (b, zb) in zip(arc, arc[1:]):
            m.quad(p(a, za), p(b, zb), p(b, top), p(a, top), BROWN)
            m.quad(p(b, zb), p(a, za), p(a, za, R - .7), p(b, zb, R - .7), TRIM)
        if m.detail:
            for (a, za), (b, zb) in zip(arc, arc[1:]):
                m.quad(p(a, za, R + .08), p(b, zb, R + .08), p(b, zb + .42, R + .08), p(a, za + .42, R + .08), TRIM)
    w = m.wall((EAST + .02, y - 3.6), (EAST + .02, y + 3.6))
    w.panel(3.6, BASE, 7.2, 5.4, DARK, .02)
    w.panel(3.6, BASE, 1.9, 2.9, "99602f", .08)
    w.panel(3.6, BASE + 3.05, 1.9, .7, LAMP, .08)
    m.light(x + 2.6, y, 5, 4.5, "ffc27c")
    disc = [(x, y - R)] + [p(-pi / 2 + pi * i / 10, 0)[:2] for i in range(1, 10)] + [(x, y + R)]
    m.cap(disc, BASE, STEP)
    m.cap(disc[::-1], top - .5, DARK)
    m.cap(disc, top + .3, "a8a49b")
    k = 12 if m.detail else 6
    drum(m, x, y, R + .12, -pi / 2, pi / 2, k, top, top + 1.25, TRIM)
    for i in range(k):
        a, b = -pi / 2 + pi * i / k, -pi / 2 + pi * (i + 1) / k
        m.quad(p(a, top + 1.25, R + .12), p(b, top + 1.25, R + .12), p(b, top + 1.25, R - .3), p(a, top + 1.25, R - .3), TRIM)
        m.quad(p(b, top + .3, R - .3), p(a, top + .3, R - .3), p(a, top + 1.25, R - .3), p(b, top + 1.25, R - .3), TRIM)
        if m.detail:
            w = m.wall(p(a, 0, R + .12)[:2], p(b, 0, R + .12)[:2])
            for d in (.28, .75):
                w.panel(w.length * d, top + .5, .3, .4, "3f2a25", .03)
    n = 7 if m.detail else 2
    for i in range(n):
        q = R + .1 + 2.7 * (i + 1) / n
        z = BASE * (1 - i / n)
        ring = [(x, y - q)] + [p(-pi / 2 + pi * j / 12, 0, q)[:2] for j in range(1, 12, 1 if m.detail else 2)] + [(x, y + q)]
        m.prism(ring, 0, z, STEP)


def south_east(m):
    w = m.wall((11.95, SOUTH), (EAST, SOUTH))
    s = w.length / 2 + .1
    courses(m, w)
    group(m, w, s, 2.9, 3, 1.35, 3.4, .5)
    w.panel(s, 8.6, 5.9, 6.0, TRIM, .05)
    for i in range(3):
        pane(m, w, s + (i - 1) * 1.85, 9.4, 1.45, 3.2)
        w.panel(s + (i - 1) * 1.85, 13.3, 1.4, .85, PALE, .14)
    gable(m, w, s, 4.2, 23.9, 8)
    fan(m, w, s, 14.8, 2.75)
    pinnacle(m, EAST - .05, SOUTH + .05, top=23.4)


def east(m):
    w = m.wall((EAST, SOUTH), (EAST, NORTH))
    courses(m, w, end=9.2)
    courses(m, w, start=17.7)
    # Arched dormer south of the tower.
    s = 5.6
    gable(m, w, s, 2.8, 22.6, 7, knob=False, slits=False)
    w.arch(s, 14.2, 4.6, 6.0, TRIM, .15, 12 if m.detail else 6)
    for d in (-1.2, 0, 1.2):
        pane(m, w, s + d, 14.7, .9, 2.4, out=.2)
    pane(m, w, s, 17.35, 3.0, 1.55, True, .2, PANE)
    w.box(s, 14.0, 5.3, .7, .45, TRIM)
    group(m, w, s, 9.5, 3, 1.25, 3.1, .5)
    group(m, w, s, 2.9, 3, 1.25, 3.4, .5)
    # Broad north gable with a half-round window.
    s = 23.4
    gable(m, w, s, 5.4, 24.4, 9)
    fan(m, w, s, 15.0, 2.6)
    group(m, w, s, 9.5, 3, 1.45, 3.1, .55)
    group(m, w, s, 2.9, 4, 1.3, 3.4, .55)
    if m.detail:
        for d in (-3, 0, 3):
            w.panel(s + d, .35, 1.6, 1.05, "34302e", .23)
    cornice(m, w, [(1, 2.8), (8.4, 9.9), (17.2, 18)])
    pinnacle(m, EAST - .05, 5.5, top=23.2)
    pinnacle(m, EAST - .05, NORTH - .05, top=23.4)


def north(m):
    """Rear wall. No clear street photograph was found, so openings are typical."""
    w = m.wall((EAST, NORTH), (WEST, NORTH))
    ax = EAST + 1.4                              # wall position of the apse centre
    courses(m, w, end=ax - 6)
    courses(m, w, start=ax + 6)
    for s, half, apex in ((4.6, 2.9, 22.7), (11.6, 2.9, 22.7), (36.2, 3.6, 23.2)):
        gable(m, w, s, half, apex, 7, knob=False, slits=False)
        w.arch(s, 14.2, 3.9, 5.2, TRIM, .15, 10 if m.detail else 5)
        for d in (-.75, .75):
            pane(m, w, s + d, 14.7, 1.15, 3.2, out=.2)
        group(m, w, s, 9.5, 3, 1.1, 3.1, .45)
        group(m, w, s, 2.9, 2, 1.3, 3.4, .6)
    group(m, w, 30.6, 9.5, 2, 1.1, 3.1)
    group(m, w, 30.6, 2.9, 2, 1.1, 3.4)
    cornice(m, w, [(1, 1.7), (7.5, 8.7), (14.5, 16.2), (28.3, 32.6), (39.8, 40.6)])
    pinnacle(m, WEST + .05, NORTH - .05, top=23.4)
    # Chapel apse under a half cone of slate.
    x, y, r = -1.4, 15.7, 6.2
    k = 11
    lower = drum(m, x, y, r, 0, pi, k, 0, BAND, BROWN)
    upper = drum(m, x, y, r, 0, pi, k, BAND, 17.6, BUFF)
    drum(m, x, y, r + .14, 0, pi, k, BAND, BAND + .35, TRIM)
    drum(m, x, y, r + .14, 0, pi, k, 10, 10.35, TRIM)
    drum(m, x, y, r + .3, 0, pi, k, 17.0, 17.85, CORNICE)
    for i, (a, b) in enumerate(zip(lower, upper)):
        s = a.length / 2
        if i % 2:
            group(m, a, s, 2.9, 1, 1.2, 3.4)
            b.arch(s, 10.4, 1.72, 5.6, TRIM, .05, 10 if m.detail else 5)
            pane(m, b, s, 10.7, 1.2, 4.9, True, .1)
        elif m.detail:                           # chequered stone between the windows
            for q in range(8):
                b.panel(s + (.4 if q % 2 else -.4), 13.2 + q * .45, .7, .42, TRIM, .04)
    rim = [(x + (r + .4) * cos(pi * i / k), y + (r + .4) * sin(pi * i / k), 17.8) for i in range(k + 1)]
    tip = (x, 12.4, 24)
    for a, b in zip([(x + r + .4, 11, 17.8)] + rim, rim + [(x - r - .4, 11, 17.8)]):
        m.tri(a, b, tip, SLATE)
    m.beam(tip, (x, 12.4, 25.7), .1, COPPER, 5)
    m.beam((x - .5, 12.4, 25.1), (x + .5, 12.4, 25.1), .09, COPPER, 4)


def west(m):
    w = m.wall((WEST, NORTH), (WEST, PORCH))
    courses(m, w, end=29)
    # North dormer, broad middle gable, south dormer.
    for s, half, apex in ((4.6, 2.5, 22.4), (26.6, 2.5, 22.6)):
        gable(m, w, s, half, apex, 7.5, knob=False, slits=False)
        w.arch(s, 14.0, 3.5, 5.6, TRIM, .15, 10 if m.detail else 5)
        for d in (-.65, .65):
            pane(m, w, s + d, 14.5, 1.0, 3.5, out=.2)
        w.box(s, 13.8, 4.4, .7, .4, TRIM)
        group(m, w, s, 9.5, 3, 1.05, 3.1, .45)
        group(m, w, s, 2.9, 3, 1.05, 3.4, .45)
    s = 15.6
    gable(m, w, s, 5.2, 24.2, 9)
    triplet(m, w, s, 14.8, 1.0, 2.6, 5, .3)
    cornice(m, w, [(1, 2.1), (7.1, 10.4), (20.8, 24.1), (29.1, 31.6)])
    # Shallow bow window with a stone balustrade.
    y = NORTH - s
    span = pi * .36
    bays = drum(m, WEST + 2.1, y, 4.3, pi - span, pi + span, 7, 0, BAND, BROWN)
    drum(m, WEST + 2.1, y, 4.3, pi - span, pi + span, 7, BAND, 13.2, BUFF)
    drum(m, WEST + 2.1, y, 4.42, pi - span, pi + span, 7, BAND, BAND + .35, TRIM)
    drum(m, WEST + 2.1, y, 4.5, pi - span, pi + span, 7, 12.7, 13.3, TRIM)
    disc = [(WEST + 2.1 + 4.5 * cos(pi - span + 2 * span * i / 7), y + 4.5 * sin(pi - span + 2 * span * i / 7)) for i in range(8)]
    m.cap(disc, 13.3, "a8a49b")
    for a, b in zip(disc, disc[1:]):
        m.beam((*a, 14.25), (*b, 14.25), .16, TRIM, 4)
        for i in range(4 if m.detail else 1):
            t = (i + .5) / (4 if m.detail else 1)
            m.column(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, 13.3, .12, .9, TRIM, 5 if m.detail else 3, cap=False)
    for i, b in enumerate(bays):
        if i % 2:
            group(m, b, b.length / 2, 2.9, 1, 1.0, 3.4, .1)
            group(m, b, b.length / 2, 9.4, 1, 1.0, 2.8, .1)


def planting(m):
    if not m.detail:
        return
    for i, x in enumerate((-19.6, -17.7, -15.8, -13.7, -11.9, -9.8, -7.8, 4.2, 6.1, 8, 10)):
        m.dome(x, PORCH - 1.4 - .3 * sin(i * 2), 0, .8, .85 + .2 * cos(i), leaf("5b7644"), 6, 2)
    for i, x in enumerate((13.4, 15.4, 17.4, 19.3)):
        m.dome(x, SOUTH - 1.4, 0, .85, 1 + .2 * sin(i), leaf("66804a"), 6, 2)


def build(m):
    shell(m, [(WEST, SOUTH), (EAST, SOUTH), (EAST, NORTH), (WEST, NORTH)])
    main_roof(m)
    pavilion(m)
    recess(m)
    porch(m)
    tower(m)
    south_east(m)
    east(m)
    east_tower(m)
    north(m)
    west(m)
    planting(m)
