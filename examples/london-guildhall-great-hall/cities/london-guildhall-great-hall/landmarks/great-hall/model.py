"""Guildhall Great Hall, City of London, with the 1788 south porch.

The origin is the middle of the hall. Guildhall Yard is on the negative Y side.
The outer plan is the published 152 x 49.5 ft interior plus 5 ft walls, and the
ridge follows the published 89 ft. Everything else is proportioned by eye.
"""
from math import cos, pi, sin

from art import ashlar, glass, metal, shingle, warm

PLACE = dict(
    name="Guildhall Great Hall",
    at=[-0.091957, 51.515912],
    angle=-0.4,
    group="attraction",
    view=[-1, -3, 14.5, 18.6, 62, -24],
    detail=70,
    replace=[[-24.7, -9.05, 24.7, 9.05], [-11.6, -20.2, 5.8, -9.05]],
    lot=dict(ground=[[-12.6, -21.2], [6.8, -21.2], [6.8, -12.2], [27.6, -12.2],
                     [27.6, 12.2], [-27.6, 12.2], [-27.6, -12.2], [-12.6, -12.2]],
             surface="plaza"),
)

RAG = ashlar("b39f7a")               # squared rubble
RAGDARK = ashlar("978668")
DRESS = ashlar("d3c8ae")             # dressings on the hall
PORTLAND = ashlar("e9e0ca")          # Dance's front
RELIEF = "cbc3b0"
RECESS = "6b6150"
SLATE = shingle("6f5b49")            # brown stone slates
LEAD = "777a78"
TIMBER = "4d453e"
SPIRE = metal("b9b6ab")
PANE = glass("39444c")
LAMP = warm("39444c")                # the same glass by day, lit at night
OAK = "5b3e2a"
PAVING = ashlar("bdb4a4")

HX, HY = 24.7, 9.05
BAY = 6.15
WALK, PARAPET = 15.5, 17.1
EAVE, RIDGE = 16.4, 27.6
AXIS = -2.9                          # shared by the porch and the louvre
FRONT, BACK = -20.2, -HY
MODULE, PORCH = 20, 17.4             # width the porch is drawn at, and its real width
WEST, EAST = AXIS - PORCH / 2, AXIS + PORCH / 2


def pointed(w, s, z, width, h, tint, out, rise=.8, n=4):
    """A flat two-centred arch. The rise is a fraction of the width."""
    spring = z + h - rise * width
    right = []
    for i in range(n + 1):
        a = pi / 3 * i / n
        right.append((s + width * (cos(a) - .5), spring + rise * width * sin(a) / sin(pi / 3)))
    pts = [(s - width / 2, z), (s + width / 2, z)] + right + [(2 * s - x, y) for x, y in right[-2::-1]]
    hub = w.pt(s, spring, out)
    for (a, b), (c, d) in zip(pts, pts[1:] + pts[:1]):
        if abs(a - c) + abs(b - d) > 1e-6:
            w.model.tri(hub, w.pt(a, b, out), w.pt(c, d, out), tint)
    return spring


def tracery(m, w, s, z, width, h, lights, lamp=False, trim=.24, rise=.86):
    """A Gothic window in a stone surround."""
    n = 5 if m.detail else 2
    pointed(w, s, z - trim, width + 2 * trim, h + 2 * trim, DRESS, .05, rise, n)
    spring = pointed(w, s, z, width, h, LAMP if lamp else PANE, .10, rise, n)
    if not m.detail:
        return
    step = width / lights
    for i in range(1, lights):
        d = abs(i / lights - .5) * width
        top = spring + rise * width * (1 - (2 * d / width) ** 1.5) * .8
        w.panel(s - width / 2 + step * i, z, .13, top - z, DRESS, .14)
    for k in (.36, .72):
        w.panel(s, z + (spring - z) * k, width, .1, DRESS, .145)
    for i in range(lights):              # cusped heads
        c = s - width / 2 + step * (i + .5)
        for side in (-1, 1):
            a = w.pt(c + side * step / 2, spring + .05, .15)
            b = w.pt(c + side * step / 2, spring - step * .55, .15)
            e = w.pt(c, spring + .05, .15)
            m.tri(*((a, e, b) if side == 1 else (a, b, e)), DRESS)
    w.panel(s, spring, width * .99, .11, DRESS, .155)


def sash(m, w, s, z, width, h, lamp=False):
    """A pointed sash window on the porch, with its carved apron."""
    n = 4 if m.detail else 2
    if m.detail:
        pointed(w, s, z - .08, width + .3, h + .24, RELIEF, .04, .72, n)
    spring = pointed(w, s, z, width, h, LAMP if lamp else PANE, .09, .72, n)
    if m.detail:
        w.panel(s, z, .06, h * .9, PORTLAND, .13)
        for k in (0, .5, 1):
            w.panel(s, z + (spring - z) * k - .03 * (k > 0), width, .07, PORTLAND, .135)
        w.panel(s, z - .52, width + .12, .3, RELIEF, .05)


def spirelet(m, x, y, z, r, h, tint, n=8, crockets=5, phase=pi / 8):
    """A tapering stone spire with crocketed edges and a finial."""
    m.column(x, y, z, r, h, tint, n, upper=.07, cap=False, phase=phase)
    m.column(x, y, z + h - .25, .2, .5, tint, 4, upper=.03)
    if m.detail:
        for i in range(n):
            a = phase + 2 * pi * i / n
            for j in range(crockets):
                t = (j + .6) / (crockets + .4)
                q = r + (.07 - r) * t
                p = (x + q * cos(a), y + q * sin(a), z + h * t)
                m.beam(p, (p[0] + .24 * cos(a), p[1] + .24 * sin(a), p[2] + .2), .09, tint, 3, .03)


def corner(m, x, y):
    """Octagonal stair turret with a battlemented crown and spire."""
    sx, sy = (1 if x > 0 else -1), (1 if y > 0 else -1)
    m.column(x, y, 0, 2.05, 12.0, RAG, 8, phase=pi / 8, cap=DRESS)
    m.column(x, y, 12.0, 1.8, 6.8, RAG, 8, phase=pi / 8, cap=False)
    m.column(x, y, 18.8, 1.82, .5, DRESS, 8, upper=2.2, phase=pi / 8, cap=False)
    m.column(x, y, 19.3, 2.2, .75, DRESS, 8, phase=pi / 8)
    if m.detail:
        for i in range(8):
            a = pi * i / 4
            m.box(x + 1.93 * cos(a), y + 1.93 * sin(a), 20.05, .22, .85, .5, DRESS, a, bottom=False)
        m.box(x + sx * 1.8, y, 0, 1.5, 1.2, 10.2, RAG, bottom=False)
        m.box(x, y + sy * 1.8, 0, 1.2, 1.5, 10.2, RAG, bottom=False)
        gablet(m, x, y + sy * 1.8, 10.2, 1.2, 1.5, 1.9)
    spirelet(m, x, y, 20.05, 1.5, 7.6, DRESS, crockets=6)


def gablet(m, x, y, z, w, d, h):
    """A small stone gable whose ridge runs north to south."""
    a, b, c, e = x - w / 2, x + w / 2, y - d / 2, y + d / 2
    m.tri((a, c, z), (b, c, z), (x, c, z + h), DRESS)
    m.tri((b, e, z), (a, e, z), (x, e, z + h), DRESS)
    m.quad((b, c, z), (b, e, z), (x, e, z + h), (x, c, z + h), DRESS)
    m.quad((a, e, z), (a, c, z), (x, c, z + h), (x, e, z + h), DRESS)


def buttress(m, x, side):
    y = side * HY
    m.box(x, y + side * 1.0, 0, 1.35, 2.0, 6.4, RAG, bottom=False)
    m.box(x, y + side * .75, 6.4, 1.2, 1.5, 4.1, RAG, top=DRESS, bottom=False)
    gablet(m, x, y + side * .75, 10.5, 1.2, 1.5, 2.1)
    # A sloped weathering carries the upper stage back to the parapet.
    m.box(x, y + side * .3, 10.5, 1.0, .6, 4.2, RAGDARK, bottom=False)
    if m.detail:
        m.box(x, y + side * .3, 14.7, 1.15, .72, .2, LEAD, bottom=False)
        m.box(x, y + side * 1.0, 6.4, 1.45, 2.1, .16, DRESS, bottom=False)


def flank(m, side):
    south = side < 0
    y = side * HY
    w = m.wall((-HX, y), (HX, y)) if south else m.wall((HX, y), (-HX, y))
    at = lambda x: x + HX if south else HX - x
    for i in range(8):
        x = (i - 3.5) * BAY
        if south and WEST - .5 < x < EAST + 1:
            continue
        tracery(m, w, at(x), 4.9, 2.1, 5.8, 2, lamp=(i in (1, 6) if south else i in (0, 3, 4)))
    for i in range(1, 8):
        x = (i - 4) * BAY
        if not (south and WEST - .8 < x < EAST + .8):
            buttress(m, x, side)
    w.panel(HX, 12.4, 2 * HX, .28, DRESS, .06)
    w.panel(HX, 14.15, 2 * HX, 1.3, DRESS, .05)
    # The blind arcade below the parapet.
    if m.detail:
        for i in range(8):
            for j in range(6):
                x = (i - 3.5) * BAY + (j - 2.5) * .8
                if not (south and WEST < x < EAST):
                    pointed(w, at(x), 14.3, .52, .98, RECESS, .09, .7, 2)
    else:
        w.panel(HX, 14.45, 2 * HX - 3, .6, RECESS, .09)
    if m.detail:
        w.panel(HX, 4.2, 2 * HX, .22, DRESS, .06)
        for i in range(1, 8):                # rainwater pipes beside the buttresses
            x = (i - 4) * BAY + .95
            if not (south and WEST - .8 < x < EAST + .8):
                m.box(x, y + side * .12, 0, .14, .14, 12.4, "4a4a48", bottom=False)
    m.box(0, y - side * .15, WALK, 2 * HX, .7, 1.05, DRESS, bottom=False)
    if m.detail:
        n = 22
        for i in range(n):
            m.box((i - (n - 1) / 2) * 2.05, y - side * .15, WALK + 1.05, 1.3, .7,
                  PARAPET - WALK - 1.05, DRESS, bottom=False)
    else:
        m.box(0, y - side * .15, WALK + 1.05, 2 * HX - 4, .5, .45, DRESS, bottom=False)


def gable(m, side):
    """An end wall: great window, round light, coping and apex pinnacle."""
    x = side * HX
    w = m.wall((x, -HY), (x, HY)) if side > 0 else m.wall((x, HY), (x, -HY))
    inner = x - side * .8
    top = RIDGE + .5
    foot = WALK + 1.0
    for u, front in ((x, True), (inner, False)):
        tri = [(u, -HY, foot), (u, HY, foot), (u, 0, top)]
        m.tri(*(tri if (side > 0) == front else tri[::-1]), RAG)
    m.box(x - side * .4, 0, WALK, .8, 2 * HY, foot - WALK, RAG, top=False, bottom=False)
    for s in (-1, 1):
        a, b = (x + side * .12, s * HY, foot), (x + side * .12, 0, top)
        c, d = (inner - side * .05, 0, top), (inner - side * .05, s * HY, foot)
        m.quad(*((a, b, c, d) if side * s > 0 else (d, c, b, a)), DRESS)
        low = lambda p: (p[0], p[1], p[2] - .42)
        m.quad(*((low(a), low(b), b, a) if side * s < 0 else (a, b, low(b), low(a))), DRESS)
    # The heads of the great windows rise into the gable.
    tracery(m, w, HY, 7.2, 7.6, 10.0, 7, trim=.4, rise=.72)
    n = 12 if m.detail else 6
    for r, tint, out in ((.95, DRESS, .06), (.62, PANE, .11)):
        for i in range(n):
            a, b = 2 * pi * i / n, 2 * pi * (i + 1) / n
            m.tri(w.pt(HY, 21.6, out), w.pt(HY + r * cos(a), 21.6 + r * sin(a), out),
                  w.pt(HY + r * cos(b), 21.6 + r * sin(b), out), tint)
    px = x - side * .45
    m.box(px, 0, RIDGE - .6, 1.15, 1.15, 3.0, DRESS, bottom=False)
    if m.detail:
        for face in m.walls([(px - .575, -.575), (px + .575, -.575), (px + .575, .575), (px - .575, .575)]):
            pointed(face, .575, RIDGE + .7, .5, 1.4, RECESS, .03, .8, 2)
        for a in (-.5, .5):
            for b in (-.5, .5):
                m.column(px + a, b, RIDGE + 2.4, .15, 1.1, DRESS, 4, upper=.02, cap=False)
    spirelet(m, px, 0, RIDGE + 2.4, .55, 2.9, DRESS, 4, 3, pi / 4)


def hall(m):
    ring = [(-HX, -HY), (HX, -HY), (HX, HY), (-HX, HY)]
    m.prism(ring, 0, WALK, RAG, cap=LEAD)
    for side in (-1, 1):
        flank(m, side)
        gable(m, side)
        for end in (-1, 1):
            corner(m, end * (HX + .1), side * (HY + .1))
        e = side * (HY - .8)
        a, b = (-HX + .8, e, EAVE), (HX - .8, e, EAVE)
        c, d = (HX - .8, 0, RIDGE), (-HX + .8, 0, RIDGE)
        m.quad(*((a, b, c, d) if side < 0 else (b, a, d, c)), SLATE)
        p, q = (-HX + .8, e, WALK), (HX - .8, e, WALK)
        m.quad(*((p, q, b, a) if side < 0 else (q, p, a, b)), LEAD)
    m.box(0, 0, RIDGE - .12, 2 * HX - 1.6, .4, .24, "5c4c3e", bottom=False)
    louvre(m)


def louvre(m):
    """The central roof lantern with its open crown and thin spire."""
    x = AXIS
    m.column(x, 0, 25.6, 1.95, 3.0, TIMBER, 8, phase=pi / 8, cap=False)
    m.column(x, 0, 28.6, 1.85, 4.4, TIMBER, 8, phase=pi / 8, cap=False)
    m.column(x, 0, 33.0, 2.15, .4, TIMBER, 8, phase=pi / 8)
    m.column(x, 0, 33.4, 1.15, 2.7, "8d897e", 8, upper=.95, phase=pi / 8)
    if m.detail:
        ring = [(x + 1.85 * cos(pi / 8 + pi * i / 4), 1.85 * sin(pi / 8 + pi * i / 4)) for i in range(8)]
        for face in m.walls(ring):
            for s in (.42, 1.0):
                pointed(face, s, 29.2, .42, 3.2, "25282a", .04, .9, 2)
        for i in range(8):
            a = pi / 8 + pi * i / 4
            p, q = x + 2.0 * cos(a), 2.0 * sin(a)
            m.column(p, q, 28.6, .16, 6.0, TIMBER, 4, upper=.05, cap=False)
            m.beam((x + 1.2 * cos(a), 1.2 * sin(a), 33.4), (x + 1.0 * cos(a), 1.0 * sin(a), 37.0), .1, SPIRE, 3, .03)
    spirelet(m, x, 0, 36.1, .72, 5.0, SPIRE, 8, 6)


def shaft(m, x, r, top, tip):
    """A square turret on the porch front, with an open finial."""
    y = FRONT + .35
    m.box(x, y, 0, 2 * r, 2 * r, top, PORTLAND, bottom=False)
    m.box(x, y, top, 2 * r + .45, 2 * r + .45, .75, PORTLAND)
    m.box(x, y, top + .75, 1.3 * r, 1.3 * r, (tip - top) * .32, PORTLAND, bottom=False)
    z = top + .75 + (tip - top) * .32
    m.column(x, y, z, .78 * r, tip - z, PORTLAND, 6, upper=.06, cap=False)
    m.box(x, y, 0, 2 * r + .25, 2 * r + .25, 1.0, PORTLAND, bottom=False)
    if m.detail:
        m.column(x, y, z + (tip - z) * .55, .34, .3, PORTLAND, 6)
        for a in (-1, 1):
            for b in (-1, 1):
                m.column(x + a * r * .85, y + b * r * .85, top + .75, .17, 1.15, PORTLAND, 4, upper=.02, cap=False)
        w = m.wall((x - r, y - r), (x + r, y - r))
        for i in range(3):                    # flutes
            w.panel(r * (.5 + .5 * i), 1.6, .1, top - 3.8, RELIEF, .035)
        w.panel(r, top - 1.7, r * .8, 1.3, RELIEF, .05)


def battlement(m, x, width, z):
    """The scalloped cresting along the top of a porch bay."""
    m.box(x, FRONT + .22, z, width, .44, .5, PORTLAND, bottom=False)
    n = 4
    for i in range(n if m.detail else 0):
        s = x + width * ((i + .5) / n - .5)
        m.prism([(s - .5, FRONT + .05), (s + .5, FRONT + .05), (s + .5, FRONT + .4), (s - .5, FRONT + .4)],
                z + .5, z + .95, PORTLAND, roof=[(s - .12, FRONT + .05), (s + .12, FRONT + .05),
                                                 (s + .12, FRONT + .4), (s - .12, FRONT + .4)])


def porch(m):
    """Dance's front, drawn on a 20 m module and set to its estimated size."""
    first = len(m.faces)
    front(m, AXIS - MODULE / 2, AXIS + MODULE / 2)
    k = PORCH / MODULE
    fit = lambda p: (AXIS + (p[0] - AXIS) * k, p[1], p[2] * k)
    m.faces[first:] = [(fit(a), fit(b), fit(c), tint) for a, b, c, tint in m.faces[first:]]


def front(m, west, east):
    roof = 15.6
    m.prism([(west, FRONT), (east, FRONT), (east, BACK), (west, BACK)], 0, roof, PORTLAND, cap=LEAD)
    w = m.wall((west, FRONT), (east, FRONT))
    at = lambda x: x - west
    for x in (AXIS - 6.35, AXIS + 6.35):
        k = 0 if x < AXIS else 1
        for f, (z, h) in enumerate(((1.35, 2.1), (5.2, 2.45), (9.3, 1.8), (12.6, 1.8))):
            for j in (-1, 0, 1):
                on = (f, k, j) in ((1, 0, 1), (2, 1, -1), (3, 1, 1), (0, 0, -1), (1, 1, 0))
                sash(m, w, at(x + 1.45 * j), z, .98, h, on)
        m.box(x, FRONT + .25, roof, 4.9, .5, .6, PORTLAND, bottom=False)
        battlement(m, x, 4.9, roof + .6)
    for j in (-1, 0, 1):
        sash(m, w, at(AXIS + 1.45 * j), 7.75, 1.02, 3.3, j == 0)
        sash(m, w, at(AXIS + 1.45 * j), 12.6, .98, 1.8, False)
    for z in (4.25, 8.2, 11.6, 14.95) if m.detail else ():
        for x, wide in ((AXIS - 6.35, 4.8), (AXIS + 6.35, 4.8), (AXIS, 4.7)):
            if x != AXIS or z > 11:
                w.panel(at(x), z, wide, .34, RELIEF, .045)
                for i in range(10):          # pierced frieze
                    w.panel(at(x) + (i - 4.5) * wide / 10, z + .08, .2, .18, RECESS, .08)
    # Raised centre: blank panel and a plain stone crest without the arms.
    m.box(AXIS, FRONT + .4, roof, 4.9, .8, 1.35, PORTLAND, bottom=False)
    w.panel(at(AXIS), roof + .3, 4.3, .75, RELIEF, .05)
    battlement(m, AXIS, 4.9, roof + 1.35)
    m.box(AXIS, FRONT + .5, roof + 1.85, 2.3, .5, 1.0, PORTLAND, bottom=False)
    m.box(AXIS, FRONT + .5, roof + 2.85, 1.2, .5, .6, PORTLAND, bottom=False)
    for x, r, top, tip in ((west + .65, .68, 18.0, 22.0), (east - .65, .68, 18.0, 22.0),
                           (AXIS - 3.25, .86, 20.0, 24.6), (AXIS + 3.25, .86, 20.0, 24.6)):
        shaft(m, x, r, top, tip)
    # Door surround, a shallow frontispiece between the two middle turrets.
    m.box(AXIS, FRONT - .3, 0, 6.6, .6, 6.5, PORTLAND, bottom=False)
    d = m.wall((AXIS - 3.3, FRONT - .6), (AXIS + 3.3, FRONT - .6))
    n = 6 if m.detail else 3
    pointed(d, 3.3, 0, 5.0, 5.95, RELIEF, .04, .5, n)
    pointed(d, 3.3, 0, 4.2, 5.4, PANE, .09, .5, n)
    d.panel(3.3, 0, 4.1, 3.1, OAK, .14)
    for s in (.42, 6.18):
        d.box(s, 0, .85, .5, 7.0, PORTLAND, .1)
        if m.detail:
            pointed(d, s, 3.0, .45, 2.6, RELIEF, .38, .8, 2)
    if m.detail:
        for i in range(5):
            d.panel(3.3 + (i - 2) * .84, .1, .07, 2.9, "3c291c", .18)
        d.panel(3.3, 3.05, 4.2, .22, OAK, .19)
        for i in (-1, 0, 1):
            d.panel(3.3 + i * .95, 3.2, .1, 2.0 - .35 * abs(i), OAK, .17)
        for i in range(6):
            m.box(AXIS + (i - 2.5) * 1.0, FRONT - .35, 6.5, .45, .3, .45, PORTLAND, bottom=False)
    # Side walls and flat roof.
    for a, b, lamp in (((east, FRONT), (east, BACK), 1), ((west, BACK), (west, FRONT), 2)):
        s = m.wall(a, b)
        for f, z in enumerate((9.3, 12.6)):
            for j in range(3):
                sash(m, s, 3.4 + 2.5 * j if lamp == 1 else s.length - 3.4 - 2.5 * j, z, .98, 1.8, f == 1 and j == lamp)
        s.box(s.length / 2, roof, s.length, .4, .6, PORTLAND, -.2)
    m.box(AXIS - 4.2, -13.3, roof, 5.2, 4.2, 1.5, LEAD, bottom=False)
    m.box(AXIS + 4.0, -13.8, roof, 3.6, 3.0, 1.0, "9a968b", top=glass("55636b"), bottom=False)
    m.beam((AXIS, FRONT + 1.4, roof), (AXIS, FRONT + 1.4, 26.6), .09, "ebe7dc", 5, .05)
    x, y = AXIS + .08, FRONT + 1.4
    for a, b, c, e in ((0, .9, 0, .16), (.9, 1.9, .16, -.05)):
        p = [(x + a, y + c, 24.6 - a * .3), (x + b, y + e, 24.6 - b * .3),
             (x + b, y + e, 26.2 - b * .3), (x + a, y + c, 26.2 - a * .3)]
        m.quad(*p, "f1eee6")
        m.quad(*p[::-1], "f1eee6")


def build(m):
    ground = PLACE["lot"]["ground"]
    m.prism(ground, 0, .06, PAVING)
    hall(m)
    porch(m)
    # Two floodlights on the porch wash the yard front, others graze the flanks.
    for x in (WEST + 2.2, EAST - 2.2):
        m.light(x, FRONT - 1.2, 3.0, 7, "ffb65e")
    for x in (-18.4, 15.4):
        m.light(x, -HY - 2.4, 4.0, 7, "ffb65e")
