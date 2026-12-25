"""Osgoode Hall, 130 Queen Street West, Toronto.

Plan extents follow the City of Toronto massing outline for building 2934.
The record has one height, so storey and block heights are estimates.
Queen Street is on the negative Y side. The central entrance is at x = CX.
"""
from math import cos, pi, sin
from zlib import crc32

from art import (ashlar, brick, glass, metal, rectangle,
                 shingle, standing_seam, warm)

CX = 1.15                      # center of the entrance front
WX, EX = -26.35, 28.65         # centers of the two wings

OUTLINE = [
    (-37, -33.5), (-32.1, -33.5), (-32.1, -36.85), (-20.6, -36.85), (-20.6, -33.5), (-15.65, -33.5),
    (-15.65, -21.4), (-6.7, -21.4), (-6.7, -24), (9.05, -24), (9.05, -21.4), (17.95, -21.4),
    (17.95, -33.6), (22.4, -33.6), (22.4, -36.85), (34.9, -36.85), (34.9, -33.6), (39.35, -33.6),
    (39.35, -21.4), (65.4, -21.4), (65.4, 13.15), (61.8, 13.15), (61.8, 23.75), (63.75, 23.75),
    (63.75, 61.7), (46.05, 61.7), (46.05, 62.8), (27.5, 62.8), (27.5, 27.05), (26.1, 27.05),
    (26.1, -7.4), (21.25, -7.4), (21.25, 63.3), (-42.05, 63.3), (-42.05, 31.55), (-39.6, 31.55),
    (-39.6, 14.5), (-42.05, 14.5), (-42.05, -.45), (-36.95, -.45)]

PLACE = dict(
    name="Osgoode Hall",
    at=[-79.3856, 43.65195],
    angle=16.9,
    group="attraction",
    view=[2, -16, 8, 17.7, 56, 14],
    detail=80,
    replace=[OUTLINE, [-8.2, -28.8, 10.5, -24]],     # and the entrance steps
    lot=dict(ground=[[-43.2, -38.2], [40.5, -38.2], [40.5, -22.6], [66.5, -22.6],
                     [66.5, 64.4], [-43.2, 64.4]], surface="plaza"),
)

SAND = ashlar("cdc0a0")
DEEP = "8f8468"
TRIM = "e2dccb"
PALE = "d8ccaf"
RED = brick("94594b")
BUFF = brick("bba980")
GREY = ashlar("bdb39d")
BASE = ashlar("b8ad96")
SLATE = shingle("5a6168")
COPPER = standing_seam("86ad99")
DECK = "8b8a86"
DARK = "34373a"
IRON = metal("25282b")
PANE = glass("3c4a54")
LAMP = warm("3c4a54")
LANDING = "55585a"

STRING = 7.1                   # top of the ground storey of the front
CAP = 14.5                     # column capitals
CORNICE = 16.2


def ring(x0, y0, x1, y1, o=0):
    return [(x0 - o, y0 - o), (x1 + o, y0 - o), (x1 + o, y1 + o), (x0 - o, y1 + o)]


def band(m, r, z, h, o, tint=TRIM):
    m.prism(ring(*r, o), z, z + h, tint, cap=None if o > .3 or m.detail else False, bottom=o > .3)


def lit(w, s, z, share=4):
    x, y = w.xy(s)
    return crc32(f"{x:.0f}/{y:.0f}/{z:.0f}".encode()) % share == 0


def win(m, w, s, z, wd, h, kind="flat", trim=TRIM, share=4):
    pane = LAMP if lit(w, s, z, share) else PANE
    if kind == "arch":
        n = 8 if m.detail else 4
        if m.detail:
            w.arch(s, z - .1, wd + .5, h + .35, trim, .05, n)
        w.arch(s, z, wd, h, pane, .09, n)
    else:
        if m.detail or kind != "plain":
            w.panel(s, z - .12, wd + .5, h + .36, trim, .05)
        w.panel(s, z, wd, h, pane, .09)
    if not m.detail:
        return
    w.panel(s, z, .07, h - (.15 if kind == "arch" else 0), trim, .12)
    w.panel(s, z + h * .48, wd, .08, trim, .12)
    if kind != "plain":
        w.box(s, z - .3, wd + .7, .34, .18, trim, .08)
    if kind in ("hood", "ped"):
        w.box(s, z + h + .24, wd + .9, .5, .18, trim, .12)
    if kind == "ped":
        a, b, c = (w.pt(s + u, z + h + v, .34) for u, v in ((-.5 * wd - .5, .42), (.5 * wd + .5, .42), (0, .95)))
        d, e, f = (w.pt(s + u, z + h + v, 0) for u, v in ((-.5 * wd - .5, .42), (.5 * wd + .5, .42), (0, .95)))
        m.tri(a, b, c, trim)
        m.quad(c, b, e, f, trim)
        m.quad(a, c, f, d, trim)


def hip(m, r, z, top, o=.55, tint=SLATE, deck=None, inset=None):
    """Hipped roof on a rectangle. An inset gives a flat top."""
    x0, y0, x1, y1 = r[0] - o, r[1] - o, r[2] + o, r[3] + o
    if inset:
        inner = ring(x0 + inset, y0 + inset, x1 - inset, y1 - inset)
        m.prism(ring(x0, y0, x1, y1), z, top, tint, cap=deck or DECK, roof=inner)
        return
    k = min(x1 - x0, y1 - y0) / 2
    if x1 - x0 > y1 - y0:
        a, b = (x0 + k, (y0 + y1) / 2, top), (x1 - k, (y0 + y1) / 2, top)
        c = [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)]
        m.quad(c[0], c[1], b, a, tint)
        m.tri(c[1], c[2], b, tint)
        m.quad(c[2], c[3], a, b, tint)
        m.tri(c[3], c[0], a, tint)
    else:
        a, b = ((x0 + x1) / 2, y0 + k, top), ((x0 + x1) / 2, y1 - k, top)
        c = [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)]
        m.tri(c[0], c[1], a, tint)
        m.quad(c[1], c[2], b, a, tint)
        m.tri(c[2], c[3], b, tint)
        m.quad(c[3], c[0], a, b, tint)


def gable(m, r, z, top, wall):
    """Slate gable with its ridge running north and south."""
    x0, y0, x1, y1 = r
    c = (x0 + x1) / 2
    m.quad((x1, y0, z), (x1, y1, z), (c, y1, top), (c, y0, top), SLATE)
    m.quad((x0, y1, z), (x0, y0, z), (c, y0, top), (c, y1, top), SLATE)
    m.tri((x0, y0, z), (x1, y0, z), (c, y0, top), wall)
    m.tri((x1, y1, z), (x0, y1, z), (c, y1, top), wall)


def block(m, r, eave, wall, cornice=.55, foot=1.3, cap=False):
    m.prism(ring(*r), 0, eave, wall, cap=cap)
    if foot:
        band(m, r, 0, foot, .1, BASE)
    if cornice:
        band(m, r, eave - 1.0, .55, .12)
        band(m, r, eave - .35, .35, cornice)


def chimney(m, x, y, z, top, tint=BUFF, w=1.1, d=.8):
    m.box(x, y, z, w, d, top - z, tint, bottom=False)
    if not m.detail:
        return
    m.box(x, y, top - .35, w + .3, d + .3, .35, DARK if tint is not SAND else TRIM)


def arcade(m, x0, x1, y, depth, arches, half, spring, floor, top, tint, key=PALE):
    """Stone wall facing south with open round arches."""
    n = 8 if m.detail else 5
    edge = [x0] + [e for x in arches for e in (x - half, x + half)] + [x1]
    for a, b in zip(edge[::2], edge[1::2]):
        m.quad((a, y, 0), (b, y, 0), (b, y, top), (a, y, top), tint)
        if m.detail:
            m.box((a + b) / 2, y, spring - .1, b - a + .12, .24, .3, key)
            for i in range(5):
                z = floor + .25 + i * (spring - floor - .5) / 5
                m.quad((a, y - .02, z), (b, y - .02, z), (b, y - .02, z + .07), (a, y - .02, z + .07), DEEP)
    for x in arches:
        arc = [(x + half * cos(pi * i / n), spring + half * sin(pi * i / n)) for i in range(n + 1)]
        for (a, za), (b, zb) in zip(arc, arc[1:]):
            m.quad((b, y, zb), (a, y, za), (a, y, top), (b, y, top), tint)
            m.quad((a, y, za), (b, y, zb), (b, y + depth, zb), (a, y + depth, za), DEEP)
        for e, turn in ((x - half, 1), (x + half, -1)):
            p = [(e, y, 0), (e, y + depth, 0), (e, y + depth, spring), (e, y, spring)]
            m.quad(*p[::turn], DEEP)
        if m.detail:
            m.box(x, y - .08, spring + half - .05, .5, .3, .65, key)
            for i in range(1, 8, 2):
                c, s = cos(pi * i / 8), sin(pi * i / 8)
                r0, r1 = half + .06, half + .75
                t = .05
                m.quad(*[(x + r * c - u * s, y - .02, spring + r * s + u * c)
                         for r, u in ((r0, -t), (r1, -t), (r1, t), (r0, t))], DEEP)


def pediment(m, x0, x1, y, back, z, top, tint, roof=SLATE):
    """Gabled portico roof with a recessed field and dentils."""
    c = (x0 + x1) / 2
    a, b = x0 - .6, x1 + .6
    f = y - .6
    m.tri((x0 + .4, y - .1, z), (x1 - .4, y - .1, z), (c, y - .1, top - .5), PALE)
    for u, v, turn in ((a, z, 1), (b, z, -1)):
        p = [(u, f, v), (c, f, top), (c, f, top - .55), (u, f, v - .1)]
        m.quad(*p[::-turn], tint)
        q = [(u, f, v - .1), (c, f, top - .55), (c, y - .1, top - .55), (u, y - .1, v - .1)]
        m.quad(*q[::-turn], DEEP)
        s = [(u, f, v), (u, back, v), (c, back, top), (c, f, top)]
        m.quad(*s[::-turn], roof)
    if m.detail:
        n = round((x1 - x0) / .75)
        for i in range(n):
            x = x0 + (x1 - x0) * (i + .5) / n
            m.box(x, y - .3, z - .62, .3, .4, .22, tint, top=False)
            h = z + (top - z - .1) * (1 - abs(x - c) / (b - c)) - .66
            if i not in (0, n - 1):
                m.box(x, y - .3, h, .3, .4, .22, tint, top=False)


def columns(m, xs, y, z, top, r):
    for x in xs:
        m.box(x, y, z, 2.5 * r, 2.5 * r, .3, PALE, bottom=False)
        m.column(x, y, z + .3, r, top - z - .85, SAND, 12 if m.detail else 5, r * .86, cap=False)
        m.box(x, y, top - .55, 2.75 * r, 2.1 * r, .55, TRIM)
        if m.detail:
            for u in (-1.25 * r, 1.25 * r):
                m.box(x + u, y, top - .62, .5 * r, 2.3 * r, .4, TRIM)


def urn(m, x, y, z, h):
    m.box(x, y, z - 1.1, .95, .95, 1.25, PALE, bottom=False)
    if m.detail:
        m.lathe(x, y, [(.18, z + .15), (.42, z + h * .33), (.38, z + h * .45), (.14, z + h * .55),
                       (.2, z + h * .8), (0, z + h)], SAND, 7)
    else:
        m.column(x, y, z + .15, .34, h - .15, SAND, 4, 0)


def centre(m):
    x0, x1, y, back = -15.65, 21.25, -21.4, -7.4
    r = (x0, y, x1, back)
    m.prism(ring(*r), 0, 19.4, SAND, cap=False)
    f = m.wall((x0, y), (17.95, y))
    mid = CX - x0
    band(m, r, 0, 1.2, .12, BASE)
    band(m, r, STRING - .35, .45, .22)
    band(m, r, 15.2, .35, .15)
    band(m, r, CORNICE - .4, .4, .7)
    band(m, r, 19.05, .4, .55)
    m.quad((x0, y, 19.5), (x1, y, 19.5), (x1, back, 19.5), (x0, back, 19.5), DECK)
    for u in (-13.2, -9.0, 9.0, 13.2):
        win(m, f, mid + u, 2.45, 1.5, 3.1, "arch", PALE)
        win(m, f, mid + u, 8.7, 1.85, 4.75, "arch", PALE, 2)
        win(m, f, mid + u, 17.0, 1.15, 1.3, "flat", PALE)
        if m.detail:
            f.box(mid + u, 13.5, .45, .35, .8, TRIM, .1)
    for u in (-3.1, 0, 3.1):
        win(m, f, mid + u, 8.7, 1.75, 4.75, "arch", PALE, 2)
    for u in (-15.4, -11.1, 11.1, 15.4):
        f.box(mid + u, STRING + .1, 1.0, .5, 7.5, PALE)
        if m.detail:
            f.box(mid + u, 14.2, 1.3, .7, .45, TRIM)
    if m.detail:
        for u in (-16.1, -14.9, -11.1, -7.2, 7.2, 11.1, 14.9, 16.1):
            f.box(mid + u, 16.5, .55, .35, 2.45, TRIM)
        for i in range(5):
            for a, b in ((.05, mid - 8), (mid + 8, 33.55)):
                f.panel((a + b) / 2, 1.7 + i * .95, b - a, .06, DEEP, .03)
        for i in range(44):
            u = -16.4 + i * 32.8 / 43
            if abs(u) > 8.4:
                f.box(mid + u, CORNICE - .68, .34, .5, .26, TRIM, .25, False)
            f.box(mid + u, 18.82, .3, .3, .22, TRIM, .2, False)
    # Balustrade, with taller urns at the ends and flanking the middle.
    b = y - .1
    for a, c, yy in ((x0, x1, b), ):
        m.box((a + c) / 2, yy, 19.45, c - a, .45, .22, PALE)
        m.box((a + c) / 2, yy, 20.4, c - a, .5, .2, PALE)
        if m.detail:
            n = 74
            for i in range(n):
                m.box(a + (i + .5) * (c - a) / n, yy, 19.67, .2, .2, .73, PALE, top=False, bottom=False)
        else:
            m.box((a + c) / 2, yy, 19.67, c - a, .16, .73, PALE, top=False, bottom=False)
    for xx in (x0 + .15, x1 - .15):
        m.box(xx, y + 2, 19.45, .3, 4, 1.15, PALE, bottom=False)
    for u, h in ((-16.3, 1.9), (-14.9, 1.4), (-11, 1.4), (-6.6, 1.9), (-4.7, 1.4), (-1.6, 1.4),
                 (1.6, 1.4), (4.7, 1.4), (6.6, 1.9), (11, 1.4), (14.9, 1.4), (16.3, 1.9)):
        urn(m, CX + u, b, 20.45, h)
    # Copper hipped lantern and small vents on the library roof.
    hip(m, (-1.9, -17.6, 4.2, -11.4), 19.4, 20.5, .1, COPPER)
    if m.detail:
        for x, yy in ((-10.5, -12), (-8, -18), (10.5, -11), (15, -14)):
            m.box(x, yy, 19.4, .9, .9, .7, BASE)
    # Entrance portico: rusticated arcade, six columns, pediment.
    a, c, py = -6.7, 9.05, -24.0
    arcade(m, a, c, py, 1.0, [CX - 3.55, CX, CX + 3.55], 1.25, 4.45, 1.0, STRING, SAND)
    for x, turn in ((a, -1), (c, 1)):
        p = [(x, py, 0), (x, y, 0), (x, y, STRING), (x, py, STRING)]
        m.quad(*p[::turn], SAND)
    m.quad((a, py, .98), (c, py, .98), (c, y, .98), (a, y, .98), LANDING)
    m.box(CX, (py + y) / 2, STRING - .3, c - a + .5, y - py + .3, .42, TRIM)
    columns(m, [CX + u for u in (-7.05, -5.2, -1.75, 1.75, 5.2, 7.05)], py + .75, STRING + .12, CAP, .5)
    m.box(CX, (py + y) / 2 - .05, CAP, c - a, y - py + .1, CORNICE - CAP, PALE)
    m.box(CX, (py + y) / 2 - .3, CORNICE - .35, c - a + 1.2, y - py + .7, .35, TRIM)
    pediment(m, a, c, py, y, CORNICE, 19.0, TRIM, COPPER)
    win(m, f, mid - 3.55, 2.45, 1.5, 3.1, "arch", PALE)
    win(m, f, mid + 3.55, 2.45, 1.5, 3.1, "arch", PALE)
    f.arch(mid, 1.0, 2.3, 4.6, PALE, .05, 8 if m.detail else 4)
    f.panel(mid, 1.0, 1.7, 2.7, "4a2c22", .1)
    f.arch(mid, 3.8, 1.8, 1.5, LAMP, .1, 8 if m.detail else 4)
    m.light(CX, y - 1.2, 4.6, 5, "ffc987")
    m.light(CX, y - 1.5, 10.5, 8, "ffd8a0")
    # Broad steps between the two wings, with low dark ramp walls.
    m.box(CX, -25.4, 0, 16.4, 2.9, .98, LANDING, bottom=False)
    for i in range(5) if m.detail else (1, 4):
        m.box(CX, -26.85 - .19 * (i + 1), 0, 16.4 + i * .5, .38 * (i + 1), .82 - .163 * i, LANDING, bottom=False)
    for s in (-1, 1):
        m.box(CX + s * 12.2, -24.2, 0, 7.6, .35, .8, DARK, bottom=False)
        m.box(CX + s * 7.6, -25.2, .98, 1.1, 1.1, .95, PALE, bottom=False)
        if m.detail:
            m.lathe(CX + s * 7.6, -25.2, [(.2, 1.93), (.52, 2.35), (.4, 2.65), (.1, 3.1)], SAND, 8)
            for y0, z0, y1, z1 in ((-26.6, 1.9, -28.7, 1.05), ):
                x = CX + s * 1.8
                m.beam((x, y0, z0), (x, y1, z1), .04, IRON, 4)
                m.beam((x, y0, z0), (x, y0, .9), .04, IRON, 4)
                m.beam((x, y1, z1), (x, y1, 0), .04, IRON, 4)
            for i in range(8):
                x = CX + s * 3.55 - 1.05 + i * .3
                m.box(x, -23.4, 1, .05, .05, 1.1, IRON, top=False, bottom=False)


def wing(m, cx, x0, x1, back, px0, px1, inner):
    """Red brick wing with an Ionic portico. `inner` is the courtyard side."""
    front, py, eave = -33.55, -36.85, 15.9
    r = (x0, front, x1, back)
    m.prism(ring(*r), 0, eave, RED, cap=False)
    band(m, r, 0, 1.5, .12, BASE)
    band(m, r, STRING - .3, .42, .14)
    band(m, r, 14.3, .95, .12)
    band(m, r, eave - .45, .45, .65)
    hip(m, r, eave, 17.6, .6)
    f = m.wall((x0, front), (x1, front))
    mid = cx - x0
    for u in (-8.6, -3.7, 0, 3.7, 8.6):
        win(m, f, mid + u, 2.3, 1.3, 2.9, "hood")
        win(m, f, mid + u, 8.3, 1.3, 2.7, "ped")
        win(m, f, mid + u, 12.3, 1.2, 1.3)
    for u in (-5.45, -1.85, 1.85, 5.45):
        f.box(mid + u, STRING, .8, .3, 7.2, PALE)
    for x in (x0, x1):
        for yy in (front, ):
            m.box(x, yy, 1.5, 1.1, 1.1, 12.9, SAND, bottom=False)
            m.box(x, yy, eave, 1.4, 1.4, 1.35, BASE, bottom=False)
    # Side bays. The outer west wall has round heads upstairs.
    sides = ((m.wall((x1, front), (x1, back)), inner > 0), (m.wall((x0, back), (x0, front)), inner < 0))
    for w, court in sides:
        if court:
            for s in (2.6, 6.2, 9.8):
                s = s if inner > 0 else w.length - s
                win(m, w, s, 2.3, 1.3, 2.9, "hood")
                win(m, w, s, 8.3, 1.3, 2.7, "ped")
                win(m, w, s, 12.3, 1.2, 1.3)
        elif cx < 0:
            for i in range(4):
                s = 3.2 + i * (w.length - 6.4) / 3
                win(m, w, s, 2.3, 1.4, 3.0, "hood")
                win(m, w, s, 8.4, 1.5, 3.3, "arch")
        else:
            for s in (2.8, 6.1, 9.4):
                win(m, w, s, 2.3, 1.3, 2.9, "hood")
                win(m, w, s, 8.3, 1.3, 2.7, "ped")
                win(m, w, s, 12.3, 1.2, 1.3)
    # Portico and the lower terraces beside it.
    arcade(m, px0, px1, py, 1.0, [cx - 3.7, cx, cx + 3.7], 1.25, 4.4, .5, STRING, SAND)
    for x, turn in ((px0, -1), (px1, 1)):
        p = [(x, py, 0), (x, front, 0), (x, front, STRING), (x, py, STRING)]
        m.quad(*p[::turn], SAND)
    m.box(cx, (py + front) / 2, STRING - .3, px1 - px0 + .4, front - py + .3, .42, TRIM)
    m.quad((px0, py, .5), (px1, py, .5), (px1, front, .5), (px0, front, .5), BASE)
    for a, b in ((x0, px0), (px1, x1)):
        yy = front - 1.5
        arcade(m, a, b, yy, 1.0, [(a + b) / 2], 1.15, 4.4, .5, STRING - .3, SAND)
        for x, turn in ((a, -1), (b, 1)):
            p = [(x, yy, 0), (x, front, 0), (x, front, STRING - .3), (x, yy, STRING - .3)]
            m.quad(*p[::turn], RED)
        m.box((a + b) / 2, yy + .75, STRING - .3, b - a + .2, 1.7, .4, TRIM)
        e = x0 + .5 if a == x0 else x1 - .5
        m.box(e, yy + .55, STRING + .1, .95, .95, 1.5, BASE, bottom=False)
        m.box(e, yy + .55, STRING + 1.6, 1.25, 1.25, .3, TRIM)
    columns(m, [cx + u for u in (-5.2, -1.85, 1.85, 5.2)], py + .7, STRING + .12, 14.1, .5)
    m.box(cx, (py + front) / 2 - .05, 14.1, px1 - px0, front - py + .1, 1.75, PALE)
    m.box(cx, (py + front) / 2 - .3, eave - .4, px1 - px0 + 1.2, front - py + .7, .4, TRIM)
    pediment(m, px0, px1, py, front + 5, eave, 18.3, TRIM)
    if m.detail:
        n = round((x1 - x0) / 1.1)
        for i in range(n):
            u = (i + .5) * (x1 - x0) / n
            if abs(u - mid) > 6.6:
                f.box(u, eave - .72, .32, .5, .26, TRIM, .25, False)
        for w, court in sides:
            n = round(w.length / 1.1)
            for i in range(n):
                w.box((i + .5) * w.length / n, eave - .72, .32, .5, .26, TRIM, .25, False)
    if cx < 0:
        # Long glazed roof light beside the central block.
        m.prism(rectangle(-18, -17.5, 3, 8.5), 15.9, 17.1, TRIM, cap=PANE, roof=rectangle(-18, -17.5, 1.6, 7))
    m.light(cx, front - 1.6, 11, 7, "ffd8a0")


def west(m):
    """The buff brick ranges along University Avenue."""
    def bays(r, zs, n, kind0="hood", kind1="flat", wd=1.25, h0=2.6, h1=2.6):
        w = m.wall((r[0], r[3]), (r[0], r[1]))
        for i in range(n):
            s = w.length * (i + .5) / n
            win(m, w, s, zs[0], wd, h0, kind0)
            win(m, w, s, zs[1], wd, h1, kind1)
    link = (-36.95, -11.4, -30.8, -.45)
    block(m, link, 12.0, BUFF, .4)
    hip(m, link, 12.0, 13.2, .4)
    bays(link, (2.3, 7.9), 3)
    pav = (-42.05, -.45, -30.8, 14.5)
    block(m, pav, 14.4, BUFF)
    hip(m, pav, 14.4, 17.3)
    bays(pav, (2.3, 7.9), 3, "hood", "arch", 1.4, 2.9, 3.6)
    band(m, pav, 6.6, .35, .1)
    s = m.wall((pav[0], pav[1]), (pav[2], pav[1]))
    win(m, s, 2.5, 7.9, 1.4, 3.6, "arch")
    win(m, s, 2.5, 2.3, 1.1, 1.7, "ped")
    chimney(m, -37, 13.6, 14.5, 18.6)
    chimney(m, -36, .6, 14.5, 18.2)
    link2 = (-39.6, 14.5, -30.8, 31.55)
    block(m, link2, 11.6, BUFF, .4)
    hip(m, link2, 11.6, 13.0, .4)
    bays(link2, (2.3, 7.7), 5)
    chimney(m, -38, 28.5, 11.6, 15.4)
    north = (-42.05, 31.55, -30.8, 63.3)
    block(m, north, 13.8, BUFF)
    hip(m, north, 13.8, 16.8)
    bays(north, (2.2, 7.4), 8)
    # A shallow temple front in the middle of this range.
    cy = 41.2
    m.box(-42.2, cy, 0, .9, 9.4, 13.8, BUFF, bottom=False)
    w = m.wall((-42.65, cy + 4.7), (-42.65, cy - 4.7))
    w.panel(4.7, 0, 9.4, 1.5, BASE, .04)
    w.panel(4.7, 6.2, 9.4, .4, TRIM, .04)
    for i in range(3):
        win(m, w, 1.8 + i * 2.9, 2.2, 1.25, 2.6)
        win(m, w, 1.8 + i * 2.9, 7.4, 1.25, 2.6, "ped" if i == 1 else "flat")
        win(m, w, 1.8 + i * 2.9, 11.3, .9, 1.0)
    for i in range(4):
        w.box(.35 + i * 2.9, 6.6, .6, .3, 6.4, PALE)
    w.box(4.7, 13.1, 9.8, .7, .7, TRIM)
    a, b, c = (-43, cy + 5, 13.8), (-43, cy - 5, 13.8), (-43, cy, 16)
    m.tri(a, b, c, PALE)
    m.quad(b, (-36.4, cy - 5, 13.8), (-36.4, cy, 16), c, SLATE)
    m.quad((-36.4, cy + 5, 13.8), a, c, (-36.4, cy, 16), SLATE)
    for y in (34, 37.6, 47):
        chimney(m, -37.5, y, 15, 18.8)


def rear(m):
    """Courtrooms, rotunda roof, courtyard and the north ranges."""
    # Low roofs that fill the plan around the courtyard.
    m.prism([(-30.8, -7.4), (21.25, -7.4), (21.25, 27.6), (-30.8, 27.6)], 0, 11.2, BUFF, cap=DECK)
    m.prism(ring(-30.8, -11.4, -15.65, -7.4), 0, 11.2, BUFF, cap=DECK)
    m.prism(ring(-30.8, 27.6, -22.5, 38.3), 0, 10.4, BUFF, cap=DECK)
    m.prism(ring(-1, 27.6, 21.25, 32.3), 0, 11.2, BUFF, cap=DECK)
    m.quad((-22.5, 27.6, .05), (-1, 27.6, .05), (-1, 32.2, .05), (-22.5, 32.2, .05), "a5715a")
    m.quad((-22.5, 32.2, .05), (-8.3, 32.2, .05), (-8.3, 43.2, .05), (-22.5, 43.2, .05), "a5715a")
    for w, n in ((m.wall((-1, 27.6), (-22.5, 27.6)), 6), (m.wall((-22.5, 43.2), (-8.3, 43.2)), 4)):
        for i in range(n):
            for z in (2.0, 6.6):
                win(m, w, w.length * (i + .5) / n, z, 1.2, 2.2, "plain")
    # Rotunda skylight at its surveyed square.
    m.prism(ring(-5.5, 3.3, 5.7, 14.5), 11.2, 12.2, BASE, cap=False)
    hip(m, (-5.5, 3.3, 5.7, 14.5), 12.2, 14.4, .2, SLATE, "4d6166", 3.6)
    for x, y, w, d in ((.1, 8.9, 2.6, 9.6), (.1, 8.9, 9.6, 2.6)):
        m.prism(rectangle(x, y, w, d), 12.6, 14.75, PANE, roof=rectangle(x, y, w * .75, d * .55))
    for x in (-7, 0, 7):
        m.box(x, -3.2, 11.2, 3.4, 3.4, .6, COPPER, bottom=False)
        m.prism(rectangle(x, -3.2, 3, 3), 11.8, 13, PANE, cap=PANE, roof=rectangle(x, -3.2, .8, .8))
    # Two gabled courtrooms and a hipped one.
    for r in ((-21, 3.3, -7.6, 18.5), (7.3, 3.3, 21.25, 18.5)):
        m.prism(ring(*r), 11.2, 14.4, BUFF, cap=False)
        gable(m, r, 14.4, 17.4, BUFF)
    r = (7.3, 18.5, 21.25, 32.3)
    m.prism(ring(*r), 11.2, 14.4, BUFF, cap=False)
    band(m, r, 14.1, .3, .4)
    hip(m, r, 14.4, 17.6, .45)
    for x, y in ((-9.5, 6), (-9.5, 14), (9, 16.5), (-20, 12)):
        chimney(m, x, y, 14.4, 17.2)
    # North ranges.
    a = (-30.8, 43.2, -8.3, 63.3)
    m.prism(ring(*a), 0, 13.6, BUFF, cap=False)
    m.prism(ring(-30.8, 38.3, -22.5, 43.2), 0, 11.6, BUFF, cap=DECK)
    hip(m, a, 13.6, 15.8, .3, SLATE, DECK, 4.2)
    b = (-8.3, 32.3, 21.25, 63.3)
    m.prism(ring(*b), 0, 13.6, BUFF, cap=False)
    hip(m, b, 13.6, 15.6, .3, SLATE, DECK, 4.4)
    hip(m, (-3, 37.1, 10, 57.5), 15.4, 17.5, .1, COPPER)
    for r in ((-42.05, 63.3, -8.3), (-8.3, 63.3, 21.25)):
        w = m.wall((r[2], r[1]), (r[0], r[1]))
        n = round(w.length / 3.7)
        for i in range(n):
            for z, h in ((2.2, 2.6), (7.4, 2.6)):
                win(m, w, w.length * (i + .5) / n, z, 1.25, h)
        w.box(w.length / 2, 13.1, w.length, .5, .5, TRIM)
    # The east side, along the lane.
    w = m.wall((21.25, -7.4), (21.25, 63.3))
    w.panel(w.length / 2, 0, w.length, 1.3, BASE, .04)
    w.panel(w.length / 2, 6.0, w.length, .35, TRIM, .04)
    for i in range(18):
        s = w.length * (i + .5) / 18
        win(m, w, s, 2.2, 1.25, 2.5, "plain")
        win(m, w, s, 7.4, 1.25, 2.6, "plain")
    for x, y in ((18.5, 58), (3, 58.5), (-11, 58), (-10.5, 48.5)):
        chimney(m, x, y, 14.6, 18, w=.9, d=1.3)


def dormer(m, x, y, z, face):
    """Small gabled dormer. `face` is the outward direction."""
    dx, dy = face
    def at(out, side, h):
        return (x + dx * out - dy * side, y + dy * out + dx * side, z + h)
    hw = .85
    m.quad(at(0, -hw, 0), at(0, hw, 0), at(0, hw, 1.5), at(0, -hw, 1.5), GREY)
    m.tri(at(0, -hw, 1.5), at(0, hw, 1.5), at(0, 0, 2.3), GREY)
    m.quad(at(.05, -.5, .2), at(.05, .5, .2), at(.05, .5, 1.45), at(.05, -.5, 1.45), PANE)
    for s in (-1, 1):
        p = [at(0, s * hw, 0), at(-2.2, s * hw, 1.5), at(0, s * hw, 1.5)]
        m.tri(*p[::s], SLATE)
        q = [at(.15, s * hw * 1.15, 1.4), at(-2.6, s * hw * 1.15, 1.4), at(-2.6, 0, 2.35), at(.15, 0, 2.35)]
        m.quad(*q[::s], SLATE)


def law(m):
    """The pale stone and stucco additions east of the lane."""
    m.prism(ring(21.25, -21.4, 26.1, -7.4), 0, 14.6, BUFF, cap=DECK)
    m.box(23.7, -13, 14.6, 3, 4.5, 1.2, BASE, bottom=False)
    n = m.wall((26.1, -7.4), (21.25, -7.4))
    for z in (2.2, 6.6, 10.8):
        win(m, n, 2.4, z, 1.1, 1.8, "plain")
    # Tall west range, joined to the red wing.
    a = (26.1, -21.4, 43.5, 27.05)
    m.prism(ring(*a), 0, 12.6, GREY, cap=False)
    hip(m, a, 12.6, 15.6, .3, SLATE, DECK, 5.2)
    m.prism(ring(38, 10.5, 49, 21.5), 9.5, 15.4, GREY, cap=DECK)
    # Lower ranges around the light well.
    m.prism(ring(43.5, -11.1, 54.4, 5.1), 0, 6.5, GREY, cap=DECK)
    m.prism(ring(43.5, 5.1, 54.4, 27.05), 0, 9.6, GREY, cap=DECK)
    s = [(43.5, -21.4), (65.4, -21.4), (65.4, 13.15), (61.8, 13.15), (61.8, 27.05), (54.4, 27.05),
         (54.4, -11.1), (43.5, -11.1)]
    m.prism(s, 0, 9.2, GREY, cap=False)
    m.prism([(43.5, -21.7), (65.7, -21.7), (65.7, 13.4), (62.9, 13.4), (62.9, -19), (43.5, -19)], 9.2, 9.3, SLATE)
    m.quad((43.5, -21.8, 9.2), (65.8, -21.8, 9.2), (62.9, -19.6, 11), (43.5, -19.6, 11), SLATE)
    m.quad((65.8, -21.8, 9.2), (65.8, 13.15, 9.2), (62.9, 13.15, 11), (62.9, -19.6, 11), SLATE)
    m.tri((65.8, 13.15, 9.2), (62.9, 13.15, 9.2), (62.9, 13.15, 11), GREY)
    m.prism([(43.5, -19.6), (62.9, -19.6), (62.9, 13.15), (61.8, 13.15), (61.8, 27.05), (56.8, 27.05),
             (56.8, -13.5), (43.5, -13.5)], 9.2, 11, GREY, cap=DECK)
    m.quad((56.8, -13.5, 11), (43.5, -13.5, 11), (43.5, -11.1, 9.2), (54.4, -11.1, 9.2), SLATE)
    m.quad((56.8, 27.05, 11), (56.8, -13.5, 11), (54.4, -11.1, 9.2), (54.4, 27.05, 9.2), SLATE)
    # North block, with dormers on its street sides.
    b = (27.5, 27.05, 55.3, 54.3)
    m.prism(ring(27.5, 27.05, 61.4, 60.4), 0, 11.8, GREY, cap=DECK)
    m.prism(ring(61.4, 27.05, 63.75, 61.7), 0, 10.6, GREY, cap=SLATE)
    m.prism(ring(27.5, 60.4, 46.05, 62.8), 0, 11.8, GREY, cap=SLATE)
    m.prism(ring(46.05, 60.4, 61.4, 61.7), 0, 10.6, GREY, cap=SLATE)
    m.prism(ring(27.5, 27.05, 57.8, 58.4), 11.8, 15.4, SLATE, cap=DECK, roof=ring(28.4, 28, 52.8, 51.8))
    m.box(43, 32, 15.4, 9.5, 7, 1.9, DECK, bottom=False)
    for x, y in ((36, 47), (33, 41), (49, 46), (49, 39), (32, 31)):
        m.box(x, y, 15.4, 1.6, 1.6, .55, BASE, bottom=False)
    for x in (32, 37, 42, 47):
        dormer(m, x, 57.6, 12.0, (0, 1))
    for y in (32, 37.5, 43, 48.5):
        dormer(m, 57.2, y, 12.0, (1, 0))
    m.prism(ring(27.5, 27.05, 61.4, 60.4, .15), 11.4, 11.7, TRIM, cap=False)
    walls = [((63.75, 27.05), (63.75, 61.7), 9), ((65.4, -21.4), (65.4, 13.15), 9),
             ((39.35, -21.4), (65.4, -21.4), 7), ((46.05, 62.8), (27.5, 62.8), 5), ((61.8, 13.15), (61.8, 23.75), 3),
             ((63.75, 61.7), (46.05, 61.7), 5), ((27.5, 60.4), (27.5, 27.05), 8), ((26.1, 27.05), (26.1, -7.4), 8)]
    for p, q, k in walls:
        w = m.wall(p, q)
        w.panel(w.length / 2, 0, w.length, 1.1, BASE, .04)
        for i in range(k):
            s = w.length * (i + .5) / k
            win(m, w, s, 1.9, 1.3, 2.5, "hood" if q[0] > 60 or q[1] > 60 else "plain")
            win(m, w, s, 6.0, 1.3, 2.3, "plain")


def build(m):
    centre(m)
    wing(m, WX, -37, -15.65, -11.4, -32.1, -20.6, 1)
    wing(m, EX, 17.95, 39.35, -21.4, 22.4, 34.9, -1)
    west(m)
    rear(m)
    law(m)
