"""Vincent Kling's cross-shaped granite office tower beside Philadelphia City Hall."""
from art import glass, metal, rectangle, warm

HALF, ARM = 24.98, 14.33   # parapet half-spans fitted to the roof returns


def cross(grow=0):
    a, b = HALF+grow, ARM+grow
    return [(-b, -a), (b, -a), (b, -b), (a, -b), (a, b), (b, b),
            (b, a), (-b, a), (-b, b), (-a, b), (-a, -b), (-b, -b)]


PLACE = dict(name="Municipal Services Building", at=[-75.1644051581, 39.9541282085], angle=-9.205,
             group="attraction", view=[0, 0, 39, 17.85, 58, -60], detail=70,
             replace=[cross(-.05)], lot=dict(ground=cross(1.15), surface="plaza"))

GRANITE = "cfccc4"
FRAME = "dedbd3"
SPANDREL = "aaa8a3"
PANEL = "b9b7b1"
SLOT = metal("4b4f52")
PANE = glass("37444d")
LOBBY = glass("33434b")
GRAVEL = "a19c90"
DARK = metal("3c4144")
STEEL = metal("8f8d84")
UNIT = metal("9aa1a3")

STOREY, FIRST = 3.81, 10.05
SOFFIT, ATTIC, SHOULDER = 8.35, 71.0, 78.55
DECK, TOP = 78.9, 80.2
PLANE, OUT = -.08, .22     # recessed spandrels, projecting window frames


def bays(length, first):
    """Window centers along a face. Side wings give up one bay to a pier."""
    if length > 20:
        step = length/16
        return [step*(i+.5) for i in range(16)], None
    step = length/6
    cells = [step*(i+.5) for i in range(6)]
    pier = cells.pop(2 if first else 3)
    return cells, pier


def faces(m, grow):
    """Each wall with its windows and pier, starting on the south front."""
    ring = cross(grow)
    for j, wall in enumerate(m.walls(ring)):
        # A wing starts at its outer corner when the previous wall is a front.
        front = wall.length > 20
        cells, pier = bays(wall.length, not front and j % 3 == 1)
        yield j, wall, cells, pier


def occupied(j, i, floor):
    """The same scattered rooms at both levels of detail."""
    n = (j*197 + i*61 + floor*113 + i*floor*29 + j*floor*17) % 101
    return n < 13


def shaft(m):
    core, out = cross(PLANE), cross(OUT)
    if m.detail:
        m.prism(core, FIRST-.45, ATTIC, SPANDREL, cap=False)
        for f in range(16):
            z = FIRST + f*STOREY
            m.sides(core, z-.12, out, z+.02, FRAME)
            m.sides(out, z+.02, out, z+2.78, FRAME)
            m.sides(out, z+2.78, core, z+3.3, FRAME)
    else:
        m.prism(out, FIRST-.45, ATTIC, FRAME, cap=False)
    for j, wall, cells, pier in faces(m, OUT):
        step = wall.length/(16 if pier is None else 6)
        for f in range(16):
            z = FIRST + f*STOREY
            if not m.detail:
                # Dark ribbon per storey, divided by the ribs below.
                wall.panel(wall.length/2, z+.22, wall.length-.36, 2.4, PANE, .03)
            for i, s in enumerate(cells):
                on = occupied(j, i, f)
                if m.detail or on:
                    tint = warm(("7b7264", "857965", "6f6a62")[(i+f) % 3]) if on else PANE
                    wall.panel(s, z+.22, 1.33, 2.4, tint, .05)
        if not m.detail:
            for k in range(1, 16 if pier is None else 6):
                wall.panel(k*step, FIRST, .43, ATTIC-FIRST, FRAME, .07)
        # A narrow dark joint separates every pair of window frames.
        for s, t in zip(cells, cells[1:]):
            if abs(t-s-step) < .01 and (cells.index(s) % 2 == (0 if pier is None or pier > wall.length/2 else 1)):
                continue
            if m.detail and abs(t-s-step) < .01:
                wall.panel((s+t)/2, FIRST-.3, .13, ATTIC-FIRST+3.1, SLOT, .1)
        if pier is not None:
            wall.box(pier, SOFFIT, step-.12, .5, ATTIC+3.6-SOFFIT, GRANITE, -.06)


def attic(m):
    """The windowless equipment storeys, kept in the rhythm of the offices."""
    out = cross(OUT)
    m.sides(cross(PLANE), ATTIC-.3, out, ATTIC, FRAME)
    m.sides(out, ATTIC, out, SHOULDER, FRAME)
    m.sides(out, SHOULDER, cross(), SHOULDER+.3, FRAME)
    for j, wall, cells, pier in faces(m, OUT):
        for s in cells:
            wall.panel(s, ATTIC+.35, 1.27, SHOULDER-ATTIC-.55, PANEL, .04)
            if m.detail:
                for z in (72.75, 74.2, 75.65, 77.1):
                    wall.panel(s, z, 1.27, .05, SPANDREL, .06)
    # Parapet with a real inner return above the gravel deck.
    ring, inner = cross(), cross(-.85)
    m.sides(ring, SHOULDER+.3, ring, TOP, GRANITE)
    m.cap(ring, TOP, FRAME, [inner[::-1]])
    m.sides(inner[::-1], DECK, inner[::-1], TOP, GRANITE)


def base(m):
    """Eight outer columns carry the overhang around a smaller glass lobby."""
    fascia = cross(-.04)
    m.sides(fascia, SOFFIT, fascia, FIRST-.45, GRANITE)
    m.cap([(x, y) for x, y in fascia][::-1], SOFFIT, SPANDREL)
    m.cap(cross(OUT)[::-1], FIRST-.45, SPANDREL)
    # Two shallow steps lie inside the shadow of the tower.
    for grow, z in ((-1.3, .0), (-1.75, .15)):
        ring = cross(grow)
        m.prism(ring, z, z+.15, "bbb8b0")
    room = [(-10.9, -19.2), (10.9, -19.2), (10.9, -10.9), (19.2, -10.9), (19.2, 10.9), (10.9, 10.9),
            (10.9, 19.2), (-10.9, 19.2), (-10.9, 10.9), (-19.2, 10.9), (-19.2, -10.9), (-10.9, -10.9)]
    m.prism(room, .3, SOFFIT, LOBBY, cap=False)
    for j, wall in enumerate(m.walls(room)):
        n = 8 if wall.length > 12 else 3
        step = wall.length/n
        for i in range(n):
            s = (i+.5)*step
            if (i*5+j*3) % 7 in (1, 4):
                wall.panel(s, 1.0, step-.25, 5.9, warm("8a7d68"), .05)
            if m.detail:
                wall.box(s-step/2, .3, .16, .22, SOFFIT-.3, STEEL, .06)
        if m.detail:
            wall.panel(wall.length/2, 7.15, wall.length, .16, STEEL, .1)
            wall.panel(wall.length/2, .3, wall.length, .45, DARK, .09)
        elif n == 8:
            for i in (2, 4, 6):
                wall.panel(i*step, .3, .2, SOFFIT-.3, STEEL, .08)
        if j == 0:
            # Blank portal over the south doors.
            wall.box(wall.length/2, 3.0, 8.0, .7, .55, GRANITE, .3)
            wall.panel(wall.length/2, .3, 7.4, 2.7, DARK, .12)
            if m.detail:
                for i in range(7):
                    wall.box(wall.length/2-3.6+i*1.2, .3, .1, .16, 2.7, STEEL, .2)
    # Columns stand under the granite piers and flare into the soffit.
    c = 20.5
    for sx in (-1, 1):
        for sy in (-1, 1):
            for x, y in ((sx*c, sy*13.55), (sx*13.55, sy*c)):
                m.box(x, y, .3, 1.55, 1.55, SOFFIT-1.75, GRANITE, top=False, bottom=False)
                low, high = rectangle(x, y, 1.55, 1.55), rectangle(x, y, 3.3, 1.7)
                if abs(y) > abs(x):
                    high = rectangle(x, y, 1.7, 3.3)
                m.sides(low, SOFFIT-1.45, high, SOFFIT, GRANITE)
    for x, y in ((0, -21.8), (0, 21.8), (-21.8, 0), (21.8, 0)):
        m.light(x, y, .4, 8.5, "ffd6a0")


def pit(m, x0, y0, x1, y1, floor, tint):
    ring = [(x0, y0), (x0, y1), (x1, y1), (x1, y0)]
    m.sides(ring, floor, ring, DECK, SPANDREL)
    m.cap(ring[::-1], floor, tint)
    return ring


def roof(m):
    holes = [pit(m, -9.3, 10.3, 9.4, 23.9, 72.2, "8c887e"),
             pit(m, -13.1, 14.3, -9.6, 23.9, 76.5, "77736b"),
             pit(m, -13.0, -13.0, -9.6, -9.4, 72.1, DARK),
             pit(m, -5.0, -13.0, 4.9, -10.1, 76.1, DARK),
             pit(m, 9.6, -13.0, 13.0, -9.4, 72.1, DARK)]
    m.cap(cross(-.85), DECK, GRAVEL, holes)
    # Open steel over the north and west edges of the equipment court.
    for x in (-9.3, -6.2, -3.1, 0, 3.1, 6.2, 9.3):
        m.box(x, 22.15, DECK-.32, .24, 3.5, .3, STEEL, bottom=False)
    m.box(0, 20.4, DECK-.38, 18.6, .32, .4, STEEL)
    for y in (16.7, 19.1, 21.5):
        m.box(-11.35, y, DECK-.32, 3.5, .24, .3, STEEL, bottom=False)
    for x, y in ((-3.6, 15.6), (2.9, 15.0)):
        m.box(x, y, 72.2, 1.7, 1.5, 1.7, UNIT, bottom=False)
    # Pale curbs mark the three southern shafts in the overhead view.
    for x0, y0, x1, y1 in ((-13.0, -13.0, -9.6, -9.4), (-5.0, -13.0, 4.9, -10.1), (9.6, -13.0, 13.0, -9.4)):
        outer = [(x0-.4, y0-.35), (x1+.4, y0-.35), (x1+.4, y1+.4), (x0-.4, y1+.4)]
        hole = [(x0, y0), (x0, y1), (x1, y1), (x1, y0)]
        m.sides(outer, DECK, outer, DECK+.2, FRAME)
        m.cap(outer, DECK+.2, FRAME, [hole])
        if m.detail:
            for i in range(1, 4):
                m.box(x0+(x1-x0)*i/4, (y0+y1)/2, DECK-.12, .12, y1-y0, .12, STEEL, bottom=False)
    if m.detail:
        # Flush paver lines divide the gravel field.
        m.box(0, 5.0, DECK, 47.6, .5, .04, "bbb6aa", bottom=False)
    for x, y, w, d, top in ((-4.9, 2.7, 2.9, 1.3, 81.55), (9.3, 3.0, 2.9, 1.3, 81.6),
                            (6.9, -4.8, 2.6, 1.4, 81.4), (-9.0, -13.95, 1.8, .7, 81.4)):
        m.box(x, y, DECK, w, d, top-DECK-.45, UNIT, bottom=False)
        m.column(x+.45, y, top-.45, .48, .45, DARK, 8)
        if m.detail:
            m.box(x-w*.72, y, DECK, .7, .7, .8, metal("8a5b49"), bottom=False)
    # Antenna frame on the southeast arm, the highest surveyed equipment.
    for x in (14.0, 17.2, 20.4):
        m.box(x, -12.35, DECK, .2, .2, 4.05, DARK, bottom=False)
        m.beam((x, -8.2, DECK), (x, -12.3, 81.9), .09, DARK, 4)
    m.box(17.2, -12.35, 81.9, 6.9, .22, .2, DARK)
    m.box(17.2, -12.35, 82.8, 6.9, .22, .2, DARK)
    if m.detail:
        for i in range(8):
            m.box(14.4+i*.8, -12.52, 81.35, .36, .16, 1.55, "d8d8d2")
        for y in (-8.2, -9.6, -11):
            m.box(17.2, y, 79.35, 6.9, .14, .14, DARK)
            for i in range(6):
                m.box(14.7+i, y, 79.5, .62, .4, .3, UNIT, bottom=False)
    # Corner masts and the small dish seen from above.
    for x, y, top in ((20.6, 10.3, 82.55), (-21.6, 11.9, 81.3)):
        m.column(x, y, DECK, .16, top-DECK, DARK, 5)
        if m.detail:
            for dx, dy in ((-.9, -.7), (.9, -.7), (0, 1)):
                m.beam((x+dx, y+dy, DECK), (x, y, top-.8), .06, DARK, 4)
    m.column(.9, -15.3, DECK, .14, 2.85, DARK, 5)
    m.dome(.9, -15.3, 81.75, .62, .8, "eceae4", 8, 3)


def build(m):
    base(m)
    shaft(m)
    attic(m)
    roof(m)
