"""815 Connecticut Avenue. Glass offices with a blue roof visor on Farragut Square."""
from art import along, glass, lit, metal, warm

PLACE = dict(
    name="815 Connecticut Avenue",
    at=[-77.0379666, 38.901006],
    angle=0,
    group="building",
    order=140,
    detail=60,
    replace=[[-2, -1, 14, 14]],
    view=[-4, 0, 19, 18.25, 57, 128],
)

# Survey roof line, simplified to its four long edges (SW, SE, NE, NW).
ROOF = [(-2.55, -31.61), (24.71, -19.06), (4.93, 24.58), (-27.77, 24.11)]
VISOR = 1.1                     # overhang on the two street fronts, estimated
DECK, TOP = 39.42, 51.75        # numeric survey median and maximum
FIRST, FLOORS = 4.66, 11
STOREY = (DECK-FIRST)/FLOORS
BAND = 1.12

pane = glass("4a626b")
shade = glass("2f4148")
white = "cbd2d4"
trim = "dfe2df"
blue = glass("2c3a8c")
stone = "d5d0c5"
beige = "d3cec0"
louver = "e6e6e0"
roofing = "ebe9e2"
gravel = "aaa69b"
green = "5e7f49"
rooms = [warm("a5a491"), warm("939c95"), warm("b0a88f")]


def inset(ring, by):
    """Move each edge of a convex counterclockwise ring inward by its own distance."""
    lines = []
    for i, (a, b) in enumerate(zip(ring, ring[1:]+ring[:1])):
        dx, dy = b[0]-a[0], b[1]-a[1]
        n = (dx*dx+dy*dy)**.5
        lines.append(((a[0]-dy/n*by[i], a[1]+dx/n*by[i]), (dx/n, dy/n)))
    out = []
    for i in range(len(ring)):
        (p, u), (q, v) = lines[i-1], lines[i]
        t = ((q[0]-p[0])*v[1]-(q[1]-p[1])*v[0])/(u[0]*v[1]-u[1]*v[0])
        out.append((p[0]+u[0]*t, p[1]+u[1]*t))
    return out


BODY = inset(ROOF, [0, 0, VISOR, VISOR])


def at(u, v):
    """Position on the roof. u runs west to east, v from I Street southward."""
    return along(along(BODY[3], BODY[2], u), along(BODY[0], BODY[1], u), v)


def patch(u, u2, v, v2):
    return [at(u, v2), at(u2, v2), at(u2, v), at(u, v)]


def tray(m, ring, z, top, floor, thick, side, rim, base):
    """Open-topped enclosure, with a recessed floor below its rim."""
    inner = inset(ring, [thick]*4)
    m.sides(ring, z, ring, top, side)
    m.cap(ring, top, rim, [inner[::-1]])
    for w in m.walls(inner[::-1]):
        m.quad(w.pt(0, floor), w.pt(w.length, floor), w.pt(w.length, top), w.pt(0, top), side)
    m.cap(inner, floor, base)


def curtain_wall(m, w, side, bays):
    """Storey-high glass between pale louvered spandrels and projecting mullions."""
    marks = [0]
    for length, n in bays:
        marks += [marks[-1]+length*(j+1)/n for j in range(n)]
    c, full = w.length/2, w.length
    for f in range(FLOORS):
        z = FIRST+f*STOREY
        if m.detail:
            w.panel(c, z, full, BAND, shade, .05)
            for j in range(3):
                w.panel(c, z+.05+.4*j, full, .21, white, .15)
        else:
            w.panel(c, z+.05, full, 1.01, "98a3a6", .05)
        for b, (s, e) in enumerate(zip(marks, marks[1:])):
            key = (f*7+b*11+side*5+(f*b) % 4) % 13
            if key > 3:
                continue
            # The same short groups of occupied offices appear at both scales.
            n = (1, 2, 1, 3)[key]
            k = (f+b+side) % (5-n)
            q = (e-s)/4
            w.panel(s+q*(k+n/2), z+BAND, q*n-.09, STOREY-BAND-.05,
                    rooms[(f+b) % 3], .035)
    for s, e in zip(marks, marks[1:]):
        if m.detail:
            for j in (1, 2, 3):
                w.panel(s+(e-s)*j/4, FIRST, .09, DECK-FIRST, white, .07)
    for s in marks:
        s = min(max(s, .12), full-.12)
        if m.detail:
            w.box(s, FIRST, .2, .34, DECK-FIRST, white, .15)
        else:
            w.panel(s, FIRST, .24, DECK-FIRST, white, .16)


def rooftop(m):
    # A solid ribbed penthouse sits behind a lower louvered band.
    house = patch(.37, .79, .2, .82)
    m.prism(house, DECK, 46.4, beige, gravel)
    for i, w in enumerate(m.walls(house)):
        w.panel(w.length/2, DECK, w.length, 2.25, louver, .12)
        w.panel(w.length/2, 46.02, w.length, .38, trim, .1)
        if m.detail:
            for j in range(5):
                w.panel(w.length/2, DECK+.25+.4*j, w.length, .1, "b9bbb6", .16)
            n = round(w.length/1.9)
            for j in range(1, n):
                w.panel(w.length*j/n, DECK+2.3, .13, 3.7, "a9a598", .06)
    # Raised plant screen, open to the sky, around cooling towers and lift block.
    plant = patch(.46, .72, .26, .77)
    tray(m, plant, 46.4, 50.1, 47.1, .28, louver, white, "74777a")
    if m.detail:
        for w in m.walls(plant):
            for j in range(6):
                w.panel(w.length/2, 46.7+.53*j, w.length, .13, "bfc4c3", .06)
    a = m.wall(at(.5, .5), at(.5, .6)).angle
    m.box(*at(.59, .56), 47.1, 4.4, 3.8, TOP-47.1, beige, a, "b8a88c")
    for u in (.535, .645):
        m.box(*at(u, .69), 47.1, 4.7, 2.7, 2.35, "c8cccc", a, "4b5355")
        if m.detail:
            for v in (.67, .71):
                m.column(*at(u, v), 49.46, .82, .16, "8d9697", 10)
    if m.detail:
        for u, v, x, y, h in ((.53, .3, 2.1, 1.6, 1.8), (.63, .32, 2.8, 1.3, 1.5),
                              (.56, .38, 3.5, 1, 1.2), (.65, .43, 4.5, .9, 1.5),
                              (.52, .45, 2.8, 1.5, 2)):
            m.box(*at(u, v), 47.1, x, y, h, "bcc1c0", a)
    # Freestanding L-shaped metal screen near I Street.
    corners = [at(.56, .15), at(.78, .15), at(.81, .29)]
    for p, q in zip(corners, corners[1:]):
        w = m.wall(p, q)
        w.box(w.length/2, DECK+.75, w.length, .14, 6.1, metal("c3cacd"))
        n = 4
        for j in range(n+1):
            if m.detail or j in (0, n):
                w.box(w.length*j/n, DECK, .17, .3, 7, white)
        if m.detail:
            for j in range(6):
                for face in (-.1, .1):
                    w.box(w.length/2, DECK+1+1.05*j, w.length, .05, .1, white, face)


def terrace(m):
    # The furnished terrace turns the corner toward the White House.
    for ring in (patch(.055, .33, .48, .96), patch(.33, .94, .86, .96)):
        m.cap(ring, DECK+.09, "d9d4c8")
    for u, v, u2, v2 in ((.055, .48, .27, .48), (.35, .53, .35, .83)):
        w = m.wall(at(u, v), at(u2, v2))
        w.box(w.length/2, DECK, w.length, .85, .85, trim)
        w.box(w.length/2, DECK+.85, w.length-.2, .62, .65, green)
    if not m.detail:
        return
    for i in range(6):
        w = m.wall(at(.07, .53+.066*i), at(.07, .56+.066*i))
        w.box(w.length/2, DECK+.09, w.length, .75, .75, trim)
        w.box(w.length/2, DECK+.84, w.length-.2, .5, .55, ("a27a4e", "8c4b45")[i % 2])
    spots = [(.2, .55+.075*i) for i in range(5)]+[(.42+.11*i, .91) for i in range(5)]
    for u, v in spots:
        x, y = at(u, v)
        m.box(x, y, DECK+.82, 1.15, 1.15, .08, "8d765d", .42)
        m.box(x, y, DECK+.09, .16, .16, .73, "717879", .42)
        for dx, dy in ((-1, .1), (1, -.1), (.1, 1), (-.1, -1)):
            m.box(x+dx, y+dy, DECK+.09, .48, .48, .5, "a77b50", .42)
    for a, b in ((at(.055, .49), at(.055, .965)), (at(.055, .965), at(.95, .965))):
        m.rail([(*a, DECK+1.16), (*b, DECK+1.16)], .045, white, 4)


def visor(m, a, b, c, d):
    """Blue glass brow from facade edge a-b to outer edge d-c, on white outriggers."""
    m.prism([a, b, c, d], DECK+.24, DECK+.36, blue, bottom=True)
    w = m.wall(c, d)
    w.box(w.length/2, DECK+.1, w.length, .1, .3, white, .04)
    if m.detail:
        n = round(w.length/1.6)
        for j in range(n+1):
            t = .004+.992*j/n
            m.beam((*along(a, b, t), DECK+.15), (*along(d, c, t), DECK+.15), .08, white, 4)


def porte_cochere(m):
    # Survey outline of the low drive canopy east of the building.
    link = [(8.89, 15.85), (14.09, 4.37), (16.64, 5.87), (11.66, 17.36)]
    m.prism(link, 4.8, 4.94, blue, bottom=True)
    if m.detail:
        for j in range(9):
            a, b = along(link[0], link[1], j/8), along(link[3], link[2], j/8)
            m.beam((*a, 4.68), (*b, 4.68), .11, white, 4)
    island = [(11.37, 17.97), (17.49, 4.36), (20.29, 5.74), (14.18, 19.31)]
    m.prism(inset(island, [1.5, .9, .5, .9]), -2, 3.5, stone, cap=False)
    m.prism(island, 3.45, 3.68, white, cap=False, bottom=True)
    m.prism(inset(island, [.12]*4), 3.68, 4.24, lit("efe5c8"), cap=False)
    tray(m, island, 4.24, 5.25, 4.95, .3, white, white, green)
    m.cap(island[::-1], 4.24, white)
    for j in (.25, .75):
        m.light(*along(link[0], link[1], j), 3.2, 6, "ffe3b5")


def build(m):
    lobby = inset(BODY, [0, .35, .7, .7])
    m.prism(lobby, -3, FIRST, pane, cap=False)
    m.prism(BODY, FIRST, DECK, pane, roofing, bottom=True)
    south, east, north, west = m.walls(BODY)
    fin = west.length*.62
    for i, (w, plan) in enumerate(((south, [(south.length, 5)]),
                                  (east, [(east.length, 7)]),
                                  (north, [(north.length, 5)]),
                                  (west, [(fin, 6), (west.length-fin, 4)]))):
        curtain_wall(m, w, i, plan)
        w.box(w.length/2, DECK, w.length, .5, .58, white, -.25)

    # Glazed street level with a pale base and scattered lighted shops.
    for i, w in enumerate(m.walls(lobby)):
        if not i:
            continue
        c, n = w.length/2, round(w.length/3.1)
        w.panel(c, -3, w.length, 3.4, stone, .09)
        w.panel(c, FIRST-.6, w.length, .6, white, .09)
        for j in range(n+1):
            if m.detail:
                w.panel(min(max(w.length*j/n, .08), w.length-.08), .4, .13, 3.7, white, .1)
        for j in range(n):
            if (j*5+i*3) % 7 < 2:
                w.panel(w.length*(j+.5)/n, .5, w.length/n-.3, 3.45, rooms[0], .05)
    # Service louvers face the drive.
    drive = m.walls(lobby)[1]
    drive.panel(7, .4, 11, 3.6, "8e9696", .12)
    if m.detail:
        for j in range(8):
            drive.panel(7, .6+.42*j, 11, .16, white, .16)

    # The two street brows meet in a mitre and part at the light blade.
    visor(m, BODY[3], BODY[2], ROOF[2], ROOF[3])
    gap = .35/west.length
    for t, u in ((0, .62-gap), (.62+gap, 1)):
        visor(m, along(BODY[0], BODY[3], 1-u), along(BODY[0], BODY[3], 1-t),
              along(ROOF[0], ROOF[3], 1-t), along(ROOF[0], ROOF[3], 1-u))

    # A frosted light blade divides the avenue front above its entrance canopy.
    west.box(fin, 5.4, .5, .95, 35.1, lit("c9e6ee"), .62)
    if m.detail:
        for j in range(12):
            west.box(fin, 5.4+j*STOREY, .58, 1.03, .09, white, .62)
    c, length = west.length*.56, west.length*.31
    west.box(c, 4.25, length, 2.7, .95, white, 1.15)
    west.panel(c, 4.42, length-.5, .5, lit("e8eee3"), 2.54)
    west.box(c+1.4, -3, 4.6, .4, 7.25, lit("dfe5df"), 1.7)
    west.panel(c-3.4, .3, 4.4, 3.8, warm("d6bd8c"), .02)
    for s in (-5, 1, 6):
        m.light(*west.xy(c+s, 2.4), 3.4, 6.5, "e6efe8")

    porte_cochere(m)
    rooftop(m)
    terrace(m)
