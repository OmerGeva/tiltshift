"""The Academy of Natural Sciences on Logan Square, Philadelphia.

The Parkway front is on the negative Y side, with 19th Street along negative X
and Cherry Street at positive Y. Extents and roof levels follow federal lidar.
Heights start from the pavement at the main entrance.
"""
from math import cos, pi, sin

from art import (ashlar, brick, glass, metal, rectangle, standing_seam, warm)

PLACE = dict(
    name="Academy of Natural Sciences",
    at=[-75.17125312, 39.95683169],
    angle=171.2,
    group="attraction",
    view=[-3, -8, 8, 18.5, 57, 222],
    detail=60,
    replace=[[[-27.9, -41.5], [-22.4, -41.5], [-22.4, -43.5], [-10, -43.5], [-10, -41.5],
              [15.1, -41.5], [15.1, -43.5], [27.9, -43.5], [27.9, -19.2], [32.7, -19.2],
              [32.7, 29.1], [18.9, 29.1], [18.9, 28.7], [8.2, 28.7], [8.2, 36.9],
              [1.4, 36.9], [1.4, 46.5], [-28.3, 46.5], [-28.3, 27], [-27.9, 27]]],
    lot=dict(ground=[[-29.6, -42.5], [-23.2, -42.5], [-23.2, -45.8], [-9.2, -45.8], [-9.2, -42.5],
                     [14.3, -42.5], [14.3, -44.4], [29.3, -44.4], [29.3, -19.8], [33, -19.8],
                     [33, 30], [9.1, 30], [9.1, 37.8], [2.3, 37.8], [2.3, 47.4], [-29.6, 47.4]],
             surface="plaza"),
)

BRICK = brick("94604f")
DEEP = brick("7f5247")
STONE = ashlar("dcd3c0")
TRIM = "e2dac9"
SHADE = "aaa08e"
GRANITE = ashlar("c2bdb2")
SILL = "8b6a5b"
FRAME = "5f6666"
PANE = glass("40505c")
LAMP = warm("40505c")
SIGN = "23272a"
ROOF = "5d605f"
PALE = "d3d4cf"
COURT = "777a78"
GREEN = standing_seam("8d9a8c")
STEEL = metal("a5abad")
DARK = metal("3b4043")

# Facade levels of the Parkway block.
BASE, BELT, STRING, CORNICE, DECK, RAIL = 2.3, 7.9, 13.55, 17.05, 17.8, 18.75
MID = 19.9          # roof of the 19th Street galleries
TALL = 27.45        # roof of the west wing
EAVE = 21.0         # corner building on Cherry Street

FRONT = [(-27.45, -41.0), (-21.9, -41.0), (-21.9, -43.0), (-10.4, -43.0), (-10.4, -41.0),
         (15.5, -41.0), (15.5, -43.0), (27.4, -43.0), (27.4, -37.4), (28.1, -37.4),
         (28.1, -25.0), (27.4, -25.0), (27.4, -20.0), (-27.45, -20.0), (-27.45, -25.2),
         (-28.15, -25.2), (-28.15, -37.2), (-27.45, -37.2)]


def offset(ring, d):
    """Move the axis-aligned edges of a counterclockwise ring outwards."""
    n, out = len(ring), []
    for i, (x, y) in enumerate(ring):
        for a, b in ((ring[i - 1], (x, y)), ((x, y), ring[(i + 1) % n])):
            if abs(a[0] - b[0]) < 1e-6:
                nx = x + d * (1 if b[1] > a[1] else -1)
            else:
                ny = y - d * (1 if b[0] > a[0] else -1)
        out.append((nx, ny))
    return out


def lit(*key):
    """Same occupied rooms at both detail levels."""
    h = 17
    for k in key:
        h = (h * 31 + int(k) * 7 + 5) % 101
    return h < 21


def pane(m, w, s, z, width, h, on, cols=2, rows=(.5,), arch=0, out=.07):
    paint = LAMP if on else PANE
    if arch:
        w.arch(s, z, width, h, paint, out, 8 if m.detail else 4)
    else:
        w.panel(s, z, width, h, paint, out)
    if m.detail:
        for i in range(1, cols):
            w.panel(s - width / 2 + width * i / cols, z, .09, h - (width * .06 if arch else 0), FRAME, out + .02)
        for r in rows:
            w.panel(s, z + h * r - .05, width, .1, FRAME, out + .025)


def opening(m, w, s, z, width, h, on, cap=True, **k):
    """Rectangular window in a stone surround."""
    w.panel(s, z - .15, width + .7, h + .5, STONE, .04)
    pane(m, w, s, z, width, h, on, **k)
    if m.detail:
        w.box(s, z - .3, width + .95, .36, .2, TRIM, .1)
        if cap:
            w.box(s, z + h + .28, width + 1.05, .5, .22, TRIM, .14)


def arched(m, w, s, z, width, h, on, key=True):
    w.arch(s, z, width + .75, h + .4, STONE, .04, 8 if m.detail else 4)
    pane(m, w, s, z, width, h, on, arch=1, rows=(.56,))
    if key and m.detail:
        w.box(s, z + h - .02, .4, .32, .62, TRIM, .12)


def triple(m, w, s, z, h, on, pediment=False):
    """Three lights with stone mullions."""
    w.panel(s, z - .15, 5.0, h + .5, STONE, .04)
    for j, (t, width) in enumerate(((-1.62, .95), (0, 1.75), (1.62, .95))):
        pane(m, w, s + t, z, width, h, on, cols=2 if j == 1 else 1)
    if m.detail:
        w.box(s, z - .3, 5.3, .36, .2, TRIM, .1)
        w.box(s, z + h + .28, 5.4, .5, .22, TRIM, .14)
        if pediment:
            a, b, c = (w.pt(s - 1.35, z + h + .5, .36), w.pt(s + 1.35, z + h + .5, .36),
                       w.pt(s, z + h + 1.2, .36))
            m.tri(a, b, c, TRIM)
            for p, q in ((a, c), (c, b)):
                m.beam(p, q, .09, STONE, 4)


def quoins(m, w, at, z0, z1, side=1):
    """Long and short corner stones. `side` points into the wall."""
    if not m.detail:
        w.panel(at + side * .5, z0, 1.0, z1 - z0, STONE, .05)
        return
    n = max(2, round((z1 - z0) / .62))
    step = (z1 - z0) / n
    for i in range(n):
        width = 1.25 if i % 2 else .78
        w.panel(at + side * width / 2, z0 + i * step + .025, width, step - .05, STONE, .06)


def band(m, ring, z, h, out, tint=STONE):
    """A projecting course around a closed ring."""
    r = offset(ring, out)
    m.sides(r, z, r, z + h, tint)
    m.cap(r, z + h, tint, [ring[::-1]])


def balustrade(m, w, s, width, z, h=.72, out=.23):
    w.panel(s, z, width, h, SHADE, out)
    if m.detail:
        n = max(3, round(width / .34))
        for i in range(n):
            w.panel(s - width / 2 + (i + .5) * width / n, z, .17, h, TRIM, out + .04)
        for side in (-1, 1):
            w.panel(s + side * (width / 2 + .22), z - .1, .44, h + .2, STONE, out + .05)


def shell(m, ring, top, paint=BRICK, z=0):
    m.prism(ring, z, top, paint, cap=False)


# ---------------------------------------------------------------- Parkway block
def portal(m, w):
    """Stone frontispiece with paired columns and a small balcony."""
    s, half = w.length / 2, w.length / 2
    y = -43.0
    m.box(-16.15, y - .2, 0, 11.75, .5, BASE, GRANITE)
    w.panel(s, BASE, w.length, BELT - BASE, STONE, .05)
    # Deep doorway, four steps and a blank panel over the doors.
    w.panel(s, .7, 2.7, 6.0, SHADE, .47)
    w.panel(s, .7, 2.0, 3.35, DARK, .5)
    w.panel(s, 4.55, 2.6, 1.45, SIGN, .52)
    if m.detail:
        for t in (-.47, .47):
            w.panel(s + t, .85, .8, 2.05, LAMP, .54)
        w.panel(s, 3.05, 1.75, .75, LAMP, .54)
    else:
        w.panel(s, .85, 1.74, 2.95, LAMP, .54)
    for i in range(4 if m.detail else 1):
        h = .7 - i * .17
        m.box(-16.15, y - .75 - i * .34, 0, 3.9, .7, h, GRANITE)
    m.light(-16.15, y - 1.7, 2.7, 6.5, "ffcf94")
    for side in (-1, 1):
        c = -16.15 + side * 2.65
        m.box(c, y - .65, 0, 2.0, .9, BASE, GRANITE)
        for t in (-.5, .5):
            m.column(c + t, y - .62, BASE, .31, 4.5, STONE, 10 if m.detail else 5, .27)
            if m.detail:
                m.box(c + t, y - .62, 6.62, .8, .72, .25, TRIM)
                m.column(c + t, y - .62, BASE, .4, .16, TRIM, 10)
        t = s + side * 4.4
        w.arch(t, 2.75, 1.55, 3.55, SHADE, .1, 8 if m.detail else 4)
        w.panel(t, 2.75, 1.3, 2.65, SIGN, .16)      # empty poster case
        w.box(s + side * (half - .45), BASE, .6, .35, 4.6, TRIM, .12)
        if m.detail:
            w.panel(s + side * 2.65, 1.1, 1.75, .75, SIGN, 1.13)
            m.beam((-16.15 + side * 1.75, y - 1.05, 1.65), (-16.15 + side * 1.75, y - 2.1, .95), .035, DARK, 4)
            m.beam((-16.15 + side * 1.75, y - 2.1, 0), (-16.15 + side * 1.75, y - 2.1, .95), .035, DARK, 4)
    m.box(-16.15, y - .55, 6.85, 7.5, 1.1, .95, STONE)
    m.box(-16.15, y - .6, BELT - .1, 7.9, 1.45, .4, TRIM)
    # Balcony rail over the entrance.
    m.box(-16.15, y - .5, BELT + .3, 6.7, .5, .2, STONE)
    m.box(-16.15, y - .5, 9.2, 6.7, .5, .2, TRIM)
    for side in (-1, 1):
        m.box(-16.15 + side * 2.85, y - .5, BELT + .5, 1.0, .46, .8, STONE, top=False, bottom=False)
    if m.detail:
        for i in range(13):
            m.column(-16.15 - 2.1 + i * .35, y - .5, BELT + .5, .085, .8, TRIM, 5, cap=False)
    else:
        m.box(-16.15, y - .5, BELT + .5, 4.7, .12, .8, SHADE, top=False, bottom=False)


def single_bay(m, w, s, f, i, blind=False):
    arched(m, w, s, 2.5, 2.0, 4.35, lit(f, i, 0))
    opening(m, w, s, 8.95, 1.95, 3.65, lit(f, i, 1), rows=(.62,))
    opening(m, w, s, 14.15, 1.95, 1.65, lit(f, i, 2), cap=False)
    if m.detail:
        w.panel(s, 8.5, 2.5, .28, TRIM, .05)


def parkway(m):
    shell(m, FRONT, CORNICE)
    base = offset(FRONT, .14)
    m.sides(base, 0, base, BASE, GRANITE)
    m.cap(base, BASE, TRIM, [FRONT[::-1]])
    for z, h, out in ((BELT, .5, .3), (STRING, .28, .08)):
        band(m, FRONT, z, h, out)
    if m.detail:
        band(m, FRONT, CORNICE - .4, .4, .12)
    eaves = offset(FRONT, .55)
    m.prism(eaves, CORNICE, DECK, STONE, cap=ROOF, bottom=True)
    if m.detail:
        for w in m.walls(offset(FRONT, .42))[:9]:
            n = int(w.length / .62)
            for i in range(n):
                w.panel((i + .5) * w.length / n, CORNICE - .16, .28, .16, SHADE, -.02)
    outer, inner = offset(FRONT, .2), offset(FRONT, -.2)
    m.sides(outer, DECK, outer, RAIL, BRICK)
    m.sides(inner[::-1], DECK, inner[::-1], RAIL, DEEP)
    coping = offset(FRONT, .3)
    m.sides(coping, RAIL - .16, coping, RAIL, STONE)
    m.cap(coping, RAIL, STONE, [inner[::-1]])

    # The broad membrane roof rises just above the parapet.
    roof = [(-25.4, -38.9), (-18.8, -38.9), (-18.8, -41.2), (-12.9, -41.2), (-12.9, -38.9),
            (18.7, -38.9), (18.7, -41.2), (25.4, -41.2), (25.4, -22.6), (-25.4, -22.6)]
    m.sides(roof, DECK, roof, 19.45, ROOF)
    m.cap(roof, 19.45, ROOF)
    # The flat crown keeps a shallow fall to every side.
    m.prism(rectangle(0, -31.2, 46, 13), 19.45, 20.1, ROOF, roof=rectangle(0, -31.2, 34, 2.5))

    walls = m.walls(FRONT)
    end, _, pav, _, centre, _, west, _, _, side_w, _, _, _, _, _, side_e, _, corner = walls
    south_bay = walls[13]
    single_bay(m, end, end.length / 2, 0, 0)
    portal(m, pav)
    triple(m, pav, pav.length / 2, 9.55, 3.35, lit(1, 1), True)
    triple(m, pav, pav.length / 2, 14.15, 1.65, lit(1, 2))
    for i, t in enumerate((.135, .378, .622, .865)):
        single_bay(m, centre, centre.length * t, 2, i)
        if i < 3:
            # Small framed windows stand between the tall arches.
            c = centre.length * (t + .1217)
            centre.panel(c, 2.3, 1.25, 2.1, STONE, .06)
            pane(m, centre, c, 2.65, .7, 1.25, False, cols=1, rows=(), out=.1)
            if m.detail:
                m.tri(centre.pt(c - .8, 4.4, .2), centre.pt(c + .8, 4.4, .2), centre.pt(c, 4.85, .2), TRIM)
                centre.box(c, 4.25, 1.6, .4, .16, TRIM, .1)
    for t, width, h in ((-1.62, .95, 4.0), (0, 1.55, 4.35), (1.62, .95, 4.0)):
        arched(m, west, west.length / 2 + t, 2.5, width, h, lit(3, 0), key=t == 0)
    triple(m, west, west.length / 2, 8.95, 3.65, lit(3, 1), True)
    triple(m, west, west.length / 2, 14.15, 1.65, lit(3, 2))

    # 19th Street return: a corner bay, a shallow pavilion and a plain bay.
    for w, i in ((corner, 0), (south_bay, 1)):
        single_bay(m, w, w.length / 2, 4, i)
    for f, w in ((5, side_e), (6, side_w)):
        c = w.length / 2
        for t in (-1.35, 1.35):
            arched(m, w, c + t, 2.5, 1.85, 4.35, lit(f, 0))
        opening(m, w, c, 8.95, 2.7, 3.65, lit(f, 1), cols=2, rows=(.62,))
        opening(m, w, c, 14.15, 2.7, 1.65, lit(f, 2), cap=False)
    for w in (walls[7], walls[11]):
        opening(m, w, w.length / 2, 8.95, 1.95, 3.65, lit(7, w.length))
        opening(m, w, w.length / 2, 14.15, 1.95, 1.65, False, cap=False)

    for w in (end, pav, west, side_e, side_w, corner, south_bay):
        marks = ((0, 1), (w.length, -1))
        if w is end:
            marks = marks[:1]
        if w is corner:
            marks = marks[1:]
        if w is south_bay:
            marks = marks[:1]
        for at, d in marks:
            low = BELT + .5 if w is pav else BASE
            quoins(m, w, at, low, BELT if w is not pav else STRING, d)
            if w is not pav:
                quoins(m, w, at, BELT + .5, STRING, d)
            quoins(m, w, at, STRING + .28, CORNICE - (.4 if m.detail else 0), d)
    rails = [(end, (.5,), 2.0), (pav, (.5,), 5.4), (centre, (.135, .378, .622, .865), 2.2),
             (west, (.5,), 5.4), (side_e, (.5,), 4.0), (corner, (.5,), 1.5), (side_w, (.5,), 4.0)]
    for w, spots, width in rails:
        for t in spots:
            balustrade(m, w, w.length * t, width, DECK + .06)
    # Facade floodlights reach out from the parapet.
    if m.detail:
        for x, y in ((-26.5, -41), (-20.5, -43), (-11.8, -43), (-6.9, -41), (-.6, -41), (5.8, -41),
                     (12.2, -41), (16.8, -43), (26, -43)):
            m.beam((x, y + .1, RAIL), (x, y - 1.3, RAIL + .55), .05, DARK, 4)
            m.ellipsoid(x, y - 1.45, RAIL + .55, .22, .4, .17, STEEL, 6, 4)
    for x, y in ((-24.6, -42.2), (2.5, -42.2), (21.4, -44)):
        m.light(x, y, 5.2, 6.5, "ffd7a4")


# ------------------------------------------------------------ 19th Street range
def galleries(m):
    """Seven tall arched bays between the Parkway and corner buildings."""
    x, y0, y1 = -27.35, -4.0, 27.3
    # Low infill beside the Parkway block, with a high plain screen wall.
    m.box(-24, -12, 0, 6.9, 16, 16.7, BRICK, top=ROOF, bottom=False)
    m.box(-27.25, -12, 16.7, .4, 16, 2.0, BRICK, top=STONE, bottom=False)
    link = m.wall((-27.45, y0), (-27.45, -20))
    link.panel(8, 0, 16, 1.7, GRANITE, .06)
    for z, h, out in ((4.55, .35, .12), (15.15, .3, .1), (17.75, .95, .3)):
        m.box(-27.45 - out / 2, -12, z, out, 16, h, STONE)
    m.box(-13.4, -12, 0, 14.2, 16, MID, BRICK, top=ROOF, bottom=False)
    # Main ranges, dark and pale roofs at their surveyed levels.
    m.prism([(x, y0), (11.4, y0), (11.4, 13.7), (-11.7, 13.7), (-11.7, y1), (x, y1)], 0, MID, BRICK, cap=ROOF)
    m.prism([(-11.7, 13.7), (18.9, 13.7), (18.9, 28.7), (-11.7, 28.7)], 0, 19.35, BRICK, cap=PALE)
    m.box(-13.5, 22.2, MID, 3.4, 5, .85, STEEL, bottom=False)

    w = m.wall((x, y1), (x, y0))
    bay = w.length / 7
    w.panel(w.length / 2, 0, w.length, 4.4, GRANITE, .09)
    m.box(x - .18, (y0 + y1) / 2, 4.4, .55, w.length, .4, STONE)
    m.box(x - .12, (y0 + y1) / 2, 15.0, .42, w.length, .32, STONE)
    m.box(x - .05, (y0 + y1) / 2, 18.55, .5, w.length, .55, STONE)
    m.box(x - .15, (y0 + y1) / 2, 19.1, .9, w.length, .85, STONE)
    for i in range(7):
        s = (i + .5) * bay
        # Brick piers stand forward of the broad glazed recesses.
        w.arch(s, 4.8, 3.55, 9.8, STONE if m.detail else TRIM, .04, 8 if m.detail else 5)
        w.arch(s, 4.8, 3.05, 9.5, DEEP, .06, 8 if m.detail else 5)
        for f, (z, h) in enumerate(((5.15, 3.0), (8.75, 2.45))):
            pane(m, w, s, z, 2.95, h, lit(8, i, f), cols=4, rows=(.66,), out=.09)
        pane(m, w, s, 11.8, 2.95, 2.4, lit(8, i, 2), cols=4, rows=(.35,), arch=1, out=.09)
        for t in (-.82, .82):
            opening(m, w, s + t, 16.15, 1.05, 1.35, lit(9, i, t > 0), cap=False, cols=1, rows=())
        if i != 1:
            pane(m, w, s, 1.25, 3.0, 2.5, lit(10, i), cols=3, rows=(), out=.13)
        if m.detail:
            w.box(s, 14.2, .42, .4, .85, TRIM, .1)
    for i in range(8):
        s = min(max(i * bay, .38), w.length - .38)
        w.box(s, 4.8, .76, .34, 8.0, BRICK, .1)
        if m.detail:
            w.box(s, 12.8, .92, .42, .28, STONE, .12)
            w.box(s, 4.8, .92, .42, .3, STONE, .12)
    if m.detail:
        for j in range(1, 7):
            w.panel(w.length / 2, j * .62, w.length, .05, SHADE, .1)

    # Side entrance under a segmental pediment.
    s = 1.5 * bay
    w.box(s, 0, 4.9, .5, 6.5, STONE, .3)
    w.panel(s, .1, 2.9, 6.0, SIGN, .58)
    w.panel(s, .15, 2.5, 2.7, LAMP, .62)
    if m.detail:
        for t in (-.62, 0, .62):
            w.panel(s + t, .15, .09, 2.7, DARK, .65)
        w.panel(s, 3.0, 2.9, .12, STEEL, .65)
    for side in (-1, 1):
        w.box(s + side * 1.95, 0, 1.25, .8, 1.3, GRANITE, .7)
        for t in (-.28, .28):
            px, py = w.xy(s + side * 1.95 + t, .75)
            m.column(px, py, 1.3, .22, 5.0, STONE, 8 if m.detail else 5, .19)
    w.box(s, 6.3, 5.3, 1.3, .55, TRIM, .5)
    n = 8 if m.detail else 4
    arc = [(s - 2.75 * cos(pi * i / n), 6.85 + 1.25 * sin(pi * i / n)) for i in range(n + 1)]
    for (a, za), (b, zb) in zip(arc, arc[1:]):
        m.tri(w.pt(s, 6.85, 1.05), w.pt(b, zb, 1.05), w.pt(a, za, 1.05), STONE)
        m.quad(w.pt(a, za, 1.15), w.pt(b, zb, 1.15), w.pt(b, zb, 0), w.pt(a, za, 0), TRIM)
    m.light(*w.xy(s, 1.6), 3.2, 5.5, "ffcf94")
    m.light(*w.xy(w.length * .7, 1.0), 4.3, 6, "ffd7a4")

    # Sawtooth skylights, stair head and ducts.
    for a, b in ((-20.9, -15.3), (-9.8, -4.1), (.8, 6.5)):
        p = [(a, 3.2), (b, 3.2), (b, 8.1), (a, 8.1)]
        z0, z1 = 20.05, 22.1
        m.quad((a, 3.2, z1), (b, 3.2, z1), (b, 8.1, z0), (a, 8.1, z0), PALE)
        m.quad((a, 3.2, MID), (b, 3.2, MID), (b, 3.2, z1), (a, 3.2, z1), FRAME)
        m.quad((b, 3.2, MID), (b, 8.1, MID), (b, 8.1, z0), (b, 3.2, z1), STEEL)
        m.quad((a, 8.1, MID), (a, 3.2, MID), (a, 3.2, z1), (a, 8.1, z0), STEEL)
        m.quad((b, 8.1, MID), (a, 8.1, MID), (a, 8.1, z0), (b, 8.1, z0), STEEL)
        if m.detail:
            for i in range(1, 8):
                t = a + (b - a) * i / 8
                m.box(t, 3.12, MID + .2, .08, .16, 1.75, STEEL, bottom=False)
    m.box(9.35, 10.2, MID, 3.9, 6.4, 4.9, DEEP, top=ROOF, bottom=False)
    m.box(8.6, 1.3, MID, 1.6, 8.0, 1.35, STEEL, bottom=False)
    if m.detail:
        for x1, y2 in ((-18.6, -15.5), (-17.5, -12.5), (-24, -17), (-5, 20), (4, 24), (-24, 19)):
            m.box(x1, y2, MID if y2 < 14 or x1 < -12 else 19.35, 1.3, 1.0, .9, STEEL, bottom=False)
    # Lightwell: a low roof between the ranges, with sills in brown stone.
    m.box(5.55, -12, 0, 23.7, 16, 8.6, BRICK, top=COURT, bottom=False)
    if m.detail:
        for x1, y2 in ((-1, -14), (4.5, -11), (12, -9)):
            m.box(x1, y2, 8.6, 1.6, 1.4, .45, PALE, bottom=False)
    for f, w, n in ((11, m.wall((15.5, -20), (-6.2, -20)), 5),
                    (12, m.wall((-6.3, -4), (11.3, -4)), 4)):
        for i in range(n):
            t = (i + .5) * w.length / n
            for j, z in enumerate((9.6, 13.9)):
                w.panel(t, z - .2, 2.0, .2, SILL, .06)
                pane(m, w, t, z, 1.75, 2.5, lit(f, i, j))


# --------------------------------------------------------------- Corner building
def corner_house(m):
    """The hip-roofed building at 19th and Cherry Streets."""
    ring = [(-27.8, 27.3), (.7, 27.3), (.7, 46.0), (-27.8, 46.0)]
    shell(m, ring, 20.2)
    base = offset(ring, .12)
    m.sides(base, 0, base, 2.0, GRANITE)
    m.cap(base, 2.0, TRIM, [ring[::-1]])
    for z, h, out in ((7.6, .42, .28), (14.3, .3, .1)):
        band(m, ring, z, h, out)
    eaves = offset(ring, .6)
    m.prism(eaves, 20.2, EAVE, STONE, cap=False, bottom=True)
    x0, y0 = eaves[0]
    x1, y1 = eaves[2]
    a, b = (-19.3, 36.8), (-8.0, 36.8)
    c = [(x, y, EAVE) for x, y in eaves]
    p, q = (*a, 25.35), (*b, 25.35)
    m.quad(c[0], c[1], q, p, GREEN)
    m.tri(c[1], c[2], q, GREEN)
    m.quad(c[2], c[3], p, q, GREEN)
    m.tri(c[3], c[0], p, GREEN)
    if m.detail:
        for s, e in ((c[0], p), (c[3], p), (c[1], q), (c[2], q), (p, q)):
            m.beam(s, e, .1, metal("748073"), 4)
    walls = m.walls(ring)
    for f, w, n in ((13, walls[3], 3), (14, walls[2], 5)):
        for i in range(n):
            s = 1.7 + (w.length - 3.4) * (i + .5) / n
            arched(m, w, s, 2.35, 2.7, 4.6, lit(f, i, 0))
            opening(m, w, s, 8.9, 2.9, 4.4, lit(f, i, 1), cols=2, rows=(.68,))
            for t in (-.85, .85):
                opening(m, w, s + t, 15.6, 1.1, 2.3, lit(f, i, 2), cap=False, cols=1)
        for at, d in ((0, 1), (w.length, -1)):
            for z0, z1 in ((2.0, 7.6), (8.02, 14.3), (14.6, 20.2)):
                quoins(m, w, at, z0, z1, d)
    # Service block behind.
    m.box(4.75, 32.35, 0, 7.0, 9.2, 21.65, BRICK, top=PALE, bottom=False)
    if m.detail:
        w = m.wall((8.25, 36.95), (1.25, 36.95))
        for z in (5, 9, 13, 17):
            pane(m, w, 3.5, z, 1.4, 1.8, False)


# --------------------------------------------------------------------- West wing
def west_wing(m):
    """Collections and laboratory wing, with its large rooftop plant."""
    ring = [(17.4, -19.0), (25.7, -19.0), (25.7, -16.0), (32.7, -16.0), (32.7, 29.2),
            (19.0, 29.2), (19.0, 13.7), (11.5, 13.7), (11.5, -4.0), (17.4, -4.0)]
    shell(m, ring, TALL)
    m.cap(ring, TALL - .3, PALE)
    inner = offset(ring, -.3)
    m.sides(inner[::-1], TALL - .3, inner[::-1], TALL, DEEP)
    m.cap(ring, TALL, STONE, [inner[::-1]])
    m.box(29.2, -17.6, 0, 6.8, 3.2, 22.05, BRICK, top=ROOF, bottom=False)
    top = TALL - .3
    m.box(29.2, -12.5, top, 6.9, 7.0, 32.15 - top, BRICK, top=ROOF, bottom=False)
    m.box(23.4, 18.2, top, 6.8, 3.5, 31.85 - top, STEEL, top=PALE, bottom=False)
    m.box(23.2, 21.2, top, 4.4, 2.3, 1.6, metal("7e9384"), bottom=False)
    # Cooling plant on a raised frame.
    m.box(18.6, 4.8, top + .9, 6.6, 6.4, 30.65 - top - .9, STEEL)
    for dx in (-1.6, 1.6):
        m.column(18.6 + dx, 5.4, 30.65, 1.35, .14, DARK, 14 if m.detail else 8)
    if m.detail:
        for dx in (-3, 3):
            for dy in (-3, 3):
                m.box(18.6 + dx, 4.8 + dy, top, .2, .2, .9, DARK, top=False, bottom=False)
        for j in range(4):
            m.wall((15.3, 1.6), (21.9, 1.6)).panel(3.3, 28.4 + j * .5, 6.2, .1, DARK, .03)
        for x, y, w, d, h in ((26, -6, 1.5, 1.5, 1.6), (28.2, -1.5, 1.8, 1.2, 1.2), (21, -11, 1.6, 1.6, 1.2),
                              (14, 9.5, 1.6, 2.2, 1.8), (30.2, 19, 1, 11, .9), (26.8, 25, .7, 5, .8)):
            m.box(x, y, top, w, d, h, STEEL, bottom=False)
    m.column(31, -9.4, 32.15, .28, 1.3, STEEL, 8 if m.detail else 4)
    n = m.wall((25.7, -16.02), (32.7, -16.02))
    for t in (2.3, 4.7):
        pane(m, n, t, 28.6, 1.2, 1.9, lit(15, t))
    s = m.wall((32.7, 29.2), (19.0, 29.2))
    for i in range(4):
        for j in range(6):
            t = (i + .5) * s.length / 4
            on = lit(16, i, j)
            if m.detail or on or j % 2:
                pane(m, s, t, 3 + j * 4.0, 1.9, 1.7, on, rows=())
    y = m.wall((18.9, 28.7), (8.25, 28.7))
    for i in range(2):
        for j in range(4):
            pane(m, y, 1.9 + i * 3.5, 3 + j * 4.1, 1.8, 1.9, lit(17, i, j), rows=())
    f = m.wall((17.4, -19.02), (25.7, -19.02))
    for t in (2.8, 5.6):
        pane(m, f, t, 22.6, 1.3, 2.0, lit(18, t))


def build(m):
    parkway(m)
    galleries(m)
    corner_house(m)
    west_wing(m)
