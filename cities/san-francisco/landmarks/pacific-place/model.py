"""Pacific Place, 22 Fourth Street. Metres above the plaza. See source.json.

+X faces Fourth Street and +Y faces Market Street before the turn in PLACE.
The tower steps down in four steps to a planted roof beside the Pacific Building.
"""
from art import edges, glass, metal, window

FRONT = 50.1      # Fourth Street wall
SOUTH = -2.55     # plaza wall
NORTH = 16.6
FLOOR = 3.65
ROOF = 67.6
BASE = 17.0       # dark base on the front half
# start, end, roof of each step from the penthouse to Fourth Street
STEPS = [(16, 28.9, 60.3), (28.9, 31.35, 56.6), (31.35, 33.9, 52.9),
         (33.9, 36.45, 49.2), (36.45, FRONT, 45.65)]
TOWER = [(-14.4, SOUTH), (16, SOUTH), (16, NORTH), (6.35, NORTH), (6.35, 28.8),
         (-9.25, 28.8), (-9.25, 15), (-14.4, 9.6)]

PLACE = dict(
    name="Pacific Place", at=[-122.4056118, 37.784772], angle=45, group="building",
    order=80, view=[18, 7, 31, 18.0, 54, -72], anchor=[2, 8, 72], detail=54,
    # Two adjoining survey footprints, drawn just inside their edges.
    replace=[
        [(24.4, 16.7), (24.3, -2.4), (26.1, -2.4), (26, -9.5), (16.2, -9.9), (16.2, -14.9),
         (16.1, -19.5), (6.3, -19.5), (6.3, -22.1), (-4, -22.1), (-3.9, -14.7), (-12.9, -14.6),
         (-13, -24.4), (-25.8, -24.1), (-25.7, -2.2), (-13.2, 10.2), (-8, 15.6), (-7.8, 30.1),
         (6.5, 29.7), (6.5, 16.9)],
        [(45.1, 30), (45.2, 21.5), (50.8, 21.5), (50.5, -2.3), (24.5, -2.2), (24.6, 16.7),
         (35.5, 16.7), (35.5, 29.9)]])

WHITE, SHADE = "e3e4df", "cfd2ce"
DARK, BLACK = "626a6e", "34393c"
RIM = metal("eff0eb")
DECK = "c8c9c3"
WOOD, PLANT = "8f6a50", "648353"
PANE = glass("33434d")


def build(m):
    seed = 0

    def bright(k, floor):
        """The same few occupied rooms at both levels of detail."""
        n = (k*7919 + floor*104729 + seed*15485863 + (k*floor + 3)*6151) % 1009
        return n % 7 == 0, ("6d6250", "5b666b", "75684f")[n % 3]

    def strip(wall, start, end, first, last, out=.05):
        """Ribbon windows. The first floor in this count has its head at 58.8 m."""
        nonlocal seed
        seed += 1
        length = end-start
        bays = max(1, round(length/3.0))
        for floor in range(first, last+1):
            top = 58.8-floor*FLOOR
            tall = top < BASE
            h = 2.55 if tall else 1.6
            wall.panel((start+end)/2, top-h, length, h, PANE, out)
            for k in range(bays):
                on, tint = bright(k, floor)
                if on:
                    wall.panel(start+(k+.5)*length/bays, top-h+.12, length/bays*.86, h-.24,
                               window(tint), out+.045)
            if m.detail:
                for z, paint in ((top, WHITE), (top-h-.14, WHITE)):
                    a, b = start-.08, end+.08
                    lip = out+.27
                    m.quad(wall.pt(a, z+.14, 0), wall.pt(a, z+.14, lip),
                           wall.pt(b, z+.14, lip), wall.pt(b, z+.14, 0), paint)
                    m.quad(wall.pt(a, z, lip), wall.pt(b, z, lip),
                           wall.pt(b, z+.14, lip), wall.pt(a, z+.14, lip), paint)
                count = bays*2
                for k in range(1, count):
                    wall.panel(start+k*length/count, top-h, .13, h, SHADE, out+.09)

    def joints(wall, start, end, low, high, paint=SHADE):
        """Panel joints on the blank concrete."""
        if not m.detail:
            return
        z = 58.8-14*FLOOR
        while z < high-1:
            if z > low+1:
                wall.panel((start+end)/2, z, end-start, .1, paint, .04)
            z += FLOOR
        n = round((end-start)/4.8)
        for k in range(1, n):
            wall.panel(start+k*(end-start)/n, low, .1, high-low, paint, .04)

    def parapet(ring, deck, top, paint=DECK, thick=.35):
        """Roof slab and the back of its parapet. Rings are convex or simple."""
        xs, ys = [p[0] for p in ring], [p[1] for p in ring]
        assert len(ring) == 4
        x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
        inner = [(x0+thick, y0+thick), (x1-thick, y0+thick), (x1-thick, y1-thick), (x0+thick, y1-thick)]
        m.cap(ring, top, RIM, [inner[::-1]])
        for a, b in edges(inner):
            m.quad((*b, deck), (*a, deck), (*a, top), (*b, top), SHADE)
        m.cap(inner, deck, paint)

    def block(x0, y0, x1, y1, z, h, paint, top=None):
        m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, h, paint, top=top, bottom=False)

    # Main shaft. Thin rim, recessed roof.
    top = 68.5
    m.sides(TOWER, -1.8, TOWER, top, WHITE)
    inner = [(-14, SOUTH+.4), (15.6, SOUTH+.4), (15.6, NORTH-.4), (5.95, NORTH-.4), (5.95, 28.4),
             (-8.85, 28.4), (-8.85, 14.84), (-14, 9.44)]
    m.cap(TOWER, top, RIM, [inner[::-1]])
    for a, b in edges(inner):
        m.quad((*b, ROOF), (*a, ROOF), (*a, top), (*b, top), SHADE)
    m.cap(inner, ROOF, DECK)

    # Stepped floors toward Fourth Street.
    south = m.wall((-14.4, SOUTH), (FRONT, SOUTH))
    north = m.wall((FRONT, NORTH), (6.35, NORTH))
    front = m.wall((FRONT, SOUTH), (FRONT, NORTH))
    for i, (a, b, z) in enumerate(STEPS):
        rim = z+.75
        below = STEPS[i+1][2] if i+1 < len(STEPS) else -1.8
        for low, high, paint in ((-1.8, BASE, DARK), (BASE, rim, WHITE)):
            m.quad((a, SOUTH, low), (b, SOUTH, low), (b, SOUTH, high), (a, SOUTH, high), paint)
            m.quad((b, NORTH, low), (a, NORTH, low), (a, NORTH, high), (b, NORTH, high), paint)
        if i+1 < len(STEPS):
            m.quad((b, SOUTH, below), (b, NORTH, below), (b, NORTH, rim), (b, SOUTH, rim), WHITE)
            riser = m.wall((b, SOUTH), (b, NORTH))
            riser.panel(riser.length/2, below+.75, 15.6, 1.75, PANE, .05)
            for k in range(5):
                if bright(k, i+31)[0]:
                    riser.panel(1.77+(k+.5)*3.12, below+.87, 2.7, 1.5, window("6d6250"), .1)
            if m.detail:
                for k in range(1, 10):
                    riser.panel(1.77+k*1.56, below+.75, .13, 1.75, SHADE, .14)
        parapet([(a, SOUTH), (b, SOUTH), (b, NORTH), (a, NORTH)], z, rim, "d5d6d0" if i else DECK)
    for low, high, paint in ((-1.8, BASE, DARK), (BASE, 46.4, WHITE)):
        m.quad((FRONT, SOUTH, low), (FRONT, NORTH, low), (FRONT, NORTH, high),
               (FRONT, SOUTH, high), paint)

    # Windows by floor, with the long blank piers left whole.
    strip(south, 11.2, 19.9, 0, 13)
    joints(south, .3, 10.9, 0, 67)
    joints(south, 20.3, 30.2, 0, 67)
    strip(north, FRONT-44.2, FRONT-16.3, 4, 7)
    strip(north, FRONT-34.4, FRONT-16.3, 8, 12)
    for f, (a, b, z) in enumerate(STEPS[:4]):
        # each terrace shortens the ribbons above it by one step
        strip(south, 30.8, b+14.4-.6, f, f)
        strip(north, FRONT-b+.6, FRONT-16.3, f, f)
    strip(south, 30.8, 63.6, 4, 13)
    strip(front, .75, 14.8, 4, 12)
    joints(front, 14.9, 19, BASE, 45.5)
    west = m.wall((6.35, NORTH), (6.35, 28.8))
    strip(west, .5, 11.7, 0, 12)
    end = m.wall((6.35, 28.8), (-9.25, 28.8))
    strip(end, .9, 12.1, 1, 6)
    joints(end, .3, 15.3, 34, 67)
    back = m.wall((-14.4, 9.6), (-14.4, SOUTH))
    joints(back, .2, 12, 0, 67)
    for floor in range(0, 16):
        top_ = 62.6-floor*FLOOR
        on, tint = bright(3, floor+50)
        back.panel(6.8, top_-1.75, 1.5, 1.75, window(tint) if on else PANE, .06)

    # Low roof in the light court, tucked between the tower and the hotel.
    court = [(6.35, NORTH), (34.9, NORTH), (34.9, 29.5), (6.35, 29.5)]
    m.quad(*[(*p, 10) for p in court], "8f9695")
    for x in (8.5, 13, 17.6, 22.2, 26.8, 32.2):
        block(x-.6, 17.8, x+.6, 28.4, 10, 1.15, "747e80")

    # Entrance wing with its ninth-floor garden.
    wing = [(34.9, NORTH), (44.6, NORTH), (44.6, 29.6), (34.9, 29.6)]
    for low, high, paint in ((-1.8, BASE, DARK), (BASE, 32, WHITE)):
        m.quad((44.6, NORTH, low), (44.6, 29.6, low), (44.6, 29.6, high), (44.6, NORTH, high), paint)
        m.quad((44.6, 29.6, low), (34.9, 29.6, low), (34.9, 29.6, high), (44.6, 29.6, high), paint)
        m.quad((34.9, 29.6, low), (34.9, NORTH, low), (34.9, NORTH, high), (34.9, 29.6, high), paint)
    parapet(wing, 31.2, 32)
    door = m.wall((44.6, NORTH), (44.6, 29.6))
    door.panel(6.9, 28.1, 9.8, 1.5, PANE, .06)
    joints(door, .3, 12.8, 13, 28, "bcc1be")
    # Stone portal, no lettering.
    block(44.6, 21.5, 45.15, 28.9, -.6, 12.2, BLACK)
    portal = m.wall((45.15, 21.5), (45.15, 28.9))
    portal.panel(3.7, 0, 6.3, 7.8, glass("60777d"), .05)
    portal.panel(3.7, 2.9, 4.6, .55, window("ffd18f"), .1)
    portal.panel(3.7, 6.1, 3.2, .4, window("ffd18f"), .1)
    if m.detail:
        for z in (2.65, 5.1, 7.75):
            portal.panel(3.7, z, 6.3, .16, RIM, .14)
        for s in (.55, 2.12, 3.7, 5.28, 6.85):
            portal.panel(s, 0, .12, 7.8, RIM, .14)
        m.light(47.5, 25.2, 3.2, 7, "ffc684")

    # White shop pavilion projecting to the pavement.
    block(44.7, -2.95, 51, 21.5, -1.8, 9.6, WHITE, DECK)
    shop = m.wall((51, -2.95), (51, 21.5))
    side = m.wall((51, 21.5), (45.2, 21.5))
    flank = m.wall((45, -2.95), (51, -2.95))
    for wall, count in ((shop, 7), (side, 2), (flank, 2)):
        bay = (wall.length-.8)/count
        for k in range(count):
            s = .4+(k+.5)*bay
            for row, (z, h) in enumerate(((.25, 2.75), (3.75, 3.1))):
                on = wall is shop and (k*3+row*2) % 5 == 0
                wall.panel(s, z, bay-.45, h, window("877356") if on else glass("4d6067"), .05)
                if m.detail and row:
                    wall.panel(s, z+1.5, bay-.45, .1, RIM, .11)
                    wall.panel(s, z, .1, h, RIM, .11)
    block(44.9, -3.1, 51.35, 21.6, 3.2, .3, RIM)
    block(44.7, -3.1, 51.3, 21.6, 7.8, .28, RIM, DECK)
    # The planted screen beside the doors.
    for k in range(10 if m.detail else 3):
        z = .5+k*(.75 if m.detail else 2.6)
        reach = 5.1-abs(k-3)*.32 if m.detail else 4.2
        block(45.25, 21.75, 45.25+reach, 22.15, z, .24, BLACK)
        block(45.3, 21.72, 45.2+reach, 22.24, z+.24, .27, PLANT)

    # Plaza canopy, colonnade and pavilion.
    block(-4.6, -6.1, 16, SOUTH, 3.65, .4, RIM, "d6d7d2")
    m.quad(*[(*p, 3.63) for p in ((-4.6, SOUTH), (16, SOUTH), (16, -6.1), (-4.6, -6.1))], SHADE)
    for a, b, paint in ((10.2, 30, "46545b"), (31, 45, "46545b"), (45.6, 58.6, "46545b")):
        south.panel((a+b)/2, -.2, b-a, 3.5, glass(paint), .06)
        for k in range(round((b-a)/4.7)):
            if k % 3 == 1:
                south.panel(a+(k+.5)*4.7, 0, 3.3, 2.8, window("81704f"), .12)
        if m.detail:
            for k in range(1, round((b-a)/2.35)):
                south.panel(a+k*2.35, -.2, .16, 3.5, SHADE, .17)
    for x in (-4, 2.4, 8.8, 15.4) if m.detail else (-4, 15.4):
        m.column(x, -5.6, -.6, .23, 4.25, WHITE, 8, cap=False)
    block(.9, -20, 5.9, -14.7, -1.4, 6.25, glass("66787c"), "c9ccc7")
    block(-1, -19.2, .9, -15.5, -1.4, 4.55, glass("66787c"), "c9ccc7")
    if m.detail:
        for x in (.9, 2.55, 4.25, 5.9):
            for y in (-20, -14.7):
                block(x-.09, y-.09, x+.09, y+.09, -1.4, 6.3, RIM)

    # Roof plant placed from the survey.
    for x0, y0, x1, y1, z in ((-6.8, 9.7, -3.6, 15.8, 70.2), (-6, 19, -4, 20, 69.5), (-13, -1.3, -8.6, .9, 68.45),
                              (6.6, -2, 13, 5, 68.65), (-.6, 21.8, 2.2, 28, 68.65), (-1.1, 8.8, 0, 11.7, 70.2),
                              (-.8, 3.9, 2, 5.9, 68), (-3, 15.8, -2, 20.7, 68.7), (-3.8, -.9, 4.7, .9, 68.35)):
        block(x0, y0, x1, y1, ROOF, z-ROOF, "aeb5b4", "c2c7c4")
    if m.detail:
        for x in (-6, -4.4):
            for y in (10.8, 12.75, 14.7):
                m.column(x, y, 70.2, .55, .14, "6f797b", 10)
        for y in (3.2, 5.2, 9.8):
            block(17.4, y, 18.4, y+.9, 60.3, .65, "b4baba")

    # Two planted terraces, seen in the overhead photograph.
    for x0, y0, x1, y1, deck in ((39.2, -.4, 47.6, 14.2, 45.66), (36.7, 18.6, 43.2, 28, 31.21)):
        m.quad((x0, y0, deck+.04), (x1, y0, deck+.04), (x1, y1, deck+.04), (x0, y1, deck+.04), "a39483")
        for a, b, c, d in ((x0, y0, x1, y0+1.3), (x0, y1-1.3, x1, y1), (x1-1.3, y0+1.3, x1, y1-1.3)):
            block(a, b, c, d, deck, .5, WOOD, PLANT)
            if m.detail:
                n = round(max(c-a, d-b)/1.5)
                for k in range(n):
                    t = (k+.5)/n
                    x, y = (a+(c-a)*t, (b+d)/2) if c-a > d-b else ((a+c)/2, b+(d-b)*t)
                    m.column(x, y, deck+.5, .5, .55+.2*(k % 3), ("5b7d4c", "73905a", "86985d")[k % 3],
                             6, .22)
    if m.detail:
        def rail(points, z):
            for a, b in zip(points, points[1:]):
                n = max(1, round(max(abs(b[0]-a[0]), abs(b[1]-a[1]))/2.4))
                for h in (.5, .95):
                    m.beam((*a, z+h), (*b, z+h), .035, RIM, 3)
                for k in range(n+1):
                    x, y = a[0]+(b[0]-a[0])*k/n, a[1]+(b[1]-a[1])*k/n
                    m.beam((x, y, z), (x, y, z+.97), .035, RIM, 3)
        rail([(36.8, SOUTH+.18), (49.9, SOUTH+.18), (49.9, NORTH-.18), (36.8, NORTH-.18)], 46.4)
        rail([(44.42, NORTH+.2), (44.42, 29.4)], 32)
