"""Slim Nassau Street tower: concrete frame, flared X braces and two open crowns.

Local -Y faces Nassau Street, +X faces Temple Court (northeast), and -X is the
lot-line wall. Both crowns stand over the +X corner bays.
"""
from art import glass, metal, rectangle, warm

PLACE = dict(name="The Beekman Residences", at=[-74.00716326, 40.71101468],
             angle=42.686, group="tower", detail=85, replace=[[0, 0, 7, 7]],
             anchor=[0, 0, 209.4], view=[0, 0, 108, 17.2, 53, -112])

BASE = [(-7.56, -15.35), (7.98, -15.33), (7.96, 15.03), (-8.38, 15.66)]
X, Y, INNER = 7.8, 15, 6.4        # the +X centre bays sit back from the corners
SHAFT = [(-X, -Y), (X, -Y), (X, -7.5), (INNER, -7.5),
         (INNER, 7.5), (X, 7.5), (X, Y), (-X, Y)]
CONCRETE = "c8c2b4"
BRACE = "dedace"
INFILL = "bbb2a1"
SLAB = "b5b0a5"
LOUVRE = "46525a"
WHITE = metal("eceeea")
BRONZE = metal("806747")
BLUE = glass("4b7086")
PANES = [glass("587e92"), glass("67899a"), glass("426579")]
BELTS = (46, 111, 181.35)
FLOORS = ((54, 16, 12), (119, 17, 30))
STOREY = (111-54)/16


def fronts(m):
    """Glazed shaft walls with their bay counts."""
    return [(m.wall((-X, -Y), (X, -Y)), 2),
            (m.wall((X, -Y), (X, -7.5)), 1),
            (m.wall((INNER, -7.5), (INNER, 7.5)), 2),
            (m.wall((X, 7.5), (X, Y)), 1),
            (m.wall((X, Y), (-X, Y)), 2)]


def occupied(floor, side, half):
    seed = (floor*7919 + side*104729 + half*1299709) & 0xffffffff
    seed = ((seed ^ seed >> 13)*1274126177) & 0xffffffff
    return (seed ^ seed >> 16) % 100


def windows(m, wall, side, n, bottom, step, count, start):
    w = wall.length/n
    for j in range(n):
        for f in range(count):
            for k in range(2):
                roll = occupied(start+f, side, j*2+k)
                if roll < 17:
                    # Daytime tint stays close to the glass. Only night lights it.
                    paint = warm("7c929b" if roll % 2 else "70899a")
                elif m.detail and roll < 62:
                    paint = PANES[roll % 3]
                else:
                    continue
                wall.panel((j+.5)*w+(k-.5)*(w-.9)/2, bottom+step*f+.34,
                           (w-.9)/2-.12, step-.42, paint, .07)
        if m.detail:
            for k in (-1, 0, 1):
                wall.panel((j+.5)*w+k*(w-.9)/4, bottom, .09, step*count,
                           metal("7d8c93"), .11)
    for f in range(count+1):
        wall.panel(wall.length/2, bottom+step*f-.14, wall.length, .3, SLAB, .24)


def brace(m, wall, s, z, w, h, out, solid=True, paint=BRACE):
    """A flat cast X: arms flare into a broad hub. One face per surface."""
    a, b, t = 1.3, .8, .62
    u, v = w/2, h/2
    ring = [(a, 0), (u, v-t), (u-t, v), (0, b), (t-u, v), (-u, v-t),
            (-a, 0), (-u, t-v), (t-u, -v), (0, -b), (u-t, -v), (u, t-v)]

    def at(i, depth):
        p, q = ring[i % 12]
        return wall.pt(s+p, z+v+q, depth)
    m.quad(at(0, out), at(3, out), at(6, out), at(9, out), paint)
    for i in (0, 3, 6, 9):
        m.quad(at(i, out), at(i+1, out), at(i+2, out), at(i+3, out), paint)
    if solid and m.detail:
        for i in range(12):
            if i % 3 != 1:
                m.quad(at(i, .08), at(i+1, .08), at(i+1, out), at(i, out), paint)


def belt(m, z):
    for wall, n in fronts(m):
        # The top belt is flush across the centre, above the open loggias.
        if n == 2 and wall.length < 15.2 and z > 180:
            wall = m.wall((X, -7.5), (X, 7.5))
        w = wall.length/n
        wall.panel(wall.length/2, z, wall.length, 8, LOUVRE, .05)
        if m.detail:
            for i in range(1, 16):
                if i != 8:
                    wall.panel(wall.length/2, z+i*.5, wall.length, .1, "66737a", .08)
        wall.panel(wall.length/2, z+3.9, wall.length, .2, SLAB, .12)
        for j in range(n):
            brace(m, wall, (j+.5)*w, z+.12, w-.7, 7.76, .3)
        for h in (z, z+8):
            wall.panel(wall.length/2, h-.17, wall.length, .34, SLAB, .33)


def lot_wall(m):
    """Mostly blank concrete with painted ribs and braces, and corner glazing."""
    wall = m.wall((-X, Y), (-X, -Y))
    low = m.wall(BASE[3], BASE[0])
    low.panel(low.length/2, 0, low.length, 46, INFILL, .05)
    for z in BELTS:
        wall.panel(15, z, 30, 8, INFILL, .05)
        for j in range(4):
            brace(m, wall, 3.75+7.5*j, z+.12, 7.4, 7.76, .16, False, "d8d2c5")
    for lo, count, start in FLOORS:
        hi = BELTS[1] if lo == 54 else BELTS[2]
        step = (hi-lo)/count
        wall.panel(15, lo, 23, hi-lo, INFILL, .05)
        for s in (7.5, 15, 22.5):
            wall.panel(s, lo, .85, hi-lo, "d8d2c5", .1)
        for k, s in enumerate((2.2, 27.8)):
            for f in range(count):
                if occupied(start+f, 6, k) < 17:
                    wall.panel(s, lo+step*f+.34, 2.3, step-.42, warm("7c929b"), .07)
            if m.detail:
                wall.panel(s, lo, .09, hi-lo, metal("7d8c93"), .11)
        for f in range(count+1):
            wall.panel(15, lo+step*f-.14, 30, .3, SLAB, .15)


def base(m):
    m.prism(BASE, -.6, 46, BLUE, cap="a7a69f")
    front, side, rear = (m.wall(*BASE[:2]), m.wall(*BASE[1:3]), m.wall(*BASE[2:4]))
    side.panel(side.length/2, 0, side.length, 46, INFILL, .05)  # party wall
    step = (46-6.4)/9
    windows(m, front, 7, 2, 6.4, step, 9, 0)
    windows(m, rear, 8, 2, 6.4, step, 9, 0)
    for wall in (front, rear):
        for s in (.42, wall.length/2, wall.length-.42):
            wall.box(s, 6.4, .84, .3, 39.6, CONCRETE, .1, top=False)
        wall.panel(wall.length/2, 0, wall.length, 6.4, "4a4742", .05)

    # Two street bays: granite piers, bronze canopies and gridded transoms.
    for s in (.62, front.length/2, front.length-.62):
        front.box(s, -.4, 1.24, .62, 6.5, "8f8a86", .2)
        if m.detail:
            front.box(s, .95, 1.34, .72, .16, "b4afa8", .2)
    front.box(front.length/2, 6.1, front.length, .75, .42, BRONZE, .25)
    for i, s in enumerate((4.2, 11.35)):
        front.box(s, 3.72, 6.1, 1.5, .42, BRONZE, .85)
        # Shop windows on the left, a narrower residential lobby on the right.
        for dx, w in (((-1.85, 1.6), (0, 1.8), (1.85, 1.6)) if i == 0 else
                      ((-.55, 2.2), (1.9, 1.2))):
            front.panel(s+dx, .25, w, 3.2, warm("c9a575"), .12)
        if m.detail:
            front.panel(s, 4.25, 5.7, 1.75, "343d42", .12)
            for k in range(8):
                front.panel(s-2.66+k*.76, 4.25, .09, 1.75, metal("b99b70"), .17)
            front.panel(s, 5.2, 5.7, .09, metal("b99b70"), .2)
            front.panel(s-.55*i, .25, .1, 3.2, BRONZE, .17)
    if m.detail:
        for s in (6.9, 8.6, 14.2):
            m.light(*front.pt(s, 3.2, .75), 3.2, "ffd59a", True)


def roof(m):
    deck, top = 189.35, 192.7
    # Louvred screen storey. Open wells sit behind it at the lot-line corners.
    screens = [((X, -7.5), (X, 7.5)), ((-X, -Y), (.3, -Y)), ((.3, Y), (-X, Y)),
               ((-X, Y), (-X, 6)), ((-X, -6), (-X, -Y))]
    for a, b in screens:
        wall = m.wall(a, b)
        wall.box(wall.length/2, deck, wall.length, .3, 2.5, LOUVRE, -.25, top=False)
        wall.box(wall.length/2, top-.85, wall.length, .6, .85, CONCRETE, -.18)
    m.box(X-.18, 0, deck, .7, .8, top-deck, CONCRETE)
    # Raised slab with the white maintenance boom.
    m.box(-4.1, 0, deck, 7.4, 12, top-deck-.1, INFILL, top="c3beb2")
    m.box(-2.3, -.4, top-.1, .75, 8.6, .8, WHITE)
    m.box(-2.3, 3.5, top-.1, 1.7, 1.7, 1.7, WHITE)
    # Paired cooling fans between the crowns.
    for y in (-3.4, 3.4):
        m.box(4.1, y, deck, 5.6, 5.8, 2, "8b9599")
        m.column(4.1, y, deck+2, 2.45, .75, "b9c1c3", 16 if m.detail else 8,
                 cap="39444b")
        if m.detail:
            for k in range(3):
                m.box(4.1, y, deck+2.79, 4.5, .4, .07, "a4adb0", k*1.0472)
            m.column(4.1, y, deck+2.88, .5, .1, "d3d8d8", 8)
    for i, y in enumerate((-11.25, 11.25)):
        crown(m, 4.05, y, deck, i)


def crown(m, x, y, z, index):
    """Glazed corner storey, open white collar and four-legged pyramid."""
    ring = rectangle(x, y, 7.5, 7.5)
    top = 195.1
    m.prism(ring, z, top, glass("8fb0bd"), cap="566168")
    for side, wall in enumerate(m.walls(ring)):
        for f in range(2):
            h = z+f*(top-z)/2
            for k in range(2):
                if (side+f+k+index) % 4 == 0:
                    wall.panel(2.2+k*3.1, h+.35, 2.9, 2.35, warm("b4c6c9"), .06)
            wall.panel(3.75, h-.14, 7.5, .3, SLAB, .16)
        if m.detail:
            for s in (2.2, 3.75, 5.3):
                wall.panel(s, z, .1, top-z, metal("dce2e1"), .1)
    for a, b in rectangle(x, y, 6.9, 6.9):
        m.box(a, b, z, .8, .8, top-z+.15, CONCRETE)
    frame = rectangle(x, y, 7.2, 7.2)
    n = 5 if m.detail else 4
    for h in (top+.75, top+1.8) if m.detail else (top+1.8,):
        m.edge(frame, h, .19, WHITE, n)
    for a, b in frame:
        m.beam((a, b, top), (a, b, top+1.8), .22, WHITE, n)
        m.beam((a, b, top+1.8), (x, y, 208.7), .24, WHITE, n)
    m.column(x, y, 208.3, .42, 1.1, WHITE, 8 if m.detail else 5, upper=.26)


def build(m):
    base(m)
    m.prism(SHAFT, 46, 181.35, BLUE, cap=False)
    m.prism(rectangle(0, 0, 2*X, 2*Y), 181.35, 189.35, LOUVRE, cap="7d8587")
    # Soffit over the recessed bays.
    m.box((X+INNER)/2, 0, 181.05, X-INNER, 15, .3, CONCRETE, top=False)
    for lo, count, start in FLOORS:
        step = ((111 if lo == 54 else 181.35)-lo)/count
        for side, (wall, n) in enumerate(fronts(m)):
            windows(m, wall, side, n, lo, step, count, start)
    # Two open loggias under the top belt, with floors out to the corner plane.
    back, high = m.wall((INNER, -7.1), (INNER, 7.1)), 2*(181.35-119)/17
    back.panel(7.1, 181.35-high, 14.2, high, glass("2b4252"), .27)
    for f in (1, 2):
        z = 181.35-f*(181.35-119)/17
        m.box((X+INNER)/2, 0, z-.3, X-INNER+.2, 14.4, .55, CONCRETE)
        if m.detail:
            m.wall((X, -7.1), (X, 7.1)).panel(7.1, z+.25, 14.2, .95, glass("8ba9b4"), .04)
    for z in BELTS:
        belt(m, z)
    lot_wall(m)
    roof(m)
    # Frame: four corners, and deep fins either side of the recess.
    for x in (-X+.28, X-.28):
        for y in (-Y+.28, Y-.28):
            m.box(x, y, 46, .92, .92, 189.35-46, CONCRETE, bottom=False)
    for y in (-Y+.28, Y-.28):
        m.box(-X+.28, y, 189.35, .92, .92, 3.4, CONCRETE, bottom=False)
    for y in (-7.5, 7.5):
        m.box((X+INNER)/2, y, 46, X-INNER+.36, .84, 189.35-46, CONCRETE, bottom=False)
    for y in (-Y-.02, Y+.02):
        m.box(0, y, 46, .84, .36, 192.7-46, CONCRETE, bottom=False)
    m.box(INNER+.02, 0, 46, .36, .84, 181.05-46, CONCRETE, top=False, bottom=False)
    m.box(X+.02, 0, 181.35, .36, .84, 8, CONCRETE, bottom=False)
