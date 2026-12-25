"""Stimson-Green Mansion, 1901, at 1204 Minor Avenue on First Hill.

Minor Avenue is on the negative Y side and Seneca Street on the positive X
side. Roof planes, dormers and chimneys follow the 2021 federal lidar.
"""
from math import cos, pi, sin

from art import brick, glass, leaf, pavement, shingle, warm

PLACE = dict(
    name="Stimson-Green Mansion",
    at=[-122.32525, 47.61159],
    angle=-58.1,
    group="attraction",
    view=[0, 0.5, 6, 19.75, 60, 32],
    detail=60,
    replace=[
        [[-11.6, -5.8], [-4.4, -5.8], [-4.4, -6.2], [0.6, -6.2], [0.6, -10.4], [6, -10.4],
         [6, -7.8], [13.7, -7.8], [13.7, 6.2], [7, 6.2], [7, 12.6], [-11.1, 12.6], [-11.1, 2.6],
         [-11.6, 2.6]],
        [[-15.9, -4.9], [-11.6, -4.9], [-11.6, 0.9], [-15.9, 0.9]],
    ],
    lot=dict(
        ground=[[-17, -14.5], [17.5, -14.5], [17.5, 15], [-12.3, 15], [-12.3, 5], [-17, 5]],
        driveway=dict(path=[[3.35, -12.4], [3.35, -14.4]], width=2.2, color="aaa69d"),
    ),
)

BRICK = brick("8a5145")
STACK = brick("9c6152")
STUCCO = "e4c987"
TIMBER = "3b3230"
VERGE = "4a4140"
SOFFIT = "4b3f39"
ROOF = shingle("67635b")
FLAT = "5c5a57"
STONE = "b9ab92"
PANE = glass("3d4a52")
LEAD = glass("55636a")
LAMP = warm("4a5156")
WALK = "aaa69d"

FLOOR = 1.5                       # porch and veranda floor
BELT, UPPER = 4.72, 5.1           # timber belt over the brick ground floor
EAVE = 8.3                        # plate below the third-story gables
K = .98                           # roofs rise at close to 45 degrees


def face(m, points, normal, tint):
    """A flat polygon wound to face along `normal`."""
    (ax, ay, az), (bx, by, bz), (cx, cy, cz) = points[:3]
    u, v = (bx - ax, by - ay, bz - az), (cx - ax, cy - ay, cz - az)
    n = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
    if sum(p * q for p, q in zip(n, normal)) < 0:
        points = points[::-1]
    for i in range(1, len(points) - 1):
        m.tri(points[0], points[i], points[i + 1], tint)


def strip(m, w, a, b, width, out, tint=TIMBER):
    """A flat board from a to b on a wall, both given as (along, height)."""
    dx, dz = b[0] - a[0], b[1] - a[1]
    r = (dx * dx + dz * dz) ** .5
    ox, oz = -dz / r * width / 2, dx / r * width / 2
    m.quad(w.pt(a[0] - ox, a[1] - oz, out), w.pt(b[0] - ox, b[1] - oz, out),
           w.pt(b[0] + ox, b[1] + oz, out), w.pt(a[0] + ox, a[1] + oz, out), tint)


def roof(m, axis, r, top, lo, hi, a, b, k=K, ends=(True, True), pegs=True):
    """Two shingled slopes about a ridge, with soffits, eaves and verge boards.

    The ridge runs from a to b along `axis` at cross position r. The eaves lie
    at lo and hi. Use None to leave a slope out.
    """
    def pt(t, s, z):
        return (t, s, z) if axis == "x" else (s, t, z)

    for e in (lo, hi):
        if e is None:
            continue
        side = 1 if e > r else -1
        low = top - k * abs(e - r)
        slab = [pt(a, r, top), pt(b, r, top), pt(b, e, low), pt(a, e, low)]
        face(m, slab, (0, 0, 1), ROOF)
        face(m, [(x, y, z - .24) for x, y, z in slab], (0, 0, -1), SOFFIT)
        face(m, [pt(a, e, low), pt(b, e, low), pt(b, e, low - .24), pt(a, e, low - .24)],
             pt(0, side, 0), VERGE)
        for t, use, way in ((a, ends[0], -1), (b, ends[1], 1)):
            if not use:
                continue
            t += way * .03
            face(m, [pt(t, r, top + .03), pt(t, e, low + .03), pt(t, e, low - .36), pt(t, r, top - .36)],
                 pt(way, 0, 0), VERGE)
            face(m, [pt(t - way * .14, r, top - .36), pt(t - way * .14, e, low - .36),
                     pt(t, e, low - .36), pt(t, r, top - .36)], (0, 0, -1), VERGE)
            if m.detail and pegs:
                n = max(3, round(abs(e - r) / .52))
                for i in range(n):
                    s = r + (e - r) * (i + .6) / n
                    z = top - k * abs(s - r) - .19
                    q = pt(t + way * .035, s, z)
                    face(m, [(q[0] + (dx if axis == "v" else 0), q[1] + (dx if axis == "x" else 0), z + dz)
                             for dx, dz in ((-.055, -.055), (.055, -.055), (.055, .055), (-.055, .055))],
                         pt(way, 0, 0), "8f8480")


def window(m, w, s, z, width, h, lights=1, lit=False, out=0, sill=None):
    """Dark timber casing, leaded upper lights and plain lower sashes."""
    w.panel(s, z - .12, width + .26, h + .24, TIMBER, out + .06)
    each = width / lights
    if lit or not m.detail:
        for i in range(lights if lit else 1):
            size = each if lit else width
            w.panel(s - width / 2 + size * (i + .5), z, size - .09, h, LAMP if lit else PANE, out + .09)
    if not m.detail:
        return
    split = z + h * (.55 if h > 1.1 else 0)
    for i in range(lights):
        c = s - width / 2 + each * (i + .5)
        g = each / 2 - .05
        if not lit:
            if split > z:
                w.panel(c, z, 2 * g, split - z, PANE, out + .09)
            w.panel(c, split, 2 * g, z + h - split, LEAD, out + .09)
        tall = z + h - split
        for a, b in (((-g, 0), (g, tall)), ((-g, tall), (g, 0)), ((-g, tall / 2), (0, tall)),
                     ((0, 0), (g, tall / 2)), ((-g, tall / 2), (0, 0)), ((0, tall), (g, tall / 2))):
            strip(m, w, (c + a[0], split + a[1]), (c + b[0], split + b[1]), .02, out + .115, "2e2a29")
        if split > z:
            w.panel(c, split - .03, 2 * g, .07, TIMBER, out + .125)
    if sill:
        w.box(s, z - .24, width + .4, .24, .13, sill, out + .06)


def story(m, w, lo, hi, holes=(), top=EAVE, base=UPPER, pitch=1.05):
    """One stuccoed upper wall in a grid of applied timber."""
    length = hi - lo
    w.panel((lo + hi) / 2, base, length, top - base, STUCCO, 0)
    w.panel((lo + hi) / 2, base, length, .1, TIMBER, .035)
    w.panel((lo + hi) / 2, top - .2, length, .2, TIMBER, .035)
    n = max(1, round(length / pitch))
    solid = []
    for a, b in sorted(holes):
        solid.append((a - .13, b + .13))
    rail = base + .95
    w.panel((lo + hi) / 2, rail, length, .14, TIMBER, .03)
    for i in range(n + 1):
        s = lo + .08 + (length - .16) * i / n
        if any(a < s < b for a, b in solid):
            w.panel(s, base, .16, rail - base, TIMBER, .04)
        else:
            w.panel(s, base, .16, top - base, TIMBER, .04)


def ground(m, w, lo, hi):
    w.panel((lo + hi) / 2, 0, hi - lo, BELT, BRICK, 0)
    w.box((lo + hi) / 2, BELT, hi - lo, .16, UPPER - BELT, TIMBER, .06)
    w.panel((lo + hi) / 2, .95, hi - lo, .14, "9c8f7c", .025)
    if m.detail:
        n = round((hi - lo) / .32)
        for i in range(n):
            w.panel(lo + (hi - lo) * (i + .5) / n, BELT + .24, .13, .1, "6a5d57", .16)


def gable(m, w, c, top, out, base=EAVE, k=K, span=None, win=None, lit=False, braces=True):
    """An overhanging half-timbered gable on wall w, centred at c."""
    peak = top - .24
    half = (peak - base) / k
    left, right = span or (-half, half)
    ring = [(c + left, base), (c + right, base)]
    if right < half - .01:
        ring.append((c + right, peak - k * right))
    ring.append((c, peak))
    if left > -half + .01:
        ring.append((c + left, peak + k * left))
    p = [w.pt(s, z, out) for s, z in ring]
    for i in range(1, len(p) - 1):
        m.tri(p[0], p[i], p[i + 1], STUCCO)
    if out:
        m.quad(w.pt(c + left, base, 0), w.pt(c + right, base, 0), w.pt(c + right, base, out),
               w.pt(c + left, base, out), SOFFIT)
        # Stop the beam where its upper edge meets the roof.
        reach = (peak - base - .3) / k
        a, b = max(left, -reach), min(right, reach)
        w.box(c + (a + b) / 2, base - .1, b - a, .2, .36, TIMBER, out)
    wide, z0, high = win[0] if win else 0, win[1] if win else base, win[2] if win else 0
    shift = win[4] if win and len(win) > 4 else 0
    n = max(2, round(half / .85))
    for i in range(-n + 1, n):
        d = half * i / n
        if not left + .1 < d < right - .1:
            continue
        end = peak - k * abs(d) - .1
        if win and abs(d - shift) < wide / 2 + .1:
            w.panel(c + d, base, .13, max(.02, z0 - base), TIMBER, out + .03)
            if end > z0 + high + .15:
                w.panel(c + d, z0 + high, .13, end - z0 - high, TIMBER, out + .03)
        elif end > base + .15:
            w.panel(c + d, base, .13, end - base, TIMBER, out + .03)
    if peak - base > 2.5:
        z = base + 1.05
        r = min(half, (peak - z) / k)
        a, b = max(left, -r), min(right, r)
        w.panel(c + (a + b) / 2, z, b - a, .13, TIMBER, out + .035)
        if m.detail and braces:
            # The S-shaped braces beside the window.
            for side in (-1, 1):
                def bend(t):
                    x = wide / 2 + .22 + (half * .34) * (t + .16 * sin(2 * pi * t))
                    return c + side * x, base + .12 + (peak - base) * .56 * (1 - t)
                pts = [bend(i / 6) for i in range(7)]
                for q, r in zip(pts, pts[1:]):
                    s = sorted((q, r))
                    if left < s[0][0] - c and s[1][0] - c < right and all(
                            z1 < peak - k * abs(s1 - c) - .1 for s1, z1 in s):
                        strip(m, w, *s, .13, out + .045)
    if win:
        window(m, w, c + shift, z0, wide, high, win[3], lit, out)


def dormer(m, axis, r, top, half, edge, back, way, k, lit, lights=2, cross=True):
    """A roof dormer. Its ridge runs along `axis` out to `edge`, facing `way`."""
    a, b = sorted((edge, back))
    roof(m, axis, r, top, r - half, r + half, a, b, k, (way < 0, way > 0))
    wall = edge - way * .42
    h = half - .32
    plate = top - .24 - k * h
    corners = {("v", -1): ((r - h, wall), (r + h, wall)), ("v", 1): ((r + h, wall), (r - h, wall)),
               ("x", 1): ((wall, r - h), (wall, r + h)), ("x", -1): ((wall, r + h), (wall, r - h))}
    w = m.wall(*corners[axis, way])
    foot = plate - (2.3 if cross else 1.7)
    w.panel(h, foot, 2 * h, plate - foot, STUCCO, 0)
    m.tri(w.pt(0, plate), w.pt(2 * h, plate), w.pt(h, top - .24), STUCCO)
    for s in (.07, 2 * h - .07):
        w.panel(s, foot, .14, plate - foot, TIMBER, .03)
    w.panel(h, plate - .06, 2 * h, .13, TIMBER, .03)
    w.panel(h, plate, .12, top - .4 - plate, TIMBER, .03)
    tall = 1.05 if cross else .95
    window(m, w, h, plate - tall - .12, 2 * h - .5, tall, lights, lit)
    if cross and m.detail:
        for i in range(2):
            c = h * (i + .5)
            for q in ((-.42, .42), (.42, -.42)):
                strip(m, w, (c - h * .42, plate - 1.56 + q[0] * .6), (c + h * .42, plate - 1.56 + q[1] * .6),
                      .1, .035)
    # Cheeks run back into the main roof.
    for s in (0, 2 * h):
        x, y = w.xy(s)
        inner = back
        p = [(x, y, foot), (x, y, plate)]
        far = (x, inner) if axis == "v" else (inner, y)
        p += [(*far, plate), (*far, foot)]
        n = (w.cs, w.sn, 0) if s else (-w.cs, -w.sn, 0)
        face(m, p, n, STUCCO)


def chimney(m, x, y, w, d, z, top, flues):
    """A brick stack shaped as a row of clustered flues below a corbelled cap."""
    m.box(x, y, z, w, d, top - .45 - z, STACK, top=False, bottom=False)
    m.box(x, y, top - .45, w + .16, d + .16, .15, STACK)
    m.box(x, y, top - .3, w + .3, d + .3, .3, STACK, top="3c3533")
    if m.detail:
        long = max(w, d)
        for i in range(flues):
            t = (i + .5) / flues * long - long / 2
            for side in (-1, 1):
                off = side * (min(w, d) / 2 + .05)
                cx, cy = (x + t, y + off) if w > d else (x + off, y + t)
                bw, bd = (long / flues * .55, .1) if w > d else (.1, long / flues * .55)
                m.box(cx, cy, 13.5, bw, bd, top - 13.95, STACK, bottom=False)


def main_roofs(m):
    roof(m, "x", -1.0, 13.5, -6.55, 4.5, -4.75, 13.75)
    roof(m, "x", 7.6, 13.0, 2.35, 12.85, -11.25, 1.65, .95, (True, False))
    roof(m, "v", 1.65, 13.36, -3.6, 7.25, -1.0, 13.0, .955, (False, True))
    # Street gable. Its north slope runs on down as one side of the porch roof.
    roof(m, "v", 8.95, 12.65, 4.3, 13.8, -8.5, -1.6, K, (True, False))
    def z(x): return 12.65 - K * (8.95 - x)
    for dz, up, tint in ((0, 1, ROOF), (-.24, -1, SOFFIT)):
        face(m, [(.5, -8.5, z(.5) + dz), (4.3, -8.5, z(4.3) + dz), (4.3, -6, z(4.3) + dz),
                 (.5, -6, z(.5) + dz)], (0, 0, up), tint)
    face(m, [(3.35, -8.53, z(3.35) + .03), (4.3, -8.53, z(4.3) + .03), (4.3, -8.53, z(4.3) - .36),
             (3.35, -8.53, z(3.35) - .36)], (0, -1, 0), VERGE)
    face(m, [(.5, -8.5, z(.5)), (.5, -6, z(.5)), (.5, -6, z(.5) - .24), (.5, -8.5, z(.5) - .24)],
         (-1, 0, 0), VERGE)
    top = z(3.35)
    roof(m, "v", 3.35, top, .5, None, -10.55, -8.5, K, (True, False))
    roof(m, "v", 3.35, top, None, 6.15, -10.55, -7.4, K, (True, False))
    # Lower roof over the rear service bay beside Seneca Street.
    slab = [(7.3, 3.6, 9.2), (12.25, 3.6, 9.2), (12.25, 6.4, 8.1), (7.3, 6.4, 8.1)]
    face(m, slab, (0, 0, 1), ROOF)
    face(m, [(x, y, q - .2) for x, y, q in slab], (0, 0, -1), SOFFIT)
    face(m, [(7.3, 6.4, 8.1), (12.25, 6.4, 8.1), (12.25, 6.4, 7.86), (7.3, 6.4, 7.86)], (0, 1, 0), VERGE)
    for x, n in ((7.3, -1), (12.25, 1)):
        face(m, [(x, 3.6, 9.2), (x, 6.4, 8.1), (x, 6.4, 7.86), (x, 3.6, 8.96)], (n, 0, 0), VERGE)


def dormers(m):
    dormer(m, "v", -1.2, 12.25, 2.0, -6.4, -2.2, -1, .9, True)
    dormer(m, "v", 3.25, 11.8, 1.45, -5.6, -2.7, -1, .9, False, cross=False)
    dormer(m, "v", -6.7, 12.3, 1.95, 11.55, 8.3, 1, .9, False, cross=False)
    dormer(m, "x", 7.4, 12.35, 1.95, 6.55, 2.7, 1, .9, True, cross=False)
    dormer(m, "v", 9.1, 12.3, 2.0, 3.65, .2, 1, .8, False, cross=False)
    # Small blind gablet at the eave above the veranda.
    roof(m, "v", -7.85, 9.8, -9.1, -6.6, 2.15, 4.4, .95, (True, False))
    w = m.wall((-8.8, 2.55), (-6.9, 2.55))
    m.tri(w.pt(0, 8.6), w.pt(1.9, 8.6), w.pt(.95, 9.56), STUCCO)
    w.panel(.95, 8.6, .1, .8, TIMBER, .03)


def bay(m, w, s, z, width, h, lights, lit, depth=.5):
    """A window box carried on brackets, with crossed panels below."""
    w.box(s, z - .3, width + .5, 2 * depth, h + .48, TIMBER, 0)
    window(m, w, s, z, width, h, lights, lit, depth)
    if m.detail:
        for t in (-1, -.33, .33, 1):
            w.box(s + t * width / 2, z - .62, .16, depth, .32, TIMBER, depth / 2)
        for i in range(3):
            c = s + (i - 1) * width / 3
            for q in (1, -1):
                strip(m, w, (c - width / 7, z - .95 - q * .27), (c + width / 7, z - .95 + q * .27), .1, .06)


def front(m):
    w = m.wall((-4.2, -5.9), (4.9, -5.9))         # s = x + 4.2
    ground(m, w, 0, 9.1)
    story(m, w, 0, 9.1, [(1.7, 4.4), (5.6, 6.9)], top=8.42)
    bay(m, w, 3.05, 6.15, 2.7, 1.6, 3, True)
    window(m, w, 6.25, 6.95, 1.3, 1.05, 2)
    window(m, w, 2.9, 2.0, 2.2, 2.2, 2, True, sill=STONE)
    window(m, w, .75, 2.0, .8, 2.2, 1, sill=STONE)
    # Pointed oak door inside the porch.
    w.panel(7.4, FLOOR, 2.0, 2.9, TIMBER, .05)
    w.panel(7.4, FLOOR, 1.25, 2.15, "6d4028", .09)
    m.tri(w.pt(6.775, FLOOR + 2.15, .09), w.pt(8.025, FLOOR + 2.15, .09), w.pt(7.4, FLOOR + 2.75, .09), "6d4028")
    for s in (6.6, 8.2):
        w.panel(s, FLOOR + .8, .26, 1.4, LAMP, .09)
    # The street gable stands forward of the main wall.
    w = m.wall((4.9, -7.4), (13.1, -7.4))         # s = x - 4.9
    ground(m, w, 0, 8.2)
    story(m, w, 0, 8.2, [(.35, 1.0), (2.0, 6.1)])
    window(m, w, .75, 6.6, .55, 1.1, 1)
    bay(m, w, 4.05, 6.15, 3.9, 1.7, 4, True)
    window(m, w, 4.05, 2.0, 3.0, 2.2, 3, False, sill=STONE)
    gable(m, w, 4.05, 12.65, .5, win=(1.9, 9.5, 1.25, 3), lit=False)
    side = m.wall((4.9, -5.9), (4.9, -7.4))
    ground(m, side, 0, 1.5)
    story(m, side, 0, 1.5)


def south(m):
    w = m.wall((13.1, -7.4), (13.1, 4.0))         # s = y + 7.4
    ground(m, w, 0, 11.4)
    story(m, w, 0, 11.4, [(1.5, 2.7), (6.6, 7.8), (8.9, 10.5)])
    window(m, w, 2.1, 6.3, 1.1, 1.6, 1, False)
    window(m, w, 7.2, 6.3, 1.1, 1.6, 1, True)
    window(m, w, 9.7, 6.3, 1.6, 1.6, 2, False)
    window(m, w, 1.7, 2.0, 1.3, 2.2, 1, True, sill=STONE)
    window(m, w, 7.9, 2.0, 2.6, 2.2, 3, True, sill=STONE)
    gable(m, w, 6.4, 13.5, .22, span=(-4.95, 4.95), win=(1.4, 9.55, 1.4, 2, .85), lit=False, braces=False)
    # Outside chimney breast.
    m.box(13.25, -2.75, 0, 1.2, 2.7, 6.2, STACK, bottom=False)
    m.prism([(12.65, -4.1), (13.85, -4.1), (13.85, -1.4), (12.65, -1.4)], 6.2, 7.1, STACK,
            roof=[(12.65, -3.85), (13.85, -3.85), (13.85, -1.65), (12.65, -1.65)])
    chimney(m, 13.25, -2.75, 1.2, 2.2, 7.0, 15.32, 4)


def rear(m):
    # Back wall, read from the alley. s runs toward the north.
    w = m.wall((6.7, 12.2), (-10.7, 12.2))        # s = 6.7 - x
    ground(m, w, 0, 17.4)
    story(m, w, 0, 17.4, [(.5, 1.4), (6.0, 7.0), (7.9, 8.8), (9.7, 10.3), (13.2, 15.4)])
    window(m, w, .95, 6.3, .9, 1.6, 1, True)
    window(m, w, 6.5, 6.2, .9, 1.7, 1, True)
    window(m, w, 8.35, 6.7, .8, 1.2, 1)
    window(m, w, 10.0, 6.7, .55, 1.3, 1)
    window(m, w, 14.3, 6.4, 2.1, 1.5, 2, True)
    window(m, w, 6.5, 2.3, .9, 2.0, 1, False, sill=STONE)
    window(m, w, 8.35, 2.7, .8, 1.6, 1, True, sill=STONE)
    window(m, w, 11.2, 2.3, 2.0, 2.0, 2, True, sill=STONE)
    window(m, w, 1.2, 2.3, 1.1, 2.0, 1, False, sill=STONE)
    gable(m, w, 5.05, 13.36, .3, k=.955, win=(1.5, 9.55, 1.25, 2), lit=True)
    # Kitchen porch recess and service entrance hood.
    w.panel(15.7, FLOOR, 2.7, 3.0, "382e2b", .03)
    w.panel(15.2, FLOOR, 1.0, 2.1, "5a4035", .06)
    m.box(-9.0, 13.0, 0, 3.0, 1.6, FLOOR, BRICK, bottom=False, top=STONE)
    roof(m, "v", -2.2, 3.35, -3.5, -.9, 12.25, 14.6, .95, (False, True))
    for x in (-3.2, -1.2):
        m.box(x, 14.3, 0, .17, .17, 2.4, TIMBER)
    # Chimney breast beside the gable window.
    m.box(3.45, 12.35, 0, 2.6, .5, 8.2, STACK, bottom=False)
    chimney(m, 3.45, 11.55, 1.65, 1.2, 9.0, 15.45, 3)
    # Seneca Street side of the rear wing.
    w = m.wall((6.7, 4.0), (6.7, 12.2))           # s = y - 4
    ground(m, w, 0, 8.2)
    story(m, w, 0, 8.2, [(2.9, 4.6), (6.1, 7.3)], top=8.3)
    window(m, w, 3.75, 6.3, 1.6, 1.6, 2, True)
    window(m, w, 6.7, 6.3, 1.1, 1.6, 1)
    window(m, w, 4.9, 2.1, 3.2, 2.2, 3, True, sill=STONE)
    # Back of the front block, below the lower service roof.
    w = m.wall((13.1, 4.0), (6.7, 4.0))           # s = 13.1 - x
    ground(m, w, 0, 6.4)
    story(m, w, 0, 6.4, [(1.5, 2.7), (3.8, 5.0)], top=8.6)
    window(m, w, 2.1, 6.3, 1.1, 1.6, 1, True)
    window(m, w, 4.4, 6.3, 1.1, 1.6, 1)
    window(m, w, 3.2, 2.0, 2.4, 2.2, 2, False, sill=STONE)
    for x in (7.6, 9.8, 11.95):
        m.box(x, 6.05, 0, .42, .42, 2.6, BRICK, bottom=False, top=STONE)
        m.box(x, 6.05, 2.6, .22, .22, 5.35, TIMBER, bottom=False)
    m.box(9.78, 6.05, 7.65, 4.6, .24, .26, TIMBER)


def north(m):
    w = m.wall((-10.7, 12.2), (-10.7, 2.9))       # s = 12.2 - y
    ground(m, w, 0, 9.3)
    story(m, w, 0, 9.3, [(1.2, 2.2), (6.8, 7.8)])
    window(m, w, 1.7, 6.3, .95, 1.6, 1, True)
    window(m, w, 7.3, 6.3, .95, 1.6, 1)
    window(m, w, 7.4, 2.1, .95, 2.1, 1, True, sill=STONE)
    w.panel(1.5, FLOOR, 1.7, 3.0, "382e2b", .03)
    gable(m, w, 4.6, 13.0, .3, k=.95)
    m.box(-10.85, 7.45, 0, .75, 2.7, 8.2, STACK, bottom=False)
    chimney(m, -10.05, 7.45, 1.2, 2.2, 10.0, 15.4, 4)
    # Set-back wall above the veranda.
    w = m.wall((-10.7, 2.9), (-4.2, 2.9))         # s = x + 10.7
    ground(m, w, 0, 6.5)
    story(m, w, 0, 6.5, [(4.2, 5.6)], base=5.5, top=8.3)
    window(m, w, 4.9, 6.45, 1.3, 1.45, 2, True)
    window(m, w, 2.0, 2.0, 2.0, 2.2, 2, True)
    w = m.wall((-4.2, 2.9), (-4.2, -5.9))         # s = 2.9 - y
    ground(m, w, 0, 8.8)
    story(m, w, 0, 8.8, [(1.0, 2.1)], base=5.5)
    window(m, w, 1.55, 6.3, 1.0, 1.6, 1)
    window(m, w, 5.6, FLOOR, 1.9, 2.8, 2, True)
    gable(m, w, 3.9, 13.5, .22, span=(-4.95, 4.95), win=(1.5, 9.6, 1.35, 2), lit=True)
    # Second-story bathroom, added later over the veranda.
    slab = [(-7.45, -5.3, 8.2), (-4.25, -5.3, 9.3), (-4.25, .6, 9.3), (-7.45, .6, 8.2)]
    face(m, slab, (0, 0, 1), ROOF)
    face(m, [(x, y, z - .2) for x, y, z in slab], (0, 0, -1), SOFFIT)
    face(m, [(-7.45, -5.3, 8.2), (-7.45, .6, 8.2), (-7.45, .6, 7.95), (-7.45, -5.3, 7.95)], (-1, 0, 0), VERGE)
    for y, n in ((-5.33, -1), (.63, 1)):
        face(m, [(-7.45, y, 8.23), (-4.25, y, 9.33), (-4.25, y, 8.95), (-7.45, y, 7.85)], (0, n, 0), VERGE)
    for a, b in (((-7.0, -4.9), (-4.2, -4.9)), ((-7.0, .2), (-7.0, -4.9)), ((-4.2, .2), (-7.0, .2))):
        w = m.wall(a, b)
        side = a[0] == b[0]
        story(m, w, 0, w.length, [(1.4, 3.7)] if side else [], base=5.45, top=8.15 if side else 8.05)
        if side:
            window(m, w, 2.55, 7.0, 2.2, .75, 2, True)
        else:
            q = [w.pt(0, 8.05), w.pt(w.length, 8.05), w.pt(w.length, 8.95 if b[0] > a[0] else 8.1),
                 w.pt(0, 8.1 if b[0] > a[0] else 8.95)]
            m.quad(*q, STUCCO)


def porches(m):
    # Veranda on a brick base, with timber posts and a flat roof.
    m.box(-7.0, -1.35, 0, 5.6, 8.5, FLOOR, BRICK, top="77706a", bottom=False)
    m.box(-10.55, .75, 0, 1.5, 2.5, FLOOR, BRICK, top="77706a", bottom=False)
    runs = [((-9.8, -5.6), (-4.2, -5.6), 4), ((-9.8, -.5), (-9.8, -5.6), 4),
            ((-11.3, 2.0), (-11.3, -.5), 1), ((-9.8, 2.0), (-11.3, 2.0), 1)]
    for a, b, n in runs:
        w = m.wall(a, b)
        half = w.length / 2
        if a[0] != -11.3:
            w.box(half, 0, w.length, .32, 2.55, BRICK, -.16)
            w.box(half, 2.55, w.length + .06, .44, .16, STONE, -.16)
        for i in range(n + 1):
            s = .12 + (w.length - .24) * i / n
            w.box(s, 2.6 if a[0] != -11.3 else FLOOR, .24, .24, 4.9 - (2.6 if a[0] != -11.3 else FLOOR), TIMBER, -.16)
            if m.detail and i < n:
                gap = (w.length - .24) / n
                if gap > 1:
                    for p, q in (((s + .1, 4.35), (s + .55, 4.86)),
                                 ((s + gap - .1, 4.35), (s + gap - .55, 4.86))):
                        a2, b2 = sorted((p, q))
                        strip(m, w, a2, b2, .13, -.1)
    m.box(-7.1, -1.55, 4.86, 5.8, 8.9, .59, TIMBER, top=FLAT)
    m.box(-7.15, -1.55, 5.18, 6.1, 9.0, .14, VERGE)
    # Porte-cochere over the drive.
    m.box(-13.0, -2.05, 4.92, 5.9, 5.7, .72, TIMBER, top=FLAT)
    m.box(-13.0, -2.05, 5.42, 6.1, 5.9, .13, VERGE)
    m.box(-10.8, 1.3, 4.9, 1.75, 1.7, .55, TIMBER, top=FLAT)
    for y in (-4.5, .4):
        m.box(-15.55, y, 0, .75, .75, 2.55, BRICK, bottom=False)
        m.box(-15.55, y, 2.55, .9, .9, .16, STONE)
        for dx in (-.2, .2):
            m.box(-15.55 + dx, y, 2.7, .22, .3, 2.25, TIMBER, bottom=False)
        if m.detail:
            m.beam((-15.4, y, 4.1), (-14.6, y, 4.9), .09, TIMBER, 4)
    m.box(-11.55, -4.5, 0, .5, .5, 4.95, TIMBER, bottom=False)
    for i in range(4):
        m.box(-11.62, -1.0 - i * .32, 0, 1.3, .32, FLOOR - (i + 1) * .3, STONE, bottom=False)
    m.light(-13.3, -2, 2.3, 3, "ffc98c")
    m.light(-7, -3.2, 3.0, 2.3, "ffc98c")
    # Entrance porch below the long north slope of the street gable.
    m.box(3.1, -8.2, 0, 4.4, 4.6, FLOOR, BRICK, top=WALK, bottom=False)
    for i in range(6):
        m.box(3.35, -10.65 - i * .3, 0, 2.3, .3, FLOOR - (i + 1) * .215, WALK, bottom=False)
    for x in (1.15, 5.45):
        m.box(x, -9.4, 0, .4, 2.2, 2.35, BRICK, bottom=False)
        m.box(x, -9.4, 2.35, .52, 2.35, .15, STONE)
        for y in (-10.25, -8.6):
            m.box(x, y, 2.5, .24, .24, 2.4, TIMBER, bottom=False)
        m.box(2.05 if x < 3 else 4.65, -11.3, 0, .36, 1.7, 1.15, BRICK, bottom=False)
        m.box(2.05 if x < 3 else 4.65, -11.3, 1.15, .48, 1.8, .12, STONE)
    m.box(3.3, -10.25, 4.72, 4.6, .24, .26, TIMBER)      # blank tie beam
    m.box(3.35, -10.25, 4.98, .16, .16, 1.75, TIMBER)
    if m.detail:
        for side in (-1, 1):
            m.beam((3.35 + side * .1, -10.25, 5.3), (3.35 + side * .95, -10.25, 5.85), .08, TIMBER, 4)
            m.beam((3.35 + side * 2.0, -10.25, 4.0), (3.35 + side * 1.3, -10.25, 4.72), .08, TIMBER, 4)
    m.light(3.3, -8.8, 3.0, 2.5, "ffc98c")


def grounds(m):
    m.box(-13.6, -1.7, .01, 3.1, 12.6, .06, pavement("8b8a86"), bottom=False)
    m.box(3.35, -13.45, .01, 2.2, 2.1, .07, WALK, bottom=False)
    shrubs = [(-3.2, -7.3, 1.0, 1.9), (-1.4, -7.4, 1.1, 2.1), (-6.0, -6.7, .85, 1.3), (-8.4, -6.8, .9, 1.4),
              (6.9, -9.0, 1.1, 1.9), (8.8, -9.1, 1.2, 2.0), (10.9, -9.1, 1.2, 2.0), (12.9, -9.0, 1.0, 1.7),
              (14.8, -5.6, .9, 1.4), (15, 1.2, 1.0, 1.6), (15, 3.6, .9, 1.4), (8.5, 9.0, 1.0, 1.5),
              (8.3, 11.6, .9, 1.4), (-5.6, 13.6, .9, 1.4)]
    for i, (x, y, r, h) in enumerate(shrubs):
        n, k = (7, 4) if m.detail else (5, 2)
        m.ellipsoid(x, y, h * .45, r, r * .85, h * .55, leaf(("4f6b3c", "5b7644", "46623a")[i % 3]), n, k, i)
    for x in (1.4, 5.3):
        m.box(x, -13.4, 0, .8, 1.9, .65, leaf("56733f"), bottom=False)
    for x, y, h, kind in ((9.9, 12.4, 7, "maple"),):
        m.tree(x, y, 0, h, kind)


def build(m):
    main_roofs(m)
    dormers(m)
    front(m)
    south(m)
    rear(m)
    north(m)
    porches(m)
    grounds(m)
