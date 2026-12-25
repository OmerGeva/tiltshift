"""Hotel Latham, 4 East 28th Street. Local north faces the street."""
from math import cos, sin, tau
from art import (ashlar, brick, edges, glass, metal,
                 standing_seam, window, warm)

PLACE = dict(name="Hotel Latham", at=[-73.9867634, 40.7442456], angle=-29.05,
             group="building", view=[1.2, 8, 25, 19.15, 57, 258], detail=95,
             anchor=[1.2, 4, 48], replace=[[0, 0, 4, 4]])

EAST, WEST, FRONT = 13.1, -9.75, 12.65
DECK, REAR = 43.7, 46.8                       # survey roof planes
LEDGE, RISE = 12.6, 3.455                     # third-floor ledge, upper storeys
MID = (EAST - WEST) / 2
END, ORIEL, SLOT = 9.05, 4.62, 2.31           # bay centres either side of MID

SAND = brick("c6a878")
STONE = ashlar("d5c4a0")
PALE = ashlar("e3d5b6")
SEAM = "a8977a"
RED = brick("a3624b")
COPPER = metal("76ab9d")
PATINA = metal("5c9184")
SHADOW = metal("44756b")
FRAME = metal("2b3138")
DARK = glass("3d4b57")
ROOMS = (window("8d8778"), window("7f8687"))
GRAVEL, GREY = "b6ab99", "85817b"


def pane(floor, bay, side=0):
    """A few occupied rooms, the same ones at both levels of detail."""
    n = (floor * 37 + bay * 53 + side * 29 + floor * bay * 11) % 31
    return ROOMS[n % 2] if n < 7 else DARK


def pair(m, w, s, z, width, h, tint, out=0., trim=None):
    """Two sash windows in one dark frame."""
    if not m.detail:
        w.panel(s, z, width, h, tint, out + .05)
        return
    w.panel(s, z, width, h, FRAME, out + .04)
    each = width / 2 - .16
    for k in (-1, 1):
        w.panel(s + k * width / 4, z + .09, each, h - .18, tint, out + .075)
    w.panel(s, z + h * .5, width, .08, FRAME, out + .10)
    if trim:
        w.box(s, z - .16, width + .5, .34, .16, trim, out + .08)
        w.box(s, z + h + .02, .3, .22, .42, trim, out + .06)


def slot(m, w, s, z, h, tint, trim):
    w.panel(s, z, .56, h, tint, .05)
    if m.detail:
        w.panel(s, z + h * .5, .56, .07, FRAME, .08)
        w.box(s, z - .13, .86, .26, .13, trim, .06)


def bay(w, s, grow=0.):
    """Three outward faces of a canted oriel, in wall order."""
    return [w.xy(s - 1.36 - grow, -.02), w.xy(s - .74 - grow * .6, .86 + grow),
            w.xy(s + .74 + grow * .6, .86 + grow), w.xy(s + 1.36 + grow, -.02)]


def belt(m, w, s, z, top, tint, grow=0., caps=True):
    p = bay(w, s, grow)
    for a, b in zip(p, p[1:]):
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)
    if caps:
        m.quad(*[(*q, top) for q in p], tint)
        m.quad(*[(*q, z) for q in p[::-1]], tint)


def oriel(m, w, s, low, floors, first, index, ornate=True):
    top = low + floors * RISE
    belt(m, w, s, low, top, COPPER)
    p = bay(w, s)
    faces = [m.wall(a, b) for a, b in zip(p, p[1:])]
    for i in range(floors):
        z = low + i * RISE
        tint = pane(first + i, index, 1)
        for k, f in enumerate(faces):
            wide = f.length * (.72 if k == 1 else .56)
            if m.detail:
                f.panel(f.length / 2, z + .82, wide + .14, 2.0, FRAME, .03)
            f.panel(f.length / 2, z + .89, wide, 1.86, tint, .055)
            if m.detail:
                f.panel(f.length / 2, z + 1.8, wide, .07, FRAME, .08)
                if i:
                    f.panel(f.length / 2, z + .2, wide, .4, SHADOW, .03)
        if m.detail:
            belt(m, w, s, z + .66, z + .78, PATINA, .09)
            belt(m, w, s, z + 2.98, z + 3.16, PATINA, .11)
        elif i:
            belt(m, w, s, z - .3, z + .1, PATINA, .08)
    belt(m, w, s, top, top + .3, PATINA, .16)
    belt(m, w, s, top + .3, top + .5, COPPER, .32)
    if ornate:                                # pediment over the lowest storey
        z = low + RISE - .3
        belt(m, w, s, z, z + .24, PATINA, .26)
        a, b, c = w.pt(s - 1.05, z + .24, 1.13), w.pt(s + 1.05, z + .24, 1.13), w.pt(s, z + .74, 1.13)
        d, e, f = w.pt(s - 1.05, z + .24, .8), w.pt(s + 1.05, z + .24, .8), w.pt(s, z + .74, .8)
        m.tri(a, b, c, SHADOW)
        m.quad(a, c, f, d, COPPER)
        m.quad(c, b, e, f, COPPER)


def pilaster(m, w, s, wide=.72):
    w.box(s, 1.0, wide, .34, 6.45, STONE, .13)
    w.box(s, .0, wide + .22, .5, 1.0, STONE, .16)
    w.box(s, 7.4, wide + .3, .5, .48, PALE, .18)
    if m.detail:
        for k in range(-2, 3):
            w.panel(s + k * wide * .18, 1.25, .055, 5.95, SEAM, .315)
        for k in (-1, 1):                     # Ionic volutes
            centre = w.pt(s + k * wide * .5, 7.5, .47)
            ring = [w.pt(s + k * wide * .5 + .2 * cos(tau * i / 8),
                         7.5 + .2 * sin(tau * i / 8), .47) for i in range(8)]
            for a, b in edges(ring):
                m.tri(centre, a, b, SEAM)


def base(m, w):
    # Rusticated pavilions frame a recessed centre with paired pilasters.
    for k in (-1, 1):
        s = MID + k * END
        w.box(s, -.4, 4.55, .5, LEDGE + .4, STONE, .02)
        for z, h in ((.9, 3.1), (5.05, 2.75), (9.65, 2.0)):
            tint = pane(round(z / 4) + 1, 3 + k)
            if z < 1:
                w.arch(s, z, 1.9, h + .15, tint, .31, 10 if m.detail else 5)
            else:
                pair(m, w, s, z, 1.75, h, tint, .27)
        if m.detail:
            for i in range(13):
                z = .72 + i * .59
                for side in (-1, 1):
                    w.panel(s + side * 1.68, z, 1.1, .055, SEAM, .285)
            w.box(s, 4.72, 2.75, .62, .24, PALE, .36)
            for side in (-1, 1):
                w.box(s + side * 1.02, 4.22, .3, .44, .5, PALE, .32)
                w.box(s + side * 1.2, 7.05, .25, .24, .62, PALE, .32)
            w.box(s, 4.26, 1.4, .2, .22, PALE, .30)
    for k in (-1, 1):
        s = MID + k * ORIEL
        w.arch(s, .95, 1.75, 3.05, glass("4a5963") if k < 0 else warm("6d6250"), .06,
               10 if m.detail else 5)
        for half in (-.66, .66):
            pilaster(m, w, MID + k * SLOT + half)
        slot(m, w, MID + k * SLOT, 5.55, 1.65, DARK, PALE)
        slot(m, w, MID + k * SLOT, 9.95, 1.45, pane(3, 7 + k), PALE)
        if m.detail:
            w.panel(s, 3.05, 1.75, .09, FRAME, .10)
            w.panel(s, .95, .09, 2.9, FRAME, .10)
            w.box(MID + k * 6.62, .6, .28, .3, 7.1, STONE, .12)
    for i, s in enumerate((MID - ORIEL, MID, MID + ORIEL)):
        pair(m, w, s, 5.05, 1.7, 2.75, pane(2, i), 0)
        pair(m, w, s, 9.65, 1.7, 2.0, pane(3, i), 0)
        wide = 2.1 if i == 1 else 2.5
        w.box(s, 4.35, wide, .22, .5, PALE, .05)
        if m.detail:
            for j in range(9):                # small fret under the windows
                w.panel(s + (j - 4) * .23, 4.44, .1, .3, SEAM, .18)
            for side in (-1, 1):              # scrolled brackets below oriels
                w.box(s + side * 1.12, 11.0, .34, .46, 1.35, PALE, .2)
                w.box(s + side * 1.12, 11.75, .42, .74, .6, PALE, .3)
    # Entrance, blank marquee and carved crest.
    w.box(MID, -.3, 2.6, 1.5, .6, "77736b", .7)
    w.panel(MID, .3, 1.7, 2.95, FRAME, .06)
    w.panel(MID, .35, 1.35, 2.5, warm("6a5a45"), .09)
    w.box(MID, 3.2, 3.5, 2.7, .55, metal("292d30"), 1.35)
    w.box(MID, 3.75, 1.9, .4, .3, PALE, .15)
    if m.detail:
        w.box(MID, 4.05, .7, .36, .42, PALE, .15)
        for side in (-1, 1):
            m.beam(w.pt(MID + side * 1.5, 3.75, 2.5), w.pt(MID + side * 1.5, 5.0, .1), .035, FRAME, 4)
    # Dentil course at second floor, copper-topped ledge above the third.
    L = w.length
    w.box(L / 2, 8.3, L, .5, .32, STONE, .12)
    w.box(L / 2, 8.62, L, .95, .3, PALE, .25)
    w.box(L / 2, 12.25, L - 9.2, 1.75, .22, STONE, .33)
    w.box(L / 2, 12.47, L - 9.2, 1.85, .13, COPPER, .35)
    for k in (-1, 1):
        w.box(MID + k * END, 8.62, 4.65, .95, .32, PALE, .34)
        w.box(MID + k * END, 12.25, 4.65, .9, .35, STONE, .32)
        w.box(MID + k * END, 12.6, 4.65, .92, .06, COPPER, .33)
    if m.detail:
        for i in range(38):
            w.box(.35 + i * (L - .7) / 37, 8.4, .2, .2, .2, PALE, .46, top=False)


def upper(m, w):
    for k in (-1, 1):
        w.box(MID + k * END, LEDGE + .06, 4.55, .34, DECK - LEDGE, SAND, -.03, top=GRAVEL)
    for i in range(9):
        z, floor = LEDGE + i * RISE + .83, i + 4
        tall = 2.2 if i == 0 else 1.92
        for k in (-1, 1):
            pair(m, w, MID + k * END, z, 1.68, tall, pane(floor, 3 + k), .14, STONE)
            slot(m, w, MID + k * SLOT, z + .2, 1.18, pane(floor, 8 + k), STONE)
        if i >= 6:
            for j, s in enumerate((MID - ORIEL, MID, MID + ORIEL)):
                pair(m, w, s, z, 1.62, 1.85, pane(floor, j), 0, STONE)
    for j, s in enumerate((MID - ORIEL, MID, MID + ORIEL)):
        oriel(m, w, s, LEDGE, 6, 4, j)
    L = w.length
    for z, h, tint in ((LEDGE + RISE - .28, .32, STONE), (LEDGE + 7 * RISE + .12, .26, STONE),
                       (LEDGE + 8 * RISE + .3, .22, COPPER)):
        for k in (-1, 1):
            w.box(MID + k * END, z, 4.6, .44, h, tint, .03)
        if z > 30:
            w.box(L / 2, z, L - 9.1, .3, h, tint, .02)
        elif m.detail:
            for k in (-1, 1):
                w.box(MID + k * SLOT, z, 1.75, .2, h, tint, .0)


def cornice(m, w):
    L, span = w.length, w.length - 9.1
    w.box(L / 2, 42.75, span, .35, .55, PATINA, .15)
    w.box(L / 2, 43.45, span, 1.7, .3, SHADOW, .75)
    w.box(L / 2, 43.75, span, 2.1, .42, COPPER, .85)
    w.box(L / 2, 44.17, span, 2.25, .16, PATINA, .85, top="cfc9bb")
    count = 15 if m.detail else 8
    for i in range(count):
        w.box(L / 2 - span / 2 + span * (i + .5) / count, 42.95, .3, 1.2, .5, PATINA, .65, top=False)
    # Gabled hoods stand on sculptural copper brackets at either end.
    for k in (-1, 1):
        s, half, out = MID + k * END, 2.3, 1.95
        w.box(s, 42.9, 2 * half, .5, .5, PATINA, .3)
        w.box(s, 43.4, 2 * half, out, .36, COPPER, out / 2)
        a, b, c = (w.pt(s - half, 43.76, out), w.pt(s + half, 43.76, out), w.pt(s, 45.05, out))
        d, e, f = (w.pt(s - half, 43.76, -.5), w.pt(s + half, 43.76, -.5), w.pt(s, 45.05, -.5))
        m.tri(a, b, c, SHADOW)
        m.tri(e, d, f, PATINA)
        roof = standing_seam("c3c8bc")
        m.quad(a, c, f, d, roof)
        m.quad(c, b, e, f, roof)
        if m.detail:
            m.rail([a, c, b], .11, COPPER, 5)
        for side in (-1, 1):
            q = s + side * 1.55
            w.box(q, 40.5, .5, .75, .3, COPPER, .42)
            w.box(q, 40.8, .36, .5, 1.35, PATINA, .40)
            w.box(q, 42.15, .46, .95, .5, PATINA, .58)
            w.box(q, 42.65, .6, 1.4, .75, COPPER, .75)


def rear(m, wall, rows, bays, side, low=1, orioles=()):
    step = wall.length / bays
    for i in range(low, 12):
        z = 1.2 + i * 3.53
        for j in range(bays):
            if j in orioles:
                continue
            wall.panel(step * (j + .5), z, 1.05, 1.75, pane(i, j, side), .05)
            if m.detail:
                wall.box(step * (j + .5), z - .14, 1.3, .2, .14, STONE, .05)
                wall.panel(step * (j + .5), z + .85, 1.05, .07, FRAME, .08)
    for j in orioles:
        oriel(m, wall, step * (j + .5), 3 * RISE, 9, 4, j + side, False)


def parapet(m, ring, z, h, tint, skip=()):
    for i, w in enumerate(m.walls(ring)):
        if i not in skip:
            w.box(w.length / 2, z, w.length, .3, h, tint, -.16, top=PALE)


def roof(m):
    # Survey-height penthouse, with the smaller plant placed by eye.
    m.box(-4.73, 2.28, REAR, 2.28, 4.48, 3.9, RED, top=GREY, bottom=False)
    m.box(-.4, 2.3, REAR, 4.2, 3.1, .7, metal("8e918f"), top=GREY, bottom=False)
    m.box(-4.5, -4.9, REAR, 1.7, 5.2, 1.1, RED, top=GREY, bottom=False)
    m.box(.85, -7.3, REAR, 2.6, 3.7, 4.6, "8a8781", top="e4e1d8", bottom=False)
    m.box(.85, -7.3, REAR + 4.6, 1.4, 1.9, .4, metal("62676a"), bottom=False)
    m.box(-3.9, -12.7, REAR, 2.3, 4.2, .9, "a09a8f", top="908b83", bottom=False)
    x, y, z, r = 4.1, -12.8, REAR + 2.5, 1.75
    n = 16 if m.detail else 9
    m.box(x, y, z - .22, 3.3, 3.3, .22, FRAME)
    for a in (-1, 1):
        for b in (-1, 1):
            m.box(x + a * 1.35, y + b * 1.35, REAR, .2, .2, 2.3, FRAME, bottom=False)
    m.column(x, y, z, r, 3.5, "8b6a4e", n, cap=False)
    m.column(x, y, z + 3.5, r + .12, 1.05, metal("aeb0ac"), n, upper=0)
    if m.detail:
        for i in range(5):
            m.column(x, y, z + .3 + i * .7, r + .035, .07, FRAME, n, cap=False)
        for a in (-1, 1):
            m.beam((x + a * 1.35, y - 1.35, REAR), (x + a * 1.35, y + 1.35, z - .2), .05, FRAME, 4)
        for vx, vy in ((-8, 9.2), (-4.6, 8.6), (-.8, 8.9), (3.9, 6), (7.4, 4), (9.3, 5.6)):
            m.column(vx, vy, DECK, .09, 1.6, metal("6b6a66"), 6)
        for vx, vy in ((-7.2, -14.6), (-1.4, -14.8), (6.9, -14.4), (6.8, -9.4)):
            m.column(vx, vy, REAR, .1, 1.4, metal("6b6a66"), 6)
        m.rail([(2.5, 2.2, DECK + .5), (4.2, 3.6, DECK + .6), (4.4, 5.8, DECK + .6)],
               .38, metal("a4a8a6"), 8)
        m.box(4.4, 5.9, DECK, 1.3, 1.3, 1.1, metal("999d9a"), bottom=False)


def build(m):
    # Outlines follow the survey roof planes, as the adjoining buildings do.
    wing = [(2.3, .4), (EAST, .4), (EAST, FRONT), (WEST, FRONT), (WEST, FRONT - 1.7),
            (WEST, -.42), (-6.97, -.42)]
    back = [(-8.65, -16.88), (9.0, -16.88), (9.0, -8.41), (2.26, -8.41),
            (2.26, .45), (-6.97, .45), (-6.97, -8.31), (-8.65, -8.31)]
    front = m.wall((EAST, FRONT), (WEST, FRONT))
    for i, wall in enumerate(m.walls(wing)):
        if i == 6:
            continue                          # inside the spine
        for z, top, tint in (((-.4, LEDGE, STONE), (LEDGE, DECK, SAND)) if i in (2, 3)
                             else ((-.4, DECK, RED),)):
            m.quad(wall.pt(0, z), wall.pt(wall.length, z), wall.pt(wall.length, top), wall.pt(0, top), tint)
    m.cap(wing, DECK, GRAVEL)
    m.prism(back, -.4, REAR, RED, cap="aa9f8d")
    # The raised spine reaches onto the front wing in the survey.
    m.box(-1.75, 2.45, DECK, 8.25, 4.1, REAR - DECK, RED, top=GREY, bottom=False)

    base(m, front)
    upper(m, front)
    cornice(m, front)
    walls = m.walls(back)
    rear(m, m.wall((2.3, .4), (EAST, .4)), 12, 4, 2, 2, (1, 3))
    rear(m, walls[0], 12, 6, 3, 1, (1, 4))
    rear(m, walls[1], 12, 3, 4, 2)
    rear(m, walls[2], 12, 3, 5, 2)
    rear(m, walls[3], 12, 3, 6, 2)
    parapet(m, wing, DECK, .85, RED, (2, 6))
    parapet(m, back, REAR, .75, RED, (3, 4, 5, 6))
    front.box(MID, DECK, front.length, .34, .8, SAND, -.18, top="cfc9bb")
    roof(m)
