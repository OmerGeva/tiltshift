"""R. D. National College on Linking Road, Bandra West, Mumbai.

A long gallery front with two ranges behind it around an open court.
"""
from art import glass, metal, rectangle, warm

FRONT = [-33.6, -6.12, 33.6, 6.12]
SOUTH = [(33.6, -7.78), (45.55, -7.78), (45.55, 24.22), (33.6, 24.22)]
NORTH = [(-36, 10.9), (-20.4, 10.9), (-20.4, 43.35), (-11.8, 43.35),
         (-11.8, 66.45), (-36, 66.45)]
ANNEX = [-20.4, 13.7, -13, 24.8]

PLACE = dict(name="R. D. National College", at=[72.8352207, 19.0641572],
             group="attraction", angle=-68.74, view=[2, 14, 5, 18.35, 57, 38],
             detail=54, replace=[FRONT, SOUTH, NORTH, ANNEX],
             lot=dict(ground=[(-37.1, -7.2), (32.5, -7.2), (32.5, -8.9), (46.6, -8.9),
                              (46.6, 25.3), (32.5, 25.3), (32.5, 7.2), (-11.9, 7.2),
                              (-11.9, 42.3), (-10.7, 42.3), (-10.7, 67.5), (-37.1, 67.5)],
                      surface="plaza"))

W, D = 67.2, 12.24
X, Y = W/2, D/2
BAYS = 17
BAY = W/BAYS
SOLID = (0, 6)                    # stair and entrance bays closed to the street
FLOORS = (.45, 4.1, 7.75)
EAVES, TOP = 11.4, 13.05
BACK = -Y+2.3                     # rear wall of the open galleries

CREAM = "e3cf92"
PALE = "ecdca8"
SHADE = "bda873"
BROWN = "80503f"
ROOF = "aaa28f"
STAIN = "a48e6c"
SLAB = "5e564c"
STONE = "988d7c"
FRAME = "e8e4d8"
GLASS = glass("46535a")
DARK = metal("37342f")
PANEL = metal("34507c")
TANK = "2e3438"
LAMP = warm("a08d69")


def bay(i):
    return -X+(i+.5)*BAY


def block(m, x0, x1, y0, y1, z, top, tint, cap=None):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, tint,
          top=cap, bottom=False)


def opening(m, face, s, z, w, h, on, out=.04):
    """A paired casement, with frame and mullion close up."""
    if m.detail:
        face.panel(s, z-.09, w+.2, h+.18, FRAME, out)
    face.panel(s, z, w, h, LAMP if on else GLASS, out+.04)
    if m.detail:
        face.panel(s, z, .08, h, FRAME, out+.08)
        face.panel(s, z+h*.68, w, .07, FRAME, out+.08)


def street(m):
    """Three open galleries behind a brown frame and cream parapets."""
    inner = m.wall((-X, BACK), (X, BACK))
    outer = m.wall((-X, -Y), (X, -Y))
    for f, z in enumerate(FLOORS):
        for i in range(BAYS):
            if i in SOLID:
                continue
            s = (i+.5)*BAY
            opening(m, inner, s-.8, z+1.0, 1.35, 1.65, (i*7+f*5+i*f) % 19 < 3)
            if m.detail or f == 0:
                inner.panel(s+.95, z+.03, 1.0, 2.6, BROWN, .05)
    spans = [(1, 6), (7, BAYS)]
    for a, b in spans:
        x0, x1 = -X+a*BAY, -X+b*BAY
        for z in FLOORS[1:]:
            # Slab edge, parapet and the rail above it. Butted, never coplanar.
            block(m, x0, x1, -Y+.06, BACK, z-.42, z, BROWN, STONE)
            m.quad((x0, BACK, z-.42), (x1, BACK, z-.42),
                   (x1, -Y+.06, z-.42), (x0, -Y+.06, z-.42), SHADE)
            block(m, x0, x1, -Y+.1, -Y+.26, z, z+.92, PALE)
        m.quad((x0, BACK, EAVES-.42), (x1, BACK, EAVES-.42),
               (x1, -Y, EAVES-.42), (x0, -Y, EAVES-.42), SHADE)
        for f, z in enumerate(FLOORS):
            low = z+(.92 if f else 0)
            high = z+(1.5 if f else 1.05)
            m.box((x0+x1)/2, -Y+.18, high, x1-x0, .07, .07, DARK)
            if m.detail:
                n = int((x1-x0)/.42)
                for k in range(n):
                    s = x0+X+(k+.5)*(x1-x0)/n
                    outer.panel(s, low, .045, high-low, DARK, -.18)
    for i in range(BAYS+1):
        # The frame stands just proud of slabs and closed bays.
        x = min(max(-X+i*BAY, -X+.21), X-.21)
        block(m, x-.21, x+.21, -Y-.07, -Y+.42, 0, EAVES-.42, BROWN)
    for i in SOLID:
        block(m, bay(i)-BAY/2, bay(i)+BAY/2, -Y, BACK, 0, EAVES-.42, CREAM)
        s = (i+.5)*BAY
        for f, z in enumerate(FLOORS):
            if f:
                outer.panel(s, z-.42, BAY-.44, .42, BROWN, .035)
            if i == 6 and f == 0:
                outer.panel(s, .45, 2.4, 2.7, GLASS, .05)
            else:
                opening(m, outer, s, z+1.05, 2.2, 1.55, i == 6 and f == 2)
    # Entrance canopy with a blank fascia, and the empty name board above.
    s = 6.5*BAY
    outer.box(s, 3.35, 3.7, 1.0, .3, BROWN, .5, STONE)
    m.box(-X+s, -Y-.45, 0, 3.1, .9, .2, STONE)
    m.light(-X+s, -Y-.5, 2.8, 4.8, "ffd59b")
    outer.box(4.35*BAY, 11.95, 10.4, .16, .92, PANEL, .12)
    if m.detail:
        for i in (2, 5, 9, 13, 15):
            x = -X+i*BAY+.31
            m.beam((x, -Y-.12, .3), (x, -Y-.12, 11.8), .06, SLAB, 5)
        for i in range(2, BAYS, 3):
            outer.box((i+.5)*BAY, 11.52, .14, .3, .1, SLAB, .13)


def courtyard(m):
    """Cream masonry, brown bands and shaded pairs of windows."""
    back = m.wall((X, Y), (-X, Y))
    for z in FLOORS[1:]:
        back.panel(W/2, z-.42, W, .42, BROWN, .035)
    for i in range(BAYS):
        s = (i+.5)*BAY
        if X-s < -20:
            continue              # behind the link to the north range
        if i % 2 == 0 and i:
            back.panel(i*BAY, 0, .42, EAVES, BROWN, .055)
        for f, z in enumerate(FLOORS):
            opening(m, back, s, z+1.02, 1.9, 1.5, (i*5+f*8+i*f) % 17 < 3)
            if m.detail:
                back.box(s, z+2.68, 2.4, .55, .09, SLAB, .27)
    for end in (m.wall((-X, Y), (-X, -Y)),):
        for z in FLOORS[1:]:
            end.panel(D/2, z-.42, D-.05, .42, BROWN, .035)
        for f, z in enumerate(FLOORS):
            for j, s in enumerate((3.0, 7.4)):
                opening(m, end, s, z+1.02, 1.7, 1.5, f == 1 and j == 0)


def inset(ring, d):
    """Offset a square-cornered, counterclockwise outline inward."""
    out = []
    for k, (x, y) in enumerate(ring):
        (px, py), (qx, qy) = ring[k-1], ring[(k+1) % len(ring)]
        dx = d if (py > y or qy < y) else -d
        dy = d if (qx > x or px < x) else -d
        out.append((x+dx, y+dy))
    return out


def range_block(m, ring, hidden, seed):
    """A plain classroom range with the same floors and parapet."""
    inner = inset(ring, .25)
    m.prism(ring, 0, TOP, CREAM, cap=False)
    m.cap(ring, TOP, STONE, holes=[inner[::-1]])
    m.sides(inner[::-1], 12.0, inner[::-1], TOP, SHADE)
    m.cap(inner, 12.0, ROOF)
    for k, face in enumerate(m.walls(ring)):
        if k in hidden:
            continue
        for z in FLOORS[1:]+(EAVES,):
            face.panel(face.length/2, z-.42, face.length, .42, BROWN, .035)
        n = max(1, round(face.length/BAY))
        for i in range(n):
            s = (i+.5)*face.length/n
            if i and i % 2 == 0:
                face.panel(i*face.length/n, 0, .42, EAVES-.42, BROWN, .055)
            for f, z in enumerate(FLOORS):
                if k == len(ring)-1 and ring is SOUTH:
                    x, y = face.xy(s)
                    if y < 6.8:
                        continue  # against the front wing
                opening(m, face, s, z+1.02, 1.9, 1.5,
                        (i*5+f*8+i*f+k*3+seed) % 17 < 3)
                if m.detail:
                    face.box(s, z+2.68, 2.4, .55, .09, SLAB, .27)


def ranges(m):
    range_block(m, SOUTH, (), 4)
    range_block(m, NORTH, (0,), 9)
    # Short link between front and north range.
    block(m, -X, -20.4, Y, 10.9, 0, EAVES, CREAM, ROOF)
    for face in (m.wall((-20.4, Y), (-20.4, 10.9)), m.wall((-X, 10.9), (-X, Y))):
        for f, z in enumerate(FLOORS):
            opening(m, face, face.length/2, z+1.02, 1.7, 1.5, False)
    # Two-storey annex with rooftop water tanks at the corner of the court.
    x0, y0, x1, y1 = ANNEX
    block(m, x0, x1, y0, y1, 0, 7.8, CREAM, ROOF)
    for a, b in (((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1))):
        face = m.wall(a, b)
        for z in (3.68, 7.33):
            face.panel(face.length/2, z, face.length, .47, BROWN, .035)
        n = round(face.length/3.7)
        for i in range(n):
            for z in FLOORS[:2]:
                opening(m, face, (i+.5)*face.length/n, z+1.02, 1.6, 1.5, False)
    for y in (16.1, 18.7):
        m.column(-15.4, y, 7.8, 1.0, 1.7, TANK, 12 if m.detail else 8, .92)


def roof(m):
    # Deep plain fascia to the street, solid parapet all round.
    outside, inside = rectangle(0, 0, W, D), rectangle(0, 0, W-.5, D-.5)
    m.prism(outside, EAVES-.42, TOP, CREAM, cap=False)
    m.cap(outside, TOP, STONE, holes=[inside[::-1]])
    m.sides(inside[::-1], 12.0, inside[::-1], TOP, SHADE)
    m.cap(inside, 12.0, ROOF)
    m.wall((-X, -Y), (X, -Y)).box(W/2, EAVES-.42, W, .3, .13, SLAB, .15)

    # Weathered stair and tank house, set back above the entrance.
    x, y = -6.4, 1.35
    m.box(x, y, 12.0, 9.6, 7.2, 4.0, STAIN, top=False, bottom=False)
    m.box(x+.7, y, 16.0, 9.4, 8.2, .24, SLAB)
    m.box(x+.9, y, 16.24, 6.3, 4.9, 1.1, STAIN, top=False, bottom=False)
    m.box(x+.9, y, 17.34, 7.0, 5.6, .2, SLAB)
    m.box(x+10.2, y+.35, 12.0, 10.8, 6.0, 2.35, CREAM, top=False, bottom=False)
    m.box(x+10.25, y+.35, 14.35, 10.7, 6.7, .2, SLAB)
    for k, face in enumerate(m.walls(rectangle(x, y, 9.6, 7.2))):
        if k in (0, 2):
            for t in (-2.6, 0, 2.6):
                if m.detail:
                    face.arch(face.length/2+t, 13.75, 1.0, 1.6, FRAME, .04, 8)
                    face.arch(face.length/2+t, 13.83, .8, 1.42, GLASS, .08, 8)
                else:
                    face.panel(face.length/2+t, 13.8, .85, 1.45, GLASS, .06)
    clerestory = m.wall((x-2.25, y-2.45), (x+4.05, y-2.45))
    clerestory.panel(3.15, 16.5, 5.5, .6, FRAME, .04)
    if m.detail:
        for k in range(8):
            clerestory.panel(.75+k*.686, 16.56, .5, .48, GLASS, .08)
        low = m.wall((x+4.8, y-2.65), (x+15.6, y-2.65))
        for k in range(4):
            low.panel(1.6+k*2.5, 13.15, 1.4, .85, GLASS, .05)
    m.beam((x-1.4, -2.9, 12.0), (x-1.4, -2.9, 17.45), .055, DARK, 5)


def build(m):
    # The closed rooms. Ends, courtyard and gallery wall in one shell.
    block(m, -X, X, BACK, Y, 0, EAVES-.42, CREAM)
    block(m, -X, X, -Y+.02, BACK, 0, .45, STONE)
    street(m)
    courtyard(m)
    ranges(m)
    roof(m)
