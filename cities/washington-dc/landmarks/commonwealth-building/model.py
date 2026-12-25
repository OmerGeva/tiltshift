"""1940s limestone office front with wrapped corner windows and brick alley walls."""
from zlib import crc32
from art import ashlar, brick, glass, lit, metal, window

PLACE = dict(
    name='Commonwealth Building',
    at=[-77.0374256, 38.9029506],
    angle=0,
    group='building',
    detail=60,
    replace=[[0, 0, 3, 3]],
    view=[0, -4, 18, 18.75, 57, 27],
)

ROOF, TOP = 36.3, 36.95      # median survey roof, estimated parapet
SECOND, THIRD, STEP = 4.75, 8.15, 3.03
WEST, EAST, COURT = -10.1, 8.2, 12.62
FRONT, BODY, JOG, NORTH = -23.37, -22.75, 4.48, 21.0

stone = ashlar("d9cebb")
trim = "e2d8c6"
tan = brick("c3b095")
granite = metal("593b3b")
steel = metal("b9c0c2")
deck = "aaa59b"
dark = [glass("33465a"), glass("3a5065"), glass("2d3f50")]
rooms = [window("536475"), window("5e6567")]


def sill(floor):
    """Bottom of the panes. Floor 2 sits over the shops, floor 11 is the top."""
    return SECOND+.95 if floor == 2 else THIRD+(floor-3)*STEP+.92


def pane(floor, bay, side):
    """The same scattered rooms are occupied at both levels of detail."""
    n = crc32(f"1653/{side}/{floor}/{bay}".encode()) >> 5
    return rooms[n % 2] if n % 100 < 19 else dark[n % 3]


def opening(w, s, z, width, height, paint, out=.07, cooler=False):
    w.panel(s, z, width, height, paint, out)
    if w.model.detail:
        w.panel(s, z-.09, width+.2, height+.18, trim, out-.035)
        w.box(s, z-.2, width+.26, .22, .12, trim, .06)
        if cooler:
            w.panel(s, z-.62, width*.82, .36, "5d5a55", .05)


def shell(m):
    ring = [(WEST, BODY), (EAST, BODY), (EAST, JOG), (COURT, JOG),
            (COURT, NORTH), (WEST, NORTH)]
    t = .32
    inner = [(WEST+t, BODY+t), (EAST-t, BODY+t), (EAST-t, JOG+t), (COURT-t, JOG+t),
             (COURT-t, NORTH-t), (WEST+t, NORTH-t)]
    m.sides(ring, -1.5, ring, TOP, tan)
    m.cap(ring, TOP, trim, holes=[inner])
    m.sides(inner[::-1], ROOF, inner[::-1], TOP, tan)
    m.cap(inner, ROOF, deck)
    return m.walls(ring)


def front(m):
    """K Street, measured from the west corner."""
    # A flat stone field between two lower corner bays.
    m.box(-1.03, (FRONT+.14+BODY)/2, SECOND, 11.3, BODY-FRONT-.14, TOP+.12-SECOND, stone)
    for side, x, wide in ((-1, -8.43, 3.5), (1, 6.44, 3.64)):
        m.box(x, (FRONT+BODY)/2+.35, -1.5, wide, BODY-FRONT+.7, 37.05-1.05, stone)
    w = m.wall((WEST, FRONT), (EAST, FRONT))
    centre = 9.07

    columns = [centre+(i-2.5)*1.62 for i in range(6)]
    for floor in range(2, 12):
        z = sill(floor)
        for i, s in enumerate(columns):
            w.panel(s, z, .88, 1.55, pane(floor, i, 0), -.07)
            if m.detail:
                w.panel(s, z-.08, 1.04, 1.71, trim, -.105)
                if floor > 3:      # fluted spandrel, grouped into broad ribs
                    for d in (-.27, 0, .27):
                        w.panel(s+d, z-1.4, .13, 1.24, "c6baa6", -.108)
    # Broad vertical piers and the notched frieze above them.
    for i in range(7):
        s = centre+(i-3)*1.62
        w.box(s, THIRD+.15, .42, .13, TOP+.3-THIRD-.15, trim, -.08)
        if m.detail and 0 < i < 6:
            for d in (-.13, .13):
                w.box(s+d, SECOND+.8, .12, .12, 1.85, trim, -.08)
    w.box(centre, THIRD-.12, 11.2, .24, .22, trim, -.03)

    # Wide panes turn both street corners, held in projecting stone frames.
    returns = [m.wall((WEST-.03, BODY+.7), (WEST-.03, FRONT)),
               m.wall((EAST+.06, FRONT), (EAST+.06, BODY+.7))]
    for floor in range(2, 12):
        z = sill(floor)
        for k, s in enumerate((1.5, 16.72)):
            paint = pane(floor, k+9, 0)
            w.panel(s, z, 2.9, 1.5, paint, .06)
            r = returns[k]
            r.panel(r.length/2, z, 1.08, 1.5, paint, .06)
            if m.detail:
                for q, h in ((z-.17, .17), (z+1.5, .17)):
                    m.box((-8.55, 6.65)[k], FRONT+.52, q, 3.26, 1.5, h, trim)
                w.box(s+(1.53, -1.53)[k], z, .16, .24, 1.5, trim, .08)
                w.panel(s-(1.42, -1.42)[k], z, .1, 1.5, steel, .08)


def street(m):
    """Polished granite entrance between two small shops. No lettering."""
    w = m.wall((WEST, FRONT), (EAST, FRONT))
    centre = 9.07
    m.box(-1.03, FRONT+.45, -1.5, 11.3, .5, 1.5+SECOND, granite)
    w.box(centre, 4.2, 11.3, .5, .55, granite, .02)
    w.box(centre, 4.75, 11.3, .56, .1, steel, .04)
    glow = window("9a8466")
    for s, wide, paint in ((6.45, 3.3, glow), (11.55, 4.5, glass("3d4a51"))):
        w.panel(s, .12, wide, 2.75, paint, -.12)
        w.panel(s, 3.05, wide, .85, steel if wide < 4 else paint, -.12)
        if m.detail:
            w.box(s, 2.87, wide, .12, .14, steel, -.1)
            for i in range(1, 4):
                w.panel(s+wide*(i/4-.5), .12, .06, 2.75, steel, -.09)
            if wide < 4:
                for i in range(5):
                    w.panel(s, 3.12+i*.16, wide, .05, "7b8589", -.09)
    for s in (4.15, 8.68, 14.25):
        m.column(*w.xy(s, .02), -1.5, .42, 5.72, granite, 12 if m.detail else 6)
        if m.detail:
            w.box(s, 2.75, .17, .14, 1.05, lit("ffe0a8"), .49)
    for s, wide in ((1.75, 2.7), (16.45, 2.9)):
        w.panel(s, .55, wide, 2.45, glow if s < 5 else glass("3d4a51"), .05)
        if m.detail:
            w.panel(s, -.2, wide+.2, .7, granite, .06)
            w.panel(s, .55, .07, 2.45, steel, .08)
        # Plain sloping awning.
        a, b = s-wide/2, s+wide/2
        navy = "29364d"
        m.quad(w.pt(a, 3.25, 1.15), w.pt(b, 3.25, 1.15), w.pt(b, 4.3, .06), w.pt(a, 4.3, .06), navy)
        m.quad(w.pt(a, 2.95, 1.15), w.pt(b, 2.95, 1.15), w.pt(b, 3.25, 1.15), w.pt(a, 3.25, 1.15), navy)
        for e, flip in ((a, False), (b, True)):
            tri = [w.pt(e, 2.95, .06), w.pt(e, 2.95, 1.15), w.pt(e, 3.25, 1.15), w.pt(e, 4.3, .06)]
            m.quad(*(tri[::-1] if flip else tri), navy)
    m.light(*w.pt(6.45, 2.8, 1.2), 6, "ffc58a")


def alleys(m, walls):
    west, north, court = walls[5], walls[4], walls[3]
    # Single bays near the stone return, then groups, as seen from K Street.
    rows = [3.4, 7.7, 11.1, 13.2, 15.3, 19.6, 23.0, 25.1, 27.2, 31.5, 34.9, 37.0, 40.8]
    for floor in range(2, 12):
        z = sill(floor)
        for i, y in enumerate(rows):
            if floor == 11 and i in (3, 7, 11):
                continue
            opening(west, west.length-y, z, 1.12, 1.6, pane(floor, i, 1), cooler=True)
        for i in range(7):
            opening(north, north.length*(i+.5)/7, z, 1.35, 1.6, pane(floor, i, 2))
        for i in range(4):
            opening(court, court.length*(i+.5)/4, z, 1.35, 1.6, pane(floor, i, 3))
    for i, y in enumerate(rows):
        if i % 3 == 0:
            west.panel(west.length-y, 1.2, 1.12, 1.5, dark[i % 3], .07)
    north.panel(6, 0, 3.6, 3.3, "716e68", .07)
    north.panel(15.5, 0, 1.3, 2.4, "5e625f", .07)


def rooftop(m):
    """Arrangement checked against the District aerial. Sizes are estimates."""
    screen = brick("bfab90")
    # Lift and stair penthouse.
    m.box(-1.1, 2.7, ROOF, 10, 8.4, 5.7, screen, top=deck, bottom=False)
    for x, y, a, b in ((-1.1, -1.42, 10.2, .28), (-1.1, 6.82, 10.2, .28),
                       (-6.02, 2.7, .28, 8.1), (3.82, 2.7, .28, 8.1)):
        m.box(x, y, ROOF+5.7, a, b, .22, trim, bottom=False)
    # Open equipment well north of it, beside a lower solid block.
    for x, y, a, b in ((-6, 10.1, .25, 6.4), (-.4, 10.1, .25, 6.4), (-3.2, 13.2, 5.35, .25)):
        m.box(x, y, ROOF, a, b, 3.5, screen, bottom=False)
    m.box(-3.2, 9.3, ROOF, 3.8, 2.2, 2.4, steel, bottom=False)
    m.box(1.75, 8.9, ROOF, 4.05, 4, 2.9, screen, top=deck, bottom=False)
    # Packaged unit and its supply duct along the party wall.
    m.box(3.7, -9.2, ROOF+.35, 2.2, 3.0, 1.9, "d9dad2")
    m.box(6.1, -9.0, ROOF+.6, 2.6, 1.0, 1.0, steel)
    m.box(6.9, -4.1, ROOF+.6, 1.0, 9.0, 1.0, steel)
    m.box(7.05, 2.4, ROOF+.6, 1.5, 4.0, .9, steel)
    m.box(4.9, 4.9, ROOF, 1.9, 1.7, 2.5, "75a58f", bottom=False)
    m.box(8.0, 8.4, ROOF+.4, 1.4, 2.6, 1.5, steel)
    # Raised steel frame left on the south roof, with one small condenser.
    for x in (-6.0, -1.5):
        m.box(x, -12.4, ROOF+.95, .26, 7.0, .28, steel)
        for y in (-15.7, -9.1):
            m.box(x, y, ROOF, .24, .24, .95, steel)
    for y in (-15.7, -12.9, -9.1):
        m.box(-3.75, y, ROOF+.95, 4.3, .24, .27, steel)
    m.box(-3.3, -12.8, ROOF+1.24, 2.4, 1.0, .9, "e4e4dc")
    # Slim antennas take the model to the highest survey return.
    for x, y, h in ((-5.1, 3.4, 1.83), (-4.9, 1.9, 1.35)):
        m.column(x, y, ROOF+5.7, .08, h, steel, 5)
        m.box(x, y, ROOF+5.7+h*.6, .8, .08, .08, steel)
    m.column(-3.4, 2.7, ROOF+5.7, .42, .6, "805b4c", 8)
    if m.detail:
        for x in (3.15, 4.25):
            m.column(x, -10.0, ROOF+2.25, .4, .1, "4a5355", 10)
        m.box(-3.9, -5.2, ROOF+.25, .22, 7.2, .2, steel)
        m.box(8.2, 16.4, ROOF+.2, .16, 7.4, .16, steel)
        m.box(3.98, 12.75, ROOF+.2, 8.5, .16, .16, steel)
        for x, y in ((-8.9, 17.9), (-2, 18.8), (4.4, 18.8), (11.2, 16.5), (-8.8, -2.6), (-8.8, -8.9)):
            m.column(x, y, ROOF, .2, .45, "77716a", 6)
        m.box(1.2, -5.2, ROOF+.3, 1.4, 1.1, .9, "cdd0ca")
        m.wall((-1.6, -1.5), (.2, -1.5)).panel(.9, ROOF+.1, 1.0, 2.1, "6a675f", .05)


def build(m):
    walls = shell(m)
    front(m)
    street(m)
    alleys(m, walls)
    rooftop(m)
