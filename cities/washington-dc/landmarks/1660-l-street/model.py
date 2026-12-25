"""1660 L Street, a dark finned office block at 17th and L Streets NW."""
from zlib import crc32

from art import brick, glass, metal, warm, lit, edges

PLACE = dict(
    name="1660 L Street",
    at=[-77.0380999, 38.9034911],
    angle=-.24,
    group="landmark",
    order=90,
    detail=62,
    replace=[[0, 0, 4, 4]],
    view=[0, 0, 20, 18.55, 52, 142],
)

BAY = 1.55                  # estimated curtain-wall module
Z1, Z2, ROOF = 4.5, 34.5, 38.15
PENT, TOWER, TIP = 43.3, 45.2, 48.2
FLOORS = 9

skin = "33333a"             # painted metal spandrels
fin = metal("20252f")
masonry = brick("4b3d3b")
granite = "37373b"
pane = glass("49698a")
rooms = [warm("5b6470"), warm("665f5a"), warm("4d5966")]
gravel = "c3a685"
deck = "a59c97"
coping = metal("4a4d54")
steel = metal("a9b1b5")
white = "e4e6e3"
green = "1f6854"


def occupied(side, floor, bay):
    """Scattered offices, often two neighbouring bays, equal at both scales."""
    seed = crc32(f"{side}/{floor}/{bay//2}".encode())
    return seed % 13 < 2 and (seed % 3 > 0 or bay % 2 == 0)


def curtain_wall(m, w, side, z, floors, storey, top, sill, tall):
    """Fins at every module with a single dark pane between them."""
    n = round((w.length-.9)/BAY)
    step = (w.length-.9)/n
    far = not m.detail
    for j in range(floors):
        b = z+j*storey+sill
        if far:
            w.panel(w.length/2, b, w.length-1.15, tall, pane, .05)
        for k in range(n):
            on = occupied(side, j, k)
            s = .45+step*(k+.5)
            if on:
                w.panel(s, b, step-.40, tall, rooms[(j+k)%3], .09)
            elif not far:
                w.panel(s, b, step-.40, tall, pane, .05)
    for k in range(n+1):
        w.model.box(*w.xy(.45+step*k, .16), z-.12, .19 if m.detail else .36,
                    .32, top-z+.12, fin, w.angle, bottom=False)
    return step


def punched(m, w, side, z, floors, storey, bay=2.55):
    """Narrow openings in the brick party and court walls."""
    n = max(1, round((w.length-.8)/bay))
    for j in range(floors):
        for k in range(n):
            s = w.length*(k+.5)/n
            b = z+j*storey+.85
            w.panel(s, b, .98, 2.05, rooms[k%3] if occupied(side, j, k*2) else pane, .06)
            if m.detail:
                w.panel(s, b-.14, 1.16, .14, "72645f", .08)


def rim(m, ring, z, h=.32, t=.28):
    """Low coping around a flat roof."""
    for w in m.walls(ring):
        w.box(w.length/2, z, w.length, t, h, coping, -t/2)


def awning(m, w, s, width):
    a, b = s-width/2, s+width/2
    hi, lo = 3.95, 2.95
    m.quad(w.pt(a, lo, 1.75), w.pt(b, lo, 1.75), w.pt(b, hi, .1), w.pt(a, hi, .1), green)
    w.panel(s, lo-.28, width, .28, green, 1.75)
    m.tri(w.pt(a, lo, .1), w.pt(a, lo, 1.75), w.pt(a, hi, .1), green)
    m.tri(w.pt(b, lo, 1.75), w.pt(b, lo, .1), w.pt(b, hi, .1), green)


def forecourt(m):
    """Continue the sidewalk beneath the canopy and overhanging offices."""
    with m.drape():
        for x0, y0, x1, y1 in ((-18.62, 13.0, 21.8, 14.66), (-18.62, -16.4, -17.0, 13.0),
                               (-.36, 14.66, 4.05, 17.58)):
            m.quad((x0, y0, .19), (x1, y0, .19), (x1, y1, .19), (x0, y1, .19), "eee4d8")


def street_level(m, ring):
    for w, paint in zip(m.walls(ring), [granite]+[masonry]*5+[granite]*2):
        w.panel(w.length/2, -1.6, w.length, Z1+1.6, paint, 0)
    # Fascia and soffit below the overhanging offices.
    m.box(1.775, 13.72, 4, 39.95, 1.06, .5, granite, top=False)
    m.box(-17.73, -1.53, 4, .94, 29.44, .5, granite, top=False)
    north = m.wall((21.75, 13.2), (-18.2, 13.2))
    west = m.wall((-17.26, 13.2), (-17.26, -16.25))
    posts = [.45, 5.4, 10.6, 16.5, 23.3, 28.8, 34.3, 39.5]
    for s in posts:
        north.box(s, -1.6, .86, .92, 5.6, granite, .47)
    for a, b in zip(posts[:3], posts[1:3]):         # garage and loading entrances
        north.panel((a+b)/2, .02, b-a-.86, 3.55, "1b1d22", .05)
        north.panel((a+b)/2, 3.05, b-a-1.3, .22, lit("ffd9a0"), .08)
    shops = list(zip(posts[2:], posts[3:]))
    for i, (a, b) in enumerate(shops):
        s, wide = (a+b)/2, b-a-.9
        if i == 1:
            continue
        north.panel(s, .3, wide, 3.3, warm("70624f") if i in (0, 3) else pane, .05)
        if m.detail:
            for k in range(4):
                north.box(s+wide*(k/3-.5), .3, .1, .12, 3.3, fin, .08)
        if i > 1:
            awning(m, north, s, wide+.55)
    count = 5
    step = (west.length-.9)/count
    for k in range(count+1):
        west.box(.45+step*k, -1.6, .86, .85, 5.6, granite, .43)
    for k in range(count):
        s = .45+step*(k+.5)
        west.panel(s, .3, step-.95, 3.3, warm("70624f") if k in (0, 3) else pane, .05)
        if m.detail:
            for q in (-1, 0, 1):
                west.box(s+q*(step-1)/3, .3, .1, .12, 3.3, fin, .08)
        if k < 2:
            awning(m, west, s, step-.4)
    # Lobby and glass canopy. The survey records the canopy projection.
    s = 19.9
    north.panel(s, .05, 5.6, 3.45, lit("e9bd7e"), .06)
    for k in range(5 if m.detail else 0):
        north.box(s-2.8+1.4*k, .05, .09, .14, 3.45, steel, .1)
    north.box(s, 3.5, 5.9, .2, .22, steel, .12)
    north.box(s, 4.1, 6.3, 3.0, .12, glass("9db9bf"), 2.8)
    north.box(s, 4.02, 6.5, .18, .38, steel, 4.32)
    for k in (-1, 0, 1):
        north.box(s+2.9*k, 4.22, .13, 2.95, .2, steel, 2.8)
    m.light(*north.xy(s, 2.8), 3.3, 6, "ffc889")


def rooftop(m, ring):
    m.cap(ring, ROOF, gravel)
    rim(m, ring, ROOF)
    # The screened cooling tower sits in an open corner of the plant room.
    house = [(-11.6, 2), (-4.7, 2), (-4.7, -5.1), (14.75, -5.1), (14.75, 7.4), (-11.6, 7.4)]
    m.prism(house, ROOF, PENT, "57504d", gravel)
    m.box(-11.5, -1.55, ROOF, .2, 7.1, PENT-ROOF, "57504d")
    m.box(-8.05, -5.0, ROOF, 6.7, .2, PENT-ROOF, "57504d")
    if m.detail:
        for a, b in edges(house):
            w = m.wall(a, b)
            w.box(w.length/2, PENT, w.length, .16, .14, coping, -.08)
    m.box(-8.65, -1.5, ROOF, 3.7, 5.7, TOWER-ROOF, metal("9eacb2"))
    corners = [(-10.45, -4.3), (-6.85, -4.3), (-6.85, 1.3), (-10.45, 1.3)]
    for a, b in edges(corners):
        for z in ((TOWER+.55, TOWER+1.05) if m.detail else (TOWER+1.05,)):
            m.wire((*a, z), (*b, z), .035, steel)
        m.wire((*a, TOWER), (*a, TOWER+1.05), .035, steel)
    for y in (-3.4, .2):
        m.beam((-6.8, y, 42.8), (-5.1, y, 42.8), .22, white, 6)
        if m.detail:
            m.beam((-5.1, y, 42.8), (-5.1, y, 39), .22, white, 6)
    if m.detail:
        for k in range(8):
            for w in m.walls(corners):
                w.panel(w.length/2, 43.45+k*.21, w.length, .08, "65747b", .11)
    m.box(3.9, 1.1, PENT, 2.9, 2.9, .45, coping, top=glass("a1aca5"))
    if m.detail:
        for q in (-1, 1):
            m.beam((2.6, 1.1-1.3*q, PENT+.52), (5.2, 1.1+1.3*q, PENT+.52), .07, coping, 4)
    for x, y, r, h in ((-2.5, .9, .28, 1.1), (10, 3.9, .42, 1.25), (10.9, .5, .46, 1.4)):
        m.column(x, y, PENT, r, h, steel, 8)
    for x, y, top in ((10.8, -3.3, TIP), (1.6, 3, 46.1)):
        m.column(x, y, PENT, .16, .5, coping, 6)
        m.beam((x, y, PENT), (x, y, top), .065, steel, 4)
        if m.detail:
            m.box(x, y, top-1.1, 1.25, .08, .08, steel)
    units = [(1.3, -7.9), (3.4, -7.9), (5.4, -7.9), (.4, -10.3), (3.6, -10.3), (5.7, -10.3),
             (.9, 8.9), (-7.2, -10.2)]
    for x, y in units:
        m.box(x, y, ROOF+.2, 1.35, .85, 1.15, white)
        if m.detail:
            m.column(x, y, ROOF+1.35, .32, .05, "50585c", 8)
    if m.detail:
        m.beam((1, -9.1, ROOF+.25), (10, -9.1, ROOF+.25), .1, steel, 4)
        m.beam((10, -11.7, ROOF+.25), (10, -5.6, ROOF+.25), .13, steel, 4)
        for x, y in ((-14.4, 6.8), (-14.4, -8.4), (-3, 9.2), (6, 9.6), (18, 9)):
            m.column(x, y, ROOF, .17, .55, steel, 6)


def build(m):
    east = [(13.92, -11.84), (14.88, -11.84), (14.88, 1.5), (21.75, 1.5)]
    main = [(-18.2, -16.25), (13.92, -16.25), *east, (21.75, 14.25), (-18.2, 14.25)]
    ground = [(-17.26, -16.25), (13.92, -16.25), *east, (21.75, 13.2), (-17.26, 13.2)]
    crown = [(-15.9, -13.9), (13.92, -13.9), *east, (21.75, 12.1), (-15.9, 12.1)]
    glazed = (0, 6, 7)      # alley, L Street and 17th Street
    forecourt(m)
    street_level(m, ground)

    storey = (Z2-Z1)/FLOORS
    for ring, z, top, floors in ((main, Z1, Z2, FLOORS), (crown, Z2, ROOF, 1)):
        for i, w in enumerate(m.walls(ring)):
            w.panel(w.length/2, z, w.length, top-z, skin if i in glazed else masonry, 0)
            if i in glazed:
                if floors > 1:
                    curtain_wall(m, w, i, z, floors, storey, top+.12, .92, 2.02)
                else:
                    curtain_wall(m, w, i+20, z, 1, top-z, top+.65, .62, 2.55)
            elif w.length > 3:
                punched(m, w, i, z, floors, storey)

    m.cap(main, Z2, deck)
    rim(m, main, Z2, .16)
    # Terrace guard on the three set-back frontages.
    path = [(13.8, -16.1), (-18.05, -16.1), (-18.05, 14.1), (21.6, 14.1)]
    for a, b in zip(path, path[1:]):
        for z in ((Z2+.62, Z2+1.08) if m.detail else (Z2+1.08,)):
            m.wire((*a, z), (*b, z), .03, steel)
        if m.detail:
            w = m.wall(a, b)
            n = round(w.length/3.1)
            for k in range(n):
                m.wire(w.pt(w.length*k/n, Z2), w.pt(w.length*k/n, Z2+1.08), .03, steel)

    # Lower grey-roofed service link against the neighbouring building.
    m.box(18.32, .33, -1.6, 6.86, 2.34, 32.8, masonry, top="989a9b")
    rooftop(m, crown)
