"""1601 K Street: precast corner block with metal bays and stepped roof terraces."""
from art import ashlar, glass, metal, warm, lit
from details import cafe

PLACE = dict(
    name="1601 K Street",
    at=[-77.0370489, 38.9029354],
    angle=0,
    group="building",
    detail=62,
    replace=[[0, 0, 8, 8]],
    view=[0, 0, 17, 18.3, 56, -42],
)

precast = "dac8ab"
stone = ashlar("e2d3b8")
trim = "ecdcc0"
joint = "bfa988"
steel = "84969a"
fin = "a3b1b2"
gravel = "bdb19c"
paving = "dcdcd6"
curb = "e8e3d8"
hedge = "55713f"
dark = [glass("38515f"), glass("405b67"), glass("334854"), glass("6f8b8d")]
rooms = [warm("5b5548"), warm("51504b"), warm("625846")]

BELT, CORNICE, TERRACE, UPPER, ROOF = 8.4, 24.4, 27.6, 34.2, 37.46
PENTHOUSE, TOP = 42.2, 43.47
STOREY = (CORNICE-BELT)/5


def pane(face, floor, column, share=14):
    """Rooms stay the same at both scales. No row lights up as a strip."""
    k = (face*7919 + floor*104729 + column*15485863 + floor*column*3571) & 0xffffff
    k = ((k ^ (k >> 9))*48271) % 9973
    return rooms[k % 3] if k % 100 < share else dark[(k//100) % 4]


def window(m, w, s, z, width, h, paint, split=True, grille=False):
    if m.detail:
        w.panel(s, z-.07, width+.18, h+.14, steel, .055)
        if grille:
            w.panel(s, z-.45, width+.18, .33, "718184", .055)
    w.panel(s, z, width, h, paint, .1)
    if m.detail:
        w.panel(s, z+h*.76, width, .08, fin, .15)
        if split:
            w.panel(s, z, .09, h, fin, .15)


def triple(m, w, s, z, width, h, face, floor, column, share=14):
    """A broad pane between two narrow sidelights."""
    side = width*.18
    mid = width-2*side-.6
    window(m, w, s, z, mid, h, pane(face, floor, column, share))
    for j in (-1, 1):
        window(m, w, s+j*(width-side)/2, z, side, h,
               pane(face, floor, column+20+j, share), False)


def metal_bay(m, w, s, width, face, column):
    """Tall gray frame running from the stone base to the cornice."""
    w.panel(s, BELT+.35, width, CORNICE-BELT-.35, steel, .045)
    for f in range(5):
        z = BELT+f*STOREY+.72
        triple(m, w, s, z, width-.2, 2.3, face, f+3, column)
        if m.detail:
            for k in (.24, .48):
                w.panel(s, z-.75+k, width, .07, "748487", .08)
    for j in (-1, 1):
        w.box(s+j*width*.315, BELT+.35, .24, .34, CORNICE-BELT-.35, fin, .12)


def projection(m, a, b, z, top, floors, count, face):
    """Shallow curtain wall set forward from the masonry. a and b are plan corners."""
    m.box((a[0]+b[0])/2, (a[1]+b[1])/2, z, b[0]-a[0], b[1]-a[1], top-z, steel, top="9eabab")
    storey = (top-z-.35)/floors
    front = (m.wall((b[0], a[1]), b) if b[1]-a[1] < 20 and face == 1
             else m.wall(a, (b[0], a[1])))
    step = (front.length-.3)/count
    for f in range(floors):
        y = z+f*storey+.75
        for i in range(count):
            window(m, front, .15+(i+.5)*step, y, step-.2, storey-.85,
                   pane(face+4, f+3, i), False)
        if m.detail:
            for k in (.2, .45):
                front.panel(front.length/2, y-.75+k, front.length, .07, "748487", .08)
    if m.detail:
        for i in range(count+1):
            front.box(.15+i*step, z, .13, .22, top-z, fin, .1)
    front.box(front.length/2, top-.35, front.length+.3, .5, .5, fin, .08)


def parapet(m, points, z, h, t=.38, tint=curb):
    for a, b in zip(points, points[1:]):
        w = m.wall(a, b)
        w.box(w.length/2, z, w.length, t, h, tint, -t/2-.01)


def base(m, w, bays, face):
    """Two-storey limestone base: shopfronts below, office windows above."""
    for i, (s, width) in enumerate(bays):
        w.panel(s, .3, width, 7.2, steel, .045)
        triple(m, w, s, .45, width-.12, 3.1, face, 1, i, 24)
        triple(m, w, s, 4.5, width-.12, 2.85, face, 2, i)
        w.panel(s, 3.68, width, .7, "91a09f", .12)
    w.box(w.length/2, BELT-.35, w.length+.2, .34, .5, trim, .1)


def build(m):
    west, inner, north = -24.18, -12.28, 25.5
    south, east, back = -21.95, 19.83, 5.97
    lower = [(west,-20.46),(-20.7,-20.46),(-20.7,south),(east,south),(east,22),
             (19.43,22),(19.43,24.4),(east,24.4),(east,north),(inner,north),(inner,back),(west,back)]
    m.prism(lower, -1.5, BELT, stone, False)
    m.prism(lower, BELT, TERRACE, precast, gravel)
    middle = [(west,-20.46),(-20.7,-20.46),(-20.7,south),(4.6,south),(4.6,-21),
              (8.4,-21),(8.4,22),(4.6,22),(4.6,north),(inner,north),(inner,back),(west,back)]
    m.prism(middle, TERRACE, UPPER, precast, paving)
    top = [(west,-20.46),(-20.7,-20.46),(-20.7,south),(4.6,south),(4.6,north),
           (inner,north),(inner,back),(west,back)]
    m.prism(top, UPPER, ROOF, precast, gravel)

    # Sixteenth Street, reading north from the K Street corner.
    e = m.wall((east,south), (east,22))
    base(m, e, [(4.4,5),(10.2,5),(16,5),(21.75,5),(36.95,5),(41.85,3.3)], 1)
    metal_bay(m, e, 4.4, 5.4, 1, 0)
    columns = [8.95+i*2.87 for i in range(6)] + [35.65+i*3.15 for i in range(3)]
    for f in range(5):
        for i, s in enumerate(columns):
            window(m, e, s, BELT+f*STOREY+.72, 1.9, 2.25, pane(1, f+3, i+1), grille=True)
    projection(m, (19.7,2.8), (20.82,11.9), BELT+.1, CORNICE+.45, 5, 4, 1)
    triple(m, e, 4.4, 25.3, 5, 1.6, 1, 8, 0)
    for i, s in enumerate(columns+[26.5,29.3,32.1]):
        window(m, e, s, 25.3, 1.7, 1.6, pane(1, 8, i+1))
    slot = m.wall((19.43,22), (19.43,24.4))
    slot.panel(1.2, .3, 2.4, CORNICE-.5, steel, .04)
    for f in range(8):
        z = (.5,4.5)[f] if f < 2 else BELT+(f-2)*STOREY+.72
        if f < 7:
            window(m, slot, 1.2, z, 2, 2.3, pane(2, f+1, 0))

    # K Street, reading east from the recessed western strip.
    k = m.wall((-20.7,south), (east,south))
    base(m, k, [(3.9,5.2),(9.9,5.2),(15.9,5.2),(21.9,5.2),(28.4,4.6),(36.1,5)], 3)
    projection(m, (-20.02,-22.43), (4.07,-21.8), BELT+.1, UPPER, 8, 11, 3)
    metal_bay(m, k, 36.1, 5.2, 3, 0)
    for f in range(5):
        for i, s in enumerate((27.3,31)):
            window(m, k, s, BELT+f*STOREY+.72, 1.9, 2.25, pane(3, f+3, i+1), grille=True)
    triple(m, k, 36.1, 25.3, 4.9, 1.6, 3, 8, 0)
    for i, s in enumerate((27.3,31)):
        window(m, k, s, 25.3, 1.7, 1.6, pane(3, 8, i+1))
    for i in range(8):
        window(m, k, 2.3+i*2.95, 34.95, 1.9, 1.75, pane(3, 11, i))
    strip = m.wall((west,-20.46), (-20.7,-20.46))
    for f in range(11):
        window(m, strip, 1.75, storey(f), 1.7, 1.95, pane(5, f+1, 0))

    if m.detail:
        for f in range(1, 5):
            z = BELT+f*STOREY+.12
            e.panel(e.length/2, z, e.length, .07, joint, .03)
            k.panel(32.6, z, 15.8, .07, joint, .03)

    # The projecting cornice wraps the corner, stopping at the larger bays.
    e.box(12.3, CORNICE, 25.1, .75, .5, trim, .3)
    e.box(38.95, CORNICE, 10.1, .75, .5, trim, .3)
    k.box(32.65, CORNICE, 15.75, .75, .5, trim, .3)

    # Glazed setback storeys and doors onto the two terraces.
    g = m.wall((8.4,-21), (8.4,22))
    g.panel(21.5, TERRACE+.1, 43, UPPER-TERRACE-.15, steel, .04)
    for f in range(2):
        for i in range(14):
            window(m, g, 1.65+i*3.054, TERRACE+.35+f*3.3, 2.78, 2.45, pane(6, f+9, i), False)
    g.box(21.5, UPPER-.25, 43.2, .7, .4, fin, .2)
    g.box(21.5, UPPER+.15, 43, .1, .9, fin, -.1)
    d = m.wall((4.6,south), (4.6,north))
    for i in range(13):
        window(m, d, 2.4+i*3.55, UPPER+.25, 2.9, 2.35, pane(7, 11, i))

    # Quieter alley sides, partly concealed by the neighboring buildings.
    alley = m.wall((inner,north), (inner,back))
    court = m.wall((inner,back), (west,back))
    party = m.wall((4.6,north), (inner,north))
    for f in range(1, 11):
        z = storey(f)
        for i in range(5):
            window(m, alley, 2+i*3.88, z, 1.9, 1.95, pane(8, f+1, i))
        for i in range(3):
            window(m, court, 2.1+i*3.85, z, 1.9, 1.95, pane(9, f+1, i))
    for f in (9, 10):
        for i in range(4):
            window(m, party, 2.3+i*4.1, storey(f), 1.9, 1.95, pane(10, f+1, i))

    # Roof edges retain the three-step outline at every scale.
    parapet(m, [(4.6,south+.02),(east,south+.02),(east,north),(4.6,north)], TERRACE, .65)
    parapet(m, top+top[:1], ROOF, .3)
    m.box(12.3, .2, TERRACE+.02, 6.9, 41, .1, paving, bottom=False)
    m.box(16.4, .2, TERRACE+.02, 1.1, 41, .85, hedge, bottom=False)
    m.box(14.6, 9.8, TERRACE+.12, 2.4, 11, .5, "b4aa99", top=hedge, bottom=False)
    if m.detail:
        for y in (15.9, 19.1):
            for x in (10.7, 13.4):
                m.box(x, y, TERRACE+.12, 1.9, 1.1, .7, "8d8a80", bottom=False)
        for y in (-17, -12, -7, -2, 3):
            m.box(9.3, y, TERRACE+.12, 1.2, .5, .45, "a28666", bottom=False)
        m.box(7.75, .5, UPPER+.02, .7, 38, .6, hedge, bottom=False)
        for y in (-15, -5.2, 4.1, 13.8):
            cafe(m, 6.1, y, UPPER+.03, "f1eee4")

    # Penthouse with an open four-fan cooling yard at its north end.
    house = [(-17.3,-13.6),(0,-13.6),(0,12.9),(-12,12.9),(-12,5.4),(-17.3,5.4)]
    m.prism(house, ROOF, PENTHOUSE-.2, "d3c3a7", gravel)
    parapet(m, house+house[:1], PENTHOUSE-.2, .2, .3)
    m.box(-6, 16.05, ROOF, 12, 6.3, 3.6, "d3c3a7", top="56636a", bottom=False)
    parapet(m, [(0,12.9),(0,19.2),(-12,19.2),(-12,12.9)], ROOF+3.6, PENTHOUSE-ROOF-3.6, .3)
    for i in range(4):
        x = -10.4+i*2.93
        m.column(x, 16, ROOF+3.6, 1.22, .65, "9aa6a8", 14 if m.detail else 8, cap="3a474e")
        if m.detail:
            for a in (.4, 1.97):
                m.box(x, 16, ROOF+4.27, 2.1, .24, .06, "b9c3c4", a, bottom=False)
            m.column(x, 16, ROOF+4.3, .3, .15, "b9c3c4", 8)
    m.box(-18.9, -11.8, ROOF, 1.1, 3.6, 1.45, "c9cecb", bottom=False)
    m.box(-7.5, -3.2, PENTHOUSE-.2, .24, .24, TOP-PENTHOUSE+.2, "7f8a8d", bottom=False)
    m.box(-7.5, -3.2, PENTHOUSE+.45, 3.6, .16, .16, "7f8a8d", .35)
    m.box(-7.5, -3.2, PENTHOUSE+.45, .16, 2.8, .16, "7f8a8d", .35)
    if m.detail:
        for x, y in ((-9.1,-3.8),(-5.9,-2.6),(-7.95,-1.9),(-7.05,-4.5)):
            m.box(x, y, PENTHOUSE-.2, .2, .2, 1.3, "c5cccc", bottom=False)
        for x, y in ((-3.6,1.4),(-14.3,-1.8),(-1.4,-3.2)):
            m.box(x, y, PENTHOUSE-.2, 1, .8, .55, "b5b9b5", bottom=False)

    # Curved steel canopy at the Sixteenth Street lobby.
    rim = [(east,2.2),(21.7,2.7),(22.8,4.6),(23.15,7.35),(22.8,10.1),(21.7,12),(east,12.5)]
    m.prism(rim, 4.15, 4.45, fin, "a9babb", bottom=True)
    e.panel(29.3, .3, 8.6, 3.55, steel, .045)
    for i in range(4):
        window(m, e, 26.3+i*2, .4, 1.8, 3.2, lit("d8bd8c") if i in (1,2) else dark[1], False)
        window(m, e, 26.3+i*2, 4.95, 1.8, 2.4, pane(1, 2, i+9), False)
    m.light(21.7, 7.35, 3.8, 6, "ffcf93")


def storey(f):
    """Sill elevations for the secondary faces, from zero-based storeys."""
    if f < 2:
        return .9+f*4
    if f < 7:
        return BELT+(f-2)*STOREY+.72
    return (25.35, TERRACE+.6, TERRACE+3.9, 34.85)[f-7]
