"""World Bank I Building, 1850 I Street NW: brick bands, ribbon windows, open corner."""
from math import hypot
from art import brick, glass, warm, metal, ashlar, pavers, edges

PLACE = dict(
    name="World Bank I Building",
    at=[-77.0427175, 38.9010111],
    angle=0,
    group="building",
    order=90,
    detail=60,
    # The survey joins the I Building and 1808 I Street in one record.
    replace=[[0, 0, 60, 24]],
    view=[-4, 2, 18, 18.12, 56, 138],
)

ROOF = 40.27             # median surveyed roof
STOREY = 3.3
PENTHOUSE = 45.2
PEAK = 47.91             # surveyed maximum

BAND = brick("b27e6a")
COPE = "c48b78"
SOFFIT = "86594d"
PIER = brick("a4725f")
PANE = glass("758b98")
DEEP = glass("45545f")
MULLION = "59504c"
GRAVEL = "c6beb3"
MEMBRANE = "dcddda"
SEDUM = "7b8d58"
STEEL = metal("a9b0b3")
LIGHTS = [warm("ffd49a"), warm("f6c88e"), warm("ffdcaa")]

# Outlines run counterclockwise from the southwest corner.
SOUTH = [(-46.4, -24.8), (-27.5, -25.1), (-24.6, -21.9), (31.75, -22.2),
         (31.8, -11.2), (37.9, -11.2)]
TOWER = [(-46.4, -24.8), (-27, -25.1), (-27, -16), (31.8, -16), (31.8, -11.2),
         (37.9, -11.2), (37.9, 16.1), (-46.4, 16.1)]
UPPER = SOUTH+[(37.9, 16.1), (33.4, 16.1), (28.2, 22.3), (.1, 22.3), (-5.7, 16.1),
               (-46.4, 16.1)]
MIDDLE = SOUTH+[(37.9, 23.5), (28.9, 23.5), (28, 22.3), (.1, 22.3), (-5.7, 16.1),
                (-46.4, 16.1)]
PODIUM = MIDDLE[:-1]+[(-29.6, 16.1), (-36.2, 23.6), (-46.4, 23.6)]


def level(f):
    """Finished height of floor f. Floor 13 is the main roof."""
    return ROOF-STOREY*(13-f)


def inset(ring, gaps):
    """Move each edge of a ring inwards by its own distance."""
    lines = []
    for ((x, y), (u, v)), d in zip(edges(ring), gaps):
        n = hypot(u-x, v-y)
        nx, ny = (y-v)/n, (u-x)/n
        lines.append((nx, ny, nx*x+ny*y+d))
    out = []
    for i in range(len(lines)):
        a, b, c = lines[i-1]
        p, q, r = lines[i]
        k = a*q-b*p
        out.append(((c*q-b*r)/k, (a*r-c*p)/k))
    return out


def notch(ring, size=4.8):
    """Cut the glass back behind the open balconies at 19th and I."""
    x, y = ring[-1]
    return ring[:-1]+[(x+size, y), (x, y-size)]


def glazing(ring, f):
    """The window line behind each storey's brick edge."""
    n = len(ring)
    gaps = [.42]*n
    if f in (5, 12):
        gaps[-1] = 2.7                  # open west gallery behind round piers
    for i, (a, b) in enumerate(edges(ring)):
        if a == (.1, 22.3) or b == (28.2, 22.3):
            gaps[i] = 2.1               # angled balconies beside the I Street bay
    shell = inset(ring, gaps)
    return shell if ring is PODIUM else notch(shell)


def rooms(m, ring, f, z, h):
    """The same scattered occupied rooms at both scales."""
    for i, w in enumerate(m.walls(ring)):
        if w.length < 3:
            continue
        n = max(1, round(w.length/3.1))
        step = w.length/n
        for j in range(n):
            code = (j*37+f*53+i*71+(j//3)*29+f*j*11) % 101
            if code < 17:
                w.panel((j+.5)*step, z+.05, step-.22, h-.1, LIGHTS[code % 3], .045)


def storeys(m, ring, first, last):
    for f in range(first, last+1):
        shell = glazing(ring, f)
        low, high = level(f)+.6, level(f+1)-.75
        for i, w in enumerate(m.walls(shell)):
            shaded = f in (5, 12) and i == len(shell)-1
            w.panel(w.length/2, low, w.length, high-low, DEEP if shaded else PANE, 0)
        rooms(m, shell, f, low, high-low)
        if m.detail:
            for w in m.walls(shell):
                n = max(1, round(w.length/1.55))
                for j in range(1, n):
                    w.panel(j*w.length/n, low, .11, high-low, MULLION, .075)
                w.panel(w.length/2, low, w.length, .09, MULLION, .08)


def band(m, below, above, f):
    """One brick floor edge. It is as wide as the larger adjoining storey."""
    ring = below or above
    z = level(f)
    m.sides(ring, z-.75, ring, z+.6, BAND)
    if above:
        m.cap(ring, z+.6, COPE, holes=[glazing(above, f)[::-1]])
    if m.detail and below:
        m.cap(ring[::-1], z-.75, SOFFIT, holes=[glazing(below, f-1)])
    if m.detail:
        # A soldier-course shadow just above the lower edge.
        for w in m.walls(ring):
            w.panel(w.length/2, z-.6, w.length, .1, SOFFIT, .03)


def terrace(m, ring, f, paint=GRAVEL):
    m.cap(ring, level(f)+.67, paint)


def bed(m, x, y, z, w, d):
    m.box(x, y, z, w, d, .22, SEDUM, bottom=False)


def rim(m, ring, z, top, width, paint, cope):
    """A parapet that also closes the view from inside."""
    inner = inset(ring, [width]*len(ring))
    m.cap(ring, top, cope, holes=[inner[::-1]])
    m.sides(inner[::-1], z, inner[::-1], top, paint)
    return inner


def ground(m):
    base = [(-41.8, -24.6), (-27.6, -24.8), (-24.7, -21.6), (31.5, -21.9), (31.5, -11),
            (37.8, -11), (37.8, 19.4), (2.6, 19.4), (-3.4, 12.6), (-41.8, 12.6)]
    top = level(3)-.75
    m.sides(base, -2, base, top, PIER)
    for i, w in enumerate(m.walls(base)):
        if i in (6, 7, 8, 9):                    # two-storey lobby glass
            m_ = w.length/2
            w.panel(m_, .45, w.length-.5, top-1.1, DEEP, .05)
            n = max(1, round(w.length/4.1))
            step = w.length/n
            for j in range(n):
                if (j*5+i*3) % 7 < 3:
                    w.panel((j+.5)*step, .5, step-.35, 2.7, LIGHTS[(i+j) % 3], .09)
                if m.detail:
                    w.panel(j*step+.1, .45, .16, top-1.1, MULLION, .13)
            if m.detail:
                w.panel(m_, 3.35, w.length-.5, .28, MULLION, .14)
        elif i in (2, 3) and m.detail:           # service doors on the alley
            for x in (.2, .5, .78):
                if w.length > 20:
                    w.panel(w.length*x, .1, 4.2, 3.6, "6f6a66", .05)
    m.cap(PODIUM[::-1], top, "b7a496")
    west = [(-45.2, y) for y in (22.3, 11, 2.5, -6, -14.5, -23.4)]
    north = [(-37, 22.4), (-27.5, 14.8), (-17.5, 14.8), (-7, 14.8),
             (1.2, 21), (10, 21), (19, 21), (27.6, 21), (36.7, 22.2)]
    for x, y in west+north:
        m.column(x, y, -2, .82, top+2, PIER, 14 if m.detail else 7, cap=False)
    for x, y in ((-43.6, 17), (-43.6, 5), (-43.6, -10), (-22, 14.4), (14.5, 20.4)):
        m.light(x, y, top-.4, 7, "ffc689")
    with m.drape():
        m.cap(PODIUM, .09, pavers("bdb4a8"))


def rooftop(m):
    deck = rim(m, TOWER, ROOF, ROOF+.6, .55, BAND, COPE)
    m.cap(deck, ROOF, GRAVEL)
    # Pale maintenance path around the plant enclosure.
    for x, y, w, d in ((-4, 11.6, 73, 1.25), (-39.9, -4.3, 1.25, 30.5),
                       (-36.6, -20.1, 7.8, 1.25), (31.9, 2.9, 1.25, 16)):
        m.box(x, y, ROOF, w, d, .1, "dedad2", bottom=False)
    house = [(-33.6, -15.3), (25.9, -15.3), (25.9, 4.2), (8.8, 4.2), (8.8, 9.2),
             (5.9, 9.2), (2.5, 5.4), (-33.6, 5.4)]
    m.sides(house, ROOF, house, PENTHOUSE, BAND)
    inner = rim(m, house, PENTHOUSE-.3, PENTHOUSE, .35, "cfcac3", COPE)
    m.cap(inner, PENTHOUSE-.3, MEMBRANE)
    # Open cooling-tower well along the north side.
    m.box(17.35, 9.05, ROOF, 17.1, .3, PENTHOUSE-ROOF, BAND, top=COPE, bottom=False)
    m.box(25.75, 6.55, ROOF, .3, 4.7, PENTHOUSE-ROOF, BAND, top=COPE, bottom=False)
    m.box(17.2, 6.55, ROOF, 16.8, 4.7, 1.5, "59595a", bottom=False)
    for x in (11.6, 17.2, 22.8):
        m.box(x, 6.5, ROOF+1.5, 4.4, 3.8, 2.7, STEEL, bottom=False)
        for dx in (-1.05, 1.05):
            m.column(x+dx, 6.5, ROOF+4.2, .88, .3, "50585c", 12 if m.detail else 6)
            if m.detail:
                m.column(x+dx, 6.5, ROOF+4.5, .3, .1, STEEL, 6)
    z = PENTHOUSE-.3
    for x in (-30.8, -25, -19.1, -13.2):
        m.column(x, 1.3, z, .72, .5, STEEL, 10 if m.detail else 6, cap=False)
        m.dome(x, 1.3, z+.5, .98, .75, metal("d7dadb"), 10 if m.detail else 6, 3 if m.detail else 2)
    m.box(4.9, -1.3, z, 1.9, 2.2, 1.35, STEEL, bottom=False)
    m.column(-16.1, -1.3, z, .13, PEAK-z, STEEL, 6, .07)
    if m.detail:
        for x, y in ((-20, -.5), (-13.2, -5), (-18.5, -5.2)):
            m.wire((-16.1, -1.3, z+2.4), (x, y, z), .02, "777d80")
        for x in range(-27, 25, 6):              # davits along both edges
            m.box(x, -14.1, z, .22, 1.7, .5, STEEL, bottom=False)
        for x in range(-40, 0, 6):
            m.box(x, 14.4, ROOF, .22, 1.5, .5, STEEL, bottom=False)
        for x, y in ((-28, -8.6), (-15.9, -9.2), (-2, -9.4), (6, -9), (15.8, -6.2), (-9, -2)):
            m.box(x, y, z, .7, .7, .45, "f1f0ea", bottom=False)
        m.box(-5, 5.5, ROOF, 2.3, .22, 2.4, "7b5148", bottom=False)
        for y in (-12, -7.5, -2, 2):
            m.box(26, y, ROOF, .2, 1.1, 2.2, "694840", bottom=False)


def neighbour(m):
    """1808 I Street, joined to the same survey record. Simplified infill block."""
    stone, trim = ashlar("d8c9ad"), "e8dcc4"
    ring = [(38, -12.2), (41.8, -12.3), (49.85, -3.2), (49.95, 23.4), (38, 23.4)]
    top, first = 31.0, 4.6
    m.sides(ring, -2, ring, top+.6, stone)
    deck = rim(m, ring, top, top+.6, .4, stone, COPE)
    m.cap(deck, top, "c9b48d")
    m.box(43.9, 7.6, top, 7.4, 20.6, 3.5, "b3aaa2", top="bdb9b3", bottom=False)
    m.box(47.6, 1.8, top, 2.3, 6.5, 1.9, STEEL, bottom=False)
    if m.detail:
        for j in range(4):
            m.column(47.6, -.5+j*1.55, top+1.9, .55, .16, "50585c", 8)
        m.box(43.6, 13.4, top+3.5, 1.6, 1.6, .7, STEEL, bottom=False)
    h = (top-first)/8
    walls = m.walls(ring)
    for i in (1, 3):
        w = walls[i]
        n = 4 if i == 3 else 3
        step = (w.length-.8)/n
        w.panel(w.length/2, .4, w.length-1.6, 3.2, DEEP, .05)
        if i == 3:
            w.panel(2.6, .45, 2.2, 2.7, LIGHTS[1], .09)
        for f in range(8):
            z = first+f*h+.75
            for j in range(n):
                on = (f*7+j*5+i) % 9 < 2
                w.panel(.4+(j+.5)*step, z, step*.74, 2.05, LIGHTS[f % 3] if on else PANE, .05)
                if m.detail:
                    w.panel(.4+(j+.5)*step, z, .09, 2.05, MULLION, .09)
            if m.detail:
                w.panel(w.length/2, z-.24, w.length, .2, trim, .08)
        w.box(w.length/2, first-.45, w.length, .3, .45, trim, .14)


def build(m):
    ground(m)
    storeys(m, PODIUM, 3, 4)
    storeys(m, MIDDLE, 5, 10)
    storeys(m, UPPER, 11, 11)
    storeys(m, TOWER, 12, 12)
    band(m, None, PODIUM, 3)
    band(m, PODIUM, PODIUM, 4)
    band(m, PODIUM, MIDDLE, 5)
    for f in range(6, 11):
        band(m, MIDDLE, MIDDLE, f)
    band(m, MIDDLE, UPPER, 11)
    band(m, UPPER, TOWER, 12)
    band(m, TOWER, None, 13)
    # Round brick piers in the two open galleries over 19th Street.
    for f in (5, 12):
        for y in (10.6, 2.5, -6, -14.5, -23.6):
            m.column(-45.4, y, level(f)+.6, .66, STOREY-1.35, PIER, 12 if m.detail else 6, cap=False)
    terrace(m, [(-45.9, 16.7), (-30.6, 16.7), (-36.4, 23.1), (-45.9, 23.1)], 5)
    terrace(m, [(-4.4, 16.7), (32.2, 16.7), (28, 21.8), (.3, 21.8)], 12)
    terrace(m, [(-26.5, -23.2), (-24.4, -21.4), (31.3, -21.7), (31.3, -16.6), (-26.5, -16.6)], 12)
    terrace(m, [(34.3, 16.7), (37.4, 16.7), (37.4, 23), (29.4, 23)], 11, SEDUM)
    z = level(12)+.67
    bed(m, 14.8, 19.2, z, 26.6, 3.9)
    for x, w in ((-22.9, 5.4), (1.7, 40.6), (27.2, 7.4)):
        bed(m, x, -19.1, z, w, 3.7)
    rooftop(m)
    neighbour(m)
