"""Criminal courts tower at 210 West Temple Street, Los Angeles.

Local -Y is Temple Street, +Y is Grand Park, +X is Broadway and -X is Spring
Street. Elevations count from 98.0 m, a middle value for the sloping block.
"""
from art import glass, metal, pavers, rectangle, warm

PLACE = dict(name="Clara Shortridge Foltz Criminal Justice Center",
             at=[-118.243445784, 34.054970834], angle=142.15,
             group="attraction", view=[0, 0, 40, 18.0, 60, 68], detail=90,
             replace=[[-48.36, -26.98, 48.36, 26.98]],
             lot=dict(ground=[-49.4, -28, 49.4, 28], surface="plaza"))

CONCRETE = "e6dac2"
PALE = "eee5d1"
SHADE = "b5ab99"
SOFFIT = "8f8779"
ROOF = "dcdad3"
PLANT = "cfcbc1"
LOUVRE = metal("8b8d8b")
STEEL = metal("a9adad")
GLASS = glass("2f3a42")
LOBBY = glass("39444a")
ROOMS = [warm("6f675a"), warm("5f625f"), warm("78694f")]

BAY = 1.524                     # five feet, from the survey
HX, HY = 48.36, 26.97           # ledge faces
EX, EY = 30*BAY, 16*BAY         # last fin on each side
DEPTH = 1.05                    # fins stand this far off the glass
GX, GY = HX-DEPTH, HY-DEPTH
# Tops of the projecting ledges
LEDGES = [10.05, 13.9, 17.8, 21.55, 25.5, 29.3, 33.25, 37.05, 40.9,
          44.85, 48.6, 52.55, 56.35, 60.2, 64.05, 67.95, 72.3, 76.7]
ROOF_Z, CROWN = 77.8, 81.35
SOFFIT_Z = 8.4


def octagon(inset=0):
    """Ledges run past the last fin and cut across the corner."""
    x, y = HX-inset, HY-inset
    c = .586*inset
    a, b = EX+.12-c, EY+.12-c
    return [(-a, -y), (a, -y), (x, -b), (x, b), (a, y), (-a, y), (-x, b), (-x, -b)]


def notched(gx=GX, gy=GY):
    """Glass line with a re-entrant corner behind each open balcony."""
    a, b = EX, EY
    return [(-a, -gy), (a, -gy), (a, -b), (gx, -b), (gx, b), (a, b),
            (a, gy), (-a, gy), (-a, b), (-gx, b), (-gx, -b), (-a, -b)]


def faces(m, inset=0):
    """Temple Street, Broadway, the park, Spring Street. Bays are centred."""
    x, y = HX-inset, HY-inset
    return [(m.wall((-EX, -y), (EX, -y)), 60), (m.wall((x, -EY), (x, EY)), 32),
            (m.wall((EX, y), (-EX, y)), 60), (m.wall((-x, EY), (-x, -EY)), 32)]


def ring(m, outer, inner, z, top, tint, under=SOFFIT, back=False):
    m.sides(outer, z, outer, top, tint)
    m.cap(outer, top, PALE, [inner[::-1]])
    m.cap(outer[::-1], z, under, [inner])
    if back:
        m.sides(inner[::-1], z, inner[::-1], top, tint)


def ledges(m):
    outer, core = octagon(), notched(GX-.05, GY-.05)
    for i, top in enumerate(LEDGES):
        bottom = SOFFIT_Z if i == 0 else top-1.02
        m.sides(outer, bottom, outer, top, CONCRETE)
        # The shallow walks behind the ledge face, above and below
        # and, at the top, the full walk between the roof screen and the roof
        inner = rectangle(0, 0, 2*EX, 2*EY+1) if top == LEDGES[-1] else core
        m.cap(outer, top, PALE, [inner[::-1]])
        if i:
            m.cap(outer[::-1], bottom, SOFFIT, [core])
    m.cap(outer[::-1], SOFFIT_Z, SHADE)
    ring(m, octagon(), octagon(1.4), CROWN-.32, CROWN, CONCRETE, SHADE, True)


def fins(m):
    width = .23 if m.detail else .27
    for face, bays in faces(m, .045):
        for i in range(bays+1):
            s = i*BAY
            l, r = s-width/2, s+width/2
            a, b = (LEDGES[0], CROWN-.32)
            m.quad(face.pt(l, a), face.pt(r, a), face.pt(r, b), face.pt(l, b), PALE)
            m.quad(face.pt(l, a, -1), face.pt(l, a), face.pt(l, b), face.pt(l, b, -1), CONCRETE)
            m.quad(face.pt(r, a), face.pt(r, a, -1), face.pt(r, b, -1), face.pt(r, b), CONCRETE)


def rooms(m):
    """Occupied rooms span one to three bays and stay dark elsewhere."""
    for j, (face, bays) in enumerate(faces(m, DEPTH)):
        for f, z in enumerate(LEDGES[:-1]):
            i = (f*5+j*3) % 4
            while i < bays:
                h = (i*37+f*101+j*59+i*f*13) % 97
                n = min(1+h % 3, bays-i)
                if h < 17:
                    s = (i+n/2)*BAY
                    face.panel(s, z+.12, n*BAY-.28, 1.98, ROOMS[(h+f) % 3], .05)
                i += n+2+h % 2


def tower(m):
    glazing = notched()
    m.sides(glazing, LEDGES[0], glazing, LEDGES[-1], GLASS)
    ledges(m)
    fins(m)
    rooms(m)
    for face, bays in faces(m, .12):
        for i, z in enumerate(LEDGES[:-1]):
            # Slender transom, then a coffer in shadow under the next ledge
            if m.detail or i % 2 == 0:
                face.panel(face.length/2, z+2.12, face.length, .15, CONCRETE, .02)
    if m.detail:
        for face, bays in faces(m, .16):
            for z, up in zip(LEDGES, LEDGES[1:]):
                a, b = z+2.27, face.length
                m.quad(face.pt(0, a), face.pt(b, a), face.pt(b, a, -.82), face.pt(0, a, -.82), SHADE)
        for face, bays in faces(m, DEPTH):
            for z, up in zip(LEDGES, LEDGES[1:]):
                face.panel(face.length/2, z+2.27, face.length, up-z-3.29, SHADE, .06)
                face.panel(face.length/2, z+.58, face.length, .07, STEEL, .11)
    # Pier in each open corner
    for x in (-1, 1):
        for y in (-1, 1):
            m.box(x*(EX+.28), y*(EY+.28), LEDGES[0], .95, .95, LEDGES[-1]-LEDGES[0],
                  CONCRETE, top=False, bottom=False)
    # Solid panels behind the fins of the roof screen
    for face, bays in faces(m, 1.0):
        s = face.length
        m.quad(face.pt(0, LEDGES[-1]), face.pt(s, LEDGES[-1]),
               face.pt(s, CROWN-.32), face.pt(0, CROWN-.32), CONCRETE)
        m.quad(face.pt(s, LEDGES[-1], -.12), face.pt(0, LEDGES[-1], -.12),
               face.pt(0, CROWN-.32, -.12), face.pt(s, CROWN-.32, -.12), SHADE)


def arcade(m):
    m.box(0, 0, .03, 2*HX, 2*HY, .1, pavers("bdb5a6"), bottom=False)
    m.box(0, 0, .13, 2*42.7, 2*21.4, .75, SHADE, bottom=False)
    m.box(0, 0, .88, 2*42.2, 2*20.9, SOFFIT_Z-.88, LOBBY, top=False, bottom=False)
    for i in range(16):
        for y in (-25.35, 25.35):
            m.box(-EX+i*4*BAY, y, .13, .95, 1.5, SOFFIT_Z-.13, PALE, top=False, bottom=False)
    for i in range(1, 8):
        for x in (-46.75, 46.75):
            m.box(x, -EY+i*4*BAY, .13, 1.5, .95, SOFFIT_Z-.13, PALE, top=False, bottom=False)
    corners = [(-42.2, -20.9), (42.2, -20.9), (42.2, 20.9), (-42.2, 20.9)]
    for j, face in enumerate(m.walls(corners)):
        bays = 14 if j % 2 == 0 else 7
        w = face.length/bays
        for i in range(bays):
            if (i*5+j*3) % 7 < 2 or j == 0 and i in (6, 7):
                face.panel((i+.5)*w, 1.05, w-1.1, 3.3, warm("80735c"), .06)
            if m.detail:
                face.box(i*w, .88, .55, .5, SOFFIT_Z-.88, CONCRETE, .18, top=False)
                face.panel((i+.5)*w, 4.45, w-.55, .2, STEEL, .1)
        if m.detail:
            for i in range(1, bays, 2):
                m.light(*face.xy(i*w, 2.1), 7.7, 5.5, "ffd9a0")
    # Steps to the doors on Temple Street
    if m.detail:
        for i in range(4):
            m.box(0, -21.4-.35*(4-i)/2, .13+i*.187, 14, .35*(4-i), .187, PALE, bottom=False)


def roof(m):
    m.prism(rectangle(0, 0, 2*EX, 2*EY+1), LEDGES[-1]-.1, ROOF_Z, CONCRETE, cap=ROOF)
    # Five plant rooms, from the survey's level roof planes
    blocks = [(20.9, 40, 2.8, 18.6, 83.15), (20.9, 40, -18.6, -2.8, 83.15),
              (-12.2, 12.2, -18.7, -2.4, 85.55),
              (-40.1, -21, 2.8, 18.6, 83.15), (-40.1, -21, -18.6, -2.8, 83.15)]
    for x0, x1, y0, y1, top in blocks:
        x, y, w, d = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
        m.box(x, y, ROOF_Z, w, d, top-ROOF_Z, PLANT, top=ROOF, bottom=False)
        if m.detail:
            m.box(x, y, top-.02, w+.3, d+.3, .16, PALE, top=ROOF)
            for face in m.walls([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]):
                for t in (.27, .73):
                    face.panel(face.length*t, ROOF_Z+1.5, face.length*.3, 2.4, LOUVRE, .05)
            for t in (-.27, .27):
                m.box(x+t*w, y+.12*d, top+.14, 2.2, 1.7, .62, STEEL, bottom=False)
    # Pipe runs and low equipment in the slots between the end rooms
    m.box(31, 0, ROOF_Z, 16, 3.6, 1.15, STEEL, bottom=False)
    # Cooling platform beside Spring Street
    m.box(-29.9, .7, 86.3, 8.2, 6.6, .42, STEEL)
    for x, y in ((-33.4, -2), (-33.4, 3.5), (-26.4, -2), (-26.4, 3.5)):
        m.box(x, y, ROOF_Z, .34, .34, 86.3-ROOF_Z, STEEL, top=False, bottom=False)
    for x in (-32.1, -29.9, -27.7):
        m.box(x, .8, 86.72, 1.8, 5.4, 1.98, PLANT, top=LOUVRE, bottom=False)
    # Leaning aerial, the highest point
    m.beam((-28, -1.3, 86.7), (-25, -1, 94.3), .14, STEEL, 5 if m.detail else 3)
    if m.detail:
        m.beam((-25.4, -1, 93.2), (-24.6, -1.9, 93.9), .09, STEEL, 4)
        for y in (-2.6, 4):
            for z in (87.2, 87.75):
                m.beam((-34, y, z), (-25.8, y, z), .035, STEEL, 3)
    # Raised deck in the corner by Spring Street and the park
    m.box(-43.1, 20.2, 81.1, 5.6, 7.8, .28, STEEL)
    for x, y in ((-45.4, 16.8), (-40.8, 16.8), (-45.4, 23.6), (-40.8, 23.6)):
        m.box(x, y, ROOF_Z, .22, .22, 3.3, STEEL, top=False, bottom=False)


def build(m):
    arcade(m)
    tower(m)
    roof(m)
