"""Wing Luke Museum in the East Kong Yick Building, 1910, renovated in 2008.

King Street is on the negative Y side, so the model is turned to face north.
8th Avenue is on the negative X side and Canton Alley on the positive X side.
Extents, roof heights and rooftop equipment follow the 2021 federal lidar.
"""
from art import ashlar, brick, glass, lit, metal, warm

W, D = 18.35, 18.45               # half width, half depth
NOTCH, BACK = 6.3, 16.95          # recess in the south wall
ROOF, TOP = 12.8, 14.0

PLACE = dict(
    name="Wing Luke Museum",
    at=[-122.3228242, 47.5980935],
    angle=179.8,
    group="attraction",
    view=[-1, -3, 6.5, 19.05, 60, 214],
    detail=60,
    replace=[[-W, -D, W, D]],
)

BRICK = brick("8c4a3e")
SOFT = brick("9a5646")            # later brick in the closed south windows
BAND = "596066"                   # painted concrete bands
TRIM = "454d52"
DARK = "343a3f"
STONE = "ddd8cb"
BASE = ashlar("b9afa0")
CAP = metal("857f78")
DECK = "b4b3ab"
UNIT = metal("b9bcba")
PANE = glass("43525c")
ROOM = warm("4b5559")             # the same glass by day, lit at night
SHOP = warm("5a5d58")
SKY = glass("3a5264")
FELT = "6f3a30"
WOOD = "9c5f34"

RING = [(-W, -D), (W, -D), (W, D), (NOTCH, D), (NOTCH, BACK), (-NOTCH, BACK), (-NOTCH, D), (-W, D)]
T = .36
INNER = [(-W + T, -D + T), (W - T, -D + T), (W - T, D - T), (NOTCH + T, D - T), (NOTCH + T, BACK - T),
         (-NOTCH - T, BACK - T), (-NOTCH - T, D - T), (-W + T, D - T)]
SHOPTOP = 5.3


def key(w, s, z):
    """A pale tapered keystone."""
    w.model.quad(w.pt(s - .1, z, .07), w.pt(s + .1, z, .07), w.pt(s + .17, z + .42, .07), w.pt(s - .17, z + .42, .07), STONE)


def sash(m, w, s, z, width, h, lit=False, sill=True, crown=True):
    w.panel(s, z, width, h, DARK, .03)
    w.panel(s, z + .07, width - .16, h - .14, ROOM if lit else PANE, .06)
    if m.detail:
        w.panel(s, z + h / 2 - .035, width - .16, .07, TRIM, .09)
    if crown:
        key(w, s, z + h)
    if sill:
        if m.detail:
            w.box(s, z - .17, width + .3, .3, .17, STONE)
        else:
            w.panel(s, z - .17, width + .3, .17, STONE, .06)


def door(m, w, s):
    """An upper door that once led to a balcony."""
    w.panel(s, 9.1, 1.15, 2.2, DARK, .03)
    w.panel(s, 10.3, .92, .85, PANE, .06)
    key(w, s, 11.3)
    if m.detail:
        w.panel(s, 9.15, .05, 2.05, BAND, .09)
        for d in (-.25, .25):
            for z in (9.25, 9.75):
                w.panel(s + d, z, .36, .38, TRIM, .06)
        w.box(s, 8.98, 1.35, .26, .12, BAND)


def shopfront(m, w, a, b, lights, lit=(), out=0, entry=None, low=True):
    """Show windows below a tall band of small-paned transoms."""
    width = (b - a) / lights
    w.panel((a + b) / 2, 0, b - a, SHOPTOP, TRIM, out)
    for i in range(lights):
        s = a + width * (i + .5)
        tint = SHOP if i in lit else PANE
        w.panel(s, 3.32, width - .16, 1.85, tint, out + .04)
        if low:
            if i == entry:
                w.panel(s, .06, width - .3, 2.75, DARK, out + .04)
                for d in (-.27, .27):
                    w.panel(s + d * (width - .3) / 1.15, .85, (width - .3) * .34, 1.5, tint, out + .07)
            else:
                w.panel(s, .72, width - .16, 2.2, tint, out + .04)
        if m.detail:
            n = max(2, round(width / .45))
            for j in range(1, n):
                w.panel(s - width / 2 + .08 + (width - .16) * j / n, 3.32, .04, 1.85, TRIM, out + .07)
            for j in (1, 2):
                w.panel(s, 3.32 + 1.85 * j / 3, width - .16, .04, TRIM, out + .075)


def king_street(m):
    """Seven storefront bays on steel columns, and the hotel stair between brick piers."""
    y, back = -D, -D + .32
    m.quad((-W, y, SHOPTOP), (W, y, SHOPTOP), (W, y, TOP), (-W, y, TOP), BRICK)
    m.quad((-W, back, SHOPTOP), (W, back, SHOPTOP), (W, y, SHOPTOP), (-W, y, SHOPTOP), DARK)
    w = m.wall((-W, y), (W, y))
    shopfront(m, w, .7, 6.0, 3, out=-.32, entry=1)
    shopfront(m, w, 6.0, 11.3, 3, lit=(1,), out=-.32)
    shopfront(m, w, 11.3, 16.6, 3, lit=(0,), out=-.32, entry=1)
    shopfront(m, w, 17.5, 19.0, 1, out=-.32, entry=0, lit=(0,))
    shopfront(m, w, 19.9, 25.3, 3, lit=(0, 1, 2), out=-.32, low=False)
    shopfront(m, w, 25.3, 30.7, 3, lit=(0, 2), out=-.32)
    # Museum doors in warm wood, with a show window on each side.
    for s in (20.8, 24.4):
        w.panel(s, .72, 1.55, 2.2, SHOP, -.28)
    w.panel(22.6, .04, 1.8, 2.75, WOOD, -.28)
    for d in (-.42, .42):
        w.panel(22.6 + d, .7, .5, 1.8, SHOP, -.25)
    # West bay: shop below, recessed balcony above.
    a, b, deep = 30.7, 36.1, 2.0
    w.panel((a + b) / 2, 0, b - a, 3.2, TRIM, -.32)
    for s, wide in ((31.85, 1.95), (33.95, 1.95), (35.5, .8)):
        w.panel(s, .72, wide, 2.2, SHOP if s < 35 else PANE, -.28)
    xa, xb, r = -W + a, -W + b, back + deep
    m.quad((xa, back, 3.2), (xb, back, 3.2), (xb, r, 3.2), (xa, r, 3.2), DECK)
    m.quad((xa, r, 3.2), (xb, r, 3.2), (xb, r, SHOPTOP), (xa, r, SHOPTOP), FELT)
    m.quad((xa, back, 3.2), (xa, r, 3.2), (xa, r, SHOPTOP), (xa, back, SHOPTOP), FELT)
    m.quad((xb, r, 3.2), (xb, back, 3.2), (xb, back, SHOPTOP), (xb, r, SHOPTOP), FELT)
    m.quad((xa, r, SHOPTOP), (xb, r, SHOPTOP), (xb, back, SHOPTOP), (xa, back, SHOPTOP), DARK)
    for i in range(4):
        w.panel(a + .75 + 1.3 * i, 3.25, .95, 1.75, SHOP if i in (0, 2) else PANE, -.32 - deep + .04)
    w.box(32.7, 4.55, 3.1, .1, .6, "6d2b2a", out=-.45)      # blank name board
    w.box((a + b) / 2, 4.2, b - a, .07, .08, DARK, out=-.1)
    w.box((a + b) / 2, 3.2, b - a, .3, .12, DARK, out=-.17)
    if m.detail:
        for i in range(27):
            w.panel(a + .1 + i * .2, 3.32, .035, .9, DARK, -.1)
        for i in range(9):
            w.box(a + .4 + i * .58, 5.12, .08, .08, .08, lit("ffd08a"), out=-.1)
    # Piers and columns stand forward of the glass.
    for s, wide in ((.35, .7), (17.05, .9), (19.45, .9), (36.4, .6)):
        w.box(s, .75, wide, .5, SHOPTOP - .75, BRICK, out=-.2)
        w.box(s, 0, wide + .06, .56, .75, BASE, out=-.2)
        w.box(s, 4.85, wide + .16, .66, .45, TRIM, out=-.18)
    for s in (6.0, 11.3, 25.3, 30.7):
        w.box(s, 0, .24, .34, SHOPTOP, DARK, out=-.17)
    # A plain flat canopy. The real folded steel one is an artist's work.
    w.box(22.6, 2.95, 5.2, 1.35, .16, metal("3c4145"), out=.5)
    m.light(-W + 22.6, y - .6, 2.7, 4.5, "ffc987")

    third = [("n", 2.7), ("w", 8.0), ("p", 13.3), ("w", 18.3), ("p", 23.6), ("p", 27.5), ("w", 33.3)]
    on = {(1, 1), (3, 0), (5, 1)}
    for i, (kind, s) in enumerate(third):
        if kind == "p":
            for j, d in enumerate((-.72, .72)):
                sash(m, w, s + d, 9.4, .95, 1.9, (i, j) in on)
        else:
            wide = 1.35 if kind == "w" else .7
            gap = 1.75 if kind == "w" else 1.3
            door(m, w, s)
            for j, d in enumerate((-gap, gap)):
                sash(m, w, s + d, 9.4, wide, 1.9, (i, j) in on)
    second = [2.6, 6.1, 9.7, 13.3, 18.3, 23.6, 27.5, 31.4, 34.8]
    for i, s in enumerate(second):
        for j, d in enumerate((-1.4, 0, 1.4) if i == 4 else (-.72, .72)):
            sash(m, w, s + d, 6.75, .95, 1.95, i in (1, 3, 7) or (i, j) == (6, 1), sill=False)
    blade(m)


def blade(m):
    """The tall corner sign, left blank, on its two steel arms."""
    x, y = -W + .45, -D - .85
    m.box(x, y, 7.0, .16, 1.15, 5.6, metal("4a5257"))
    for z in (6.85, 12.65):
        m.box(x, -D - .75, z, .14, 1.5, .14, DARK)


def eighth_avenue(m):
    """Sections run from the garage at the south end to the King Street corner."""
    w = m.wall((-W, D), (-W, -D))
    m.quad((-W, D, 0), (-W, -D, 0), (-W, -D, TOP), (-W, D, TOP), BRICK)
    L = w.length
    w.panel(1.2, 0, .9, 2.4, DARK, .04)
    w.panel(4.3, 0, 3.4, 5.1, DARK, .04)
    w.panel(4.3, .1, 3.0, 4.8, metal("4c545a"), .07)
    if m.detail:
        for i in range(1, 16):
            w.panel(4.3, .1 + i * .3, 3.0, .04, DARK, .1)
    shopfront(m, w, 6.2, 11.4, 3, lit=(2,), out=.04)
    shopfront(m, w, 11.4, 16.6, 3, out=.04)
    shopfront(m, w, L - 5.6, L - .7, 3, out=.04, lit=(1,))
    for s in (2.5, 6.1, 11.4, 16.6, L - 5.6):
        w.box(s, 0, .2, .24, SHOPTOP, DARK, out=.06)
    # Service openings in the plain middle stretch.
    w.panel(19.4, 0, 1.1, 2.7, "24292d", .04)
    for s, z in ((19.4, 3.9), (22.3, 3.4), (30.0, 3.7)):
        w.panel(s, z, 1.0, 1.4, DARK, .04)
        if s != 22.3 and m.detail:
            for i in range(6):
                w.panel(s, z + .12 + i * .21, .84, .06, BAND, .07)
        if s == 22.3:
            w.panel(s, z + .08, .84, 1.24, PANE, .07)
        key(w, s, z + 1.4)
    w.panel(26.0, 0, 2.2, 5.0, DARK, .04)
    w.panel(26.0, 3.1, 1.9, 1.75, PANE, .07)
    w.panel(26.35, .1, .95, 2.35, ROOM, .07)
    w.box(26.0, 5.0, 2.8, .4, .26, TRIM, out=.05)
    if m.detail:
        for d in (-.48, 0, .48):
            w.panel(26 + d, 3.1, .04, 1.75, TRIM, .1)
        w.panel(26, 3.98, 1.9, .04, TRIM, .105)
    plan = [2.2, 3.4, 5.2, 6.4, 8.2, 9.4, 11.2, 12.9, 14.6, 15.8, 18.1, 19.6, 22.0, 24.0,
            26.2, 28.1, 30.0, 33.2, 35.0]
    for i, s in enumerate(plan):
        wide = 1.2 if i > 16 else .95
        sash(m, w, s, 9.4, wide, 1.9, i in (3, 7, 14))
        sash(m, w, s, 6.75, wide, 1.95, i in (1, 6, 10, 11, 17), sill=10 <= i < 17)
        if i in (15, 16, 17, 18) and m.detail:              # iron shutters
            for d in (-1, 1) if i < 17 else ((-1,) if i == 17 else (1,)):
                w.box(s + d * (wide / 2 + .1), 9.4, .08, .5, 1.9, DARK, out=.2)


def canton_alley(m):
    """Ordinary sashes above, former shop and apartment doors at the alley."""
    w = m.wall((W, -D), (W, D))
    m.quad((W, -D, 0), (W, D, 0), (W, D, TOP), (W, -D, TOP), BRICK)
    for i in range(6):
        s = 4.4 + 5.6 * i
        w.panel(s, 0, 3.1, 4.6, TRIM, .04)
        w.panel(s - .55, .75, 1.75, 1.95, PANE, .07)
        w.panel(s + .95, .05, .9, 2.65, DARK, .07)
        w.panel(s, 3.0, 2.9, 1.45, ROOM if i in (1, 4) else PANE, .07)
        if m.detail:
            for j in range(1, 5):
                w.panel(s - 1.45 + 2.9 * j / 5, 3.0, .05, 1.45, TRIM, .1)
    for i in range(12):
        s = 2.4 + 2.92 * i
        sash(m, w, s, 9.4, .95, 1.9, i in (2, 9), crown=False)
        sash(m, w, s, 6.75, .95, 1.95, i in (0, 5, 6), crown=False)


def south(m):
    """Common brick with closed segmental windows around a shallow recess."""
    for a, b in zip(RING[2:7], RING[3:8]):
        m.quad((*a, 0), (*b, 0), (*b, TOP), (*a, TOP), BRICK)
    w = m.wall((NOTCH, BACK), (-NOTCH, BACK))
    for z, h, spots in ((3.4, 1.9, (1.5, 3.9, 6.3, 8.7, 11.1)), (6.6, 1.8, (1.7, 4.0, 8.6, 10.9)),
                        (9.6, 1.6, (1.7, 4.0, 8.6, 10.9))):
        for s in spots:
            if z == 9.6 and s == 8.6:
                sash(m, w, s, z, 1.1, 1.6, True, sill=False, crown=False)
                continue
            w.panel(s, z, 1.2, h, SOFT, .03)
            if m.detail:
                w.panel(s, z + h, 1.35, .16, FELT, .05)
                w.panel(s, z - .1, 1.35, .1, FELT, .05)
    if m.detail:
        for z in (6.9, 9.8):
            w.panel(6.3, z, .5, .6, SOFT, .03)


def bands(m):
    """Two dark bands, the storefront cornice and the metal parapet cap."""
    for y, a, b in ((-D, -W, W),):
        m.box(0, y, 6.18, 2 * W + .12, .12, .55, BAND)
        m.box(0, y, 12.0, 2 * W + .12, .12, .75, BAND)
        m.box(0, y - .06, SHOPTOP, 2 * W + .3, .34, .3, TRIM)
        m.box(0, y - .1, SHOPTOP + .3, 2 * W + .4, .5, .13, TRIM)
    x = -W
    m.box(x, 0, 12.0, .12, 2 * D, .75, BAND)
    # The lower band and cornice stop at the plain middle stretch.
    for a, b in ((-D, -D + 6.2), (D - 17.0, D)):
        m.box(x, (a + b) / 2, 6.18, .12, b - a, .55, BAND)
        m.box(x - .06, (a + b) / 2, SHOPTOP, .34, b - a, .3, TRIM)
        m.box(x - .1, (a + b) / 2, SHOPTOP + .3, .5, b - a, .13, TRIM)
    n = len(RING)
    for i in range(n):
        a, b, c, d = RING[i], RING[(i + 1) % n], INNER[(i + 1) % n], INNER[i]
        m.quad((*a, TOP), (*b, TOP), (*c, TOP), (*d, TOP), CAP)
        m.quad((*c, ROOF), (*d, ROOF), (*d, TOP), (*c, TOP), DECK)
        m.wall(a, b).panel(m.wall(a, b).length / 2, TOP - .16, m.wall(a, b).length, .16, CAP, .02)


def roof(m):
    m.cap(INNER, ROOF, DECK)
    # Long skylights over the two old light wells.
    for x in (6.3, -6.4):
        m.box(x, -1.0, ROOF, 3.2, 22.8, 1.12, metal("d6d7d2"))
        m.quad((x - 1.45, -12.25, 14.0), (x + 1.45, -12.25, 14.0), (x + 1.45, 10.25, 14.0), (x - 1.45, 10.25, 14.0), SKY)
        for i in range(1, 18) if m.detail else (6, 12):
            m.box(x, -12.25 + 1.25 * i, 13.98, 2.9, .09, .08, "d6d7d2", bottom=False)
    # Stair head, elevator head, cooling tower and ducts.
    m.box(-8.6, 15.55, ROOF, 4.4, 5.2, 1.95, "aeb0ab")
    m.box(16.4, -8.2, ROOF, 3.1, 3.7, 1.4, "a5a7a3")
    m.box(-2.8, 11.7, ROOF, 2.9, 5.6, 2.6, UNIT)
    for y in (9.9, 11.7, 13.5) if m.detail else ():
        m.column(-2.8, y, 15.4, .75, .12, DARK, 12)
    m.box(3.0, 6.7, ROOF, 1.0, 6.8, 1.4, UNIT)
    m.box(2.5, 14.0, ROOF, 2.4, 1.2, 3.2, UNIT)
    # Open steel screen around the plant.
    frame = metal("7e8586")
    path = [(1.5, 9.4), (4.0, 9.4), (4.0, 16.35), (-5.5, 16.35), (-5.5, 13.8)]
    for a, b in zip(path, path[1:]):
        for z in (14.4, 15.98):
            m.beam((*a, z), (*b, z), .07, frame, 4)
        steps = max(1, round((abs(a[0] - b[0]) + abs(a[1] - b[1])) / 2.4))
        for i in range(steps + 1):
            p = [u + (v - u) * i / steps for u, v in zip(a, b)]
            m.beam((*p, ROOF), (*p, 16.05), .06, frame, 4)
    # Fans and small units, from the lidar positions.
    for x, y, w, d, h in ((.6, 9.9, 2.2, 2.0, 1.15), (-6.6, 11.35, 2.0, 1.5, 1.05), (-11.2, .5, 1.4, 2.2, 1.0),
                          (-14.5, 2.3, 2.5, 1.8, 1.25), (-11.3, 5.3, 1.6, 1.5, 1.0), (-14.1, 7.4, 1.5, 1.3, 1.0),
                          (-14.0, -12.4, 1.1, 1.0, .9), (12.3, -14.2, 1.4, 1.4, 1.0), (8.9, -13.1, 1.4, 1.4, 1.0),
                          (5.3, -14.2, 1.4, 1.4, 1.0), (1.9, -14.3, 1.4, 1.4, 1.05), (11.9, -10.4, 1.3, 1.4, 1.0),
                          (9.8, -8.1, 1.4, 1.9, 1.0), (14.2, 5.8, 1.4, 1.3, 1.0), (8.4, 11.8, 1.5, 2.2, 1.35)):
        m.box(x, y, ROOF, w, d, h, UNIT, bottom=False)
        if m.detail:
            m.column(x, y, ROOF + h, min(w, d) * .34, .1, TRIM, 8)
    m.box(.7, -10.3, ROOF, 1.6, 1.6, .7, "dfe1dc", top=SKY)


def build(m):
    king_street(m)
    eighth_avenue(m)
    canton_alley(m)
    south(m)
    bands(m)
    roof(m)
