"""Children's Museum Singapore, 23-B Coleman Street. The street is on the negative Y side."""

from math import cos, pi, sin
from art import clay, clear_glass, glass, metal, warm

PLACE = dict(
    name="Children's Museum Singapore",
    at=[103.84868995, 1.2928555],
    group="attraction",
    angle=124.07,
    view=[0, -1, 5.6, 20.35, 66, -98],
    detail=60,
    replace=[[[-10.3, -16.3], [10.3, -16.3], [10.3, 8.9], [1.6, 8.9], [1.6, 16.3], [-10.3, 16.3]]],
    lot=dict(
        ground=[[-11.3, -17.4], [11.3, -17.4], [11.3, 9.6], [2.3, 9.6], [2.3, 16.8], [-11.3, 16.8]],
        surface="plaza",
    ),
)

WALL = "f1eee6"
TRIM = "fffdf7"
SHADE = "d9d5cc"
TILE = clay("bd5a36")
RIDGE = clay("a94c2e")
PAVING = "8d948f"
DARK = glass("37444d")
STEEL = metal("8c949a")

MAGENTA, GREEN, RED = "9a2272", "359a45", "cf2747"
ORANGE, TEAL = "e58b2d", "1f9ba6"

# Eaves follow the published roof outline. Walls stand inside them.
WALLS = [(-9.5, -15.5), (9.5, -15.5), (9.5, 8.05), (0.8, 8.05), (0.8, 15.5), (-9.5, 15.5)]
EAVES = [(-10.35, -16.4), (-3.1, -16.4), (-3.1, -15.4), (3.1, -15.4), (3.1, -16.4), (10.35, -16.4),
         (10.35, 8.95), (1.65, 8.95), (1.65, 16.4), (-10.35, 16.4)]
FLOOR, EAVE, PITCH = 4.2, 8.75, 0.45
LOGGIA = -12.9
BAY = -15.85


def shade(color, k):
    return "".join(f"{round(int(color[i:i+2], 16)*k):02x}" for i in (0, 2, 4))


def segment(m, face, s, z, w, h, rise, tint, out):
    """A panel with a shallow arched head. `h` includes the rise."""
    face.panel(s, z, w, h - rise, tint, out)
    n = 8 if m.detail else 4
    base = face.pt(s, z + h - rise, out)
    pts = [face.pt(s + w/2*cos(pi*i/n), z + h - rise + rise*sin(pi*i/n), out) for i in range(n + 1)]
    for a, b in zip(pts, pts[1:]):
        m.tri(base, a, b, tint)


def louvres(m, face, s, z, w, h, color, out):
    if m.detail:
        n = round(h/.3)
        for i in range(1, n):
            face.panel(s, z + h*i/n, w - .1, .055, shade(color, .72), out + .025)


def leaf(m, face, s, z, w, h, color, side):
    """An open shutter, hinged at `s` and folded away from the opening."""
    a, b = face.pt(s, z, .16), face.pt(s + side*w*.8, z, .5)
    c, d = (*b[:2], z + h), (*a[:2], z + h)
    m.quad(*((a, b, c, d) if side > 0 else (b, a, d, c)), color)
    m.quad(*((b, a, d, c) if side > 0 else (a, b, c, d)), shade(color, .8))


def casement(m, face, s, z, w, h, rise, color, lit):
    """An arched upper window. Pictures shown in the real panes are left out."""
    segment(m, face, s, z - .12, w + .42, h + .36, rise + .1, TRIM, .07)
    segment(m, face, s, z, w, h, rise, color, .11)
    pane = warm("b7a88f") if lit else DARK
    for side in (-1, 1):
        face.panel(s + side*w*.24, z + .1, w*.4, h - rise - .2, pane, .15)
        leaf(m, face, s + side*(w/2 - .04), z + .04, w*.42, h - rise - .08, color, side)
    if m.detail:
        for i in range(-1, 2):
            t = i*w*.27
            face.panel(s + t, z + h - rise + .04, w*.21, rise*(.72 if i == 0 else .46), DARK, .15)


def triple(m, face, s, z, h, arched, color, lit):
    """A wide shuttered opening between two narrow ones."""
    for t, w, tall in ((-1.62, .62, h - .3), (0, 1.86, h), (1.62, .62, h - .3)):
        rise = .0
        if arched:
            rise = .5 if t == 0 else .28
            segment(m, face, s + t, z - .1, w + .3, tall + .26, rise + .06, TRIM, .07)
            segment(m, face, s + t, z, w, tall, rise, color, .11)
        else:
            face.panel(s + t, z - .1, w + .3, tall + .25, TRIM, .07)
            face.panel(s + t, z, w, tall, color, .11)
        if t == 0 and lit:
            face.panel(s, z + .1, .88, tall - rise - .2, warm("b7a88f"), .16)
        else:
            louvres(m, face, s + t, z + .08, w, tall - rise - .1, color, .115)
        if m.detail and t == 0 and not lit:
            face.panel(s, z, .06, tall - rise, shade(color, .6), .15)


def sloped(m, points, tint):
    for b, c in zip(points[1:], points[2:]):
        m.tri(points[0], b, c, tint)


def hip(m, w, s, e, n, z, k):
    """Hipped roof with its ridge along Y."""
    r = (e - w)/2
    x, top = (w + e)/2, z + r*k
    a, b = (x, s + r, top), (x, n - r, top)
    m.tri((w, s, z), (e, s, z), a, TILE)
    m.tri((e, n, z), (w, n, z), b, TILE)
    m.quad((e, s, z), (e, n, z), b, a, TILE)
    m.quad((w, n, z), (w, s, z), a, b, TILE)
    if m.detail:
        for p, q in ((a, b), ((w, s, z), a), ((e, s, z), a), ((e, n, z), b), ((w, n, z), b)):
            m.beam(p, q, .11, RIDGE, 4)


def raised(m, w, s, e, n, z, top, over, k):
    """The upper roof tier, on a low pale wall."""
    m.box((w + e)/2, (s + n)/2, z, e - w, n - s, top - z, WALL, top=False, bottom=False)
    w, s, e, n = w - over, s - over, e + over, n + over
    m.box((w + e)/2, (s + n)/2, top, e - w, n - s, .17, TRIM, top=False)
    hip(m, w, s, e, n, top + .17, k)


def roof(m):
    m.prism(EAVES, EAVE - .2, EAVE, TRIM, cap=False, bottom=True)
    up = EAVE + 5*PITCH
    b = 3.95
    west, east, south = -10.35, 10.35, -16.4
    sloped(m, [(west, 8.95, EAVE), (west, south, EAVE), (-5.35, -11.4, up), (-5.35, b, up)], TILE)
    sloped(m, [(east, south, EAVE), (east, 8.95, EAVE), (5.35, b, up), (5.35, -11.4, up)], TILE)
    sloped(m, [(east, 8.95, EAVE), (1.65, 8.95, EAVE), (-3.35, b, up), (5.35, b, up)], TILE)
    # The street slope opens around the gable, whose own small roof meets it in two valleys.
    low = EAVE + 1.9*PITCH
    sloped(m, [(west, south, EAVE), (-3.1, south, EAVE), (-3.1, -14.5, low), (-5.35, -11.4, up)], TILE)
    m.tri((-3.1, -14.5, low), (0, -11.4, up), (-5.35, -11.4, up), TILE)
    sloped(m, [(3.1, south, EAVE), (east, south, EAVE), (5.35, -11.4, up), (3.1, -14.5, low)], TILE)
    m.tri((3.1, -14.5, low), (5.35, -11.4, up), (0, -11.4, up), TILE)
    m.quad((-3.1, -15.4, low), (0, -15.4, up), (0, -11.4, up), (-3.1, -14.5, low), TILE)
    m.quad((0, -15.4, up), (3.1, -15.4, low), (3.1, -14.5, low), (0, -11.4, up), TILE)
    # Rear wing.
    x, peak = -4.35, EAVE + 6*PITCH
    sloped(m, [(west, 16.4, EAVE), (west, 8.95, EAVE), (-5.35, b, up), (x, b, peak), (x, 10.4, peak)], TILE)
    sloped(m, [(1.65, 8.95, EAVE), (1.65, 16.4, EAVE), (x, 10.4, peak), (x, b, peak), (-3.35, b, up)], TILE)
    m.tri((1.65, 16.4, EAVE), (west, 16.4, EAVE), (x, 10.4, peak), TILE)
    raised(m, -5.3, -11.35, 5.3, 3.9, up - .15, up + .5, .65, .36)
    raised(m, -7.1, 6.4, -1.6, 13.1, up - 1.6, up + .1, .55, .36)
    if m.detail:
        for p, q in (((west, south, EAVE), (-5.35, -11.4, up)), ((east, south, EAVE), (5.35, -11.4, up)),
                     ((east, 8.95, EAVE), (5.35, b, up)), ((west, 16.4, EAVE), (-6.8, 12.85, EAVE + 3.55*PITCH)),
                     ((1.65, 16.4, EAVE), (-1.9, 12.85, EAVE + 3.55*PITCH))):
            m.beam(p, q, .11, RIDGE, 4)
        for face in m.walls(WALLS):
            n = max(2, round(face.length/1.05))
            for i in range(n):
                s = face.length*(i + .5)/n
                x, y = face.xy(s)
                if abs(x) < 3.5 and y < -15:
                    continue
                face.box(s, EAVE - .42, .13, .72, .24, TRIM, .38)


def arcade(m):
    """Three open arches between the entrance piers."""
    top, n = FLOOR, 10 if m.detail else 5
    for x, w, spring in ((-2.02, 1.3, 2.75), (0, 2.1, 2.5), (2.02, 1.3, 2.75)):
        r = w/2
        pts = [(x - r*cos(pi*i/n), spring + r*sin(pi*i/n)) for i in range(n + 1)]
        for (a, za), (b, zb) in zip(pts, pts[1:]):
            m.quad((a, BAY, za), (b, BAY, zb), (b, BAY, top), (a, BAY, top), WALL)
            m.quad((a, BAY + .4, za), (b, BAY + .4, zb), (b, BAY, zb), (a, BAY, za), SHADE)
        if m.detail:
            for (a, za), (b, zb) in zip(pts, pts[1:]):
                m.beam((a, BAY - .02, za), (b, BAY - .02, zb), .075, TRIM, 4)
    for x in (-1.21, 1.21):
        m.box(x, BAY + .2, 2.5, .34, .4, top - 2.5, WALL, top=False)
        m.box(x, BAY + .2, 2.4, .52, .52, .14, TRIM)
        m.column(x, BAY + .2, .5, .17, 1.9, TRIM, 10 if m.detail else 6, cap=False)
        m.box(x, BAY + .2, 0, .52, .52, .55, TRIM)
    for x in (-2.78, 2.78):
        m.box(x, BAY + .2, 0, .24, .4, top, WALL, top=False)


def ground_floor(m):
    ring = [(-9.5, LOGGIA), (9.5, LOGGIA)] + WALLS[2:]
    m.prism(ring, 0, FLOOR, WALL, cap=False)
    m.box(0, (-15.5 + LOGGIA)/2, 0, 19, 2.6, .24, "b9b5aa")
    back = m.wall((-9.5, LOGGIA), (9.5, LOGGIA))
    for x in (-9.1, -6.2, -3.3, 3.3, 6.2, 9.1):
        y = -15.15 if abs(x) > 4 else -15.45
        m.box(x, y, 0, 1.06, 1.06, .95, TRIM)
        m.box(x, y, .95, .74, .74, FLOOR - .95, WALL, top=False)
        if m.detail:
            m.box(x, y, FLOOR - .52, .94, .94, .2, TRIM)
            m.box(x, y, .95, .88, .88, .14, TRIM)
    for i, x in enumerate((-7.65, -4.75, 4.75, 7.65)):
        color = (MAGENTA, GREEN, ORANGE, TEAL)[i]
        m.box(x, -15.3, 0, 2.2, .32, .5, WALL)
        s = x + 9.5
        segment(m, back, s, .24, 1.75, 3.3, .6, TRIM, .05)
        back.panel(s, .26, 1.42, 2.25, color, .09)
        back.arch(s, 2.55, 1.42, .72, DARK, .09, 8 if m.detail else 4)
        louvres(m, back, s, .35, 1.42, 2.1, color, .1)
        if m.detail:
            back.panel(s, .26, .05, 2.25, shade(color, .6), .135)
    # Entrance doors, open to a lit lobby.
    segment(m, back, 9.5, .24, 2.7, 3.4, .85, TRIM, .05)
    segment(m, back, 9.5, .26, 2.4, 3.2, .75, RED, .09)
    back.panel(9.5, .28, 1.3, 2.25, warm("d3bd97"), .14)
    for side in (-1, 1):
        leaf(m, back, 9.5 + side*.68, .28, .75, 2.25, RED, side)
    m.light(0, -14.3, 2.5, 4.6, "ffd09a")
    for x in (-6.2, 6.2):
        m.light(x, -14, 3.3, 3.1, "ffcf98")
    arcade(m)
    # Glass canopy with a blank edge where the lettering stands.
    m.box(0, -16.55, 4.12, 6.7, 1.4, .1, clear_glass("b9c9cc"))
    m.box(0, -17.22, 4.06, 6.8, .1, .24, "d6dadb")
    if m.detail:
        for x in (-3.1, -1.05, 1.05, 3.1):
            m.beam((x, -15.9, 4.95), (x, -17.15, 4.28), .035, STEEL, 4)


def gable(m):
    """The central street gable, its stepped shoulders, finial and mast."""
    m.box(0, -15.12, FLOOR, 6.2, 1.46, 5.38, WALL, top=False)
    y, back = BAY, BAY + .5
    ring = [(-2.65, 9.58), (2.65, 9.58), (2.65, 9.95), (.62, 12.35), (-.62, 12.35), (-2.65, 9.95)]
    for a, b in zip(ring[1:], ring[2:]):
        m.tri((ring[0][0], y, ring[0][1]), (a[0], y, a[1]), (b[0], y, b[1]), WALL)
        m.tri((ring[0][0], back, ring[0][1]), (b[0], back, b[1]), (a[0], back, a[1]), WALL)
    for side in (-1, 1):
        # Raked coping and paired corner piers.
        a, b = (side*2.72, 9.98), (side*.55, 12.5)
        lo, hi = y - .13, back + .08
        pts = [(a[0], lo, a[1]), (a[0], hi, a[1]), (b[0], hi, b[1]), (b[0], lo, b[1])]
        m.quad(*(pts if side > 0 else pts[::-1]), TRIM)
        under = [(p[0], p[1], p[2] - .24) for p in pts]
        m.quad(*((under[0], pts[0], pts[3], under[3]) if side > 0 else (pts[0], under[0], under[3], pts[3])), TRIM)
        m.quad(*((under[3], under[2], under[1], under[0]) if side > 0 else under), TRIM)
        x = side*2.86
        m.box(x, y + .22, FLOOR + .5, .56, .7, 5.3, WALL)
        m.box(x, y + .22, 9.85, .76, .9, .2, TRIM)
        m.box(x, y + .22, 10.05, .5, .62, .22, TRIM)
        if m.detail:
            m.box(x, y + .22, 9.2, .68, .82, .14, TRIM)
    m.box(0, y + .25, 12.3, 1.26, .72, .55, WALL)
    m.box(0, y + .25, 12.85, 1.7, 1.0, .18, TRIM)
    m.box(0, y + .25, 13.03, .95, .66, .24, TRIM)
    m.column(0, y + .25, 13.27, .34, .3, TRIM, 8, .12)
    m.column(0, y + .25, 13.5, .055, 3.1, "f4f4f0", 6, .035)

    face = m.wall((-3.1, y), (3.1, y))
    s = 3.1
    # Broad blind arch around the tall middle window. Its picture is left blank.
    n = 12 if m.detail else 6
    arc = [face.pt(s - 2.2*cos(pi*i/n), 7.95 + 1.05*sin(pi*i/n), .08) for i in range(n + 1)]
    for a, b in zip(arc, arc[1:]):
        m.beam(a, b, .11, TRIM, 4)
    face.panel(s, 4.95, 2.0, 3.42, TRIM, .07)
    face.panel(s, 5.05, 1.7, 2.45, warm("a9b7b5"), .12)
    face.panel(s, 7.6, 1.7, .65, RED, .12)
    if m.detail:
        face.panel(s, 5.05, .07, 2.45, TRIM, .15)
        face.panel(s, 6.25, 1.7, .07, TRIM, .15)
        for i in range(5):
            face.panel(s - .64 + i*.32, 7.68, .2, .48, shade(RED, .6), .15)
    for side in (-1, 1):
        face.box(s + side*1.38, 5.0, .92, .1, 2.6, RED, .12)
        louvres(m, face, s + side*1.38, 5.05, .92, 2.5, RED, .175)
    # Round red vent, high in the gable.
    n = 20 if m.detail else 10
    for r, tint, out in ((.72, TRIM, .05), (.6, RED, .09), (.36, shade(RED, .5), .13)):
        c = face.pt(s, 10.75, out)
        for i in range(n):
            a, b = 2*pi*i/n, 2*pi*(i + 1)/n
            m.tri(c, face.pt(s + r*cos(a), 10.75 + r*sin(a), out), face.pt(s + r*cos(b), 10.75 + r*sin(b), out), tint)
    if m.detail:
        for a in range(4):
            u, v = cos(pi*a/2), sin(pi*a/2)
            face.box(s + .6*u, 10.65 + .6*v, .2, .1, .2, TRIM, .12)


def upper_floor(m):
    m.prism(WALLS, FLOOR, EAVE - .2, WALL, cap=False, bottom=True)
    front, right, *rear, left = m.walls(WALLS)
    for i, x in enumerate((-7.65, -4.75, 4.75, 7.65)):
        color = (MAGENTA, GREEN, ORANGE, TEAL)[i]
        s = x + 9.5
        casement(m, front, s, 5.72, 2.05, 2.1, .55, color, i == 1)
        front.panel(s, 4.92, 2.2, .5, TRIM, .06)
        for t in ((-.69, 0, .69) if m.detail else (0,)):
            front.panel(s + t, 4.98, .62 if m.detail else 2, .38, color, .1)
    for x in (-9.1, -6.2, 6.2, 9.1):
        front.box(x + 9.5, 4.6, .52, .3, 3.72, WALL, .06)
        if m.detail:
            front.box(x + 9.5, 8.02, .68, .42, .16, TRIM, .08)

    for face, colors, lit in ((left, (TEAL, MAGENTA, ORANGE, RED, GREEN), {(1, 1), (3, 0)}),
                              (right, (TEAL, ORANGE, MAGENTA), {(0, 1), (2, 1)})):
        def at(d):
            return face.length - d if face is left else d
        segment(m, face, at(1.45), 5.6, 1.0, 2.0, .4, TRIM, .07)
        segment(m, face, at(1.45), 5.7, .72, 1.8, .32, MAGENTA, .11)
        louvres(m, face, at(1.45), 5.75, .72, 1.4, MAGENTA, .115)
        for i, color in enumerate(colors):
            s = at(5.75 + i*5.55)
            triple(m, face, s, 5.3, 2.7, True, color, (i, 1) in lit)
            triple(m, face, s, 1.0, 2.6, False, color, (i, 0) in lit)
        for d in [.35, 2.97] + [8.53 + i*5.55 for i in range(len(colors))]:
            if d > face.length:
                continue
            face.box(at(d), 4.6, .5, .28, 3.72, WALL, .05)
            if d > 2.7:
                face.box(at(d), .55, .5, .28, FLOOR - .55, WALL, .05)
    for j, face in enumerate(rear):
        n = max(1, round(face.length/3.4))
        for i in range(n):
            s = face.length*(i + .5)/n
            for z, h in ((1.0, 2.3), (5.4, 2.2)):
                face.panel(s, z - .1, 1.4, h + .2, TRIM, .06)
                face.panel(s, z, 1.12, h, warm("a99c88") if (i + j, z) == (2, 5.4) else TEAL, .1)
                if (i + j, z) != (2, 5.4):
                    louvres(m, face, s, z, 1.12, h, TEAL, .11)
    # String course and sill band wrap the building at the first floor.
    for face in (front, right, *rear, left):
        face.box(face.length/2, FLOOR, face.length + .3, .3, .2, TRIM, .02)
        face.box(face.length/2, FLOOR + .2, face.length + .16, .16, .2, WALL, .02)
        if m.detail:
            face.box(face.length/2, EAVE - .5, face.length + .1, .12, .13, TRIM, .02)
    m.box(0, -15.9, FLOOR + .2, 6.4, .3, .22, TRIM)
    low = m.walls([(-9.5, LOGGIA)] + [(9.5, LOGGIA)] + WALLS[2:])
    for face in low[1:]:
        face.box(face.length/2, 0, face.length, .16, .55, SHADE, .02)


def postbox(m):
    m.column(2.55, -16.85, .02, .24, .16, "2b2a2b", 10)
    m.column(2.55, -16.85, .18, .21, 1.25, "c3202f", 10)
    m.column(2.55, -16.85, 1.43, .27, .1, "c3202f", 10, .24)
    m.column(2.55, -16.85, 1.53, .24, .14, "c3202f", 10, .04)


def build(m):
    ground_floor(m)
    upper_floor(m)
    gable(m)
    roof(m)
    postbox(m)
    m.cap([(-11.3, -17.4), (11.3, -17.4), (11.3, 9.6), (2.3, 9.6), (2.3, 16.8), (-11.3, 16.8)], .05, PAVING)
    m.light(0, -17.0, 7.5, 7.5, "ffdcae")
