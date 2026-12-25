"""Park Central Hotel, 640 Ocean Drive, Miami Beach. Henry Hohauser, 1937.

The origin is the middle of the 15 by 37 m block. Ocean Drive is on the
negative Y side and north is positive X. Walls, roofs and rooftop equipment
follow federal lidar. Window sizes and ornament are by eye.
"""
from math import cos, pi, sin, tau

from art import glass, metal, pavers, warm, washed

PLACE = dict(
    name="Park Central Hotel",
    at=[-80.13183214, 25.77636813],
    angle=78.9,
    group="attraction",
    view=[0, -3, 9, 19.75, 60, -46],
    detail=60,
    replace=[[-7.6, -18.65, 7.6, 18.65]],
    lot=dict(ground=[[-9.3, -21.2], [8.6, -21.2], [8.6, 19.4], [-12.6, 19.4], [-12.6, -6.3], [-9.3, -6.3]],
             surface="plaza"),
)

WHITE = washed("f3f1ec")         # street front, softly lit at night
PLASTER = "f3f1ec"               # the same paint, left unlit
SHADE = "d9d7d2"
LAVENDER = washed("bdb2cb")
BLUE = washed("2f479c")
GREEN = "7fb09c"
FRAME = "e9e7e0"
ROOF = "c9c8c3"
DECK = "a9a49a"
PANE = glass("3d4a55")
LAMP = warm("4a5058")            # dark by day, an occupied room at night
STEEL = metal("9da3a5")
DARK = metal("3a3f44")

HALF, FRONT, STEP, BACK = 7.6, -18.65, -.5, 18.65
WING_BACK = -14.9                # rear edge of the white corner bays
PIER_BACK = -14.05               # rear edge of the blue side piers
LEDGE = 6.45                     # green ledge over the second floor
LOW, HIGH = 18.58, 21.45         # rear and front roofs
SILLS = [7.4 + 2.95 * i for i in range(5)]


def occupied(face, floor, bay):
    return (face * 5 + floor * 7 + bay * 11 + floor * bay * 3) % 13 in (1, 6, 9)


def sash(m, w, s, z, width, height, lit=False, across=3, up=4, split=False):
    w.panel(s, z - .08, width + .18, height + .16, FRAME, .04)
    w.panel(s, z, width, height, LAMP if lit else PANE, .075)
    if m.detail:
        for i in range(1, across):
            wide = .1 if split and i * 2 == across else .035
            w.panel(s - width / 2 + width * i / across, z, wide, height, FRAME, .1)
        for i in range(1, up):
            w.panel(s, z + height * i / up - .018, width, .035, FRAME, .105)


def disc(m, w, s, z, r, tint, out=.06):
    n = 16 if m.detail else 8
    for i in range(n):
        a, b = tau * i / n, tau * (i + 1) / n
        m.tri(w.pt(s, z, out), w.pt(s + r * cos(a), z + r * sin(a), out),
              w.pt(s + r * cos(b), z + r * sin(b), out), tint)


def octagon(m, w, s, z, r):
    for size, tint, out in ((r + .1, FRAME, .05), (r, PANE, .085)):
        p = [w.pt(s + size * cos(pi / 8 + tau * i / 8), z + size * sin(pi / 8 + tau * i / 8), out) for i in range(8)]
        for i in range(1, 7):
            m.tri(p[0], p[i], p[i + 1], tint)


def quad(m, x0, y0, x1, y1, z0, z1, tint):
    """A wall seen from its right-hand side, walking from the first point."""
    m.quad((x0, y0, z0), (x1, y1, z0), (x1, y1, z1), (x0, y0, z1), tint)


def block(m, x0, y0, x1, y1, z0, z1, tint, top=None, bottom=False):
    m.box((x0 + x1) / 2, (y0 + y1) / 2, z0, x1 - x0, y1 - y0, z1 - z0, tint, top=top, bottom=bottom)


def body(m):
    # Long sides and rear, with the roof step between front block and wing.
    quad(m, -HALF, STEP, -HALF, -16.6, 0, HIGH, PLASTER)
    quad(m, HALF, -16.6, HALF, STEP, 0, HIGH, PLASTER)
    quad(m, -HALF, BACK, -HALF, STEP, 0, LOW, PLASTER)
    quad(m, HALF, STEP, HALF, BACK, 0, LOW, PLASTER)
    quad(m, HALF, BACK, -HALF, BACK, 0, LOW, PLASTER)
    quad(m, HALF, STEP, -HALF, STEP, LOW, HIGH, PLASTER)
    m.quad((-HALF, FRONT, HIGH), (HALF, FRONT, HIGH), (HALF, STEP, HIGH), (-HALF, STEP, HIGH), ROOF)
    m.quad((-HALF, STEP, LOW), (HALF, STEP, LOW), (HALF, BACK, LOW), (-HALF, BACK, LOW), ROOF)
    # Rear parapet.
    t = .32
    block(m, -HALF, STEP, -HALF + t, BACK, LOW, 19.95, PLASTER)
    block(m, HALF - t, STEP, HALF, BACK, LOW, 19.95, PLASTER)
    block(m, -HALF + t, BACK - t, HALF - t, BACK, LOW, 19.95, PLASTER)
    # Front block parapet, white behind the painted street corners.
    for side in (-1, 1):
        x0, x1 = sorted((side * HALF, side * (HALF - t)))
        block(m, x0, PIER_BACK, x1, STEP, HIGH, 22.7, PLASTER)
    block(m, -HALF + t, STEP - t, HALF - t, STEP, HIGH, 22.65, PLASTER)


def street_front(m):
    w = m.wall((-8, FRONT), (8, FRONT))
    quad(m, -3, FRONT, 3, FRONT, 6.95, HIGH, LAVENDER)
    quad(m, -3.4, FRONT, 3.4, FRONT, 3.65, 6.95, BLUE)
    m.box(0, FRONT + .2, HIGH, 6, .4, 1.55, LAVENDER, bottom=False)
    for side in (-1, 1):
        x0, x1 = sorted((side * 3, side * 3.85))
        quad(m, x0, FRONT, x1, FRONT, 6.95, HIGH, BLUE)
        block(m, x0, FRONT, x1, FRONT + .4, HIGH, 23, BLUE)
        # Lower white shoulder and a louvered lantern at the foot of the pier.
        x0, x1 = sorted((side * 2.98, side * 3.85))
        block(m, x0, FRONT - .2, x1, FRONT, LEDGE, 8.7, WHITE)
        m.box(side * 3.43, FRONT - .16, 8.7, .56, .32, 1.05, LAVENDER)
        if m.detail:
            m.box(side * 3.43, FRONT - .14, 9.75, .34, .28, .18, LAVENDER)
            for i in range(3):
                w.panel(8 + side * 3.43, 8.92 + i * .25, .36, .12, "343a46", .345)
        # Three fluted lines climb each pier and turn outward along the parapet.
        lines = (-.2, 0, .2) if m.detail else (0,)
        for d in lines:
            thick = .07 if m.detail else .15
            top = 22.05 - d
            s = 8 + side * (3.43 + d)
            w.panel(s, 9.95, thick, top - 9.95, GREEN, .035)
            a, b = 3.43 + d - thick / 2, 6.95
            w.panel(8 + side * (a + b) / 2, top, b - a, thick, GREEN, .035)
        for x in (4.75, 6.4):
            disc(m, w, 8 + side * x, 22.0, .36, WHITE, .07)
    # Three window columns in the center.
    for x, width in ((-1.62, .42), (0, .92), (1.62, .42)):
        w.panel(8 + x, 7.3, width + .14, 22.85 - 7.3 if x else SILLS[-1] + 1.6 - 7.3, WHITE, .02)
        for i, z in enumerate(SILLS):
            sash(m, w, 8 + x, z, width, 1.5, occupied(1, i, int(x * 2) + 4), 3 if not x else 1, 5)
            if i < 4 and not x:
                for k in range(2 if m.detail else 1):
                    c = z + 1.95 + k * .56
                    for e in (-1, 1):
                        p = [(0, c + .26), (e * .24, c + .02), (e * .24, c - .22), (0, c + .02)]
                        p = p if e < 0 else p[::-1]
                        m.quad(*[w.pt(8 + u, v, .05) for u, v in p], GREEN)
            elif x and (m.detail or i == 4):
                w.panel(8 + x, z + 1.62, .09, 1.2, GREEN, .05)
        if x and m.detail:
            for k in range(3):
                w.box(8 + x, 22.25 + k * .13, .2, .16, .08, BLUE, .08)
    for x in (-1.75, 0, 1.75):
        octagon(m, w, 8 + x, 5.75, .46)


def corner(m, side):
    """White corner bay with wrapped windows, over the projecting second floor."""
    inner, outer = side * 3.85, side * 7.75
    x0, x1 = sorted((inner, outer))
    front = FRONT - .2
    block(m, x0, front, x1, WING_BACK, LEDGE, 21.5, WHITE, top=False)
    # Only the narrow ledge in front of the parapet shows on top.
    m.quad((x0, front, 21.5), (x1, front, 21.5), (x1, FRONT, 21.5), (x0, FRONT, 21.5), WHITE)
    a, b = sorted((side * HALF, outer))
    m.quad((a, FRONT, 21.5), (b, FRONT, 21.5), (b, WING_BACK, 21.5), (a, WING_BACK, 21.5), WHITE)
    # Blue parapet, set back from the white bay with a stepped shoulder.
    a, b = sorted((inner, side * 7.25))
    block(m, a, FRONT, b, FRONT + .4, 21.45, 22.7, BLUE)
    a, b = sorted((side * 7.22, side * HALF))
    block(m, a, FRONT + .4, b, PIER_BACK, HIGH, 22.7, BLUE)
    block(m, a, FRONT + .05, b, FRONT + .4, HIGH, 22.35, BLUE)
    f = m.wall((-8, front), (8, front))
    face = m.wall((outer, WING_BACK), (outer, front)) if side < 0 else m.wall((outer, front), (outer, WING_BACK))
    edge = face.length if side < 0 else 0
    inward = -1 if side < 0 else 1

    def wrapped(z, height, tint, width=2.05, out=.04):
        f.panel(8 + side * (7.75 - width / 2 + out / 2), z, width + out, height, tint, out)
        face.panel(edge + inward * (width / 2 - out / 2), z, width + out, height, tint, out)

    for i, z in enumerate(SILLS):
        wrapped(z - .08, 1.66, FRAME)
        for k, (w, s) in enumerate(((f, 8 + side * 6.76), (face, edge + inward * .99))):
            lit = occupied(2 + side, i, 0)      # one corner room, two faces
            sash(m, w, s, z, 1.78, 1.5, lit, 6, 5, True)
        for d in (-.62, -.47, -.32) if m.detail else (-.47,):
            wrapped(z + d, .07 if m.detail else .14, GREEN, out=.045)
    # Second floor: lavender band, a ribbon of windows and the green ledge.
    x0, x1 = (-8.2, -3.35) if side < 0 else (3.35, 8.05)
    y0, y1 = -19.55, -15.25
    block(m, x0, y0, x1, y1, 3.65, 6.3, LAVENDER, top=False, bottom=True)
    block(m, x0 - (.25 if side < 0 else .1), y0 - .28, x1 + (.1 if side < 0 else .25), y1 + .1, 6.3, LEDGE, GREEN, bottom=True)
    f = m.wall((-8.2, y0), (8.2, y0))
    p = m.wall((x0, y1), (x0, y0)) if side < 0 else m.wall((x1, y0), (x1, y1))
    c = 8.2 + side * (6.15 if side < 0 else 6.0)
    sash(m, f, c, 4.78, 3.7, 1.38, False, 8, 4, True)
    sash(m, p, p.length / 2, 4.78, 3.7, 1.38, False, 8, 4, True)
    # Keep the same few lit panes at both scales.
    f.panel(c + side * .925, 4.82, 1.7, 1.3, LAMP, .085)
    # Piers of the arcade.
    for x in (x0 + .32, x1 - .32):
        m.box(x, y0 + .4, .9, .56, .7, 2.75, WHITE, bottom=False, top=False)
    m.box(-7.8 if side < 0 else 7.7, -16.9, .9, .56, .7, 2.75, WHITE, bottom=False, top=False)


def side_faces(m):
    """The long garden and alley walls."""
    for side in (-1, 1):
        w = m.wall((-HALF, BACK), (-HALF, -16.6)) if side < 0 else m.wall((HALF, -16.6), (HALF, BACK))

        def at(y):
            return BACK - y if side < 0 else y + 16.6

        pier = at((WING_BACK + PIER_BACK) / 2)
        base = LEDGE
        w.panel(pier, base, .85, HIGH - base, BLUE, .02)
        for d in (-.2, 0, .2) if m.detail else (0,):
            thick = .07 if m.detail else .15
            top = 22.05 + d * (-1 if side < 0 else 1) * (1 if side < 0 else -1)
            y = (WING_BACK + PIER_BACK) / 2 - d
            w.panel(at(y), base, thick, top - base, GREEN, .055)
            # The parapet line sits over the white bay on the same wall plane.
            a, b = -18.2, y + thick / 2
            m_ = m.wall((-HALF, 0), (-HALF, -19)) if side < 0 else m.wall((HALF, -19), (HALF, 0))
            m_.panel(-(a + b) / 2 if side < 0 else (a + b) / 2 + 19, top, b - a, thick, GREEN, .055)
        m_ = m.wall((-HALF, 0), (-HALF, -19)) if side < 0 else m.wall((HALF, -19), (HALF, 0))
        for y in (-15.6, -17.3):
            disc(m, m_, -y if side < 0 else y + 19, 22.0, .36, WHITE, .09)
        # Front block: one slim bath window, then paired casements.
        for i, z in enumerate(SILLS):
            for k, (y, width) in enumerate(((-11.7, .5), (-8.9, 1.75), (-5.4, 1.45), (-2.3, 1.45))):
                sash(m, w, at(y), z, width, 1.5, occupied(4 + side, i, k), 4 if width > 1 else 1, 5, width > 1)
        for i, z in enumerate(SILLS[:4]):
            for k in range(6):
                sash(m, w, at(1.35 + 3.12 * k), z, 1.35, 1.5, occupied(7 + side, i, k), 4, 5, True)
        for y in (-8.9, -5.4, -2.3) if side < 0 else (-2.3,):      # penthouse to the north
            disc(m, w, at(y), 21.9, .33, BLUE)
        for k in range(0, 6, 2):
            disc(m, w, at(1.35 + 3.12 * k), 18.9, .3, BLUE)
        # Tall public-room windows under a ledge.
        w.box(at(8.2), 6.25, 20.6, .5, .16, GREEN, .2)
        for k in range(5):
            y = 4.47 + 3.12 * k
            if side < 0:
                sash(m, w, at(y), 1.35, 1.35, 4.2, k in (1, 4), 4, 8, True)
            elif k % 2:
                sash(m, w, at(y), 1.6, 1.2, 1.5, False, 3, 4)
    # Garden doors with three octagons above, framed in green.
    w = m.wall((-HALF, BACK), (-HALF, -16.6))
    s = BACK + 9.3
    w.panel(s, .1, 5.3, 6.1, GREEN, .03)
    w.panel(s, .1, 4.9, 5.85, PLASTER, .06)
    for d in (-1.4, 0, 1.4):
        octagon(m, w, s + d, 4.95, .4)
    w.panel(s, .1, 3.6, 3.75, FRAME, .08)
    w.panel(s, .1, 3.4, 3.6, LAMP, .11)
    if m.detail:
        for i in range(1, 6):
            w.panel(s - 1.7 + 3.4 * i / 6, .1, .1 if i % 2 == 0 else .04, 3.6, FRAME, .14)
        for i in range(1, 5):
            w.panel(s, .1 + .72 * i, 3.4, .04, FRAME, .145)


def rear(m):
    w = m.wall((HALF, BACK), (-HALF, BACK))
    for i, z in enumerate(SILLS[:4]):
        for k in range(6):
            sash(m, w, 1.5 + 2.44 * k, z, .95, 1.4, occupied(9, i, k), 2, 4)
    w.panel(4, .1, 2.6, 2.7, STEEL, .05)
    for s in (8.6, 11.6):
        sash(m, w, s, 1.8, 1.2, 1.2)


def entrance(m):
    # Recessed ground floor behind the arcade.
    m.quad((-3.35, -16.6, 3.65), (3.35, -16.6, 3.65), (3.35, FRONT, 3.65), (-3.35, FRONT, 3.65), SHADE)
    quad(m, -HALF, -16.6, HALF, -16.6, .9, 3.65, BLUE)
    w = m.wall((-HALF, -16.6), (HALF, -16.6))
    w.panel(HALF, .9, 4.5, 2.6, FRAME, .04)
    w.panel(HALF, .9, 4.3, 2.5, LAMP, .07)
    for i in range(1, 6):
        if m.detail:
            w.panel(HALF - 2.15 + 4.3 * i / 6, .9, .12 if i % 2 else .06, 2.5, DARK, .1)
    for x in (-5.6, 5.6):
        sash(m, w, HALF + x, 1.6, 1.7, 1.7, False, 4, 4, True)
    # Stepped canopy. The sign rail above it stays blank.
    for i, (z, h) in enumerate(((3.95, .2), (4.15, .2), (4.35, .2))):
        out = .16 * i
        block(m, -3.3 - out, -20.0 - out, 3.3 + out, FRONT, z, z + h, metal("b9b4ab"), bottom=not i)
    m.box(0, -20.0, 4.62, 6.0, .06, .5, STEEL)
    # Terrace, steps and rails.
    block(m, -8.2, -20.3, -2.3, -16.6, 0, .9, SHADE, top=DECK)
    block(m, 2.3, -20.3, 8.05, -16.6, 0, .9, SHADE, top=DECK)
    block(m, -2.3, -19.2, 2.3, -16.6, 0, .9, SHADE, top=DECK)
    for i in range(4):
        block(m, -2.3, -19.2 - .32 * (i + 1), 2.3, -19.2 - .32 * i, 0, .72 - .18 * i, pavers("c5a898"))
    for side in (-1, 1):
        m.box(side * 2.6, -20.1, .9, .55, .55, 1.1, WHITE, bottom=False)
        m.box(side * 2.6, -20.1, 2.0, .34, .34, .6, warm("e7d3a4"), bottom=False)
        m.box(side * 2.6, -20.1, 2.6, .5, .5, .12, WHITE)
        a, b = side * 2.9, side * 8.0
        for z in (1.2, 1.5, 1.8) if m.detail else (1.8,):
            m.beam((a, -20.2, z), (b, -20.2, z), .03, STEEL, 4)
            if side < 0:
                m.beam((b, -20.2, z), (b, -17.3, z), .03, STEEL, 4)
        for i in range(5) if m.detail else ():
            x = a + (b - a) * i / 4
            m.beam((x, -20.2, .9), (x, -20.2, 1.85), .035, STEEL, 4)
        m.light(side * 5.7, -18.2, 3.3, 4.2, "ffc98d")
    m.light(0, -18.8, 3.6, 5.5, "ffc98d")


def roof(m):
    # Elevator penthouse, flush with the north wall, and the stair tower.
    block(m, 2.05, -8.95, 7.95, -3.65, HIGH, 24.8, PLASTER, top=ROOF)
    block(m, 1.7, -12.15, 6.15, -8.65, HIGH, 26.1, PLASTER, top=ROOF)
    block(m, 4.55, -9.65, 6.05, -8.55, 26.1, 27.05, PLASTER)
    block(m, 1.45, -13.4, 6.4, -12.15, 23.2, 23.4, PLASTER, bottom=True)
    block(m, 1.45, -12.45, 6.4, -8.95, 25.85, 26.08, PLASTER, bottom=True)
    w = m.wall((1.7, -12.15), (6.15, -12.15))
    w.panel(2.0, 24.05, 2.9, 1.55, SHADE, .03)
    for i in range(8) if m.detail else ():
        w.box(2.0, 24.1 + i * .19, 2.9, .1, .08, PLASTER, .06)
    w.panel(3.6, 21.5, .85, 1.65, DARK, .04)
    # Low bulkhead against the step, on the rear roof.
    block(m, 2.9, STEP, 7.2, STEP + .85, LOW, 20.8, PLASTER, top=ROOF)
    # Screened plant well on the alley side.
    t = .22
    x0, x1, y0, y1 = -2.55, 3.15, 13.95, BACK
    block(m, x0, y0, x0 + t, y1, LOW, 22.45, PLASTER)
    block(m, x1 - t, y0, x1, y1, LOW, 22.45, PLASTER)
    block(m, x0 + t, y0, x1 - t, y0 + t, LOW, 22.45, PLASTER)
    block(m, x0 + t, y1 - t, x1 - t, y1, 19.95, 22.45, PLASTER)
    block(m, x1, y1 - .7, 4.6, y1 - .02, 19.95, 22.5, PLASTER)
    m.quad((x0 + t, y0 + t, 21.4), (x1 - t, y0 + t, 21.4), (x1 - t, y1 - t, 21.4), (x0 + t, y1 - t, 21.4), DECK)
    for x in (-1.35, .3, 1.95):
        unit(m, x, 16.3, 21.4, 1.35, 1.7, 1.75)
    # Ducts and small condensers along the north parapet.
    for y in (9.6, 11.6):
        unit(m, 5.7, y, LOW, 1.2, 1.3, 1.5)
    m.box(5.5, 13.7, LOW, .9, 2.2, 1.7, STEEL, bottom=False)
    m.box(5.9, 16.3, LOW, .7, 3.4, 1.95, STEEL, bottom=False)
    # Condensers on raised steel frames over the front roof.
    for r, x in enumerate((-2.2, -4.55)):
        for i in range(6):
            y = -5.2 - 1.85 * i
            if (r, i) != (1, 0):
                unit(m, x, y, 22.25, .8, .95, .85 + (.7 if i == 5 and not r else 0))
        for d in (-.6, .6) if m.detail else (0,):
            m.box(x + d, -9.4, 22.05, .14, 11.4, .16, STEEL)
        for y in (-4.2, -8, -11.8, -14.6) if m.detail else (-4.2, -14.6):
            m.box(x, y, HIGH, .14, .14, .6, STEEL, bottom=False)
    for x, y in ((2.6, -14.7), (4.2, -14.7), (6.0, -13.6), (6.0, -15.0)):
        unit(m, x, y, HIGH, 1.1, 1.0, 1.65)


def unit(m, x, y, z, w, d, h):
    m.box(x, y, z, w, d, h, metal("bcc0bf"), bottom=False)
    if m.detail:
        m.column(x, y, z + h, min(w, d) * .36, .05, DARK, 8)


def garden(m):
    """The rounded canopy and louvered shades attached to the south wall."""
    y, r, x = -2.95, 2.6, -HALF
    n = 14 if m.detail else 8
    ring = [(x, y + r)] + [(-9.3 - r * sin(pi * i / n), y + r * cos(pi * i / n)) for i in range(n + 1)] + [(x, y - r)]
    m.prism(ring, 4.45, 4.75, PLASTER, bottom=True)
    for d in (-1.7, 1.7):
        m.column(-10.7, y + d, 0, .09, 4.45, PLASTER, 6, cap=False)
    x0, x1, y0, y1 = -11.95, -HALF - .5, 2.9, 18.1
    for i in range(5):
        yy = y0 + (y1 - y0) * i / 4
        m.box((x0 + x1) / 2, yy, 5.55, x1 - x0, .16, .28, FRAME)
        m.box(x0 + .1, yy, 0, .16, .16, 5.55, FRAME, bottom=False, top=False)
    for xx in (x0 + .1, x1):
        m.box(xx, (y0 + y1) / 2, 5.55, .16, y1 - y0, .3, FRAME)
    if m.detail:
        for i in range(4):
            for k in range(10):
                m.box((x0 + x1) / 2, y0 + (y1 - y0) * (i + (k + .75) / 10.5) / 4, 5.68, x1 - x0 - .2, .27, .05, "d8c9b4")
    else:
        m.box((x0 + x1) / 2, (y0 + y1) / 2, 5.68, x1 - x0 - .2, y1 - y0 - .2, .05, "d2c5b2")


def build(m):
    body(m)
    street_front(m)
    corner(m, -1)
    corner(m, 1)
    side_faces(m)
    rear(m)
    entrance(m)
    roof(m)
    garden(m)
