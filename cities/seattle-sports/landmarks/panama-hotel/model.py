"""Panama Hotel, 605 S Main Street, Seattle. Sabro Ozasa, 1910.

+Y is true north, toward S Main Street. Sixth Avenue S is on the west and
Nihonmachi Alley on the east. The real site falls about 5.5 m from its
northeast to its southwest corner. The map is flat here, so z = 0 is the mean
grade of the four corners (28.8 m NAVD 88) and the ground floor is adapted.
"""
from art import ashlar, brick, glass, metal, rectangle, warm, washed

PLACE = dict(
    name="Panama Hotel",
    at=[-122.32597910, 47.59986137],
    angle=0,
    group="attraction",
    view=[0, 0, 7.6, 19.35, 60, 146],
    detail=60,
    replace=[[-18.27, -9.15, 18.27, 9.15]],
)

W, D = 18.27, 9.15                 # half width and half depth of the lot
ROOF, PARAPET, SOUTH = 16.55, 17.6, 17.2
FLOORS = (4.3, 7.35, 10.4, 13.45)  # window sills, second to fifth floor
STEP = -1.35                       # the belt course steps up at the entrance

VENEER = brick("86453d")
COMMON = brick("a3604d")
BUFF = ashlar("bfa583")
STUCCO = "b5a483"
CAST = "bbaa8a"                    # 1964 marblecrete over the storefronts
SILL = "cbb594"
WOOD = "d8ccb2"
BLIND = "d5d2c6"
PANE = glass("38434b")
LAMP = warm("55534c")
SHOP = warm("4a453d")
DOOR = "80492b"
IRON = metal("26282b")
ALUMINUM = metal("a9adad")
COPING = metal("3b3a38")
MEMBRANE = "dcdcd6"
WELL = "b9b0a2"
TEAL = washed("2f8586")

NORTH_BAYS = [-16.4 + 3.645 * i for i in range(10)]
WEST_BAYS = (2.0, 4.95, 6.95, 10.2, 13.35, 16.3)    # from the north corner
EAST_BAYS = (1.95, 4.55, 6.75, 10.1, 13.35, 16.5)   # from the north corner
BACK = -D + .34                    # inner face of the south party wall
WEST_WELL = [(-8.4, BACK), (-5.0, BACK), (-5.0, 1.0), (-8.4, 1.0)]
EAST_WELL = [(4.8, BACK), (8.25, BACK), (8.25, .9), (6.2, .9), (6.2, -2.6), (4.8, -2.6)]


def grow(ring, k):
    """Offset an axis-aligned counterclockwise ring outward by k metres."""
    out = []
    for i, (x, y) in enumerate(ring):
        ax, ay = ring[i-1]
        bx, by = ring[(i+1) % len(ring)]
        # Outward normals of the two edges that meet here.
        nx = (y > ay) - (y < ay) + (by > y) - (by < y)
        ny = (ax > x) - (ax < x) + (x > bx) - (x < bx)
        out.append((x + k*nx, y + k*ny))
    return out


LIT = {0: ((1, 1), (4, 3), (6, 2), (8, 1), (2, 0), (3, 2), (9, 3)),      # north
       1: ((0, 1), (3, 2), (4, 0), (2, 3), (5, 1)),                      # west
       2: ((3, 1), (0, 3), (5, 2)),                                      # east
       3: ((0, 1), (2, 2)), 4: ((1, 0),), 5: ((1, 1),), 6: ((0, 2),)}    # wells


def occupied(face, bay, floor):
    return (bay, floor) in LIT.get(face, ())


def sash(m, w, s, z, lit, blind, style, width=1.12, h=1.7):
    """A one over one wooden sash in a brick opening."""
    w.panel(s, z, width, h, WOOD, .045)
    pane, inner = LAMP if lit else PANE, width - .2
    if m.detail:
        half = h/2 - .13
        w.panel(s, z + .09, inner, half, pane, .085)
        w.panel(s, z + h/2 + .04, inner, half, BLIND if blind and not lit else pane, .085)
        if style == "buff":
            w.box(s, z - .13, width + .24, .24, .13, SILL, .04)
            w.model.quad(w.pt(s - width/2 - .05, z + h, .07), w.pt(s + width/2 + .05, z + h, .07),
                         w.pt(s + width/2 + .22, z + h + .34, .07),
                         w.pt(s - width/2 - .22, z + h + .34, .07), BUFF)
            w.box(s, z + h - .02, .24, .2, .5, SILL, .05)
        elif style == "alley":
            w.box(s, z - .12, width + .16, .2, .12, "8a7663", .03)
            w.panel(s, z + h, width + .1, .2, "87493c", .05)
    else:
        w.panel(s, z + .1, inner, h - .2, pane, .1)
        if style == "buff":
            w.panel(s, z + h, width + .3, .36, BUFF, .06)


def shell(m, north, west, east):
    south = m.wall((-W, -D), (W, -D))
    for w, tint, top in ((north, VENEER, PARAPET), (west, VENEER, PARAPET),
                         (east, COMMON, PARAPET), (south, COMMON, SOUTH)):
        w.panel(w.length/2, 0, w.length, top, tint, 0)
    t = .34
    inner = [(-W + t, -D + t), (W - t, -D + t), (W - t, D - t), (-W + t, D - t)]
    # The wells and their curbs stop at the party wall, so they notch the roof.
    curbs = [[(x, max(y, BACK)) for x, y in grow(well, .32)] for well in (WEST_WELL, EAST_WELL)]
    notched = inner[:1]
    for c in curbs:
        notched += [c[0], *c[:1:-1], c[1]]
    m.cap(notched + inner[1:], ROOF, MEMBRANE)
    # Parapet: inner faces, then copings. The party wall is a little lower.
    for w in m.walls(inner[::-1]):
        if w.a[1] < 0 and w.b[1] < 0:
            stops = [-W + t, curbs[0][0][0], curbs[0][1][0], curbs[1][0][0], curbs[1][1][0], W - t]
            for a, b in zip(stops[::2], stops[1::2]):
                m.wall((b, BACK), (a, BACK)).panel((b - a)/2, ROOF, b - a, SOUTH - ROOF, MEMBRANE, 0)
        else:
            w.panel(w.length/2, ROOF, w.length, PARAPET - ROOF, MEMBRANE, 0)
    m.box(0, D - t/2 + .06, PARAPET, 2*W + .24, t + .14, .09, COPING)
    for side in (-1, 1):
        m.box(side*(W - t/2 + .05), -.17, PARAPET, t + .14, 2*D - t - .08, .09, COPING)
    m.box(0, -D + t/2, SOUTH, 2*W - 2*t, t, .06, COPING)
    # Two light wells bring daylight to the inner rooms.
    for k, (well, curb, floor) in enumerate(((WEST_WELL, curbs[0], 4.2), (EAST_WELL, curbs[1], 7.1))):
        for a, b in list(zip(curb, curb[1:] + curb[:1]))[1:]:
            m.quad((*a, ROOF), (*b, ROOF), (*b, 17.38), (*a, 17.38), MEMBRANE)
        m.cap([curb[0], well[0], *well[:0:-1], *curb[1:]], 17.38, "c9c8c0")
        for w in m.walls(well[::-1]):
            top = SOUTH if w.a[1] == w.b[1] == BACK else 17.38
            w.panel(w.length/2, floor, w.length, top - floor, WELL, 0)
        m.cap(well, floor, "8f8f8b")
        for j, w in enumerate(m.walls(well[::-1])):
            if w.length < 5:
                continue
            n = 3 if w.length > 8 else 2
            for f, z in enumerate(FLOORS[k:]):
                for i in range(n):
                    s = w.length*(i + .5)/n
                    sash(m, w, s, z, occupied(3 + j % 2 + 2*k, i, f), i % 2, "plain", .95, 1.5)


def quoins(m):
    """Projecting blocks of buff brick at the three street corners."""
    for x, y, bottom, dx, dy in ((-W, D, FLOORS[0] + .02, 1, -1),
                                 (W, D, FLOORS[1] + .02, -1, -1),
                                 (-W, -D, FLOORS[0] + .02, 1, 1)):
        top, n = 15.78, 0
        if not m.detail:
            if y > 0:
                m.box(x + dx*.36, y + .035, bottom, .84, .07, top - bottom, BUFF, bottom=False)
            if x < 0:
                m.box(x - .035, y + dy*.36, bottom, .07, .84, top - bottom, BUFF, bottom=False)
            continue
        course = (top - bottom)/round((top - bottom)/.52)
        while bottom + n*course < top - .1:
            long = .92 if n % 2 else .66
            z = bottom + n*course
            if y > 0:
                m.box(x + dx*(long/2 - .035), y + .03, z, long + .07, .1, course - .09, BUFF)
            if x < 0 or y > 0:
                m.box(x - dx*.03, y + dy*long/2, z, .1, long, course - .09, BUFF)
            n += 1


def trim(m, north, west):
    # Stucco stands where the sheet metal cornice was before 1964.
    north.box(W, 16.13, 2*W + .16, .16, 1.47, STUCCO, .02, top=False)
    west.box(D, 16.13, 2*D, .16, 1.47, STUCCO, .02, top=False)
    m.box(W + .02, D - .42, 16.13, .12, .8, 1.47, STUCCO)
    north.box(W, 15.86, 2*W + .1, .18, .13, BUFF, .02)
    west.box(D, 15.86, 2*D, .18, .13, BUFF, .02)
    # Belt course. Its step marks the change of grade beside the hotel door.
    west.box(D, 3.42, 2*D, .3, .74, CAST, .02)


def bars(w, s, z, width, h, n, tint=WOOD, out=.12):
    for i in range(n + 1):
        w.panel(s - width/2 + width*i/n, z, .055, h, tint, out)


def shopfront(m, w, a, b, sill, top, transom=None, door=None, bright=False):
    """Set a glazed bay between x = a and x = b on the north face."""
    s, width = W - (a + b)/2, b - a
    w.panel(s, 0, width + .16, top + .08, metal("55493c"), .13)
    paint = SHOP if bright else PANE
    door = (a + b)/2 if door is None else door
    head = transom or top
    # Glass on each side of the recessed door, over a marblecrete bulkhead.
    for p, q in ((a, door - .62), (door + .62, b)):
        if q - p < .4:
            continue
        c, wide = W - (p + q)/2, q - p
        w.panel(c, 0, wide - .02, sill, CAST, .17)
        w.panel(c, sill + .07, wide - .1, head - sill - .13, paint, .17)
        if m.detail:
            w.box(c, sill, wide, .12, .07, ALUMINUM, .17)
            if wide > 2.6:
                w.panel(c, sill + .07, .06, head - sill - .13, ALUMINUM, .2)
    c = W - door
    w.panel(c, 0, 1.0, 2.3, DOOR, .16)
    w.panel(c, .5, .62, 1.55, paint, .19)
    w.panel(c, 2.4, 1.0, head - 2.45, paint, .16)
    if transom:
        w.box(s, transom, width + .1, .14, .13, WOOD, .15)
        w.panel(s, transom + .15, width - .06, top - transom - .15, PANE, .17)
        if m.detail:
            bars(w, s, transom + .15, width - .1, top - transom - .15, round(width/.36), out=.2)


def street_level(m, north, west):
    # Marblecrete covers the whole front and turns the corner.
    lower, upper = W + STEP, W - STEP
    north.box(2*W - lower/2, 0, lower + .1, .2, 4.16, CAST, 0)
    north.box(upper/2, 0, upper, .2, 7.2, CAST, 0)
    if m.detail:
        north.box(2*W - lower/2, 3.42, lower + .1, .08, .1, SILL, .12)
        north.box(upper/2, 7.12, upper, .32, .11, SILL, 0)
        north.box(upper/2, 6.05, upper, .05, .06, "a89878", .11)
    west.box(1.72, 0, 3.44, .2, 3.42, CAST, 0)

    shopfront(m, north, -17.3, -12.6, .72, 3.12, 2.52)
    shopfront(m, north, -11.9, -7.2, .72, 3.0, bright=True)
    shopfront(m, north, -6.55, -2.15, .72, 3.0)
    shopfront(m, north, 1.95, 6.75, .95, 5.5, 3.85, bright=True)       # tea house
    shopfront(m, north, 7.45, 11.15, .95, 5.5, 3.95)
    shopfront(m, north, 13.35, 17.55, 1.3, 4.55, door=16.75)
    # 609 1/2, the narrow basement stair.
    s = W - 12.25
    north.panel(s, 0, 1.12, 3.6, metal("4b3a2d"), .13)
    north.panel(s, 0, .92, 2.35, DOOR, .16)
    north.panel(s, 2.48, .92, 1.0, PANE, .16)

    # 605 1/2, the hotel entrance: tall transom, teal canopy and blank blade sign.
    x = .15
    s = W - x
    north.panel(s, 0, 2.3, 5.4, metal("38352f"), .13)
    for side in (-.48, .48):
        north.panel(s + side, .05, .86, 2.42, DOOR, .16)
        north.panel(s + side, .5, .56, 1.75, SHOP, .19)
    north.panel(s, 3.32, 2.02, 1.95, warm("59776f"), .16)
    if m.detail:
        bars(north, s, 3.32, 2.02, 1.95, 4, metal("38352f"), .19)
        north.panel(s, 4.27, 2.02, .06, metal("38352f"), .19)
    n = 6 if m.detail else 3
    ring = [(x + 1.35 - 2.7*i/n, D + .12 + 1.15*(1 - (2*i/n - 1)**2)**.5) for i in range(n + 1)]
    m.prism(ring, 2.86, 3.08, TEAL, bottom=True)
    m.box(-1.02, D + 1.08, 4.62, .2, 1.7, 1.2, TEAL)
    if m.detail:
        for z in (4.57, 5.77):
            m.box(-1.02, D + 1.08, z, .27, 1.78, .1, metal("1f5c60"))
        for y in (.2, 1.96):
            m.box(-1.02, D + y, 4.67, .27, .07, 1.1, metal("1f5c60"))
        m.beam((-1.02, D + .05, 6.4), (-1.02, D + 1.6, 5.87), .03, IRON, 4)
    m.light(x, D + .9, 2.7, 3.6, "ffc887")
    m.light(4.35, D + .7, 2.2, 4.3, "ffc382")
    m.light(-9.55, D + .6, 1.7, 3.4, "ffc98f")

    # The corner shop looks onto Sixth Avenue too.
    west.panel(1.78, .72, 2.5, 2.5, metal("55493c"), .13)
    west.panel(1.78, .82, 2.36, 1.62, PANE, .16)
    west.panel(1.78, 2.54, 2.36, .6, PANE, .16)
    if m.detail:
        bars(west, 1.78, 2.54, 2.36, .6, 7, out=.19)
        west.box(1.78, .72, 2.6, .12, .08, ALUMINUM, .15)


def lower_sides(m, west, east):
    # Three small first floor openings, two basement openings and two doors.
    for s in (10.2, 13.25, 15.65):
        west.panel(s, 2.45, 1.0 if s < 15 else .72, .74, "5e332d", .03)
        west.panel(s, 2.52, .84 if s < 15 else .56, .6, PANE, .06)
    for s in (8.0, 11.75):
        west.panel(s, .12, 2.7, 1.0, "2c2b2b", .04)
        if m.detail:
            west.box(s, 1.12, 2.9, .12, .12, "5e332d", .02)
    for s, tint in ((15.2, IRON), (17.1, "453b36")):
        west.panel(s, 0, 1.1, 2.12, tint, .05)
        if m.detail:
            west.panel(s, 2.12, 1.36, .26, "6b342e", .05)
            west.box(s, 2.1, .2, .16, .34, "6b342e", .03)
    if m.detail:
        for i in range(5):
            west.panel(14.8 + i*.2, .05, .03, 2.0, "4b4f52", .08)
    for s in (1.8, 4.95, 8.2):     # below the three south bays
        east.panel(s, 4.95, .98, .8, PANE, .04)
        if m.detail:
            east.box(s, 4.85, 1.1, .16, .1, "8a7663", .03)
            east.panel(s, 5.75, 1.1, .18, "87493c", .05)
    east.panel(1.5, 0, .95, 2.1, "5c4a40", .05)
    east.panel(4.95, .35, 1.0, .65, "2c2b2b", .04)


def fire_escape(m, w, s, floors, foot, pipe):
    """Balconies stacked over the corridor window, with a stair between each."""
    left, right, deep = s - 1.25, s + 1.95, 1.05
    for i, sill in enumerate(floors):
        z = sill - .12
        w.box((left + right)/2, z, right - left, deep, .09, IRON, deep/2 + .1)
        # Handrails keep the outline of each balcony at every distance.
        corners = [(left, .1), (left, deep + .1), (right, deep + .1), (right, .1)]
        for h in (.95, .5) if m.detail else (.95,):
            for (a, p), (b, q) in zip(corners, corners[1:]):
                m.wire(w.pt(a, z + h, p), w.pt(b, z + h, q), .025, IRON)
        if m.detail:
            for a, p in corners[1:3]:
                m.wire(w.pt(a, z, p), w.pt(a, z + .97, p), .025, IRON)
            for k in range(1, 8):
                a = left + (right - left)*k/8
                m.wire(w.pt(a, z, deep + .1), w.pt(a, z + .95, deep + .1), .012, IRON)
            for a in (left + .15, right - .15):
                m.wire(w.pt(a, z - .7, .03), w.pt(a, z, deep), .03, IRON)
        if i:
            low = floors[i-1] - .03
            for out in (.45, .95) if m.detail else (.7,):
                m.beam(w.pt(right - .55, low, out), w.pt(left + .75, z, out), .05, IRON, 4)
            if m.detail:
                for k in range(1, 10):
                    t = k/10
                    a = right - .55 + (left + 1.3 - right)*t
                    m.wire(w.pt(a, low + (z - low)*t, .45), w.pt(a, low + (z - low)*t, .95), .03, IRON)
    bottom = floors[0] - .12
    m.beam(w.pt(left + .8, bottom, .7), w.pt(left - .5, foot, .7), .06, IRON, 4)
    for a in (s - .82, s - .42):
        m.wire(w.pt(a, floors[-1], .25), w.pt(a, 18.2, .25), .025, IRON)
    if m.detail:
        for k in range(12):
            z = floors[-1] + .3 + k*.38
            m.wire(w.pt(s - .82, z, .25), w.pt(s - .42, z, .25), .018, IRON)
    m.beam(w.pt(pipe, .2, .17), w.pt(pipe, 18.05, .17), .085, IRON, 6 if m.detail else 4)


def rooftop(m):
    # Curbed roof lights and vents follow the lidar returns.
    for x, y in ((-13.2, 6.9), (-4.6, 6.9), (4.45, 6.9), (13.2, 7.0)):
        m.box(x, y, ROOF, 1.25, 1.25, .5, "c3c4bf", bottom=False)
    for x, y in ((-13.2, .5), (-13.2, -5.8), (13.5, .2), (13.6, -6.3)):
        m.box(x, y, ROOF, 1.1, 1.1, .3, "c3c4bf", bottom=False)
    for x, y in ((-.2, 3.1), (.1, 1.0), (-10.5, -6.7)):    # stair skylights
        m.box(x, y, ROOF, 1.35, 1.35, .32, ALUMINUM, bottom=False)
        ring = rectangle(x, y, 1.2, 1.2)
        m.prism(ring, ROOF + .32, ROOF + .5, glass("8ea2a6"), roof=rectangle(x, y, .5, .5))
    # Brick stack and its metal flue, the highest point of the building.
    m.box(17.4, -8.4, ROOF, 1.55, 1.3, 1.85, COMMON, bottom=False)
    m.box(17.4, -8.4, 18.4, 1.65, 1.4, .12, COPING)
    n = 12 if m.detail else 6
    m.column(17.75, -8.6, 18.52, .27, 2.2, ALUMINUM, n)
    m.column(17.75, -8.6, 20.72, .42, .28, ALUMINUM, n)


def build(m):
    north = m.wall((W, D), (-W, D))
    west = m.wall((-W, D), (-W, -D))
    east = m.wall((W, -D), (W, D))
    shell(m, north, west, east)
    quoins(m)
    trim(m, north, west)
    street_level(m, north, west)
    lower_sides(m, west, east)
    for f, z in enumerate(FLOORS):
        for i, x in enumerate(NORTH_BAYS):
            if f == 0:
                if i > 4:
                    continue
                x -= .55 if i == 4 else 0      # the later window beside the step
            sash(m, north, W - x, z, occupied(0, i, f), (i + f) % 3, "buff")
        for i, s in enumerate(WEST_BAYS):
            sash(m, west, s, z, occupied(1, i, f), (i*2 + f) % 3, "buff")
        if f:
            for i, s in enumerate(EAST_BAYS):
                sash(m, east, 2*D - s, z, occupied(2, i, f), (i + f) % 3, "alley")
    fire_escape(m, west, WEST_BAYS[1], FLOORS, 1.5, 3.65)
    fire_escape(m, east, 2*D - EAST_BAYS[1], FLOORS[1:], 3.0, 2*D - 3.05)
    rooftop(m)
