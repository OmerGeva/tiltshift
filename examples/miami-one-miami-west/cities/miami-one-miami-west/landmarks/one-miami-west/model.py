"""One Miami West, 325 South Biscayne Boulevard, Miami.

A folded concrete spine rises between two flat blue balcony slabs. The survey
gives the outline, the parapet slopes and the limits of each balcony stack.
"""
from art import glass, metal, pavers, warm

# Counterclockwise from the northwest corner. The third value is the parapet height above the street.
FOLD = [(-34.15, 7.9, 136.8), (-34.31, -8.41, 136.7), (-13.81, -5.72, 133.8),
        (13.01, -11.46, 138.1), (29.73, -8.14, 136.0), (35.24, 11.88, 134.9),
        (21.02, 11.67, 135.4), (5.04, 9.63, 136.6), (-2.33, 4.78, 135.2)]
BODY = [(-34.31, -8.41), (-32.95, -8.23), (-32.95, -12.36), (16.6, -12.29),
        (16.64, -10.74), (29.73, -8.14), (35.24, 11.88), (21.02, 11.87),
        (-32.7, 12.05), (-32.7, 7.81), (-34.15, 7.9)]

PLACE = dict(name="One Miami West", at=[-80.1861927, 25.771485], angle=2,
             group="building", view=[0, 0, 66, 17.75, 60, 38], detail=62,
             anchor=[0, 0, 139.5], replace=[BODY],
             lot=dict(ground=[(-35.3, -13.4), (16.9, -12.7), (17, -11), (30, -8.45),
                              (36.2, 12.9), (-35.3, 13.1)], surface="plaza"))

WHITE = "edeee8"
TAN = "d2cfc1"
BLUE = "b0bfd3"
SHADE = "7f8da3"
SLAB = "eef0ec"
TERRACE = "bcc4c6"  # slab edge and railing together, seen from far away
RAIL = metal("99a5ad")
GLASS = glass("32454f")
TEAL = glass("4d8c90")
FRAME = metal("6d7f88")
ROOF = pavers("a9aaa6")
PLANT = metal("b9bcb9")
DARK = metal("4b5052")
LAMP = warm("b99c74")
GREEN, AZURE = "72a83a", "4a86c4"

PITCH, FIRST, FLOORS = 2.842, 11.25, 41
DECK, EAVE = 129.7, 130.9
STRIPES = {1: GREEN, 4: AZURE, 8: GREEN, 11: AZURE, 15: AZURE, 19: GREEN,
           23: AZURE, 25: GREEN, 29: GREEN, 32: AZURE, 34: AZURE, 37: GREEN}
HEAD = FIRST+FLOORS*PITCH        # soffit of the white band across the top

SOUTH = [(4.2, 9.7), (11.9, 18.4), (21.4, 28.2), (35.0, 41.6)]
NORTH = [(.5, 6.9), (12.9, 19.2), (21.9, 32.9), (35.4, 41.8), (44.2, 49.7)]


def floor(k):
    return FIRST+k*PITCH


def occupied(side, bay, k):
    return (side*17+bay*13+k*7+k*k*3+bay*k*5) % 19 < 3


def balconies(m, wall, side, bays, start, left, right):
    """Solid blue piers, with each stack of terraces set 1.5 m into the wall."""
    base = floor(start)
    s = left
    for a, b in bays+[(right, None)]:
        wall.panel((s+a)/2, base, a-s, HEAD-base, BLUE, 0)
        s = b
    for bay, (a, b) in enumerate(bays):
        mid, wide = (a+b)/2, b-a
        wall.panel(mid, base, wide, HEAD-base, GLASS, -1.5)
        for q, r in ((wall.pt(a, base, 0), wall.pt(a, base, -1.5)),
                     (wall.pt(b, base, -1.5), wall.pt(b, base, 0))):
            m.quad(q, r, (*r[:2], HEAD), (*q[:2], HEAD), SHADE)
        # A plain wall between the sliding doors gives each bay its rhythm.
        wall.panel(a+wide*.6, base, wide*.13, HEAD-base, BLUE, -1.42)
        if m.detail:
            for t in (.2, .4, .84):
                wall.panel(a+wide*t, base, .09, HEAD-base, FRAME, -1.43)
        m.quad(wall.pt(a, HEAD, -1.5), wall.pt(b, HEAD, -1.5),
               wall.pt(b, HEAD, 0), wall.pt(a, HEAD, 0), SHADE)
        for k in range(start, FLOORS):
            z = floor(k)
            if k > start or side == 1:
                if m.detail:
                    wall.panel(mid, z-.14, wide, .28, STRIPES.get(k, SLAB), .06)
                else:
                    wall.panel(mid, z-.14, wide, 1.3, TERRACE, .06)
            if m.detail:
                # Seen from above and below at the edge of every terrace.
                m.quad(wall.pt(a, z+.14, .06), wall.pt(b, z+.14, .06),
                       wall.pt(b, z+.14, -1.5), wall.pt(a, z+.14, -1.5), SLAB)
                m.quad(wall.pt(a, z-.14, -1.5), wall.pt(b, z-.14, -1.5),
                       wall.pt(b, z-.14, .06), wall.pt(a, z-.14, .06), STRIPES.get(k, SHADE))
                wall.panel(mid, z+.22, wide-.06, .86, RAIL, 0)
                wall.panel(mid, z+1.1, wide-.06, .07, SLAB, .02)
            if occupied(side, bay, k):
                n = (bay+k) % 2
                u, w = (a+wide*.3, wide*.18) if n else (a+wide*.75, wide*.15)
                wall.panel(u, z+.2, w, 2.25, LAMP, -1.38)
    for k, tint in STRIPES.items():
        if k > start:
            wall.panel((left+right)/2, floor(k)-.17, right-left, .34, tint, .1)


def strip(m, wall, s, w, z, top, side, mullions=1, rooms=True):
    """Continuous vertical glazing with floor lines and a few occupied rooms."""
    wall.panel(s, z, w, top-z, TEAL, .05)
    for k in range(FLOORS):
        y = floor(k)
        if not z < y < top-1:
            continue
        if m.detail:
            wall.panel(s, y-.16, w, .32, STRIPES.get(k, FRAME), .09)
        if rooms and occupied(side, 0, k):
            wall.panel(s-w*.25, y+.5, w*.4, 1.7, LAMP, .1)
    if m.detail:
        for i in range(mullions):
            wall.panel(s+w*((i+1)/(mullions+1)-.5), z, .1, top-z, FRAME, .11)


def long_side(m, wall, side, bays, start, left, right):
    end = wall.length
    base = floor(start)
    wall.panel(end/2, 0, end, base, WHITE, 0)
    wall.panel(end/2, HEAD, end, EAVE-HEAD, WHITE, 0)
    wall.panel(left/2, base, left, HEAD-base, WHITE, 0)
    wall.panel((right+end)/2, base, end-right, HEAD-base, WHITE, 0)
    balconies(m, wall, side, bays, start, left, right)


def lobby(m, wall):
    """Tall glass between white posts under the first floor, on the river side."""
    n = 9
    bay = 45.4/n
    for i in range(n):
        s = 2.1+(i+.5)*bay
        wall.panel(s, .55, bay-.75, 7.3, GLASS, .06)
        if i % 3 == 1:
            wall.panel(s, 2.75, bay*.3, 2.5, LAMP, .1)
        if m.detail:
            wall.panel(s, 4.1, bay-.75, .16, FRAME, .12)
            wall.panel(s, .55, .11, 7.3, FRAME, .12)
    for s in (12.5, 24.8, 37.1):
        m.light(*wall.xy(s, .9), 4.2, 6.5, "ffd6a0")


def west_end(m):
    wall = m.wall(FOLD[0][:2], FOLD[1][:2])
    s = wall.length/2
    top = 125.6
    wall.panel(s, 24.5, 5.9, top-24.5, BLUE, .04)
    for i, u in enumerate((s-1.75, s+1.75)):
        strip(m, wall, u, 1.75, 24.5, top, 3+i)
    if m.detail:
        for u in (s-3.05, s+3.05):
            wall.box(u, 24.5, .2, .3, top-24.4, TAN, .1)
        wall.box(s, top, 6.3, .3, .2, TAN, .1)


def east_end(m):
    """Full-width glazing with thin terraces, held under the folded cap."""
    wall = m.wall(FOLD[4][:2], FOLD[5][:2])
    s, w = wall.length/2, wall.length-1.1
    low, top = floor(1), 126.6
    strip(m, wall, s, w, low, top, 6, 6, rooms=False)
    wall.panel(s, low, 2.2, top-low, BLUE, .13)
    for bay, u in enumerate((4.2, wall.length-4.2)):
        for k in range(1, FLOORS):
            z = floor(k)
            if z > top-3:
                continue
            if occupied(4, bay+1, k):
                wall.panel(u+(1.7 if k % 2 else -1.7), z+.25, 1.5, 2.1, LAMP, .12)
            tint = STRIPES.get(k, SLAB)
            if m.detail:
                wall.box(u, z-.13, 6.1, 1, .26, tint, .5)
                wall.panel(u, z+.2, 6, .88, RAIL, .96)
            else:
                wall.panel(u, z-.13, 6.1, .3, tint, .16)


def crown(m):
    """The folded parapet. Its height changes at every bend."""
    n = len(FOLD)
    inner = []
    for i in range(n):
        # Offset each corner along its mitre to give the parapet its real thickness.
        px, py, _ = FOLD[i-1]
        x, y, z = FOLD[i]
        qx, qy, _ = FOLD[(i+1) % n]
        a, b = ((px-x), (py-y)), ((qx-x), (qy-y))
        la, lb = (a[0]**2+a[1]**2)**.5, (b[0]**2+b[1]**2)**.5
        na, nb = (a[1]/la, -a[0]/la), (-b[1]/lb, b[0]/lb)
        k = 1+na[0]*nb[0]+na[1]*nb[1]
        inner.append((x+.55*(na[0]+nb[0])/k, y+.55*(na[1]+nb[1])/k, z))
    for i in range(n):
        j = (i+1) % n
        (ax, ay, az), (bx, by, bz) = FOLD[i], FOLD[j]
        (cx, cy, cz), (dx, dy, dz) = inner[i], inner[j]
        exposed = i in (0, 3, 4, 5)
        low = EAVE if exposed else DECK
        m.quad((ax, ay, low), (bx, by, low), (bx, by, bz), (ax, ay, az), TAN)
        m.quad((ax, ay, az), (bx, by, bz), (dx, dy, dz), (cx, cy, cz), WHITE)
        m.quad((dx, dy, DECK), (cx, cy, DECK), (cx, cy, cz), (dx, dy, dz), TAN)
    # The east end is capped by a broad sloping concrete roof.
    a, b = inner[4], inner[5]
    c, d = (26.23, 11.2, 134.5), (21.32, -9.25, 135.6)
    m.quad((*a[:2], 135.55), (*b[:2], 134.45), c, d, WHITE)
    m.quad((*c[:2], DECK), (*d[:2], DECK), d, c, TAN)


def rooftop(m):
    m.cap(BODY, DECK, ROOF)
    # Position, size and top of the measured machine rooms and equipment.
    for i, (x, y, w, d, top) in enumerate([
            (-18.9, 4.2, 8.4, 3.7, 132.5), (-12.4, -2.4, 5.5, 5.3, 133.0),
            (-.6, -3.2, 8.6, 6.0, 135.0), (7.1, 4.4, 7.3, 4.5, 135.4),
            (16.2, 6.3, 6.5, 4.1, 135.4), (6.3, -2.1, 3.8, 2.8, 132.5),
            (14.5, -1.5, 5.9, 3.5, 132.5), (13.3, -6.2, 2.6, 4.0, 132.6),
            (18.7, -5.7, 2.2, 3.4, 132.6), (7.8, -6.8, 4.1, 2.5, 132.5)]):
        m.box(x, y, DECK, w, d, top-DECK, WHITE if i in (0, 1, 2) else PLANT, bottom=False)
        if i in (3, 4):
            m.column(x, y, top, 1.55, .3, WHITE, 16 if m.detail else 8, cap=DARK)
            if m.detail:
                m.box(x, y, top+.31, 2.7, .3, .08, PLANT, .5, bottom=False)
                m.box(x, y, top+.31, .3, 2.7, .08, PLANT, .5, bottom=False)
        elif m.detail and i > 4:
            n = 2 if min(w, d) > 2.6 else 1
            for j in range(3):
                for h in range(n):
                    u, v = (j-1)*max(w, d)*.31, (h-(n-1)/2)*1.35
                    p, q = (u, v) if w >= d else (v, u)
                    m.column(x+p, y+q, top, .5, .12, DARK, 8)
    if m.detail:
        # Cross walls and pipe runs between the machine rooms.
        m.box(-23.3, 4.8, DECK, .4, 4.6, 6.2, WHITE, bottom=False)
        m.box(-23.3, -5.2, DECK, .4, 2.6, 5.0, WHITE, bottom=False)
        m.box(-5.1, 1.8, DECK, .4, 4.8, 5.0, WHITE, bottom=False)
        m.box(-5.6, 1.6, DECK+.5, 30, .35, .35, PLANT)
        m.box(12, 1.2, DECK+.9, 14, .5, .5, PLANT)
    # Flat margins beside the folds carry a low white parapet.
    for a, b in ((BODY[1], BODY[2]), (BODY[2], BODY[3]), (BODY[3], BODY[4]),
                 (BODY[7], BODY[8]), (BODY[8], BODY[9])):
        wall = m.wall(a, b)
        s = wall.length/2
        m.quad(wall.pt(0, EAVE, 0), wall.pt(2*s, EAVE, 0),
               wall.pt(2*s, EAVE, -.35), wall.pt(0, EAVE, -.35), WHITE)
        m.quad(wall.pt(2*s, DECK, -.35), wall.pt(0, DECK, -.35),
               wall.pt(0, EAVE, -.35), wall.pt(2*s, EAVE, -.35), WHITE)


def build(m):
    walls = m.walls(BODY)
    for i, wall in enumerate(walls):
        if i not in (2, 7):
            wall.panel(wall.length/2, 0, wall.length, EAVE,
                       TAN if i in (4, 5, 6, 10) else WHITE, 0)
    long_side(m, walls[2], 1, SOUTH, 0, 4.2, 47.3)
    strip(m, walls[2], 46.15, 2.1, floor(0), HEAD, 5)
    lobby(m, walls[2])
    long_side(m, walls[7], 2, NORTH, 8, .5, 52.6)
    west_end(m)
    east_end(m)
    crown(m)
    rooftop(m)
