"""Thinkery · Austin, Texas."""
from art import glass, metal, pavers, warm

PLACE = {'name': 'Thinkery',
 'at': [-97.70491879, 30.2975983],
 'angle': -29.35,
 'group': 'attraction',
 'order': 53,
 'view': [-2, -1, 5, 19.05, 50, 62],
 'detail': 67,
 'replace': [[2.61, -2.58, 3, 3], [-12.98, 11.2, 3, 3]],
 'clear': [[0, -16, 51, 24], [-14, 9, 17, 30]],
 'anchor': [-12.3, -18.5, 16.34]}

RED, SHADE, RIM = "d93020", "bd2418", "ea4632"
WHITE, ROOF, CONCRETE = "e8e8e1", "e4e4dc", "b9b2a3"
DARK, ROOM = glass("35505b"), warm("4d6f78")
STEEL, FRAME = "879193", metal("dfe3df")

# Municipal outline, with the east service recess left open.
MAIN = [(-1.1,-26.5),(20.2,-26.5),(20.2,11),(11.3,11),(11.3,18),(23.5,18),
        (23.5,26.5),(-9.1,26.5),(-9.1,1),(-1.9,1),(-1.9,-10.5),(-1.1,-10.5)]
BOX = [(-23.5,-26.5),(-1.1,-26.5),(-1.1,-10.5),(-23.5,-10.5)]


def inset(ring, d):
    """Move the edges of a square-cornered counterclockwise ring inward."""
    out = []
    for i, (x, y) in enumerate(ring):
        (px, py), (nx, ny) = ring[i-1], ring[(i+1) % len(ring)]
        sx = sum((a > b)-(a < b) for a, b in ((x, px), (nx, x)))
        sy = sum((a > b)-(a < b) for a, b in ((y, py), (ny, y)))
        out.append((x-sy*d, y+sx*d))
    return out


def parapet(m, ring, roof, top, width):
    inner = inset(ring, width)
    m.sides(ring, top, inner, top, RIM)
    m.sides(inner, top, inner, roof, WHITE)
    m.cap(inner, roof, ROOF)


def ribs(m, wall, z, top, gaps=()):
    """Broad folds in the red sheet. Openings stay clear."""
    if not m.detail:
        return
    n = max(1, round(wall.length/.86))
    for i in range(n):
        s = (i+.5)*wall.length/n
        spans = [(z, top)]
        for a, b, low, high in gaps:
            if a-.2 < s < b+.2:
                spans = [q for u, v in spans for q in ((u, min(v, low)), (max(u, high), v))
                         if q[1]-q[0] > .1]
        for u, v in spans:
            wall.panel(s, u, .3, v-u, "c92b1c", .03)


def glazing(m, wall, a, b, z, h, bays, lit=(), rows=1, out=.07, tint=None):
    """Dark panes in a pale frame. Occupied bays agree at both scales."""
    w, tint = (b-a)/bays, tint or {}
    wall.panel((a+b)/2, z, b-a, h, DARK, out)
    for i, j in lit:
        wall.panel(a+(i+.5)*w, z+j*h/rows+.08, w-.16, h/rows-.16, ROOM, out+.03)
    for (i, j), color in tint.items():
        wall.panel(a+(i+.5)*w, z+j*h/rows+.08, w-.16, h/rows-.16, glass(color), out+.03)
    for edge in (z, z+h-.1):
        wall.panel((a+b)/2, edge, b-a, .1, FRAME, out+.06)
    for i in range(bays+1) if m.detail else (0, bays):
        s = min(max(a+i*w, a+.05), b-.05)
        wall.panel(s, z, .1, h, FRAME, out+.06)
    if m.detail:
        for j in range(1, rows):
            wall.panel((a+b)/2, z+j*h/rows-.05, b-a, .1, FRAME, out+.06)


def solar(m, x0, x1, y0, y1, z):
    """South-tilted rows, or one dark field from farther away."""
    tint = metal("37434f")
    if not m.detail:
        m.quad((x0,y0,z+.3),(x1,y0,z+.3),(x1,y1,z+.3),(x0,y1,z+.3), tint)
        return
    n = max(1, round((y1-y0)/1.25))
    for i in range(n):
        a = y0+i*(y1-y0)/n
        b = a+(y1-y0)/n-.27
        m.quad((x0,a,z+.12),(x1,a,z+.12),(x1,b,z+.42),(x0,b,z+.42), tint)
        m.quad((x1,b,z),(x0,b,z),(x0,b,z+.42),(x1,b,z+.42), STEEL)


def unit(m, x, y, z, w, d, top):
    m.box(x, y, z, w, d, top-z, "c3c7c2", top="a9b0ae", bottom=False)
    if m.detail and min(w, d) > 1.8:
        m.column(x, y, top, min(w, d)*.3, .16, "707b7c", 10)


def cantilever(m):
    """Learning-lab box over an open entry plaza."""
    m.sides(BOX, 4.42, BOX, 14.7, RED)
    m.cap(BOX[::-1], 4.42, "b52a1f")
    parapet(m, BOX, 10.9, 14.7, .45)
    south, _, north, west = m.walls(BOX)
    ribs(m, south, 4.6, 14.55, [(2.8,10.8,5.1,7.4)])
    ribs(m, west, 4.6, 14.55)
    ribs(m, north, 7.8, 14.55)
    # One perforated sheet peels away from the learning-lab window.
    a, b, low, high = 2.9, 10.7, 5.25, 7.25
    south.panel((a+b)/2, low, b-a, high-low, DARK, .06)
    m.tri(south.pt(b,low,.1), south.pt(b,high,.1), south.pt(a,high,.1), "e0705c")
    flap = [south.pt(a,low+.25,1.25), south.pt(b,low,.12), south.pt(a,high,.12)]
    m.tri(*flap, RIM)
    m.tri(*flap[::-1], SHADE)
    for x, y, w, d, top in [(-9.7,-17.3,2.2,4,12.5),(-6.6,-17.3,2.2,4,12.4),
                            (-13.7,-16.6,2.5,2.9,12.6)]:
        unit(m, x, y, 10.9, w, d, top)
    for y in (-24.6,-20.4,-16.2,-12):
        m.column(-21.4, y, -.6, .16, 5.02, RED, 8, cap=False)
    # Glazed lobby and board-marked concrete, set below the red box.
    lobby = [(-10.8,-26.3),(-1.1,-26.3),(-1.1,-10.5),(-10.8,-10.5)]
    m.sides(lobby, -1.5, lobby, 4.42, CONCRETE)
    front, _, _, entry = m.walls(lobby)
    glazing(m, front, .1, 2.3, .25, 4.1, 1, [(0,0)], 2)
    glazing(m, entry, 5.2, 15.7, .15, 4.2, 7, [(1,0),(2,0),(4,1),(5,0)], 2)
    door = 5.2+3.5*1.5
    entry.panel(door, .15, 1.9, 2.55, FRAME, .16)
    for s in (door-.45, door+.45):
        entry.panel(s, .3, .72, 2.2, DARK, .19)
    if m.detail:
        for j in range(1, 9):
            front.panel(6.05, j*.48, 7.2, .035, "a39c8e", .02)
            entry.panel(2.6, j*.48, 5, .035, "a39c8e", .02)
    m.box(-16.8, -10.6, -.8, 12, .24, 3.2, CONCRETE)
    m.box(-18.9, -23.4, -.6, 3.6, .75, 1.08, "c9c4b8")
    for y in (-22.5,-15):
        m.light(-15.5, y, 4.1, 5.2, "ffc487")


def main_block(m):
    m.sides(MAIN, -2, MAIN, 10.25, RED)
    parapet(m, MAIN, 9.85, 10.25, .32)
    # The northwest roof steps up in the lidar returns.
    m.box(-3.35, 9.9, 9.86, 11.5, 17.8, .89, RED, top=ROOF, bottom=False)
    walls = m.walls(MAIN)
    south, east = walls[0], walls[1]
    ribs(m, south, .4, 10.1, [(2.1,5.7,.3,3),(3,7.7,4.8,8.4),(9.3,20.5,6.1,7.4),(18.2,20.8,.3,3)])
    glazing(m, south, 2.1, 5.7, .35, 2.6, 3, [(1,0)])
    glazing(m, south, 9.3, 20.5, 6.15, 1.15, 8, [(2,0),(3,0),(6,0)])
    glazing(m, south, 18.2, 20.8, .35, 2.6, 2)
    south.box(5.35, 4.85, 4.6, .8, 3.5, SHADE, .4)
    glazing(m, south, 3.35, 7.35, 5.15, 2.9, 3, [(1,0)], out=.83)
    ribs(m, east, .4, 10.1, [(11,17,.2,3.1),(5,17,6.1,7.4),(23,31,6.1,7.4)])
    glazing(m, east, 11, 17, .35, 2.7, 4, [(2,0)])
    glazing(m, east, 5, 17, 6.15, 1.15, 8, [(1,0),(5,0)])
    glazing(m, east, 23, 31, 6.15, 1.15, 5, [(3,0)])
    # Service recess and northeast wing.
    ribs(m, walls[2], .4, 10.1)
    walls[3].panel(3.5, .1, 4.2, 3.6, STEEL, .06)
    ribs(m, walls[4], .4, 10.1)
    ribs(m, walls[5], .4, 10.1, [(2,6.5,6.1,7.4)])
    glazing(m, walls[5], 2, 6.5, 6.15, 1.15, 3, [(1,0)])
    # Court facade: ribbon window, upper door and outside stair.
    court = walls[7]
    ribs(m, court, .4, 10.1, [(3.2,8,5.5,7.5),(13.6,16.6,4.8,7.5),(18.5,22.5,.3,3)])
    glazing(m, court, 3.2, 8, 5.55, 1.85, 4, [(1,0),(2,0)])
    court.panel(15.1, 4.85, 3, 2.6, glass("3a2b2a"), .06)
    glazing(m, court, 18.5, 22.5, .35, 2.6, 3, [(1,0)])
    for wall in [walls[i] for i in (0,1,5,7)]:
        wall.panel(wall.length/2, -.3, wall.length, .62, "c9c4b8", .045)
    for args in [(14,-2.3,4.5,2.6,11.85),(6.5,-17.5,2.4,4.5,11.8),(6,4.2,2.3,3.7,11.45),
                 (6,24.3,2.4,2.1,11.4),(5.4,8.1,2.3,2,11.3),(5.4,.3,2,1.3,11.4),
                 (13.6,4.4,2.9,.9,11.7),(4,-2.4,1.3,2,11.4)]:
        unit(m, args[0], args[1], 9.85, *args[2:])
    for args in [(1.2,19,-25.3,-20.6,9.85),(10,19,-19.6,-5.2,9.85),(10,19,6.8,10,9.85),
                 (12.8,22.3,19.2,25.3,9.85),(-8,-2.6,20,25.2,9.85),
                 (-8.3,.6,2,11.6,10.75),(-8.3,-2.6,13.4,18,10.75)]:
        solar(m, *args)


def link(m):
    """Lower roof over a colored glass wall between lobby and north wing."""
    m.box(-5.5, -4.75, 7.2, 7.2, 11.48, .4, RED, top="b8bebb")
    wall = m.wall((-6,1), (-6,-10.5))
    wall.panel(5.75, -1, 11.5, 8.2, DARK, 0)
    colors = {(1,0):"b5397d",(2,0):"d8652d",(3,0):"d5a52e",(4,0):"4b9860",(5,0):"24766c"}
    glazing(m, wall, 0, 11.5, .15, 7.05, 8, [(6,0),(7,0),(1,1),(4,1),(6,2)], 3, tint=colors)
    for y in (-8.8,-.8):
        m.column(-8.7, y, -.6, .12, 7.8, STEEL, 6, cap=False)


def courtyard(m):
    with m.drape():
        m.cap([(-23.5,-26.5),(-10.8,-26.5),(-10.8,-10.5),(-23.5,-10.5)], .1, pavers("d6d0c3"))
        m.cap([(-23.5,-10.5),(-6,-10.5),(-6,1),(-9.1,1),(-9.1,22.3),(-23.5,22.3)], .1, pavers("b9795c"))
        m.cap([(-22.8,-1.6),(-9.1,-1.6),(-9.1,2.3),(-13.5,3.5),(-15.5,5.3),(-16.6,7.8),
               (-19.1,9.9),(-22.8,9.9)], .16, "d8bd8d")
        m.box(21.85, -12.2, .05, 3.3, 10, .3, "ad8a67")
    # Perforated-metal court screen. Lighter leaves mark the gates.
    screen = m.wall((-23.7,22.2), (-23.7,-10.6))
    screen.box(screen.length/2, -.3, screen.length, .09, 2.15, "98a1a1")
    for s in (6.5,16.8,27.8):
        screen.panel(s, .1, 2.2, 1.75, "b9c0be", .08)
    if m.detail:
        for i in range(15):
            screen.box(i*screen.length/14, -.3, .1, .16, 2.25, STEEL)
    # Stair down from the upper gallery.
    m.box(-10.6, 11.4, 4.6, 3, 3, .22, STEEL)
    for x in (-11.95,-9.55):
        m.beam((x,9.9,4.65), (x,1.9,.15), .13, STEEL, 4)
        m.beam((x,9.9,5.7), (x,1.9,1.2), .05, "b9c0be", 4)
    steps = 20 if m.detail else 7
    for i in range(steps):
        m.box(-10.75, 9.9-(i+.5)*8/steps, 4.6-(i+.5)*4.5/steps, 2.3, 8/steps, .1, STEEL, bottom=False)
    for y in (10.1,12.7):
        m.column(-11.9, y, -.4, .1, 5, STEEL, 6, cap=False)
    m.box(-12.05, 11.4, 5.7, .07, 3, .08, "b9c0be")
    # Generic climber and shade sails, simplified from the photographed court.
    for x, y in ((-16.9,-5.2),(-14.7,-5.2),(-14.7,-3),(-16.9,-3)):
        m.column(x, y, -.4, .11, 5, STEEL, 6, cap=False)
    m.box(-15.8, -4.1, 3, 2.7, 2.7, .16, "8a6b45")
    m.ellipsoid(-15.8, -4.1, 4.4, 1.3, 1.3, 1.25, "d99b35", 12 if m.detail else 8, 6 if m.detail else 4)
    for x, y, z in ((-20.4,5.8,3.5),(-14.6,11.2,3.1)):
        a, b, c, d = (x-1.9,y-1.5,z+.5),(x+1.9,y-1.5,z-.3),(x+1.9,y+1.5,z+.5),(x-1.9,y+1.5,z-.3)
        m.quad(a, b, c, d, "dfcfa6")
        m.quad(d, c, b, a, "bcaa82")
        for p in (a, c):
            m.column(p[0], p[1], -.4, .07, p[2]+.4, STEEL, 5, cap=False)
    with m.drape():
        for x, y, h in ((-20.9,17.5,5.4),(-13.4,18.6,4.8),(-20.6,-8.2,5)):
            m.tree(x, y, .1, h, "elm")
        for y in (-22,-4.5,3.6):
            m.tree(22.5, y, .1, 5.2, "oak")
        for x in (-17.2,2.04,14.63):
            m.tree(x, -29.5, .1, 4.4, "oak")
    for x in (-17,2.04,14.63):
        m.light(x, -28.4, 3.8, 5, "ffbd78")
    for y in (-5,16):
        m.light(-12.5, y, 3.7, 4.8, "ffc271")


def build(m):
    main_block(m)
    cantilever(m)
    link(m)
    courtyard(m)
