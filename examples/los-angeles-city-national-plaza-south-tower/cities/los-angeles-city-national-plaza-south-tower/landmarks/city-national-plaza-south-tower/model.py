"""City National Tower, the south tower of City National Plaza, Los Angeles."""
from art import glass, metal, rectangle, warm, window


W, D, TOP = 68.2, 38.2, 213.1
PLACE = dict(name="City National Tower", at=[-118.25763308, 34.05080507],
             group="attraction", angle=-38.11, view=[0, 0, 104, 17.2, 58, 104],
             detail=80, replace=[[-34.1, -19.1, 34.1, 19.1]],
             lot=dict(ground=[-35.1, -20.1, 35.1, 20.1], surface="plaza"))

GRANITE = "97958a"
BAND = "8e8d82"
SILL = "a9a79b"
SOFFIT = "57574f"
SEAM = "716f66"
GLASS = glass("2b3336")
BLIND = glass("3d4240")
LOUVRE = "393632"
SLAT = "2c2a27"
ROOF = "c4c2b8"
CURB = "aaa99f"
SHAFT = "34383a"
STEEL = metal("9b9e9b")

BAY, PIER, INSET = 3.06, .74, .36
OPENING = 7.3
# Sill heights above the plaza and the glass height over each.
ROWS = ([(12.2+3.655*k, 2.42) for k in range(10)] + [(48.78, 2.95)]
        + [(61.2+3.655*k, 2.42) for k in range(21)] + [(137.96, 3.2)]
        + [(150.6+3.66*k, 2.42) for k in range(10)] + [(187.4, 3.1)])
BANDS = [(52.9, 7.05), (142.6, 6.6)]
CROWN = (192.4, 11.0)
VENT = 196.8


def occupied(side, floor, bay):
    """Rooms grouped in short runs, with a few busy floors and quiet ones."""
    def mix(*v):
        n = 2166136261
        for a in v:
            n = ((n ^ (a+17))*16777619) & 0xffffffff
            n ^= n >> 13
        return (n*2654435761 & 0xffffffff)/2**32
    share = (.05, .13, .22, .46)[int(mix(floor, 7)*4)]
    return mix(side, floor, bay//3, 3)*.6 + mix(side, floor, bay, 5)*.4 < share*.86


def pier(m, side, s0, s1, z, top, left=True, right=True, depth=INSET):
    def face(a, b):
        m.quad(side.pt(a[0], z, a[1]), side.pt(b[0], z, b[1]),
               side.pt(b[0], top, b[1]), side.pt(a[0], top, a[1]), GRANITE)
    face((s0, 0), (s1, 0))
    if m.detail and left:
        face((s0, -depth), (s0, 0))
    if m.detail and right:
        face((s1, 0), (s1, -depth))


def spandrel(m, side, z, top, out=-.03, depth=INSET):
    n = side.length
    side.panel(n/2, z, n-.1, top-z, BAND, out)
    if m.detail:
        m.quad(side.pt(0, top, out), side.pt(n, top, out),
               side.pt(n, top, -depth), side.pt(0, top, -depth), SILL)
        m.quad(side.pt(0, z, -depth), side.pt(n, z, -depth),
               side.pt(n, z, out), side.pt(0, z, out), SOFFIT)


def facade(m, j, side):
    bays = round((side.length-1.4)/BAY)
    margin = (side.length-bays*BAY)/2
    first = ROWS[0][0]

    # Vertical grid, from the granite band to the blank fascia.
    pier(m, side, 0, margin+PIER/2, first, CROWN[0]+CROWN[1], left=False)
    pier(m, side, side.length-margin-PIER/2, side.length, first, CROWN[0]+CROWN[1], right=False)
    for i in range(1, bays):
        s = margin+i*BAY
        pier(m, side, s-PIER/2, s+PIER/2, first, CROWN[0]+CROWN[1])
        if m.detail and i % 2 == 0:
            side.panel(s, OPENING, .13, CROWN[0]+CROWN[1]-OPENING, SEAM, .03)

    # Spandrels fill every gap between the openings.
    holes = sorted(ROWS+BANDS+[CROWN])
    for (z, h), (above, _) in zip(holes, holes[1:]):
        spandrel(m, side, z+h, above)
    for z, h in BANDS+[(VENT, CROWN[0]+CROWN[1]-VENT)]:
        side.panel(side.length/2, z, side.length-.5, h, LOUVRE, -.2)
        if m.detail:
            for k in range(1, 6):
                side.panel(side.length/2, z+h*k/6, side.length-.5, .16, SLAT, -.15)

    for f, (z, h) in enumerate(ROWS):
        for i in range(bays):
            s = margin+(i+.5)*BAY
            if occupied(j, f, i):
                side.panel(s, z+.06, BAY-PIER-.12, h-.12,
                           window("4a4a43") if (f*7+i*3+j) % 5 == 0 else warm("454640"), -INSET+.06)
            elif m.detail and (f*11+i*7+j*5+i*f) % 13 < 2:
                side.panel(s, z+h*.42, BAY-PIER-.12, h*.58, BLIND, -INSET+.06)

    # Two window bays share each deep opening at plaza level.
    n = bays//2
    wide = 2*BAY
    span = wide-2.05
    side.panel(side.length/2, OPENING, side.length, first-OPENING, GRANITE, 0)
    if m.detail:
        m.quad(side.pt(0, first, 0), side.pt(side.length, first, 0),
               side.pt(side.length, first, -INSET), side.pt(0, first, -INSET), SILL)
        side.panel(side.length/2, 9.7, side.length, .07, SEAM, .03)
    edges = [0]
    for i in range(n):
        c = margin+(i+.5)*wide
        edges += [c-span/2, c+span/2]
    edges.append(side.length)
    # The two corner faces return only as far as the adjoining face, a closed post.
    other = D if side.length > 50 else W
    corner = (other-round((other-1.4)/BAY)*BAY)/2+(wide-span)/2
    for k in range(0, len(edges), 2):
        inner = 0 < k < len(edges)-2
        pier(m, side, edges[k], edges[k+1], 0, OPENING, k > 0, k < len(edges)-2, 2.6 if inner else corner)
        if m.detail and not inner:
            m.quad(side.pt(edges[k+1], 0, -corner), side.pt(edges[k], 0, -corner),
                   side.pt(edges[k], OPENING, -corner), side.pt(edges[k+1], OPENING, -corner), GRANITE)
    for i in range(n):
        c = margin+(i+.5)*wide
        if (i+j) % 3 == 1:
            side.panel(c, .5, span+.6, 4.6, warm("8d8069"), -2.52)
        if m.detail:
            for t in (-span/4, span/4):
                side.panel(c+t, 0, .12, OPENING, "24231f", -2.45)
            side.panel(c, 3.05, span+1.5, .18, "24231f", -2.44)
        if i % 3 == 1:
            m.light(*side.xy(c, .8), 3.6, 8.5, "ffd6a0")


def roof(m):
    outer = rectangle(0, 0, W, D)
    inner = rectangle(0, 0, W-1.2, D-1.2)
    z = CROWN[0]+CROWN[1]
    m.prism(outer, z, TOP, GRANITE, cap=False)
    m.cap(outer, TOP, SILL, holes=[inner[::-1]])
    m.sides(inner[::-1], 211.35, inner[::-1], TOP, BAND)
    if m.detail:
        # Undersides close the recessed heads of the top openings.
        m.quad(*[(x, y, z) for x, y in outer[::-1]], SOFFIT)

    pit = rectangle(17.25, .1, 9.1, 11.6)
    m.cap(inner, 211.35, ROOF, holes=[pit[::-1]])
    m.sides(pit[::-1], 206.9, pit[::-1], 211.35, CURB)
    m.cap(pit, 206.9, SHAFT)
    m.box(-1., 11, 211.35, 49.8, 7.9, .8, CURB, bottom=False)
    for i in range(12):
        x = -22.2+i*3.95
        if m.detail:
            m.column(x, 10.6, 212.15, 1.7, .25, STEEL, 12, cap=SHAFT)
            m.box(x, 10.6, 212.4, .3, 3.2, .06, STEEL, bottom=False)
        else:
            m.box(x, 10.6, 212.15, 3, 3, .25, SHAFT, bottom=False)
    m.box(-15.2, -3.2, 211.35, 2., 2.2, .12, SHAFT, bottom=False)
    m.box(-3, -5.2, 211.35, 1.6, 1.7, 1.9, CURB, bottom=False)
    if m.detail:
        for y in (-3.4, 0, 3.4):
            m.box(17.25, y, 206.9, 6.4, 2.2, 2.2, STEEL, bottom=False)
        for x in (-31.3, -29.4):
            m.box(x, -.5, 211.35, .16, 32, .14, STEEL, bottom=False)

    # Window washing carriage parked at the Figueroa Street end.
    m.box(-31.9, -3.2, 211.35, 2.1, 11.6, 2.75, STEEL, bottom=False)
    for y in (-8.2, 2):
        m.box(-31.1, y, 214.1, .7, .7, 2.4, STEEL, bottom=False)
        if m.detail:
            m.beam((-30.6, y, 216.2), (-33.4, y, 215.4), .16, STEEL, 5)


def build(m):
    m.prism(rectangle(0, 0, W-2*INSET, D-2*INSET), OPENING, CROWN[0]+CROWN[1], GLASS, cap=False)
    m.prism(rectangle(0, 0, W-5.2, D-5.2), 0, OPENING, GLASS, cap=False)
    m.quad(*[(x, y, OPENING) for x, y in rectangle(0, 0, W, D)[::-1]], SOFFIT)
    for j, side in enumerate(m.walls(rectangle(0, 0, W, D))):
        facade(m, j, side)
    roof(m)
