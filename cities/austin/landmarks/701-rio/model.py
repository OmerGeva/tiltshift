"""701 Rio · office building at West Seventh and Rio Grande, Austin, Texas.

Local +X runs uphill along Seventh Street and +Y runs along Rio Grande.
Two-storey windows sit in a thin brick frame around a dark glass core.
"""
from math import pi
from art import (brick, clay, glass, metal, pavers, rectangle, turf, warm, washed, window)

PLACE = dict(name="701 Rio", at=[-97.7486306, 30.2710362], angle=-18.2,
             group="building", order=95, view=[-6, -2, 6, 18.9, 52, 84], detail=58,
             replace=[[0, 0, 24, 14]], clear=[[-.25, .05, 65, 40.5]],
             anchor=[0, 0, 25])

X0, X1, Y0, Y1 = -32.3, 31.8, -19.8, 19.9
PLAN = [(X0, Y0), (X1, Y0), (X1, Y1), (X0, Y1)]
FOOT = -5.2                       # below the lowest corner of the sloping site
DECK, TOP = 18.55, 19.44          # roof slab, brick parapet
SPLIT = 11.02                     # pale lower frame meets the dark upper corner
ZONES = [(3.72, 10.32), (11.42, 17.98)]   # paired storeys
T = .42                           # depth of the window reveals

WHITE = brick("d9d3cb")
DARK = brick("625f63")
FRAME = metal("37383c")
PANE = glass("34546c")
ROOMS = (window("5f6f78"), window("6e7470"), window("54697a"))

# Openings, measured from the left end of each outside wall.
SOUTH = [(0, 6.5), (9, 16.6), (19.3, 25.8), (28.5, 32), (34.2, 36.4),
         (43.4, 47.7), (50.2, 55.4), (58.2, 64.1)]
EAST = [(0, 6.7), (9.3, 17), (19.6, 27.2), (30, 36.8)]
NORTH = [(1.7+4.65*i, 4.5+4.65*i) for i in range(5)] + [(29.7, 32.5), (34.4, 38.8)] + \
        [(40.9+4.65*i, 43.7+4.65*i) for i in range(5)]
WEST = [(1.7, 4.1), (6, 11.7), (14.3, 20.3), (23, 30), (32.9, 39.7)]


def framed(m, k, wall, openings, slot=None, dark=None):
    """Brick piers, bands, reveals and a stable set of occupied rooms."""
    length = wall.length
    inset = T if k % 2 else 0     # east and west pieces stop behind the corners

    def piece(a, b, z, top, tint, depth=T):
        a, b = max(a, inset), min(b, length-inset)
        if b-a > .02:
            wall.box((a+b)/2, z, b-a, depth, top-z, tint, -T+depth/2)

    def tone(s, z):
        return DARK if dark and dark[0] <= s <= dark[1] and z >= SPLIT else WHITE

    def solid(a, b):
        if dark and b > dark[0] and a < dark[1]:
            for u, v in ((a, min(b, dark[1])), (max(a, dark[1]), b)):
                if v-u > .02:
                    piece(u, v, 2.72, SPLIT, WHITE)
                    piece(u, v, SPLIT, TOP, tone((u+v)/2, SPLIT))
        else:
            piece(a, b, 2.72, TOP, WHITE)

    edge = 0
    for a, b in openings+[(length, length)]:
        if slot and edge <= slot[0] and slot[1] <= a:
            solid(edge, slot[0])
            piece(*slot, FOOT, TOP-.16, DARK, .16)
            solid(slot[1], a)
        elif a > edge:
            solid(edge, a)
        edge = b
    for j, (a, b) in enumerate(openings):
        mid = (a+b)/2
        piece(a, b, 2.72, ZONES[0][0], WHITE)
        if tone(mid, SPLIT) is DARK:
            piece(a, b, ZONES[0][1], SPLIT, WHITE)
            piece(a, b, SPLIT, ZONES[1][0], DARK)
        else:
            piece(a, b, ZONES[0][1], ZONES[1][0], WHITE)
        piece(a, b, ZONES[1][1], TOP, tone(mid, SPLIT))
        u, v = max(a, T), min(b, length-T)
        n = max(2, round((v-u)/1.75))
        step = (v-u)/n
        for f, (z, top) in enumerate(ZONES):
            half = (top-z)/2
            wall.panel((u+v)/2, z+half-.24, v-u, .48, FRAME, -T+.12)
            for g in range(2):
                low = z+.1 if g == 0 else z+half+.26
                high = half-.36
                # Small groups of lit offices, identical at both scales.
                h = (j*7+k*11+(2*f+g)*5+(j*j+k)*(f+g+1)) % 13
                for i in range(n):
                    if h < 4 and (i+h) % 3 != 0:
                        wall.panel(u+step*(i+.5), low, step-.14, high,
                                   ROOMS[(h+i) % 3], -T+.06)
            if m.detail:
                for i in range(n+1):
                    s = min(max(u+step*i, u+.05), v-.05)
                    wall.panel(s, z, .1, top-z, FRAME, -T+.18)
                for q in (z+.06, top-.06):
                    wall.panel((u+v)/2, q-.06, v-u, .12, FRAME, -T+.2)


def street(m):
    """Open corner porch, shopfronts, and the solid uphill end."""
    xs, py, px = 6.2, -11.2, -21.6
    shade = glass("2c3e4b")
    ring = [(px, Y0+.75), (xs, Y0+.75), (xs, Y1-.4), (X0+.75, Y1-.4), (X0+.75, py), (px, py)]
    m.prism(ring, FOOT, 2.72, shade, cap=False)
    pale = brick("cbc6bf")
    m.prism([(xs, Y0+.02), (X1-.02, Y0+.02), (X1-.02, Y1-.02), (xs, Y1-.02)],
            FOOT, 2.72, pale, cap=False)
    # Concrete service wall on the alley, mostly buried at the uphill end.
    m.box((X0+xs)/2, Y1-.21, FOOT, xs-X0, .38, 2.72-FOOT, "bab7b1", top=False, bottom=False)

    s = m.wall((X0, Y0), (X1, Y0))
    w = m.wall((X0, Y1), (X0, Y0))
    # Floor slab above the porch, with its timber soffit.
    m.quad((X0, Y0, 2.71), (X0, py, 2.71), (px, py, 2.71), (px, Y0, 2.71), clay("b1764f"))
    for wall, a, b in ((s, .02, xs-X0), (w, 24.5, w.length)):
        wall.box((a+b)/2, 2.52, b-a, 1.55, .72, FRAME, .775)
        wall.model.quad(*[wall.pt(q, 2.49, o) for q, o in ((a, 1.5), (a, 0), (b, 0), (b, 1.5))],
                        clay("b1764f"))
    m.box(X0-.775, Y0-.775, 2.52, 1.55, 1.55, .72, FRAME)

    # Raised lobby terrace, dark brick planter and corner posts.
    m.box((X0+px)/2, (Y0+py)/2, FOOT, px-X0-.1, py-Y0-.1, -1.72-FOOT, pavers("a9a59d"), bottom=False)
    m.box((X0+px)/2, Y0+.45, FOOT, px-X0, .9, -.75-FOOT, DARK, top=turf("5d7448"), bottom=False)
    m.box(X0+.45, (Y0+py)/2-.35, FOOT, .9, py-Y0-2.5, -.75-FOOT, DARK, top=turf("5d7448"), bottom=False)
    m.box(X0+.72, py+.35, FOOT, 1.44, 2.5, 2.7-FOOT, DARK, top=False, bottom=False)
    m.box(px+.5, Y0+.75, FOOT, 1.5, 1.5, 2.7-FOOT, DARK, top=False, bottom=False)

    # The two glazed lobby walls glow through the porch.
    lobby = [m.wall((X0+.75, py), (px, py)), m.wall((px, py), (px, Y0+.75))]
    for wall in lobby:
        n = 5
        step = wall.length/n
        for i in range(n):
            wall.panel(step*(i+.5), -1.6, step-.18, 3.95, warm("c98d4c") if i % 2 == 0 else shade, .05)
        if m.detail:
            wall.panel(wall.length/2, .95, wall.length, .1, FRAME, .1)

    # Folded bronze lattice beside the entrance.
    bronze = metal("b48a55")
    u, v, z, top = 6.2, 10.4, -.7, 2.5
    if m.detail:
        n = 5
        step = (v-u)/n
        for i in range(n+1):
            m.beam(s.pt(u+i*step, z, -.5), s.pt(u+i*step, top, -.5), .045, bronze, 3)
        for i in range(n):
            for j in range(4):
                h = (top-z)/4
                a, b = (0, 1) if j % 2 else (1, 0)
                m.beam(s.pt(u+(i+a)*step, z+j*h, -.5), s.pt(u+(i+b)*step, z+(j+1)*h, -.5), .035, bronze, 3)
    else:
        for i in range(4):
            s.panel(u+(i+.5)*(v-u)/4, z, .22, top-z, bronze, -.45)

    # Dark brick shopfront piers, then warm retail bays.
    for wall, a, b, n in ((s, 13, xs-X0, 5), (w, .3, 28.8, 6)):
        step = (b-a)/n
        for i in range(n+1):
            wall.box(min(max(a+i*step, .5), wall.length-.5), FOOT, .95, .72, 2.7-FOOT, DARK, -.38, top=None)
        for i in range(n):
            q = a+(i+.5)*step
            if i % 3 == 1:
                wall.panel(q, -.35, step-1.5, 2.3, warm("b98250"), -.69)
            if m.detail:
                wall.panel(q, -.45, step-.95, .12, FRAME, -.62)
                for t in (-.25, .25):
                    wall.panel(q+t*step, FOOT, .1, 2.7-FOOT, FRAME, -.63)
    # Parking entrance and louvre near the uphill corner. Lettering omitted.
    s.panel(52.3, FOOT, 7.2, 1.95-FOOT, glass("24272b"), .05)
    s.panel(52.3, 1.95, 7.6, .3, FRAME, .09)
    s.panel(60.4, .75, 4.5, 1.65, metal("4d4e51"), .05)
    s.panel(43.2, FOOT, 3.6, 2-FOOT, shade, .05)
    n = m.wall((X1, Y1), (X0, Y1))
    n.panel(58.4, -1.1, 4.8, 2.7, metal("4d4e51"), .03)
    if m.detail:
        for i in range(5):
            s.panel(60.4, .9+.32*i, 4.5, .08, "85868a", .09)
            n.panel(58.4, -.9+.52*i, 4.8, .1, "85868a", .07)
        for q in (36.2, 41, 50.5):
            n.panel(q, FOOT, 1.5 if q < 50 else 4, 1.1-FOOT, metal("77797c"), .03)
        for q in (3.5, 8.2, 15.5, 22, 30):
            m.light(*s.pt(q, 2.3, .8), 4.2, "ffbf80")
        m.light(X0+.2, Y0+9, .6, 3.6, "ffc78c", True)


def roof(m):
    """White roof, screened plant, stair tower and the north terrace."""
    m.cap(PLAN, DECK, "cbc9c4")
    wall = brick("77716d")
    # Stair and lift tower opens onto the terrace.
    m.box(-11, 5.1, DECK, 9.6, 9, 4.75, wall, top="c0beb9", bottom=False)
    m.box(-11, 5.1, DECK+4.75, 9.8, 9.2, .18, FRAME, top="c0beb9")
    door = m.wall((-6.2, 9.6), (-15.8, 9.6))
    door.panel(5.6, DECK, 2.1, 2.5, warm("d5a269"), .05)
    # Open plant court behind brick walls.
    x0, x1, y0, y1, t, h = -6.2, 24.6, -4.6, 7, .3, 2.6
    m.box((x0+x1)/2, y1-t/2, DECK, x1-x0, t, h, wall, bottom=False)
    m.box((x0+x1)/2, y0+t/2, DECK, x1-x0, t, h, wall, bottom=False)
    m.box(x1-t/2, (y0+y1)/2, DECK, t, y1-y0-2*t, h, wall, bottom=False)
    m.box(x0+t/2, (y0+.6)/2, DECK, t, .6-y0-2*t+.3, h, wall, bottom=False)
    m.quad((x0+t, y0+t, DECK+.05), (x1-t, y0+t, DECK+.05), (x1-t, y1-t, DECK+.05), (x0+t, y1-t, DECK+.05), "a5a6a5")
    units = [(-2.3, 1.4, 4.4, 6.8, 2.1), (4, 1.4, 4.4, 6.8, 2.1), (10.2, 1.4, 4.2, 6.6, 1.9),
             (15.4, 3.2, 3.2, 3.6, 1.7), (15.4, -1.4, 3.2, 3.2, 1.7), (20.8, 2.3, 3.8, 5, 3.6)]
    for i, (x, y, w, d, high) in enumerate(units):
        m.box(x, y, DECK+.05, w, d, high, metal("a6abad" if i != 5 else "bcbdba"), bottom=False)
        for q in (-.25, .25):
            m.column(x, y+q*d, DECK+.05+high, min(w, d*.5)*.36, .22, "4f585e", 10 if m.detail else 6)
        if m.detail:
            m.box(x, y, DECK+.5, w+.06, d+.06, .12, "7f8689", top=False, bottom=False)
    if m.detail:
        for x in (.9, 7.2, 13):
            m.box(x, .8, DECK+.35, .5, 7.4, .4, metal("b4b8b8"), bottom=False)
        for x, y in ((-26, -12), (-20, 8), (-9, -13), (7, -14), (22, -12), (28.2, -1)):
            m.column(x, y, DECK, .28, .7, "aeb2b3", 7)
        m.box(-24, -5, DECK, 1.4, 1.4, .55, "cbcac5", bottom=False)
        m.box(14, -11, DECK, 1.4, 1.4, .55, "cbcac5", bottom=False)

    # Terrace runs from the stair tower to the uphill end.
    a, b, low, high = -16.4, 30.9, 7.1, 19.2
    m.quad((-6.1, low, DECK+.08), (b, low, DECK+.08), (b, high, DECK+.08), (-6.1, high, DECK+.08), pavers("a79f94"))
    m.quad((a, 9.8, DECK+.08), (-6.1, 9.8, DECK+.08), (-6.1, high, DECK+.08), (a, high, DECK+.08), pavers("a79f94"))
    z = DECK+.08
    green, tub = turf("67834e"), metal("55565a")
    for x, y, w, d in ((-3, 8, 5.4, 1.2), (12, 8, 8, 1.2), (24.5, 8, 6, 1.2),
                       (-12, 17.6, 5, 1.4), (1, 17.6, 6, 1.4), (15, 17.6, 6, 1.4), (27.5, 17.6, 4.5, 1.4)):
        m.box(x, y, z, w, d, .85, tub, top=green, bottom=False)
    for x, y in ((-4, 13), (10.5, 13), (22, 13)):
        m.box(x, y, z, 5.6, 3, .12, green, bottom=False)
    for x in (-8.5, 6, 20):
        m.box(x, 10.4, z, 4.4, .3, 1.2, clay("9a6544"), bottom=False)
    # A pale lit art wall faces the terrace. The artwork is left blank.
    q = m.wall((x1, y1), (x0, y1))
    q.panel(12.6, DECK+.55, 9, 1.75, washed("e6d8bf"), .05)
    # Railing just inside the parapet.
    for p, r in (((a, high), (b, high)), ((b, low), (b, high)), ((a, 9.8), (a, high))):
        rail = m.wall(p, r)
        m.beam((*p, TOP+.42), (*r, TOP+.42), .05, FRAME, 3)
        if m.detail:
            n = max(2, round(rail.length/2.4))
            for i in range(n+1):
                m.beam(rail.pt(rail.length*i/n, z), rail.pt(rail.length*i/n, TOP+.42), .035, FRAME, 3)
            m.beam((*p, TOP+.12), (*r, TOP+.12), .025, FRAME, 3)
    # Festoon posts and lamps.
    posts = [(-6.5, 11), (-6.5, 16.4), (6.5, 11), (6.5, 16.4), (17.5, 11), (17.5, 16.4)]
    for x, y in posts:
        m.box(x, y, z, .2, .2, 3.1, FRAME, bottom=False)
    for i, j in ((0, 3), (1, 2), (2, 5), (3, 4)):
        p, r = posts[i], posts[j]
        c = ((p[0]+r[0])/2, (p[1]+r[1])/2, z+2.45)
        for e in (p, r):
            m.wire((*e, z+3), c, .02, "4c4845")
            if m.detail:
                for t in (.25, .55, .85):
                    m.light(e[0]+(c[0]-e[0])*t, e[1]+(c[1]-e[1])*t, z+3-.55*t, .55, "ffd194", True)
    for x in (0, 12):
        m.light(x, 13.7, z+.4, 6, "ffbd78")
    if m.detail:
        for x, y in ((-1.5, 15), (4, 14.8), (13.4, 15), (19.6, 14.8), (26, 11.5)):
            m.column(x, y, z, .06, .72, FRAME, 5, cap=False)
            m.column(x, y, z+.72, .5, .05, "cfc8bb", 9)
            for t in (-.85, .85):
                m.box(x+t, y, z, .5, .5, .46, "3f4043", bottom=False)
    for x, y in ((-12, 17.6), (2.2, 17.6), (16.5, 17.6), (28, 17.6)):
        m.tree(x, y, z+.8, 2.3, "oak")


def build(m):
    inner = [(X0+T, Y0+T), (X1-T, Y0+T), (X1-T, Y1-T), (X0+T, Y1-T)]
    m.prism(inner, 2.72, DECK, PANE, cap=False)
    walls = m.walls(PLAN)
    framed(m, 0, walls[0], SOUTH, slot=(38.5, 41))
    framed(m, 1, walls[1], EAST)
    framed(m, 2, walls[2], NORTH, slot=(24.9, 27.7), dark=(27.7, 64.1))
    framed(m, 3, walls[3], WEST, dark=(0, 12.9))
    # Thin dark coping around all four brick parapets.
    for k, wall in enumerate(walls):
        cut = .5 if k % 2 else 0
        wall.box(wall.length/2, TOP, wall.length-2*cut, .5, .1, FRAME, -.22)
    if m.detail:
        # Slim posts turn the two glazed street corners.
        for x, y in ((X0+T-.05, Y0+T-.05), (X1-T+.05, Y0+T-.05)):
            for z, top in ZONES:
                m.box(x, y, z, .2, .2, top-z, FRAME, top=False, bottom=False)
    street(m)
    roof(m)
