"""1612 K Street NW, a buff midblock office house with steel flag arches."""
from math import cos, sin, pi
from art import rectangle, brick, ashlar, glass, warm, metal, lit

# Survey roof outline, squared up. The front faces +y, onto K Street.
PLACE = dict(
    name="1612 K Street NW",
    at=[-77.0375311, 38.9021935],
    angle=-0.6,
    group="building",
    order=40,
    detail=50,
    replace=[[0, 0, 8, 8]],
    view=[0, 6, 21, 19.1, 56, 205],
)

W, D = 19.66, 30.93
X, Y = W/2, D/2
BASE, TERRACE, ROOF, TOP = 7.9, 35.6, 39.12, 43.43
STOREY = (TERRACE-BASE)/9
FRONT, REAR = Y-3.2, -Y+2.9           # setback lines of the top storey

buff = brick("cbbca6")
trim = ashlar("d8cbb4")
marble = ashlar("80604f")
coping = "ebe6da"
gravel = "bfb5a3"
steel = metal("a9b4bb")
dark = metal("4b5054")
frame = metal("c3c5c0")
dim = [glass("40566a"), glass("4a6176"), glass("394d5f"), glass("7f8c92")]
lamp = [warm("5f5a50"), warm("56585a")]


def pane(floor, bay, side=0):
    k = (floor*7+bay*11+floor*bay*3+side*5) % 23
    return lamp[k % 2] if k in (2, 9, 14, 20) else dim[k % 4]


def windows(m, w, rows, columns, size, h, side, reveal=.2):
    """Paired sashes. Up close the masonry skin stands clear of the glass."""
    for j, z in rows:
        for i, s in enumerate(columns):
            a, b = s-size/2, s+size/2
            w.panel(s, z, size, h, pane(j, i, side), .035)
            if not m.detail:
                continue
            w.panel(s, z+h*.36, size, .09, frame, .06)
            w.panel(s, z-.17, size+.24, .15, trim, reveal+.03)
            for u in (a, b):
                m.quad(w.pt(u, z), w.pt(u, z, reveal), w.pt(u, z+h, reveal), w.pt(u, z+h), trim)
            for t in (z, z+h):
                m.quad(w.pt(a, t), w.pt(b, t), w.pt(b, t, reveal), w.pt(a, t, reveal), trim)


def skin(m, w, z, top, rows, columns, size, h, paint, reveal=.2):
    """Spandrels and piers around the openings, flush with the outer wall."""
    levels = [z]+[v for _, r in rows for v in (r, r+h)]+[top]
    for a, b in zip(levels[::2], levels[1::2]):
        w.panel(w.length/2, a, w.length, b-a, paint, reveal)
    ends = [0]+[v for s in columns for v in (s-size/2, s+size/2)]+[w.length]
    for _, r in rows:
        for a, b in zip(ends[::2], ends[1::2]):
            w.panel((a+b)/2, r, b-a, h, paint, reveal)


def elevation(m, y, sign, z, top, rows, columns, size, h, side):
    """A punched wall whose outer face stays on the survey line at both scales."""
    r = .2 if m.detail else 0
    a, b = ((X, y-r), (-X, y-r)) if sign > 0 else ((-X, y+r), (X, y+r))
    w = m.wall(a, b)
    if m.detail:
        w.panel(W/2, z, W, top-z, trim, 0)
        skin(m, w, z, top, rows, columns, size, h, buff)
    else:
        w.panel(W/2, z, W, top-z, buff, 0)
    windows(m, w, rows, columns, size, h, side)


def flanks(m, y0, y1, z, top, paint):
    m.quad((X, y0, z), (X, y1, z), (X, y1, top), (X, y0, top), paint)
    m.quad((-X, y1, z), (-X, y0, z), (-X, y0, top), (-X, y1, top), paint)


def parapet(m, x0, x1, y0, y1, z, h, sides="nsew", t=.28):
    """Solid upstand with a pale metal coping, just inside the wall line."""
    cx = (x0+x1)/2
    low, high = y0+t*("s" in sides), y1-t*("n" in sides)
    cy, run = (low+high)/2, high-low
    for s, (x, y, w, d) in dict(
            n=(cx, y1-t/2, x1-x0, t), s=(cx, y0+t/2, x1-x0, t),
            e=(x1-t/2, cy, t, run), w=(x0+t/2, cy, t, run)).items():
        if s in sides:
            m.box(x, y, z, w, d, h, buff, top=coping, bottom=False)


def cloth(m, x, y, z, district=False):
    """A small banner streaming east. The same few strips serve both scales."""
    def at(u, v):
        return x+u, y+.2*sin(u*2.6), z-v-.12*u
    bands = ([("f7f3e8", .3), ("c9473f", .22), ("f7f3e8", .16), ("c9473f", .22), ("f7f3e8", .3)]
             if district else [("c9473f" if i % 2 == 0 else "f7f3e8", 1.2/7) for i in range(7)])
    v = 0
    for color, h in bands:
        for i in range(3):
            a, b = i*.65, (i+1)*.65
            m.quad(at(a, v), at(a, v+h), at(b, v+h), at(b, v), color)
        v += h
    if not district:
        for d in (-.03, .03):
            q = [at(a, b) for a, b in ((0, 0), (0, .66), (.8, .66), (.8, 0))]
            m.quad(*[(a, b+d, c) for a, b, c in q], "3b5280")


def shopfront(m):
    """Two marble storeys. Three glazed bays and the entrance canopy."""
    w = m.wall((X, Y), (-X, Y))
    m.prism(rectangle(0, 0, W, D), -3, BASE, marble, cap=False)
    for k in range(3):
        s = W*(k+.5)/3
        width = 5.35
        shop = warm("6b6250") if k == 1 else glass("40494d")
        for i in range(4):
            u = s+width*((i+.5)/4-.5)
            w.panel(u, .45, width/4, 3.15, shop if i != 2 else glass("4b575c"), .05)
            w.panel(u, 5.05, width/4, 1.75, pane(1, k*4+i, 3), .05)
        if m.detail:
            for i in range(5):
                u = s+(width-.1)*(i/4-.5)
                w.panel(u, .45, .1, 3.15, dark, .09)
                w.panel(u, 5.05, .1, 1.75, frame, .09)
            w.panel(s, 2.75, width, .1, dark, .1)
            w.panel(s, 4.92, width+.2, .13, trim, .12)
    w.box(W/2, BASE-.22, W, .16, .22, trim, .08)

    # The surveyed canopy bows forward of the east bay on a shallow curve.
    x, n = 5.35, 12 if m.detail else 8
    bow = [(x+2.85*cos(pi*i/n), Y+2.72*sin(pi*i/n)) for i in range(n+1)]
    m.prism(bow, 3.42, 3.74, steel, cap=glass("88a7a2"))
    m.cap(bow[::-1], 3.42, warm("cdbb98"))
    if m.detail:
        m.light(x, Y+1.5, 3.2, 4.2, "ffc57e")
        w.panel(X-x, .3, 2.2, 2.6, warm("8a7a60"), .11)
        for d in (-1.1, 0, 1.1):
            w.panel(X-x+d, .3, .09, 2.6, dark, .14)


def steelwork(m):
    """Slanted canopy blades below; two quarter arches and flags above."""
    n = 8 if m.detail else 5
    for j, x in enumerate((4.3, 6.4)):
        for d in (-.16, .16):
            m.beam((x+d, Y+2.2, 3.7), (x+d, Y+.1, 10.6), .13, steel, 4)
        path = [(x, FRONT+(3.2+.45)*cos(pi*i/n/2), 34.7+5.1*sin(pi*i/n/2)) for i in range(n+1)]
        m.rail([(x, Y+.45, 33.6)]+path, .2, steel, 4)
        m.box(x, Y+.2, 33.8, .26, .5, .26, steel)
        m.beam((x, Y-.55, 37.4), (x, Y-.55, TOP-.12), .075, "f1efe6", 5, .05)
        cloth(m, x+.06, Y-.55, TOP-.3, district=j == 1)


def roofscape(m):
    # Elevator penthouse against the east wall line, on the broad main deck.
    x0, x1, y0, y1 = -2.95, X, -7.75, 5.4
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(ring, ROOF, TOP-.4, buff, gravel)
    parapet(m, x0, x1, y0, y1, TOP-.4, .4)
    # Sunk cooling equipment in the rear west corner, behind low screens.
    cx, cy = -6.85, -10.2
    for a, b, w, d in ((cx, cy+1.95, 5.5, .16), (-4.1, cy, .16, 4.06)):
        m.box(a, b, ROOF, w, d, 1.35, trim, top=coping, bottom=False)
    m.box(cx-.15, cy-.05, ROOF, 3.9, 2.6, 1.55, metal("8d979b"), top="aeb5b5", bottom=False)
    for i in range(3):
        for j in range(2):
            m.column(cx-.15+1.2*(i-1), cy-.05+1.16*(j-.5), ROOF+1.55, .47, .1,
                     "3b454b", 10 if m.detail else 5)
    # Flue at the rear and the neighbour-side chimney on the east wall.
    m.column(3.3, -11.1, ROOF, .5, 2.5, "a9927c", 12 if m.detail else 7, cap="4e453e")
    m.box(X+.5, 8.05, 24.5, 1, 1.15, 17.5, buff, top=coping, bottom=False)
    if m.detail:
        m.box(X+.5, 8.05, 42, .6, .7, .12, "5a4b43", bottom=False)
        for x in (-7.2, -3.1, 2.1, 6.8):
            m.box(x, 9.6, ROOF, .32, .32, .32, "6d6a64", bottom=False)
        m.box(3.7, 6.1, ROOF, .8, .7, .8, steel, bottom=False)
        w = m.wall((x0, y1), (x0, y0))
        w.panel(10.6, ROOF+.05, 1, 2.1, dark, .04)
        for d in (-.25, .25):
            w.box(11.9+d, ROOF, .06, .08, TOP-ROOF, dark, .2)
        for k in range(8):
            w.panel(11.9, ROOF+.4+.5*k, .5, .06, dark, .22)
        for z in range(1, 5):
            m.wall((cx+2.75, cy+2.04), (cx-2.75, cy+2.04)).panel(
                2.75, ROOF+z*.27, 5.5, .05, dark, .01)


def build(m):
    shopfront(m)
    columns = [1.42+i*(W-2.84)/8 for i in range(9)]
    rows = [(j+2, BASE+j*STOREY+.92) for j in range(9)]
    for y, sign, side in ((Y, 1, 0), (-Y, -1, 1)):
        elevation(m, y, sign, BASE, TERRACE, rows, columns, 1.32, 1.52, side)
    flanks(m, -Y, Y, BASE, TERRACE, buff)
    m.cap(rectangle(0, 0, W, D), TERRACE, gravel)
    parapet(m, -X, X, FRONT, Y, TERRACE, .5, "new")
    parapet(m, -X, X, -Y, REAR, TERRACE, .5, "sew")
    # Recessed top storey between the K Street and alley terraces.
    top = [(12, TERRACE+1.05)]
    for y, sign, side in ((FRONT, 1, 0), (REAR, -1, 1)):
        elevation(m, y, sign, TERRACE, ROOF, top, columns, 1.32, 1.52, side)
    flanks(m, REAR, FRONT, TERRACE, ROOF, buff)
    m.cap([(-X, REAR), (X, REAR), (X, FRONT), (-X, FRONT)], ROOF, gravel)
    parapet(m, -X, X, REAR, FRONT, ROOF, .36)
    # The few openings above the lower building to the east.
    east = m.wall((X, -Y), (X, Y))
    for y, z, k in ((13.1, 33.5, 1), (4.2, 36.65, 2), (4.2, 33.5, 3)):
        east.panel(y+Y, z, 1.32, 1.52, pane(k, 4, 2), .05)
        if m.detail:
            east.panel(y+Y, z+.55, 1.32, .09, frame, .08)
            east.panel(y+Y, z-.17, 1.56, .15, trim, .09)
    steelwork(m)
    roofscape(m)
