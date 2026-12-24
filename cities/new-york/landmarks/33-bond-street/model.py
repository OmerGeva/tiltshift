"""Four stacked residential volumes around a planted court on Schermerhorn Street.

Local X follows Livingston Street, local Y runs up Bond Street.
"""
from art import (brick, circle, curtain, edges, glass, metal, pavers, turf, warm)

PLACE = dict(name="33 Bond Street", at=[-73.9832124, 40.6882652], angle=-27.1,
             group="tower", order=136, detail=84, view=[-6, 0, 36, 17.95, 58, 64],
             anchor=[-28, 2, 82], replace=[[0, 0, 8, 8]])

# Survey outline: a full site with a small jog at the eastern party wall.
SITE = [(-43.8, -26.4), (45.7, -26.3), (46.2, 4.3), (41.1, 4.6), (41.1, 27.1), (-44, 27.1)]
LOW = [(-43.9, -26.4), (-19.5, -26.4), (-19.5, 6), (41.1, 6), (41.1, 27.1), (-43.9, 27.1),
       (-43.9, 6.8)]
HIGH = [(-39, -21.2), (-21, -21.2), (-21, 6), (41.1, 6), (41.1, 23), (-39, 23)]

DECK, SECOND, WAIST, SOFFIT, TOP = 6.0, 9.5, 41.4, 43.7, 76.2
FLOOR = 2.85

GLASS = curtain("7f98a5")
SHADE = curtain("566974")
WHITE = "efede6"
BRICK = brick("a3705c")
CHAR = brick("6a6461")
DARK = metal("4b5258")
SLAB = "d5d3cc"
ROOF = "c9c8c2"


def inset(ring, d):
    """Offset a counterclockwise outline inward."""
    out = []
    n = len(ring)
    for i, (x, y) in enumerate(ring):
        (px, py), (qx, qy) = ring[i-1], ring[(i+1) % n]
        a = ((x-px), (y-py))
        b = ((qx-x), (qy-y))
        la, lb = (a[0]**2+a[1]**2)**.5, (b[0]**2+b[1]**2)**.5
        na, nb = (-a[1]/la, a[0]/la), (-b[1]/lb, b[0]/lb)
        k = d/(1+na[0]*nb[0]+na[1]*nb[1])
        out.append((x+(na[0]+nb[0])*k, y+(na[1]+nb[1])*k))
    return out


def shell(m, ring, z, top, roof, paints, rim, cap):
    """Walls by frontage, with a sunken roof behind a real parapet."""
    for (a, b), p in zip(edges(ring), paints):
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), p)
    inner = inset(ring, .42)
    for (a, b), (c, d), tint in zip(edges(ring), edges(inner), rim):
        m.quad((*a, top), (*b, top), (*d, top), (*c, top), tint)
        m.quad((*d, roof), (*c, roof), (*c, top), (*d, top), tint)
    m.cap(inner, roof, cap)


def frame(w, a, b, z, top, tint, posts=(), size=.62, head=1.2, foot=.7, out=.16):
    """A picture frame of cladding with vertical piers between the ends."""
    c = (a+b)/2
    w.panel(c, top-head, b-a, head, tint, out)
    if foot:
        w.panel(c, z, b-a, foot, tint, out)
    for s in (a+size/2, *posts, b-size/2):
        w.panel(s, z+foot, size, top-head-z-foot, tint, out)


def spandrels(w, a, b, z, count, tint=DARK, h=.34, out=.08):
    for j in range(1, count):
        w.panel((a+b)/2, z+j*FLOOR-h/2, b-a, h, tint, out)


def white_grid(w, a, b, n):
    """The bright precast lattice of the Schermerhorn corner."""
    frame(w, a, b, SECOND-.3, WAIST, WHITE,
          [a+(b-a)*j/n for j in range(1, n)], size=.5, head=.95, foot=.55, out=.2)
    for j in range(1, 11):
        w.panel((a+b)/2, SECOND+j*FLOOR-.2, b-a, .4, WHITE, .19)
    if w.model.detail:
        for j in range(n):
            w.panel(a+(b-a)*(j+.36)/n, SECOND, .11, WAIST-SECOND-.95, DARK, .1)


def balconies(w, s, z, count, width=3.9, depth=1.75):
    m = w.model
    for j in range(count):
        h = z+j*FLOOR
        a, b = s-width/2, s+width/2
        t = h+.24
        m.quad(w.pt(a, h, depth), w.pt(b, h, depth), w.pt(b, t, depth), w.pt(a, t, depth), SLAB)
        m.quad(w.pt(a, t, depth), w.pt(b, t, depth), w.pt(b, t), w.pt(a, t), SLAB)
        m.quad(w.pt(a, h), w.pt(b, h), w.pt(b, h, depth), w.pt(a, h, depth), SLAB)
        if not m.detail:
            continue
        m.quad(w.pt(a, h), w.pt(a, h, depth), w.pt(a, t, depth), w.pt(a, t), SLAB)
        m.quad(w.pt(b, h, depth), w.pt(b, h), w.pt(b, t), w.pt(b, t, depth), SLAB)
        r, d = t+1.02, depth-.06
        pane = glass("8da2aa")
        for p, q in (((a, 0), (a, d)), ((a, d), (b, d)), ((b, d), (b, 0))):
            u, v = w.pt(p[0], t, p[1]), w.pt(q[0], t, q[1])
            k, l = w.pt(q[0], r, q[1]), w.pt(p[0], r, p[1])
            m.quad(u, v, k, l, pane)
            m.quad(v, u, l, k, pane)


def shopfronts(w, a, b, n, lit=()):
    step = (b-a)/n
    for j in range(n):
        s = a+step*(j+.5)
        w.panel(s, .45, step-1.15, 4.35, warm("a98d68") if j in lit else glass("3a4a54"), .06)
        if w.model.detail:
            w.panel(s, 3.55, step-1.15, .14, DARK, .12)
            w.panel(s, .45, .12, 4.35, DARK, .12)
    w.panel((a+b)/2, 5.2, b-a, .5, DARK, .14)


def rooftop(m):
    z = 75.1
    pale, tan, gray = "d9d8d2", "cbbf9f", "8f9597"
    # Lift and stair bulkheads at the elbow, then the fan enclosure.
    m.box(-27.2, 11.4, z, 9, 8.6, 5.6, pale, bottom=False)
    m.box(-28, .4, z, 8, 9, 5.2, pale, bottom=False)
    m.box(-34.6, 13.2, z, 2.6, 9.5, 2.6, gray, bottom=False)
    m.box(-34.2, -3.6, z, 3.4, 8, 2.2, tan, bottom=False)
    m.box(-30.2, -11.2, z, 9, 4.6, 2.8, tan, bottom=False)
    m.box(-12.4, 18.2, z, 17, .3, 4, DARK, bottom=False)
    m.box(-12.4, 9.6, z, 17, .3, 3, DARK, bottom=False)
    m.box(-20.75, 13.9, z, .3, 8.4, 4, DARK, bottom=False)
    m.box(-4.05, 13.9, z, .3, 8.4, 4, DARK, bottom=False)
    m.box(-12.2, 12.6, z, 11.2, 3.6, 2.7, "b9bfc0", bottom=False)
    m.box(12.5, 13.4, z, 8, 3, 2.3, tan, bottom=False)
    m.box(24.4, 13.6, z, 5, 4, 3, pale, bottom=False)
    m.box(-33.6, 6.7, z, 2.5, 1.8, 2.1, gray, bottom=False)
    m.box(20.2, 12.8, z, 1.8, 2.5, 2.1, gray, bottom=False)
    for j in range(3):
        x = -12.2+(j-1)*3.65
        m.column(x, 12.6, z+2.7, 1.45, .35, "4a5358", 12 if m.detail else 7)
        if m.detail:
            m.column(x, 12.6, z+3.05, .4, .1, "a9b1b3", 7)
    if not m.detail:
        return
    m.box(15.5, 17.8, z, 22, .5, .7, pale, bottom=False)
    m.box(31, 16.6, z, 9, .7, .8, gray, bottom=False)
    for x, y, a, b in ((17.4, 16, 3, 2), (19, 14.8, 1.8, 2), (5, 10, 1.2, 1.2),
                       (34.5, 11, 1.4, 1.1), (-30, -17, 3, .8), (-32.8, -15.6, .8, 2),
                       (0, 20, 1.6, 1.6), (29, 9.5, 1, 1)):
        m.box(x, y, z, a, b, 1.2, gray, bottom=False)
    for j in range(8):
        m.box(-34+j*1.08, -11.2, z+2.8, .13, 4.4, .12, gray, bottom=False)


def garden(m):
    """The landscaped court on top of the shops and garage."""
    z = DECK
    plant, path, timber = "71884f", pavers("d6d1c3"), "8c7763"

    def oval(x, y, a, b, h, tint, n=20):
        n = n if m.detail else 10
        ring = [(x+a*p, y+b*q) for p, q in circle(0, 0, 1, n)]
        m.cap(ring, z+h, tint)

    # A sweeping path is the ground plane; planted beds sit on it.
    m.box(-4.6, -17.2, z, 14, 13, .14, timber, bottom=False)
    m.cap([(4, 2.2), (39, 2.2), (39, 4.4), (4, 4.4)], z+.16, plant)
    m.cap([(-11, -7), (0, -7), (5, -3), (3, 3.6), (-7, 3.6), (-11, 0)], z+.16, plant)
    oval(26.2, -15.6, 9, 8.4, .16, plant)
    oval(26.2, -15.6, 6.1, 5.7, .24, path)
    oval(15.8, -3.2, 5.4, 3.4, .24, turf("61884a"))
    oval(30, -2.2, 3.6, 1.8, .2, plant)
    oval(39.8, -10, 2.6, 7, .2, plant)
    # Dark brick stair pavilion, shade canopy, and the raised eastern end.
    m.box(14, -18.6, z, 4.6, 13.5, 3.7, CHAR, top="7d7f7d", bottom=False)
    m.box(7.8, -19.6, z+2.75, 5.8, 7.4, .22, DARK)
    m.box(41.6, -23.2, z, 7.4, 5.4, 4, CHAR, top="858682", bottom=False)
    for a, b in ((SITE[0], SITE[1]), (SITE[1], SITE[2])):
        w = m.wall(a, b)
        s = 24.5 if a == SITE[0] else 0
        w.box((s+w.length)/2, z, w.length-s, .4, 1.15, CHAR, -.22)
    m.box(43.6, 4.2, z, 5, .4, 1.15, CHAR)
    for i, (x, y) in enumerate([(-9, -4), (-3, 1), (2, -5), (8, 3), (20, 3.1), (31, 3),
                                (19, -20), (33, -20), (33.5, -11), (40, -13),
                                (40, -6), (-13.5, -10)]):
        if m.detail or i % 2 == 0:
            m.tree(x, y, z+.1, 4.2+(i*7 % 5)*.35)
    m.light(7.8, -19.6, z+2.5, 6, "ffc37e")
    if m.detail:
        for x, y in ((6, -14.5), (6, -24), (10.4, -16.2), (10.4, -23)):
            m.box(x, y, z, .14, .14, 2.75, DARK, top=False, bottom=False)
        for x, y in ((-2, -8), (20, -8), (34, -4)):
            m.box(x, y, z, 2.2, .6, .5, timber, bottom=False)
            m.light(x, y+1, z+.6, 2.6, "ffbd76")
        for k in range(1, 9):
            m.box(-11.4+k*1.52, -17.2, z+.14, .07, 12.8, .02, "6f5e50", bottom=False)


def build(m):
    # Charcoal brick base with shops on three streets.
    m.prism(SITE, -3, DECK, CHAR, pavers("cfcabd"))
    south, east, _, _, north, west = m.walls(SITE)
    shopfronts(north, .6, 84.4, 14, (1, 2, 6, 11))
    shopfronts(west, .5, 53, 9, (0, 4))
    shopfronts(south, .5, 24.5, 4, (1,))
    for s, width in ((28, 5), (35.5, 5), (43, 5), (50.5, 5), (58, 5), (65.5, 5)):
        south.panel(s, .5, width, 3.9, warm("9c815f") if s == 50.5 else glass("424b50"), .06)
    south.panel(77, 0, 11, 3.7, "2b2d2f", .06)      # garage portal
    south.panel(77, 4.1, 13, .95, "a8aaa8", .12)    # blank sign band
    if m.detail:
        for k in range(12):
            south.box(24.7+k*5.75 if k < 9 else 70.4+(k-9)*6.6, 0, .55, .22, 5.6, CHAR, .1)
        south.panel(57, 5.55, 64, .28, "77736f", .1)

    # Lower pair: a white grid at Schermerhorn, brick piers along Livingston.
    shell(m, LOW, DECK, WAIST, 40.6, [GLASS, GLASS, GLASS, BRICK, GLASS, GLASS, GLASS],
          [WHITE, WHITE, DARK, DARK, DARK, DARK, WHITE], ROOF)
    w = m.walls(LOW)
    w[5] = m.wall(LOW[5], LOW[0])       # the whole Bond Street front
    white_grid(w[0], 0, 24.4, 6)
    white_grid(w[1], 0, 28.2, 7)
    white_grid(w[5], 20.3, 53.5, 8)
    for k, (a, b) in ((0, (0, 24.4)), (1, (0, 32.4)), (5, (20.3, 53.5))):
        w[k].panel((a+b)/2, 7.0, b-a, .3, DARK, .1)

    def piers(wall, positions, a, b):
        wall.panel((a+b)/2, WAIST-1.25, b-a, 1.25, DARK, .12)
        for s in positions:
            wall.box(s, DECK, .72, .4, WAIST-DECK-1.25, BRICK, .12)
        if m.detail:
            spandrels(wall, a, b, SECOND, 11)
            wall.panel((a+b)/2, SECOND-.25, b-a, .5, DARK, .09)

    stacks = (9.5, 16.1, 22.7, 29.3, 37.5)          # shared by both court elevations
    piers(w[2], (4.6, 6.2, 12.8, 19.4, 26, 33.4, 41.6, 46.4, 49.6, 55), 0, 60.6)
    piers(w[4], [4.8+j*5.72 for j in range(14)], 0, 85)
    piers(w[5], (4.6, 9.2, 13.9), 0, 20.3)
    for s in stacks:
        balconies(w[2], s, SECOND+FLOOR, 10)
    for s in (6, 18.4):
        balconies(w[1], s, SECOND+FLOOR, 10)
    # The lobby canopy tilts up in the glazed joint on Bond Street.
    bond = w[5]
    m.quad(bond.pt(14.6, 4.7, .1), bond.pt(14.6, 5.9, 3), bond.pt(20.1, 5.9, 3),
           bond.pt(20.1, 4.7, .1), WHITE)
    m.quad(bond.pt(14.6, 4.6, .1), bond.pt(20.1, 4.6, .1), bond.pt(20.1, 5.8, 3),
           bond.pt(14.6, 5.8, 3), warm("d9b888"))
    m.light(*bond.xy(17.3, 2), 3.5, 5, "ffc37e")

    # A shadowed storey separates the stacked boxes.
    m.sides(inset(HIGH, .7), 40.6, inset(HIGH, .7), SOFFIT, SHADE)

    # Upper pair, set back from the streets.
    shell(m, HIGH, SOFFIT, TOP, 75.1, [GLASS, GLASS, GLASS, WHITE, GLASS, GLASS],
          [BRICK, BRICK, WHITE, WHITE, WHITE, BRICK], "dad9d3")
    m.cap(HIGH[::-1], SOFFIT, "6b6966")
    u = m.walls(HIGH)
    frame(u[0], 0, 18, SOFFIT, TOP, BRICK, (5.9, 12.1), size=.8)
    frame(u[1], 0, 27.2, SOFFIT, TOP, BRICK, (8.6, 16.4, 22), size=.8)
    frame(u[2], 5, 62.1, SOFFIT, TOP, WHITE, size=1.05, head=1.35, foot=1.35, out=.3)
    frame(u[4], 0, 61.1, SOFFIT, TOP, WHITE, size=1.05, head=1.35, foot=1.35, out=.3)
    frame(u[4], 62.4, 80.1, SOFFIT, TOP, BRICK, (68, 74), size=.8)
    frame(u[5], 0, 44.2, SOFFIT, TOP, BRICK, (5.6, 14.6, 20.8, 25.4, 31, 36, 41), size=.8)
    if m.detail:
        for wall, a, b in ((u[0], 0, 18), (u[1], 0, 27.2), (u[2], 0, 62.1),
                           (u[4], 0, 80.1), (u[5], 0, 44.2)):
            spandrels(wall, a, b, SOFFIT, 11)
    for s in stacks:
        balconies(u[2], s+1.5, SOFFIT+FLOOR, 10)
    for s in (4.5, 12.5):
        balconies(u[1], s, SOFFIT+FLOOR, 10)
    for s in (17.7, 28.2, 38.5):
        balconies(u[5], s, SOFFIT+FLOOR, 10)
    for s in (14, 23, 39, 48, 71):
        balconies(u[4], s, SOFFIT+FLOOR, 10)
    rooftop(m)
    garden(m)
