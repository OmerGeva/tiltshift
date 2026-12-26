"""665 Clay Street, a 1906 brick residential hotel running through to Commercial Street.

Local metres. +Y faces Clay Street, -Y faces Commercial Street. See source.json.
"""
from math import sqrt

from art import brick, glass, lit, metal, window

PLAN = [(6.6, 20.05), (-3.4, 19.95), (-3.7, 1.2), (-8.7, .92), (-8.94, -16.18), (6.52, -16.26)]
PLACE = {'name': '665 Clay Street',
         'at': [-122.4041014, 37.7943008],
         'angle': 9.7,
         'group': 'building',
         'view': [1.6, 17, 6.5, 19.9, 46, 166],
         'detail': 54,
         'replace': [[list(p) for p in PLAN]]}

DECK, TOP = 11.8, 12.8
SHOP = 4.35          # underside of the belt course
SILLS = (5.5, 8.8)   # second and third floors
HIGH = 2.15          # sill to crown of the arch
RISE = .2            # height of the shallow arch
WIDE = 1.25
SKIN = .28           # brick stands this far in front of the glass

PALE = brick('b9cdd3')
PLAIN = 'aebdc0'
SIDE = brick('9c9388')
TEAL = '4f7f92'
DEEP = metal('3d687a')
SASH = 'd9dfdc'
IRON = metal('55717a')
RED = 'b3342f'
TILE = '3a8592'
BASE = '35383b'
PANE = glass('3d4d56')
ROOM = window('a98a63')
ROOF = 'bdbcb6'
CURB = metal('b4b7b5')
UNIT = 'b9b7b0'
DARK = '2f3437'

# The street walls sit back behind their brick skin.
CORE = [(6.6, 20.05-SKIN), (-3.4, 19.95-SKIN), *PLAN[2:4], (-8.94, -16.18+SKIN), (6.52, -16.26+SKIN)]
WELL = [(6.28, 19.6), (-3.08, 19.5), (-3.38, .88), (-8.38, .6), (-8.61, -15.8), (6.2, -15.88)]


def skin(w, s0, s1, z0, z1, paint=PALE):
    w.box((s0+s1)/2, z0, s1-s0, SKIN, z1-z0, paint, SKIN/2)


def arch(m, w, s, z):
    """Fill the corners over one window so its head is a shallow brick arch."""
    half, crown = WIDE/2, z+HIGH
    r = (half*half+RISE*RISE)/(2*RISE)
    pts = []
    for i in range(7):
        u = -half+WIDE*i/6
        pts.append((s+u, crown-r+sqrt(r*r-u*u)))
    for (a, za), (b, zb) in zip(pts, pts[1:]):
        m.quad(w.pt(a, za, SKIN), w.pt(b, zb, SKIN), w.pt(b, crown, SKIN), w.pt(a, crown, SKIN), PALE)
        m.quad(w.pt(a, za, 0), w.pt(b, zb, 0), w.pt(b, zb, SKIN), w.pt(a, za, SKIN), TEAL)
        # Painted hood following the curve.
        m.quad(w.pt(a, za, SKIN+.02), w.pt(b, zb, SKIN+.02),
               w.pt(b, zb+.13, SKIN+.02), w.pt(a, za+.13, SKIN+.02), TEAL)


def sash(m, w, s, z, on):
    w.panel(s, z, WIDE, HIGH, ROOM if on else PANE, .03)
    if not m.detail:
        return
    for side in (-1, 1):
        w.box(s+side*(WIDE/2-.05), z, .1, .12, HIGH-.12, TEAL, .1)
        w.panel(s+side*(WIDE/2-.13), z, .07, HIGH, SASH, .06)
    w.box(s, z+HIGH*.48, WIDE-.2, .06, .08, SASH, .07)
    w.panel(s, z, WIDE-.2, .08, SASH, .06)
    w.panel(s, z+HIGH-.22, WIDE-.2, .22, TEAL, .065)
    w.box(s, z-.1, WIDE+.2, .14, .1, PLAIN, SKIN+.05)
    arch(m, w, s, z)


def upper(m, w, count, lights):
    """Two hotel floors with one arched window to each bay."""
    L = w.length
    step = L/count
    skin(w, 0, L, SHOP, SILLS[0])
    skin(w, 0, L, SILLS[0]+HIGH, SILLS[1])
    skin(w, 0, L, SILLS[1]+HIGH, TOP-.02)
    for f, z in enumerate(SILLS):
        edge = 0
        for i in range(count):
            s = (i+.5)*step
            skin(w, edge, s-WIDE/2, z, z+HIGH)
            edge = s+WIDE/2
            sash(m, w, s, z, (f, i) in lights)
        skin(w, edge, L, z, z+HIGH)


def trim(m, w, teeth=True):
    """Crown cornice and the belt course over the shops."""
    L = w.length
    w.box(L/2, TOP-.24, L-.04, .55, .24, TEAL, SKIN+.27)
    w.box(L/2, TOP-.46, L-.1, .36, .22, DEEP, SKIN+.18)
    w.box(L/2, SHOP, L-.04, .24, .26, TEAL, SKIN+.12)
    if m.detail:
        w.box(L/2, TOP-1.08, L-.1, .1, .14, TEAL, SKIN+.05)
        if teeth:
            n = round(L/.42)
            for i in range(n):
                w.box((i+.5)*L/n, TOP-.68, .2, .2, .22, TEAL, SKIN+.1)


def clay_shops(m, w):
    """East shop, central recessed entry and the red hotel door at the west end."""
    L = w.length
    skin(w, 0, L, 4.12, SHOP, TEAL)
    skin(w, 0, L, 2.86, 3.04, TEAL)
    for s, wide in ((.13, .26), (4.6, .36), (8.42, .28), (L-.13, .26)):
        skin(w, s-wide/2, s+wide/2, -1, 4.12, TEAL)

    # Tall transoms, dark apart from the pane over the lobby and one beside it.
    w.panel(2.34, 3.04, 4.16, 1.08, PANE, .08)
    w.panel(5.7, 3.04, 1.84, 1.08, PANE, .08)
    w.panel(7.45, 3.04, 1.66, 1.08, ROOM, .08)
    w.panel(9.15, 3.04, 1.18, 1.08, ROOM, .08)

    # East shop behind its folding gate.
    w.box(2.34, -1, 4.16, .2, 1.55, BASE, .1)
    w.panel(2.34, .55, 4.16, 2.31, PANE, .06)
    w.box(2.45, 0, 1.45, .06, 2.7, DEEP, .19)
    w.panel(2.45, .3, 1.15, 2.25, PANE, .24)
    # Tiled wall with its empty display frame.
    w.box(5.68, -1, 1.8, .2, 3.86, TILE, .1)
    w.box(5.66, .75, 1.55, .06, 1.6, BASE, .22)
    w.panel(5.66, .87, 1.31, 1.36, 'b9bcb8', .26)
    # Recessed doorway and hotel door.
    w.box(7.43, -1, 1.7, .1, 3.86, TILE, .05)
    w.box(7.55, 0, 1.0, .06, 2.25, RED, .12)
    w.box(9.15, -1, 1.18, .12, 3.86, RED, .06)
    if m.detail:
        for i in range(1, 6):
            w.box(.26+i*4.16/6, 3.04, .07, .1, 1.08, TEAL, .12)
        for s in (5.35, 6.0, 7.05, 7.7):
            w.box(s, 3.04, .07, .1, 1.08, TEAL, .12)
        w.box(5.05, 3.04, .5, .06, 1.08, PLAIN, .12)
        for i in range(6):
            w.box(5.05, 3.14+i*.16, .44, .06, .05, DARK, .17)
        w.box(2.45, .1, .05, .04, 2.5, DEEP, .26)
        w.box(9.15, 2.3, 1.1, .05, .08, 'd8d5cc', .14)
        w.box(9.55, 1.0, .06, .06, .25, CURB, .15)
        w.box(7.85, 1.0, .06, .06, .2, CURB, .18)
        w.box(9.15, 1.35, .32, .03, .45, PANE, .13)
        # Open diagonal lattice of the gate.
        for i in range(8):
            a = .3+i*.51
            for p, q in ((a, a+.5), (a+.5, a)):
                m.wire(w.pt(p, .6, .27), w.pt(q, 2.6, .27), .014, '4b5357')
        w.box(2.34, 2.62, 4.1, .04, .05, DARK, .27)
        for s in (7.45, 9.15):
            x, y, z = w.pt(s, 3.45, .2)
            m.column(x, y, z, .1, .2, lit('ffd49a'), 8)
        m.light(*w.pt(8.3, 2.7, .7), 2.6, 'ffc27c')


def commercial_shops(m, w):
    """Plain concrete piers on the window module, with one dim shop bay."""
    L = w.length
    step = L/5
    skin(w, 0, L, 3.45, SHOP, PLAIN)
    for i in range(6):
        half = .3 if i in (0, 5) else .38
        s = min(max(i*step, half), L-half)
        skin(w, s-half, s+half, -1, 3.45, PLAIN)
    for i in range(5):
        a, b = i*step+(.6 if i == 0 else .38), (i+1)*step-(.6 if i == 4 else .38)
        s, wide = (a+b)/2, b-a
        door = i in (1, 4)
        if not door:
            w.box(s, -1, wide, .18, 1.6, PLAIN, .09)
        w.panel(s, 0 if door else .6, wide, 2.5 if door else 1.9, PANE, .05)
        w.panel(s, 2.62, wide, .83, ROOM if i == 3 else PANE, .05)
        w.box(s, 2.48, wide, .12, .14, DARK, .08)
        if m.detail:
            w.box(s, 0 if door else .6, .07, .08, 2.85 if not door else 3.45, DARK, .08)
            if door:
                w.box(s, 0, wide, .06, .22, DARK, .08)


def escape(m, w, s):
    """Two iron balconies joined by a ladder that climbs over the cornice."""
    out = SKIN+.95
    wide = 2.3
    a, b = s-wide/2, s+wide/2
    for z in (SILLS[0]-.2, SILLS[1]-.2):
        w.box(s, z, wide, .95, .07, IRON, SKIN+.475)
        if m.detail:
            for h in (.5, .95):
                m.rail([w.pt(a, z+h, SKIN), w.pt(a, z+h, out), w.pt(b, z+h, out), w.pt(b, z+h, SKIN)],
                       .022, IRON, 4)
            for i in range(12):
                p = a+i*wide/11
                m.wire(w.pt(p, z, out), w.pt(p, z+.95, out), .012, '55717a')
            for p in (a+.15, b-.15):
                m.beam(w.pt(p, z-.6, SKIN), w.pt(p, z, out-.1), .025, IRON, 4)
        else:
            w.box(s, z+.9, wide, .05, .05, IRON, out)
    x0, x1 = s+.62, s+1.0
    if m.detail:
        for p in (x0, x1):
            m.beam(w.pt(p, SILLS[0]-.2, out-.1), w.pt(p, TOP+.7, out-.1), .022, IRON, 4)
            m.beam(w.pt(p, TOP+.7, out-.1), w.pt(p, TOP+.4, -.2), .022, IRON, 4)
        for i in range(24):
            z = SILLS[0]+.1+i*.33
            m.wire(w.pt(x0, z, out-.1), w.pt(x1, z, out-.1), .012, '55717a')
        # Drop ladder stowed on the lower balcony.
        for p in (a+.25, a+.55):
            m.beam(w.pt(p, 4.1, out+.08), w.pt(p, 6.9, out+.08), .02, IRON, 4)
    else:
        w.box((x0+x1)/2, SILLS[0]-.2, .3, .05, TOP+.9-SILLS[0], IRON, out-.1)


def lightwell(m, x, y, w, d, h):
    """Raised curb around a dark slot."""
    t = .4
    for side in (-1, 1):
        m.box(x, y+side*(d-t)/2, DECK, w, t, h, UNIT, bottom=False)
        m.box(x+side*(w-t)/2, y, DECK, t, d-2*t, h, UNIT, bottom=False)
    m.box(x, y, DECK, w-2*t, d-2*t, .08, DARK, bottom=False)


def roof(m):
    m.cap(PLAN, TOP, PLAIN, [WELL[::-1]])
    m.sides(WELL[::-1], DECK, WELL[::-1], TOP, SIDE)
    m.cap(WELL, DECK, ROOF)
    lightwell(m, 2.0, 9.7, 6.3, 1.7, .95)
    lightwell(m, -.35, .8, 4.6, 1.7, 1.1)
    # Survey equipment as x, y, width, depth, height, colour.
    for x, y, w, d, h, paint in (
            (2.32, 4.07, 2.3, 2.5, 1.6, UNIT),
            (3.6, .8, 2.6, 3.1, 1.9, 'd9dad6'),
            (-4.56, -1.1, 3.0, 2.2, 1.95, UNIT),
            (-4.2, -4.66, 4.3, 4.6, 2.8, '8f918f'),
            (.86, -2.68, 4.2, 1.3, 1.75, CURB),
            (1.06, -5.66, 2.3, 2.9, 1.75, UNIT),
            (-.55, -8.23, 11.6, 2.0, 2.05, '92928d'),
            (-1.85, -10.84, 2.4, 2.6, 1.6, 'c9c3b0'),
            (-7.7, -9.44, 1.4, 1.9, 1.9, UNIT)):
        m.box(x, y, DECK, w, d, h, paint, bottom=False)
        if m.detail:
            m.box(x, y, DECK+h, w-.3, d-.3, .06, paint, bottom=False)
    m.box(2.0, 14.5, DECK, .85, .85, 1.5, CURB, bottom=False)
    if m.detail:
        for x, y in ((3.6, .3), (3.6, 1.4)):
            m.column(x, y, DECK+1.96, .4, .12, DARK, 10)
        m.box(2.32, 5.34, DECK+.1, .9, .06, 1.4, DARK)
        for i in range(9):
            m.box(-5.5+i*1.24, -8.23, DECK+2.11, .07, 1.7, .05, UNIT)
        for x, y in ((-2, 16.5), (5, 12.3), (-2, 6), (5, -12.5), (-6, -13.6)):
            m.column(x, y, DECK, .09, .7, CURB, 7)


def build(m):
    sides = m.walls(CORE)
    # Edge 0 is Clay Street and edge 4 is Commercial Street.
    for i, w in enumerate(sides):
        w.panel(w.length/2, -1, w.length, TOP+1, PALE if i in (0, 4) else SIDE, 0)
    clay, commercial = sides[0], sides[4]

    clay_shops(m, clay)
    upper(m, clay, 3, {(0, 0), (1, 1)})
    trim(m, clay)
    escape(m, clay, clay.length*5/6)

    commercial_shops(m, commercial)
    upper(m, commercial, 5, {(0, 3), (1, 0), (1, 2)})
    trim(m, commercial, teeth=False)
    roof(m)
