"""A dark faceted slab in a pale folded frame, stepping out over its neighbour."""
from art import clear_glass, glass, leaf, rectangle, warm, window

PLACE = dict(name="55 Willoughby Street", at=[-73.98686874, 40.6923964], angle=-1.900,
             group="tower", order=145, detail=64, view=[2.7, 0, 74, 17.62, 58, -27],
             anchor=[2.7, 3, 143.6], replace=[[0.0, 0.0, 9, 9]])

# Lot from the survey. The upper floors add the published 18 ft (5.49 m) overhang.
W, E, OVER = -15.9, 15.9, 21.39
STREET, FRONT, BACK, REAR = -10, -5, 11.1, 20
DECK, BASE, ROOF, TOP = 5.6, 9.9, 135.03, 142.95
FLOOR = 3.046                      # 39 equal storeys between the podium and crown
BAY = (OVER-W)/10
SPLIT = W+6*BAY                    # dark bays meet the pale shaft
BEAM, CROWN = BASE+11*FLOOR, BASE+39*FLOOR

INK, SEAM, FACET = "666d81", "7a8195", "7b8297"
PALE, SHADE, JOINT = "dcd7cf", "cfcac2", "b9b4ad"
PANE = glass("3b5a66")
LAMPS = (window("4c6266"), warm("48605f"), warm("506468"))


def lamp(i, j, k):
    """Occupied rooms, scattered identically in both meshes. None is dark."""
    n = (i*73856093 ^ (j+7)*19349663 ^ (k+3)*83492791) & 0xffffffff
    n = ((n ^ n >> 13)*1274126177) & 0xffffffff
    n ^= n >> 16
    return LAMPS[n//100 % 3] if n % 100 < 21 else None


def grid(m, w, z, rows, bays, start, key, mirror=False, first=0):
    """Dark window bays. The pilaster facets turn over on every floor."""
    top = z+rows*FLOOR
    size = BAY*.63
    at = lambda s: w.length-s if mirror else s
    if not m.detail:
        for i in range(bays):
            w.panel(at(start+(i+.5)*BAY), z+.3, size, top-z-.4, PANE, .05)
    for j in range(rows):
        floor, b = first+j, z+j*FLOOR
        for i in range(bays):
            s = at(start+(i+.5)*BAY)
            light = lamp(i, floor, key)
            if m.detail or light:
                w.panel(s, b+.36, size, FLOOR-.42, light or PANE, .05 if m.detail else .1)
            if m.detail:
                w.panel(s+(.42 if floor % 2 else -.42), b+.36, .11, FLOOR-.42, "4a5162", .1)
        if not m.detail:
            continue
        for i in range(bays+1):
            a = start+i*BAY-BAY*.185
            c = a+BAY*.37
            a, c = max(a, start), min(c, start+bays*BAY)
            a, c = sorted((at(a), at(c)))
            p, q = (.34, .1) if (i+floor) % 2 else (.1, .34)
            m.quad(w.pt(a, b+.34, p), w.pt(c, b+.34, q), w.pt(c, b+FLOOR, q),
                   w.pt(a, b+FLOOR, p), FACET if p > q else INK)
        c = at(start+bays*BAY/2)
        w.box(c, b, bays*BAY, .4, .36, SEAM, .17)


def slits(m, w, z, height, count, start, step, width=1, shift=0, key=None, floor=0):
    """Narrow openings in the pale cladding."""
    for i in range(count):
        light = None if key is None else lamp(i, floor, key)
        w.panel(start+(i+.5)*step+shift, z, width, height, light or PANE, .07)


def cladding(m, w, z, top):
    """Alternating panel tones and floor joints on the solid end walls."""
    if not m.detail:
        return
    n = round(w.length/1.35)
    for i in range(0, n, 2):
        w.panel((i+.5)*w.length/n, z, w.length/n, top-z, SHADE, .03)
    for j in range(1, round((top-z)/FLOOR)):
        w.panel(w.length/2, z+j*FLOOR, w.length, .09, JOINT, .05)


def podium(m):
    m.prism(rectangle(0, (STREET+REAR)/2, E-W, REAR-STREET), -3.4, DECK, "777a83", "b5b4b0")
    w = m.wall((W, STREET), (E, STREET))
    # Separate shopfronts, a slatted service wall and the recessed lobby.
    for s, width, shop in ((3.6, 5.4, warm("6d6a60")), (18.1, 3.5, warm("6d6a60")),
                           (25.3, 8.6, warm("7a7263"))):
        w.panel(s, .25, width, 4.35, shop, .06)
        if m.detail:
            n = round(width/1.75)
            for i in range(n+1):
                w.panel(s+(i/n-.5)*width, .25, .13, 4.35, SEAM, .12)
            w.panel(s, 3.25, width, .13, SEAM, .13)
    if m.detail:
        for i in range(19):
            w.box(7+i*.5, 0, .2, .22, 4.8, SEAM, .1)
        w.box(25.3, 3.05, 4.2, 1.5, .22, INK, .7)
        for i in (-2.6, 2.6):
            m.light(*w.xy(25.3+i, .8), 3.7, 2.8, "ffd09a")
    # The pale screen stands clear of the tower, with a planted deck behind.
    y = STREET+.35
    m.box(0, y, 4.95, E-W, 1, 1.95, PALE)
    m.box(0, y, 9.4, E-W, 1, 1.3, PALE)
    step = (E-W)/9
    for i in range(10):
        x = min(E-.6, max(W+.6, W+i*step))
        m.box(x, y, 6.9, 1.2, .9, 2.5, PALE if i % 2 else SHADE, top=False, bottom=False)
    if m.detail:
        for i in range(9):
            m.box(W+(i+.5)*step, y+.5, 6.5, step-1.3, .6, .85, leaf("6f8f5d"))


def tower(m):
    m.sides(rectangle(0, (FRONT+BACK)/2, E-W, BACK-FRONT), DECK,
            rectangle(0, (FRONT+BACK)/2, E-W, BACK-FRONT), BEAM, PALE)
    upper = rectangle((W+OVER)/2, (FRONT+BACK)/2, OVER-W, BACK-FRONT)
    m.sides(upper, BEAM, upper, ROOF, PALE)
    m.quad((E, BACK, BEAM), (OVER, BACK, BEAM), (OVER, FRONT, BEAM), (E, FRONT, BEAM), "a5a29d")
    south, east, north, west = m.walls(upper)
    for key, w, mirror in ((1, south, False), (2, north, True)):
        at = lambda s: w.length-s if mirror else s
        # One dark backing for each part of the L-shaped window field.
        w.panel(at(3*BAY), DECK, 6*BAY, CROWN-DECK, INK, .02)
        w.panel(at(8*BAY), BEAM+FLOOR+.15, 4*BAY, CROWN-BEAM-FLOOR-.15, INK, .02)
        grid(m, w, BASE, 12, 6, 0, key, mirror)
        grid(m, w, BEAM+FLOOR, 27, 10, 0, key, mirror, 12)
        # Folded transfer beam and the pale shaft beneath it.
        span = OVER-SPLIT
        w.box(at(6*BAY+span/2), BEAM-.1, span, .55, FLOOR+.35, PALE, .2)
        if m.detail:
            for i in range(0, 12, 2):
                w.panel(at(6*BAY+(i+.5)*span/12), BEAM+.05, span/12, FLOOR, SHADE, .5)
        step = (E-SPLIT)/4
        for j in range(11):
            shift = .3 if j % 2 else -.3
            a = w.length-6*BAY-4*step if mirror else 6*BAY
            slits(m, w, BASE+j*FLOOR+.42, 2.3, 4, a, step, 1, shift, key+4, j)
            if m.detail:
                w.panel(at(6*BAY+2*step), BASE+j*FLOOR, 4*step, .09, JOINT, .05)
        for s in (.27, .73):
            w.panel(at(6*BAY+4*step*s), DECK+.3, 2.9, 3.5, PANE, .07)
        # Tall amenity windows in the crown.
        for i in range(10):
            s = at((i+.5)*BAY)
            w.panel(s, CROWN+.75, BAY*.62, 4.35, lamp(i, 41, key+8) or PANE, .08)
            if m.detail:
                w.panel(s-.35, CROWN+.75, .1, 4.35, SEAM, .12)
        if m.detail:
            w.box(w.length/2, CROWN, w.length, .3, .3, PALE, .12)
    for w in (east, west):
        low = BEAM if w is east else DECK
        cladding(m, w, low, CROWN)
        step = w.length/4
        for z, h in ((BEAM+.45, 2.35), (BASE+23*FLOOR+.2, 2.65), (CROWN+.75, 4.35)):
            slits(m, w, z, h, 4, 0, step, 1.05)
    flank = m.wall((E, FRONT), (E, BACK))
    cladding(m, flank, DECK, BEAM)


def terrace(m):
    """Six projecting bays with a planted terrace four floors above the podium."""
    front, top = FRONT-2.4, BASE+4*FLOOR+.25
    m.prism([(W, front), (SPLIT, front), (SPLIT, FRONT), (W, FRONT)], DECK, top, INK, "a9a8a4")
    w = m.wall((W, front), (SPLIT, front))
    for i in range(6):
        w.panel((i+.5)*BAY, DECK+.5, BAY*.63, 3.5, PANE, .05)
    grid(m, w, BASE, 4, 6, 0, 3)
    w.box(w.length/2, top-.3, w.length, .4, .5, SEAM, .1)
    if m.detail:
        w.panel(w.length/2, top+.2, w.length, .95, clear_glass("a9c6cc"), -.05)
        for x, r in ((-14.6, .8), (-9.4, .65), (-1.7, .9), (5.3, .7)):
            m.box(x, front+1.1, top, 1.5, .8, .5, SHADE)
            m.ellipsoid(x, front+1.1, top+1.15, r, .7, .85, leaf("749457"), 7, 4)


def roof(m):
    outer = rectangle((W+OVER)/2, (FRONT+BACK)/2, OVER-W, BACK-FRONT)
    inner = rectangle((W+OVER)/2, (FRONT+BACK)/2, OVER-W-.8, BACK-FRONT-.8)
    deck = ROOF-1.15
    m.cap(inner, deck, "b7b2a8")
    m.cap(outer, ROOF, PALE, [inner[::-1]])
    m.sides(inner[::-1], deck, inner[::-1], ROOF, SHADE)
    # Elevator bulkhead with a lower penthouse on its east side.
    m.box(-2.6, 6, deck, 12.6, 7.6, TOP-deck, "d3d0ca", top="b9bab8")
    m.box(8.2, 6.4, deck, 9, 6.8, 4.1, PALE, top="a9acad")
    if not m.detail:
        return
    m.edge(rectangle(-2.6, 6, 12.4, 7.4), TOP+.05, .12, SHADE, 4)
    for i in range(7):
        m.box(4.9+i*1.1, 6.8, deck+4.1, .8, 1.5, 1.3, "9da4a8")
    # Slatted pergola, lounge planting and lawn on the south side.
    for x in (5, 9, 13):
        for y in (-3.4, 1.4):
            m.box(x, y, deck, .2, .2, 3, SEAM)
    for y in (-3.4, 1.4):
        m.box(9, y, deck+3, 8.4, .22, .25, SEAM)
    for i in range(9):
        m.box(5+i, -1, deck+3.02, .2, 4.8, .2, INK)
    m.box(-9, -1.6, deck, 9, 3.4, .12, leaf("83a566"))
    for x in (-13.6, -11.6, 16, 18.4):
        m.box(x, 1.4, deck, 1.7, 1, .5, SHADE)
        m.ellipsoid(x, 1.4, deck+1.1, .85, .7, .8, leaf("749457"), 7, 4)


def build(m):
    podium(m)
    tower(m)
    terrace(m)
    roof(m)
