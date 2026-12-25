"""Gables Republic Square and Hotel ZaZa · Austin, Texas."""
from math import cos, sin, tau
from art import brick, glass, lit_stone, metal, pavers, rectangle, turf, water, window

PLACE = {'name': 'Gables Republic Square and Hotel ZaZa',
 'at': [-97.7463424, 30.2672954],
 'angle': -17.9,
 'group': 'building',
 'view': [-4, 0, 41, 17.95, 56, 126],
 'detail': 67,
 'replace': [[0, 0, 6, 6]],
 'anchor': [2, -2, 95]}

BRICK = brick("a97a62")
STONE = lit_stone("dfcdb1")
SLAB = "cbb99d"
IRON = metal("34373b")
ROOF = "dedcd4"
PANE = glass("35536a")
GREY = glass("59636a")
LIT = window("82705a")

DECK = 24.0        # seventh floor pool terrace
BELT = 30.2        # taller seventh floor below the tower
TERRACE = 78.4     # residents' pool terrace
MAIN = 85.3        # main roof
TOP = 91.2         # highest rooftop enclosure
GRADE = 2.7        # street above the map origin, which falls in an old construction pit
STEP = (TERRACE-DECK)/16


def occupied(face, floor, bay, share=17):
    """The same rooms glow at both scales."""
    return (face*37+floor*53+bay*29+floor*bay*17+(floor*floor+bay*7) % 11*13) % 100 < share


def pane(m, w, s, z, wide, high, on, dark=PANE, out=.07, cross=1):
    w.panel(s, z, wide, high, LIT if on else dark, out)
    if m.detail:
        w.panel(s, z-.2, wide+.3, .2, STONE, out+.03)
        for i in range(cross):
            w.panel(s+wide*((i+1)/(cross+1)-.5), z, .1, high, IRON, out+.05)


def cornice(m, w, z, size, a=0, b=None):
    """Stone band with a deeper cap. It stays in the overview."""
    b = w.length if b is None else b
    if not m.detail:
        w.box((a+b)/2, z-size, b-a+size, size*.8, size, STONE, size*.36)
        return
    w.box((a+b)/2, z-size, b-a+size*.6, size*.6, size*.62, STONE, size*.3)
    w.box((a+b)/2, z-size*.38, b-a+size, size, size*.38, STONE, size*.45)


def pilaster(m, w, s, z, top, wide=1.15):
    if not m.detail:
        w.panel(s, z, wide, top-z, BRICK, .45)
        return
    w.box(s, z, wide, .5, top-z, BRICK, .2)
    w.box(s, top-1.5, wide+.35, .72, .5, STONE, .25)
    w.panel(s, top-5.2, .42, 3.1, STONE, .5)


def balcony(m, w, s, z, wide, deep, curve=False):
    if not m.detail:
        w.panel(s, z-.12, wide, .45, SLAB, deep)
        m.quad(w.pt(s-wide/2, z+.33, deep), w.pt(s+wide/2, z+.33, deep),
               w.pt(s+wide/2, z+.33, 0), w.pt(s-wide/2, z+.33, 0), SLAB)
        return
    if curve:
        n = 4
        path = [(s+wide*(i/n-.5), deep*(.74+.42*(1-(2*i/n-1)**2))) for i in range(n+1)]
    else:
        path = [(s-wide/2, deep), (s+wide/2, deep)]
    ring = [w.xy(s-wide/2, 0)] + [w.xy(u, d) for u, d in path] + [w.xy(s+wide/2, 0)]
    m.prism(ring, z-.12, z+.22, SLAB, bottom=True)
    for (u, d), (v, e) in zip(path, path[1:]):
        m.beam(w.pt(u, z+1.24, d-.06), w.pt(v, z+1.24, e-.06), .05, IRON, 3)
        k = max(1, round((v-u)/.95))
        for i in range(k+1):
            t = i/k
            w.panel(u+(v-u)*t, z+.22, .06, 1.02, IRON, d+(e-d)*t-.05)


def railing(m, path, z, loop=False):
    if not m.detail:
        return
    m.rail([(*p, z+1.05) for p in path], .05, IRON, 3, loop)
    for a, b in zip(path, path[1:]+(path[:1] if loop else [])):
        w = m.wall(a, b)
        n = max(1, round(w.length/1.9))
        for i in range(n+1):
            w.panel(w.length*i/n, z, .07, 1.05, IRON, 0)


def parapet(m, ring, z, high, paint=BRICK, thick=.38):
    """Upstand with an inner face, so the roof reads as recessed."""
    m.sides(ring, z, ring, z+high, paint)
    for w in m.walls(ring):
        m.quad(w.pt(0, z+high, 0), w.pt(w.length, z+high, 0),
               w.pt(w.length, z+high, -thick), w.pt(0, z+high, -thick), STONE)
        m.quad(w.pt(w.length, z, -thick), w.pt(0, z, -thick),
               w.pt(0, z+high, -thick), w.pt(w.length, z+high, -thick), STONE)


def podium(m):
    ring = [(-41.9, -19.3), (42.4, -19.3), (42.4, 19.15), (-44.7, 19.15), (-44.7, 13.4), (-41.9, 13.4)]
    m.prism(ring, -3, 6.7, STONE, cap=False)
    m.prism(ring, 6.7, DECK, BRICK, cap=pavers("c9b393"))
    south, east, north, _, _, west = m.walls(ring)
    for w in (south, east, north, west):
        cornice(m, w, 7.6, .95)
        cornice(m, w, DECK+.35, 1.25)
    # Fourth Street: stone shopfronts below two tall rows of screened garage openings.
    stops = [0, 12.2, 24.4, 33.2, 47.4, 61.4, 75.6, 84.3]
    for i, s in enumerate(stops):
        at = min(max(s, .65), south.length-.65)
        if i < len(stops)-1:
            pilaster(m, south, at, 7.6, DECK-.7)
            south.box(at, -3, 1.45, .62, 9.6, STONE, .25)
    for j, (a, b) in enumerate(zip(stops, stops[1:])):
        if j == 6:
            continue
        mid = (a+b)/2
        wide = b-a-2.3
        if j != 4:
            south.panel(mid, .35, wide, 4.7, GREY if j % 2 else LIT, .1)
            if m.detail:
                for k in range(1, 5):
                    south.panel(mid+wide*(k/5-.5), .35, .12, 4.7, IRON, .16)
                south.panel(mid, 3.6, wide, .14, IRON, .17)
        if j == 2:
            south.box(mid, 8.9, 3.6, .3, 12.4, STONE, .12)
            south.box(mid, 11, 1.15, 1.3, 7.5, IRON, .85)      # blank blade sign
            south.panel(mid, 11.4, .8, 6.7, window("d8c39c"), 1.52)
            continue
        for row in range(2):
            z = 8.9+row*7
            for k in range(2):
                pane(m, south, mid+(k-.5)*(wide/2+.25), z, wide/2-.45, 5.1,
                     occupied(1, row, j*2+k, 20), GREY, cross=2)
            if m.detail:
                south.panel(mid, z+2.5, wide-.2, .12, IRON, .15)
    # Lavaca Street with its open corner lobby and a slim central balcony stack.
    for s in (.65, 11.6, 17.2, 23.6, 37.8):
        pilaster(m, east, s, 7.6, DECK-.7)
        east.box(s, -3, 1.45, .62, 9.6, STONE, .25)
    for mid, wide in ((6.1, 8.6), (14.4, 3.7), (20.4, 4.5), (30.7, 11.9)):
        east.panel(mid, .3, wide, 4.8, LIT if mid < 8 or mid == 20.4 else GREY, .1)
        for row in range(2):
            if mid == 14.4:
                continue
            n = 1 if wide < 5 else 2
            for k in range(n):
                pane(m, east, mid+(k-(n-1)/2)*(wide/n), 8.9+row*7, min(3.1, wide/n-1), 5.1,
                     occupied(2, row, k+int(mid), 20), GREY)
    for row in range(4):
        z = 8.6+row*3.65
        pane(m, east, 14.4, z+.2, 2.2, 2.4, row == 2)
        balcony(m, east, 14.4, z, 3.6, 1.1)
        pane(m, south, 80.1, z+.2, 3.9, 2.5, row in (1, 3))
        balcony(m, south, 80.1, z, 5, 1.1)
    south.panel(80.1, .3, 5.6, 5.2, LIT, .1)
    # Republic Square entrance. The central grille is a plain abstract grid.
    for s in (.65, 11.2, 21.4, west.length-.65):
        pilaster(m, west, s, 7.6, DECK-.7, 1.35)
        west.box(s, -3, 1.6, .62, 9.6, STONE, .25)
    for g, mid in enumerate((6, 27)):
        west.panel(mid, .3, 8.2, 4.7, LIT if g else GREY, .1)
        for row in range(2):
            for k in range(2):
                pane(m, west, mid+(k-.5)*4.7, 8.9+row*7, 3.8, 5.1, occupied(3, row, k+g*2, 20), GREY, cross=2)
                if m.detail:
                    west.panel(mid+(k-.5)*4.7, 11.4+row*7, 3.8, .12, IRON, .15)
    west.box(16.3, 8.6, 5.4, .3, 13.2, STONE, .12)
    west.panel(16.3, 9.2, 4.2, 12, glass("4b5052"), .3)
    for i in range(3 if not m.detail else 6):
        n = 3 if not m.detail else 6
        west.panel(16.3+4*((i+.5)/n-.5), 9.3, .2, 11.8, "e3d7bd", .34)
    if m.detail:
        for i in range(15):
            west.panel(16.3, 9.6+i*.8, 4.1, .16, "e3d7bd", .37)
    # The alley side is plain, with garage openings facing the Plaza Lofts.
    for row in range(3):
        for k in range(9):
            north.panel(6+k*9.2, 8.8+row*4.8, 5.4, 2.3, glass("4a5358"), .06)
    # Flat awnings at the restaurant and the two entries, without lettering.
    for w, s, wide in ((south, 54.4, 11), (south, 18.3, 10), (west, 27, 9.4)):
        w.box(s, 4.7, wide, 2.2, .3, IRON, 1.1)
        if m.detail:
            for k in range(round(wide)):
                if k % 2:
                    w.panel(s-wide/2+k+.5, 4.62, .5, .5, "ded8c8", 2.24)
            for k in range(3):
                x, y = w.xy(s+wide*(k-1)/3, 1.3)
                m.light(x, y, 4.3, 4.5, "ffbd76", True)
    for s in (12, 20.5):      # plain poles stand for the pair of entry flags
        x, y = east.xy(s, .4)
        u, v = east.xy(s, 3)
        m.beam((x, y, 12), (u, v, 14.4), .07, SLAB, 4)
        east.panel(s, 11.9, .12, 2.2, "a9443f" if s < 15 else "3f587f", 2.9)
        m.quad((u, v, 14.2), (x, y, 11.8), (x, y, 10.4), (u, v, 12.4), "a9443f" if s < 15 else "3f587f")
        m.quad((u, v, 12.4), (x, y, 10.4), (x, y, 11.8), (u, v, 14.2), "a9443f" if s < 15 else "3f587f")


def pool_deck(m):
    z = DECK
    m.box(-34, .8, z, 8.2, 18.8, .28, "e9dfca", bottom=False)
    m.box(-34, .8, z+.28, 7, 17.6, .1, water("4b9fc0"), bottom=False)
    m.light(-34, .8, z+1.2, 9, "67cfe9")
    # Striped hipped shades sit at both street corners.
    for x, y, w, d in ((-35.4, 14.8, 13.8, 7.4), (-32.6, -14.9, 17.2, 7)):
        eave, ridge = z+3, z+4.7
        a = rectangle(x, y, w, d)
        r = w/2-d*.42
        A, B = (x-r, y, ridge), (x+r, y, ridge)
        p = [(*q, eave) for q in a]
        dark, pale = metal("4b4e52"), "cfcbc0"
        m.quad(p[0], p[1], B, A, dark)
        m.quad(p[2], p[3], A, B, dark)
        m.tri(p[1], p[2], B, dark)
        m.tri(p[3], p[0], A, dark)
        m.sides(a, eave-.42, a, eave, dark)
        m.cap(a[::-1], eave-.42, "6d6358")
        for u, v in a:
            m.box(u+(.35 if u < x else -.35), v+(.35 if v < y else -.35), z, .25, .25, 2.7, IRON)
        if m.detail:
            n = round(w)
            for w0 in m.walls(a):
                for i in range(round(w0.length/1.1)):
                    w0.panel(.4+i*1.1, eave-.4, .5, .38, pale, .03)
            for i in range(1, n):
                u = x-w/2+i*w/n
                t = min(1, (w/2-abs(u-x))/(d*.42))
                for side in (-1, 1):
                    m.beam((u, y+side*d/2, eave+.03), (u, y+side*d/2*(1-t), eave+.03+1.7*t), .09, pale, 3)
        m.light(x, y, z+2.2, 6, "ffc587", m.detail)
    railing(m, [(-24.5, -19), (-41.6, -19), (-41.6, 13.6), (-44.4, 13.6), (-44.4, 18.9), (-24.5, 18.9)], z+.35)
    if m.detail:
        for k in range(8):
            m.box(-28.4, -7.4+k*2.2, z, 2, .75, .42, "d7a88f")
        for y in (-10, 10):
            m.box(-40.4, y, z, 1.3, 4, .7, "a47c62", top=turf("6e8f51"), bottom=False)
            m.tree(-40.4, y, z+.6, 2.7, "oak")


def stack(m, w, face, z, floors, spans, edge):
    """Brick piers framing continuous balcony slabs and paired doors."""
    for s in edge:
        w.box(s, z, 1.05, 1.5, floors*STEP, BRICK, .7)
    for j in range(floors):
        for i, (a, b, doors, curve) in enumerate(spans):
            base = z+j*STEP
            for k in range(doors):
                s = a+(b-a)*(k+.5)/doors
                pane(m, w, s, base+.3, min(2.15, (b-a)/doors*.62), 2.3, occupied(face, j, i*3+k))
            if j:
                balcony(m, w, (a+b)/2, base, b-a, 1.45, curve)


def tower(m):
    # The light court opens north between a slender west wing and a broad east wing.
    ring = [(-24, -17), (14, -17), (14, -18.5), (41.3, -18.5), (41.3, 16.4), (38.6, 18.3),
            (15.4, 18.3), (15.4, 2.6), (-5.2, 2.6), (-5.2, 16.6), (-24, 16.6)]
    base = [(-24, -19.15), (42.25, -19.15), (42.25, 19), (15.4, 19), (15.4, 2.6),
            (-5.2, 2.6), (-5.2, 19), (-24, 19)]
    m.prism(base, DECK, BELT, BRICK, cap=STONE)
    bw = m.walls(base)
    for i in (0, 1, 2, 6):
        cornice(m, bw[i], BELT+.3, 1.2)
    for k, s in enumerate((3.4, 9.2, 21.2, 26.4, 35, 40.5, 49.6, 55.4, 62.6)):
        pane(m, bw[0], s, 25.4, 4.2 if k > 2 else 3.3, 3.2, occupied(7, 1, k, 34), cross=2)
    for s in (.7, 15.2, 30.7, 45.2, 59.2, 65.5):
        pilaster(m, bw[0], s, DECK+.4, BELT-.8)
    # Oval opening above the blade sign.
    if m.detail:
        for r, paint, out in ((1.45, STONE, .1), (1, PANE, .15)):
            for i in range(12):
                a, b = tau*i/12, tau*(i+1)/12
                c = bw[0].pt(12.2, 27, out)
                m.tri(c, bw[0].pt(12.2+r*.72*cos(a), 27+r*sin(a), out),
                      bw[0].pt(12.2+r*.72*cos(b), 27+r*sin(b), out), paint)
    # Loggia above Lavaca Street.
    bw[1].panel(19, 24.8, 25, 4.3, "6e4537", .08)
    for k in range(5):
        pane(m, bw[1], 8.8+k*5.1, 25, 2.2, 3, k in (1, 4), out=.13)
        if k < 4:
            x, y = bw[1].xy(11.35+k*5.1, .5)
            m.column(x, y, DECK+.35, .4, 5, STONE, 8)
    m.light(43.4, 0, 27, 9, "ffb765")
    if m.detail:
        x = 42.8
        railing(m, [(x, -13), (x, 13)], DECK+.4)

    m.prism(ring, BELT-.3, TERRACE, BRICK, cap=pavers("ddd6c8"))
    w = m.walls(ring)
    lift, floors = DECK+2*STEP, 14
    # West: a broad centre bay, two curved bays, and wide outer bays.
    west = w[10]
    spans = [(1.3, 9.2, 2, False), (10.4, 13.6, 1, True), (14.7, 22.3, 2, False),
             (23.4, 26.4, 1, True), (27.6, west.length-1.3, 2, False)]
    edge = (.55, 9.8, 14.15, 22.85, 27, west.length-.55)
    # The tower lands on the terrace here, so this elevation covers all sixteen floors.
    stack(m, west, 11, DECK, 16, spans, edge)
    for a, b in ((0, 9.9), (27, west.length)):
        cornice(m, west, TERRACE+.6, 1.3, a, b)
    cornice(m, west, DECK+5*STEP+.35, .7)
    for s in (14.15, 22.85):
        west.box(s, TERRACE-.2, 1.1, 1.5, 2.2, BRICK, .7)
    # Lavaca Street repeats the balcony pattern between brick corners.
    east = w[3]
    n = east.length
    stack(m, east, 12, lift, floors, [(6.6, 13.8, 2, False), (14.9, 20, 1, True), (21.1, 28.3, 2, False)],
          (6.05, 14.35, 20.55, 28.85))
    for j in range(floors):
        z = lift+j*STEP
        for k, s in enumerate((3.2, n-3.2)):
            pane(m, east, s, z+.7, 1.7, 2, occupied(12, j, 9+k))
        # Fourth Street alternates hotel windows with two recessed balcony stacks.
        for i, face in ((0, w[0]), (2, w[2])):
            slots = ((2.4, 5.7, 9, 18.5, 22, 25.5, 29, 35.2) if i == 0 else (2, 5.5, 9, 18, 21.5, 25))
            for k, s in enumerate(slots):
                pane(m, face, s, z+.7, 1.55, 2, occupied(13+i, j, k))
            s = 13.7 if i == 0 else 13.5
            pane(m, face, s, z+.3, 3.2, 2.35, occupied(13+i, j, 11), cross=2)
            balcony(m, face, s, z, 4.8, 1.45)
        # Alley and court elevations.
        for i, count in ((5, 6), (6, 4), (7, 5), (8, 4), (9, 5)):
            face = w[i]
            for k in range(count):
                on = occupied(17+i, j, k)
                if on or m.detail or i in (5, 9):
                    pane(m, face, face.length*(k+.5)/count, z+.7, 1.55, 2, on)
    for i in (0, 2, 3, 5):
        cornice(m, w[i], DECK+5*STEP+.35, .7)
        cornice(m, w[i], TERRACE+.3, .9)
    return ring


def crown(m):
    # The resident pool faces the park, below the two-storey top block.
    z = TERRACE
    lip = [(-12.5, 16.6), (-24, 16.6), (-24, -17), (-12.5, -17)]
    for a, b in zip(lip, lip[1:]):
        w = m.wall(a, b)
        w.box(w.length/2, z, w.length, .4, .6, STONE, -.2)
    railing(m, [(x+(.3 if x < -20 else 0), y*.985) for x, y in lip], z+.6)
    m.box(-16.8, -.8, z, 4.2, 13.2, .3, "eae3d5", bottom=False)
    m.box(-16.8, -.8, z+.3, 3.4, 12.4, .1, water("55b3cd"), bottom=False)
    m.box(-16.8, 8.9, z, 4.2, 3.2, .4, "eae3d5", top=water("66c0d1"), bottom=False)
    m.light(-16.8, -.8, z+1.2, 7, "67cfe9")
    for x, y, a, b in ((-23, 13, 1.1, 5), (-23, -13, 1.1, 5), (-16.5, 15.6, 6, 1.1), (-17, -16, 6, 1.1)):
        m.box(x, y, z, a, b, .8, "b9ac98", top=turf("708f54"), bottom=False)
    # The tilted open lattice rises toward Republic Square.
    lo, hi = z+3.4, z+6.4
    x0, x1, y0, y1 = -25.4, -18.9, -6.6, 6.2
    for y in (y0, -2.4, 1.9, y1):
        m.beam((x0, y, hi), (x1, y, lo), .19, IRON, 4)
    n = 13 if m.detail else 7
    for i in range(n):
        t = i/(n-1)
        m.beam((x0+(x1-x0)*t, y0, hi+(lo-hi)*t), (x0+(x1-x0)*t, y1, hi+(lo-hi)*t), .13 if m.detail else .19, IRON, 4)
    for y in (-4.4, 4):
        m.beam((-23.2, y, z), (-23.2, y, hi-1), .16, IRON, 4)
        m.beam((-19.6, y, z), (-19.6, y, lo+.3), .16, IRON, 4)

    top = [(-12.5, -17), (14, -17), (14, -18.5), (41.3, -18.5), (41.3, 16.4), (38.6, 18.3),
           (15.4, 18.3), (15.4, 2.6), (-5.2, 2.6), (-5.2, 13), (-12.5, 13)]
    m.prism(top, z, MAIN, BRICK, cap=ROOF)
    parapet(m, top, MAIN, .85)
    ws = m.walls(top)
    for i in (0, 2, 3, 5, 10):
        cornice(m, ws[i], MAIN+.85, 1.2)
    for j in range(2):
        q = z+.5+j*3.45
        for i, count in ((0, 6), (2, 6), (3, 7), (5, 5), (6, 4), (7, 5), (10, 6)):
            for k in range(count):
                pane(m, ws[i], ws[i].length*(k+.5)/count, q, 1.9, 2.25, occupied(31+i, j, k))
    # Stair, lift and plant enclosures, tallest over the east lift core.
    white = "e6e3da"
    for x, y, a, b, h in ((32, -6.4, 9.6, 18.5, 3.9), (25.6, 12.6, 7.4, 5.8, TOP-MAIN),
                          (-4.6, -4, 8.2, 3.7, 3), (22.7, -4.2, 4.4, 7, 2.4), (7.4, -9.6, 1.8, 4, 2.2)):
        m.box(x, y, MAIN, a, b, h, white, top="f0eee7", bottom=False)
        if m.detail:
            m.edge(rectangle(x, y, a, b), MAIN+h, .12, "c5c3bb", 4)
    # Condensers stand in short rows, with fewer merged rows in the overview.
    rows = ((-10.6, 6.6, 9), (-7.5, 6.6, 9), (-10.6, -10.2, 9), (-7.2, -11, 7), (-1.2, -11, 7),
            (2.2, -10.6, 8), (4.8, -3.4, 7), (10, -4, 7), (10.6, -11, 8), (18, 7.8, 9),
            (21, 2.6, 5), (18, -12.2, 7), (21.5, -13, 6), (25, -13, 6), (33.5, 11, 6), (36.6, 11, 6))
    for x, y, length in rows:
        if m.detail:
            for i in range(round(length/1.45)):
                v = y-length/2+.7+i*1.45
                m.box(x, v, MAIN+.18, .92, .92, 1.05, metal("71777b"), top="42484c", bottom=False)
            m.box(x-.75, y, MAIN, .18, length, .16, "b3b0a8", bottom=False)
        else:
            m.box(x, y, MAIN, .92, length, 1.2, metal("767c80"), top="555b5f", bottom=False)
    if m.detail:
        for i in range(4):
            m.column(22.7, -6.6+i*1.6, MAIN+2.4, .58, .2, "4b5257", 10)


def build(m):
    podium(m)
    pool_deck(m)
    tower(m)
    crown(m)
    # Warm facade washes seen at the brick piers after dusk.
    for x, y in ((-43, -13), (-43, 0), (-43, 11), (-30, -20.4), (-8, -20.4), (6, -20.4), (20, -20.4), (43.5, -12), (43.5, 12)):
        m.light(x, y, 9.5, 5.5, "ffb765")
    m.faces = [tuple((x, y, z+GRADE) for x, y, z in face[:3])+face[3:] for face in m.faces]
    m.lights = [(x, y, z+GRADE, *rest) for x, y, z, *rest in m.lights]
    m.trees = [(x, y, z+GRADE, *rest) for x, y, z, *rest in m.trees]
