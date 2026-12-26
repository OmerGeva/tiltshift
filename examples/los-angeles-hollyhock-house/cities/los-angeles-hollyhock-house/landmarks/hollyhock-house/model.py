"""Hollyhock House, Frank Lloyd Wright, 1919-1921, on Olive Hill.

Local metres follow the 2023 federal lidar, with zero at 149.75 m, close to
the lawn grade. The living room and its square pool face west, the entrance
loggia runs north to the motor court and the garden terraces lie south.
"""
from math import cos, pi, radians, sin, tan

from art import glass, leaf, rectangle, warm, water

PLACE = dict(
    name="Hollyhock House",
    at=[-118.2944, 34.0999],
    angle=0,
    group="attraction",
    view=[-1, 4, 2.5, 19.45, 61, 62],
    anchor=[3, 4, 9],
    detail=70,
    replace=[[-17.2, 1.4, -8.2, 10.3], [-8.2, -7.3, 24.4, 19.6],
             [17.6, -16.7, 21.5, -7.3], [-3.6, 19.6, .6, 40.4]],
    lot=dict(ground=[[-26, -25.5], [33, -25.5], [33, 21], [1.1, 21], [1.1, 40.9], [-6, 40.9],
                     [-6, 25], [-26, 25]], surface="lawn"),
)

WALL = "d2b795"                  # smooth warm lower stucco
UPPER = "d3c5af"                 # paler canted stucco
STONE = "c9ad85"                 # cast concrete courses
RELIEF = "bd9d73"
FINIAL = "d8bd95"
BASE = "bda582"
ROOF = "ddd6c8"
SHADE = "6d5b49"
OAK = "b9803c"
PAVE = "cdbb9f"
PANE = glass("38444a")
ROOM = warm("6d6250")
LAWN = "9cbf74"
SHRUB = leaf("5f7d47")
POOL = water("4d8f94")

FLOOR = 1.2
CANT = tan(radians(10))
PITCH = .62                      # spacing of the hollyhock units


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def block(m, x0, y0, x1, y1, z, top, paint, cap=None):
    m.prism(rect(x0, y0, x1, y1), z, top, paint, cap=cap or paint)


def frieze(m, w, a, b, z, high):
    """A plain course, then a row of abstract upright units. Original forms."""
    m_box = w.box
    m_box((a+b)/2, z, b-a, .16, .3, STONE, .06)
    n = max(1, round((b-a)/PITCH))
    if not m.detail:
        w.panel((a+b)/2, z+.3, b-a, high*.52, RELIEF, .07)
    for i in range(n):
        s = a+(i+.5)*(b-a)/n
        if not m.detail:
            w.panel(s, z+.32, PITCH*.42, high, FINIAL, .11)
            continue
        # A broad shoulder below a slim tapered stem.
        lo = [w.xy(s-.22, 0), w.xy(s-.22, .13), w.xy(s+.22, .13), w.xy(s+.22, 0)]
        m.prism(lo, z+.3, z+.3+high*.5, RELIEF)
        lo = [w.xy(s-.12, -.05), w.xy(s-.12, .2), w.xy(s+.12, .2), w.xy(s+.12, -.05)]
        hi = [w.xy(s-.07, -.05), w.xy(s-.07, .09), w.xy(s+.07, .09), w.xy(s+.07, -.05)]
        m.prism(lo, z+.33, z+.3+high, FINIAL, roof=hi)


def mass(m, box, belt, top, roof, runs, base=0, high=.62, plinth=1.25, under=False):
    """Vertical wall, ornamental course, and a parapet leaning in ten degrees.

    `runs` lists the exposed stretches of frieze as side, from, to in metres
    along the south, east, north or west wall.
    """
    ring = rect(*box)
    m.sides(ring, base, ring, belt, WALL)
    if under:
        m.cap(ring[::-1], base, SHADE)
    if plinth > base:
        x0, y0, x1, y1 = box
        block(m, x0-.2, y0-.2, x1+.2, y1+.2, base, plinth-.3, BASE)
        if m.detail:
            block(m, x0-.1, y0-.1, x1+.1, y1+.1, plinth-.3, plinth, STONE)
    k = (top-belt)*CANT
    x0, y0, x1, y1 = box
    crest = rect(x0+k, y0+k, x1-k, y1-k)
    inner = rect(x0+k+.24, y0+k+.24, x1-k-.24, y1-k-.24)
    m.sides(ring, belt, crest, top, UPPER)
    m.cap(crest, top, UPPER, holes=[inner[::-1]])
    m.sides(inner[::-1], roof, inner[::-1], top, UPPER)
    m.cap(inner, roof, ROOF)
    walls = m.walls(ring)
    for side, a, b in runs:
        w = walls["SENW".index(side)]
        frieze(m, w, w.length*a, w.length*b, belt, high)


def sash(m, w, s, z, width, h, on=False, out=.07, leads=True):
    """Oak-framed casement with a narrow band of leaded squares."""
    if m.detail:
        w.panel(s, z-.05, width+.14, h+.1, OAK, out)
    w.panel(s, z, width, h, ROOM if on else PANE, out+.03)
    if m.detail and leads:
        w.panel(s, z, .05, h, OAK, out+.05)
        for j in range(4):
            w.panel(s-width*.31, z+h*(.42+.13*j), .11, .11, "8d9b77" if j % 2 else "96819b", out+.05)


def finial(m, x, y, z, h):
    """Freestanding stepped pinnacle."""
    if not m.detail:
        return m.prism(rectangle(x, y, .44, .44), z, z+h, FINIAL, roof=rectangle(x, y, .2, .2))
    m.box(x, y, z, .5, .5, h*.3, STONE, bottom=False)
    v = rectangle(x, y, .38, .38)
    m.prism(v, z+h*.3, z+h, FINIAL, roof=rectangle(x, y, .2, .2))
    for j in range(3):
        m.box(x, y, z+h*(.4+.16*j), .44-.05*j, .44-.05*j, h*.05, RELIEF)


def planter(m, x, y, z):
    m.box(x, y, z, 1.05, 1.05, .22, STONE, bottom=False)
    m.prism(rectangle(x, y, .85, .85), z+.22, z+.85, STONE, roof=rectangle(x, y, 1.3, 1.3))
    m.dome(x, y, z+.83, .6, .45, SHRUB, 8 if m.detail else 5, 2)


def low(m, x0, y0, x1, y1, top, base=0):
    """Terrace wall with a spreading foot and projecting cap."""
    if not m.detail:
        return block(m, x0, y0, x1, y1, base, top, WALL, STONE)
    block(m, x0, y0, x1, y1, base, top-.2, WALL)
    block(m, x0-.1, y0-.1, x1+.1, y1+.1, top-.2, top, STONE)
    if m.detail and top-base > .9:
        block(m, x0-.14, y0-.14, x1+.14, y1+.14, base, base+.4, BASE)


def living(m):
    box = (-16.9, 1.6, -1.1, 10.1)
    mass(m, box, 2.75, 6.2, 5.75, [("W", 0, 1), ("S", 0, .55), ("N", .45, 1), ("E", 0, 1)],
         high=.95)
    # Hearth and stair bulkheads rising from the roof.
    block(m, -10.9, 2.15, -6.6, 5.5, 5.75, 6.5, UPPER, ROOF)
    block(m, -10.5, 2.0, -5.6, 2.75, 5.7, 7.0, UPPER, STONE)
    m.quad((-10, 3.3, 6.53), (-8, 3.3, 6.53), (-8, 4.9, 6.53), (-10, 4.9, 6.53), PANE)
    w = m.wall((-16.9, 10.1), (-16.9, 1.6))
    c = w.length/2
    # Five-part west front: broad garden doors between ornamented piers.
    w.panel(c, 1.22, 6.1, 1.5, SHADE, .04)
    for t in (-.62, .62):
        sash(m, w, c+t, 1.27, 1.14, 1.42, True)
    for t in (-1, 1):
        sash(m, w, c+t*1.62, 1.27, .42, 1.42, t > 0)
        sash(m, w, c+t*2.66, 1.27, .58, 1.42)
        w.box(c+t*2.14, 1, .5, .44, 1.75, STONE, .27)
        w.box(c+t*1.33, 1.2, .14, .16, 1.55, STONE, .1)
        if m.detail:
            for j in range(5):
                w.box(c+t*2.14, 1.75+.17*j, .3, .06, .1, RELIEF, .51)
    # Shallow balcony above the pool.
    w.box(c, 0, 5.7, 1.25, .78, BASE, .62)
    w.box(c, .78, 5.4, 1.1, .4, STONE, .55, top=PAVE)
    # Side doors on the south terrace.
    w = m.wall((-16.9, 1.6), (-1.1, 1.6))
    sash(m, w, 5.2, 1.05, 1.0, 1.65)


def west(m):
    mass(m, (-8.1, -7.2, -2.1, 19.1), 2.6, 4.75, 4.4,
         [("W", 0, .342), ("W", .666, 1), ("S", 0, 1), ("N", 0, .72)], high=.6)
    w = m.wall((-8.1, 19.1), (-8.1, -7.2))
    for i, s in enumerate((3.1, 6.6, 20.0, 23.4)):
        for t in (-.46, .46):
            sash(m, w, s+t, 1.02, .84, 1.5, i == 1)
        w.box(s-1.1, 1, .22, .2, 1.55, STONE, .1)
        w.box(s+1.1, 1, .22, .2, 1.55, STONE, .1)
    # Roof stairs on both sides of the living room, each with twin pinnacles.
    for y0, y1, t in ((10.1, 12.1, 1), (-.3, 1.6, -1)):
        block(m, -5.0, y0, -2.35, y1, 4.4, 5.15, UPPER, STONE)
        for i in range(3):
            y = y0 if t < 0 else y1
            block(m, -4.4, min(y, y+t*.35*(3-i)), -2.95, max(y, y+t*.35*(3-i)),
                  4.4, 4.62+.2*i, STONE)
        for x in (-4.7, -2.65):
            finial(m, x, y1-.35 if t > 0 else y0+.35, 5.15, 1.75)


def low_roofs(m):
    # Glazed porch and entrance hall behind the music room.
    block(m, -2.2, -6, 2.7, 13.2, 0, 3.0, WALL, ROOF)
    block(m, -2.2, -6, 2.95, 13.2, 3.0, 3.35, STONE, ROOF)
    block(m, -2.2, 13.1, -.9, 19.1, 0, 3.3, WALL, ROOF)
    w = m.wall((2.7, 1.6), (2.7, 9.2))
    for i in range(6):
        sash(m, w, .68+i*1.24, FLOOR+.03, 1.08, 1.72, i in (2, 3), leads=False)
    # Conservatory.
    block(m, -1.6, -10, 2.4, -5.8, 0, 3.1, WALL, ROOF)
    block(m, -1.7, -10.1, 2.5, -5.8, 2.85, 3.25, STONE, ROOF)
    w = m.wall((-1.6, -10), (2.4, -10))
    for i in range(3):
        sash(m, w, .75+i*1.25, 1.25, .95, 1.5, i == 0)
    # North colonnade facing the courtyard.
    block(m, 2.7, 11.15, 16.5, 13.2, 3.4, 3.9, STONE, ROOF)
    m.cap(rect(2.7, 11.15, 16.5, 13.2)[::-1], 3.38, WALL)
    for i in range(7):
        x = 5.0+i*1.8
        m.box(x, 11.62, FLOOR+.3, .5, .5, 1.9, WALL, bottom=False)
        if m.detail:
            m.box(x, 11.62, FLOOR, .62, .62, .35, BASE, bottom=False)
            for j in range(5):
                m.box(x, 11.62, 2.55+.16*j, .68, .68, .08, FINIAL)
    w = m.wall((16.5, 13.1), (2.7, 13.1))
    for i in range(7):
        sash(m, w, 1.3+i*1.8, FLOOR+.05, 1.15, 1.85, i in (2, 3, 5))
    # South pergola: long panes under projecting slats.
    block(m, 2.7, -1.3, 16.5, 1.0, 0, 2.05, WALL, STONE)
    block(m, 2.7, -1.3, 16.5, .85, 2.05, 3.45, SHADE, SHADE)
    w = m.wall((16.5, .85), (2.7, .85))
    for i in range(6):
        sash(m, w, 1.15+i*2.3, 2.12, 1.9, 1.2, i in (1, 4), leads=False)
    block(m, 2.7, -1.3, 16.5, 1.2, 3.45, 3.7, STONE, "b9b4a8")
    for i in range(14 if m.detail else 7):
        n = 14 if m.detail else 7
        m.box(3.2+(i+.5)*13/n, 1.5, 3.7, .16, 1.5, .12, OAK if m.detail else STONE)


def wings(m):
    mass(m, (-1.0, 13.1, 17.7, 16.35), 3.35, 5.35, 4.7,
         [("S", 0, 1), ("N", 0, .59)], high=.55)
    mass(m, (.7, 16.35, 6.8, 19.3), 2.6, 4.75, 4.4, [("N", 0, 1), ("E", 0, 1)], high=.55)
    w = m.wall((17.7, 16.35), (-1.0, 16.35))
    for i in range(5):
        sash(m, w, 1.6+i*1.95, 1.65, 1.2, 1.3, i == 3)
    w = m.wall((6.8, 19.3), (.7, 19.3))
    for i in range(4):
        sash(m, w, .95+i*1.4, 1.35, 1.05, 1.1, i == 1)
    # Service yard wall linking to the bedroom wing.
    low(m, 6.8, 18.95, 17.6, 19.3, 2.15)

    mass(m, (-1.0, -6.0, 16.6, -1.2), 3.15, 5.3, 4.92,
         [("S", .2, 1), ("N", 0, 1)], high=.55)
    w = m.wall((-1.0, -6.0), (16.6, -6.0))
    for i in range(5):
        s = 5.1+i*2.4
        for t in (-.5, .5):
            sash(m, w, s+t, 1.72, .92, 1.36, i in (1, 4))
        w.box(s+1.2, 1.6, .24, .2, 1.55, STONE, .1)
    # Short roof stairs at the ends of the gallery, with pinnacles.
    for x0, x1, a in ((-4.1, -.6, 0), (13.2, 16.6, 1)):
        for i in range(4):
            j = i if a else 3-i
            block(m, x0+(x1-x0)*i/4, -4.7, x0+(x1-x0)*(i+1)/4, -2.9,
                  4.35, 5.0+.23*j if a else 4.7+.14*j, STONE)
        for y in (-4.95, -2.65):
            x = x0+.3
            block(m, x-.3, y-.27, x+1.6, y+.27, 4.35, 5.45, UPPER, STONE)
            finial(m, x, y, 5.45, 1.35 if a else .95)
    # Same pairing beside the dining room roof.
    block(m, 15.3, 14.0, 17.8, 15.5, 4.7, 6.3, UPPER, STONE)
    for y in (14.2, 15.3):
        finial(m, 15.5, y, 6.3, 1.05)


def bedrooms(m):
    # Two-storey range. Its middle bridges the mouth of the courtyard.
    for y0, y1 in ((-11.1, 3.0), (11.0, 19.95)):
        block(m, 16.4, y0, 22.1, y1, 0, 3.75, WALL)
        block(m, 16.2, y0-.2, 22.3, y1+.2, 0, .95, BASE)
        if m.detail:
            block(m, 16.3, y0-.1, 22.2, y1+.1, .95, 1.25, STONE)
    mass(m, (16.4, -11.1, 22.1, 10.9), 3.95, 7.6, 7.3,
         [("W", 0, .56), ("W", .77, .9), ("E", .43, 1), ("S", 0, 1)],
         base=3.7, plinth=0, high=.95, under=True)
    mass(m, (17.2, 10.9, 22.1, 20.0), 3.95, 7.2, 6.8,
         [("W", 0, .4), ("N", 0, 1), ("E", 0, 1)], base=3.7, plinth=0, high=.95)
    # Tall fireplace bulkhead and a low roof hatch.
    block(m, 16.35, -7.5, 17.75, -1.6, 4.0, 8.1, UPPER, STONE)
    block(m, 17.9, 5.4, 19.3, 9.2, 7.3, 7.55, UPPER, ROOF)
    w = m.wall((22.1, -11.1), (22.1, 20.0))
    for i, s in enumerate((25, 27.1, 29.2)):
        sash(m, w, s, 1.75, 1.2, 1.5, i == 1)
    sash(m, w, 11.8, 1.6, 1.0, 1.5)
    # The projecting glass bay on the garden side.
    block(m, 22.1, -8.9, 24.0, -2.2, 0, 1.6, WALL, STONE)
    block(m, 22.1, -9.1, 24.2, -2.0, 0, .8, BASE)
    block(m, 21.45, -8.75, 23.85, -2.35, 1.6, 5.95, SHADE)
    block(m, 21.45, -9.0, 24.15, -2.1, 5.95, 6.5, STONE, ROOF)
    w = m.wall((23.85, -8.75), (23.85, -2.35))
    for i in range(5):
        s = .66+i*1.27
        sash(m, w, s, 1.7, .9, 1.55, i in (1, 2))
        sash(m, w, s, 3.95, .9, 1.9, i == 3)
        w.box(s, 3.35, 1.05, .16, .45, STONE, .08)
    for i in range(6):
        w.box(.03+i*1.27, 1.6, .24, .36, 4.35, STONE, .12)
    for a, b in (((22.1, -8.75), (23.85, -8.75)), ((23.85, -2.35), (22.1, -2.35))):
        w = m.wall(a, b)
        sash(m, w, .9, 1.7, 1.1, 1.55)
        sash(m, w, .9, 3.95, 1.1, 1.9)
    # Playroom, with the bedroom balcony on its roof.
    block(m, 17.9, -16.5, 21.3, -11.1, 0, 3.35, WALL)
    block(m, 17.7, -16.7, 21.5, -11.1, 0, .9, BASE)
    ring, crest = rect(17.9, -16.5, 21.3, -11.0), rect(18.05, -16.3, 21.15, -11.0)
    inner = rect(18.35, -16.0, 20.85, -11.0)
    m.sides(ring, 3.35, crest, 5.15, UPPER)
    m.cap(crest, 5.15, STONE, holes=[inner[::-1]])
    m.sides(inner[::-1], 4.3, inner[::-1], 5.15, UPPER)
    m.cap(inner, 4.3, ROOF)
    for a, b, n in (((17.9, -16.5), (21.3, -16.5), 3), ((21.3, -16.5), (21.3, -11.1), 4),
                    ((17.9, -11.1), (17.9, -16.5), 4)):
        w = m.wall(a, b)
        for i in range(n):
            sash(m, w, w.length*(i+.5)/n, 1.45, w.length/n-.3, 1.65, (n, i) == (3, 1))
        frieze(m, w, 0, w.length, 3.35, .55)
    w = m.wall((16.4, -11.1), (22.1, -11.1))
    for i in range(3):
        sash(m, w, 2.0+i*.86, 4.35, .74, 1.9, i == 1, out=.12)


def court(m):
    # Raised planted court with the stair to the roof terraces.
    m.cap(rect(2.7, .9, 22.2, 13.2), FLOOR, PAVE)
    m.cap(rect(5.1, 2.0, 15.6, 10.4), FLOOR+.04, LAWN)
    steps = 7 if m.detail else 4
    run = 2.52/steps
    for i in range(steps):
        h = 2.0*(i+1)/steps
        block(m, 5.4-run*(i+1), 9.3, 5.4-run*i, 10.7, FLOOR, FLOOR+h, STONE)
    for y in (9.0, 11.0):
        block(m, 2.8, y-.3, 4.5, y+.3, FLOOR, 3.55, WALL, STONE)
        finial(m, 4.15, y, 3.55, 1.65)
        finial(m, 3.1, y, 3.55, 1.35)
    m.tree(5.8, 4.2, FLOOR, 6.0)
    if m.detail:
        for i in range(7):
            m.dome(7+i*1.3, 1.6, FLOOR, .5, .65+.15*(i % 3), SHRUB, 7, 2)
            m.dome(7+i*1.3, 10.6, FLOOR, .42, .45+.1*(i % 2), SHRUB, 7, 2)
    # Lit rooms and the covered passage below the bridge.
    m.light(3.6, 5.4, 1.6, 1.7, "ffc27c")
    m.light(10, 12.0, 1.6, 1.7, "ffc27c")
    m.light(19.2, 7, 1.9, 1.8, "ffc27c")


def arc(x, y, r, a0, a1, n):
    return [(x+r*cos(a0+(a1-a0)*i/n), y+r*sin(a0+(a1-a0)*i/n)) for i in range(n+1)]


def ring_wall(m, x, y, r0, r1, a0, a1, z, top, paint, n, cap=None):
    m.prism(arc(x, y, r1, a0, a1, n)+arc(x, y, r0, a1, a0, n), z, top, paint, cap=cap or paint)


def garden(m):
    n = 28 if m.detail else 10
    # West: square reflecting pool in a flat margin.
    m.cap(rect(-23.9, 1.7, -17.7, 10.0), .06, PAVE)
    m.cap(rect(-22.9, 2.9, -18.5, 8.8), .13, POOL)
    # Raised terraces to each side of the living room.
    for y0, y1, t in ((-7.4, 1.6, -1), (10.1, 19.2, 1)):
        block(m, -13.6, y0, -8, y1, 0, .9, WALL, PAVE)
        low(m, -14.0, min(y0, y0-1.5) if t < 0 else y0, -13.1, y1 if t < 0 else y1+1.2, 1.6)
        y = y0 if t < 0 else y1
        steps = 4 if m.detail else 2
        for i in range(steps):
            a, b = sorted((y, y+t*1.4*(1-i/steps)))
            block(m, -13.1, a, -8.9, b, 0, .88*(i+1)/steps-.04, STONE)
        planter(m, -13.55, -8.3 if t < 0 else 19.8, 1.6)
        sash_wall = m.wall((-13.1, y1), (-13.1, y0))
        if m.detail:
            sash_wall.panel(sash_wall.length/2, .95, sash_wall.length, .08, STONE, .02)
    low(m, -7.8, -23.6, -7.1, -7.2, 1.05)
    low(m, -7.1, -23.6, -5.3, -22.8, 1.05)
    # South: conservatory, inner and semicircular outer terraces.
    ground = rect(2.4, -15.3, 17.9, -5.9)
    m.prism(ground, 0, 1.5, WALL, cap=LAWN)
    m.cap(rect(-1.6, -15.3, 2.4, -10), .12, LAWN)
    low(m, -1.7, -15.4, -1.3, -10, 1.9)
    low(m, -1.3, -15.4, 2.4, -15.0, 1.9)
    cx, cy, a = 7.9, -15.5, pi
    m.prism(arc(cx, cy, 5.3, a, 2*a, n), 0, 1.5, WALL, cap=LAWN)
    ring_wall(m, cx, cy, 5.2, 5.6, a, 2*a, 0, 2.15, WALL, n)
    ring_wall(m, cx, cy, 5.1, 5.72, a, 2*a, 2.1, 2.28, STONE, n)
    low(m, 2.2, -15.5, 2.65, -10, 2.4)
    low(m, 13.1, -15.5, 17.9, -15.1, 2.2)
    for x0, y0, x1, y1 in ((2.65, -12.3, 5.0, -11.9), (4.6, -14.9, 5.0, -11.9),
                           (5.0, -14.9, 11.3, -14.5), (10.9, -14.9, 11.3, -11.9),
                           (11.3, -12.3, 17.9, -11.9)):
        low(m, x0, y0, x1, y1, 3.2 if x0 > 11 or x0 < 5 else 2.7, 1.4)
    for x, y, h in ((3.3, -10.9, .8), (5.8, -13.9, .6), (10.1, -13.9, .7)):
        m.dome(x, y, 1.5, .9, h, SHRUB, 8, 2)
    # East: the circular basin steps up into the surrounding grass bank.
    px, py = 22.4, 6.95
    lo, hi = -pi/2, pi/2
    outer, crown = arc(px, py, 9.6, lo, hi, n), arc(px, py, 7.9, lo, hi, n)
    for i in range(n):
        m.quad((*outer[i], 0), (*outer[i+1], 0), (*crown[i+1], 1.45), (*crown[i], 1.45), LAWN)
    ring_wall(m, px, py, 6.9, 7.9, lo, hi, 1.4, 1.45, LAWN, n)
    for r0, r1, z in ((6.1, 6.95, 1.6), (5.3, 6.1, 1.4), (3.95, 5.3, 1.2)):
        ring_wall(m, px, py, r0, r1, lo, hi, 1.0, z, STONE, n, PAVE)
    m.cap(arc(px, py, 3.55, lo, 3*hi, n)[:-1], 1.25, POOL)
    ring_wall(m, px, py, 3.5, 3.95, lo, hi, 1.0, 1.5, STONE, n)
    if m.detail:
        ring_wall(m, px, py, 3.5, 3.95, hi, 3*hi, 1.0, 1.5, STONE, n)
    # Specimens present in the survey.
    m.tree(-16.4, 14.6, 0, 5.2, "willow")


def loggia(m):
    # Low tunnel from the motor court to the front door.
    block(m, -3.6, 19.1, .5, 40.3, 2.75, 3.25, STONE, ROOF)
    block(m, -5.0, 36.6, -3.6, 40.3, 2.75, 3.25, STONE, ROOF)
    m.cap(rect(-3.6, 19.1, .5, 40.3)[::-1], 2.73, SHADE)
    m.cap(rect(-5.0, 36.6, -3.6, 40.3)[::-1], 2.73, SHADE)
    block(m, -3.3, 19.1, .2, 38.9, 0, .92, BASE, PAVE)
    for i in range(5):
        block(m, -2.9, 38.9, -.2, 38.9+.32*(5-i), 0, .18*(i+1), STONE)
    # Closed garden wall to the west, repeated square piers to the east.
    block(m, -3.45, 19.1, -3.05, 36.8, 0, 1.75, WALL, STONE)
    block(m, -4.9, 36.8, -3.05, 40.0, 0, 2.75, WALL)
    count = 11
    for i in range(count):
        y = 20.0+i*(18.4/(count-1))
        m.box(-.05, y, .9, .55, .55, 1.86, WALL, bottom=False)
        m.box(-3.25, y, 1.7, .5, .55, 1.06, WALL, bottom=False)
        if m.detail:
            for j in range(3):
                m.box(-.05, y, 2.2+.17*j, .68, .68, .08, FINIAL)
    if m.detail:
        w = m.wall((.5, 19.1), (.5, 40.3))
        w.box(10.6, 3.0, 21.2, .12, .1, RELIEF, .06)
    w = m.wall((.2, 19.12), (-3.3, 19.12))
    w.panel(1.75, .95, 2.4, 1.75, RELIEF, -.02)
    for y in (22, 29, 36):
        m.light(-1.6, y, 1.3, 1.7, "ffc27c")
    m.tree(1.9, 28.6, 0, 11.5)
    for x, y, h in ((5.0, 22.5, 3.2), (3.2, 24.6, 2.2)):
        m.dome(x, y, 0, 1.4, h, SHRUB, 8, 3)


def build(m):
    living(m)
    west(m)
    low_roofs(m)
    wings(m)
    bedrooms(m)
    court(m)
    garden(m)
    loggia(m)
