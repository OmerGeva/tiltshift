"""Third + Shoal office tower · 208 Nueces Street, Austin."""
from art import clear_glass, curtain, glass, lit, metal, pavers, rectangle, turf, window

PLACE = {'name': 'Third + Shoal',
 'at': [-97.7500225, 30.266708],
 'angle': -17.7,
 'group': 'building',
 'view': [-3, 0, 60, 18.0, 52, 108],
 'detail': 67,
 'replace': [[0, 0, 3, 3]],
 'anchor': [6, 4, 126]}

# Surveyed envelope in the building's own axes, x east along Third Street.
EAST, SOUTH, NORTH = 31.5, -20.4, 18.8
CANOPY_WEST, CANOPY_NORTH = -30.6, 21.7
TOP = 124.29
# Estimated tier lines and storey heights within that envelope.
BLOCK, MAIN, UPPER = -28.6, -23.5, -15.0      # successive west faces
NOTCH, GARDEN = -1.6, -10.5                   # south ends of the creek block and top tier
BASE, RISE, LEVEL = 10.5, 4.35, 3.0
OFFICE = BASE + 12*LEVEL                      # 46.50
CREEK = OFFICE + 9*RISE                       # 85.65
TERRACE = OFFICE + 13*RISE                    # 103.05

TEAL = curtain("4b7f7f")
PANE = glass("3f7072")
SPANDREL = glass("2d5356")
WHITE = "dcd8cf"
SCREEN = "c8c0b4"
JOINT = "aaa297"
FIN = metal("668383")
DARK = metal("454c4e")
LED = lit("fff0d2")


def shell(m, a, b, z, top, paint):
    m.quad((*a, z), (*b, z), (*b, top), (*a, top), paint)
    return m.wall(a, b)


def fins(m, w, z, top, tint, start=0, end=None, step=1.55):
    """Projecting vertical blades. The far model keeps every third, flat."""
    end = w.length if end is None else end
    n = max(1, round((end-start)/step))
    for i in range(n+1):
        s = min(w.length-.1, max(.1, start+(end-start)*i/n))
        if m.detail:
            for side in (-1, 1):
                p, q = w.pt(s+.05*side, z, .05), w.pt(s+.05*side, z, .24)
                if side < 0:
                    p, q = q, p
                m.quad(q, p, (*p[:2], top), (*q[:2], top), tint)
            w.panel(s, z, .1, top-z, tint, .24)
        elif not i % 3:
            w.panel(s, z, .17, top-z, tint, .2)


def offices(m, w, z, count, band, height):
    """One spandrel at each floor line, identical at both scales."""
    for i in range(count):
        w.panel(w.length/2, z+i*RISE, w.length, height, band, .09)


def garage_glass(m, a, b, z, top):
    """Parking levels continue the curtain wall on Third and Nueces."""
    w = shell(m, a, b, z, top, PANE)
    if m.detail:
        for i in range(round((top-z)/LEVEL)):
            w.panel(w.length/2, z+i*LEVEL, w.length, .16, SPANDREL, .06)
    return w


def garage_screen(m, a, b, z, top):
    """Pale perforated panels facing the creek and the hotel."""
    w = shell(m, a, b, z, top, SCREEN)
    if m.detail:
        for i in range(1, int((top-z)/LEVEL)):
            w.panel(w.length/2, z+i*LEVEL, w.length, .1, JOINT, .1)
        n = max(2, round(w.length/3.1))
        for i in range(1, n):
            w.panel(w.length*i/n, z, .1, top-z, JOINT, .115)
    return w


def led(m, w, z, top, first, last):
    """Five slim lines of light on the fins, an original simplification."""
    for i in range(5):
        w.panel(first+(last-first)*i/4, z, .2 if m.detail else .26, top-z, LED, .32)


def parapet(m, ring, z, height, tint, cap=WHITE):
    for w in m.walls(ring):
        w.box(w.length/2, z, w.length, .34, height, tint, -.17, cap)


def guard(m, a, b, z):
    """Glass balustrade with a rail that reads from the air."""
    w = m.wall(a, b)
    w.panel(w.length/2, z, w.length, 1.15, clear_glass("b4cfce"), -.5)
    w.box(w.length/2, z+1.15, w.length, .1, .08, DARK, -.5)


def pergola(m, x, y, z, w, d):
    """White slatted shelter on the roof garden."""
    m.box(x, y, z+3.0, w, d, .3, "ece9e2")
    for s in (-1, 1):
        m.box(x+s*(w/2-.15), y, z, .3, d, 3.0, "e2ded6", top=False, bottom=False)
    if m.detail:
        n = round(w/.8)
        for i in range(n):
            m.box(x-w/2+(i+.5)*w/n, y, z+3.3, .16, d, .16, "cfcbc3", bottom=False)


def balcony(m, z):
    """Angled balcony in the corner behind the creek block."""
    ring = [(MAIN, NOTCH), (MAIN-3.3, NOTCH), (MAIN-3.3, NOTCH-4.2), (MAIN, NOTCH-6.0)]
    m.prism(ring, z-.3, z, "b5aea3", bottom=True)
    if m.detail:
        for a, b in ((ring[1], ring[2]), (ring[2], ring[3])):
            w = m.wall(a, b)
            w.panel(w.length/2, z, w.length, 1.05, clear_glass("b4cfce"), -.1)
            w.box(w.length/2, z+1.05, w.length, .08, .07, DARK, -.1)


def street(m):
    """Two-storey shopfronts under a deep wraparound canopy."""
    plan = [(-26.4, SOUTH+.5), (EAST-.4, SOUTH+.5), (EAST-.4, NORTH-.4),
            (3.0, NORTH-.4), (3.0, 16.2), (-26.4, 16.2)]
    m.prism(plan, -4, BASE, glass("3c4b4b"), cap=False)
    # Podium roof in front of the recessed south bay.
    m.cap([(-26.4, SOUTH+.5), (MAIN, SOUTH+.5), (MAIN, NOTCH), (-26.4, NOTCH)], BASE, "c9c4b9")
    # Undersides of the office floors past the shopfronts.
    for ring in ([(BLOCK, NOTCH), (MAIN, NOTCH), (MAIN, NORTH), (BLOCK, NORTH)],
                 [(MAIN, SOUTH), (EAST, SOUTH), (EAST, NORTH), (MAIN, NORTH)]):
        m.cap(ring[::-1], BASE, "9b8a70")
    # Canopy, with a timber soffit.
    for x, y, w, d in ((-14.1, 18.95, 33.0, 5.5), (-28.75, -.8, 3.7, 34.0)):
        m.box(x, y, 9.35, w, d, 1.1, metal("c3c7c5"), top="d3d3ce", bottom=False)
        ring = rectangle(x, y, w, d)
        m.cap(ring[::-1], 9.35, "a9743f")
    # Upper terrace along the creek, wrapping the corner beside the lobby.
    m.box(-28.4, -.7, 4.5, 4.4, 34.2, .4, "bcb6ab")
    m.box(-20.5, 18.3, 4.5, 11.5, 4.2, .4, "bcb6ab")
    for x, y in [(-30.2, -17.2), (-30.2, -9), (-30.2, 0), (-30.2, 9), (-30.2, 20.8),
                 (-15.2, 20.8), (-6.4, 20.8), (2.0, 20.8)]:
        m.box(x, y, -4, .7, .7, 13.35, "a7a39b", top=False, bottom=False)
    if m.detail:
        guard(m, (-14.8, 20.9), (-30.4, 20.9), 4.9)
        guard(m, (-31.1, 20.4), (-31.1, -17.8), 4.9)
    walls = m.walls(plan)
    for k, w in enumerate(walls):
        if w.length < 4:
            continue
        n = round(w.length/4.4)
        step = w.length/n
        w.panel(w.length/2, 9.4, w.length, 1.1, "b9bab5", .16)
        w.panel(w.length/2, 4.4, w.length, .7, DARK, .12)
        for i in range(n+1):
            s = min(w.length-.3, max(.3, i*step))
            w.panel(s, -4, .6, BASE+4, "9f9b94", .14)
        if m.detail:
            for i in range(n):
                for t in (1/3, 2/3):
                    w.panel((i+t)*step, 0, .08, 9.4, DARK, .1)
        # Lobby and a few shops stay lit.
        for i in range(n):
            if (k == 4 and i in (0, 1, 3, 4, 6)) or (k == 5 and i in (2, 5)) or (k == 1 and i in (5, 7)) or (k == 2 and i in (1, 2, 4)):
                w.panel((i+.5)*step, .3, step-.9, 3.9, window("b98a55"), .07)
    lobby = walls[4]
    lobby.panel(6.6, 5.2, 7.2, 3.9, window("b98a55"), .08)
    if m.detail:
        # Parking entry on Nueces and lobby doors on Third.
        walls[1].panel(12, 0, 7.4, 4.3, "2b2d2d", .18)
        for s in (5.4, 6.6, 7.8):
            lobby.panel(s, 0, .09, 3.2, DARK, .2)
        lobby.panel(6.6, 3.2, 4.2, .16, DARK, .2)
    for x in (-24, -12, -3):
        m.light(x, 20.4, 8.9, 7, "ffc27c", False)
    m.light(-29, -6, 8.9, 7, "ffc27c", False)


def crown(m):
    """Flat white roof, long service slot and small plant at the west end."""
    ring = [(UPPER, GARDEN), (EAST, GARDEN), (EAST, NORTH), (UPPER, NORTH)]
    deck = TOP-1.5
    m.cap(ring, deck, "deddd7")
    parapet(m, ring, deck, 1.5, metal("6e8b8a"), "c8cfcc")
    m.box(9.5, 6.6, deck, 28.6, 2.5, .8, "bfc1bd", top="35393a", bottom=False)
    m.box(-10.3, 8.5, deck, 4.4, 8.2, 1.05, "a9adaa", bottom=False)
    if m.detail:
        for i in range(12):
            m.box(-3.6+i*2.38, 6.6, deck+.8, .16, 2.3, .12, "7d8281", bottom=False)
        for y in (6.1, 8.5, 10.9):
            m.column(-10.3, y, deck+1.05, .9, .22, "4c5253", 12)
        for x, y in ((1, -5), (12, -5), (23, -5), (1, 14), (23, 14)):
            m.box(x, y, deck, 1.5, 1.5, .5, "b4b7b3", bottom=False)
        for x in (UPPER+.7, EAST-.7):
            for y in (GARDEN+.7, NORTH-.7):
                m.column(x, y, TOP, .13, .3, lit("ff4a38"), 6)


def garden(m):
    """L-shaped roof garden west and south of the top tier."""
    z = TERRACE
    plan = [(MAIN, SOUTH), (EAST, SOUTH), (EAST, GARDEN), (UPPER, GARDEN),
            (UPPER, NORTH), (MAIN, NORTH)]
    m.cap(plan, z, pavers("c6bdae"))
    for a, b in (((MAIN, NORTH), (MAIN, SOUTH)), ((MAIN, SOUTH), (EAST, SOUTH)),
                 ((EAST, SOUTH), (EAST, GARDEN)), ((UPPER, NORTH), (MAIN, NORTH))):
        w = m.wall(a, b)
        w.box(w.length/2, z, w.length, .34, .5, WHITE, -.17)
        guard(m, a, b, z+.4)
    m.box(9, -15.9, z, 36, 3.7, .16, "8f8a7c", top=turf("77a349"), bottom=False)
    m.box(9, -11.5, z, 40, 1.1, .7, "a9a294", top=turf("56783a"), bottom=False)
    m.box(7, -18.9, z, 44, 1.3, .55, "a9a294", top=turf("8d9a55"), bottom=False)
    m.box(-21.6, 4, z, 1.6, 17, .6, "a9a294", top=turf("7b8f4b"), bottom=False)
    pergola(m, -18.6, 13.6, z, 4.6, 4.2)
    pergola(m, -18.4, -14.6, z, 5.4, 5.0)
    for i in range(9 if m.detail else 0):
        x = -10+i*4.7
        m.ellipsoid(x, -18.9, z+1.0, .95, .55, .7, "7d9150" if i % 2 else "c0a962", 6, 4)
    for i in range(5 if m.detail else 0):
        m.ellipsoid(-21.6, -2.5+i*3.3, z+1.0, .7, .9, .75, "6d8748", 6, 4)
    if m.detail:
        for i, x in enumerate((-4, 3, 10, 17, 24)):
            m.box(x, -15.6, z+.75, 2.6, .9, .12, "8d9092")
            m.box(x, -15.6, z+.16, 1.9, .3, .6, "8d9092", top=False, bottom=False)
            m.box(x+3, -15.2, z+.16, .8, .8, .8, ("b8452f", "3486a3")[i % 2], .3, bottom=False)
    for x in (-18, 0, 18):
        m.light(x, -15, z+1.4, 5, "ffc684", False)


def creek_terrace(m):
    z = CREEK
    m.cap([(BLOCK, NOTCH), (MAIN, NOTCH), (MAIN, NORTH), (BLOCK, NORTH)], z, "d6d2c8")
    for a, b in (((MAIN, NORTH), (BLOCK, NORTH)), ((BLOCK, NORTH), (BLOCK, NOTCH)),
                 ((BLOCK, NOTCH), (MAIN, NOTCH))):
        w = m.wall(a, b)
        w.box(w.length/2, z, w.length, .34, .5, WHITE, -.17)
        if m.detail:
            guard(m, a, b, z+.4)
    m.box(-25.4, 12, z, 2.2, 4.6, 1.2, "a5a9a6", bottom=False)
    m.box(-25.4, 3.5, z, 1.8, 5.4, .5, "a9a294", top=turf("7b8f4b"), bottom=False)


def build(m):
    street(m)
    ne, nw = (EAST, NORTH), (BLOCK, NORTH)
    # Third Street. One flush glass plane with subdued floor lines.
    garage_glass(m, ne, nw, BASE, OFFICE)
    creek = shell(m, (MAIN, NORTH), nw, OFFICE, CREEK, TEAL)
    offices(m, creek, OFFICE, 9, SPANDREL, .95)
    north = shell(m, ne, (MAIN, NORTH), OFFICE, TERRACE, TEAL)
    offices(m, north, OFFICE, 13, SPANDREL, .95)
    fins(m, m.wall(ne, nw), BASE, CREEK, FIN)
    fins(m, north, CREEK, TERRACE, FIN)
    # Nueces Street shares the same skin.
    se = (EAST, SOUTH)
    garage_glass(m, se, ne, BASE, OFFICE)
    east = shell(m, se, ne, OFFICE, TERRACE, TEAL)
    offices(m, east, OFFICE, 13, SPANDREL, 1.15)
    fins(m, east, BASE, TERRACE, FIN)
    # South side toward the hotel, pale bands and a plain parking screen.
    sw = (MAIN, SOUTH)
    garage_screen(m, sw, se, BASE, OFFICE)
    south = shell(m, sw, se, OFFICE, TERRACE, TEAL)
    offices(m, south, OFFICE, 13, WHITE, 1.4)
    # Creek front: projecting north block, set back south bay, flush upper tier.
    a, b = nw, (BLOCK, NOTCH)
    garage_screen(m, a, b, BASE, OFFICE+RISE)
    block = shell(m, a, b, OFFICE+RISE, CREEK, TEAL)
    offices(m, block, OFFICE+RISE, 8, WHITE, 1.4)
    fins(m, block, BASE, CREEK, DARK)
    a, b = (BLOCK, NOTCH), (MAIN, NOTCH)
    garage_screen(m, a, b, BASE, OFFICE+RISE)
    side = shell(m, a, b, OFFICE+RISE, CREEK, TEAL)
    offices(m, side, OFFICE+RISE, 8, WHITE, 1.4)
    a, b = (MAIN, NOTCH), sw
    garage_screen(m, a, b, BASE, OFFICE)
    bay = shell(m, a, b, OFFICE, CREEK, TEAL)
    offices(m, bay, OFFICE, 9, WHITE, 1.4)
    upper = shell(m, (MAIN, NORTH), sw, CREEK, TERRACE, TEAL)
    offices(m, upper, CREEK, 4, WHITE, 1.4)
    fins(m, upper, CREEK, TERRACE, DARK, 0, NORTH-NOTCH)
    for w, top in ((block, CREEK), (side, CREEK), (upper, TERRACE), (south, TERRACE)):
        w.panel(w.length/2, top-.75, w.length, .75, WHITE, .09)
    if m.detail:
        # Fine glazing joints where the facade has no blades.
        for w, z, top in ((bay, OFFICE, CREEK), (south, OFFICE, TERRACE)):
            n = round(w.length/1.55)
            for i in range(1, n):
                w.panel(w.length*i/n, z, .07, top-z, "8fa3a2", .12)
    for i in range(8):
        balcony(m, OFFICE+(i+.02)*RISE+.05)
    creek_terrace(m)
    garden(m)
    # Top tier, four office floors under a tall glass screen.
    ring = [(UPPER, GARDEN), (EAST, GARDEN), ne, (UPPER, NORTH)]
    crowns = []
    for a, b in zip(ring, ring[1:]+ring[:1]):
        w = shell(m, a, b, TERRACE, TERRACE+4*RISE, TEAL)
        shell(m, a, b, TERRACE+4*RISE, TOP, PANE)
        offices(m, w, TERRACE, 5, SPANDREL, .95)
        fins(m, w, TERRACE, TOP, FIN)
        crowns.append(w)
    crown(m)
    # Night lines on the northwest corner of each step and at the Nueces corner.
    led(m, block, OFFICE+RISE, CREEK, .1, 6.3)
    led(m, upper, CREEK, TERRACE, .1, 6.3)
    led(m, crowns[3], TERRACE, TOP, .1, 6.3)
    led(m, crowns[2], TERRACE-3*RISE, TOP, .6, 6.8)
    led(m, crowns[1], TERRACE-3*RISE, TOP, 3.0, 9.2)
