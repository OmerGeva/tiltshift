"""Ten Museum Park, 1040 Biscayne Boulevard, Miami.

A white concrete lattice around a teal glass slab, on a glazed office podium.
+X looks to the bay, +Y to NE 11th Street. The angle is applied by PLACE.
"""
from art import glass, metal, pavement, rectangle, warm, water, window

U, V = 22.45, 13.75          # outside face of the frame
ROOF, FRAME = 160.9, 159.95  # crown ring
DECK = 32.5                  # podium terrace
STOREY = 3.03
FIRST = 38.45                # first apartment slab
BANDS = [FIRST+STOREY*10*i for i in range(4)]
TERRACE = 152.9
WEST, EAST, SOUTH, NORTH = -37, 29.4, -20.5, 10.2

PLACE = dict(name="Ten Museum Park", at=[-80.190130378, 25.784626683], angle=2.05,
             group="attraction", view=[0, 0, 80, 17.75, 62, -112], detail=54,
             replace=[[[WEST, SOUTH], [EAST, SOUTH], [EAST, NORTH], [U, NORTH], [U, V],
                       [-U, V], [-U, NORTH], [WEST, NORTH]]])

WHITE = "f1f1ec"
SHADE = "d9dcda"
SOFFIT = "c3c9c9"
TEAL = glass("86b1b0")
DEEP = glass("5f8b8f")
OFFICE = glass("4b6d7c")
RAIL = glass("b4d0d0")
MULLION = metal("c9d2d1")
GREY = metal("8d9593")
SCREEN = "cbd9d8"
STONE = pavement("d8cfbd")
ROOFING = "dadcd8"
PLANT = metal("a9afad")
HEDGE = "55753f"
TIMBER = "9b6947"
POOL = water("4fb6c4")
LAMPS = [warm("63878a"), window("6a8f92"), warm("5c8084")]


def occupied(face, bay, floor):
    """The same rooms are lit in both versions."""
    n = (face*37+bay*17+floor*29+(floor*floor*7+bay*bay*5) % 13) % 41
    return LAMPS[n % 3] if n < 7 else None


def ledge(face, s, z, w, depth, h, tint, out=0, under=None, ends=True):
    """A slab projecting from a wall. Its hidden back is left out."""
    a, b, back = s-w/2, s+w/2, out-depth
    q, p = face.model.quad, face.pt
    q(p(a, z, out), p(b, z, out), p(b, z+h, out), p(a, z+h, out), tint)
    q(p(a, z+h, out), p(b, z+h, out), p(b, z+h, back), p(a, z+h, back), tint)
    if under is not False:
        q(p(a, z, back), p(b, z, back), p(b, z, out), p(a, z, out), under or SOFFIT)
    if ends:
        q(p(b, z, out), p(b, z, back), p(b, z+h, back), p(b, z+h, out), tint)
        q(p(a, z, back), p(a, z, out), p(a, z+h, out), p(a, z+h, back), tint)


def block(m, x0, y0, x1, y1, z, top, tint, cap=None):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, tint, top=cap or tint, bottom=False)


def slabs():
    """Apartment slabs as (floor number, height). Bands are drawn on their own."""
    return [(i, FIRST+STOREY*i) for i in range(38)]


def frame(m, faces):
    east, north, west, south = faces
    # Deep corner posts from the pavement to the crown.
    for x in (-1, 1):
        for y in (-1, 1):
            m.box(x*(U-.5), y*(V-.5), 0, 1, 1, FRAME, WHITE, top=False, bottom=False)
    for t in (7.05, 13.8, 20.55):
        x, y = east.xy(t, -1.25)
        m.box(x, y, DECK, 2.5, .68, FRAME-DECK, WHITE, top=False, bottom=False)
    x, y = west.xy(V, -.6)
    m.box(x, y, DECK, 1.2, .72, FRAME-DECK, WHITE, top=False, bottom=False)
    for z in BANDS:
        for face in faces:
            face.box(face.length/2, z-.3, face.length, 1.1, 1.0, WHITE, -.51)
    # The open ring at the top, four broad beams around the penthouse courts.
    block(m, -U, -V, U, -V+3.4, FRAME, ROOF, WHITE)
    block(m, -U, V-3.4, U, V, FRAME, ROOF, WHITE)
    block(m, -U, -V+3.4, -U+3.8, V-3.4, FRAME, ROOF, WHITE)
    block(m, U-4.5, -V+3.4, U, V-3.4, FRAME, ROOF, WHITE)
    for y0, y1 in ((-V, -V+3.4), (V-3.4, V)):
        m.quad((-U, y1, FRAME), (U, y1, FRAME), (U, y0, FRAME), (-U, y0, FRAME), SOFFIT)
    for x0, x1 in ((-U, -U+3.8), (U-4.5, U)):
        m.quad((x0, V-3.4, FRAME), (x1, V-3.4, FRAME), (x1, 3.4-V, FRAME), (x0, 3.4-V, FRAME), SOFFIT)


def body(m):
    """Glass volume. Balcony corners are cut from the west end."""
    x0, x1, y = -U+.75, U-2.6, V-.55
    ring = [(x0+3, -y), (x1, -y), (x1, y), (x0+3, y), (x0+3, 9.7), (x0, 9.7), (x0, -9.7), (x0+3, -9.7)]
    m.prism(ring, FIRST, TERRACE, DEEP, cap="d3cdbf", bottom=False)
    m.cap(ring[::-1], FIRST, SOFFIT)
    # The lobby behind the terrace columns and the lower shaft.
    block(m, -14, -8.5, 15, 9.5, DECK, FIRST, WHITE)


def east_face(m, face):
    glassline = -2.55
    bays = [(3.95, 5.45), (10.42, 6.05), (17.18, 6.05), (23.65, 5.45)]
    inner = (1, 2)
    for f, z in slabs():
        band = f % 10 == 0
        top = f > 30
        for b, (s, w) in enumerate(bays):
            # Centre bays run a floor out of step with the outer bays.
            here = (f % 2 == 1) if (b in inner or top) else (f % 2 == 0)
            if not band and here:
                ledge(face, s, z-.3, w+.7, 2.6, .34, WHITE, -.08, ends=False)
            if here or band:
                if m.detail:
                    face.panel(s, z+.62, w+.4, .55, RAIL, -.12)
                    face.panel(s, z+1.12, w+.4, .09, WHITE, -.1)
            elif m.detail:
                face.panel(s, z-.15, w+.8, .26, MULLION, glassline+.07)
            tint = occupied(0, b, f)
            if tint:
                side = -1 if (f+b) % 2 else 1
                face.panel(s+side*w*.24, z+.15, w*.42, 2.4, tint, glassline+.09)
    if m.detail:
        for s, w in bays:
            for k in (-.27, 0, .27):
                face.panel(s+k*w, FIRST, .09, TERRACE-FIRST, MULLION, glassline+.05)


def west_face(m, face):
    glassline = -.75
    for f, z in slabs():
        band = f % 10 == 0
        for b, s in enumerate((2.45, face.length-2.45)):
            if not band:
                ledge(face, s, z-.28, 4.1, 3.6, .3, WHITE, -.06, ends=False)
                if m.detail:
                    # The other side of the same corner balcony.
                    end = 1 if b == 0 else -1
                    y = end*(V-.07)
                    p = [(-U+1, y, z-.28), (-U+3.8, y, z-.28), (-U+3.8, y, z+.02), (-U+1, y, z+.02)]
                    m.quad(*(p if end < 0 else p[::-1]), WHITE)
            if m.detail:
                face.panel(s, z+.45, 3.9, .7, RAIL, -.1)
                face.panel(s, z+1.12, 3.9, .08, WHITE, -.08)
        for b, s in enumerate((9.0, 18.5)):
            if m.detail and not band:
                face.panel(s, z-.12, 8.6, .2, MULLION, glassline+.06)
            tint = occupied(2, b, f)
            if tint:
                face.panel(s+(-2.86, 0, 2.86)[(f*2+b) % 3], z+.12, 2.65, 2.6, tint, glassline+.08)
    # Pale full-height panes alternate with darker ones.
    for s in (6.14, 11.86, 15.64, 21.36):
        face.panel(s, FIRST, 2.7, TERRACE-FIRST, TEAL, glassline+.035)
    if m.detail:
        for s in (4.7, 7.57, 10.43, 17.07, 19.93, 22.8):
            face.panel(s, FIRST, .1, TERRACE-FIRST, MULLION, glassline+.07)


def long_face(m, face, side):
    """The narrow streets show a mostly solid wall, cut by vertical strips.
    s runs from the bay end on the north and from the city end on the south."""
    def at(s):
        return s if side == 1 else face.length-s
    base = 0 if side == 1 else 24.8
    # Two solid runs, with a shadowed slot of small balconies between them.
    for a, b in ((3.6, 5.1), (10.0, 23.0), (28.6, 33.4)):
        w = b-a
        face.box(at((a+b)/2), base, w, .8, TERRACE-base, WHITE, -.52, top=WHITE)
    louvre = at(7.55)
    face.panel(louvre, base, 4.9, TERRACE-base, GREY, -.42)
    slot = at(25.8)
    if side == 1:
        face.panel(slot, base, 5.6, FIRST-base, SHADE, -.46)
        face.panel(at(37), base, 7.2, FIRST-base, SHADE, -.46)
        face.panel(at(2.3), base, 2.6, DECK-base, SHADE, -2.5)
    face.panel(at(36.0), FIRST, 4.6, TERRACE-FIRST, TEAL, -.45)
    for f, z in slabs():
        band = f % 10 == 0
        if not band:
            ledge(face, slot, z-.28, 5.6, .5, .95 if f % 2 else .34, WHITE, -.1, ends=False)
            if m.detail:
                face.panel(at(36.0), z-.12, 4.6, .2, MULLION, -.41)
                face.panel(at(40.0), z-.28, 2.4, .32, WHITE, -.4)
        if m.detail:
            face.panel(at(14.2), z+1.0, 1.15, 1.25, DEEP, -.08)
            face.panel(at(20.3), z+1.0, 1.15, 1.25, DEEP, -.08)
        tint = occupied(side, 1, f)
        if tint:
            face.panel(at(36.0+(-1.1 if f % 2 else 1.1)), z+.12, 2.1, 2.55, tint, -.38)
        tint = occupied(side, 4, f)
        if tint:
            face.panel(at((14.2, 20.3)[f % 2]), z+1.0, 1.15, 1.25, tint, -.055)
        tint = occupied(side, 7, f)
        if tint:
            face.panel(slot+(1.3 if f % 2 else -1.3), z+.8, 1.7, 1.7, tint, -.47)
    if m.detail:
        z = base+.6
        while z < TERRACE-1:
            face.panel(louvre, z, 4.7, .62, SHADE, -.34)
            z += 1.515


def crown(m, faces):
    east, north, west, south = faces
    # Penthouse walls stop short of the ring, so sky shows through the corners.
    block(m, -11.6, -10.2, 12.3, 10.2, TERRACE, 156.2, WHITE, ROOFING)
    for y0, y1 in ((-10.4, -9.9), (9.9, 10.4)):
        block(m, -11.6, y0, 12.3, y1, 156.2, FRAME, WHITE)
    block(m, 11.8, -10.2, 12.3, 10.2, 156.2, 160.3, WHITE)
    block(m, -11.7, -10.2, -11.3, 10.2, 156.2, 160.3, WHITE)
    # Terrace rooms and private pools at both ends.
    block(m, -18.6, -2.2, -12.2, 3.7, TERRACE, 155.6, WHITE, TIMBER)
    block(m, 12.3, -.7, 17.9, -.3, TERRACE, 155.8, WHITE)
    for x, y in ((-16.7, 7.4), (-16.7, -7.4), (15.4, 7.8), (15.4, -7.8)):
        block(m, x-1.9, y-2.1, x+1.9, y+2.1, TERRACE, TERRACE+.35, WHITE, POOL)
    # Louvred plant enclosure and the paired cooling fans measured from above.
    block(m, -11.5, -4.4, 5.5, 5.9, 156.2, 162.65, SHADE, PLANT)
    block(m, 3.0, -9.5, 11.0, -4.5, 156.2, 162.4, PLANT, GREY)
    for x in (5, 9):
        m.column(x, -7, 162.4, 1.75, .45, "6b7371", 14 if m.detail else 8)
    block(m, -9.4, -2.6, -6.6, 1.6, 162.65, 163.5, WHITE)
    block(m, 1.6, -1.4, 4.4, 2.4, 162.65, 163.3, SHADE)
    if m.detail:
        for x in (5, 9):
            for a in (0, 1.571):
                m.box(x, -7, 162.86, 3.1, .3, .06, SHADE, angle=a, bottom=False)
        for x, y, w, d, h in ((-4.6, 2.9, 2.3, 2.1, .75), (-3.8, -2, 3.2, 1.3, .55), (-.9, 3.4, 1.5, 2.4, .62)):
            m.box(x, y, 162.65, w, d, h, SHADE, bottom=False)
        for i in range(4):
            m.box(7+i*1.15, 3.2, 156.2, .55, 7.2, 2.2, PLANT, bottom=False)
        for x in (-15.6, 15.4):
            m.box(x, 4.3 if x > 0 else 0, TERRACE if x > 0 else 155.6, 2, .8, .4, TIMBER, bottom=False)
    for s, w in ((3.95, 4.7), (10.42, 5.2), (17.18, 5.2), (23.65, 4.7)):
        east.panel(s, TERRACE+.1, w, 2.7, TEAL, -10.05)
    # Uprights that carry the ring past the open courts.
    for face in (north, south):
        for s in (3.8, 10.2, 23.1, 33.2, 38.4):
            t = s if face is north else face.length-s
            face.box(t, TERRACE, .75, 1, FRAME-TERRACE, WHITE, -.52)
    for face in faces:
        face.box(face.length/2, TERRACE-.45, face.length, 1.1, .8, WHITE, -.52)
        if m.detail:
            face.panel(face.length/2, TERRACE+.35, face.length-1.6, .85, RAIL, -.18)
            face.panel(face.length/2, TERRACE+1.2, face.length-1.6, .08, WHITE, -.16)


def curtain_wall(m):
    """Six tall office floors above an open white lobby, facing the bay."""
    face = m.wall((EAST, SOUTH), (EAST, NORTH))
    w = face.length
    level, step = 6.6, 4.24
    block(m, U-8, SOUTH, EAST, NORTH, level, DECK, WHITE, STONE)
    m.quad((U-8, NORTH, level), (EAST, NORTH, level), (EAST, SOUTH, level), (U-8, SOUTH, level), SOFFIT)
    face.panel(w/2, level+.25, w-.5, DECK-level-.35, OFFICE, .05)
    flank = m.wall((EAST, NORTH), (U, NORTH))
    flank.panel(flank.length/2, level+.25, flank.length-.4, DECK-level-.35, OFFICE, .05)
    for i in range(7):
        z = level+i*step-(.1 if i else 0)
        face.panel(w/2, z, w, .3, WHITE, .16)
        flank.panel(flank.length/2, z, flank.length, .3, WHITE, .16)
    n = 22
    for f in range(6):
        for i in range(n):
            if (i*7+f*11+i*i*3) % 29 < 3:
                face.panel(.25+(w-.5)*(i+.5)/n, level+f*step+.42, 1.22, 3.45, LAMPS[(i+f) % 3], .09)
    if m.detail:
        for i in range(n+1):
            face.panel(.25+(w-.5)*i/n, level, .12, DECK-level, WHITE, .13)
        for i in range(1, 5):
            flank.panel(flank.length*i/5, level, .12, DECK-level, WHITE, .13)
    # Street-level glass sits under the overhang.
    block(m, U-8, SOUTH, EAST-2.6, NORTH-1.2, 0, level, WHITE)
    lobby = m.wall((EAST-2.6, SOUTH), (EAST-2.6, NORTH-1.2))
    for i in range(6):
        s = 2.9+i*4.65
        lobby.panel(s, .25, 3.9, 4.9, warm("96836a") if i in (2, 3) else OFFICE, .06)
        if m.detail:
            for k in (-.65, .65):
                lobby.panel(s+k, .25, .1, 4.9, MULLION, .1)
            lobby.panel(s, 3.15, 3.9, .1, MULLION, .1)
    for i in range(5):
        x, y = face.xy(1+(w-2)*i/4, -.6)
        m.box(x, y, 0, .8, .8, level, WHITE, top=False, bottom=False)
    m.light(EAST-1.2, -5.5, 3, 8, "ffd6a0")


def garage(m):
    """Pale perforated parking levels toward NE 2nd Avenue."""
    block(m, WEST, SOUTH, U-8, NORTH, 0, DECK, WHITE, STONE)
    west = m.wall((WEST, NORTH), (WEST, SOUTH))
    north = m.wall((-U, NORTH), (WEST, NORTH))
    south = m.wall((WEST, SOUTH), (U-8, SOUTH))
    for face in (west, north):
        w = face.length
        face.panel(w/2, 6.4, w-1.2, 25.0, SCREEN, .05)
        cols = round((w-1.2)/3.15)
        for i in range(cols):
            s = .6+(w-1.2)*(i+.5)/cols
            for f in range(8):
                z = 6.75+f*3.08
                if m.detail:
                    face.panel(s, z, (w-1.2)/cols-.22, 2.72, "b3c7c7" if (i+f) % 2 else "bfd1d0", .09)
                    for k in range(3):
                        face.panel(s, z+.5+k*.72, (w-1.2)/cols-.75, .24, "7f979b", .12)
        if not m.detail:
            for f in range(8):
                face.panel(w/2, 7.5+f*3.08, w-1.8, 1.0, "a5bbbd", .1)
    # Two dark garage openings and a flush service door on the avenue.
    for s, wide in ((7.5, 6.2), (17.5, 6.2), (25.8, 2.4)):
        west.panel(s, 0, wide, 4.3 if wide > 3 else 2.6, "535d60", .06)
    # Only the top of this side clears the lower neighboring podium.
    south.panel(south.length/2, 28.2, south.length-1.2, 2.5, SCREEN, .05)


def terrace(m):
    """Shared pool deck around the foot of the apartment frame."""
    for x0, y0, x1, y1 in ((WEST, SOUTH, WEST+.4, NORTH), (EAST-.4, SOUTH, EAST, NORTH),
                           (WEST+.4, SOUTH, EAST-.4, SOUTH+.4), (WEST+.4, NORTH-.4, -U, NORTH),
                           (U, NORTH-.4, EAST-.4, NORTH)):
        block(m, x0, y0, x1, y1, DECK, DECK+.75, WHITE)
    block(m, WEST+.5, SOUTH+.6, WEST+2.4, NORTH-.5, DECK, DECK+1.35, HEDGE)
    block(m, EAST-1.5, SOUTH+.6, EAST-.5, 4.6, DECK, DECK+1.1, HEDGE)
    block(m, -29.6, -15.6, -22.7, -9.4, DECK, DECK+.12, WHITE, POOL)
    block(m, 23.6, 5.6, 27.4, 8.8, DECK, DECK+.12, WHITE, POOL)
    for i, x in enumerate((-29, -24.2, -19.4, -14.6, -9.8, -5, -.2, 4.6, 9.4)):
        m.tree(x, -17.9+(i % 2)*.9, DECK, 6.6+(i*3 % 4)*.5, "palm")
    if m.detail:
        for i in range(8):
            m.box(-32.2, -6+i*1.75, DECK, 1.9, .65, .4, "ecebe4", bottom=False)
        for x, y in ((-26, 5.5), (-26, 1), (24.8, -3), (24.8, -8.5)):
            m.box(x, y, DECK, 1.8, 1.8, .45, TIMBER, bottom=False)
            m.box(x, y, DECK+.45, 1.5, 1.5, .4, HEDGE, bottom=False)


def arrival(m):
    """Flat canopy over the residents' door on NE 11th Street.
    The live map draws the drive below, so nothing stands in it."""
    block(m, -11.9, V-.1, .4, 18, 6.65, 7.15, WHITE)
    m.quad((-11.9, 18, 6.65), (.4, 18, 6.65), (.4, V, 6.65), (-11.9, V, 6.65), SOFFIT)
    wall = m.wall((.4, V), (-11.9, V))
    for i, s in enumerate((2.1, 6.15, 10.2)):
        wall.panel(s, .1, 3.5, 4.7, warm("9a866c") if i == 1 else OFFICE, .06)
        if m.detail:
            wall.panel(s, .1, .1, 4.7, MULLION, .1)
            wall.panel(s, 3.0, 3.5, .1, MULLION, .1)
    m.light(-5.7, 15.7, 4, 7, "ffd6a0")


def build(m):
    ring = rectangle(0, 0, 2*U, 2*V)
    south, east, north, west = m.walls(ring)
    faces = (east, north, west, south)
    garage(m)
    curtain_wall(m)
    # North shaft stands clear of the podium all the way to the street.
    block(m, -U+.75, NORTH-1, U-2.6, V-.55, 0, FIRST, WHITE)
    body(m)
    frame(m, faces)
    east_face(m, east)
    west_face(m, west)
    long_face(m, north, 1)
    long_face(m, south, 3)
    crown(m, faces)
    terrace(m)
    arrival(m)
