"""Cromwell Tower, Barbican Estate, London. Original geometry.

Local metres, +X east, +Y north. The generalised OS outline gives the site and
the three directions. Pier spacing, balconies and roof steps are estimates.
"""
from art import Wall, along, glass, metal, warm

HULL = [(6.8, -15.5), (15.05, 8.25), (-15.4, 18.3), (-3.45, -19.9)]
PLACE = dict(name="Cromwell Tower", at=[-0.0928024, 51.5205654], angle=0,
             group="attraction", view=[0, 0, 60, 17.72, 60, -136], detail=70,
             replace=[HULL],
             lot=dict(ground=[(7.24, -15.91), (15.75, 8.6), (-16.24, 19.16), (-3.79, -20.65)],
                      surface="plaza"))

PIER = "b9aa95"
BALCONY = "c9bca7"
SLAB = "a99b87"
FLOOR = "7f7568"
WALL = "a89a86"
ROOF = "8d8579"
COPING = "c4b7a2"
GLASS = glass("3f4a50")
FRAME = metal("8f8a80")
RAIL = metal("d0d2cd")
LAMP = warm("8b8375")

BASE, FLOORS, LOWER, UPPER = 8.4, 39, 117.5, 123.0
PITCH = (LOWER-BASE)/FLOORS
RECESS = -1.7

# East and north sides, then the long south-west side. Pier lines in metres
# along each side of HULL.
SIDES = [(0, 4.0, 18.7, 4), (1, 6.6, 24.6, 4), (2, 7.6, 35.0, 6)]


def frames(m):
    walls = m.walls(HULL)
    return walls, [(walls[i], a, b, n) for i, a, b, n in SIDES]


def prows(walls):
    """Balcony plan at each corner, from one end pier round to the next."""
    e, n, w, _ = walls
    return [[e.xy(18.7), e.xy(24.5), n.xy(.7), n.xy(6.6)],
            [n.xy(24.6), n.xy(31.3), w.xy(.8), w.xy(7.6)],
            [w.xy(35.0), HULL[3], HULL[0], e.xy(4.0)]]


def shrink(ring, k):
    mid = along(ring[0], ring[-1], .5)
    return [along(mid, p, k) for p in ring]


def core(walls):
    e, n, w, _ = walls
    ne, nw, s = [shrink(p, .57) for p in prows(walls)]
    return [e.xy(4.0, RECESS), e.xy(18.7, RECESS), *ne[1:3], n.xy(6.6, RECESS),
            n.xy(24.6, RECESS), *nw[1:3], w.xy(7.6, RECESS), w.xy(35.0, RECESS), *s[1:3]]


def occupied(side, floor, bay):
    return (side*17+floor*13+bay*29+floor*bay*7+(floor*floor)%11) % 19 < 3


def swept(m, ring, z):
    """Upturned concrete balcony. The front leans out as it rises."""
    steps = [(.80, 0), (.93, .42), (1, 1.18)] if m.detail else [(.82, 0), (1, 1.18)]
    for (k0, z0), (k1, z1) in zip(steps, steps[1:]):
        lo, hi = shrink(ring, k0), shrink(ring, k1)
        for i in range(3):
            m.quad((*lo[i], z+z0), (*lo[i+1], z+z0), (*hi[i+1], z+z1), (*hi[i], z+z1), BALCONY)
    if m.detail:
        # A concrete rim round the shaded balcony floor.
        inner = shrink(ring, .95)
        for i in range(3):
            m.quad((*ring[i], z+1.18), (*ring[i+1], z+1.18),
                   (*inner[i+1], z+1.18), (*inner[i], z+1.18), COPING)
        m.cap(inner, z+1.1, FLOOR)
    else:
        m.cap(ring, z+1.18, FLOOR)


def straight(m, wall, a, b, n, side, z, floor):
    mid, width, bay = (a+b)/2, b-a, (b-a)/n
    top = z+.5
    wall.panel(mid, z, width, .5, SLAB, -.3)
    m.quad(wall.pt(a, top, -.3), wall.pt(b, top, -.3),
           wall.pt(b, top, RECESS), wall.pt(a, top, RECESS), FLOOR)
    if m.detail:
        wall.panel(mid, top+.12, width, .72, glass("77868a"), -.42)
        wall.panel(mid, top+.84, width, .09, RAIL, -.4)
    for i in range(n):
        s = a+(i+.5)*bay
        if side == 0 and i == 0:
            continue
        if occupied(side, floor, i):
            wall.panel(s+(.5 if (i+floor) % 2 else -.5), top+.1, bay*.4, 1.85, LAMP, RECESS+.07)
        if m.detail:
            wall.panel(s, top, .16, PITCH-.5, FRAME, RECESS+.1)


def body(m, walls, sides):
    ring = core(walls)
    m.prism(ring, 0, LOWER-.4, GLASS, cap=ROOF)
    corners = prows(walls)
    for f in range(FLOORS):
        z = BASE+f*PITCH
        for wall, a, b, n in sides:
            straight(m, wall, a, b, n, [w for w, *_ in sides].index(wall), z, f)
        for c, plan in enumerate(corners):
            swept(m, plan, z)
            inside = shrink(plan, .57)
            for j in range(3):
                if occupied(c+3, f, j):
                    face = Wall(m, inside[j], inside[j+1])
                    face.panel(face.length/2, z+1.25, min(2.6, face.length*.5), 1.35, LAMP, .07)


def stair(m, wall):
    """Closed concrete bay beside the entrance, with a small light at each landing."""
    a, b = 4.0, 4.0+14.7/4
    s = (a+b)/2
    wall.box(s, 0, b-a, 1.7, LOWER+.9, WALL, -1.0)
    for f in range(FLOORS):
        wall.panel(s, BASE+f*PITCH+1.0, .8, 1.25, LAMP if f % 7 != 4 else GLASS, -.09)


def piers(m, sides):
    for side, (wall, a, b, n) in enumerate(sides):
        for i in range(n+1):
            s = a+(b-a)*i/n
            # The piers run on above the parapet as separate teeth.
            under = (side == 1 and i >= 1) or (side == 2 and i <= 2)
            top = 120.9 if under else 119.6+(.5 if i in (0, n) else 0)
            wall.box(s, 0, 1.2, 2.1, top-1.1, PIER, -.8, top=False)
            lo = [wall.xy(s-.6, .25), wall.xy(s+.6, .25), wall.xy(s+.6, -1.85), wall.xy(s-.6, -1.85)]
            hi = [wall.xy(s-.6, .25), wall.xy(s+.6, .25), wall.xy(s+.6, -1.1), wall.xy(s-.6, -1.1)]
            m.prism(lo, top-1.1, top, PIER, COPING, hi)
            if m.detail:
                wall.box(s, 0, 1.55, .5, 7.3, WALL, .05)


def base(m, walls, sides):
    for side, (wall, a, b, n) in enumerate(sides):
        bay = (b-a)/n
        wall.box((a+b)/2, 7.35, b-a, 1.5, 1.05, SLAB, -.95)
        wall.box((a+b)/2, 3.75, b-a, .5, .8, WALL, -1.4)
        for i in range(n):
            s = a+(i+.5)*bay
            if side == 0 and i == 0:
                continue
            foyer = side == 0
            if foyer:
                wall.panel(s, .35, bay-1.7, 3.0, LAMP, RECESS+.1)
            elif (i+side) % 3 == 0:
                wall.box(s, 0, bay-1.2, .4, 3.75, WALL, RECESS+.2)
            if m.detail:
                for t in (-.8, .8):
                    wall.panel(s+t, .3, .1, 7, FRAME, RECESS+.16)
        if side == 0:
            m.light(*wall.xy((a+b)/2+1.5, .8), 3, 7, "ffcf92")
    for plan in prows(walls):
        ring = shrink(plan, .72)
        m.prism(ring, 0, 4.1, WALL, SLAB)
        m.prism(shrink(plan, .84), 7.3, BASE, SLAB, FLOOR)


def roof(m, walls, sides):
    e, n, w, _ = walls
    # Lower terrace, parapet and access hatch.
    rim = [e.xy(4, -.5), e.xy(18.7, -.5), *shrink(prows(walls)[0], .9)[1:3], n.xy(6.6, -.5),
           n.xy(24.6, -.5), *shrink(prows(walls)[1], .9)[1:3], w.xy(7.6, -.5), w.xy(35, -.5),
           *shrink(prows(walls)[2], .9)[1:3]]
    inner = [along(p, (0, 0), .045) for p in rim]
    m.prism(rim, LOWER-.3, LOWER+.85, COPING, cap=False)
    m.cap(inner, LOWER+.02, ROOF)
    for i in range(len(rim)):
        j = (i+1) % len(rim)
        m.quad((*rim[i], LOWER+.85), (*rim[j], LOWER+.85), (*inner[j], LOWER+.85), (*inner[i], LOWER+.85), COPING)
        m.quad((*inner[j], LOWER), (*inner[i], LOWER), (*inner[i], LOWER+.85), (*inner[j], LOWER+.85), WALL)
    m.box(-.6, -15.6, LOWER, 2.3, 2.1, 1.5, WALL, .35, COPING)
    # Penthouse and tank block with its lobed outline.
    top = [(-9.6, 1.9), (-5.2, 3.3), (-3.7, -1.7), (1.4, -.1), (.1, 4.4), (4.0, 5.6),
           (2.1, 11.7), (-4.9, 14.0), (-5.6, 11.9), (-8.9, 13.0), (-8.2, 15.1), (-13.7, 16.9),
           (-14.0, 15.6)]
    m.prism(top, LOWER, UPPER, WALL, cap=False)
    inside = [along(p, (-5.0, 7.0), .06) for p in top]
    m.cap(inside, UPPER-.45, ROOF)
    for i in range(len(top)):
        j = (i+1) % len(top)
        m.quad((*top[i], UPPER), (*top[j], UPPER), (*inside[j], UPPER), (*inside[i], UPPER), COPING)
        m.quad((*inside[j], UPPER-.45), (*inside[i], UPPER-.45), (*inside[i], UPPER), (*inside[j], UPPER), WALL)
        m.wire((*top[i], UPPER+1.0), (*top[j], UPPER+1.0), .05, RAIL)
        if m.detail:
            m.wire((*top[i], UPPER+.5), (*top[j], UPPER+.5), .035, RAIL)
            m.wire((*top[i], UPPER), (*top[i], UPPER+1.0), .05, RAIL)
        face = Wall(m, top[i], top[j])
        if face.length > 4:
            lamp = i in (4, 6)
            face.panel(face.length/2, LOWER+1.2, 2.3, 1.7, LAMP if lamp else GLASS, .06)
            if m.detail:
                face.panel(face.length/2, UPPER-1.0, face.length, .22, SLAB, .05)
    # Plant upstand and the slim aerials fixed to the block.
    m.box(-6.2, 7.8, UPPER-.45, 3.2, 2.4, .75, WALL, -.32, ROOF)
    for x, y, h in ((3.6, 7.2, 1.6), (1.55, 1.2, 1.5), (-3.6, -1.3, 1.5)):
        m.wire((x, y, UPPER-2), (x, y, UPPER+h), .07, RAIL)
    if m.detail:
        for t in (-.28, .28):
            m.wire((3.95+t*.3, 6.6+t, LOWER), (3.95+t*.3, 6.6+t, UPPER+.9), .04, RAIL)


def build(m):
    walls, sides = frames(m)
    m.prism(PLACE["lot"]["ground"], 0, .06, "a79a8a")
    body(m, walls, sides)
    stair(m, walls[0])
    piers(m, sides)
    base(m, walls, sides)
    roof(m, walls, sides)
