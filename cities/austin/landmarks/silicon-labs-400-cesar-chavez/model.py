"""400 West Cesar Chavez, the western lakefront twin beside City Hall."""
from art import ashlar, curtain, edges, glass, metal, pavers, window

# Elevations are NAVD88 lidar levels less the 141.63 m map grade at the anchor.
PLACE = dict(name="400 West Cesar Chavez", at=[-97.7483903, 30.2650138], angle=-17.9,
             group="building", view=[0, -10, 9, 18.15, 55, 8], detail=60,
             replace=[[-2, 0, 24, 24]], anchor=[0, -3, 31])

BASE, CANOPY, ROOF, RIM, DECK = -3.4, 20.65, 25.2, 26.4, 22.6
P = "pier"
RING = [(-41.1, -45.1), (-12.8, -45.1), (-12.8, -26.9), (13.9, -26.9), (13.9, -45.1),
        (42.4, -45.1), (42.4, 7.9), (30.3, 7.9), (30.3, 39.2), (-41.1, 39.2)]
# Bays along each wall. Numbers are glass widths, scaled to fit between piers.
WING = [2.6, P, 4.4, P, 7.4, P, 4.4, P, 2.6]
COURT = [2.2, P, 4.4, P, 4.4, P, 2.2]
BAYS = [WING, COURT, [2, P, 4.5, P, 4.5, P, 4.5, P, 2], COURT, WING,
        [2.6, P] + [4.7, P]*7 + [2.6],
        [2.6, P, 5, P, 1],
        [2, P, 4.6, P, 4.6, P, 4.6, "corner"],
        ["corner", "louver", P] + [4.7, P]*9 + [2.6],
        [2.6, P] + [4.5, P]*12 + [2.6]]
FIXED = {P: 1.9, "corner": 6.6, "louver": 1.5}
GARAGE_Y = 2.5


def offset(ring, d):
    """Mitred offset of a right-angled counterclockwise ring. Positive is out."""
    out = []
    for i, (x, y) in enumerate(ring):
        nx = ny = 0
        for a, b in ((ring[i-1], (x, y)), ((x, y), ring[(i+1) % len(ring)])):
            dx, dy = b[0]-a[0], b[1]-a[1]
            size = abs(dx)+abs(dy)
            nx += dy/size
            ny -= dx/size
        out.append((x+nx*d, y+ny*d))
    return out


def segments(w, bays):
    fixed = sum(FIXED.get(b, 0) for b in bays)
    k = (w.length-fixed)/sum(b for b in bays if b not in FIXED)
    s = 0
    for b in bays:
        size = FIXED[b] if b in FIXED else b*k
        yield b, s+size/2, size
        s += size


def facade(m, side, w, bays, paint):
    stone, buff, crown, rooms, dark, band, frame, bronze, louver = paint
    # Office glass has irregular room lights. The parking levels stay dark.
    if side in (7, 8):
        runs = [(0, w.length, dark)]
    elif side == 9:
        cut = RING[9][1]-GARAGE_Y
        runs = [(0, cut, dark), (cut, w.length, rooms)]
    else:
        runs = [(0, w.length, rooms)]
    for a, b, tint in runs:
        w.panel((a+b)/2, BASE, b-a, CANOPY-BASE, tint, 0)
    w.panel(w.length/2, CANOPY, w.length, RIM-CANOPY, crown, 0)

    for i, (kind, s, size) in enumerate(segments(w, bays)):
        parking = side in (7, 8) or side == 9 and s < RING[9][1]-GARAGE_Y
        if kind in (P, "corner"):
            if m.detail:
                w.box(s, BASE, size, .8, 21.35-BASE, stone, .02)
                # A few paler and rustier sandstone courses in each pier.
                for j in range(round(size*2.7)):
                    q = (7*i+5*j+3*side) % 11
                    z = -.6+((j*37+i*13+side*5) % 34)*.62
                    width = .62 if q % 2 else .94
                    x = s+((q/10)-.5)*(size-width)
                    w.panel(x, z, width, .58, ("bd9459", "d9bc88", "c49d63")[q % 3], .455)
            else:
                w.panel(s, BASE, size, 21.35-BASE, stone, .42)
            continue
        if kind == "louver":
            w.panel(s, BASE, size, CANOPY-BASE, louver, .12)
            continue
        # Two limestone belts below a three-storey sheet of glass.
        for z, h in ((2.75, 1.4), (7.05, 1.35)):
            if m.detail:
                w.box(s, z, size, .6, h, buff, .02)
            else:
                w.panel(s, z, size, h, buff, .32)
        # Retail rooms along Second Street, in the same places at both scales.
        if side == 8 and i % 6 in (1, 3):
            w.panel(s-size*.2, 1.15, size*.42, 1.35, window("d6a464"), .07)
        if not m.detail:
            continue
        for z in (12.0, 16.35):
            w.panel(s, z, size, .85, band, .05)
        if size > 3:
            n = 3 if size > 6.5 else 1
            for k in range(1, n+1):
                x = s-size/2+size*k/(n+1)
                w.panel(x, 8.4, .26 if n == 1 else .13, CANOPY-8.4, frame, .10)
                w.panel(x, 4.15, .26 if n == 1 else .13, 2.9, frame, .10)
                w.panel(x, -1.8, .3, 4.55, metal("b9bdbb"), .12)
            w.panel(s, 21.15, size, 2.35, dark if parking else rooms, .05)
            w.panel(s, 21.15, .11, 2.35, frame, .09)
        # Slim vertical edges where glass meets stone.
        for x in (s-size/2+.05, s+size/2-.05):
            w.panel(x, 8.4, .1, CANOPY-8.4, metal("91a2a5"), .08)
    if m.detail:
        w.panel(w.length/2, 23.62, w.length, .09, frame, .07)
        n = max(2, round(w.length/2.6))
        for k in range(1, n):
            w.panel(w.length*k/n, 23.7, .07, RIM-23.7, frame, .06)


def canopy(m, bronze, steel):
    inner, outer = offset(RING, .62), offset(RING, 2.1)
    for (a, b), (c, d) in zip(edges(inner), edges(outer)):
        lo, hi = CANOPY-.24, CANOPY+.02
        m.quad((*c, hi), (*d, hi), (*b, hi), (*a, hi), bronze)
        m.quad((*a, lo), (*b, lo), (*d, lo), (*c, lo), bronze)
        m.quad((*c, lo), (*d, lo), (*d, hi), (*c, hi), bronze)
        if m.detail:
            m.quad((*b, lo), (*a, lo), (*a, hi), (*b, hi), bronze)
    if not m.detail:
        return
    for w, bays in zip(m.walls(RING), BAYS):
        for kind, s, size in segments(w, bays):
            if kind in (P, "corner"):
                for x in (s-.5, s+.5):
                    m.beam(w.pt(x, 21.15, .3), w.pt(x, CANOPY+.03, 1.5), .075, steel, 4)


def deck(m):
    """Rooftop parking. A sloping tray climbs east beside the penthouse."""
    concrete = "b9ae9b"
    wall = "c9c0ad"
    a, b, c, d = -38.4, 27.9, 1.6, 36.8
    hole = [(a, c), (b, c), (b, d), (a, d)]
    m.cap(hole, DECK, concrete)
    for p, q in edges(hole):
        m.quad((*q, DECK), (*p, DECK), (*p, ROOF), (*q, ROOF), wall)
    # Stair and service enclosures at the two eastern corners.
    for x, y, w, h in ((25.4, 34.45, 4.96, 4.66), (24.9, 4, 5.96, 4.76)):
        m.box(x, y, DECK, w, h, ROOF-DECK+.06, wall, top="d8d1c2", bottom=False)
        m.column(x+.3, y, ROOF+.06, 1.55, .5, metal("d5d6d0"), 16 if m.detail else 8,
                 cap="474b4a")
    # The tray's levels come from roof returns along its length.
    x0, x1, y0, y1 = -33, 17.3, 1.75, 21.4
    z0, z1 = DECK+.06, 25.25
    m.quad((x0, y0, z0), (x1, y0, z1), (x1, y1, z1), (x0, y1, z0), "c4b9a5")
    m.quad((x0, y1+.25, DECK), (x0, y1+.25, z0+.9), (x1, y1+.25, z1+.9), (x1, y1+.25, DECK), wall)
    m.quad((x0, y1, z0), (x1, y1, z1), (x1, y1, z1+.9), (x0, y1, z0+.9), wall)
    m.quad((x0, y1, z0+.9), (x1, y1, z1+.9), (x1, y1+.25, z1+.9), (x0, y1+.25, z0+.9), "ddd6c7")
    m.box(x1+.13, (y0+y1+.25)/2, DECK, .26, y1+.25-y0, RIM-DECK, wall, bottom=False)
    if not m.detail:
        return

    def level(x):
        return z0+(z1-z0)*(x-x0)/(x1-x0)
    white = "e6e2d6"
    for i in range(22):
        x = -36+i*2.7
        for low, high in ((31.6, 36.5), (22.1, 26.4)):
            if x < 22 or low < 30:
                m.quad((x, low, DECK+.05), (x+.12, low, DECK+.05),
                       (x+.12, high, DECK+.05), (x, high, DECK+.05), white)
    for i in range(17):
        x = -29.5+i*2.75
        for low, high in ((2.3, 7.1), (16.3, 21.1)):
            u, v = level(x)+.05, level(x+.12)+.05
            m.quad((x, low, u), (x+.12, low, v), (x+.12, high, v), (x, high, u), white)
    # A light, illustrative scatter of parked cars.
    colors = ("dedfdd", "596066", "7e2f2b", "a9adad", "30414f")
    for k, (i, y) in enumerate(((1, 34), (2, 34), (5, 34), (9, 34), (10, 34), (15, 34),
                                (4, 24.2), (12, 24.2), (13, 24.2), (18, 24.2))):
        x = -36+i*2.7+1.41
        m.box(x, y, DECK+.22, 1.8, 4.3, .68, colors[k % 5])
        m.box(x, y-.2, DECK+.9, 1.55, 2.2, .52, glass("33434b"), top=colors[k % 5], bottom=False)


def courtyard(m, stone, steel):
    """Paved south court, about 1.1 m below the anchor."""
    def z(x, y):
        return -1.02+(y+28)*.026+(x+12)*.012
    a, b, c, d = -12.8, 13.9, -45.1, -26.9
    ring = [(a, c), (b, c), (b, d), (a, d)]
    # Follow the map grade, just above the survey's driveway and walk surfaces.
    with m.drape():
        m.cap(ring, .32, pavers("d3c8b3"))
        m.quad((a, c, -.4), (b, c, -.4), (b, c, .32), (a, c, .32), stone)
    beds = ((-5.5, -35.5, 6.5, 2.6), (7.4, -40, 4.2, 5.2), (4.2, -31.8, 7, 1.8))
    for x, y, w, h in beds:
        m.box(x, y, -2.4, w, h, 2.4+z(x, y)+.55, stone, top="6f8651", bottom=False)
    for x, y in ((-7.4, -35.5), (-3.3, -35.5), (7.4, -41.3), (7.4, -38.4), (4.2, -31.8)):
        m.tree(x, y, z(x, y)+.5, 5.2)
    # Thin entrance awning on the court's west wall.
    w = m.wall(RING[1], RING[2])
    w.box(12.2, 2.05, 6.2, 2.6, .16, steel, 1.75)


def build(m):
    stone = ashlar("cda976")
    buff = "d9c199"
    crown = glass("3f7283")
    rooms = curtain("365f70")
    dark = glass("2d4f5e")
    band = glass("70939b")
    frame = metal("26383f")
    bronze = metal("3f302a")
    steel = metal("a7adab")
    paint = stone, buff, crown, rooms, dark, band, frame, bronze, metal("363b3d")

    for side, (w, bays) in enumerate(zip(m.walls(RING), BAYS)):
        facade(m, side, w, bays, paint)
    canopy(m, bronze, steel)

    # Shallow glass parapet around the gravel roof.
    inner = offset(RING, -.42)
    for (a, b), (c, d) in zip(edges(RING), edges(inner)):
        m.quad((*a, RIM), (*b, RIM), (*d, RIM), (*c, RIM), "8fa0a2")
        m.quad((*d, ROOF), (*c, ROOF), (*c, RIM), (*d, RIM), "aaa08e")
    m.cap(inner, ROOF, "ab9a81", holes=[[(-38.4, 1.6), (27.9, 1.6), (27.9, 36.8), (-38.4, 36.8)]])
    deck(m)
    # Long plain penthouse. Its north wall reaches the parking tray.
    m.box(.35, -3.3, DECK, 37.1, 10, 29.8-DECK, "b5a58d", top="a89880", bottom=False)
    if m.detail:
        ring = [(-18.2, -8.3), (18.9, -8.3), (18.9, 1.7), (-18.2, 1.7)]
        for w in m.walls(ring):
            w.panel(w.length/2, 29.5, w.length, .3, "d0c6b3", .06)
        for x in (-11, -3.5, 5, 12.5):
            m.box(x, -3.4, 29.8, 2.1, 1.7, .5, metal("bfc0b8"), bottom=False)
        for x, y in ((-30, -20), (-27, -36), (28, -22), (33, -4), (-32, -6)):
            m.box(x, y, ROOF, 1.1, 1.1, .45, metal("c4c2b8"), bottom=False)

    # Low roof between the tower and the preserved Schneider store.
    m.box(38, 13, 5.3, 10.5, 5.4, .3, bronze)
    m.box(37.6, 13.1, BASE, 9.4, 4.4, 5.3-BASE, dark, top=False, bottom=False)
    courtyard(m, "cbb68f", steel)
