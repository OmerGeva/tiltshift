"""A white residential tower over a dark hotel base in Downtown Miami.

+Y points up the block, away from NE 2nd Street. The deck level between the
two volumes is open to the air. Sign panels are blank.
"""
from art import glass, metal, pavers, warm, washed, water


PLACE = dict(name="YOTEL Miami", at=[-80.189684463, 25.776448131], angle=1.85,
             group="attraction", view=[0, 0, 49, 18.45, 57, 74], detail=70,
             replace=[[-12.9, -19.9, 15.3, 20.25], [15.3, -19.9, 18.4, -11.2]])

WHITE = "ebe8e1"
TRIM = "f7f4ed"
SHADE = "cfccc5"
BASE = "3b414c"
JOINT = "2d323b"
CREAM = "d8cdbd"
SOFFIT = washed("ecdcc2")
GLASS = glass("4b6678")
DEEP = glass("2f3f4c")
FRAME = metal("a9b0b4")
RAIL = glass("8fa9b4")
STEEL = metal("9ba1a3")
FAN = metal("4c5254")
ROOF = "e4e3df"
PIER = washed("eee2d0")
LAMP = [warm("a08a68"), warm("8f8577"), warm("a88f74")]

GROUND, DECK, SOFFIT_Z, ROOF_Z, CROWN = 7.7, 37.0, 42.9, 93.7, 98.4
STOREY, STOREYS = 2.9375, 17
FIRST = 43.1
HOTEL_STOREY, HOTEL_STOREYS = 2.9, 10

# Outlines run anticlockwise from the southwest.
PODIUM = [(-12.9, -19.9), (18.4, -19.9), (18.4, -11.2), (12.2, -11.2), (12.2, 20.2), (-12.9, 20.2)]
TOWER = [(-10.7, -19.8), (12.05, -19.8), (12.05, 19.3), (3.2, 19.3), (3.2, 20.2),
         (-12.45, 20.2), (-12.45, -13.7), (-10.7, -13.7)]


def lamp(face, bay, floor, density):
    """Occupied rooms, scattered by facade, bay and floor. None when dark."""
    n = (face*37+bay*53+floor*71+bay*floor*19+face*floor*11+(bay+3)*(floor+5)**2*7) % 101
    return LAMP[n % 3] if n < density else None


def hotel_windows(m, face, id, places, floors=range(HOTEL_STOREYS)):
    for f in floors:
        z = GROUND+f*HOTEL_STOREY
        if m.detail:
            face.panel(face.length/2, z-.03, face.length, .06, JOINT, .03)
        for i, s in enumerate(places):
            tint = lamp(id, i, f, 15)
            if m.detail:
                face.panel(s, z+.66, 1.36, 1.72, FRAME, .045)
            face.panel(s, z+.74, 1.2, 1.56, tint or DEEP, .08)


def podium(m):
    m.sides(PODIUM, GROUND, PODIUM, DECK+.15, BASE)
    # The entrance loggia is cut back beneath the hotel rooms.
    back = [(-12.9, -17.1), (18.4, -17.1), (18.4, -11.2), (12.2, -11.2), (12.2, 20.2), (-12.9, 20.2)]
    m.sides(back, 0, back, GROUND, BASE)
    m.quad((-12.9, -17.1, GROUND), (18.4, -17.1, GROUND), (18.4, -19.9, GROUND),
           (-12.9, -19.9, GROUND), SOFFIT)
    front = m.wall((-12.9, -17.1), (18.4, -17.1))
    front.panel(front.length/2, .25, front.length-.5, GROUND-.3, CREAM, .03)
    m.box(2.75, -18.45, 0, 31.3, 2.7, .14, pavers("b9ada0"), bottom=False)
    for x in (-12.25, -6.1, 1.0, 8.1, 13.0, 17.75):
        m.box(x, -19.28, 0, 1.2, 1.2, GROUND, BASE, top=False, bottom=False)
        if m.detail:
            m.box(x, -19.92, 3.2, .26, .14, .62, washed("e8d8bd"))
    # Storefront bays. The central one has lilac interior light and an empty sign panel.
    for i, (s, w, tint) in enumerate(((3.6, 4.8, GLASS), (10.35, 5.0, washed("5a55a8")),
                                      (17.4, 5.0, GLASS), (23.45, 3.0, warm("a88f74")))):
        front.panel(s, .3, w, 5.7, tint, .09)
        if m.detail:
            n = max(2, round(w/1.05))
            for j in range(n+1):
                front.panel(s-w/2+j*w/n, .3, .09, 5.7, FRAME, .13)
            for z in (3.05, 3.55, 5.95):
                front.panel(s, z, w, .1, FRAME, .14)
    front.box(10.35, 3.95, 3.6, .16, 1.1, washed("d9c3e8"), .28)
    front.panel(28.7, .3, 1.2, 2.4, SHADE, .08)
    m.light(-2.5, -18.7, 3.2, 5.5, "b59cff")
    m.light(4.5, -18.7, 3.2, 4.2, "ffd9a6")

    south, tab_e, tab_n, east, north, west = m.walls(PODIUM)
    hotel_windows(m, south, 0, (1.7, 6.0, 9.5, 14.0, 17.5, 22.0, 25.5, 29.6))
    hotel_windows(m, tab_e, 1, (2.6, 6.1), range(3, HOTEL_STOREYS))
    hotel_windows(m, tab_n, 2, (3.1,), range(3, HOTEL_STOREYS))
    hotel_windows(m, east, 3, (3.2, 7.4, 10.9, 15.2, 18.7, 23.0, 26.5, 30.0), range(1, HOTEL_STOREYS))
    hotel_windows(m, north, 4, (4.0, 8.2, 16.9, 21.1), range(1, HOTEL_STOREYS))
    hotel_windows(m, west, 5, (2.2, 6.4, 9.9, 14.2, 17.7, 22.0, 25.5, 29.8, 33.3, 37.6))
    for s in (6.5, 16.0, 26.0, 35.0):
        west.panel(s, .5, 5.2, 4.6, DEEP, .05)
    # Low service roof beside the neighboring garden garage.
    m.box(13.75, 4.05, 0, 3.1, 30.5, 9.6, "8b8c8a", top="b9b8b3", bottom=False)


def pool_deck(m):
    m.cap(PODIUM, DECK+.15, pavers("c9c1b5"))
    # Clear railings follow the edge of the hotel volume.
    for (a, b) in zip(PODIUM, PODIUM[1:]+PODIUM[:1]):
        face = m.wall(a, b)
        face.panel(face.length/2, DECK+.15, face.length, 1.15, RAIL, -.12)
        m.wall(b, a).panel(face.length/2, DECK+.15, face.length, 1.15, RAIL, .12)
        face.box(face.length/2, DECK+1.3, face.length, .14, .1, TRIM, -.12)
    # Piers and core hold the residential floors over the open level.
    low, high = DECK+.15, SOFFIT_Z-DECK-.15
    for x in (-9.75, -3.75, 5.15, 11.1):
        m.box(x, -18.75, low, 1.9, 1.8, high, PIER, top=False, bottom=False)
    for x, ys in ((-11.6, (-12.8, -5.4, 2.0, 9.4)), (11.2, (-10.9, -2.5, 5.9))):
        for y in ys:
            m.box(x, y, low, 1.7, 1.8, high, PIER, top=False, bottom=False)
    m.box(-.2, 14.7, low, 24.5, 9.2, high, WHITE, top=False, bottom=False)
    m.box(.6, .8, low, 9.8, 18.8, high, washed("d8b98e"), top=False, bottom=False)
    # A long pool behind the street-side openings.
    m.box(-1, -13.2, low, 11.8, 4.6, .16, TRIM, bottom=False)
    m.box(-1, -13.2, low+.17, 11, 3.8, .05, water("39a7b8"), bottom=False)
    m.cap(TOWER[::-1], SOFFIT_Z, SOFFIT)
    for x, y in ((-6.7, -17), (.7, -17), (8, -17), (-10.6, -9), (-10.6, -1.7), (-10.6, 5.7), (9.8, 1.7)):
        m.light(x, y, DECK+.4, 4.4, "ffc988")
    # The southeast terrace has tables, planters and a timber shelter.
    m.box(18.0, -15.5, low, .55, 7.6, .75, "6f8a55", bottom=False)
    m.box(15.8, -18.3, low+2.4, 3.2, 2.2, .16, "9a7759")
    if m.detail:
        for x in (14.4, 17.2):
            for y in (-19.2, -17.4):
                m.box(x, y, low, .14, .14, 2.4, "9a7759", top=False, bottom=False)
        for x, y in ((14.4, -13), (16.3, -13), (14.4, -15.2), (16.3, -15.2)):
            m.column(x, y, low, .48, .74, "f0ede5", 8)
        for y in (-15.6, -10.8):
            for x in (-5, -2.4, .2, 2.8):
                m.box(x, y, low, .62, 1.6, .38, "e8dfd2", bottom=False)
        for y in (-15.6, -9.1, -1.7, 5.7):
            m.box(-12.35, y, low, .5, 3.6, .7, "6f8a55", bottom=False)


def strip(m, face, id, bay, s, width, floors=STOREYS, density=16, panes=0):
    """Stacked room glazing with a floor band and the same lamps in both meshes."""
    bottom = FIRST+.35
    face.panel(s, bottom, width, floors*STOREY-.55, GLASS, .035)
    for f in range(floors):
        z = FIRST+f*STOREY
        if f:
            face.panel(s, z-.17, width, .42, SHADE, .075)
        tint = lamp(id, bay, f, density)
        if tint:
            w = width if width < 2 else width/2-.12
            t = s if width < 2 else s+(width/4 if (f+bay)%2 else -width/4)
            face.panel(t, z+.32, w-.1, STOREY-.62, tint, .06)
    if m.detail:
        for i in range(1, panes):
            face.panel(s-width/2+i*width/panes, bottom, .085, floors*STOREY-.55, FRAME, .1)


def balcony(m, face, s, width, depth, floors=range(STOREYS)):
    for f in floors:
        z = FIRST+f*STOREY
        if m.detail:
            face.box(s, z-.18, width, depth, .2, TRIM, depth/2)
            face.panel(s, z+.02, width, 1.02, RAIL, depth)
            face.panel(s, z+1.04, width, .07, TRIM, depth+.01)
            for end in (-1, 1):
                a, b = face.xy(s+end*width/2), face.xy(s+end*width/2, depth)
                p, q = (b, a) if end > 0 else (a, b)
                m.quad((*p, z), (*q, z), (*q, z+1.08), (*p, z+1.08), RAIL)
        else:
            m.quad(face.pt(s-width/2, z-.18), face.pt(s-width/2, z-.18, depth),
                   face.pt(s+width/2, z-.18, depth), face.pt(s+width/2, z-.18), SHADE)
            face.panel(s, z-.18, width, 1.28, RAIL, depth)


def corner(m, x0, x1, y0, y1, outer):
    """The open balcony stacks turn both corners facing the street."""
    for f in range(STOREYS):
        z = FIRST+f*STOREY
        m.box((x0+x1)/2, (y0+y1)/2, z-.18, x1-x0, y1-y0, .2, TRIM)
        path = [(x0, y1), (x0, y0), (x1, y0)] if outer < 0 else [(x0, y0), (x1, y0), (x1, y1)]
        for a, b in zip(path, path[1:]):
            m.wall(a, b).panel(abs(b[0]-a[0]+b[1]-a[1])/2, z+.02, abs(b[0]-a[0]+b[1]-a[1]), 1.02, RAIL, 0)
            if m.detail:
                face = m.wall(a, b)
                m.wall(b, a).panel(face.length/2, z+.02, face.length, 1.02, RAIL, .03)
                face.panel(face.length/2, z+1.04, face.length, .07, TRIM, .02)


def tower(m):
    m.sides(TOWER, SOFFIT_Z, TOWER, ROOF_Z, WHITE)
    walls = m.walls(TOWER)
    south, east, north = walls[0], walls[1], walls[4]
    northeast, west, notch_s, notch_w = walls[2], walls[5], walls[6], walls[7]
    # Two outer groups and a wider central bay between broad white piers.
    for bay, (s, w, panes) in enumerate(((1.85, 1.6, 2), (4.95, 3.6, 4), (11.375, 5.6, 6),
                                       (17.8, 3.6, 4), (20.9, 1.6, 2))):
        strip(m, south, 0, bay, s, w, density=18, panes=panes)
    # East: measured balcony stacks alternate with flat room windows.
    # Distances run north from y = -19.8.
    for bay, (s, w, balconies) in enumerate(((2.6, 3.0, 0), (6.1, 1.8, 0), (9.7, 3.8, 1), (13.2, 1.7, 0),
            (16.5, 3.7, 1), (21.2, 3.2, 1), (24.4, 1.7, 0), (27.6, 3.7, 1), (31.4, 1.8, 0), (36.45, 5.1, 1))):
        strip(m, east, 1, bay, s, w, density=15, panes=2 if w < 3 else 3)
        if balconies:
            balcony(m, east, s, w, .66)
    # North balconies, west to east in the survey.
    for bay, (s, w) in enumerate(((1.6, 3.2), (7.3, 2.6), (12.2, 5.6))):
        strip(m, north, 2, bay, s, w, density=14, panes=3)
        balcony(m, north, s, w, .52)
    strip(m, northeast, 3, 0, 2.6, 1.8, panes=2)
    strip(m, northeast, 3, 1, 6.2, 1.8, panes=2)
    # The west rhythm is a simplified reading of the narrow vertical bays.
    for bay, (s, w, balconies) in enumerate(((1.9, 1.7, 0), (5.3, 1.7, 0), (8.6, 2.5, 1), (11.9, 1.7, 0),
            (15.3, 1.7, 0), (18.6, 2.5, 1), (21.9, 1.7, 0), (25.2, 1.7, 0), (28.5, 2.5, 1), (31.9, 1.7, 0))):
        strip(m, west, 4, bay, s, w, density=17, panes=2)
        if balconies:
            balcony(m, west, s, w, .3)
    strip(m, notch_w, 5, 0, 3.05, 4.4, density=19, panes=3)
    corner(m, -12.45, -10.7, -18.75, -13.7, -1)
    corner(m, 12.05, 13.65, -18.95, -15.3, 1)


def crown(m):
    # Parapets are hollow, so the lower roofs and plant remain visible above.
    outer = TOWER
    inner = [(-9.0, -17.8), (11.3, -17.8), (11.3, 18.5), (2.4, 18.5), (2.4, 19.4),
             (-11.7, 19.4), (-11.7, -12.9), (-9.0, -12.9)]
    m.sides(outer, ROOF_Z, outer, CROWN, WHITE)
    m.sides(inner[::-1], ROOF_Z, inner[::-1], CROWN, SHADE)
    m.cap(outer, CROWN, TRIM, holes=[inner])
    m.cap(inner, ROOF_Z, ROOF)
    # The street face has a recessed glazed top and a deep pale coping.
    south = m.wall(*TOWER[:2])
    for s, w in ((4.0, 6.2), (11.375, 5.6), (18.75, 6.2)):
        south.panel(s, 94.2, w, 2.35, metal("777d80") if w < 6 else GLASS, .04)
        if m.detail:
            for z in (94.7, 95.25, 95.8, 96.3):
                south.panel(s, z, w, .12, TRIM if w > 6 else STEEL, .08)
    m.box(.675, -19.75, 97.7, 23.4, 1.2, .55, TRIM)
    west = m.wall(TOWER[5], TOWER[6])
    for s in (4.2, 13.5, 24.0):
        west.panel(s, 94.9, 5.8, 2.0, STEEL, .04)
        if m.detail:
            for z in (95.3, 95.7, 96.1, 96.5):
                west.panel(s, z, 5.8, .11, FAN, .07)

    # Roof levels, from the 2024 returns.
    m.box(1.15, -14.65, ROOF_Z, 20.3, 6.3, 1.2, ROOF, bottom=False)
    m.box(-7.35, -3.7, ROOF_Z, 8.7, 15.2, 3.7, ROOF, top="f4f3ef", bottom=False)
    for y, d, top in ((5.5, 11.0, 104.35), (-4.15, 8.3, 101.15)):
        ring = [(-3, y-d/2), (4.2, y-d/2), (4.2, y+d/2), (-3, y+d/2)]
        well = [(-2.65, y-d/2+.35), (3.85, y-d/2+.35), (3.85, y+d/2-.35), (-2.65, y+d/2-.35)]
        m.sides(ring, ROOF_Z, ring, top+.95, WHITE)
        m.cap(ring, top+.95, TRIM, holes=[well])
        m.sides(well[::-1], top, well[::-1], top+.95, SHADE)
        m.cap(well, top, ROOF)
    # Cooling tower and the two long air handlers.
    m.box(-7.2, 9.7, ROOF_Z+.5, 3.5, 7.2, 5.1, STEEL, bottom=False)
    n = 16 if m.detail else 8
    for y in (7.9, 11.5):
        m.column(-7.2, y, 99.3, 1.4, .4, FAN, n)
    for y, d, h in ((6.75, 8.3, 3.15), (-3.75, 8.5, 2.6)):
        m.box(8.6, y, ROOF_Z, 2.7, d, h, metal("c3c7c6"), bottom=False)
        if m.detail:
            for k in (-1, 1):
                for j in (0, 1, 2):
                    m.column(8.6+k*.62, y+d/2-.75-j*1.15, ROOF_Z+h, .44, .16, FAN, 8)
    m.box(5.45, .8, ROOF_Z+.3, 1.1, 18.6, 1.2, STEEL, bottom=False)
    m.box(5.9, -14.5, 94.9, 5.6, 1.5, 1.2, STEEL, bottom=False)
    if m.detail:
        m.box(-6.2, -10.0, 97.4, 5.2, .8, .7, STEEL, bottom=False)
        m.box(1.0, 5.8, 104.35, 1.5, 2.6, .8, STEEL, bottom=False)
        m.box(.6, -3.6, 101.15, 1.9, 1.5, .75, STEEL, bottom=False)
        for x, y, z in ((-9.8, 1.7, 97.4), (-9, -2.4, 97.4), (-5.2, .8, 97.4), (-4, 16, 93.7), (3, 15.4, 93.7)):
            m.column(x, y, z, .22, .7, STEEL, 6)
        # The louvred row at the south roof edge.
        m.box(3.6, -17.1, 94.9, 5.4, .8, 1.6, STEEL, bottom=False)


def build(m):
    podium(m)
    pool_deck(m)
    tower(m)
    crown(m)
