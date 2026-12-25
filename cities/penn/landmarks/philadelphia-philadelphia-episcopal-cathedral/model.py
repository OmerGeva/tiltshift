"""Philadelphia Episcopal Cathedral, 38th and Ludlow Streets.

Charles M. Burns's brownstone Romanesque church, rebuilt after the 1902 fire.
38th Street is on the negative Y side, Ludlow Street on the negative X side.
Extents, roof planes and heights follow the 2015 federal lidar.
"""
from math import cos, pi, sin, tau

from art import (ashlar, brass, circle, glass, leaf, metal, rectangle, shingle,
                 warm)

PLACE = dict(
    name="Philadelphia Episcopal Cathedral",
    at=[-75.197826488, 39.955676095],
    angle=-100.5,
    group="attraction",
    view=[-1, -8, 13.5, 19.25, 60, 86],
    detail=60,
    replace=[[[-12.8, -23.6], [-5.6, -23.6], [-5.6, -21.7], [-4.2, -21.7], [-4.2, -23.7],
              [2.8, -23.7], [2.8, -21.7], [9.3, -21.3], [14.3, -20.9], [14.3, -17.5],
              [17.7, -17.5], [17.7, 12.9], [13.1, 12.9], [12.6, 22.7], [-13.6, 22.7],
              [-13.3, -16.6], [-12.8, -16.6]]],
)

STONE = ashlar("725a4f")          # rock-faced brownstone
DARK = ashlar("5e4a42")           # plinths, voussoirs and cornices
RED = ashlar("95604f")            # dressed red sandstone
BUFF = ashlar("a98d78")           # paler courses between the shafts
SPIRE = shingle("8a6252")
SLATE = shingle("6b746e")
COPPER = metal("71897f")
VOID = "241d1c"
PANE = glass("41535b")
GLOW = warm("5d6a68")             # the same leaded glass, lit from inside
DOOR = "a3271f"
IRON = metal("2a2828")
FRAME = metal("b23a27")
GOLD = brass("8f7a55")
STEP = ashlar("a89c8d")

AX = -.7                          # axis of the nave, front gable and apse
FRONT = -21.5                     # nave front
EAVE, RIDGE = 15.0, 18.7
TX, TY, TH = -9.2, -20.1, 3.35    # bell tower centre and half width


# Small helpers ----------------------------------------------------------

def roof(m, pts, tint):
    """A planar roof polygon, turned to face the sky."""
    (ax, ay, _), (bx, by, _), (cx, cy, _) = pts[:3]
    if (bx - ax) * (cy - ay) - (by - ay) * (cx - ax) < 0:
        pts = pts[::-1]
    for i in range(1, len(pts) - 1):
        m.tri(pts[0], pts[i], pts[i + 1], tint)


def upright(m, w, pts, depth, tint, out=0., cap=None):
    """Extrude a convex (s, z) outline, counterclockwise as seen, behind a wall."""
    f = [w.pt(s, z, out) for s, z in pts]
    b = [w.pt(s, z, out - depth) for s, z in pts]
    n = len(pts)
    for i in range(1, n - 1):
        m.tri(f[0], f[i], f[i + 1], tint)
        m.tri(b[0], b[i + 1], b[i], tint)
    for i in range(n):
        j = (i + 1) % n
        m.quad(f[j], f[i], b[i], b[j], cap or tint)


def band(w, s, z, r0, r1, tint, out, n):
    """Half ring of voussoirs. z is the springing line."""
    def at(r, i):
        return w.pt(s + r * cos(pi * i / n), z + r * sin(pi * i / n), out)
    for i in range(n):
        w.model.quad(at(r0, i), at(r1, i), at(r1, i + 1), at(r0, i + 1), tint)


def disk(w, s, z, r, tint, out, n):
    c = w.pt(s, z, out)
    for i in range(n):
        w.model.tri(c, w.pt(s + r * cos(tau * i / n), z + r * sin(tau * i / n), out),
                    w.pt(s + r * cos(tau * (i + 1) / n), z + r * sin(tau * (i + 1) / n), out), tint)


def arched(m, w, s, z, width, h, tint=PANE, trim=.2, sill=True, out=.05):
    """Round-headed opening with dressed stone around it."""
    n = 8 if m.detail else 4
    if m.detail:
        w.arch(s, z, width + 2 * trim, h + trim, RED if trim < .3 else DARK, out, n)
        if sill:
            w.box(s, z - .18, width + 2 * trim + .1, .3, .18, RED, out)
    w.arch(s, z, width, h, tint, out + .05, n)


def group(m, w, s, z, k, width, h, pitch, tint=PANE):
    """A row of small lights separated by red colonnettes."""
    for i in range(k):
        t = tint(i) if callable(tint) else tint
        w.arch(s + (i - (k - 1) / 2) * pitch, z, width, h, t, .1, 6 if m.detail else 3)
    if m.detail:
        w.panel(s, z, pitch * k + .1, h + .1, RED, .05)
        w.box(s, z - .16, pitch * k + .25, .26, .16, RED, .05)


# The bell tower ---------------------------------------------------------

def tower(m):
    def stage(z0, z1, half, tint=STONE, top=None):
        m.box(TX, TY, z0, 2 * half, 2 * half, z1 - z0, tint, top=top, bottom=False)

    stage(-.35, 2.6, TH + .16, DARK)
    stage(2.6, 4.7, TH + .1)
    stage(4.7, 24.9, TH, top=DARK)
    for z, h, e in ((15.45, .25, .12), (19.85, .28, .12), (24.25, .3, .14)):
        stage(z, z + h, TH + e, RED if z > 24 else DARK)
    ring = rectangle(TX, TY, 2 * TH, 2 * TH)
    for j, w in enumerate(m.walls(ring)):
        c = w.length / 2
        # Projecting strips frame two tall sunken bays below the windows.
        if m.detail:
            for s, sw in ((.42, .84), (c, .5), (2 * c - .42, .84)):
                w.box(s, 4.7, sw, .24, 10.75, STONE, .06)
            for i in range(6):
                s = c - 1.55 + (i % 3) * .52 + (1.95 if i > 2 else 0)
                w.panel(s, 6.2 + i * 1.12 + (i // 3) * .7, .2, .95, VOID, .05)
        for t in (-1.45, 1.45):
            s = c + t
            on = (j, t > 0) in ((0, True), (3, False))
            # two lights below, three lights above, each under one arch
            for z, k in ((16.1, 2), (20.55, 3)):
                if m.detail:
                    w.arch(s, z - .1, 2.3, 3.45, DARK, .04, 12)
                    w.arch(s, z, 1.94, 3.12, BUFF, .07, 12)
                    for a in range(4):
                        u = pi * (a + .5) / 4
                        w.panel(s + .55 * cos(u), z + 2.28 + .5 * sin(u) - .1, .2, .2,
                                RED if a % 2 else DARK, .09)
                p = 1.86 / k
                for i in range(k):
                    lit = on and k == 2
                    w.arch(s + (i - (k - 1) / 2) * p, z, p - .2, 2.15, GLOW if lit else PANE,
                           .11, 6 if m.detail else 3)
                if m.detail:
                    for i in range(k + 1):
                        x, y = w.xy(s + (i - k / 2) * p, .13)
                        m.column(x, y, z, .085, 1.7, RED, 6, cap=False)
    # Open belfry. Dark core, stone corners, four openings to a side.
    m.box(TX, TY, 24.9, 4.7, 4.7, 4.1, VOID, top=False, bottom=False)
    for sx in (-1, 1):
        for sy in (-1, 1):
            m.box(TX + sx * (TH - .55), TY + sy * (TH - .55), 24.9, 1.1, 1.1, 3.1, STONE,
                  top=False, bottom=False)
    m.box(TX, TY, 28.0, 2 * TH, 2 * TH, 1.0, STONE, top=False)
    for w in m.walls(ring):
        c = w.length / 2
        for i in range(3):
            s = c + (i - 1) * 1.13
            if m.detail:
                x, y = w.xy(s, -.35)
                m.column(x, y, 24.9, .17, 2.75, RED, 8, cap=False)
                w.box(s, 27.6, .52, .6, .42, RED, -.33)
            else:
                w.box(s, 24.9, .34, .4, 3.1, RED, -.35)
        for i in range(4):
            s = c + (i - 1.5) * 1.13
            w.arch(s, 27.94, .8, .5, VOID, .03, 6 if m.detail else 3)
        if m.detail:
            for i in range(9):
                w.box(c + (i - 4) * .74, 28.72, .3, .22, .3, DARK, .1)
    m.box(TX, TY, 29.0, 7.1, 7.1, .42, DARK)
    # Balustrade
    half = 3.36
    rail = rectangle(TX, TY, 2 * half, 2 * half)
    for w in m.walls(rail):
        w.box(w.length / 2, 30.32, w.length, .28, .2, RED, 0)
        for i in range(4):
            s = w.length * i / 4
            w.box(s, 29.42, .34, .34, 1.32, DARK, 0)
            if m.detail:
                x, y = w.xy(s)
                m.column(x, y, 30.74, .15, .3, DARK, 6, .04)
                for b in range(4):
                    w.box(s + .42 + b * .28, 29.5, .13, .14, .84, RED, 0, top=False)
        if not m.detail:
            w.panel(w.length / 2, 29.42, w.length, .9, RED, 0)
    # Octagonal lantern and stone spire
    f = pi / 8
    m.column(TX, TY, 29.42, 2.72, 2.3, STONE, 8, cap=False, phase=f)
    for w in m.walls(circle(TX, TY, 2.72, 8, f)):
        w.arch(w.length / 2, 29.95, 1.1, 1.55, VOID, .05, 8 if m.detail else 3)
        if m.detail:
            band(w, w.length / 2, 30.95, .55, .78, RED, .06, 8)
            w.box(w.length / 2, 31.42, w.length, .2, .3, DARK, .08)
    for (r0, z0), (r1, z1), tint in (((2.72, 31.65), (3.38, 32.02), DARK),
                                     ((3.38, 32.02), (2.62, 32.95), SPIRE),
                                     ((2.62, 32.95), (1.5, 34.95), SPIRE),
                                     ((1.5, 34.95), (.72, 36.65), SPIRE),
                                     ((.72, 36.65), (.2, 37.75), SPIRE)):
        m.column(TX, TY, z0, r0, z1 - z0, tint, 8, upper=r1, cap=False, phase=f)
    m.column(TX, TY, 37.7, .27, .5, DARK, 8 if m.detail else 5, .16)
    m.beam((TX, TY, 38.1), (TX, TY, 40.1), .05, IRON, 4)
    m.box(TX, TY, 39.2, .9, .07, .22, GOLD, .5)
    if m.detail:
        for a in (.5, .5 + pi / 2):
            m.beam((TX - .4 * cos(a), TY - .4 * sin(a), 38.65),
                   (TX + .4 * cos(a), TY + .4 * sin(a), 38.65), .03, IRON, 4)


# The 38th Street front --------------------------------------------------

def rose(m, w, s, z):
    n = 36 if m.detail else 14
    if m.detail:
        disk(w, s, z, 2.75, DARK, .05, n)
        disk(w, s, z, 2.3, STONE, .09, n)
    disk(w, s, z, 2.12, RED, .13, n)
    for i in range(12):
        a = tau * i / 12
        u, v = cos(a), sin(a)

        def at(r, t, out=.18):
            return w.pt(s + r * u - t * v, z + r * v + t * u, out)
        tint = GLOW if i % 12 not in (2, 7) else PANE
        m.quad(at(.55, -.07), at(1.52, -.34), at(1.52, .34), at(.55, .07), tint)
        if m.detail:
            c = at(1.52, 0)
            for q in range(5):
                b, e = -pi / 2 + pi * q / 5, -pi / 2 + pi * (q + 1) / 5
                m.tri(c, at(1.52 + .34 * cos(b), .34 * sin(b)), at(1.52 + .34 * cos(e), .34 * sin(e)), tint)
        else:
            m.quad(at(1.52, -.34), at(1.84, -.17), at(1.84, .17), at(1.52, .34), tint)
    if m.detail:
        disk(w, s, z, .42, DARK, .19, 12)
        w.panel(s, z - .22, .12, .44, GLOW, .22)
        w.panel(s, z - .06, .44, .12, GLOW, .22)


def front(m):
    w = m.wall((AX - 6.6, FRONT), (AX + 6.95, FRONT))
    c = 6.6
    # The gable stands above the roof as a parapet, stepped at its south end.
    upright(m, w, [(0, -.35), (w.length, -.35), (w.length, 15.6), (c + 5.4, 15.9), (c, 19.25), (0, 15.2)],
            1.15, STONE)
    for s0, z0, s1, z1 in ((0, 15.2, c, 19.25), (c, 19.25, c + 5.45, 15.9)):
        upright(m, w, [(s0, z0), (s1, z1), (s1, z1 + .55), (s0, z0 + .55)], 1.5, DARK, .18, cap=RED)
    w.box(w.length - .72, 15.35, 1.75, 1.6, .72, DARK, -.5)
    w.box(c, 19.35, .7, 1.5, .65, RED, -.55)
    w.box(w.length / 2, -.35, w.length, .5, 2.75, DARK, 0)
    w.box(w.length / 2, 6.6, w.length, .4, .3, RED, 0)
    w.box(w.length / 2, 12.55, w.length, .36, .3, RED, 0)
    # Stepped blind arcade under the gable
    for i in range(-4, 5):
        s, top = c + i * 1.28, 18.15 - .74 * abs(i) * 1.28 * .84
        if m.detail:
            w.arch(s, 12.85, 1.0, top - 12.85, BUFF, .05, 8)
            for q in range(1, int((top - 13.2) / .95)):
                w.panel(s, 12.95 + q * .95, .98, .42, RED, .07)
            band(w, s, top - .5, .5, .66, DARK, .08, 8)
            if i < 4:
                x, y = w.xy(s + .64, .12)
                low = 18.15 - .74 * max(abs(i), abs(i + 1)) * 1.28 * .84 - .5
                m.column(x, y, 12.85, .13, low - 12.85, RED, 6, cap=False)
                w.box(s + .64, low, .36, .3, .3, RED, .1)
        elif abs(i) < 4:
            w.arch(s, 12.85, .95, top - 12.85, RED if i % 2 else BUFF, .06, 3)
    w.arch(c, 13.9, .42, 1.5, GLOW, .12, 6 if m.detail else 3)
    rose(m, w, c, 9.65)
    for t in (-4.35, 4.35):
        s = c + t
        arched(m, w, s, 7.1, .85, 2.0, GLOW if t > 0 else PANE, trim=.32, out=.05)
        if m.detail:
            band(w, s, 8.68, .74, 1.0, DARK, .07, 8)
            for q in (-.46, .46):
                w.arch(s + q, 9.85, .72, 2.3, BUFF, .06, 8)
                w.panel(s + q, 10.5, .7, .4, RED, .08)
                w.panel(s + q, 11.25, .7, .3, RED, .08)
                band(w, s + q, 11.79, .36, .52, DARK, .08, 8)
            x, y = w.xy(s, .12)
            m.column(x, y, 9.85, .1, 1.95, RED, 6, cap=False)
        else:
            w.panel(s, 9.85, 1.6, 2.1, BUFF, .06)
    for t in (-4.75, 4.6):
        group(m, w, c + t, 3.1, 3, .34, 1.35, .56, VOID)
    portal(m)


def portal(m):
    half, y0 = 3.4, -23.6
    w = m.wall((AX - half, y0), (AX + half, y0))
    depth = FRONT - y0 + .2
    upright(m, w, [(0, -.35), (2 * half, -.35), (2 * half, 4.95), (half, 7.55), (0, 4.95)], depth, STONE)
    for a, b in ((-.12, half), (2 * half + .12, half)):
        roof(m, [w.pt(a, 5.02, -.25), w.pt(b, 7.72, -.25), w.pt(b, 7.72, -depth), w.pt(a, 5.02, -depth)], SLATE)
    for s0, z0, s1, z1 in ((-.18, 4.78, half, 7.55), (half, 7.55, 2 * half + .18, 4.78)):
        upright(m, w, [(s0, z0), (s1, z1), (s1, z1 + .42), (s0, z0 + .42)], .6, RED, .16)
    w.box(half, 7.75, .42, .5, .42, RED, -.1)
    n = 16 if m.detail else 6
    # Receding orders of the round arch. The tympanum is left plain.
    for r, tint, out in ((2.42, DARK, .05), (2.1, RED, .08), (1.86, DARK, .11), (1.62, RED, .14)):
        if m.detail or r in (2.42, 1.62):
            c = w.pt(half, 3.75, out)
            for i in range(n):
                m.tri(c, w.pt(half + r * cos(pi * i / n), 3.75 + r * sin(pi * i / n), out),
                      w.pt(half + r * cos(pi * (i + 1) / n), 3.75 + r * sin(pi * (i + 1) / n), out), tint)
    w.box(half, 3.35, 5.3, .3, .42, RED, .1)
    w.panel(half, .55, 2.7, 2.8, VOID, .06)
    for t in (-.64, .64):
        w.panel(half + t, .6, 1.2, 2.68, DOOR, .1)
    if m.detail:
        for t in (-.64, .64):
            for z in (1.0, 2.6):
                w.panel(half + t, z, 1.1, .07, IRON, .13)
        for t in (-2.35, -1.95, -1.58, 1.58, 1.95, 2.35):
            x, y = w.xy(half + t, .2)
            m.column(x, y, 1.45, .13, 1.7, RED, 8, cap=False)
            w.box(half + t, 3.1, .34, .34, .27, RED, .2)
        for t in (-1.95, 1.95):
            w.box(half + t, 0, 1.25, .62, 1.45, RED, .15)
        for q in range(1, 9):
            for sgn in (-1, 1):
                w.box(half + sgn * q * .38, 7.2 - q * .3, .16, .16, .32, DARK, .05)
    for i in range(4 if m.detail else 2):
        k = 1 if m.detail else 2
        w.box(half, 0, 3.6 - .2 * i, 1.2 - .28 * i * k, .14 * (i * k + 1), STEP, .5 - .14 * i * k)
    m.light(*w.xy(half, 1.4), 2.6, 5, "ffce8f")


def shoulder(m):
    """Lean-to south of the front gable, with the slim stone turret behind it."""
    x0, x1, y0, y1 = 6.2, 9.5, -21.0, -17.6
    f = m.wall((x0, y0), (x1, y0))
    upright(m, f, [(0, -.35), (x1 - x0, -.35), (x1 - x0, 10.7), (0, 12.75)], y1 - y0, STONE)
    roof(m, [(x0, y0 + .5, 12.85), (x1 + .2, y0 + .5, 10.68), (x1 + .2, y1, 10.68), (x0, y1, 12.85)], SLATE)
    upright(m, f, [(0, 12.7), (x1 - x0 + .2, 10.55), (x1 - x0 + .2, 11.05), (0, 13.2)], .55, RED, .14)
    f.box((x1 - x0) / 2, -.35, x1 - x0 + .2, .5, 2.75, DARK, 0)
    f.box((x1 - x0) / 2, 6.6, x1 - x0, .36, .3, RED, 0)
    arched(m, f, 1.6, 7.1, .8, 2.3)
    group(m, f, 1.6, 3.1, 3, .34, 1.35, .56, VOID)
    e = m.wall((x1, y0), (x1, y1))
    for s in (.95, 2.45):
        arched(m, e, s, 8.55, .6, 1.4)
    if m.detail:
        band(f, 1.6, 9.0, .62, .9, DARK, .07, 8)
        for i in range(7):
            e.box(.3 + i * .47, 10.2, .2, .2, .34, DARK, .05)
        for i in range(5):
            f.box(.45 + i * .62, 12.05 - i * .4, .2, .2, .4, DARK, .05)
        e.box(1.7, 10.52, 3.4, .3, .16, COPPER, .1)
    # Turret
    tx, ty = 8.35, -16.2
    m.box(tx, ty, 0, 2.35, 2.55, 17.5, STONE, top=False, bottom=False)
    m.box(tx, ty, 17.4, 2.6, 2.8, .35, DARK)
    m.box(tx, ty, 17.75, 2.72, 2.92, .75, STONE)
    m.box(tx, ty, 18.5, 1.9, 2.1, 1.3, VOID, top=False, bottom=False)
    for sx in (-1, 1):
        for sy in (-1, 1):
            m.box(tx + sx * 1.06, ty + sy * 1.16, 18.5, .6, .6, 1.25, STONE, top=False, bottom=False)
    m.box(tx, ty, 19.72, 2.72, 2.92, .42, STONE, top=False)
    eave = rectangle(tx, ty, 3.1, 3.3)
    m.prism(eave, 20.1, 20.26, DARK, cap=False, bottom=True)
    m.prism(eave, 20.26, 21.1, SPIRE, cap=False, roof=rectangle(tx, ty, .04, .04))
    for w in m.walls(rectangle(tx, ty, 2.72, 2.92)):
        c = w.length / 2
        if m.detail:
            x, y = w.xy(c, -.22)
            m.column(x, y, 18.5, .13, 1.0, BUFF, 6, cap=False)
            w.box(c, 19.45, .42, .4, .28, BUFF, -.2)
            w.box(c, 18.42, 1.7, .3, .12, BUFF, .02)
            for i in range(4):
                w.box(c + (i - 1.5) * .68, 17.15, .3, .3, .62, STONE, -.04)
                w.arch(c + (i - 1.5) * .68 + .34, 17.72, .3, .4, VOID, .03, 4) if i < 3 else None


def porch(m):
    """Gabled south porch, its ridge parallel to 38th Street."""
    x0, x1, y0, y1, yr = 9.4, 14.2, -20.8, -16.2, -18.5
    s = m.wall((x1, y0), (x1, y1))
    n = yr - y0
    upright(m, s, [(0, -.35), (y1 - y0, -.35), (y1 - y0, 6.55), (n, 8.1), (0, 6.55)], x1 - x0, STONE)
    for y in (y0 - .2, y1 + .1):
        roof(m, [(x0, y, 6.55), (x1 - .35, y, 6.55), (x1 - .35, yr, 8.24), (x0, yr, 8.24)], SLATE)
    for a, za, b, zb in ((-.22, 6.42, n, 8.08), (n, 8.08, y1 - y0 + .1, 6.42)):
        upright(m, s, [(a, za), (b, zb), (b, zb + .4), (a, za + .4)], .55, RED, .14)
    s.box(n, 8.3, .42, .5, .32, RED, -.12)
    w = m.wall((x0, y0), (x1, y0))
    w.box(w.length / 2, -.35, w.length + .1, .4, 1.55, DARK, 0)
    s.box(s.length / 2, -.35, s.length, .4, 1.55, DARK, 0)
    k = 14 if m.detail else 5
    c = 2.0
    w.arch(c, 0, 3.0, 5.25, DARK, .22, k)
    w.arch(c, .3, 2.1, 4.75, VOID, .27, k)
    w.panel(c, .4, 1.35, 2.5, DOOR, .29)
    s.arch(n, 2.3, 2.95, 3.9, DARK, .05, k)
    s.arch(n, 2.4, 2.45, 3.55, STONE, .08, k)
    for i in range(3):
        s.arch(n + (i - 1) * .74, 2.4, .56, 2.4, VOID, .12, 6 if m.detail else 3)
    s.box(n, 2.1, 2.9, .4, .3, RED, .08)
    if m.detail:
        band(w, c, 3.75, 1.05, 1.27, RED, .26, 14)
        for t in (-1.28, 1.28):
            x, y = w.xy(c + t, .32)
            m.column(x, y, .9, .14, 2.55, RED, 8, cap=False)
            w.box(c + t, 3.45, .42, .4, .3, RED, .3)
        for i in range(6):
            t = -.88 + i * .35
            m.beam(w.pt(c + t, .35, .34), w.pt(c + t, 2.95 + .35 * cos(t), .34), .03, IRON, 3)
        for z in (1.0, 2.2, 2.85):
            w.panel(c, z, 1.95, .06, IRON, .35)
        for t in (-.37, .37):
            x, y = s.xy(n + t, .16)
            m.column(x, y, 2.4, .09, 1.95, RED, 6, cap=False)
        w.box(c, 0, 2.7, .8, .15, STEP, .45)
        for i in range(9):
            w.box(.3 + i * .53, 6.15, .24, .2, .32, DARK, .05)


# Nave, aisles, transepts and apse ---------------------------------------

def nave(m):
    x0, x1, y0, yc = AX - 6.2, AX + 6.2, FRONT + 1.0, 15.9
    k = 14 if m.detail else 8
    arc = [(AX + 6.2 * cos(pi * i / k), yc + 6.2 * sin(pi * i / k)) for i in range(k + 1)]
    body = [(x0, y0), (x1, y0)] + arc
    m.sides(body, -.35, body, EAVE - .3, STONE)

    def grow(r):
        a = [(AX + r * cos(pi * i / k), yc + r * sin(pi * i / k)) for i in range(k + 1)]
        return [(AX - r, y0), (AX + r, y0)] + a
    gutter = grow(6.5)
    m.prism(gutter, EAVE - .32, EAVE, COPPER, cap=COPPER, bottom=True)
    edge = grow(6.25)
    apex = (AX, yc + .4, RIDGE)
    for sgn, i in ((1, 2), (-1, -1)):
        roof(m, [(AX, y0, RIDGE), (AX + sgn * 6.25, y0, EAVE + .02), (*edge[i], EAVE + .02), apex], SLATE)
    for p, q in zip(edge[2:], edge[3:]):
        roof(m, [apex, (*p, EAVE + .02), (*q, EAVE + .02)], SLATE)
    m.box(AX, (y0 + yc) / 2, RIDGE - .08, .26, yc - y0, .13, SLATE)
    # Long skylight laid over the ridge just ahead of the apse
    for sgn in (-1, 1):
        def at(t, y):
            return AX + sgn * t, y, RIDGE - t * .589 + .2
        roof(m, [at(0, 13.4), at(2.5, 13.4), at(2.5, 14.6), at(0, 14.6)], glass("49545a"))
    # Clerestory. The same few bays stay lit in both versions.
    for side, a, b in ((1, (x1, y0), (x1, yc)), (0, (x0, yc), (x0, y0))):
        w = m.wall(a, b)
        for i in range(6):
            y = -11.2 + 4.55 * i
            s = y - y0 if side else yc - y
            on = (side, i) in ((1, 1), (1, 4), (0, 2), (0, 5))
            arched(m, w, s, 10.75, 1.45, 3.35, GLOW if on else PANE, trim=.18)
            if m.detail:
                band(w, s, 13.38, .9, 1.2, DARK, .06, 8)
                w.panel(s, 10.8, .06, 3.1, IRON, .13)
                for z in (11.6, 12.4, 13.2):
                    w.panel(s, z, 1.4, .05, IRON, .13)
                if i % 2:
                    w.box(s + 2.27, 10.2, .13, .13, 4.5, IRON, .12)
        if m.detail:
            for i in range(40):
                w.box(1.2 + i * .9, 14.38, .32, .2, .3, DARK, .06)
    for i in range(1, 7):
        t, r = pi * i / 7, 6.26
        c, s = cos(t), sin(t)
        x, y = AX + r * c, yc + r * s
        w = m.wall((x + s, y - c), (x - s, y + c))
        arched(m, w, 1, 9.3, .95, 3.6, GLOW if i in (3, 4) else PANE, trim=.16, out=.02)


def aisles(m):
    # North aisle on Ludlow Street, with its flat coping
    m.box(-9.9, -2.2, -.35, 6.2, 29.6, 7.75, STONE, top=False, bottom=False)
    m.box(-12.85, -2.2, 7.3, .5, 29.6, .22, BUFF)
    roof(m, [(-12.65, -16.9, 7.42), (-12.65, 12.8, 7.42), (-6.8, 12.8, 10.15), (-6.8, -16.9, 10.15)], SLATE)
    w = m.wall((-13, 12.6), (-13, -16.75))
    w.box(w.length / 2, -.35, w.length, .3, 1.75, DARK, 0)
    for i in range(6):
        s = 2.6 + i * 4.8
        for q in (-.72, .72):
            arched(m, w, s + q, 2.6, .92, 3.1, GLOW if i in (1, 4) and q > 0 else PANE, trim=.16)
        if m.detail:
            w.box(s + 2.4, -.35, .8, .7, 6.35, STONE, .1) if i < 5 else None
            w.panel(s, 6.3, 3.4, .2, DARK, .05)
    # South aisle rises above the glazed link
    m.box(9.4, -1.9, -.35, 8.0, 29.4, 7.65, STONE, top=False, bottom=False)
    m.box(13.25, -1.9, 7.2, .5, 29.4, .22, RED)
    end = m.wall((5.4, -16.45), (13.4, -16.45))
    upright(m, end, [(0, 7), (8, 7), (8, 7.2), (0, 10.17)], .3, STONE)
    roof(m, [(5.4, -16.5, 10.2), (5.4, 12.8, 10.2), (13.05, 12.8, 7.36), (13.05, -16.5, 7.36)], SLATE)


def transepts(m):
    # North: hipped at Ludlow Street
    y0, y1, yr = 12.7, 18.3, 15.4
    m.box(-9.9, 15.5, -.35, 6.5, 5.6, 10.85, STONE, top=False, bottom=False)
    a, z, r = -13.35, 10.5, 12.9
    roof(m, [(-6.6, y0 - .2, z), (a, y0 - .2, z), (-11.3, yr, r), (-6.6, yr, r)], SLATE)
    roof(m, [(-6.6, y1 + .2, z), (a, y1 + .2, z), (-11.3, yr, r), (-6.6, yr, r)], SLATE)
    roof(m, [(a, y0 - .2, z), (a, y1 + .2, z), (-11.3, yr, r)], SLATE)
    m.box(-10, 15.5, 10.22, 6.7, 6.0, .28, COPPER, top=False)
    w = m.wall((-13.15, y1), (-13.15, y0))
    for i, q in enumerate((-1.35, 0, 1.35)):
        arched(m, w, 2.8 + q, 4.3, .85, 4.2 + (.6 if i == 1 else 0), GLOW if i == 1 else PANE)
    if m.detail:
        w.box(2.8, 3.5, 5.6, .24, .22, RED, 0)
        for i in range(8):
            w.box(.35 + i * .7, 9.85, .26, .2, .32, DARK, .05)
    w.panel(2.8, .1, 1.3, 2.3, DOOR, .06)
    # South: a short hip, then a steep slope down to the low wall
    m.box(7.65, 15.8, -.35, 4.7, 5.9, 10.85, STONE, top=False, bottom=False)
    a = 10.1
    for y in (12.7, 18.95):
        roof(m, [(5.4, y, z), (a, y, z), (7.6, 15.7, 12.85), (5.4, 15.7, 12.85)], SLATE)
    roof(m, [(a, 12.7, z), (a, 18.95, z), (7.6, 15.7, 12.85)], SLATE)
    e = m.wall((10, 12.85), (12.9, 12.85))
    upright(m, e, [(0, -.35), (2.9, -.35), (2.9, 5.5), (0, 10.4)], 5.9, STONE)
    roof(m, [(10, 12.7, 10.5), (13.05, 12.7, 5.45), (13.05, 18.9, 5.45), (10, 18.9, 10.5)], SLATE)
    # Low ambulatory around the apse, with a flat roof and sloping rims
    n, s, b, f = -13.4, 12.6, 22.6, 18.2
    m.box((n + s) / 2, (b + f) / 2, -.35, s - n, b - f, 6.05, STONE, top=False, bottom=False)
    flat = "8b8983"
    roof(m, [(n + 1.8, f, 7.8), (s - 1.2, f, 7.75), (s - 1.2, b - .1, 7.75), (n + 1.8, b - .1, 7.8)], flat)
    roof(m, [(n - .1, f, 5.75), (n + 1.8, f, 7.8), (n + 1.8, b, 7.8), (n - .1, b, 5.75)], SLATE)
    roof(m, [(s - 1.2, f, 7.75), (s + .1, f, 5.7), (s + .1, b, 5.7), (s - 1.2, b, 7.75)], SLATE)
    back = m.wall((s, b), (n, b))
    upright(m, back, [(0, 5.6), (s - n, 5.6), (s - n - 1.8, 7.78), (1.2, 7.75)], .3, STONE)
    front_edge = m.wall((n, f), (n + 1.8, f))
    m.tri(front_edge.pt(0, 5.7), front_edge.pt(1.8, 5.7), front_edge.pt(1.8, 7.8), STONE)
    if m.detail:
        for i in range(11):
            m.box(n + 3 + i * 2.05, 22.0, 7.78, .1, 1.1, .08, "a5a29a")
        for i in range(5):
            arched(m, back, 3.4 + i * 4.9, 2.4, .9, 2.2, trim=.14)


def link(m):
    """Glazed 2015 entrance hall between the aisle and its tall neighbour."""
    x0, x1, y0, y1 = 13.5, 17.6, -17.3, 12.8
    skin = glass("46555c")
    m.box((x0 + x1) / 2, (y0 + y1) / 2, 0, x1 - x0, y1 - y0, 6.7, skin, top=False, bottom=False)
    roof(m, [(x0, y0, 7.42), (x1, y0, 6.85), (x1, y1, 6.85), (x0, y1, 7.42)], glass("5a6c74"))
    w = m.wall((x0, y0), (x1, y0))
    upright(m, w, [(-.05, 6.55), (w.length + .1, 6.55), (w.length + .1, 6.98), (-.05, 7.55)], .4, metal("767d80"), .08)
    for i in range(4 if m.detail else 3):
        n = 3 if m.detail else 2
        w.box(w.length * i / n, 0, .17, .2, 6.6, FRAME, .08)
    for z in (1.1, 2.9, 4.7) if m.detail else (2.9,):
        w.box(w.length / 2, z, w.length, .18, .15, FRAME, .08)
    for i, z in ((0, 1.35), (1, 1.35), (1, 3.15)):
        w.panel(w.length * (i + .5) / 3, z, 1.05, 1.4, warm("7a6a56"), .05)
    if m.detail:
        side = m.wall((x1, y0), (x1, y1))
        for z in (2.9, 5.2):
            side.panel(side.length / 2, z, side.length, .1, metal("767d80"), .04)
        for i in range(1, 11):
            side.panel(side.length * i / 11, 0, .1, 6.6, metal("767d80"), .05)
            y = y0 + (y1 - y0) * i / 11
            m.beam((x0, y, 7.46), (x1, y, 6.9), .06, metal("a4acae"), 3)
        m.beam((x1, y0, 6.88), (x1, y1, 6.88), .09, metal("a4acae"), 4)


def garden(m):
    """Planting bed beside the porch and its freestanding, unlettered panel."""
    roof(m, [(14.6, -23.2, .12), (17.9, -23.2, .12), (17.9, -17.9, .12), (14.6, -17.9, .12)], "7b7a54")
    m.box(15.4, -22.6, .9, 2.1, .14, 1.3, "7a2230")
    for t in (-.9, .9):
        m.box(15.4 + t, -22.6, 0, .13, .13, .9, "5d1c26")
    if m.detail:
        for x, y, r in ((15.2, -21.2, .5), (16.4, -21.6, .6), (17.3, -20.6, .55), (15.6, -19.7, .6),
                        (16.9, -19.2, .65), (15.2, -18.5, .5)):
            m.ellipsoid(x, y, r * .6, r, r, r * .75, leaf("7c8255"), 7, 4)


def build(m):
    tower(m)
    front(m)
    shoulder(m)
    porch(m)
    nave(m)
    aisles(m)
    transepts(m)
    link(m)
    garden(m)
