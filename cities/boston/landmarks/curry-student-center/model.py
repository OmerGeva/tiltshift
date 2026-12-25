"""Northeastern's Curry Student Center. Local +y points along the wing to Ell Hall.

Plan and roof heights come from the Boston municipal model. Only the student
center is cut out of that shared record, so Ell Hall and its auditorium stay.
Facade rhythm, glazing, roof equipment and terrace furniture are estimates.
"""
from art import ashlar, brick, glass, metal, pavers, standing_seam, warm

PLACE = dict(name="Curry Student Center", at=[-71.08755841, 42.33910076], angle=28.35,
             group="civic", view=[-4, -1, 9, 18.55, 54, 47], detail=70,
             buildingCut=[
                 [0.5, -3.25, 49, 55.7],            # main block
                 [-18.05, 26.2, 9.7, 3.6],          # northwest stair
                 [17.3, 26.2, 14.8, 3.6],           # northeast stair
                 [-29, 0.1, 13, 34.9],              # West Addition
                 [32.2, 12.6, 14.8, 12.4]])         # east porch

BRICK = brick("c2c0b7")
CONCRETE = ashlar("b9b3a7")
PALE = ashlar("cbc6bb")
COPING = metal("a3a9a8")
ROOF = "a0a6a5"
UPPER = "babfbc"
FRAME = metal("a9b0b2")
DARK = glass("3d4d59")
STRIP = glass("55707f")
LOUVER = metal("6c7274")
PLANT = metal("858d8e")
ROOMS = (warm("4b5c68"), warm("445563"))
RED = metal("c02f35")

LEDGE, TOP, CORE = 8.72, 18.7, 22.3
BODY = [(-23.5, -31), (23.4, -31), (23.4, -14.3), (22.3, -14.3), (22.3, -12.4),
        (24.5, -12.4), (24.5, 24.4), (-21.4, 24.4), (-21.4, 25.2), (-22.7, 25.2),
        (-22.7, -18.3), (-21.5, -18.3), (-21.5, -19.7), (-23.5, -19.7)]
NORTH = (6, 7)          # edges hidden behind the stairs and the Ell Hall wing
WEST = [(-35.1, -11.7), (-29.7, -11.7), (-29.7, -17.1), (-21.5, -17.1),
        (-21.5, 17.2), (-29.7, 17.2), (-29.7, 12), (-35.1, 12)]


def offset(ring, d):
    """Move each side of a rectilinear counterclockwise ring outward."""
    out = []
    for i, (x, y) in enumerate(ring):
        for a, b in ((ring[i-1], ring[i]), (ring[i], ring[(i+1) % len(ring)])):
            u, v = b[0]-a[0], b[1]-a[1]
            size = abs(u)+abs(v)
            x, y = x+d*v/size, y-d*u/size
        out.append((x, y))
    return out


def block(m, x0, y0, x1, y1, z, h, paint, top=None):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, h, paint, top=top, bottom=False)


def strip(m, w, s, key):
    """One narrow opening through floors two to four."""
    w.panel(s, 9.95, 1.12, 8.2, STRIP, .05)
    for floor in range(3):
        if (key*7+floor*5) % 11 < 3:
            w.panel(s, 10.1+floor*2.75, .94, 1.75, ROOMS[(key+floor) % 2], .09)
    if m.detail:
        for z in (9.87, 12.02, 12.62, 14.77, 15.37, 17.52, 18.1):
            w.panel(s, z, 1.2, .09, FRAME, .13)
        for side in (-.58, .58):
            w.panel(s+side, 9.87, .08, 8.32, FRAME, .13)


def lower_bay(m, w, s, key):
    """Two-story recessed glazing with a louver under the overhang."""
    w.panel(s, .5, 3.6, 7.05, DARK, .05)
    for floor in range(2):
        for side in (-1, 1):
            if (key*5+floor*3+side) % 7 < 2:
                w.panel(s+side*.88, .7+floor*3.6, 1.55, 2.7, ROOMS[(key+floor) % 2], .09)
    w.panel(s, 7.6, 3.6, .95, LOUVER, .08)
    if m.detail:
        for u in (-1.78, 0, 1.78):
            w.panel(s+u, .5, .1, 7.05, FRAME, .13)
        for z in (.45, 3.65, 4.1, 7.5):
            w.panel(s, z, 3.66, .1, FRAME, .13)
        for k in range(3):
            w.panel(s, 7.82+k*.25, 3.5, .07, FRAME, .12)


def body(m):
    base = m.walls(offset(BODY, -1.2))
    upper = m.walls(BODY)
    for i, (low, high) in enumerate(zip(base, upper)):
        if i in NORTH:
            continue
        low.panel(low.length/2, -1.5, low.length, LEDGE+1.6, BRICK, 0)
        high.panel(high.length/2, LEDGE+.7, high.length, TOP-LEDGE-.7, BRICK, 0)
        high.box(high.length/2, TOP-.12, high.length+.2, .5, .62, COPING, -.1)
    m.prism(offset(BODY, .22), LEDGE, LEDGE+.74, CONCRETE, bottom=True)

    south, east, west = upper[0], upper[5], upper[9]
    for k in range(14):
        strip(m, south, 3.9+k*3.01, k)
    for k in range(11):
        strip(m, east, 3.1+k*3.02, k+20)
    for k in range(12):
        strip(m, west, 25.2-16.6+k*3.02, k+40)
    for k in range(7):
        lower_bay(m, base[0], 4.1+k*6.05, k)
    for s, k in ((4.2, 11), (10.2, 12), (15.6, 13), (33.2, 15)):
        lower_bay(m, base[5], s, k)
    # The plant enclosure in the southeast corner has louvers, not rooms.
    upper[1].panel(8.35, 14.6, 11.6, 3.1, LOUVER, .05)
    if m.detail:
        for k in range(9):
            upper[1].panel(8.35, 14.8+k*.33, 11.6, .08, FRAME, .09)

    for ring in ([(-23.5, -31), (23.4, -31), (23.4, -24.35), (-23.5, -24.35)],
                 [(-23.5, -24.35), (-14.1, -24.35), (-14.1, -19.7), (-23.5, -19.7)],
                 [(-21.5, -19.7), (-14.1, -19.7), (-14.1, -18.3), (-21.5, -18.3)],
                 [(-22.7, -18.3), (-14.1, -18.3), (-14.1, 25.2), (-22.7, 25.2)],
                 [(14.2, -24.35), (23.4, -24.35), (23.4, -14.3), (14.2, -14.3)],
                 [(14.2, -14.3), (22.3, -14.3), (22.3, -12.4), (14.2, -12.4)],
                 [(14.2, -12.4), (24.5, -12.4), (24.5, 24.4), (14.2, 24.4)]):
        m.cap(ring, TOP, ROOF)


def core(m):
    """The broad white hall roof stands one story above its surroundings."""
    x0, y0, x1, y1 = -14.1, -24.35, 14.2, 24.62
    block(m, x0, y0, x1, y1, 16, CORE-16, BRICK, top=UPPER)
    for w in m.walls([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]):
        w.box(w.length/2, CORE-.18, w.length+.16, .36, .46, COPING, -.1)
    for ring in ([(-21.4, 22.8), (-14.1, 22.8), (-14.1, 24.62), (-13.3, 24.62), (-13.3, 28), (-21.4, 28)],
                 [(14.2, 22.7), (23.7, 22.7), (23.7, 28), (10, 28), (10, 24.62), (14.2, 24.62)],
                 [(-21.6, -21.6), (-14.1, -21.6), (-14.1, -16.3), (-21.6, -16.3)],
                 [(14.2, -15.3), (22.35, -15.3), (22.35, -10.4), (14.2, -10.4)]):
        z = -1.5 if ring[2][1] > 20 else TOP-.05
        m.prism(ring, z, 19.6, BRICK, cap=ROOF)
        if m.detail:
            m.edge(ring, 19.62, .13, COPING, 4)


def equipment(m):
    block(m, -11.05, -14.85, -6.2, -10.75, CORE, 2.3, BRICK, top=UPPER)
    block(m, 1.05, -28.15, 6.1, -26.55, TOP, 1.5, PLANT)
    block(m, -18.55, .25, -16.3, 3.45, TOP, 1.5, PLANT)
    # Cooling bank inside the southeast plant enclosure.
    m.box(18.8, -23.2, TOP+.03, 7.6, 13.2, .06, "85898a", bottom=False)
    block(m, 16.4, -27.2, 19.6, -18, TOP+.09, 1.9, PLANT)
    if not m.detail:
        block(m, 18.2, -4, 19.5, 17, TOP, 1, PLANT)
        return
    for i in range(2):
        for j in range(6):
            m.column(17.2+i*1.6, -26.3+j*1.48, 20.69, .58, .16, metal("4d5353"), 8,
                     cap=metal("6b7070"))
    # A dogleg duct follows the east roof between low units.
    for x0, y0, x1, y1 in ((18.2, 4.2, 19.4, 17), (15.9, 4.2, 18.2, 5.4),
                           (15.9, -4.3, 17.1, 4.2), (17.1, -4.3, 20.2, -3.1)):
        block(m, x0, y0, x1, y1, TOP+.3, .8, PLANT)
    for x, y, w, d, h in ((21.2, 13.2, 1.7, 2.5, 1.2), (21.3, 7.6, 1.5, 1.8, .95),
                          (10.6, -27.4, 2.3, 1.8, 1.25), (-4.2, -27.3, 1.8, 1.4, .9),
                          (-17.2, 18.6, 2, 2.2, .9), (-17.6, 25.4, 5.2, 1.8, 1.25),
                          (18.8, 25.3, 5.4, 1.7, 1.25), (-17.8, -19, 4.4, 1.8, 1.2)):
        z = 19.6 if abs(y) > 24.5 and y > 0 or (x, y) == (-17.8, -19) else TOP
        m.box(x, y, z, w, d, h*.7, PLANT, bottom=False)


def west_addition(m):
    hall = offset(WEST, -.75)
    for i, w in enumerate(m.walls(hall)):
        if i == 3:
            continue
        w.panel(w.length/2, -.8, w.length, 8.9, DARK, 0)
        n = max(2, round(w.length/2.95))
        step = w.length/n
        for k in range(n):
            for floor in range(2):
                if (i*3+k*5+floor*4) % 9 < 4:
                    w.panel((k+.5)*step, .45+floor*4.5, step-.5, 2.85,
                            ROOMS[(k+floor) % 2], .05)
            if m.detail:
                w.panel(k*step+.05, 0, .1, 8, FRAME, .1)
    m.prism(offset(WEST, -.25), 3.95, 4.5, PALE, bottom=True)
    m.prism(WEST, 7.85, 9.2, CONCRETE, cap=pavers("9f8069"), bottom=True)
    m.prism(offset(WEST, -.1), -1.2, .14, CONCRETE)
    n = 12 if m.detail else 6
    inner = offset(WEST, -.55)
    posts = [inner[i] for i in (0, 1, 2, 5, 6, 7)]
    posts += [(-34.55, y) for y in (-5.65, .15, 5.95)] + [(-25.6, -16.55), (-25.6, 16.65)]
    for x, y in posts:
        m.column(x, y, -1, .44, 8.95, PALE, n, cap=False)
    terrace(m)


def terrace(m):
    rail = offset(WEST, -.3)
    path = [(*p, 0) for p in rail[4:]+rail[:4]]
    path = [(-22.9, path[0][1], 0)] + path[1:-1] + [(-22.9, path[-1][1], 0)]
    if m.detail:
        for z in (9.62, 9.97, 10.32):
            m.rail([(x, y, z) for x, y, _ in path], .045, COPING, 4)
        for a, b in zip(path, path[1:]):
            size = abs(b[0]-a[0])+abs(b[1]-a[1])
            for k in range(max(1, round(size/2.2))):
                t = k/max(1, round(size/2.2))
                x, y = a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t
                m.box(x, y, 9.2, .09, .09, 1.12, COPING, bottom=False)
    for k, (x, y) in enumerate(((-32.2, 8.9), (-28.1, 9.7), (-25.2, 13.7), (-31.9, 3.4),
                                (-27.2, 4.6), (-29.6, -.6), (-25.4, -1.6), (-32.4, -4.9),
                                (-28, -6.2), (-25.3, -10.2), (-32, -9.4), (-26.7, -14.2))):
        color = "86b4cf" if k % 3 else "e8ebe8"
        m.column(x, y, 11.35, 1.35, .5, color, 8 if m.detail else 6, .06)
        if m.detail:
            m.box(x, y, 9.2, .07, .07, 2.3, COPING, top=False, bottom=False)
            m.column(x, y, 9.92, .5, .06, "eceeeb", 8)
            for side in (-1, 1):
                m.box(x+side*.85, y, 9.2, .45, .45, .48, "eceeeb", bottom=False)


def entrances(m):
    # Concrete and glass vestibule between the northwest stair and the addition.
    block(m, -26.1, 17.5, -21.4, 21.9, -1, 6.1, CONCRETE)
    face = m.wall((-26.1, 21.9), (-26.1, 17.5))
    face.panel(2.2, .15, 3.4, 4.1, DARK, .05)
    face.panel(2.2, .2, 1.6, 2.3, ROOMS[0], .09)
    # The tall window beside it, below the overhang.
    m.wall((-21.5, 24), (-21.5, 22)).panel(1, .3, 1.7, 7.9, DARK, .08)
    # The canopy is mounted on the retained auditorium aisle.
    door = m.wall((-21.35, 33.9), (-21.35, 28))
    door.box(2.95, -1, 5.7, .9, 4.35, PALE, .05)
    door.panel(2.95, .05, 4.3, 2.35, DARK, .54)
    door.panel(2.95, 2.5, 4.3, .65, ROOMS[1], .54)
    a, b, c = 0, 2.4, 6.1
    for s0, s1, paint in ((a, b, COPING), (b, c, RED)):
        d0, d1 = (.55, 1.5) if s0 == a else (1.5, .6)
        lo0, lo1 = door.pt(s0, 3.3, d0), door.pt(s1, 3.3, d1)
        hi0, hi1 = door.pt(s0, 4.7, d0), door.pt(s1, 4.7 if s1 == b else 4.3, d1)
        m.quad(lo0, lo1, hi1, hi0, paint)
        m.quad(door.pt(s0, 3.3), door.pt(s1, 3.3), lo1, lo0, CONCRETE)
        m.quad(hi0, hi1, door.pt(s1, hi1[2]), door.pt(s0, hi0[2]), paint)
    if m.detail:
        for u in (-1.05, 0, 1.05):
            door.panel(2.95+u, .05, .09, 3.1, FRAME, .6)
        for u in (-1.65, -.55, .55, 1.65):
            face.panel(2.2+u, .15, .09, 4.1, FRAME, .13)
    m.light(*door.xy(2.95, 2), 3, 7, "ffc98d")
    m.light(-27.6, 19.7, 3.4, 7, "ffc98d")

    # East porch: a tall link and a flat drive-up canopy on four piers.
    block(m, 23.2, 8.75, 28.2, 16.8, -1, 9.4, BRICK, top=ROOF)
    for y0, y1 in ((6.75, 8.75), (16.8, 18.45)):
        block(m, 23.2, y0, 30.2, y1, -1, 5.6, BRICK, top=ROOF)
    porch = m.wall((28.2, 8.75), (28.2, 16.8))
    porch.panel(4.02, .1, 6.2, 5.7, DARK, .06)
    porch.panel(2.6, .2, 2.4, 2.4, ROOMS[1], .1)
    m.box(33.75, 12.75, 6.15, 11, 9.3, .95, PALE, top=standing_seam("c3c9c9"))
    for x in (30.6, 37.9):
        for y in (9.1, 16.4):
            m.box(x, y, -1, .95, .95, 7.2, PALE, top=False, bottom=False)
    if m.detail:
        for u in (-3.05, -1.5, 0, 1.5, 3.05):
            porch.panel(4.02+u, .1, .1, 5.7, FRAME, .13)
        porch.panel(4.02, 2.85, 6.2, .1, FRAME, .13)
    m.light(33.7, 12.7, 5.7, 9, "ffc98d")


def build(m):
    body(m)
    core(m)
    equipment(m)
    west_addition(m)
    entrances(m)
