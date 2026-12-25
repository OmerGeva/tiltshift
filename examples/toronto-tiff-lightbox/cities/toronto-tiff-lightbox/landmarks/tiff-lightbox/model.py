"""TIFF Lightbox and its Festival Tower, King and John Streets, Toronto.

Local X follows King Street to the east. Y = 0 is the King Street frontage.
"""
from art import (ashlar, clear_glass, curtain, glass, lit, metal, pavers, rectangle,
                 warm, washed)

WEST, EAST, NORTH = -50.9, 35.4, 43.3
OUTLINE = [(-50.9, .5), (36.2, .5), (36.2, 13), (34.8, 13), (34.8, 19.3), (35.5, 19.3),
           (35.5, 41.9), (22.9, 41.9), (22.9, 39), (20.1, 39), (20.1, 43.8), (10.8, 43.8),
           (10.8, 43.3), (-50.8, 43.3)]

PLACE = dict(name="TIFF Lightbox", at=[-79.39035, 43.64655], angle=16.676,
             group="attraction", view=[-6, 14, 56, 17.35, 60, -38], detail=70,
             replace=[OUTLINE],
             lot=dict(ground=[-51.6, -.8, 37.2, 44], surface="plaza"))

ALUMINIUM = metal("c9ced0")
PALE = metal("dde2e3")
SHADE = metal("9da6aa")
ZINC = metal("3c4043")
SEAM = metal("24282b")
BLACK = metal("1f2326")
FRIT = metal("d3dcde")
PANE = glass("4d6470")
DEEP = glass("2b3840")
TOWER = glass("6d8791")
CROWN = glass("a9c3cb")
STONE = ashlar("d9ccb4")
GRAVEL = "aaa79f"
DARK_GRAVEL = "77777a"
CREAM = "d5d0c3"
CONCRETE = "b9b6ae"
ROOM = warm("b0997a")

# Roof fold, west to east. Breaks in X come from the City massing.
FOLD = [(-51.3, 34), (-31.7, 34), (-20.5, 31.2), (-15, 31), (-3.6, 28), (38.2, 28)]
RIBBON = .85
BASE = 28.
STOREY = 3.
SHOULDER = BASE + 38*STOREY
TOP = 157.


def occupied(floor, bay, face):
    """Repeatable scattered rooms. Two neighbors on a floor never both light."""
    def pick(b):
        n = (floor*7349 + b*9151 + face*3571 + 101) * 40503
        return ((n >> 9) ^ (n >> 15)) % 100 < 21
    return pick(bay) and not (bay and pick(bay-1))


def slab(m, x0, y0, x1, y1, z, top, tint, roof=None, bottom=False):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, tint, top=roof, bottom=bottom)


def south(m, points, y, tint):
    """A convex X/Z outline facing King Street."""
    p = [(x, y, z) for x, z in points]
    for i in range(1, len(p)-1):
        m.tri(p[0], p[i], p[i+1], tint)


def ribbon(m):
    y0, y1 = -.3, 11.6
    for (a, za), (b, zb) in zip(FOLD, FOLD[1:]):
        m.quad((a, y0, za), (b, y0, zb), (b, y1, zb), (a, y1, za), PALE)
        m.quad((a, y0, za-RIBBON), (a, y1, za-RIBBON), (b, y1, zb-RIBBON), (b, y0, zb-RIBBON), SHADE)
        south(m, [(a, za-RIBBON), (b, zb-RIBBON), (b, zb), (a, za)], y0, ALUMINIUM)
        m.quad((b, y1, zb-RIBBON), (a, y1, za-RIBBON), (a, y1, za), (b, y1, zb), ALUMINIUM)
        # Inset glazing follows the fold. A matching rear wall closes the strip.
        l, r = max(a, -49), min(b, 34.6)
        south(m, [(l, 26), (r, 26), (r, zb-RIBBON), (l, za-RIBBON)], 1.7, PANE)
        m.quad((r, 11.5, 26), (l, 11.5, 26), (l, 11.5, za-RIBBON), (r, 11.5, zb-RIBBON), PANE)
        if m.detail:
            n = max(1, round((r-l)/2.1))
            for i in range(n):
                t = (i+.5)/n
                x = l+(r-l)*t
                south(m, [(x-.06, 26), (x+.06, 26), (x+.06, za+(zb-za)*t-RIBBON),
                          (x-.06, za+(zb-za)*t-RIBBON)], 1.6, SHADE)
    m.quad((38.2, y0, 28-RIBBON), (38.2, y1, 28-RIBBON), (38.2, y1, 28), (38.2, y0, 28), ALUMINIUM)
    # The roof turns down the Widmer Street corner to the pavement.
    slab(m, -51.3, -.3, -50.1, 11.6, 0, 34-RIBBON, ALUMINIUM, False)
    # The outdoor amphitheatre climbs westward along the two inclined runs.
    for (a, za), (b, zb), count in ((FOLD[1], FOLD[2], 8), (FOLD[3], FOLD[4], 8)):
        if not m.detail:
            continue
        for i in range(count):
            l, r = a+(b-a)*i/count, a+(b-a)*(i+1)/count
            low, high = za+(zb-za)*(i+1)/count, za+(zb-za)*i/count
            slab(m, l+.02, 1.2, r-.02, 10.4, low-.05, high+.06, SHADE, CREAM)


def king_street(m):
    # Street-level glass, with a deep covered walk below the restaurant.
    slab(m, -50.1, .8, -16.2, 11.6, 0, 12.6, PANE, SHADE)
    slab(m, -16.2, 4.9, 34.6, 11.6, 0, 6.2, PANE, False)
    ground = m.wall((-50.1, .8), (-16.2, .8))
    arcade = m.wall((-16.2, 4.9), (34.6, 4.9))
    for i in range(13):
        s = 1.3+i*2.6
        if i in (2, 5, 6, 9, 11, 12):
            ground.panel(s, .5, 2.34, 3.7, ROOM, .1)
        if m.detail:
            ground.panel(s+1.3, 0, .11, 5.6, BLACK, .14)
    ground.panel(17, 4.55, 33.8, .28, SHADE, .16)
    for i in range(17):
        s = 1.5+i*2.98
        if i in (1, 2, 4, 6, 7, 8, 11, 14):
            arcade.panel(s, .35, 2.7, 4.7, ROOM, .1)
        if m.detail:
            arcade.panel(s+1.49, 0, .12, 6, BLACK, .14)
            arcade.panel(s, 2.75, 2.8, .1, BLACK, .15)
    for x in (-13.2, -5.2, 2.8, 10.8, 18.8, 26.8, 34.2):
        m.column(x, 1.3, 0, .52, 6.1, CONCRETE, 12 if m.detail else 6, cap=False)

    # Long canopy. Its dark edge is a blank version of the moving message band.
    slab(m, -10, -2.1, 35.5, 5, 5.55, 6.35, BLACK, SHADE, True)
    if m.detail:
        for i in range(15):
            x = -8.4+i*3
            m.quad((x, -1.6, 5.5), (x, 4.6, 5.5), (x+.16, 4.6, 5.5), (x+.16, -1.6, 5.5), lit("f3efe2"))
    for x in (-5, 7, 19, 31):
        m.light(x, 1.2, 4.9, 6.5, "ffe3b8")

    # Aluminium-framed second-floor window, wrapping the John Street corner.
    slab(m, -15.5, .1, 37.6, 12.6, 6.4, 12.4, PANE, False)
    slab(m, -16.2, -.3, 38.2, 13, 6.2, 6.95, ALUMINIUM, bottom=True)
    slab(m, -16.2, -.3, 38.2, 13, 11.85, 12.6, ALUMINIUM, bottom=True)
    slab(m, -16.2, -.3, -15.45, 2.8, 6.95, 11.85, ALUMINIUM, False)
    window = m.wall((-15.45, .1), (37.6, .1))
    for i in range(24):
        s = 1.1+i*2.21
        if i in (1, 2, 5, 8, 9, 10, 13, 16, 17, 21):
            window.panel(s, 7.05, 2.05, 4.7, ROOM, .1)
        if m.detail:
            window.panel(s+1.1, 6.95, .12, 4.9, SHADE, .16)
    side = m.wall((37.6, .1), (37.6, 12.6))
    for i in range(5):
        if i in (0, 3):
            side.panel(1.4+i*2.4, 7.05, 2.2, 4.7, ROOM, .1)
        if m.detail:
            side.panel(2.6+i*2.4, 6.95, .12, 4.9, SHADE, .16)

    # The two dark cinema boxes hang on either side of a deep opening.
    slab(m, -50.1, 2.8, 11, 11.6, 12.6, 20, DEEP, False)
    shape = [(-50.1, 5.7), (-39.8, 5.7), (-20.3, 12), (-20.3, 20), (-50.1, 20)]
    south(m, shape, -.3, ZINC)
    for (a, za), (b, zb) in zip(shape[:2], shape[1:3]):
        m.quad((a, -.3, za), (a, 4.2, za), (b, 4.2, zb), (b, -.3, zb), BLACK)
    m.quad((-20.3, -.3, 12), (-20.3, 4.2, 12), (-20.3, 4.2, 20), (-20.3, -.3, 20), ZINC)
    slab(m, -9.8, -.3, 8.1, 2.8, 12.6, 20, ZINC, False)
    m.quad((-20.3, .5, 19.97), (-20.3, 2.8, 19.97), (11, 2.8, 19.97), (11, .5, 19.97), BLACK)
    walls = [(-50.1, -20.3, 0), (-9.8, 8.1, 1)]
    for a, b, k in walls:
        face = m.wall((a, -.3), (b, -.3))
        for j in range(4):
            z = 18.15-j*1.85
            # Trim the seams where the sloping belly has already cut the panels away.
            end = b if k or z >= 12 else -39.8+(z-5.7)/6.3*19.5
            if m.detail:
                south(m, [(a, z-.05), (end, z-.05), (end, z+.05), (a, z+.05)], -.42, SEAM)
            for i in range(5 if not k else 3):
                x = a+2.1+((i*6.1+j*3.7) % (b-a-3))
                if x < end-1.5:
                    south(m, [(x-.13, z+.1), (x+.13, z+.1), (x+.13, z+1.7), (x-.13, z+1.7)], -.4, DEEP)
        if m.detail:
            n = int((b-a)/1.15)
            for i in range(1, n):
                x = a+(b-a)*i/n
                low = 12.6 if k else 5.7+max(0, x+39.8)*6.3/19.5
                south(m, [(x-.025, low+.05), (x+.025, low+.05), (x+.025, 19.95), (x-.025, 19.95)], -.38, SEAM)
    if m.detail:
        for x in (-18.1, -15.8, -13.5, -11.2):
            south(m, [(x-.05, 12.6), (x+.05, 12.6), (x+.05, 19.9), (x-.05, 19.9)], 2.7, SEAM)

    # Fritted offices float above, then step down to the corner.
    slab(m, -50.1, .5, 35.4, 11.6, 20, 26, FRIT, SHADE)
    slab(m, 11, .5, 35.4, 13, 12.6, 20, FRIT, False)
    offices(m, m.wall((-50.1, .5), (35.4, .5)), (20.75, 22.1, 23.45, 24.8), 34, 0)
    offices(m, m.wall((11, .5), (35.4, .5)), (13.4, 14.9, 16.4, 17.9), 10, 1)
    offices(m, m.wall((35.4, .5), (35.4, 9)), (13.4, 14.9, 16.4, 17.9, 20.75, 22.1, 23.45, 24.8), 3, 2)


def offices(m, face, levels, count, seed):
    """Staggered ribbon windows. Neighboring runs merge into longer bands."""
    pitch = face.length/count
    for j, z in enumerate(levels):
        run = 0
        for i in range(count+1):
            opening = i < count and (i*5+j*7+seed*3+(i//4)*(j+2)) % 9 < 5
            if opening:
                run += 1
                if (i*11+j*17+seed) % 13 < 2:
                    face.panel((i+.5)*pitch, z+.04, pitch-.3, .6, ROOM, .16)
            elif run:
                face.panel((i-run/2)*pitch, z, run*pitch-.16, .68, PANE, .1)
                run = 0
        if m.detail:
            face.panel(face.length/2, z+.96, face.length, .1, SHADE, .15)


def rear_podium(m):
    slab(m, WEST, 11.6, -10.8, NORTH, 0, 30, FRIT, CREAM)
    slab(m, -10.8, 11.6, 22.9, NORTH, 0, 27.3, FRIT, CREAM)
    west = m.wall((WEST, NORTH), (WEST, 11.6))
    north = m.wall((22.9, NORTH), (WEST, NORTH))
    for face, count, seed in ((west, 8, 3), (north, 18, 4)):
        s = face.length/2
        face.panel(s, 0, face.length, 5.3, STONE, .08)
        for i in range(count):
            t = (i+.5)*face.length/count
            if i % 3 != 1:
                face.panel(t, .1, face.length/count-1, 3.6, SHADE if seed == 4 else PANE, .14)
            for j in range(4):
                if (i*5+j*3+seed) % 7 < 2:
                    glowing = (i+j*3) % 5 == 1
                    face.panel(t, 8.2+j*4.9, face.length/count-.7, 1.1, ROOM if glowing else PANE, .12)
        if m.detail:
            for z in (5.3, 10.6, 15.9, 21.2, 26.5):
                face.panel(s, z, face.length, .09, SHADE, .13)
    # Raised screening-room roof, ballast stripes and paired skylights.
    slab(m, -47.1, 15.9, -10.8, 34.4, 30, 37, PALE, GRAVEL)
    for x, y, w, d in ((-39, 18.4, 15, 1.5), (-20, 20, 14, 1.3), (-32, 23, 19, 1.5),
                       (-17.5, 25.4, 11, 1.4), (-40, 27.7, 12, 1.5), (-24, 30.2, 18, 1.4),
                       (-40, 32.5, 11, 1.2)):
        m.box(x, y, 37, w, d, .14, DARK_GRAVEL, bottom=False)
    for x, y in ((-34.4, 25.2), (-26, 28.2)):
        m.box(x, y, 37, 5.2, 1.7, .55, PALE, top=PANE, bottom=False)
    # Terrace deck, pergola and planted court on the lower roofs.
    slab(m, -49.7, .8, -32.4, 11, 34, 34.12, "8d5b40")
    slab(m, -48.7, 3, -43.6, 8.9, 36.7, 36.95, BLACK, bottom=True)
    slab(m, -10.8, 20, .1, 32.1, 27.3, 27.75, SHADE, "788461")
    slab(m, -44, 35.3, -14, 37.2, 30, 30.5, SHADE, "788461")
    if m.detail:
        for x in (-48.5, -43.8):
            for y in (3.2, 8.7):
                slab(m, x-.1, y-.1, x+.1, y+.1, 34.1, 36.7, BLACK, False)
        for a, b in (((-50, .2), (-32, .2)), ((-32, 11.3), (-50, 11.3))):
            m.wall(a, b).panel(9, 34, 18, 1.05, clear_glass("b8cfd3"), 0)
    for a, b, z in (((WEST+.2, 11.7), (WEST+.2, NORTH-.2), 30),
                    ((WEST+.2, NORTH-.2), (-10.8, NORTH-.2), 30),
                    ((-10.8, NORTH-.2), (22.7, NORTH-.2), 27.3)):
        x, y = (a[0]+b[0])/2, (a[1]+b[1])/2
        m.box(x, y, z, max(.4, abs(a[0]-b[0])), max(.4, abs(a[1]-b[1])), .8, PALE, bottom=False)


def balconies(m, x0, y0, x1, y1, floors, start):
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    # The building always closes one long side. Leave out its guard.
    inside = 1 if (x0, y0) == (.3, 20) else 0 if y0 == 39 else 3 if x0 > 30 else 2
    for f in range(floors):
        z = start+f*STOREY
        if not m.detail:
            slab(m, x0, y0, x1, y1, z-.2, z+1.05, PALE, SHADE, False)
            continue
        slab(m, x0, y0, x1, y1, z-.2, z, PALE, SHADE, True)
        for i, face in enumerate(m.walls(ring)):
            if i != inside:
                s = face.length/2
                face.panel(s, z, face.length, 1.05, PALE, 0)
                m.quad(face.pt(face.length, z, -.08), face.pt(0, z, -.08),
                       face.pt(0, z+1.05, -.08), face.pt(face.length, z+1.05, -.08), SHADE)
                m.quad(face.pt(0, z+1.05), face.pt(face.length, z+1.05),
                       face.pt(face.length, z+1.05, -.08), face.pt(0, z+1.05, -.08), PALE)


def rooms(m, face, floors, start, bays, seed, inset=0, bands=True):
    pitch = (face.length-inset)/bays
    for f in range(floors):
        z = start+f*STOREY
        if bands:
            face.panel(face.length/2, z-.28, face.length, .56, PALE, .12)
        for b in range(bays):
            if occupied(f, b, seed):
                face.panel(inset+(b+.5)*pitch, z+(.35 if bands else 1.1), pitch-.42,
                           2.3 if bands else 1.6, ROOM, .1)
    if m.detail:
        for b in range(bays+1):
            face.panel(min(face.length-.07, max(.07, inset+b*pitch)), start,
                       .14, floors*STOREY, PALE if bands else SHADE, .16)


def tower(m):
    # Lower western slab and core, wrapped in long balconies.
    slab(m, -3.2, 11.6, 22.9, 20, 27.3, SHOULDER+1.1, TOWER, CREAM)
    slab(m, 2.2, 20, 22.9, 39, 27.3, SHOULDER+4.6, TOWER, GRAVEL)
    slab(m, 22.9, 13.6, 33.5, 19.3, BASE, SHOULDER+1.1, DEEP, CREAM)
    balconies(m, .2, 9.6, 22.9, 11.6, 38, BASE)
    balconies(m, .3, 20, 2.2, 38.5, 38, BASE)
    balconies(m, .3, 39, 22.9, 40.9, 38, BASE)
    rooms(m, m.wall((.2, 11.6), (22.9, 11.6)), 38, BASE, 7, 1, bands=False)
    rooms(m, m.wall((-3.2, 11.6), (.2, 11.6)), 38, BASE, 1, 2)
    rooms(m, m.wall((-3.2, 20), (-3.2, 11.6)), 38, BASE, 3, 3)
    rooms(m, m.wall((2.2, 39), (2.2, 20)), 38, BASE, 6, 4, bands=False)
    rooms(m, m.wall((22.9, 39), (2.2, 39)), 38, BASE, 7, 5, bands=False)
    rooms(m, m.wall((33.5, 13.6), (33.5, 19.3)), 38, BASE, 2, 6)

    # Slender corner bay with a white window grid.
    slab(m, 22.9, 9, 35.4, 13.6, BASE, 145, TOWER, False)
    rooms(m, m.wall((22.9, 9), (35.4, 9)), 39, BASE, 5, 7)
    rooms(m, m.wall((35.4, 9), (35.4, 13.6)), 39, BASE, 2, 8)

    # John Street wing stands on a pale stone base.
    slab(m, 22.9, 13, 34.8, 19.3, 0, BASE, STONE, False)
    slab(m, 22.9, 19.3, 35.5, 41.9, 0, 40, STONE, SHADE)
    slab(m, 22.9, 19.3, 33.6, 41.9, 40, 145, TOWER, False)
    balconies(m, 33.6, 23.1, 35.5, 41.9, 35, 40)
    slab(m, 33.6, 19.3, 35.5, 23.1, 40, 145, TOWER, False)
    rooms(m, m.wall((33.6, 23.1), (33.6, 41.9)), 35, 40, 6, 9, bands=False)
    rooms(m, m.wall((35.5, 19.3), (35.5, 23.1)), 35, 40, 1, 10)
    rooms(m, m.wall((33.6, 41.9), (22.9, 41.9)), 35, 40, 4, 11)
    rooms(m, m.wall((22.9, 41.9), (22.9, 39)), 35, 40, 1, 12)
    john = m.wall((35.5, 19.3), (35.5, 41.9))
    back = m.wall((35.5, 41.9), (22.9, 41.9))
    for face, bays in ((john, 5), (back, 3)):
        pitch = face.length/bays
        for j in range(8):
            for b in range(bays):
                if (j*3+b*2+bays) % 7:
                    glowing = (j*5+b*3) % 11 == 0
                    face.panel((b+.5)*pitch, 9+j*3.8, pitch-1, .95, ROOM if glowing else DEEP, .1)
        if m.detail:
            for z in (6.4, 14.1, 21.7, 29.3, 36.9):
                face.panel(face.length/2, z, face.length, .1, SHADE, .07)
    # Red-glazed residential entrance and the porch on John Street.
    door = m.wall((34.8, 13), (34.8, 19.3))
    door.panel(3.15, .1, 5.7, 5.2, glass("a5342c"), .12)
    john.panel(11, .1, 19, 4.6, PANE, .1)
    slab(m, 35.5, 16.9, 37.6, 38.5, 5.2, 5.8, BLACK, SHADE, True)
    m.light(36.3, 17, 3.4, 5, "ffb08c")

    # Two pale glass lanterns of equal height screen the machinery.
    for y0, y1 in ((9, 13.6), (19.3, 41.9)):
        slab(m, 22.9, y0, 35.5, y1, 146.2, TOP, CROWN, False, True)
        slab(m, 23.6, y0+.5, 34.8, y1-.5, 144.8, 146.3, BLACK, False)
        slab(m, 22.9, y0, 35.5, y1, TOP-1.3, TOP-1.25, GRAVEL)
        ring = rectangle(29.2, (y0+y1)/2, 12.6, y1-y0)
        for face in m.walls(ring):
            face.panel(face.length/2, TOP-.3, face.length, .3, PALE, .09)
            # Return the parapet inside, so it is solid from above.
            m.quad(face.pt(face.length, TOP-1.3, -.02), face.pt(0, TOP-1.3, -.02),
                   face.pt(0, TOP, -.02), face.pt(face.length, TOP, -.02), PALE)
            if m.detail:
                for z in range(148, 156, 2):
                    face.panel(face.length/2, z, face.length, .09, PALE, .08)
                n = round(face.length/2.2)
                for i in range(1, n):
                    face.panel(face.length*i/n, 146.3, .08, 10.4, PALE, .1)

    # Core roof plant stays below the lanterns.
    z = SHOULDER+4.6
    for x, y, w, d in ((7.2, 34, 5.8, 3), (9.3, 27.2, 3, 6)):
        m.box(x, y, z, w, d, 1, SHADE, top=BLACK, bottom=False)
    for x, y, w, d, h in ((14.5, 32.8, 1.5, 1.5, 1), (15.2, 26.6, 1.7, 4.2, 1.5), (19.8, 24.3, 3.3, 1.7, 1.2)):
        m.box(x, y, z, w, d, h, ALUMINIUM, bottom=False)
    for y in (12, 27, 37):
        m.box(31, y, TOP-1.25, 1.4, 1.2, .8, ALUMINIUM, bottom=False)
    if m.detail:
        for a, b in (((2.4, 20.2), (2.4, 38.8)), ((2.4, 38.8), (22.8, 38.8)), ((2.4, 20.2), (22.8, 20.2))):
            m.box((a[0]+b[0])/2, (a[1]+b[1])/2, z, max(.3, b[0]-a[0]), max(.3, b[1]-a[1]), .5, PALE, bottom=False)


def build(m):
    m.box(-7.2, 21.6, .02, 88.8, 44.8, .05, pavers("aaa79f"), bottom=False)
    rear_podium(m)
    king_street(m)
    ribbon(m)
    tower(m)
