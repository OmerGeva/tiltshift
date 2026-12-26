"""One Franklin Town, a precast L on its triangular Philadelphia block."""
from math import atan2, hypot
from art import glass, metal, pavers, warm

# Local axes follow the slab. Zero is 11.0 m NAVD88, the grade at mid-block.
SOUTH, NOTCH, EAST, SHOULDER, NE = -34.0, -32.9, 27.4, 23.2, 22.65
NORTH, WEST, COURT, CORE = 35.65, -27.0, 5.9, 14.3
BODY = [(COURT, SOUTH), (16.9, SOUTH), (16.9, -32.3), (17.9, -32.3), (17.9, NOTCH),
        (EAST, NOTCH), (EAST, SHOULDER), (NE, SHOULDER), (NE, NORTH), (-18.5, NORTH),
        (-18.5, 34.7), (WEST, 34.7), (WEST, 15.2), (-18.5, 15.2), (-18.5, CORE), (COURT, CORE)]
TERRACE = [(-28.7, 15.2), (WEST-.02, 15.2), (WEST-.02, 35.5), (-39.4, 35.5)]
POOL = [(-9.6, -14.1), (COURT-.02, -14.1), (COURT-.02, -.6), (-15.9, -.6)]
GROUND = [(2.2, -35.2), (28.5, -35.2), (28.5, 24.4), (23.8, 24.4), (23.8, 36.8), (-41.2, 36.8),
          (-30.2, 14.4), (-18.6, 0), (-10.7, -14.8)]

PLACE = dict(name="One Franklin Town", at=[-75.16738, 39.95985], angle=-9.5,
             group="attraction", view=[-3, 2, 25, 18.5, 57, 18], detail=54,
             replace=[BODY, TERRACE, POOL],
             lot=dict(ground=GROUND, surface="plaza"))

FIRST, RISE, FLOORS = 6.67, 2.637, 17     # residential slabs
ROOF, PARAPET, HEAD = 51.5, 52.65, 50.9
DEEP = 1.55                             # balcony recess

PALE = "c8c8cc"      # infill between the windows
BAND = "a9abad"      # continuous spandrels
BLIND = "95989b"     # solid end walls
SCORE = "7f8386"
BASE = "56595b"
PLATE = "7f8385"
ROOFING = "dfe2e3"
WHITE = metal("e3e5e6")
STEEL = metal("9ba1a5")
GRILLE = metal("707579")
DARK = glass("35414a")
SHADE = glass("4a545b")
CURTAIN = glass("a3abaf")
CANOPY = metal("292c2f")

# Bays as (type, width, following gap). B is a balcony, 2 and 3 count the panes.
LONG = [("B", 3.3, 1.0), ("3", 3.0, 1.0), ("B", 3.2, 1.2), ("3", 2.9, 1.2), ("3", 2.9, 1.1),
        ("B", 3.1, .3), ("B", 3.1, .9), ("3", 2.9, 1.4), ("2", 2.0, 1.7), ("2", 2.0, 1.3),
        ("3", 2.9, .8), ("B", 3.0, .3), ("B", 3.0, 1.3), ("3", 2.7, .8)]
NORTH_BAYS = [("2", 2.0, .9), ("B", 3.3, .7), ("3", 3.0, 1.1), ("2", 2.0, 1.8), ("2", 2.0, 1.4),
              ("3", 3.0, .6), ("B", 3.3, .2)]
COURT_BAYS = [("B", 3.3, .7), ("3", 3.0, 1.1), ("2", 2.0, 1.8), ("2", 2.0, 1.4), ("3", 3.0, .7),
              ("B", 3.3, .3)]


def spread(bays, length, start=.35):
    """Centres and widths, with the design widths scaled to the surveyed wall."""
    k = (length-start)/sum(w+g for _, w, g in bays)
    s, out = start, []
    for kind, w, gap in bays:
        out.append((kind, s+w*k/2, w*k))
        s += (w+gap)*k
    return out


def bays():
    """Fenestrated walls by index in BODY. Every other wall is solid."""
    return {0: spread([("B", 3.4, 1.5), ("2", 2.2, 2.4)], 11.0, .5),
            5: spread(LONG, SHOULDER-NOTCH),
            8: [("2", 1.9, 2.0), ("2", 5.6, 2.0)] + [(k, s+16.1, w) for k, s, w in spread(NORTH_BAYS, 24.95)],
            14: spread(COURT_BAYS, COURT+18.5),
            15: spread(LONG[:-3], CORE-SOUTH)}


def inset(ring, d):
    out = []
    for i, (x, y) in enumerate(ring):
        (a, b), (p, q) = ring[i-1], ring[(i+1) % len(ring)]
        l, m = hypot(x-a, y-b), hypot(p-x, q-y)
        n1, n2 = (-(y-b)/l, (x-a)/l), (-(q-y)/m, (p-x)/m)
        k = d/(1+n1[0]*n2[0]+n1[1]*n2[1])
        out.append((x+(n1[0]+n2[0])*k, y+(n1[1]+n2[1])*k))
    return out


def tray(m, ring, z, top, wall, deck, rim=.3):
    """A roof deck with a real raised edge."""
    inner = inset(ring, rim)
    m.sides(ring, z, ring, top, wall)
    m.cap(ring, top, wall, holes=[inner])
    deckz = top-(PARAPET-ROOF) if top == PARAPET else top-.42
    m.sides(inner[::-1], deckz, inner[::-1], top, wall)
    m.cap(inner, deckz, deck)


def occupied(face, bay, floor):
    return (face*19+bay*31+floor*47+bay*floor*11+floor*floor*5) % 43 < 6


def bank(m, wall, j, layout):
    """One facade. Glass runs behind the spandrels, which divide it into floors."""
    # Walls with full-height balcony slots cut into them.
    s = 0
    for kind, mid, w in layout:
        if kind != "B":
            continue
        a, b = mid-w/2, mid+w/2
        for (p, u), (q, v) in (((s, 0), (a, 0)), ((a, 0), (a, -DEEP)),
                               ((a, -DEEP), (b, -DEEP)), ((b, -DEEP), (b, 0))):
            m.quad(wall.pt(p, FIRST, u), wall.pt(q, FIRST, v), wall.pt(q, HEAD, v), wall.pt(p, HEAD, u),
                   PALE if u == v == 0 else BLIND)
        s = b
    m.quad(wall.pt(s, FIRST), wall.pt(wall.length, FIRST), wall.pt(wall.length, HEAD), wall.pt(s, HEAD), PALE)

    for i, (kind, mid, w) in enumerate(layout):
        balcony = kind == "B"
        back = -DEEP if balcony else 0
        width = w*.72 if balcony else w
        glazing = SHADE if balcony else DARK
        wall.panel(mid, FIRST+.1, width, HEAD-FIRST-.1, glazing, back+.045)
        panes = 2 if balcony else int(kind)
        if m.detail:
            for p in range(panes+1):
                wall.panel(mid-width/2+width*p/panes, FIRST+.1, .085, HEAD-FIRST-.1, WHITE, back+.1)
        for f in range(FLOORS):
            z = FIRST+f*RISE
            sill = .02 if balcony else .45
            if occupied(j, i, f):
                # One or two rooms' panes, never an entire strip of a floor.
                n = 1 if (f+i) % 3 == 0 else 2
                t = mid-width/2+width*n/(2*panes)
                wall.panel(t, z+sill, width*n/panes-.09, 2.03-sill,
                           warm("b7a587" if (f+i) % 2 else "9c9b91"), back+.075)
            elif m.detail and not balcony and (i*7+f*5+j*3) % 9 < 5:
                p = (i+f*2+j) % panes
                wall.panel(mid-width/2+width*(p+.5)/panes, z+.45, width/panes-.09, 1.58, CURTAIN, .07)
            if m.detail and not balcony:
                wall.panel(mid+(.35 if i % 2 else -.35), z-.33, 1.0, .42, GRILLE, .19)
            if balcony:
                a, b = mid-w/2, mid+w/2
                m.quad(wall.pt(a, z, 0), wall.pt(b, z, 0), wall.pt(b, z, -DEEP), wall.pt(a, z, -DEEP), BAND)
                if m.detail:
                    m.quad(wall.pt(a, z-.2, -DEEP), wall.pt(b, z-.2, -DEEP),
                           wall.pt(b, z-.2, 0), wall.pt(a, z-.2, 0), PALE)
                    for y in (.72, 1.0):
                        wall.panel(mid, z+y, w, .075, WHITE, .08)
        if balcony:
            a, b = mid-w/2, mid+w/2
            m.quad(wall.pt(a, HEAD, -DEEP), wall.pt(b, HEAD, -DEEP), wall.pt(b, HEAD, 0), wall.pt(a, HEAD, 0), PALE)
    # Upstands project past the wall. Their backs close the front of each balcony.
    spans = [(.01, wall.length-.01)]
    if j == 8:
        spans = [(.01, NE-14.9), (NE-6.35, wall.length-.01)]
        wall.panel(NE-10.625, FIRST, 8.55, HEAD-FIRST, BLIND, .02)
    for f, (b, c) in ((f, span) for f in range(FLOORS) for span in spans):
        z = FIRST+f*RISE
        tint = BAND if f else BASE
        if m.detail:
            wall.box((b+c)/2, z-.6, c-b, .28, 1.05, tint, .01)
        else:
            wall.panel((b+c)/2, z-.6, c-b, 1.05, tint, .15)
            m.quad(wall.pt(b, z+.45, .15), wall.pt(c, z+.45, .15), wall.pt(c, z+.45, -.13), wall.pt(b, z+.45, -.13), tint)


def body(m):
    fenestration = bays()
    for j, wall in enumerate(m.walls(BODY)):
        if j in fenestration:
            bank(m, wall, j, fenestration[j])
            continue
        wall.panel(wall.length/2, FIRST, wall.length, HEAD-FIRST, BLIND, 0)
        if m.detail and wall.length > 4:
            for f in range(1, FLOORS):
                z = FIRST+f*RISE
                for dz in (-.5, .35):
                    wall.panel(wall.length/2, z+dz, wall.length, .07, SCORE, .025)
    tray(m, BODY, HEAD, PARAPET, BAND, ROOFING)


def street_level(m):
    m.sides(BODY, -.4, BODY, FIRST, BASE)
    doors = {0: 3, 5: 13, 8: 9, 11: 4, 14: 5, 15: 10}
    for j, wall in enumerate(m.walls(BODY)):
        if j not in doors:
            continue
        n = doors[j]
        step = wall.length/n
        for i in range(n):
            s = (i+.5)*step
            blank = j == 11 or (i*5+j) % 4 == 1
            if j == 8 and i in (6, 7):
                blank = False
            wall.panel(s, 3.45, step*.72, 2.3, PLATE, .06)
            if blank:
                wall.panel(s, .5, step*.72, 2.75, PLATE, .06)
            else:
                lit = (i*3+j) % 5 == 0 or (j == 8 and i == 6)
                wall.panel(s, .55, step*.68, 2.45, warm("a3977f") if lit else DARK, .07)
                if m.detail:
                    for t in (-.34, 0, .34):
                        wall.panel(s+t*step, .55, .1, 2.45, WHITE if j == 8 else STEEL, .12)
                    wall.panel(s, 2.35, step*.68, .1, STEEL, .1)
    # The long dark entrance canopy faces Callowhill Street. No lettering.
    front = m.wall(BODY[8], BODY[9])
    door = 6.5*front.length/9
    front.box(door, 3.18, 15.2, 2.1, .32, CANOPY, 1.06)
    if m.detail:
        for t in (-6.6, -2.2, 2.2, 6.6):
            m.beam(front.pt(door+t, 5.5, .1), front.pt(door+t, 3.5, 1.95), .045, STEEL, 4)
        for t in (-1.35, 0, 1.35):
            front.panel(door+t, .08, .09, 2.8, WHITE, .16)
    m.light(*front.xy(door, 1.6), 2.8, 7.5, "ffd3a0")


def terrace_and_pool(m):
    tray(m, TERRACE, -.4, 7.1, BASE, "a9aaa7", .25)
    for wall in m.walls(TERRACE)[2:]:
        n = max(3, round(wall.length/4.6))
        for i in range(n):
            wall.panel((i+.5)*wall.length/n, .55, wall.length/n*.72, 5.1, PLATE, .06)
    if m.detail:
        for x, y in ((-29.4, 32), (-33.2, 32.8), (-31.2, 28.6), (-29, 23.5)):
            m.column(x, y, 6.68, .55, .72, WHITE, 8)
        rail = inset(TERRACE, .14)
        m.edge(rail, 7.75, .035, WHITE, 4)
    tray(m, POOL, -.3, 4.62, PLATE, "777a78", .22)
    for wall in (m.wall(POOL[0], POOL[1]), m.wall(POOL[2], POOL[3])):
        n = 5
        for i in range(n):
            wall.panel((i+.5)*wall.length/n, .5, wall.length/n*.78, 2.8, warm("78949a") if i == 2 else SHADE, .06)
    # Pyramid rooflight above the pool.
    low = [(-3.6, -8.4), (.8, -8.4), (.8, -4), (-3.6, -4)]
    m.prism(low, 4.2, 4.62, WHITE, cap=False)
    m.prism(low, 4.62, 5.5, glass("a9babd"), cap=False, roof=[(-1.4, -6.2)]*4)
    if m.detail:
        m.box(-7, -2.4, 4.2, 1.6, 1.2, 1.15, STEEL)
        m.box(-11, -4.2, 4.2, 1.1, 1.1, .8, STEEL)


def roofscape(m):
    # Tall lift tower and the lower, flush stair tower behind Callowhill Street.
    tray(m, [(6.35, 14.5), (16.1, 14.5), (16.1, 24.4), (6.35, 24.4)], ROOF, 58.27, BLIND, ROOFING, .25)
    tray(m, [(6.35, 24.4), (14.9, 24.4), (14.9, NORTH-.02), (6.35, NORTH-.02)], PARAPET-1.15, 55.64, BLIND, ROOFING, .25)
    m.box(13.2, 23.1, 57.8, 1.6, 1.3, 1.35, STEEL, bottom=False)
    m.column(11.64, 24.05, 57.8, .075, 2.9, WHITE, 5)
    # Raised cooler, ducts and the bent duct on the court wing.
    m.box(16.5, 3.5, 52.85, 2.9, 10.6, .28, STEEL)
    m.box(16.5, 3.9, 53.13, 2.4, 8.9, 2.41, WHITE, bottom=False)
    for y in (-1.3, 3.5, 8.3):
        for x in (15.3, 17.7):
            m.box(x, y, ROOF, .2, .2, 1.36, STEEL, top=False, bottom=False)
    m.box(16.3, -16.1, ROOF+.12, .85, 22.8, .9, STEEL, bottom=False)
    m.box(10.9, 7, ROOF+.1, 1.9, 13.6, 1.05, STEEL, bottom=False)
    for a, b in (((-19.8, 25.4), (-.2, 24.7)), ((-.2, 24.7), (5.9, 18.6))):
        m.box((a[0]+b[0])/2, (a[1]+b[1])/2, ROOF, hypot(b[0]-a[0], b[1]-a[1])+.4, .95, 1.17, STEEL,
              atan2(b[1]-a[1], b[0]-a[0]), bottom=False)
    fans = [(14.7, -13.8), (17.9, -13.8), (14.7, -16.4), (17.9, -16.4), (14.9, -26), (17.7, -26),
            (8, -25.5), (-18.2, 32.6), (-17.6, 26.8), (-17.9, 17), (-24.2, 24.5), (20.4, 27.6), (18.3, 15.8), (25.8, -3)]
    for i, (x, y) in enumerate(fans):
        if m.detail:
            m.box(x, y, ROOF, 1.35, 1.35, .62, WHITE, bottom=False)
            m.column(x, y, ROOF+.62, .42, .3, STEEL, 8)
        elif i < 6:
            m.box(x, y, ROOF, 1.35, 1.35, .85, WHITE, bottom=False)
    if m.detail:
        for y in (.9, 3.1, 5.4, 7.6):
            m.column(16.5, y, 55.54, .78, .1, metal("4d5356"), 10)
        for y in range(-26, -5, 4):
            m.box(16.3, y, ROOF, 1.2, .16, 1.1, WHITE, bottom=False)


def courts(m):
    """Flat private garden and court. The adjoining artwork is left out."""
    garden = [(-14.6, .3), (4.9, .3), (4.9, 13.2), (-16.8, 13.2), (-16.8, 3.2)]
    m.cap(garden, .06, pavers("b9ad99"))
    for ring in ([(-16, 9.4), (-9.4, 9.4), (-7.6, 13), (-16, 13)], [(-2, 9.6), (4.6, 9.6), (4.6, 13), (-3.4, 13)],
                 [(-15, .6), (-8.5, .6), (-10.4, 3.6), (-15.6, 3.6)], [(-1.4, .6), (4.6, .6), (4.6, 3.3), (.2, 4.3)]):
        m.prism(ring, .0, .14, "7f8d62")
    m.cap([(2, -33), (5.2, -33), (5.2, -15), (-7.4, -15)], .06, pavers("a5a29c"))
    for x, y, h in ((-12.8, 11.1, 5.2), (2.4, 11.2, 4.6), (-12.8, 2, 4.4), (3.2, 2, 3.8), (1.9, -29.8, 4.7), (-3.9, -18.2, 4.2)):
        m.tree(x, y, .06, h, "Acer")
    if m.detail:
        m.column(-5.2, 6.5, .06, 1.35, .42, "927c67", 12, 1.25)
        m.column(-5.2, 6.5, .48, .8, .04, metal("393b3b"), 10)
        for x, y in ((-8.6, 6.4), (-2, 6.7), (-5, 3.2)):
            m.box(x, y, .06, 1.7, .55, .45, "8d6e51", .4*(x+5), bottom=False)
    m.light(-5.2, 6.5, 2.6, 7, "ffd5a4")


def build(m):
    street_level(m)
    body(m)
    terrace_and_pool(m)
    roofscape(m)
    courts(m)
