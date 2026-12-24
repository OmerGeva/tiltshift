"""Texas Hillel · Topfer Center for Jewish Life, San Antonio and West 21st, Austin."""
from art import ashlar, brick, glass, metal, pavers, warm

PLACE = {'name': 'Texas Hillel',
 'at': [-97.7427421, 30.2842119],
 'angle': -4.8,
 'group': 'building',
 'view': [-1.5, -6, 3.4, 19.62, 55, 31],
 'detail': 60,
 'replace': [[0, 0, 2, 2]],
 'clear': [[-6.2, -4.7, 18.2, 48.6], [11.2, 8.8, 18.4, 21], [11, -13.8, 16.4, 24.4]],
 'anchor': [-6, -4, 11.4]}

# The municipal outline in axes parallel to San Antonio Street. The roof is
# one plane that falls gently from the street toward the alley.
W, E, S, N = -14.64, 2.19, -25.54, 19.07
COURT = (-9.62, 10.08)      # the open corner behind the brick street wall
WING = (20.1, -1.23)        # east and south faces of the low hall
FRONT = -28.7               # the screen flies past the south wall
LOW, HIGH = 4.15, 8.2       # timber screen, from survey returns

BRICK = brick("9c5142")
STEEL = metal("3f4347")
STUCCO = "dcd6c8"
STONE = ashlar("ddd0b0")
CONCRETE = "b3aea3"
MEMBRANE = "cfd1cc"
DARK = glass("34454d")
LIT = [warm("8a6a45"), warm("7c654a")]
IPE = ["a56f47", "93603d", "b57e54", "86573a"]


def fall(x):
    return 9.24-.018*(x-W)


def roof_plate(m, x0, x1, y0, y1, faces):
    """A thin tilted slab. Only its free edges carry a dark fascia."""
    a, b = fall(x0), fall(x1)
    m.quad((x0, y0, a), (x1, y0, b), (x1, y1, b), (x0, y1, a), MEMBRANE)
    m.quad((x0, y1, a-.32), (x1, y1, b-.32), (x1, y0, b-.32), (x0, y0, a-.32), STUCCO)
    ring = [(x0, y0, a), (x1, y0, b), (x1, y1, b), (x0, y1, a)]
    for i in faces:
        (p, q, r), (u, v, w) = ring[i], ring[(i+1) % 4]
        m.quad((p, q, r-.32), (u, v, w-.32), (u, v, w), (p, q, r), STEEL)


def screen(m, a, b, seed):
    """Staggered ipe battens on slender steel posts. The distant version keeps
    the same outline and roughly the same coverage in fewer, wider courses."""
    w = m.wall(a, b)
    rows = 17 if m.detail else 6
    pitch = (HIGH-LOW)/rows
    for i in range(rows):
        k = (i*7+seed*5) % 11
        h = pitch*(.36+.022*k) if m.detail else pitch*.5
        z = LOW+i*pitch+(pitch-h)*.5
        if not m.detail:
            w.box(w.length/2, z, w.length, .1, h, IPE[i % 4])
            continue
        s, j = 0, 0
        while s < w.length-.01:
            run = min(w.length-s, 4.8+((i*5+j*3+seed) % 6)*1.05)
            if w.length-s-run < 1.5:
                run = w.length-s
            w.box(s+run/2, z, run-.03, .075, h, IPE[(i*3+j*5+seed) % 4],
                  .05*((i+j) % 2))
            s, j = s+run, j+1
    n = max(2, round(w.length/(2.45 if m.detail else 4.9)))
    for i in range(n+1):
        w.box(min(max(.07, w.length*i/n), w.length-.07), LOW-.1, .1, .12, HIGH-LOW+.05, STEEL, -.13)
    w.box(w.length/2, LOW-.12, w.length, .16, .12, STEEL, -.13)


def glazing(m, a, b, z, top, bays, levels, lamps, out=.05):
    """Dark panes with a fixed set of occupied bays shared by both meshes."""
    w = m.wall(a, b)
    step = w.length/bays
    w.panel(w.length/2, z, w.length, top-z, DARK, out)
    rise = (top-z)/levels
    for k, (i, j) in enumerate(lamps):
        w.panel((i+.5)*step, z+j*rise+.1, step-.16, rise-.2, LIT[k % 2], out+.03)
    for i in range(bays+1):
        if m.detail or i in (0, bays):
            w.box(min(max(.05, i*step), w.length-.05), z, .09, .16, top-z, STEEL, out+.03)
    for j in range(levels+1):
        if m.detail or j in (0, levels):
            w.box(w.length/2, z+(top-z)*j/levels-.05, w.length, .14, .1, STEEL, out+.03)


def opening(m, w, s, z, wide, high, on=False):
    w.panel(s, z, wide, high, LIT[0] if on else DARK, .05)
    if m.detail:
        w.box(s, z-.1, wide+.16, .16, .1, STEEL, .04)
        w.box(s, z+high, wide+.16, .16, .09, STEEL, .04)


def unit(m, x, y, z, w, d, top):
    """Packaged rooftop equipment on a curb."""
    m.box(x, y, z-.12, w-.3, d-.3, .42, "7f8485", top=False, bottom=False)
    m.box(x, y, z+.3, w, d, top-z-.3, metal("b9bdba"), top="c9ccc7")
    if m.detail:
        n = max(1, round(max(w, d)/1.7))
        for i in range(n):
            t = (i+.5)/n-.5
            u, v = (x+t*w, y) if w > d else (x, y+t*d)
            m.column(u, v, top-.02, min(w, d)*.27, .05, "5a6163", 12)
        m.box(x, y, z+.55, w+.03, d*.7, (top-z)*.4, "8d9493", top=False, bottom=False)


def street_front(m):
    # Ground floor. The lounge glass stands just inside the screen, and the
    # south end steps back to leave a raised porch under the upper room.
    glazing(m, (W+.42, 3.62), (W+.42, -13.5), .15, 8.7, 8, 4,
            [(0, 0), (1, 1), (3, 0), (4, 2), (6, 0), (6, 3), (7, 1)])
    glazing(m, (W+.42, -13.5), (W+.42, -21.4), .15, 3.75, 4, 2, [(1, 0), (2, 1)])
    glazing(m, (W+.42, -21.4), (-5, -21.4), .15, 3.75, 5, 2, [(0, 0), (2, 0), (3, 1)])
    west = m.wall((W+.42, -13.5), (W+.42, S))
    south = m.wall((W+.42, S), (-5, S))
    for s, on in ((2.1, False), (5.2, True), (8.6, False)):
        opening(m, west, s, 5.2, 1.7, 1.55, on)
    for s, on in ((2.3, True), (6.6, False)):
        opening(m, south, s, 5.2, 2.5, 1.45, on)
    for y in (S+.15, -21.4, -17.4, -13.5):
        m.box(W+.17, y, -.1, .2, .2, 4.1, STEEL, top=False, bottom=False)
    m.box(-9.6, S+.15, -.1, .2, .2, 4, STEEL, top=False, bottom=False)
    # The blackened steel portal and timber doors sit against the brick corner.
    m.box(W+.1, 3.7, -.2, 1.75, .16, 3.5, STEEL)
    m.box(W+.1, 5.25, 3.3, 1.75, 3.1, .16, STEEL)
    door = m.wall((W+.42, 6.8), (W+.42, 3.78))
    door.panel(1.5, .1, 3, 3.2, "8c522f", .05)
    door.panel(1.5, 3.47, 3, 5.1, DARK, .05)
    door.panel(.75, 5.6, 1.3, 1.9, LIT[1], .08)
    if m.detail:
        for s in (1.35, 1.62):
            door.box(s, 1.3, .04, .08, .5, metal("c4c8c5"), .1)
        door.box(1.5, .1, .035, .05, 3.16, "5c3520", .05)


def masonry(m):
    # Long hall. The brick boxes are left whole, without invented lettering.
    m.prism([(W+.42, -21.4), (-5, -21.4), (-5, -13.5), (W+.42, -13.5)], -1.7, 3.8, STUCCO, cap=False)
    m.box((W-4.58)/2, (S-13.5)/2, 3.8, -4.58-W, -13.5-S, 4.95, STUCCO, top=False)
    m.box((W+E)/2+.16, -3.34, -1.7, E-W-.52, 20.32, 10.55, STUCCO, top=False, bottom=False)
    m.box((-5+E)/2, (S-13.5)/2, -2, E+5, -13.5-S, 10.72, BRICK, top=False, bottom=False)
    m.box((W+E)/2, 8.45, -1.7, E-W, 3.26, 10.5, BRICK, top=False, bottom=False)
    m.box((COURT[0]+E)/2, (10.08+N)/2, -1.7, E-COURT[0], N-10.08, 10.55, BRICK, top=False, bottom=False)
    alley = m.wall((E, -13.5), (E, 6.8))
    alley.panel(10.15, -1.7, 20.32, 10.45, BRICK, 0)
    # Low hall, with a parapet around a separate white roof.
    x, y = (E+WING[0])/2, (WING[1]+N)/2
    w, d = WING[0]-E, N-WING[1]
    m.box(x, y, -2.2, w, d, 8.35, BRICK, top=MEMBRANE, bottom=False)
    for bx, by, bw, bd in ((x, WING[1]+.13, w, .26), (x, N-.13, w, .26),
                           (WING[0]-.13, y, .26, d-.52)):
        m.box(bx, by, 6.15, bw, bd, .36, BRICK, top="b5b2aa", bottom=False)
    # Lueders stone courses return around the corner beside the entrance.
    corner = m.wall((W, 10.08), (W, 6.82))
    side = m.wall((W, 6.82), (W+.42, 6.82))
    rows = [(.55, .14, 2.2, .4), (.86, .2, 2.9, .1), (1.18, .14, 1.7, .9),
            (1.46, .36, 3.05, .1), (1.96, .2, 2.4, .7), (2.3, .14, 3.0, .1),
            (2.56, .2, 1.9, .3)]
    for i, (z, h, long, start) in enumerate(rows):
        if m.detail or i in (1, 3, 5):
            corner.box(corner.length-start-long/2, z, long, .1, h, STONE, .04)
            if i % 2:
                side.panel(.21, z, .4, h, STONE, .05)
    # Private courtyard, open to the sky and closed to the street by brick.
    cx, cy = (W+COURT[0])/2, (COURT[1]+N)/2
    m.box(cx, cy, -1.7, COURT[0]-W, N-COURT[1], 2.54, CONCRETE, top=pavers("bcb3a0"), bottom=False)
    m.box(W+.15, cy, -1.6, .3, N-COURT[1], 5.5, BRICK, top="b7b1a5", bottom=False)
    m.box(cx+.15, N-.15, -1.6, COURT[0]-W-.3, .3, 5.5, BRICK, top="b7b1a5", bottom=False)
    inner = m.wall((COURT[0], N-.3), (COURT[0], COURT[1]))
    for i in range(3):
        opening(m, inner, 1.7+i*2.7, .95, 1.9, 2.6, i == 1)


def north_and_alley(m):
    # Placement of these secondary openings is illustrative.
    north = m.wall((E, N), (COURT[0], N))
    for i in range(3):
        for j in range(2):
            opening(m, north, 2.2+i*3.7, 1.1+j*3.9, 1.35, 1.9, (i, j) in ((0, 1), (2, 0)))
    east = m.wall((WING[0], WING[1]), (WING[0], N))
    for i in range(4):
        opening(m, east, 2.7+i*4.85, 3.7, 1.8, 1.1, i == 2)
    if m.detail:
        east.box(16.2, -.6, 1.15, .12, 2.25, STEEL, .04)


def worship_bays(m):
    """Three steel bay windows project into the elm court. Each hovers over a
    corner window and rises to the main eave."""
    for i, (y0, y1, out) in enumerate(((-5.6, -2.43, 1.2), (-12.05, -8.96, 1.45), (-23.97, -20.4, 1.28))):
        y, d = (y0+y1)/2, y1-y0
        m.box(E+out/2, y, 3.0, out, d, 6.02, STEEL, top="8f9391")
        w = m.wall((E, y0+.1), (E, y1-.1))
        w.panel(w.length/2, .35, w.length, 2.55, DARK, .06)
        if i == 1:
            w.panel(w.length*.72, .5, w.length*.42, 2.2, LIT[0], .09)
        # A narrow side light above the ark on the south return.
        s = m.wall((E, y0), (E+out, y0))
        s.panel(out*.5, 4.1, .42, 3.6, LIT[1] if i != 1 else DARK, .04)
        if m.detail:
            f = m.wall((E+out, y0), (E+out, y1))
            for t in (1/3, 2/3):
                f.box(f.length*t, 3.05, .03, .04, 5.9, "2d3033", .02)


def grounds(m):
    # Raised corner porch, guard and broad steps down to West 21st Street.
    m.box((W-5)/2, (FRONT-21.4)/2, -2.1, -5-W, -21.4-FRONT, 2.42, CONCRETE, bottom=False)
    m.box((W-6.7)/2, FRONT+.14, .08, -6.7-W, .28, .66, "c4beb0", bottom=False)
    m.box(W+.14, (FRONT-21.4)/2+.14, .08, .28, -21.68-FRONT, .66, "c4beb0", bottom=False)
    m.box(W+2.3, FRONT-.42, -1.7, 4.4, .3, 1.85, STEEL, bottom=False)
    for i in range(5):
        m.box(-5.85, FRONT-1.2+i*.3, -2.1, 1.6, .3, 1.48+i*.2, "c9c3b6", bottom=False)
    # Court paving, dining deck and the thin canopy beside the low hall.
    m.box(10.7, -13.45, -2.3, 17, 24.4, 2.52, CONCRETE, top=pavers("a99b84"), bottom=False)
    m.box(9.0, -5.35, -.1, 9.8, 7.8, .46, "9a6b49", bottom=False)
    m.box(8.95, -2.45, 3.16, 10.1, 2.4, .16, STEEL, top="aeb2ae")
    dining = m.wall((3.9, WING[1]), (13.9, WING[1]))
    glazing(m, dining.a, dining.b, .12, 3.05, 6, 1, [(1, 0), (4, 0)])
    for x in (4.2, 9, 13.7):
        m.box(x, -3.5, .05, .1, .1, 3.12, STEEL, top=False, bottom=False)
    # The fence keeps the terrace level above the falling sidewalk.
    m.box(10.7, S-.2, -2.2, 17, .3, 2.6, "c4beb0", bottom=False)
    m.box(10.7, S-.2, 1.5, 17, .06, .06, STEEL)
    for i in range(69 if m.detail else 9):
        t = i/(68 if m.detail else 8)
        m.box(2.25+16.9*t, S-.2, .4, .035 if m.detail else .07, .035, 1.12, STEEL, top=False, bottom=False)
    m.tree(11.2, -10.6, .2, 12.2, "elm")
    # Young sidewalk trees at survey crowns. The one before the porch is left out.
    for x, y, z, h in ((-18, -23.6, -.6, 4.6), (-18.1, -16.6, -.35, 4.7), (-18.2, -8.5, -.1, 4.8),
                       (-18.3, -1, .2, 5), (-18.4, 6.4, .45, 5.2), (-2.6, -31, -.9, 7.2), (6.4, -31, -.95, 7.6)):
        m.tree(x, y, z, h, "elm")
    if m.detail:
        for i in range(8):
            m.box(9.0, -8.9+i*.98, .36, 9.8, .025, .012, "704a31", bottom=False)
        for x, y in ((5.6, -5.2), (8.2, -7.1), (11.7, -5.1)):
            m.column(x, y, 1.03, .55, .05, "bfc3bd", 12)
            m.column(x, y, .36, .05, .67, STEEL, 6, cap=False)
            for s in (-1, 1):
                m.box(x+s*.85, y, .36, .42, .42, .45, IPE[1], bottom=False)
        for x in (-12.6, -10.3, -8):
            m.box(x, -25.2, .74, 1.55, .5, .09, IPE[2])
            for s in (-.6, .6):
                m.box(x+s, -25.2, .32, .08, .4, .42, STEEL, top=False, bottom=False)
        guard = m.wall((W+.14, FRONT+.14), (-6.75, FRONT+.14))
        for j in range(4):
            guard.box(guard.length/2, .86+j*.16, guard.length, .035, .035, STEEL)
        for i in range(6):
            guard.box(guard.length*i/5, .7, .05, .05, .7, STEEL)
    for x in (-12.3, -7.7):
        m.light(x, -23.6, 3.6, 3.3, "ffcf91", m.detail)
    m.light(W-.1, 5.2, 2.9, 2.4, "ffcf91", m.detail)


def build(m):
    masonry(m)
    street_front(m)
    north_and_alley(m)
    worship_bays(m)
    grounds(m)
    # Roof planes meet at the head of the private courtyard.
    roof_plate(m, W-.2, E+.16, S-.16, COURT[1], (0, 1, 2, 3))
    roof_plate(m, COURT[0]-.16, E+.16, COURT[1], N+.12, (1, 2, 3))
    # Ipe wraps the street, the open porch and the sky court.
    screen(m, (W-.2, N), (W-.2, FRONT), 1)
    screen(m, (W-.2, FRONT), (-5, FRONT), 4)
    screen(m, (-5, FRONT), (-5, S-.2), 2)
    screen(m, (COURT[0]-.15, N+.06), (W-.2, N+.06), 3)
    for x in (W-.05, -9.8, -5.1):
        m.box(x, (FRONT+S)/2, HIGH-.12, .12, S-FRONT, .14, STEEL)
        m.box(x, (FRONT+S)/2, LOW-.2, .12, S-FRONT, .14, STEEL)
    # Main units, then lower units and vents over the hall.
    unit(m, -4.15, 5.2, 9.05, 1.95, 4.0, 11.18)
    unit(m, -2.2, 4.25, 9.0, 1.5, 2.1, 11.05)
    unit(m, -5.8, -4.25, 9.05, 4.3, 1.6, 11.18)
    unit(m, -4.55, -2.4, 9.05, 1.8, 1.9, 11.1)
    unit(m, 6.0, 14.8, 6.15, 3.5, 2.8, 8.4)
    unit(m, 6.5, 12.3, 6.15, 1.2, 1.9, 8.3)
    unit(m, 11.4, 15.4, 6.15, 3.6, 2.2, 8.18)
    for x, y, z, top, r in ((-4.8, 15.4, 9.0, 10.3, .14), (-1.5, 16.6, 8.95, 10.2, .14),
                            (17.3, 16.0, 6.1, 7.5, .3), (12.4, 8.0, 6.1, 7.05, .28)):
        m.column(x, y, z-.05, r, top-z+.05, metal("a8adaa"), 8 if m.detail else 5)
