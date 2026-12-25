"""Fort Canning Centre, a 1926 barracks above Fort Canning Green.

Local -Y faces the Green (east-north-east) and +X runs along the building to
the north. The hill climbs one storey from front to back. Its earth banks are
modeled within the lot, since the map around it is flat.
"""
from art import clay, brick, glass, leaf, metal, pavers, rectangle, warm

T = 2.4                 # front terrace above the Green
H = T + 3.8             # first floor and rear forecourt
MID, TOP = T + 7.3, T + 10.4
X, Y = 45.6, 9.92       # wing walls, inside the 1.25 m eaves
BX, BY = 8.4, 12.4      # central block
END = 3.4               # solid corner bays
BAY = (X - END - BX) / 8

PLACE = dict(
    name="Fort Canning Centre", at=[103.846773, 1.295236], angle=102.09,
    group="attraction", view=[0, -3, 7, 18.75, 60, -78], detail=62,
    replace=[[-46.8, -11.2, 46.8, 11.2], [-8.7, -13.4, 8.7, 13.4]],
    lot=dict(ground=[[-48, -18.2], [-18, -18.2], [-18, -26], [18, -26],
                     [18, -18.2], [48, -18.2], [48, 26], [-48, 26]]),
)

WHITE = "f3eee0"
TRIM = "fffaf0"
CREAM = "efddb0"
SHADE = "c9c3b6"
BACK = "c5c3c1"
GROOVE = "cbc4b4"
ROOF = clay("ad5c43")
SEAM = clay("c98d73")
FASCIA = "59372e"
PANE = glass("28483d")
DARK = glass("323c40")
LAWN = leaf("86a968")
PAVE = pavers("bdb5a6")
BRICK = brick("93503f")


def occupied(face, floor, bay):
    return (face * 7 + floor * 5 + bay * 11 + bay * floor * 3) % 13 < 3


def pane(face, floor, bay, tint=PANE):
    return warm("66776a") if occupied(face, floor, bay) else tint


def lattice(wall, s, width, z, out, h=.92, depth=.16):
    """Concrete balustrade with crossed bars. A plain band far away."""
    m = wall.model
    if not m.detail:
        wall.panel(s, z, width, h, "e5dfd1", out)
        return
    wall.box(s, z + h - .16, width, depth, .16, TRIM, out)
    wall.box(s, z, width, depth, .13, TRIM, out)
    n = max(1, round(width / 1.3))
    w = width / n
    for i in range(n):
        a = s - width / 2 + i * w
        if i:
            wall.panel(a, z + .13, .13, h - .29, TRIM, out + .05)
        lo, hi = z + .12, z + h - .15
        wall.model.quad(wall.pt(a + .06, lo, out), wall.pt(a + .22, lo, out),
                        wall.pt(a + w - .06, hi, out), wall.pt(a + w - .22, hi, out), TRIM)
        wall.model.quad(wall.pt(a + w - .22, lo, out + .02), wall.pt(a + w - .06, lo, out + .02),
                        wall.pt(a + .22, hi, out + .02), wall.pt(a + .06, hi, out + .02), TRIM)


def framed(wall, s, z, w, h, tint, out, rows=0, cols=0):
    """Glazing in a pale raised surround with a keystone."""
    if wall.model.detail:
        wall.panel(s, z - .2, w + .5, h + .42, TRIM, out + .03)
    wall.panel(s, z, w, h, tint, out + .06)
    if wall.model.detail:
        for i in range(1, cols):
            wall.panel(s - w / 2 + w * i / cols, z, .05, h, TRIM, out + .08)
        for i in range(1, rows):
            wall.panel(s, z + h * i / rows, w, .05, TRIM, out + .08)


def corner(wall, s, face, k):
    """Tall and short window in the solid bay at each end."""
    framed(wall, s, H + 1.0, 1.15, 2.55, pane(face, 1, k), .0, 5, 3)
    framed(wall, s, T + 8.55, 1.1, 1.05, pane(face, 2, k), .0, 2, 3)


def bays(wall, start, n, width, face, rear=False):
    """Two verandah floors behind full-height piers."""
    m = wall.model
    for i in range(n + 1):
        s = start + i * width
        wall.box(s, H, .92, .8, TOP - H, CREAM if rear else WHITE, -.32, False)
        if m.detail:
            wall.box(s, H, 1.12, .95, .55, WHITE, -.28)
            wall.box(s, TOP - .62, 1.08, .95, .2, TRIM, -.28)
            wall.box(s, TOP - .19, .42, 1.0, .2, TRIM, .62)
    for i in range(n):
        s = start + (i + .5) * width
        k = i + (8 if start > X else 0)
        clear = width - .92
        wall.box(s, MID, clear, .5, .6, WHITE, -.3)
        wall.box(s, TOP - .4, clear, .5, .4, WHITE, -.3, False)
        lattice(wall, s, clear, MID + .6, -.12)
        if rear:
            # The rear arcade is enclosed in dark green glass.
            wall.panel(s, H + .12, clear, MID - H - .12, pane(face, 1, k), -.4)
            wall.panel(s, MID + .6, clear, TOP - MID - 1., pane(face, 2, k), -.4)
            if m.detail:
                wall.panel(s, H + .12, .07, MID - H - .12, "a9b5a8", -.37)
                wall.panel(s, H + 2.35, clear, .06, "a9b5a8", -.37)
        else:
            lattice(wall, s, clear, H + .05, -.12)
            for floor, z, h in ((1, H + .15, 2.45), (2, MID + .65, 1.75)):
                if m.detail:
                    wall.panel(s, z, 1.75, h + .14, TRIM, -2.46)
                wall.panel(s, z, 1.45, h, pane(face, floor, k, DARK), -2.42)
                if m.detail:
                    wall.panel(s, z, .09, h, TRIM, -2.4)
                    for j in (1, 2):
                        wall.panel(s, z + h * (.35 + .22 * j), 1.45, .05, TRIM, -2.4)


def ground_storey(m):
    m.box(0, 0, T - .3, 2 * X, 2 * Y, 4.1, WHITE, top=SHADE, bottom=False)
    m.box(0, 0, T - .3, 2 * BX, 2 * BY, 4.12, WHITE, top=False, bottom=False)
    front = m.wall((-X, -Y), (X, -Y))
    centre = m.wall((-BX, -BY), (BX, -BY))
    for side in (-1, 1):
        c = X + side * (BX + X) / 2
        for z in ((.75, 1.4, 2.05, 2.7) if m.detail else ()):
            front.panel(c, T + z, X - BX, .055, GROOVE, .015)
        front.box(c, H - .34, X - BX, .26, .3, TRIM, .06)
        for i in range(8):
            s = X + side * (BX + (i + .5) * BAY)
            k = i + (8 if side > 0 else 0)
            front.panel(s, T, 1.35, 2.5, TRIM if m.detail else pane(0, 0, k, DARK), .03)
            if m.detail:
                for u in (-.32, .32):
                    front.panel(s + u, T + 1.15, .44, 1.2, pane(0, 0, k, DARK), .05)
                    front.panel(s + u, T + .2, .44, .75, GROOVE, .05)
                front.box(s + BAY / 2, T + 2.0, .24, .2, .42, metal("3f4240"), .12)
    if m.detail:
        for z in (.75, 1.4, 2.05, 2.7):
            centre.panel(BX, T + z, 2 * BX, .055, GROOVE, .015)
    centre.box(BX, H - .34, 2 * BX + .3, .3, .32, TRIM, .1)
    for i in (-1, 0, 1):
        centre.panel(BX + i * 3.05, T, 1.5, 2.6, pane(4, 0, i + 1, DARK), .04)
        if m.detail:
            centre.panel(BX + i * 3.05, T, .09, 2.6, TRIM, .07)
            centre.panel(BX + i * 3.05, T, 1.5, .85, TRIM, .06)


def wings(m):
    # Verandah back walls. Corner pavilions close each end.
    m.box(0, 0, H, 2 * (X - 2.5), 2 * (Y - 2.5), TOP - H, BACK, top=False, bottom=False)
    for x in (-1, 1):
        for y in (-1, 1):
            m.box(x * (X - END / 2), y * (Y - END / 2), H, END, END, TOP - H,
                  CREAM, top=False, bottom=False)
        # Ceiling of the lower verandah.
        for y in (-1, 1):
            a, b = sorted((x * BX, x * (X - END)))
            m.box((a + b) / 2, y * (Y - 1.4), MID + .1, b - a, 2.2, .4, WHITE)
        m.box(x * (X - 1.4), 0, MID + .1, 2.2, 2 * (Y - END), .4, WHITE)
    walls = m.walls(rectangle(0, 0, 2 * X, 2 * Y))
    for face, wall in enumerate(walls):
        if face in (0, 2):
            bays(wall, END, 8, BAY, face, face == 2)
            bays(wall, X + BX, 8, BAY, face, face == 2)
        else:
            bays(wall, END, 3, (2 * Y - 2 * END) / 3, face)
        corner(wall, END / 2 - .1, face, 1)
        corner(wall, wall.length - END / 2 + .1, face, 5)


def roof(m):
    ex, ey, z, ridge = X + 1.25, Y + 1.25, TOP + .1, T + 14.95
    eaves = rectangle(0, 0, 2 * ex, 2 * ey)
    m.cap(eaves[::-1], TOP, WHITE)
    m.prism(eaves, TOP, TOP + .3, FASCIA, cap=False)
    z = TOP + .3
    r = ex - ey - .6
    a, b, c, d = [(*p, z) for p in eaves]
    p, q = (-r, 0, ridge), (r, 0, ridge)
    m.quad(a, b, q, p, ROOF)
    m.tri(b, c, q, ROOF)
    m.quad(c, d, p, q, ROOF)
    m.tri(d, a, p, ROOF)
    m.beam(p, q, .15, SEAM, 4)
    for e, tip in ((a, p), (d, p), (b, q), (c, q)):
        m.beam(e, tip, .12, SEAM, 4)
    if m.detail:
        for x in (-31, -20, 20, 31):
            for y in (-1, 1):
                m.beam((x, y * ey, z + .02), (x, 0, ridge + .02), .07, SEAM, 4)


def block(m, side):
    """Rendered centrepiece on the Green, repeated on the forecourt."""
    face = 4 if side < 0 else 5
    y = side * BY
    inner = side * 4.4      # parapet returns die into the roof slope
    depth = BY - 4.4
    cy = (y + inner) / 2
    m.box(0, cy, H, 2 * BX, depth, T + 11.0 - H, CREAM, top=False, bottom=False)
    a, b = (-BX, BX) if side < 0 else (BX, -BX)
    wall = m.wall((a, y), (b, y))
    # The middle three bays step forward with their pilasters.
    m.box(0, y + side * .16, H, 10.4, .34, T + 10.9 - H, CREAM, top=False, bottom=False)
    for i in range(4):
        wall.box(BX + (i - 1.5) * 3.05, H, .85, .36, T + 10.2 - H, WHITE, .48)
        if m.detail:
            wall.box(BX + (i - 1.5) * 3.05, H, 1.1, .5, .75, TRIM, .5)
            wall.box(BX + (i - 1.5) * 3.05, T + 9.75, 1.08, .5, .3, TRIM, .5)
            wall.box(BX + (i - 1.5) * 3.05, T + 10.62, .5, .9, .28, TRIM, .85)
    for i in (-1, 0, 1):
        s = BX + i * 3.05
        if side < 0:
            framed(wall, s, H + 1.15, 1.75, 2.75, pane(face, 1, i + 1), .34, 6, 4)
            lattice(wall, s, 2.1, H + .2, .4, .72, .1)
        else:
            wall.panel(s, H + .55, 1.75, 3.25, pane(face, 1, i + 1), .4)
            if m.detail:
                wall.panel(s, H + .55, .08, 3.25, TRIM, .43)
                wall.panel(s, H + 2.9, 1.75, .08, TRIM, .43)
        lattice(wall, s, 2.1, T + 7.85, .4, .72, .1)
        framed(wall, s, T + 8.85, 1.45, .95, pane(face, 2, i + 1), .34, 2, 3)
    for i, s in enumerate((1.6, 2 * BX - 1.6)):
        framed(wall, s, H + 1.0, 1.35, 2.75, pane(face, 1, i + 4), 0, 6, 3)
        framed(wall, s, T + 8.75, 1.15, 1.0, pane(face, 2, i + 4), 0, 2, 3)
    # One stacked pair of windows on each return.
    for x in (-1, 1):
        ends = [(x * BX, side * Y), (x * BX, y)]
        ret = m.wall(*(ends if x * side > 0 else ends[::-1]))
        framed(ret, ret.length / 2, H + 1.0, 1.05, 2.75, pane(face, 1, x + 7), 0, 6, 3)
        framed(ret, ret.length / 2, T + 8.75, 1.0, 1.0, pane(face, 2, x + 7), 0, 2, 3)
    # Deep cornice, plain attic and flat roof.
    out = BY + .9
    m.box(0, side * (out + 4.4) / 2, T + 10.9, 2 * BX + 1.0, out - 4.4, .4, TRIM, top=SHADE)
    m.box(0, side * (out + .1), T + 10.9, 11.2, .7, .42, TRIM)
    m.box(0, cy, T + 11.3, 2 * BX - .1, depth, .95, WHITE, top=TRIM, bottom=False)
    m.box(0, y + side * .15, T + 11.3, 10.6, .5, 1.05, WHITE, top=TRIM, bottom=False)
    hollow = rectangle(0, cy - side * .2, 2 * BX - 1.3, depth - 1.1)
    outer = rectangle(0, cy - side * .1, 2 * BX - .6, depth - .3)
    m.prism(outer, T + 12.25, T + 13.1, WHITE, cap=False)
    m.cap(outer, T + 13.1, TRIM, [hollow])
    m.sides(hollow[::-1], T + 12.3, hollow[::-1], T + 13.1, SHADE)
    m.cap(hollow, T + 12.3, "aaa69c")
    if m.detail:
        m.box(0, y + side * .02, T + 12.98, 2 * BX - .3, .4, .14, TRIM)


def flagpole(m):
    m.column(0, -8.2, T + 12.3, .3, .9, TRIM, 8)
    m.column(0, -8.2, T + 13.1, .13, 5.9, TRIM, 8 if m.detail else 5, .075)
    if m.detail:
        m.dome(0, -8.2, T + 19.0, .15, .15, TRIM, 8, 3)


def hillside(m):
    """Terrace, bank and forecourt take up the climb of the site.

    The ends stay tight to the walls because small pavilions stand beside them.
    """
    x, g = 46.5, .03
    f0, f1, r1, r2 = -17.6, -15.6, 17.8, 24.6
    m.quad((-x, f1, T), (x, f1, T), (x, -Y, T), (-x, -Y, T), PAVE)
    m.quad((-x, Y, H), (x, Y, H), (x, r1, H), (-x, r1, H), PAVE)
    m.quad((x, r1, H), (-x, r1, H), (-x, r2, g), (x, r2, g), LAWN)
    m.quad((-x, f0, g), (x, f0, g), (x, f1, T), (-x, f1, T), LAWN)
    # Side paths climb between the terrace and the forecourt.
    for s in (-1, 1):
        path = [(s*X, -Y, T), (s*x, -Y, T), (s*x, Y, H), (s*X, Y, H)]
        m.quad(*(path if s > 0 else path[::-1]), PAVE)
        profile = [(f0, 0), (r2, 0), (r1, H), (Y, H), (-Y, T), (f1, T)]
        for i in range(1, len(profile) - 1):
            tri = [(s*x, *profile[k]) for k in (0, i, i + 1)]
            m.tri(*(tri if s > 0 else tri[::-1]), SHADE)
    front = m.wall((-x, f1), (x, f1))
    for s in (-1, 1):
        c = x + s * (16.6 + x) / 2
        lattice(front, c, x - 16.6, T, 0)
        if m.detail:
            for i in range(9):
                front.box(x + s * (16.6 + i * (x - 16.6) / 8), T, .4, .4, 1.05, TRIM)
    # Old brick wall on the north half, clipped hedge on the south.
    m.box(31.5, f0 + .1, 0, 29.8, .4, 1.0, BRICK, bottom=False)
    m.box(-31.5, f0 + .1, 0, 29.8, .9, 1.0, leaf("4c6d38"), bottom=False)


def grand_stair(m):
    """White retaining wall with two flights falling toward the middle."""
    back, face, w = -17.2, -19.6, 16.6
    low, foot, head = .48, 5.8, 11.8
    m.box(0, (back - 15.4) / 2, 0, 2 * w, 1.8, T, WHITE, top=PAVE, bottom=False)
    wall = m.wall((-w, back), (w, back))
    wall.box(w, T - .28, 2 * head, .2, .26, TRIM, .04)
    lattice(wall, w, 2 * head, T, -.1)
    # A blank panel where the building's name is displayed.
    wall.panel(w, .95, 7.6, .75, "e4dfd2", .03)
    if m.detail:
        for z in (.85, 1.35, 1.85):
            for s in (-1, 1):
                wall.panel(w + s * 7.8, z, 7.6, .05, GROOVE, .02)
    m.box(0, (back + face) / 2, 0, 2 * foot, back - face, low, BRICK, bottom=False)
    out = m.wall((-w, face), (w, face))
    for s in (-1, 1):
        cx = s * (head + w) / 2
        m.box(cx, (back + face) / 2, 0, w - head, back - face, T, WHITE, top=PAVE, bottom=False)
        lattice(out, w + cx, w - head, T, -.1)
        side = m.wall(*(((w, face), (w, -15.6)) if s > 0 else ((-w, -15.6), (-w, face))))
        lattice(side, side.length / 2, side.length, T, -.1)
        n = 12 if m.detail else 4
        for i in range(n):
            d = (head - foot) / n
            m.box(s * (foot + (i + .5) * d), (back + face) / 2 + .15, 0, d, back - face - .3,
                  low + (T - low) * (i + 1) / (n + 1), "c9c4b9", bottom=False)
        # The solid cheek and handrail follow the flight.
        a, b = (foot, head) if s > 0 else (-head, -foot)
        za, zb = (low, T) if s > 0 else (T, low)
        for y, flip in ((face, False), (face + .28, True)):
            q = [(a, y, 0), (b, y, 0), (b, y, zb + .3), (a, y, za + .3)]
            m.quad(*(q[::-1] if flip else q), WHITE)
        m.quad((a, face, za + .3), (b, face, zb + .3), (b, face + .28, zb + .3),
               (a, face + .28, za + .3), TRIM)
        m.beam((a, face + .14, za + .92), (b, face + .14, zb + .92), .11, TRIM, 4)
        if m.detail:
            for i in range(6):
                u, v = i / 6, (i + 1) / 6
                xa, xb = a + (b - a) * u, a + (b - a) * v
                la, lb = za + (zb - za) * u, za + (zb - za) * v
                m.beam((xa, face + .14, la + .3), (xb, face + .14, lb + .86), .055, TRIM, 4)
                m.beam((xa, face + .14, la + .86), (xb, face + .14, lb + .3), .055, TRIM, 4)
        for x in (foot, head, w):
            top = low if x == foot else T
            m.box(s * x, face + .14, 0, .46, .46, top + 1.15, TRIM, bottom=False)
    for i in range(3):
        m.box(0, face - .55 - i * .9, 0, 19 + i * 1.6, 1.1, low - .15 * (i + 1) + .02, BRICK,
              bottom=False)


def forecourt(m):
    for i in range(3):
        m.box(0, BY + .9 + i * .42, H, 11.4 + i * .8, 1.0, .45 - i * .15, "c9c4b9", bottom=False)
    for x, h in ((-39, 8), (-24, 7.2), (25, 7.6), (40, 8.4)):
        m.tree(x, 16.2, H, h, "oak")


def lamps(m):
    for i in range(8):
        for s in (-1, 1):
            if i % 2:
                m.light(s * (BX + i * BAY), -Y - .5, T + 2.2, 3.6, "ffcf94")
    for x in (-5, 5):
        m.light(x, -BY - 1, T + 2.3, 4.6, "ffd29b")
        m.light(x, BY + 1.4, H + 2.4, 4.6, "ffd29b")


def build(m):
    hillside(m)
    ground_storey(m)
    wings(m)
    roof(m)
    block(m, -1)
    block(m, 1)
    flagpole(m)
    grand_stair(m)
    forecourt(m)
    lamps(m)
