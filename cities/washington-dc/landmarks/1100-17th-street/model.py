"""1100 17th Street NW, a 1963 office block with pale piers and dark glass."""
from art import ashlar, brick, glass, metal, warm, window, lit, edges, pavers, rectangle

PLACE = dict(
    name='1100 17th Street NW',
    at=[-77.0388642, 38.904045],
    angle=.26,
    group='building',
    detail=62,
    replace=[[-1.6, 1.6, 4, 4]],
    view=[-1, 0, 17, 18.05, 57, -42],
)

W, E, S, N = -17.45, 14.13, -18.72, 22.02     # survey outline, squared
CX, CY = -7.36, 7.52                          # inner corner of the rear court
BASE, FLOORS, STOREY = 5.5, 9, 3.1
TOP = BASE+FLOORS*STOREY                      # head of the tall glass strips
LEDGE = TOP+.75                               # setback below the top floor
ROOF = 37.3                                   # survey median
HOUSE = 41.9
SET = 2.0                                     # estimated terrace depth
SKIN = .32                                    # glass recess behind the piers

stone = ashlar("d6cbb9")
pier = "ddd4c5"
rear = brick("c4b59f")
coping = metal("7f9699")
gravel = "c2ad8e"
frame = metal("a9b1b5")
dark = glass("263a50")
rail = metal("7d8a94")
rooms = [warm("56504a"), window("4b5055"), warm("4d4a48")]


def lived_in(floor, bay, side):
    """Scattered occupied half bays, the same at both detail levels."""
    n = (floor*37+bay*23+side*41+floor*bay*11) % 53
    return rooms[n % 3] if n < 7 else None


def inset(ring, d):
    """Offset a right-angled counterclockwise outline inward."""
    out = []
    for i, (x, y) in enumerate(ring):
        for u, v in ((ring[i-1], ring[i]), (ring[i], ring[(i+1) % len(ring)])):
            dx, dy = v[0]-u[0], v[1]-u[1]
            if abs(dx) > abs(dy):
                y += d if dx > 0 else -d
            else:
                x += -d if dy > 0 else d
        out.append((x, y))
    return out


def parapet(m, ring, z, top, width, rim, surface):
    """One coping, one inner upstand and one roof, with no shared faces."""
    inner = inset(ring, width)
    m.cap(ring, top, rim, holes=[inner])
    for a, b in edges(inner):
        m.quad((*b, z), (*a, z), (*a, top), (*b, top), rim)
    m.cap(inner, z, surface)


def strips(m, w, z, floors, storey, count, first, last, side, shade=dark):
    """Paired panes between full-height piers, set back from the pier faces."""
    step = (w.length-first-last)/count
    span = step*count
    top = z+floors*storey
    w.panel(first+span/2, z, span, floors*storey, shade, .03)
    for j in range(floors):
        b = z+j*storey
        if j:
            w.panel(first+span/2, b-.13, span, .26, rail, .07)
        if m.detail:
            w.panel(first+span/2, b+1.28, span, .075, frame, .07)
        for k in range(count):
            paint = lived_in(j, k, side)
            if paint:
                half = -1 if (j+k) % 2 else 1
                w.panel(first+step*(k+.5)+half*step*.19, b+1.4, step*.34,
                        storey-1.62, paint, .055)
    for k in range(count):
        if m.detail:
            w.panel(first+step*(k+.5), z, .1, top-z, frame, .09)
        if k:
            w.box(first+step*k, z, .72, SKIN, top-z, pier, SKIN/2, top=False)
    return step


def shops(m, w, openings):
    """Recessed shop windows between stone piers, with a lit head."""
    edge = 0
    for i, (s, width) in enumerate(openings):
        a = s-width/2
        w.box((edge+a)/2, -1.6, a-edge, SKIN, 5.5, stone, SKIN/2, top=False)
        edge = s+width/2
        w.panel(s, -1.6, width, 1.95, "5c5a57", .03)
        w.panel(s, .35, width, 3.25, warm("75675a") if i % 3 != 1 else warm("55504c"), .03)
        w.panel(s, 3.6, width, .3, lit("ffe3b3"), .03)
        if m.detail:
            for k in (-1, 0, 1):
                w.panel(s+k*width/4, .35, .09, 3.25, "4b4a49", .07)
            w.panel(s, 2.75, width, .1, "4b4a49", .08)
            m.light(*w.xy(s, 1.2), 2.9, 3.6, "ffc98a")
    w.box((edge+w.length)/2, -1.6, w.length-edge, SKIN, 5.5, stone, SKIN/2, top=False)
    w.box(w.length/2, 3.9, w.length, SKIN, BASE-3.9, stone, SKIN/2)


def punched(m, w, side, count):
    """Plain rear elevations. Window layout is an estimate."""
    step = w.length/count
    for j in range(FLOORS):
        for k in range(count):
            s, z = step*(k+.5), BASE+j*STOREY+.95
            w.panel(s, z, 1.9, 1.65, lived_in(j, k, side) or dark, .05)
            if m.detail:
                w.panel(s, z, .09, 1.65, frame, .08)
                w.panel(s, z-.14, 2.15, .14, pier, .09)


def rooftop(m):
    # Penthouse, flush with the court wall and stepped at its southwest corner.
    z = ROOF-.3
    plan = [(-6.45, -8.3), (7.6, -8.3), (7.6, 16.7), (CX, 16.7), (CX, -.3), (-6.45, -.3)]
    m.prism(plan, z, HOUSE, brick("bda88d"), cap=False)
    parapet(m, plan, HOUSE-.22, HOUSE, .3, metal("d0d2ce"), "a98c6d")
    for x, y in ((-.5, 14.1), (-.5, 12.3)):
        m.column(x, y, HOUSE-.22, .42, 1.02, metal("76716a"), 10 if m.detail else 6)
    m.box(-2.2, 8.1, HOUSE-.22, 1.5, 12.4, .14, "b7aa96", bottom=False)
    # Cooling tower in an open steel frame beside the penthouse.
    white, steel = metal("dfe3e1"), metal("8d989c")
    m.box(-10.3, -3.9, z+.5, 2.7, 5.6, 2.75, white)
    m.column(-10.3, -4.0, z+3.25, 1.12, .3, "4b565c", 14 if m.detail else 8)
    box = [(-12.1, -7.6), (-7.6, -7.6), (-7.6, -.5), (-12.1, -.5)]
    for a, b in edges(box):
        m.beam((*a, z), (*a, z+3.7), .1, steel, 4)
        m.beam((*a, z+3.65), (*b, z+3.65), .1, steel, 4)
        if m.detail:
            m.beam((*a, z+1.9), (*b, z+1.9), .06, steel, 4)
    m.box(-14.7, -3.4, z, 1.35, 2.7, 1.7, white, bottom=False)
    m.box(-13.0, -2.4, z, .8, 2.2, 1.2, steel, bottom=False)
    for x, d in ((-3.3, 1.2), (-.7, 1.3), (1.0, 1.0)):
        m.box(x, -9.6, z, 1.25, d, 1.0, white, bottom=False)
    if m.detail:
        m.column(-10.3, -4.0, z+3.55, .3, .12, steel, 8)
        for x, y in ((-13.2, -11.4), (-5.2, -10.9), (.6, -11.1), (7.6, -13.2)):
            m.column(x, y, z, .2, .75, metal("858985"), 7)
        for x, y in ((-14.2, -12.1), (-13.4, -12.6), (-12.6, -13.0)):
            m.box(x, y, z, .55, .55, .5, steel, bottom=False)
        for i in range(4):
            m.box(-4.4+i*1.5, 17.0, z+2.6, .12, .55, .12, steel)


def canopy(m):
    """Slatted glass canopy over the 17th Street doors, on the survey outline."""
    a, b, y0, y1 = E+.02, 17.25, -2.05, 4.78
    mid = (y0+y1)/2
    white = metal("e2e4e1")
    m.box((a+b)/2, mid, 4.02, b-a, y1-y0, .12, glass("a9bfc4"))
    for y in (y0+.14, y1-.14):
        m.box((a+b)/2, y, 4.14, b-a, .28, .26, white, bottom=False)
    m.box(b-.14, mid, 4.14, .28, y1-y0-.56, .26, white, bottom=False)
    if m.detail:
        for i in range(1, 6):
            m.box((a+b)/2-.14, y0+(y1-y0)*i/6, 4.14, b-a-.28, .3, .16, white, bottom=False)
    # Paving fills the survey footprint left open below the canopy.
    with m.drape():
        m.cap(rectangle((a+b)/2, mid, b-a, y1-y0), .16, pavers("d8d0c6"))
    m.light((a+b)/2, mid, 3.8, 6.5, "ffd6a0")


def build(m):
    outline = [(W, S), (E, S), (E, N), (CX, N), (CX, CY), (W, CY)]
    core = [(W, S+SKIN), (E-SKIN, S+SKIN), (E-SKIN, N), (CX, N), (CX, CY), (W, CY)]
    # Rear walls and the recessed backing behind both street fronts.
    walls = m.walls(core)
    for i, w in enumerate(walls):
        z = BASE if i < 2 else -1.6
        m.quad(w.pt(0, z), w.pt(w.length, z), w.pt(w.length, LEDGE), w.pt(0, LEDGE),
               stone if i < 2 else rear)
    south = m.wall((W, S+SKIN), (E, S+SKIN))
    east = m.wall((E-SKIN, S), (E-SKIN, N))
    # Street fronts: ten bays on L Street, twelve on 17th Street.
    ends = ((south, 10, .8, 1.05, 0), (east, 12, 2.35, 1.95, 1))
    for w, count, first, last, side in ends:
        strips(m, w, BASE, FLOORS, STOREY, count, first, last, side)
        a = 0 if side == 0 else SKIN
        w.box((a+first)/2, BASE, first-a, SKIN, TOP-BASE, stone, SKIN/2, top=False)
        w.box(w.length-last/2, BASE, last, SKIN, TOP-BASE, stone, SKIN/2, top=False)
        w.box((a+w.length)/2, TOP, w.length-a, SKIN, LEDGE-TOP, stone, SKIN/2, top=False)
    shops(m, south, [(.8+5.95*(i+.5), 4.55) for i in range(5)])
    shops(m, east, [(4.3, 3.6), (9.1, 3.7), (13.9, 3.7), (20.08, 5.7),
                    (26.3, 3.7), (31.1, 3.7), (35.9, 3.7)])
    punched(m, walls[2], 2, 6)
    punched(m, walls[3], 3, 4)
    punched(m, walls[4], 4, 3)
    # A blank halo-lit blade marks the corner. Its numerals are left out.
    east.panel(1.25, 11.6, 1.02, 19.2, lit("e9f3ff"), SKIN+.05)
    east.panel(1.25, 11.75, .72, 18.9, metal("466078"), SKIN+.1)

    # Terrace ledge and the recessed top floor.
    top = [(W, S+SET), (E-SET, S+SET), (E-SET, N-SET), (CX, N-SET), (CX, CY), (W, CY)]
    parapet(m, [(W, S), (E, S), (E, N), (CX, N), (CX, N-SET), (E-SET, N-SET),
                (E-SET, S+SET), (W, S+SET)], LEDGE-.12, LEDGE, .22, coping, gravel)
    m.prism(top, LEDGE-.12, ROOF, stone, cap=False)
    parapet(m, top, ROOF-.3, ROOF, .28, coping, gravel)
    for i, count in ((0, 9), (1, 12), (2, 6)):
        w = m.walls(top)[i]
        step = (w.length-1.2)/count
        for k in range(count):
            s = .6+step*(k+.5)
            w.panel(s, LEDGE+.2, step-.7, 2.3, dark, .05)
            paint = lived_in(FLOORS, k, i)
            if paint:
                w.panel(s-step*.19, LEDGE+1.3, step*.32, 1.1, paint, .075)
            if m.detail:
                w.panel(s, LEDGE+.2, .1, 2.3, frame, .1)
                w.panel(s, LEDGE+1.2, step-.7, .08, frame, .1)
    rooftop(m)
    canopy(m)
