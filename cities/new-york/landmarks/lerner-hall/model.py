"""Lerner Hall. A brick Broadway wing, a glass ramp hall and a campus wing.

Local +X runs from Broadway towards the campus lawns, +Y runs uptown.
"""
from math import cos, pi, sin
from art import (ashlar, brick, clear_glass, glass, lit, rectangle,
                 standing_seam, warm)

PLACE = dict(name="Lerner Hall", at=[-73.96391, 40.80684], angle=-29.03,
             group="building", detail=70, view=[-3, 4, 11, 18.75, 57, -112],
             anchor=[-6, 0, 35], replace=[[-7.7, 1, 7, 7]])

STONE = ashlar("e2d6bf")
TRIM = "e6dfd0"
GRANITE = "b59a8c"
BRICK = brick("9a6e63")
COPPER = standing_seam("7fb3a0")
SHEET = "a9b3b8"
FRAME = "cbd3d5"
STEEL = "89959a"
GUTTER = "a4c9b8"
CONCRETE = "b9b6ac"
ROOF = "cfcdc6"
DARK = glass("33414b")
PANE = clear_glass("93cbbd")
BLOCK = glass("b7c7b5")
LAMP = warm("5d625f")
BLOCK_LIT = warm("b7c7b5")

W, E = -39.25, 24.1         # street and campus faces
S, N = -21.85, 23.9
A, B = -20.2, 9.3           # the hall between the wings
GN = 23.2                   # glass front


def room(*key):
    """The same few rooms stay lit in both versions."""
    n = 7
    for k in key:
        n = (n*31 + k*17 + 11) % 97
    return n % 9 < 2


def bays(m, wall, n, z, w, h, key, start=0, end=None, skip=(), trim=True):
    """An even row of punched windows, with a sill and lintel up close."""
    end = wall.length if end is None else end
    for i in range(n):
        if i in skip:
            continue
        s = start + (end-start)*(i+.5)/n
        wall.panel(s, z, w, h, LAMP if room(key, i) else DARK, .05)
        if m.detail:
            wall.panel(s, z, .07, h, FRAME, .08)
            wall.panel(s, z+h*.55, w, .07, FRAME, .1)
            if trim:
                wall.box(s, z-.2, w+.3, .26, .2, TRIM, .1)
                wall.panel(s, z+h, w+.36, .32, TRIM, .07)


def band(wall, z, h, depth, paint, a=0, b=None):
    b = wall.length if b is None else b
    wall.box((a+b)/2, z, b-a, depth, h, paint, depth/2-.02)


def parapet(m, x0, x1, y0, y1, z, h, paint, sides="nesw"):
    t = .35
    if "n" in sides: m.box((x0+x1)/2, y1-t/2, z, x1-x0, t, h, paint, bottom=False)
    if "s" in sides: m.box((x0+x1)/2, y0+t/2, z, x1-x0, t, h, paint, bottom=False)
    if "e" in sides: m.box(x1-t/2, (y0+y1)/2, z, t, y1-y0-2*t, h, paint, bottom=False)
    if "w" in sides: m.box(x0+t/2, (y0+y1)/2, z, t, y1-y0-2*t, h, paint, bottom=False)


def rect(x0, x1, y0, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def glass_block(m, wall, s, w, segments, on):
    """A tall strip of glass block, divided by plain metal bands."""
    z0, z1 = segments[0][0], sum(segments[-1])
    wall.panel(s, z0-.2, w+.3, z1-z0+.4, SHEET, .07)
    for k, (z, h) in enumerate(segments):
        wall.panel(s, z, w, h, BLOCK_LIT if k in on else BLOCK, .1)
        if m.detail:
            for j in range(1, 6):
                wall.panel(s-w/2+w*j/6, z, .035, h, "93a596", .12)
            for j in range(1, 9):
                wall.panel(s, z+h*j/9, w, .035, "93a596", .13)


def doors(m, wall, s, on):
    """Street doors reach the Broadway pavement, below campus level."""
    wall.panel(s, -.75, 2.15, 4.75, LAMP if on else DARK, .05)
    wall.panel(s, 1.75, 2.15, .14, FRAME, .08)
    if m.detail:
        for u in (-1.03, 0, 1.03):
            wall.panel(s+u, -.75, .09, 4.75, FRAME, .1)


def broadway(m):
    y0, y1 = -17.2, 23.6
    out, sill, crown = W-.35, 7.5, 7.95     # the base stands proud of the brick
    ring, base = rect(W, A, y0, y1), rect(out, A, y0, y1)
    m.prism(base, -3, .5, GRANITE, cap=False)
    m.prism(base, .5, sill, STONE, cap=False)
    m.prism(ring, sill, 8, STONE, cap=False)
    m.prism(ring, 8, 24.4, BRICK, cap=False)
    m.prism(ring, 24.4, 28.7, STONE, cap=False)
    m.prism(rect(W-.4, A, y0, y1+.4), 28.7, 29.4, GUTTER, TRIM, bottom=True)
    south, east, north, west = m.walls(ring)
    street = m.wall((out, y1), (out, y0))
    # A rounded glass block ledge runs along the whole street front.
    k = 4 if m.detail else 2
    arc = [(W-.35*cos(pi/2*i/k), sill+(crown-sill)*sin(pi/2*i/k)) for i in range(k+1)]
    for (xa, za), (xb, zb) in zip(arc, arc[1:]):
        m.quad((xa, y1, za), (xa, y0, za), (xb, y0, zb), (xb, y1, zb), BLOCK)
        m.tri((W, y1, sill), (xa, y1, za), (xb, y1, zb), FRAME)
        m.tri((W, y0, sill), (xb, y0, zb), (xa, y0, za), FRAME)
    if m.detail:
        for i in range(17):
            y = y1-.04-(y1-y0-.08)*i/16
            m.rail([(x, y, z) for x, z in arc], .04, FRAME, 3)
    first = 5.2                             # stone corner beside the glass hall
    for low, high, n, face, a in ((street, west, 16, 0, 0), (north, north, 5, 1, first)):
        band(high, 8, .45, .28, TRIM)
        band(high, 16.1, .3, .2, TRIM, a)
        band(high, 24.4, .4, .28, TRIM)
        for i in range(n):                  # shopfront bays, then the mezzanine
            s = a+(low.length-a)*(i+.5)/n
            on = i % 5 == 2
            if face == 0 and i in (0, 1, 6, 7, 8, 9):
                doors(m, low, s, i in (1, 7, 8))
                continue
            low.panel(s, .7, 1.85, 3.3, LAMP if on else DARK, .05)
            if m.detail:
                low.panel(s, 3.05, 1.85, .09, FRAME, .08)
                low.panel(s, .7, .08, 2.35, FRAME, .08)
        bays(m, low, n, 4.8, 1.4, 1.9, 10+face, a, trim=False)
        for f in range(4):
            bays(m, high, n, 9.4+3.8*f, 1.25, 2.2, 20+10*face+f, a)
        bays(m, high, n, 25.45, 1.25, 2.1, 40+face, a, trim=False)
    # Five piers gather the street windows into four groups of four.
    for i in range(5):
        s = min(max(west.length*i/4, .3), west.length-.3)
        west.box(s, 8.45, .6, .24, 15.95, TRIM, .1, top=False)
    north.panel(first/2, 8.45, first, 15.95, STONE, .04)
    glass_block(m, north, 2.1, 2.4, [(1.4+5.4*i, 5.1) for i in range(5)], (2, 3))
    east.panel(east.length-1.1, 8, 2.2, 16.4, STONE, .04)
    m.light(out-1, 3.2, 3.2, 6, "ffdca8")
    # Two floors look over the lower roofs towards the campus.
    band(east, 24.4, .4, .2, TRIM)
    bays(m, east, 16, 25.45, 1.15, 2.1, 50, 0, 38.6, trim=False)
    bays(m, east, 16, 20.8, 1.15, 2.2, 51, 0, 38.6, skip=range(10))
    # The copper roof has its long slope on Broadway and returns uptown.
    ax, ay, az, top = -33.8, 17.9, 30., 33.85
    x0, yn, ys = -38.5, 22.6, -16.3
    m.prism([(-22.5, ys), (-22.5, yn), (x0, yn), (x0, ys)], 29.4, az, COPPER, cap=False)
    m.quad((x0, yn, az), (x0, ys, az), (ax, ys, top), (ax, ay, top), COPPER)
    m.quad((-22.5, yn, az), (x0, yn, az), (ax, ay, top), (-22.5, ay, top), COPPER)
    m.quad((x0, ys, az), (-22.5, ys, az), (-22.5, ys, top), (ax, ys, top), COPPER)
    m.quad((-22.5, ys, az), (-22.5, ay, az), (-22.5, ay, top), (-22.5, ys, top), COPPER)
    m.tri((-22.5, ay, az), (-22.5, yn, az), (-22.5, ay, top), COPPER)
    m.quad((ax, ys, top), (-22.5, ys, top), (-22.5, ay, top), (ax, ay, top), ROOF)
    if m.detail:
        parapet(m, ax, -22.5, ys, ay, top, .22, "cfcabd")
        for x, y, w in ((-31, 13, 1.1), (-28, 9, .5), (-30, 3, .4), (-27, -10, .6)):
            m.box(x, y, top, w, w, .5, SHEET, bottom=False)
    # A recessed glazed link keeps the wing clear of Carman Hall.
    m.prism(rect(-38.8, A, S, y0), -3, 18.45, STONE, ROOF)
    slot = m.wall((-38.8, y0), (-38.8, S))
    for f in range(5):
        slot.panel(slot.length/2, .4+3.6*f, 3.5, 3, LAMP if f == 2 else DARK, .05)
        if m.detail:
            for u in (-.58, .58):
                slot.panel(slot.length/2+u, .4+3.6*f, .08, 3, FRAME, .08)


def roof_z(x):
    return 18.85 + (17.0-18.85)*(x-A)/(B-A)


def glass_z(x):
    return 14.5 + (16.45-14.5)*(x-A)/(B-A)


def hall(m):
    y0, back, y1 = -16.9, 11.5, 20.6
    m.prism(rect(A, B, y0, back), -3, 16.9, CONCRETE, cap=False)
    m.prism(rect(A, B, back, GN), -3, 1.2, GRANITE, "8d8a84")
    # Balconies of the lounges and mail floors behind the ramps.
    deep = m.wall((B, back), (A, back))
    for f in range(4):
        z = 1.2+3.75*f
        for i in range(9):
            s = deep.length*(i+.5)/9
            on = (i*2+f*3) % 5 < 2
            deep.panel(s, z+.35, 2.5, 2.3, LAMP if on else DARK, .06)
        m.box((A+B)/2, back+.9, z+3.0, B-A, 1.8, .7, "cfccc2")
    for wall in (m.wall((B, GN), (B, back)), m.wall((A, back), (A, GN))):
        wall.panel(wall.length/2, 1.2, wall.length, 13.2, CONCRETE, .05)
    # Pitched roof over the hall, with its rows of small skylights.
    a, b = roof_z(A), roof_z(B)
    m.quad((A, 8.2, a), (B, 8.2, b), (B, y1, b), (A, y1, a), ROOF)
    m.quad((A, y1, a-.75), (B, y1, b-.75), (B, back, b-.75), (A, back, a-.75), CONCRETE)
    for i in range(8):
        for y in (10.6, 14.2, 17.8):
            x = A+2.1+i*3.42
            r, z = .75, roof_z(x)
            base = rectangle(x, y, 2*r, 2*r)
            low = z-.06
            if m.detail:
                m.prism(base, low-.05, z+.25, SHEET, cap=False)
                low = z+.25
            for p, q in zip(base, base[1:]+base[:1]):
                m.tri((*p, low), (*q, low), (x, y, z+.72), glass("a9bec4"))
    # Fascia: a truss deepens towards Broadway as the glass roof falls away.
    m.quad((B, y1, b-.75), (A, y1, a-.75), (A, y1, a+.2), (B, y1, b+.2), SHEET)
    m.quad((B, y1, glass_z(B)), (A, y1, glass_z(A)), (A, y1, a-.75), (B, y1, b-.75), glass("7ba69d"))
    # The ramps climb back and forth just inside the glass.
    for i, (p, q) in enumerate(((2, 4), (6.4, 4.4), (6.8, 8.8), (11.2, 9.2), (11.6, 13.6))):
        f, r = 22.65, 20.3
        m.quad((A, r, p), (B, r, q), (B, f, q), (A, f, p), glass("8fb8b2"))
        m.quad((A, f, p-.3), (B, f, q-.3), (B, r, q-.3), (A, r, p-.3), STEEL)
        m.quad((B, f, q-.3), (A, f, p-.3), (A, f, p), (B, f, q), STEEL)
        m.quad((B, r-.02, q-.45), (A, r-.02, p-.45), (A, r-.02, p-.3), (B, r-.02, q-.3),
               lit("a3cad8"))
        if m.detail:
            for h in (.5, 1.05):
                m.beam((A, f, p+h), (B, f, q+h), .035, FRAME, 3)
            for j in range(1, 12):
                t = j/12
                x, z = A+(B-A)*t, p+(q-p)*t
                m.beam((x, f, z), (x, f, z+1.05), .03, STEEL, 3)
    for j in range(4):
        x = A+3.6+j*7.4
        m.column(x, 21.6, 1.2, .24, glass_z(x)-1.2, FRAME, 8 if m.detail else 4, cap=False)
        if m.detail:
            m.beam((x, 21.6, 7), (x+3.6, GN-.1, glass_z(x+3.6)-.2), .09, FRAME, 4)
            m.beam((x, 21.6, 7), (x-3.4, GN-.1, 3), .09, FRAME, 4)
    # One transparent sheet for the front and one for the falling roof.
    a, b = glass_z(A), glass_z(B)
    m.quad((B, GN, -1), (A, GN, -1), (A, GN, a), (B, GN, b), PANE)
    m.quad((A, GN, a), (A, y1, a), (B, y1, b), (B, GN, b), PANE)
    front = m.wall((B, GN), (A, GN))
    cols = 12
    for i in range(cols+1):
        if not m.detail and i % 3:
            continue
        s = min(max(front.length*i/cols, .05), front.length-.05)
        x = B-s
        w = .07 if m.detail else .1
        front.panel(s, 1.2, w, glass_z(x)-1.2, FRAME, .03)
        if m.detail:
            m.quad((x-w/2, y1, glass_z(x)+.04), (x+w/2, y1, glass_z(x)+.04),
                   (x+w/2, GN, glass_z(x)+.04), (x-w/2, GN, glass_z(x)+.04), FRAME)
    for j in range(1, 7 if m.detail else 1):
        front.panel(front.length/2, 1.2+1.9*j, front.length, .055, FRAME, .04)
    m.beam((A, GN, a), (B, GN, b), .12, FRAME, 4)
    m.box((A+B)/2, GN+.05, -1, B-A, .3, 2.2, GRANITE, bottom=False)
    for x in (-15, -5, 4):
        m.light(x, 19, 6, 9, "ffe2b4")
    # Louvred roof steps down to a small terrace behind Carman Hall.
    m.quad((A, y0, 16.9), (B, y0, 16.9), (B, -11.7, 22), (A, -11.7, 22), SHEET)
    m.prism(rect(A, B+.3, S, y0), -3, 10.25, BRICK, "cbc6ba")


def campus(m):
    lx, ly, dy = 21.7, 10.8, 18.8      # loggia and entrance corner
    m.prism([(B, S), (E, S), (E, dy), (lx, dy), (lx, N), (B, N)], -3, 1.95, GRANITE, cap=False)
    m.prism([(B, S), (E, S), (E, dy), (lx, dy), (lx, N), (B, N)], 1.95, 5.3, STONE, cap=False)
    m.prism(rect(B, E, S, N), 5.3, 6.3, STONE, "c9c2b3", bottom=True)
    body = [(B, S), (E, S), (E, ly), (lx, ly), (lx, N), (B, N)]
    m.prism(body, 6.3, 12.4, BRICK, cap=False)
    m.prism(rect(B, E, S, N), 12.4, 13, TRIM, cap=False, bottom=True)
    m.prism(rect(B, E, S, N), 13, 16.85, STONE, "c8c1b2")
    # The low deck south of the penthouse stands behind this parapet.
    parapet(m, B, E, S, N, 16.85, .3, TRIM, "nes")
    m.box(E-.55, N-.55, -1, 1.1, 1.1, 6.3, STONE, top=False)

    east = m.wall((E, S), (E, N))
    north = m.wall((E, N), (B, N))
    n = 14
    bays(m, east, n, 13.9, .85, 1.9, 60, trim=False)
    solid = ly-S
    bays(m, east, 10, 9.6, 1.1, 1.9, 61, 0, solid)
    bays(m, east, 10, 6.9, 1.1, 1.8, 62, 0, solid)
    bays(m, east, 12, 2.35, 1.5, 2.6, 63, 0, dy-S, trim=False)
    band(east, 5.3, .25, .15, TRIM)

    # North face from left to right: glazing, blank stone and glass block.
    top = E-lx
    for i in range(3):
        north.panel(top+1.1+2.2*i, 13.9, .95, 1.9, LAMP if i == 1 else DARK, .05)
    x0, x1 = top, top+6.6
    north.panel((x1+north.length)/2, 5.3, north.length-x1, 11.55, STONE, .04)
    m.wall((B, N), (B, GN)).panel((N-GN)/2, 5.3, N-GN, 11.55, STONE, .04)
    glass_block(m, north, 13.0, 2.3, [(2.2, 4.2), (6.8, 4.3), (11.5, 4.6)], (2,))
    lattice(m, north, x0, x1, 6.35, 12.4, 5, 5, 70)
    lattice(m, north, x0, x1, 1.75, 5.3, 5, 2, 71)
    # Recessed cafe glazing, entrance doors and the half round bay.
    inner = m.wall((lx, ly), (lx, N))
    lattice(m, inner, 0, inner.length, 6.35, 12.4, 9, 6, 72)
    doors = m.wall((lx, dy), (lx, N))
    lattice(m, doors, 0, doors.length, 1.75, 5.3, 4, 2, 73)
    k = 10 if m.detail else 5
    cx, cy, r = lx, 16.6, 1.95
    arc = [(cx+r*cos(-pi/2+pi*i/k), cy+r*sin(-pi/2+pi*i/k)) for i in range(k+1)]
    for (p, q) in zip(arc, arc[1:]):
        m.quad((*p, 6.3), (*q, 6.3), (*q, 12.4), (*p, 12.4), DARK)
    if m.detail:
        rim = [(cx+(r+.03)*cos(-pi/2+pi*i/k), cy+(r+.03)*sin(-pi/2+pi*i/k)) for i in range(k+1)]
        for j in range(7):
            m.rail([(*p, 6.35+j) for p in rim], .05, FRAME, 3)
        for p in rim[::2]:
            m.beam((*p, 6.3), (*p, 12.4), .05, FRAME, 3)
    seg = 14 if m.detail else 7
    m.column(E-.75, N-.75, 6.3, .62, 6.1, BRICK, seg, cap=False)
    m.column(E-.75, 13.2, 6.3, .4, 6.1, CONCRETE, seg, cap=False)
    if m.detail:
        path = [(E-.12, ly), (E-.12, N-.12), (lx, N-.12)]
        for h in (.25, .5, .75, 1.05):
            m.rail([(*p, 6.3+h) for p in path], .025, STEEL, 3)
        for j in range(8):
            y = ly+.3+j*1.75
            m.beam((E-.12, y, 6.3), (E-.12, y, 7.35), .03, STEEL, 3)
    m.light(E+.8, N-2.5, 4.6, 6, "ffdca8")


def lattice(m, wall, a, b, z0, z1, cols, rows, key):
    """A storefront of dark panes in a pale frame, with a few lit rooms."""
    wall.panel((a+b)/2, z0, b-a, z1-z0, DARK, .05)
    for i in range(cols):
        for j in range(rows):
            if room(key, i, j):
                wall.panel(a+(b-a)*(i+.5)/cols, z0+(z1-z0)*j/rows,
                           (b-a)/cols, (z1-z0)/rows, LAMP, .07)
    for i in range(cols+1):
        if m.detail or i in (0, cols):
            wall.panel(min(max(a+(b-a)*i/cols, a+.05), b-.05), z0, .1, z1-z0, FRAME, .1)
    for j in range(rows+1):
        if m.detail or j in (0, rows):
            wall.panel((a+b)/2, min(z0+(z1-z0)*j/rows, z1-.1), b-a, .1, FRAME, .12)


def penthouse(m):
    """Gym and plant enclosure in pale sheet metal, set back on every side."""
    px, z, top = 18.7, 16.85, 22.05
    ring = [(A, -11.7), (9.6, -11.7), (9.6, -20.6), (13.7, -20.6), (13.7, -16.9),
            (px, -16.9), (px, 14.3), (9.6, 14.3), (9.6, 8.2), (A, 8.2)]
    m.prism(ring, z, top, SHEET, ROOF)
    m.prism(rect(B, 13, S, -20.6), 10.25, 16.86, SHEET, ROOF)
    m.wall((px, -16.9), (px, 14.3)).panel(27, 19.4, 2.4, 1.5, STEEL, .05)
    m.wall((px, 14.3), (9.6, 14.3)).panel(4, 19.4, 2.4, 1.5, STEEL, .05)
    if m.detail:
        east = m.wall((px, -16.9), (px, 14.3))
        for i in range(1, 9):
            east.panel(31.2*i/9, z, .06, top-z, STEEL, .03)
        front = m.wall((9.6, 8.2), (A, 8.2))
        for i in range(1, 9):
            front.panel(front.length*i/9, 18.9, .06, top-18.9, STEEL, .03)
        for x, y, w in ((13, 3, 1.4), (14, -2, .8), (12, -4, .8), (-8, 2, .6), (3, -3, .6)):
            m.box(x, y, top, w, w, .55, SHEET, bottom=False)
        for i in range(5):
            m.box(-15+i*2.4, -9.6, top, 1.3, 1.5, .35, SHEET, bottom=False)


def build(m):
    broadway(m)
    hall(m)
    campus(m)
    penthouse(m)
