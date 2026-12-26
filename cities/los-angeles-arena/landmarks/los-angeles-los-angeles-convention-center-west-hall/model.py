"""Los Angeles Convention Center West Hall, 1971, on its parking podium.

The frame follows the hall: Pico Boulevard is on the negative Y side. All
plan positions and levels are read from the 2023 federal lidar. Z = 0 is the
street on the west side, 70.7 m. The podium deck is at 4.6 m.
"""
from art import edges, glass, metal, standing_seam, warm

DECK, SILL = 4.6, 5.75                  # podium floor and its solid parapet
WEST, EAST, SOUTH, NORTH = -96.5, 90.4, -69.5, 101.85
LEDGE, PANEL_TOP, WING = 9.65, 15.35, 16.85
BOX, TOP = 19.3, 25.4                   # upper volume that holds the trusses
UW, UE, US, UN = -74.2, 41.4, -73.9, 106.1
ALONG = [-96.35+8.862*k for k in range(22)]      # columns, north and south
ACROSS = [-69.3+8.54*k for k in range(21)]       # columns, east and west

OUTLINE = [(-124.5, -40), (-115.75, -40), (-115.75, -122), (-54, -122), (21, -122),
           (21, -88), (107.5, -88), (109.5, 120.5), (21, 120.5), (21, 165),
           (-54, 165), (-54, 154.5), (-115.75, 154.5), (-115.75, 90), (-124.5, 90),
           (-124.5, 24.5), (-116, 24.5), (-116, 8), (-124.5, 8)]
OPEN = {0, 3, 9, 13, 16}                # heads of stairs and ramps
WELLS = [(-32, 120.5, -.5, 133.7), (-32, -101, -.5, -88)]

PLACE = dict(
    name="Los Angeles Convention Center West Hall",
    at=[-118.2697, 34.043],
    angle=-28.5,
    group="attraction",
    view=[-12, -6, 6, 17.3, 56, 66],
    detail=120,
    replace=[[(-124.5, -95), (-115.75, -95), (-115.75, -122), (-54, -122), (-54, -131), (21, -131),
              (21, -88), (107.5, -88), (109.5, 120.5), (21, 120.5), (21, 170),
              (-54, 170), (-54, 154.5), (-115.75, 154.5), (-115.75, 127), (-124.5, 127)]],
)

WHITE = "e9e9e4"
SHADE = "c9ccce"
SKY = "7899bf"                          # smooth upper enamel panels
RIB = standing_seam("4c648d")           # corrugated panels and doors
SEAM = "31445f"
CROWN = "6886ab"
CONCRETE = "bdbbb4"
FASCIA = "d9d6cc"
VOID = "2b3036"
ROOF = "d9d8d2"
JOINT = "b9bab6"
DARK = "4b525a"
GREY = metal("a3a9ad")
PLANT = "5f7d4a"
PANE = glass("4d7f86")
LAMP = warm("f2ead6")
LOBBY = warm("8fa7a2")


def roof(x):
    """Shallow cross fall between two valleys and the central ridge."""
    line = [(-74.2, 24.84), (-63, 24.3), (-17, 25.35), (27, 24.27), (41.4, 24.82)]
    for (a, p), (b, q) in zip(line, line[1:]):
        if x <= b:
            return p+(q-p)*(x-a)/(b-a)


def flat(m, x0, y0, x1, y1, z, tint):
    m.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), tint)


def block(m, x0, y0, x1, y1, z, top, tint, cap=None, bottom=False):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, tint, top=cap, bottom=bottom)


def coping(m, ring, z, top, width, tint=WHITE):
    """Top and inner face of a parapet whose outer face is already drawn."""
    for a, b in edges(ring):
        w = m.wall(a, b)
        # Butt the runs on X against the full-length runs on Y.
        cut = width if abs(b[0]-a[0]) > abs(b[1]-a[1]) else 0
        L = w.length
        m.quad(w.pt(cut, top), w.pt(L-cut, top), w.pt(L-cut, top, -width), w.pt(cut, top, -width), tint)
        m.quad(w.pt(L-width, z, -width), w.pt(width, z, -width),
               w.pt(width, top, -width), w.pt(L-width, top, -width), SHADE)


def podium(m):
    holes = [[(a, b), (a, d), (c, d), (c, b)] for a, b, c, d in WELLS]
    m.cap(OUTLINE, DECK, CONCRETE, holes)
    n = len(OUTLINE)
    for i, (a, b) in enumerate(edges(OUTLINE)):
        if i in OPEN:
            continue
        w = m.wall(a, b)
        L = w.length

        def hollow(p, q, r):            # a reentrant corner of the outline
            return (q[0]-p[0])*(r[1]-q[1])-(q[1]-p[1])*(r[0]-q[0]) < 0
        # The recess turns every corner with the wall and dies into the stairs.
        s = -2.2 if hollow(OUTLINE[i-1], a, b) else 0 if (i-1) % n in OPEN else 2.2
        e = L+2.2 if hollow(a, b, OUTLINE[(i+2) % n]) else L if (i+1) % n in OPEN else L-2.2
        m.quad(w.pt(s, 0, -2.2), w.pt(e, 0, -2.2), w.pt(e, 2.9, -2.2), w.pt(s, 2.9, -2.2), VOID)
        m.quad(w.pt(0, 2.9), w.pt(L, 2.9), w.pt(L, SILL), w.pt(0, SILL), FASCIA)
        m.quad(w.pt(0, SILL), w.pt(L, SILL), w.pt(L, SILL, -.35), w.pt(0, SILL, -.35), WHITE)
        m.quad(w.pt(L, DECK, -.35), w.pt(0, DECK, -.35), w.pt(0, SILL, -.35), w.pt(L, SILL, -.35), SHADE)
        if L > 12:
            count = max(2, round(L/17.7 if m.detail else L/35))
            for k in range(count):
                w.box(L*(k+.5)/count, 0, .9, .9, 2.9, FASCIA, -.6, False)
    for a, b, c, d in WELLS:
        ring = [(a, b), (c, b), (c, d), (a, d)]
        flat(m, a, b, c, d, .06, "a98f7e")
        for p, q in edges(ring):        # faces look into the well
            w = m.wall(q, p)
            m.quad(w.pt(0, .06), w.pt(w.length, .06), w.pt(w.length, SILL), w.pt(0, SILL), FASCIA)
            m.quad(w.pt(0, SILL), w.pt(w.length, SILL), w.pt(w.length, SILL, -.35), w.pt(0, SILL, -.35), WHITE)
            m.quad(w.pt(w.length, DECK, -.35), w.pt(0, DECK, -.35),
                   w.pt(0, SILL, -.35), w.pt(w.length, SILL, -.35), SHADE)
        # Escalators down to the parking level, with a planted end each side.
        for x in (-28, -4.5):
            block(m, x-3.2, b+1, x+3.2, d-1, .06, .7, CONCRETE, PLANT)
            m.tree(x, (b+d)/2, .7, 9.3, "jacaranda")
        lo, hi = (b, d) if b > 0 else (d, b)
        for x in (-18, -16.2):
            y = lo+(hi-lo)*.82
            ends = [(x-.7, lo), (x+.7, lo), (x+.7, y), (x-.7, y)]
            z = [DECK, DECK, .1, .1]
            pts = [(*p, h) for p, h in zip(ends, z)]
            m.quad(*(pts if b > 0 else pts[::-1]), GREY)


def flight(m, a, b, z, run, steps):
    """Stairs falling outward from the edge A-B."""
    w = m.wall(a, b)
    L = w.length
    if not m.detail:
        m.quad(w.pt(0, 0, run), w.pt(L, 0, run), w.pt(L, z), w.pt(0, z), CONCRETE)
    else:
        first = z*(1-.5/steps)
        m.quad(w.pt(0, first), w.pt(L, first), w.pt(L, z), w.pt(0, z), FASCIA)
        for k in range(steps):
            t, r = run*k/steps, run*(k+1)/steps
            top = z*(1-(k+.5)/steps)
            low = z*(1-(k+1.5)/steps) if k < steps-1 else 0
            m.quad(w.pt(0, top, r), w.pt(L, top, r), w.pt(L, top, t), w.pt(0, top, t), CONCRETE)
            m.quad(w.pt(0, low, r), w.pt(L, low, r), w.pt(L, top, r), w.pt(0, top, r), FASCIA)
    for s in (0, L):                    # stringers close both ends
        w2 = [w.pt(s, 0), w.pt(s, 0, run), w.pt(s, z)]
        m.tri(*(w2 if s == 0 else w2[::-1]), FASCIA)


def approaches(m):
    # Pico Boulevard: stairs between planted terraces.
    for a, b in ((-54, -31), (-21.5, -11), (-.5, 21)):
        flight(m, (a, -122), (b, -122), DECK, 9, 12)
    for a, b in ((-31, -21.5), (-11, -.5)):
        for k in range(4):
            block(m, a, -124.6-2.8*k, b, -121.8-2.8*k, 0, 4.35-1.02*k, FASCIA, PLANT)
    flight(m, (21, 165), (-54, 165), DECK, 5, 12)
    flight(m, (-116, 24.5), (-116, 8), DECK, 7, 12)
    # Vehicle ramps climb from both ends of LA Live Way.
    for y0, y1 in ((-95, -40), (127, 90)):
        a, b = (-124.5, y0, 0), (-115.75, y0, 0)
        c, d = (-115.75, y1, DECK), (-124.5, y1, DECK)
        m.quad(*((a, b, c, d) if y0 < y1 else (d, c, b, a)), "9b9c99")
        p, q = ((-124.5, max(y0, y1)), (-124.5, min(y0, y1)))
        z = (DECK, 0) if y0 < 0 else (0, DECK)
        rise = [h+1.15 for h in z]
        m.quad((*p, 0), (*q, 0), (*q, rise[1]), (*p, rise[0]), FASCIA)
        r, s = (-124.15, p[1]), (-124.15, q[1])
        m.quad((*s, 0), (*r, 0), (*r, rise[0]), (*s, rise[1]), SHADE)
        m.quad((*p, rise[0]), (*q, rise[1]), (*s, rise[1]), (*r, rise[0]), WHITE)
        end = min((-124.5, -124.15)), max((-124.5, -124.15))
        y, h = (y0, 1.15)
        face = [(end[0], y, 0), (end[1], y, 0), (end[1], y, h), (end[0], y, h)]
        m.quad(*(face if y0 < y1 else face[::-1]), WHITE)


def facade(m, a, b, columns, doors=(), skip=()):
    """One side of the lower hall. `columns` are distances along the wall."""
    w = m.wall(a, b)
    L = w.length
    w.panel(L/2, DECK, L, WING-DECK, WHITE, 0)
    for i, (s, e) in enumerate(zip(columns, columns[1:])):
        if i in skip:
            continue
        c, wide = (s+e)/2, e-s-1.1
        w.panel(c, DECK, wide, 4.2, RIB, .05)
        if m.detail:
            w.box(c, 10.45, wide, .3, 4.8, SKY, .15, False)
            w.panel(c, 10.1, wide, .35, SEAM, .05)
            w.panel(c, 15.55, .1, 1.2, SHADE, .05)
            if i in doors:              # small square vision panels in the doors
                for k in range(6):
                    w.panel(c+(k-2.5)*1.05, 6.3, .28, .28, WHITE, .09)
        else:
            w.panel(c, 10.2, wide, 5.05, SKY, .1)
    for i, s in enumerate(columns):
        if i and i-1 in skip and i in skip:
            continue
        s = min(max(s, .5), L-.5)
        if m.detail:
            for d in (-.33, .33):       # twin pilasters with a dark joint
                w.box(s+d, DECK, .5, .5, WING-DECK+.12, WHITE, .25)
        else:
            w.panel(s, DECK, 1.15, WING-DECK, WHITE, .4)
    # The ledge runs past the glazed link and the freight door.
    runs, start = [], 0
    for i in range(len(columns)-1):
        if i in skip:
            if i-1 not in skip:
                runs.append((start, columns[i]))
            start = columns[i+1]
    runs.append((start, L))
    for s, e in runs:
        if e-s > 1:
            w.box((s+e)/2, 8.85, e-s, .4, LEDGE-8.85, WHITE, .2)
    return w


def hall(m):
    ring = [(WEST, SOUTH), (EAST, SOUTH), (EAST, NORTH), (WEST, NORTH)]
    x, y = [v-WEST for v in ALONG], [v-SOUTH for v in ACROSS]
    under = range(5, 13)
    facade(m, ring[0], ring[1], x, {0, 1, 19, 20, *under})
    facade(m, ring[1], ring[2], y, {1, 2, 14, 16}, {8, 9, 10, 11})
    n = NORTH-SOUTH
    facade(m, ring[2], ring[3], [EAST-v for v in ALONG[::-1]], {0, 1, 19, 20, *range(8, 16)}, {4})
    west = facade(m, ring[3], ring[0], [NORTH-v for v in ACROSS[::-1]], {4, 5, 6, 13, 14, 15}, {8, 9, 10, 11})
    # Central freight door, taller than the ledge, under its own hood.
    c = NORTH-16.2
    west.panel(c, DECK, 33.2, 7.9, RIB, .06)
    west.box(c, 12.6, 34.9, 1.4, .45, WHITE, .7)
    if m.detail:
        for k in range(-2, 3):
            west.panel(c+k*6.6, DECK, .16, 7.9, SEAM, .1)
    # Low wings beside the taller middle.
    z = 16.55
    flat(m, WEST+.4, SOUTH+.4, UW+1.2, NORTH-.4, z, ROOF)
    flat(m, UE-1.2, SOUTH+.4, EAST-.4, NORTH-.4, z, ROOF)
    coping(m, ring, z, WING, .4)
    m.sides([(UW+1.2, SOUTH+.4), (UE-1.2, SOUTH+.4), (UE-1.2, NORTH-.4), (UW+1.2, NORTH-.4)], z,
            [(UW+1.2, SOUTH+.4), (UE-1.2, SOUTH+.4), (UE-1.2, NORTH-.4), (UW+1.2, NORTH-.4)], BOX, SHADE)
    # Louvred plant wells in the southwest corner of the low roof.
    for y0, y1 in ((-43.3, -39.3), (-52, -48), (-60.7, -56.7), (-69, -65)):
        flat(m, -95, y0, -87.3, y1, z+.05, DARK)
        for v in (y0, y1):
            m.box(-91.15, v, z, 7.9, .4, 1, GREY, bottom=False)
    for v in (-42.6, -55.2, -66.7):
        m.box(-77.6, v, z, 3, 2.3, 1.15, GREY, bottom=False)
    if m.detail:
        for a, b in (((-91.4, -34.6), (-74, -34.6)), ((-91.4, -26.3), (-73.4, -26.3)),
                     ((-88, -30.7), (-75, -30.7)), ((-91.4, -34.6), (-91.4, -24))):
            m.beam((*a, z+.8), (*b, z+.8), .16, GREY, 4)
        for x in (55, 72.5):
            flat(m, x-.1, SOUTH+.8, x+.1, NORTH-.8, z+.02, JOINT)


def crown(m):
    ring = [(UW, US), (UE, US), (UE, UN), (UW, UN)]
    m.prism(ring, BOX, TOP, WHITE, cap=False)
    m.cap(ring[::-1], BOX, SHADE)       # the soffit shows at both ends
    for a, b in edges(ring):
        w = m.wall(a, b)
        L = w.length
        w.panel(L/2, BOX+.45, L-.3, TOP-BOX-.7, CROWN, .05)
        if m.detail:
            n = round(L/2.215)
            for k in range(1, n):
                w.panel(L*k/n, BOX+.45, .13, TOP-BOX-.7, SEAM, .1)
    coping(m, ring, TOP-1.2, TOP, .5)
    # Roof planes with the equipment well left open.
    a, b, c, d = -69, -9, -61, 41
    xs = [UW+.5, a, -63, c, -17, 27, UE-.5]
    for p, q in zip(xs, xs[1:]):
        for s, t in (((US+.5, b), (d, UN-.5)) if a <= p < c else ((US+.5, UN-.5),)):
            m.quad((p, s, roof(p)), (q, s, roof(q)), (q, t, roof(q)), (p, t, roof(p)), ROOF)
    pit = 18.3
    flat(m, a, b, c, d, pit, DARK)
    for p, q in edges([(a, b), (a, d), (c, d), (c, b)]):
        m.quad((*p, pit), (*q, pit), (*q, roof(q[0])), (*p, roof(p[0])), SHADE)
    block(m, a, 15.75, c, 17, pit, 24.2, WHITE)
    for y0, y1, fans in ((32.6, 38.5, 1), (19, 30.4, 2), (2, 13.25, 2)):
        block(m, -67, y0, -63, y1, pit, 23.75, GREY)
        for k in range(fans):
            m.column(-65, y0+(k+.5)*(y1-y0)/fans, 23.75, 1.65, .35, GREY, 12 if m.detail else 6, cap=VOID)
    if m.detail:
        for k in range(1, 7):           # expansion joints on the truss lines
            y = -60.8+25.58*k
            for p, q in ((-60.5, -17), (-17, 27)):
                m.quad((p, y-.1, roof(p)+.03), (q, y-.1, roof(q)+.03),
                       (q, y+.1, roof(q)+.03), (p, y+.1, roof(p)+.03), JOINT)
    for y in (-53, -45, -35.6, -19.5, -16.3, -8, 1.8, 14.5, 17.6, 31.7, 40, 48.5, 51.5,
              59.5, 65.4, 68.6, 77, 83, 86):
        m.box(30, y, 24.2, 2.5, 2.2, 1.1, GREY, top=WHITE, bottom=False)
    # White truss ends: two on each short side, seven on each long side.
    for x in (-60.9, 27.7):
        block(m, x-1.3, UN, x+1.3, UN+2.5, 18.5, 26.6, WHITE, bottom=True)
        block(m, x-1.3, US-2.5, x+1.3, US, 18.5, 26.6, WHITE, bottom=True)
        for s, t in ((UN-3, UN), (US, US+3)):
            block(m, x-1.3, s, x+1.3, t, 24.2, 26.6, WHITE)
    for k in range(7):
        y = -60.8+25.58*k
        block(m, UE, y-.9, UE+1.8, y+.9, 16.55, TOP+.05, WHITE)
        block(m, UW-1.8, y-.9, UW, y+.9, 16.55, TOP+.05, WHITE)


def canopies(m):
    for side in (-1, 1):
        wall, rim = (NORTH, 110.7) if side > 0 else (SOUTH, -78.6)
        lo, hi = sorted((wall, rim))
        block(m, -54.9, lo, 20.2, hi, 9.2, 9.65, CROWN, "8b99a8", bottom=True)
        for x in ALONG[5:14]:
            post = rim-side*1.2
            m.box(x, post, DECK, .55, .55, 4.2, WHITE, bottom=False, top=False)
            block(m, x-.35, *sorted((wall, rim+side*.5))[:1], x+.35, sorted((wall, rim+side*.5))[1],
                  8.65, 9.3, WHITE, bottom=True)
        for x in (ALONG[6]+4.4, ALONG[9]+4.4, ALONG[12]-4.4):
            m.box(x, wall+side*4.5, 9.1, 2.2, .5, .09, LAMP, top=False)
            m.light(x, wall+side*5, DECK+.4, 5, "ffdcae")
    # Glazed doors below the shorter canopy near the northeast corner.
    block(m, 41.1, NORTH, 54.7, 109.4, 9, 9.45, CROWN, "8b99a8", bottom=True)
    for x in (42.1, 53.7):
        m.box(x, 108.4, DECK, .5, .5, 4.4, WHITE, bottom=False, top=False)
    w = m.wall((EAST, NORTH), (WEST, NORTH))
    s = EAST-(ALONG[16]+ALONG[17])/2
    w.panel(s, DECK, 7.7, 4.2, glass("3c5257"), .05)
    w.box(s, 10.45, 7.7, .3, 4.8, SKY, .15, False)
    for k in (-1, 1):
        w.panel(s+k*1.9, DECK+.1, 1.7, 2.5, LOBBY, .08)
    if m.detail:
        for k in range(-2, 3):
            w.panel(s+k*1.9, DECK, .14, 4.2, WHITE, .11)
        w.panel(s, DECK+2.6, 7.7, .16, WHITE, .11)
    m.light(47.9, 106, DECK+.4, 4.8, "ffdcae")


def link(m):
    """Glazed connection toward the 1993 lobby. The lobby itself is a neighbor."""
    ring = [(EAST, .6), (97.9, 6.8), (97.9, 26.3), (EAST, 32.8)]
    m.cap(ring, 15.4, SHADE)
    for i, (a, b) in enumerate(zip(ring, ring[1:])):
        w = m.wall(a, b)
        L, n = w.length, max(3, round(w.length/3.2))
        w.panel(L/2, DECK, L, 10.8, PANE, 0)
        w.panel(L/2, 14.9, L, .5, WHITE, .04)
        for k in range(n):
            if (k*2+i) % 3 == 0:
                w.panel((k+.5)*L/n, DECK+.2, L/n*.8, 2.5, LOBBY, .04)
        if m.detail:
            for k in range(n+1):
                w.panel(min(max(L*k/n, .08), L-.08), DECK, .15, 10.4, WHITE, .07)
            for z in (7.6, 10.1, 12.5):
                w.panel(L/2, z, L, .13, WHITE, .07)


def grounds(m):
    # Service annex on the southwest corner of the deck.
    for x0, y0, x1, y1 in ((-112.5, -118.7, -95, -87.5), (-95, -118.7, -73.75, -103)):
        block(m, x0, y0, x1, y1, DECK, 8.85, FASCIA, "d5d3cc")
    # Podium lights with four rectangular globes.
    for x, y in ((-52, 160), (19, 160), (-52, 117), (19, 117), (-52, -84), (19, -84),
                 (-52, -118), (19, -118), (-113, 60), (-113, -30), (104, 100), (104, 55), (104, -50)):
        m.beam((x, y, DECK), (x, y, 9.3), .11, WHITE, 4)
        for u, v in ((-.42, 0), (.42, 0), (0, -.42), (0, .42)) if m.detail else ((0, 0),):
            k = .4 if m.detail else 1.1
            m.box(x+u, y+v, 8.5, k, k, 1.05, LAMP)
        m.light(x, y, 8.6, 10, "ffe0b0")


def build(m):
    podium(m)
    approaches(m)
    hall(m)
    crown(m)
    canopies(m)
    link(m)
    grounds(m)
