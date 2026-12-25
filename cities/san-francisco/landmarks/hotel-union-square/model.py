"""Hotel Union Square, 100-116 Powell Street at the corner of Ellis Street.

Metres. +X runs along Ellis toward Stockton, +Y along Powell toward O'Farrell,
so Powell Street is on the -X side. Heights are survey elevations less 13.6 m,
the map's ground at the anchor. Plan, Powell windows, floor lines, cornice and
roof masses are measured. The Ellis bays, joinery and ornament are estimates.
See source.json.
"""
from art import Wall, brick, glass, metal, warm, window

PLACE = dict(
    name='Hotel Union Square', at=[-122.4076968, 37.7857732], angle=9,
    group='building', order=99, view=[0, -3, 11, 19.4, 57, 27], detail=54,
    # Survey outline pulled in by .2 m, without the former entrance canopy.
    replace=[[[-9.6, -18.0], [10.7, -18.0], [10.7, 13.3], [12.7, 13.3],
              [12.7, 15.8], [10.5, 15.8], [10.5, 17.9], [-9.6, 18.2]]])

W, E, S, N = -8.55, 10.9, -17.1, 18.4     # wall lines
P = .14                                   # projection of the banded end bays
PS, PN = -12.7, 13.35                     # inner edges of those bays on Powell
QW, QE = -4.2, 6.55                       # and on Ellis
BASE = -1.6
SHOP, BAND, BELT = 3.6, 5.3, 5.75         # storefront head, grey band, belt top
ATTIC, SOFFIT, CORNICE, PARAPET = 20.3, 23.85, 24.7, 25.5
ROOF = 24.1
CX0, CX1, CY0, CY1, COURT = 2.5, 5.0, -4.2, 13.4, 5.2

WHITE = 'eeece6'
PAINT = brick('ebe9e3')
SHADE = 'cfcdc8'
GROOVE = 'b9b8b4'
TRIM = 'f3f0e8'
GREY = '737679'
DARK = '55585c'
IRON = '25282b'
ESCAPE = 'd3d4d1'
ROOFING = 'bdbcb6'
WALLS = 'd8d5cc'
PLANT = metal('a9aead')
STORE = glass('34444a')
PANES = [glass(c) for c in ('62767f', '78878b', '566b75')]
LIT = [window(c) for c in ('75868a', '6c7f86')]
ROWS = [(5.85, 8.4), (9.4, 12.0), (12.95, 15.6), (16.65, 19.2), (20.95, 22.85)]


def grade(y):
    """Powell Street rises north. This follows the map's own ground."""
    return -.15+.031*(y-S)


def facade(m, a, b, cols, rows, z0, z1, tint, pane, depth=.42, reveal=SHADE):
    """A wall with real openings. Shared grid lines leave no cracks."""
    w = Wall(m, a, b)
    ss = sorted({0, w.length, *[v for c in cols for v in c]})
    zz = sorted({z0, z1, *[v for r in rows for v in r]})
    for lo, hi in zip(zz, zz[1:]):
        r = next((i for i, v in enumerate(rows) if v == (lo, hi)), None)
        if r is None:
            # Solid courses keep the shared vertices without a second surface.
            stops = ss if m.detail else [0, w.length]
        else:
            stops = ss
        for p, q in zip(stops, stops[1:]):
            c = next((i for i, v in enumerate(cols) if v == (p, q)), None)
            if r is None or c is None:
                m.quad(w.pt(p, lo), w.pt(q, lo), w.pt(q, hi), w.pt(p, hi), tint)
                continue
            d = -depth if m.detail else 0
            m.quad(w.pt(p, lo, d), w.pt(q, lo, d), w.pt(q, hi, d), w.pt(p, hi, d), pane(r, c))
            if m.detail:
                m.quad(w.pt(p, lo), w.pt(p, lo, d), w.pt(p, hi, d), w.pt(p, hi), reveal)
                m.quad(w.pt(q, lo, d), w.pt(q, lo), w.pt(q, hi), w.pt(q, hi, d), reveal)
                m.quad(w.pt(p, hi, d), w.pt(q, hi, d), w.pt(q, hi), w.pt(p, hi), reveal)
                m.quad(w.pt(p, lo), w.pt(q, lo), w.pt(q, lo, d), w.pt(p, lo, d), reveal)
    return w


def sash(w, c, r):
    """A one-over-one wood sash and a projecting sill."""
    (p, q), (lo, hi) = c, r
    s, wide, t = (p+q)/2, q-p, .09
    for x in (p+t/2, q-t/2):
        w.panel(x, lo, t, hi-lo, TRIM, -.33)
    for z in (lo, lo+.47*(hi-lo), hi-t):
        w.panel(s, z, wide-2*t, t, TRIM, -.33)
    w.box(s, lo-.14, wide+.22, .16, .14, WHITE, .08)


def moulding(m, z0, z1, o0, o1, tint, under=True, top=True):
    """One continuous course around the Powell and Ellis corner."""
    def path(o, z):
        return [(W-o, N, z), (W-o, S-o, z), (E, S-o, z)]
    a, b, c, d = path(o0, z0), path(o1, z1), path(0, z0), path(0, z1)
    for i in (0, 1):
        m.quad(a[i], a[i+1], b[i+1], b[i], tint)
        if top:
            m.quad(b[i], b[i+1], d[i+1], d[i], tint)
        if under:
            m.quad(c[i], c[i+1], a[i+1], a[i], tint)
    m.quad(c[0], a[0], b[0], d[0], tint)
    m.quad(a[2], c[2], d[2], b[2], tint)


def pavilion(m, a, b, cols, seed, lights):
    """A banded end bay with paired windows, relief panels and attic pilasters."""
    def pane(r, c):
        return LIT[(r+c) % 2] if (r, c) in lights else PANES[(r*2+c+seed) % 3]
    w = facade(m, a, b, cols, ROWS, BAND, SOFFIT, WHITE, pane)
    (p0, p1), (q0, q1) = cols
    piers = [(0, p0), (p1, q0), (q1, w.length)]
    for lo, hi in piers:
        w.box((lo+hi)/2, ATTIC+.5, min(.62, hi-lo-.12), .14, 2.35, TRIM, .07)
    if not m.detail:
        return
    for c in cols:
        for r in ROWS:
            sash(w, c, r)
    for i in range(29):
        z = BELT+.32+i*.5
        inside = any(lo-.16 < z < hi for lo, hi in ROWS[:4])
        # The spandrels carry relief panels between the banded piers.
        for lo, hi in piers if inside or z < ROWS[3][0] else [(0, w.length)]:
            w.panel((lo+hi)/2, z, hi-lo, .055, GROOVE, .012)
    for lo, hi in piers:
        s, wide = (lo+hi)/2, min(.62, hi-lo-.12)
        w.box(s, 22.5, wide+.14, .24, .3, TRIM, .12)
    for (_, z0), (z1, _) in zip(ROWS[:3], ROWS[1:4]):
        z = (z0+z1)/2-.06
        for p, q in cols:
            s = (p+q)/2
            w.panel(s, z-.26, q-p, .52, SHADE, .02)
            for k in (-1, 0, 1):
                x = s+k*.32
                m.quad(w.pt(x, z-.19, .04), w.pt(x+.14, z, .04),
                       w.pt(x, z+.19, .04), w.pt(x-.14, z, .04), TRIM)


def middle(m, a, b, cols, seed, lights, doors=()):
    def pane(r, c):
        if c in doors:
            return PANES[2]
        return LIT[(r+c) % 2] if (r, c) in lights else PANES[(r+c*2+seed) % 3]
    w = facade(m, a, b, cols, ROWS, BAND, SOFFIT, PAINT, pane)
    if m.detail:
        for c in cols:
            for r in ROWS:
                sash(w, c, r)
        # Raised courses flank the attic windows.
        stops = [0, *[v for c in cols for v in c], w.length]
        for p, q in zip(stops[::2], stops[1::2]):
            if q-p > .9:
                for z in (21.3, 21.95, 22.6):
                    w.panel((p+q)/2, z, q-p-.35, .05, GROOVE, .015)
    return w


def shops(m, a, b, bays, bright, entrance=None):
    """Dark metal storefronts between grey banded piers. Every sign area is blank."""
    w = facade(m, a, b, bays, [(BASE, SHOP)], BASE, BAND, GREY, lambda r, c: STORE,
               .34, IRON)
    solid = [0, *[v for c in bays for v in c], w.length]
    w.panel(w.length/2, SHOP+.28, w.length, 1.1, DARK, .025)
    for n, (p, q) in enumerate(bays):
        y = w.xy((p+q)/2)[1]
        floor = grade(y) if a[0] == b[0] else -.15
        count = max(2, round((q-p)/2.1))
        step = (q-p)/count
        for i in range(count):
            if (n, i) in bright:
                w.panel(p+(i+.5)*step, floor+.55, step-.2, 2.7-floor-.65, warm('75807d'), -.31)
        w.panel((p+q)/2, 2.68, q-p, .2, IRON, -.27)
        w.panel((p+q)/2, BASE, q-p, floor+.42-BASE, IRON, -.27)
        if m.detail:
            for i in range(count+1):
                s = min(max(p+i*step, p+.05), q-.05)
                w.panel(s, floor+.42, .1, SHOP-floor-.42, IRON, -.25)
        if entrance == n:
            s = (p+q)/2
            w.box(s, 2.95, 3.0, .9, .16, IRON, .3)
            w.panel(s, floor, 2.0, 2.68-floor, warm('8a8274'), -.235)
            if m.detail:
                for x in (s-1, s, s+1):
                    w.panel(x, floor, .08, 2.68-floor, IRON, -.215)
    if m.detail:
        for lo, hi in zip(solid[::2], solid[1::2]):
            for j in range(6):
                w.panel((lo+hi)/2, .55+j*.55, hi-lo, .05, IRON, .012)
        n = round(w.length/.9)
        for i in range(n):
            w.panel(w.length*(i+.5)/n, SHOP+.28, .045, 1.1, '474a4e', .035)


def escape(m, y, door):
    """Iron fire escape, five landings with ladders. Its scrollwork is generic."""
    y0, y1, out = y-1.45, y+1.45, 1.2
    x0 = W-out
    levels = [5.75, 9.2, 12.8, 16.45, 20.75]
    for k, z in enumerate(levels):
        m.box(W-out/2, y, z, out, y1-y0, .1, ESCAPE)
        if m.detail:
            top = z+1.0
            path = [(W, y0, top), (x0, y0, top), (x0, y1, top), (W, y1, top)]
            m.rail(path, .035, ESCAPE, 4)
            m.rail([(q[0], q[1], z+.5) for q in path], .02, ESCAPE, 3)
            for px, py in ((x0, y0), (x0, y1)):
                m.beam((px, py, z), (px, py, top), .035, ESCAPE, 4)
                m.beam((W, py, z-.75), (x0+.15, py, z), .04, ESCAPE, 4)
            n = 6
            for i in range(n):
                p, q = y0+(y1-y0)*i/n, y0+(y1-y0)*(i+1)/n
                m.wire((x0, p, z+.1), (x0, q, top), .018, ESCAPE)
                m.wire((x0, q, z+.1), (x0, p, top), .018, ESCAPE)
            for py in (y0, y1):
                m.wire((W, py, z+.1), (x0, py, top), .018, ESCAPE)
                m.wire((x0, py, z+.1), (W, py, top), .018, ESCAPE)
        else:
            m.quad((x0, y1, z+.8), (x0, y0, z+.8), (x0, y0, z+1), (x0, y1, z+1), ESCAPE)
        if k:
            low = levels[k-1]+.1
            for px in (W-.45, W-.95):
                m.beam((px, y1-.35, low), (px, y0+.5, z), .035, ESCAPE, 3)
            if m.detail:
                for i in range(1, 11):
                    t = i/11
                    q = y1-.35+(y0+.5-y1+.35)*t
                    m.wire((W-.45, q, low+(z-low)*t), (W-.95, q, low+(z-low)*t), .022, ESCAPE)


def street_fronts(m):
    # Powell windows, by local north. Survey returns fix all thirteen columns.
    pw = [(-16.25, -15.1), (-14.3, -13.3), (-11.1, -9.8), (-8.2, -7.0), (-5.5, -4.25),
          (-2.1, -.75), (-.2, .8), (1.55, 2.75), (4.8, 6.05), (7.5, 8.8),
          (10.45, 11.65), (14.05, 15.0), (15.65, 16.7)]

    def along(cols, top):
        return sorted((round(top-b, 3), round(top-a, 3)) for a, b in cols)
    pavilion(m, (W-P, N), (W-P, PN), along(pw[11:], N), 0, {(1, 0), (3, 1)})
    middle(m, (W, PN), (W, PS), along(pw[2:11], PN), 1,
           {(0, 3), (0, 8), (1, 5), (2, 2), (3, 6), (4, 4)}, doors=(1, 7))
    pavilion(m, (W-P, PS), (W-P, S-P), along(pw[:2], PS), 2, {(2, 1)})
    pavilion(m, (W-P, S-P), (QW, S-P), [(1.05, 2.15), (2.85, 3.85)], 1, {(0, 0), (4, 1)})
    middle(m, (QW, S), (QE, S), [(1.35, 2.65), (4.75, 6.0), (8.1, 9.4)], 2, {(1, 1), (3, 0)})
    pavilion(m, (QE, S-P), (E, S-P), [(.6, 1.6), (2.35, 3.4)], 0, {(2, 0)})
    # Shallow returns beside the projecting bays.
    for y, flip in ((PN, False), (PS, True)):
        a, b = (W, y), (W-P, y)
        if flip:
            a, b = b, a
        m.quad((*b, BAND), (*a, BAND), (*a, SOFFIT), (*b, SOFFIT), SHADE)
    for x, flip in ((QW, False), (QE, True)):
        a, b = (x, S-P), (x, S)
        if flip:
            a, b = b, a
        m.quad((*a, BAND), (*b, BAND), (*b, SOFFIT), (*a, SOFFIT), SHADE)

    q = P+.02
    shops(m, (W-q, N), (W-q, S-q), along([(-16.3, -13.3), (-12.2, -3.6), (-2.2, 2.7),
                                           (3.6, 13.0), (14.2, 16.6)], N),
          {(0, 0), (1, 1), (2, 1), (3, 2), (3, 3)}, entrance=1)
    shops(m, (W-q, S-q), (E, S-q), [(1.1, 4.1), (5.3, 9.4), (10.3, 14.4), (15.5, 18.6)],
          {(0, 1), (2, 0)})
    escape(m, -7.65, 0)
    escape(m, 8.3, 0)

    moulding(m, BAND, BELT, .3, .42, TRIM)
    moulding(m, ATTIC, 20.72, .26, .36, TRIM)
    moulding(m, 23.0, 23.5, .22, .26, TRIM)
    moulding(m, SOFFIT, 24.2, 1.05, 1.15, WHITE)
    moulding(m, 24.2, CORNICE, 1.15, 1.4, TRIM, under=False)
    if m.detail:
        for a, b in (((W, N), (W, S-.9)), ((W-.9, S), (E, S))):
            w = Wall(m, a, b)
            n = round(w.length/.85)
            for i in range(n):
                w.box(w.length*(i+.5)/n, SOFFIT-.2, .42, .72, .2, WHITE, .62, top=False)
            n = round(w.length/.6)
            for i in range(n):
                s = w.length*(i+.5)/n
                m.quad(w.pt(s, 23.08, .27), w.pt(s+.18, 23.25, .27),
                       w.pt(s, 23.42, .27), w.pt(s-.18, 23.25, .27), SHADE)
    # Street parapet behind the cornice.
    m.box(W+.45, (N+S)/2, ROOF, .9, N-S, PARAPET-ROOF, WHITE, bottom=False)
    m.box((W+.9+E)/2, S+.45, ROOF, E-W-.9, .9, PARAPET-ROOF, WHITE, bottom=False)


def shell(m):
    """Party walls, main roof and the light court."""
    m.quad((E, S-P, BASE), (E, N, BASE), (E, N, ROOF), (E, S-P, ROOF), WALLS)
    m.quad((E, N, BASE), (W-P, N, BASE), (W-P, N, ROOF), (E, N, ROOF), WALLS)
    m.cap([(W, S), (E, S), (E, N), (W, N)], ROOF, ROOFING,
          [[(CX0, CY0), (CX0, CY1), (CX1, CY1), (CX1, CY0)]])
    m.quad((CX0, CY0, COURT), (CX1, CY0, COURT), (CX1, CY1, COURT), (CX0, CY1, COURT), '8f908c')
    m.box(E-.18, (S+.9+12.4)/2, ROOF, .36, 12.4-S-.9, .75, WALLS, bottom=False)
    m.box((W+.9+E)/2, N-.2, ROOF, E-W-.9, .4, 1.0, WALLS, bottom=False)
    # Low kerb on the open sides of the court.
    m.box(CX1+.15, (CY0+CY1)/2, ROOF, .3, CY1-CY0, .55, WALLS, bottom=False)
    for a, b, n, lights in (((CX1, CY1), (CX1, CY0), 5, {(1, 3), (3, 1)}),
                            ((CX0, CY0), (CX0, CY1), 5, {(2, 2), (4, 4)})):
        w = Wall(m, a, b)
        w.panel(w.length/2, COURT, w.length, ROOF-COURT, WALLS, 0)
        for r, (lo, hi) in enumerate(ROWS):
            for i in range(n):
                if m.detail or r > 2:
                    w.panel(w.length*(i+.5)/n, lo+.3, 1.0, hi-lo-.4,
                            LIT[0] if (r, i) in lights else PANES[(r+i) % 3], .03)
    for a, b in (((CX1, CY0), (CX0, CY0)), ((CX0, CY1), (CX1, CY1))):
        Wall(m, a, b).panel((CX1-CX0)/2, COURT, CX1-CX0, ROOF-COURT, WALLS, 0)
    # Plain windows where the east wall faces the neighbouring light well.
    w = Wall(m, (E, -2.5), (E, 12.2))
    for r, (lo, hi) in enumerate(ROWS[1:]):
        for i in range(4):
            if m.detail or (r+i) % 2:
                w.panel(w.length*(i+.5)/4, lo+.3, 1.1, hi-lo-.4,
                        LIT[1] if (r, i) in {(1, 2), (3, 0)} else PANES[(r+i) % 3], .03)


def rooftop(m):
    def block(x0, x1, y0, y1, top, tint=WALLS, roof='c9c7c0', z=ROOF):
        m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, tint, top=roof, bottom=False)
    # The rooftop suite steps up beside the court, with its terrace to the south.
    block(-3.9, CX0, .6, 8.6, 27.2)
    block(-3.4, CX0, 8.6, 14.1, 26.05)
    block(-3.5, CX0-.25, -4.8, .6, 24.42, roof='93877c')
    block(-3.7, -3.5, -4.8, .6, 24.95, '4a4b4b', '4a4b4b')
    block(-3.7, CX0, -5.0, -4.8, 24.95, '4a4b4b', '4a4b4b')
    block(CX0-.25, CX0, -4.8, .6, 24.95, '4a4b4b', '4a4b4b')
    # Lift tower at the north-east corner, on the small projection of the lot.
    block(8.95, 12.9, 12.4, 15.95, 28.3, 'cfccc3')
    m.quad((E, 12.4, BASE), (12.9, 12.4, BASE), (12.9, 12.4, ROOF), (E, 12.4, ROOF), 'cfccc3')
    m.quad((12.9, 12.4, BASE), (12.9, 15.95, BASE), (12.9, 15.95, ROOF), (12.9, 12.4, ROOF), 'cfccc3')
    m.quad((12.9, 15.95, BASE), (E, 15.95, BASE), (E, 15.95, ROOF), (12.9, 15.95, ROOF), 'cfccc3')
    # Stair head, tank room and plant beside the north party wall.
    block(-.2, 1.8, 15.7, 17.5, 27.1)
    block(2.7, 4.6, 15.8, 18.0, 26.6)
    block(-3.3, -.9, 15.7, 17.9, 25.2)
    # Bare roof mast near the corner.
    m.beam((-6.3, -14.2, ROOF), (-6.3, -14.2, 36.1), .1, 'c5c8c7', 6, .055)
    for x, y in ((9.15, 13.4), (9.4, 15.9-.25)):
        m.box(x, y, 28.3, .5, .4, 1.7, PLANT, bottom=False)
    # Aerials and plant along the suite roof, then ducts and vents lower down.
    for x, y in ((-2.7, 8.4), (-1.2, 8.4), (.3, 8.4), (-3.7, 2.9), (-3.7, 3.9), (-3.7, 4.9)):
        m.box(x, y, 27.2, .34, .34, 2.4 if y > 8 else 1.35, PLANT, bottom=False)
    for x, y, w, d, h in ((5.1, -11.6, 4.0, 1.3, 1.1), (8.6, -7.9, 1.6, 1.6, .85),
                          (-1.0, -8.3, 1.7, 1.2, .7), (6.9, -1.1, 2.8, .5, 1.3),
                          (6.4, 5.5, 2.5, .6, 1.1)):
        m.box(x, y, ROOF, w, d, h, PLANT, bottom=False)
    if m.detail:
        for x, y in ((-2.7, -11.4), (1.2, -11.3), (7.2, -5.9), (4.2, -8.3), (-5.6, -.1), (7.3, 9.6)):
            m.box(x, y, ROOF, .7, .7, .65, PLANT, bottom=False)
        for x in (4.0, 6.2):
            m.column(x, -11.6, ROOF+1.1, .42, .12, IRON, 10)
        m.column(8.6, -7.9, ROOF+.85, .55, .12, IRON, 10)
        w = Wall(m, (-3.9, 8.6), (-3.9, .6))
        for s in (1.4, 3.4, 5.4):
            w.panel(s, 24.95, 1.1, 1.3, PANES[0], .03)
        w = Wall(m, (-3.5, .6), (CX0-.25, .6))
        w.panel(1.6, 24.5, 1.0, 2.05, PANES[2], .03)
        w.panel(3.8, 25.0, 1.3, 1.4, LIT[0], .03)


def build(m):
    shell(m)
    street_fronts(m)
    rooftop(m)
