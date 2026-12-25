"""Members Grandstand, Mahalaxmi Racecourse. The track (north) is on negative Y,
so local -X is the east end."""

from art import clay, glass, metal, turf, warm

PLACE = dict(
    name="Mahalaxmi Racecourse Grandstand",
    at=[72.81849758, 18.98105319],
    angle=188.36,
    view=[0, -2, 8, 19.2, 64, 152],
    replace=[[(-30.41, -7.69), (-25.18, -7.69), (-25.18, -11.21),
              (30.41, -11.21), (30.41, 11.21), (-30.41, 11.21)]],
    lot=dict(ground=[-33, -19, 33, 13.5], surface="plaza"),
)

WHITE = "f1eee4"
WALL = "e4dfd1"
SHADE = "cfc9ba"
GREEN = "2f5a49"
TILE = clay("b5623f")
SHEET = metal("7b8580")
WOOD = "5b3a2b"
DARK = glass("33434a")
ROOM = warm("8f8064")

L, R, REAR = -30.41, 30.41, 11.21
TOWER = -25.18            # inner edge of the recessed east bay
POST = -7.69              # front line of posts and of the east bay
BACK = 1.2                # wall behind the seats
FLOORS = (1.5, 5.9, 10.1)
EAVE, PAVILION, TOP = 15.6, 18.0, 20.6
POSTS = [TOWER + 0.3 + i * 6.2 for i in range(9)] + [R - 0.3]


def hip(m, x0, x1, y0, y1, z, top, tint, square=False):
    """Hipped roof with a flat soffit; the ridge follows the longer side.
    `square` ends the ridge upright at x0, against a pavilion."""
    w, d = x1 - x0, y1 - y0
    k = min(w, d) / 2
    a, b, c, e = (x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)
    if w >= d:
        p, q = (x0 + (0 if square else k), (y0 + y1) / 2, top), (x1 - k, (y0 + y1) / 2, top)
        m.quad(a, b, q, p, tint)
        m.quad(c, e, p, q, tint)
        m.tri(b, c, q, tint)
        m.tri(e, a, p, tint)
    else:
        p, q = ((x0 + x1) / 2, y0 + k, top), ((x0 + x1) / 2, y1 - k, top)
        m.tri(a, b, p, tint)
        m.quad(b, c, q, p, tint)
        m.tri(c, e, q, tint)
        m.quad(e, a, p, q, tint)
    m.quad(e, c, b, a, WHITE)
    if m.detail:
        m.beam(p, q, 0.13, "9c5135", 4)
        for u, v in ((a, p), (e, p if w >= d else q), (b, q if w >= d else p), (c, q)):
            m.beam(u, v, 0.1, "9c5135", 4)


def slope(m, x0, x1, ya, za, yb, zb, thick, top, under):
    """Sheet falling from the back (yb) to the front (ya)."""
    m.quad((x0, ya, za), (x1, ya, za), (x1, yb, zb), (x0, yb, zb), top)
    m.quad((x0, yb, zb - thick), (x1, yb, zb - thick),
           (x1, ya, za - thick), (x0, ya, za - thick), under)
    m.quad((x0, ya, za - thick), (x1, ya, za - thick), (x1, ya, za), (x0, ya, za), GREEN)
    m.quad((x0, yb, zb - thick), (x0, ya, za - thick), (x0, ya, za), (x0, yb, zb), GREEN)
    m.quad((x1, ya, za - thick), (x1, yb, zb - thick), (x1, yb, zb), (x1, ya, za), GREEN)


def body(m):
    # Rear block of closed rooms behind the seating.
    m.box(0, (BACK + REAR) / 2, 0, R - L, REAR - BACK, EAVE - 0.6, WALL, top=False, bottom=False)
    # East bay, recessed from the canopy line, and the west end wall.
    m.box((L + TOWER) / 2, (POST + BACK) / 2, 0, TOWER - L, BACK - POST, 5.6, WHITE)
    m.box(L + 0.2, (POST + BACK) / 2, 5.6, 0.4, BACK - POST, 8.9, WHITE, top=False)
    # The west end of the decks is open above a parapet, with a middle post.
    for z in (0,) + FLOORS[1:]:
        m.box(R - 0.2, (POST + BACK) / 2, z, 0.4, BACK - POST, 2.6 if z == 0 else 1.9, WHITE)
    m.box(R - 0.25, -3.2, 2.6, 0.45, 0.5, 11.8, WHITE, top=False, bottom=False)
    # Seating base with its raised terrace.
    m.box((TOWER + R) / 2, (-10.6 + BACK) / 2, 0, R - TOWER, BACK + 10.6, FLOORS[0], SHADE)


def east_bay(m):
    x, w = (L + TOWER) / 2, TOWER - L
    for z in FLOORS[1:]:
        m.box(x, (POST + BACK) / 2, z - 0.3, w - 0.1, BACK - POST, 0.3, WHITE)
        m.box(x, POST + 0.12, z, w - 0.1, 0.24, 1.15, WHITE)
        m.box(TOWER - 0.25, POST + 0.25, z, 0.5, 0.5, 4.2, WHITE, top=False)
        m.box(L + 0.25, POST + 0.25, z, 0.5, 0.5, 4.2, WHITE, top=False)
    # The top room is glazed, and occupied on race nights.
    m.box(x, POST + 0.2, 11.25, w - 1, 0.1, 2.1, ROOM, top=False)
    m.box(x, POST + 0.12, 13.35, w - 0.1, 0.24, 1.1, WHITE)
    slope(m, L - 0.3, TOWER, POST - 1, 14.45, BACK, 14.95, 0.16, SHEET, WHITE)
    m.box(x, POST - 0.04, 2.2, 1.5, 0.08, 2.3, DARK, top=False)


def seating(m):
    x, w = (TOWER + R) / 2, R - TOWER
    # (floor, front edge, step tint)
    for level, (z, front) in enumerate(zip(FLOORS, (-9.2, -10.5, -10.5))):
        if level:
            m.box(x, (front + BACK) / 2, z - 0.35, w, BACK - front, 0.35, WHITE)
            m.box(x, front - 0.06, z - 0.55, w + 0.1, 0.24, 0.75, WHITE)
        steps = 6 if m.detail else 3
        run = (BACK - 2.4 - (front + 1.1)) / steps
        for i in range(steps):
            y = front + 1.1 + run * i
            h = 1.5 * (i + 1) / steps
            m.box(x, y + run / 2, z, w - 0.8, run, h, SHADE, bottom=False)
            if m.detail:  # timber pews, broken by aisles at the posts
                for a, b in zip(POSTS, POSTS[1:]):
                    m.box((a + b) / 2, y + run * 0.62, z + h, b - a - 1.1, 0.12, 0.62, WOOD, bottom=False)
            else:
                m.box(x, y + run * 0.6, z + h, w - 2, 0.2, 0.62, WOOD, bottom=False)
        m.box(x, BACK - 1.2, z, w - 0.8, 2.4, 1.5, SHADE, bottom=False)
    for px in POSTS:
        for a, b in ((FLOORS[0], FLOORS[1] - 0.35), (FLOORS[1], FLOORS[2] - 0.35), (FLOORS[2], 14.3)):
            m.box(px, POST + 0.25, a, 0.55, 0.5, b - a, WHITE, top=False, bottom=False)


def balconies(m):
    x, w = (TOWER + R) / 2, R - TOWER
    for z in FLOORS[1:]:
        y = -10.5
        m.box(x, y, z + 1.02, w, 0.16, 0.12, WHITE)
        for px in (TOWER + 0.08, R - 0.08):
            m.box(px, (y + POST) / 2, z + 0.2, 0.16, POST - y, 0.94, WHITE)
        for a, b in zip(POSTS, POSTS[1:]):
            c = (a + b) / 2
            # Solid panel in the middle, pierced white lattice on both sides.
            m.box(c, y, z + 0.2, 2.6, 0.12, 0.82, WHITE, top=False, bottom=False)
            if m.detail:
                for s in (-1, 1):
                    n = 2
                    u = (b - a - 2.6) / 2 / n
                    for i in range(n):
                        p = c + s * (1.3 + u * i)
                        q = p + s * u
                        for za, zb in ((0.2, 1.02), (1.02, 0.2)):
                            m.beam((p, y, z + za), (q, y, z + zb), 0.045, WHITE, 3)
                        m.box(q, y, z + 0.2, 0.1, 0.12, 0.82, WHITE, top=False, bottom=False)
            else:
                m.box(c, y, z + 0.45, b - a, 0.08, 0.22, WHITE)
    # Green sheet awning below the upper balcony.
    slope(m, TOWER, R, -11.15, 9.25, -10.5, 9.6, 0.08, GREEN, GREEN)
    # Race-night globes along the lower balcony.
    for i in range(12):
        gx = TOWER + 1.2 + i * 4.8
        if m.detail:
            m.box(gx, -10.72, 6.9, 0.07, 0.07, 0.65, WHITE, top=False)
        m.box(gx, -10.72, 7.5, 0.3, 0.3, 0.3, warm("fff4d8"))
    for i in range(4):
        m.light(-19 + i * 14, -11.6, 7.4, 6.5, "fff0d2")


def back_wall(m):
    """Doors and rooms seen behind the seats. The same rooms glow at both scales."""
    wall = m.wall((TOWER, BACK), (R, BACK))
    lit = {(0, 6), (1, 0), (1, 5), (1, 6), (2, 0), (2, 3)}
    for level, z in enumerate(FLOORS):
        base = z + 1.5
        for i, (a, b) in enumerate(zip(POSTS, POSTS[1:])):
            s, tint = (a + b) / 2 - TOWER, ROOM if (level, i) in lit else DARK
            if level == 0:
                if m.detail and i % 2 == 0:
                    for d in (-1, 1):
                        wall.arch(s + d * 1.1, base, 1.3, 2.3, tint, 0.05, 6)
                else:
                    wall.panel(s, base, 1.4 if i % 2 else 3.4, 2.2, tint)
            elif i % 3 != 1:
                wall.panel(s, base + 0.2, 4.2, 1.7, tint)
        if m.detail:
            wall.panel(wall.length / 2, base + 2.42, wall.length - 0.6, 0.1, GREEN, 0.03)


def canopy(m):
    slope(m, TOWER - 0.1, R + 0.5, -11.21, 14.2, BACK + 0.6, 15.5, 0.14, SHEET, WHITE)
    if m.detail:
        for px in POSTS:
            m.beam((px, POST, 13.1), (px, -10.9, 14.0), 0.08, GREEN, 4)
            m.beam((px, POST, 13.1), (px, BACK, 15.0), 0.08, GREEN, 4)
        # Lattice lighting girder along the canopy edge.
        for z in (14.0, 13.55):
            m.beam((TOWER, -10.9, z), (R, -10.9, z), 0.045, GREEN, 3)
        n = 36
        for i in range(n):
            a = TOWER + (R - TOWER) * i / n
            b = TOWER + (R - TOWER) * (i + 1) / n
            z0, z1 = (13.55, 14.0) if i % 2 else (14.0, 13.55)
            m.beam((a, -10.9, z0), (b, -10.9, z1), 0.03, GREEN, 3)
        for i in range(1, 28):
            sx = TOWER + 2 * i
            m.beam((sx, -11.1, 14.24), (sx, BACK + 0.5, 15.52), 0.035, "69736e", 3)


def roofs(m):
    m.box(0, (BACK + REAR) / 2, EAVE - 0.6, R - L, REAR - BACK, 0.6, WHITE, bottom=False)
    hip(m, L + 9.7, R + 0.8, BACK - 0.6, REAR + 0.8, EAVE, 18.3, TILE, True)
    # East pavilion sits flush on the end walls. The west one is set in and back.
    for x0, x1, y0, y1 in ((L, L + 9.8, BACK, REAR), (R - 12, R - 2.4, 3.0, 10.9)):
        x, y, w, d = (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0
        m.box(x, y, EAVE - 0.6, w, d, PAVILION - EAVE + 0.6, WHITE, top=False, bottom=False)
        if x0 == L:  # open framed front
            m.box(x, y0 - 0.02, 16.3, w - 0.9, 0.08, 1.45, DARK, top=False)
            m.box(x, y0 - 0.06, 16.95, w - 0.9, 0.1, 0.16, WHITE)
            m.box(x, y0 - 0.06, 16.3, 0.22, 0.1, 1.45, WHITE)
        else:
            for i in range(4):
                m.box(x0 + w * (i + 0.5) / 4, y0 - 0.02, 17.1, 1.4, 0.08, 0.65, DARK, top=False)
        side = x0 - 0.02 if x0 == L else x1 + 0.02
        for i in range(3):
            m.box(side, y0 + d * (i + 1) / 4, 16.6, 0.08, 1.4, 1.1, DARK, top=False)
        hip(m, x0 - 0.9, x1 + 0.9, y0 - 0.9, y1 + 0.9, PAVILION, TOP, TILE)
        if m.detail:  # rafter ends below the eaves
            for i in range(12):
                px = x0 + w * i / 11
                for py in (y0 - 0.45, y1 + 0.45):
                    m.box(px, py, PAVILION - 0.19, 0.14, 0.8, 0.18, GREEN)


def ends(m):
    """End elevations: green string courses, tall slots and an arched door."""
    east = m.wall((L, REAR), (L, POST))
    west = m.wall((R, BACK), (R, REAR))
    for wall, flip in ((east, False), (west, True)):
        for z in (5.7, 9.9):
            wall.panel(wall.length / 2, z, wall.length, 0.2, GREEN, 0.04)
        for d in (3.0, 7.4):
            s = wall.length - d if flip else d
            wall.arch(s, 1.1, 1.1, 3.1, DARK, 0.05, 6 if m.detail else 3)
            for z in (6.7, 10.9):
                wall.panel(s, z, 0.95, 2.3, DARK)
                if m.detail:
                    wall.panel(s, z - 0.16, 1.25, 0.14, WHITE, 0.07)


def south(m):
    """Paddock side. Regular bays are an estimate; no clear photo was found."""
    wall = m.wall((R, REAR), (L, REAR))
    n = 12
    lit = {(1, 2), (1, 7), (2, 4), (2, 10), (3, 1), (3, 8)}
    for i in range(n):
        s = wall.length * (i + 0.5) / n
        wall.arch(s, 0.1, 2.3, 3.6, DARK, 0.05, 8 if m.detail else 3)
        for level, z in enumerate((6.6, 10.8), 1):
            tint = ROOM if (level, i) in lit or (level + 2, i) in lit else DARK
            for d in (-1, 1):
                wall.panel(s + d * 0.95, z, 1.15, 2.0, tint)
                if m.detail:
                    wall.panel(s + d * 0.95, z - 0.15, 1.4, 0.13, WHITE, 0.07)
        if m.detail:
            wall.box(s + wall.length / n / 2 - 0.2, 0, 0.3, 0.16, 15, WHITE, 0.06) if i < n - 1 else None
    for z in (5.0, 9.6, 13.9):
        wall.panel(wall.length / 2, z, wall.length, 0.2, GREEN, 0.04)


def terrace(m):
    """Balustraded terrace with paired flights down to the members' lawn."""
    front = -13.6
    m.box((TOWER + R) / 2, (front - 10.6) / 2, 0, R - TOWER, -10.6 - front, 0.95, "d8d0bf")
    flights = [POSTS[i] + 3.1 for i in (1, 3, 5, 7)]
    for f in flights:
        for i in range(5):
            m.box(f, front - 0.19 - 0.38 * i, 0, 2.4, 0.38, 0.95 - 0.19 * (i + 1) + 0.02, WHITE)
        for d in (-1.35, 1.35):
            m.quad(*[(f + d - 0.15, y, z) for y, z in ((front, 0), (front - 2.1, 0), (front - 2.1, 0.5), (front, 1.9))][::-1], WHITE)
            m.quad(*[(f + d + 0.15, y, z) for y, z in ((front, 0), (front - 2.1, 0), (front - 2.1, 0.5), (front, 1.9))], WHITE)
            m.quad((f + d - 0.15, front - 2.1, 0.5), (f + d + 0.15, front - 2.1, 0.5),
                   (f + d + 0.15, front, 1.9), (f + d - 0.15, front, 1.9), GREEN)
            m.quad((f + d - 0.15, front - 2.1, 0), (f + d + 0.15, front - 2.1, 0),
                   (f + d + 0.15, front - 2.1, 0.5), (f + d - 0.15, front - 2.1, 0.5), WHITE)
    stops = [TOWER] + [v for f in flights for v in (f - 1.35, f + 1.35)] + [R]
    for a, b in zip(stops[::2], stops[1::2]):
        c, w = (a + b) / 2, b - a
        m.box(c, front + 0.14, 1.78, w, 0.28, 0.14, GREEN)
        for px in (a + 0.2, b - 0.2):
            m.box(px, front + 0.14, 0.95, 0.4, 0.34, 1.05, WHITE)
            if m.detail:
                m.ellipsoid(px, front + 0.14, 2.24, 0.25, 0.25, 0.25, GREEN, 6, 4)
        if m.detail:
            n = max(2, int(w / 0.62))
            for i in range(n):
                m.column(a + 0.45 + (w - 0.9) * (i + 0.5) / n, front + 0.14, 0.95, 0.11, 0.83, WHITE, 4, cap=False)
        else:
            m.box(c, front + 0.14, 1.2, w, 0.1, 0.3, WHITE)
    # Side steps of the recessed east bay.
    m.box((L + TOWER) / 2, -8.6, 0, TOWER - L, 1.8, 0.7, SHADE)


def grounds(m):
    m.cap([(-33, -19), (33, -19), (33, -15.9), (-33, -15.9)], 0.06, turf("6f8f4b"))
    m.cap([(-33, -15.9), (33, -15.9), (33, 13.5), (-33, 13.5)], 0.05, "c9bda6")


def build(m):
    body(m)
    east_bay(m)
    seating(m)
    balconies(m)
    back_wall(m)
    canopy(m)
    roofs(m)
    ends(m)
    south(m)
    terrace(m)
    grounds(m)
