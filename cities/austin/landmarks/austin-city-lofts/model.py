"""Austin City Lofts · 800 West Fifth Street, Austin, Texas."""
from art import ashlar, glass, metal, rectangle, standing_seam, warm, water, window

PLACE = {'name': 'Austin City Lofts',
 'at': [-97.7513384, 30.2696994],
 'angle': -17.85,
 'group': 'building',
 'order': 98,
 'view': [-3, -8, 24, 18.55, 60, 3],
 'detail': 67,
 'replace': [[0, -2, 40, 24]],
 'anchor': [-2, -7, 58]}

STONE = ashlar("e6ca94")
COPPER = metal("7c5c50")
SEAM = "674b41"
CONCRETE = "cbc7bc"
SLAB = "dad6cb"
STEEL = metal("b4babb")
FRAME = "e2e3df"
RAIL = "a8adad"
PANE = glass("4e6b7d")
DEEP = glass("2c3c47")
SHADE = "4a4038"
LAMP = [warm("d9b27a"), window("a99a7c"), warm("e4c391")]

# Six single floors above the garage, then two tiers of double-height lofts.
FLOORS = [17.3, 20.8, 24.3, 27.8, 31.3, 34.8, 38.3, 45.0]
ROOF = 51.75
LEVELS = list(zip(FLOORS, FLOORS[1:]+[ROOF]))


def occupied(face, bay, floor):
    """The same scattered rooms are lit at both scales, about one in six."""
    n = (face*37+bay*bay*11+bay*29+floor*floor*7+floor*17+face*bay*5) % 23
    return LAMP[n % 3] if n in (2, 9, 14, 20) else None


def box(m, x0, x1, y0, y1, z, top, paint, cap="b9b8b2"):
    m.prism(rectangle((x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0), z, top, paint, cap)


def parapet(m, x0, x1, y0, y1, z, paint, h=.55, t=.35):
    if not m.detail:
        return
    for x, y, w, d in [((x0+x1)/2, y0+t/2, x1-x0, t), ((x0+x1)/2, y1-t/2, x1-x0, t),
                       (x0+t/2, (y0+y1)/2, t, y1-y0-2*t), (x1-t/2, (y0+y1)/2, t, y1-y0-2*t)]:
        m.box(x, y, z, w, d, h, paint, bottom=False)


def stack(m, w, s, width, levels, face, bay, *, cols=3, sill=.35, head=.4, out=.07):
    """One vertical bay of glazing. Dark panes merge when far away."""
    if not m.detail:
        z, top = levels[0][0]+sill, levels[-1][1]-head
        w.panel(s, z, width, top-z, PANE, out)
    for j, (z, top) in enumerate(levels):
        lit = occupied(face, bay, j)
        a, h = z+sill, top-z-sill-head
        part = width*.48
        if m.detail:
            w.panel(s, a, width, h, PANE if (bay+j) % 3 else DEEP, out)
        if lit:
            w.panel(s-width*.25+(j % 2)*width*.5, a+.12, part, min(h, 2.7)-.24, lit, out+.05)
        if m.detail:
            for k in range(1, cols):
                w.panel(s+width*(k/cols-.5), a, .1, h, FRAME, out+.09)
            for q in ([.36, .72] if h > 4 else [.7]):
                w.panel(s, a+h*q, width, .1, FRAME, out+.09)
        elif j:
            w.panel(s, z-head, width, sill+head, FRAME, out+.06)


def balcony(m, w, s, z, width, depth, *, out=0):
    """Thin cantilevered concrete slab with an open painted steel rail."""
    if not m.detail:
        w.box(s, z-.26, width, depth, .3, SLAB, out+depth/2)
        return
    w.box(s, z-.22, width, depth, .24, SLAB, out+depth/2)
    a, b = s-width/2+.08, s+width/2-.08
    edge = out+depth-.08
    for h in (.4, .72, 1.06):
        path = [w.pt(a, z+h, out), w.pt(a, z+h, edge), w.pt(b, z+h, edge), w.pt(b, z+h, out)]
        for p, q in zip(path, path[1:]):
            m.wire(p, q, .035 if h > 1 else .018, RAIL)
    for k in range(3):
        u = a+(b-a)*k/2
        m.wire(w.pt(u, z, edge), w.pt(u, z+1.06, edge), .03, RAIL)


def stone_front(m, w, bays, z0, *, face, shops=False, margin=.8):
    """Limestone screen: deep porches with rails over taller street openings."""
    step = (w.length-2*margin)/bays
    rows = [(z0, 3.65), (5.05, 2.65), (9.05, 2.65)]
    for i in range(bays):
        s = margin+step*(i+.5)
        for j, (z, h) in enumerate(rows):
            wide = step*(.68 if j == 0 else .56)
            lit = occupied(face, i, j)
            fill = lit if shops and j == 0 and lit else SHADE
            w.panel(s, z, wide, h, fill, .06)
            if not m.detail:
                continue
            w.panel(s-wide/2+.17, z, .34, h, "ab8d61", .09)
            w.panel(s, z+h-.2, wide, .2, "8d744f", .1)
            if j:
                w.panel(s, z-.2, wide+.3, .2, "e6d2a6", .1)
                for q in (.35, .68, 1.0):
                    w.panel(s, z+q, wide, .06, RAIL, .12)
    if m.detail:
        w.panel(w.length/2, 12.72, w.length, .3, "ead8b0", .1)


def copper_lines(m, w, z, top):
    if m.detail:
        n = round((top-z)/1.75)
        for i in range(1, n):
            w.panel(w.length/2, z+(top-z)*i/n, w.length, .05, SEAM, .025)


def west_block(m):
    """Copper bookend over the limestone porches, facing the creek."""
    box(m, -36.4, -20, -19.6, -7.5, -2, ROOF, COPPER)
    box(m, -30.2, -20, -7.5, -4.6, -2, ROOF, CONCRETE)
    parapet(m, -36.4, -20, -19.6, -7.5, ROOF, COPPER, .7)
    south = m.wall((-36.4, -19.6), (-20, -19.6))
    west = m.wall((-36.4, -7.5), (-36.4, -19.6))
    upper = [(13.6, 17.3)]+LEVELS
    copper_lines(m, south, 13, ROOF)
    copper_lines(m, west, 13, ROOF)
    stack(m, south, 4.9, 6.2, upper, 1, 0, cols=4)
    for z, _ in LEVELS:
        balcony(m, south, 4.9, z, 6.7, 2.15)
    # The small openings change from deep porches to square windows below.
    for j, (z, top) in enumerate(upper):
        for q, w, s in ((0, south, 13.7), (1, west, 1.5)):
            paint = occupied(2+q, 0, j) or (SHADE if j > 6 else DEEP)
            for k in range(2 if j > 6 else 1):
                w.panel(s, z+.75+k*3.35, 1.75, 1.75, paint if not k else SHADE, .07)
                if m.detail:
                    w.panel(s, z+.6+k*3.35, 1.9, .15, FRAME, .1)
    stack(m, west, 5.6, 2.35, upper, 4, 1, cols=2)
    stack(m, west, 8.95, 3.6, upper, 4, 2, cols=3)
    if m.detail:
        west.panel(7.0, 13.7, .4, 37.6, CONCRETE, .16)
    # Vertical glass slot between the copper and the plain concrete shaft.
    slot = m.wall((-30.2, -4.6), (-30.2, -7.5))
    stack(m, slot, 1.45, 2.2, [(1.2, 5.2), (5.2, 9.2), (9.2, 13.2)]+upper, 5, 0, cols=2)
    north = m.wall((-20, -4.6), (-30.2, -4.6))
    stack(m, north, 2.0, 2.6, LEVELS, 6, 0, cols=2)
    # Elevator and stair shaft, fair-face concrete.
    box(m, -32.4, -26, -4.6, 2.6, -2, 55, CONCRETE, "c4c3bd")
    if m.detail:
        for w in m.walls(rectangle(-29.2, -1, 6.4, 7.2)):
            for i in range(1, 8):
                w.panel(w.length/2, 6.7*i+1, w.length, .055, "aeaba2", .03)
    # Porches at the pool terrace.
    box(m, -42.6, -28.5, -21.1, -12.5, -2.2, 13.02, STONE, "d8cdb4")
    if m.detail:
        parapet(m, -42.6, -36.5, -21.1, -12.5, 13.02, "ead8b0", .28)
    for face, wall, n in [(7, ((-42.6, -21.1), (-28.5, -21.1)), 4),
                          (8, ((-42.6, -12.5), (-42.6, -21.1)), 2),
                          (9, ((-36.5, -12.5), (-42.6, -12.5)), 1)]:
        stone_front(m, m.wall(*wall), n, .3, face=face)


def centre(m):
    """Galvalume and glass between copper ends, with seven pairs of lofts."""
    x0, x1, y0, y1 = -20, 29, -17, 3.3
    box(m, x0, x1, y0, y1, -2, ROOF, STEEL, "aeb0ad")
    parapet(m, x0, x1, y0, y1, ROOF, SLAB, .35)
    # Stone street screen in front of the garage.
    box(m, -19.9, 28.4, -18.3, y0, -2, 13.02, STONE, "d8cdb4")
    street = m.wall((-19.9, -18.3), (28.4, -18.3))
    stone_front(m, street, 11, .35, face=10, shops=True)
    south = m.wall((x0, y0), (x1, y0))
    # Louvred garage level above the stone.
    south.panel(24.5, 13.3, 48.2, 3.55, metal("626a6c"), .06)
    if m.detail:
        for i in range(1, 7):
            south.panel(24.5, 13.3+i*.5, 48.2, .09, STEEL, .11)
    bay = 48.2/8
    for i in range(8):
        s = .4+bay*(i+.5)
        stack(m, south, s, bay*.72, LEVELS, 11, i, cols=3)
        for z in FLOORS[:6]:
            balcony(m, south, s, z, bay*.68, 1.75)
        if i:
            south.box(.4+bay*i, 17.3, .5, .3, ROOF-17.3, FRAME, .16)
    for z in FLOORS[6:]:
        south.box(24.5, z-.28, 48.6, 2.45, .32, SLAB, 1.225)
        if m.detail:
            for h in (.4, .72, 1.05):
                m.wire(south.pt(.3, z+h, 2.38), south.pt(48.7, z+h, 2.38), .03, RAIL)
            for i in range(9):
                south.box(.45+bay*i*.992, z, .16, 2.3, 2.2, FRAME, 1.2)
    # Garage and the lower north wing.
    box(m, x0+3.5, 28.9, y1, 10.2, -2, 16.4, CONCRETE, "bdbbb3")
    parapet(m, x0+3.5, 28.9, y1, 10.2, 16.4, SLAB, .8)
    back = m.wall((28.9, 10.2), (x0+3.5, 10.2))
    for z in (8.4, 11.2, 14.0):
        back.panel(back.length/2, z, back.length-1.4, 1.15, "555b5c", .06)
    if m.detail:
        for i in range(1, 9):
            back.panel(back.length*i/9, 8, .5, 7.8, CONCRETE, .11)
    north = m.wall((x1, y1), (x0, y1))
    for i in range(8):
        stack(m, north, .4+bay*(i+.5), bay*.42, LEVELS, 12, i, cols=2, sill=.8, head=.7)
        if m.detail:
            north.panel(.4+bay*i, 17.2, .5, ROOF-17.2, CONCRETE, .1)
    for z in FLOORS:
        north.panel(24.5, z-.2, 49, .4, CONCRETE, .19)
    # Paired projections recorded over the garage terrace, up to level ten.
    for x, width in ((-12, 6), (4.5, 9), (21.5, 10.5)):
        for z in FLOORS[1:6]:
            balcony(m, north, x1-x, z, width, 2.3)


def east_block(m):
    """The second copper bookend reaches back along West Avenue."""
    x0, x1, y0, y1 = 29, 36.6, -15.6, 10.4
    box(m, x0, x1, y0, y1, -2, ROOF, COPPER)
    parapet(m, x0, x1, y0, y1, ROOF, COPPER, .8)
    east = m.wall((x1, y0), (x1, y1))
    south = m.wall((x0, y0), (x1, y0))
    north = m.wall((x1, y1), (x0, y1))
    for w in (east, south, north):
        copper_lines(m, w, 5, ROOF)
    upper = [(5.0, 9.0), (9.0, 13.2), (13.2, 17.3)]+LEVELS
    stack(m, south, 3.8, 5.3, upper, 13, 0, cols=3)
    for z, _ in upper[1:]:
        balcony(m, south, 3.6, z, 5.2, 1.7)
    for i, (s, width, cols) in enumerate([(3.9, 4.6, 3), (10.1, 2.1, 2), (17.2, 5.0, 3), (23.2, 1.8, 1)]):
        stack(m, east, s, width, upper, 14, i, cols=cols)
    for z, _ in upper[1:]:
        balcony(m, east, 17.25, z, 6.3, 2.4)
    stack(m, north, 3.8, 2.6, upper, 15, 0, cols=2)
    east.panel(east.length/2, .3, east.length-1.4, 3.6, SHADE, .06)
    east.panel(7, .55, 3.6, 2.7, LAMP[0], .11)
    if m.detail:
        for i in range(8):
            east.box(.7+i*(east.length-1.4)/7, -1, .55, .3, 5.3, CONCRETE, .12)


def creek_wing(m):
    """Low corrugated metal range of garden units, with creek balconies."""
    skin = standing_seam("aab3b7")
    box(m, -29.2, -16.5, 2.6, 18.6, -2, 16.9, skin, "c5c8c7")
    parapet(m, -29.2, -16.5, 2.6, 18.6, 16.9, STEEL, .45)
    rows = [(1.2, 5.1), (5.1, 9.0), (9.0, 12.9), (12.9, 16.7)]
    west = m.wall((-29.2, 18.6), (-29.2, 2.6))
    north = m.wall((-16.5, 18.6), (-29.2, 18.6))
    stack(m, west, 3.1, 4.6, rows, 16, 0, cols=3)
    stack(m, west, 8.8, 2.4, rows, 16, 1, cols=2, sill=.9, head=.8)
    stack(m, west, 12.9, 2.4, rows, 16, 2, cols=2, sill=.9, head=.8)
    stack(m, north, 9.4, 4.2, rows, 17, 0, cols=3)
    stack(m, north, 3.4, 2.4, rows, 17, 1, cols=2, sill=.9, head=.8)
    for z, _ in rows:
        balcony(m, west, 3.1, z, 5.2, 1.7)


def rooftop(m):
    # The elevator penthouse and screened plant are the highest measured roofs.
    box(m, -29.8, -23.3, -9.7, -4.6, ROOF, 54.85, CONCRETE, "c9c9c4")
    box(m, -21.9, -10, -13.4, -3.9, ROOF, 54.95, metal("b7bbb9"), "cacbc7")
    box(m, -9, -6.2, -11.6, -5.7, ROOF, 56.7, metal("8c9595"), "656e70")
    box(m, -.6, 3.8, -4, -1.6, ROOF, 55.3, STEEL, "c5c7c3")
    if not m.detail:
        return
    parapet(m, -21.9, -10, -13.4, -3.9, 54.95, SLAB, .25)
    for y in (-10, -7.2):
        m.column(-7.6, y, 56.7, 1.05, .6, "59656a", 12)
    # Regular rows of residential condensers beside the central duct.
    m.box(16, -5.1, ROOF, 26, .7, .75, "9ea5a4", bottom=False)
    for i in range(9):
        for y in (-7.7, -2.6):
            if (i*3+(y > -5)) % 7 != 4:
                m.box(4.9+i*2.55, y, ROOF, 1.05, 1.05, .95, "8f9898", top="626c6e", bottom=False)


def neighbours(m):
    """Low shops joined to the tower in the municipal outline."""
    box(m, -3.5, 28.3, 10.2, 12, -1.5, 4.6, "a9a294", "aaa79f")
    box(m, 3.7, 28.3, 12, 24, -1.5, 4.9, "b9ae9d", "aeaca5")
    box(m, -3.5, 3.7, 12, 24, -1.5, 6.8, "b8bbb7", "d9dcda")
    # A shallow gable covers the western shed.
    for a, b, tint in ((-3.65, .1, "b6bcbd"), (3.85, .1, "e0e3e0")):
        ring = [(a, 11.9, 6.82), (b, 11.9, 7.4), (b, 24.1, 7.4), (a, 24.1, 6.82)]
        m.quad(*(ring if a > b else ring[::-1]), standing_seam(tint))
    for y, flip in ((11.9, 0), (24.1, 1)):
        tri = [(-3.65, y, 6.8), (3.85, y, 6.8), (.1, y, 7.4)]
        m.tri(*(tri[::-1] if flip else tri), "b8bbb7")
    box(m, 28.9, 36, 10.4, 12.9, -1.5, 4.15, "9b5f49", "a56b53")
    if m.detail:
        w = m.wall((28.3, 24), (3.7, 24))
        for i in range(6):
            w.panel(2.05+4.1*i, .6, 2.6, 2.5, DEEP, .06)


def entry(m):
    """Steel canopy at the gap between the porches and the retail screen."""
    w = m.wall((-28.5, -19.6), (-19.9, -19.6))
    w.panel(4.3, .3, 5.6, 3.4, LAMP[0], .08)
    w.box(4.3, 4.1, 6.4, 3.4, .35, "b9bab4", 1.7)
    if m.detail:
        for s in (2.4, 6.2):
            w.panel(s, .3, .14, 3.4, FRAME, .14)
        m.light(*w.xy(4.3, 1.8), 3.8, 5, "ffc27c")
        for x in (-14, -5, 4, 13, 22):
            m.light(x, -19.1, 3.6, 3.2, "ffc27c")


def garden_pool(m):
    """Surveyed pool outline beside the creek, inside a narrow stone coping."""
    coping = [(-50.5, -24.85), (-44.9, -24.85), (-44.9, -10.9), (-48.0, -10.9),
              (-48.0, -12.2), (-50.5, -12.2)]
    pool = [(-50.1, -24.45), (-45.3, -24.45), (-45.3, -11.3), (-47.6, -11.3),
            (-47.6, -12.6), (-50.1, -12.6)]
    m.prism(coping, -2, -.72, "ddd2b9", "e2d8c1")
    m.prism(pool, -.8, -.64, "4b9fb0", water("4fb4c6"))
    m.light(-47.7, -18, -.2, 6, "67d9ea")


def build(m):
    west_block(m)
    centre(m)
    east_block(m)
    creek_wing(m)
    rooftop(m)
    neighbours(m)
    entry(m)
    garden_pool(m)
