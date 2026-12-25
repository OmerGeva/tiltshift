"""Shrine Auditorium and Expo Hall, 1926, 665 West Jefferson Boulevard.

The entrance front faces Royal Street on -Y. +X runs toward Jefferson
Boulevard and -X toward 32nd Street. Extents and heights are fitted to the
2023 federal lidar. Openings and ornament are simplified estimates.
"""
from math import cos, pi, radians, sin, tau

import mapbox_earcut as earcut
import numpy as np

from art import glass, metal, rectangle, warm, washed
from details import flag

PLACE = dict(
    name="Shrine Auditorium",
    at=[-118.2816, 34.0233],
    angle=242,
    group="attraction",
    view=[-10, 4, 9, 18.3, 57, 76],
    detail=150,
    replace=[[[-30.5, -33.0], [38.2, -33.0], [38.2, -29.5], [50.5, -29.5], [50.5, 54.6], [-27.6, 54.6],
              [-27.6, 51.7], [-120.6, 51.7], [-121.6, 48.1], [-121.6, 11.0], [-120.6, 7.6], [-59.0, 7.6],
              [-59.0, -28.6], [-49.7, -28.6], [-49.7, -34.8], [-30.5, -34.8]]],
)

WALL = "e6cab4"
SHADE = "cfb19c"
ORNAMENT = washed("a79c86")
DEEP = washed("8b806d")
ROOF = "d3d5d2"
SEAM = "c5c8c7"
TAR = "b0aca3"
DOME = washed("dba348")
DRUM = "ead4c2"
BRONZE = metal("6d5a42")
FRAME = metal("3c3b39")
UNIT = "a9b1af"
PANE = glass("3a4750")
DOOR = glass("2c3336")
LAMP = warm("4a4d4c")             # dark panes by day, lit at night
BLIND = "c0ab99"
STEEL = metal("77746e")

W, E = -27.5, 32.4                # long side walls of the auditorium
FRONT, BACK = -23.6, 54.6
STAGE = 36.8                      # start of the taller stage end
FACE, UPPER = -31.7, -30.7        # lower and upper planes of the entrance front
LEDGE, CORNICE = 14.7, 21.9
TOWERS = (-25.1, 29.9)
AXIS = 2.35                       # centre of the five entrance arches
BAY = 7.85


def face(w, outer, holes, tint, out=0.):
    """An upright wall with real openings. Points are along the wall and up."""
    pts = outer + [p for h in holes for p in h]
    ends = np.cumsum([len(outer)] + [len(h) for h in holes], dtype=np.uint32)
    for i, j, k in earcut.triangulate_float64(np.array(pts, float), ends).reshape(-1, 3):
        w.model.tri(*[w.pt(*pts[q], out) for q in (i, j, k)], tint)


def horseshoe(s, z, r, point, n, drop=30):
    """Pointed horseshoe curve from the right springing to the left."""
    half = []
    for i in range(n + 1):
        t = -drop + (90 + drop) * i / n
        half.append((r * cos(radians(t)), r * sin(radians(t)) + point * max(0, t / 90) ** 3))
    return [(s + x, z + y) for x, y in half] + [(s - x, z + y) for x, y in half[-2::-1]]


def fan(w, ring, tint, out):
    a = ring[0]
    for b, c in zip(ring[1:], ring[2:]):
        w.model.tri(w.pt(*a, out), w.pt(*b, out), w.pt(*c, out), tint)


def opening(w, s, z, width, h, tint, trim=.22, out=.05, drop=20):
    """Small horseshoe window in a flat ornamental frame."""
    m, n = w.model, 4 if w.model.detail else 2
    r = width / 2
    def shape(r, z, top):
        c = top - r * 1.12
        curve = horseshoe(s, c, r, r * .12, n, drop)
        b = r * cos(radians(drop))
        return [(s - b, z), (s + b, z)] + curve
    if trim and m.detail:
        fan(w, shape(r + trim, z, z + h + trim), ORNAMENT, out)
    fan(w, shape(r, z, z + h), tint, out + .05)


def band(m, x0, y0, x1, y1, z, top, skip=()):
    """Projecting ornamental cornice around a block, with a shadowed bed."""
    for grow, a, b, tint in ((.18, z, z + (top - z) * .42, DEEP), (.42, z + (top - z) * .42, top, ORNAMENT)):
        ring = [(x0 - grow, y0 - grow), (x1 + grow, y0 - grow), (x1 + grow, y1 + grow), (x0 - grow, y1 + grow)]
        m.prism(ring, a, b, tint, bottom=True)


def block(m, x0, y0, x1, y1, z, top, tint=WALL, cap=TAR):
    m.box((x0 + x1) / 2, (y0 + y1) / 2, z, x1 - x0, y1 - y0, top - z, tint, top=cap, bottom=False)


def parapet(m, x0, y0, x1, y1, z, top, t=.35, tint=WALL):
    block(m, x0, y0, x1, y0 + t, z, top, tint, tint)
    block(m, x0, y1 - t, x1, y1, z, top, tint, tint)
    block(m, x0, y0 + t, x0 + t, y1 - t, z, top, tint, tint)
    block(m, x1 - t, y0 + t, x1, y1 - t, z, top, tint, tint)


# ---------------------------------------------------------------- auditorium

ACROSS = [(W + .4, 27.4), (-21.2, 31.7), (-14, 33), (-8, 33.85), (2.3, 34.3), (12, 33.85),
          (18, 33.0), (25.6, 31.6), (E - .4, 27.4)]
VAULT = [(34.4, 27.6), (37, 28.8), (40, 30.2), (43.3, 30.6), (47, 30.1), (50, 28.8), (53.2, 27.0), (BACK - .3, 27.0)]
NORTH = [(FRONT, 28.05), (STAGE - 2, 28.05), (STAGE, 28.6), (39.3, 28.6), (39.3, 30.2), (41.2, 30.2), (41.2, 31.4),
         (47.4, 31.4), (47.4, 30.2), (50.2, 30.2), (50.2, 29.2), (52.2, 29.2), (52.2, 28.05), (BACK, 28.05)]
SOUTH = [(FRONT, 28.05), (STAGE - .2, 28.05), (STAGE - .2, 31.4), (BACK, 31.4)]


def rise(x):
    for (a, za), (b, zb) in zip(ACROSS, ACROSS[1:]):
        if a <= x <= b:
            return za + (zb - za) * (x - a) / (b - a)


def auditorium(m):
    south = m.wall((E, FRONT), (E, BACK))
    north = m.wall((W, BACK), (W, FRONT))
    south_line = [(y - FRONT, z) for y, z in SOUTH]
    north_line = [(BACK - y, z) for y, z in reversed(NORTH)]
    for w, line in ((south, south_line), (north, north_line)):
        face(w, [(0, 0), (w.length, 0)] + line[::-1], [], WALL)
        # Inside faces and tops of the stepped parapets.
        for (a, za), (b, zb) in zip(line, line[1:]):
            if b > a:
                m.quad(w.pt(b, 26.8, -.4), w.pt(a, 26.8, -.4), w.pt(a, za, -.4), w.pt(b, zb, -.4), SHADE)
                m.quad(w.pt(a, za), w.pt(b, zb), w.pt(b, zb, -.4), w.pt(a, za, -.4), WALL)
            elif zb != za:
                p = [w.pt(a, min(za, zb)), w.pt(a, min(za, zb), -.4), w.pt(a, max(za, zb), -.4), w.pt(a, max(za, zb))]
                m.quad(*(p if zb < za else p[::-1]), WALL)
    back = m.wall((E, BACK), (W, BACK))
    face(back, [(0, 0), (back.length, 0), (back.length, 28.05), (0, 28.05)], [], WALL)
    block(m, W + .4, BACK - .4, E - .4, BACK, 26.8, 28.05, WALL, WALL)
    front = m.wall((W, FRONT), (E, FRONT))
    front.panel(front.length / 2, 20, front.length, 8.05, WALL, 0)
    block(m, W + .4, FRONT + .01, E - .4, FRONT + .4, 26.8, 28.05, WALL, WALL)

    # One broad vault, hipped at the front and falling back to the stage roof.
    for (a, za), (b, zb) in zip(ACROSS, ACROSS[1:]):
        def west(z): return FRONT + .4 + (z - 27.2) / .93
        def east(z): return 34.4 - (z - 27.6) / .72
        m.quad((a, FRONT + .4, 27.2), (b, FRONT + .4, 27.2), (b, west(zb), zb), (a, west(za), za), ROOF)
        m.quad((a, west(za), za), (b, west(zb), zb), (b, east(zb), zb), (a, east(za), za), ROOF)
        m.quad((a, east(za), za), (b, east(zb), zb), (b, 34.4, 27.6), (a, 34.4, 27.6), ROOF)
    for (a, za), (b, zb) in zip(VAULT, VAULT[1:]):
        m.quad((W + .4, a, za), (E - .4, a, za), (E - .4, b, zb), (W + .4, b, zb), ROOF)
    if m.detail:
        for y in (-8, 0, 8, 16):
            for (a, za), (b, zb) in zip(ACROSS[1:-1], ACROSS[2:-1]):
                m.quad((a, y, za + .05), (b, y, zb + .05), (b, y + .3, zb + .05), (a, y + .3, za + .05), SEAM)
        for x in (-14, -8, 2.3, 12, 18):
            z = rise(x)
            m.quad((x, -15, z + .06), (x + .3, -15, z + .06), (x + .3, 24, z + .06), (x, 24, z + .06), SEAM)
    for i in range(7):                                       # stage ventilators
        m.column(-18.2 + 6.85 * i, 40.2, 30, 1.15, 3.9, UNIT, 8 if m.detail else 5, 1.25)
    for x, y in ((3.4, -11), (2.6, -3.3), (3.6, 13.3), (3, 20.2), (3.8, 5)):
        block(m, x - .8, y - 1.2, x + .8, y + 1.2, 34, 35.8, UNIT, UNIT)

    # The rooftop sign frame keeps its size. Its face is left blank.
    block(m, 1.0, -1.7, 1.35, 12.6, 37.4, 40.65, "e6ded2", "e6ded2")
    m.quad((1.35, -1.7, 37.4), (1.0, -1.7, 37.4), (1.0, 12.6, 37.4), (1.35, 12.6, 37.4), STEEL)
    for y in (-1.2, 3.4, 8, 12.1):
        m.beam((1.18, y, 34.1), (1.18, y, 37.5), .12, STEEL, 3)
        if m.detail:
            m.beam((3.2, y, 34.1), (1.18, y, 39.4), .08, STEEL, 3)

    block(m, -28.0, 8.7, -25.0, 12.0, 26, 33.6, WALL, SHADE)          # north chimney
    block(m, -28.3, 8.4, -24.7, 12.3, 33.2, 33.8, SHADE, SHADE)
    m.column(-26.5, 10.35, 33.8, .8, .85, SHADE, 6)
    block(m, -27.6, FRONT - .2, -19.3, -17.4, 21.9, 31.8, WALL, TAR)  # turrets behind the domes
    block(m, 24.0, FRONT - .2, 28.3, -17.4, 21.9, 31.9, WALL, TAR)
    if m.detail:
        for i in range(39):                                          # merlons
            y = -16.2 + 1.36 * i
            for x in (W + .2, E - .2):
                if y < STAGE - 2:
                    m.box(x, y, 28.05, .4, .78, .55, WALL, bottom=False)
        for i in range(13):
            m.box(E - .2, STAGE + .6 + 1.38 * i, 31.4, .4, .78, .5, WALL, bottom=False)
        for i in range(30):
            m.box(-18 + 1.42 * i, FRONT + .2, 28.05, .78, .4, .55, WALL, bottom=False)
        for y in (0, 20, 41, 52):
            m.beam((E + .12, y, 12), (E + .12, y, 27), .12, SHADE, 4)
        for y in (-2, 30, 44):
            m.beam((W - .12, y, 16), (W - .12, y, 27), .12, SHADE, 4)
    for y in (-15, 12.4):                                             # blind arches above the wing
        opening(south, y - FRONT, 22.2, 1.5, 2.6, BLIND, .2)


def minaret(m):
    x, y, r = 31.1, 34.0, 2.0
    block(m, x - r, y - r, x + r, y + r, 26, 34.0, WALL, TAR)
    block(m, E, y - r, x + r, y + r, 23.2, 26, WALL, WALL)
    m.quad((E, y - r, 23.2), (E, y + r, 23.2), (x + r, y + r, 23.2), (x + r, y - r, 23.2), SHADE)
    parapet(m, x - r - .15, y - r - .15, x + r + .15, y + r + .15, 33.6, 34.5)
    m.lathe(x, y, [(1.62, 34), (1.62, 34.8), (1.72, 35.5), (1.6, 36.2), (1.15, 36.95), (.5, 37.4), (0, 37.6)],
            DOME, 14 if m.detail else 8)
    m.beam((x, y, 37.4), (x, y, 38.1), .1, BRONZE, 4)
    for w in m.walls(rectangle(x, y, 2 * r, 2 * r)):
        opening(w, r, 29.6, 1.25, 2.7, DOOR, .18)
    w = m.wall((x + r, y - r), (x + r, y + r))
    m.box(x + r + .35, y, 28.9, .9, 1.7, .65, ORNAMENT)
    if m.detail:
        for i in range(5):
            w.box(.4 + .8 * i, 23.2, .36, .5, 1.3, SHADE)


# ----------------------------------------------------------- entrance front

def tower(m, x):
    south = x > 0
    lo, hi = x - 5.6, x + 5.6
    block(m, lo, -33.0, hi + (2.4 if south else 0), -21.6, 0, LEDGE, WALL, TAR)
    band(m, lo, -33.0, hi + (2.4 if south else 0), -21.6, 13.0, LEDGE)
    block(m, x - 5.3, -32.4, x + 5.3, -21.9, LEDGE, CORNICE, WALL, WALL)
    band(m, x - 5.3, -32.4, x + 5.3, -21.9, 20.1, CORNICE)
    y = -27.0
    for i, (half, top) in enumerate(((5.0, 22.8), (4.75, 23.7), (4.45, 24.6), (4.15, 25.4))):
        block(m, x - half, y - half, x + half, y + half, (21.9, 22.8, 23.7, 24.6)[i], top, DRUM, DRUM)
    n = 24 if m.detail else 12
    m.column(x, y, 25.4, 3.72, 3.9, DRUM, n, cap=False)
    m.lathe(x, y, [(3.72, 29.0), (3.98, 29.1), (3.98, 29.45), (3.82, 29.5)], ORNAMENT, n)
    curve = [(3.82, 29.5), (3.95, 30.5), (3.86, 31.6), (3.5, 32.8), (2.85, 33.95), (1.9, 34.95), (.85, 35.6), (.4, 35.75)]
    m.lathe(x, y, curve if m.detail else curve[::2] + curve[-1:], DOME, n)
    m.lathe(x, y, [(.75, 35.6), (.5, 36.3), (.28, 36.9), (.62, 37.5), (.62, 37.9), (.2, 38.5), (.16, 39.0)],
            BRONZE, 8 if m.detail else 5)
    ring = [(x + .68 * sin(tau * i / 10), y, 39.7 + .68 * cos(tau * i / 10)) for i in range(10)]
    m.rail(ring if m.detail else ring[::2], .1, BRONZE, 4 if m.detail else 3, True)
    for i in range(16):
        if m.detail or i % 2 == 0:
            a = tau * (i + .5) / 16
            w = m.wall((x + 3.72 * cos(a) + .5 * sin(a), y + 3.72 * sin(a) - .5 * cos(a)),
                       (x + 3.72 * cos(a) - .5 * sin(a), y + 3.72 * sin(a) + .5 * cos(a)))
            w.arch(.5, 26.2, .74, 1.9, LAMP if i % 5 == 2 else DOOR, .06, 5 if m.detail else 3)

    faces = [(m.wall((x - 5.3, -32.4), (x + 5.3, -32.4)), m.wall((lo, -33.0), (hi, -33.0)))]
    if south:
        faces.append((m.wall((x + 5.3, -32.4), (x + 5.3, -21.9)), None))
    else:
        faces.append((m.wall((x - 5.3, -21.9), (x - 5.3, -32.4)), None))
    for up, down in faces:
        for i in (-1, 0, 1):
            up.panel(5.3 + i * .85, 16.9, .42, 2.0, DOOR, .05)
        if down:
            for i in (-1, 1):
                opening(down, 5.6 + i * .95, 7.4, 1.25, 3.3, LAMP if south and i > 0 else PANE, .25)
            down.box(5.6, 6.7, 4.4, 1.0, .5, ORNAMENT, .3)
            for i in (-1, 0, 1):
                down.panel(5.6 + i * 1.5, 1.4, 1.05, 3.4, PANE, .07)
            if m.detail:
                down.panel(5.6, 1.15, 4.7, 4.0, ORNAMENT, .04)


def entrance(m):
    x0, x1 = -19.5, 24.3
    n = 7 if m.detail else 3
    low = m.wall((x0, FACE), (x1, FACE))
    centres = [AXIS + BAY * (i - 2) - x0 for i in range(5)]
    r, zc, drop, point = 2.6, 8.3, 30, .8
    foot = r * cos(radians(drop))
    holes, arcs = [], []
    for s in centres:
        arc = horseshoe(s, zc, r, point, n, drop)
        arcs.append(arc)
        holes.append([(s - foot, .02), (s + foot, .02)] + arc)
    face(low, [(0, 0), (low.length, 0), (low.length, 13), (0, 13)], holes, WALL)
    depth = 1.15
    inner = m.wall((x0, FACE + depth), (x1, FACE + depth))
    for k, (s, hole, arc) in enumerate(zip(centres, holes, arcs)):
        for p, q in zip([hole[-1]] + hole[:1] + [], [hole[0]] + []):
            m.quad(low.pt(*p, -depth), low.pt(*p), low.pt(*q), low.pt(*q, -depth), SHADE)
        for p, q in zip(hole[1:], hole[2:]):
            m.quad(low.pt(*q), low.pt(*q, -depth), low.pt(*p, -depth), low.pt(*p), SHADE)
        inner.panel(s, 0, 2 * r + .1, 12.2, WALL, 0)
        # Archivolt
        outer = horseshoe(s, zc, r + .62, point + .1, n, drop - 6)
        for (a, b), (c, d) in zip(zip(arc, arc[1:]), zip(outer, outer[1:])):
            m.quad(low.pt(*a, .16), low.pt(*c, .16), low.pt(*d, .16), low.pt(*b, .16), ORNAMENT)
        # Round tracery window, transom and bronze doors
        g = 12 if m.detail else 7
        ring = [(s + 2.05 * cos(radians(-52 + 284 * i / g)), 7.85 + 2.05 * sin(radians(-52 + 284 * i / g)))
                for i in range(g + 1)]
        fan(inner, ring, LAMP, .06)
        inner.panel(s, 4.15, 4.1, 1.95, PANE, .06)
        inner.panel(s, .05, 4.3, 3.75, DOOR, .06)
        inner.box(s, 3.75, 4.4, .24, .42, FRAME, .1)
        inner.box(s, 6.02, 3.4, .24, .24, FRAME, .1)
        if m.detail:
            hexa = [(s + .85 * cos(tau * i / 6 + pi / 6), 7.85 + .85 * sin(tau * i / 6 + pi / 6)) for i in range(6)]
            for i in range(6):
                a, b = hexa[i], hexa[(i + 1) % 6]
                m.beam(inner.pt(*a, .1), inner.pt(*b, .1), .05, FRAME, 3)
                t = tau * i / 6 + pi / 6
                end = (s + 1.98 * cos(t), 7.85 + 1.98 * sin(t))
                if end[1] > 6.4:
                    m.beam(inner.pt(*a, .1), inner.pt(*end, .1), .05, FRAME, 3)
            for i in range(-3, 4):
                inner.panel(s + i * .56, 4.15, .07, 1.9, FRAME, .1)
                inner.panel(s + i * .56, .05, .1 if i else .18, 3.7, washed("6f8a84") if i else FRAME, .1)
    for i in range(6):                                                # paired columns
        s = AXIS + BAY * (i - 2.5) - x0
        for side in (-1, 1):
            if (i == 0 and side < 0) or (i == 5 and side > 0):
                continue
            at = low.xy(s + side * 1.12, .18)
            m.column(*at, .5, .27, 5.6, ORNAMENT, 8 if m.detail else 4, cap=False)
            if m.detail:
                m.box(*at, 0, .85, .85, .5, ORNAMENT, bottom=False)
        if 0 < i < 5:
            low.box(s, 6.1, 3.3, .75, .95, ORNAMENT, .2)
        else:
            low.box(s + (1.0 if i == 0 else -1.0), 6.1, 1.3, .75, .95, ORNAMENT, .2)
    # Carved belt, set-back arcade and upper cornice
    mid = (x0 + x1) / 2
    for z, h, d, tint in ((13.0, .75, .2, DEEP), (13.75, .95, .45, ORNAMENT)):
        m.box(mid, (FACE - d + UPPER) / 2, z, x1 - x0, UPPER - FACE + d, h, tint)
    high = m.wall((x0, UPPER), (x1, UPPER))
    high.panel(high.length / 2, LEDGE, high.length, 5.6, WALL, 0)
    pitch = BAY / 4
    for i in range(21):
        s = AXIS + pitch * (i - 10) - x0
        blank = i % 4 == 0
        opening(high, s, 15.35, 1.36, 3.0, BLIND if blank else LAMP if i in (2, 7, 13, 14, 19) else PANE, .24, .05, 14)
        if m.detail:
            if not blank:
                high.panel(s, 15.35, .06, 2.9, FRAME, .13)
                for z in (16.1, 16.9, 17.6):
                    high.panel(s, z, 1.3, .06, FRAME, .13)
            m.column(*high.xy(s - pitch / 2, .16), 15.1, .11, 2.0, ORNAMENT, 5, cap=False)
    if m.detail:
        high.box(high.length / 2, 14.9, high.length, .35, .22, ORNAMENT, .1)
        for z in (13.32, 20.35):                                      # small dentils cast the relief
            w = low if z < 14 else high
            for i in range(44):
                w.box(.5 + i * .996, z, .5, .3, .4, ORNAMENT, .32)
    for z, h, d, tint in ((20.1, .75, .18, DEEP), (20.85, 1.05, .42, ORNAMENT)):
        m.box(mid, UPPER + .2 - d / 2, z, x1 - x0, d + .4, h, tint)
    m.quad((x0, UPPER, 21.0), (x1, UPPER, 21.0), (x1, FRONT, 21.0), (x0, FRONT, 21.0), TAR)
    mast(m)


def mast(m):
    x, y, z, h = 2.4, -29.9, 21.0, 13.0
    flag(m, x, y, z, h, .72)
    if not m.detail:
        w = m.wall((x, y), (x + 2.8, y))
        for out, flip in ((.02, False), (-.02, True)):
            p = [w.pt(0, z + 11.3, out), w.pt(2.8, z + 11.1, out), w.pt(2.8, z + 12.5, out), w.pt(0, z + 12.7, out)]
            m.quad(*(p[::-1] if flip else p), "dfa29b")


# ------------------------------------------------------------- side wings

def side_rooms(m):
    """Stair and organ lofts against the long walls of the auditorium."""
    # Jefferson side
    block(m, E, -12, 37.4, -6.6, 11, 16.0)
    ends = [(-6.6, 21.0), (-.6, 21.0), (4.6, 18.4), (8.2, 18.4)]
    w = m.wall((37.4, -6.6), (37.4, 8.2))
    face(w, [(0, 11), (14.8, 11)] + [(y + 6.6, z) for y, z in reversed(ends)], [], WALL)
    for (a, za), (b, zb) in zip(ends, ends[1:]):
        m.quad((E, a, za), (37.4, a, za), (37.4, b, zb), (E, b, zb), WALL)
    m.quad((E, -6.6, 11), (37.4, -6.6, 11), (37.4, -6.6, 21), (E, -6.6, 21), WALL)
    m.quad((37.4, 8.2, 11), (E, 8.2, 11), (E, 8.2, 18.4), (37.4, 8.2, 18.4), WALL)
    block(m, E, 8.2, 37.0, 11.6, 11, 20.2)
    block(m, E, 11.6, 39.0, 24.0, 11, 16.0)
    block(m, E, 48.4, 37.3, BACK, 0, 14.7)
    for s in (2.2, 4.0):
        opening(w, s, 16.6, 1.1, 2.4, PANE, .18)
    w = m.wall((37.4, -12), (37.4, -6.6))
    for i in range(3):
        opening(w, 1.2 + 1.45 * i, 12.6, .95, 2.2, LAMP if i == 1 else PANE, .16)
    # Expo Hall side
    block(m, -32.6, -12, W, -7.1, 10.5, 15.8)
    block(m, -32.6, -7.1, W, 3.7, 10.5, 20.9)
    block(m, -32.6, 3.7, W, 7.8, 10.5, 19.0)
    block(m, -35.6, 7.8, W, 13.3, 10.5, 16.0)
    block(m, -35.6, 13.3, W, 23.8, 10.5, 19.9)
    block(m, -32.4, 9.8, -28.4, 13.3, 16.0, 20.1, SHADE)
    w = m.wall((-32.6, 3.7), (-32.6, -7.1))
    for s in (1.6, 3.4):
        for z in (13.0, 16.4):
            w.panel(s, z, 1.1, 1.8, PANE, .06)


def jefferson(m):
    """Two-storey street wing with shopfront arches along Jefferson."""
    x0, x1, y0, y1 = E, 50.5, -29.5, BACK
    top, z = 11.3, 12.3
    block(m, 38.2, y0, x1, -21.6, 0, top)
    block(m, x0, -21.6, x1, y1, 0, top)
    for a, b, c, d in ((x1 - .4, y0, x1, y1), (38.2, y0, x1 - .4, y0 + .4), (x0, y1 - .4, x1 - .4, y1)):
        block(m, a, b, c, d, top, z, WALL, ORNAMENT)
    w = m.wall((x1, y0), (x1, y1))
    f = m.wall((38.2, y0), (x1, y0))
    for side in (w, f):
        side.box(side.length / 2, 10.3, side.length, .5, .7, DEEP, 0)
        side.box(side.length / 2, 11.0, side.length + (0 if side is w else .5), .9, 1.2, ORNAMENT, 0)
        if m.detail:
            count = int(side.length / 1.0)
            for i in range(count):
                side.box(.5 + i * side.length / count, 10.55, .45, .3, .42, ORNAMENT, .33)
    # Openings by distance from the Royal Street corner. The mix is a count
    # from photographs, with bay widths estimated.
    dark = lambda k: LAMP if k in (2, 7, 12, 13, 21, 26) else PANE
    k = 0
    def upper(s):
        nonlocal k
        opening(w, s, 6.4, 1.35, 3.0, dark(k), .24)
        k += 1
    for i in range(5):
        upper(3.0 + 1.95 * i)
        opening(w, 3.0 + 1.95 * i, 1.0, 1.35, 3.6, BLIND, .2)
    for i in range(4):
        upper(16.4 + 2.35 * i)
        opening(w, 16.4 + 2.35 * i, 1.0, 1.45, 3.6, BLIND, .2)
    for i in range(6):
        s = 29.6 + 5.15 * i
        for d in (-.95, .95):
            upper(s + d)
        opening(w, s, .05, 3.8, 4.5, DOOR, .42, .05, 12)
        w.panel(s, .1, 1.5, 2.5, LAMP if i in (1, 4) else PANE, .16)
        w.box(s - 2.58, 0, .55, .4, 3.0, ORNAMENT, .1)
    w.box(29.6 + 5.15 * 5.5, 0, .55, .4, 3.0, ORNAMENT, .1)
    for i in range(4):
        upper(62.0 + 2.35 * i)
        opening(w, 62.0 + 2.35 * i, 1.0, 1.45, 3.6, BLIND, .2)
    for i in range(3):
        upper(73.6 + 3.7 * i)
        opening(w, 73.6 + 3.7 * i, .1 if i == 1 else 1.0, 1.9, 3.4 if i == 1 else 3.6, DOOR if i == 1 else BLIND, .24)
        w.box(73.6 + 3.7 * i, 5.75, 2.3, .8, .55, ORNAMENT, .2)
    for i in range(5):
        opening(f, 2.5 + 1.85 * i, 6.4, 1.3, 3.0, LAMP if i == 3 else PANE, .24)
    for i in range(3):
        f.panel(3.2 + 3.0 * i, 1.3, 2.0, 3.4, BLIND, .06)
    if m.detail:
        for s in (14.4, 26.3, 59.2, 71.4):
            w.box(s, 0, .45, .3, 10.3, WALL, .05)
    for y, h in ((-10, 2.2), (-5, 2.5), (8.5, 2.4)):                  # roof plant
        block(m, 40.5, y - 1.6, 43.6, y + 1.6, top, top + h, UNIT, UNIT)
    if m.detail:
        block(m, 43, 46.2, 46, 48.4, top, 12.2, UNIT, UNIT)


def north_wing(m):
    """Lower wing beside the Royal Street entrance, with its single-storey front."""
    x0, x1, y0, y1 = -49.7, W, -28.7, 7.8
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.sides(ring, 0, ring, 10.4, WALL)
    m.quad((x0, y0, 10.6), (x1, y0, 10.6), (x1, y1, 11.9), (x0, y1, 11.9), TAR)
    block(m, x0, y0, -30.7, y0 + .4, 10.4, 12.4, WALL, ORNAMENT)
    block(m, x0, y0 + .4, x0 + .4, y1, 10.4, 12.4, WALL, WALL)
    f = m.wall((x0, y0), (-30.7, y0))
    f.box(f.length / 2, 10.3, f.length, .5, .7, DEEP)
    f.box(f.length / 2, 11.0, f.length, .8, 1.3, ORNAMENT)
    for i in range(3):
        for d in (-.95, .95):
            opening(f, 3.4 + 6.1 * i + d, 6.7, 1.25, 2.8, LAMP if (i, d) == (1, .95) else PANE, .22)
        for d in (-1.0, 1.0):
            f.panel(3.4 + 6.1 * i + d, 4.4, 1.2, 1.3, PANE, .06)
    block(m, x0, -34.8, -30.7, y0, 0, 3.9)
    f = m.wall((x0, -34.8), (-30.7, -34.8))
    f.box(f.length / 2, 3.5, f.length, .3, .55, ORNAMENT, .05)
    for i in range(4):
        opening(f, 2.4 + 4.7 * i, .05, 3.0, 3.1, LAMP if i in (0, 2) else DOOR, .3, .04, 10)
    block(m, -59.0, -28.4, x0, 7.6, 0, 3.8)
    block(m, x0 + .4, -17.0, -45.5, -6.3, 10.9, 14.6)
    for x, y in ((-44, -24), (-40, -18), (-36.5, -10), (-42, -2), (-38, 3)):
        m.column(x, y, 10.6, .62, 1.6, UNIT, 7 if m.detail else 4)


def expo(m):
    x0, x1 = -108.5, W
    y0, y1, a, b = 7.6, 51.7, 15.5, 43.5
    ridge = 29.6
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.sides(ring, 0, ring, 12.2, WALL)
    m.cap([(x0, y0), (x1, y0), (x1, a), (x0, a)], 11.4, TAR)
    m.cap([(x0, b), (x1, b), (x1, y1), (x0, y1)], 11.4, TAR)
    for y, side in ((y0, 1), (y1, -1)):
        lo, hi = sorted((y, y + side * .35))
        block(m, x0, lo, x1, hi, 11.3, 12.2, WALL, WALL)
    # Clerestory nave with a shallow skylit roof
    for w, flip in ((m.wall((x0, a), (x1, a)), 1), (m.wall((x1, b), (x0, b)), -1)):
        w.panel(w.length / 2, 11.4, w.length, 2.3, SHADE, 0)
        for i in range(13):
            w.panel(3.1 + 6.1 * i, 11.9, 4.6, 1.2, PANE, .06)
    m.quad((x0, a, 13.7), (x1, a, 13.7), (x1, ridge, 16.15), (x0, ridge, 16.15), ROOF)
    m.quad((x0, ridge, 16.15), (x1, ridge, 16.15), (x1, b, 13.7), (x0, b, 13.7), ROOF)
    for i in range(13):
        x = x0 + 6.13 * (i + 1)
        if x < -36:
            for lo, hi in ((y0 + .3, a), (b, y1 - .3)):
                block(m, x - .16, lo, x + .16, hi, 11.4, 12.7, WALL, WALL)
        if m.detail:
            for lo, hi, zl, zh in ((a, ridge, 13.74, 16.19), (ridge, b, 16.19, 13.74)):
                m.quad((x - .15, lo, zl), (x + .15, lo, zl), (x + .15, hi, zh), (x - .15, hi, zh), SEAM)
    if m.detail:
        for y in (20.2, 24.9, 34.3, 38.9):
            z = 16.21 - .176 * abs(y - ridge)
            m.quad((x0, y - .12, z), (x1, y - .12, z), (x1, y + .12, z), (x0, y + .12, z), SEAM)
    for x, y in ((-98.2, 12), (-86, 12), (-68.3, 12), (-50, 12), (-99.6, 47.2), (-81.4, 47.2), (-69.6, 47.2), (-45.2, 47.2)):
        block(m, x - 2.1, y - 1.3, x + 2.1, y + 1.3, 11.4, 13.65, UNIT, UNIT)
    block(m, -33.2, 45.2, -29.4, 49.2, 11.4, 17.5, WALL, TAR)
    # 32nd Street front
    f0, y0, y1 = -121.6, 11.0, 48.0
    m.sides([(f0, y0), (x0, y0), (x0, y1), (f0, y1)], 0, [(f0, y0), (x0, y0), (x0, y1), (f0, y1)], 13.2, WALL)
    m.quad((f0, y0, 13.2), (x0, y0, 14.2), (x0, y1, 14.2), (f0, y1, 13.2), TAR)
    parapet(m, f0, y0, x0, y1, 13.0, 14.9)
    for lo, hi in ((7.6, y0), (y1, y1 + 3.7)):
        block(m, f0 + 1, lo, x0, hi, 0, 9.4)
        w = m.wall((f0 + 1, hi), (f0 + 1, lo))
        w.box(w.length / 2, 9.0, w.length, .4, .8, ORNAMENT)
        opening(w, w.length / 2, .1, 2.0, 5.2, DOOR, .3)
    f = m.wall((f0, y1), (f0, y0))
    f.box(f.length / 2, 13.2, f.length, .4, .6, DEEP)
    f.box(f.length / 2, 13.8, f.length + .3, .8, 1.1, ORNAMENT)
    mid = f.length / 2
    for i in (-1, 0, 1):
        s = mid + 5.7 * i
        opening(f, s, .05, 4.2, 9.0, DOOR, .55, .06, 25)
        fan(f, [(s + 1.5 * cos(tau * j / 8), 6.6 + 1.5 * sin(tau * j / 8)) for j in range(8)], LAMP if i == 0 else PANE, .16)
        if m.detail:
            for d in (-1.4, -.7, 0, .7, 1.4):
                f.panel(s + d, .1, .08, 4.8, FRAME, .16)
    for s in (mid - 2.85, mid + 2.85, mid - 8.4, mid + 8.4):
        for d in (-.4, .4):
            m.column(*f.xy(s + d, .3), 0, .22, 4.6, ORNAMENT, 6 if m.detail else 4, cap=False)
        f.box(s, 4.6, 1.5, .8, .6, ORNAMENT, .25)
    for s in (mid - 13.6, mid + 13.6):
        for d in (-.75, .75):
            opening(f, s + d, 7.2, 1.05, 2.8, PANE, .25)
        f.box(s, 6.4, 3.3, 1.0, .8, ORNAMENT, .4)
    if m.detail:
        for i in range(26):
            f.box(.75 + 1.42 * i, 14.9, .7, .35, .4, WALL, -.2)


def build(m):
    auditorium(m)
    minaret(m)
    for x in TOWERS:
        tower(m, x)
    entrance(m)
    side_rooms(m)
    jefferson(m)
    north_wing(m)
    expo(m)
    # Evening light in the entrance recesses and the Jefferson arcade.
    for i in range(5):
        m.light(AXIS + BAY * (i - 2), FACE - 1.2, 2.2, 7, "ffb765")
