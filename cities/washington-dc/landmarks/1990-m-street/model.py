"""1990 M Street NW. White precast offices over recessed shops, 1971."""
from art import glass, window, warm, metal, clear_glass

PLACE = dict(
    name="1990 M Street NW",
    at=[-77.0445235, 38.9053788],
    angle=0,
    group="landmark",
    detail=62,
    replace=[[0, 0, 4, 4]],
    view=[0, 0, 13, 18.75, 55, 140],
)

# Survey roof line, metres from PLACE. Six structural bays each way.
W, E, S, N = -17.95, 19.6, -19.56, 17.93
BX, BY = (E-W)/6, (N-S)/6
ROOF, RIM, TOP = 27.4, 27.95, 33.55
SHOP, FLOORS = 4.9, 7
STEP = (ROOF-SHOP)/FLOORS

WHITE, SHADE, JOINT = "d2cdc2", "beb9ae", "9d9990"
GRAVEL, PAVER = "b7ac98", "a39c90"
FRAME = "2f302e"
DARK = glass("394851")
PANES = (glass("475962"), glass("55666c"))
ROOMS = (window("59666a"), warm("606662"), window("4d5c63"))
STEEL = metal("aeb4b3")


def gx(i): return W+BX*i
def gy(j): return N-BY*j          # rows count southward from M Street


def inset(ring, d):
    """Move the edges of a square-cornered counterclockwise ring inward."""
    out = []
    for i, (x, y) in enumerate(ring):
        for (ax, ay), (bx, by) in ((ring[i-1], (x, y)), ((x, y), ring[(i+1) % len(ring)])):
            n = abs(bx-ax)+abs(by-ay)
            out.append((-(by-ay)/n*d, (bx-ax)/n*d))
        (a, b), (c, e) = out[-2:]
        out[-2:] = [(x+a+c, y+b+e)]
    return out


def rim(m, ring, z, top, width, tint):
    """Closed parapet with one owner for every visible face."""
    inner = inset(ring, width)
    m.sides(ring, z, ring, top, tint)
    m.cap(ring, top, tint, holes=[inner])
    m.sides(inner[::-1], z, inner[::-1], top, tint)


def occupied(side, floor, bay):
    n = (side*53+floor*37+bay*71+floor*bay*13+side*bay*7) % 101
    return n if n < 24 else None


def offices(m, w, side, bays):
    """Two wide windows per bay between square precast piers."""
    pitch = w.length/bays
    for i in range(1, bays):
        w.box(pitch*i, 4.3, 1, .5, 22.5, WHITE, -.25, False)
    for i in range(bays):
        w.box(pitch*(i+.5), 4.6, .48, .42, 22.3, WHITE, -.27, False)
    for f in range(1, FLOORS):
        w.box(w.length/2, SHOP+STEP*f-.5, w.length-.5, .4, 1.22, WHITE, -.29)
    for f in range(FLOORS):
        z = SHOP+STEP*f+.72
        for i in range(bays*2):
            room = occupied(side, f, i)
            if room is None and not (m.detail and (i*5+f*3+side) % 4 == 0):
                continue
            tint = PANES[(i+f) % 2] if room is None else ROOMS[room % 3]
            s = pitch*(i//2)+pitch*(.29 if i % 2 == 0 else .71)
            w.panel(s, z, pitch*.34, STEP-1.22, tint, -.46)


def louvers(m, w, bays):
    """Recessed ventilation band directly above the shops."""
    pitch = w.length/bays
    w.box(w.length/2, 5.3, w.length-.5, .43, .34, WHITE, -.255)
    for i in range(bays):
        s = pitch*(i+.5)
        w.panel(s, 4.65, pitch-.9, .65, metal("77766f"), -.05)
        if m.detail:
            for k in range(3):
                w.panel(s, 4.74+k*.19, pitch-1.1, .09, metal("c0bdb3"), -.02)


def shops(m, w, side, bays, entrance=None):
    """Dark framed shopfronts set back between deep piers."""
    pitch = w.length/bays
    for i in range(1, bays):
        w.box(pitch*i, 0, 1, 1.1, 4.3, WHITE, -.55, False)
    for i in range(bays):
        s, wide = pitch*(i+.5), pitch-1.02
        w.panel(s, .3, wide, 4, FRAME, -1.06)
        for k in range(3):
            lit = (i+k*2+side) % 4 == 0 or i == entrance and k == 1
            tint = warm("6c6250") if lit else glass("4b5a5e")
            c = s+(k-1)*wide/3
            w.panel(c, .42, wide/3-.13, 2.45, tint, -1.02)
            w.panel(c, 2.98, wide/3-.13, 1.2, glass("56666a"), -1.02)
        if i != entrance:
            w.box(s, 0, wide, 1.2, .16, "b5ada0", -.4)
            if m.detail:
                w.box(s, .16, wide, .65, .14, "b5ada0", -.7)
        if m.detail:
            for e in (-1, 1):       # paired drum sconces beside the shopfronts
                w.box(s+e*(wide/2-.11), 2.45, .2, .2, .5, warm("d9cfb5"), -.52)


def roofscape(m):
    # Short white outriggers stand on the bay lines behind both street parapets.
    for i in range(1, 6):
        m.box(gx(i), N-1.6, ROOF, .18, 2.4, .42, WHITE, bottom=False)
        m.box(W+1.6, gy(i), ROOF, 2.4, .18, .42, WHITE, bottom=False)
    # Paver walk just inside the street parapets.
    if m.detail:
        m.box((W+E)/2, N-1.35, ROOF, E-W-1.4, 1.5, .12, PAVER, bottom=False)
        m.box(W+1.35, (N-2.25+S+.4)/2, ROOF, 1.5, N-S-3.1, .12, PAVER, bottom=False)

    # Mechanical penthouse, stepped around the service court.
    ring = [(gx(1), gy(5)), (gx(2.98), gy(5)), (gx(2.98), gy(4)),
            (gx(4), gy(4)), (gx(4), gy(2)), (gx(1), gy(2))]
    m.sides(ring, ROOF, ring, TOP-.45, SHADE)
    m.cap(inset(ring, .28), TOP-.4, GRAVEL)
    rim(m, ring, TOP-.45, TOP, .28, WHITE)
    m.box(gx(1.5), gy(2.7), TOP-.4, 1, 1, .3, STEEL, bottom=False)
    m.column(gx(1.5), gy(2.7), TOP-.1, .32, .1, WHITE, 8)

    # Open cooling tower well with a large single fan.
    a, b, c, d = gx(4), gx(4.95), gy(3), gy(2)
    m.box((a+b)/2, d-.11, ROOF, b-a, .22, TOP-.15-ROOF, SHADE, bottom=False)
    m.box((a+b)/2, c+.11, ROOF, b-a, .22, TOP-.15-ROOF, SHADE, bottom=False)
    m.box(b-.11, (c+d)/2, ROOF, .22, d-c-.44, TOP-.15-ROOF, SHADE, bottom=False)
    x, y = (a+b)/2, (c+d)/2
    m.box(x, y, ROOF, 3.8, 3.6, 4.3, metal("8d9b9c"), bottom=False)
    m.column(x, y, ROOF+4.3, 1.45, .45, STEEL, 16 if m.detail else 10, cap="343b3d")
    if m.detail:
        for i in range(3):
            m.box(x, y, ROOF+4.77+i*.012, 2.5, .24, .05, STEEL, i*1.0472, bottom=False)
        for i in range(3):
            m.beam((a+1.4+i*.8, c-.2, ROOF+.8+i*.3), (a+1.4+i*.8, gy(3.95), ROOF+.8+i*.3),
                   .16, ("8b5148", "7a7d7a", "8b5148")[i])
    m.box(a+2.2, gy(3.45), ROOF, 2.6, 2.2, 1.4, metal("888b87"), bottom=False)

    # Air handler on the M Street side and the dish toward the south.
    m.box(gx(3.38), gy(1.32), ROOF, 1.8, 2.3, 1.35, "eeeeea", bottom=False)
    x, y = gx(1.98), gy(5.42)
    m.column(x, y, ROOF, .13, 1.3, STEEL, 6)
    m.column(x, y, ROOF+1.3, .25, .5, "a5a39b", 12 if m.detail else 8, upper=1.35, cap="8f8e87")
    # Whip aerials at the penthouse edge.
    for x, h in ((2.9, .9), (3.05, .6)):
        m.box(gx(x), gy(2)-.6, TOP-.4, .1, .1, h, STEEL, bottom=False)


def court(m):
    """Low rear wing and its field of small condensing units."""
    ring = [(gx(3)-.6, gy(4)+.4), (gx(3)-.6, -20.38), (9.69, -20.38), (9.69, -13.5),
            (7.34, -13.5), (7.34, -11.44), (19.58, -11.44), (19.58, gy(4)+.4)]
    m.sides(ring, 0, ring, 4.55, "c9beab")
    m.cap(inset(ring, .22), 4.6, GRAVEL)
    rim(m, ring, 4.55, 4.9, .22, SHADE)
    units = [(2.4+i*1.45, -8.9) for i in range(7)]
    units += [(2.3+(j % 2)*1.5, -11.6-j*1.05) for j in range(7)]
    units += [(6.2, -12.4), (6.4, -15), (6.4, -17.2), (8.3, -15.8)]
    for k, (x, y) in enumerate(units):
        if m.detail or k % 2 == 0:
            m.box(x, y, 4.6, .92, .82, .95, metal(("a5aaa7", "8b918f", "b8bab4")[k % 3]), bottom=False)
            if m.detail:
                m.column(x, y, 5.56, .3, .03, "3c4344", 8)
    m.box(15.6, -9, 4.6, 4.2, 1.15, 1, STEEL, bottom=False)


def canopy(m):
    """Glazed entrance canopy, on the survey projection toward M Street."""
    a, b, y = 1.61, 6.69, 21.05
    for x in (a+.12, b-.12):
        m.box(x, (N+y)/2-.1, 3.3, .24, y-N+.2, .24, STEEL)
        m.box(x, y-.24, 0, .2, .2, 3.3, STEEL, top=False, bottom=False)
    m.box((a+b)/2, y-.12, 3.3, b-a-.48, .24, .24, STEEL)
    m.quad((a+.24, N, 3.48), (b-.24, N, 3.48), (b-.24, y-.24, 3.48), (a+.24, y-.24, 3.48),
           clear_glass("b6cccd"))
    if m.detail:
        for i in range(1, 4):
            m.box(a+(b-a)*i/4, (N+y)/2-.12, 3.38, .08, y-N-.24, .16, STEEL)
    m.light((a+b)/2, N+1.2, 3, 6, "ffc58d")


def build(m):
    ring = [(W, S), (gx(3), S), (gx(3), gy(4)), (E, gy(4)), (E, N), (W, N)]
    walls = m.walls(ring)
    # Ground storey is deeply recessed on M Street and 20th Street only.
    base = [(W+1.1, S+.1), (gx(3)-.1, S+.1), (gx(3)-.1, gy(4)+.1),
            (E-.1, gy(4)+.1), (E-.1, N-1.1), (W+1.1, N-1.1)]
    m.prism(base, 0, 4.3, SHADE, cap=False)
    m.prism(inset(ring, .06), 4.3, 4.65, WHITE, bottom=True)
    m.prism(inset(ring, .5), 4.65, ROOF, DARK, cap=GRAVEL)
    rim(m, [(x, y) for x, y in inset(ring, -.06)], 26.78, RIM, .4, WHITE)
    # The parapet needs a soffit where it covers the recessed glass.
    m.cap(inset(ring, -.06)[::-1], 26.78, WHITE)

    for x, y, sx, sy in ((W, S, 1, 1), (gx(3), S, -1, 1), (E, gy(4), -1, 1),
                         (E, N, -1, -1), (W, N, 1, -1)):
        m.box(x+sx*.5, y+sy*.5, 4.3, 1, 1, 22.5, WHITE, top=False, bottom=False)
        m.box(x+sx*.55, y+sy*.55, 0, 1.1, 1.1, 4.3, WHITE, top=False, bottom=False)

    for k, bays in ((0, 3), (1, 2), (2, 3), (4, 6), (5, 6)):
        offices(m, walls[k], k, bays)
        louvers(m, walls[k], bays) if k > 3 else \
            walls[k].box(walls[k].length/2, 4.65, walls[k].length-.5, .4, .97, WHITE, -.29)
    shops(m, walls[4], 4, 6, entrance=2)
    shops(m, walls[5], 5, 6)

    # Lot line wall above the low building to the east.
    east = walls[3]
    east.box(east.length/2, 4.65, east.length-1.5, .45, 22.13, WHITE, -.28, False)
    if m.detail:
        for f in range(1, FLOORS):
            east.panel(east.length/2, SHOP+STEP*f, east.length-2, .14, JOINT, .02)
    court(m)
    roofscape(m)
    canopy(m)
    for y in (gy(1.5), gy(4.5)):
        m.light(W-.6, y, 2.7, 4.5, "ffc58d")
