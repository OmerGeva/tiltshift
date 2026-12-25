"""Seattle National Bank Building, 1890-92, now the Interurban Building.

Yesler Way is on the negative Y side and Occidental Way on the positive X side.
The rounded bank corner is between them. Ledge, roof and wall positions follow
the 2021 federal lidar. Bay widths and openings are judged by eye.
"""
from math import cos, pi, radians, sin

from art import ashlar, brick, glass, metal, warm, washed

PLACE = dict(
    name="Seattle National Bank Building",
    at=[-122.33247727, 47.60146525],
    angle=180,
    group="attraction",
    view=[2, -1, 12.5, 19.0, 60, 140],
    detail=60,
    replace=[[[-16.98, -18.38], [13.28, -18.38], [15.9, -17.3], [16.98, -14.68], [16.98, 18.38], [-16.98, 18.38]]],
    lot=dict(ground=[-17.0, -19.4, 18.0, 19.3], surface="plaza"),
)

BRICK = brick("9b5040")
DEEP = brick("793d32")
COMMON = brick("93604f")
STONE = ashlar("b67c66")
CARVED = "a9664e"
BASE = ashlar("8e8473")
FRAME = "35424a"
PANE = glass("33434d")
LAMP = warm("33434d")
SHOP = warm("4a5254")
ROOF = "b9b6ae"
LOW = "a5a39c"
PLANT = metal("c4c0b2")
DARK = "4b4e50"

W, E, N, S = 16.98, -16.98, -18.38, 18.38     # street and alley walls
R = 3.7                                      # rounded corner
CX, CY = W - R, N + R
BELT1, BELT2, BELT3 = 11.6, 15.9, 24.1       # tops of the measured ledges
CORNICE, TOP = 27.75, 29.08
DECK = 28.0
LOWER = 11.7
DEPTH = .5

# (centre, bay width, windows), counted from the alley
A, B = 4.08, 5.58
YESLER = [(.1 + A * .5, A, 2), (.1 + A * 1.5, A, 2), (.1 + A * 2 + B / 2, B, 3)] + [
    (.1 + A * 2 + B + A * (i + .5), A, 2) for i in range(4)]
C = 3.84
OCCIDENTAL = [(.1 + C * (i + .5), C, 2) for i in range(8)] + [(.1 + C * 8 + 1.12, 2.24, 1)]
# (centre, opening) of the ground arcade: single and double bays
YARCH = [(s, 4.0 if n == 3 else 2.95) for s, _, n in YESLER]
OARCH = [(.1 + C * .5, 2.75), (.1 + C * 1.5, 2.75), (.1 + C * 3, 5.7), (.1 + C * 5, 5.7),
         (.1 + C * 6.5, 2.75), (.1 + C * 7.5, 2.75), (.1 + C * 8 + 1.12, 1.3)]


def arc(degrees, out=0.):
    a = radians(degrees - 90)
    return CX + (R + out) * cos(a), CY + (R + out) * sin(a)


def path(out=0., inner=False, steps=8):
    """The two street fronts and the corner, from the alley to the south end."""
    end = 0 if inner else out
    return [(E - end, N - out)] + [arc(90 * i / steps, out) for i in range(steps + 1)] + [(W + out, S + end)]


def band(m, z0, z1, out, tint, under=True):
    """A projecting course that turns the rounded corner in one piece."""
    n = 8 if m.detail else 5
    face, back = path(out, steps=n), path(-.1, True, n)
    for a, b, c, d in zip(face, face[1:], back, back[1:]):
        m.quad((*a, z0), (*b, z0), (*b, z1), (*a, z1), tint)
        m.quad((*a, z1), (*b, z1), (*d, z1), (*c, z1), tint)
        if under and m.detail:
            m.quad((*c, z0), (*d, z0), (*b, z0), (*a, z0), tint)
    for a, c, turn in ((face[0], back[0], 1), (face[-1], back[-1], 0)):
        p, q = (c, a) if turn else (a, c)
        m.quad((*p, z0), (*q, z0), (*q, z1), (*p, z1), tint)


def curve(s, z, r, n):
    return [(s + r * cos(pi * i / n), z + r * sin(pi * i / n)) for i in range(n + 1)]


def skin(m, w, z0, z1, openings, tint, reveal=DEEP, depth=DEPTH, n=6):
    """A wall face with real openings, returned to the glass line up close."""
    if not m.detail:
        w.panel(w.length / 2, z0, w.length, z1 - z0, tint, 0)
        return
    at = 0
    for s, width, sill, head, round_ in openings:
        a, b = s - width / 2, s + width / 2
        if a > at + .001:
            w.panel((a + at) / 2, z0, a - at, z1 - z0, tint, 0)
        at = b
        if sill > z0:
            w.panel(s, z0, width, sill - z0, tint, 0)
        spring = head - width / 2 if round_ else head
        if round_:
            ring = curve(s, spring, width / 2, n)
        else:
            ring = [(b, head), (a, head)]
        for (p, zp), (q, zq) in zip(ring, ring[1:]):
            m.quad(w.pt(q, zq), w.pt(p, zp), w.pt(p, z1), w.pt(q, z1), tint)
            if round_:                       # the camera never sees a flat head
                m.quad(w.pt(p, zp, -depth), w.pt(p, zp), w.pt(q, zq), w.pt(q, zq, -depth), reveal)
        if m.detail:
            m.quad(w.pt(a, sill), w.pt(a, sill, -depth), w.pt(a, spring, -depth), w.pt(a, spring), reveal)
            m.quad(w.pt(b, sill, -depth), w.pt(b, sill), w.pt(b, spring), w.pt(b, spring, -depth), reveal)
            m.quad(w.pt(a, sill), w.pt(b, sill), w.pt(b, sill, -depth), w.pt(a, sill, -depth), reveal)
    if w.length > at + .001:
        w.panel((w.length + at) / 2, z0, w.length - at, z1 - z0, tint, 0)


def back(m, depth=DEPTH):
    """Glass line. The overview lays the glass on a flat wall instead."""
    return -depth if m.detail else .03


def pane(m, w, s, z, width, h, lit, round_=False, depth=DEPTH):
    out = back(m, depth)
    if round_:
        w.arch(s, z, width, h, LAMP if lit else PANE, out, 6 if m.detail else 4)
    else:
        w.panel(s, z, width, h, LAMP if lit else PANE, out)
    if m.detail:
        w.panel(s, z + h * .48, width, .09, FRAME, out + .04)


def spandrel(m, w, s, width, front, glass_line):
    """Brick between the tall windows, with a ledge back to the glass above."""
    w.panel(s, 18.55, width, 1.35, DEEP, back(m, front))
    if m.detail:
        a, b = s - width / 2, s + width / 2
        m.quad(w.pt(a, 19.9, -front), w.pt(b, 19.9, -front),
               w.pt(b, 19.9, -glass_line), w.pt(a, 19.9, -glass_line), DEEP)


def busy(face, floor, i):
    return (face * 37 + floor * 23 + i * 41 + floor * i * 17 + i * i * 13) % 31 < 7


def hood(m, w, s, z, r, width, tint, n=10, out=.09):
    """A raised ring over an arch."""
    if not m.detail:
        return
    inner, outer = curve(s, z, r, n), curve(s, z, r + width, n)
    for (a, za), (b, zb), (c, zc), (d, zd) in zip(inner, inner[1:], outer, outer[1:]):
        m.quad(w.pt(b, zb, out), w.pt(a, za, out), w.pt(c, zc, out), w.pt(d, zd, out), tint)
        if width > .18:
            m.quad(w.pt(d, zd, out), w.pt(c, zc, out), w.pt(c, zc), w.pt(d, zd), tint)


def lug(m, w, s, z, width, depth, h, tint, out):
    """A small block tucked under a ledge, without its hidden top and bottom."""
    m.box(*w.xy(s, out), z, width, depth, h, tint, w.angle, False, False)


def shaft(m, w, s, z, h, r=.13, out=.0, tint=STONE):
    """Engaged column with a block capital."""
    if m.detail:
        m.column(*w.xy(s, out), z, r, h - .3, tint, 5, cap=False)
        lug(m, w, s, z + h - .3, r * 2.9, r * 2.9, .3, CARVED, out)


def spots(s, n, step=1.55):
    return [s + (i - (n - 1) / 2) * step for i in range(n)]


def front(m, w, face, bays):
    """Storeys three to six of one street front."""
    third, tall, sixth = [], [], []
    k = 0
    for s, bay, n in bays:
        for t in spots(s, n):
            third.append((t, 1.12, 11.8, 14.6, True))
            tall.append((t, 1.12, 16.1, 22.5, True))
            sixth.append((t, 1.12, 24.35, 26.45, False))
            pane(m, w, t, 11.8, 1.12, 2.8, busy(face, 3, k), True)
            pane(m, w, t, 16.1, 1.12, 2.45, busy(face, 4, k))
            spandrel(m, w, t, 1.12, .3, DEPTH)
            pane(m, w, t, 19.9, 1.12, 2.6, busy(face, 5, k), True)
            pane(m, w, t, 24.35, 1.12, 2.1, busy(face, 6, k))
            hood(m, w, t, 14.04, .6, .17, STONE, 6)
            hood(m, w, t, 21.94, .6, .17, STONE, 6)
            k += 1
        for t in spots(s, n - 1):
            shaft(m, w, t, 11.75, 2.35)
            shaft(m, w, t, 16.0, 6.0)
            shaft(m, w, t, 24.3, 2.2)
        if m.detail and n > 1:
            # dentils under the head of each tall recess
            for i in range(n * 2):
                lug(m, w, s + (i - (n * 2 - 1) / 2) * .75, 23.12, .3, .16, .23, STONE, .06)
    skin(m, w, BELT1, BELT2 - .3, third, BRICK)
    skin(m, w, BELT2, BELT3 - .3, tall, BRICK)
    skin(m, w, BELT3, CORNICE - .4, sixth, BRICK)
    # Broad piers stand proud of the tall recesses.
    lines = [bays[0][0] - bays[0][1] / 2] + [s + b / 2 for s, b, _ in bays]
    for i, s in enumerate(lines):
        wide = .92
        s = min(max(s, wide / 2), w.length - wide / 2)
        w.panel(s, BELT2, wide, 7.45, BRICK, .16)
        if m.detail:
            for side in (-1, 1):
                p, q = w.pt(s + side * wide / 2, BELT2, .16), w.pt(s + side * wide / 2, BELT2, 0)
                p, q = (p, q) if side > 0 else (q, p)
                m.quad(p, q, (*q[:2], 23.35), (*p[:2], 23.35), BRICK)
        w.box(s, CORNICE, .5, .16, TOP - .2 - CORNICE, BRICK, .05)
    if m.detail:
        w.box(w.length / 2, 23.35, w.length, .2, .16, STONE, .08)


def arcade(m, w, face, arches, crown=9.9):
    """Double-height arches, blank stone panels and glazed shops below."""
    skin(m, w, 0, BELT1 - .4, [(s, o, 0, crown, True) for s, o in arches], BRICK, BRICK, .7, 10)
    out = back(m, .7)
    for i, (s, o) in enumerate(arches):
        spring = crown - o / 2
        door = face == 0 and i == 2
        lit = busy(face, 2, i)
        w.arch(s, 6.5, o, crown - 6.5, LAMP if lit else PANE, out, 10 if m.detail else 4)
        w.panel(s, 4.6, o, 1.9, STONE, out + .12 if m.detail else out + .01)
        w.panel(s, 0, o, 4.6, FRAME, out)
        parts = 4 if o > 5 else 2
        glow = (i * 3 + face) % 4 != 1
        for j in range(parts):
            c = s + (j - (parts - 1) / 2) * (o - .1) / parts
            wide = (o - .1) / parts - .16
            w.panel(c, .45, wide, 2.6, (SHOP if glow and not door else PANE), out + .03)
            if m.detail:
                w.panel(c, 3.5, wide, .85, PANE, out + .03)
        if m.detail:
            for j in range(1, parts):
                w.panel(s + (j / parts - .5) * o, 6.5, .12, crown - 6.6 - (.7 if o > 5 and j != 2 else 0), FRAME, out + .05)
            w.panel(s, min(spring, 8.6), o - .1, .13, FRAME, out + .05)
            w.box(s, 6.4, o, .3, .16, STONE, out + .2)
            hood(m, w, s, spring, o / 2 + .38, .2, STONE, 10, .12)
    # Piers: rough stone feet and carved capitals.
    ends = [0] + [v for s, o in arches for v in (s - o / 2, s + o / 2)] + [w.length]
    for a, b in zip(ends[::2], ends[1::2]):
        w.box((a + b) / 2, 0, b - a + .12, .3, 1.15, BASE, .02)
        if m.detail:
            z = min([crown - o / 2 for s, o in arches if abs(s - o / 2 - b) < .01 or abs(s + o / 2 - a) < .01])
            w.box((a + b) / 2, z - .5, b - a + .1, .24, .5, CARVED, .02)
            # a boss where the higher of two neighboring rings stops
            for s, o in arches:
                for side in (-1, 1):
                    end = s + side * (o / 2 + .48)
                    if a < end < b and crown - o / 2 > z + .1:
                        w.box(end, crown - o / 2 - .24, .3, .22, .24, CARVED, .05)


def doorway(m, w):
    """Clustered columns and a stone lintel around the Yesler Way entrance."""
    s = YESLER[2][0]
    for side in (-1, 1):
        c = s + side * 2.05
        w.box(c, 0, 1.1, .75, 1.1, BASE, .3)
        if m.detail:
            for t in (-.34, 0, .34):
                m.column(*w.xy(c + t, .38), 1.1, .17, 2.7, STONE, 7, cap=False)
            w.box(c, 1.1, 1.0, .3, 2.7, STONE, .1)
        else:
            w.box(c, 1.1, 1.0, .5, 2.7, STONE, .22)
        w.box(c, 3.8, 1.12, .75, 1.5, CARVED, .3)
    w.box(s, 4.6, 3.0, .4, .7, STONE, .05)
    for side in (-1, 1):
        flag(m, w, s + side * 2.05, side)


def flag(m, w, s, side):
    foot, tip = w.pt(s, 6.0, .1), w.pt(s, 7.7, 2.1)
    m.beam(foot, tip, .05, metal("6d6a62"), 4 if m.detail else 3)

    def at(u, v):
        """u along the pole from its tip, v down the hanging cloth"""
        return w.pt(s + .1 * v * side, 7.6 - 1.25 * u - 1.6 * v, 2.0 - 1.45 * u - .25 * v)

    def cloth(u0, u1, v0, v1, tint):
        p = [at(u0, v0), at(u1, v0), at(u1, v1), at(u0, v1)]
        m.quad(*p, tint)
        m.quad(*p[::-1], tint)

    if side > 0:
        cloth(0, 1, 0, 1, washed("2f7a52"))
        return
    n = 7 if m.detail else 3
    for i in range(n):
        cloth(i / n, (i + 1) / n, 0 if i / n > .49 else .42, 1, washed("eee6da" if i % 2 else "a83a3c"))
    cloth(0, .56, 0, .42, washed("34466f"))


def corner(m):
    """The rounded bank corner: a sandstone base with three windows above."""
    cuts = [0, 6.4, 23.6, 36.4, 53.6, 66.4, 83.6, 90]
    walls = [m.wall(arc(a), arc(b)) for a, b in zip(cuts, cuts[1:])]
    for i, w in enumerate(walls):
        s, o = w.length / 2, w.length - .02
        k = i // 2
        if i % 2 == 0:
            for z0, z1, tint in ((6.3, BELT1 - .4, STONE), (BELT1, BELT2 - .3, BRICK),
                                 (BELT2, BELT3 - .3, BRICK), (BELT3, CORNICE - .4, BRICK)):
                w.panel(s, z0, w.length, z1 - z0, tint, 0)
            if 0 < i < 6:
                for z, h in ((11.75, 2.35), (16.0, 6.0), (24.3, 2.2)):
                    for t in (-.18, .18):
                        shaft(m, w, s + t, z, h, .13, .04)
            continue
        skin(m, w, 6.3, BELT1 - .4, [(s, .95, 6.6, 9.4, True)], STONE, STONE, .4)
        pane(m, w, s, 6.6, .95, 2.8, busy(2, 2, k), True, .4)
        skin(m, w, BELT1, BELT2 - .3, [(s, o, 11.8, 14.6, True)], BRICK, DEEP, .4)
        pane(m, w, s, 11.8, o, 2.8, busy(2, 3, k), True, .4)
        skin(m, w, BELT2, BELT3 - .3, [(s, o, 16.1, 22.5, True)], BRICK, DEEP, .4)
        pane(m, w, s, 16.1, o, 2.45, busy(2, 4, k), False, .4)
        spandrel(m, w, s, o, .25, .4)
        pane(m, w, s, 19.9, o, 2.6, busy(2, 5, k), True, .4)
        skin(m, w, BELT3, CORNICE - .4, [(s, o, 24.35, 26.45, False)], BRICK, DEEP, .4)
        pane(m, w, s, 24.35, o, 2.1, busy(2, 6, k), False, .4)
        if m.detail:
            w.panel(s, 8.42, .95, .2, STONE, -.3)

    # Arched bank door, set on the diagonal under the lion keystone.
    turns = [0, 14, 27, 63, 76, 90]
    lower = [m.wall(arc(a), arc(b)) for a, b in zip(turns, turns[1:])]
    for i in (0, 1, 3, 4):
        w = lower[i]
        w.panel(w.length / 2, 0, w.length, 6.3, STONE, 0)
        w.box(w.length / 2, 0, w.length, .3, 1.05, BASE, .02)
    w = lower[2]
    s = w.length / 2
    skin(m, w, 0, 6.3, [(s, 1.8, 0, 4.2, True)], STONE, CARVED, .8, 10)
    w.arch(s, 0, 1.8, 4.2, SHOP, back(m, .8), 10 if m.detail else 4)
    # The flat door face leaves a sliver of the curve above it. Close it.
    m.tri((*arc(27), 6.3), (*arc(63), 6.3), (*arc(45), 6.3), STONE)
    if m.detail:
        w.panel(s, 0, 1.8, .5, FRAME, -.74)
        w.panel(s, 0, .12, 2.5, FRAME, -.74)
        w.panel(s, 2.5, 1.8, .16, FRAME, -.74)
        w.panel(s, 3.18, 1.8, .16, FRAME, -.74)
        hood(m, w, s, 3.3, .92, .2, CARVED, 8, .12)
        hood(m, w, s, 3.3, 1.16, .24, CARVED, 8, .26)
        for side in (-1, 1):
            for t, o in ((1.02, .1), (1.3, .2), (1.6, .04)):
                m.column(*w.xy(s + side * t, o), 1.05, .13, 1.85, STONE, 7, cap=False)
            w.box(s + side * 1.36, 0, 1.0, .62, 1.05, BASE, .12)
            w.box(s + side * 1.3, 2.85, .95, .5, .42, CARVED, .12)
        # keystone head, reduced to a brow, muzzle and mane
        m.ellipsoid(*w.xy(s, .42), 4.42, .27, .2, .4, CARVED, 6, 4, w.angle)
        m.ellipsoid(*w.xy(s, .62), 4.3, .14, .16, .15, CARVED, 5, 3, w.angle)
        # corbel under the window sill
        half = [(t, 5.72 - .75 * (1 - (t / 1.7) ** 2)) for t in (-1.7, -1.1, -.55, 0, .55, 1.1, 1.7)]
        for (p, zp), (q, zq) in zip(half, half[1:]):
            m.quad(w.pt(s + p, zp, .24), w.pt(s + q, zq, .24), w.pt(s + q, 5.72, .4), w.pt(s + p, 5.72, .4), CARVED)
            m.quad(w.pt(s + p, 5.72, .4), w.pt(s + q, 5.72, .4), w.pt(s + q, 5.72, .1), w.pt(s + p, 5.72, .1), CARVED)
    # curved sill course
    n = 8 if m.detail else 4
    for i in range(n):
        a, b = 90 * i / n, 90 * (i + 1) / n
        p, q = arc(a, .2), arc(b, .2)
        m.quad((*p, 6.12), (*q, 6.12), (*q, 6.36), (*p, 6.36), CARVED)
        m.quad((*p, 6.36), (*q, 6.36), (*arc(b, -.05), 6.36), (*arc(a, -.05), 6.36), CARVED)


def crown(m):
    """Ledges, dentil cornice and the parapet with its small blind arches."""
    band(m, BELT1 - .4, BELT1, .2, STONE)
    band(m, BELT2 - .3, BELT2, .16, STONE)
    band(m, BELT3 - .3, BELT3, .2, STONE)
    band(m, CORNICE - .4, CORNICE, .32, STONE)
    band(m, CORNICE, TOP - .2, 0, BRICK, False)
    band(m, TOP - .2, TOP, .1, STONE)
    n = 8 if m.detail else 5
    inner = path(-.45, True, n)
    for a, b in zip(inner, inner[1:]):
        m.quad((*b, DECK), (*a, DECK), (*a, TOP), (*b, TOP), COMMON)
    near, far = path(-.1, True, n), inner
    for a, b, c, d in zip(near, near[1:], far, far[1:]):
        m.quad((*a, TOP), (*b, TOP), (*d, TOP), (*c, TOP), STONE)
    y, o = m.wall((E, N), (CX, N)), m.wall((W, CY), (W, S))
    for w, bays in ((y, YESLER), (o, OCCIDENTAL)):
        for s, bay, k in bays:
            count = {1: 2, 2: 4, 3: 6}[k]
            for t in spots(s, count, .68):
                if m.detail:
                    w.arch(t, 27.95, .4, .7, DEEP, .03, 3)
                else:
                    w.panel(t, 27.95, .4, .66, DEEP, .03)
        if m.detail:
            total = int(w.length / .85)
            for i in range(total):
                lug(m, w, (i + .5) * w.length / total, 27.08, .3, .2, .27, STONE, .1)
    if m.detail:
        for a in (7, 22, 37, 53, 68, 83):
            w = m.wall(arc(a - 1.8, .1), arc(a + 1.8, .1))
            lug(m, w, w.length / 2, 27.08, .3, .2, .27, STONE, 0)
    for a in (15, 28, 41, 54, 67, 80):
        w = m.wall(arc(a - 3.4, .04), arc(a + 3.4, .04))
        w.panel(w.length / 2, 27.95, .4, .66, DEEP, .03)


def plain(m):
    """Alley, party and light-court walls in common brick."""
    ring = [(E, N), (CX, N)] + [arc(90 * i / 6) for i in range(1, 7)] + [
        (W, S), (.57, S), (.57, 14.5), (1.97, 14.5), (1.97, -5.9), (-2.33, -5.9), (-2.33, 1.44), (E, 1.44)]
    m.cap([(x, y) for x, y in ring], DECK, ROOF)
    tail = ring[8:]
    walls = dict(zip("south tab step wing head stair rear alley".split(),
                     [m.wall(a, b) for a, b in zip(tail, tail[1:] + ring[:1])]))
    floors = dict(south=0, tab=LOWER, step=LOWER, wing=6.2, head=6.2, stair=6.2, rear=LOWER, alley=0)
    for key, w in walls.items():
        edge = key in ("south", "alley")
        z, top = floors[key], TOP - .2 if edge else DECK + .15
        w.panel(w.length / 2, z, w.length, top - z, COMMON, 0)
        # coping
        w.box(w.length / 2, top, w.length, .4, .14, STONE if edge else DARK, -.2)
        if edge:
            w.box(w.length / 2, DECK, w.length, .1, top - DECK, COMMON, -.36)
    # Low southeast wing, cut down to three floors in 1929.
    east, south = m.wall((E, S), (E, 1.44)), m.wall((.57, S), (E, S))
    for w in (east, south):
        w.panel(w.length / 2, 0, w.length, LOWER + .35, COMMON, 0)
        w.box(w.length / 2, LOWER + .35, w.length, .35, .12, DARK, -.17)
    m.cap([(E, S), (E, 1.44), (-2.33, 1.44), (-2.33, -.6), (1.97, -.6), (1.97, 14.5), (.57, 14.5), (.57, S)][::-1],
          LOWER, LOW)
    m.quad((-2.33, -5.9, 6.2), (1.97, -5.9, 6.2), (1.97, -.6, 6.2), (-2.33, -.6, 6.2), DARK)
    m.quad((1.97, -.6, 6.2), (-2.33, -.6, 6.2), (-2.33, -.6, LOWER), (1.97, -.6, LOWER), COMMON)

    def sashes(w, places, levels, face):
        for f in levels:
            z = (1.4, 6.9, 12.0, 16.2, 20.0, 24.4)[f]
            for i, s in enumerate(places):
                lit = busy(face, f, i)
                if not m.detail and not lit and f % 2 and face > 3:
                    continue
                w.panel(s, z, 1.1, 2.1, LAMP if lit else PANE, .03)
                if m.detail:
                    w.panel(s, z - .16, 1.35, .16, STONE, .05)
    sashes(walls["alley"], [2.2, 5.9, 9.8, 13.6, 17.4], range(6), 3)
    sashes(east, [2.4, 6.4, 10.4, 14.4], range(2), 4)
    sashes(walls["wing"], [3.4, 7.2, 11.0, 14.8], range(2, 6), 5)
    sashes(walls["rear"], [2.3, 5.6, 9.0, 12.3], range(2, 6), 6)


def roofscape(m):
    # Elevator house and the two large air handlers, at their surveyed heights.
    m.box(-3.68, -10.41, DECK, 4.1, 9.8, 2.75, PLANT, top=ROOF, bottom=False)
    m.box(10.42, .79, DECK + .5, 7.5, 2.7, 2.5, PLANT, bottom=False)
    m.box(-9.83, 9.0, LOWER, 2.5, 6.8, 2.3, PLANT, bottom=False)
    m.box(-13.4, 8.0, LOWER, 2.1, 4.8, .55, "e4e4df", bottom=False)
    # glazed roof at the south end of the low wing
    m.prism([(-11.9, 13.4), (-5.9, 13.4), (-5.9, 17.9), (-11.9, 17.9)], LOWER, LOWER + .75, glass("8fa3a5"),
            roof=[(-11.9, 15.6), (-5.9, 15.6), (-5.9, 15.7), (-11.9, 15.7)])
    # hipped skylights in the light court
    for y, d in ((3.6, 5.2), (11.2, 3.8)):
        m.prism([(-1.5, y - d / 2), (1.5, y - d / 2), (1.5, y + d / 2), (-1.5, y + d / 2)], LOWER, LOWER + 1.0,
                glass("7f9092"), roof=[(-.1, y - d / 4), (.1, y - d / 4), (.1, y + d / 4), (-.1, y + d / 4)])
    # roof hatch and ducts
    m.box(9.75, -10.0, DECK, 2.1, 1.4, .4, DARK, bottom=False)
    m.box(6.2, -2.2, DECK, 1.5, 1.9, .95, PLANT, bottom=False)
    m.box(-6.3, -3.9, DECK, 4.6, 1.5, 1.5, PLANT, bottom=False)
    m.box(-8.0, -10.0, DECK, 2.3, 2.7, .5, DARK, bottom=False)
    if not m.detail:
        return
    for x in (13.1, 11.9):
        for y in (.1, .8, 1.5):
            m.column(x, y, DECK + 3.0, .29, .06, DARK, 6)
    for x in (-10.4, -9.3):
        for y in (6.3, 7.4):
            m.column(x, y, LOWER + 2.3, .4, .06, DARK, 6)
    m.box(6.7, 3.6, DECK, .8, 2.7, .6, PLANT, bottom=False)
    m.box(-7.3, 11.7, LOWER, 1.4, 3.2, .8, PLANT, bottom=False)
    m.box(-7.0, 6.5, LOWER, 1.5, 3.0, 1.2, PLANT, bottom=False)
    for i, (x, y) in enumerate(((-4.0, 3.2), (-5.4, 3.2), (-4.0, 4.7), (-5.4, 4.7))):
        m.box(x, y, LOWER, 1.0, 1.0, 1.1 - .1 * (i % 2), PLANT, bottom=False)
    for x, y in ((-6.9, -1.0), (-11.2, -.9), (-9.6, -2.6)):
        m.box(x, y, DECK, 1.3, 1.2, .9, PLANT, bottom=False)
    for x, y in ((13.0, -15.2), (14.2, -1.5), (3.8, -6.6), (-2.2, -16.8), (-14.4, -16.2), (14.2, 16.4), (2.0, 16.4)):
        m.column(x, y, DECK, .22, .5, ROOF, 5)


def build(m):
    yesler = m.wall((E, N), (CX, N))
    occidental = m.wall((W, CY), (W, S))
    arcade(m, yesler, 0, YARCH)
    arcade(m, occidental, 1, OARCH)
    front(m, yesler, 0, YESLER)
    front(m, occidental, 1, OCCIDENTAL)
    corner(m)
    doorway(m, yesler)
    crown(m)
    plain(m)
    roofscape(m)
    x, y = arc(45, 1.0)
    m.light(x, y, 3.2, 6, "ffd09a")
    m.light(*yesler.xy(YESLER[2][0], 1.0), 3.4, 6, "ffd09a")
    for s in (5.7, 19.4):
        m.light(*occidental.xy(s, 1.0), 2.8, 6, "ffd8a8")
