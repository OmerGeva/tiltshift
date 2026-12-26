"""Chhatrapati Shivaji Maharaj Terminus, the 1888 headquarters building in Mumbai.

The front faces west, on the negative Y side, so +X runs south along the
frontage. Two wings enclose a garden court below the ribbed central dome.
"""
from math import cos, pi, sin, tau

from art import (ashlar, brass, circle, clay, glass, leaf, metal, pavers,
                 rectangle, turf, warm, washed)

E, N = 56.4, 35.05                  # half of the published 370 by 230 feet
GROUND = [(-57.4, -36), (57.4, -36), (57.4, 32.4), (8, 32.4), (8, 36), (-8, 36), (-8, 32.4), (-57.4, 32.4)]
PLACE = dict(
    name="Chhatrapati Shivaji Maharaj Terminus", at=[72.8355, 18.9398], angle=-87,
    group="attraction", view=[0, 0, 17, 18.2, 60, 62], detail=95,
    replace=[[(-E, -N), (-28.4, -N), (-28.4, 5), (28.4, 5), (28.4, -N), (E, -N), (E, 31.6),
              (7.2, 31.6), (7.2, N), (-7.2, N), (-7.2, 31.6), (-E, 31.6)]],
    lot=dict(ground=GROUND, surface="plaza"),
)

STONE = ashlar("c39a66")
DEEP = ashlar("a57c50")
TRIM = ashlar("e0d2b4")
BUFF = "e0d2b4"
RED = "a9604b"
GREY = ashlar("a59a84")
SPIRE = ashlar("978c78")
TILE = clay("8d5a48")
PANE = glass("3d3a38")
LAMP = warm("5b4a3c")
IRON = metal("3a3835")
WHITE = washed("eee8da")
FLOOR1, FLOOR2, EAVE, RAIL = 5.6, 11.9, 17.0, 18.1
FRONT, BODY, COURT, BACK = -29.5, -28.5, 13.0, 31.0
INNER, OUTER = 28.4, 56.4


def arch(m, w, s, z, width, h, tint, out, sharp=1.0, n=None):
    """Pointed when sharp is over 1, otherwise round headed."""
    n = n or (8 if m.detail else 4)
    rise = width / 2 * sharp
    spring = z + h - rise
    w.panel(s, z, width, spring - z, tint, out)
    pts = []
    for i in range(n + 1):
        a = pi * i / n
        c = cos(a)
        up = sin(a) if sharp == 1 else (1 - abs(c) ** 1.45) ** .8
        pts.append(w.pt(s + width / 2 * c, spring + rise * up, out))
    mid = w.pt(s, spring, out)
    for a, b in zip(pts, pts[1:]):
        m.tri(mid, a, b, tint)


def opening(m, w, s, z, width, h, key, sharp=1.0, ring=RED, split=True, minor=False):
    lamp = LAMP if key % 7 == 0 else PANE
    if m.detail:
        if split:
            arch(m, w, s, z, width + .75, h + .42, ring, .05, sharp, 6)
        arch(m, w, s, z, width + .3, h + .17, BUFF, .1, sharp, 6 if split else 4)
        arch(m, w, s, z, width, h, lamp, .15, sharp, 6 if split else 4)
    elif split and not minor:
        arch(m, w, s, z, width, h, lamp, .15, sharp, 2)
    else:
        w.panel(s, z, width, h, lamp, .15)
    if m.detail and split:
        w.panel(s, z, .15, h - width * .32, BUFF, .2)


def band(w, z, h, out, tint=TRIM):
    """A string course: its face and top, plus the soffit and ends up close."""
    m, a, b = w.model, -out if w.model.detail else 0, w.length + (out if w.model.detail else 0)
    p, q = lambda s, u, d: w.pt(s, u, d), z + h
    m.quad(p(a, z, out), p(b, z, out), p(b, q, out), p(a, q, out), tint)
    m.quad(p(a, q, out), p(b, q, out), p(b, q, -.15), p(a, q, -.15), tint)
    if m.detail and out > .28:
        m.quad(p(a, z, 0), p(b, z, 0), p(b, z, out), p(a, z, out), tint)


def pier(w, s, z, width, out, h, tint):
    """Shallow buttress without hidden faces."""
    m, a, b, q = w.model, s - width / 2, s + width / 2, z + h
    m.quad(w.pt(a, z, out), w.pt(b, z, out), w.pt(b, q, out), w.pt(a, q, out), tint)
    m.quad(w.pt(a, z, 0), w.pt(a, z, out), w.pt(a, q, out), w.pt(a, q, 0), tint)
    m.quad(w.pt(b, z, out), w.pt(b, z, 0), w.pt(b, q, 0), w.pt(b, q, out), tint)
    m.quad(w.pt(a, q, out), w.pt(b, q, out), w.pt(b, q, 0), w.pt(a, q, 0), tint)


def arcade(m, w, bays, seed=0, ground=True):
    """Three storeys. The top loggia has two round arches over each pointed one."""
    pitch = w.length / bays
    wide = min(pitch * .68, 3.3)
    for i in range(bays):
        s = pitch * (i + .5)
        k = i * 5 + seed
        if ground:
            opening(m, w, s, .9, wide, 4.0, k + 3, 1.0, "77756e", minor=True)
        opening(m, w, s, FLOOR1 + 1.05, wide, 4.35, k + 1, 1.3)
        for j in (-1, 1):
            opening(m, w, s + j * pitch * .235, FLOOR2 + 1.1, pitch * .34, 2.85, k + j * 2, split=False)
    for i in range(bays + 1):
        s = min(max(pitch * i, .4), w.length - .4)
        if m.detail:
            pier(w, s, 0, .75, .45, EAVE, STONE)
            pier(w, s, 0, 1.0, .75, 2.6, DEEP)
            x, y = w.xy(s, .1)
            m.column(x, y, RAIL, .42, .9, TRIM, 4, .3, phase=w.angle + pi / 4)
            m.column(x, y, RAIL + .9, .42, 1.3, SPIRE, 4, 0, phase=w.angle + pi / 4)
    courses(m, w)


def courses(m, w, top=True):
    band(w, FLOOR2, .9, .2)
    if top:
        band(w, EAVE - .35, RAIL - EAVE + .35, .22, GREY)
    if m.detail:
        band(w, FLOOR1, .85, .2)
        band(w, EAVE - .35, .35, .42)
        for z in (FLOOR1, FLOOR2):                 # shadow line and pierced balustrade
            band(w, z - .3, .3, .3, DEEP)
            w.panel(w.length / 2, z + .24, w.length - .5, .36, "8c7c62", .24)


def gable(m, w, s, half, foot, apex, thick=.9, rose=None, tint=STONE):
    """A free gable on wall w, with stepped coping and an optional rose."""
    a, b, c = (s - half, foot), (s + half, foot), (s, apex)
    f = [w.pt(*p, .12) for p in (a, b, c)]
    r = [w.pt(*p, .12 - thick) for p in (a, b, c)]
    m.tri(*f, tint)
    m.tri(r[1], r[0], r[2], tint)
    for i in (0, 1) if m.detail or half > 5 else ():
        m.beam(w.pt(*((a, b)[i]), -.3), w.pt(*c, -.3), .42, TRIM, 4 if m.detail else 3)
        if m.detail:
            for t in (.14, .3, .46, .62, .78):
                p, q = (a, b)[i], c
                x, y = w.xy(p[0] + (q[0] - p[0]) * t, -.3)
                m.column(x, y, p[1] + (q[1] - p[1]) * t + .25, .34, .75, GREY, 3, 0)
    if rose:
        z, r = rose
        if m.detail:
            disc(m, w, s, z, r * 1.3, RED, .17)
        disc(m, w, s, z, r * 1.12, BUFF, .22)
        disc(m, w, s, z, r * .92, PANE, .27)
        if m.detail:
            for i in range(4):
                a = pi * i / 4
                u, v = cos(a) * r * .95, sin(a) * r * .95
                p, q = cos(a) * .09, sin(a) * .09
                m.quad(w.pt(s - u + q, z - v - p, .31), w.pt(s + u + q, z + v - p, .31),
                       w.pt(s + u - q, z + v + p, .31), w.pt(s - u - q, z - v + p, .31), BUFF)
            disc(m, w, s, z, r * .3, BUFF, .33)


def disc(m, w, s, z, r, tint, out):
    n = (14 if r > 1 else 8) if m.detail else 6
    p = [w.pt(s + r * cos(tau * i / n), z + r * sin(tau * i / n), out) for i in range(n)]
    for i in range(1, n - 1):
        m.tri(p[0], p[i], p[i + 1], tint)


def group(m, x, y, z, h):
    """Weathered figure group on a gable, kept as a simple silhouette."""
    m.box(x, y, z - .5, 1.3, 1.1, .9, GREY)
    m.column(x, y, z + .4, .62, h * .62, GREY, 6, .34)
    m.column(x, y, z + .4 + h * .62, .3, h * .3, GREY, 5, .14)
    if m.detail:
        for d in (-.62, .62):
            m.column(x + d * .8, y + d * .3, z + .4, .4, h * .5, GREY, 5, .16)


def finial(m, x, y, z, h):
    m.column(x, y, z, .1, h, IRON, 4, .03)
    if m.detail and h > 1.5:
        m.column(x, y, z + h * .2, .28, .22, GREY, 6)


def roof(m, x0, x1, y0, y1, z, ridge, along):
    """Tiled gable roof with its ridge on one axis."""
    if along == "x":
        c = (y0 + y1) / 2
        m.quad((x0, y0, z), (x1, y0, z), (x1, c, ridge), (x0, c, ridge), TILE)
        m.quad((x1, y1, z), (x0, y1, z), (x0, c, ridge), (x1, c, ridge), TILE)
        ends = ((x0, c, ridge), (x1, c, ridge))
    else:
        c = (x0 + x1) / 2
        m.quad((x1, y0, z), (x1, y1, z), (c, y1, ridge), (c, y0, ridge), TILE)
        m.quad((x0, y1, z), (x0, y0, z), (c, y0, ridge), (c, y1, ridge), TILE)
        m.tri((x0, y0, z), (x1, y0, z), (c, y0, ridge), STONE)
        m.tri((x1, y1, z), (x0, y1, z), (c, y1, ridge), STONE)
        ends = ((c, y0, ridge), (c, y1, ridge))
    if m.detail:
        m.wire(*ends, .2, RED)


def turret(m, x, y, z, r, top, tip, n=8):
    """A corbelled corner shaft with a small stone cap."""
    if m.detail:
        m.column(x, y, z - 1.5, .25, 1.5, TRIM, n, r * 1.15, cap=False)
        m.column(x, y, top, r * 1.22, .5, TRIM, n, cap=GREY)
    m.column(x, y, z, r, top - z, STONE, n, cap=False)
    m.column(x, y, top, r * 1.15, tip - top, SPIRE, n, 0)
    if m.detail:
        m.column(x, y, z, r * 1.15, .35, TRIM, n)
        for i in range(0, n, 2):
            a = tau * (i + .5) / n
            c = r * 1.01
            m.wire((x + c * cos(a), y + c * sin(a), z + 1.4), (x + c * cos(a), y + c * sin(a), top - .7),
                   .12, "5d5348")
        finial(m, x, y, tip - .3, 1.1)


def tower(m, x, y, seed, half=4.0):
    top = 24.6
    ring = rectangle(x, y, 2 * half, 2 * half)
    m.prism(ring, 0, top, STONE, cap=GREY)
    for i, w in enumerate(m.walls(ring)):
        s, k = half, seed + i * 3
        opening(m, w, s, 1.0, 2.8, 3.9, k + 2, ring="77756e", minor=True)
        opening(m, w, s, FLOOR1 + 1.1, 2.5, 4.2, k + 5, minor=True)
        opening(m, w, s, FLOOR2 + 1.1, 2.0, 3.4, k)
        opening(m, w, s, 18.7, 2.7, 4.5, k + 4)
        courses(m, w, False)
        band(w, top, 1.0, .16, GREY)
        if m.detail:
            band(w, 17.6, .45, .3)
            band(w, top - .5, .5, .4)
            w.panel(s, 21.2, 2.7, .14, BUFF, .21)
            for d in (.7, 2 * half - .7):
                pier(w, d, 0, 1.4, .75, 3.4, DEEP)
                pier(w, d, 3.4, 1.1, .5, 1.6, GREY)
    for a in (-1, 1):
        for b in (-1, 1):
            turret(m, x + a * (half - .15), y + b * (half - .15), 18.4, .95, 26.0, 29.6, 6 if m.detail else 4)
    n = 8 if m.detail else 6
    m.column(x, y, top, 2.75, 1.9, STONE, n, phase=pi / 8, cap=GREY)
    m.column(x, y, top + 1.9, 2.5, 8.2, SPIRE, n, .16, phase=pi / 8)
    if m.detail:
        for i in range(4):
            a = tau * i / 4
            u, v = x + 2.3 * cos(a), y + 2.3 * sin(a)
            m.box(u, v, top, 1.25, 1.25, 2.5, STONE, a)
            m.column(u, v, top + 2.5, .92, 1.6, SPIRE, 4, 0, phase=a + pi / 4)
        for z, r in ((28.8, 1.98), (31.4, 1.2)):
            m.column(x, y, z, r, .25, TRIM, n, phase=pi / 8)
    finial(m, x, y, 34.5, 2.7)


def stair(m, x, y, seed):
    """Domed round tower in the corner of the court."""
    n = 16 if m.detail else 8
    r = 4.3 if m.detail else 4.4
    m.column(x, y, 0, r, 22.0, STONE, n, cap=False)
    for z, h, k in ((21.7, .7, .45), (FLOOR2, .9, .25), (FLOOR1, .85, .25), (EAVE - .3, .5, .35))[:4 if m.detail else 1]:
        m.column(x, y, z, r + k, h, TRIM, n, cap=TRIM)
    prof = [(4.1, 22.4), (3.95, 23.7), (3.3, 25.1), (2.1, 26.2), (.5, 26.9)]
    m.lathe(x, y, prof if m.detail else [prof[0], prof[2], prof[4]], SPIRE, n)
    for i in range(16 if m.detail else 8):
        a = tau * (i + .5) / (16 if m.detail else 8)
        # Keep the openings that face the garden.
        if sin(a) > .35 or cos(a) * x > r * x / abs(x) * .06 + .2 * abs(x):
            continue
        q = (x + r * cos(a - .13), y + r * sin(a - .13)), (x + r * cos(a + .13), y + r * sin(a + .13))
        w = m.wall(*q)
        s = w.length / 2
        for j, (z, h) in enumerate(((1, 3.8), (FLOOR1 + 1, 4), (FLOOR2 + 1, 3), (17.9, 3.2))):
            opening(m, w, s, z, .95, h, i * 3 + j * 2 + seed, split=False)
    m.column(x, y, 26.9, .4, .6, TRIM, 6)
    m.column(x, y, 27.5, .22, 1.8, TRIM, 5, .05)


def porte(m, x):
    """Arched carriage porch below each wing gable."""
    y0, y1 = -N, BODY
    half = 9.0
    m.box(x, (y0 + y1) / 2, 5.2, 2 * half, y1 - y0, .7, TRIM, top=GREY)
    m.quad((x - half, y1 - .1, 0), (x + half, y1 - .1, 0), (x + half, y1 - .1, 5.2), (x - half, y1 - .1, 5.2), "4d3f32")
    w = m.wall((x - half, y0 + .2), (x + half, y0 + .2))
    edge, n = [0, .9, 5.7, 6.6, 11.4, 12.3, 17.1, 18], 8 if m.detail else 4
    for a, b in zip(edge[::2], edge[1::2]):
        pier(w, (a + b) / 2, 0, b - a, .2, 5.2, STONE)
    for a, b in zip(edge[1::2], edge[2::2]):
        r, c = (b - a) / 2, (a + b) / 2
        arc = [(c + r * cos(pi * i / n), 2.7 + 2.05 * sin(pi * i / n)) for i in range(n + 1)]
        for (s, z), (t, v) in zip(arc, arc[1:]):
            m.quad(w.pt(t, v, .2), w.pt(s, z, .2), w.pt(s, 5.2, .2), w.pt(t, 5.2, .2), STONE)
            if m.detail:
                m.beam(w.pt(s, z, .22), w.pt(t, v, .22), .17, BUFF, 4)
    gable(m, w, half, 3.6, 5.5, 8.9)
    band(w, 5.9, .75, .15, GREY)
    for i in (-1, 1):
        for j in (-1, 1) if m.detail else (-1,):
            k = 6 if m.detail else 4
            m.column(x + i * half * .97, y0 + .6 if j < 0 else y1 - .8, 0, .62, 6.9, STONE, k, cap=False)
            m.column(x + i * half * .97, y0 + .6 if j < 0 else y1 - .8, 6.9, .62, 1.7, SPIRE, k, 0)
    m.light(x, y0 + 2.6, 2.4, 3.6, "ffc583")


def wing(m, side):
    def wall(a, b):
        """Mirror a wall drawn for the south wing without turning it inside out."""
        return m.wall(a, b) if side > 0 else m.wall((-b[0], b[1]), (-a[0], a[1]))

    x0, x1 = INNER + .8, OUTER - .8
    mid, seed = side * (x0 + x1) / 2, 0 if side > 0 else 3
    ring = [(x0, BODY), (x1, BODY), (x1, BACK), (x0, BACK)]
    if side < 0:
        ring = [(-x, y) for x, y in ring[::-1]]
    m.prism(ring, 0, EAVE, STONE, cap=GREY)
    lo, hi = sorted((side * x0, side * x1))
    roof(m, lo + 1, hi - 1, BODY + .6, BACK - .6, EAVE + .2, 24.1, "y")

    # West front, between the paired towers.
    tower(m, side * (INNER + 4), FRONT + 4, 1 + seed)
    tower(m, side * (OUTER - 4), FRONT + 4, 2 + seed)
    w = wall((INNER + 8, BODY), (OUTER - 8, BODY))
    c = w.length / 2
    for i in range(5):
        s = c + (i - 2) * 1.95
        opening(m, w, s, FLOOR1 + 1.6, 1.35, 3.6, i * 3 + seed, 1.3, split=False)
        opening(m, w, s, FLOOR2 + 1.1, 1.3, 3.2, i * 5 + seed + 1, split=False)
    courses(m, w, False)
    m.box(mid, BODY + .4, EAVE, 12, .8, 1.9, STONE)
    gable(m, w, c, 6.0, 18.9, 25.2, rose=(20.7, 1.6))
    group(m, mid, BODY + .3, 25.4, 2.5)
    porte(m, mid)

    # Garden side: a loggia, the oriel gable and the round tower.
    w = wall((x0, COURT - 3.4), (x0, FRONT + 8))
    arcs = wall((x0, FRONT + 15.4), (x0, FRONT + 8))
    arcade(m, arcs, 2, 4 + seed)
    y0, y1 = FRONT + 15.4, COURT - 3.4
    bay = [(x0 - 1.3, y1), (x0 - 1.3, y0), (x0 + .1, y0), (x0 + .1, y1)]
    if side < 0:
        bay = [(-x, y) for x, y in bay[::-1]]
    m.prism(bay, 0, EAVE + 1.1, STONE, cap=GREY)
    w = wall((x0 - 1.3, y1), (x0 - 1.3, y0))
    s = w.length / 2
    for d in (-1, 0, 1):
        k = 4 * d + seed + 5
        opening(m, w, s + d * 6.6, 1, 3.0, 4.0, k, ring="77756e")
        opening(m, w, s + d * 6.6, FLOOR1 + 1.1, 2.6, 4.2, k + 1)
        opening(m, w, s + d * 6.6, FLOOR2 + 1.1, 2.6, 3.3, k + 5)
    courses(m, w)
    w.box(s, FLOOR1 - .2, 4.4, 2.6, 11.0, TRIM)
    ow = wall((x0 - 2.6, (y0 + y1) / 2 + 2.2), (x0 - 2.6, (y0 + y1) / 2 - 2.2))
    for z, h in ((FLOOR1 + .9, 4.1), (FLOOR2 + 1, 3.0)):
        for d in (-1.25, 0, 1.25):
            opening(m, ow, 2.2 + d, z, .9, h, int(z + d * 4) + seed, split=False)
    gable(m, w, s, 5.4, RAIL, 23.9)
    for d in (-1.25, 0, 1.25):
        opening(m, w, s + d, 18.7, .75, 2.9 if d == 0 else 2.2, 1, split=False)
    group(m, side * (x0 - 1.0), (y0 + y1) / 2, 24.0, 1.7)
    roof(m, min(side * (x0 - 1), mid), max(side * (x0 - 1), mid), (y0 + y1) / 2 - 5.2, (y0 + y1) / 2 + 5.2,
         RAIL, 23.6, "x")
    stair(m, side * (INNER - 1.6), COURT - .9, seed)

    # Long outer flank, with a gable over its middle bays.
    end = BACK - 7 if side > 0 else BACK
    y0, y1 = FRONT + 8, end
    c = 1.2
    arcade(m, wall((x1, y0), (x1, c - 6)), 3, 2 + seed)
    arcade(m, wall((x1, c + 6), (x1, y1)), 4 if side > 0 else 5, 6 + seed)
    bay = [(x1 - .1, c - 6), (x1 + .8, c - 6), (x1 + .8, c + 6), (x1 - .1, c + 6)]
    if side < 0:
        bay = [(-x, y) for x, y in bay[::-1]]
    m.prism(bay, 0, RAIL, STONE, cap=GREY)
    w = wall((x1 + .8, c - 6), (x1 + .8, c + 6))
    for i in range(3):
        opening(m, w, 2 + 4 * i, 1, 2.8, 4, i + seed, ring="77756e")
        opening(m, w, 2 + 4 * i, FLOOR1 + 1.1, 2.5, 4.2, i * 3 + seed + 1, 1.3)
    for i in range(6):
        opening(m, w, 1.4 + 1.84 * i, FLOOR2 + 1.1, 1.25, 2.9, i * 3 + seed + 2, split=False)
    courses(m, w)
    gable(m, w, 6, 6, RAIL, 24.4, rose=(20.3, 1.35))
    group(m, side * (x1 + .4), c, 24.6, 2.1)
    roof(m, min(mid, side * x1), max(mid, side * x1), c - 5.6, c + 5.6, RAIL, 24.0, "x")

    # Station side. The south wing keeps the fifth spire and a plain square tower.
    lo = INNER + 7.4
    hi = OUTER - 8 if side > 0 else x1
    w = wall((hi, BACK), (lo, BACK))
    arcade(m, w, 3 if side > 0 else 5, 1 + seed)
    m.box(side * (lo + hi) / 2, BACK - .4, RAIL, hi - lo, .8, .9, STONE)
    gable(m, w, w.length / 2, w.length / 2, 19, 25, rose=(20.9, 1.55))
    finial(m, side * (lo + hi) / 2, BACK - .3, 25, 2)
    if side > 0:
        tower(m, OUTER - 4, BACK - 3.4, 6)
    h = 23.6 if side > 0 else 18.6
    ring = rectangle(side * (INNER + 3.9), BACK - 2.8, 6.8, 6.8)
    m.prism(ring, 0, h, STONE, cap=GREY)
    for i, w in enumerate(m.walls(ring)):
        band(w, h - .5, .5, .4)
        band(w, h, .8, .16, GREY)
        for d in (2.1, 4.7):
            for z, t in ((1, 3.6), (FLOOR1 + 1.2, 3), (FLOOR2 + 1.2, 2.8), (18.8, 3.4)):
                if z + t < h:
                    opening(m, w, d, z, .95, t, i * 5 + int(z + d), split=False)


def range_(m):
    """The long rear block, with its arcades to the garden and to the station."""
    a = INNER + 1
    m.prism([(-a, COURT), (a, COURT), (a, BACK), (-a, BACK)], 0, EAVE, STONE, cap=GREY)
    roof(m, -a - 4, a + 4, COURT + .7, BACK - .7, EAVE + .2, 22.6, "x")
    for side in (-1, 1):
        lo, hi = sorted((side * 7.2, side * 23.6))
        arcade(m, m.wall((lo, COURT), (hi, COURT)), 5, side + 3)
        lo, hi = sorted((side * 7.0, side * 28.6))
        arcade(m, m.wall((hi, BACK), (lo, BACK)), 6, side + 5)
        for d in (12.2, 18.6) if m.detail else ():         # small paired dormers
            x = side * d
            m.box(x, COURT + 2.2, 17.4, 1.9, 2.4, 2.3, TRIM, top=False)
            w = m.wall((x - .95, COURT + 1), (x + .95, COURT + 1))
            opening(m, w, .95, 18.0, .85, 1.7, 1, split=False)
            gable(m, w, .95, 1.15, 19.7, 21.3, .5)
            roof(m, x - 1.1, x + 1.1, COURT + 1, COURT + 6, 19.6, 21.0, "y")
    # Rear gable on the station side.
    m.prism([(-7, BACK), (7, BACK), (7, N), (-7, N)], 0, 18.6, STONE, cap=GREY)
    w = m.wall((7, N), (-7, N))
    for i in range(3):
        opening(m, w, 3 + 4 * i, 1, 2.7, 4, i + 2, ring="77756e")
        opening(m, w, 3 + 4 * i, FLOOR1 + 1.2, 2.5, 3.8, i * 5 + 2)
    for i in range(6):
        opening(m, w, 2 + 2 * i, FLOOR2 + 1.1, 1.35, 3, i * 4 + 3, split=False)
    courses(m, w, False)
    gable(m, w, 7, 7, 18.6, 25, rose=(20.9, 1.6))
    roof(m, -6.6, 6.6, 24, N - .5, 18.5, 24.7, "y")
    group(m, 0, N - .3, 25.1, 1.6)


def centre(m):
    """Clock gable and slim round turrets in front of the dome."""
    half, y = 7.0, 5.0
    m.prism([(-half, y), (half, y), (half, COURT), (-half, COURT)], 0, 19.6, STONE, cap=GREY)
    w = m.wall((-half, y), (half, y))
    for i in range(3):
        s = half + (i - 1) * 3.5
        opening(m, w, s, .3, 2.6, 4.2, 7 if i == 1 else 2, ring="77756e")
        opening(m, w, s, FLOOR1 + 1.2, 2.6, 4.1, i + 6)
    for i in (-1, 1):
        for j in (-1, 1):
            opening(m, w, half + i * 3.3 + j * .95, FLOOR2 + 1.1, 1.3, 3.1, 7 if i == j else 1, split=False)
        gable(m, w, half + i * 3.3, 2.2, 16.3, 19.2, .4, tint=TRIM)
    courses(m, w, False)
    w.box(half, 12.4, 1.7, 1.2, .5, TRIM)              # the empty canopy under the clock
    w.panel(half, 12.9, 1.2, 3.2, DEEP, .2)
    if m.detail:
        for d in (-.75, .75):
            w.box(half + d, 12.9, .22, 1.1, 3.1, TRIM)
        gable(m, w, half, 1.1, 16.0, 18.2, .4, tint=TRIM)
        for d in (-5.3, -1.75, 1.75, 5.3):
            disc(m, w, half + d, 11.1, .5, BUFF, .3)
    gable(m, w, half, half, 19.6, 26.4)
    roof(m, -half + .4, half - .4, y + .4, 18, 19.5, 26, "y")
    disc(m, w, half, 21.7, 2.15, RED, .2)
    disc(m, w, half, 21.7, 1.85, BUFF, .25)
    disc(m, w, half, 21.7, 1.6, WHITE, .3)
    if m.detail:
        for i in range(12):
            a = tau * i / 12
            m.beam(w.pt(half + 1.18 * sin(a), 21.7 + 1.18 * cos(a), .34),
                   w.pt(half + 1.45 * sin(a), 21.7 + 1.45 * cos(a), .34), .055, IRON, 3)
    for a, d in ((-.92, .85), (.95, 1.25)):
        m.beam(w.pt(half, 21.7, .38), w.pt(half + d * sin(a), 21.7 + d * cos(a), .38), .08, IRON, 3)
    n = 10 if m.detail else 5
    for x in (-half, half):
        m.column(x, y, 0, .55, 9.6, STONE, n, cap=False)
        m.column(x, y, 9.6, .55, 1.6, TRIM, n, 1.5, cap=False)
        m.column(x, y, 11.2, 1.4, 12.3, STONE, n, cap=False)
        for z in (11.2, 16.7, 23.2) if m.detail else ():
            m.column(x, y, z, 1.65, .5, TRIM, n)
        m.column(x, y, 23.7, 1.45, 1.1, TRIM, n, cap=GREY)
        m.column(x, y, 24.8, 1.25, 3.0, SPIRE, n, .1)
        for i in range(n):
            a = tau * i / n
            if m.detail:
                m.beam((x + 1.43 * cos(a), y + 1.43 * sin(a), 17.7),
                       (x + 1.43 * cos(a), y + 1.43 * sin(a), 22.7), .17, WHITE if i % 2 else PANE, 4)
        finial(m, x, y, 27.6, 1.1)


def dome(m):
    y, n = 20.5, 8
    p = pi / 8
    m.box(0, y, EAVE, 15.2, 14.4, 7.0, DEEP, top=GREY, bottom=False)
    r = 6.9
    drum = circle(0, y, r, 8, p)
    m.prism(drum, 24, 35.4, STONE, cap=GREY)
    for i, w in enumerate(m.walls(drum)):
        s = w.length / 2
        if m.detail:
            arch(m, w, s, 25.6, 4.0, 8.9, RED, .06, 1.15)
            arch(m, w, s, 25.6, 3.6, 8.6, BUFF, .12, 1.15)
        for d in (-.78, .78):
            arch(m, w, s + d, 25.9, 1.2, 6.1, LAMP if i in (1, 4, 6) else PANE, .2, n=6 if m.detail else 3)
        band(w, 34.9, .55, .4)
        gable(m, w, s, 2.35, 34.2, 37.6, .5, tint=TRIM)
        if m.detail:
            disc(m, w, s, 32.75, .72, PANE, .2)
            band(w, 24, .7, .35)
            w.panel(s, 28.4, 3.2, .3, BUFF, .26)
            w.box(s, 25.5, 3.4, .9, .8, GREY)
    for i in range(8):
        a = p + tau * i / 8
        c, d = cos(a), sin(a)
        x, v = 7.25 * c, y + 7.25 * d
        tip = (x + 2.3 * c, v + 2.3 * d, 34.9)
        if m.detail:
            m.box(x, v, 22, 1.5, 1.3, 7.5, STONE, a, bottom=False)
            m.box(x - .12 * c, v - .12 * d, 29.5, 1.2, 1.1, 6.6, TRIM, a, bottom=False)
            m.column(x, v, 36.1, .62, 1.7, TRIM, 6, cap=False)
            m.beam((x, v, 34.7), tip, .2, GREY, 4, r2=.13)
        else:
            m.box(x, v, 22, 1.4, 1.2, 14.1, TRIM, a, top=False, bottom=False)
            m.column(x, v, 36.1, .6, 1.7, TRIM, 3, cap=False)
            m.wire((x, v, 34.7), tip, .18, GREY)
        m.column(x, v, 37.8, .7, 2.5, SPIRE, 6 if m.detail else 3, 0)
    prof = [(6.45, 35.4), (6.4, 37.2), (5.95, 39.0), (5.0, 40.8), (3.55, 42.3), (1.8, 43.4), (1.0, 43.8)]
    if not m.detail:
        prof = [prof[i] for i in (0, 2, 3, 4, 6)]
    for (r1, z1), (r2, z2) in zip(prof, prof[1:]):
        m.column(0, y, z1, r1, z2 - z1, GREY, 8, r2, cap=False, phase=p)
    for i in range(8):
        a = p + tau * i / 8
        for (r1, z1), (r2, z2) in zip(prof, prof[1:]):
            u, v = (r1 * cos(a), y + r1 * sin(a), z1), (r2 * cos(a), y + r2 * sin(a), z2)
            if m.detail:
                m.beam(u, v, .27, TRIM, 4)
            else:
                m.wire(u, v, .27, TRIM)
            if m.detail and z1 > 36:
                for t in (.2, .7) if z1 < 42 else (.4,):
                    q = [j + (k - j) * t for j, k in zip(u, v)]
                    m.wire(q, (q[0] + .75 * cos(a), q[1] + .75 * sin(a), q[2] + .45), .13, TRIM)
    # Progress, 14 feet tall, raised torch in one hand and a wheel at her side.
    m.column(0, y, 43.7, 1.25, .5, TRIM, 8)
    m.column(0, y, 44.1, .8, .4, TRIM, 8)
    k = 8 if m.detail else 5
    m.column(0, y, 44.4, .72, 1.9, WHITE, k, .42, cap=False)
    m.column(0, y, 46.3, .42, 1.05, WHITE, k, .5)
    m.column(0, y, 47.35, .22, .62, WHITE, k, .2)
    m.beam((-.4, y, 47.2), (-.72, y - .1, 48.2), .15, WHITE, 4)
    m.column(-.72, y - .1, 48.1, .1, .3, brass("d9a441"), 5, .2)
    m.column(-.72, y - .1, 48.4, .2, .4, brass("e0b04a"), 5, 0)
    m.beam((.42, y, 47.2), (.8, y - .2, 46.0), .14, WHITE, 4)
    if m.detail:
        c = [(.85 + .5 * cos(tau * i / 10), y - .35, 45.3 + .5 * sin(tau * i / 10)) for i in range(10)]
        m.rail(c, .09, WHITE, 3, True)


def garden(m):
    """A planted oval inside the carriage loop, closed by railings to the street."""
    m.cap(GROUND, .05, pavers("bfb3a0"))
    n = 24 if m.detail else 10
    lawn = [(14.5 * cos(tau * i / n), -11.8 + 7.2 * sin(tau * i / n)) for i in range(n)]
    m.prism(lawn, .05, .13, turf("6f8d4e"))
    if m.detail:
        for x in (-8.2, 0, 8.2):
            m.prism(circle(x, -11.8, 2.3, 10), .13, .18, "a9604b")
            m.column(x, -11.8, .18, 1.6, .45, leaf("5d7d42"), 10)
    for side in (-1, 1):
        m.tree(side * 10.2, -1.2, 0, 12.5, "palm")
        m.box(side * 25.2, -12, .05, 3.6, 18, .08, turf("6f8d4e"), bottom=False)
        for y in (-20, -14.6, -9.2, -4):            # clipped mast trees by the wings
            k = 6 if m.detail else 3
            m.column(side * 25.2, y, .1, 1.05, 8.6, leaf("47683a"), k, 0)
        for d in (2.7, 7.4):
            m.box(side * d, -27, 0, 1.7, 1.7, 3.4, STONE, bottom=False)
            if m.detail:
                m.box(side * d, -27, 3.4, 2.1, 2.1, .4, TRIM, bottom=False)
            m.column(side * d, -27, 3.4, .8, 1.9, GREY, 5, .35)
        m.box(side * 18.2, -27, 0, 20, .5, .8, DEEP, bottom=False)
        if m.detail:
            m.box(side * 18.2, -27, 2.15, 20, .12, .12, brass("c49b45"), bottom=False)
            for i in range(26):
                x = side * (8.6 + i * .77)
                m.wire((x, -27, .8), (x, -27, 2.5), .05, IRON)
    m.light(0, 1, 3, 9, "ffc583")


def build(m):
    garden(m)
    range_(m)
    centre(m)
    dome(m)
    for side in (-1, 1):
        wing(m, side)
