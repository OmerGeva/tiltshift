"""Capitol Records Tower, 1750 Vine Street, Hollywood.

Points below are metres east and north of the tower's center. `at` turns them
into the model frame, where Vine Street lies on the negative Y side.
"""
from math import cos, radians, sin
from art import glass, leaf, lit, metal, pavers, silvered, warm


def at(east, north):
    return -north, east


def outline(*points):
    return [at(*p) for p in points]


PLACE = dict(
    name="Capitol Records Tower", at=[-118.326351602, 34.103151164], angle=-90,
    group="attraction", view=[0, 0, 33, 18.6, 67, 42], detail=60,
    replace=[outline((-16.4, -32.45), (11, -32.45), (11, -12.6), (14.3, -12.6), (14.3, -8), (17.8, -8),
                     (17.8, 4), (15.6, 9.6), (11, 9.6), (11, 23.3), (-15, 23.3), (-15, 5.8), (-16.4, 5.8))],
    lot=dict(ground=outline((-17.7, -33.3), (11.9, -33.3), (11.9, -13.4), (22.8, -13.4), (22.8, 10.4),
                            (11.9, 10.4), (11.9, 23.5), (-17.7, 23.5)), surface="plaza"))

WHITE = "e6e8e6"
CONCRETE = "d3d7d7"
SPANDREL = "c0c6c9"
SHADE = "eceeec"
UNDER = "a9b1b6"
PANE = glass("2c3947")
FRAME = metal("8f999f")
ROOF = "b9b5a9"
GRAVEL = "a9a69c"
CROWN = "d2ccbd"
DARK = metal("27303d")
STEEL = silvered("a9b3bb")
TILE = "9d6950"          # plain field in place of the mural
STOREY = 3.262           # measured spacing of the eleven sunshades
FIRST = 12.15            # top of the lowest one
ROOFTOP = 44.9


def spin(r, degrees, z):
    a = radians(degrees)
    return *at(r*cos(a), r*sin(a)), z


def hoop(m, lower, upper, paint, angles):
    """Surface of revolution between two (radius, height) pairs, facing left of the climb."""
    for a, b in zip(angles, angles[1:]):
        m.quad(spin(lower[0], a, lower[1]), spin(lower[0], b, lower[1]),
               spin(upper[0], b, upper[1]), spin(upper[0], a, upper[1]), paint)


def block(m, west, south, east, north, z, top, paint, cap=None, bottom=False):
    x, y = at((west+east)/2, (south+north)/2)
    m.box(x, y, z, north-south, east-west, top-z, paint, top=cap, bottom=bottom)


def occupied(floor, bay, pane):
    room = (floor*7+bay*5+floor*bay*3) % 17
    return room in (0, 6) and pane in (1, 2, 3) or room == 11 and pane in (4, 5) or room == 3 and pane == 0


def piers(m):
    for k in range(12):
        a = 15+30*k
        inner = [spin(r, a+s*2.08*13.9/r, 0)[:2] for r, s in ((13.3, -1), (13.98, -1), (13.98, 1), (13.3, 1))]
        for p, q in zip(inner, inner[1:]):
            m.quad((*p, 5.7), (*q, 5.7), (*q, ROOFTOP-.4), (*p, ROOFTOP-.4), WHITE)


def offices(m):
    step = 5 if m.detail else 15
    around = list(range(0, 361, step))
    # Recessed terrace floor, then a plain ring beam. The shaft appears to float.
    hoop(m, (12.7, 5.7), (12.7, 8.55), PANE, around)
    hoop(m, (14.15, 8.5), (14.15, 8.93), WHITE, around)
    hoop(m, (12.7, 8.5), (14.15, 8.5), UNDER, around)
    hoop(m, (14.15, 8.93), (13.5, 8.93), CONCRETE, around)
    if not m.detail:
        hoop(m, (13.5, 8.93), (13.5, 44.5), PANE, around)
    for i in range(11):
        z = FIRST+STOREY*i
        floor = z-STOREY
        if m.detail:
            hoop(m, (13.5, floor+.88), (13.5, z-.28), PANE, around)
        # From afar one leaning band stands for the spandrel and the ledge below it.
        hoop(m, (13.72 if m.detail else 14.62 if i else 14.15, floor-.02), (13.72, floor+.9), SPANDREL, around)
        # Flat concrete awning and the enamelled eyelid that hangs from its rim.
        hoop(m, (16.15, z-1.25), (14.62, z), SHADE, around)
        if m.detail:
            hoop(m, (14.62, z), (13.6, z), CONCRETE, around)
            hoop(m, (13.72, floor+.9), (13.5, floor+.9), WHITE, around)
            hoop(m, (16.15, z-1.33), (16.15, z-1.25), WHITE, around)
            hoop(m, (14.62, z-.28), (16.15, z-1.33), UNDER, around)
            hoop(m, (13.5, z-.28), (14.62, z-.28), UNDER, around)
        else:
            hoop(m, (13.5, z-.3), (16.15, z-1.25), UNDER, around)
        for bay in range(12):
            if m.detail:
                # Expansion slot in the eyelid by each pier.
                a = 30*bay+15
                m.quad(spin(16.1, a-.38, z-1.18), spin(16.1, a+.38, z-1.18),
                       spin(14.75, a+.38, z-.07), spin(14.75, a-.38, z-.07), "bcc4c7")
            for pane in range(6):
                a = 30*bay-12.9+4.3*pane
                if occupied(i, bay, pane):
                    # The distant mesh joins neighboring panes of one room.
                    if not m.detail and pane and occupied(i, bay, pane-1):
                        continue
                    span = 1
                    while not m.detail and pane+span < 6 and occupied(i, bay, pane+span):
                        span += 1
                    hoop(m, (13.64, floor+.96), (13.64, z-.34),
                         warm(("827a69", "777e82", "8a7d66")[(i+bay) % 3]), [a+.3, a+4.3*span-.3])
                if occupied(i, bay, pane) and not (pane and occupied(i, bay, pane-1)):
                    # A little of the room's light reaches the awning below.
                    m.light(*spin(14.5, a+4.3, floor+.75), 2.3, "ffc684")
                if m.detail and pane:
                    hoop(m, (13.62, floor+.9), (13.62, z-.28), FRAME, [a-.24, a+.24])


def rooftop(m):
    around = list(range(0, 361, 5 if m.detail else 15))
    m.cap([spin(14.15, a, 0)[:2] for a in around[:-1]], ROOFTOP, ROOF)
    hoop(m, (14.15, 44.5), (14.15, ROOFTOP), WHITE, around)
    hoop(m, (13.85, ROOFTOP), (13.85, 45.68), WHITE, around)
    hoop(m, (13.85, 45.68), (13.35, 45.68), WHITE, around)
    hoop(m, (13.35, 45.68), (13.35, ROOFTOP), CONCRETE, around)

    # Two-storey equipment drum. Its shallow roof is open on the east side.
    arc = list(range(42, 319, 6 if m.detail else 12))
    def crown(r):
        return 52.2-1.12*r/7.3
    rim = [spin(7.3, a, crown(7.3)) for a in arc]
    hoop(m, (7.3, ROOFTOP), (7.3, crown(7.3)), CONCRETE, arc)
    top = (*at(0, 0), 52.2)
    south, north = [(*at(1, y), crown((1+y*y)**.5)) for y in (-4.88, 4.88)]
    for angle, p, q in zip(arc, rim, rim[1:]):
        m.tri(north if angle < 78 else south if angle >= 282 else top, p, q, CROWN)
    first, last = rim[arc.index(78)], rim[arc.index(282)]
    for tri in ((top, north, first), (top, last, south), (top, south, north)):
        m.tri(*tri, CROWN)
    for p, q in ((rim[-1], south), (south, north), (north, rim[0])):
        m.quad((*p[:2], 47.7), (*q[:2], 47.7), q, p, UNDER)
    well = [-42, -21, 0, 21, 42]
    hoop(m, (7.3, ROOFTOP), (7.3, 49.1), CONCRETE, well)
    hoop(m, (7.1, 49.1), (7.1, 47.7), UNDER, well)
    hoop(m, (7.3, 49.1), (7.1, 49.1), WHITE, well)
    m.cap([at(1, -4.88)]+[spin(7.1, a, 0)[:2] for a in well]+[at(1, 4.88)], 47.7, "737a7e")

    # Blank ring sign, held clear of the drum on radial arms.
    hoop(m, (10.65, 48.2), (10.65, 50.95), DARK, around)
    hoop(m, (10.4, 50.95), (10.4, 48.2), metal("59636d"), around)
    hoop(m, (10.65, 50.95), (10.4, 50.95), FRAME, around)
    hoop(m, (10.4, 48.2), (10.65, 48.2), FRAME, around)
    for k in range(24 if m.detail else 12):
        a = k*360/(24 if m.detail else 12)
        m.beam(spin(7.2, a, 47.95), spin(10.5, a, 47.95), .11, FRAME, 4 if m.detail else 3)
        if m.detail and k % 2 == 0:
            m.beam(spin(10.45, a, ROOFTOP), spin(10.45, a, 48.3), .1, FRAME, 4 if m.detail else 3)
    if m.detail:
        hoop(m, (10.7, 50.72), (10.7, 50.86), FRAME, around)
        hoop(m, (10.7, 48.29), (10.7, 48.43), FRAME, around)
        for a in range(45, 319, 6):
            m.quad(spin(7.37, a-.7, 45.5), spin(7.37, a+.7, 45.5), spin(7.37, a+.7, 50.8), spin(7.37, a-.7, 50.8), UNDER)
        for y in (-2.8, 0, 2.8):
            x, v = at(3.4, y)
            m.box(x, v, 47.7, 1.9, 2.6, 1.25, "adb4b5", bottom=False)
            m.column(x, v, 48.95, .65, .18, DARK, 10)

    trylon(m)

    # Flagpole beside the equipment well.
    x, y = at(2.6, -3)
    m.column(x, y, 47.7, .13, 15.9, metal("dfe3e4"), 6, .07)
    fly = [(x+.1, y, 61.3), (x+1.5, y+.35, 60.95), (x+2.9, y+.1, 61.05)]
    def cloth(p, q, low, high, paint, out=0):
        a, b, c, d = [(e[0], e[1]+out, e[2]+h) for e, h in ((p, low), (q, low), (q, high), (p, high))]
        m.quad(a, b, c, d, paint)
        m.quad(b, a, d, c, paint)
    for p, q in zip(fly, fly[1:]):
        for j, paint in enumerate(("b9444a", "eeeae0", "b9444a", "eeeae0", "b9444a")):
            cloth(p, q, .36*j, .36*j+.36, paint)
    for out in (-.03, .03):
        cloth(fly[0], fly[1], .92, 1.82, "34507c", out)


def trylon(m):
    """Three-sided perforated spire. It swells above the roof, then runs to a point."""
    tip = (.15, 6.4)
    plan = [(-1.1, 5.25), (1, 5.05), (.15, 7.05)]
    foot = [(tip[0]+(x-tip[0])*.42, tip[1]+(y-tip[1])*.42) for x, y in plan]
    top = [(tip[0]+(x-tip[0])*.07, tip[1]+(y-tip[1])*.07) for x, y in plan]
    m.prism(outline(*foot), 51, 56.4, STEEL, cap=False, roof=outline(*plan))
    m.prism(outline(*plan), 56.4, 75.8, STEEL, roof=outline(*top))
    x, y = at(*tip)
    m.column(x, y, 75.8, .24, .7, lit("ff4a36"), 8)
    m.light(x, y, 76.2, 3.2, "ff5038")
    m.beam((*at(.15, 7.05), 51), (*at(.15, 7.05), 56.6), .1, FRAME, 4)
    if m.detail:
        # Seams between perforated sheets.
        for j in range(1, 9):
            z = 56.4+19.4*j/9
            k = 1-.93*j/9
            ring = outline(*[(tip[0]+(u-tip[0])*(k+.018), tip[1]+(v-tip[1])*(k+.018)) for u, v in plan])
            m.prism(ring, z, z+.1, FRAME, cap=False)


def base(m):
    """One-storey studio plinth, broken by the deep entrance on Vine Street."""
    wings = [(-16.4, -32.45, 11, -3), (-15, 4.6, 11, 23.3)]
    for west, south, east, north in wings:
        block(m, west, south, east, north, -.6, 5.72, WHITE, GRAVEL)
        t = .3
        for w, s, e, n in ((west, south, east, south+t), (west, north-t, east, north),
                           (west, south+t, west+t, north-t), (east-t, south+t, east, north-t)):
            block(m, w, s, e, n, 5.72, 6.02, WHITE)
    block(m, -9.5, -3, 11, 4.6, 0, 5.72, WHITE, GRAVEL)
    block(m, -14.1, -3, -9.5, 4.6, 5.2, 5.72, WHITE, GRAVEL, bottom=True)

    # Lobby glass, the two tower columns and the high louvre screen.
    lobby = m.wall(at(-9.5, 4.6), at(-9.5, -3))
    lobby.panel(3.8, .1, 7.3, 5.05, warm("a08b6d"), .05)
    n = 16 if m.detail else 8
    for north in (-2.2, 3.6):
        m.column(*at(-13.45, north), 0, .68, 5.25, WHITE, n)
    if m.detail:
        for s in (.15, 1.9, 3.1, 4.5, 5.7, 7.45):
            lobby.panel(s, .1, .12, 5.05, FRAME, .1)
        lobby.panel(3.8, 2.6, 7.3, .13, FRAME, .11)
        for k in range(9):
            block(m, -16.42, -3, -16.12, 5.8, 3+k*.33, 3.17+k*.33, "aeb6b9", bottom=True)
        for north in (-2.9, -.1, 2.7, 5.7):
            block(m, -16.12, north-.08, -15.96, north+.08, 0 if north in (-.1, 2.7) else 3, 5.85, WHITE)
    else:
        block(m, -16.42, -3, -16.12, 5.8, 3, 5.81, "8f989c", bottom=True)
    m.light(*at(-13.2, .8), 2.6, 7, "ffcf90")

    # The south wall carries an artwork on site. Here it is a plain tiled field.
    south = m.wall(at(-16.4, -32.45), at(11, -32.45))
    south.panel(13.7, .5, 26.4, 5.05, TILE, .06)
    if m.detail:
        for s in range(1, 9):
            south.panel(.5+s*2.93, .5, .05, 5.05, "8b5c46", .09)
        street = m.wall(at(-16.4, -3), at(-16.4, -32.45))
        for s in range(1, 10):
            street.panel(s*2.94, 0, .06, 5.7, SPANDREL, .03)
            if s % 2:
                street.box(s*2.94+1.4, 3.1, .22, .22, .5, DARK, .15)
        yard = m.wall(at(11, -32.45), at(11, -12.6))
        for s in range(1, 7):
            yard.panel(s*2.9, 0, .06, 5.7, SPANDREL, .03)
        north = m.wall(at(-15, 23.3), at(-15, 5.8))
        for s in range(1, 6):
            north.panel(s*2.94, 0, .06, 5.7, SPANDREL, .03)
        block(m, -16, -22.6, 10.6, -22.2, 5.72, 6.02, WHITE)

    # Rooftop plant around the foot of the tower.
    for w, s, e, n, h in ((-7.4, -17.4, -5.2, -15.4, 7), (3.8, -18, 6.6, -14.6, 6.9), (7.4, -28, 9.6, -24.4, 6.7),
                          (-3.4, 17.2, .2, 19.2, 7), (4.6, 16.6, 7.4, 21, 7.1), (-10.6, 18, -8.2, 20.4, 6.8)):
        block(m, w, s, e, n, 5.72, h, "b4bab9")


def rear(m):
    """The 1996 lobby and low service rooms facing the parking court."""
    block(m, 11, -8, 17.8, 4, -.3, 4.8, WHITE, ROOF)
    block(m, 11, 4, 15.6, 9.6, -.3, 4.72, WHITE, ROOF)
    block(m, 11, -12.6, 14.3, -8, -.3, 4.76, WHITE, ROOF)
    front = m.wall(at(17.8, -8), at(17.8, 4))
    front.panel(6, .1, 6.2, 3.85, warm("8f8069"), .05)
    if m.detail:
        for s in (2.9, 4.45, 6, 7.55, 9.1):
            front.panel(s, .1, .13, 3.85, FRAME, .1)
        front.panel(6, 2.5, 6.2, .13, FRAME, .11)
    block(m, 17.8, -5.4, 19.2, 1.4, 3.92, 4.1, FRAME, bottom=True)
    m.light(*at(19, -2), 2.4, 6, "ffd49c")


def grounds(m):
    # Planting along the frontage and two tall palms at the rear door.
    block(m, -17.5, 6.4, -15, 22.8, 0, .14, leaf("66804f"))
    for south, north in ((-10.4, -6.4), (3.6, 7.6)):
        block(m, 19.8, south, 22.4, north, 0, .14, leaf("66804f"))
    m.tree(*at(21.2, 5.6), .14, 20.6, "Washingtonia palm")
    m.tree(*at(21.2, -8.5), .14, 19.6, "Washingtonia palm")
    m.tree(*at(-17.1, 8.3), .14, 12.4, "Washingtonia palm")
    m.tree(*at(-16.7, 13.9), .14, 11.5, "Melaleuca")
    if m.detail:
        block(m, -16.1, -2.9, -9.6, 4.5, 0, .06, pavers("3f4246"))


def build(m):
    grounds(m)
    base(m)
    rear(m)
    piers(m)
    offices(m)
    rooftop(m)
