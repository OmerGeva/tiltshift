"""5th + Colorado · 201 West Fifth Street, Austin, Texas."""
from art import ashlar, curtain, glass, metal, rectangle, window

PLACE = {'name': '5th + Colorado',
 'at': [-97.7449849, 30.2673546],
 'angle': -18.07,
 'group': 'building',
 'order': 93,
 'view': [3, 1, 37, 18.35, 57, 243],
 'detail': 62,
 'replace': [[0.5, 0, 3, 3]],
 'anchor': [3, 4, 75.2]}

# Local axes follow the block. +X faces Colorado Street, +Y faces West Fifth.
W, E, S, N = -22.3, 28.8, -18.3, 17.6
CX, CY = -8.0, 4.0            # inner corner of the taller north-east bay
OUT = .3                      # that bay stands slightly proud
SOFFIT, OFFICE, DECK = 6.35, 31.3, 68.85
LOW, HIGH = 69.5, 71.4        # parapets
RAMPS = [SOFFIT+(OFFICE-SOFFIT)*j/8 for j in range(1, 8)]
FLOORS = [35.0+4.13*j for j in range(9)]

BODY = [(W, S), (E, S), (E, CY), (E+OUT, CY), (E+OUT, N+OUT),
        (CX, N+OUT), (CX, N), (W, N)]
SOUTH, EAST, NE_EAST, NE_NORTH, NORTH, WEST = 0, 1, 3, 4, 6, 7

PALE = metal("c9d2d6")
LINE = metal("93a9b6")
SHADE = metal("35444f")
STONE = ashlar("dccfb8")
PANEL = metal("a3acb2")
ROOF = "dddcd5"


def bar(m, x0, y0, x1, y1, z, top, paint, cap=None):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, paint, top=cap, bottom=False)


def skin(m, walls):
    """Dark garage glazing under office floors with individually lit rooms."""
    for i, w in enumerate(walls):
        bay = i in (2, NE_EAST, NE_NORTH, 5)
        for z, top, paint in ((SOFFIT, OFFICE, glass("6596b6" if bay else "5482a0")),
                              (OFFICE, DECK, curtain("4f7f9f" if bay else "416b88"))):
            m.quad(w.pt(0, z), w.pt(w.length, z), w.pt(w.length, top), w.pt(0, top), paint)


def mullions(m, w, start, stop, z, top, paint, width=.09, step=1.52, out=.15):
    n = max(1, round((stop-start)/step))
    for j in range(1, n):
        w.panel(start+(stop-start)*j/n, z, width, top-z, paint, out)


def ground(m):
    """A recessed glazed lobby and shops behind a limestone colonnade."""
    m.cap(list(reversed(BODY)), SOFFIT, "b9b4a8")
    core = [(W, S), (E-3.2, S), (E-3.2, N-3.4), (W, N-3.4)]
    pane = glass("3c4f59")
    for i, w in enumerate(m.walls(core)):
        m.quad(w.pt(0, -1.2), w.pt(w.length, -1.2), w.pt(w.length, SOFFIT),
               w.pt(0, SOFFIT), STONE if i in (0, 3) else pane)
        if i not in (1, 2):
            continue
        n = round(w.length/4.6)
        for j in range(n):
            s = w.length*(j+.5)/n
            # A few occupied shopfronts and the corner lobby, equal at both scales.
            if (j*3+i) % 4 == 1:
                w.panel(s, .75, w.length/n-.5, 3.6, window("8d765a"), .05)
            if m.detail:
                w.panel(s-w.length/n/2+.1, -.6, .17, SOFFIT+.6, LINE, .09)
                w.panel(s, .75, .08, 3.6, LINE, .09)
        if m.detail:
            w.panel(w.length/2, 4.35, w.length, .2, LINE, .1)
    # Service openings on the alley.
    alley = m.wall((W, S), (E, S))
    for s, width in ((8, 6.2), (17, 4.2), (29, 3.2)):
        alley.panel(s, -.3, width, 4.5, "414a50", .05)
    # Stone frame under the south half of Colorado Street.
    bar(m, E-1.1, S, E-.02, CY, 4.95, SOFFIT-.02, STONE)
    bar(m, E-3.2, S, E-1.1, S+1.1, -1.2, SOFFIT-.02, STONE)
    for y in (S+.65, S+6.1, S+11.4, S+16.7, CY-.65):
        m.box(E-.56, y, -1.2, 1.08, 1.3, 6.15, STONE, top=False, bottom=False)
    # Free-standing piers carry the glass corner and Fifth Street front.
    for x, y in ((E-.65, N-.65), (E-.65, 10.6), (19.4, N-.65), (10.2, N-.65),
                 (1, N-.65), (CX+.1, N-.65), (-15.2, N-.65), (W+.65, N-.65)):
        m.box(x, y, -1.2, 1.12, 1.12, SOFFIT+1.2, STONE, top=False, bottom=False)
    for x, y in ((E-1.7, 13), (E-1.7, 7), (22, N-1.7), (12, N-1.7), (0, N-1.7), (-12, N-1.7),
                 (E-1.9, -3), (E-1.9, -11)):
        m.light(x, y, SOFFIT-.35, 5.4, "ffd09a", m.detail)


def party_wall(m):
    """The blank, panelled west flank rises around the last garage deck."""
    x0, x1, y0, y1 = -27.7, W, S, 15
    top, deck, t = 29.9, 26.5, .4
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(ring, -1.2, deck, PANEL, cap="b3b2ad")
    bar(m, x0, y0, x0+t, y1, deck, top, PANEL)
    bar(m, x0+t, y0, x1, y0+t, deck, top, PANEL)
    bar(m, x0+t, y1-t, x1, y1, deck, top, PANEL)
    if m.detail:
        west = m.walls(ring)[3]
        for j in range(1, 14):
            west.panel(west.length*j/14, 8.5, .07, top-8.5, "7f8a92", .035)
        for z in (12.6, 16.9, 21.2, 25.5):
            west.panel(west.length/2, z, west.length, .07, "7f8a92", .04)


def dressing(m, walls):
    # Tall pale blades divide each elevation into broad, quiet planes.
    for i, s in ((EAST, walls[EAST].length-.3), (NORTH, .3),
                 (SOUTH, 12.2), (SOUTH, 44.9), (WEST, 4.6), (WEST, 29.4)):
        low = OFFICE-1 if i == WEST and s > 10 else SOFFIT
        walls[i].box(s, low, .5, .42, LOW-low, PALE, .2)
    for i in (SOUTH, WEST):
        w = walls[i]
        w.panel(w.length/2, OFFICE-.2, w.length, .36, LINE, .12)
    # Horizontal shades fold around the Fifth and Colorado corner.
    x, y = E+OUT, N+OUT
    for z in FLOORS:
        h = .2
        bar(m, x, 8.3, x+.5, y+.5, z, z+h, SHADE)
        bar(m, 1.2, y, x, y+.5, z, z+h, SHADE)
    if not m.detail:
        return
    for i in (EAST, NORTH):
        w = walls[i]
        a, b = (0, w.length-.55) if i == EAST else (.55, w.length)
        mullions(m, w, a, b, SOFFIT, DECK, metal("a9bcc7"), .15)
    # The curtain material already draws office mullions. Joint only the garage glass.
    for i in (NE_EAST, NE_NORTH):
        mullions(m, walls[i], 0, walls[i].length, SOFFIT, OFFICE, metal("4b7895"), .15, 3.04)
    for s0, s1 in ((0, 11.95), (12.45, 44.65), (45.15, 51.1)):
        mullions(m, walls[SOUTH], s0, s1, SOFFIT, OFFICE, metal("6789a0"), .15, 3.04)
    for i in (SOUTH, EAST, NE_EAST, NE_NORTH, NORTH, WEST):
        w = walls[i]
        c, L = w.length/2, w.length
        for z in RAMPS:
            if i == WEST and z < 29:
                continue
            w.panel(c, z-.05, L, .12, LINE, .11)
        for z in FLOORS:
            w.panel(c, z-.05, L, .12, LINE, .11)


def roof(m):
    m.cap(BODY, DECK, ROOF)
    t = .35
    low, cap = glass("416b88"), PALE
    bar(m, W, S, E, S+t, DECK, LOW, low, cap)
    bar(m, E-t, S+t, E, CY, DECK, LOW, low, cap)
    bar(m, W, S+t, W+t, N, DECK, LOW, low, cap)
    bar(m, W+t, N-t, CX, N, DECK, LOW, low, cap)
    # The raised pale screen returns across the roof behind the corner bay.
    x, y = E+OUT, N+OUT
    bar(m, CX, y-t, x, y, DECK, HIGH, PALE)
    bar(m, x-t, CY, x, y-t, DECK, HIGH, PALE)
    bar(m, CX, 5.8, CX+t, y-t, DECK, HIGH, PALE)
    bar(m, 16.8, CY, x-t, CY+t, DECK, HIGH, PALE)
    # Off-centre open plant well with its smaller western enclosure.
    top, t = 74.45, .28
    grey = metal("9faab0")
    for x0, y0, x1, y1 in ((-14.2, -7.2, 16.5, -6.92), (16.22, -6.92, 16.5, 9.2),
                           (12.8, 8.92, 16.22, 9.2), (12.8, 5.9, 13.08, 8.92),
                           (-8.6, 5.62, 13.08, 5.9), (-8.6, 1.2, -8.32, 5.62),
                           (-14.2, .92, -8.32, 1.2), (-14.2, -6.92, -13.92, .92)):
        bar(m, x0, y0, x1, y1, DECK, top, grey)
    # Measured equipment tiers. Individual casings are simplified.
    units = [(-7.1, -2.7, -1.9, 2.1, 73.6, "b8c0c1"), (3.6, -5.5, 7.6, 1.4, 72.85, "c3c8c6"),
             (-1.2, 2.5, 5.2, 4.9, 72.8, "a9b2b5"), (5.2, 2.0, 14.5, 4.4, 71.45, "c9c9c1"),
             (8.2, -5.4, 11, 1.1, 71.0, "b0b8ba"), (13.9, -5.5, 15.7, 4.4, 72.0, "bcc3c4"),
             (13.5, 4.7, 15.8, 8.5, 72.7, "cfcdc4"), (-12.8, -3.5, -9.2, -1.6, 72.4, "aab3b6"),
             (.8, -5.5, 3.1, -.6, 71.0, "c5c6bf")]
    for j, (x0, y0, x1, y1, z, paint) in enumerate(units):
        if m.detail or j in (0, 1, 2, 3, 6):
            bar(m, x0, y0, x1, y1, DECK, z, metal(paint))
    if m.detail:
        for x, y, z in ((-5.8, -.3, 73.6), (-3.2, -.3, 73.6), (5.6, -3.8, 72.85), (5.6, -.4, 72.85)):
            m.column(x, y, z, 1.12, .3, "4e5b62", 12)
            m.column(x, y, z+.3, .3, .1, "aab4b7", 8)
        # Fine roof seams and small drains keep the large membrane from reading blank.
        for x in (-15, 20.8):
            m.box(x, -8.2 if x < 0 else -7.2, DECK, .12, 18 if x < 0 else 20, .05, "c6c6bf", bottom=False)
        for x in (-10, 2, 14):
            m.box(x, -12.8, DECK, 1.0, 1.0, .35, "bfc3c0", bottom=False)


def build(m):
    walls = m.walls(BODY)
    skin(m, walls)
    ground(m)
    party_wall(m)
    dressing(m, walls)
    roof(m)
