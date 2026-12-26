"""Stanley Mosk Courthouse, between Hill Street and Grand Avenue.

+X runs down the long axis toward Hill Street and -Y faces First Street.
Heights count from the Hill Street sidewalk. The granite base sits at map
level on both ends because the lot is drawn flat.
"""
from art import ashlar, ceramic, glass, metal, pavers, rectangle, turf, warm, water


HALF = 19.65            # half width of the tall bar
WEST, MID, EAST = -103.4, -8.95, 102.8
BASE = 7.6              # top of the granite
SIDE = 42.5             # outer wall of the low side wings
OUTLINE = [(-110, -20.4), (-90.8, -20.4), (-90.8, -44.6), (88.2, -44.6),
           (88.2, -27.4), (107.8, -27.4), (107.8, 27.4), (88.2, 27.4),
           (88.2, 44.6), (-90.8, 44.6), (-90.8, 20.4), (-110, 20.4)]

PLACE = dict(name="Stanley Mosk Courthouse", at=[-118.24722749, 34.05549146],
             group="attraction", angle=-37.75, view=[0, 0, 17, 17.55, 57, 12],
             detail=170, replace=[OUTLINE],
             lot=dict(surface="plaza",
                      # The corner notch keeps clear of the garage ramp off Grand.
                      ground=[[-112, -46], [112, -46], [112, 46], [-93, 46], [-93, 30], [-112, 30]]))

TILE = "ebe3d3"
SMOOTH = "e4dccb"
TRIM = "cfc6b4"
JOINT = "d3cab9"
GRANITE = "80655c"
LEDGE = "92786d"
COPING = metal("6d6860")
WHITE = "dad9d3"
TAN = "cfc0a2"
PANE = glass("35434a")
VOID = "38393a"
BRONZE = metal("8a7447")
GREY = "a9aaa6"


def slab(m, x0, x1, y0, y1, z, top, paint, cap=None):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, paint, top=cap, bottom=False)


def occupied(*key):
    """The same few rooms are lit in both detail levels."""
    n = 17
    for k in key:
        n = (n*31+k*7+5) % 997
    return n % 13 < 2


class Side:
    """One long wall, addressed by the model's own X."""
    def __init__(self, m, sign, y, x0, x1):
        self.m, self.sign = m, sign
        a, b = (x0, sign*y), (x1, sign*y)
        self.wall = m.wall(a, b) if sign < 0 else m.wall(b, a)
        self.at = (lambda x: x-x0) if sign < 0 else (lambda x: x1-x)

    def panel(self, x, z, w, h, paint, out=.06):
        self.wall.panel(self.at(x), z, w, h, paint, out)

    def box(self, x, z, w, depth, h, paint, out=0, top=None):
        self.wall.box(self.at(x), z, w, depth, h, paint, out, top)

    def strip(self, x, z, w, h, *key):
        """Four panes in a plain stone frame."""
        if self.m.detail:
            self.panel(x, z-.22, w+.7, h+.5, TRIM, .05)
            self.box(x, z-.3, w+.8, .5, .22, SMOOTH, .15)
        self.panel(x, z, w, h, PANE, .1)
        for i in range(4):
            if occupied(*key, i):
                self.panel(x+(i-1.5)*w/4, z+.08, w/4-.16, h-.16, warm("9d9584"), .15)
        if self.m.detail:
            for i in range(1, 6):
                self.panel(x+(i-3)*w/6, z, .11, h, COPING, .19)

    def loggia(self, x0, x1, floor, canopy, bay, first):
        """Projecting balcony and thin hood with a shaded gallery between."""
        x, w = (x0+x1)/2, x1-x0
        self.panel(x, floor, w-.8, canopy-floor, VOID, .08)
        self.box(x, floor-2.5, w, 1.35, 2.5, SMOOTH, .675)
        self.box(x, canopy-.32, w+1.2, 1.5, .32, COPING, .75)
        for t in (x0+.35, x1-.35):
            self.box(t, floor, .7, .95, canopy-floor-.32, SMOOTH, .475, False)
        c = first
        while c < x1-1.5:
            if c > x0+1.5:
                self.box(c, floor, .75, .7, canopy-floor-.32, TRIM, .45, False)
            c += bay


def coping(m, x0, x1, half, z, h=.7):
    """Dark roof edge, open in the middle so the roof stays visible."""
    t = .55
    for y in (-half, half):
        slab(m, x0-.3, x1+.3, y-t/2, y+t/2, z, z+h, COPING)
    for x in (x0, x1):
        slab(m, x-t/2, x+t/2, -half+t/2, half-t/2, z, z+h, COPING)


def tall_bar(m):
    slab(m, WEST, MID, -HALF, HALF, 0, 42.4, TILE, WHITE)
    slab(m, MID, EAST, -HALF, HALF, 0, 31.7, TILE, WHITE)
    coping(m, WEST, MID, HALF+.05, 42.4, 1.05)
    coping(m, MID+.4, EAST, HALF+.05, 31.7)
    # Stepped roofs, the high plant room and its open wells.
    slab(m, -100, -78.8, -13.7, 13.8, 42.4, 45.9, SMOOTH, WHITE)
    for x0, x1 in ((-78.8, -58.5), (-40, -18.3)):
        slab(m, x0, x1, -11.9, 11.9, 42.4, 53.2, SMOOTH, GREY)
    slab(m, -58.5, -40, -11.9, 11.9, 42.4, 47.5, SMOOTH, WHITE)
    for y in (-11.65, 11.65):
        slab(m, -58.5, -40, y-.25, y+.25, 47.5, 53.2, SMOOTH)
        slab(m, -18.3, -9.2, y-.25, y+.25, 31.7, 53.2, SMOOTH)
    slab(m, -9.7, -9.2, -11.4, 11.4, 31.7, 53.2, SMOOTH)
    slab(m, -18.3, -9.7, -11.4, 11.4, 42.4, 42.65, GREY)
    for y in (-3.6, 4.1):
        slab(m, -18.3, -9.7, y-.2, y+.2, 42.65, 53.1, SMOOTH)
    # Cooling plant along the First Street side of the well.
    slab(m, -48.8, -40.8, -10.6, -5.6, 47.5, 51.6, metal("aeb0ac"))
    slab(m, -57.6, -53.6, -10.4, -5.2, 47.5, 50.7, metal("9da19e"))
    # Long central plant spine of the lower half, ending in a broad box.
    slab(m, -9.2, 77.5, -4.3, 4.1, 31.7, 37.4, SMOOTH, WHITE)
    slab(m, 77.5, 97.8, -11.9, 11.7, 31.7, 37.4, SMOOTH, GREY)
    for x0, z, step, size in ((-76.2, 53.2, 7.6, 4.4), (-36.8, 53.2, 7.6, 4.4), (81, 37.4, 6.6, 3.7)):
        for i in range(3):
            for y in (-7, 0, 7):
                if m.detail:
                    m.box(x0+i*step, y, z, size, 3.8, .3, metal("858985"), bottom=False)
                else:
                    m.cap(rectangle(x0+i*step, y, size, 3.8), z+.3, metal("858985"))
    if m.detail:
        # Large panel joints on the two blank end walls.
        for x, top in ((WEST-.03, 42.4), (EAST+.03, 31.7)):
            rows = round((top-BASE)/2.2)
            for i in range(1, rows):
                z = BASE+(top-BASE)*i/rows
                m.wire((x, -HALF, z), (x, HALF, z), .03, JOINT)
            for i in range(1, 16):
                y = -HALF+2*HALF*i/16
                m.wire((x, y, BASE), (x, y, top), .022, JOINT)
        for i in range(11):
            m.box(-3+i*7.2, -9.6, 31.7, 1.7, 1.4, .9, metal("9da19e"), bottom=False)
        for y in (-11.8, 11.8):
            for z in (53.75, 54.2):
                m.wire((-78.6, y, z), (-18.5, y, z), .035, COPING)

    for j, sign in enumerate((-1, 1)):
        west = Side(m, sign, HALF, WEST, MID)
        west.loggia(-87.7, -30, 37, 40.2, 9.6, -78.1)
        for i in range(6):
            west.strip(-82.9+i*9.6, 31.5, 5.8, 1.75, j, 1, i)
        for x in (-95.6, -20.6):
            for z in (31.6, 36.9):
                west.panel(x, z, 1.7, 1.9, PANE, .1)
        east = Side(m, sign, HALF, MID, EAST)
        east.loggia(-8.4, 76.4, 21.4, 24.35, 9.75, 1.6)
        for i in range(9):
            x = -3.4+i*9.75
            east.strip(x, 28.0, 6.1, 1.75, j, 2, i)
            if i < 8:
                east.strip(x, 15.4, 6.1, 1.7, j, 3, i)
        for x in (86, 95.5):
            for z in (15.5, 22.4, 28.1):
                east.panel(x, z, 1.7, 1.8, PANE, .1)


def side_wing(m, sign, x0, x1, flat, eave, ridge):
    """Blank stone wing with the shallow gable set out from the tall bar."""
    ys = sorted((sign*(HALF+.02), sign*SIDE))
    slab(m, x0, x1, *ys, 0, flat, TILE, TAN)
    a, r, b = sign*26.9, sign*34.4, sign*SIDE
    if sign < 0:
        a, b = b, a
    for x, flip in ((x0, True), (x1, False)):
        ring = [(x, a, flat), (x, b, flat), (x, b, eave), (x, r, ridge), (x, a, eave)]
        if flip:
            ring = ring[::-1]
        for i in range(1, 4):
            m.tri(ring[0], ring[i], ring[i+1], SMOOTH)
    m.quad((x0, a, flat), (x1, a, flat), (x1, a, eave), (x0, a, eave), COPING)
    m.quad((x1, b, flat), (x0, b, flat), (x0, b, eave), (x1, b, eave), COPING)
    m.quad((x0, a, eave), (x1, a, eave), (x1, r, ridge), (x0, r, ridge), TAN)
    m.quad((x0, r, ridge), (x1, r, ridge), (x1, b, eave), (x0, b, eave), TAN)


def wings(m):
    for j, sign in enumerate((-1, 1)):
        def band(x0, x1, y0, y1, z, top, paint, cap=None):
            slab(m, x0, x1, *sorted((sign*y0, sign*y1)), z, top, paint, cap)

        side_wing(m, sign, -88.7, -28.9, 26.8, 27.6, 28.95)
        side_wing(m, sign, 28.4, 88.2, 12.2, 13.05, 14.35)
        # The terrace ledge around the west wing, then granite at the street.
        band(-90.8, -26.6, SIDE, 44.6, 0, BASE, GRANITE, LEDGE)
        band(-90.8, -26.6, SIDE, 44.4, BASE, 17, TILE, LEDGE)
        band(-28.9, -26.6, HALF, SIDE, 0, 17, TILE, LEDGE)
        band(-90.8, -88.7, HALF, SIDE, 0, BASE, GRANITE, LEDGE)
        # Four sides of a planted light court link the two wings.
        band(-26.6, -20.3, HALF, 42.3, 0, 12.2, TILE, TAN)
        band(-20.3, 28.4, HALF, 26, 0, 12.2, TILE, TAN)
        band(-20.3, 28.4, 37.3, 42.3, 0, 12.8, TILE, TAN)
        band(-20.3, 28.4, 26, 37.3, 0, 7.1, TRIM, turf("71865a"))
        for i in range(5):
            m.tree(-14.5+i*9.3, sign*31.6, 7.1, 5.2+(i*3+j) % 3)
        band(-26.6, 88.4, 42.3, 42.9, 0, BASE, GRANITE, LEDGE)

        face = Side(m, sign, SIDE, -88.7, -28.9)
        for i in range(5):
            face.strip(-79.9+i*10.1, 17.5, 6.2, 1.85, j, 4, i)
        for x in (-85.2, -32.3):
            if m.detail:
                face.panel(x, 21.2, 3, 3, TRIM, .05)
            face.panel(x, 21.6, 2.2, 2.2, PANE, .1)
        link = Side(m, sign, 42.3, -26.6, 28.4)
        for i in range(5):
            link.strip(-19.5+i*10.1, 9.1, 6.2, 1.8, j, 5, i)
        east = Side(m, sign, SIDE, 28.4, 88.2)
        for i in range(5):
            east.strip(38.1+i*10.1, 8.4, 6.2, 1.85, j, 6, i)
        street = Side(m, sign, 44.6, -90.8, -26.6)
        if sign < 0:    # vehicle opening on First Street
            street.panel(-55, .05, 15.5, 4.3, VOID, .06)
            street.box(-55, 4.35, 16.6, .6, .5, LEDGE, .3)
        low = Side(m, sign, 42.9, -26.6, 88.4)
        low.panel(7, .05, 5.2, 3.6, VOID, .06)
        low.box(7, 3.65, 6.4, 1, .4, LEDGE, .5)


def entrance(m, sign, wall, front, half, opening, floor):
    """A granite block with one wide, recessed and glazed bay."""
    def part(a, b, y0, y1, z, top, paint, cap=None):
        slab(m, *sorted((sign*a, sign*b)), y0, y1, z, top, paint, cap)

    for y0, y1 in ((-half, -opening), (opening, half)):
        part(wall, front, y0, y1, 0, BASE, GRANITE, LEDGE)
    part(wall, front, -opening, opening, floor+4.9, BASE, GRANITE, LEDGE)
    part(wall, front, -opening, opening, 0, floor, pavers("a9a29a"))
    m.quad(*[(sign*(wall+.4), y, z) for y, z in
             ((-sign*opening, floor), (sign*opening, floor), (sign*opening, floor+4.9), (-sign*opening, floor+4.9))],
           glass("2c3639"))
    glazing = m.wall((sign*(wall+.4), -sign*opening), (sign*(wall+.4), sign*opening))
    n = 8
    w = 2*opening/n
    for i in range(n):
        if i in (1, 3, 4, 6):
            glazing.panel((i+.5)*w, floor+.12, w-.24, 2.35, warm("7b7362"), .06)
        elif m.detail:
            glazing.panel((i+.5)*w, floor+2.75, w-.24, 2, PANE, .06)
    if m.detail:
        for i in range(n+1):
            glazing.box(min(max(i*w, .08), 2*opening-.08), floor, .16, .22, 4.9, BRONZE, .11, False)
        glazing.box(opening, floor+2.55, 2*opening, .24, .17, BRONZE, .12)
        # Thin cornice line where the granite meets the stone face.
        part(front, front+.18, -half, half, BASE-1.05, BASE-.85, LEDGE)
    for y in (-opening-1.4, opening+1.4):
        m.box(sign*(front+.45), y, 3, .55, .55, 1.9, BRONZE)
        m.light(sign*(front+1.2), y, 3.4, 6, "ffcf90")
    m.light(sign*(front-1.5), 0, floor+4.2, 11, "ffd9a6")


def grounds(m):
    entrance(m, -1, -WEST, 110, 20.4, 9.2, .14)
    entrance(m, 1, EAST, 107.8, 27.4, 9.4, 1.3)
    # The Hill Street block turns the corners back to the low wings.
    for sign in (-1, 1):
        slab(m, 88.4, EAST, *sorted((sign*HALF, sign*27.4)), 0, BASE, GRANITE, LEDGE)
    for i in range(4):
        x = 107.8+i*.62
        slab(m, x, x+.62, -11.4, 11.4, 0, 1.3-(i+1)*.27, pavers("a9a29a"))
    if m.detail:
        for y in (-6, 0, 6):
            m.wire((107.9, y, 2.2), (110.3, y, 1), .035, BRONZE)
    for y0, y1 in ((-13, -11.4), (11.4, 13)):
        slab(m, 107.8, 110.6, y0, y1, 0, 1.7, GRANITE, LEDGE)
    # Round pool at First and Hill.
    n = 24 if m.detail else 12
    m.column(99, -34.6, 0, 3.6, .65, TRIM, n)
    m.column(99, -34.6, .65, 3.1, .06, water("4d8790"), n)
    m.column(99, -34.6, .7, .8, .55, TRIM, 10)
    # Plain pole beside the Grand Avenue doors.
    m.column(-108.6, -24.6, 0, 1.1, 1.3, GRANITE, 10)
    m.column(-108.6, -24.6, 1.3, .2, 19.6, metal("e4dfd0"), 8, .11)
    m.dome(-108.6, -24.6, 20.8, .32, .5, BRONZE, 8, 3)
    # Broad figs at the Grand corners and smaller trees along the frontage.
    for sign in (-1, 1):
        m.tree(-98.5, sign*26.4 if sign > 0 else -33, 0, 19.5)
        if sign < 0:
            m.tree(-97, -41, 0, 15)
        for x, y, h in ((92.5, 33, 7.5), (92.6, 41, 8.5), (106, 40.5, 6.5)):
            if sign > 0 or x < 100:
                m.tree(x, sign*y, 0, h)


def build(m):
    tall_bar(m)
    wings(m)
    grounds(m)
