"""Elfreth's Alley Museum, the joined houses at 124 and 126.

The alley runs along the negative Y side. 124 is on the left (-X) and 126 on
the right, with a garden passage between their front doors.
"""
from art import brick, glass, lit, metal, pavers, shingle, warm

PLACE = dict(
    name="Elfreth's Alley Museum",
    at=[-75.1424025, 39.9527001],
    angle=168,
    group="attraction",
    view=[0, -.6, 4.6, 20.92, 47, 172],
    detail=60,
    replace=[[[-4.9, -5.36], [4.9, -5.36], [4.9, 5.5], [.72, 5.5], [.72, .82],
              [-1.5, .82], [-1.5, 3.55], [-4.75, 3.55], [-4.9, .82]]],
    lot=dict(ground=[-4.95, -5.4, 4.95, 6.6], surface="plaza"),
)

BRICK = brick("a5604e")
ARCH = brick("8a4437")
HEADER = "6b4a48"
TRIM = "cfae68"
PANEL = "bd9a55"
COVE = "eadfd3"
SHAKE = shingle("6b635c")
RED = metal("81323c")
RED_ROOF = "a26360"
PANE = glass("3b4a55")
IRON = metal("2b2c2e")
MARBLE = "dcd8cd"

FRONT, REAR = -5.36, .82
# Gambrel section through both front houses, as (y, z).
ROOF = [(-5.76, 5.8), (-4.32, 7.68), (-2.6, 8.36), (-.72, 7.62), (1.12, 5.8)]


def upper(y):
    """Height of the gambrel at y."""
    for (a, za), (b, zb) in zip(ROOF, ROOF[1:]):
        if a <= y <= b:
            return za+(zb-za)*(y-a)/(b-a)


def shed(x):
    """Height of the red roof behind 126, which rises to the west wall."""
    return 7.65+.291*x


def sash(m, wall, s, z, w, h, light=False, rows=5, cols=4, frame=.11, tint=TRIM):
    """One multi-pane window. `s` runs along the wall and `z` is the sill."""
    wall.panel(s, z-frame, w+2*frame, h+2*frame, tint, .035)
    wall.panel(s, z, w, h, warm("a58d69") if light else PANE, .055)
    if m.detail:
        for i in range(1, cols):
            wall.panel(s+w*(i/cols-.5), z, .028, h, tint, .07)
        for i in range(1, rows):
            wall.panel(s, z+h*i/rows-.014, w, .055 if i == rows//2 else .028, tint, .072)
        wall.box(s, z-frame-.06, w+.32, .13, .07, tint, .06)


def shutter(m, wall, s, z, w, h):
    wall.box(s, z, w, .06, h, TRIM, .05)
    if m.detail:
        for a, b in ((.06, .42), (.48, .3), (.82, .13)):
            wall.panel(s, z+a*h, w-.14, b*h, PANEL, .095)


def door(m, wall, s):
    wall.box(s, .14, 1.16, .12, 2.68, TRIM, .02)
    wall.panel(s, .24, .88, 2.02, PANEL, .1)
    wall.panel(s, 2.38, .86, .27, PANE, .1)
    if m.detail:
        for u in (-.2, .2):
            for z, h in ((.4, .5), (1.05, .72), (1.9, .26)):
                wall.panel(s+u, z, .29, h, TRIM, .118)
        for u in (-.17, 0, .17):
            wall.panel(s+u, 2.38, .025, .27, TRIM, .115)
        wall.box(s+.33, 1.15, .06, .06, .06, IRON, .13)
    wall.box(s, 0, 1.45, .46, .15, MARBLE, .25)


def gable(m, x, side):
    """Brick end wall under the gambrel. side is -1 east, +1 west."""
    ring = [(FRONT, 0), (REAR, 0), (REAR, upper(REAR)), *ROOF[3:0:-1], (FRONT, upper(FRONT))]
    ring = [(x, y, z) for y, z in ring]
    if side < 0:
        ring.reverse()
    for a, b in zip(ring[1:], ring[2:]):
        m.tri(ring[0], a, b, BRICK)


def front_houses(m):
    south = m.wall((-4.9, FRONT), (4.9, FRONT))
    north = m.wall((4.9, REAR), (-4.9, REAR))
    for w in (south, north):
        w.panel(4.9, 0, 9.8, 5.8, BRICK, 0)
    gable(m, -4.9, -1)
    gable(m, 4.9, 1)
    for (a, za), (b, zb) in zip(ROOF, ROOF[1:]):
        m.quad((-4.9, a, za), (4.9, a, za), (4.9, b, zb), (-4.9, b, zb), SHAKE)
    # Boxed cornice and red gutter along both eaves.
    m.box(0, -5.5, 5.4, 9.84, .28, .22, TRIM)
    m.box(0, -5.57, 5.6, 9.84, .42, .15, TRIM)
    m.box(0, -5.76, 5.7, 9.86, .13, .14, RED)
    m.box(0, 1.0, 5.6, 9.8, .3, .16, TRIM)
    m.box(0, 1.14, 5.7, 9.8, .1, .12, RED)
    if m.detail:
        for (a, za), (b, zb) in zip(ROOF[:2], ROOF[1:3]):
            m.beam((0, a, za+.03), (0, b, zb+.03), .05, RED, 4)
            m.beam((-4.86, a, za+.03), (-4.86, b, zb+.03), .05, RED, 4)
        m.beam((0, -2.6, 8.39), (0, -.72, 7.65), .05, RED, 4)
        m.beam((0, -.72, 7.65), (0, 1.12, 5.83), .05, RED, 4)

    # Second floor.
    for s, on in ((1.2, False), (3.55, True), (6.35, False), (8.15, False)):
        sash(m, south, s, 3.86, .86, 1.36, on)
    # Shop floor: window, door, passage, door, window.
    for s, on in ((1.75, False), (8.05, True)):
        sash(m, south, s, 1.02, .98, 1.65, on, 6)
        for u in (-.86, .86):
            shutter(m, south, s+u, .93, .5, 1.8)
    door(m, south, 3.3)
    door(m, south, 6.4)
    south.arch(4.85, 0, 1.28, 2.78, ARCH, .02, 10 if m.detail else 6)
    south.arch(4.85, 0, 1.0, 2.64, "211d1e", .035, 10 if m.detail else 6)
    if m.detail:
        for i in range(9):
            u = (i-4)*.112
            h = 2.14+(.25-u*u)**.5
            south.box(4.85+u, .06, .024, .024, h-.1, IRON, .06)
        for z in (.3, 1.1, 2.1):
            south.box(4.85, z, .98, .03, .05, IRON, .06)
        # A sparse scatter of dark glazed headers from the Flemish bond.
        for r in range(27):
            z = .3+r*.19
            for i in range(24):
                s = .2+i*.41+(r % 2)*.205
                clear = (2.95 < z < 3.75 or z > 5.25 or s > 9.65
                         or (z < 2.95 and (min(abs(s-1.75), abs(s-8.05)) < 1.24 and z > .75
                                           or min(abs(s-3.3), abs(s-6.4), abs(s-4.85)) < .76))
                         or (z > 3.6 and min(abs(s-c) for c in (1.2, 3.55, 6.35, 8.15)) < .66))
                if not clear:
                    south.panel(s, z, .1, .06, HEADER, .012)

    # Sloped pent eave on 124, plaster cove on 126.
    a, b = -4.88, -.02
    m.quad((a, -6.02, 2.98), (b, -6.02, 2.98), (b, FRONT, 3.62), (a, FRONT, 3.62), SHAKE)
    m.quad((a, FRONT, 2.9), (b, FRONT, 2.9), (b, -6.02, 2.9), (a, -6.02, 2.9), TRIM)
    m.box((a+b)/2, -6.0, 2.88, b-a, .07, .12, TRIM)
    for x, flip in ((a, True), (b, False)):
        t = [(x, -6.02, 2.9), (x, FRONT, 2.9), (x, FRONT, 3.62)]
        m.tri(*(t[::-1] if flip else t), TRIM)
    a, b = .02, 4.88
    cove = [(FRONT-.05, 2.92), (FRONT-.1, 3.12), (FRONT-.25, 3.31), (FRONT-.54, 3.44)]
    if not m.detail:
        cove = [cove[0], cove[2], cove[3]]
    for (y, z), (v, w) in zip(cove, cove[1:]):
        m.quad((a, y, z), (b, y, z), (b, v, w), (a, v, w), COVE)
    for x, flip in ((a, False), (b, True)):
        fan = [(x, FRONT, 3.5)]+[(x, y, z) for y, z in cove]
        for p, q in zip(fan[1:], fan[2:]):
            m.tri(*((fan[0], p, q) if flip else (fan[0], q, p)), TRIM)
    m.box((a+b)/2, FRONT-.05, 2.83, b-a, .12, .1, TRIM)
    m.box((a+b)/2, FRONT-.31, 3.44, b-a, .6, .13, TRIM)
    m.quad((a, -5.99, 3.575), (b, -5.99, 3.575), (b, FRONT, 3.7), (a, FRONT, 3.7), SHAKE)
    m.box((a+b)/2, FRONT-.03, 3.68, b-a, .06, .06, RED)

    # Rear windows of 124, facing the garden.
    for s, on in ((6.05, True), (8.55, False)):
        sash(m, north, s, 3.95, .8, 1.25, on)
    for x in (-2.2, 2.7):
        dormer(m, x, x > 0)
    fittings(m, south)


def dormer(m, x, on):
    """Low shed dormer on the steep front slope."""
    w, y = .66, -5.36
    base, top = upper(y), 7.42
    m.quad((x-w, y, base), (x+w, y, base), (x+w, y, top), (x-w, y, top), TRIM)
    for s in (-1, 1):
        t = [(x+s*w, y, base), (x+s*w, -4.32, 7.68), (x+s*w, -4.32, 7.7), (x+s*w, y, top)]
        if s < 0:
            t.reverse()
        m.quad(*t, TRIM)
    e = w+.1
    m.quad((x-e, y-.16, 7.42), (x+e, y-.16, 7.42), (x+e, -3.95, 7.86), (x-e, -3.95, 7.86), SHAKE)
    m.box(x, y-.12, 7.3, 2*e, .12, .12, TRIM)
    wall = m.wall((x-w, y), (x+w, y))
    sash(m, wall, w, base+.13, .8, 7.24-base-.13, on, 3, 4, .05)


def fittings(m, south):
    # Blank hanging board on its iron bracket.
    m.box(-2.5, -5.85, 4.25, .05, .56, .62, "ddcda3")
    m.box(-2.5, -5.75, 4.98, .035, .8, .035, IRON)
    for x in (-4.8, 4.8):
        m.box(x, -5.44, 1.5, .09, .09, 1.45, TRIM)
        m.box(x, -5.44, 3.72, .09, .09, 1.75, TRIM)
        m.box(x, -5.46, 0, .24, .2, 1.52, TRIM)
    # Sloping cellar hatches below the two shop windows.
    for x in (-3.15, 3.35):
        a, b = x-.55, x+.55
        m.quad((a, -5.84, .1), (b, -5.84, .1), (b, FRONT, .48), (a, FRONT, .48), "c9b99c")
        m.quad((a, -5.84, 0), (b, -5.84, 0), (b, -5.84, .1), (a, -5.84, .1), "a99a80")
        m.quad((b, -5.84, 0), (b, FRONT, 0), (b, FRONT, .48), (b, -5.84, .1), "a99a80")
        m.quad((a, FRONT, 0), (a, -5.84, 0), (a, -5.84, .1), (a, FRONT, .48), "a99a80")
    m.light(0, -5.75, 2.5, 3.1, "ffc584")


def chimney(m, x, y, z, w, d, top, flues=2):
    m.box(x, y, z, w, d, top-z, BRICK, bottom=False)
    m.box(x, y, top-.2, w+.09, d+.09, .12, ARCH)
    if m.detail:
        for i in range(flues):
            v = (i-(flues-1)/2)*.4
            m.box(x+(v if w > d else 0), y+(0 if w > d else v), top, .22, .22, .05, "292426")


def rear_ell(m):
    """Three storeys behind 126 under one shed roof with a clipped corner."""
    a, b, back = .72, 4.9, 5.5
    zb = shed(b)
    east = m.wall((a, back), (a, REAR))
    m.quad((a, back, 0), (a, REAR, 0), (a, REAR, shed(a)), (a, back, shed(a)), BRICK)
    m.quad((b, REAR, 0), (b, back, 0), (b, back, zb), (b, REAR, zb), BRICK)
    m.quad((b, back, 0), (a, back, 0), (a, back, shed(a)), (b, back, zb), BRICK)
    ring = [(a-.1, back+.12), (a-.1, -.65), (3.0, -2.55), (b, -2.55), (b, back+.12)]
    top = [(x, y, shed(x)+.04) for x, y in ring]
    for p, q in zip(top[1:], top[2:]):
        m.tri(top[0], q, p, RED_ROOF)
    # Skirt from the shed roof down to the older gambrel, then around the eaves.
    under = [(x, y, shed(x)-.12) for x, y in ring]
    for i in (1, 2):
        lower = [(x, y, min(z, upper(y)-.05)) for x, y, z in under[i:i+2]]
        m.quad(top[i], top[i+1], lower[1], lower[0], RED)
    # West cheek between the front chimney and the straight ell wall.
    m.quad((b, -2.6, 8.3), (b, -.72, 7.55), (b, -.72, zb), (b, -2.55, zb), BRICK)
    m.quad((b, -.72, 7.55), (b, REAR, 6.0), (b, REAR, zb), (b, -.72, zb), BRICK)
    # Small east cheek where the ell stands clear of the lower rear slope.
    m.quad((a, REAR, 6.0), (a, -.65, 7.5), (a, -.65, shed(a)), (a, REAR, shed(a)), BRICK)
    m.quad(top[0], top[1], under[1], under[0], RED)
    m.quad(top[4], top[0], under[0], under[4], RED)
    for s, sill, h, on in ((1.2, 1.0, 1.5, False), (1.1, 3.55, 1.3, False),
                           (3.4, 3.55, 1.15, True), (1.1, 5.95, 1.2, False),
                           (3.4, 5.95, 1.05, False)):
        sash(m, east, s, sill, .85, h, on)
    door(m, east, 3.35)
    chimney(m, 3.35, 4.8, 8.4, .8, .62, 10.88)
    m.column(1.68, 4.85, 8.05, .1, 1.52, metal("a7a49d"), 8)


def small_ell(m):
    """Single-storey room behind 124 with a nearly flat roof."""
    a, b, back = -4.75, -1.5, 3.55
    lo, hi = 2.84, 3.14
    m.quad((b, REAR, 0), (b, back, 0), (b, back, lo), (b, REAR, hi), COVE)
    m.quad((a, back, 0), (a, REAR, 0), (a, REAR, hi), (a, back, lo), COVE)
    m.quad((b, back, 0), (a, back, 0), (a, back, lo), (b, back, lo), COVE)
    m.quad((a-.06, REAR, hi+.02), (b+.08, REAR, hi+.02), (b+.08, back+.1, lo+.02),
           (a-.06, back+.1, lo+.02), "57585a")
    m.box((a+b)/2, back+.08, lo-.12, b-a+.12, .06, .14, TRIM)
    sash(m, m.wall((b, back), (a, back)), 1.62, .95, 1.1, 1.35)
    sash(m, m.wall((b, REAR), (b, back)), 1.4, .95, .85, 1.35, True)


def build(m):
    m.box(0, .6, .01, 9.8, 11.96, .035, pavers("90604f"), bottom=False)
    front_houses(m)
    rear_ell(m)
    small_ell(m)
    chimney(m, 4.45, -2.95, 7.4, .84, 1.05, 9.6)
    chimney(m, -4.52, -2.15, 7.6, .7, .9, 9.45)
