"""Hollywood Athletic Club, 1924, on Sunset Boulevard at Hudson Avenue.

The origin is under the tower's finial. Sunset is on the negative Y side and
Hudson on the negative X side. Massing follows the 2023 federal lidar.
"""
from math import cos, pi, sin

from art import ashlar, clay, glass, metal, warm

PLACE = dict(
    name="Hollywood Athletic Club",
    at=[-118.3319697, 34.0982212],
    angle=0,
    group="attraction",
    view=[-8, 5, 14, 18.95, 58, 28],
    detail=60,
    replace=[[[-38.4, -9.6], [8.1, -9.6], [8.1, 18.8], [22.3, 18.8], [22.3, 37.6], [-38.4, 37.6]]],
    lot=dict(ground=[[-39.2, -10.9], [9, -10.9], [9, 17.9], [22.6, 17.9], [22.6, 38.5], [-39.2, 38.5]],
             surface="plaza"),
)

STUCCO = "f0e6cf"
PLAIN = "e8dec8"                  # service blocks behind the street wings
TRIM = "d3c3a1"
BUFF = "c9b78f"                   # stone voussoirs
SHADOW = "8f836e"
STONE = ashlar("cdbb95")
JOINT = "a8987a"
TILE = clay("966350")
HIP = clay("a87862")
DECK = "a5a49e"
FLAT = "c3c1b9"
PALE = "dcdad2"
IRON = metal("24282a")
UNIT = metal("a9aeae")
FRAME = "3b4a4a"
PANE = glass("37464d")
LAMP = warm("37464d")             # the same glass by day, lit at night
DOOR = "33413f"

SHAFT = 7.6                       # half width of the tower
CROWN = 27.5                      # terrace around the loggia stage
BODY, TURN = 7.3, 4.7             # octagon: half width, start of the cut corner
EAVE = 33.4
STOREY = 3.05
# Offset, width: broad rooms with two narrow bathroom lights between them.
COLUMNS = [(-6.2, 1.15), (-3.7, 1.15), (-2.0, .62), (0, 1.15), (2.0, .62), (3.7, 1.15), (6.2, 1.15)]


def octagon(half, turn):
    h, t = half, turn
    return [(-t, -h), (t, -h), (h, -t), (h, t), (t, h), (-t, h), (-h, t), (-h, -t)]


def window(m, w, s, z, width, h, lit=False, sill=True, out=.05):
    """Casement: slim frame, crossbars up close and a stone sill."""
    if m.detail:
        w.panel(s, z - .07, width + .14, h + .14, FRAME, out - .025)
        w.panel(s, z + h, width + .14, .1, SHADOW, out + .03)
    w.panel(s, z, width, h, LAMP if lit else PANE, out)
    if m.detail:
        if width > .8:
            w.panel(s, z, .07, h, FRAME, out + .02)
        w.panel(s, z + h * .6, width, .05, FRAME, out + .025)
        if sill:
            w.box(s, z - .2, width + .3, .24, .13, TRIM)


def arched(m, w, s, z, width, h, lit=False, door=False, ring=.42):
    """Round-headed opening with a pale voussoir hood."""
    n = 8 if m.detail else 4
    spring = z + h - width / 2
    r, o = width / 2, width / 2 + ring
    for i in range(n):
        a, b = pi * i / n, pi * (i + 1) / n
        m.quad(w.pt(s + r * cos(a), spring + r * sin(a), .035), w.pt(s + o * cos(a), spring + o * sin(a), .035),
               w.pt(s + o * cos(b), spring + o * sin(b), .035), w.pt(s + r * cos(b), spring + r * sin(b), .035), BUFF)
    w.arch(s, z, width, h, LAMP if lit else PANE, .05, n)
    if door:
        w.panel(s, z, width, spring - z, DOOR, .075)
    if m.detail:
        for t in ([0] if door else [-width / 6, width / 6]):
            w.panel(s + t, z, .06, spring - z + r * .85, FRAME, .09)
        for q in (.34, .68, 1):
            w.panel(s, z + (spring - z) * q, width, .06, FRAME, .095)
        if not door:
            w.box(s, z - .16, width + .24, .26, .14, TRIM)


def balcony(m, w, s, z, width, depth=.8):
    """Wrought iron rail on a thin slab."""
    w.box(s, z - .14, width, depth, .14, IRON, depth / 2)
    if not m.detail:
        w.box(s, z + .85, width, .06, .06, IRON, depth)
        return
    for q in (.1, .92):
        w.box(s, z + q, width, .05, .05, IRON, depth - .03)
        for e in (-1, 1):
            w.box(s + e * width / 2, z + q, .05, depth, .05, IRON, depth / 2)
    n = round(width / .28)
    for i in range(n + 1):
        w.panel(s - width / 2 + width * i / n, z, .035, .95, IRON, depth)
    for e in (-width * .36, width * .36):
        m.beam(w.pt(s + e, z - .14, depth * .8), w.pt(s + e, z - .75, .05), .05, IRON, 4)


def balustrade(m, w, s, z, width, out, h=.9):
    w.box(s, z + h - .16, width, .26, .16, TRIM, out)
    if m.detail:
        w.box(s, z, width, .24, .12, TRIM, out)
        n = max(2, round(width / .34))
        for i in range(n):
            w.box(s - width / 2 + width * (i + .5) / n, z + .12, .13, .13, h - .28, STUCCO, out, top=False)
    else:
        w.box(s, z, width, .1, h - .16, TRIM, out, top=False)


def shaft(m):
    ring = [(-SHAFT, -SHAFT), (SHAFT, -SHAFT), (SHAFT, SHAFT), (-SHAFT, SHAFT)]
    m.prism(ring, 0, 26.95, STUCCO, cap=False)
    # Faces run south, east, north, west. Lower rows stop where a wing abuts.
    for j, w in enumerate(m.walls(ring)):
        s = w.length / 2
        for f in range(7):
            z = 24.7 - f * STOREY
            if z < (6.9, 3, 6.3, 12)[j]:
                continue
            for i, (u, width) in enumerate(COLUMNS):
                if j == 0 and f == 3 and i == 3:
                    window(m, w, s, z - .45, 1.25, 2.1, True, sill=False)
                    w.box(s, z + 1.75, 1.9, .4, .2, TRIM)
                    w.box(s, z - .75, 2.7, 1.0, .25, TRIM, .5)
                    balustrade(m, w, s, z - .5, 2.6, .85, .85)
                    for e in (-.95, .95) if m.detail else ():
                        w.box(s + e, z - 1.25, .3, .7, .5, TRIM, .35)
                    continue
                lit = (j * 13 + f * 29 + i * 17 + f * f * 7 + i * i * f * 5 + j * f * 3) % 23 < 4
                window(m, w, s + u, z, width, 1.6, lit)
    for z, half, h in ((26.95, SHAFT + .14, .2), (27.15, SHAFT + .38, .35)):
        m.box(0, 0, z, 2 * half, 2 * half, h, TRIM, top=PALE)


def loggia(m, w, side):
    """One broad face of the crown: an arched opening three bays wide."""
    s = w.length / 2
    n = 10 if m.detail else 6
    bay, half, spring, head, deep = 2.15, .95, 31.05, 30.85, 1.7

    def face(a, b, z, top, tint=STUCCO, out=0):
        m.quad(w.pt(s + a, z, out), w.pt(s + b, z, out), w.pt(s + b, top, out), w.pt(s + a, top, out), tint)

    face(-s, -bay, CROWN, EAVE)
    face(bay, s, CROWN, EAVE)
    face(-bay, -half, head, EAVE)
    face(half, bay, head, EAVE)
    arc = [(half * cos(pi * i / n), spring + half * sin(pi * i / n)) for i in range(n + 1)]
    for (a, za), (b, zb) in zip(arc, arc[1:]):
        m.quad(w.pt(s + b, zb), w.pt(s + a, za), w.pt(s + a, EAVE), w.pt(s + b, EAVE), STUCCO)
        m.quad(w.pt(s + a, za), w.pt(s + b, zb), w.pt(s + b, zb, -.45), w.pt(s + a, za, -.45), TRIM)
    # The shaded porch behind it.
    face(-bay, bay, CROWN, 32.1, "b9ab91", -deep)
    for e in (-bay, bay):
        p = [w.pt(s + e, CROWN), w.pt(s + e, CROWN, -deep), w.pt(s + e, 32.1, -deep), w.pt(s + e, 32.1)]
        m.quad(*(p if e < 0 else p[::-1]), TRIM)
    m.quad(w.pt(s - bay, 32.1, -deep), w.pt(s + bay, 32.1, -deep), w.pt(s + bay, 32.1, -.02), w.pt(s - bay, 32.1, -.02), TRIM)
    m.quad(w.pt(s - bay, CROWN + .03), w.pt(s + bay, CROWN + .03), w.pt(s + bay, CROWN + .03, -deep),
           w.pt(s - bay, CROWN + .03, -deep), DECK)
    w.arch(s, CROWN, 1.5, 3.2, LAMP if side != 2 else PANE, -deep + .04, n)
    for e in (-1.55, 1.55):
        w.panel(s + e, CROWN + .8, .7, 1.8, PANE, -deep + .04)
    if side != 2:
        m.light(*w.xy(s, -.8), 30.4, 3.6, "ffc98c")
    for e in (-1.12, 1.12, -2.02, 2.02):
        x, y = w.xy(s + e, -.22)
        m.column(x, y, CROWN, .15, head - CROWN, TRIM, 8 if m.detail else 4, cap=False)
        if m.detail:
            w.box(s + e, head - .28, .44, .44, .28, TRIM, -.22)
    for e in (-1.55, 1.55):
        w.box(s + e, head, 1.2, .5, .2, TRIM, -.12)
    balustrade(m, w, s, CROWN, 2 * bay, .02, .85)
    # Blind arches, pilasters and square panels either side.
    for e in (-1, 1):
        w.arch(s + e * 3.3, CROWN + .95, 1.25, 2.55, TRIM, .04, 8 if m.detail else 4)
        w.arch(s + e * 3.3, CROWN + 1.0, .98, 2.36, PLAIN, .07, 8 if m.detail else 4)
        for u in (2.42, 4.3):
            w.box(s + e * u, CROWN, .34, .22, 4.95, TRIM)
        if m.detail:
            w.panel(s + e * 3.35, 31.45, 1.35, .8, TRIM, .04)
            w.panel(s + e * 3.35, 31.55, 1.15, .6, PLAIN, .06)
            balustrade(m, w, s + e * 3.3, CROWN, 1.4, .12, .85)
    if m.detail:                  # hood of the open arch
        for i in range(n):
            a, b = pi * i / n, pi * (i + 1) / n
            m.quad(w.pt(s + .95 * cos(a), spring + .95 * sin(a), .06), w.pt(s + 1.2 * cos(a), spring + 1.2 * sin(a), .06),
                   w.pt(s + 1.2 * cos(b), spring + 1.2 * sin(b), .06), w.pt(s + .95 * cos(b), spring + .95 * sin(b), .06), TRIM)


def crown(m):
    walls = m.walls(octagon(BODY, TURN))
    for k, w in enumerate(walls):
        s = w.length / 2
        if k % 2 == 0:
            loggia(m, w, k // 2)
            continue
        m.quad(w.pt(0, CROWN), w.pt(w.length, CROWN), w.pt(w.length, EAVE), w.pt(0, EAVE), STUCCO)
        w.panel(s, CROWN, 1.95, 3.35, TRIM, .04)
        w.panel(s, CROWN + .1, 1.55, 2.95, LAMP if k in (1, 7) else PANE, .07)
        w.box(s, 30.85, 2.3, .4, .22, TRIM)
        if m.detail:
            w.panel(s, CROWN + .1, .07, 2.95, FRAME, .09)
            w.panel(s, 29.6, 1.55, .07, FRAME, .095)
            w.panel(s, 31.4, 2.2, .85, TRIM, .04)
            w.panel(s, 31.5, 2.0, .65, PLAIN, .06)
        for e in (.22, w.length - .22):
            w.box(e, CROWN, .3, .2, 4.95, TRIM)
    # Balustrades close the four corner terraces.
    q = SHAFT + .12
    for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
        for along in (0, 1):
            mid = (q + TURN + .15) / 2
            run = q - TURN - .15
            x, y = (sx * mid, sy * q) if along else (sx * q, sy * mid)
            w = m.wall((x - run / 2, y), (x + run / 2, y)) if along else m.wall((x, y - run / 2), (x, y + run / 2))
            balustrade(m, w, run / 2, CROWN, run, 0)
        m.box(sx * q, sy * q, CROWN, .42, .42, 1.05, TRIM)
    for z, grow, h in ((32.45, .16, .22), (33.05, .5, .3)):
        m.prism(octagon(BODY + grow, TURN + grow * .42), z, z + h, TRIM, bottom=True)
    eave, tip = octagon(8.12, 5.26), octagon(.3, .12)
    m.prism(eave, 33.3, 33.45, TILE, cap=False, bottom=True)
    m.prism(eave, 33.45, 38.25, TILE, roof=tip)
    if m.detail:
        for (x, y), (a, b) in zip(eave, tip):
            m.beam((x, y, 33.47), (a, b, 38.27), .11, HIP, 5)
        # A scalloped edge where the pan tiles end.
        for w in m.walls(eave):
            n = round(w.length / .5)
            for i in range(n):
                w.box(w.length * (i + .5) / n, 33.36, .24, .16, .17, HIP, .04, top=False)
    m.box(-1.4, 4.8, 34.8, 1.65, 1.7, 3.85, STUCCO, top=False)
    m.box(-1.4, 4.8, 38.45, 1.9, 1.95, .35, TRIM)
    m.box(-1.4, 4.8, 38.8, 1.1, 1.1, .06, "4a4744", bottom=False)
    # Finial and flagpole.
    m.column(0, 0, 38.1, .3, .55, TRIM, 8 if m.detail else 5, .14)
    m.beam((0, 0, 38.6), (0, 0, 40.6), .06, metal("d8d8d2"), 5 if m.detail else 4, .04)


def entrance(m):
    """Rusticated stone front that carries a terrace at the foot of the tower."""
    y = -9.45
    m.box(0, (y - SHAFT) / 2, 0, 15.7, SHAFT + y * -1 - 2 * SHAFT, 5.9, STONE, top=DECK, bottom=False)
    w = m.wall((-7.85, y), (7.85, y))
    s = w.length / 2
    w.box(s, 5.5, 15.95, .4, .4, TRIM)
    w.box(s, 5.9, 15.8, .3, .8, STONE, -.15)
    w.box(s, 6.7, 15.95, .42, .15, TRIM, -.13)
    for e in (-7.72, 7.72):
        m.box(e, -8.55, 5.9, .26, 1.6, .8, STONE)
    if m.detail:
        doors = [(-5.75, -3.95), (-1.75, 1.75), (3.95, 5.75)]
        for i in range(9):
            z = .62 + i * .53
            at = -7.85
            for a, b in doors + [(7.85, 0)]:
                if z > 4.5:
                    a = 7.85
                w.panel(s + (at + a) / 2, z, a - at, .045, JOINT, .02)
                at = b
                if a == 7.85:
                    break
            for k in range(14):
                u = -7.3 + k * 1.12 + (i % 2) * .56
                if u < 7.8 and (z > 4.5 or not any(a - .05 < u < b + .05 for a, b in doors)):
                    w.panel(s + u, z + .045, .04, .485, JOINT, .02)
    arched(m, w, s, .15, 2.4, 4.2, True, ring=.5)
    w.panel(s, .15, 1.9, 2.4, DOOR, .1)
    if m.detail:
        w.panel(s, .15, .05, 2.4, JOINT, .12)
        for e in (-1.45, 1.45):
            w.box(s + e, .1, .34, .3, 3.1, TRIM)
    for e in (-4.85, 4.85):
        arched(m, w, s + e, 1.1, 1.1, 2.6, e < 0, ring=.32)
        if m.detail:
            w.box(s + e, .85, 1.7, .34, .2, TRIM)
    for e in (-2.5, 2.5):
        if m.detail:
            m.box(e, y - .2, 2.65, .24, .24, .5, IRON)
            m.box(e, y - .2, 2.72, .18, .26, .36, warm("f1dfba"))
        m.light(e, y - .5, 2.9, 3.2, "ffcb8a")


def street_wing(m):
    """The two-storey clubhouse wing with its tiled hip roof."""
    x0, x1, y0, y1 = -38, -SHAFT, -9.1, 8.3
    south, west = m.wall((x0, y0), (x1, y0)), m.wall((x0, y1), (x0, y0))
    for w in (south, west):
        m.quad(w.pt(0, 0), w.pt(w.length, 0), w.pt(w.length, 10.02), w.pt(0, 10.02), STUCCO)
    # Stringcourse and cornice turn the corner as one ledge.
    for z, h, out in ((5.05, .22, .16), (8.62, .2, .16), (8.82, .22, .38)):
        south.box(south.length / 2 - out / 2, z, south.length + out, out + .1, h, TRIM, out / 2)
        west.box(west.length / 2, z, west.length, out + .1, h, TRIM, out / 2)
    # Sunset front: four pairs of arches, then three narrow ones by the tower.
    centres = [3.5, 9.6, 15.6, 21.5]
    for i, c in enumerate(centres):
        for j, e in enumerate((-1.25, 1.25)):
            door = (i, j) in ((1, 0), (3, 1))
            arched(m, south, c + e, .75 if door else 1.25, 1.55, 3.35 if door else 2.85, (i * 2 + j) in (1, 4, 6), door)
            if door:
                for k in range(4):
                    m.box(x0 + c + e, y0 - .16 * (4 - k), .19 * k, 1.9, .32 * (4 - k), .19, TRIM, bottom=False)
                if m.detail:
                    for d in (-.95, .95):
                        m.wire((x0 + c + e + d, y0 - 1.2, 1.0), (x0 + c + e + d, y0, 1.7), .03, IRON)
    for i in range(3):
        arched(m, south, 26.2 + i * 1.35, 1.25, .82, 2.6, i == 1, ring=.3)
    window(m, south, 3.5, 5.6, 1.45, 2.45, True, sill=False)
    balcony(m, south, 3.5, 5.55, 2.7)
    for i, s in enumerate((8.4, 10.9, 14.4, 16.9, 20.3, 22.6)):
        window(m, south, s, 6.0, 1.2, 1.95, i in (1, 4))
    for i, s in enumerate((25.8, 27.5, 29.2)):
        window(m, south, s, 5.6, 1.0, 2.35, i == 2, sill=False)
    balcony(m, south, 27.5, 5.55, 4.7)
    # Hudson front: three pairs of arches under five windows.
    for i, c in enumerate((3.3, 8.7, 14.1)):
        for j, e in enumerate((-1.1, 1.1)):
            arched(m, west, c + e, 1.25, 1.35, 2.75, (i + j) == 2)
    for i in range(5):
        window(m, west, 2.2 + i * 3.25, 6.0, 1.15, 1.95, i in (0, 3))
    if m.detail:
        for w, spots in ((south, (6.55, 12.6, 18.55, 24.4)), (west, (6, 11.4))):
            for s in spots:           # wall lanterns
                w.box(s, 3.35, .22, .28, .5, IRON, .2)
                w.box(s, 3.42, .26, .2, .34, warm("f1dfba"), .2)
                m.light(*w.xy(s, .5), 3.5, 2.6, "ffcb8a")
            for i in range(round(w.length / 5)):   # attic vents
                w.panel(2.6 + i * 5, 9.4, .5, .18, SHADOW, .03)
        for s in (6.2, 24.6):
            m.beam(south.pt(s, .1, .1), south.pt(s, 8.6, .1), .06, TRIM, 5)
    # Hip roof wraps the two streets around a low equipment deck.
    ex, ey, z, top = x0 - .35, y0 - .45, 10.08, 11.88
    rx, ry, ix, iy, ny = -33.4, -4.6, -28.5, -2.2, 8.4
    m.quad((ex, ey, z - .14), (x1, ey, z - .14), (x1, ey, z), (ex, ey, z), TILE)
    m.quad((ex, ny, z - .14), (ex, ey, z - .14), (ex, ey, z), (ex, ny, z), TILE)
    m.quad((ex, ey, z - .14), (ex, y0, z - .14), (x1, y0, z - .14), (x1, ey, z - .14), TRIM)
    m.quad((ex, y0, z - .14), (ex, ny, z - .14), (x0, ny, z - .14), (x0, y0, z - .14), TRIM)
    m.quad((ex, ey, z), (x1, ey, z), (x1, ry, top), (rx, ry, top), TILE)
    m.quad((ex, ny, z), (ex, ey, z), (rx, ry, top), (rx, 3.6, top), TILE)
    m.tri((ix, ny, z), (ex, ny, z), (rx, 3.6, top), TILE)
    m.quad((rx, ry, top), (ix, ry, z), (ix, ny, z), (rx, 3.6, top), DECK)
    m.quad((rx, ry, top), (x1, ry, top), (x1, iy, 11.2), (rx, iy, 11.2), DECK)
    m.quad((x1, iy, z), (rx, iy, z), (rx, iy, 11.2), (x1, iy, 11.2), PLAIN)
    m.quad((ix, iy, z), (x1, iy, z), (x1, ny, z), (ix, ny, z), DECK)
    m.quad((ix, ny, 9), (ex, ny, 9), (ex, ny, z), (ix, ny, z), PLAIN)
    ridge = [((ex, ey, z), (rx, ry, top)), ((rx, ry, top), (x1, ry, top)), ((rx, ry, top), (rx, 3.6, top)),
             ((rx, 3.6, top), (ex, ny, z))]
    for a, b in ridge if m.detail else ():
        m.beam(a, b, .12, HIP, 5)
    if m.detail:
        for a, b, axis in ((x0, x1, 0), (y0, ny, 1)):
            n = round((b - a) / .5)
            for i in range(n):
                t = a + (b - a) * (i + .5) / n
                p, w, d = ((t, ey), .24, .14) if axis == 0 else ((ex, t), .14, .24)
                m.box(*p, z - .1, w, d, .17, HIP, top=False)
    m.box(-32.4, -2.9, 11, 1.0, 1.0, 1.9, "c9978a", top=TRIM)


def rear(m):
    """Pool, gymnasium and court blocks behind the street wings."""
    x0, x1, y0, y1 = -38, -11.2, 8.3, 37.5
    curve = [(y0, 9.9), (19.8, 9.9), (22, 10.2), (24.5, 10.85), (28, 11.3), (31, 11.0), (34, 9.95), (y1, 8.35)]
    for (a, za), (b, zb) in zip(curve, curve[1:]):
        m.quad((x0, b, 0), (x0, a, 0), (x0, a, za), (x0, b, zb), STUCCO)
        if a > y0:
            m.quad((x0, a, za), (x1, a, za), (x1, b, zb), (x0, b, zb), FLAT)
        m.beam((x0, a, za), (x0, b, zb), .14, TRIM, 4)
    m.quad((x0, y0, 9.5), (x1, y0, 9.5), (x1, 19.8, 9.5), (x0, 19.8, 9.5), DECK)
    m.quad((x1, 19.8, 9.5), (x0, 19.8, 9.5), (x0, 19.8, 9.9), (x1, 19.8, 9.9), PLAIN)
    m.quad((x0, y0, 9.5), (x0, 19.8, 9.5), (x0, 19.8, 9.9), (x0, y0, 9.9), PLAIN)
    m.quad((x1, y1, 0), (x0, y1, 0), (x0, y1, 8.35), (x1, y1, 8.35), PLAIN)
    w = m.wall((x0, y1), (x0, y0))
    w.box(w.length / 2, 5.05, w.length, .22, .22, TRIM, .06)
    for i in range(9):
        s = 2.3 + i * 3.1
        window(m, w, s, 6.0, 1.15, 1.7, i in (2, 7))
        if i == 4:
            arched(m, w, s, .2, 1.9, 3.6, True)
        else:
            window(m, w, s, 1.5, 1.2, 1.9, i in (6,))
    for x in (-30.2, -24.5, -18.5):
        for y, z in ((23.9, 10.4), (31.9, 10.4)):
            m.box(x, y, z, 2.7, 1.9, 1.35, "e8ecec")
    # Upper lounge and stair head beside the tower.
    m.box(-15.2, 12.05, 9.5, 16, 8.3, 4.6, STUCCO, top=FLAT)
    a, b, c, d = -13, -9, 11, 14.95
    m.quad((a, c, 15), (b, c, 17.1), (b, d, 17.1), (a, d, 15), FLAT)
    m.quad((a, c, 14.1), (b, c, 14.1), (b, c, 17.1), (a, c, 15), STUCCO)
    m.quad((b, d, 14.1), (a, d, 14.1), (a, d, 15), (b, d, 17.1), STUCCO)
    m.quad((b, c, 14.1), (b, d, 14.1), (b, d, 17.1), (b, c, 17.1), STUCCO)
    m.quad((a, d, 14.1), (a, c, 14.1), (a, c, 15), (a, d, 15), STUCCO)
    # Gymnasium with three north-south roof monitors.
    m.box(-1.6, 25.3, 0, 19.2, 24.6, 14.4, PLAIN, top=PALE)
    for x, y, a, b in ((-11.05, 25.3, .3, 24.6), (7.85, 25.3, .3, 24.6), (-1.6, 37.45, 19.2, .3), (-1.6, 13.15, 19.2, .3)):
        m.box(x, y, 14.4, a, b, .45, PLAIN, top=TRIM)
    for k, (a, b) in enumerate(((15.4, 21), (22, 28), (30.1, 36.6))):
        h, e = -7, -1.2
        m.quad((h, a, 16.75), (e, a, 14.45), (e, b, 14.45), (h, b, 16.75), FLAT)
        m.quad((h, b, 14.4), (h, a, 14.4), (h, a, 16.75), (h, b, 16.75), "bfc6c6")
        m.tri((h, a, 14.4), (e, a, 14.4), (h, a, 16.75), PLAIN)
        m.tri((e, b, 14.4), (h, b, 14.4), (h, b, 16.75), PLAIN)
        w = m.wall((h, b), (h, a))
        for i in range(4):
            w.panel(w.length * (i + .5) / 4, 14.85, w.length / 4 - .25, 1.45, LAMP if (i + k) % 4 == 1 else glass("6f8d9d"), .05)
    for w, n in ((m.wall((8, 13), (8, 37.6)), 5), (m.wall((8, 37.6), (-11.2, 37.6)), 4)):
        for i in range(n):
            s = w.length * (i + .5) / n
            window(m, w, s, 10.3, 1.3, 1.9, i == 1)
            w.box(w.length * i / n + .3, 0, .5, .22, 14.4, PLAIN)
    w = m.wall((x1, y1), (x0, y1))
    for i in range(6):
        window(m, w, 2.6 + i * 4.3, 5.1, 1.2, 1.7, i == 3)
    # Low rooms between tower and gymnasium, and the gabled court to the east.
    m.box(-3.6, 10.4, 0, 7.2, 5.4, 6.1, PLAIN, top=DECK)
    m.box(3.9, 10.4, 0, 7.8, 5.2, 4.7, PLAIN, top=DECK)
    w = m.wall((7.8, 7.8), (7.8, 13))
    window(m, w, 2.6, 1.4, 1.5, 2.0, True)
    m.box(15.15, 28.2, 0, 14.3, 18.8, 6.2, PLAIN, top=DECK)
    w = m.wall((8, 18.8), (22.3, 18.8))
    for i in range(4):
        arched(m, w, 2 + i * 3.4, .4, 1.5, 3.1, i in (0, 2))
    l, r, a, b, mid = 8.2, 18.4, 20, 35.8, 27.9
    m.quad((l, a, 6.4), (r, a, 6.4), (r, mid, 8.9), (l, mid, 8.9), FLAT)
    m.quad((l, mid, 8.9), (r, mid, 8.9), (r, b, 6.4), (l, b, 6.4), FLAT)
    m.quad((r, a, 6.2), (r, b, 6.2), (r, b, 6.4), (r, a, 6.4), PLAIN)
    m.tri((r, a, 6.4), (r, b, 6.4), (r, mid, 8.9), PLAIN)
    m.quad((l, a, 6.2), (r, a, 6.2), (r, a, 6.4), (l, a, 6.4), PLAIN)
    m.quad((r, b, 6.2), (l, b, 6.2), (l, b, 6.4), (r, b, 6.4), PLAIN)


def equipment(m):
    units = [(-26.2, 1.4, 1.6, 1.4, 1.1), (-23.4, -.3, 1.3, 1.3, .9), (-20.8, -.1, 1.8, 1.2, .8),
             (-15.2, 4.6, 2.2, 1.6, .9), (-12.4, 5.2, 1.5, 1.8, 1.0), (-14.6, 1.6, 1.6, 1.2, .8), (-11.4, 1.9, 1.3, 1.3, .8)]
    for x, y, a, b, h in units:
        m.box(x, y, 10.08, a, b, h, UNIT, bottom=False)
    for x, y, a, b, h in [(-28.6, 9.6, 2.4, 1.6, 2.8), (-31.2, 9.9, 1.4, 1.8, 1.0), (-27, 13.6, 1.8, 2.2, 1.6),
                          (-29.8, 14.4, 1.4, 1.3, 1.2), (-26.4, 17.2, 2.4, 1.5, 1.3), (-31.8, 17.4, 1.8, 1.3, .9)]:
        m.box(x, y, 9.5, a, b, h, UNIT, bottom=False)
    if m.detail:
        for a, b in (((-28.6, 9.6, 10.9), (-27, 13.6, 10.6)), ((-27, 13.6, 10.7), (-26.4, 17.2, 10.5))):
            m.beam(a, b, .2, UNIT, 5)


def build(m):
    shaft(m)
    crown(m)
    entrance(m)
    street_wing(m)
    rear(m)
    equipment(m)
