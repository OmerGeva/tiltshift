"""Hyatt Centric Center City Philadelphia, 1620 Chancellor Street.

X runs east along Chancellor Street and Y north toward it. The outline, folds,
floor lines and roof levels come from the USGS survey cited in source.json.
Window widths, the street level and the south elevation are original estimates.
"""
from math import cos, hypot, pi, sin, tau
from art import ashlar, brass, brick, edges, glass, leaf, metal, warm

W, E, S, N = -38.5, 38.9, -9.28, 9.38      # outer walls
STEP = 1.33                                # the brick slab's north face
# The folded glass wall, from its east end to the corner of 17th Street.
FOLDS = [(8.72, 9.38), (5.1, 9.76), (-2.6, 9.06), (-9.6, 9.76), (-17.4, 9.05),
         (-25.3, 9.74), (-33.0, 8.87), (-32.7, 5.9), (-33.35, STEP)]
FOLDED = [(8.72, STEP)] + FOLDS
SLAB = [(W, S), (E, S), (E, 8.72), (36.45, 8.72), (36.45, N), (8.72, N),
        (8.72, STEP), (-38.52, STEP), (-38.52, -.35), (-37.4, -.6)]
# Curved terrace at the corner, then the canopy's long point over the entrance.
CORNER = [(-37.95 + 5.75*(1-cos(a)), 3.5 + 5.88*sin(a))
          for a in (pi/2*i/7 for i in range(7, -1, -1))]
CANOPY = [(8.72, STEP), (8.72, N), (17.4, N), (5.6, 11.3), (-9.7, N)] + CORNER + [(-37.95, STEP)]
LEVELS = [11.05, 14.55] + [17.6+3.05*i for i in range(9)] + [45.2]
ROOF = 46.2

PLACE = dict(
    name="Hyatt Centric Center City Philadelphia", at=[-75.16870728, 39.94921509],
    angle=-9.24, group="building", detail=70, view=[-1, 0, 22, 18.65, 58, 160],
    replace=[[(W-.04, S), (E, S), (E, 8.72), (36.45, N), (-9.7, N+.35)] + CORNER + [(-38.54, STEP)]],
    lot=dict(ground=[(-39.2, -9.41), (39.0, -9.41), (39.0, 10.4), (13.6, 10.4), (5.6, 11.6),
                     (-9.7, 10.4), (-33.4, 10.4), (-37.4, 8.0), (-39.2, 3.8)], surface="plaza"))

BRICK = brick("66595a")
PIER = brick("75686a")
PANEL = metal("8a959f")
SPANDREL = metal("5e6870")
BAND = ashlar("dcdad2")
PRECAST = ashlar("c9c2b4")
FASCIA = metal("aeb2b2")
BRONZE = brass("9a8263")
COPING = metal("d0d1cd")
GLASS = glass("324452")
SHOP = glass("3f4f57")
FRAME = metal("343b42")
MEMBRANE = "dcdad3"
OLD_ROOF = "a9a8a2"
SOFFIT = "8d7b66"
ROOMS = ("c9a877", "b9a483", "d3b07c")


def occupied(face, bay, floor):
    """The same dim scatter of rooms at both scales."""
    return (face*37 + bay*bay*11 + floor*floor*17 + bay*floor*5 + face*floor*3) % 29 < 5


def inset(ring, d):
    """Offset a counterclockwise outline toward its inside."""
    out = []
    for i, (x, y) in enumerate(ring):
        (a, b), (c, e) = ring[i-1], ring[(i+1) % len(ring)]
        l, r = hypot(x-a, y-b), hypot(c-x, e-y)
        u, v = ((x-a)/l, (y-b)/l), ((c-x)/r, (e-y)/r)
        k = d/(1+u[0]*v[0]+u[1]*v[1])
        out.append((x-(u[1]+v[1])*k, y+(u[0]+v[0])*k))
    return out


def rim(m, ring, z, top, wide, tint, cap, floor, skip=()):
    """A walled roof. Edges in `skip` already stand against a higher wall."""
    inner = inset(ring, wide)
    for i, ((a, b), (c, d)) in enumerate(zip(edges(ring), edges(inner))):
        if i in skip:
            continue
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)
        m.quad((*a, top), (*b, top), (*d, top), (*c, top), cap)
        m.quad((*d, z), (*c, z), (*c, top), (*d, top), cap)
    m.cap(ring, z+.02, floor)


def pane(m, w, s, z, width, h, out, key):
    """One lit room, or a dark opening when `key` is None."""
    if key is not None:
        w.panel(s, z, width, h, warm(ROOMS[key % 3]), out)
        if m.detail:
            w.panel(s, z+.9, width, .07, FRAME, out+.02)


def folded_glass(m):
    """Eight canted faces: dark glazing between slim metal-panel strips."""
    # Second floor is set back below the folds.
    low = inset(FOLDED, .45)
    m.sides(low, 5.7, low, 10.85, SHOP)
    m.prism(FOLDED, 10.8, 42.12, GLASS, OLD_ROOF, bottom=True)
    # The top floor steps in over 17th Street behind a corner fin.
    crown = [(8.72, STEP)] + FOLDS[:7] + [(-32.8, 6.6), (-30.3, 6.6), (-30.3, STEP)]
    m.sides(crown, 42.12, crown, ROOF, GLASS)
    rim(m, crown, ROOF, 47.45, .42, PANEL, COPING, MEMBRANE, skip=(0, len(crown)-1))
    for face, w in enumerate(m.walls(FOLDS)):
        long = w.length > 5
        west = face == 7                   # the short wall on the terrace
        top = 42.12 if west else ROOF
        c, wide = w.length/2, (2.42 if long else w.length*.31)
        gray = 2.05 if long else .72
        # Metal strips at the folds and up the middle leave two rooms per face.
        w.panel(c, 10.8, gray, top-10.8, PANEL, .07)
        margin = (w.length-gray-2*wide)/2
        if margin > .06:
            w.panel(margin/2, 10.8, margin, top-10.8, PANEL, .07)
            w.panel(w.length-margin/2, 10.8, margin, top-10.8, PANEL, .07)
        for f, z in enumerate(LEVELS):
            if z > top:
                continue
            if m.detail:
                w.box(c, z-.14, w.length+.06, .24, .28, BAND, .1)
            else:
                w.panel(c, z-.14, w.length, .28, BAND, .12)
            if f == len(LEVELS)-1 or (west and f == len(LEVELS)-2):
                continue
            h = LEVELS[f+1]-z-.28
            for j, s in enumerate((c-(gray+wide)/2, c+(gray+wide)/2)):
                if m.detail:
                    w.panel(s, z+.95, wide, .075, FRAME, .045)
                    if long:
                        w.panel(s+(.42 if j else -.42), z+.14, .07, h, FRAME, .05)
                pane(m, w, s, z+.14, wide, h, .035,
                     j+f if occupied(face, j, f) else None)
        # Restaurant and lobby lounge behind the terrace.
    for face, w in enumerate(m.walls(low)[1:9]):
        n = max(1, round(w.length/2.0))
        for i in range(n):
            s = w.length*(i+.5)/n
            if (i*7+face*5) % 9 < 3:
                w.panel(s, 6.55, w.length/n-.12, 3.8, warm("c79e68"), .03)
            if m.detail:
                w.panel(w.length*i/n, 5.7, .11, 5.1, BRONZE, .06)
        if m.detail:
            w.panel(w.length/2, 8.9, w.length, .09, BRONZE, .055)


def street(m):
    """Precast columns, shop glass and the curved second-floor canopy."""
    shop = [(8.72, STEP), (8.72, 8.1), (-32.6, 8.1), (-35.2, 6.8), (-36.6, 4.4), (-36.8, STEP)]
    m.sides(shop, 0, shop, 5.05, SHOP)
    for k, w in enumerate(m.walls(shop)[1:5]):
        n = max(1, round(w.length/2.75))
        for i in range(n):
            s = w.length*(i+.5)/n
            if (i*5+k*4) % 7 < 3:
                w.panel(s, .5, w.length/n-.15, 3.6, warm("cda36c"), .03)
            if m.detail:
                w.panel(w.length*i/n, 0, .13, 5.05, FRAME, .06)
        if m.detail:
            if n == 1:                     # a pair of doors in each corner facet
                w.panel(w.length/2, 0, .13, 5.05, FRAME, .06)
            w.panel(w.length/2, 0, w.length, .42, FRAME, .07)
            w.panel(w.length/2, 4.12, w.length, .13, FRAME, .07)
    for x in (-29.5, -22.4, -15.3, -8.2, -1.1, 6.0):
        m.box(x, 8.75, 0, .82, .78, 5.05, PRECAST, top=False, bottom=False)
        m.light(x+3.4, 9.2, 3.6, 4.6, "ffc98d")
    # The curved fascia carries a planted terrace. No lettering on it.
    m.cap(CANOPY[::-1], 5.0, SOFFIT)
    rim(m, CANOPY, 5.55, 6.55, .28, FASCIA, COPING, PAVE, skip=(0, 1, len(CANOPY)-1))
    m.sides(CANOPY, 5.0, CANOPY, 5.55, FASCIA)
    if m.detail:
        for a, b in edges(CANOPY[4:-1]):
            w = m.wall(a, b)
            if w.length < 6:
                w.panel(w.length/2, 5.0, .05, 1.5, SPANDREL, .02)
    # A low bed follows the curve, with a few shrubs.
    bed = inset([(-33.5, 9.0), (-35.9, 7.7), (-37.1, 5.8), (-37.55, 3.4), (-35.9, 3.5),
                 (-35.4, 5.4), (-33.9, 7.3)], .1)
    m.prism(bed, 5.58, 6.35, leaf("62794a"))
    if m.detail:
        from details import shrub
        for x, y, r in ((-36.6, 4.4, .62), (-36.1, 6.0, .74), (-35.1, 7.3, .66), (-34.0, 8.1, .55)):
            shrub(m, x, y, 6.2, r, "58733f", 7)
    # The small entrance canopy farther east.
    m.box(24.65, 9.98, 6.05, 3.1, 1.15, .42, FASCIA)


def slab(m):
    """The brick spine and the east wing share one roof level."""
    m.sides(SLAB, 0, SLAB, ROOF, BRICK)
    m.cap(SLAB, ROOF, MEMBRANE)
    walls = m.walls(SLAB)
    # High brick screens hide the plant. They are the building's skyline.
    def screen(x, y, w, d, top):
        m.box(x, y, ROOF, w, d, top-ROOF, BRICK, top=COPING, bottom=False)
    screen((W+8.72)/2-.01, STEP-.36, 8.72-W, .72, 50.35)
    screen((W-23.6)/2, S+.38, -23.6-W, .76, 50.6)
    screen((17.33-23.6)/2, S+.38, 17.33+23.6, .76, 50.0)
    a, b, c, d = (-38.5, S+.76), (-36.95, S+.76), (-36.2, STEP-.72), (-38.52, STEP-.72)
    west = [a, b, c, d, (-38.52, -.35), (-37.4, -.6)]
    m.prism(west, ROOF, 50.55, BRICK, COPING)

    # Narrow window bay beside the glass wall. The brick to its west stays blank.
    w = m.wall((-33.35, STEP), (-38.52, STEP))
    stack(m, w, 1.12, 1.55, 11.05, 43.4, 20, glazed=True)
    # The 17th Street end: a blank brick pier, then one room bay.
    w = walls[9]
    stack(m, w, w.length-2.75, 3.0, 6.8, 45.2, 21, glazed=True)
    w.panel(w.length/2, 5.0, w.length, 1.5, FASCIA, .08)
    w.panel(w.length-2.75, .35, 3.0, 4.1, SHOP, .05)

    # The south side is mostly brick, with paired bays and full-height piers.
    w = walls[0]
    n = 20
    for i in range(n):
        s = 1.35+(w.length-2.7)*(i+.5)/n
        stack(m, w, s, 1.72, 11.05, 45.2, 22, bay=i)
    for i in range(0, n+1, 2):
        s = 1.35+(w.length-2.7)*i/n
        if m.detail:
            w.box(s, 0, .72, .16, 45.6, PIER, .03, top=PIER)
        else:
            w.panel(s, 0, .72, 45.6, PIER, .11)
    w.panel(w.length/2, 10.3, w.length, .34, BAND, .125)
    for i in range(0, n, 2):               # loading and garage doors on the alley
        s = 1.35+(w.length-2.7)*(i+1)/n
        w.panel(s, .1, 4.9, 4.3, SPANDREL if i in (12, 14) else FRAME, .06)
        if m.detail and i in (12, 14):
            for j in range(1, 6):
                w.panel(s, .1+j*.7, 4.9, .07, PANEL, .09)
        w.panel(s, 6.3, 4.9, 2.9, GLASS, .06)


def stack(m, w, s, width, z0, top, face, glazed=False, bay=0):
    """A continuous column of rooms, divided by floor bands."""
    w.panel(s, z0, width, top-z0, GLASS, .05)
    for f, z in enumerate(LEVELS):
        if z < z0-.1 or z > top+.1:
            continue
        w.panel(s, z-.14 if glazed else z-.38, width, .28 if glazed else .72,
                BAND if glazed else SPANDREL, .12)
        if f == len(LEVELS)-1 or z+2 > top:
            continue
        h = LEVELS[f+1]-z-(.28 if glazed else .72)
        base = z+(.14 if glazed else .34)
        if m.detail:
            w.panel(s, base+.75, width, .07, FRAME, .085)
        pane(m, w, s, base, width, h, .07, f+bay if occupied(face, bay, f) else None)


def east_wing(m):
    """Calmer grid east of the full-height brick shaft."""
    w = m.wall((36.45, N), (17.33, N))
    n, edge = 6, .5
    bay = (w.length-2*edge)/n
    w.panel(w.length/2, 6.55, w.length-2*edge, 46.2-6.55, GLASS, .045)
    for i in range(n+1):
        w.panel(edge+i*bay+(0 if 0 < i < n else (.3 if i == 0 else -.3)),
                6.55, 1.02 if 0 < i < n else .6, 39.65, PANEL, .11)
    for f, z in enumerate(LEVELS):
        if m.detail:
            w.box(w.length/2, z-.14, w.length-2*edge, .22, .28, BAND, .12)
        else:
            w.panel(w.length/2, z-.14, w.length-2*edge, .28, BAND, .15)
        if f == len(LEVELS)-1:
            continue
        h = LEVELS[f+1]-z-.28
        for i in range(n):
            s = edge+(i+.5)*bay
            if m.detail:
                w.panel(s, z+.95, bay-1, .07, FRAME, .09)
            pane(m, w, s, z+.14, bay-1.02, h, .07, i+f if occupied(9, i, f) else None)
    # Shop glass and service entrance below a precast belt.
    w.panel(w.length/2, 5.0, w.length, 1.55, FASCIA, .13)
    for i in range(n):
        s = edge+(i+.5)*bay
        w.panel(s, .3, bay-.75, 4.4, SHOP, .06)
        if i in (1, 3, 4):
            w.panel(s, .75, bay-1.0, 3.2, warm("c5a071"), .09)
        if m.detail:
            w.panel(s, .3, .1, 4.4, FRAME, .12)
            w.box(edge+i*bay, 0, .62, .34, 5.0, PRECAST, .05)
    # Low parapet on the street and the attached side.
    m.box((17.33+36.45)/2, N-.2, ROOF, 36.45-17.33, .4, 1.0, FASCIA, bottom=False)
    m.box(36.65, 8.98, ROOF, .4, .8, 1.0, FASCIA, bottom=False)
    m.box((36.85+E)/2, 8.52, ROOF, E-36.85, .4, 1.0, FASCIA, bottom=False)
    m.box(E-.2, (S+8.32)/2, ROOF, .4, 8.32-S, 1.0, FASCIA, bottom=False)
    # Blank brick shaft between the two facades.
    m.sides(SHAFT, ROOF, SHAFT, 49.33, BRICK)
    rim(m, SHAFT, 49.33, 50.18, .36, BRICK, COPING, MEMBRANE)
    # White penthouse, flush with the alley.
    m.box(27.85, (S+5)/2, ROOF, 16.95, 5-S, 3.72, "e6e4dd", top="eceae4", bottom=False)


SHAFT = [(8.72, .02), (17.33, .02), (17.33, N), (8.72, N)]
PAVE = "a79f92"
STEEL = metal("aeb7b9")
UNIT = "d6d8d5"


def fan(m, x, y, z, r):
    m.column(x, y, z, r, .32, STEEL, 16 if m.detail else 8, cap=FRAME)
    if m.detail:
        for i in range(6):
            a = tau*i/6
            p = [(x+r*k*cos(a+t), y+r*k*sin(a+t), z+.36) for k, t in ((.12, 0), (.9, -.14), (.9, .26))]
            m.tri(*p, UNIT)


def plant(m):
    """Rooftop equipment at the surveyed positions."""
    # Twin-cell cooling tower on its steel stand, the highest solid part.
    m.box(-6.85, -4.25, ROOF, 9.8, 8.3, 1.6, SPANDREL, top="8c9293", bottom=False)
    m.box(-6.85, -4.25, 47.8, 5.85, 5.75, 3.92, STEEL, bottom=False)
    for y in (-5.65, -2.85):
        fan(m, -6.85, y, 51.72, 1.24)
    ring = [(-9.7, -7.05), (-4.0, -7.05), (-4.0, -1.45), (-9.7, -1.45)]
    for a, b in edges(ring):
        m.wire((*a, 51.72), (*a, 52.8), .045, STEEL)
        m.wire((*a, 52.8), (*b, 52.8), .045, STEEL)
        if m.detail:
            m.wire((*a, 52.27), (*b, 52.27), .03, STEEL)
    # Long air handler with its bank of condenser fans.
    m.box(5.7, -4.9, 46.7, 10.1, 4.0, 4.2, UNIT, bottom=False)
    m.box(5.7, -4.9, ROOF, 9.7, 3.6, .5, FRAME, top=False, bottom=False)
    for i in range(4):
        for x in (7.45, 9.3):
            y = -6.35+i*.97
            if m.detail:
                m.column(x, y, 50.9, .4, .14, FRAME, 8)
    # Green generator housing by the north screen.
    m.box(-19.2, -2.85, 46.6, 3.0, 5.2, 3.82, metal("3f9a7f"), top=metal("55ab8f"), bottom=False)
    # Smaller air units, exhaust duct and the southeast stair house.
    m.box(-14.6, -4.7, ROOF, 1.6, 6.1, 2.1, STEEL, bottom=False)
    m.box(14.8, -4.7, ROOF, 5.1, 7.8, 2.8, UNIT, top=MEMBRANE, bottom=False)
    m.box(15.8, -2.2, 49.0, 2.5, 2.4, 1.2, STEEL, bottom=False)
    m.box(-25.9, -2.9, ROOF, 1.1, 3.6, 2.0, STEEL, bottom=False)
    m.box(-24.2, -4.2, ROOF, 3.0, 1.1, 1.95, STEEL, bottom=False)
    m.box(-23.2, -6.3, ROOF, 1.1, 3.2, 1.8, STEEL, bottom=False)
    if m.detail:
        for x, y in ((10.6, 8.0), (11.2, 5.3), (10.9, 1.8)):
            m.box(x, y, 49.35, 1.25, 1.0, .75, STEEL, bottom=False)
        for x in (28.4, 30.9, 32.3, 34.1):
            m.column(x, -7.2, 49.92, .16, 1.15, STEEL, 6)
            m.column(x-.1, -.9, 49.92, .13, .8, STEEL, 6)
        m.box(22.6, .2, 49.92, .9, 1.4, .5, "8d9294", bottom=False)
        for y in (-6.8, -4.6, -2.4):       # slatted walkway beside the penthouse
            m.box(18.35, y, ROOF, 1.4, 1.5, .12, STEEL, bottom=False)


def build(m):
    slab(m)
    folded_glass(m)
    street(m)
    east_wing(m)
    plant(m)
