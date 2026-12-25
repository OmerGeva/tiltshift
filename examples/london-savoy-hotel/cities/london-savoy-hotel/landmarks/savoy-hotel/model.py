"""The Savoy, between the Strand (negative Y) and Savoy Place (positive Y).

Outline corners come from one generalized OS OpenMap Local record. Heights,
floor lines, light wells and roof slopes are estimates from storey counts.
"""
from math import cos, hypot, pi, sin, tau

from art import (ashlar, brass, clear_glass, glass, lit, masonry, metal,
                 pavers, shingle, warm, washed)

# Hotel, forecourt and Strand ranges. The river canopy spans a public road, so
# only its first 4.2 m over the pavement belongs to the lot.
OUTLINE = [
    (5.26, -43.85), (8.05, -41.4), (10.02, -40.4), (9.98, -13.79), (18.64, -14.07),
    (18.19, -44.28), (43.85, -45.01), (43.09, -27.33), (20.47, -26.7), (20.46, -23.89),
    (41.33, -24.41), (38.38, 12.02), (31.72, 19.24), (30.64, 23.62), (34.54, 49.54),
    (36.43, 71.12), (19.49, 73.63), (20.19, 77.85), (.31, 80.82), (-.38, 76.58),
    (-18.81, 79.16), (-23.04, 29.2), (-2.54, 26.37), (-2.76, 18.68),
    (-24, 20.53), (-28.52, 16.97), (-41.72, 12.54), (-44.59, -26.27), (-88.78, -22.09),
    (-89.02, -40.59), (-86.51, -42.58), (-77.51, -42.9), (-77.48, -40.31)]

PLACE = dict(
    name="The Savoy", at=[-0.12048, 51.51025], angle=213.2, group="attraction",
    view=[-4, 26, 17, 17.75, 57, -52], detail=62, replace=[OUTLINE],
    lot=dict(surface="plaza", ground=[
        (44.9, -46), (44.1, -26.3), (42.4, -24.4), (39.4, 12.4), (32.8, 19.6), (31.8, 23.6),
        (35.6, 49.4), (37.5, 72), (20.3, 74.5), (20.6, 78.1), (-.1, 81.2), (-.8, 77.7), (-19.7, 80.3), (-24.2, 28.3), (-3.7, 25.4), (-3.7, 19.8),
        (-24.4, 21.6), (-29, 18), (-42.6, 13.4), (-45.5, -25.2), (-89.9, -21), (-90.1, -41),
        (-87, -43.7), (-76.5, -44), (-76.5, -41.4), (5, -45)],
        driveway=dict(path=[(14.25, -14), (14.2, -44.9)], width=5.2, color="54575a")))

STONE = ashlar("ddd8cb")
RIVER = ashlar("e8e4da")
TRIM = masonry("f0ece1")
SHADE = masonry("b9b3a6")
BASE = ashlar("aaa79f")
PANTILE = shingle("5b7768")
SLATE = shingle("6f7976")
LEAD = metal("7d8483")
STEEL = metal("a9adab")
BRONZE = metal("6d5545")
GILT = brass("d8a441")
DARK = glass("3a4954")
ROOM = warm("c7a273")
STRIP = lit("ffd070")
ROAD = "54575a"


def inset(ring, d):
    """Move every side of a counterclockwise ring inward by d metres."""
    out = []
    for i, (x, y) in enumerate(ring):
        (px, py), (qx, qy) = ring[i-1], ring[(i+1) % len(ring)]
        a, b = hypot(x-px, y-py), hypot(qx-x, qy-y)
        ux, uy, vx, vy = (x-px)/a, (y-py)/a, (qx-x)/b, (qy-y)/b
        k = d/(1+ux*vx+uy*vy)
        out.append((x-k*(uy+vy), y+k*(ux+vx)))
    return out


def rect(w, s, e, n):
    return [(w, s), (e, s), (e, n), (w, n)]


def occupied(seed, bay, floor):
    return (seed*7+bay*13+floor*17+bay*floor*5) % 29 < 6


def cornice(m, ring, z, h=.7, out=.75):
    m.prism(inset(ring, -out), z, z+h, TRIM, cap=False)
    m.cap(inset(ring, -out), z+h, TRIM, holes=[inset(ring, .2)])
    if m.detail:
        m.cap(inset(ring, -out)[::-1], z, SHADE, holes=[ring])
        m.prism(inset(ring, -.3), z-.55, z, SHADE, cap=False)


def mansard(m, ring, z, h, run, tint, hole=()):
    top = inset(ring, run)
    m.sides(ring, z, top, z+h, tint)
    m.cap(top, z+h, LEAD, holes=[hole] if hole else ())


def windows(m, wall, seed, floors, n, w, margin=1.2, first=0, span=None, rear=False):
    """Same occupied rooms at both levels. Trim appears close up."""
    span = span or wall.length
    for f, (z, h) in enumerate(floors):
        for i in range(n):
            s = first+margin+(span-2*margin)*(i+.5)/n
            on = occupied(seed, i, f)
            if m.detail or on or not rear:
                wall.panel(s, z, w, h, ROOM if on else DARK, .07)
            if m.detail and rear:
                wall.panel(s, z-.2, w+.3, .2, TRIM, .12)
            elif m.detail:
                wall.panel(s, z-.24, w+.4, .24, TRIM, .16)
                wall.panel(s, z+h, w+.3, .22, TRIM, .13)
                wall.panel(s, z+h*.62, w, .09, TRIM, .11)
                wall.panel(s, z, .09, h, TRIM, .11)


def band(m, wall, z, h=.35, out=.3):
    if m.detail:
        wall.box(wall.length/2, z, wall.length, out*2, h, TRIM)
    else:
        wall.panel(wall.length/2, z, wall.length, h, TRIM, out)


def dormer(m, wall, s, z, w, h, seed, tint=TRIM):
    a, b, c, d = [wall.xy(t, o) for t, o in ((s-w/2, -1.9), (s-w/2, 0), (s+w/2, 0), (s+w/2, -1.9))]
    for p, q in ((a, b), (b, c), (c, d)):
        m.quad((*p, z), (*q, z), (*q, z+h), (*p, z+h), tint)
    m.quad((*b, z+h), (*c, z+h), (*d, z+h), (*a, z+h), LEAD)
    pane = ROOM if occupied(seed, int(s*3), 2) else DARK
    if m.detail or pane is ROOM:
        wall.panel(s, z+.35, w-.45, h-.75, pane, .05)
    if m.detail:
        for t in ([0] if w < 2 else [-w/6, w/6]):
            wall.panel(s+t, z+.35, .1, h-.75, tint, .09)
        m.box(*wall.xy(s, -.85), z+h, w+.35, 2.2, .16, TRIM, wall.angle, bottom=False)


def chimney(m, x, y, z, w, d, h, a=0):
    if not m.detail:
        m.box(x, y, z, w, d, h+.3, STONE, a, top=TRIM, bottom=False)
        return
    m.box(x, y, z, w, d, h, STONE, a, bottom=False)
    m.box(x, y, z+h, w+.35, d+.35, .3, TRIM, a)
    for t in (-w/4, w/4):
        m.column(x+t, y, z+h+.3, .24, .65, masonry("b5836a"), 6)


def river(m):
    ring = [(36.43, 71.12), (-18.81, 79.16), (-23.04, 29.2), (-2.54, 26.37), (30.9, 25.1), (34.54, 49.54)]
    court = rect(1, 41, 15, 58)
    m.prism(ring, 0, 4.4, BASE, cap=False)
    m.prism(ring, 4.4, 31.4, RIVER, cap=False)
    cornice(m, ring, 31.4, .9, 1.05)
    mansard(m, ring, 32.3, 4.5, 2.1, PANTILE, court[::-1])
    # A light well with the restored glass cupola at its foot.
    m.sides(court[::-1], 9, court[::-1], 36.8, STONE)
    m.cap(court, 9, SHADE)
    m.dome(8, 49.5, 9.05, 4.6, 3.1, glass("7ea39d"), 16 if m.detail else 10, 4 if m.detail else 2)
    if m.detail:
        for i in range(8):
            c, s = cos(i*pi/4), sin(i*pi/4)
            m.beam((8+4.65*c, 49.5+4.65*s, 9.1), (8+3.3*c, 49.5+3.3*s, 11.3), .07, TRIM, 4)
            m.beam((8+3.3*c, 49.5+3.3*s, 11.3), (8, 49.5, 12.25), .07, TRIM, 4)
    m.light(8, 49.5, 12, 7, "ffd49a")

    front, east, north2, north, west2, west = m.walls(ring)
    mid = front.length/2
    bays = [0, 6.6, 12.5, 18.3, 24.2]
    bays = [-b for b in bays[:0:-1]]+bays
    floors = [11.1+3.38*i for i in range(6)]
    for f, z in enumerate(floors):
        for i, b in enumerate(bays):
            w = 4.5 if b == 0 else 3.35
            front.panel(mid+b, z, w, 2.25, ROOM if occupied(3, i, f) else DARK, .08)
            if m.detail:
                for t in (-.25, 0, .25):
                    front.panel(mid+b+t*w, z, .1, 2.25, BRONZE, .12)
                front.panel(mid+b, z+1.55, w, .09, BRONZE, .12)
                front.panel(mid+b, z-.7, w, .55, TRIM, .13)
        # Single bathroom lights sit in the solid strips between bedrooms.
        for i, (a, b) in enumerate(zip(bays, bays[1:])):
            on = occupied(8, i, f)
            if m.detail or on:
                front.panel(mid+(a+b)/2, z+.45, .72, 1.3, ROOM if on else DARK, .46)
    for i, (a, b) in enumerate(zip(bays, bays[1:])):
        s = mid+(a+b)/2
        front.box(s, 10.2, 1.9, .8, 21.2, RIVER)
        if m.detail:
            for t in (-1.12, 1.12):
                front.box(s+t, 10.4, .34, 1.15, 16.8, TRIM)
            front.box(s, 30, 1.5, 1.3, .3, TRIM)
        if i in (0, 1, 6, 7):  # small rounded balconies below the top floor
            x, y = front.xy(s, .45)
            n = 8 if m.detail else 5
            m.column(x, y, 26.6, .25, .8, TRIM, n, .95, cap=False)
            m.column(x, y, 27.4, .95, .95, TRIM, n)
    for s in (1.05, front.length-1.05):
        front.box(s, 4.4, 2.1, .7, 27, RIVER)
    band(m, front, 27.1, .45, .4)
    band(m, front, 13.75, .4, .4)
    band(m, front, 10.1, .5, .55)
    band(m, front, 4.2, .4, .4)

    # Restaurant level. The centre is a projecting bronze loggia.
    front.box(mid, 5, 31, 2.8, 4.9, BRONZE, top=LEAD)
    for i in range(9):
        s = mid+(i-4)*3.4
        front.panel(s, 5.9, 2.75, 3.1, ROOM if i in (1, 2, 5, 7) else DARK, 1.46)
        if m.detail:
            front.panel(s, 8, 2.75, .1, BRONZE, 1.5)
            front.panel(s, 5.9, .1, 3.1, BRONZE, 1.5)
    for b in (-24.2, -18.3, 18.3, 24.2):
        front.panel(mid+b, 5.2, 3.9, 4.2, ROOM if b in (-18.3, 24.2) else DARK, .1)
        if m.detail:
            for t in (-.65, .65):
                front.panel(mid+b+t, 5.2, .11, 4.2, BRONZE, .15)
            front.panel(mid+b, 8, 3.9, .12, BRONZE, .15)
    for b in (-24.2, -18.3, -12.5, 12.5, 18.3, 24.2):
        front.panel(mid+b, .9, 2.2, 2.5, DARK, .1)

    roofs = [(0, 4.3), (6.6, 2.7), (12.5, 2.7), (18.3, 2.7), (21.6, 1.3), (24.5, 2.6)]
    for b, w in roofs:
        for q in ([0] if b == 0 else [-b, b]):
            dormer(m, front, mid+q, 32.7, w, 2.7, 5)

    flat = [(z, 2.05) for z in floors]
    windows(m, east, 11, [(5.4, 3)]+flat, 12, 1.65)
    windows(m, west2, 14, [(5.4, 3)]+flat, 6, 1.65)
    windows(m, west, 17, [(5.4, 3)]+flat, 5, 1.8)
    windows(m, north, 20, flat[1:], 8, 1.5, rear=True)
    windows(m, north2, 21, flat, 5, 1.5, rear=True)
    for i, wall in enumerate(m.walls(court[::-1])):
        windows(m, wall, 24+i, flat[1:], 4, 1.4, rear=True)
    for wall in (east, west):
        band(m, wall, 10.1, .4, .35)
        band(m, wall, 27.1, .4, .35)
        for i in range(4):
            dormer(m, wall, wall.length*(i+.5)/4, 32.7, 2.2, 2.6, 9)
        if m.detail:  # surviving side balconies
            for z in floors[:4]:
                wall.box(wall.length*(.12 if wall is east else .88), z-.45, 5, 2, .2, TRIM)
                wall.panel(wall.length*(.12 if wall is east else .88), z-.25, 5, .85, BRONZE, 1)

    a = front.angle
    for s, w in ((9.4, 1.9), (20.9, 2), (34.6, 2), (45, 2.1), (53, 1.8)):
        chimney(m, *front.xy(s, -3.4), 36.7, w, 1.1, 1.1, a)
    chimney(m, *front.xy(22, -7.5), 36.7, 2.7, 1.6, 3.5, a)
    m.box(*front.xy(39.5, -8), 36.7, 7, 4, 1.7, metal("59605f"), a, bottom=False)
    m.box(*front.xy(5.8, -6.5), 36.7, 5.6, 4.5, 2, STONE, a, top=LEAD, bottom=False)
    for x, y in ((-15, 42), (-13, 58), (27, 40), (26, 56), (8, 33)):
        chimney(m, x, y, 36.7, 1.5, 2.6, 1.6)
    x, y = front.xy(mid, -5.5)
    m.beam((x, y, 36.7), (x, y, 48.5), .13, "eeeeea", 5, .07)
    for t in range(3):
        c, s = 1.7*cos(t*tau/3), 1.7*sin(t*tau/3)
        m.wire((x+c, y+s, 36.7), (x, y, 41), .06, STEEL)
    if m.detail:
        for p, q in zip(inset(ring, 2.4), inset(ring, 2.4)[1:]):
            m.wire((*p, 37.8), (*q, 37.8), .035, STEEL)

    # Uplights along the river order, as at night today.
    for b in (-21.2, -9.5, 9.5, 21.2):
        m.light(*front.xy(mid+b, 1.4), 14.6, 6, "fff0d8")
        m.light(*front.xy(mid+b, 1.4), 28.5, 5, "fff0d8")
    river_canopy(m)


def river_canopy(m):
    """Three shallow concrete waves over the Savoy Place entrance."""
    a, b, c, d = (19.49, 73.63), (21.23, 84.17), (1.34, 87.17), (-.38, 76.58)
    n = 24 if m.detail else 8

    def at(t, v, dz=0):
        x0, y0 = a[0]+(d[0]-a[0])*t, a[1]+(d[1]-a[1])*t
        x1, y1 = b[0]+(c[0]-b[0])*t, b[1]+(c[1]-b[1])*t
        arch = cos((t-.5)*4*pi/1.34)
        return (x0+(x1-x0)*v, y0+(y1-y0)*v, 4.35+.8*arch+dz)
    concrete = masonry("e3ddcf")
    for i in range(n):
        t, u = i/n, (i+1)/n
        m.quad(at(t, 0, .28), at(t, 1, .28), at(u, 1, .28), at(u, 0, .28), concrete)
        m.quad(at(t, 0), at(u, 0), at(u, 1), at(t, 1), washed("ecd9ab"))
        m.quad(at(t, 1), at(u, 1), at(u, 1, .28), at(t, 1, .28), concrete)
        if m.detail:
            m.quad(at(t, .02, -.04), at(t+.006, .02, -.04), at(t+.006, .98, -.04), at(t, .98, -.04), SHADE)
    for t in (0, 1):
        p = [at(t, 0), at(t, 1), at(t, 1, .28), at(t, 0, .28)]
        m.quad(*(p[::-1] if t == 0 else p), concrete)
    for t in (.17, .83):
        for v in (.12, .92):
            x, y, z = at(t, v)
            m.column(x, y, 0, .33, z, concrete, 8, cap=False)
    x, y, _ = at(.5, .45)
    m.light(x, y, 3.4, 8, "ffd79a")


def turret(m, x, y, r, z, dome=True):
    """Buttressed corner lantern, three storeys over the main cornice."""
    n = 16 if m.detail else 12
    m.column(x, y, z, r, 32.2-z, STONE, n, cap=False)
    m.column(x, y, 32.2, r+.45, .5, TRIM, n)
    if dome:
        k = 4 if m.detail else 2
        steps = [(r*cos(i*pi/2/k), 32.7+3.7*sin(i*pi/2/k)) for i in range(k+1)]
        for (r1, z1), (r2, z2) in zip(steps, steps[1:]):
            m.column(x, y, z1, r1, z2-z1, SHADE, n, max(r2, .01), cap=False)
        m.column(x, y, 36.3, .16, .8, STEEL, 6)
        m.ellipsoid(x, y, 37.4, .45, .45, .45, TRIM, 6, 4)
    floors = [z0 for z0 in (6.1, 9.8, 13.5, 17.2, 20.7, 24.2, 26.9, 29.7) if z0 > z]
    side = 2*r*sin(pi/n)
    for f, z0 in enumerate(floors):
        for i in range(n):
            if i % (n//4) == 0:
                continue
            a = (i+.5)*tau/n
            e = r*cos(pi/n)+.07
            cx, cy = x+e*cos(a), y+e*sin(a)
            tx, ty = -sin(a)*side*.38, cos(a)*side*.38
            on = occupied(23, i*4//n, f)
            if m.detail or z0 > 23:
                m.quad((cx-tx, cy-ty, z0), (cx+tx, cy+ty, z0), (cx+tx, cy+ty, z0+1.75),
                       (cx-tx, cy-ty, z0+1.75), ROOM if on else DARK)
        if m.detail:
            m.column(x, y, z0-.62, r+.17, .3, TRIM, n)
    for i in range(4):
        a = (i*n//4+.5)*tau/n
        cx, cy = x+(r+.1)*cos(a), y+(r+.1)*sin(a)
        m.box(cx, cy, z, .9, 1.25, 33.1-z, TRIM, a, bottom=False)
        if m.detail:
            m.ellipsoid(cx, cy, 33.55, .4, .4, .45, TRIM, 6, 4)


def shopfronts(m, wall, n):
    for i in range(n):
        s = wall.length*(i+.5)/n
        w = wall.length/n
        wall.panel(s, .55, w-1, 3.35, ROOM if i % 5 == 1 else DARK, .08)
        if m.detail:
            wall.box(s-w/2+.35, 0, .55, .6, 4.5, TRIM)
            wall.panel(s, 2.95, w-1, .12, BRONZE, .13)
    band(m, wall, 4.45, .55, .45)


STRAND_FLOORS = [(6.1, 2.1), (9.8, 2.1), (13.5, 2.1), (17.2, 2), (20.7, 1.8)]


def strand(m):
    ring = [(10, -40.4), (10, 8), (-4, 8), (-4, -26.3), (-26, -26.3), (-26, 15.5), (-41.72, 12.54),
            (-44.59, -26.27), (-88.78, -22.09), (-89.02, -40.59), (-86.51, -42.58),
            (-77.51, -42.9), (-77.48, -40.31), (5.26, -43.85)]
    m.prism(ring, 0, 23.4, STONE, cap=False)
    cornice(m, ring, 23.4)
    mansard(m, ring, 24.1, 6, 2.5, SLATE)
    walls = m.walls(ring)
    flank, front = walls[0], walls[12]
    windows(m, front, 31, STRAND_FLOORS, 23, 1.75)
    windows(m, walls[10], 32, STRAND_FLOORS, 3, 1.6)
    windows(m, walls[8], 33, STRAND_FLOORS, 5, 1.6, rear=True)
    windows(m, walls[7], 34, STRAND_FLOORS, 11, 1.5, rear=True)
    windows(m, walls[6], 35, STRAND_FLOORS, 9, 1.5, rear=True)
    for i, (k, n) in enumerate(((2, 8), (3, 5), (4, 8), (5, 4))):
        windows(m, walls[k], 37+i, STRAND_FLOORS[2:], n, 1.5, rear=True)
    windows(m, flank, 36, STRAND_FLOORS, 12, 1.65, first=5)
    shopfronts(m, front, 12)
    for i in range(14):
        dormer(m, front, 4+i*5.55, 24.7, 1.9, 2.5, i)
    for i in range(7):
        dormer(m, flank, 10+i*5.4, 24.7, 1.7, 2.3, i+3)
    for i in range(6):
        dormer(m, walls[7], 4+i*7, 24.7, 1.8, 2.3, i+6)
    # Shallow full-height pavilions divide the long street front.
    for s in (12.5, 34, 55.5):
        front.box(s, 5, .8, 1.2, 18.4, TRIM)
        front.box(s+7.2, 5, .8, 1.2, 18.4, TRIM)
        if m.detail:
            front.box(s+3.6, 9, 6.6, 1.5, .28, TRIM)
            front.panel(s+3.6, 9.28, 6.6, .75, SHADE, .74)
    for wall in (front, flank):
        band(m, wall, 8.9, .3, .3)
        band(m, wall, 20, .3, .3)
        if m.detail:
            band(m, wall, 12.6, .22, .2)
            band(m, wall, 16.3, .22, .2)
    for x, y in ((-70, -31), (-55, -33), (-37, -33), (-20, -35), (-8, -34), (3, -20), (3, -5), (-34, -12), (-34, 4)):
        chimney(m, x, y, 30, 2.6, 1.3, 2.2, pi/2 if y > -30 else 0)
    turret(m, 4.9, -38.7, 4.9, 4.4)
    turret(m, 7.6, 5.2, 2.6, 23.4, dome=False)
    # Low roofs in the middle court.
    m.cap(rect(-26, -26.3, -4, 8), 9.5, LEAD)
    for y in (-18, -9, 0):
        m.prism(rect(-21, y-2, -9, y+2), 9.55, 11.1, glass("5f7b83"), roof=rect(-20.8, y-.1, -9.2, y+.1))


def tailor(m):
    """Separate range on the west side of Savoy Court."""
    ring = [(18.19, -44.28), (43.85, -45.01), (43.09, -27.33), (20.47, -26.7), (18.35, -26.7)]
    m.prism(ring, 0, 23.4, STONE, cap=False)
    cornice(m, ring, 23.4)
    mansard(m, ring[:3]+ring[4:], 24.1, 6, 2.5, SLATE)
    front, west, south, _, court = m.walls(ring)
    windows(m, front, 41, STRAND_FLOORS, 8, 1.7)
    windows(m, west, 42, STRAND_FLOORS, 5, 1.5)
    windows(m, south, 43, STRAND_FLOORS[1:], 6, 1.5, rear=True)
    windows(m, court, 44, STRAND_FLOORS, 5, 1.6)
    shopfronts(m, front, 5)
    for i in range(3):
        dormer(m, front, 11+i*5, 24.7, 2, 2.6, i+2)
    for i in range(2):
        dormer(m, court, 3+i*4.5, 24.7, 1.7, 2.3, i)
    for wall in (front, court):
        band(m, wall, 8.9, .3, .3)
        band(m, wall, 20, .3, .3)
    turret(m, 23.1, -39.4, 4.75, 23.4)
    chimney(m, 37, -36, 30, 1.3, 3, 2.2)


def forecourt(m):
    m.box(14.3, -18.4, 0, 8.4, 52.9, .07, ROAD, bottom=False)
    # Entrance range, with a two-storey arcade under a green hipped roof.
    ring = rect(-12, 8, 22, 18.9)
    m.prism(ring, 0, 27.9, STONE, cap=False)
    cornice(m, ring, 27.9, .8, .9)
    mansard(m, ring, 28.7, 5, 2.9, PANTILE)
    front, west, south, _ = m.walls(ring)
    rows = [(7.5, 1.9), (10.9, 1.9), (14.3, 1.9), (17.5, 1.8)]
    windows(m, front, 51, rows, 4, 1.5, margin=.4, first=22, span=12)
    windows(m, west, 52, rows+[(21, 2), (24.6, 1.8)], 3, 1.4)
    windows(m, south, 53, rows[1:]+[(21, 2), (24.6, 1.8)], 9, 1.4, rear=True)
    for i in range(4):
        s = 22.4+11.2*(i+.5)/4
        for f, z in enumerate((20.8, 24.1)):
            tint = ROOM if occupied(55, i, f) else DARK
            if m.detail and f:
                front.arch(s, z, 1.7, 2.1, tint, .1, 6)
            else:
                front.panel(s, z, 1.5, 1.9, tint, .1)
        dormer(m, front, s, 29.1, 1.5, 1.8, i)
    for i in range(5):
        if m.detail:
            m.column(*front.xy(22.4+i*2.8, .2), 20.4, .36, 6.7, TRIM, 8, cap=False)
        else:
            front.panel(22.4+i*2.8, 20.4, .7, 6.7, TRIM, .3)
    band(m, front, 19.8, .5, .45)
    band(m, front, 26.9, .5, .4)
    for x in (12, -2):
        chimney(m, x, 13.4, 33.6, 2, 1.3, 2.6)
    m.prism(rect(-26, 8, -12, 18.8), 0, 21, STONE, cap=LEAD)

    # Steel and glass awning behind a blank pediment fascia.
    m.box(15.2, -3.1, 6.1, 10.3, 21.6, .35, STEEL, top=glass("70848a"))
    if m.detail:
        for i in range(1, 8):
            m.box(15.2, -14+i*2.7, 6.46, 10.2, .16, .14, STEEL, bottom=False)
        for i in range(1, 4):
            m.box(10+i*2.6, -3.1, 6.46, .16, 21.4, .14, STEEL, bottom=False)
    fascia = [(9.98, 6.45), (18.64, 6.45), (18.64, 7.7), (15.6, 8.55), (13, 8.55), (9.98, 7.7)]
    for y, rev in ((-14.65, False), (-14.2, True)):
        p = [(x, y, z) for x, z in fascia]
        p = p[::-1] if rev else p
        for i in range(1, 5):
            m.tri(p[0], p[i], p[i+1], STEEL)
    for (x1, z1), (x2, z2) in zip(fascia[2:], fascia[3:]):
        m.quad((x1, -14.65, z1), (x1, -14.2, z1), (x2, -14.2, z2), (x2, -14.65, z2), STEEL)
    m.box(14.3, -14.75, 6.05, 7.4, .3, .32, STRIP)
    for x in (10.75, 17.85):
        m.box(x, -14.9, 5.5, 1.5, .8, .95, STRIP, top=STEEL)
    m.quad((10, 7.9, .1), (20.4, 7.9, .1), (20.4, 7.9, 6), (10, 7.9, 6), masonry("4a4540"))
    for i in range(5):  # coupled banded columns around the doors
        x = 11+i*2.1
        if m.detail:
            for k in range(6):
                m.column(x, 7.6, k, .32, 1, TRIM if k % 2 else masonry("2f2d2b"), 8, cap=False)
        if i in (1, 2):
            m.box(x+1.05, 7.75, .1, 1.1, .1, 2.7, ROOM)
    for x, w in ((10.75, 1.5), (17.45, 1.6)):
        m.box(x, -26.9, 3.75, w, 23.5, .3, STEEL)
        edge = x+.79 if x < 14 else x-.84
        m.box(edge, -26.9, 3.72, .1, 23.5, .36, STRIP)
        m.light(x, -20, 3.3, 5, "ffd58a")
        m.light(x, -33, 3.3, 5, "ffd58a")
    m.light(14.3, -8, 5.2, 9, "ffd9a0")

    # Gilt standing figure of 1904, reduced to a few turned shapes.
    x, y = 14.3, -14.4
    m.box(x, y, 8.5, 1.3, .8, .25, GILT)
    m.column(x, y, 8.75, .5, 1.5, GILT, 6, .36)
    m.column(x, y, 10.25, .44, .75, GILT, 6, .24)
    m.ellipsoid(x, y, 11.25, .22, .22, .28, GILT, 6, 4)
    m.beam((x-.62, y, 8.75), (x-.62, y, 12.6), .06, GILT, 4)
    m.beam((x-.62, y, 10.4), (x, y, 10.7), .12, GILT, 4)
    m.box(x+.55, y-.1, 8.95, .62, .16, 1.15, GILT)
    for i, tint in enumerate(("33705a", "2f3e61", "9a3b39", "3a5d8a", "d6d5cd", "9a3b39")):
        px = 10.9+i*.75 if i < 3 else 13.9+i*.75
        lean = -.35 if i < 3 else .35
        m.beam((px, -13.9, 6.5), (px+lean, -14.2, 12.4), .05, "f3f1e9", 4)
        for q in (0, 1):
            pts = [(px+lean*.95, -14.2, 12.2), (px+lean*.7, -14.15, 10.2),
                   (px+lean*.7+.5, -14.4, 9.9), (px+lean*.95+.55, -14.4, 11.7)]
            m.quad(*(pts[::-1] if q else pts), tint)
    if m.detail:
        for px in (12.05, 16.35):
            for py in (-37, -33, -29, -25, -21):
                m.box(px, py, .07, .6, 2.6, .45, "343735", bottom=False)
                m.box(px, py, .52, .5, 2.5, .6, "456b42", bottom=False)


def theatre(m):
    """Lower range over the theatre, with the glazed roof pool of 2010."""
    ring = [(20.46, -23.89), (41.33, -24.41), (38.38, 12.02), (31.72, 19.24), (30.9, 25.1),
            (-2.54, 26.3), (-2.6, 18.9), (22, 18.9), (22, 8), (20.46, 8)]
    m.prism(ring, 0, 12.6, STONE, cap=LEAD)
    walls = m.walls(ring)
    band(m, walls[9], 11.9, .7, .5)
    band(m, walls[1], 11.9, .7, .4)
    windows(m, walls[1], 61, [(2.2, 2), (5.8, 2), (9.2, 1.8)], 9, 1.5)
    windows(m, walls[9], 62, [(8.6, 2)], 7, 1.4)
    pool = rect(26, -12, 36, 5)
    m.prism(pool, 12.65, 16.1, glass("5d7d84"), cap=metal("9aa5a5"))
    if m.detail:
        for w in m.walls(pool):
            for i in range(1, 6):
                w.panel(w.length*i/6, 12.7, .14, 3.3, STEEL, .05)
    m.box(31, -3.5, 16.1, 4, 10, .5, clear_glass("a9cdd0"), bottom=False)
    for x, y in ((28, -19), (34, -18), (28, 12)):
        m.box(x, y, 12.65, 3.2, 2.4, 1.5, LEAD, bottom=False)


def build(m):
    river(m)
    strand(m)
    tailor(m)
    theatre(m)
    forecourt(m)
