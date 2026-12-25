"""Mrak Hall · University of California, Davis.

Local X follows the entrance fronts and local Y the long wing walls. The main
envelope is measured from USGS lidar. Bay subdivision and openings are drawn
by eye from the references in source.json.
"""
from math import cos, sin, pi
from art import glass, metal, rectangle, window

PLACE = {'name': 'Mrak Hall',
 'at': [-121.74916545, 38.53704378],
 'angle': 12.4,
 'group': 'building',
 'view': [0, 0, 10, 19.05, 63, 150],
 'detail': 67,
 'replace': [],
 'anchor': [0, 0, 27.5]}

CREAM = "e9dec5"
TRIM = "f3ebd8"
SHADE = "cfc4ab"
ROOF = "dedcd4"
LOUVRE = "c8bea2"
FRAME = metal("4c4a47")
RAIL = "dcd8d3"
OXBLOOD = "84483d"
BRICK = "9c6354"
PAVING = "cdc3b2"

X, Y = 17.45, 18.1          # main walls
GX, GY = 15.2, 15.3         # half width of the open gallery on each front
WING, WY = 34.3, 15.8       # outer end and half depth of the low wings
LOW, PARAPET = 5.3, 5.85
GALLERY, SOFFIT, TOP = 17.45, 21.72, 22.5
BAYS = 9
FLOOR = .72                 # entrance terraces above grade
TX, TY, STAIR = 20.6, 29.4, 8.9


def lit_room(face, floor, bay):
    """The same few occupied rooms at both detail levels."""
    return (face*7 + floor*5 + bay*3 + face*bay + floor*floor*bay) % 11 in (2, 7)


def opening(m, f, s, z, w, h, on, out=.05):
    f.panel(s, z, w, h, window("5a6670") if on else glass("333f49"), out)
    if m.detail:
        f.box(s, z-.16, w+.3, .22, .16, TRIM, .08)
        f.panel(s, z+h*.33, w, .09, FRAME, out+.04)
        for e in (-1, 1):
            f.panel(s+e*(w/2+.05), z, .1, h, SHADE, out+.02)


def notched(inset=0):
    """Measured roof outline, stepped back twice at every corner."""
    q = [(19.62, -15.4), (19.62, 15.4), (18.35, 15.4), (18.35, 19.15),
         (15.15, 19.15), (15.15, 20.5)]
    ring = q + [(-x, y) for x, y in q[:1:-1]] + [(-19.62, 15.4), (-19.62, -15.4)]
    ring += [(-x, -y) for x, y in q[2:]] + [(x, -y) for x, y in q[:1:-1]]
    sign = lambda v: (v > 0) - (v < 0)
    return [(x-inset*sign(x), y-inset*sign(y)) for x, y in ring]


def wings(m):
    for side in (-1, 1):
        a, b = sorted((side*(X-.1), side*WING))
        ring = [(a, -WY), (b, -WY), (b, WY), (a, WY)]
        m.prism(ring, -1.1, LOW, CREAM, cap=ROOF)
        mid, length = (a+b)/2, b-a
        for y in (-WY, WY):
            m.box(mid, y-.16*(1 if y > 0 else -1), LOW-.45, length+.12, .5, 1., TRIM, bottom=m.detail)
        m.box(side*(WING-.16), 0, LOW-.45, .5, 2*WY-.68, 1., TRIM, bottom=m.detail)
        walls = m.walls(ring)
        for k, f in enumerate(walls):
            if k != (1 if side > 0 else 3):
                continue
            pitch = 2*GY/BAYS
            for j in range(BAYS):
                s = f.length/2+(j-(BAYS-1)/2)*pitch
                opening(m, f, s, 1.35, 1.15, 2.35, lit_room(k+side+5, 0, j))


def bays(m, f, half, z, top, head, brackets=False):
    """Nine rounded openings between deep paired piers."""
    pitch = 2*half/BAYS
    start = f.length/2-half
    clear = pitch-.82
    for i in range(BAYS+1):
        s = start+i*pitch
        if m.detail:
            for e in (-1, 1):
                f.box(s+e*.25, z, .32, .62, top-z, TRIM, -.28)
            f.box(s, z, .2, .4, top-z, CREAM, -.32)
        else:
            f.box(s, z, .82, .62, top-z, TRIM, -.28)
        if brackets:
            # Each pier flares forward to carry the overhanging roof.
            low, w = top-1., .3
            q = [f.pt(s+e*w, *p) for e in (-1, 1) for p in ((low, .02), (top, .02), (top, 1.65))]
            m.tri(q[0], q[2], q[1], TRIM)
            m.tri(q[3], q[4], q[5], TRIM)
            m.quad(q[0], q[3], q[5], q[2], TRIM)
    f.box(f.length/2, head, 2*half, .44, top-head, CREAM, -.3)
    # Shoulders turn each head into a flattened arch.
    r, steps = .85, 5 if m.detail else 2
    for i in range(BAYS):
        s = start+(i+.5)*pitch
        for e in (-1, 1):
            edge = s+e*clear/2
            arc = [f.pt(edge-e*r*(1-sin(pi*q/2/steps)), head-r*(1-cos(pi*q/2/steps)), -.08)
                   for q in range(steps+1)]
            corner = f.pt(edge, head, -.08)
            for p, q in zip(arc, arc[1:]):
                m.tri(corner, *((p, q) if e > 0 else (q, p)), CREAM)


def railing(m, f, half):
    pitch = 2*half/BAYS
    clear = pitch-.8
    for i in range(BAYS):
        s = f.length/2+(i-(BAYS-1)/2)*pitch
        if m.detail:
            f.box(s, GALLERY+1.02, clear, .1, .09, RAIL, -.25)
            f.box(s, GALLERY+.1, clear, .08, .08, RAIL, -.25)
            for j in range(9):
                f.panel(s+(j-4)*clear/9, GALLERY+.18, .11, .84, RAIL, -.22)
        else:
            f.panel(s, GALLERY+.1, clear, 1., "aba29a", -.22)


def terrace(m, side):
    """Measured raised forecourt with parapets either side of a central stair."""
    m.box(0, side*(Y+TY)/2, -1.1, 2*TX, TY-Y, 1.1+FLOOR, CREAM, top=PAVING, bottom=False)
    for u in (-1, 1):
        m.box(u*(STAIR+TX)/2, side*(TY-.2), FLOOR-.01, TX-STAIR, .4, .65, CREAM,
              top=TRIM, bottom=False)
    for k in (1, 2, 3):
        m.box(0, side*(TY+.17*k), -.6, 2*STAIR, .34*k, .6+FLOOR-.18*k, BRICK, bottom=False)
    m.box(0, side*(TY-.6), FLOOR-.01, 2*STAIR, 1.2, .03, BRICK, bottom=False)


def arcade(m):
    """Recessed oxblood entrance walls behind the arches, north and south."""
    depth = 2.6
    m.prism(rectangle(0, 0, 2*X, 2*(Y-depth)), -1.1, LOW, OXBLOOD, cap=False)
    pitch = 2*GX/BAYS
    for side in (-1, 1):
        a, b = side*X, side*Y
        f = m.wall((a, b), (-a, b))
        for u in (-1, 1):
            m.box(u*(GX+X)/2, side*(Y-depth/2), -1.1, X-GX, depth, LOW+1.1, CREAM,
                  top=False, bottom=False)
        m.box(0, side*(Y-depth/2), -1.1, 2*GX, depth, 1.1+FLOOR+.02, BRICK, bottom=False)
        bays(m, f, GX, FLOOR, LOW, 4.8)
        terrace(m, side)
        for j in range(BAYS):
            s = f.length/2+(j-(BAYS-1)/2)*pitch
            door = 3 <= j <= 5
            w, h = (pitch-.35, 4.2) if door else (1.3, 3.5)
            on = j == 4 or (j == 1 and side < 0)
            f.panel(s, FLOOR+(.05 if door else .55), w, h, window("66747a") if on else glass("34434b"),
                    .05-depth)
            if m.detail:
                f.panel(s, FLOOR+2.55, w, .1, FRAME, .1-depth)
                for e in ((-1, 0, 1) if door else (-1, 1)):
                    f.panel(s+e*(w-.1)/2, FLOOR+(.05 if door else .55), .1, h, FRAME, .09-depth)
        if m.detail:
            m.light(*f.pt(f.length/2, 3.6, -.9), 5, "ffce96")


def penthouse(m):
    ring = rectangle(0, 0, 20.5, 20.7)
    m.prism(ring, TOP-.02, 25.55, CREAM, cap=ROOF)
    for k, f in enumerate(m.walls(ring)):
        # Tan ventilation panels between slim ribs, leaving plain corners.
        n, pitch = (9, 1.85) if k % 2 == 0 else (7, 1.95)
        f.panel(f.length/2, TOP+.4, n*pitch, 2.25, LOUVRE, .05)
        for j in range(n+1):
            f.box(f.length/2+(j-n/2)*pitch, TOP+.3, .24, .2, 2.45, TRIM, .08)
        if m.detail:
            f.box(f.length/2, 25.38, f.length+.12, .3, .32, TRIM, -.05)
            for j in range(n):
                s = f.length/2+(j-(n-1)/2)*pitch
                for q in range(4):
                    f.panel(s, TOP+.66+q*.5, pitch-.3, .07, "9d947b", .085)
    m.box(-5.7, -.2, 25.54, 3.2, 3.8, 1.2, CREAM, top="a9aaa6")
    m.box(-12.1, .5, TOP-.02, 1.9, 3.1, 1., "c9c6bc", top="b4b3ad")
    for x, y, h in ((-8.7, -4.1, 3.), (-8.2, -7., 2.8), (-8.7, -8.4, 2.4)):
        m.wire((x, y, 25.55), (x, y, 25.55+h), .035, "787a7c")


def build(m):
    wings(m)
    arcade(m)
    body = rectangle(0, 0, 2*X, 2*Y)
    m.prism(body, LOW, GALLERY, CREAM, cap="b9b2a2", bottom=True)
    # Solid corners flank the galleries. The top floor sits well behind them.
    for a in (-1, 1):
        for b in (-1, 1):
            m.box(a*(GX+X)/2, b*(GY+Y)/2, GALLERY, X-GX, Y-GY, SOFFIT-GALLERY, CREAM,
                  top=False, bottom=False)
    core = rectangle(0, 0, 2*(X-2.1), 2*(Y-2.1))
    m.prism(core, GALLERY, SOFFIT, OXBLOOD, cap=False)
    for k, f in enumerate(m.walls(core)):
        half = GX if k % 2 == 0 else GY
        pitch = 2*half/BAYS
        for j in range(BAYS):
            s = f.length/2+(j-(BAYS-1)/2)*pitch
            on = lit_room(k, 4, j)
            f.panel(s, GALLERY+.12, 2.3, 3.2, window("646b7c") if on else glass("4c5468"), .05)
            if m.detail:
                f.panel(s, GALLERY+.12, .1, 3.2, FRAME, .09)
                f.panel(s, GALLERY+2.35, 2.3, .09, FRAME, .1)
    for k, f in enumerate(m.walls(body)):
        half = GX if k % 2 == 0 else GY
        pitch = 2*half/BAYS
        for floor, z in ((1, 6.35), (2, 10.25), (3, 14.1)):
            for j in range(BAYS):
                opening(m, f, f.length/2+(j-(BAYS-1)/2)*pitch, z, 1.15, 2.7, lit_room(k, floor, j))
        f.box(f.length/2, GALLERY-.42, f.length+.3, .42, .44, TRIM, .04)
        if m.detail:
            for z in (9.5, 13.4):
                f.panel(f.length/2, z, f.length, .07, SHADE, .025)
        bays(m, f, half, GALLERY, SOFFIT, SOFFIT-.45, True)
        railing(m, f, half)
    # A thin lower lip separates the soffit from the broad roof slab.
    m.prism(notched(.32), SOFFIT, 22.08, TRIM, cap=False, bottom=True)
    m.prism(notched(), 22.06, TOP, TRIM, cap=ROOF, bottom=True)
    penthouse(m)
