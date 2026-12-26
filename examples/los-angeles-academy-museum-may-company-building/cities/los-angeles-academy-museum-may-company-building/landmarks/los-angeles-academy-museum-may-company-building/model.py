"""The 1939 May Company store at Wilshire and Fairfax, now the Saban Building.

Local frame: Wilshire Boulevard lies on -Y, Fairfax Avenue on -X. The two side
walls lean about eight degrees off square, following Fairfax. The neighbouring
Sphere Building and its bridges are separate structures and are left out.
"""
from math import cos, hypot, pi, radians, sin
from art import glass, leaf, metal, standing_seam, warm

SOUTH, NORTH, WHITE = -23.0, 22.45, 23.2


def west(y, out=0):
    return -36.36-.142*y-out


def east(y, out=0):
    return 37.14-.133*y+out


PLACE = dict(name="Academy Museum May Company Building", at=[-118.360830363, 34.063292253],
             group="attraction", angle=-7.688, view=[-7, -4, 12, 18.6, 56, 38], detail=64,
             replace=[[(-33.2, -21.6), (-29.6, -23.05), (39.6, -23.05), (39.7, -20),
                       (34.3, 22.8), (23.8, 23.25), (-29.8, 23.25), (-39.5, 22.5)]],
             lot=dict(surface="plaza",
                      ground=[(-34.6, -22.4), (-30, -24.2), (40.4, -24.2), (41, -20),
                              (35.4, 24), (-29.8, 24.4), (-40.9, 23.7)]))

STONE = "e9dfca"
COPING = "d3c8b3"
PLASTER = "eeece6"
WHITE_ROOF = "dcdcd8"
DECK = "aaa9a4"
GRANITE = "25272b"
POLISHED = glass("2b2d32")
GOLD = metal("e8b850")
GROOVE = "b48b3a"
PANE = glass("46535c")
DARK_PANE = glass("34424d")
FRAME = metal("e6e4dc")
MULLION = metal("c9c8c1")
STEEL = metal("9da3a6")
BRONZE = metal("8d5b41")
SOLAR = glass("2c394c")
LAMP = warm("d8b98a")
SHOP = warm("c7a878")

SLAB = (-34.55, -24.3)       # centre of the concave corner screen
DRUM = (-28.6, -17.4)        # centre of the gold cylinder
RADIUS = 5.3


def polar(c, r, a):
    return c[0]+r*cos(radians(a)), c[1]+r*sin(radians(a))


def fillet(corner, r, a0, a1, n):
    return [polar(corner, r, a0+(a1-a0)*i/n) for i in range(n+1)]


def inset(ring, d):
    """Parallel copy of a counterclockwise outline, moved inward."""
    out = []
    for i, p in enumerate(ring):
        a, b = ring[i-1], ring[(i+1) % len(ring)]
        n = []
        for s, t in ((a, p), (p, b)):
            q = hypot(t[0]-s[0], t[1]-s[1])
            n.append((-(t[1]-s[1])/q, (t[0]-s[0])/q))
        k = d/(1+n[0][0]*n[1][0]+n[0][1]*n[1][1])
        out.append((p[0]+k*(n[0][0]+n[1][0]), p[1]+k*(n[0][1]+n[1][1])))
    return out


def upstand(m, ring, z, top, thick, outer, inner, cap):
    """An open-topped parapet around a roof."""
    core = inset(ring, thick)
    m.prism(ring, z, top, outer, cap=False)
    m.cap(ring, top, cap, holes=[core])
    m.sides(core[::-1], z, core[::-1], top, inner)


def outline(m):
    n = 8 if m.detail else 5
    screen = [polar(SLAB, 9.6, a) for a in ((88, 70, 50, 26, 8) if not m.detail else
                                            (88, 77, 64, 50, 34, 20, 8))]
    southeast = fillet((36.09, SOUTH+3.6), 3.6, -90, 7.6, n)
    northeast = fillet((31.5, NORTH+.25-3), 3, 7.6, 90, n)
    return screen+southeast+northeast+[(23.8, NORTH+.25), (23.8, NORTH), (west(NORTH), NORTH)]


def punched(m, wall, s, z, w, h, panes, lamp):
    """A shallow ribbon of steel windows with a pale projecting surround."""
    if m.detail:
        wall.box(s, z-.2, w+.36, .2, .2, FRAME, .1)
        wall.box(s, z+h, w+.36, .2, .16, FRAME, .1)
        for t in (-1, 1):
            wall.panel(s+t*(w/2+.09), z, .18, h, FRAME, .12)
    else:
        wall.panel(s, z-.2, w+.36, h+.36, FRAME, .05)
    wall.panel(s, z, w, h, PANE, .09)
    if lamp:
        # A few rooms within a ribbon, never the entire row.
        k = w/panes
        for i in lamp:
            wall.panel(s-w/2+(i+.5)*k, z+.08, k*.86, h-.16, LAMP, .115)
    if m.detail:
        for i in range(1, panes):
            wall.panel(s-w/2+i*w/panes, z, .1, h, MULLION, .14)


ROOMS = {("s", 1, 0): (2, 3), ("s", 4, 0): (5,), ("s", 2, 1): (6, 7, 8), ("s", 6, 1): (1, 2),
         ("s", 0, 2): (4,), ("s", 5, 2): (3, 4), ("w", 2, 0): (1, 2), ("w", 0, 1): (4,),
         ("w", 3, 2): (2, 3), ("e", 1, 0): (2,), ("e", 3, 1): (1, 2), ("e", 0, 2): (3,)}


def facades(m):
    levels = (9.7, 14.5, 19.3)
    south = m.wall((-25, SOUTH), (36.35, SOUTH))
    x = -23.4
    for i in range(7):
        w = 8 if i == 2 else 5.9
        for j, z in enumerate(levels):
            punched(m, south, x+w/2+25, z, w, 2.35, 11 if i == 2 else 8, ROOMS.get(("s", i, j)))
        x += w+1.7
    fairfax = m.wall((west(NORTH), NORTH), (west(-15.3), -15.3))
    for i, y in enumerate((-7.75, -.95, 5.85, 12.65)):
        for j, z in enumerate(levels):
            punched(m, fairfax, (NORTH-y)*fairfax.length/(NORTH+15.3), z, 5.3, 2.35, 7,
                    ROOMS.get(("w", i, j)))
    side = m.wall((east(-19), -19), (east(19.5), 19.5))
    for i, (y, w) in enumerate(((-12.6, 4.6), (-6.4, 4.6), (6.2, 3.7), (11.6, 3.7))):
        for j, z in enumerate(levels):
            punched(m, side, y+19, z, w, 2.35, 6, ROOMS.get(("e", i, j)))
    for z in (5.2, 9.3, 14.1, 18.9):
        balcony(m, side, 19.2, z)
    for z in (5.2, 9.3, 14.1, 18.9):
        balcony(m, m.wall((31.3, NORTH+.25), (23.8, NORTH+.25)), 3.4, z)
        balcony(m, m.wall((-29.8, NORTH), (west(NORTH), NORTH)), 4.9, z)


def balcony(m, wall, s, z):
    n = 8 if m.detail else 4
    edge = [(s-1.75*cos(pi*i/n), 1.25*sin(pi*i/n)) for i in range(n+1)]
    ring = [wall.xy(a, b) for a, b in edge]
    # Walk is reversed where needed so the outer surface faces the street.
    if sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(ring, ring[1:]+ring[:1])) < 0:
        ring = ring[::-1]
    m.prism(ring, z-.28, z, PLASTER, bottom=True)
    wall.panel(s, z, 1.7, 2.3, "e9e6de", .05)
    if m.detail:
        for t in (-.42, .42):
            wall.panel(s+t, z+1.15, .5, .8, PANE, .08)
        for h in (.35, .7, 1.05):
            for a, b in zip(edge, edge[1:]):
                m.wire(wall.pt(a[0], z+h, a[1]), wall.pt(b[0], z+h, b[1]), .028, FRAME)


def body(m):
    ring = outline(m)
    # Limestone reaches the ground on the garden side. Black granite wraps the streets.
    streets = [i for i, (a, b) in enumerate(zip(ring, ring[1:]+ring[:1]))
               if (a[1]+b[1])/2 < -18.5 or (a[0] < -33 and b[0] < -33)]
    for i, (a, b) in enumerate(zip(ring, ring[1:]+ring[:1])):
        low = 6.25 if i in streets else -.4
        m.quad((*a, low), (*b, low), (*b, 24.95), (*a, 24.95), STONE)
        if i in streets:
            m.quad((*a, 3.5), (*b, 3.5), (*b, 6.25), (*a, 6.25), POLISHED)
    core = inset(ring, .55)
    lip = inset(ring, -.14)
    m.sides(lip, 24.95, lip, 25.32, COPING)
    m.cap(lip, 25.32, COPING, holes=[core])
    m.sides(core[::-1], 23.5, core[::-1], 25.32, PLASTER)
    m.cap(core, 23.5, DECK)
    if m.detail:
        # Shadow line under the coping and the joint above the granite band.
        for a, b in ((( -25, SOUTH), (36.35, SOUTH)), ((west(NORTH), NORTH), (west(-15.3), -15.3))):
            f = m.wall(a, b)
            f.box(f.length/2, 6.2, f.length, .16, .14, COPING, .08)


def corner(m):
    """Mosaic drum held by a tall concave screen, with the flagstaff behind."""
    def arc(r, a0, a1, n):
        return [polar(SLAB, r, a0+(a1-a0)*i/n) for i in range(n+1)]

    def segment(a0, a1, z, top, n):
        inner, outer = arc(8.6, a0, a1, n), arc(9.8, a0, a1, n)
        m.prism(outer+inner[::-1], z, top, POLISHED, cap=GRANITE, bottom=z > 20)

    n = 14 if m.detail else 8
    segment(-1, 18.5, 3.4, 27.35, 3 if m.detail else 2)
    segment(79.5, 101, 3.4, 27.35, 3 if m.detail else 2)
    segment(18.5, 79.5, 23.5, 25.3, n)
    segment(-1, 101, 27.35, 29.7, n+4)

    # Keep only the half of the drum that stands in front of the screen.
    seen = [a for a in range(120, 361, 3)
            if hypot(DRUM[0]+RADIUS*cos(radians(a))-SLAB[0],
                     DRUM[1]+RADIUS*sin(radians(a))-SLAB[1]) < 8.9]
    a0, a1 = seen[0], seen[-1]
    n = 32 if m.detail else 16

    def skin(r, z, top, tint, r2=None):
        a, b = ([polar(DRUM, q, a0+(a1-a0)*i/n) for i in range(n+1)] for q in (r, r2 or r))
        for i in range(n):
            m.quad((*a[i], z), (*a[i+1], z), (*b[i+1], top), (*b[i], top), tint)

    def shelf(r, r2, z, tint):
        a, b = ([polar(DRUM, q, a0+(a1-a0)*i/n) for i in range(n+1)] for q in (r, r2))
        for i in range(n):
            m.quad((*a[i], z), (*a[i+1], z), (*b[i+1], z), (*b[i], z), tint)

    skin(5.24, 3.5, 6.35, POLISHED)
    rows = 17
    pitch = (25.8-6.35)/rows
    if m.detail:
        for i in range(rows):
            z = 6.35+i*pitch
            skin(RADIUS, z, z+pitch-.2, GOLD)
            skin(RADIUS-.1, z+pitch-.2, z+pitch, GROOVE)
            shelf(RADIUS, RADIUS-.1, z+pitch-.2, GOLD)
    else:
        skin(RADIUS, 6.35, 25.8, GOLD)
        for i in range(1, rows):
            skin(RADIUS+.03, 6.35+i*pitch-.2, 6.35+i*pitch, GROOVE)
    shelf(RADIUS, RADIUS-.5, 25.8, GOLD)
    back = [polar(DRUM, RADIUS-.5, a1+(a0-a1)*i/n) for i in range(n+1)]
    for a, b in zip(back, back[1:]):
        m.quad((*a, 23.5), (*b, 23.5), (*b, 25.8), (*a, 25.8), COPING)
    m.cap(back[::-1], 23.5, DECK)

    # The curved shop window at the crossing, with a dark sill.
    skin(5.0, -.3, .5, GRANITE)
    skin(5.0, .5, 3.6, PANE)
    for i in range(8):
        a = a0+(a1-a0)*(i+.5)/8
        if i in (1, 2, 4, 6):
            half = (a1-a0)/8*.43
            p, q = polar(DRUM, 5.06, a-half), polar(DRUM, 5.06, a+half)
            c = polar(DRUM, 5.08, a)
            for u, v in ((p, c), (c, q)):
                m.quad((*u, .6), (*v, .6), (*v, 3.4), (*u, 3.4), SHOP)
        if m.detail:
            m.box(*polar(DRUM, 5.08, a0+(a1-a0)*i/8), .5, .1, .1, 3, BRONZE)

    mast = (-28.05, -16.75)
    m.column(*mast, 23.5, .17, 15.4, metal("e5e4df"), 8 if m.detail else 5, .09)
    m.column(*mast, 38.9, .2, .23, BRONZE, 6)
    # Soft uplight on the mosaic, from the canopy roof.
    for a in (200, 230, 260):
        m.light(*polar(DRUM, 6.4, a), 9.5, 6.5, "ffc36a")
        m.light(*polar(DRUM, 6.4, a), 18.5, 6.5, "ffc36a")


def canopy(m):
    n = 10 if m.detail else 5
    y0 = -26.72
    out = [(west(19.6, 3.8), 19.6)]
    out += fillet((west(-20.4, 3.8)+6.2, y0+6.2), 6.2, 188, 270, n)
    out += fillet((36.0+1.6, y0+6), 6, -90, 7, n)
    out += [(east(-15.6, 3.75), -15.6)]
    back = [(east(-15.6, -.3), -15.6), (35.5, SOUTH+.3), (-25, SOUTH+.3), (-30, -18),
            (west(-15, -.3), -15), (west(19.6, -.3), 19.6)]
    ring = out+back
    m.prism(ring, 3.85, 4.17, BRONZE, cap="b4aea3")
    low = inset(ring, .22)
    m.prism(low, 3.4, 3.85, "bdb6aa", cap=False)
    under(m, low, 3.4, "d6cfc0")


def under(m, ring, z, tint):
    """A downward-facing soffit."""
    before = len(m.faces)
    m.cap(ring, z, tint)
    m.faces[before:] = [(a, c, b, t) for a, b, c, t in m.faces[before:]]


def street(m):
    """Recessed display windows between black granite piers."""
    runs = [(m.wall((-25, SOUTH), (39, SOUTH)), 8, (0, 2, 3, 6), (4,), "s"),
            (m.wall((west(NORTH), NORTH), (west(-15.3), -15.3)), 5, (1, 3, 4), (2,), "w")]
    for wall, count, bright, doors, _ in runs:
        k = wall.length/count
        wall.panel(wall.length/2, -.4, wall.length, 3.95, DARK_PANE, -.55)
        wall.box(wall.length/2, -.4, wall.length, .5, .9, GRANITE, -.3)
        for i in range(count+1):
            wall.box(min(max(i*k, .6), wall.length-.6), -.4, 1.25, .75, 3.95, GRANITE, -.3)
        for i in range(count):
            s = (i+.5)*k
            if i in bright:
                wall.panel(s-.9, .65, k*.42, 2.55, SHOP, -.5)
            if i in doors:
                wall.panel(s, -.02, k-1.6, 3.3, SHOP, .02)
                for t in range(1, 5):
                    wall.panel(s-(k-1.6)/2+t*(k-1.6)/5, -.02, .13, 3.3, GRANITE, .05)
            elif m.detail:
                for t in (-.28, 0, .28):
                    wall.panel(s+t*(k-1.2), .5, .09, 2.95, BRONZE, -.46)
            if i % 2 == 0:
                m.light(*wall.xy(s, 1.9), 3.1, 4.2, "ffd49a")
    # Small service lights in the granite band over Fairfax.
    if m.detail:
        f = runs[1][0]
        for s in (13, 20, 27):
            f.panel(s, 4.75, 1.5, .85, FRAME, .03)
            f.panel(s, 4.85, 1.3, .65, PANE, .05)
    # The corner after the rounded end stays black under the canopy.
    a = fillet((36.09, SOUTH+3.6), 3.5, -90, 7.6, 6)
    for p, q in zip(a, a[1:]):
        m.quad((*p, -.4), (*q, -.4), (*q, 3.6), (*p, 3.6), POLISHED)
    # Slanted flagstaffs over both streets. Banners are omitted.
    for x in (-16.65, -7.35, 2.2, 11.7):
        m.beam((x, SOUTH-.1, 7.1), (x-.5, SOUTH-4.4, 12.6), .075, STEEL, 5 if m.detail else 3)
    for y in (-4.35, 2.45, 9.25, 15.9):
        m.beam((west(y, .1), y, 7.1), (west(y, 4.4), y-.5, 12.6), .075, STEEL, 5 if m.detail else 3)


def north_front(m):
    """Glazed 2021 elevation, facing the piazza, in crisp white plaster."""
    m.prism([(-29.8, 21.4), (23.8, 21.4), (23.8, WHITE), (-29.8, WHITE)], -.4, 27.45, PLASTER, cap=False)
    m.box(-3, 22.35, 27.45, 53.9, 2.1, .4, "f2f0ea")
    wall = m.wall((23.8, WHITE), (-29.8, WHITE))
    rooms = {0: (2, 3, 9, 16), 1: (5, 6, 12, 19), 2: (1, 8, 14, 15), 3: (4, 5, 10, 11, 17)}
    for j, (z, h) in enumerate(((11.8, 3.2), (16.6, 3.3), (21.4, 3.2), (.3, 4.5))):
        start, count = 4.4, 21
        k = 2.2
        wall.panel(start+count*k/2, z, count*k, h, DARK_PANE, .05)
        wall.panel(1.95, z, 2.6, h, PANE, .05)
        for i in rooms[j]:
            wall.panel(start+(i+.5)*k, z+.12, k-.24, h-.24, LAMP, .075)
        if m.detail:
            for i in range(count+1):
                wall.box(start+i*k, z, .1, .2, h, "4d5559", .08)
            wall.box(start+count*k/2, z-.14, count*k+.2, .26, .14, MULLION, .1)
            wall.panel(1.95, z, .1, h, MULLION, .08)
    wall.panel(27.5, 6.9, 46.2, 2.5, DARK_PANE, .05)
    if m.detail:
        for i in range(22):
            wall.panel(4.4+i*2.2, 6.9, .1, 2.5, "4d5559", .08)


def panels(m, x0, x1, y0, y1, z, rows):
    """Low tilted solar rows, facing Wilshire."""
    k = (y1-y0)/rows
    for i in range(rows):
        y = y0+i*k
        m.quad((x0, y, z+.12), (x1, y, z+.12), (x1, y+k*.62, z+.42), (x0, y+k*.62, z+.42), SOLAR)


def roof(m):
    upper = [(-29.8, -9.6), (32.2, -9.6), (32.2, 15.4), (23.8, 15.4), (23.8, 21.9), (-29.8, 21.9)]
    upstand(m, upper, 23.5, 29.05, .35, PLASTER, PLASTER, "f2f0ea")
    m.cap(inset(upper, .35), 28.65, WHITE_ROOF)
    wall = m.wall(upper[0], upper[1])
    # Glazed doors open from the setback onto the Wilshire terrace.
    for i in range(12):
        s = 3+i*4.9
        wall.panel(s+1.2, 23.6, 3.9, 2.9, LAMP if i in (2, 3, 8) else DARK_PANE, .05)
        if m.detail:
            for t in (-.65, .65):
                wall.panel(s+1.2+t, 23.6, .09, 2.9, MULLION, .08)

    # Penthouses, in survey order from Fairfax to the garden.
    white = standing_seam("e6e5e0")
    for x, y, w, d, top, tint in ((-11.05, 7.2, 25.1, 8.4, 33.4, white), (15, 7.2, 8, 8.4, 33.3, white),
                                  (28.35, 7.2, 7.7, 8.4, 33.3, white), (-2.4, 14.4, 10.8, 4, 32.25, PLASTER),
                                  (-2.75, 14.4, 3.6, 3, 33.45, STEEL)):
        m.box(x, y, 28.65, w, d, top-28.65, tint, top=WHITE_ROOF, bottom=False)
    m.box(6.25, 7.2, 28.65, 9.5, 8.2, 4.1, metal("a4a7a5"), top="77797a", bottom=False)
    if m.detail:
        for i in range(9):
            m.box(2.3+i, 7.2, 32.75, .3, 7.8, .22, STEEL, bottom=False)
        for i in range(4):
            m.column(-6.6+i*2.7, 14.4, 32.25, .6, .5, STEEL, 8)
    m.column(-10, -2.6, 28.65, 2.1, 1.85, PLASTER, 20 if m.detail else 10, cap=WHITE_ROOF)
    m.box(-1.25, -1.35, 28.65, 10.5, 3, 3.05, PLASTER, top=WHITE_ROOF, bottom=False)
    panels(m, -20, -1.5, 3.7, 10.9, 33.4, 6)
    panels(m, -27.5, -13.5, -8.4, .8, 28.65, 7)
    panels(m, 5.5, 31, -8.4, .8, 28.65, 7)

    # North-light monitors in one row behind the piazza front.
    for x in (-25.6, -18.4, -11, -2.4, 6, 13.4, 20.6):
        a, b, y0, y1, z, top = x-1.1, x+1.1, 17.3, 19.5, 28.65, 31.05
        m.quad((b, y1, z), (a, y1, z), (a, y1, top), (b, y1, top), DARK_PANE)
        m.quad((a, y0, z), (b, y0, z), (b, y1, top), (a, y1, top), PLASTER)
        m.tri((a, y1, z), (a, y0, z), (a, y1, top), PLASTER)
        m.tri((b, y0, z), (b, y1, z), (b, y1, top), PLASTER)

    # Fairfax service deck, plant and low equipment.
    m.box(-32.2, 7, 23.5, 4.7, 8.8, 4.6, metal("d8d9d6"), top=WHITE_ROOF, bottom=False)
    gear = [(-33.3, 17.6, 3.4, 5, 1.5), (-31.4, -4.6, 2.3, 4.6, 1.2), (28.4, 18.4, 3.6, 3, 1.5)]
    if m.detail:
        gear += [(-34.6, 13.7, 1.6, 1.8, 1.1), (-32.2, -.6, 1.8, 1.7, 1.4), (34.4, 9, 1.1, 5, 1.2),
                 (34.8, 1, 1.1, 4, 1)]
    for x, y, w, d, h in gear:
        m.box(x, y, 23.5, w, d, h, STEEL, bottom=False)

    # Public terrace, with planting at its garden end.
    m.quad((23.6, -20.8, 23.86), (36.6, -20.8, 23.86), (36.6, -10.2, 23.86), (23.6, -10.2, 23.86), leaf("7f8456"))
    m.box(23.4, -15.5, 23.5, .3, 10.8, .55, COPING, bottom=False)
    m.box(15.4, -13.4, 23.5, 2.5, 2.5, .1, STEEL, bottom=False)
    m.column(15.4, -13.4, 23.6, .06, 2.4, STEEL, 5)
    m.column(15.4, -13.4, 25.9, 1.8, .6, "ece8df", 8, 0)
    if m.detail:
        for x, y in ((-20.2, -13), (-18.2, -16), (-13.4, -13.2), (-11, -16.2), (10.4, -14), (12.7, -17),
                     (18.4, -17.2)):
            m.box(x, y, 23.5, 1.7, .8, .5, "b7413a", .2)
            m.box(x, y+.8, 23.5, 1.2, .5, .75, "c65247", .2)
        m.box(0, -21.4, 23.5, 46, .5, .7, leaf("66774c"), bottom=False)


def build(m):
    body(m)
    corner(m)
    street(m)
    canopy(m)
    facades(m)
    north_front(m)
    roof(m)
