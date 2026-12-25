"""SouthStar Lofts, on the northeast corner of Broad and South Streets."""
from math import hypot
from art import brick, clear_glass, glass, metal, rectangle, warm


PLACE = dict(name="SouthStar Lofts", at=[-75.165, 39.94377], angle=-9.1,
             group="attraction", view=[2, 1, 8, 18.95, 60, 38], detail=60,
             anchor=[-11.7, 8, 27],
             # Stops short of the party wall at 42.85 so the attached east neighbor stays.
             replace=[[-23.85, -13.1, .45, 24.6], [.45, -12.7, 41.4, 6.6], [.45, 6.6, 36, 8.85]],
             lot=dict(ground=[[-24.9, -14.1], [43.4, -14.1], [43.4, 7.5], [36.8, 7.5], [36.8, 9.5],
                              [.85, 9.5], [.85, 25.6], [-24.9, 25.6]], surface="plaza"))

STONE = "cbc2b2"
SHADE = "aca495"
DARK = "393c42"
FASCIA = metal("33363b")
SILVER = "bdc4c7"
FRAME = "e3e5e1"
OPAQUE = "42464d"
BRICK = brick("81483d")
BRICK_EDGE = brick("693a33")
GLASS = glass("56707c")
SHOP = glass("3d4a52")
ROOF = "d9d9d2"
CURB = "c3c4bf"
UNIT = "b3b8b5"
FAN = "4a5054"
STEEL = metal("8d9290")
SEDUM = "80774f"
LAMPS = ("c4a982", "b89c79", "cbb594")

FIRST, STEP, TALL = 4.6, 3.36, 2.35        # sill of level 2, floor spacing, window height


def occupied(side, bay, floor):
    """The same scattered rooms at both levels of detail."""
    return (side*11+bay*7+floor*5+bay*floor*3) % 13 < 3


def window(m, face, s, floor, width, side, bay, blind=0, frame=FRAME):
    """White frame, a low transom and, on Broad Street, one opaque light."""
    z = FIRST+STEP*floor
    lit = occupied(side, bay, floor)
    tint = warm(LAMPS[(bay+floor) % 3]) if lit else GLASS
    face.panel(s, z, width, TALL, frame, .07)
    a, b = s-width/2+.09, s+width/2-.09
    if blind:
        p = .62
        face.panel(b-p/2 if blind > 0 else a+p/2, z+.09, p, TALL-.18, OPAQUE, .13)
        if blind > 0:
            b -= p+.08
        else:
            a += p+.08
    face.panel((a+b)/2, z+.09, b-a, TALL-.18, tint, .13)
    if m.detail:
        face.panel((a+b)/2, z+.66, b-a, .075, frame, .18)
        n = 3 if b-a > 3.4 else 2
        for i in range(1, n):
            face.panel(a+(b-a)*i/n, z+.09, .075, TALL-.18, frame, .18)


def canted_parapet(m, ring, roof, top, tint, inset):
    """Outer walls stand above a white membrane that slopes up to the rim."""
    (x0, y0), _, (x1, y1), _ = ring
    lip = .16
    rim = [(x0+lip, y0+lip), (x1-lip, y0+lip), (x1-lip, y1-lip), (x0+lip, y1-lip)]
    inner = [(x0+inset, y0+inset), (x1-inset, y0+inset), (x1-inset, y1-inset), (x0+inset, y1-inset)]
    for i in range(4):
        j = (i+1) % 4
        m.quad((*ring[i], top), (*ring[j], top), (*rim[j], top), (*rim[i], top), tint)
        m.quad((*rim[i], top), (*rim[j], top), (*inner[j], roof), (*inner[i], roof), CURB)
    m.cap(inner, roof, ROOF)


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def broad_street(m):
    """The precast block. Six window bays a floor face Broad Street."""
    ring = rect(-23.85, -8.55, .45, 24.55)
    m.prism(ring, 3.9, 26.25, STONE, cap=False)
    canted_parapet(m, ring, 24.92, 26.25, SHADE, 1.02)
    south, east, north, west = m.walls(ring)
    # West runs from the north corner. Widths and centres come from the survey.
    bays = [(21.7, 2.4, 0), (15.4, 2.1, 1), (11.5, 2.2, 1), (7.35, 3.2, 1), (2.7, 3.2, 1), (-2.85, 3.3, 1)]
    for f in range(6):
        for i, (y, w, blind) in enumerate(bays):
            window(m, west, 24.55-y, f, w, 0, i, blind)
        for i, (x, w) in enumerate([(-13.3, 2), (-10, 2.8), (-5.8, 1.7), (-2.4, 1.9)]):
            window(m, north, .45-x, f, w, 1, i)
        for i, (y, w) in enumerate([(-2.1, .9), (1.8, 1.4), (6.3, 1.6), (10.9, 3.2)]):
            if f > 2 or (y > 9 and f > 1):
                window(m, east, y+8.55, f, w, 2, i)
        if m.detail:                       # precast joints
            for face in (west, north):
                for z in (FIRST+STEP*f-.12, FIRST+STEP*f+TALL+.1):
                    face.panel(face.length/2, z, face.length, .05, SHADE, .035)
    if m.detail:
        for s in (6.2, 11.1, 15.2, 19.5, 24.5, 29.6):
            west.panel(s, 4.4, .045, 21.6, SHADE, .03)
    # Shallow glazed projection at the Rodman Street corner
    bay(m, m.wall((-14.6, 25.25), (-23.3, 25.25)), .72, 3, 3)


def bay(m, face, depth, units, side):
    """Projecting stack of metal and glass, cut into separate rooms."""
    w = face.length
    face.box(w/2, 3.9, w, depth, 21.05, SILVER, -depth/2, top=ROOF)
    for f in range(6):
        z = FIRST+STEP*f
        if m.detail:
            face.box(w/2, z-.33, w+.16, .2, .24, SILVER, .04)
            face.panel(w/2, z-.72, w, .3, SHOP, .05)
            face.box(w/2, z+TALL, w+.1, .13, .1, SILVER, .03)
        for i in range(units):
            lit = occupied(side, i, f)
            q = w/units
            tint = warm(LAMPS[(i+f) % 3]) if lit else GLASS
            face.panel(q*(i+.5), z, q-.14, TALL-.04, tint, .06)
            if m.detail:
                face.panel(q*(i+.5), z+.7, q, .075, FRAME, .11)
                face.panel(q*(i+.5), z, .07, TALL, FRAME, .11)


def corner(m):
    """Dark metal frame, set back from the limestone, around the glass bay."""
    ring = rect(-23.1, -12.3, .45, -8.55)
    m.prism(ring, 3.9, 25.02, DARK, cap=ROOF)
    south, _, _, west = m.walls(ring)
    for f in range(6):
        window(m, west, 2, f, 2.85, 4, 0)
        for i, (x, w) in enumerate([(-6.55, 1.6), (-1.9, 2.9)]):
            window(m, south, x+23.1, f, w, 5, i)
        if m.detail:
            west.panel(1.87, FIRST+STEP*f+TALL+.32, 3.74, .05, "565a60", .04)
    bay(m, m.wall((-22.6, -13.1), (-7.5, -13.1)), .8, 6, 6)
    side = m.wall((-22.6, -12.3), (-22.6, -13.1))
    for f in range(6):
        side.panel(.4, FIRST+STEP*f, .56, TALL-.04, GLASS, .05)


def south_street(m):
    """Four storeys of dark brick step down toward the row houses."""
    x0, x1 = .45, 42.85
    m.prism(rect(x0, -12.7, x1, 4.7), 3.7, 14.92, BRICK, cap=False)
    m.prism(rect(x0, 4.7, x1, 6.6), 3.05, 11.33, BRICK, cap="77787a")
    m.prism(rect(x0, 6.6, 36, 8.85), -.3, 2.8, BRICK, cap="97948d")
    # Parapets to the street and east neighbour. The north side is almost flush.
    m.box((x0+x1)/2, -12.45, 14.92, x1-x0, .5, .8, BRICK_EDGE, top=CURB, bottom=False)
    m.quad((x1, -12.2, 15.72), (x1, 4.7, 15.72), (x1-.95, 4.7, 14.92), (x1-.95, -12.2, 14.92), CURB)
    m.quad((x1, -12.7, 14.92), (x1, 4.7, 14.92), (x1, 4.7, 15.72), (x1, -12.7, 15.72), BRICK_EDGE)
    m.tri((x1, 4.7, 14.92), (x1-.95, 4.7, 14.92), (x1, 4.7, 15.72), BRICK_EDGE)
    m.cap(rect(21.1, -12.2, x1-.95, 4.7), 14.92, ROOF)
    m.cap(rect(x0, -12.2, 21.1, 4.7), 14.94, SEDUM)
    face = m.wall((x0, -12.7), (x1, -12.7))
    bays = [(2.85, 3.5), (6.2, 2.4), (10.3, 2.5), (14.3, 2.9), (18.95, 3.5),
            (22.95, 2.2), (26.8, 2.3), (30.9, 3.6), (37.8, 3.4)]
    for f in range(3):
        for i, (x, w) in enumerate(bays):
            window(m, face, x-x0, f, w, 7, i)
        if m.detail:
            face.panel(face.length/2, FIRST+STEP*f+TALL+.16, face.length, .11, BRICK_EDGE, .05)
    # Rear windows are estimated behind the measured third-floor terrace.
    upper, lower = m.wall((x1, 4.7), (x0, 4.7)), m.wall((x1, 6.6), (x0, 6.6))
    for i in range(8):
        s = 2.8+i*5.25
        for f in range(3):
            window(m, upper if f == 2 else lower, s, f, 2.5, 8, i)
    if m.detail:
        for z in (11.8, 12.3):
            m.beam((x0, 6.5, z), (x1, 6.5, z), .035, STEEL, 4)
        for i in range(9):
            x = x0+.06+i*5.284
            m.box(x, 5.6, 11.33, .09, 1.85, 1.05, STEEL, bottom=False)


def shopfront(m, face, a, b, n, side, z0=.1, top=3.3):
    q = (b-a)/n
    face.panel((a+b)/2, z0, b-a, top-z0, FRAME, .04)
    for i in range(n):
        s = a+q*(i+.5)
        tint = warm("c2a27a") if (i*5+side*3) % 7 < 2 else SHOP
        face.panel(s, z0+.36, q-.12, top-z0-1.02, tint, .1)
        if m.detail:
            face.panel(s, z0+.06, q-.12, .24, OPAQUE, .1)
            face.panel(s, top-.57, q-.12, .5, OPAQUE, .1)


def street_level(m):
    # Recessed shops beneath the upper floors
    base = rect(-22.15, -11.3, .45, 24.1)
    m.prism(base, -.6, 3.9, DARK, cap=False)
    south, east, north, west = m.walls(base)
    east.panel(27.2, -.3, 16.4, 4.2, BRICK, .05)
    shopfront(m, west, 24.1-1.9, 35.1, 7, 0)
    west.panel(24.1-5.2, 0, 6.4, 3.9, BRICK, .06)
    shopfront(m, west, 24.1-18.8, 24.1-8.9, 5, 2, 0, 3.05)
    west.panel(2.6, 0, 5, 3.9, BRICK, .06)
    if m.detail:
        west.panel(2.6, 1, 3.8, 2.2, SHOP, .12)
    north.panel(north.length/2, -.1, north.length, 4, BRICK, .05)
    shopfront(m, south, .2, 22.4, 9, 3)
    m.prism(rect(.45, -12.2, 33.6, 6.6), -.6, 3.7, DARK, cap=False)
    shopfront(m, m.wall((.45, -12.2), (33.6, -12.2)), .5, 32.9, 12, 4)
    m.prism(rect(33.6, -12.7, 42.85, 6.6), -.6, 3.7, BRICK, cap=False)
    end = m.wall((33.6, -12.7), (42.85, -12.7))
    end.panel(4.2, -.3, 3.4, 3.3, OPAQUE, .06)
    if m.detail:
        for i in range(5):
            end.panel(4.2, .25+i*.55, 3.3, .05, "61666b", .11)
    # Columns and continuous dark fascia
    for y in (-8.9, -4, 1.4, 5.7, 9.6, 19.5, 24.1):
        m.box(-23.35, y, -.3, .62, .62, 4.2, DARK, top=False, bottom=False)
    for x in (-22.75, -15.2, -7.6, -.2):
        m.box(x, -11.95, -.55, .62, .62, 4.4, DARK, top=False, bottom=False)
    m.box(-23.5, .55, 3.62, .82, 18.1, .74, FASCIA)
    # South Street canopy wraps the corner. Its survey top is 3.9 m.
    m.box(4.3, -13.45, 3.52, 58, 2.3, .38, FASCIA, top=UNIT)
    m.box(-23.9, -10.42, 3.52, 1.6, 3.76, .38, FASCIA, top=UNIT)
    # Entrance canopy with plain, unlettered faces
    m.box(-25.4, 14.65, 2.98, 3.08, 8.5, .54, SILVER, top=UNIT)
    if m.detail:
        front = m.wall((-26.94, 18.9), (-26.94, 10.4))
        front.panel(4.25, 3.05, 8.1, .4, FRAME, .03)
        for y in (11.6, 14.65, 17.7):
            m.box(-25.4, y, 2.94, .5, .5, .045, warm("ffe0ae"))
    for x, y, r in ((-24.3, 14.6, 6.4), (-23, -4, 5), (-15, -13, 6), (-3, -13, 6), (11, -13, 6), (25, -13, 6)):
        m.light(x, y, 2.7, r, "ffcf94")


def condenser(m, x, y, z, w, d, h, fans=1):
    m.box(x, y, z, w, d, h, UNIT, bottom=False)
    if m.detail:
        for i in range(fans):
            m.column(x+(i-(fans-1)/2)*w/fans, y, z+h, min(w/fans, d)*.38, .04, FAN, 8)


def duct(m, path, z, w, h, tint=UNIT):
    for (a, b), (c, d) in zip(path, path[1:]):
        n = hypot(c-a, d-b)
        if abs(c-a) > abs(d-b):
            m.box((a+c)/2, b, z, n+w, w, h, tint, bottom=False)
        else:
            m.box(a, (b+d)/2, z+.006, w, n+w, h-.012, tint, bottom=False)


def rooftops(m):
    r = 24.92
    # Main air handlers on low curbs with the metal duct between them
    m.box(-11.4, 10.15, r, 2.8, 6, .35, CURB, bottom=False)
    m.box(-11.4, 10.15, r+.35, 3.05, 6.3, 1.68, "d3d4ce")
    m.box(-5.15, 6.4, r, 2.5, 7.4, .4, CURB, bottom=False)
    m.box(-5.15, 6.4, r+.4, 2.8, 7.7, 2.38, "b9b7ab")
    if m.detail:
        for x in (-5.8, -4.5):
            for y in (3.35, 4.65):
                m.column(x, y, r+2.78, .5, .05, FAN, 10)
        for i in range(4):
            m.box(-5.15, 6+i*1.1, r+2.78, 2.82, .06, .05, "8e8d84", bottom=False)
    duct(m, [(-9.2, 5.3), (-7.4, 5.3)], r, 1.7, 1.35)
    duct(m, [(-7.9, 6.7), (-7.9, 8.2)], r, 1.5, 1.45)
    m.column(-10, 4.4, r, .4, 1.1, "9a624e", 8)
    m.beam((-9.75, 13.45, r), (-9.75, 13.45, 28.1), .07, STEEL, 4)
    condenser(m, -5, 0, r, .95, .95, .95)
    condenser(m, -2.9, -.25, r, .95, .95, .9)
    m.box(-11.7, -1, r, .95, 1.5, .4, "a2654f", bottom=False)

    r = 14.92
    for x, h in ((6.2, 1.25), (12.7, 2)):
        m.box(x-.6, 1.75, r, 1.2, 1.1, h*.7, UNIT, bottom=False)
        m.box(x+.6, 1.75, r, 1.3, .95, h, UNIT, bottom=False)
    # Open steel stand and refrigerant lines
    for y in (-5.3, -2.2, .95):
        m.beam((21.2, y, r), (21.2, y, 16.92), .06, STEEL, 4)
        m.beam((24, y, r), (24, y, 16.92), .06, STEEL, 4)
        m.beam((21.2, y, 16.88), (24, y, 16.88), .07, STEEL, 4)
    m.beam((21.2, -5.3, 16.88), (21.2, .95, 16.88), .08, STEEL, 4)
    condenser(m, 27.1, .05, r, 2.4, .95, 1.42, 3)
    condenser(m, 29.9, -.2, r, .95, .95, 1.05)
    for x in (25.1, 26.5, 27.9, 29.2, 30.4):
        condenser(m, x, -2.75, r, .92, .85, .9)
    for y in (-1.05, -4.55):
        condenser(m, 33.5, y, r, 1, .95, .9)
    m.column(32.7, 1.5, r, .52, 1.42, UNIT, 10, cap=FAN)
    duct(m, [(41.7, .15), (37, .15), (37, -2.7)], r+.35, 1.05, 1.1)
    duct(m, [(36.9, -2.75), (39.6, -2.75), (39.6, -3.9)], r+.4, 1.15, 1.75)
    if m.detail:
        m.rail([(25.7, .7, r+.3), (25.7, 2.2, r+.3), (31.2, 2.2, r+.3), (32.5, .3, r+.3), (32.5, -4.4, r+.3)],
               .06, STEEL, 4)
        # Stepping stones and loose clumps on the sedum roof
        for i in range(22):
            m.box(1.1+i*.92, -.45, r+.02, .62, .58, .08, "b8b5a8", bottom=False)
        for i in range(13):
            m.box(20.85, 3.9-i*.76, r+.02, .56, .52, .08, "b8b5a8", bottom=False)
        for i in range(90):
            x, y = 1.2+(i*7.31) % 18.6, -11.6+(i*4.47+i*i*.13) % 15.6
            if abs(y+.45) > .8 and not (y > .7 and (abs(x-6.2) < 1.8 or abs(x-12.7) < 1.8)):
                k = .32+(i*5 % 7)*.055
                m.box(x, y, r+.02, k*1.3, k, .1, ("687046", "746b41", "6f7d4c")[i % 3], i, bottom=False)


def build(m):
    street_level(m)
    broad_street(m)
    corner(m)
    south_street(m)
    rooftops(m)
