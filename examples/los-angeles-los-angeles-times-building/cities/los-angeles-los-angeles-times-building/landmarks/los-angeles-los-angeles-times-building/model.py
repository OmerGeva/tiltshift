"""Los Angeles Times Building, 1935, at First and Spring Streets.

The origin is under the middle of the hipped tower. First Street and the main
entrance lie on the negative Y side, Spring Street on the negative X side.
Walls, setbacks and heights follow the 2023 federal point cloud.
"""
from math import cos, pi, sin, tau

from art import ashlar, clay, glass, leaf, lit, metal, rectangle, warm

PLACE = dict(
    name="Los Angeles Times Building",
    at=[-118.24508716, 34.0528223],
    angle=142.15,
    group="attraction",
    view=[-2, -3, 19, 18.8, 60, -106],
    detail=56,
    replace=[[-24.9, -26.6, 24.9, 27.0]],
    lot=dict(ground=[-26, -29.8, 26, 27.6], surface="plaza"),
)

STONE = ashlar("d8cdb9")
PALE = ashlar("e4dbc9")
SHADE = ashlar("b9ad99")
FLUTE = "b5a994"
GRANITE = ashlar("9b8279")
RED = "7c4a42"
BLACK = "37332f"
BRONZE = metal("574a3b")
RIDGE = "73644c"
PANE = glass("2f3a40")
LAMP = warm("3d4446")
TILE = clay("b9674a")
TILE_EDGE = "9c523b"
DECK = "aaa69c"
WHITE = "e6e3da"
DARK = "2a2b2b"
LATER = metal("4a4540")            # the 1973 office floors over the west wing
LATER_GLASS = glass("3a474f")
STEEL = metal("a9adab")

SIDE, FRONT, BACK = 24.8, -25.8, 25.9      # wing walls
CORE = 11.2                                # half width of the stepped centre
SHAFT, SHAFT_Y = 7.6, 24.75                # tower walls
BASE, WING, ROOF = 5.5, 20.95, 19.55
SHOULDER, PYLON = 29.0, 30.0
EAVE, RIM = 40.55, 43.2
FRAMES = [-19.18 + 5.48 * i for i in range(8)]
FLOORS = [6.8, 11.0, 15.2]
SASH = 2.4


def occupied(face, bay, floor):
    return (face * 7 + bay * 5 + floor * 11 + bay * floor * 3) % 13 < 3


def quiet(m, x, y, z, w, d, h, tint, top=None):
    """A mass whose underside is never seen."""
    m.box(x, y, z, w, d, h, tint, top=top, bottom=False)


def ribs(w, s, z, width, h, out):
    """Shallow vertical flutes cut in a limestone pier."""
    if w.model.detail:
        n = max(2, round(width / .55))
        for i in range(n):
            w.panel(s + width * ((i + .5) / n - .5) * .82, z, .1, h, FLUTE, out)


def bay(m, w, s, width, face, i):
    """Three floors of paired bronze sash between two piers."""
    w.panel(s, BASE + .5, width, 13.6, BRONZE, .03)
    for f, z in enumerate(FLOORS):
        on = occupied(face, i, f)
        for k in (-1, 1):
            t = LAMP if on and (k > 0 or (i + f) % 2) else PANE
            if m.detail or t is LAMP:
                w.panel(s + k * width * .235, z, width * .37, SASH, t, .09)
        if not m.detail and not on:
            w.panel(s, z, width * .84, SASH, PANE, .06)
    if m.detail:
        w.box(s, BASE + .5, .16, .3, 13.6, RIDGE)
        for z in FLOORS:
            for k in (-1, 1):
                w.panel(s + k * width * .235, z + SASH * .5, width * .37, .07, RIDGE, .12)
            for j in range(6):
                w.panel(s + width * (j - 2.5) * .15, z + SASH + .25, .07, 1.2, RIDGE, .07)
        for j in range(4):                   # soft scallops at the head
            w.arch(s + width * (j - 1.5) * .24, 18.1, width * .2, 1.35, RIDGE, .1, 4)


def shopfront(m, w, s, width, face, i):
    w.panel(s, .75, width, 3.9, BRONZE, .30)
    on = (face * 3 + i * 5) % 7 < 2
    for k in (-1, 0, 1):
        if m.detail or on and k == 0:
            w.panel(s + k * width * .31, .95, width * .27, 2.5, LAMP if on and k <= 0 else PANE, .35)
    if m.detail:
        for k in (-1, 0, 1):
            w.panel(s + k * width * .31, 3.65, width * .27, .75, PANE, .35)
        w.box(s, 4.65, width + .3, .75, .2, PALE)
    elif not on:
        w.panel(s, .95, width * .9, 3.4, PANE, .33)


def wing_wall(m, w, bays, width, face, pier=2.3):
    """Granite street floor, then tall piers with bronze bays between them."""
    w.box(w.length / 2, -.6, w.length, .56, BASE + .55, GRANITE, top=PALE)
    w.box(w.length / 2, -.6, w.length + .1, .68, 1.2, BLACK)
    w.box(w.length / 2, BASE - .05, w.length + .16, .74, .32, PALE)
    w.box(w.length / 2, WING - .55, w.length + .04, .36, .3, PALE)
    for i, s in enumerate(bays):
        bay(m, w, s, width, face, i)
        shopfront(m, w, s, width, face, i)
    marks = [(a + b) / 2 for a, b in zip(bays, bays[1:])]
    for s in marks:
        w.box(s, BASE + .27, pier, .9, 14.75, STONE, top=PALE)
        ribs(w, s, BASE + .6, pier, 14.1, .47)
    first, last = bays[0] - width / 2, w.length - bays[-1] - width / 2
    for s, span in ((first / 2, first), (w.length - last / 2, last)):
        w.box(s, BASE + .27, span, .9, 14.75, STONE, top=PALE)
        ribs(w, s, BASE + .6, span, 14.1, .47)
    if m.detail:
        for i in range(int(w.length / .8)):
            w.panel((i + .5) * .8, BASE + .02, .34, .16, SHADE, .39)


def wings(m):
    middle, depth = (SIDE + CORE) / 2, BACK - FRONT
    for side in (-1, 1):
        x = side * middle
        quiet(m, x, (FRONT + BACK) / 2, -.6, SIDE - CORE, depth, ROOF + .6, STONE, DECK)
        # Parapet on the outer edges.
        quiet(m, side * (SIDE - .4), 0, ROOF, .8, depth - .1, WING - ROOF, STONE, PALE)
        quiet(m, x - side * .4, FRONT + .4, ROOF, SIDE - CORE - .8, .8, WING - ROOF, STONE, PALE)
        quiet(m, x - side * .4, BACK - .4, ROOF, SIDE - CORE - .8, .8, WING - ROOF, STONE, PALE)
    wing_wall(m, m.wall((-SIDE, FRONT), (-CORE, FRONT)), [4.1, 9.5], 2.9, 0)
    wing_wall(m, m.wall((CORE, FRONT), (SIDE, FRONT)), [4.1, 9.5], 2.9, 1)
    spring = m.wall((-SIDE, BACK), (-SIDE, FRONT))
    marks = [BACK - y for y in [FRAMES[0] - 2.8] + [(a + b) / 2 for a, b in zip(FRAMES, FRAMES[1:])]
             + [FRAMES[-1] + 2.8]]
    wing_wall(m, spring, sorted(marks), 2.95, 2, 2.45)


def additions(m):
    """The 1946 and 1965 rooms on the Spring Street roof, west floors of 1973."""
    quiet(m, -16.0, .05, ROOF, 9.8, 40.8, 23.7 - ROOF, WHITE, DECK)
    quiet(m, -14.9, 22.0, ROOF, 5.4, 3.0, 24.5 - ROOF, WHITE, DECK)
    w = m.wall((-20.9, 20.45), (-20.9, -20.35))
    for i in range(6):
        w.panel(4.2 + i * 6.45, 21.3, 4.7, 1.45, LAMP if i == 4 else PANE, .06)
        if m.detail:
            w.box(4.2 + i * 6.45, 21.12, 5, .3, .16, SHADE)
            for k in (-1, 1):
                w.panel(4.2 + i * 6.45 + k * .8, 21.3, .09, 1.45, WHITE, .09)
    # Penthouse
    x0, x1, y0, y1 = -18.4, -11.2, -19.95, 3.6
    x, y, a, b = (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0
    quiet(m, x, y, 23.7, a - .5, b - .5, 5.1, glass("28343c"), False)
    quiet(m, x, y, 23.7, a, b, .55, WHITE)
    m.box(x, y, 28.75, a + .35, b + .35, .67, WHITE, top=DECK)
    for k in range(6):
        quiet(m, x0 + .16, y0 + .16 + (b - .32) * k / 5, 24.2, .32, .32, 4.6, WHITE, False)
    quiet(m, x1 - .16, y0 + .16, 24.2, .32, .32, 4.6, WHITE, False)
    w = m.wall((x0 + .25, y1), (x0 + .25, y0))
    for k in range(5):
        s = b * (k + .5) / 5
        if k == 3:
            w.panel(s, 24.35, 1.35, 4.2, LAMP, .05)
        if m.detail:
            for j in range(1, 6):
                w.panel(s + (j - 3) * .72, 24.25, .06, 4.5, STEEL, .09)
    w = m.wall((x0, y0 + .25), (x1, y0 + .25))
    if m.detail:
        for j in range(1, 7):
            w.panel(a * j / 7, 24.25, .06, 4.5, STEEL, .09)
        # Open stair from the wing roof to the penthouse
        for j in range(12):
            m.box(-18.6 + j * .45, -21.35, 20.0 + j * .34, .42, 1.3, .12, STEEL)
        for y in (-22.0, -20.75):
            m.beam((-18.8, y, 20.9), (-13.4, y, 25.0), .05, DARK, 4)
        m.box(-12.4, -21.35, 23.8, 2.1, 1.3, .16, STEEL)
    # Bronze and glass floors standing over the west wing
    for y, z, h in ((-25.15, WING, 3.55), (-20.9, 24.5, 4.92)):
        quiet(m, (CORE + SIDE) / 2, (y + 26.2) / 2, z - 1.4, SIDE - CORE, 26.2 - y, h + 1.4, LATER, DECK)
        w = m.wall((CORE, y), (SIDE, y))
        w.panel(w.length / 2, z + .75, w.length, h - 1.35, LATER_GLASS, .06)
        for i, on in enumerate((0, 1, 0, 0, 0, 1, 0, 0) if z > 22 else (0, 0, 0, 1, 0, 0, 0, 0)):
            if on:
                w.panel(1.7 * (i + .5), z + .85, 1.45, h - 1.55, LAMP, .09)
            if m.detail and i:
                w.panel(1.7 * i, z + .75, .09, h - 1.35, LATER, .12)
    for i, x in enumerate((12.6, 15.7, 19.8)):
        quiet(m, x, -22.8, 24.5, 1.9, .8, .55, LATER)
        if m.detail:
            for k in (-.5, .45):
                m.dome(x + k, -22.8, 25.0, .52, .5 + .12 * ((i + (k > 0)) % 3), leaf("61783f"), 7, 3)


def centre(m):
    """Stepped limestone middle, with side buttresses at each steel frame."""
    # Low shoulders either side of the shaft and across the front and back.
    for side in (-1, 1):
        quiet(m, side * (SHAFT + CORE) / 2, 0, ROOF - .2, CORE - SHAFT, 2 * SHAFT_Y, SHOULDER - ROOF + .2,
              STONE, DECK)
        quiet(m, side * (CORE - .2), 0, SHOULDER, .4, 41, .75, PALE)
        for y in FRAMES:
            quiet(m, side * 8.95, y, SHOULDER, 2.7, 2.15, 2.5, STONE, PALE)
            m.prism(rectangle(side * 10.9, y, 1.3, 2.15), SHOULDER, 31.5, STONE, cap=PALE,
                    roof=rectangle(side * 10.4, y, .3, 2.15))
        # Corner pylons
        for y0, y1 in ((-26.6, -20.8), (21.6, 26.9)):
            y, d = (y0 + y1) / 2, y1 - y0
            quiet(m, side * 8.75, y, -.6, 4.9, d, PYLON + .6, STONE, PALE)
            if m.detail:
                m.box(side * 8.75, y, PYLON - .35, 5.06, d + .16, .35, PALE)
    # South wall and its parapet above the press building
    quiet(m, 0, 26.0, -.6, 12.8, 1.6, 28.9, STONE, PALE)
    # First Street front
    y = -26.5
    quiet(m, 0, (y - 24.7) / 2, -.6, 12.8, -24.7 - y, 25.1, STONE, PALE)
    w = m.wall((-CORE, y), (CORE, y))
    for i, x in enumerate((-3.3, 0, 3.3)):
        s = CORE + x
        w.panel(s, 5.9, 1.62, 17.6, SHADE, .04)
        for f, z in enumerate(FLOORS + [19.9]):
            w.panel(s, z, 1.42, SASH, LAMP if (i, f) in ((0, 1), (2, 3), (1, 2)) else PANE, .09)
            if m.detail:
                w.panel(s, z, .07, SASH, BRONZE, .12)
                w.panel(s, z + SASH * .5, 1.42, .07, BRONZE, .12)
                if f < 3:
                    for k in (-.45, -.15, .15, .45):
                        w.panel(s + k, z + SASH + .3, .1, 1.2, PALE, .08)
        # Plain gabled hoods stand in for the carved figures.
        w.box(s, 22.6, 1.75, .7, 2.9, PALE, .05)
        a, b, c = w.pt(s - 1.05, 25.4, .5), w.pt(s + 1.05, 25.4, .5), w.pt(s, 26.25, .5)
        d, e, f = w.pt(s - 1.05, 25.4, -.6), w.pt(s + 1.05, 25.4, -.6), w.pt(s, 26.25, -.6)
        m.tri(a, b, c, PALE)
        m.tri(e, d, f, PALE)
        m.quad(b, e, f, c, STONE)
        m.quad(d, a, c, f, STONE)
        m.quad(d, e, b, a, STONE)
        if m.detail:
            w.panel(s, 22.95, .95, 2.2, SHADE, .43)
    for x in (-4.95, -1.65, 1.65, 4.95):
        s = CORE + x
        w.box(s, 0, 1.55, 1.5, 20.3, STONE, top=PALE)
        w.box(s, 20.3, 1.45, .8, 5.2, STONE, top=PALE)
        ribs(w, s, 5.8, 1.55, 12.9, .77)
        ribs(w, s, 20.6, 1.45, 4.4, .42)
        if m.detail:
            for k in (-.42, 0, .42):
                w.box(s + k, 19.2, .3, 1.62, .5, PALE)
    f = m.wall((-CORE, -26.6), (CORE, -26.6))
    for i, x in enumerate((-8.75, 8.75)):
        for k, z in enumerate(FLOORS + [19.9]):
            f.panel(CORE + x, z, 1.02, SASH, LAMP if (i + k * 2) % 5 == 3 else PANE, .05)
            if m.detail:
                f.panel(CORE + x, z + SASH * .5, 1.02, .07, BRONZE, .08)
                f.box(CORE + x, z - .16, 1.25, .2, .14, PALE)
        f.box(CORE + x, -.6, 5.0, .5, BASE + .6, GRANITE, top=PALE)
        f.box(CORE + x, -.6, 5.1, .62, 1.2, BLACK)
        f.panel(CORE + x, 1.2, 1.7, 3.1, BRONZE, .28)
        f.panel(CORE + x, 1.4, 1.35, 2.7, PANE, .32)
    entrance(m)


def entrance(m):
    y = -28.1
    for x in (-5.0, 5.0):
        quiet(m, x, (y - 26.1) / 2, -.6, 3.2, 2, BASE + .7, GRANITE, PALE)
        w = m.wall((x - 1.6, y), (x + 1.6, y))
        w.panel(1.6, 1.2, 1.6, 3.1, BRONZE, .04)
        w.panel(1.6, 1.4, 1.25, 2.7, PANE, .08)
        if m.detail:
            for k in range(5):
                w.panel(1.6 + (k - 2) * .24, 1.4, .05, 2.7, BRONZE, .11)
    # Red granite portal, with a blank lintel
    for x in (-2.75, 2.75):
        quiet(m, x, -27.25, -.6, 1.4, 2.3, 6.3, RED)
    m.box(0, -27.25, 4.45, 4.1, 2.3, 1.25, RED)
    w = m.wall((-2.05, -27.45), (2.05, -27.45))
    w.panel(2.05, .3, 4.1, 4.2, BRONZE, 0)
    for k in (-1, 0, 1):
        w.panel(2.05 + k * 1.25, .5, 1.0, 2.5, LAMP, .05)
        if m.detail:
            w.panel(2.05 + k * 1.25, 3.2, 1.0, 1.0, PANE, .05)
            for j in range(4):
                w.panel(2.05 + k * 1.25 + (j - 1.5) * .24, 3.2, .05, 1.0, RIDGE, .08)
    for i in range(2):
        quiet(m, 0, -28.0 - .2 * (2 - i), 0, 4.1, 1.1 + .4 * (1 - i), .14 * (i + 1), "a89d92")
    m.light(0, -29, 3.2, 5.5, "ffca8c")


def tower(m):
    quiet(m, 0, 0, SHOULDER - 5, 2 * SHAFT, 2 * SHAFT_Y, EAVE - SHOULDER + 5, STONE, False)
    # Slightly raised corner piers leave a tall central recess.
    for y, s in ((-SHAFT_Y, -1), (SHAFT_Y, 1)):
        for x in (-5.35, 5.35):
            quiet(m, x, y + s * .2, 24.4, 4.55, .4, 14.9, STONE, PALE)
    w = m.wall((-SHAFT, -SHAFT_Y), (SHAFT, -SHAFT_Y))
    c = SHAFT
    w.panel(c, 25.6, 1.75, 6.6, DARK, .04)
    if m.detail:
        for i in range(9):
            for k in (-1, 1):
                a, b = .8 * k, -.8 * k
                z = 25.65 + i * .72
                m.beam(w.pt(c + a, z, .1), w.pt(c + b, z + .72, .1), .075, PALE, 4)
    else:
        for k in (-.42, 0, .42):
            w.panel(c + k, 25.6, .16, 6.6, PALE, .08)
    for k in (-1.7, 1.7):
        w.box(c + k, 24.4, 1.45, 1.0, 8.3, PALE)
        w.box(c + k, 32.7, 1.0, .75, 1.3, PALE)
        ribs(w, c + k, 24.8, 1.45, 7.6, .52)
    dial(m, w, c, 36.6)
    # Fluted frieze and blank name panel on each long side
    for q in m.walls(rectangle(0, 0, 2 * SHAFT, 2 * SHAFT_Y)):
        q.box(q.length / 2, 39.35, q.length, .3, .3, PALE)
        q.box(q.length / 2, 40.2, q.length + .5, .8, .35, PALE)
        if q.length > 20:
            for z in (33.6, 37.8):
                q.panel(q.length / 2, z, 34.5, .16, FLUTE, .04)
            for s in (-17.25, 17.25):
                q.panel(q.length / 2 + s, 33.6, .16, 4.36, FLUTE, .04)
        if m.detail:
            n = round(q.length / 1.0)
            for i in range(n):
                q.panel(q.length * (i + .5) / n, 38.35, .13, .95, FLUTE, .04)


def dial(m, w, s, z):
    """Open clock on the stone: bars for the hours, and two hands."""
    ink = lit("7fa3b8")
    for i in range(12):
        a = tau * i / 12
        r0, r1 = (1.32, 1.86) if i % 3 == 0 else (1.5, 1.8)
        t = .085 if i % 3 == 0 else .055
        c, d = cos(a), sin(a)
        p = [(r0, t), (r0, -t), (r1, -t), (r1, t)]
        m.quad(*[w.pt(s + r * d - k * c, z + r * c + k * d, .12) for r, k in reversed(p)], ink)
    for a, r, t in ((tau * 10.15 / 12, .95, .1), (tau * 9 / 60, 1.45, .075)):
        m.beam(w.pt(s, z, .2), w.pt(s + r * sin(a), z + r * cos(a), .2), t, ink, 4)


def roof(m):
    ox, oy = SHAFT + .4, SHAFT_Y + .4
    ix, iy, floor = 3.4, 21.0, 35.0
    outer, inner = rectangle(0, 0, 2 * ox, 2 * oy), rectangle(0, 0, 2 * ix, 2 * iy)
    m.sides(outer, EAVE - .15, outer, EAVE + .05, TILE_EDGE)
    m.sides(outer, EAVE + .05, inner, RIM, TILE)
    m.quad(*[(*p, EAVE - .15) for p in outer[::-1]], PALE)
    # A rim of tile around the open equipment well
    t = .5
    well = rectangle(0, 0, 2 * (ix - t), 2 * (iy - t))
    m.cap(inner, RIM, TILE_EDGE, [well])
    m.sides(well[::-1], floor, well[::-1], RIM, SHADE)
    m.cap(well, floor, "6d6b66")
    for y in FRAMES[:5]:
        m.box(0, y, RIM - .9, 2 * (ix - t), .55, .85, TILE_EDGE)
    # Three paired cooling cells fill the south half.
    for y in (5.2, 11.3, 17.4):
        quiet(m, 0, y, floor, 5.6, 5.2, 7.2, STEEL)
        for x in (-1.75, 1.75):
            m.column(x, y, 42.2, 1.15, .45, STEEL, 12 if m.detail else 8, cap=DARK)
            if m.detail:
                for a in (0, pi / 2):
                    m.beam((x - cos(a), y - sin(a), 42.72), (x + cos(a), y + sin(a), 42.72), .06, STEEL, 4)
    for y in (-12, -4.5):
        quiet(m, 0, y, floor, 3.8, 3.2, 2.6, STEEL)
    if m.detail:                             # tile courses down the slope
        for i in range(-11, 12):
            for s in (-1, 1):
                y = i * 1.85
                m.beam((s * ix, y, RIM + .02), (s * ox, y, EAVE + .07), .05, TILE_EDGE, 3)
        for i in range(-2, 3):
            for s in (-1, 1):
                m.beam((i * 1.5, s * iy, RIM + .02), (i * 1.5, s * oy, EAVE + .07), .05, TILE_EDGE, 3)
    for a, b in zip(outer, inner):
        m.beam((*a, EAVE + .1), (*b, RIM + .05), .12, TILE_EDGE, 4)
    # Flagpole and flag
    y = -20.5
    m.beam((0, y, RIM - .1), (0, y, 51.3), .1, STEEL, 6, .06)
    if m.detail:
        m.dome(0, y, 51.2, .16, .16, metal("c9a24a"), 6, 2)
    for i in range(7):
        z = 48.7 + i * .27
        tint = "b3343a" if i % 2 == 0 else "eeeae0"
        a = 0 if i < 3 else 1.25
        for d in (-1, 1):
            p = [(a, y, z), (3.3, y, z), (3.3, y, z + .27), (a, y, z + .27)]
            m.quad(*[(u, v + d * -.02, h) for u, v, h in (p if d > 0 else p[::-1])], tint)
    for d in (-1, 1):
        p = [(0, y, 49.51), (1.25, y, 49.51), (1.25, y, 50.59), (0, y, 50.59)]
        m.quad(*[(u, v + d * -.02, h) for u, v, h in (p if d > 0 else p[::-1])], "33456e")


def build(m):
    wings(m)
    centre(m)
    additions(m)
    tower(m)
    roof(m)
