"""The Sea Green building on Marine Drive, Mumbai. Both hotel wings, one block.

The street front is local -Y (west, towards the bay). +X runs south.
"""
from math import cos, pi, sin, tau
from art import glass, warm

PLACE = dict(name="Sea Green Hotel", at=[72.82374294, 18.93276543], angle=-107.7,
             group="attraction", view=[0, 0, 10, 19.6, 56, 66], detail=56,
             replace=[[-16.3, -14.0, 16.75, 13.2]],
             lot=dict(ground=[-16.7, -14.5, 17.25, 13.7], surface="plaza"))

WALL = "ebece2"
SHADE = "d6d9cc"
GREEN = "2f8763"
DEEP = "246b50"
FRAME = "dcd9d8"
ROOF = "b9b6aa"
DARK = "39423f"
PANES = [glass("46545a"), glass("515a58"), glass("5e5a50")]
WARM = [warm("c79a62"), warm("b98a58")]
METAL = "a3aaa6"

X, Y = 16.3, 13.2                 # wall planes, inside the balconies and canopies
FIRST, STOREY, FLOORS = 4.2, 3.35, 5
ROOFLINE = FIRST + STOREY*FLOORS
PARAPET, TOWER = 22.1, 23.9
LEVELS = [FIRST + STOREY*i for i in range(FLOORS)]
TX, TY = 16.75, -14.0             # corner tower faces
CUT = 4.1                         # leg of the triangular corner recess


def slab(m, ring, z, h=.2):
    """A concrete canopy with a painted green edge."""
    m.sides(ring, z, ring, z+h, GREEN)
    m.cap(ring, z+h, SHADE)
    m.cap(ring[::-1], z, SHADE)


def strip(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def occupied(side, bay, floor):
    return (side*7 + bay*5 + floor*11 + bay*floor*3) % 19 < 4


def opening(m, face, s, z, w, h, side, bay, floor, leaves=3, cooler=False):
    on = occupied(side, bay, floor)
    tint = WARM[(bay+floor) % 2] if on else PANES[(side+bay*2+floor) % 3]
    if not m.detail:
        face.panel(s, z+.05, w*.88, h-.1, tint, .06)
        return
    face.panel(s, z, w, h, FRAME, .04)
    leaf = (w-.1)/leaves
    for i in range(leaves):
        face.panel(s-w/2+.05+leaf*(i+.5), z+.08, leaf-.1, h-.16, tint, .08)
    if cooler:
        face.box(s+(.35 if bay % 2 else -.35), z+h-.5, .62, .5, .4, METAL, .3)


def balcony(m, face, s, z, w, depth=.95):
    low, high = z-.28, z+.92
    if not m.detail:
        face.box(s, low+.17, w, depth, high-low-.17, WALL, depth/2, SHADE)
        face.box(s, low, w, depth, .17, GREEN, depth/2, False)
        return
    a, b, t = s-w/2, s+w/2, .13
    p = [face.xy(a, 0), face.xy(a, depth), face.xy(b, depth), face.xy(b, 0)]
    q = [face.xy(a+t, 0), face.xy(a+t, depth-t), face.xy(b-t, depth-t), face.xy(b-t, 0)]
    for i in range(3):
        for z0, z1, tint in ((low, low+.17, GREEN), (low+.17, high, WALL)):
            m.quad((*p[i], z0), (*p[i+1], z0), (*p[i+1], z1), (*p[i], z1), tint)
        m.quad((*q[i+1], z), (*q[i], z), (*q[i], high), (*q[i+1], high), SHADE)
        m.quad((*p[i], high), (*p[i+1], high), (*q[i+1], high), (*q[i], high), WALL)
    m.quad(*[(*k, z) for k in q], SHADE)
    m.quad(*[(*k, low) for k in p[::-1]], SHADE)
    face.box(s, high+.13, w-.06, .08, .08, DEEP, depth-.07)
    for u in (a+.12, s, b-.12):
        face.panel(u, high, .08, .13, DEEP, depth-.06)


def body(m):
    # The inner corner stops short of the recess in the corner tower.
    shell = [(-X, -Y), (11.4, -Y), (X, -8.4), (X, Y), (-X, Y)]
    m.prism(shell, 0, ROOFLINE, WALL, cap=ROOF)
    # Low parapet, open where the corner tower rises through it.
    for x0, y0, x1, y1 in ((-X, -Y, 10.4, -Y+.28), (-X, Y-.28, X, Y),
                           (-X, -Y+.28, -X+.28, Y-.28), (X-.28, -8.2, X, Y-.28)):
        ring = strip(x0, y0, x1, y1)
        m.prism(ring, ROOFLINE, PARAPET-.13, WALL, cap=False)
        m.prism(ring, PARAPET-.13, PARAPET, GREEN)
    # Roof canopy on every face, curved where it starts beside the tower.
    z = ROOFLINE-.42
    slab(m, strip(-17.25, -14.2, 8.5, -Y), z)
    slab(m, strip(-17.25, Y, 17.25, 14.2), z)
    slab(m, strip(-17.25, -Y, -X, Y), z)
    n = 6 if m.detail else 3
    bend = [(X+.95*sin(pi*i/2/n), -5.75-.95*cos(pi*i/2/n)) for i in range(n+1)]
    slab(m, bend+[(17.25, Y), (X, Y)], z)
    for a, b in (((-X, -Y), (10.3, -Y)), ((X, -6.4), (X, Y)), ((X, Y), (-X, Y)), ((-X, Y), (-X, -Y))):
        face = m.wall(a, b)
        face.panel(face.length/2, 0, face.length, .95, GREEN, .03)


def west(m):
    face = m.wall((-X, -Y), (X, -Y))
    for f, z in enumerate(LEVELS):
        opening(m, face, 2.9, z+.95, 2.7, 1.55, 0, 0, f)
        opening(m, face, 6.2, z+.95, .7, 1.45, 0, 1, f, 1)
        for i, x in enumerate((-6.8, -2.3, 2.1, 6.75)):
            opening(m, face, x+X, z+.04, 2.55, 2.4, 0, i+2, f, 4, True)
            balcony(m, face, x+X, z, 3.3)
        # Floor canopies tie the northern bays to the wrapped corner balcony.
        slab(m, strip(-X, -Y-.72, -9.1, -Y), z-.28, .17)
        porthole(m, face, 25.55, z+1.6, f)
    # Entrances keep blank framed panels where the hotels hang their names.
    face.panel(2.9, 0, 3.0, 3.0, DARK, .06)
    face.box(2.9, 3.0, 4.7, .95, .82, WALL, .48)
    face.panel(2.9, 3.16, 4.3, .5, DEEP, .99)
    face.panel(18.4, 0, 2.9, 2.75, DARK, .06)
    face.box(18.4, 2.85, 3.9, .42, .75, FRAME, .22)
    face.panel(18.4, 2.97, 3.7, .5, DEEP, .46)
    for x in (9.5, 14.0, 23.05):
        opening(m, face, x, 1.15, 2.8, 1.8, 4, int(x), 0)
    opening(m, face, 6.2, 1.15, .75, 1.8, 4, 6, 1, 1)
    for s in (2.9, 18.4):
        m.light(*face.xy(s, 1.3), 2.6, 4.2, "ffd59a")
    if m.detail:
        for s in (5.35, 7.15, 24.65, 26.35):
            face.box(s, .95, .12, .12, ROOFLINE-1.4, WALL, .1, False)


def porthole(m, face, s, z, floor):
    def disk(r, out, n, tint):
        for i in range(n):
            a, b = tau*i/n, tau*(i+1)/n
            m.tri(face.pt(s, z, out), face.pt(s+r*cos(a), z+r*sin(a), out),
                  face.pt(s+r*cos(b), z+r*sin(b), out), tint)
    if m.detail:
        disk(.52, .04, 14, FRAME)
        disk(.4, .08, 14, WARM[0] if floor == 2 else PANES[0])
        face.panel(s, z-.4, .06, .8, FRAME, .11)
    else:
        disk(.42, .06, 6, WARM[0] if floor == 2 else PANES[0])


def south(m):
    face = m.wall((X, -Y), (X, Y))
    for f, z in enumerate(LEVELS):
        opening(m, face, 9.1, z+.9, 2.3, 1.6, 1, 0, f, 3, True)
        opening(m, face, 13.4, z+.04, 2.4, 2.4, 1, 1, f, 4, True)
        balcony(m, face, 13.4, z, 3.2)
        opening(m, face, 15.75, z+.95, .75, 1.45, 1, 2, f, 1)
        opening(m, face, 18.7, z+.04, 2.4, 2.4, 1, 3, f, 4, True)
        balcony(m, face, 18.7, z, 3.3)
        opening(m, face, 23.1, z+.9, 2.2, 1.6, 1, 4, f)
        slab(m, strip(X, 7.3, X+.72, Y), z-.28, .17)
    # Rounded pilaster between the tower strip and the first window bay.
    m.column(X-.08, -7.05, 0, .62, ROOFLINE-.42, WALL, 14 if m.detail else 8, cap=False)
    slab(m, strip(X, 1.8, X+.9, 6.3), 3.25)
    face.panel(16.1, 0, 1.7, 2.7, DARK, .06)
    for s, w in ((9.1, 2.5), (13.2, 2.4)):
        opening(m, face, s, 1.05, w, 1.9, 4, int(s), 2)
    for s in (18.9, 23.1):
        face.panel(s, 0, 2.5, 2.7, DEEP, .06)
        if m.detail:
            for i in range(5):
                face.panel(s, .4+i*.46, 2.5, .05, GREEN, .09)
    if m.detail:
        for i in range(4):
            face.box(8.1+i*.95, 3.25, .82, .4, .66, METAL, .26)
        for s in (11.0, 16.6, 21.0):
            face.box(s, .95, .11, .11, ROOFLINE-1.4, WALL, .1, False)


def north(m):
    face = m.wall((-X, Y), (-X, -Y))
    for f, z in enumerate(LEVELS):
        for i, s in enumerate((3.6, 10.9, 14.9)):
            opening(m, face, s, z+.04, 2.3, 2.4, 2, i, f, 4, True)
            balcony(m, face, s, z, 3.1)
        opening(m, face, 19.2, z+.9, 1.9, 1.6, 2, 3, f, 3, True)
        opening(m, face, 7.1, z+.9, 1.4, 1.5, 2, 5, f, 2)
        opening(m, face, 23.9, z+.04, 2.6, 2.4, 2, 4, f, 4, True)
        balcony(m, face, 23.9, z, 4.9)
    for s in (3.6, 10.9, 14.9, 19.2, 23.9):
        opening(m, face, s, 1.2, 2.0, 1.6, 4, int(s), 3)


def east(m):
    """Rear elevation, simplified. No clear photograph was found."""
    face = m.wall((X, Y), (-X, Y))
    for f, z in enumerate(LEVELS):
        opening(m, face, 2.0, z+.04, 2.2, 2.4, 3, 0, f, 3)
        balcony(m, face, 2.0, z, 3.5)
        for i, s in enumerate((7.4, 12.0, 16.3, 20.6, 25.2, 29.8)):
            opening(m, face, s, z+.95, 1.8 if i % 2 else 1.2, 1.5, 3, i+1, f, 2)
    for s in (7.4, 16.3, 25.2):
        face.panel(s, 0, 1.5, 2.4, DARK, .06)


def tower(m):
    """Square corner with a triangular balcony cut out of every storey."""
    a, b, c = (TX-CUT, TY), (TX, TY), (TX, TY+CUT)
    n = 7 if m.detail else 3
    curve = [(11.1-.8*cos(pi*i/2/n), -Y-.8*sin(pi*i/2/n)) for i in range(n+1)]
    back = [(TX, -8.2), (10.3, -8.2)]
    m.prism(curve+[a, c]+back, 0, TOWER-.12, WALL, cap=False)
    whole = curve+[a, b, c]+back
    m.prism(whole, TOWER-.12, TOWER, GREEN, cap=ROOF)
    corner = [a, b, c]
    top = LEVELS[-1]+2.5
    m.prism(corner, top, TOWER-.12, WALL, cap=False)
    m.cap(corner[::-1], top, SHADE)
    recess = m.wall(a, c)
    mid = recess.length/2
    for f, z in enumerate(LEVELS):
        opening(m, recess, mid, z+.04, 3.1, 2.35, 5, 0, f, 4, True)
        low, high = z-.85, z+.92
        m.cap(corner[::-1], low, SHADE)
        m.quad((*a, low), (*b, low), (*b, high), (*a, high), WALL)
        m.quad((*b, low), (*c, low), (*c, high), (*b, high), WALL)
        if m.detail:
            t = .14
            d, e, g = (a[0]+t*2.4, TY+t), (TX-t, TY+t), (TX-t, c[1]-t*2.4)
            m.quad((*e, z), (*d, z), (*d, high), (*e, high), SHADE)
            m.quad((*g, z), (*e, z), (*e, high), (*g, high), SHADE)
            m.quad((*a, high), (*b, high), (*e, high), (*d, high), WALL)
            m.quad((*b, high), (*c, high), (*g, high), (*e, high), WALL)
            m.cap(corner, z, SHADE)
            for p, q in ((d, e), (e, g)):
                w = m.wall(p, q)
                w.box(w.length/2, high+.12, w.length, .08, .08, DEEP, .02)
                for s in (.5, w.length/2, w.length-.1):
                    w.panel(s, high, .08, .12, DEEP, .04)
        else:
            m.cap(corner, high, SHADE)
    # The corner cafe is dark and set back, under a plain fascia.
    recess.panel(mid, .1, 5.2, 3.0, glass("3b4442"), .07)
    for p, q in ((a, b), (b, c)):
        face = m.wall(p, q)
        face.box(CUT/2, 2.6, CUT, .16, .75, DARK, -.09)
    m.box(TX-.13, TY+.13, 0, .24, .24, 2.6, DARK, top=False, bottom=False)
    m.light(TX-1.2, TY+1.2, 2.4, 4.6, "ffcf90")
    front = m.wall((11.1, TY), (TX, TY))
    for s in (1.75, 2.75, 3.75):
        front.panel(s, 22.55, .42, .42, DARK, .04)


def rooftop(m):
    # Thin shade beside the tower on one round post, then estimated plant.
    ring = strip(12.6, -8.2, 16.9, -5.7)
    m.prism(ring, 23.0, 23.24, WALL, cap=SHADE)
    m.cap(ring[::-1], 23.0, SHADE)
    m.column(15.85, -6.45, ROOFLINE, .27, 23.0-ROOFLINE, WALL, 10 if m.detail else 6, cap=False)
    m.box(4.2, 1.6, ROOFLINE, 5.2, 4.2, 2.25, WALL, top=ROOF, bottom=False)
    m.box(-7.6, 3.4, ROOFLINE, 4.0, 3.4, 2.0, WALL, top=ROOF, bottom=False)
    for x, y in ((9.6, 6.3), (9.6, 8.7), (-11.7, 7.2)):
        m.column(x, y, ROOFLINE, .92, 1.45, "3f4746", 12 if m.detail else 6)
    # Antenna and vent pipes seen above the parapet from the street.
    m.beam((9.6, -11.9, ROOFLINE), (9.6, -11.9, 23.85), .06, METAL, 4)
    m.box(9.6, -11.9, 23.2, .9, .12, .5, METAL)
    for y in (.4, 1.5, 2.6, 5.9, 7.4, 8.9):
        m.beam((15.8, y, ROOFLINE), (15.8, y, 23.45), .065, WALL, 4 if m.detail else 3)
    if m.detail:
        m.box(4.2, 1.6, ROOFLINE+2.25, 5.5, 4.5, .14, SHADE)
        m.box(-7.6, 3.4, ROOFLINE+2.0, 4.3, 3.7, .14, SHADE)
        m.wall((1.6, -.5), (6.8, -.5)).panel(2.6, ROOFLINE+.05, .95, 1.95, DEEP, .05)
        for x, y in ((-2, -6), (1, -7.5), (-9, -4), (-3, 8), (3, 9)):
            m.box(x, y, ROOFLINE+.12, 1.1, .8, .8, METAL)


def build(m):
    m.cap(strip(-16.7, -14.5, 17.25, 13.7), .04, "bdb8aa")
    body(m)
    west(m)
    south(m)
    north(m)
    east(m)
    tower(m)
    rooftop(m)
