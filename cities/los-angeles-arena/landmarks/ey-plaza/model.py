"""EY Plaza, 725 South Figueroa Street, Los Angeles.

X runs along the long 7th Street front, which faces -Y. The Figueroa Street
end faces -X. Heights are above the 7th Street grade.
"""
from math import cos, sin, tau
from zlib import crc32
from art import glass, metal, warm, edges, rectangle

X, Y, CUT = 30.0, 19.15, 1.35      # wall planes and corner chamfer
RECESS = .28                       # glass behind the granite
ROWS, PITCH, SILL, HEAD = 39, 3.93, 10.0, 2.35
DECK, PARAPET, HOUSE, GABLE = 162.95, 164.0, 168.8, 169.8

PLACE = dict(name="EY Plaza", at=[-118.260788888, 34.049300825], angle=142.4,
             group="building", view=[0, 0, 80, 17.4, 56, -80], detail=60,
             replace=[[(-X, -Y+CUT), (-X+CUT, -Y), (X-CUT, -Y), (X, -Y+CUT),
                       (X, Y-CUT), (X-CUT, Y), (-X+CUT, Y), (-X, Y-CUT)]])

GRANITE = "dcc2ae"
CAP = "e6d3c3"
SIGN = "e7d5c6"
BAND = "66594f"
GLASS = glass("3f474e")
FRAME = metal("4c4743")
ROOF = "c9c8c2"
PAD = "dcdcd6"
FLANK = metal("6f7476")
PLANT = metal("9a9d9b")
MARK = "b8564c"
ROOMS = [warm("74695a"), warm("6c665c"), warm("7c6d59")]


def octagon(inset=0):
    x, y, c = X-inset, Y-inset, CUT-inset*.586
    return [(-x+c, -y), (x-c, -y), (x, -y+c), (x, y-c),
            (x-c, y), (-x+c, y), (-x, y-c), (-x, -y+c)]


def occupied(face, floor, bay):
    """A few scattered rooms, with short runs where a tenant is working late."""
    def noise(*key):
        return crc32(("%d/%d/%d" % key).encode()) % 1000
    return noise(face, floor, bay) < 58 or noise(face+20, floor, bay//2) < 34


def ring(m, z, h, tint, inset=0):
    r = octagon(inset)
    m.sides(r, z, r, z+h, tint)


def facade(m):
    core = octagon(RECESS)
    m.sides(core, 0, core, SILL+PITCH*ROWS, GLASS)
    ring(m, 7.55, 1.65, BAND, .1)
    ring(m, 9.2, SILL-9.2, GRANITE)
    for f in range(ROWS):
        top = SILL+f*PITCH+HEAD
        ring(m, top, PARAPET-top if f == ROWS-1 else PITCH-HEAD, GRANITE)
        if m.detail:                # window sills catch the light
            z = SILL+f*PITCH
            for (a, b), (c, d) in zip(edges(octagon()), edges(core)):
                m.quad((*a, z), (*b, z), (*d, z), (*c, z), CAP)

    faces = m.walls(octagon())
    for j in (0, 2, 4, 6):
        wall, long = faces[j], j in (0, 4)
        bays, pitch = (12, 4.42) if long else (7, 4.44)
        mid = wall.length/2
        first = mid-bays*pitch/2
        for i in range(bays+1):
            # Three entrances and the three top windows each span two bays.
            wide = long and i in (4, 6, 8)
            z0 = 9.2 if wide else 0
            z1 = SILL+(ROWS-1)*PITCH+(0 if wide else HEAD)
            s, w = first+i*pitch, 1.08
            wall.panel(s, z0, w, z1-z0, GRANITE, .05)
            if m.detail:
                for e, turn in ((s-w/2, 1), (s+w/2, -1)):
                    a, b = (-RECESS, .05) if turn > 0 else (.05, -RECESS)
                    m.quad(wall.pt(e, z0, a), wall.pt(e, z0, b),
                           wall.pt(e, z1, b), wall.pt(e, z1, a), GRANITE)
        for b in range(bays):
            s = first+(b+.5)*pitch
            if m.detail:            # one narrow light beside each broad pane
                wall.panel(s-.72, .2, .09, SILL+PITCH*ROWS-1.7, FRAME, -RECESS+.05)
            for f in range(ROWS):
                if f == ROWS-1 and long and 3 <= b < 9:
                    continue
                if occupied(j, f, b):
                    left, right = s-(.62 if (b+f) % 3 else 1.62), s+1.62
                    wall.panel((left+right)/2, SILL+f*PITCH+.08, right-left, HEAD-.2,
                               ROOMS[(b*5+f*3+j) % 3], -RECESS+.09)
        # Doors sit between dark panes, so the lobby is not a lit band.
        for b in ((3.96, 6, 8.04) if long else (2.5, 4.5)):
            s = first+b*pitch
            wall.panel(s, .1, 2.5, 3.1, warm("8a775c"), -RECESS+.09)
            if m.detail:
                wall.panel(s, .1, .1, 3.1, FRAME, -RECESS+.13)
                wall.panel(s, 3.2, 7.2 if long else 3.36, .16, FRAME, -RECESS+.13)
                m.light(*wall.xy(s, .5), 3.0, 5.5, "ffd29a")
    for j in (1, 3, 5, 7):
        wall = faces[j]
        for f in range(ROWS):
            if occupied(j, f, 1):
                wall.panel(wall.length/2, SILL+f*PITCH+.08, 1.5, HEAD-.2, ROOMS[f % 3], -RECESS+.09)
        if m.detail:
            for s in (.1, wall.length-.1):
                wall.panel(s, .2, .1, SILL+PITCH*ROWS-1.7, FRAME, -RECESS+.05)


def gable(m, side):
    """The raised centre of a long wall. The sign position stays blank."""
    y, back = side*Y, side*(Y-.8)
    outline = [(-13.3, PARAPET), (13.3, PARAPET), (10.4, GABLE), (-10.4, GABLE)]
    out = [(x, y, z) for x, z in outline]
    inn = [(x, back, z) for x, z in outline]
    if side > 0:
        out, inn = [(-x, a, z) for x, a, z in out], [(-x, a, z) for x, a, z in inn]
    m.quad(*out, GRANITE)
    m.quad(inn[1], inn[0], inn[3], inn[2], GRANITE)
    for i in (1, 2, 3):
        k = (i+1) % 4
        m.quad(out[i], inn[i], inn[k], out[k], CAP)
    wall = m.wall((-X, y), (X, y)) if side < 0 else m.wall((X, y), (-X, y))
    wall.panel(X, 165.75, 16.4, 2.25, SIGN, .06)


def roof(m):
    inner = octagon(.55)
    m.cap(octagon(), PARAPET, CAP, [inner[::-1]])
    m.sides(inner[::-1], DECK, inner[::-1], PARAPET, GRANITE)
    m.cap(inner, DECK, ROOF)
    for side in (-1, 1):
        gable(m, side)
    # Flat centre with a sunken cooling plant on the south-west half.
    ends = Y-.8
    house = rectangle(0, 0, 21.4, 2*ends)
    well = rectangle(0, 12.1, 16.6, 8.2)
    m.sides(house, DECK, house, HOUSE, FLANK)
    m.cap(house, HOUSE, PAD, [well[::-1]])
    m.sides(well[::-1], 167.0, well[::-1], HOUSE, PLANT)
    m.cap(well, 167.0, FRAME)
    for side in (-1, 1):
        for y0, y1 in ((-ends, -.7), (1.7, ends)):
            section = [(side*13.1, DECK), (side*13.1, PARAPET), (side*10.7, 166.9)]
            for (x, z), (u, w) in zip(section, section[1:]):
                q = [(x, y0, z), (x, y1, z), (u, y1, w), (u, y0, w)]
                m.quad(*(q if side > 0 else q[::-1]), FLANK)
            for y, turn in ((y0, -1), (y1, 1)):
                q = [(side*10.7, y, DECK), (side*13.1, y, DECK),
                     (side*13.1, y, PARAPET), (side*10.7, y, 166.9)]
                m.quad(*(q if side*turn < 0 else q[::-1]), FLANK)
    # Small units on the two lower wings, placed from the laser survey.
    m.box(19.5, -4, DECK, 1.8, 1.4, 4.2, PLANT, bottom=False)
    m.box(-16, -.3, DECK, 2.0, 2.8, 1.35, PLANT, bottom=False)
    m.box(-20.2, 16.4, DECK, 10.2, .5, 1.45, PLANT, angle=-.24, bottom=False)
    # Rooftop landing area, outlined without its number.
    z, cy, half = HOUSE+.06, -6.0, 6.6
    for x, y, w, d in ((0, cy-half, 13.5, .3), (0, cy+half, 13.5, .3),
                       (-half, cy, .3, 12.9), (half, cy, .3, 12.9)):
        m.quad(*[(*p, z) for p in rectangle(x, y, w, d)], MARK)
    n = 28 if m.detail else 14
    for i in range(n):
        a, b = tau*i/n, tau*(i+1)/n
        m.quad((3.3*cos(a), cy+3.3*sin(a), z), (3.6*cos(a), cy+3.6*sin(a), z),
               (3.6*cos(b), cy+3.6*sin(b), z), (3.3*cos(b), cy+3.3*sin(b), z), MARK)
    for row in (10.2, 14.0):
        if m.detail:
            for i in range(5):
                x = -6+3*i
                m.box(x, row, 167.0, 2.6, 3.1, .45, PLANT, bottom=False)
                m.column(x, row, 167.45, 1.05, .3, FRAME, 10, cap="b9bcb8")
        else:
            m.box(0, row, 167.0, 14.6, 3.1, .75, PLANT, bottom=False)


def build(m):
    m.box(0, 0, 0, 62.2, 40.5, .08, "b9a596", bottom=False)
    facade(m)
    roof(m)
