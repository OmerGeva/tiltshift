"""Century Tower · University of Florida, Gainesville.

Plan extents and stage heights come from USGS 3DEP lidar returns. Tracery,
openings, portals and bells are original simplified drawings.
"""
from math import cos, pi, sin, sqrt
from art import ashlar, brass, brick, lit_stone, metal

PLACE = dict(name="Century Tower", at=[-82.34331469, 29.64880769], angle=0,
             group="attraction", view=[0, 0, 24.5, 19.35, 57, 38], detail=34,
             anchor=[0, 0, 48.5], replace=[])

LEDGE, SILL, SHELF, DECK, PARAPET, TURRET = 34.6, 37.6, 42.9, 45.3, 46.2, 47.6
BAY = 2.45                       # half width of the recessed centre bay
BRICK = brick("a65742")
STONE = ashlar("d8d0bf")
PALE = lit_stone("e2dac8")       # belfry stone, floodlit after dark
DARK = "2c2a2b"


def turn(p, k):
    x, y = p
    for _ in range(k):
        x, y = -y, x
    return x, y


def plan(outer, panel, notch=.25, shoulder=.5):
    """Square with recessed centre bays and a small re-entrant corner."""
    a, b, c = outer, outer-shoulder, outer-notch
    side = [(-b, -a), (-BAY, -a), (-BAY, -panel), (BAY, -panel), (BAY, -a),
            (b, -a), (b, -c), (c, -c), (c, -b)]
    return [turn(p, k) for k in range(4) for p in side]


def block(m, k, x0, x1, y0, y1, z0, z1, tint, top=None, bottom=False):
    """Axis-aligned box on face k, where y grows outward from the tower axis."""
    x, y = turn(((x0+x1)/2, -(y0+y1)/2), k)
    w, d = (x1-x0, y1-y0) if k % 2 == 0 else (y1-y0, x1-x0)
    m.box(x, y, z0, w, d, z1-z0, tint, top=top, bottom=bottom)


def spire(m, x, y, z, w, h, tint):
    ring = [(x-w/2, y-w/2), (x+w/2, y-w/2), (x+w/2, y+w/2), (x-w/2, y+w/2)]
    for a, b in zip(ring, ring[1:]+ring[:1]):
        m.tri((*a, z), (*b, z), (x, y, z+h), tint)


def arched(m, k, centre, half, spring, rise, top, front, back, tint, reveal, n):
    """Wall above one belfry opening, with a real reveal and open air below."""
    def at(u, y, z):
        return (*turn((centre+u*half, -y), k), z)
    us = [-cos(pi*i/n) for i in range(n+1)]
    zs = [spring+rise*sqrt(max(0, 1-u*u)) for u in us]
    for u, v, a, b in zip(us, us[1:], zs, zs[1:]):
        m.quad(at(u, front, a), at(v, front, b), at(v, front, top), at(u, front, top), tint)
        m.quad(at(v, back, b), at(u, back, a), at(u, back, top), at(v, back, top), tint)
        m.quad(at(u, back, a), at(v, back, b), at(v, front, b), at(u, front, a), reveal)


def portal(m, k):
    f = 4.3
    block(m, k, -BAY, BAY, f-.1, f+.1, -.5, 4.1, STONE)
    block(m, k, -1.75, 1.75, f-.1, f+.14, 4.1, 4.75, STONE)
    w = m.wall(turn((-BAY, -f), k), turn((BAY, -f), k))
    s = BAY
    w.panel(s, .3, 1.9, 2.5, DARK, .16)
    if not m.detail:
        return
    for q in (-.48, .48):
        for z, h in ((.5, .6), (1.25, .6), (2.0, .55)):
            w.panel(s+q, z, .64, h, "49413f", .18)
    for q in (-1.1, 1.1):
        w.box(s+q, .3, .2, .16, 2.75, STONE, .16)
    # Shallow segmental hood, blank frieze and two broad entrance steps.
    points = [w.pt(s+1.5*u, 3.05+.45*(1-u*u), .2) for u in (-1, -.6, -.2, .2, .6, 1)]
    m.rail(points, .09, STONE, 4)
    w.box(s, 4.64, 3.7, .32, .13, STONE, .12)
    for q in (-1.0, 1.0):
        w.box(s+q*2.1, 4.02, .75, .26, .12, STONE, .1)
    block(m, k, -1.75, 1.75, f, f+.95, -.5, .3, "b9b2a5")
    block(m, k, -2.1, 2.1, f+.95, f+1.35, -.5, .15, "b1aa9d")


def corner(m, k):
    """Brick pier, stone cap and clustered turret at one corner."""
    def poly(a, notch, inner):
        b, c = a-.5, a-notch
        return [turn(p, k) for p in
                [(inner, -a), (b, -a), (b, -c), (c, -c), (c, -b), (a, -b), (a, -inner), (inner, -inner)]]
    pier = poly(4.28, .25, BAY)
    m.prism(pier, LEDGE, 41.3, BRICK, cap=False)
    m.prism(pier, 41.3, SHELF, STONE)
    m.prism(poly(4.08, .3, 2.35), SHELF, 46.6, STONE)
    x, y = turn((3.32, -3.32), k)
    m.box(x, y, 46.6, 1.02, 1.02, .9, STONE, bottom=False)
    if not m.detail:
        return
    # Clustered shafts give the crown its broken, vertical outline.
    for p, z in (((2.62, -4.02), 46.7), ((3.3, -4.02), 46.95), ((4.02, -3.3), 46.95), ((4.02, -2.62), 46.7),
                 ((3.72, -3.72), 47.0), ((2.45, -2.95), 46.7), ((2.95, -2.45), 46.7)):
        x, y = turn(p, k)
        low = SHELF if max(map(abs, p)) > 3.5 else DECK
        m.box(x, y, low, .3, .3, z-low, STONE, top=False, bottom=False)
        spire(m, x, y, z, .36, .28, STONE)
    for p in ((2.9, -2.9), (3.74, -2.9), (3.74, -3.74), (2.9, -3.74)):
        x, y = turn(p, k)
        m.box(x, y, 46.6, .22, .22, .85, STONE, top=False, bottom=False)
        spire(m, x, y, 47.45, .26, .22, STONE)
    # Gabled offsets on the shelf and long pendants laid over the brick.
    for p in ((2.75, -4.2), (3.53, -4.2), (4.2, -3.53), (4.2, -2.75)):
        x, y = turn(p, k)
        m.box(x, y, 41.0, .36, .36, 2.1, STONE, top=False)
        spire(m, x, y, 43.1, .44, .8, STONE)
    for p in ((3.14, -4.3), (4.3, -3.14)):
        x, y = turn(p, k)
        m.box(x, y, 39.9, .17, .17, 3.0, STONE)
        m.box(x, y, 39.7, .3, .3, .28, STONE)
    x, y = turn((4.12, -4.12), k)
    m.box(x, y, LEDGE, .5, .5, .95, STONE, top=False, bottom=False)
    spire(m, x, y, LEDGE+.95, .56, .85, STONE)


def belfry(m, k):
    f, r = 4.08, 3.4
    # Louvred stage under the measured sill.
    block(m, k, -BAY, BAY, r, f, LEDGE, SILL, STONE)
    w = m.wall(turn((-BAY, -f), k), turn((BAY, -f), k))
    for i in range(4):
        s = BAY+(i-1.5)*1.12
        if m.detail:
            w.arch(s, 35.15, .82, 1.95, DARK, .03, 6)
            for j in range(4):
                w.box(s, 35.32+j*.36, .82, .1, .13, STONE, .05)
        else:
            w.panel(s, 35.15, .82, 1.8, DARK, .04)
    # Jambs, centre mullion and two flattened arches open to the bell chamber.
    for a, b in ((-BAY, -2.08), (-.24, .24), (2.08, BAY)):
        block(m, k, a, b, r, f, SILL, 42.4, PALE, top=False)
        block(m, k, a, b, r, f, 42.4, PARAPET, STONE, top=False)
    for c in (-1.16, 1.16):
        arched(m, k, c, .92, 41.55, .85, PARAPET, f, r, STONE, PALE, 8 if m.detail else 4)
    block(m, k, -BAY, BAY, r, f, PARAPET, PARAPET+.12, STONE)
    if not m.detail:
        block(m, k, -.15, .15, f, f+.18, 42.4, 47.0, STONE)
        return
    block(m, k, -BAY, BAY, f, f+.14, SILL-.2, SILL, STONE, bottom=True)
    block(m, k, -.13, .13, f, f+.2, SILL, 46.75, STONE)
    x, y = turn((0, -f-.06), k)
    spire(m, x, y, 46.75, .4, .4, STONE)
    for c in (-1.16, 1.16):
        w.panel(BAY+c, 43.0, 1.86, 2.7, "aaa292", .012)
        for j in range(5):
            w.box(BAY+c+(j-2)*.42, 42.9, .13, .12, 2.95, STONE, .05)
        hood = [w.pt(BAY+c-cos(pi*i/8)*.98, 41.6+.95*sin(pi*i/8), .05) for i in range(9)]
        m.rail(hood, .065, STONE, 4)


def carillon(m):
    """A sparse suggestion of the bell frame, visible through the openings."""
    steel = metal("6d3f35")
    bronze = brass("77705a")
    for x in (-2.1, 0, 2.1):
        for y in (-2.1, 2.1):
            m.box(x, y, SILL, .16, .16, DECK-.3-SILL, steel, top=False, bottom=False)
    for z in (39.9, 42.0):
        for q in (-2.1, 2.1):
            m.box(0, q, z, 4.4, .16, .18, steel)
            m.box(q, 0, z, .16, 4.4, .18, steel)
        for a, b in ((-1.1, -2.1), (1.1, -2.1), (-1.1, 2.1), (1.1, 2.1),
                     (-2.1, -1.1), (-2.1, 1.1), (2.1, -1.1), (2.1, 1.1)):
            r = .52 if z < 41 else .36
            m.lathe(a, b, [(r, z-1.75*r), (r*.72, z-1.3*r), (r*.55, z-.45*r), (.05, z-.02)], bronze, 10)


def build(m):
    # Brick shaft, including the slightly wider stone-capped base.
    m.prism(plan(4.6, 4.3), -.6, 4.0, BRICK, cap=False)
    m.prism(plan(4.63, 4.33), 4.0, 4.2, STONE)
    m.prism(plan(4.5, 4.3), 4.2, 33.85, BRICK, cap=False)
    m.prism(plan(4.6, 4.4), 33.85, 34.25, STONE, bottom=True)
    m.prism(plan(4.74, 4.54), 34.25, LEDGE, STONE, bottom=True)
    for k in range(4):
        corner(m, k)
        belfry(m, k)
    for k in (0, 3):             # south and west, seen in reference photos
        portal(m, k)
    m.box(0, 0, SILL-.2, 6.9, 6.9, .1, "77716a", bottom=False)
    m.box(0, 0, DECK-.3, 6.9, 6.9, .3, "b8b2a6")
    if m.detail:
        carillon(m)
    m.light(0, 0, 40.2, 7, "ffe2b4")
