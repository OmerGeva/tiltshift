"""Jamshed Bhabha Theatre, NCPA, Nariman Point.

Local frame: the stage tower stands at +X, the audience enters at -X facing
the sea, +Y is the garden front and -Y is NCPA Marg.
"""
from art import brick, glass, metal, warm

ENTRY = [(-34.1, -15.5), (-28.3, -15.5), (-28.3, 1.5), (-40.3, 1.5), (-40.3, -6.1)]
OUTLINE = [(-28.3, -28.2), (-18, -28.2), (-18, -21), (10, -21), (10, -20), (29.4, -20),
           (29.4, 18.6), (10, 18.6), (10, 21), (-18, 21), (-18, 28.2), (-28.3, 28.2),
           (-28.3, 1.5), (-40.3, 1.5), (-40.3, -6.1), (-34.1, -15.5), (-28.3, -15.5)]
# The plaza hugs the walls, clear of the campus service lanes.
GROUND = [(-29.2, -28.8), (-17.4, -28.8), (-17.4, -23.6), (10.6, -23.6), (10.6, -20.8), (30.2, -20.8),
          (30.2, 19.6), (10.6, 19.6), (10.6, 23.6), (-17.4, 23.6), (-17.4, 28.8), (-29.2, 28.8),
          (-29.2, 2.4), (-41.2, 2.4), (-41.2, -6.4), (-34.6, -16.4), (-29.2, -16.4)]

PLACE = dict(name="Jamshed Bhabha Theatre", at=[72.819946, 18.925067], angle=48.82,
             group="attraction", view=[-4, 4, 10, 18.75, 57, 158], detail=60,
             replace=[OUTLINE],
             lot=dict(ground=GROUND, surface="plaza"))

WHITE = "ebe7dd"
BEIGE = "c9bca1"
TRIM = "f5f1e8"
SEAM = "b0a48b"
FIN = "cbc2ae"
SHADE = "8c8271"
BACKING = "a1967f"
BROWN = brick("8a6a4c")
ROOF = "bcb7ab"
PLANT = metal("a3a7a6")
GLASS = glass("2f3b42")
DARK = metal("33373a")
ROOM = warm("8e7b5d")

HALL, TOWER = 21, 26.3


def bands(m, ring, levels):
    """Stack painted courses. Each entry is (top, paint), from the ground up."""
    z = 0
    for top, paint in levels:
        m.prism(ring, z, top, paint, cap=False)
        z = top


def rect(w, s, e, n):
    return [(w, s), (e, s), (e, n), (w, n)]


def block(m, w, s, e, n, z, top, paint, cap=None):
    m.box((w+e)/2, (s+n)/2, z, e-w, n-s, top-z, paint, top=cap, bottom=z > .2)


def parapet(m, ring, z, h=.7, t=.35):
    """A thin upstand around a rectangular roof, set over a recessed deck."""
    (w, s), _, (e, n), _ = ring
    m.cap(ring, z, ROOF)
    block(m, w, s, e, s+t, z, z+h, TRIM)
    block(m, w, n-t, e, n, z, z+h, TRIM)
    block(m, w, s+t, w+t, n-t, z, z+h, TRIM)
    block(m, e-t, s+t, e, n-t, z, z+h, TRIM)


def stage_tower(m):
    ring = rect(10, -16, 29.4, 16)
    bands(m, ring, [(9.4, BEIGE), (15.4, WHITE), (21.3, BEIGE), (TOWER-.7, WHITE)])
    parapet(m, ring, TOWER-.7)
    m.wire((11.2, 14.6, TOWER-.7), (11.2, 14.6, TOWER+4.2), .07, DARK)
    for y in (-8, 0, 8):
        block(m, 17, y-1.5, 21, y+1.5, TOWER-.7, TOWER+.35, PLANT)
    # Planted garden annexe on one side, the truck dock on the other.
    block(m, 10.05, 16, 29.4, 18.6, 0, 3.7, BROWN)
    block(m, 10.05, 16, 29.4, 18.75, 3.7, 4.4, TRIM, ROOF)
    block(m, 10.05, -20, 29.4, -16, 0, 7, BEIGE)
    block(m, 10.05, -20, 29.4, -16, 7, 7.7, WHITE, ROOF)
    dock = m.wall((10.05, -20), (29.4, -20))
    dock.panel(6.2, .1, 3, 5.6, DARK)
    if m.detail:
        dock.box(6.2, 5.95, 4.2, 1.2, .25, TRIM, .55)
    for s in (11, 13.6, 16.2):
        dock.panel(s, 3.6, 1.2, 1.3, ROOM if s == 13.6 else GLASS)
    garden = m.wall((29.4, 16), (10, 16))
    back = m.wall((29.4, -16), (29.4, 16))
    if m.detail:
        for z in (9.4, 15.4, 21.3):
            garden.panel(garden.length/2, z-.06, garden.length, .12, SEAM, .04)
            back.panel(16, z-.06, 32, .12, SEAM, .04)
        garden.panel(6.4, 4.4, .1, TOWER-5.2, SEAM, .06)
        back.panel(10.7, .2, .1, TOWER-1, SEAM, .06)
        back.panel(21.3, .2, .1, TOWER-1, SEAM, .06)
    # Dressing room windows at the two ends of the backstage wall.
    for f in range(4):
        for i, s in enumerate((2.4, 4.8, 27.2, 29.6)):
            on = (f*3+i*5) % 11 == 3
            if m.detail or on:
                back.panel(s, 2.3+f*3.4, 1.05, 1.35, ROOM if on else GLASS, .07)


def foyer(m, side):
    """Three storeys of foyer beside the hall. side=1 faces the garden."""
    def slab(w, e, near, far, z, top, paint, cap=None):
        s, n = sorted((near*side, far*side))
        block(m, w, s, e, n, z, top, paint, cap)

    def front(a, b, y):
        return m.wall((b, y), (a, y)) if side > 0 else m.wall((a, -y), (b, -y))

    # Structural fins carry the full height at both ends and beside the terrace.
    slab(9.3, 10, 15.5, 21, 0, HALL, TRIM)
    slab(-17.98, -16.4, 15.5, 20.6, 0, HALL, WHITE)
    slab(-.85, -.3, 15.5, 20.7, 7.5, HALL, TRIM)
    # A deep open terrace interrupts the white upper wall.
    slab(-.3, 9.3, 15.5, 20.7, 16.3, HALL, WHITE, ROOF)
    slab(-.3, 9.3, 15.5, 20.7, 7.5, 8.4, WHITE, SHADE)
    slab(-.3, 9.3, 20.35, 20.7, 8.4, 10.3, WHITE)
    front(-.3, 9.3, 15.5).panel(4.8, 8.4, 9.6, 7.9, BROWN, .06)
    slab(-.3, 9.3, 20.3, 20.8, 10.45, 10.75, TRIM)
    # Three tiers of close vertical louvres over the rest of the front.
    slab(-16.4, -.85, 15.5, 20.2, 7.5, HALL-.1, BACKING, ROOF)
    screen = front(-16.4, -.85, 20.2)
    n = 36 if m.detail else 15
    pitch = screen.length/n
    for i in range(n):
        s = (i+.5)*pitch
        screen.panel(s, 7.5, pitch*.58, HALL-7.6, FIN, .05)
    for z in (11.9, 16.3) if m.detail else ():
        screen.panel(screen.length/2, z, screen.length, .13, SHADE, .08)
    # Upper foyer glazing, sloping sun hoods, then the shaded ground floor.
    slab(-16.4, 9.3, 15.5, 19.7, 4.8, 7.5, GLASS)
    slab(-16.4, 9.3, 15.5, 18.4, 0, 4.8, GLASS)
    glazing, ground = front(-16.4, 9.3, 19.7), front(-16.4, 9.3, 18.4)
    bay = glazing.length/5
    for i in range(5):
        s = (i+.5)*bay
        a, b = s-bay/2+.25, s+bay/2-.25
        hood = [glazing.pt(a, 2.5, 1.9), glazing.pt(b, 2.5, 1.9),
                glazing.pt(b, 4.95, .1), glazing.pt(a, 4.95, .1)]
        m.quad(*hood, TRIM)
        lit_up, lit_down = i in (1, 4), i in (0, 2, 3)
        for k in range(3):
            t = a+(k+.5)*(b-a)/3
            if lit_up and k != i % 3:
                glazing.panel(t, 5.2, 1.35, 1.95, ROOM, .05)
            if lit_down and k != (i+1) % 3:
                ground.panel(t, .3, 1.35, 2.1, ROOM, .05)
            if m.detail and k:
                glazing.panel(a+k*(b-a)/3, 4.95, .1, 2.55, DARK, .09)
        if m.detail:
            glazing.panel(s, 6.45, b-a, .09, DARK, .09)
    for i in range(1, 5):
        s = i*bay
        glazing.box(s, 0, .4, .8, 7.5, SHADE, .2)
        if m.detail:
            p = [glazing.pt(s, 4.95, .6), glazing.pt(s, 2.5, 1.9), glazing.pt(s, 2.5, .6)]
            m.tri(*p, SHADE)
    if side > 0:
        m.light(*glazing.xy(glazing.length/2, 1.5), 1.6, 6, "ffd29a")


def front_wing(m):
    """The striped cross wing that faces the sea and shelters both foyers."""
    ring = rect(-28.3, -28.2, -18, 28.2)
    foot = rect(-27.5, -27, -18, 27)
    m.prism(foot, 0, 2.6, BROWN, cap=False)
    m.cap(ring[::-1], 2.6, SHADE)
    z, tops = 2.6, (3.8, 6.1, 8.1, 10.4, 12.3, 14.6, 16.5, HALL-.7)
    for i, top in enumerate(tops):
        m.prism(ring, z, top, BEIGE if i % 2 else WHITE, cap=False)
        z = top
    parapet(m, ring, HALL-.7)
    sea = m.wall((-28.3, 28.2), (-28.3, -28.2))
    for f, z in enumerate((6.6, 10.9, 15.1)):
        for i in range(12):
            s = 2.8+i*(sea.length-5.6)/11
            on = (f*7+i*5+f*i) % 13 in (2, 9)
            if m.detail or on:
                sea.panel(s, z, 1.15, 1.15, ROOM if on else GLASS, .06)
            if m.detail:
                sea.panel(s, z-.17, 1.4, .13, TRIM, .09)
    for side in (1, -1):
        w = m.wall((-18, 21), (-18, 28.2)) if side > 0 else m.wall((-18, -28.2), (-18, -21))
        for f, z in enumerate((6.6, 10.9, 15.1)):
            if m.detail or f == 1:
                w.panel(3.8, z, .95, 1.15, ROOM if f == 1 else GLASS, .06)


def entrance(m):
    """Low glazed entrance on the sea side, under a deep pale canopy."""
    n = len(ENTRY)
    cx, cy = -31, -5
    inner = [(cx+(x-cx)*(.93 if x < -29 else 1), cy+(y-cy)*.93) for x, y in ENTRY]
    inner = [(max(x, -40) if x < -28.4 else -28.3, y) for x, y in inner]
    m.prism(inner, 0, 4.3, GLASS, cap=False)
    m.prism(ENTRY, 4.3, 5.8, WHITE, cap=ROOF, bottom=True)
    for j, wall in enumerate(m.walls(inner)):
        if j == 1:
            continue
        count = max(2, round(wall.length/1.7))
        for i in range(count):
            s = (i+.5)*wall.length/count
            if (i*3+j) % 4 == 0:
                wall.panel(s, .35, wall.length/count-.3, 2.7, ROOM, .05)
            if m.detail:
                wall.box(i*wall.length/count, 0, .13, .16, 4.3, TRIM, .06)
        if m.detail:
            wall.panel(wall.length/2, 3.2, wall.length, .1, TRIM, .09)
    m.light(-40, -10, 2.4, 9, "ffd29a")


def build(m):
    m.cap(GROUND, .06, "c9c1b2")
    hall = rect(-18, -15.5, 10, 15.5)
    m.prism(hall, 0, HALL-.7, WHITE, cap=False)
    parapet(m, hall, HALL-.7)
    for x in (-11, -3.5, 4) if m.detail else (-3.5,):
        block(m, x-1.6, -9.5, x+1.6, -5.5, HALL-.7, HALL+.6, PLANT)
        block(m, x-1.6, 5.5, x+1.6, 9.5, HALL-.7, HALL+.6, PLANT)
    stage_tower(m)
    foyer(m, 1)
    foyer(m, -1)
    front_wing(m)
    entrance(m)
