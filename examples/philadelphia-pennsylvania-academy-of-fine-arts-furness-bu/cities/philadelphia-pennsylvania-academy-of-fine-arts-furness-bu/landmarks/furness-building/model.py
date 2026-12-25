"""Pennsylvania Academy of the Fine Arts, Furness and Hewitt, 1876.

The origin is on the long axis, under the roof monitor. Broad Street is on the
negative Y side and Cherry Street on the positive X side. The outline and all
roof heights follow federal lidar. Zero is 11.30 m in that survey.
"""
from math import asin, cos, pi, sin, tau

from art import (ashlar, brick, glass, lit, metal, shingle,
                 standing_seam, warm)

NORTH, SOUTH = 15.3, -15.35         # outer walls, lot line to lot line
FRONT, BACK = -38.5, 39.4
WING = -30.2                        # back of the Broad Street corner pavilions
REAR = 11.1                         # start of the deep west pavilion
UPPER = 13.0                        # wall above the lean-to skylight
HALF = 7.1                          # central pavilion
FACE, REARC = -39.0, -17.4          # its front and back walls
F = -39.5                           # entrance frontispiece

OUTLINE = [(SOUTH, FRONT), (-HALF, FRONT), (-HALF, F), (HALF, F), (HALF, FRONT), (NORTH, FRONT),
           (NORTH, BACK), (-15.1, BACK), (-15.1, 11.8), (-13.9, 11.8), (-13.9, 4.2), (-15.5, 4.2),
           (-15.5, -19.8), (-14.6, -19.8), (-14.6, -29), (SOUTH, -29)]

PLACE = dict(
    name="Pennsylvania Academy of the Fine Arts",
    at=[-75.16365854, 39.95522717],
    angle=80.8,
    group="attraction",
    view=[1, -16, 9, 18.85, 60, -106],
    detail=60,
    replace=[OUTLINE],
    lot=dict(ground=[[-15.55, -41.5], [16, -41.5], [16, 39.6], [-15.2, 39.6], [-15.2, 11.9], [-15.55, 11.9]], surface="plaza"),
)

BRICK = brick("a5503c")
DEEP = brick("81392e")
JOINT = "3b2c2e"                    # black brick
STONE = ashlar("dccfae")
TRIM = "e2d6b9"
SHADE = "a89f8b"
RUST = ashlar("77676a")            # rock-faced brownstone
BASE = ashlar("675b5e")
GRANITE = "b08f86"
SLATE = shingle("687580")
LEAD = standing_seam("747d81")
ROOF = standing_seam("6a6b66")
COPPER = standing_seam("8fa695")
DARK = metal("33393c")
GOLD = "c4963a"
SKY = glass("8f9a92")               # laylights over the galleries
RIB = "b9b49c"
PANE = glass("35404a")
LAMP = warm("35404a")               # same glass by day, lit at night
WOOD = "7d4a26"


# Facade vocabulary. A wall runs along s, with `out` toward the street.

def block(w, a, b, z, top, out, tint, back=0, ends=True, cap=None):
    """A projecting course or pier without its hidden back face."""
    m, p = w.model, w.pt
    m.quad(p(a, z, out), p(b, z, out), p(b, top, out), p(a, top, out), tint)
    m.quad(p(a, top, out), p(b, top, out), p(b, top, back), p(a, top, back), cap or tint)
    if m.detail and z > .5:
        m.quad(p(a, z, back), p(b, z, back), p(b, z, out), p(a, z, out), tint)
    if ends:
        m.quad(p(a, z, back), p(a, z, out), p(a, top, out), p(a, top, back), tint)
        m.quad(p(b, z, out), p(b, z, back), p(b, top, back), p(b, top, out), tint)


def face(w, a, b, z, top, tint, out=.03):
    w.panel((a + b) / 2, z, b - a, top - z, tint, out)


def pointed(a, rise, n):
    """A pointed arch from right springer to left, centred on zero."""
    r = (rise * rise + a * a) / (2 * a)
    end = asin(rise / r)
    right = [(a - r + r * cos(end * i / n), r * sin(end * i / n)) for i in range(n + 1)]
    return right + [(-x, z) for x, z in right[-2::-1]]


def fill(w, s, z, a, rise, tint, out, n):
    pts = pointed(a, rise, n)
    for (x, u), (y, v) in zip(pts, pts[1:]):
        w.model.tri(w.pt(s, z, out), w.pt(s + x, z + u, out), w.pt(s + y, z + v, out), tint)


def ring(w, s, z, inner, outer, tint, out, n):
    p, q = pointed(*inner, n), pointed(*outer, n)
    for i in range(len(p) - 1):
        w.model.quad(*[w.pt(s + x, z + u, out) for x, u in (p[i], q[i], q[i + 1], p[i + 1])], tint)


def soffit(w, s, z, a, rise, front, back, tint, n):
    p = pointed(a, rise, n)
    for (x, u), (y, v) in zip(p, p[1:]):
        w.model.quad(w.pt(s + x, z + u, front), w.pt(s + y, z + v, front),
                     w.pt(s + y, z + v, back), w.pt(s + x, z + u, back), tint)


def diamond(w, s, z, a, b, tint, out):
    w.model.quad(w.pt(s, z - b, out), w.pt(s + a, z, out), w.pt(s, z + b, out), w.pt(s - a, z, out), tint)


def lozenge(w, s, z, a, b, out=.05):
    diamond(w, s, z, a, b, JOINT, out)
    diamond(w, s, z, a * .55, b * .55, BRICK, out + .02)


def rustic(m, w, a, b, z=1.2, top=6.2, out=.1, ends=True):
    block(w, a, b, z, top, out, RUST, ends=ends)
    if m.detail:
        n = round((top - z) / .56)
        for i in range(1, n):
            face(w, a, b, z + (top - z) * i / n - .03, z + (top - z) * i / n + .03, "493f42", out + .012)


# Corner pavilions on Broad Street

def pavilion(m, w, glazed=True):
    """One two-storey face: arched window, checkered frieze and glazed attic."""
    c, L, n = w.length / 2, w.length, 5 if m.detail else 3
    k = 2.55
    block(w, 0, L, 0, 1.2, .25, BASE)
    for a, b in ((0, c - k), (c + k, L)):
        rustic(m, w, a, b)
    face(w, c - k, c + k, 1.2, 1.7, TRIM)
    face(w, c - k, c + k, 4.55, 4.95, TRIM)
    # Arched window: stone surround, carved head, paired lights.
    a, rise, z = (1.5, 1.75, 4.75) if glazed else (.95, 1.75, 4.75)
    ring(w, c, z, (a, rise), (a + .5, rise + .6), TRIM, .16, n)
    for s in (-1, 1):
        x = sorted((s * a, s * (a + .5)))
        face(w, c + x[0], c + x[1], 1.7, z, TRIM, .16)
        if m.detail:
            for t in (2.0, 3.4):
                y = sorted((s * (a + .5), s * (a + .75)))
                face(w, c + y[0], c + y[1], t, t + .7, TRIM, .1)
    fill(w, c, z, a, rise, STONE if glazed else SHADE, .05, n)
    face(w, c - a, c + a, 1.7, z, STONE, .05)
    if glazed:
        for s, tint in ((-.6, PANE), (.6, LAMP)):
            face(w, c + s - .42, c + s + .42, 2.35, z + .1, tint, .1)
            if m.detail:
                face(w, c + s - .42, c + s + .42, 3.55, 3.63, "5b4a40", .13)
        if m.detail:
            fill(w, c, z + .45, .85, .85, SHADE, .09, 4)
            for s in (-1.2, 0, 1.2):
                x, y = w.xy(c + s, .2)
                m.column(x, y, 2.3, .09, 2.1, GRANITE, 6, cap=False)
                block(w, c + s - .16, c + s + .16, 4.3, 4.6, .32, TRIM)
            block(w, c - a, c + a, 1.75, 2.3, .22, TRIM)
    # Dentilled stone course over the brick field, and stone blocks on the piers.
    face(w, 0, L, 6.2, 9.35, STONE, .06)
    face(w, c - k, c + k, 6.2, 7.15, BRICK, .075)
    if m.detail:
        for i in range(7):
            s = c - k + 2 * k * i / 6
            block(w, max(s - .16, c - k), min(s + .16, c + k), 6.95, 7.35, .17, TRIM)
        ring(w, c, z, (a, rise), (a + .5, rise + .6), TRIM, .16, n)
    for a, b in ((0, c - k), (c + k, L)):
        face(w, a, b, 8.05, 8.75, DEEP, .08)
        for i in range(3 if m.detail else 0):
            lozenge(w, a + (b - a) * (i + .5) / 3, 8.4, .24, .26, .1)
    for s in (-.88, .88):
        face(w, c + s - .23, c + s + .23, 8.05, 8.75, DEEP, .08)
        if m.detail:
            lozenge(w, c + s, 8.4, .2, .24, .1)
    if m.detail:
        for s in (-1.75, 0, 1.75):
            for i in range(5):
                face(w, c + s - .5 + i * .25 - .03, c + s - .5 + i * .25 + .03, 7.95, 8.65, SHADE, .08)
            face(w, c + s - .6, c + s + .6, 8.85, 9.05, SHADE, .08)
    # Brick frieze with three plain carved panels.
    face(w, 0, L, 9.35, 10.75, BRICK, .03)
    for i, s in enumerate((-1.75, 0, 1.75)):
        block(w, c + s - .65, c + s + .65, 9.3, 10.75, .12, TRIM, ends=False)
        if m.detail:
            face(w, c + s - .55, c + s + .55, 9.42, 10.65, SHADE, .13)
            for j in range(4):
                h = .8 + .2 * sin(i * 2.1 + j * 1.7)
                fill(w, c + s - .39 + j * .26, 9.45, .16, h, TRIM, .16, 2)
    face(w, 0, L, 10.75, 11, TRIM, .07)
    # Bracketed cornice, then the colonnaded attic.
    face(w, 0, L, 11, 11.9, DEEP, .03)
    for i in range(9):
        s = .16 + (L - .32) * i / 8
        if m.detail:
            block(w, s - .16, s + .16, 11.25, 11.9, .42, TRIM)
            block(w, s - .13, s + .13, 10.95, 11.25, .22, TRIM)
        else:
            face(w, s - .16, s + .16, 11, 11.9, TRIM, .06)
    block(w, -.3 if glazed else 0, L + .3, 11.9, 12.5, .45, STONE)
    face(w, 0, L, 12.5, 13.65, DARK, .02)
    for i in range(8):
        s = L * (i + .5) / 8
        face(w, s - .36, s + .36, 12.75, 13.45, GOLD, .05)
        if m.detail:
            for j in (-1, 0, 1):
                diamond(w, s + j * .24, 13.1, .1, .3, "5b2f22", .07)
    for i in range(9):
        s = .12 + (L - .24) * i / 8
        if m.detail:
            x, y = w.xy(s, .16)
            m.column(x, y, 12.5, .1, 1.15, TRIM, 6, cap=False)
        else:
            face(w, s - .12, s + .12, 12.5, 13.65, TRIM, .08)


def corner(m, side):
    """A Broad Street corner pavilion with its glazed mansard and low cap."""
    x0, x1 = sorted((side * HALF, side * (NORTH if side > 0 else -SOUTH)))
    m.quad((x0, FRONT, 0), (x1, FRONT, 0), (x1, FRONT, 13.65), (x0, FRONT, 13.65), BRICK)
    pavilion(m, m.wall((x0, FRONT), (x1, FRONT)))
    if side > 0:
        m.quad((x1, FRONT, 0), (x1, WING, 0), (x1, WING, 13.65), (x1, FRONT, 13.65), BRICK)
        pavilion(m, m.wall((x1, FRONT), (x1, WING)), False)
        m.quad((x1, WING, 0), (UPPER, WING, 0), (UPPER, WING, 13.65), (x1, WING, 13.65), BRICK)
    # Roof: glazed lower slope, dark curb, shallow pyramid.
    o = .42
    a, b = (x0, x1 + o) if side > 0 else (x0 - .12, x1)
    y0, y1 = FRONT - o, WING + .2
    for z, h, g in ((13.65, .32, 0), (13.97, .16, .1)):
        m.box((a + b) / 2, (y0 + y1) / 2, z, b - a + g, y1 - y0 + g, h, DARK, top=None if z > 13.7 else False, bottom=z < 13.7)
    low = [(a, y0), (b, y0), (b, y1), (a, y1)]
    i, j = a + 1.8, b - 1.8
    high = [(i, y0 + 1.75), (j, y0 + 1.75), (j, y1 - 1.7), (i, y1 - 1.7)]
    m.sides(low, 14.13, high, 16.15, SKY)
    m.sides([(p - .12 if p < (i + j) / 2 else p + .12, q - .12 if q < (y0 + y1) / 2 else q + .12) for p, q in high],
            16.1, high, 16.3, DARK)
    top = ((a + b) / 2, (y0 + y1) / 2, 17.35)
    for (p, q), (r, s) in zip(high, high[1:] + high[:1]):
        m.tri((p, q, 16.3), (r, s, 16.3), top, SKY if m.detail else LEAD)
        if m.detail:
            m.beam((p, q, 16.32), top, .06, LEAD, 3)
    for e in range(4):
        m.beam((*low[e], 14.15), (*high[e], 16.2), .1, LEAD, 4 if m.detail else 3)
    ribs = 7 if m.detail else 4
    for e in range(4) if m.detail else (0, 1):
        p, q = low[e], low[(e + 1) % 4]
        r, s = high[e], high[(e + 1) % 4]
        for t in range(1, ribs):
            t /= ribs
            u = (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t, 14.16)
            v = (r[0] + (s[0] - r[0]) * t, r[1] + (s[1] - r[1]) * t, 16.2)
            m.beam(u, v, .1, RIB, 3)
        for h in (.33, .67) if m.detail else ():
            u = [p[k] + (r[k] - p[k]) * h for k in (0, 1)]
            v = [q[k] + (s[k] - q[k]) * h for k in (0, 1)]
            m.beam((*u, 14.16 + 2.03 * h), (*v, 14.16 + 2.03 * h), .035, RIB, 3)


# Central pavilion

def crest(m, x0, y0, x1, y1):
    """The parapet of pierced stone leaves around the mansard."""
    outline = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    for w in m.walls(outline):
        top = 20.15 if m.detail else 20.4
        block(w, 0, w.length, 19.6, top, 0, TRIM, -.22, ends=False)
        m.quad(w.pt(w.length, 19.6, -.22), w.pt(0, 19.6, -.22), w.pt(0, top, -.22), w.pt(w.length, top, -.22), SHADE)
        if not m.detail:
            continue
        n = round(w.length / .86)
        for i in range(n):
            s = w.length * (i + .5) / n
            shape = [(-.36, 20.1), (.36, 20.1), (.13, 20.38), (.13, 20.62), (-.13, 20.62), (-.13, 20.38)]
            f = [w.pt(s + u, z, -.02) for u, z in shape]
            g = [w.pt(s + u, z, -.2) for u, z in shape]
            m.quad(f[0], f[1], f[2], f[5], TRIM)
            m.quad(f[5], f[2], f[3], f[4], TRIM)
            m.quad(g[1], g[0], g[5], g[2], SHADE)
            m.quad(g[2], g[5], g[4], g[3], SHADE)
            diamond(w, s, 19.97, .15, .17, "6d675d", .015)


def attic(m, w, full):
    """Tiled arcade and cornice at the top of the central pavilion."""
    L = w.length
    face(w, 0, L, 16.9, 17.5, STONE, .04)
    face(w, 0, L, 17.5, 18.75, STONE, .04)
    n = round(L / .86)
    for i in range(n):
        s = L * (i + .5) / n
        if m.detail:
            face(w, s - .27, s + .27, 17.55, 18.05, GOLD, .06)
            face(w, s - .27, s + .27, 18.05, 18.45, "4a453f", .06)
            block(w, s + L / n / 2 - .13, min(s + L / n / 2 + .13, L), 17.85, 18.75, .3, TRIM)
        elif i % 2 == 0:
            face(w, s - .3, s + 1.16 if i < n - 1 else s + .3, 17.55, 18.3, "8b7440", .06)
    block(w, -.25, L + .25, 18.75, 19.35, .35, STONE)
    block(w, -.45, L + .45, 19.35, 19.65, .5, TRIM)
    if full and m.detail:
        # Lattice band
        for i in range(round(L / .55)):
            diamond(w, .3 + i * .55, 16.55, .22, .27, SHADE, .07)


def side_wall(m, side):
    """The central pavilion above the galleries, facing Cherry Street or the alley."""
    x = side * HALF
    a, b = (FACE, REARC) if side > 0 else (REARC, FACE)
    m.quad((x, a, 0), (x, b, 0), (x, b, 18.8), (x, a, 18.8), STONE)
    w = m.wall((x, a), (x, b))
    for s in ((1.3, 7.1), (7.8, 13.8), (14.5, w.length - 1.3)):
        face(w, *s, 13.5, 16.2, BRICK, .04)
    attic(m, w, False)


def frontispiece(m):
    n = 9 if m.detail else 4
    w = m.wall((-HALF, F), (HALF, F))
    c = HALF
    k = 2.9
    for s in (-1, 1):                # returns against the wall behind
        x = s * k
        p = [(x, F, 0), (x, FACE, 0), (x, FACE, 17.5), (x, F, 17.5)]
        m.quad(*(p if s > 0 else p[::-1]), STONE)
    # Entrance: piers, segmental head, deep porch and two doorways.
    e, spring, crown = 2.05, 5.35, 5.95
    for a, b in ((-k, -e), (e, k)):
        face(w, c + a, c + b, 0, 8.7, STONE, 0)
    top = [(e - 2 * e * i / n, spring + (crown - spring) * (1 - (1 - 2 * i / n) ** 2)) for i in range(n + 1)]
    for (x, u), (y, v) in zip(top, top[1:]):
        m.quad((x, F, u), (x, F, 7.7), (y, F, 7.7), (y, F, v), STONE)
        m.quad((x, F, u), (y, F, v), (y, F + 1.5, v), (x, F + 1.5, u), SHADE)
        if m.detail:                 # blank arched panel over the doors
            m.quad((x, F - .07, u + .12), (x, F - .07, u + .95), (y, F - .07, v + .95), (y, F - .07, v + .12), TRIM)
    for s in (-1, 1):
        p = [(s * e, F, 1.2), (s * e, F, spring), (s * e, F + 1.5, spring), (s * e, F + 1.5, 1.2)]
        m.quad(*(p if s > 0 else p[::-1]), SHADE)
    door = m.wall((-HALF, F + 1.5), (HALF, F + 1.5))
    face(door, c - e, c + e, 1.2, 6, TRIM, 0)
    face(door, c - e, c + e, 4.85, 5.9, PANE, .03)
    for s in (-1.02, 1.02):
        face(door, c + s - .7, c + s + .7, 1.2, 3.7, WOOD, .04)
        fill(door, c + s, 3.7, .7, .75, LAMP, .04, 4 if m.detail else 2)
        for t in (-.33, .33) if m.detail else ():
            face(door, c + s + t - .22, c + s + t + .22, 2.35, 3.45, LAMP, .06)
    block(w, c - .3, c + .3, 1.2, 1.95, .1, TRIM, -.7)
    block(w, c - .3, c + .3, 4.35, 6.6, .1, TRIM, -.7)
    for s in (-1.75, 0, 1.75):
        m.column(s, F + .3, 1.9, .2, 2.5, GRANITE, 9 if m.detail else 5, cap=False)
        if m.detail:
            m.column(s, F + .3, 3.05, .26, .14, TRIM, 9)
            m.column(s, F + .3, 4.0, .2, .4, TRIM, 8, .33, cap=False)
    for s in (-1.75, 1.75):
        m.box(s, F + .3, 1.2, .62, .7, .72, TRIM, bottom=False)
        m.box(s, F + .3, 4.38, .62, .7, .5, TRIM)
    m.quad((-k, F, 1.2), (k, F, 1.2), (k, F + 1.5, 1.2), (-k, F + 1.5, 1.2), "8c8580")
    # Balcony with a flag socket in place of the lost statue.
    block(w, c - e, c + e, 7.7, 7.95, .3, TRIM, -.5)
    block(w, c - 1.75, c + 1.75, 8.6, 8.8, .22, TRIM, -.1)
    if m.detail:
        for i in range(12):
            if i not in (5, 6):
                m.column(-1.54 + i * .28, F - .06, 7.95, .07, .65, TRIM, 5, cap=False)
    else:
        face(w, c - 1.7, c + 1.7, 7.95, 8.6, SHADE, .05)
    block(w, c - .33, c + .33, 7.6, 9.05, .35, TRIM, -.1)
    # Great window: granite column clusters carry a deep pointed arch.
    a, rise, z = 1.55, 2.4, 12.35
    for s in (-1, 1):
        x = sorted((s * a, s * k))
        m.quad((x[0], FACE, 8.7), (x[1], FACE, 8.7), (x[1], FACE, 12), (x[0], FACE, 12), STONE)
        m.quad((x[0], F, 8.7), (x[1], F, 8.7), (x[1], FACE, 8.7), (x[0], FACE, 8.7), TRIM)
        p = [(s * a, FACE, 8), (s * a, FACE, z), (s * a, FACE + .55, z), (s * a, FACE + .55, 8)]
        m.quad(*(p if s > 0 else p[::-1]), SHADE)
        for t, y in ((2.62, F + .22), (2.12, F + .22), (1.72, F + .42)):
            m.box(s * t, y, 8.7, .36, .36, .55, TRIM, bottom=False)
            m.column(s * t, y, 9.25, .15, 2.25, GRANITE, 8 if m.detail else 4, cap=False)
            if m.detail:
                m.column(s * t, y, 10.35, .19, .12, TRIM, 8)
                m.column(s * t, y, 11.5, .15, .42, TRIM, 7, .25, cap=False)
        block(w, c + x[0] - .05, c + x[1] + .05, 11.9, z, .1, TRIM, -.5)
    back = m.wall((-HALF, FACE + .55), (HALF, FACE + .55))
    face(back, c - a, c + a, 7.9, z, LAMP, 0)
    fill(back, c, z, a, rise, LAMP, 0, n)
    for i in range(1, 5) if m.detail else (2, 3):
        s = -a + 2 * a * i / 5
        face(back, c + s - .06, c + s + .06, 8, 13.1 + .25 * (i in (2, 3)), TRIM, .08)
    face(back, c - a, c + a, 11.55, 11.7, TRIM, .09)
    if m.detail:                     # rose and small lancets
        for q in range(12):
            t, u = tau * q / 12, tau * (q + 1) / 12
            for r, h in ((.72, .88), (.3, .38)):
                m.quad(*[back.pt(c + d * cos(g), 13.55 + d * sin(g), .1) for d, g in ((r, t), (h, t), (h, u), (r, u))], TRIM)
            if q % 2 == 0:
                v = [back.pt(c + d * cos(t + g), 13.55 + d * sin(t + g), .11) for d, g in ((.36, -.12), (.74, -.06), (.74, .06), (.36, .12))]
                m.quad(*v, TRIM)
        for i in range(5):
            s = -a + 2 * a * (i + .5) / 5
            ring(back, c + s, 12.3, (.2, .35), (.31, .5), TRIM, .09, 3)
    # Stepped arch: spandrels in the front plane, then an inner order.
    g, gr = 2.2, 3.35
    for i, ((x, u), (y, v)) in enumerate(zip(pointed(g, gr, n), pointed(g, gr, n)[1:])):
        m.quad((x, F, z + u), (x, F, 16.5), (y, F, 16.5), (y, F, z + v), STONE)
    for s in (-1, 1):
        x = sorted((s * g, s * k))
        face(w, c + x[0], c + x[1], z, 16.5, STONE, 0)
    ring(w, c, z, (g, gr), (g + .22, gr + .25), TRIM, .06, n)
    if m.detail:
        for s in (-1, 1):            # tiled spandrels
            q = [w.pt(c + s * p, h, .03) for p, h in ((2.25, 14.3), (2.25, 16.3), (.75, 16.3))]
            m.tri(*(q if s < 0 else q[::-1]), "a9a37c")
            diamond(w, c + s * 1.88, 15.95, .28, .28, TRIM, .07)
    soffit(w, c, z, g, gr, 0, -.3, TRIM, n)
    ring(w, c, z, (a, rise), (g, gr), TRIM, -.3, n)
    soffit(w, c, z, a, rise, -.3, -1.05, SHADE, n)
    # Leafy hood that breaks forward under the main cornice.
    block(w, c - k - .15, c + k + .15, 16.5, 17.0, .35, TRIM, -.5)
    if m.detail:
        for i in range(10):
            s = c - k + 2 * k * (i + .5) / 10
            fill(w, s, 17.0, .25, .45, TRIM, .3, 3)
            diamond(w, s, 17.12, .12, .14, "6d675d", .32)
            block(w, s - .1, s + .1, 16.3, 16.5, .25, TRIM)
    else:
        block(w, c - k, c + k, 17.0, 17.4, .3, TRIM, -.4)


def steps(m):
    for i in range(6):
        d = .3 * (6 - i)
        m.box(0, F - d / 2, .2 * i, 4.3, d, .2, "9a918b", bottom=False)
    for x in (-2.65, 2.65):
        m.box(x, F - .65, 0, .9, 1.3, 1.45, BASE, bottom=False)
        m.column(x, F - .65, 1.45, .26, .55, DARK, 8 if m.detail else 5, .16)
        m.column(x, F - .65, 2.0, .07, 1.7, DARK, 6 if m.detail else 4, cap=False)
        m.column(x, F - .65, 3.7, .16, .62, lit("ffe2ab"), 6 if m.detail else 4, .25)
        m.column(x, F - .65, 4.32, .3, .3, DARK, 6 if m.detail else 4, .05)
        m.light(x, F - .75, 4, 5, "ffc987")


def center(m):
    for s in (-1, 1):
        x0, x1 = sorted((s * 2.9, s * HALF))
        m.quad((x0, FACE, 0), (x1, FACE, 0), (x1, FACE, 18.8), (x0, FACE, 18.8), STONE)
        w = m.wall((x0, FACE), (x1, FACE))
        L = w.length
        block(w, 0, L, 0, 1.2, .45, BASE)
        rustic(m, w, 0, L, out=.35)
        block(w, 0, L, 6.2, 7.0, .3, STONE)
        for i in range(6 if m.detail else 0):
            t = .16 + (L - .32) * i / 5
            block(w, t - .14, t + .14, 6.75, 7.4, .5, TRIM)
        block(w, 0, L, 7.4, 7.7, .55, TRIM)
        # Sloping stone shelf
        m.quad(w.pt(0, 7.7, .55), w.pt(L, 7.7, .55), w.pt(L, 8.4, 0), w.pt(0, 8.4, 0), STONE)
        face(w, .55, L - .55, 8.9, 11.7, "cbc1a8", .06)
        block(w, 0, L, 12.0, 12.25, .12, TRIM)
        face(w, .65, L - .65, 12.4, 13.15, BRICK, .04)
        face(w, .65, L - .65, 13.55, 16.15, BRICK, .04)
        if m.detail:
            for z in (12.42, 13.05, 13.57, 16.05):
                face(w, .65, L - .65, z, z + .08, JOINT, .055)
            for i in range(3):       # black diaper work
                for j in range(3):
                    if (i + j) % 2 == 0:
                        lozenge(w, L / 2 + (i - 1) * .72, 14.85 + (j - 1) * .6, .66, .56, .055)
                        diamond(w, L / 2 + (i - 1) * .72, 14.85 + (j - 1) * .6, .14, .13, JOINT, .09)
        for i in range(8 if m.detail else 0):
            diamond(w, .27 + i * .52, 16.55, .22, .27, SHADE, .05)
    attic(m, m.wall((-HALF, FACE), (HALF, FACE)), False)
    side_wall(m, 1)
    side_wall(m, -1)
    m.quad((HALF, REARC, 0), (-HALF, REARC, 0), (-HALF, REARC, 18.8), (HALF, REARC, 18.8), BRICK)
    attic(m, m.wall((HALF, REARC), (-HALF, REARC)), False)
    crest(m, -HALF - .45, FACE - .45, HALF + .45, REARC + .45)
    # Slate mansard, sheet-metal curb and hipped laylight.
    a, b, c, d = -HALF - .25, FACE - .25, HALF + .25, REARC + .25
    m.quad((a, b, 19.75), (c, b, 19.75), (c, d, 19.75), (a, d, 19.75), LEAD)
    low = [(-6.35, -38.05), (6.35, -38.05), (6.35, -18.2), (-6.35, -18.2)]
    high = [(-5.2, -36.75), (5.2, -36.75), (5.2, -19.35), (-5.2, -19.35)]
    m.sides(low, 19.75, high, 24.05, SLATE)
    for e in range(4):
        m.beam((*low[e], 19.8), (*high[e], 24.05), .1, LEAD, 4 if m.detail else 3)
    m.box(0, -28.05, 24.0, 10.7, 17.7, .3, LEAD, top=False)
    m.box(0, -28.05, 24.3, 10.95, 17.95, .3, DARK)
    g = [(-4.35, -35.95), (4.35, -35.95), (4.35, -20.0), (-4.35, -20.0)]
    p, q = (0, -31.6, 26.6), (0, -24.0, 26.6)
    z = 24.6
    m.tri((*g[0], z), (*g[1], z), p, SKY)
    m.quad((*g[1], z), (*g[2], z), q, p, SKY)
    m.tri((*g[2], z), (*g[3], z), q, SKY)
    m.quad((*g[3], z), (*g[0], z), p, q, SKY)
    for u, v in ((g[0], p), (g[1], p), (g[2], q), (g[3], q)):
        m.beam((*u, z + .02), v, .09, LEAD, 4 if m.detail else 3)
    m.beam(p, q, .1, LEAD, 4 if m.detail else 3)
    for i in range(13 if m.detail else 0):
        y = -34.9 + 13.8 * i / 12
        t = 1 if p[1] <= y <= q[1] else (y - g[0][1]) / (p[1] - g[0][1]) if y < p[1] else (g[2][1] - y) / (g[2][1] - q[1])
        for s in (-1, 1):
            m.beam((s * 4.35, y, z + .03), (s * 4.35 * (1 - t), y, z + 2 * t + .03), .035, RIB, 3)


# Cherry Street gallery wing

def gallery(m):
    a, b = WING, REAR
    w = m.wall((NORTH - .2, a), (NORTH - .2, b))
    L, n = w.length, 4 if m.detail else 2
    x = NORTH - .2
    m.quad((x, a, 0), (x, b, 0), (x, b, 5.3), (x, a, 5.3), BRICK)
    block(w, 0, L, 0, 1.2, .25, BASE, ends=False)
    face(w, 0, L, 1.2, 1.75, TRIM)
    face(w, 0, L, 2.7, 2.95, TRIM)
    for i in range(11):
        s = L * (i + .5) / 11
        ring(w, s, 2.95, (.78, 1.15), (1.15, 1.6), TRIM, .08, n)
        fill(w, s, 2.95, .78, 1.15, DEEP, .045, n)
        if m.detail:
            for d in (-1, 1):
                q = sorted((d * .78, d * 1.15))
                face(w, s + q[0], s + q[1], 1.75, 2.95, TRIM, .08)
            face(w, s - .78, s + .78, 1.75, 2.45, DEEP, .045)
            for u, v in ((0, 3.35), (-.38, 3.25), (.38, 3.25), (0, 3.75)):
                diamond(w, s + u, v, .15, .17, JOINT, .06)
            for d in (-.45, .45):
                face(w, s + d - .27, s + d + .27, .35, .8, "2c2b2d", .27)
    block(w, 0, L, 4.85, 5.1, .15, DEEP, ends=False)
    block(w, 0, L, 5.1, 5.45, .35, DEEP, ends=False)
    if m.detail:
        for i in range(56):
            s = L * (i + .5) / 56
            face(w, s - .13, s + .13, 4.66, 4.85, DEEP, .12)
    # Sloping studio skylights over the arcade
    p, q = NORTH + .15, UPPER
    m.quad((p, a, 5.5), (p, b, 5.5), (q, b, 7.9), (q, a, 7.9), glass("4e5b64"))
    m.quad((p, a, 5.4), (p, b, 5.4), (p, b, 5.52), (p, a, 5.52), DARK)
    ribs = 22 if m.detail else 5
    for i in range(ribs + 1):
        y = a + .1 + (L - .2) * i / ribs
        m.beam((p, y, 5.52), (q, y, 7.92), .05 if i % (ribs // 5 or 1) else .08, "8a9297", 3)
    # Clerestory wall carried on an exposed iron truss
    m.quad((q, a, 7.8), (q, b, 7.8), (q, b, 14.1), (q, a, 14.1), BRICK)
    w = m.wall((q, a), (q, b))
    face(w, 0, L, 7.9, 9.2, "4b3634", .03)
    block(w, 0, L, 7.85, 8.0, .14, "bdb7a9", ends=False)
    block(w, 0, L, 9.15, 9.35, .16, "bdb7a9", ends=False)
    k = 44 if m.detail else 22
    for i in range(k):
        s, t = L * i / k, L * (i + 1) / k
        z, u = (8, 9.15) if i % 2 else (9.15, 8)
        h = .06 if m.detail else .09
        m.quad(w.pt(s - h, z, .1), w.pt(s + h, z, .1), w.pt(t + h, u, .1), w.pt(t - h, u, .1), "cfc9ba") if u > z else \
            m.quad(w.pt(t - h, u, .1), w.pt(t + h, u, .1), w.pt(s + h, z, .1), w.pt(s - h, z, .1), "cfc9ba")
    face(w, 0, L, 9.4, 9.75, TRIM, .05)
    face(w, 0, L, 9.75, 11.05, DEEP, .03)
    face(w, 0, L, 11.05, 11.5, TRIM, .06)
    face(w, 0, L, 11.95, 13.0, TRIM, .05)
    k = 44
    for i in range(k if m.detail else 0):
        s = L * (i + .5) / k
        face(w, s - .27, s + .27, 9.75, 10.75, BRICK, .09)
        face(w, s - .17, s + .17, 10.72, 11.0, TRIM, .11)
        face(w, s - .11, s + .11, 11.12, 11.3, JOINT, .075)
        face(w, s - .2, s + .2, 12.05, 13.0, DEEP, .07)
        fill(w, s, 13.0, .2, .26, DEEP, .07, 1)
    if not m.detail:
        for i in range(22):
            s = L * (i + .5) / 22
            face(w, s - .3, s + .3, 12.05, 13.15, DEEP, .07)
            face(w, s - .32, s + .32, 9.75, 10.9, BRICK, .06)
    block(w, 0, L, 13.85, 14.2, .65, DARK, ends=False)
    for i in range(1, 5):
        y = a + L * i / 5
        m.beam((q + .2, y, 7.9), (q + .2, y, 13.9), .07, DARK, 4)


def west(m):
    """The deep rear pavilion, with three tall windows and a second entrance."""
    m.quad((NORTH, REAR, 0), (NORTH, BACK, 0), (NORTH, BACK, 14), (NORTH, REAR, 14), BRICK)
    m.quad((UPPER, REAR, 0), (NORTH, REAR, 0), (NORTH, REAR, 14.2), (UPPER, REAR, 14.2), STONE)
    w = m.wall((NORTH, REAR), (NORTH, BACK))
    L, n = w.length, 5 if m.detail else 3
    block(w, 0, L, 0, 1.2, .25, BASE, ends=False)
    face(w, 0, L, 1.2, 1.75, TRIM)
    for a, b in ((0, 1.7), (17.2, 18.9), (L - 1.2, L)):
        block(w, a, b, 1.2, 11.7, .22, STONE)
        for i in range(15 if m.detail else 0):
            face(w, a, b, 1.9 + i * .65, 1.95 + i * .65, SHADE, .235)
    face(w, 1.7, 17.2, 4.2, 4.6, TRIM, .04)
    face(w, 1.7, 17.2, 8.35, 8.75, TRIM, .04)
    for i, s in enumerate((4.6, 9.45, 14.3)):
        ring(w, s, 8.6, (1.05, 1.3), (1.6, 1.95), TRIM, .14, n)
        for d in (-1, 1):
            q = sorted((d * 1.05, d * 1.6))
            face(w, s + q[0], s + q[1], 4.2, 8.6, TRIM, .14)
        fill(w, s, 8.6, 1.05, 1.3, PANE, .07, n)
        for d in (-1, 1):
            q = sorted((d * .03, d * 1.05))
            face(w, s + q[0], s + q[1], 4.6, 8.6, LAMP if (i, d) in ((0, 1), (2, -1), (2, 1)) else PANE, .07)
        block(w, s - 1.6, s + 1.6, 4.2, 4.6, .3, TRIM)
        if m.detail:
            face(w, s - .06, s + .06, 4.6, 9.8, "4c3a34", .1)
            for z in (6.0, 7.4, 8.55):
                face(w, s - 1.05, s + 1.05, z, z + .1, "4c3a34", .1)
            for d in (-.6, .6):
                face(w, s + d - .3, s + d + .3, .35, .85, "2c2b2d", .27)
    # Students' entrance under one broad arch
    s = 23.1
    face(w, s - 2.7, s + 2.7, 1.2, 5.3, STONE, .1)
    ring(w, s, 5.3, (1.65, 1.75), (2.3, 2.45), TRIM, .16, n)
    fill(w, s, 5.3, 1.65, 1.75, STONE, .1, n)
    for d in (-.8, .8):
        face(w, s + d - .55, s + d + .55, 1.2, 4.3, "23272b", .13)
        fill(w, s + d, 5.35, .4, .7, LAMP if d < 0 else PANE, .13, 3)
    if m.detail:
        x, y = w.xy(s, .3)
        m.column(x, y, 1.2, .3, 1.0, TRIM, 8)
        m.column(x, y, 2.2, .2, 1.7, TRIM, 8, cap=False)
        m.column(x, y, 3.9, .2, .5, TRIM, 8, .36)
    for i in range(4):
        block(w, s - 2.1, s + 2.1, .3 * i, .3 * (i + 1), .66 - .13 * i, "8d8580")
    attic_band(m, w, True)


def attic_band(m, w, rich):
    """Stone cornice with small round openings around the west pavilion."""
    L = w.length
    block(w, 0, L, 11.7, 12.1, .25, TRIM, ends=False)
    if rich:
        face(w, 0, L, 12.1, 13.3, STONE, .1)
        k = 30 if m.detail else 10
        for i in range(k):
            s = L * (i + .5) / k
            face(w, s - .26, s + .26, 12.35, 13.0, DEEP, .12)
            if m.detail:
                diamond(w, s, 12.68, .2, .22, TRIM, .14)
    block(w, -.45, L + .45, 13.4, 13.85, .3, TRIM)
    block(w, -.5, L + .5, 13.85, 14.25, .5, DARK)


def plain(m):
    """Rear and alley walls. Little of them can be seen, so windows are sparse."""
    path = [(NORTH, BACK), (-15.1, BACK), (-15.1, 11.8), (-13.9, 11.8), (-13.9, 4.2), (-15.5, 4.2),
            (-15.5, -19.8), (-14.6, -19.8), (-14.6, -29), (SOUTH, -29), (SOUTH, FRONT)]
    for i, (a, b) in enumerate(zip(path, path[1:])):
        m.quad((*a, 0), (*b, 0), (*b, 14.1), (*a, 14.1), BRICK)
        w = m.wall(a, b)
        if w.length < 3:
            continue
        block(w, 0, w.length, 0, 1.2, .1, BASE)
        if i == 0:
            attic_band(m, w, False)
            for s in range(5):
                window(m, w, 4 + s * 5.6, s == 1)
        else:
            block(w, 0, w.length, 13.8, 14.15, .15, DARK, ends=False)
            count = int(w.length // 5.5)
            for s in range(count if i < 9 else 0):
                window(m, w, w.length * (s + .5) / count, (s + i) % 4 == 1)


def window(m, w, s, on):
    face(w, s - .7, s + .7, 2.6, 4.9, LAMP if on else PANE, .05)
    block(w, s - .85, s + .85, 2.35, 2.6, .12, TRIM)
    block(w, s - .85, s + .85, 4.9, 5.2, .08, TRIM)
    if m.detail:
        face(w, s - .04, s + .04, 2.6, 4.9, "4c3a34", .07)
        face(w, s - .7, s + .7, 3.75, 3.83, "4c3a34", .07)


# Gallery roofs

def roofs(m):
    e, ridge = 3.4, 18.2
    gn, gs = 13.65, -15.75         # eaves of the long wing
    en, es = NORTH + .5, -15.6     # eaves of the west pavilion
    y0, y1, h = REARC, BACK + .5, 32.0

    def north(x, y): return 14.2 + (gn - x) * (ridge - 14.2) / (gn - e)
    def far(x, y): return 14.25 + (en - x) * (ridge - 14.25) / (en - e)
    def south(x, y): return 14.25 + (x - gs) * (ridge - 14.25) / (-e - gs)
    def on(f, x, y, up=0): return (x, y, f(x, y) + up)

    # North slope beside, then behind, the central pavilion
    m.quad(on(north, gn, WING), on(north, gn, REAR), on(north, e, REAR), on(north, e, WING), ROOF)
    m.quad((en, REAR, 14.25), (en, y1, 14.25), (e, h, ridge), (e, REAR, ridge), ROOF)
    m.tri((gn, REAR, 14.2), (en, REAR, 14.25), (e, REAR, ridge), LEAD)
    m.quad((en, y1, 14.25), (es, y1, 14.25), (-e, h, ridge), (e, h, ridge), ROOF)
    m.quad((es, y1, 14.25), (es, 11.8, 14.25), (-e, 11.8, ridge), (-e, h, ridge), ROOF)
    for a, b, x in ((4.2, 11.8, -14.2), (-19.8, 4.2, gs), (WING, -19.8, -14.9)):
        m.quad(on(south, x, b), on(south, x, a), on(south, -e, a), on(south, -e, b), ROOF)
    for a, b in (((en, y1), (e, h)), ((es, y1), (-e, h)), ((en, REAR), (e, 21))):
        z = (14.3, 18.25)
        m.beam((*a, z[0]), (*b, z[1]), .09, COPPER, 4 if m.detail else 3)

    def light(f, x0, x1, y0, y1, bars=5):
        """A flat laylight in the slope, with glazing bars."""
        x0, x1 = min(x0, x1), max(x0, x1)
        m.quad(on(f, x0, y0, .1), on(f, x1, y0, .1), on(f, x1, y1, .1), on(f, x0, y1, .1), SKY)
        if m.detail:
            for i in range(bars + 1):
                y = y0 + (y1 - y0) * i / bars
                m.beam(on(f, x0, y, .11), on(f, x1, y, .11), .04, RIB, 3)
            for x in (x0, (x0 + x1) / 2, x1):
                m.beam(on(f, x, y0, .11), on(f, x, y1, .11), .05, RIB, 3)

    # Panel positions follow lidar returns that passed through the glass, and
    # the bright metal curbs above it. Lower edges are estimates.
    for y, z, x, bars in ((-27, -20, 7.6, 7), (-15, -10.3, 4.7, 4), (-5, -1, 4.7, 4), (3.6, 9.2, 7.6, 6)):
        light(north, x, 11.6, y, z, bars)
    light(far, 4.7, 7.2, 14, 17.4, 4)
    for y, z, x, bars in ((-26.5, -19.6, -8.4, 7), (-15, -1, -5.4, 12), (3, 10, -8.4, 6),
                          (13, 18, -5.4, 4), (24, 29, -5.4, 5)):
        light(south, x, -12, y, z, bars)
    # Broad studio light on the west pavilion, cut on the hips
    t = [(13.2, 14.6), (13.2, 36.8), (5.4, 32.4), (5.4, 20.8)]
    m.quad(*[on(far, *p, .1) for p in t], SKY)
    if m.detail:
        for i in range(12):
            k = i / 11
            a, b = 14.6 + 22.2 * k, 20.8 + 11.6 * k
            m.beam(on(far, 13.2, a, .12), on(far, 5.4, b, .12), .04, RIB, 3)
        for x, a, b in ((13.2, 14.6, 36.8), (9.3, 17.7, 34.6), (5.4, 20.8, 32.4)):
            m.beam(on(far, x, a, .12), on(far, x, b, .12), .05, RIB, 3)
    # Copper flashing beside the monitor
    m.quad(on(north, 3.6, -16, .05), on(north, 4.5, -16, .05), on(north, 4.5, REAR, .05), on(north, 3.6, REAR, .05), COPPER)
    m.quad(on(south, -5.1, -16, .05), on(south, -3.6, -16, .05), on(south, -3.6, 32, .05), on(south, -5.1, 32, .05), COPPER)
    # Continuous roof monitor over the central corridor
    a, b, k = y0, 31.4, 28.1
    for s in (-1, 1):
        x = s * 3.4
        p = [(x, a, 18.1), (x, b, 18.1), (x, b, 20.1), (x, a, 20.1)]
        m.quad(*(p if s > 0 else p[::-1]), PANE)
        w = m.wall((x, a), (x, b)) if s > 0 else m.wall((x, b), (x, a))
        count = 28 if m.detail else 8
        for i in range(count + 1):
            u = w.length * i / count
            face(w, max(0, u - .09), min(w.length, u + .09), 18.1, 20.1, COPPER, .03)
        face(w, 0, w.length, 18.1, 18.5, COPPER, .035)
        block(w, 0, w.length, 19.95, 20.15, .12, LEAD, ends=False)
    m.quad((3.4, b, 17.9), (-3.4, b, 17.9), (-3.4, b, 20.1), (3.4, b, 20.1), LEAD)
    m.quad((3.5, a, 20.13), (3.5, b, 20.13), (0, k, 21.15), (0, a, 21.15), LEAD)
    m.quad((-3.5, b, 20.13), (-3.5, a, 20.13), (0, a, 21.15), (0, k, 21.15), LEAD)
    m.tri((3.5, b, 20.13), (-3.5, b, 20.13), (0, k, 21.15), LEAD)
    m.beam((0, a, 21.15), (0, k, 21.15), .07, COPPER, 4 if m.detail else 3)
    # Cooling unit in its screen, and the old chimney at the southwest corner
    m.box(0, 37.0, 14.6, 4.6, 4.2, 6.6, "b59a7c", bottom=False)
    m.box(0, 37.2, 21.2, 4.1, 3.4, 1.05, metal("c9cdca"), bottom=False)
    m.column(0, 37.2, 22.2, 1.45, .1, DARK, 16 if m.detail else 8)
    if m.detail:
        for i in range(3):
            t = pi * i / 3
            m.beam((-1.35 * cos(t), 37.2 - 1.35 * sin(t), 22.32), (1.35 * cos(t), 37.2 + 1.35 * sin(t), 22.32), .09, "d9dcd9", 4)
        m.box(3.9, 36.8, 14.6, 1.2, 3.0, 2.1, metal("8d9594"), bottom=False)
    m.box(-13.55, 38.3, 13.9, 2.9, 2.6, 7.75, BRICK, top=False, bottom=False)
    m.box(-13.55, 38.3, 21.65, 3.1, 2.8, .32, "d8d6cd")
    for s in (-.4, .4) if m.detail else ():
        m.column(-13.55 + s, 38.3, 21.97, .15, .08, DARK, 8)


def build(m):
    center(m)
    frontispiece(m)
    steps(m)
    corner(m, 1)
    corner(m, -1)
    gallery(m)
    west(m)
    plain(m)
    roofs(m)
