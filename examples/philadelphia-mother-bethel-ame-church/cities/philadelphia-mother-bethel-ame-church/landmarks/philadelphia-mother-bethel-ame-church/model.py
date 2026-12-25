"""Mother Bethel AME Church. 6th Street is on the negative Y side, Lombard on positive X.

Outline, ridges, eaves, tower and chimneys follow USGS lidar. Openings,
colours and ornament are judged by eye and drawn from scratch.
"""

from math import cos, sin, pi, tau, hypot
from art import ashlar, brick, glass, leaf, metal, shingle, warm

PLACE = dict(
    name="Mother Bethel AME Church",
    at=[-75.15177946, 39.94331499],
    angle=-101.3,
    view=[0, -2, 13, 19.55, 62, 47],
    replace=[[
        (-9.8, -15.75), (10.2, -15.4), (10.2, -8.85), (9.65, -8.85), (9.65, 10.3),
        (8.2, 10.3), (8.2, 18.5), (-12.8, 18.5), (-12.8, 9.4), (-9.8, 9.4),
    ]],
    lot=dict(
        ground=[
            (-10.2, -17.1), (11.5, -17.1), (11.5, 11.2), (9.2, 11.2), (9.2, 19.5),
            (-12.9, 19.5), (-12.9, 9.2), (-10.2, 9.2),
        ],
        surface="plaza",
    ),
)

STONE = ashlar("cbbd9f")
DRESSED = "dccfb3"
SHADE = "a89a7f"
BRICK = brick("a5503a")
SLATE = shingle("5a5f64")
COPPER = metal("7db09a")
FRAME = "5b4238"
SILL = "d3c7b0"
DARK = "2e2b2c"
IRON = "2f3335"
GLASS = glass("41586f")
PALE = glass("6d8a9c")
LIT = warm("66798a")
MOSAIC = [glass(c) for c in ("4f7a58", "b98a3d", "8c4a35", "49657a", "7d8f5a")]

RIDGE = 21.3
PITCH = 0.934


def face(m, pts, out, paint):
    """A flat convex polygon turned to look along `out`."""
    a, b, c = pts[0], pts[1], pts[2]
    u = [q - p for p, q in zip(a, b)]
    v = [q - p for p, q in zip(a, c)]
    n = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
    if sum(i * j for i, j in zip(n, out)) < 0:
        pts = pts[::-1]
    for i in range(1, len(pts) - 1):
        m.tri(pts[0], pts[i], pts[i + 1], paint)


def disc(w, s, z, r, paint, out, n=14):
    c = w.pt(s, z, out)
    for i in range(n):
        a, b = tau * i / n, tau * (i + 1) / n
        w.model.tri(c, w.pt(s + r * cos(a), z + r * sin(a), out),
                    w.pt(s + r * cos(b), z + r * sin(b), out), paint)


def archivolt(w, s, z, inner, outer, out, paint, back=0.0, n=12):
    """A raised half ring centred on the spring line, with its outer and inner edges."""
    def at(i, r, d):
        a = pi * i / n
        return w.pt(s + r * cos(a), z + r * sin(a), d)
    for i in range(n):
        w.model.quad(at(i, inner, out), at(i, outer, out), at(i + 1, outer, out), at(i + 1, inner, out), paint)
        if w.model.detail:
            w.model.quad(at(i, outer, back), at(i + 1, outer, back), at(i + 1, outer, out), at(i, outer, out), paint)
            w.model.quad(at(i + 1, inner, back), at(i, inner, back), at(i, inner, out), at(i + 1, inner, out), SHADE)


def lancet(w, s, z, width, h, light=False, trim=SILL):
    """A round-headed window with two small arched lights."""
    m = w.model
    n = 10 if m.detail else 5
    w.arch(s, z, width, h, FRAME, 0.05, n)
    pane = LIT if light else GLASS
    if m.detail:
        q = width / 2 - 0.13
        for d in (-1, 1):
            w.arch(s + d * (q / 2 + 0.03), z + 0.1, q, h - width * 0.42, pane, 0.09, 6)
        disc(w, s, z + h - width * 0.28, width * 0.15, PALE, 0.09, 8)
        archivolt(w, s, z + h - width / 2, width / 2, width / 2 + 0.2, 0.1, trim, n=10)
        w.box(s, z - 0.17, width + 0.4, 0.24, 0.17, SILL, 0.08)
    else:
        w.arch(s, z + 0.1, width - 0.22, h - 0.2, pane, 0.1, n)


def flat_window(w, s, z, width, h, light=False, mosaic=0, lights=2):
    """A square or shallow-arched opening. `mosaic` seeds the coloured lower windows."""
    m = w.model
    w.panel(s, z, width, h, FRAME, 0.05)
    if not m.detail:
        w.panel(s, z + 0.08, width - 0.2, h - 0.16, LIT if light else GLASS, 0.1)
        return
    w.box(s, z - 0.17, width + 0.35, 0.24, 0.17, SILL, 0.08)
    if mosaic:
        cols, rows = 4, 6
        cw, ch = (width - 0.2) / cols, (h - 0.16) / rows
        for i in range(cols):
            for j in range(rows):
                pick = (i * 7 + j * 11 + i * j * 3 + mosaic * 5) % 13
                paint = LIT if light else MOSAIC[pick % 5]
                w.panel(s - width / 2 + 0.1 + cw * (i + 0.5), z + 0.08 + ch * j, cw - 0.05, ch - 0.05, paint, 0.09)
        w.box(s, z + h, width + 0.1, 0.1, 0.22, "8d4231", 0.02)
    else:
        pw = (width - 0.12) / lights
        for i in range(lights):
            w.panel(s - width / 2 + 0.06 + pw * (i + 0.5), z + 0.1, pw - 0.12, h - 0.2, LIT if light else GLASS, 0.09)
        w.box(s, z + h, width + 0.4, 0.16, 0.24, SILL, 0.03)


def great_window(w, s, z, width, h, lit, trim):
    """Five lancets below a wheel of small roundels."""
    m = w.model
    r = width / 2
    spring = z + h - r
    n = 20 if m.detail else 10
    w.arch(s, z, width, h, FRAME, 0.06, n)
    archivolt(w, s, spring, r, r + (0.75 if trim is DRESSED else 0.35), 0.2, trim, n=n)
    pitch = (width - 0.25) / 5
    for i in range(5):
        x = s + (i - 2) * pitch
        top = spring + (0.05, 0.42, 0.55, 0.42, 0.05)[i] - z
        w.arch(x, z + 0.14, pitch - 0.2, top, LIT if i in lit else GLASS, 0.11, 8 if m.detail else 4)
        if m.detail:
            for k in (1, 2, 3):
                w.panel(x, z + 0.14 + top * k * 0.2, pitch - 0.2, 0.05, FRAME, 0.15)
    k = 12 if m.detail else 7
    disc(w, s, spring + r * 0.6, r * 0.25, PALE, 0.11, k)
    for d in (-1, 1):
        disc(w, s + d * r * 0.56, spring + r * 0.41, r * 0.18, PALE, 0.11, k)
    if m.detail:
        disc(w, s, spring + r * 0.6, r * 0.09, LIT, 0.15, 8)
        for a in range(9):
            t = pi * (a + 0.5) / 9
            disc(w, s + r * 0.9 * cos(t), spring + r * 0.9 * sin(t), r * 0.062, GLASS, 0.11, 7)
        for d in (-1, 1):
            disc(w, s + d * r * 0.27, spring + r * 0.33, r * 0.07, GLASS, 0.11, 7)
    w.box(s, z - 0.22, width + 0.5, 0.3, 0.22, SILL, 0.1)


def coping(m, a, b, width=0.5, depth=0.26, paint=SILL):
    """A sloping stone cap between two points, `width` across the wall."""
    (x, y, z), (u, v, t) = a, b
    k = hypot(u - x, v - y)
    nx, ny = -(v - y) / k * width / 2, (u - x) / k * width / 2
    lo = [(x + nx, y + ny), (x - nx, y - ny), (u - nx, v - ny), (u + nx, v + ny)]
    hs = (z, z, t, t)
    top = [(*p, h + depth) for p, h in zip(lo, hs)]
    bot = [(*p, h) for p, h in zip(lo, hs)]
    face(m, top, (0, 0, 1), paint)
    for i, j, out in ((0, 3, (nx, ny, 0)), (1, 2, (-nx, -ny, 0)), (0, 1, (x - u, y - v, 0)), (2, 3, (u - x, v - y, 0))):
        face(m, [bot[i], bot[j], top[j], top[i]], out, paint)


def finial(m, x, y, z, r, h, base, paint=DRESSED):
    """A round shaft from `base` with a small carved cap."""
    n = 10 if m.detail else 6
    m.column(x, y, base, r, z - base, paint, n)
    m.column(x, y, z, r * 1.25, h * 0.3, paint, n)
    m.column(x, y, z + h * 0.3, r * 1.1, h * 0.7, paint, n, upper=r * 0.3)
    if m.detail:
        for t in (0.35, 0.68):
            m.column(x, y, base + (z - base) * t, r * 1.18, 0.16, paint, n)


def body(m):
    # Nave: front to rear.
    y0, y1, w, eave = -14.6, 10.2, 9.4, 12.1
    for x in (-w, w):
        face(m, [(x, y0, 0), (x, y1, 0), (x, y1, 12.4), (x, y0, 12.4)], (x, 0, 0), BRICK)
    shoulder = RIDGE - PITCH * w
    rear = [(-w, y1, 0), (w, y1, 0), (w, y1, shoulder + 0.5), (0, y1, RIDGE + 0.5), (-w, y1, shoulder + 0.5)]
    face(m, rear, (0, 1, 0), BRICK)
    face(m, [(p[0], y1 - 0.45, p[2]) for p in rear[2:]], (0, -1, 0), BRICK)
    front = [(-w, y0, 12), (w, y0, 12), (w, y0, shoulder), (0, y0, RIDGE), (-w, y0, shoulder)]
    face(m, front, (0, -1, 0), "6a625b")
    for d in (-1, 1):
        e = d * 9.85
        i, zi = d * 9.4, RIDGE - PITCH * 9.4
        face(m, [(0, y0, RIDGE), (0, y1 - 0.2, RIDGE), (i, y1 - 0.2, zi), (i, y0, zi)], (0, 0, 1), SLATE)
        # Eaves stop at the cross gable, the pavilion and the tower.
        for ya, yb in ((-8.85 if d > 0 else -9.7, -6.1), (6.1, y1 - 0.2)):
            face(m, [(i, ya, zi), (i, yb, zi), (e, yb, eave), (e, ya, eave)], (0, 0, 1), SLATE)
            m.box(d * 9.62, (ya + yb) / 2, eave - 0.32, 0.5, yb - ya, 0.32, "6b3a2d")
        coping(m, (0, y1 - 0.2, RIDGE + 0.45), (e, y1 - 0.2, RIDGE + 0.45 - PITCH * 9.85), 0.55)

    # Cross gable: Lombard side to Addison side.
    t, wx, sh = 6.1, 9.65, 15.7
    for d in (-1, 1):
        x = d * wx
        ring = [(x, -t, 0), (x, t, 0), (x, t, sh), (x, 0, RIDGE + 0.4), (x, -t, sh)]
        face(m, ring, (d, 0, 0), BRICK)
        for s in (-1, 1):
            face(m, [(d * 5, s * t, 11.5), (x, s * t, 11.5), (x, s * t, sh), (d * 5, s * t, sh)], (0, s, 0), BRICK)
            face(m, [(d * 9.2, s * t, 0), (x, s * t, 0), (x, s * t, 12), (d * 9.2, s * t, 12)], (0, s, 0), BRICK)
            coping(m, (d * 9.52, 0, RIDGE + 0.3), (d * 9.52, s * (t + 0.15), sh - 0.1), 0.5)
            # Broad piers stop at a stone cap beside the eaves.
            m.box(d * (wx + 0.1), s * (t - 0.6), 0, 0.3, 1.2, 12.0, BRICK, top=False, bottom=False)
            m.box(d * (wx + 0.08), s * (t - 0.6), 12.0, 0.42, 1.32, 0.38, SILL)
            m.box(d * (wx - 0.1), s * (t + 0.1), sh - 0.35, 0.7, 0.5, 0.38, SILL)
    for s in (-1, 1):
        face(m, [(-9.4, 0, RIDGE), (9.4, 0, RIDGE), (9.4, s * (t + 0.15), sh - 0.13), (-9.4, s * (t + 0.15), sh - 0.13)],
             (0, 0, 1), SLATE)
    # Small roof hatch in the lee of the tower.
    m.box(-2.9, -13.6, 17.9, 0.75, 0.75, 1.15, "80513f")
    if m.detail:
        m.box(0, -2.3, RIDGE - 0.02, 0.16, 24.4, 0.1, "4b5054")
        m.box(0, 0, RIDGE - 0.02, 18.6, 0.16, 0.1, "4b5054")

    # South and north elevations share a rhythm of three tiers.
    south, north = m.wall((wx, -t), (wx, t)), m.wall((-wx, t), (-wx, -t))
    for k, w in enumerate((south, north)):
        great_window(w, t, 10.8, 6.4, 5.7, (1, 2) if k == 0 else (2, 4), "8d4231")
        disc(w, t, 19.3, 0.62, SILL, 0.05)
        disc(w, t, 19.3, 0.46, PALE, 0.1)
        for i, s in enumerate((t - 2.75, t, t + 2.75)):
            lancet(w, s, 7.0, 1.6, 2.25, light=(i + k) % 3 == 1, trim="8d4231")
            flat_window(w, s, 1.5, 1.75, 3.3, light=(i + k) % 3 == 0, mosaic=1 + i + 3 * k)
    side = [(m.wall((9.4, -14), (9.4, 10.2)), [(6.4, 1), (22.2, 2)]),
            (m.wall((-9.4, 10.2), (-9.4, -10)), [(2.4, 1), (18.1, 1)])]
    for k, (w, bays) in enumerate(side):
        for i, (s, doors) in enumerate(bays):
            flat_window(w, s, 10.1, 1.75, 1.15)
            lancet(w, s, 7.0, 1.55, 2.25, light=(i + k) == 1, trim="8d4231")
            if doors == 2:
                for d in (-1, 1):
                    flat_window(w, s + d * 0.8, 1.5, 1.05, 3.3, light=d == 1, mosaic=9)
            else:
                flat_window(w, s, 1.5, 1.75, 3.3, mosaic=7 + i + k)
    if m.detail:
        for x, y in ((9.55, -6.35), (9.55, 6.35), (-9.55, -6.35), (-9.55, 6.35)):
            m.column(x, y, 0, 0.07, 11.8, "5a3a30", 6, cap=False)


def rear_wing(m):
    # Low polygonal chancel with a round window.
    ring = [(3.4, 10.2), (3.4, 10.9), (1.2, 12.5), (-2.4, 12.5), (-4.6, 10.9), (-4.6, 10.2)]
    hs = (16.1, 16.1, 17.4, 17.4, 16.1, 16.1)
    for i in range(5):
        a, b = ring[i], ring[i + 1]
        out = (b[1] - a[1], a[0] - b[0], 0)
        face(m, [(*a, 7.5), (*b, 7.5), (*b, hs[i + 1]), (*a, hs[i])], out, BRICK)
    peak, back = (-0.6, 10.2, 18.55), (-0.6, 12.5, 18.55)
    face(m, [(1.2, 12.5, 17.4), (-2.4, 12.5, 17.4), back], (0, 1, 0), BRICK)
    for d in (0, 1):
        a, b, c = (ring[0], ring[1], ring[2]) if d == 0 else (ring[5], ring[4], ring[3])
        face(m, [peak, back, (*c, 17.42)], (0, 0, 1), SLATE)
        face(m, [peak, (*c, 17.42), (*b, 16.12), (*a, 16.12)], (0, 0, 1), SLATE)
    w = m.wall((1.2, 12.5), (-2.4, 12.5))
    disc(w, 1.8, 14.6, 1.0, "8d4231", 0.05)
    disc(w, 1.8, 14.6, 0.8, GLASS, 0.1)
    if m.detail:
        for i in range(6):
            a = tau * i / 6
            disc(w, 1.8 + 0.5 * cos(a), 14.6 + 0.5 * sin(a), 0.17, PALE, 0.14, 7)

    for x, y in ((-4.65, 9.75), (3.6, 9.75)):
        m.box(x, y, 8, 1.35, 1.35, 14.0, BRICK, top=False)
        m.box(x, y, 22.0, 1.55, 1.55, 0.3, "3c3634")
        if m.detail:
            m.box(x, y, 21.45, 1.46, 1.46, 0.2, "8d4231")

    # Two-storey wing across the back: a flat strip, then a gable.
    x0, x1, ya, yb, yr = -12.8, 8.2, 10.3, 18.5, 16.05
    end = [(ya, 0), (yb, 0), (yb, 8.3), (yr, 10.4), (13.5, 8.4), (ya, 8.4)]
    for x, d in ((x0, -1), (x1, 1)):
        pts = [(x, y, z) for y, z in end]
        face(m, [pts[0], pts[1], pts[2], pts[4], pts[5]], (d, 0, 0), BRICK)
        face(m, pts[2:5], (d, 0, 0), BRICK)
        xx = x - d * 0.2
        coping(m, (xx, yr, 10.3), (xx, 18.6, 8.1), 0.45, 0.2, "8d4231")
        coping(m, (xx, yr, 10.3), (xx, 13.5, 8.25), 0.45, 0.2, "8d4231")
    face(m, [(x0, yb, 0), (x1, yb, 0), (x1, yb, 8.2), (x0, yb, 8.2)], (0, 1, 0), BRICK)
    face(m, [(x1, ya, 0), (9.4, ya - 0.1, 0), (9.4, ya - 0.1, 8), (x1, ya, 8)], (0, 1, 0), BRICK)
    face(m, [(x0, ya, 8.15), (x1, ya, 8.15), (x1, 13.6, 8.15), (x0, 13.6, 8.15)], (0, 0, 1), "77787a")
    face(m, [(x0, 13.5, 8.15), (x1, 13.5, 8.15), (x1, yr, 10.3), (x0, yr, 10.3)], (0, 0, 1), SLATE)
    face(m, [(x0, yr, 10.3), (x1, yr, 10.3), (x1, 18.75, 7.95), (x0, 18.75, 7.95)], (0, 0, 1), SLATE)
    m.box((x0 + x1) / 2, 18.68, 7.75, x1 - x0, 0.26, 0.2, "6b3a2d")
    w = m.wall((x1, yb), (x0, yb))
    for i in range(7):
        s = 1.7 + i * 2.93
        flat_window(w, s, 4.9, 1.05, 2.1, light=i in (1, 4))
        flat_window(w, s, 1.2, 1.05, 2.0, light=i == 5)
    w = m.wall((x1, ya), (x1, yb))
    flat_window(w, 1.8, 4.9, 1.6, 2.1)
    flat_window(w, 1.8, 1.2, 1.6, 2.1, light=True)
    w = m.wall((x0, yb), (x0, 14.05))
    for z in (1.2, 4.9):
        flat_window(w, 2.2, z, 1.1, 2.0, light=z < 2)
    for x in (4.5, -2.6):
        m.box(x, 17.0, 9.0, 1.3, 1.0, 1.2, "8d4231", top=SLATE)
        m.wall((x + 0.55, 17.5), (x - 0.55, 17.5)).panel(0.55, 9.3, 0.9, 0.65, DARK, 0.04)

    # Stair block beside Addison Street, with a hipped slate roof.
    a, b, c, d = -12.85, -6.7, 9.4, 14.05
    m.box((a + b) / 2, (c + d) / 2, 0, b - a, d - c, 12.1, BRICK, top=False, bottom=False)
    eaves = [(a - 0.12, c - 0.12), (b + 0.12, c - 0.12), (b + 0.12, d + 0.12), (a - 0.12, d + 0.12)]
    r0, r1 = (-10.45, 11.6, 15.6), (-9.1, 11.6, 15.6)
    e = [(*p, 12.1) for p in eaves]
    for pts in ([e[0], e[1], r1, r0], [e[1], e[2], r1], [e[2], e[3], r0, r1], [e[3], e[0], r0]):
        face(m, pts, (0, 0, 1), SLATE)
    m.box((a + b) / 2, (c + d) / 2, 11.85, b - a + 0.24, d - c + 0.24, 0.25, "6b3a2d", top=False)
    w = m.wall((a, d), (a, c))
    for z in (2.0, 7.6):
        flat_window(w, 2.3, z, 1.3, 2.1, light=z > 5)


def front(m):
    # The granite gable stands forward of the brick nave.
    y, h = -15.4, 3.7
    apex, side = 21.9, 18.2
    pts = [(-h, 0), (h, 0), (h, side), (0, apex), (-h, side)]
    face(m, [(x, y, z) for x, z in pts], (0, -1, 0), STONE)
    face(m, [(x, -14.6, z) for x, z in pts[2:]], (0, 1, 0), STONE)
    face(m, [(h, y, 13), (h, -14.6, 13), (h, -14.6, side), (h, y, side)], (1, 0, 0), STONE)
    for d in (-1, 1):
        coping(m, (0, -15.02, apex - 0.05), (d * h, -15.02, side - 0.05), 0.95, 0.24, DRESSED)
    finial(m, 0, -15.05, 22.0, 0.2, 0.75, 21.6)
    finial(m, h, -15.25, 18.9, 0.42, 1.1, 5.9)
    w = m.wall((-h, y), (h, y))
    great_window(w, h, 9.9, 5.0, 6.4, (1, 3), DRESSED)
    disc(w, h, 19.2, 0.72, DRESSED, 0.08)
    disc(w, h, 19.2, 0.5, GLASS, 0.13)
    for d in (-1, 1):
        w.box(h + d * 2.75, 9.9, 0.42, 0.4, 3.7, DRESSED, 0.12)
        w.box(h + d * 2.8, 13.5, 0.75, 0.5, 0.3, DRESSED, 0.12)
    # Three square lights between stout colonnettes.
    w.panel(h, 6.5, 5.2, 2.6, SHADE, 0.04)
    for i in range(3):
        s = h + (i - 1) * 1.7
        w.panel(s, 6.6, 1.05, 2.2, LIT if i == 1 else GLASS, 0.09)
        if m.detail:
            w.box(s, 7.7, 1.05, 0.07, 0.08, FRAME, 0.12)
    for i in range(4):
        s = h + (i - 1.5) * 1.7
        m.column(*w.xy(s, 0.18), 6.6, 0.24, 2.0, DRESSED, 8 if m.detail else 5, cap=False)
        w.box(s, 8.55, 0.62, 0.5, 0.32, DRESSED, 0.18)
    w.box(h, 8.87, 6.0, 0.42, 0.3, DRESSED, 0.14)

    # Deep round-arched doorway.
    z0, spring, r = 0.75, 3.3, 1.65
    w.arch(h, z0, 2 * r, spring - z0 + r, DARK, 0.05, 14 if m.detail else 8)
    archivolt(w, h, spring, 2.1, 2.85, 0.42, DRESSED, n=14 if m.detail else 8)
    archivolt(w, h, spring, r, 2.12, 0.28, SHADE, n=14 if m.detail else 8)
    for d in (-1, 1):
        w.box(h + d * 2.45, 0, 0.85, 0.55, spring, DRESSED, 0.18)
        w.box(h + d * 2.3, spring - 0.32, 1.35, 0.62, 0.32, DRESSED, 0.24)
        if m.detail:
            for k in range(2):
                m.column(*w.xy(h + d * (1.78 + k * 0.3), 0.3 + k * 0.14), z0, 0.13, spring - z0 - 0.3, DRESSED, 8, cap=False)
        w.panel(h + d * 0.62, z0, 1.18, 2.55, "4a2f22", 0.1)
        if m.detail:
            for k in range(4):
                w.panel(h + d * 0.62, z0 + 0.15 + k * 0.6, 0.85, 0.42, "613f2d", 0.14)
        w.panel(h + d * 0.55, spring + 0.1, 0.85, 0.75, LIT, 0.1)
    for k in range(4):
        m.box(0, y - 0.42 - 0.11 * (3 - k), 0.19 * k, 4.0, 0.84 + 0.22 * (3 - k), 0.19, "bdb19a")
    m.light(0, y - 0.9, 3.0, 4.2, "ffc98a")

    # South pavilion, gabled toward Lombard Street.
    a, b, x, c = y + 0.05, -8.85, 10.2, -12.1
    face(m, [(h, a, 0), (x, a, 0), (x, a, 14.7), (h, a, 14.7)], (0, -1, 0), STONE)
    face(m, [(h, a + 0.5, 13), (x, a + 0.5, 13), (x, a + 0.5, 14.7), (h, a + 0.5, 14.7)], (0, 1, 0), STONE)
    face(m, [(x, a, 0), (x, b, 0), (x, b, 13.9), (x, c, 17.1), (x, a, 13.9)], (1, 0, 0), STONE)
    face(m, [(x - 0.5, b, 13), (x - 0.5, c, 17.1), (x - 0.5, a, 13.0)], (-1, 0, 0), STONE)
    face(m, [(9.4, b, 0), (x, b, 0), (x, b, 13.9), (9.4, b, 13.9)], (0, 1, 0), STONE)
    face(m, [(9.4, b, 11), (5, b, 11), (5, b, 13.2), (9.4, b, 13.2)], (0, 1, 0), "6a625b")
    m.box((h + x) / 2, a + 0.22, 14.7, x - h, 0.62, 0.24, DRESSED)
    for yy in (a + 0.3, b):
        coping(m, (x - 0.25, c, 17.05), (x - 0.25, yy, 13.85), 0.62, 0.24, DRESSED)
    face(m, [(h, c, 16.2), (x - 0.4, c, 16.2), (x - 0.4, a + 0.4, 13.3), (h, a + 0.4, 13.3)], (0, 0, 1), SLATE)
    face(m, [(h, c, 16.2), (x - 0.4, c, 16.2), (x - 0.4, b, 13.2), (h, b, 13.2)], (0, 0, 1), SLATE)
    finial(m, x - 0.1, a + 0.12, 16.6, 0.42, 1.2, 5.6)
    finial(m, x - 0.1, b - 0.1, 14.9, 0.38, 1.0, 5.6)
    finial(m, x - 0.25, c, 17.2, 0.19, 0.75, 16.9)
    w = m.wall((h, a), (x, a))
    mid = (x - h) / 2
    for d in (-1, 1):
        flat_window(w, mid + d * 0.8, 5.6, 1.1, 2.5, light=d < 0, lights=1)
    w.box(mid, 5.6, 0.34, 0.24, 2.5, DRESSED, 0.08)
    lancet(w, mid, 10.0, 1.2, 2.5, trim=DRESSED)
    if m.detail:
        for i in range(9):
            w.box(0.9 + i * 0.62, 14.1, 0.26, 0.3, 0.6, DRESSED, 0.1)
        for i in range(8):
            w.panel(1.21 + i * 0.62, 14.15, 0.36, 0.42, SHADE, 0.05)
    # Blank glazed notice case.
    w.box(1.9, 1.5, 1.15, 0.2, 1.75, "4b4a45", 0.12)
    w.panel(1.9, 1.65, 0.93, 1.35, "8f8c80", 0.25)
    w = m.wall((x, a), (x, b))
    mid = c - a
    flat_window(w, mid, 5.5, 1.15, 2.6, lights=1)
    lancet(w, mid, 10.3, 1.2, 2.3, light=True, trim=DRESSED)
    disc(w, mid, 15.3, 0.6, DRESSED, 0.06)
    disc(w, mid, 15.3, 0.4, GLASS, 0.11)
    w.box(mid + 0.6, 3.15, 2.2, 0.25, 0.35, DRESSED, 0.06)
    w.panel(mid + 0.6, 0.45, 1.9, 2.7, "7d8078", 0.06)

    # Rough plinth and string courses tie the granite front together.
    for s0, s1, out in ((-h, -2.95, y), (2.95, h, y), (h, x, a)):
        m.box((s0 + s1) / 2, out - 0.12, 0, s1 - s0, 0.3, 1.0, "b7a98c")
        m.box((s0 + s1) / 2, out - 0.08, 2.75, s1 - s0, 0.3, 0.26, DRESSED)
    m.box(x + 0.1, a + 1.0, 0, 0.3, 2.0, 1.0, "b7a98c")
    for z in (6.2, 9.5):
        m.box(0, y - 0.05, z, 2 * h, 0.24, 0.24, DRESSED)
    if m.detail:
        m.box((h + x) / 2, a - 0.04, 9.6, x - h, 0.18, 0.2, DRESSED)
        # Irregular larger stones break up the coursed granite.
        busy = {"f": [(-3.1, 3.1, 0, 17.4), (-1, 1, 18.2, 20.2)], "p": [(4.2, 9.1, 5, 9.9), (5.9, 8, 9.4, 13.4), (4.8, 6.4, 1, 3.5)]}
        for key, x0, x1, yy, z1 in (("f", -3.5, 3.0, y, 18), ("p", 4.3, 9.2, a, 13.6)):
            ww = m.wall((x0, yy), (x1, yy))
            for i in range(110):
                s = (i * 0.6180) % 1 * (x1 - x0)
                z = 1.2 + (i * 0.7549) % 1 * (z1 - 1.8)
                q = x0 + s
                if any(l - 0.5 < q < r2 + 0.5 and lo - 0.6 < z < hi for l, r2, lo, hi in busy[key]):
                    continue
                ww.panel(s, z, 0.55 + 0.35 * ((i * 7) % 5) / 5, 0.34 + 0.08 * (i % 3),
                         ("d9ccb1", "b9aa8b", "c5b089", "b1a68f")[i % 4], 0.03)


def tower(m):
    cx, cy, r = -6.75, -12.75, 3.05
    m.box(cx, cy, 0, 2 * r, 2 * r, 18.5, STONE, top=False, bottom=False)
    m.box(cx, cy, 0, 2 * r + 0.3, 2 * r + 0.3, 1.0, "b7a98c", bottom=False)
    for z, k in ((2.75, 0.26), (6.2, 0.24), (12.6, 0.24), (18.3, 0.34)):
        m.box(cx, cy, z, 2 * r + k, 2 * r + k, 0.28, DRESSED)
    b = r - 0.28
    m.box(cx, cy, 18.6, 2 * b, 2 * b, 5.6, STONE, top=False, bottom=False)
    m.box(cx, cy, 24.0, 2 * r - 0.1, 2 * r - 0.1, 0.4, DRESSED)
    m.box(cx, cy, 24.4, 2 * r + 0.12, 2 * r + 0.12, 0.35, DRESSED)
    corners = [(-r, -r), (r, -r), (r, r), (-r, r)]
    for i in range(4):
        p, q = corners[i], corners[(i + 1) % 4]
        k = r / b
        w = m.wall((cx + p[0] / k, cy + p[1] / k), (cx + q[0] / k, cy + q[1] / k))
        for j in range(3):
            s = b + (j - 1) * 1.5
            w.arch(s, 19.0, 0.98, 4.3, DARK, 0.05, 8 if m.detail else 4)
            if m.detail:
                for l in range(11):
                    w.box(s, 19.15 + l * 0.33, 0.9, 0.12, 0.07, "6d4334", 0.08)
                archivolt(w, s, 22.81, 0.49, 0.66, 0.14, DRESSED, n=8)
        for j in range(4):
            s = b + (j - 1.5) * 1.5
            if j in (1, 2):
                m.column(*w.xy(s, 0.16), 18.6, 0.19, 5.4, DRESSED, 8 if m.detail else 5, cap=False)
        if m.detail:
            for j in range(12):
                w.box(b + (j - 5.5) * 0.44, 23.68, 0.2, 0.26, 0.32, DRESSED, 0.13)
        # Rounded corner clusters carry copper cones.
        x, y = cx + p[0] * 0.93, cy + p[1] * 0.93
        n = 10 if m.detail else 6
        m.column(x, y, 18.5, 0.42, 6.9, DRESSED, n, cap=False)
        m.column(x, y, 25.25, 0.54, 0.24, DRESSED, n)
        m.column(x, y, 25.49, 0.5, 1.45, COPPER, n, upper=0.04, cap=False)
        if m.detail:
            for d in ((-p[0], 0), (0, -p[1])):
                m.column(x + d[0] / r * 0.42, y + d[1] / r * 0.42, 18.5, 0.2, 5.5, DRESSED, 7, cap=False)
            for z in (20.4, 23.4):
                m.column(x, y, z, 0.48, 0.16, DRESSED, n)
        # Plain projecting spouts at the belfry base.
        dx, dy = p[0] / r, p[1] / r
        m.beam((cx + p[0], cy + p[1], 18.35), (cx + p[0] + dx * 0.5, cy + p[1] + dy * 0.5, 18.5), 0.17, SHADE, 5, 0.1)
    def square(k):
        return [(cx - k, cy - k), (cx + k, cy - k), (cx + k, cy + k), (cx - k, cy + k)]
    m.prism(square(2.35), 24.75, 30.6, SLATE, cap=False, roof=square(0.42))
    m.prism(square(0.5), 30.5, 32.1, COPPER, cap=False, roof=square(0.07))
    m.box(cx, cy, 32.0, 0.13, 0.13, 1.5, "6a4a33")
    m.box(cx, cy, 32.9, 0.8, 0.13, 0.14, "6a4a33")
    if m.detail:
        for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            m.beam((cx + sx * 2.35, cy + sy * 2.35, 24.8), (cx + sx * 0.42, cy + sy * 0.42, 30.6), 0.07, COPPER, 5)

    street = m.wall((cx - r, cy - r), (cx + r, cy - r))
    lane = m.wall((cx - r, cy + r), (cx - r, cy - r))
    for k, w in enumerate((street, lane)):
        lancet(w, r, 13.3, 1.35, 3.6, light=k == 0, trim=DRESSED)
        lancet(w, r, 8.6, 0.75, 1.9, trim=DRESSED)
    w = street
    w.arch(r, 1.35, 0.6, 1.3, DARK, 0.2, 6)
    w = lane
    w.panel(r, 0.5, 1.5, 3.0, "39423f", 0.2)
    w.panel(r, 3.5, 1.7, 0.7, DRESSED, 0.2)
    w.arch(r, 4.25, 1.5, 1.05, GLASS, 0.12, 8)
    archivolt(w, r, 4.55, 0.75, 1.35, 0.18, DRESSED, n=10 if m.detail else 6)
    m.box(cx - r - 0.55, cy, 0, 0.9, 2.1, 0.45, "bdb19a")
    m.light(cx - r - 0.6, cy, 3.6, 2.6, "ffc98a")
    if m.detail:
        for ww in (street, lane):
            for i in range(120):
                s = 0.4 + (i * 0.6180) % 1 * (2 * r - 0.8)
                z = 1.3 + (i * 0.7549) % 1 * 16.4
                if abs(s - r) < 1.3 and (z < 5.6 or 8 < z < 10.8 or 12.4 < z < 17.4) or min(abs(z - q) for q in (2.8, 6.2, 12.6, 18.3)) < 0.5:
                    continue
                ww.panel(s, z, 0.5 + 0.35 * ((i * 7) % 5) / 5, 0.32 + 0.08 * (i % 3),
                         ("d9ccb1", "b9aa8b", "c5b089", "b1a68f")[i % 4], 0.03)


def grounds(m):
    # Iron railing in front of the granite, open at the steps.
    y = -16.95
    for x0, x1 in ((-9.7, -2.2), (2.2, 10.2)):
        for z in (0.2, 1.05):
            m.box((x0 + x1) / 2, y, z, x1 - x0, 0.05, 0.05, IRON)
        n = int((x1 - x0) / (0.19 if m.detail else 1.6))
        for i in range(n + 1):
            x = x0 + (x1 - x0) * i / n
            post = i in (0, n)
            m.box(x, y, 0, 0.12 if post else 0.032, 0.12 if post else 0.032, 1.45 if post else 1.22, IRON, bottom=False)
    # Clipped planting along the sunny brick wall.
    for i in range(9 if m.detail else 5):
        k = 9 if m.detail else 5
        m.dome(10.75, -7.4 + 16.4 * i / (k - 1), 0, 0.62, 0.75 + 0.2 * (i % 3), leaf("5f7a45"), 8 if m.detail else 5, 3 if m.detail else 2)


def build(m):
    body(m)
    rear_wing(m)
    front(m)
    tower(m)
    grounds(m)
