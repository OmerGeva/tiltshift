"""CCSF Chinatown/North Beach Center, 808 Kearny Street. Metres. See source.json.

Local +X runs east along Washington Street, +Y runs north along Kearny Street.
Z is measured from the map terrain at the anchor, 10.29 m in the survey datum.
"""
from art import edges, glass, metal, warm, window

PLACE = dict(name="CCSF Chinatown/North Beach Center", at=[-122.4046874, 37.7956016], angle=8.5,
             group="building", order=95, view=[0, -2, 30, 18.55, 56, 40], detail=62,
             replace=[[[-20.6, -13.8], [20.4, -13.8], [20.4, 13.0], [-20.6, 13.0]]])

DECK = 15.4                 # terrace on the podium
BASE = 19.7                 # underside of the tower screen
PITCH = 3.97
FLOORS = 10
ROOF = 59.6
SCREEN = 61.7
CROWN = 65.8

BUFF = "cfb59c"
JOINT = "b0967f"
PANE = glass("405a66")
DEEP = glass("2f414b")
CLERESTORY = glass("5f7075")
ROOM = window("a08c68")
LOUVRE = "757b81"
SPANDREL = "565d64"
FRAME = metal("4a5157")
FASCIA = "5e656c"
CONCRETE = "aaa9a3"
MEMBRANE = "d3d5d2"
GRAVEL = "b3b3ad"
UNIT = metal("aab0b1")
STONE = "b49f86"

# Tower outline, counterclockwise from the south-west corner.
BODY = [(-15.72, -14.6), (7.6, -14.35), (18.75, -12.45), (18.75, -3.7), (18.35, -3.7),
        (18.35, .3), (19.5, .3), (19.5, 11.55), (-15.6, 11.2), (-15.6, 10.65),
        (-17.53, 10.65), (-17.5, 2.75), (-16.95, 2.75), (-16.95, -4.7), (-15.72, -4.7)]

# Occupied rooms as (floor, bay). Both levels of detail share them.
SOUTH_LIT = {(0, 2), (0, 3), (0, 8), (1, 6), (2, 1), (2, 9), (2, 10), (3, 4), (3, 5), (4, 0),
             (4, 11), (5, 7), (6, 2), (6, 3), (7, 9), (7, 12), (8, 5), (9, 1), (9, 8)}
NORTH_LIT = {(1, 0), (2, 3), (3, 1), (5, 0), (6, 3), (7, 2), (8, 1), (4, 3)}
PODIUM_LIT = {(0, 1), (0, 2), (0, 7), (1, 4), (1, 5), (1, 9)}


def slope(y):
    """Top of the tilted canopy, falling to the north."""
    return 64.66-(y+5)*.111


def tilted(m, ring, thick, top, under, rim):
    """One convex canopy plate with its edges, all following the slope."""
    n = len(ring)
    for i in range(1, n-1):
        a, b, c = ring[0], ring[i], ring[i+1]
        m.tri(*[(*p, slope(p[1])) for p in (a, b, c)], top)
        m.tri(*[(*p, slope(p[1])-thick) for p in (a, c, b)], under)
    for i, (a, b) in enumerate(edges(ring)):
        if i in rim:
            m.quad((*a, slope(a[1])-thick), (*b, slope(b[1])-thick),
                   (*b, slope(b[1])), (*a, slope(a[1])), FASCIA)


def basin(m, x0, y0, x1, y1, z, floor, top, paint, wide=.3, deck=GRAVEL):
    """A parapet around a lower roof."""
    out = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    inn = [(x0+wide, y0+wide), (x1-wide, y0+wide), (x1-wide, y1-wide), (x0+wide, y1-wide)]
    m.sides(out, z, out, top, paint)
    m.sides(inn[::-1], floor, inn[::-1], top, paint)
    m.cap(out, top, metal("8f9496"), [inn[::-1]])
    m.cap(inn, floor, deck)


def slat(m, wall, s, z, w, h, out, deep=.2, paint=LOUVRE):
    """A louvre blade without its hidden back and ends."""
    a, b = s-w/2, s+w/2
    wall.panel(s, z, w, h, paint, out)
    m.quad(wall.pt(a, z+h, out), wall.pt(b, z+h, out),
           wall.pt(b, z+h, out-deep), wall.pt(a, z+h, out-deep), paint)
    m.quad(wall.pt(a, z, out-deep), wall.pt(b, z, out-deep),
           wall.pt(b, z, out), wall.pt(a, z, out), paint)


def shell(m):
    m.sides(BODY, BASE, BODY, ROOF, BUFF)
    m.cap(BODY, ROOF, GRAVEL)
    # The storey above the terrace steps back behind round columns.
    low = [(-14.9, -13.3), (7.4, -13.0), (18.0, -11.3)]+BODY[3:14]+[(-14.9, -4.7)]
    m.sides(low, DECK-.3, low, BASE, BUFF)
    m.cap(BODY[::-1], BASE, metal("8d8c86"))
    # Party walls behind the neighbours carry down to the ground.
    rear = [(20.7, -16.9), (20.7, 12.3), (19.5, 12.3), (19.5, 11.55), (-15.6, 11.2),
            (-15.6, 10.65), (-17.53, 10.65), (-17.5, 2.75)]
    for a, b in zip(rear, rear[1:]):
        m.quad((*a, -2.5), (*b, -2.5), (*b, DECK), (*a, DECK), BUFF)


def joints(m, wall, a, b, lo, hi, posts=()):
    """Panel joints. A shallow dark line at each floor and between panels."""
    if not m.detail:
        return
    z = BASE
    while z > lo+1:
        z -= PITCH
    while z < hi-.5:
        if z > lo+.3:
            wall.panel((a+b)/2, z, b-a, .09, JOINT, .025)
        z += PITCH
    for s in posts:
        wall.panel(s, lo, .08, hi-lo, JOINT, .02)


def screens(m):
    """The louvred screen to Washington Street, bent toward its east end."""
    plan = [(-15.95, -11.85), (-15.95, -15.5), (7.5, -15.25), (7.5, -14.95), (19.35, -13.15)]
    parts = [(plan[0], plan[1], 2), (plan[1], plan[2], 9), (plan[3], plan[4], 5)]
    for part, (a, b, n) in enumerate(parts):
        wall = m.wall(a, b)
        size, mid = wall.length, wall.length/2
        for f in range(FLOORS):
            z = BASE+f*PITCH
            if m.detail:
                for dz, h in ((0, .3), (.48, .13), (.79, .13), (1.1, .13), (2.55, .13),
                              (2.88, .13), (3.21, .13), (3.54, .13)):
                    slat(m, wall, mid, z+dz, size, h, 0)
            else:
                wall.panel(mid, z, size, 1.0, LOUVRE, 0)
                wall.panel(mid, z+2.75, size, .75, LOUVRE, 0)
        top = BASE+FLOORS*PITCH
        for dz in ((0, .55, 1.1, 1.7) if m.detail else (0, 1.5)):
            slat(m, wall, mid, top+dz, size, .3 if not dz or dz > 1.4 else .13, 0)
        if m.detail:
            for i in range(n+1):
                s = min(max(size*i/n, .06), size-.06)
                wall.box(s, BASE, .11, .16, SCREEN-BASE, SPANDREL, .05)
    # Closing cheek where the two planes step.
    m.quad((7.5, -15.25, BASE), (7.5, -14.95, BASE), (7.5, -14.95, SCREEN),
           (7.5, -15.25, SCREEN), SPANDREL)


def south(m):
    """Glass behind the screen, with a lit room here and there."""
    bays = 0
    for a, b, n in ((BODY[0], BODY[1], 9), (BODY[1], BODY[2], 4)):
        wall = m.wall(a, b)
        step = wall.length/n
        for f in range(FLOORS):
            z = BASE+f*PITCH
            wall.panel(wall.length/2, z, wall.length, 1.0, SPANDREL, .04)
            wall.panel(wall.length/2, z+1.0, wall.length, PITCH-1.0, PANE, .04)
            for i in range(n):
                s = (i+.5)*step
                if (f, bays+i) in SOUTH_LIT:
                    wall.panel(s, z+1.08, step-.3, 1.85, ROOM, .08)
            if m.detail:
                for i in range(n):
                    wall.panel(i*step+.08, z+1.0, .12, PITCH-1.0, FRAME, .1)
        bays += n
    # The glass turns the corner behind the short Kearny Street return.
    corner = m.wall((-15.72, -11.85), (-15.72, -14.6))
    for f in range(FLOORS):
        z = BASE+f*PITCH
        corner.panel(1.375, z, 2.75, 1.0, SPANDREL, .04)
        corner.panel(1.375, z+1.0, 2.75, PITCH-1.0, PANE, .04)
    for a, b, n in (((-14.9, -13.3), (7.4, -13.0), 7), ((7.4, -13.0), (18.0, -11.3), 4)):
        wall = m.wall(a, b)
        step = wall.length/n
        wall.panel(wall.length/2, DECK, wall.length, BASE-DECK, PANE, .04)
        for i in range(n):
            if (n, i) in {(7, 1), (7, 4), (4, 2)}:
                wall.panel((i+.5)*step, DECK+.3, step-.3, 2.8, ROOM, .08)
            if m.detail:
                wall.panel((i+.02)*step+.05, DECK, .12, BASE-DECK, FRAME, .1)
    for x, y in ((-14.6, -14.0), (-8.8, -13.9), (-2.9, -13.85), (3, -13.8), (9, -13.4), (17.6, -12.1)):
        m.column(x, y, DECK, .38, BASE-DECK, CONCRETE, 12 if m.detail else 6, cap=False)


def kearny(m):
    """Two blank precast slabs with a tall glass bay between them."""
    slab = m.wall((-17.53, 10.65), (-17.5, 2.75))
    joints(m, slab, 0, slab.length, 0, 65, (3.95,))
    slab.panel(5.2, .9, 1.5, 2.4, FRAME, .04)
    south_slab = m.wall((-15.72, -4.7), (-15.72, -11.85))
    joints(m, south_slab, 0, south_slab.length, BASE, 64, (3.6,))
    bay = m.wall((-16.95, 2.75), (-16.95, -4.7))
    # Dark slot, slim precast fin, then the projecting glass.
    bay.panel(.95, DECK, 1.9, 63.4-DECK, DEEP, .03)
    m.box(-17.1, .45, DECK, .75, .35, 63.6-DECK, BUFF, top=BUFF)
    m.box(-17.02, -2.2, DECK, .5, 4.95, 63.6-DECK, FRAME)
    pane = m.wall((-17.27, .275), (-17.27, -4.675))
    for f in range(-1, FLOORS+1):
        z = BASE+f*PITCH
        h = PITCH if f < FLOORS else 63.5-z
        pane.panel(2.475, z+.35, 4.75, h-.35, PANE, .03)
        if f in (1, 4, 8):
            pane.panel(3.3, z+.6, 2.3, 2.2, ROOM, .06)
        if m.detail:
            for s in (1.2, 3.4):
                pane.panel(s, z+.35, .09, h-.35, FRAME, .07)
            pane.panel(2.475, z+h*.72, 4.75, .08, FRAME, .07)
            bay.panel(.95, z, 1.9, .55, SPANDREL, .06)


def ribbon(m, wall, a, b, f, lit, posts=()):
    """One storey of glass between piers, with a metal sill band."""
    z, s, w = BASE+f*PITCH, (a+b)/2, b-a
    wall.panel(s, z+.75, w, PITCH-.75, PANE, .035)
    wall.panel(s, z, w, .75, SPANDREL, .035)
    if lit:
        wall.panel(a+w*.36, z+1.0, min(w*.5, 2.8), 2.2, ROOM, .07)
    if m.detail:
        for p in posts:
            wall.panel(a+w*p, z+.75, .1, PITCH-.75, FRAME, .09)
        wall.panel(s, z+1.35, w, .08, FRAME, .09)


def north(m):
    wall = m.wall((19.5, 11.55), (-15.6, 11.2))
    at = lambda x: 19.5-x                      # distance from the east corner
    for f in range(-1, FLOORS):
        ribbon(m, wall, at(18.9), at(11.4), f, (f, 0) in NORTH_LIT, (.12, .36, .5, .75))
        ribbon(m, wall, at(-9.8), at(-13.2), f, (f, 1) in NORTH_LIT, (.2, .6, .8))
        ribbon(m, wall, at(-13.95), at(-15.45), f, (f, 2) in NORTH_LIT)
        z = BASE+f*PITCH
        wall.panel(at(-1.65), z+.95, 2.9, 2.75, PANE, .035)
        if (f, 3) in NORTH_LIT:
            wall.panel(at(-1.0), z+1.1, 1.3, 2.4, ROOM, .07)
        if m.detail:
            wall.panel(at(-1.65), z+.95, .1, 2.75, FRAME, .08)
            wall.panel(at(-1.65), z+1.45, 2.9, .08, FRAME, .08)
            for x in (10.3, -8.4):
                wall.panel(at(x), z, 1.0 if x > 0 else 1.5, .7, SPANDREL, .07)
    for x, w in ((10.3, 1.0), (-8.4, 1.5)):
        wall.panel(at(x), BASE-PITCH, w, ROOF-BASE+PITCH, DEEP, .03)
    # Slim piers that frame the ribbons.
    for x, w in ((19.2, .6), (11.1, .5), (-9.5, .5), (-13.57, .6)):
        wall.box(at(x), DECK, w, .3, ROOF-DECK+.6, BUFF, .13)
    joints(m, wall, at(9.7), at(-.1), DECK, ROOF, (at(6.6), at(3.4)))
    joints(m, wall, at(-3.2), at(-7.5), DECK, ROOF, (at(-5.3),))


def east(m):
    front = m.wall((18.75, -12.45), (18.75, -3.7))
    back = m.wall((19.5, .3), (19.5, 11.55))
    slot = m.wall((18.35, -3.7), (18.35, .3))
    joints(m, front, 0, front.length, DECK, ROOF, (4.3,))
    joints(m, back, 0, back.length, DECK, ROOF, (3.7, 7.5))
    for f in range(-1, FLOORS):
        ribbon(m, slot, .15, 3.85, f, f in (2, 7), (.5,))


def podium(m):
    """Library floors in their own louvred box above a recessed glass lobby."""
    ring = [(-17.7, 2.75), (-17.7, -17.9), (13.7, -17.65), (13.7, -16.95), (20.7, -16.9)]
    lobby = [(-16.5, 2.75), (-16.5, -17.0), (13.7, -16.95)]
    m.cap([(-18.2, -18.4), (13.7, -18.15), (13.7, -16.95), (20.7, -16.9), (20.7, 12.3),
           (19.5, 12.3), (-17.5, 10.6), (-17.5, 2.75), (-18.2, 2.75)], DECK, "bbb6aa")
    m.quad((-18.2, 2.75, 5.7), (13.7, 2.75, 5.7), (13.7, -18.15, 5.7), (-18.2, -18.4, 5.7),
           metal("c4c2ba"))
    for a, b in zip(ring[:3], ring[1:3]):
        m.quad((*a, 5.7), (*b, 5.7), (*b, DECK), (*a, DECK), PANE)
    # Precast bay beside the neighbour on Washington Street.
    a, b = ring[3], ring[4]
    m.quad((*a, -2.5), (*b, -2.5), (*b, DECK), (*a, DECK), BUFF)
    m.quad((13.7, -18.15, 5.7), (13.7, -16.95, 5.7), (13.7, -16.95, DECK),
           (13.7, -18.15, DECK), SPANDREL)
    side = m.wall(a, b)
    side.panel(2.4, .1, 3.6, 4.6, DEEP, .04)
    side.panel(5.6, .0, 1.3, 2.5, FRAME, .04)
    if m.detail:
        for z in (5.4, 9.7, 13.9):
            side.panel(3.5, z, 7, .09, JOINT, .025)
    m.quad((-17.5, 2.75, 5.7), (-18.2, 2.75, 5.7), (-18.2, 2.75, DECK),
           (-17.5, 2.75, DECK), SPANDREL)

    # Lobby glazing, stone plinth and doors.
    for k, (a, b) in enumerate(zip(lobby, lobby[1:])):
        wall = m.wall(a, b)
        n = 7 if not k else 12
        step = wall.length/n
        wall.panel(wall.length/2, -2.5, wall.length, 8.2, PANE, 0)
        wall.box(wall.length/2, -2.5, wall.length, .3, 3.75-.35*k, STONE, .1)
        for i in range(n):
            if (k, i) in {(0, 4), (1, 1), (1, 2), (1, 5), (1, 9)}:
                wall.panel((i+.5)*step, 1.5, step-.25, 3.4, ROOM, .05)
            if m.detail:
                wall.panel(i*step+.08, 1.2, .13, 4.5, FRAME, .08)
        if not k:
            wall.panel(9.6, 1.15, 3.2, 2.7, warm("8d7452"), .28)
    for x in (-14.2, -7.5, -.8, 5.9, 12.4):
        m.column(x, -17.55, -2, .3, 7.7, CONCRETE, 10 if m.detail else 5, cap=False)

    # Louvred screen, left open at the corner window and the clear stair bay.
    outer = [(-18.2, 2.75), (-18.2, -18.4), (13.7, -18.15)]
    for k, (a, b) in enumerate(zip(outer, outer[1:])):
        wall = m.wall(a, b)
        size = wall.length
        n = 6 if not k else 10
        step = size/n
        inner = m.wall(ring[k], ring[k+1])
        for f, z in enumerate((6.7, 11.2)):
            for i in range(n):
                if (f, i+(0 if k else 10)) in PODIUM_LIT or (k == 0 and (f, i) in {(0, 2), (1, 4)}):
                    inner.panel((i+.5)*inner.length/n, z+.2, step-.4, 2.7, ROOM, .05)
                if m.detail:
                    inner.panel(i*inner.length/n+.1, z, .13, 3.4, FRAME, .07)
        for z, h in ((5.7, .95), (10.2, .75), (14.45, 1.35)):
            wall.box(size/2, z, size, .24, h, FASCIA, -.12)
        for z in ((7.05, 7.5, 7.95, 8.9, 9.35, 9.8, 11.35, 11.8, 12.25, 13.2, 13.65, 14.05)
                  if m.detail else (7.3, 9.3, 11.6, 13.6)):
            corner = z < 10
            lo, hi = 0, size
            if corner and k == 0:
                hi = size-6.9
            if corner and k == 1:
                lo = 3.4
            for a0, b0 in ((lo, 21.6), (28.8, hi)) if k else ((lo, hi),):
                slat(m, wall, (a0+b0)/2, z, b0-a0, .12 if m.detail else .24, 0, .18)
        if m.detail:
            for i in range(n+1):
                s = min(max(i*step, .06), size-.06)
                wall.box(s, 5.7, .1, .16, 10.1, SPANDREL, .04)
        if k:
            wall.panel(25.2, 6.75, 6.8, 7.6, glass("a9b8b8"), -.2)
        # Glass balustrade and a planted strip along the terrace edge.
        rail = m.wall(ring[k], ring[k+1])
        rail.panel(rail.length/2, 15.8, rail.length, .95, glass("7f9ba1"), .1)
        slat(m, rail, rail.length/2, 16.72, rail.length, .07, .14, .12)
        m.box(*rail.xy(rail.length/2, -.95), DECK, rail.length-3, .8, .55, "5d6f4c", rail.angle)
    # White canopy at the corner entrance.
    m.box(-18.35, -15.1, 5.15, 2.6, 7.0, .5, metal("d8d9d5"))
    m.box(-16.5, -18.0, 5.15, 4.4, 1.3, .5, metal("d8d9d5"))


def crown(m):
    # Setback storey between the screen and the canopy.
    ring = [(-15.7, -13.9), (7.6, -13.65), (18.75, -11.9), (18.75, .3)]
    for i, (a, b) in enumerate(zip(ring, ring[1:])):
        m.quad((*a, ROOF), (*b, ROOF), (*b, slope(b[1])-.5), (*a, slope(a[1])-.5),
               BUFF if i == 2 else CLERESTORY)
    a, b = (-15.72, -4.7), (-15.72, -11.85)
    m.quad((*a, ROOF), (*b, ROOF), (*b, slope(b[1])-.5), (*a, slope(a[1])-.5), BUFF)
    a, b = b, (-15.72, -13.9)
    m.quad((*a, ROOF), (*b, ROOF), (*b, slope(b[1])-.5), (*a, slope(a[1])-.5), CLERESTORY)
    tilted(m, [(-17.75, -15.0), (8, -14.75), (8, -4.2), (-17.75, -4.2)], .5,
           MEMBRANE, metal("b9b7ae"), (0, 2, 3))
    tilted(m, [(8, -14.75), (19.6, -13.0), (19.6, -4.2), (8, -4.2)], .5,
           MEMBRANE, metal("b9b7ae"), (0, 1))
    tilted(m, [(10.1, -4.2), (19.6, -4.2), (19.6, .75), (10.1, .75)], .5,
           MEMBRANE, metal("b9b7ae"), (1, 2, 3))
    if m.detail:
        # Outriggers under the overhang.
        for i in range(9):
            x = -14.2+i*2.65
            m.beam((x, -13.9, slope(-13.9)-.62), (x, -14.9, slope(-14.9)-.62), .09, FASCIA, 4)

    # Three roof enclosures: penthouse, cooling plant and the west well.
    basin(m, -9.3, -4.2, 10.1, 11.5, ROOF, 64.7, CROWN, BUFF, .35, "c3c4bf")
    basin(m, 12.0, .75, 19.5, 11.55, ROOF, 60.0, 63.9, BUFF, .3)
    m.box(11.05, 6.15, ROOF, 1.9, 10.8, 3.5, BUFF, top=GRAVEL, bottom=False)
    # The west slab rises free of the roof as a deep parapet.
    m.box(-16.095, 9.35, ROOF, 2.85, 2.6, 4.8, BUFF, top=GRAVEL, bottom=False)
    m.box(-12.0, 10.6, ROOF, 5.4, 1.2, 4.8, BUFF, top=GRAVEL, bottom=False)
    m.box(-15.97, 5.4, ROOF, 3.1, 5.3, 4.8, BUFF, top=GRAVEL, bottom=False)
    m.box(-17.33, 6.7, 64.4, .38, 7.9, 1.05, BUFF, bottom=False)
    m.box(-15.65, -.98, ROOF, 2.6, 7.4, 3.0, BUFF, top=GRAVEL, bottom=False)

    # Plant in the west well, below the parapet.
    m.box(-12.6, 1.3, ROOF, 2.6, 8.6, 3.3, UNIT, top="bcc0bf", bottom=False)
    # Cooling towers.
    m.box(15.6, 7.3, 60, 5.9, 6.2, 3.45, UNIT, top="9da3a4", bottom=False)
    for x in (14.2, 17.0):
        for y in (5.8, 8.8):
            m.column(x, y, 63.45, 1.05, .45, metal("c6cac8"), 14 if m.detail else 8,
                     cap=metal("454c50"))
    # Penthouse equipment.
    m.box(-7.0, 1.1, 64.7, 1.5, 5.5, 1.55, UNIT, top="c5c8c6", bottom=False)
    m.box(-6.8, 3.0, 64.7, 3.5, 1.7, 1.6, UNIT, top="c5c8c6", bottom=False)
    m.column(-7.6, 3.1, 66.2, .35, 2.0, metal("8f9698"), 10 if m.detail else 6)
    m.column(-6.0, 3.1, 66.2, .35, 1.9, metal("8f9698"), 10 if m.detail else 6)
    m.box(-7.9, 6.6, 64.7, 1.2, 2.0, 1.0, UNIT, bottom=False)
    m.box(3.0, 4.8, 64.7, 1.35, 1.35, 1.05, UNIT, bottom=False)
    m.box(7.3, 5.4, 64.7, 1.3, 1.3, 1.45, UNIT, bottom=False)
    # The tall narrow return near the north parapet, drawn as a davit.
    m.box(-1.75, 9.5, 68.2, .5, 2.7, .37, UNIT)
    m.box(-1.75, 9.3, 64.7, .45, .6, 3.5, UNIT, bottom=False)
    if m.detail:
        for y in (-2.0, 0, 2.0):
            m.box(-12.6, y, 62.9, 1.9, 1.4, .25, metal("6e7678"), bottom=False)


def build(m):
    shell(m)
    podium(m)
    south(m)
    screens(m)
    kearny(m)
    north(m)
    east(m)
    crown(m)
