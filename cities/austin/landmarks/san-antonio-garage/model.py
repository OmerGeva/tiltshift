"""San Antonio Garage, University of Texas · 2420 San Antonio Street, Austin."""
from art import brick, glass, metal, window

PLACE = dict(name="San Antonio Garage", at=[-97.7426525, 30.2886974], angle=-4.85,
             group="building", view=[2, 0, 8, 18.35, 57, -138], anchor=[0, 0, 26.5],
             replace=[[0, 0, 3, 3]])

RISE = 3.55                 # six storeys below the roof deck
DECK = 6*RISE
RIM = DECK+1.1
TOP = 25.71                 # surveyed high point, given to the stair heads

# Municipal outline, with nearly straight runs merged.
BODY = [(-26.86, -38), (20.98, -38), (26.64, -38), (26.64, -36.73), (28.35, -36.73),
        (28.35, -31.82), (26.61, -31.82), (26.61, 30.21), (28.25, 30.21),
        (28.25, 37.85), (20.94, 37.85), (-26.86, 37.85)]
PLAN = [(-26.86, -38), (-21.34, -38), (-21.34, -43.5), (20.98, -43.5), (20.98, -38),
        *BODY[2:11], (20.94, 43.44), (-21.42, 43.44), (-21.42, 37.85), (-26.86, 37.85)]
NORTH = [(20.94, 37.85), (20.94, 43.44), (-21.42, 43.44), (-21.42, 37.85)]
SOUTH = [(-21.34, -38), (-21.34, -43.5), (20.98, -43.5), (20.98, -38)]

BRICK = brick("c99c85")
BUFF = "d9c6a9"
SOFFIT = "8f8980"
GLOOM = "37342f"
ROOF = "bdb6a6"
RAMP_X, RAMP_N, RAMP_S = 8.9, 30, -29.5


def inset(ring, d):
    """Offset an axis-aligned plan. Vertex order is kept."""
    out = []
    for i, (x, y) in enumerate(ring):
        (px, py), (qx, qy) = ring[i-1], ring[(i+1) % len(ring)]
        nx = ny = 0
        for ax, ay, bx, by in ((px, py, x, y), (x, y, qx, qy)):
            if abs(bx-ax) > abs(by-ay):
                ny = d if bx > ax else -d
            elif abs(by-ay) > 0:
                nx = -d if by > ay else d
        out.append((x+nx, y+ny))
    return out


def shelf(m, outer, inner, z, tint, down=False):
    n = len(outer)
    for i in range(n):
        a, b, c, d = outer[i], outer[(i+1) % n], inner[(i+1) % n], inner[i]
        if down:
            a, b, c, d = b, a, d, c
        m.quad((*a, z), (*b, z), (*c, z), (*d, z), tint)


def band(m, ring, slab, core=None):
    """Buff slab edge, brick guard wall and a pale coping."""
    lip, top = slab-.12, slab+1.1
    m.sides(ring, slab-.62, ring, lip, BUFF)
    m.sides(ring, lip, ring, top-.17, BRICK)
    m.sides(ring, top-.17, ring, top, BUFF)
    guard = inset(ring, .32)
    shelf(m, ring, guard, top, BUFF)
    if core:
        shelf(m, guard, core, top, GLOOM)
        shelf(m, ring, core, slab-.62, SOFFIT, True)
    else:
        m.sides(guard[::-1], slab, guard[::-1], top, BUFF)


def pavilion(m, path):
    """Solid end block. Small square openings look into the parking floors."""
    for k, (a, b) in enumerate(zip(path, path[1:])):
        w = m.wall(a, b)
        c = w.length/2
        w.panel(c, -2, w.length, DECK-.62+2, BRICK, 0)
        n = 16 if w.length > 20 else 2
        step = w.length/(n+.35)
        for j in range(6):
            z = j*RISE
            if j:
                w.panel(c, z-.62, w.length, .5, BUFF, .045)
            for i in range(n):
                s = w.length/2+(i-(n-1)/2)*step
                on = (i*5+j*7+k*3) % 13 == 0
                w.panel(s, z+1.13, 1.24, 1.33, window("6b5b48") if on else GLOOM, .05)
                if m.detail:
                    w.panel(s, z+.98, 1.5, .15, BUFF, .075)


def street_wall(m, w, gaps):
    """Low brick screen along the sidewalk, pierced under its coping."""
    stops, s = [], 0
    for a, b in gaps:
        stops.append((s, a))
        s = b
    stops.append((s, w.length))
    for a, b in stops:
        if b-a < .4:
            continue
        c, wide = (a+b)/2, b-a
        w.box(c, -2, wide, .34, 3.15, BRICK, -.17, BUFF)
        w.box(c, 1.83, wide, .42, .19, BUFF, -.17)
        n = max(1, round(wide/(1.9 if m.detail else 5)))
        for i in range(n+1):
            w.box(a+.3+(wide-.6)*i/n, 1.15, .6, .34, .68, BRICK, -.17, False)
    for a, b in gaps:
        for s in (a, b):
            w.box(s, -2, .75, .75, 4.35, BRICK, -.1, BUFF)


def stair(m, x, y, w, d):
    m.box(x, y, DECK, w, d, TOP-DECK-.55, BRICK, top=False, bottom=False)
    m.box(x, y, TOP-.55, w+.3, d+.3, .55, BUFF, top="c9c8c1")


def roof(m):
    """Parking deck around the top ramp, which falls one storey to the south."""
    hole = [(-RAMP_X, RAMP_S), (RAMP_X, RAMP_S), (RAMP_X, RAMP_N), (-RAMP_X, RAMP_N)]
    m.cap(PLAN, DECK, ROOF, holes=[hole])
    low = DECK-RISE
    x, n, s = RAMP_X, RAMP_N, RAMP_S
    m.quad((-x, s, low), (x, s, low), (x, n, DECK), (-x, n, DECK), "b3ac9d")
    m.tri((x, s, low), (x, s, DECK), (x, n, DECK), SOFFIT)
    m.tri((-x, s, low), (-x, n, DECK), (-x, s, DECK), SOFFIT)
    m.quad((x, s, low), (-x, s, low), (-x, s, DECK), (x, s, DECK), GLOOM)
    for side in (-1, 1):
        m.box(side*(x+.13), (n+s)/2, DECK, .26, n-s, .85, BUFF, bottom=False)
    m.box(0, s-.13, DECK, 2*x+.52, .26, .85, BUFF, bottom=False)
    # Two rows of lamps stand on the ramp walls.
    for side in (-1, 1):
        for i in range(10):
            y = 27.5-6.1*i
            m.column(side*(x+.13), y, DECK+.85, .1, 3.0, metal("a9aca9"), 6 if m.detail else 3)
            m.box(side*(x+.13), y, DECK+3.85, 1.5, .5, .2, metal("d5d7d3"))
            m.light(side*(x+.13), y, DECK+3.7, 6.5, "ffd7a0", True)
    if not m.detail:
        return
    paint = "e6e1d3"
    def stripe(cx, cy, w, d):
        u, v = w/2, d/2
        z = DECK+.05
        m.quad((cx-u, cy-v, z), (cx+u, cy-v, z), (cx+u, cy+v, z), (cx-u, cy+v, z), paint)
    for i in range(22):
        y = -29+2.75*i
        stripe(-23.9, y, 4.9, .13)
        stripe(-11.8, y, 4.9, .13)
        if abs(y) > 6.5:
            stripe(23.6, y, 4.9, .13)
        stripe(11.8, y, 4.9, .13)
        t = (y-s)/(n-s)
        if 0 < t < 1:
            for cx in (-6.3, 6.3):
                a, b = (y-.065-s)/(n-s), (y+.065-s)/(n-s)
                za, zb = low+a*RISE+.05, low+b*RISE+.05
                m.quad((cx-2.4, y-.065, za), (cx+2.4, y-.065, za),
                       (cx+2.4, y+.065, zb), (cx-2.4, y+.065, zb), paint)
    for i in range(12):
        stripe(-8.8+2.75*i*.98, 40.4, .13, 4.9)
        stripe(-18.6+2.75*i, -40.6, .13, 4.9)


def build(m):
    core = inset(BODY, 2.4)
    m.sides(core, -2, core, DECK-.62, GLOOM)
    with m.drape():
        m.cap(BODY, .1, "77746e")
        for w, s in ((m.wall((28.2, -31.82), (28.2, 30.21)), 58), (m.wall((-28.6, 37.85), (-28.6, -38)), 64.05)):
            m.cap([w.xy(s-2.8, 1.8), w.xy(s+2.8, 1.8), w.xy(s+2.8, -1.6), w.xy(s-2.8, -1.6)], .12, "a5a198")
    for j in range(1, 6):
        band(m, BODY, j*RISE, core)
    shelf(m, BODY, core, DECK-.62, SOFFIT, True)
    band(m, PLAN, DECK)
    pavilion(m, NORTH)
    pavilion(m, SOUTH)

    # Round concrete columns pass behind the brick bands.
    pillars = [(x, y) for x in (-25.95, 25.7) for y in (-29.9+7.48*i for i in range(9))]
    pillars += [(27.25, 36.9), (-25.95, 36.9), (-25.95, -37), (25.7, -37), (27.25, 31.1)]
    for x, y in pillars:
        m.column(x, y, -2, .4, DECK+1.4, "b9b4a8", 10 if m.detail else 5, cap=False)

    east = m.wall((26.61, -31.82), (26.61, 30.21))
    west = m.wall((-26.86, 37.85), (-26.86, -38))
    # Short hanging fixtures, with the same dark bays at both distances.
    for k, x in enumerate((25.4, -25.65)):
        for j in range(6):
            for i in range(8):
                if (3*i+2*j+k) % 5 < 2:
                    m.box(x, -26.16+7.48*i, j*RISE+1.95, .2, 1.5, .14, window("d8c59d"))

    street_wall(m, east, [(55.1, 60.9)])
    street_wall(m, m.wall((28.25, 30.21), (28.25, 37.85)), [])
    street_wall(m, m.wall((28.25, 37.85), (20.94, 37.85)), [])
    for a, b in ((BODY[3], BODY[4]), (BODY[4], BODY[5]), (BODY[1], BODY[2]),
                 (BODY[0], (-21.34, -38)), ((-21.42, 37.85), BODY[11])):
        street_wall(m, m.wall(a, b), [])
    street_wall(m, west, [(61.15, 66.95)])
    # Blank blue name boards above the two vehicle entries.
    navy, red = metal("2d5286"), metal("b8453f")
    for w, s in ((east, 58), (west, 64.05)):
        for z, wide, out in ((RISE-.75, 5.4, .2), (2*RISE-.5, 8.4, .3)):
            w.box(s, z+.45, wide, .3, 1.15, navy, out)
            w.box(s, z, wide, .3, .45, red if z > 5 else navy, out)
        m.light(*w.xy(s, 1), 2.7, 7, "ffd9a6")

    # Elevator bay on San Antonio Street, brick beside a full-height glass strip.
    m.box(24.05, 0, -2, 5.6, 11, TOP-.55+2, BRICK, top=False, bottom=False)
    m.box(24.05, 0, TOP-.55, 5.9, 11.3, .55, BUFF, top="c9c8c1")
    lift = m.wall((26.85, -5.5), (26.85, 5.5))
    lift.panel(3.4, 3.2, 5.3, TOP-4.6, glass("35507c"), .06)
    for j in range(1, 7):
        lift.panel(3.4, j*RISE-.1, 5.3, .2, metal("7d8fa8"), .1)
        if j in (2, 5):
            lift.panel(2.52+1.77*(j == 5), j*RISE+.35, 1.5, 2.6, window("7f8ca0"), .1)
    if m.detail:
        for s in (.75, 2.52, 4.28, 6.05):
            lift.panel(s, 3.2, .13, TOP-4.6, metal("7d8fa8"), .13)
        for j in range(1, 7):
            lift.panel(8.6, j*RISE-.62, 4.6, .3, BUFF, .05)
    lift.panel(3.4, 0, 3.2, 2.6, GLOOM, .06)

    roof(m)
    stair(m, -15.2, 39.9, 5.7, 6)
    stair(m, 17.6, -40.3, 5.7, 5.4)
