"""Rush Rhees Library, drawn from USGS lidar profiles.

Local frame: origin on the dome axis, +X toward the rear (east-northeast), the
portico faces -X. Heights in the recipe count from the entrance plaza, surveyed
at 174.0 m. build() lifts everything by LIFT at the end, since the map terrain
under the dome axis lies lower than that plaza.
"""
from math import cos, sin, tau, pi
from art import (brick, ashlar, shingle, glass, warm, window, washed, metal, glow,
                 standing_seam, circle, edges)

PLACE = dict(name="Rush Rhees Library", at=[-77.62845796, 43.12848742], angle=27.3,
             group="attraction", view=[-4, 0, 20, 18.25, 56, 36], detail=60,
             anchor=[0, 0, 60], replace=[])

LIFT = 3.06
BRICK = brick("98604f")
STONE = ashlar("ddd4c0")
TRIM = "e3dbc8"
CONCRETE = "cdc5b3"
SLATE = shingle("565c61")
GRAVEL = "b3aea3"
DARK = glass("34434f")
PANE = glass("4a5f6e")
FLOOD = washed("e6dcc6")
FLOODBRICK = washed("a26653")
COPPER = washed("7fb09c")
PATINA = standing_seam("7fb09c")


def pane(i, j, k):
    """Occupied rooms: the same choice at both detail levels."""
    n = (i*37 + j*61 + k*23 + i*j*11) % 19
    return window("6d7f88") if n in (2, 11) else warm("6b7d86") if n in (5, 8, 16) else DARK


def slab(m, w, s, z, wide, deep, high, paint, out):
    """A shallow moulding. The overview keeps its face and top edge."""
    if m.detail:
        w.box(s, z, wide, deep, high, paint, out)
        return
    d = out+deep/2
    w.panel(s, z, wide, high, paint, d)
    m.quad(w.pt(s-wide/2, z+high, d), w.pt(s+wide/2, z+high, d),
           w.pt(s+wide/2, z+high), w.pt(s-wide/2, z+high), paint)


def sash(m, w, s, z, wide, high, paint, bars=(1, 3), lintel=True):
    w.panel(s, z, wide, high, paint, .1)
    if m.detail:
        nx, nz = bars
        for i in range(1, nx+1):
            w.panel(s-wide/2+wide*i/(nx+1), z, .11, high, TRIM, .17)
        for i in range(1, nz+1):
            w.panel(s, z+high*i/(nz+1)-.05, wide, .09, TRIM, .15)
        w.box(s, z-.24, wide+.5, .34, .24, TRIM, .1)
    if lintel:
        w.panel(s, z+high, wide+.4, .42, TRIM, .12)


def classic(m, w, z0, bays, k, base, margin=0):
    """Three floors of brick, a string course and the entablature."""
    n = w.length
    slab(m, w, n/2, z0, n, .3, base-z0, STONE, .1)
    slab(m, w, n/2, 4.75, n, .3, .5, TRIM, .1)
    cornice(m, w)
    for i in range(bays):
        s = margin+(n-2*margin)*(i+.5)/bays
        for j, z in enumerate((1.75, 6.3, 9.8)):
            sash(m, w, s, z, 1.5, 2.15, pane(i, j, k), (1, 1))


def cornice(m, w):
    n = w.length
    slab(m, w, n/2, 13.0, n, .5, 2.05, STONE, .1)
    w.box(n/2, 15.05, n+.7, 1.1, .75, TRIM, .2)
    if m.detail:
        w.box(n/2, 13.75, n+.1, .62, .16, TRIM, .14)


def old_library(m):
    outline = [(-47, -29), (-31.2, -29), (-31.2, -21), (-10.5, -21),
               (-10.5, 21), (-31.2, 21), (-31.2, 29), (-47, 29)]
    m.sides(outline, -6, outline, 15.8, BRICK)
    front = m.wall((-47, 29), (-47, -29))
    n = front.length
    # Reading rooms behind the tall windows, four bays each side of the portico.
    for a in (0, 39):
        slab(m, front, a+9.5, -4, 19, .3, 5.1, STONE, .1)
        slab(m, front, a+9.5, 4.75, 19, .3, .5, TRIM, .1)
    cornice(m, front)
    for side in (0, 1):
        for i in range(4):
            y = 12.5+i*4.1
            s = 29-y if side else 29+y
            sash(m, front, s, 5.7, 2.45, 6.3,
                 warm("6b7d86") if (i+side) % 3 == 1 else DARK, (2, 4))
            sash(m, front, s, 1.75, 1.6, 2.1, pane(i, side, 4), (1, 1))
            edge = s + (-2.05 if side else 2.05)
            slab(m, front, edge, 5.25, .8, .34, 7.1, BRICK, .1)
            slab(m, front, edge, 12.35, 1.05, .5, .65, TRIM, .12)
    classic(m, m.wall((-47, -29), (-31.2, -29)), -5, 3, 1, .8, 1.3)
    classic(m, m.wall((-31.2, 29), (-47, 29)), -6, 3, 2, .8, 1.3)
    classic(m, m.wall((-31.2, -29), (-31.2, -21)), -5, 1, 3, .8)
    classic(m, m.wall((-31.2, 21), (-31.2, 29)), -6, 1, 5, .8)
    classic(m, m.wall((-31.2, -21), (-15, -21)), -6, 4, 6, .8, .6)
    classic(m, m.wall((-15, 21), (-31.2, 21)), -6, 4, 7, .8, .6)

    # Slate: outer slopes climb to one ridge, inner edges drop to flat decks.
    r, e, t = -39.1, 15.8, 20.0
    xf, xb = -47.65, -31.0
    m.quad((xf, 29.6, e), (xf, -29.6, e), (r, -21.5, t), (r, 21.5, t), SLATE)
    for q in (-1, 1):
        def face(*p):
            p = [(x, q*y, z) for x, y, z in p]
            m.quad(*(p if q < 0 else p[::-1]), SLATE)
        def tri(a, b, c, paint):
            p = [(x, q*y, z) for x, y, z in (a, b, c)]
            m.tri(*(p if q < 0 else p[::-1]), paint)
        tri((xf, 29.6, e), (xb, 29.6, e), (r, 21.5, t), SLATE)
        # Low pediment standing on the end cornice.
        tri((-46.6, 29.45, e), (-31.6, 29.45, e), (r, 29.45, 17.5), STONE)
        tri((-47.5, 29.7, e), (r, 29.7, 17.75), (r, 25.6, 17.75), SLATE)
        tri((r, 29.7, 17.75), (-30.7, 29.7, e), (r, 25.6, 17.75), SLATE)
        for x in (-47.5, -30.7):
            m.beam((x, q*29.6, e+.05), (r, q*29.6, 17.65), .2, TRIM, 4)
        face((xb, 29.6, e), (xb, 21.4, e), (r, 14, t), (r, 21.5, t))
        face((xb, 21.4, e), (-10.5, 21.4, e), (-10.5, 14, t), (r, 14, t))
        face((-10.5, 14, 13.4), (-37.6, 14, 13.4), (-37.6, 14, t), (-10.5, 14, t))
        tri((-37.6, 14, 19.4), (r, 14, t), (-37.6, 14, t), BRICK)
        tri((r, 14, t), (-37.6, 14, 19.4), (-37.6, 14, t), BRICK)
    m.quad((-37.6, -14, 16.4), (-37.6, 14, 16.4), (-37.6, 14, 19.4), (-37.6, -14, 19.4), BRICK)
    m.quad((r, -14, t), (-37.6, -14, 19.4), (-37.6, 14, 19.4), (r, 14, t), SLATE)


def west_court(m):
    """Flat decks, the atrium skylight and the small slate pavilion."""
    m.box(-34.85, 0, 13.4, 5.5, 28, 3.75, BRICK, top=GRAVEL, bottom=False)
    m.box(-28.8, 0, 13.4, 6.6, 28, .4, GRAVEL, bottom=False)
    ribs = 13 if m.detail else 1
    for i in range(ribs):
        y0, y1 = -12.4+24.8*i/ribs, -12.4+24.8*(i+1)/ribs-(.16 if m.detail else 0)
        tint = warm("86a3ac") if i in (4, 9) else glass("8fb0ba")
        m.quad((-32, y0, 14.2), (-28.8, y0, 15.7), (-28.8, y1, 15.7), (-32, y1, 14.2), tint)
        m.quad((-28.8, y0, 15.7), (-25.6, y0, 14.2), (-25.6, y1, 14.2), (-28.8, y1, 15.7), tint)
    m.beam((-28.8, -12.5, 15.7), (-28.8, 12.5, 15.7), .13, metal("d5dad6"), 4)
    for y in (-12.45, 12.45):
        p = [(-32, y, 14.2), (-25.6, y, 14.2), (-28.8, y, 15.7)]
        m.tri(*(p if y < 0 else p[::-1]), PANE)
    ring = [(-25.5, -14), (-10.5, -14), (-10.5, 14), (-25.5, 14)]
    pit = [(-24.8, -6), (-12, -6), (-12, 5.6), (-24.8, 5.6)]
    m.cap(ring, 16.55, GRAVEL, [pit[::-1]])
    m.quad((-25.5, 14, 13.6), (-25.5, -14, 13.6), (-25.5, -14, 16.55), (-25.5, 14, 16.55), BRICK)
    m.sides(pit[::-1], 13.6, pit[::-1], 16.55, BRICK)
    m.cap(pit, 13.6, GRAVEL)
    pavilion = [(-21.7, -5), (-16, -5), (-16, 5), (-21.7, 5)]
    m.sides(pavilion, 13.6, pavilion, 14.1, BRICK)
    a, b = (-18.85, -2.6, 15.75), (-18.85, 2.6, 15.75)
    c = [(*p, 14.1) for p in pavilion]
    m.tri(c[0], c[1], a, SLATE)
    m.tri(c[2], c[3], b, SLATE)
    m.quad(c[1], c[2], b, a, SLATE)
    m.quad(c[3], c[0], a, b, SLATE)
    m.box(-23.8, 12.3, 16.5, 7.3, 3.4, 4.3, BRICK, top=GRAVEL, bottom=False)
    m.box(-13.9, -9.5, 16.5, 2.6, 4.2, 1.1, metal("b8bcb8"), bottom=False)
    if m.detail:
        m.box(-35, 7.5, 17.15, 1.8, 2.6, .55, metal("b8bcb8"))
        m.box(-35, -9, 17.15, 1.6, 1.6, .5, metal("b8bcb8"))


def addition(m):
    """The 1970 wing wraps the old stack tower on three sides."""
    x0, x1, y1, cut = -15, 49.1, 29.3, 1.9
    band = [(x0, -y1), (x1-cut, -y1), (x1, -y1+cut), (x1, y1-cut), (x1-cut, y1), (x0, y1)]
    hole = [(-10.5, -23.3), (43.2, -23.3), (43.2, 23.3), (-10.5, 23.3)]
    old = [(x0, y1), (x0, 21), (-10.5, 21), (-10.5, 23.3), (43.2, 23.3), (43.2, -23.3),
           (-10.5, -23.3), (-10.5, -21), (x0, -21), (x0, -y1),
           (x1-cut, -y1), (x1, -y1+cut), (x1, y1-cut), (x1-cut, y1)]
    m.cap(old, 13.9, GRAVEL)
    m.cap(old[::-1], 9.2, CONCRETE)
    # Return faces of the overhanging gallery beside the old wings.
    for q in (-1, 1):
        w = m.wall((x0, -21), (x0, -y1)) if q < 0 else m.wall((x0, y1), (x0, 21))
        w.panel(3.4 if q < 0 else w.length-3.4, -6, 6.8, 15.2, BRICK, 0)
        w.panel(w.length/2, 9.2, w.length, 5.1, CONCRETE, 0)

    # A recessed dark wall shows as slots between the brick panels.
    inner = [(x0+.1, -27), (46.8, -27), (46.8, 27), (x0+.1, 27)]
    walls = m.walls(inner)
    for side, (w, bays) in enumerate(zip(walls[:3], (9, 8, 9))):
        n = w.length
        w.panel(n/2, -6, n, 15.2, DARK, 0)
        for i in range(bays+1):
            s = min(max(n*i/bays, .3), n-.3)
            m.box(*w.xy(s, .75), -6, .55, 1.3, 15.2, CONCRETE, w.angle, top=False, bottom=False)
        for i in range(bays):
            s, wide = n*(i+.5)/bays, n/bays-1.5
            slab(m, w, s, .35, wide, .8, 8.35, BRICK, .4)
            slab(m, w, s, -.05, wide+.15, .95, .4, CONCRETE, .46)
            if side != 1:
                slab(m, w, s, -6, wide, .5, 5.95, CONCRETE, .25)
            elif i in (1, 4, 6):
                w.panel(s, -3.6, wide*.6, 2.7, warm("56666d"), .1)
            if side == 1 and 2 <= i <= 5:
                w.box(s, .1, wide+.7, 1.3, 5.1, TRIM, 1)
                w.panel(s, .5, wide+.2, 4.3, glass("536c79"), 1.72)
                lit_at = {2: 1, 3: 2, 5: 0}.get(i)
                cell = (wide+.2)/4
                if lit_at is not None:
                    w.panel(s+(lit_at-1.5)*cell, .5, cell, 2.15, window("6d7f88"), 1.78)
                if m.detail:
                    for j in range(1, 4):
                        w.panel(s+(j-2)*cell, .5, .12, 4.3, TRIM, 1.84)
                    w.panel(s, 2.6, wide+.2, .12, TRIM, 1.86)

    # Glazed gallery: solid rails above and below a rhythm of thin fins.
    for side, w in enumerate([m.wall(a, b) for a, b in zip(band, band[1:])]):
        n = w.length
        w.panel(n/2, 9.2, n, 1.1, CONCRETE, 0)
        w.panel(n/2, 13.0, n, 1.3, CONCRETE, 0)
        w.panel(n/2, 10.3, n, 2.7, DARK if m.detail else glass("76797a"), -.45 if m.detail else 0)
        if m.detail:
            a, b = w.pt(0, 10.3, 0), w.pt(n, 10.3, 0)
            c, d = w.pt(n, 10.3, -.45), w.pt(0, 10.3, -.45)
            m.quad(a, b, c, d, CONCRETE)
        count = max(1, round(n/1.46))
        step = n/count
        for i in range(count):
            if count > 3 and (i//3*7+side*5+i) % 11 in (1, 5):
                w.panel(step*(i+.5), 10.5, step*.62, 2.2, warm("6b7d86"), -.38 if m.detail else .06)
            if m.detail and (side or i):
                p = [w.pt(step*i+o, z, d) for z in (10.3, 13.0)
                     for o, d in ((-.2, -.45), (-.13, .14), (.13, .14), (.2, -.45))]
                for j in range(3):
                    m.quad(p[j], p[j+1], p[j+5], p[j+4], TRIM)
        # Inside face of the parapet, seen from above.
        a, b = w.pt(0, 13.9, -.35), w.pt(n, 13.9, -.35)
        m.quad(b, a, w.pt(0, 14.3, -.35), w.pt(n, 14.3, -.35), CONCRETE)
        m.quad(w.pt(0, 14.3), w.pt(n, 14.3), w.pt(n, 14.3, -.35), w.pt(0, 14.3, -.35), TRIM)

    # The slate skirt around the raised roof.
    m.sides(hole, 13.9, hole, 15.35, CONCRETE)
    eave = [(-10.5, -23.6), (43.5, -23.6), (43.5, 23.6), (-10.5, 23.6)]
    m.sides(eave, 15.35, eave, 15.8, TRIM)
    top = [(-10.5, -17.5), (37.1, -17.5), (37.1, 17.5), (-10.5, 17.5)]
    for i in range(3):
        m.quad((*eave[i], 15.8), (*eave[i+1], 15.8), (*top[i+1], 19.6), (*top[i], 19.6), SLATE)
    for q in (-1, 1):
        p = [(-10.5, q*y, z) for y, z in ((23.6, 15.3), (17.5, 15.3), (17.5, 19.6), (23.6, 15.8))]
        m.quad(*(p[::-1] if q < 0 else p), TRIM)
        p = [(-10.5, q*y, z) for y, z in ((17.5, 13.9), (10.5, 13.9), (10.5, 19.6), (17.5, 19.6))]
        m.quad(*(p[::-1] if q < 0 else p), BRICK)
    m.cap([(-10.5, -17.5), (37.1, -17.5), (37.1, 17.5), (-10.5, 17.5), (-10.5, 10.5),
           (10.5, 10.5), (10.5, 12.5), (26, 12.5), (26, -12.5), (10.5, -12.5),
           (10.5, -10.5), (-10.5, -10.5)], 19.6, GRAVEL)

    # Sunken deck and the open light court behind the tower.
    deck = [(10.5, -12.5), (26, -12.5), (26, 12.5), (10.5, 12.5)]
    m.sides(deck[::-1], 16.8, deck[::-1], 19.6, BRICK)
    slot = [(10.5, -9.4), (18.9, -9.4), (18.9, 9.4), (10.5, 9.4)]
    m.cap([(10.5, -12.5), (26, -12.5), (26, 12.5), (10.5, 12.5), (10.5, 9.4),
           (18.9, 9.4), (18.9, -9.4), (10.5, -9.4)], 16.8, GRAVEL)
    m.sides(slot[::-1], 6, slot[::-1], 16.8, BRICK)
    for y in (-7.7, 7.7):
        m.box(14.7, y, 6, 8.4, 3.4, 7.9, BRICK, top=GRAVEL, bottom=False)
    m.cap(slot, 6, "7f8d6c")
    m.box(30.5, 3.6, 19.6, 1.8, 2.2, .55, metal("b8bcb8"), bottom=False)
    if m.detail:
        m.tree(14.4, 1.2, 6, 4.8)
        for a, b in edges([(-10.4, -17.5), (37.1, -17.5), (37.1, 17.5), (-10.4, 17.5)]):
            m.beam((*a, 19.62), (*b, 19.62), .13, TRIM, 4)


def portico(m):
    x, half = -50, 10
    m.box(-48.5, 0, -2.5, 3, 20, 7.4, STONE, bottom=False)
    w = m.wall((x, half), (x, -half))
    for i, s in enumerate((5.4, 10, 14.6)):
        w.box(s, .8, 2.5, .3, 3.5, TRIM, .1)
        w.panel(s, .8, 1.7, 2.9, warm("7d5a40"), .32)
        if m.detail:
            w.panel(s, .8, .16, 2.9, "5c3a28", .4)
            for z in (1.65, 2.6):
                w.panel(s, z, 1.7, .14, "5c3a28", .38)
    # Tall reading-room windows behind the columns; lit in evening photographs.
    back = m.wall((-47, half), (-47, -half))
    for i in range(5):
        sash(m, back, 3+3.5*i, 5.5, 2.0, 6.6, warm("6b7d86"), (2, 4))
        if m.detail:
            w.panel(3+3.5*i, 5.0, 2.2, .85, metal("4d7a70"), -.35)
    for i in range(6):
        y = -8.75+3.5*i
        m.box(-49.15, y, 4.9, 1.6, 1.6, .22, TRIM, bottom=False)
        m.column(-49.15, y, 5.12, .7, 7.0, STONE, 14 if m.detail else 6, .57, cap=False)
        m.column(-49.15, y, 12.12, .58, .3, TRIM, 10 if m.detail else 4, .84, cap=False)
        m.box(-49.15, y, 12.42, 1.7, 1.7, .28, TRIM, bottom=m.detail)
    m.box(-48.55, 0, 12.7, 3.1, 20.3, 2.4, STONE)
    m.box(-48.65, 0, 15.1, 3.7, 21.2, .6, TRIM)
    if m.detail:
        w.panel(10, 13.6, 20.3, .16, TRIM, .2)
        for i in range(11):
            w.panel(1.25+1.75*i, 13.85, .7, 1.0, TRIM, .2)
    # Pediment and its slate roof, running back into the main slope.
    e, t, y = 15.7, 18.3, 10.5
    m.tri((-50.1, y, e), (-50.1, -y, e), (-50.1, 0, t), STONE)
    m.quad((-50.6, -y, e), (-46.9, -y, e), (-42.4, 0, t), (-50.6, 0, t), SLATE)
    m.quad((-46.9, y, e), (-50.6, y, e), (-50.6, 0, t), (-42.4, 0, t), SLATE)
    for q in (-1, 1):
        m.beam((-50.35, q*y, e+.12), (-50.35, 0, t+.02), .27, TRIM, 4)
        m.box(-50.1, q*9.9, 15.9, .5, .7, 1.05, TRIM)
    m.box(-50.1, 0, 18.2, .5, 1.1, 1.0, TRIM)
    if m.detail:
        # Plain relief disc in place of the sculpted tympanum.
        rim = [(-50.22, .85*cos(tau*i/12), 16.85+.85*sin(tau*i/12)) for i in range(12)]
        m.rail(rim, .1, TRIM, 4, True)
        m.quad((-50.18, 5.4, 16.0), (-50.18, 1.1, 16.0), (-50.18, 1.1, 17.0), (-50.18, 4.6, 16.4), TRIM)
        m.quad((-50.18, -1.1, 16.0), (-50.18, -5.4, 16.0), (-50.18, -4.6, 16.4), (-50.18, -1.1, 17.0), TRIM)
    # Landing and steps, with planted urns on the cheek walls.
    m.box(-51.3, 0, -2.5, 2.6, 13, 3.3, STONE, bottom=False)
    steps = 7 if m.detail else 3
    for i in range(steps):
        z = .8-2.1*(i+1)/(steps+1)
        m.box(-52.6-3.0*(i+.5)/steps, 0, -2.6, 3.0/steps, 10.6, z+2.6, STONE, bottom=False)
    for q in (-1, 1):
        m.box(-53.4, 5.9*q, -2.6, 1.9, 1.2, 3.8, STONE, bottom=False)
        m.lathe(-53.4, 5.9*q, [(.3, 1.2), (.22, 1.6), (.62, 2.5), (.5, 2.7)], TRIM, 8 if m.detail else 4)
        if m.detail:
            m.ellipsoid(-53.4, 5.9*q, 2.6, .6, .6, .8, "617a4c", 6, 4)
            m.light(-52.8, 5.9*q, 3.2, 7, "ffc68a")


def ring(m, r0, z0, r1, z1, paint, n):
    m.column(0, 0, z0, r0, z1-z0, paint, n, r1, cap=False, phase=pi)


def ledge(m, r0, r1, z, paint, n):
    a, b = circle(0, 0, r0, n, pi), circle(0, 0, r1, n, pi)
    for (p, q), (u, v) in zip(edges(a), edges(b)):
        m.quad((*p, z), (*q, z), (*v, z), (*u, z), paint)


def arc_panel(m, r, a, wide, z, high, paint):
    p, q = ((r*cos(a)+s*wide/2*sin(a), r*sin(a)-s*wide/2*cos(a)) for s in (1, -1))
    m.quad((*p, z), (*q, z), (*q, z+high), (*p, z+high), paint)


def stub(m, r, a, z, wide, deep, high, paint):
    """A tapered palmette, simplified to four faces."""
    c, s = cos(a), sin(a)
    def at(u, v, h): return ((r+u)*c-v*s, (r+u)*s+v*c, h)
    b = [at(u*deep/2, v*wide/2, z) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    t = [at(u*deep/5, v*wide/3.4, z+high) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    if not m.detail:
        tip = at(0, 0, z+high)
        for p, q in edges(b):
            m.tri(p, q, tip, paint)
        return
    for (p, q), (u, v) in zip(edges(b), edges(t)):
        m.quad(p, q, v, u, paint)
    m.quad(*t, paint)


def tower(m):
    near = m.detail
    n = 56 if near else 20
    h = 10.5
    m.box(0, 0, 6, 21, 21, 20.1, BRICK, top=GRAVEL, bottom=False)
    base = [(-h, -h), (h, -h), (h, h), (-h, h)]
    for k, w in enumerate(m.walls(base)):
        slab(m, w, h, 22.4, 21.3, .4, .9, TRIM, .05)
        slab(m, w, h, 26.0, 21.3, .5, .4, TRIM, .0)
        for i in range(4):
            sash(m, w, 4.2+4.2*i, 20.2, 1.0, 1.7, pane(i, k, 3), (1, 1), False)
    # Brick drum and the ring under the colonnade.
    ring(m, 10.2, 26.1, 10.2, 28.5, BRICK, n)
    ring(m, 10.4, 28.5, 10.4, 28.95, FLOOD, n)
    ledge(m, 10.4, 8.3, 28.95, FLOOD, n)
    ring(m, 8.4, 28.95, 8.4, 33.7, FLOODBRICK, n)
    # Twenty-eight columns; tall windows alternate with stone panels.
    for i in range(28):
        a = pi+tau*(i+.5)/28
        x, y = 9.62*cos(a), 9.62*sin(a)
        m.column(x, y, 28.95, .43, 4.45 if near else 4.75, FLOOD, 8 if near else 4, .37, cap=False)
        if near:
            m.column(x, y, 33.4, .38, .3, FLOOD, 8, .56, cap=False)
        b = pi+tau*i/28
        if i % 2:
            arc_panel(m, 8.5, b, 1.0, 29.0, 4.7, FLOOD)
        else:
            arc_panel(m, 8.5, b, 1.15, 29.0, 4.7, FLOOD)
            for j, (z, tall) in enumerate(((29.15, .85), (30.4, 1.75), (32.55, .95))):
                arc_panel(m, 8.58, b, .92, z, tall, warm("6b7d86") if (i//2*5+j*3) % 7 == 1 else PANE)
                if near:
                    arc_panel(m, 8.65, b, .09, z, tall, TRIM)
    under = circle(0, 0, 10.05, n, pi)
    m.cap(under[::-1], 33.7, FLOOD)
    ring(m, 10.05, 33.7, 10.05, 35.1, FLOOD, n)
    ring(m, 10.05, 35.1, 10.5, 35.35, FLOOD, n)
    ring(m, 10.5, 35.35, 10.5, 35.8, FLOOD, n)
    ledge(m, 10.5, 8.6, 35.8, FLOOD, n)
    for i in range(28):
        stub(m, 10.2, pi+tau*(i+.5)/28, 35.8, .62, .4, .95, FLOOD)

    # Upper drum, fourteen bays divided by broad stone piers.
    ring(m, 8.65, 35.8, 8.65, 38.9, FLOODBRICK, n)
    ring(m, 8.75, 38.9, 8.75, 41.4, FLOOD, n)
    ledge(m, 8.75, 8.1, 41.4, FLOOD, n)
    for i in range(14):
        a, b = pi+tau*i/14, pi+tau*(i+.5)/14
        arc_panel(m, 8.78, a, 1.5, 36.1, 2.3, FLOOD)
        for s in (-1, 1):
            arc_panel(m, 8.86, a+s*.037, .56, 36.7, 1.35,
                      warm("6b7d86") if (i*5+s) % 9 == 2 else PANE)
        if near:
            for s in (-1, 0, 1):
                arc_panel(m, 8.86, a+s*.122, .68, 39.35, .7, PANE)
        else:
            arc_panel(m, 8.9, a, 2.5, 39.4, .55, PANE)
        c, s = cos(b), sin(b)
        m.box(8.8*c, 8.8*s, 35.8, .62, 1.05, 5.6, FLOOD, b, bottom=False)
        stub(m, 8.6, b, 41.4, .95, .55, .95, FLOOD)
        stub(m, 8.6, a, 41.4, .7, .45, .7, FLOOD)

    # Shallow copper dome, measured as almost conical.
    dome = [(8.15, 41.0), (7.0, 41.62), (5.5, 42.5), (4.0, 43.3), (3.05, 43.9)]
    for (r0, z0), (r1, z1) in zip(dome, dome[1:]):
        # Floodlights at the lantern's foot catch only the upper slope.
        ring(m, r0, z0, r1, z1, PATINA if r0 > 6 else COPPER, n)
    if near:
        for i in range(28):
            a = tau*i/28
            for (r0, z0), (r1, z1) in ((dome[0], dome[2]), (dome[2], dome[4])):
                m.beam((r0*cos(a), r0*sin(a), z0+.03), (r1*cos(a), r1*sin(a), z1+.03),
                       .06, "6a9b89", 3)
    # Bell lantern with eight buttressed openings.
    k = 16 if near else 8
    ring(m, 3.05, 43.9, 3.05, 44.3, FLOOD, k)
    ledge(m, 3.05, 0.5, 44.3, FLOOD, k)
    ring(m, 1.55, 44.3, 1.55, 48.2, washed("51685f"), 8)
    for i in range(8):
        a = tau*(i+.5)/8
        c, s = cos(a), sin(a)
        m.box(1.72*c, 1.72*s, 44.3, .75, .5, 3.9, FLOOD, a, bottom=False, top=False)
        m.column(2.32*c, 2.32*s, 44.3, .23, 3.9, FLOOD, 6 if near else 4, cap=False)
        m.box(2.2*c, 2.2*s, 48.2, .95, .75, .95, FLOOD, a, bottom=near)
        stub(m, 2.25, a, 49.15, .5, .4, .85, FLOOD)
    ring(m, 2.1, 48.2, 2.1, 49.2, FLOOD, k)
    ledge(m, 2.1, 1.5, 49.2, FLOOD, k)
    for i in range(8):
        stub(m, 1.55, tau*i/8, 49.2, .6, .4, 1.45, FLOOD)
    m.lathe(0, 0, [(1.6, 49.2), (1.45, 50.4), (.95, 51.3), (.78, 53.1), (.0, 53.2)], COPPER, k if near else 8)
    m.ellipsoid(0, 0, 53.15, .46, .46, .95, metal("4f8071"), 8 if near else 5, 5 if near else 3)
    m.beam((0, 0, 54), (0, 0, 56.7), .075, metal("4f8071"), 5)
    m.box(0, 0, 54.75, .75, .75, .1, metal("4f8071"))
    # Blank weathervane blade.
    for s in (-1, 1):
        p = [(0, .05, 55.75), (0, 1.0, 55.85), (0, .8, 56.15), (0, .05, 56.4)]
        p = [(s*.03, y, z) for _, y, z in p]
        m.quad(*(p if s > 0 else p[::-1]), metal("4f8071"))
    for y in (-.95, .95):
        m.beam((0, 0, 52.75), (0, y, 52.75), .06, metal("6d7672"), 4)
        m.column(0, y, 52.75, .2, .45, glow("ff3a2c"), 6 if near else 4)
    if near:
        rail = [(3.0*cos(tau*i/16), 3.0*sin(tau*i/16)) for i in range(16)]
        m.edge(rail, 45.25, .045, metal("4f8071"), 3)
        for x, y in rail:
            m.beam((x, y, 44.3), (x, y, 45.25), .03, metal("4f8071"), 3)


def build(m):
    old_library(m)
    west_court(m)
    addition(m)
    portico(m)
    tower(m)
    m.faces = [(*((x, y, z+LIFT) for x, y, z in f[:3]), f[3]) for f in m.faces]
    m.lights = [(x, y, z+LIFT, *rest) for x, y, z, *rest in m.lights]
    m.trees = [(x, y, z+LIFT, *rest) for x, y, z, *rest in m.trees]
