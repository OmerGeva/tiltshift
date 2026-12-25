"""111-133 Powell Street. A low 1910 shop building with a deep white cornice.

+X faces Powell Street, +Y runs uphill towards O'Farrell Street. Z is measured
from the map's ground at the middle of the lot, 14.9 m in the survey. The real
sidewalk falls from about -0.2 m at the north end to -1.5 m at the south.
Units are metres. See source.json for the evidence and the estimates.
"""
from art import brick, glass, metal, warm, window

PLACE = dict(name="111 Powell Street", at=[-122.4081949, 37.7858076], angle=8.87,
             group="building", order=99, view=[7, -1, 5, 20.1, 52, 214], detail=60,
             replace=[[0, 0, 28.8, 27.4]])

WEST, FRONT, SOUTH, NORTH = -14.95, 13.75, -14.28, 13.7
ROOF, PARAPET = 11.5, 12.72
RAIL, HEAD, BELT = 2.85, 4.4, 6.1      # shop transom rail, glass head, belt
SILL, TRANSOM, LINTEL = 7.0, 9.0, 10.05
BAYS, PITCH = 7, (NORTH-SOUTH)/7

# Plain tints: the masonry material would add its own distant windows.
WHITE, TRIM, SHADE = "f0efea", "f7f6f2", "dedcd5"
PARTY, ROOFING, COPING = brick("b9afa3"), "a3a7a5", "d5d5cf"
PANE, SHOP, ROOM = glass("61767f"), glass("536a74"), window("a99f8c")
INSIDE, FIN = warm("a99b86"), metal("35424d")
STEEL, UNIT, DARK = metal("b9c0c2"), "c5c8c5", "6a7276"
DUCT = "b4babb"

# Occupied panes, the same at both detail levels.
LIT = {(0, 1), (1, 0), (3, 1), (3, 2), (6, 0)}          # upper bay, light
SHOP_PANES = ((3.0, 5.75, 0), (5.75, 8.5, 1), (8.5, 11.2, 0),
              (16.2, 18.45, 1), (18.45, 20.7, 0), (20.7, 22.95, 0), (22.95, 25.2, 1))
ENTRY = (11.2, 16.2)


def shell(m):
    # Three party walls, then the roof. The street wall is drawn separately.
    ring = [(WEST, NORTH), (WEST, SOUTH), (FRONT, SOUTH), (FRONT, NORTH)]
    for a, b, tint in ((ring[0], ring[1], PARTY), (ring[1], ring[2], WHITE)):
        m.quad((*a, -3), (*b, -3), (*b, ROOF), (*a, ROOF), tint)
    m.cap(ring, ROOF, ROOFING)
    # The shared north wall closes the seam with 135-149 Powell Street.
    m.box((WEST+FRONT)/2, NORTH+.51, -3, FRONT-WEST, 1.02, 16.8, PARTY, top=COPING, bottom=False)
    m.box(WEST+.17, (SOUTH+10.3)/2, ROOF, .34, 10.3-SOUTH, .46, COPING, bottom=False)
    m.box(FRONT-.35, (SOUTH+NORTH)/2, ROOF, .7, NORTH-SOUTH, PARAPET-ROOF, TRIM, bottom=False)


def shopfront(m, f):
    """One plane of white panels and glass, broken by a recessed entrance."""
    a, b = ENTRY
    def face(s, t, z, top, tint, out=0):
        m.quad(f.pt(s, z, out), f.pt(t, z, out), f.pt(t, top, out), f.pt(s, top, out), tint)
    face(0, 3.0, -3, HEAD, WHITE)
    face(25.2, f.length, -3, HEAD, WHITE)
    face(0, f.length, HEAD, ROOF, WHITE)
    for s, t, on in SHOP_PANES:
        face(s, t, -3, RAIL, INSIDE if on else SHOP)
        face(s, t, RAIL, HEAD, SHOP)
    # Entrance lobby, 1.5 m deep, with glass returns and a pale ceiling.
    deep = -1.5
    face(a, b, -3, RAIL, INSIDE, deep)
    face(a, b, RAIL, HEAD, SHOP, deep)
    m.quad(f.pt(a, -3), f.pt(a, -3, deep), f.pt(a, HEAD, deep), f.pt(a, HEAD), SHOP)
    m.quad(f.pt(b, -3, deep), f.pt(b, -3), f.pt(b, HEAD), f.pt(b, HEAD, deep), SHOP)
    m.quad(f.pt(a, HEAD), f.pt(a, HEAD, deep), f.pt(b, HEAD, deep), f.pt(b, HEAD), SHADE)
    # Steel transom rails, dark fins at the entrance and slim glass joints.
    for s, t in ((3.0, a), (b, 25.2)):
        f.box((s+t)/2, RAIL-.1, t-s, .14, .2, STEEL, .07)
    f.box((a+b)/2, RAIL-.1, b-a, .12, .2, STEEL, deep+.06)
    for s in ENTRY:
        f.box(s, -3, .16, .2, HEAD+3, FIN, .1)
    if m.detail:
        for s, t, _ in SHOP_PANES:
            if s not in (3.0, b):
                f.box(s, -3, .06, .06, RAIL+2.9, FIN, .03)
                f.box(s, RAIL+.1, .06, .06, HEAD-RAIL-.1, FIN, .03)
        for s in (a+1.25, a+2.5, a+3.75):
            f.box(s, -3, .07, .08, RAIL+2.9, STEEL, deep+.04)
        # Low plinth and the open joints between the white panels.
        for s, t in ((3.0, a), (b, 25.2)):
            f.box((s+t)/2, -3, t-s, .1, 2.35 if s == 3.0 else 2.7, SHADE, .05)
        for i in range(1, 10):
            f.panel(i*f.length/10, HEAD+.04, .05, BELT-HEAD-.06, "c9c9c4", .015)
        f.panel(f.length/2, 5.22, f.length, .045, "c9c9c4", .02)


def upper_floor(m, f):
    mid = f.length/2
    # Belt course: enriched moulding below, plain projecting course above.
    f.box(mid, BELT, f.length, .26, .22, SHADE, .13)
    f.box(mid, BELT+.22, f.length, .4, .3, TRIM, .2)
    f.box(mid, BELT+.52, f.length, .2, SILL-BELT-.52, TRIM, .1)
    if m.detail:
        for i in range(70):
            f.panel((i+.5)*f.length/70, BELT+.05, .2, .13, "bdbbb3", .275)
    for i in range(BAYS):
        c = (i+.5)*PITCH
        # A wide sash between two narrow ones, all with a transom light.
        lights = ((-.98, .56), (0, 1.16), (.98, .56))
        high = LINTEL-SILL
        if m.detail:
            for j, (d, w) in enumerate(lights):
                f.panel(c+d, SILL, w, TRANSOM-SILL, ROOM if (i, j) in LIT else PANE, .02)
                f.panel(c+d, TRANSOM+.1, w, LINTEL-TRANSOM-.1, PANE, .02)
        else:
            f.panel(c, SILL, 2.52, high, PANE, .02)
            for j, (d, w) in enumerate(lights):
                if (i, j) in LIT:
                    f.panel(c+d, SILL, w, TRANSOM-SILL, ROOM, .05)
        for d in (-.64, .64):
            f.box(c+d, SILL, .12, .12, high, TRIM, .06)
        f.box(c, TRANSOM, 2.52, .1, .1, TRIM, .05)
        for d in (-1.33, 1.33):
            f.box(c+d, SILL, .14, .2, high, TRIM, .1)
        if m.detail:
            f.box(c, LINTEL, 2.8, .2, .12, TRIM, .1)
            f.box(c, SILL, 2.52, .16, .1, TRIM, .08)
    # Broad piers with a sunk field between the window groups.
    if m.detail:
        for i in range(BAYS+1):
            s = min(max(i*PITCH, .3), f.length-.3)
            w = .3 if i in (0, BAYS) else .7
            f.panel(s, SILL+.35, w, 2.3, SHADE, .02)


def cornice(m, f):
    mid = f.length/2
    f.box(mid, 11.22, f.length, 1.06, .3, TRIM, .53)
    f.box(mid, 11.52, f.length, 1.25, .3, TRIM, .625)
    count = 21
    for i in range(count):
        s = (i+.5)*f.length/count
        f.box(s, 10.88, .34, .95, .35, TRIM, .475)
        if m.detail:
            f.box(s, 10.5, .28, .42, .39, SHADE, .21)
            f.box(s, 10.2, .2, .18, .31, SHADE, .09)
            # Invented scroll relief: a boss and leaf in every interval.
            if i < count-1:
                t = s+f.length/count/2
                f.box(t, 10.42, .42, .1, .3, SHADE, .05)
                f.box(t, 10.75, .22, .14, .2, TRIM, .07)
                f.panel(t, 11.2, .55, .015, SHADE, .04)


def skylight(m, x0, z0, x1, z1):
    """A monopitch lantern. The two tall sides face away from each other."""
    y0, y1 = -6.75, 4.55
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    top = [(*p, z) for p, z in zip(ring, (z0, z1, z1, z0))]
    for i in range(4):
        a, b = ring[i], ring[(i+1) % 4]
        m.quad((*a, ROOF), (*b, ROOF), top[(i+1) % 4], top[i], COPING)
    m.quad(*top, "dfe3e1")
    def at(x, y):
        return (x, y, z0+(z1-z0)*(x-x0)/(x1-x0)+.03)
    rows = 7 if m.detail else 1
    step = (y1-y0-.3)/rows
    for j in range(rows):
        a, b = y0+.15+j*step+.07, y0+.15+(j+1)*step-.07
        m.quad(at(x0+.18, a), at(x1-.18, a), at(x1-.18, b), at(x0+.18, b), glass("93a9b0"))


def rooftop(m):
    def unit(x0, x1, y0, y1, top, tint=UNIT, cap=None):
        m.box((x0+x1)/2, (y0+y1)/2, ROOF, x1-x0, y1-y0, top-ROOF, tint, top=cap, bottom=False)
    skylight(m, -7.4, 12.63, -4.4, 12.2)
    skylight(m, -2.75, 12.18, .3, 12.63)
    # Raised room in the northwest corner.
    unit(WEST, -8.05, 10.35, NORTH, 14.1, "cfcec7", "b5b9b6")
    # Mechanical units, ducts and curbs, each placed from the roof returns.
    unit(8, 11, -5, -2, 13.3)
    unit(7, 9, -11, -7, 12.9)
    unit(4, 6.9, -8.4, -6.6, 12.4, DUCT)
    unit(-13, -9.6, -4, -2, 13.2)
    unit(-9, -8.1, -13, -5, 13.45, DUCT)
    unit(-13, -11.2, -14.1, -12.2, 13.6)
    unit(6, 6.7, -5.8, 10, 12.2, DUCT)
    unit(6, 12.9, 10, 11, 12.25, DUCT)
    if m.detail:
        for x, y, z, r in ((9.5, -4.2, 13.3, .5), (9.5, -2.8, 13.3, .5), (8, -9.9, 12.9, .5),
                           (8, -8.2, 12.9, .5), (-12.1, -3, 13.2, .55), (-10.5, -3, 13.2, .55)):
            m.column(x, y, z, r, .1, DARK, 10)
        m.box(-12.1, -13.15, 13.6, 1.1, 1.1, .1, DARK, bottom=False)
        m.quad((-11, 10.32, ROOF), (-10, 10.32, ROOF), (-10, 10.32, ROOF+2.1),
               (-11, 10.32, ROOF+2.1), DARK)
        for y in range(-12, 13, 4):       # roofing seams between the units
            m.quad((.8, y, ROOF+.012), (5.6, y, ROOF+.012), (5.6, y+.07, ROOF+.012),
                   (.8, y+.07, ROOF+.012), "959a98")


def build(m):
    shell(m)
    f = m.wall((FRONT, SOUTH), (FRONT, NORTH))
    shopfront(m, f)
    upper_floor(m, f)
    cornice(m, f)
    rooftop(m)
