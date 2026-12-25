"""Police Cantonment Complex, 391 New Bridge Road, Singapore.

Local frame: New Bridge Road lies on -Y, Cantonment Road on -X.
Plan extents follow machine-inferred Open Buildings shapes. Heights are
estimates from published storey counts at 4.1 m a floor.
"""
from math import cos, sin, tau
from art import circle, glass, metal, pavers, warm


def rect(w, s, e, n):
    return [(w, s), (e, s), (e, n), (w, n)]


FLOOR = 4.1
LOWER = rect(34, -19.6, 67.4, 16.2)      # 21-storey shoulder
UPPER = rect(13.7, -11.6, 61, 16.2)      # 25-storey shaft
FRONT = rect(-26.6, -28.9, 13.7, 1.7)    # pale block on New Bridge Road
WING = rect(-40.2, -13, -15.1, 42)       # Cantonment Road wing
SLAB = rect(-15.1, 1.7, -3, 50.6)        # blue slab behind the wing
SOUTH = rect(-15.1, 50.6, 15.3, 74.6)   # depth estimated from the southwest view
COURT = rect(-3, 1.7, 10, 50.6)
DRUM = (-34.2, -26.6)
DRUM_R = 11

PLACE = dict(name="Police Cantonment Complex", at=[103.83948, 1.27869],
             group="attraction", angle=206.4, view=[14, 6, 40, 18.05, 60, 182],
             anchor=[37, 2, 112], detail=62,
             replace=[LOWER, UPPER, FRONT, WING, SLAB, SOUTH, COURT,
                      circle(*DRUM, 9.4, 16)],
             lot=dict(ground=[(-41, -16.2), (-43.9, -23), (-43.9, -30.2), (-38.2, -36.2),
                              (-30.2, -36.2), (-24, -30.2), (14.9, -30.2), (14.9, -21),
                              (68.4, -21), (68.4, 17.2), (11, 17.2), (11, 49.8),
                              (16, 49.8), (16, 75.6), (-16, 75.6), (-16, 43),
                              (-41, 43)], surface="plaza"))

BLUE = glass("2f62a0")
PALE = glass("3d6fa8")
DEEP = glass("23477c")
NIGHT = glass("1c2836")
LINE = metal("23446f")
FRAME = metal("5e7fa6")
CLAD = "d9d6ce"
JOINT = "b9b6ae"
TRIM = "c3c1ba"
ROOF = "a5a49f"
LOUVRE = metal("303944")
STEEL = metal("9aa1a5")
UNIT = "b1b1ac"
FIN = "8c9296"


def occupied(face, floor, bay, seed, rate):
    n = (face*7919+floor*104729+bay*1299709+seed*15485863) & 0xffffffff
    n = (n ^ (n >> 13))*1274126177 & 0xffffffff
    return ((n ^ (n >> 16)) % 1000)/1000 < rate


def glazing(m, face, a, b, z, top, floors, seed, pitch=2.8, tint=BLUE, rate=.13, skin=True):
    """Blue curtain wall over part of a face, with single occupied rooms."""
    width, h = b-a, (top-z)/floors
    bays = max(1, round(width/pitch))
    w = width/bays
    if skin:
        face.panel((a+b)/2, z, width, top-z, tint, .07)
    for f in range(floors):
        for i in range(bays):
            s, base = a+(i+.5)*w, z+f*h
            if occupied(seed, f, i, floors, rate):
                face.panel(s, base+.55, w-.28, h-1.15, warm("426c9f"), .13)
            elif m.detail and occupied(seed+31, f, i, bays, .17):
                face.panel(s, base+.1, w-.1, h-.2, PALE if (f+i) % 3 else DEEP, .11)
    if m.detail:
        for f in range(1, floors):
            face.panel((a+b)/2, z+f*h-.09, width, .18, LINE, .17)
        for i in range(bays+1):
            face.panel(min(max(a+i*w, a+.06), b-.06), z, .12, top-z, LINE, .19)


def ribbon(m, face, a, b, z, h, seed, rate=.2):
    """A window strip in the pale cladding. Rooms light one at a time."""
    face.panel((a+b)/2, z, b-a, h, NIGHT, .07)
    n = max(1, round((b-a)/2.6))
    w = (b-a)/n
    for i in range(n):
        if occupied(seed, int(z), i, 5, rate):
            face.panel(a+(i+.5)*w, z+.15, w-.3, h-.3, warm("33475a"), .12)
        if m.detail and i:
            face.panel(a+i*w, z, .1, h, FRAME, .15)
    if m.detail:
        face.box((a+b)/2, z+h, b-a+.3, .8, .16, FIN, .42)


def coursing(m, face, z, top, step=2.05):
    if m.detail:
        n = int((top-z)/step)
        for i in range(1, n+1):
            face.panel(face.length/2, z+i*step, face.length, .11, JOINT, .04)


def parapet(m, ring, z, tint, h=.9):
    for face in m.walls(ring):
        face.box(face.length/2, z, face.length, .5, h, tint, -.25)


def tower(m):
    low, high = 21*FLOOR, 25*FLOOR
    m.prism(rect(34, -19.6, 67.4, 16.1), 0, low, BLUE, ROOF)
    m.prism(UPPER, 0, high, BLUE, ROOF)
    lower, upper = m.walls(LOWER), m.walls(UPPER)
    z = 5.2
    for j in (0, 1, 2):
        # The shaft shares the rear plane. Its own glazing covers the overlap.
        a = 27 if j == 2 else 0
        glazing(m, lower[j], 0, lower[j].length if not a else 6.4, z, low, 20, 11+j)
    glazing(m, lower[3], 27.8, lower[3].length, z, low, 20, 14, tint=DEEP, rate=.05)
    glazing(m, upper[0], 0, 20.3, z, low, 20, 21, tint=DEEP)
    glazing(m, upper[0], 0, upper[0].length, low, high, 4, 22)
    glazing(m, upper[1], 0, upper[1].length, low, high, 4, 23)
    glazing(m, upper[2], 0, upper[2].length, z, high, 24, 24)
    glazing(m, upper[3], 0, upper[3].length, z, high, 24, 25)
    # Mechanical floor louvres in groups of three.
    for face, start, end in ((lower[0], 0, 33.4), (lower[1], 0, 35.8), (upper[3], 0, 27.8)):
        for k in (-1, 0, 1):
            s = (start+end)/2+k*8.2
            face.panel(s, 44.4, 6.5, 3.5, LOUVRE, .24)
            if m.detail:
                for i in range(1, 6):
                    face.panel(s-3.25+i*6.5/6, 44.4, .1, 3.5, FRAME, .28)
    # Recessed dark lobby base with a pale band above it.
    for face, a, b in ((lower[0], 0, 33.4), (lower[1], 0, 35.8), (upper[0], 0, 20.3), (upper[2], 0, 47.3)):
        face.panel((a+b)/2, 0, b-a, 4.3, NIGHT, .07)
        face.box((a+b)/2, 4.3, b-a, .7, .9, TRIM, .2)
        if m.detail:
            for i in range(int((b-a)/5.4)+1):
                face.box(a+.5+i*(b-a-1)/int((b-a)/5.4), 0, .7, .5, 4.3, TRIM, .2)
    parapet(m, LOWER, low, FRAME, .8)
    parapet(m, UPPER, high, FRAME, .8)
    # Screened plant storey, set back all round.
    plant = rect(15.7, -9.6, 59, 14.2)
    m.prism(plant, high, high+5.5, LOUVRE, ROOF)
    for face in m.walls(plant):
        face.box(face.length/2, high+5.1, face.length+.3, .5, .4, STEEL, 0)
        if m.detail:
            n = round(face.length/3)
            for i in range(1, n):
                face.panel(face.length*i/n, high+.2, .16, 4.8, STEEL, .06)
    if m.detail:
        for x, y, w, d in ((25, 1, 9, 8), (39, 4, 8, 11), (50, 0, 7, 9)):
            m.box(x, y, high+5.5, w, d, .7, UNIT)
        m.box(63.9, -5, low, 2.6, 5, 2.6, UNIT)      # facade access cradle
        for y in (-17, -14.5):
            for x in (38, 43, 48, 53):
                m.ellipsoid(x, y, low+1.2, 1.2, 1, 1, "557245", 6, 4)
    # Whip aerials along the plant screen.
    for i, x in enumerate((16.2, 25, 33.5, 42, 50, 58.5)):
        for y in (-9.1, 13.7):
            h = 5.7 if (i+(y > 0)) % 3 == 0 else 4.6
            m.beam((x, y, high+5.4), (x, y, high+5.5+h), .13, STEEL, 4 if m.detail else 3)
            if m.detail:
                m.beam((x-.6, y, high+4.2+h), (x+.6, y, high+4.2+h), .07, STEEL, 3)


def front(m):
    top = 36.6
    m.prism(FRONT, 0, top, CLAD, ROOF)
    street, _, back, side = m.walls(FRONT)
    end = street.length
    coursing(m, street, 0, top)
    coursing(m, side, 0, top)
    # Blank panel where the emblem and name are mounted. No artwork.
    street.panel(5, 27.6, 5.2, 5.6, TRIM, .09)
    glazing(m, street, 10.4, end-.2, 18.6, 31.2, 3, 41, 2.2, PALE, .14)
    street.box((10.4+end)/2, 31.2, end-10.4, .6, .5, FRAME, .25)
    for i, z in enumerate((15.6, 11.7, 7.8)):
        ribbon(m, street, 10.4, end-.2, z, 1.5, 44+i)
    street.panel((10.4+end)/2, .1, end-10.4, 4.3, NIGHT, .07)
    # Return beside the tower, glazed between pale bands.
    corner = m.wall((13.7, -28.9), (13.7, -11.6))
    coursing(m, corner, 0, top)
    glazing(m, corner, .2, corner.length, 18.6, 31.2, 3, 48, 2.2, DEEP, .12)
    for i, z in enumerate((15.6, 11.7, 7.8)):
        ribbon(m, corner, .2, corner.length, z, 1.5, 51+i)
    for s, z, w, h in ((21, 31, 2, 2.8), (21, 25.7, 2, 2.6), (12.5, 25.7, 3.4, 2.2)):
        side.panel(s, z, w, h, NIGHT, .08)
        if m.detail:
            side.panel(s, z+h/2, w, .1, FRAME, .12)
    parapet(m, FRONT, top, CLAD)
    if m.detail:
        for x, y, w, d, h in ((-17, -10, 7, 9, 2.3), (-5, -15, 8, 6, 1.8), (4, -7, 6, 7, 2.6)):
            m.box(x, y, top, w, d, h, UNIT)


def drum(m):
    """Flared dark glass drum at the road junction, under a thin disc roof."""
    x, y = DRUM
    n = 36 if m.detail else 20
    base, top = 4.6, 22.6
    r0, r1 = 7.9, 10.3
    m.column(x, y, 0, 6.6, base, NIGHT, n)
    m.lathe(x, y, [(r0-.6, base-.5), (r0, base), (r1, top)], glass("22384f"), n)
    m.column(x, y, top, r1-.5, .9, LOUVRE, n)
    m.column(x, y, top+.9, 10.7, .65, metal("74818d"), n, cap=ROOF)

    def at(a, z, out=.1):
        r = r0+(r1-r0)*(z-base)/(top-base)+out
        return x+r*cos(a), y+r*sin(a), z

    k = 36
    for f in range(4):
        z = base+.6+f*4.4
        for i in range(k):
            if occupied(61, f, i, 9, .13):
                a, b = tau*(i+.1)/k, tau*(i+.9)/k
                m.quad(at(a, z), at(b, z), at(b, z+3.1), at(a, z+3.1), warm("3a516a"))
    if m.detail:
        for i in range(k):
            m.wire(at(tau*i/k, base), at(tau*i/k, top), .07, FRAME)
        for f in range(1, 4):
            z = base+f*4.5
            for i in range(k):
                m.wire(at(tau*i/k, z), at(tau*(i+1)/k, z), .06, FRAME)
        for i in range(10):
            a = tau*i/10
            m.column(x+7.4*cos(a), y+7.4*sin(a), 0, .35, base, TRIM, 8)


def wing(m):
    # Six-storey link beside the drum, a curved roof storey, then the taller pale block.
    link, block = rect(-40.2, -17, -26.6, 18), rect(-40.2, 18, -15.1, 42)
    m.prism(link, 0, 20.5, CLAD, ROOF)
    m.prism(rect(-26.6, 1.7, -15.1, 18), 0, 20.5, CLAD, ROOF)
    m.prism(block, 0, 30, CLAD, ROOF)
    face = m.wall((-40.2, 18), (-40.2, -17))
    coursing(m, face, 0, 20.5)
    for i, z in enumerate((16.2, 12.1, 8)):
        ribbon(m, face, 3, 25, z, 1.7, 71+i)
    glazing(m, face, 27.6, 34.6, 5, 20, 4, 75, 2.3, DEEP, .15)
    # Shallow vaulted roof over the set-back top storey.
    y0, y1, w, e = -11, 17.9, -37.2, -16
    arch = [(w-1.7+(e-w+1.7)*i/8, 24.6+2.3*sin(3.1416*(.18+.64*i/8))-1.2) for i in range(9)]
    m.prism(rect(w, y0, -26.6, y1), 20.5, 24.3, TRIM, False)
    m.prism(rect(-26.7, 1.8, e, y1), 20.5, 24.3, TRIM, False)
    end = m.wall((w, y1), (w, y0))
    ribbon(m, end, 2, end.length-2, 21.5, 2, 78, .25)
    for (a, za), (b, zb) in zip(arch, arch[1:]):
        south = y0-1.2 if b <= -26 else 1.7
        m.quad((a, south, za), (b, south, zb), (b, y1, zb), (a, y1, za), UNIT)
        m.quad((a, y1, za-.35), (b, y1, zb-.35), (b, south, zb-.35), (a, south, za-.35), TRIM)
        m.quad((a, south, za-.35), (b, south, zb-.35), (b, south, zb), (a, south, za), TRIM)
    m.quad((arch[0][0], y1, arch[0][1]-.35), (arch[0][0], y0-1.2, arch[0][1]-.35),
           (arch[0][0], y0-1.2, arch[0][1]), (arch[0][0], y1, arch[0][1]), TRIM)
    walls = m.walls(block)
    for j in (0, 1, 2, 3):
        coursing(m, walls[j], 20.5 if j == 0 else 0, 30)
    for i, z in enumerate((24.6, 20.2)):
        ribbon(m, walls[3], 7.5, 16.5, z, 1.9, 81+i, .25)
    for i, z in enumerate((15.8, 11.7, 7.6)):
        ribbon(m, walls[3], 2, 22, z, 1.6, 84+i)
        ribbon(m, walls[2], 3, 22, z, 1.6, 88+i)
    walls[3].panel(12, 0, 20, 4, NIGHT, .07)
    parapet(m, block, 30, CLAD)
    if m.detail:
        m.box(-27, 28, 30, 8, 7, 2.1, UNIT)
        m.box(-37, 39, 30, 2.4, 2.4, 1.9, UNIT)
        for y in (-9, -4, 1, 6, 11, 16):
            m.ellipsoid(-38.9, y, 21.4, .9, 1.2, 1, "5b7a47", 6, 4)


def rear(m):
    top = 39.4
    m.prism(SLAB, 0, top, BLUE, ROOF)
    m.prism(SOUTH, 0, top, CLAD, ROOF)
    m.prism(COURT, 0, 12.3, CLAD, ROOF)
    slab, south = m.walls(SLAB), m.walls(SOUTH)
    glazing(m, slab[3], 8.6, slab[3].length, 20.5, top, 5, 91, rate=.1)
    glazing(m, slab[3], 0, 8.6, 5, top, 8, 95, rate=.12)
    glazing(m, slab[1], 0, slab[1].length, 12.5, top, 7, 92, rate=.14)
    glazing(m, slab[0], 0, slab[0].length, 37, top, 1, 93, rate=0)
    # The blue skin wraps the south block and ends in glazed corner bays.
    glazing(m, south[3], 0, south[3].length, 5, top, 8, 94, rate=.1)
    for j in (0, 1, 2):
        coursing(m, south[j], 12.3 if j == 0 else 0, top)
    glazing(m, south[2], 26.4, 30.3, 5, 34.8, 7, 96, 2, rate=.2)
    for f in range(7):
        z = 6.4+f*4.4
        ribbon(m, south[2], 2, 23.5, z, 1.7, 101+f)
        ribbon(m, south[1], 2, 22, z, 1.7, 111+f)
        if z > 13:
            ribbon(m, south[0], 14.5, 29, z, 1.7, 121+f)
    court = m.walls(COURT)[1]
    for i, z in enumerate((4.6, 8.7)):
        ribbon(m, court, 16, court.length-1, z, 1.7, 131+i)
    parapet(m, rect(-15.1, 1.7, -3, 50.6), top, FRAME, .7)
    parapet(m, SOUTH, top, CLAD, .7)
    for y in (10, 58):
        m.beam((-13.8, y, top), (-13.8, y, top+3.4), .12, STEEL, 4)
    if m.detail:
        for x, y, w, d, h in ((-9, 20, 6, 10, 2), (-9, 38, 6, 8, 1.7), (4, 62, 11, 9, 2)):
            m.box(x, y, top, w, d, h, UNIT)
        for y in (24, 32, 40):
            m.box(3.5, y, 12.3, 9, 4.5, .9, "617d4e", top="6d8a57")


def forecourt(m):
    m.prism(PLACE["lot"]["ground"], 0, .08, pavers("b9b4a9"))
    for x in (17.5, 20.5, 23.5):
        m.beam((x, -19.8, 0), (x, -19.8, 11), .11, STEEL, 6 if m.detail else 3)


def build(m):
    forecourt(m)
    tower(m)
    front(m)
    drum(m)
    wing(m)
    rear(m)
