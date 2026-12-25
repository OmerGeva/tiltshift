"""Stones Throw Condominiums · 2311 Nueces Street, Austin, Texas.

Local +X runs from the Nueces frontage to the alley, +Y toward West 24th.
Two stepped shed-roofed wings face each other across two low cross gables
and a small open court.
"""
from art import glass, metal, pavers, standing_seam, warm

PLACE = {'name': 'Stones Throw Condominiums',
 'at': [-97.7433865, 30.2873257],
 'angle': -5.4,
 'group': 'building',
 'view': [-.6, -.4, 5.4, 19.9, 50, 62],
 'detail': 60,
 'replace': [[-.75, 0, 24.6, 15.8]],
 'anchor': [-.4, -.4, 14.2]}

BASE = -.55
FLOORS = (.12, 2.98, 5.92)
STUCCO = "d3c1a4"
SHADE = "b9a78d"
TRIM = "efe9dc"
RAIL = metal("3f6663")
ROOF = standing_seam("a9b2b8")
FASCIA = metal("8e989f")
PANE = glass("41535c")
ROOM = warm("4b5558")
VOID = "35383a"
WOOD = "9a7350"


def slab(m, pts, paint, edge, depth=.24):
    """A roof plane with a real edge. Points run counterclockwise from above."""
    low = [(x, y, z-depth) for x, y, z in pts]
    m.quad(*pts, paint)
    m.quad(*low[::-1], edge)
    for i in range(4):
        j = (i+1) % 4
        m.quad(low[i], low[j], pts[j], pts[i], edge)


def shed(m, x0, x1, outer, inner, low, high, eave, ends=(.25, .25), sides=True):
    """One wing segment. The roof climbs from its outer eave to the inner wall."""
    south = outer < inner
    k = (high-low)/abs(inner-outer)
    sign = -1 if south else 1
    over = (x0-ends[0], x1+ends[1])
    a, b = (over[0], outer+sign*eave, low-k*eave), (over[1], outer+sign*eave, low-k*eave)
    c, d = (over[1], inner, high), (over[0], inner, high)
    slab(m, [a, b, c, d] if south else [d, c, b, a], ROOF, FASCIA)
    # The plaster stops just inside the sloping roof deck.
    zo, zi = low-.12, high-.12
    y0, y1 = (outer, inner) if south else (inner, outer)
    z0, z1 = (zo, zi) if south else (zi, zo)
    m.quad((x0, y0, BASE), (x1, y0, BASE), (x1, y0, z0), (x0, y0, z0), STUCCO)
    m.quad((x1, y1, BASE), (x0, y1, BASE), (x0, y1, z1), (x1, y1, z1), STUCCO)
    if sides:
        m.quad((x1, y0, BASE), (x1, y1, BASE), (x1, y1, z1), (x1, y0, z0), STUCCO)
        m.quad((x0, y1, BASE), (x0, y0, BASE), (x0, y0, z0), (x0, y1, z1), STUCCO)


def panes(m, w, s, z, cols, rows, width, height, lit=(), gap=.14):
    """A white-framed window group. Occupied panes match at both scales."""
    tw, th = cols*width+(cols-1)*gap, rows*height+(rows-1)*gap
    if m.detail:
        w.panel(s, z-.09, tw+.18, th+.18, TRIM, .045)
        w.box(s, z-.17, tw+.34, .16, .09, TRIM, .06)
    else:
        w.panel(s, z, tw, th, PANE, .045)
    for i in range(cols):
        for j in range(rows):
            on = (i, j) in lit
            if m.detail or on:
                w.panel(s-tw/2+width/2+i*(width+gap), z+j*(height+gap),
                        width, height, ROOM if on else PANE, .085)


def triple(m, w, s, z, lit=()):
    """Three windows across and two high, as in the living rooms."""
    panes(m, w, s, z+.42, 3, 2, .92, .86, lit)


def single(m, w, s, z, on=False):
    panes(m, w, s, z+.92, 1, 1, 1.08, 1.22, ((0, 0),) if on else ())


def slider(m, w, s, z, on=False):
    if m.detail:
        w.panel(s, z+.03, 2.0, 2.2, metal("4b5254"), .045)
        for i in (-1, 1):
            w.panel(s+i*.47, z+.1, .86, 2.03, ROOM if on and i > 0 else PANE, .085)
    else:
        w.panel(s, z+.03, 2.0, 2.2, PANE, .045)
        if on:
            w.panel(s+.47, z+.1, .86, 2.03, ROOM, .085)


def railing(m, a, b, z):
    """Horizontal green metal bars, seen from an upper balcony."""
    w = m.wall(a, b)
    if m.detail:
        for h in (.24, .5, .76):
            w.box(w.length/2, z+h, w.length, .035, .04, RAIL)
        n = max(1, round(w.length/1.4))
        for i in range(n+1):
            w.box(i*w.length/n, z, .06, .06, 1.05, RAIL)
    w.box(w.length/2, z+1.02, w.length, .075, .07, RAIL)


def build(m):
    # Six shed roofs. Heights at the wall lines follow the laser returns.
    shed(m, -12.95, -4.65, -8.65, -4.0, 9.48, 12.43, .35)
    shed(m, -4.65, .5, -7.4, -4.0, 9.45, 11.78, .55, (0, 0), False)
    shed(m, .5, 12.2, -8.8, -3.0, 9.38, 13.2, .5)
    shed(m, -12.95, -4.7, 8.0, 3.1, 9.12, 12.32, .3)
    shed(m, -4.7, .55, 6.85, 3.1, 9.22, 11.63, .3, (0, 0), False)
    shed(m, .55, 12.2, 8.0, 2.0, 9.32, 13.17, .3)

    # Lower north-south gables close the two ends of the court.
    for x0, xr, x1, z0, zr, z1, y0, y1 in (
            (-10.15, -6.65, -3.55, 9.08, 11.36, 9.38, -4.0, 3.1),
            (1.9, 7.65, 12.45, 9.13, 12.52, 9.4, -3.0, 2.0)):
        slab(m, [(x0, y0, z0), (xr, y0, zr), (xr, y1, zr), (x0, y1, z0)], ROOF, FASCIA)
        slab(m, [(xr, y0, zr), (x1, y0, z1), (x1, y1, z1), (xr, y1, zr)], ROOF, FASCIA)
        if m.detail:
            m.box(xr, (y0+y1)/2, zr-.02, .32, y1-y0, .07, FASCIA, bottom=False)
    # Narrow roofs over the two court galleries.
    slab(m, [(-3.55, 2.0, 9.45), (1.9, 2.0, 9.45), (1.9, 3.1, 10.0), (-3.55, 3.1, 10.0)],
         ROOF, FASCIA, .18)
    slab(m, [(-3.55, -4.0, 9.85), (1.9, -4.0, 9.85), (1.9, -2.6, 9.2), (-3.55, -2.6, 9.2)],
         ROOF, FASCIA, .18)

    # Upper rooms bridge covered parking at the street and alley.
    for x, back, y0, y1, side in ((-9.9, -5.1, -4.0, 3.1, -1), (12.2, 7.3, -3.0, 2.0, 1)):
        for xx, z0, z1, tint in ((x, 2.72, 9.2, STUCCO), (back, BASE, 2.72, VOID)):
            a, b = ((xx, y1), (xx, y0)) if side < 0 else ((xx, y0), (xx, y1))
            m.quad((*a, z0), (*b, z0), (*b, z1), (*a, z1), tint)
        lo, hi = sorted((x, back))
        m.quad((lo, y1, 2.72), (hi, y1, 2.72), (hi, y0, 2.72), (lo, y0, 2.72), SHADE)
        m.quad((lo, y0, .05), (hi, y0, .05), (hi, y1, .05), (lo, y1, .05), "8b8984")
        m.box(x-side*.2, (y0+y1)/2, BASE, .34, .34, 3.27, STUCCO, top=False, bottom=False)
        m.light((x+back)/2, (y0+y1)/2, 2.5, 4.2, "ffc98a", True)

    # Court, with entry galleries tucked below the narrow roofs.
    for x, y0, y1 in ((-3.75, -4.0, 3.1), (2.1, 3.1, -4.0)):
        m.quad((x, y0, 0), (x, y1, 0), (x, y1, 9.25), (x, y0, 9.25), STUCCO)
    m.box(-.82, -.45, -.12, 5.84, 7.1, .2, pavers("bcae9c"), bottom=False)
    for z in FLOORS[1:]:
        m.box(-.82, 2.55, z-.22, 5.84, 1.1, .22, SHADE)
        m.box(-.82, -3.3, z-.22, 5.84, 1.4, .22, SHADE)
        railing(m, (-3.72, 2.05), (2.07, 2.05), z)
        railing(m, (2.07, -2.65), (-3.72, -2.65), z)
    if m.detail:
        for z in FLOORS:
            for face in (m.wall((-3.72, 3.1), (2.07, 3.1)), m.wall((2.07, -4.0), (-3.72, -4.0))):
                for s in (1.3, 4.4):
                    face.panel(s, z+.03, .92, 2.08, "6b4f42", .05)
    m.light(-.8, -.2, 2.6, 4.5, "ffc98a", False)

    # Street ends of the wings.
    front_s = m.wall((-12.95, -4.0), (-12.95, -8.65))
    front_n = m.wall((-12.95, 8.0), (-12.95, 3.1))
    triple(m, front_s, 2.35, FLOORS[0], ((0, 0), (0, 1)))
    triple(m, front_s, 2.35, FLOORS[1])
    triple(m, front_s, 2.35, FLOORS[2], ((1, 0), (2, 0), (1, 1), (2, 1)))
    triple(m, front_n, 2.45, FLOORS[0])
    triple(m, front_n, 2.45, FLOORS[1], ((1, 0), (1, 1)))
    triple(m, front_n, 2.45, FLOORS[2])
    recess = m.wall((-9.9, 3.1), (-9.9, -4.0))
    for f, z in enumerate(FLOORS[1:]):
        for i, s in enumerate((1.9, 5.2)):
            slider(m, recess, s, z, (f, i) == (0, 1))
            a, b = recess.xy(s-1.15, .13), recess.xy(s+1.15, .13)
            railing(m, a, b, z)

    # Side elevations. The pulled-back middle bays hold balconies.
    south = m.wall((-12.95, -8.65), (-4.65, -8.65))
    slider(m, south, 5.9, FLOORS[0], True)
    triple(m, south, 2.4, FLOORS[0])
    triple(m, south, 2.4, FLOORS[1], ((2, 0), (2, 1)))
    single(m, south, 6.4, FLOORS[1])
    triple(m, south, 2.4, FLOORS[2])
    single(m, south, 6.4, FLOORS[2], True)
    north = m.wall((-4.7, 8.0), (-12.95, 8.0))
    for f, z in enumerate(FLOORS):
        single(m, north, 1.9, z, f == 1)
        triple(m, north, 5.8, z, ((0, 0), (1, 0), (0, 1), (1, 1)) if f == 2 else ())
    se = m.wall((.5, -8.8), (12.2, -8.8))
    ne = m.wall((12.2, 8.0), (.55, 8.0))
    for k, w in enumerate((se, ne)):
        for f, z in enumerate(FLOORS):
            if f:
                triple(m, w, 2.4, z, ((0, 0), (0, 1)) if (f+k) == 2 else ())
                single(m, w, 5.9, z, (f, k) == (2, 1))
                triple(m, w, 9.3, z, ((1, 0), (2, 0)) if (f, k) == (1, 0) else ())
            else:
                for s in (2.4, 5.9, 9.3):
                    single(m, w, s, z, (k, s) == (1, 5.9))
    for k, (x0, x1, y, edge) in enumerate(((-4.65, .5, -7.4, -8.6), (-4.7, .55, 6.85, 7.95))):
        w = m.wall((x0, y), (x1, y)) if k == 0 else m.wall((x1, y), (x0, y))
        mid = (x0+x1)/2
        for f, z in enumerate(FLOORS):
            slider(m, w, 1.6, z, (f, k) in ((1, 0), (2, 1)))
            single(m, w, 4.1, z, (f, k) == (2, 0))
            if f:
                m.box(mid, (y+edge)/2, z-.2, x1-x0-.04, abs(edge-y)-.02, .2, SHADE)
                railing(m, *(((x0+.06, edge), (x1-.06, edge)) if k == 0 else
                             ((x1-.06, edge), (x0+.06, edge))), z)

    # Alley end, with smaller bedroom windows over the parking entrance.
    for i, (y0, y1) in enumerate(((-8.8, -3.0), (2.0, 8.0))):
        w = m.wall((12.2, y0), (12.2, y1))
        for f, z in enumerate(FLOORS):
            for j, s in enumerate((1.6, 4.3)):
                single(m, w, s, z, (i, f, j) in ((0, 2, 1), (1, 1, 0)))
    w = m.wall((12.2, -3.0), (12.2, 2.0))
    for f, z in enumerate(FLOORS[1:]):
        for s in (1.3, 3.7):
            single(m, w, s, z, f == 0 and s > 2)

    # Board fence around the ground-floor patio on the south side.
    for a, b in (((-9.0, -10.35), (.55, -10.35)), ((-9.0, -8.68), (-9.0, -10.3)),
                 ((.55, -10.3), (.55, -8.83))):
        w = m.wall(a, b)
        w.box(w.length/2, BASE, w.length, .07, 1.8-BASE, WOOD)
        if m.detail:
            w.box(w.length/2, 1.8, w.length, .13, .06, "b48a63")
