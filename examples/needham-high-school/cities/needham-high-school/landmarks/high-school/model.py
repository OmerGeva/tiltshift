"""Needham High School: the 1930 building, its later wings and the 2008 quad.

The origin is at the foot of the front steps, level with the front lawn. The
front faces negative Y and the 2008 classrooms are on the positive X side.
Extents and heights follow the 2021 federal lidar. The site falls about nine
metres to the south and east. A lot is flat, so the floors below the front lawn
stay out and every roof keeps its true height above it.
"""
from math import cos, pi, sin, tau

from art import ashlar, brick, glass, metal, rectangle, shingle, standing_seam, turf, warm, washed

QUAD = [(43.4, 9.8), (45.5, 9.7), (51.9, 8), (55.8, 8), (55.8, -32.4), (61, -32.4), (61, -36.8),
        (113.5, -36.8), (113.5, -32.4), (124.5, -32.4), (124.5, 49), (101.5, 49), (101.5, 25.3),
        (83.5, 25.3), (83.5, 21.3), (65.9, 21.3), (65.3, 19.8), (56.5, 22.2), (62.8, 47), (51, 50.3),
        (50.5, 48), (45.5, 48), (45.5, 50.5), (34.1, 50.5), (34.1, 22), (43.4, 22)]
COURT = [(75.2, -18.3), (101.5, -18.3), (101.5, 7.6), (75.2, 7.6)]
CAFE = [(74, 27), (83.5, 25.3), (101.5, 25.3), (101.5, 52.5), (93, 55), (92, 48.2), (80, 52)]

PLACE = dict(
    name="Needham High School",
    at=[-71.23156199, 42.28669484],
    angle=-74.75,
    group="attraction",
    view=[22, 12, 5, 17.7, 58, 40],
    detail=70,
    replace=[[(-78.1, -5), (-47.1, -5), (-47.1, 9), (-35.2, 7), (-23, 7), (-7.5, 3.8), (7.5, 3.8),
              (23, 7), (35.2, 7), (43.4, 9), (51.9, 8), (51.9, -42), (65, -47.2), (109.5, -47.2),
              (124.5, -42.6), (124.5, 57), (101.5, 57), (80, 52), (62.8, 47), (51, 50.3), (34.1, 50.5),
              (10.6, 52.6), (-10.2, 52.6), (-30.5, 61), (-61, 60.5), (-85, 60), (-85, 6), (-78.1, 6)]],
    lot=dict(ground=[(-79.5, -5.8), (-46, -5.8), (-46, -1.3), (50.5, -1.3), (50.5, -43), (64.5, -48.2), (110, -48.2), (125.5, -43.6),
                     (125.5, 58), (100, 58), (63, 54), (-30, 62), (-86, 62), (-86, 5), (-79.5, 5)], surface="lawn"),
)

BRICK, DARK = brick("8a4a40"), brick("74403a")
CREAM, STONE = washed("dccbac"), ashlar("d8ccb4")
WHITE, SILL = washed("f1f0ea"), "e6dcc6"
SLATE, GRAVEL, MEMBRANE = shingle("5b5f65"), "a59e92", "555b63"
PANEL, PALE = metal("a7b9c3"), metal("d9dedd")
COPING, UNIT = "e9ebe8", "c6c5bd"
IRON, COPPER = metal("25282b"), "5f8d78"
PANE, LAMP = glass("8a9da6"), warm("8a9da6")
DEEP, HALL = glass("2f3e48"), warm("2f3e48")
LEVELS = (.4, 4.6)                   # sills in the 2008 wing


def lit(s, z, seed):
    """The same scattered rooms at both detail levels, about one in nine."""
    return (int(s * 7.3) * 31 + int(z * 11 + 200) * 17 + seed * 13) % 9 == 0


def sash(m, w, s, z, width=1.45, h=2.75, seed=0, old=True, out=0):
    """A pale double-hung window with a stone sill, and keyed lintels in 1930."""
    if m.detail:
        w.panel(s, z - .08, width + .2, h + .16, WHITE, out + .05)
    w.panel(s, z, width, h, LAMP if lit(s, z, seed) else PANE, out + .09)
    if m.detail:
        w.panel(s, z + h / 2 - .04, width, .08, WHITE, out + .12)
        w.panel(s, z - .26, width + .35, .18, SILL, out + .13)
        if old:
            for d in (-.68, 0, .68):
                w.panel(s + d, z + h + .08, .2, .46, SILL, out + .07)


def row(m, w, places, levels, width=1.45, h=2.75, seed=0, old=True, out=0):
    for s in places:
        for z in levels:
            sash(m, w, s, z, width, h, seed, old, out)


def spread(length, pitch=3.1, margin=1.6, groups=3):
    """Classroom bays in groups, with a plain pier between them."""
    n = int((length - 2 * margin) / pitch)
    if n < 1:
        return [length / 2]
    step = (length - 2 * margin) / n
    return [margin + step * (i + .5) - .22 * step * (i % groups - (groups - 1) / 2) for i in range(n)]


def block(m, ring, top, tint=DARK, roof=GRAVEL, base=0, holes=(), coping=COPING):
    """Flat-roofed volume with a thin parapet cap."""
    m.prism(ring, base, top, tint, cap=False)
    m.cap(ring, top - .12, roof, holes)
    for w in m.walls(ring):
        if m.detail:
            w.box(w.length / 2, top - .3, w.length, .22, .34, coping)
        else:
            w.panel(w.length / 2, top - .3, w.length, .34, coping, .1)


def shed(m, a, b, c, d, eave, peak, base, tint, back=8, inner=BRICK):
    """A shed roof rising from eave a-b to a high line c-d, with solid ends."""
    m.quad((*a, base), (*b, base), (*b, eave), (*a, eave), tint)
    m.quad((*b, base), (*c, base), (*c, peak), (*b, eave), tint)
    m.quad((*d, base), (*a, base), (*a, eave), (*d, peak), tint)
    m.quad((*c, back), (*d, back), (*d, peak), (*c, peak), inner)
    m.quad((*a, eave), (*b, eave), (*c, peak), (*d, peak), SLATE)
    m.beam((*c, peak), (*d, peak), .18, COPING, 4)
    m.beam((*a, eave), (*b, eave), .2, COPING, 4)


def units(m, places, z, h=1.7):
    for x, y, w, d in places:
        m.box(x, y, z - .1, w, d, h, UNIT, bottom=False)


def band(w, z, h, tint, out=.12, a=0, b=None):
    b = w.length if b is None else b
    if w.model.detail:
        w.box((a + b) / 2, z, b - a, 2 * out, h, tint)
    else:
        w.panel((a + b) / 2, z, b - a, h, tint, out)


# The 1930 building

def main_bar(m):
    x, s, n, eave, ridge = 43.75, 9, 22, 12, 15.65
    mid, hip = (s + n) / 2, 6.3
    ring = [(-x, s), (x, s), (x, n), (-x, n)]
    m.prism(ring, 0, eave, BRICK, cap=False)
    o = .45
    A, B, C, D = (-x - o, s - o, eave), (x + o, s - o, eave), (x + o, n + o, eave), (-x - o, n + o, eave)
    E, F = (-x + hip, mid, ridge), (x - hip, mid, ridge)
    m.quad(A, B, F, E, SLATE)
    m.quad(C, D, E, F, SLATE)
    m.tri(B, C, F, SLATE)
    m.tri(D, A, E, SLATE)
    m.quad(D, C, B, A, CREAM)
    front = [-41.8, -39.4, -37, -22.2, -20, -17.8, -14.6, -12.5, -10.5, -8.6]
    for w in m.walls(ring):
        band(w, 0, 3.6, CREAM, .1)
        band(w, 11.3, .7, CREAM, .22)
    w = m.wall(ring[0], ring[1])
    places = [x + p for p in front] + [x - p for p in front]
    row(m, w, places, (.45,), 1.45, 2.3, old=False, out=.1)
    row(m, w, places, (4.45, 8.05), seed=1)
    for side in (-1, 1):
        w.panel(x + side * 16.2, 7, 1.15, 1.9, STONE, .1)
        for p in (12.5, 21) if m.detail else ():
            m.beam((side * p + .9, s - .16, 0), (side * p + .9, s - .16, 11.6), .06, WHITE, 5)
    for w, k in ((m.wall(ring[3], ring[0]), 2), (m.wall(ring[1], ring[2]), 3)):
        row(m, w, (2.4, 4.8, 8.2, 10.6), (4.45, 8.05) if k == 2 else (8.6,), seed=k,
            h=2.75 if k == 2 else 2.3)
    w = m.wall(ring[2], ring[3])
    row(m, w, (x - 40, x + 9, x - 9), (8.05,), seed=4)
    for a, y, h in ((-29, 20.5, 2.9), (24.4, 21.5, 3.5), (29.2, 20.4, 2.9), (-35, 17.6, 1.4), (-21.5, 17.6, 1.4),
                    (22, 17.6, 1.4), (35.6, 17.6, 1.4)):
        m.box(a, y, 13.2 if h > 2 else 14, 1.5, 1.2, h if h > 2 else 1.6, DARK if h > 2 else IRON)


def pavilion(m, x):
    """A gabled cross wing that steps forward from the front."""
    h, s, n, eave, ridge = 6.1, 7, 28, 12, 15.3
    ring = [(x - h, s), (x + h, s), (x + h, n), (x - h, n)]
    m.prism(ring, 0, eave, BRICK, cap=False)
    m.tri((x - h, s, eave), (x + h, s, eave), (x, s, ridge), BRICK)
    m.tri((x + h, n, eave), (x - h, n, eave), (x, n, ridge), BRICK)
    o, f, g = .5, s - .5, n + .3
    for side in (-1, 1):
        e = x + side * (h + o)
        p = [(e, f, eave - .22), (e, g, eave - .22), (x, g, ridge + .06), (x, f, ridge + .06)]
        m.quad(*(p if side > 0 else p[::-1]), SLATE)
        m.beam((e, f + .1, eave - .32), (x, f + .1, ridge - .06), .24, CREAM, 4)
        m.beam((e, g - .1, eave - .32), (x, g - .1, ridge - .06), .2, CREAM, 4)
        for y in (f + .1,):
            m.box(x + side * (h - .7), s, 3.6, 1.4, .3, 7.5, CREAM)
            m.box(x + side * (h - .7), s, 11.1, 1.7, .6, .75, CREAM)
    for w in m.walls(ring):
        band(w, 0, 3.6, CREAM, .13)
    w = m.wall(ring[0], ring[1])
    places = [h + d for d in (-3.5, -1.2, 1.2, 3.5)]
    row(m, w, (h - 3.7, h + 3.7), (.45, 4.45), 1.2, 2.3, seed=x > 0, old=False, out=.13)
    row(m, w, places, (8.05,), seed=5 + (x > 0))
    # A shallow bay stands forward of the first two floors.
    bay = [(x - 2.7, s - .75), (x + 2.7, s - .75), (x + 2.7, s), (x - 2.7, s)]
    m.prism(bay, 0, 7.5, BRICK, cap=CREAM)
    for w in m.walls(bay)[:2] + m.walls(bay)[3:]:
        band(w, 0, 3.6, CREAM, .08)
        band(w, 7.1, .5, CREAM, .14)
    row(m, m.wall(bay[0], bay[1]), (1.5, 3.9), (.45, 4.3), 1.45, 2.3, seed=8, old=False, out=.08)
    w = m.wall(ring[2], ring[3])
    row(m, w, places, (4.45, 8.05), seed=7 + (x > 0))


def portico(m):
    x, s, floor, top, eave, ridge = 7.5, 3.8, 3.0, 11.3, 13.15, 16.6
    m.box(0, 6.4, 0, 2 * x, 5.2, floor, CREAM)
    # Two flights with a short landing, as the survey shows them.
    if not m.detail:
        m.quad((-5.5, -.9, 0), (5.5, -.9, 0), (5.5, 3.8, floor), (-5.5, 3.8, floor), STONE)
    for i in range(7 if m.detail else 0):
        m.box(0, 3.8 - 2.2 - .5 - .28 * (i + .5) + .14, 0, 11, .28, 1.4 - .2 * i, STONE, bottom=False)
    if m.detail:
        m.box(0, 1.35, 0, 11, .5, 1.4, STONE, bottom=False)
    for i in range(8 if m.detail else 0):
        m.box(0, 3.8 - .28 * (i + .5), 0, 11, .28, floor - .2 * i, STONE, bottom=False)
    for side in (-1, 1):
        m.box(side * 6.15, 2.4, 0, 1.3, 2.8, floor, CREAM)
        m.box(side * 6.15, 0, 0, 1.3, 2, 1.55, CREAM)
    if m.detail:
        for r in (-5.2, -3, -1, 1, 3, 5.2):
            m.rail([(r, -.7, 1.0), (r, 1.2, 2.35), (r, 1.6, 2.4), (r, 3.8, 3.95)], .04, IRON, 4)
            for y, z in ((-.7, 0), (1.35, 1.4), (3.8, 3)):
                m.beam((r, y, z), (r, y, z + 1), .035, IRON, 4)
    n = 16 if m.detail else 7
    for px, py in [(c, s + .95) for c in (-6.7, -5, -1.7, 1.7, 5, 6.7)] + [(-6.7, 8.4), (6.7, 8.4)]:
        m.box(px, py, floor, 1.25, 1.25, .28, CREAM)
        m.column(px, py, floor + .28, .5, top - floor - .78, CREAM, n, .42, cap=False)
        if m.detail:
            m.column(px, py, floor + .28, .6, .2, CREAM, n)
            for d in (-.46, .46):
                m.beam((px + d, py - .5, top - .33), (px + d, py + .5, top - .33), .2, CREAM, 8)
        m.box(px, py, top - .5, 1.05, 1.0, .5, CREAM)
    # Entablature, cornice and pediment.
    m.box(0, 6.6, top, 2 * x, 5.4, 1.35, CREAM)
    m.box(0, 6.5, top + 1.35, 2 * x + .9, 6.0, .4, CREAM)
    if m.detail:
        for i in range(31):
            m.box(-7.35 + .49 * i, 3.62, top + 1.14, .24, .3, .21, CREAM)
    face = s + .15
    m.tri((-x, face, eave - .1), (x, face, eave - .1), (0, face, ridge - .3), washed("d2c0a0"))
    m.quad((-x, 9, 11), (-x, 6, 11), (-x, 6, eave), (-x, 9, eave), CREAM)
    f, back = s - .45, 15.4
    for side in (-1, 1):
        e = side * (x + .45)
        p = [(e, f, eave), (e, back, eave), (0, back, ridge), (0, f, ridge)]
        m.quad(*(p if side > 0 else p[::-1]), SLATE)
        m.beam((e, f + .15, eave - .12), (0, f + .15, ridge - .14), .27, CREAM, 4)
        g = [(side * x, 9, 11), (side * x, back, 11), (side * x, back, eave), (side * x, 9, eave)]
        m.quad(*(g if side > 0 else g[::-1]), CREAM)
        if m.detail:                    # simple swags beside the round window
            for a, b in ((.95, 1.9), (1.9, 2.9)):
                q = [(side * (a + (b - a) * t / 4), face - .06, 14.75 - .42 * sin(pi * t / 4) - (a - .95) * .25)
                     for t in range(5)]
                m.rail(q, .07, STONE, 4)
    k = 18 if m.detail else 8
    for r, tint, d in ((.72, STONE, .04), (.48, DEEP, .08)):
        for i in range(k):
            a, b = tau * i / k, tau * (i + 1) / k
            m.tri((0, face - d, 14.6), (r * cos(a), face - d, 14.6 + r * sin(a)),
                  (r * cos(b), face - d, 14.6 + r * sin(b)), tint)
    # Entrance wall behind the columns.
    w = m.wall((-x, 8.88), (x, 8.88))
    w.panel(x, floor, 2 * x, top - floor, BRICK, 0)
    w.panel(x, floor, 6.9, 3.5, CREAM, .1)
    w.box(x, floor + 3.4, 7.4, .7, .3, CREAM)
    for i in range(8):                  # low curved pediment over the middle door
        a, b = -1.9 + .475 * i, -1.9 + .475 * (i + 1)
        q = lambda t: floor + 3.7 + .75 * (1 - (t / 1.9) ** 2)
        m.quad(w.pt(x + a, floor + 3.7, .3), w.pt(x + b, floor + 3.7, .3), w.pt(x + b, q(b), .3), w.pt(x + a, q(a), .3), CREAM)
    for d in (-2.35, 0, 2.35):
        w.panel(x + d, floor, 1.5, 2.9, WHITE, .15)
        w.panel(x + d, floor + 1.05, 1.15, 1.6, HALL, .18)
        if m.detail:
            w.panel(x + d, floor, .06, 2.9, CREAM, .2)
    for d in (-5.25, 5.25):
        w.arch(x + d, floor + .7, 1.75, 3.35, CREAM, .06)
        w.arch(x + d, floor + .85, 1.4, 3.0, LAMP, .1)
    row(m, w, (x - 5.25, x - 1.45, x, x + 1.45, x + 5.25), (8.15,), 1.25, 2.6, seed=9, old=False)
    m.light(0, 6.5, 9.5, 6.5, "ffd29a")


def cupola(m):
    y = 14.65
    def stage(half, z, top, tint=WHITE, lip=.22):
        m.prism(rectangle(0, y, 2 * half, 2 * half), z, top, tint, cap=False)
        m.box(0, y, top - .1, 2 * (half + lip), 2 * (half + lip), .28, WHITE)
    stage(2.6, 13.8, 18.7)
    stage(2.0, 18.88, 20.2)
    if m.detail:                        # clapboards
        for half, a, b in ((2.6, 15.8, 18.5), (2.0, 19.1, 20.0)):
            for i in range(int((b - a) / .3)):
                for w in m.walls(rectangle(0, y, 2 * half, 2 * half)):
                    w.panel(half, a + .3 * i, 2 * half, .04, "cfd2d0", .02)
    body = rectangle(0, y, 3.4, 3.4)
    m.prism(body, 20.38, 23.7, WHITE, cap=False)
    for w in m.walls(body):
        w.arch(1.7, 20.65, 1.5, 2.8, "ffffff", .05, 10 if m.detail else 5)
        w.arch(1.7, 20.75, 1.2, 2.55, "454b4e", .09, 10 if m.detail else 5)
        for i in range(10 if m.detail else 0):
            w.panel(1.7, 20.85 + i * .2, 1.14, .05, "858b8c", .12)
        for s in (.3, 3.1):
            w.box(s, 20.38, .42, .24, 3.3, WHITE)
    m.box(0, y, 23.7, 4.1, 4.1, .2, WHITE)
    m.box(0, y, 23.9, 4.5, 4.5, .22, WHITE)
    n = 8
    m.column(0, y, 24.12, 1.5, 1.35, WHITE, n, phase=pi / 8)
    m.column(0, y, 25.4, 1.8, .22, WHITE, n, phase=pi / 8)
    m.lathe(0, y, [(1.7, 25.62), (1.15, 26.05), (.5, 26.35), (.3, 26.7)], COPPER, 16 if m.detail else 8)
    for z, r in ((26.6, .5), (27.5, .36)):
        m.ellipsoid(0, y, z, r, r, .75 if r > .4 else .55, COPPER, 10 if m.detail else 6, 4)
    m.beam((0, y, 27.9), (0, y, 30), .05, IRON, 5, .03)
    if m.detail:
        m.beam((-.55, y, 28.9), (.55, y, 28.9), .03, IRON, 4)
        m.beam((0, y - .55, 28.9), (0, y + .55, 28.9), .03, IRON, 4)
        for p in ([(-.1, 0), (.75, 0), (.75, .3), (-.1, .22)],):
            m.quad(*[(a, y - .01, 29.5 + b) for a, b in p], IRON)
            m.quad(*[(a, y + .01, 29.5 + b) for a, b in p[::-1]], IRON)


def rear(m):
    """Flat-roofed ranges behind the 1930 front."""
    for x0, x1, k in ((-22.9, -11.2, 0), (11.2, 22.9, 1)):
        ring = [(x0, 21), (x1, 21), (x1, 27.2), (x0, 27.2)]
        block(m, ring, 11.95, BRICK)
        row(m, m.wall(ring[2], ring[3]), (2, 4.4, 7.2, 9.6), (4.45, 8.05), seed=11 + k)
    block(m, [(-5.9, 20.5), (5.9, 20.5), (5.9, 27.5), (-5.9, 27.5)], 13.5, BRICK)
    hall = [(-10.2, 26.6), (10.6, 26.6), (10.6, 52.6), (-10.2, 52.6)]
    block(m, hall, 13.55, BRICK)
    w = m.wall(hall[2], hall[3])
    row(m, w, (2.6, 5.2, 15.6, 18.2), (.4, 4.5, 8.8), seed=13)
    for s in (4, 16.8):
        w.panel(s, 11.75, 6.5, 1.2, PALE, .06)
    for a, b, k in ((1, 2, 14), (3, 0, 15)):
        w = m.wall(hall[a], hall[b])
        row(m, w, (5, 8.5, 13, 16.5), (9.2,), 1.6, 2.4, seed=k, old=False)
    duct = "cfcdc4"
    for x, y, a, b in ((-4.4, 41, 1.7, 17), (-7.2, 34.5, 1.5, 5), (-7, 48.3, 4, 1.4),
                       (4.2, 41, 1.7, 17), (7.8, 36, 1.4, 6), (6.4, 48.3, 4, 1.4)):
        m.box(x, y, 13.4, a, b, 1.75, duct, bottom=False)
    block(m, [(-31, 27.5), (-10.2, 27.5), (-10.2, 48), (-31, 48)], 3.8, BRICK, MEMBRANE)
    row(m, m.wall((-10.2, 48), (-31, 48)), spread(20.8), (.7,), 1.4, 2.0, seed=16, old=False)
    block(m, [(-34.6, 27.5), (-31, 27.5), (-31, 51.4), (-34.6, 51.4)], 7, BRICK)
    row(m, m.wall((-31, 28), (-31, 51.4)), spread(23.4, 3.6), (4.3,), 1.5, 1.7, seed=17, old=False)
    block(m, [(10.6, 21.5), (26.2, 21.5), (26.2, 47), (10.6, 47)], 6.35, BRICK)
    row(m, m.wall((26.2, 27), (26.2, 47)), spread(20), (.5, 3.4), 1.5, 2.0, seed=18, old=False)
    row(m, m.wall((26.2, 47), (13.5, 47)), spread(12.7), (.5, 3.4), 1.5, 2.0, seed=19, old=False)
    block(m, [(-10.6, 21.5), (-5.5, 21.5), (-5.5, 27), (-10.6, 27)], 3.2, BRICK)
    for a, b, c, d in ((-12.7, -10.2, 43, 48.8), (10.6, 13.6, 42, 53)):
        block(m, [(a, c), (b, c), (b, d), (a, d)], 8.15, DARK)
    m.box(16, 40.5, 6.25, 10.5, 1.6, 1.5, duct, bottom=False)
    m.box(16, 35.6, 6.25, 10.5, 1.5, 1.3, duct, bottom=False)
    m.box(21, 38, 6.25, 1.5, 5, 1.3, duct, bottom=False)
    m.box(20, 30.6, 6.25, 9, 1.8, 2, duct, bottom=False)
    m.box(-20.5, 38.2, 3.7, 4.6, 2.2, 1.6, duct, bottom=False)


# The gymnasium and north wing

def north(m):
    w0, e0, s, n = -78.1, -47.1, -5, 20
    a, b = w0 + 4, e0 - 4               # inner edges of the sloped side roofs
    eave, peak, side_peak, ridge = 9.3, 14.2, 12.1, 1.6
    m.prism([(w0, s), (e0, s), (e0, n), (w0, n)], 0, eave, BRICK, cap=False)
    m.quad((a, ridge, 9.9), (b, ridge, 9.9), (b, n, 9.9), (a, n, 9.9), MEMBRANE)
    m.quad((w0, s, eave), (e0, s, eave), (e0, ridge, peak), (w0, ridge, peak), SLATE)
    m.quad((b, ridge, 9.9), (a, ridge, 9.9), (a, ridge, peak), (b, ridge, peak), PALE)
    for side, out, inn in ((-1, w0, a), (1, e0, b)):
        def face(*p, tint):
            m.quad(*(p if side > 0 else p[::-1]), tint)
        q = [(out, s, eave), (out, 7.9, eave), (out, ridge, peak)]
        m.tri(*(q if side > 0 else q[::-1]), PANEL)
        face((out, 7.9, eave), (inn, 4.2, side_peak), (inn, ridge, peak), (out, ridge, peak), tint=SLATE)
        face((out, 7.9, eave), (out, n, eave), (inn, n, side_peak), (inn, 4.2, side_peak), tint=SLATE)
        face((inn, n, 9.9), (inn, ridge, 9.9), (inn, 4.2, side_peak), (inn, n, side_peak), tint=PALE)
        p = [(inn, ridge, 9.9), (inn, ridge, peak), (inn, 4.2, side_peak)]
        m.tri(*(p if side > 0 else p[::-1]), PALE)
        g = [(out, n, eave), (inn, n, side_peak), (inn, n, eave)]
        m.tri(*(g[::-1] if side > 0 else g), PANEL)
        m.beam((inn, 4.2, side_peak), (inn, n, side_peak), .16, COPING, 4)
        m.beam((out, 7.9, eave), (out, n, eave), .18, COPING, 4)
        m.beam((out, s, eave), (out, ridge, peak), .18, COPING, 4)
        m.beam((out, ridge, peak), (out, 7.9, eave), .18, COPING, 4)
    m.beam((w0, ridge, peak), (e0, ridge, peak), .2, COPING, 4)
    m.beam((w0, s, eave), (e0, s, eave), .2, COPING, 4)
    for p, q, k in (((w0, s), (e0, s), 0), ((e0, s), (e0, n), 1), ((w0, n), (w0, s), 2)):
        w = m.wall(p, q)
        band(w, 0, 1.5, STONE, .1)
        count = 6 if k == 0 else 4
        for i in range(count):
            c = w.length * (i + .5) / count
            w.panel(c, 5.6, 3.1, 2.4, WHITE, .05)
            for j in (-1, 0, 1):
                w.panel(c + j, 5.7, .9, 2.2, HALL if k == 0 and i in (1, 4) else DEEP, .09)
    main = [(-77.5, 20), (-34.6, 20), (-34.6, 58.4), (-45, 58.4), (-45, 60.5), (-61.2, 60.5), (-61.2, 45.6), (-77.5, 45.6)]
    block(m, main, 8.65, DARK)
    for a, b, k in ((1, 2, 21), (4, 5, 22), (6, 7, 23), (7, 0, 24)):
        w = m.wall(main[a], main[b])
        row(m, w, spread(w.length, 3.4), (4.6,), 1.7, 2.0, seed=k, old=False)
    block(m, [(-35, 51.4), (-30.5, 51.4), (-30.5, 61), (-35, 61)], 8.8, PALE)
    m.wall((-30.5, 52), (-30.5, 60.5)).panel(4.2, .3, 5.5, 7.2, DEEP, .08)
    block(m, [(-85, 6), (-78.1, 6), (-78.1, 60), (-85, 60)], 3.2, DARK)
    block(m, [(-78.1, 45.6), (-61.2, 45.6), (-61.2, 60), (-78.1, 60)], 3.2, DARK)
    block(m, [(-47.1, 14), (-43.7, 14), (-43.7, 20.5), (-47.1, 20.5)], 3.95, STONE)
    units(m, ((-72.5, 25.5, 5, 2.3), (-54, 25.5, 5.5, 2.3)), 8.6, 3)
    units(m, ((-39, 28.5, 2.4, 10.5), (-41, 48, 5, 2)), 8.6, 2.4)
    units(m, ((-62.5, 17.2, 6.4, 2.6),), 9.9)
    units(m, ((-71, 54, 7, 4),), 3.2, 2)


# The 2008 entrance and classroom quad

def curtain_wall(m, w, a, b, z, top, nx, nz):
    w.panel((a + b) / 2, z, b - a, top - z, DEEP, .08)
    lit_cells = {(1, nz - 2), (nx - 2, nz - 1)} if nx > 2 and nz > 1 else {(0, 0)}
    for i, j in lit_cells:
        w.panel(a + (b - a) * (i + .5) / nx, z + (top - z) * j / nz, (b - a) / nx, (top - z) / nz, HALL, .11)
    if m.detail:
        for i in range(nx + 1):
            w.panel(a + (b - a) * i / nx, z, .1, top - z, COPING, .15)
        for i in range(nz + 1):
            w.panel((a + b) / 2, z + (top - z) * i / nz - .05, b - a, .1, COPING, .16)


def fin(m, a, b, top, tint=PANEL):
    """A leaning metal blade beside each entrance."""
    (x0, y0), (x1, y1) = a, b
    w = m.wall(a, b)
    ox, oy = w.sn * .4, -w.cs * .4
    lean = .82
    p0, p1 = (x0, y0), (x0 + (x1 - x0) * lean, y0 + (y1 - y0) * lean)
    for d, flip in ((1, False), (-1, True)):
        q = [(p0[0] + d * ox, p0[1] + d * oy, 0), (p1[0] + d * ox, p1[1] + d * oy, 0),
             (x1 + d * ox, y1 + d * oy, top), (x0 + d * ox, y0 + d * oy, top)]
        m.quad(*(q[::-1] if flip else q), tint)
    f, g = (p1[0] + ox, p1[1] + oy, 0), (p1[0] - ox, p1[1] - oy, 0)
    h, i = (x1 - ox, y1 - oy, top), (x1 + ox, y1 + oy, top)
    m.quad(f, g, h, i, tint)
    m.quad(i, h, (x0 - ox, y0 - oy, top), (x0 + ox, y0 + oy, top), COPING)


def quad(m):
    base = 0
    m.prism(QUAD, base, 8.1, BRICK, cap=False)
    m.cap(QUAD, 8.0, MEMBRANE, [COURT[::-1]])
    walls = m.walls(QUAD)
    for w in walls:
        w.box(w.length / 2, 7.75, w.length, .3, .5, COPING)
    for w in m.walls(COURT[::-1]):
        w.panel(w.length / 2, 0, w.length, 8.1, "cfc8b9", 0)
        w.box(w.length / 2, 7.9, w.length, .3, .35, COPING)
        row(m, w, spread(w.length), (.4, 4.6), 1.3, 2.0, seed=31, old=False)
    m.quad(*[(x, y, .05) for x, y in COURT], turf("77884f"))
    for x, y, h in ((82, -10, 7), (88, -2, 6), (94, -9, 7.5), (87, -13, 5.5), (96, 1, 6)):
        m.tree(x, y, .05, h, "maple")
    # Brick classroom walls. The indices follow QUAD.
    for i in (9, 11, 12, 13, 14):
        w = walls[i]
        if w.length > 5:
            row(m, w, spread(w.length), LEVELS, 1.3, 2.0, seed=32 + i, old=False)
    # Pale entrance block between the 1930 ends and the quad.
    for i in (17, 18, 19, 20, 21, 22, 23):
        w = walls[i]
        w.panel(w.length / 2, base, w.length, 7.7, PALE, .04)
    curtain_wall(m, walls[16], .5, walls[16].length - .5, .1, 7.4, 6, 4)
    curtain_wall(m, walls[17], 4, 11, .4, 7, 5, 4)
    curtain_wall(m, walls[20], .3, walls[20].length - .3, .1, 7.2, 3, 4)
    curtain_wall(m, walls[1], .2, walls[1].length - .2, .1, 7.4, 4, 4)
    row(m, walls[18], (3.5, 6, 8.5), LEVELS, 1.3, 2.0, seed=50, old=False)
    row(m, walls[22], (3.5, 6, 8.5), LEVELS, 1.3, 2.0, seed=51, old=False)
    fin(m, (56.9, 22.6), (61.5, 21.4), 9.6)
    fin(m, (45.2, 9.8), (42.7, 1.2), 9.6)
    m.box(48.3, 6.4, 0, 5, 3.4, .3, PALE)
    west(m, base)
    # East end: a tall metal gable over the parking lot.
    x0, x1 = 101.5, 124.5
    shed(m, (x1, 57), (x0, 57), (x0, 49), (x1, 49), 7.2, 13, base, PANEL)
    for x, side in ((x0, -1), (x1, 1)):
        p = [(x, 43, 8), (x, 49, 8), (x, 49, 13)]
        p = p if side > 0 else p[::-1]
        m.tri(*p, BRICK)
        m.tri(*[(x - side * .5, b, c) for _, b, c in p[::-1]], BRICK)
        m.beam((x, 43, 8), (x, 49, 13), .2, COPING, 4)
        w = m.wall((x, 49), (x, 57)) if side > 0 else m.wall((x, 57), (x, 49))
        row(m, w, (1.7, 4, 6.3), (4.6,), 1.3, 2.0, seed=40 + side, old=False)
        c = 1.2 if side > 0 else 6.8
        k = 14 if m.detail else 7
        for i in range(k):
            a, b = tau * i / k, tau * (i + 1) / k
            m.tri(w.pt(c, 9.6, .06), w.pt(c + 1.1 * cos(a), 9.6 + 1.1 * sin(a), .06),
                  w.pt(c + 1.1 * cos(b), 9.6 + 1.1 * sin(b), .06), "5d6b74")
    w = m.wall((x1, 57), (x0, 57))
    curtain_wall(m, w, 8, 15, .1, 6.4, 5, 4)
    row(m, w, (2.6, 5, 18, 20.4), LEVELS, 1.3, 2.0, seed=43, old=False)
    # The cafeteria roof lies just below the front lawn. Show it as a low deck.
    block(m, CAFE, .35, BRICK, MEMBRANE)
    units(m, ((64.5, 2.8, 2.6, 12), (64.5, -21.5, 2.6, 11), (112.7, -21.5, 2.6, 11), (112.7, 26, 2.8, 10),
              (112.7, 41, 2.8, 11), (91.5, -29.2, 11, 3), (107.5, 10.5, 9.5, 3), (44.4, 31, 2.8, 11), (62, 14.6, 5.6, 2.8)), 8.1, 1.9)
    units(m, ((112.7, 15.5, 2.8, 3), (47, 45, 5, 5)), 8.1, 1.7)
    units(m, ((84.8, 38, 6, 5),), .3)


def west(m, base):
    """Shed roofs along the outside of the quad, high edges inward."""
    parts = [((64.8, -47.2), (109.7, -47.2), (109.7, -36.8), (64.8, -36.8), 3.3, 11.2, PANEL),
             ((61, -44.2), (64.8, -44.2), (64.8, -36.8), (61, -36.8), 5.6, 11.2, BRICK),
             ((109.7, -44.2), (113.5, -44.2), (113.5, -36.8), (109.7, -36.8), 5.6, 11.2, BRICK),
             ((51.9, -42), (61, -42), (61, -32.4), (51.9, -32.4), 3.6, 10.6, BRICK),
             ((113.5, -42.6), (124.5, -42.6), (124.5, -32.4), (113.5, -32.4), 3.2, 10.6, BRICK),
             ((51.9, 8), (51.9, -32.4), (55.8, -32.4), (55.8, 8), 7.7, 10.5, BRICK)]
    for i, (a, b, c, d, eave, peak, tint) in enumerate(parts):
        shed(m, a, b, c, d, eave, peak, base, tint)
        w = m.wall(a, b)
        if w.length > 5:
            row(m, w, spread(w.length), LEVELS if eave > 7 else LEVELS[:1], 1.3, 2.0, seed=60 + i, old=False)
    m.box(50.8, -33, 0, 2.4, 14, 6.1, PANEL)


def build(m):
    main_bar(m)
    pavilion(m, -29.1)
    pavilion(m, 29.1)
    portico(m)
    cupola(m)
    rear(m)
    north(m)
    quad(m)
