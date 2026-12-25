"""Regal Cinema, Mumbai, 1933. Original low-poly rendering.

+X runs southwest along the marquee front, -Y faces the circle to the
northwest. The plan envelope is approximate and every height is estimated.
"""
from art import ashlar, glass, metal, warm

PLACE = dict(
    name="Regal Cinema",
    at=[72.83256933, 18.92459636],
    angle=216.5,
    group="attraction",
    view=[-1, -6, 7, 19.7, 60, 157],
    detail=60,
    replace=[[[-16.25, -10.5], [-12.6, -15.9], [-4, -19], [-4, -19.6], [-1.7, -20.05], [8.1, -20.05],
              [10.3, -19.6], [10.3, -18.5], [16.3, -18.5], [16.3, 11.64], [12.94, 11.64],
              [12.94, 17.96], [-6.75, 17.96], [-6.75, 22.37], [-16.25, 22.37]]],
    lot=dict(ground=[[-17.1, -10.8], [-13.1, -16.7], [-4.6, -20.1], [-2.2, -21], [10.8, -21], [11, -19.4],
                     [17.2, -19.4], [17.2, 12.5], [13.8, 12.5], [13.8, 18.8], [-5.9, 18.8],
                     [-5.9, 23.2], [-17.1, 23.2]], surface="plaza"),
)

WALL = ashlar("dcc896")
PLAIN = "d6c291"
TRIM = "dccb9d"
SHADE = "b9a474"
GROOVE = "a8946a"
DECK = "9b9789"
PLINTH = "4b4a48"
DARK = "2d2a29"
RED = "8c2f2b"
FRAME = "e2ddcd"
SIGN = "c2bfb2"
BLANK = "6b777f"
SHUTTER = metal("858a8d")
STEEL = metal("a5aaac")
PANE = glass("3d4b54")
LAMP = warm("3d4b54")
MARQUEE = warm("ded3a2")

E, W, S, N = -16.25, 16.3, 22.37, -10.5     # street side, lane side, rear, corner
FRONT = -20.05
A, B, C = (E, N), (-12.6, -15.9), (-4.0, -19.0)
MID = 3.2                                  # axis of the stepped front
TERRACE, SCREEN = 9.5, 12.2


def pane(m, w, s, z, width, h, nx=3, ny=3, lit=False, out=.03):
    w.panel(s, z - .08, width + .16, h + .16, FRAME, out)
    w.panel(s, z, width, h, LAMP if lit else PANE, out + .04)
    if m.detail:
        for i in range(1, nx):
            w.panel(s - width / 2 + width * i / nx, z, .05, h, FRAME, out + .07)
        for i in range(1, ny):
            w.panel(s, z + h * i / ny - .025, width, .05, FRAME, out + .075)
        w.box(s, z - .24, width + .35, .24, .14, TRIM, .06)


def block(m, x0, y0, x1, y1, top, roof, tint=WALL, curb=.6):
    """Flat-roofed volume. The roof deck sits below a real parapet."""
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    t = .3
    inner = [(x0 + t, y0 + t), (x1 - t, y0 + t), (x1 - t, y1 - t), (x0 + t, y1 - t)]
    m.sides(ring, 0, ring, top, tint)
    for i in range(4):
        j = (i + 1) % 4
        m.quad((*ring[i], top), (*ring[j], top), (*inner[j], top), (*inner[i], top), TRIM)
        m.quad((*inner[j], top - curb), (*inner[i], top - curb), (*inner[i], top), (*inner[j], top), SHADE)
    m.cap(inner, top - curb, roof)


def niche(m, w, s, z, h):
    """Tapering slot with a plain cap in place of the sculpted relief."""
    def taper(wide, narrow, low, high, tint, out):
        m.quad(w.pt(s - narrow, low, out), w.pt(s + narrow, low, out),
               w.pt(s + wide, high, out), w.pt(s - wide, high, out), tint)
    taper(.42, .27, z, z + h, TRIM, .05)
    taper(.25, .13, z + .15, z + h - .1, GROOVE, .08)
    w.box(s, z + h, .95, .3, .75, TRIM, .1)


def chevrons(m, w, s, z, width, h, n, tint=GROOVE):
    """An original zigzag strip for the frieze."""
    step = width / n
    for i in range(n):
        x = s - width / 2 + i * step
        for a, b, za, zb in ((x, x + step / 2, z, z + h), (x + step / 2, x + step, z + h, z)):
            m.quad(w.pt(a, za, .05), w.pt(b, zb, .05), w.pt(b, zb + .14, .05), w.pt(a, za + .14, .05), tint)


def corner(m):
    """Bank wing: two canted faces and an open terrace behind a screen."""
    ring = [A, B, C, (-4.0, -4.0), (E, -4.0)]
    m.sides(ring, 0, ring, TERRACE, WALL)
    m.cap(ring, TERRACE, DECK)
    walls = [m.wall((E, -4), A), m.wall(A, B), m.wall(B, C)]
    side, cant, bank = walls
    side.box(side.length / 2, TERRACE, side.length, .35, SCREEN - TERRACE, WALL, -.175, TRIM)
    # Stepped parapet over the canted corner.
    L = cant.length
    cant.box(L / 2, TERRACE, L, .35, SCREEN - TERRACE, WALL, -.175, TRIM)
    cant.box(L / 2, SCREEN, L - 1.0, .35, .4, WALL, -.175, TRIM)
    cant.box(L / 2, SCREEN + .4, L - 2.2, .35, .4, WALL, -.175, TRIM)
    # Loggia in the bank face: three openings between short piers.
    L = bank.length
    lo, hi = TERRACE + .55, TERRACE + 2.05
    bank.box(L / 2, TERRACE, L, .35, lo - TERRACE, WALL, -.175, TRIM)
    bank.box(L / 2, hi, L, .35, SCREEN - hi, WALL, -.175, TRIM)
    gaps = [(2.75, 3.75), (4.15, 5.35), (5.75, 6.5)]
    at = 0
    for a, b in gaps + [(L, L)]:
        bank.box((at + a) / 2, lo, a - at, .35, hi - lo, WALL, -.175)
        at = b
    pane(m, bank, 1.7, lo, .65, 1.5, 2, 3)
    pane(m, bank, 7.7, lo, .65, 1.5, 2, 3, True)
    pane(m, bank, 4.6, 5.9, 3.5, 2.6, 6, 4)
    pane(m, cant, cant.length / 2, 5.9, 2.5, 2.6, 4, 4, True)
    pane(m, side, 3.2, 5.9, 2.2, 2.6, 4, 4)
    chevrons(m, cant, cant.length / 2, 10.55, cant.length - 1.4, .65, 10 if m.detail else 5)
    for w, s, width in ((bank, 4.7, 3.3), (cant, cant.length / 2, 2.8)):
        w.panel(s, .55, width + .9, 3.2, SIGN, .04)
        w.panel(s, .55, width, 3.05, SHUTTER, .08)
        if m.detail:
            for i in range(9):
                w.panel(s, .85 + i * .32, width, .035, "666c70", .1)
    for w in walls:
        w.box(w.length / 2, 0, w.length + .1, .16, .75, PLINTH, .04)
        w.box(w.length / 2, 3.95, w.length + .1, .28, 1.15, BLANK, .1)
    # Covered lantern on the terrace, beside the stair tower.
    m.box(-9.0, -8.6, 13.1, 6.4, 5.4, .35, TRIM)
    m.box(-9.0, -7.3, TERRACE, 5.8, 2.4, 3.6, SHADE, bottom=False)
    for x in (-11.9, -6.4):
        m.box(x, -10.9, TERRACE, .3, .3, 3.6, PLAIN, bottom=False)


def tower(m):
    x, y, w, d, top = -4.1, -12.0, 3.8, 5.0, 20.1
    m.box(x, y, TERRACE, w, d, top - TERRACE, PLAIN, bottom=False)
    m.box(x, y, top, w + 1.0, d + 1.0, .55, TRIM)
    wall = m.wall((x - w / 2, y + d / 2), (x - w / 2, y - d / 2))
    for s in (1.2, 3.8):
        wall.panel(s, 18.2, .55, .8, DARK, .04)


def front(m):
    """Stepped front with a recessed entrance under the marquee."""
    half, lintel, deep = 4.9, 4.9, 3.4
    steps = [(-4.9, -3.3, 16.4), (-3.3, -2.5, 17.0), (-2.5, -1.75, 17.5), (-1.75, 1.75, 18.1),
             (1.75, 2.5, 17.5), (2.5, 3.3, 17.0), (3.3, 4.9, 16.4)]
    x0, x1 = MID - half, MID + half
    for a, b, top in steps:
        m.box(MID + (a + b) / 2, FRONT + .5, lintel, b - a, 1.0, top - lintel, WALL, top=TRIM)
    block(m, x0, FRONT + deep, x1, -9, 15.0, DECK)
    m.quad((x0, FRONT + 1, lintel), (x0, FRONT + deep, lintel), (x0, FRONT + deep, 15), (x0, FRONT + 1, 15), PLAIN)
    m.quad((x1, FRONT + deep, lintel), (x1, FRONT + 1, lintel), (x1, FRONT + 1, 15), (x1, FRONT + deep, 15), PLAIN)
    m.quad((x0, FRONT + 1, 14.95), (x1, FRONT + 1, 14.95), (x1, FRONT + deep, 14.95), (x0, FRONT + deep, 14.95), DECK)
    # Entrance: soffit, steps, dark doors, piers and poster cases.
    m.quad((x0, FRONT, lintel), (x0, FRONT + deep, lintel), (x1, FRONT + deep, lintel), (x1, FRONT, lintel), TRIM)
    for i in range(4 if m.detail else 1):
        rise = .15 if m.detail else .6
        m.box(MID, FRONT + .35 + (deep - .35 + i * .32) / 2, i * .15, 2 * half, deep - .35 - i * .32, rise, "77716a", bottom=False)
    door = m.wall((x0, FRONT + deep), (x1, FRONT + deep))
    door.panel(half, .6, 7.0, 3.6, DARK, .03)
    for i, s in enumerate((-2.45, 0, 2.45)):
        door.panel(half + s, .6, 1.9, 2.7, LAMP if i != 0 else PANE, .06)
        if m.detail:
            door.panel(half + s, .6, .08, 2.7, "6e4a38", .09)
            door.panel(half + s, 2.4, 1.9, .08, "6e4a38", .09)
    for s in (-1.25, 1.25):
        m.box(MID + s, FRONT + 1.9, .5, .55, .55, lintel - .5, "5b3d34", bottom=False)
    for side in (-1, 1):
        m.box(MID + side * 4.2, FRONT + .6, 0, 1.4, 1.1, lintel, RED, bottom=False)
    w = m.wall((x0, FRONT), (x1, FRONT))
    for s in (.7, 9.1):
        w.panel(s, .9, 1.0, 2.7, "d5cdb8", -.0)
        w.panel(s, 3.8, 1.1, .4, "d5cdb8", .02)
    # Marquee, longer toward the lane, with blank reader panels.
    c0, c1, out, z0, z1 = x0 - .1, 11.3, 2.9, 4.75, 6.15
    cx, cy = (c0 + c1) / 2, FRONT - out / 2
    m.box(cx, cy, z0, c1 - c0, out, z1 - z0, STEEL, top="b9b5a8")
    face = m.wall((c0, FRONT - out), (c1, FRONT - out))
    ends = [m.wall((c0, FRONT), (c0, FRONT - out)), m.wall((c1, FRONT - out), (c1, FRONT))]
    for f in [face] + ends:
        f.panel(f.length / 2, z0 + .2, f.length - .25, z1 - z0 - .4, MARQUEE, .03)
        if m.detail:
            for i in range(1, 5):
                f.panel(f.length / 2, z0 + .2 + i * .2 - .015, f.length - .25, .03, "a69d78", .05)
    if m.detail:
        for i in range(1, 9):
            face.panel(face.length * i / 9, z0 + .15, .06, 1.1, "a69d78", .07)
    m.light(MID, FRONT - 1, 4.4, 7, "ffcd8c")
    # Blank poster board and blank vertical sign fin.
    w.box(half + .5, 6.9, 5.6, .16, 3.0, SIGN, .12)
    w.box(half, 11.0, .75, .5, 5.4, SIGN, .3)
    if m.detail:
        for s in (-.34, .34):
            w.box(half + s, 11.0, .07, .1, 5.4, "8d8a80", .58)
    for i, s in enumerate((-3.4, 3.8)):
        pane(m, w, half + s, 7.0, .85, 3.0, 2, 5, i == 0)
    for s in (-3.4, 3.4):
        niche(m, w, half + s, 10.75, 3.7)
    for s in (1.6, 2.05, 2.5):
        for side in (-1, 1):
            w.box(half + side * s, 10.4, .2, .14, 6.4 if s < 2.4 else 6.1, TRIM, .04)
    # Flanking piers.
    for a, b in ((-4.0, x0), (x1, 10.3)):
        m.prism([(a, -19.6), (b, -19.6), (b, -11), (a, -11)], 0, 14.2, WALL, DECK)
        p = m.wall((a, -19.6), (b, -19.6))
        s = p.length / 2
        niche(m, p, s, 6.6, 4.2)
        chevrons(m, p, s, 12.4, 1.8, .7, 2)
        if m.detail:
            chevrons(m, p, s, 12.05, 1.8, .7, 2)
            for i in range(6):
                p.box(.22 + i * (p.length - .44) / 5, 13.55, .28, .14, .5, TRIM, .04)
        p.box(s, 0, p.length, .12, .8, PLINTH, .04)
    m.wall((-4, -19.6), (x0, -19.6)).panel(1.15, 1.5, 1.05, 1.6, RED, .06)
    m.column(MID, FRONT + .8, 18.1, .09, 5.7, "e6e4dc", 6)
    for x, y in ((-2.2, 1.8), (2.2, 1.8), (0, 5)):
        m.wire((MID + x, FRONT + y, 15 if y > 3 else 17), (MID, FRONT + .8, 21.6), .015, "8d8d88")


def lane(m):
    block(m, 10.3, -18.5, W, -8, 10.8, DECK)
    w = m.wall((10.3, -18.5), (W, -18.5))
    w.panel(3, .5, 4.4, 3.0, SHUTTER, .05)
    w.box(3, 3.7, 5.2, .24, .9, BLANK, .1)
    pane(m, w, 3, 6.2, 2.4, 2.3, 4, 3)
    w = m.wall((W, -18.5), (W, 11.64))
    for i in range(5):
        pane(m, w, 3.2 + i * 5.9, 6.3, 1.2, 1.9, 2, 3, i == 3)


def street(m):
    """Long side on Chhatrapati Shivaji Marg, with its own entrance."""
    # Tall end bay with a stepped parapet.
    block(m, E, 14.6, -6.75, S, 15.0, DECK)
    tall = m.wall((E, S), (E, 14.6))
    L = tall.length
    for lo, hi, z in ((.0, L, 15.0), (.9, L - .9, 15.5), (1.9, L - 1.9, 16.0)):
        tall.box((lo + hi) / 2, z, hi - lo, .4, .5, WALL, -.2, TRIM)
    pane(m, tall, L / 2, 6.0, 3.0, 2.7, 5, 4, True)
    pane(m, tall, L / 2, 10.6, 3.0, 2.2, 5, 3)
    tall.panel(L / 2, .5, 5.6, 3.3, PANE, .05)
    tall.box(L / 2, 3.95, 6.2, .24, .9, BLANK, .1)
    # Main side wall.
    block(m, E, -4, -8.5, 14.6, 13.4, DECK)
    w = m.wall((E, 14.6), (E, -4))
    bays = [1.8, 4.9, 8.0, 10.9, 13.7, 16.6]
    for i, s in enumerate(bays):
        pane(m, w, s, 5.9, 1.4, 2.7, 3, 4, i in (1, 4))
        pane(m, w, s, 10.0, 1.3, 1.9, 2, 3, i == 2)
    w.panel(9.45, 6.4, .6, 5.6, SHADE, .04)
    w.box(9.45, 6.6, .42, .35, 5.2, SIGN, .2)
    w.box(9.45, 4.55, 7.0, 1.7, 1.1, STEEL, .85, "b9b5a8")
    w.panel(9.45, 4.7, 6.7, .8, MARQUEE, 1.73)
    w.panel(9.45, .3, 6.0, 3.6, DARK, .04)
    for i, s in enumerate((7.4, 9.45, 11.5)):
        w.panel(s, .3, 1.5, 2.9, LAMP if i == 1 else PANE, .07)
    m.light(E - 1, 14.6 - 9.45, 4.2, 4, "ffcd8c")
    for s, width in ((3.0, 4.2), (16.0, 3.8)):
        w.panel(s, .5, width, 3.1, PANE if s < 9 else SHUTTER, .05)
        w.box(s, 3.8, width + .5, .24, .9, BLANK, .1)
    for v in (tall, w):
        v.box(v.length / 2, 5.25, v.length, .14, .16, TRIM, .05)
        v.box(v.length / 2, 0, v.length, .12, .5, PLINTH, .03)
    if m.detail:
        for s in (.15, 6.45, 18.3):
            x, y = w.xy(s, .12)
            m.beam((x, y, .4), (x, y, 12.8), .07, SHADE, 4)


def hall(m):
    """Auditorium roof and the plain rear. Roof equipment is illustrative."""
    ring = [(-8.5, -9), (W, -9), (W, 11.64), (12.94, 11.64), (12.94, 17.96), (-8.5, 17.96)]
    m.prism(ring, 0, 13.4, PLAIN, DECK)
    m.box(3, 3.5, 13.4, 19, 21, .9, PLAIN, top="aaa698", bottom=False)
    rear = m.wall((12.94, 17.96), (-6.75, 17.96))
    for i in range(4):
        pane(m, rear, 2.8 + i * 4.7, 6.3, 1.2, 1.9, 2, 3, i == 2)
    end = m.wall((-6.75, S), (E, S))
    for z in (6.0, 10.6):
        for s in (2.6, 6.9):
            pane(m, end, s, z, 1.3, 2.1, 2, 3, z > 8 and s < 3)
    for x, y in ((6.2, -11.0), (4.0, -11.0)):
        m.column(x, y, 14.4, .85, 1.7, "343638", 12 if m.detail else 6)
    for x, y in ((-12.6, 1.2), (-12.6, 5.2), (-12.2, 17.6)):
        z = 12.8 if y < 14 else 14.4
        m.box(x, y, z, 1.9, 1.4, 1.2, STEEL, bottom=False)
        if m.detail:
            m.column(x, y, z + 1.2, .5, .08, "5b6164", 10)
    if m.detail:
        for y in (-3, 3.5, 10):
            m.box(3, y, 14.3, 18.6, .12, .06, "8d897d", bottom=False)


def build(m):
    corner(m)
    front(m)
    tower(m)
    lane(m)
    street(m)
    hall(m)
