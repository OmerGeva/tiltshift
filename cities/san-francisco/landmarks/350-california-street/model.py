"""A pale column-and-spandrel bank tower with a low copper cone on its roof."""
from zlib import crc32
from math import atan2, cos, pi, sin, tau
from art import circle, glass, metal, window

# Local axes follow the block: -x Sansome Street, -y California Street, +y Halleck Street.
PLACE = dict(name="350 California Street", at=[-122.4008696, 37.7933849], angle=9.2,
             group="building", order=101, detail=54, view=[0, 0, 56, 17.8, 52, 102],
             anchor=[0, 0, 106],
             replace=[[[18.77, 19.52], [-18.24, 19.71], [-18.4, -17.52], [18.65, -17.57], [18.68, -7.87],
                       [20.28, -7.9], [20.42, -9.02], [26.66, -8.91], [26.62, 10.78], [20.2, 10.93],
                       [20.28, 9.74], [18.74, 9.74]]])

FACE = 18.72                    # outer tangent of the round columns and the parapet
COL, R = 17.75, .97             # corner column centre and radius
INNER = 10.0                    # intermediate column line
WALL, PANE = 17.72, 17.42       # spandrel and window planes
BASE, STOREY, BELT = 16.2, 4.18, 2.1
SILL0 = 18.8                    # underside of the first spandrel
TOP, ROOF = 99.6, 98.4

STONE = "d8d3c8"
PALE = "e2ddd2"
SOFFIT = "8f8c86"
DARK = glass("26343f")
LOBBY = glass("2f4a4b")
ROOMS = [window(c) for c in ("33424d", "3c4850", "2e3f4b")]
VENT = metal("565a5b")
JOINT = "aaa69d"


def square(r):
    return [(-r, -r), (r, -r), (r, r), (-r, r)]


def band(m, w, a, b, z, h, tint, face, depth, under=True, over=True):
    """A projecting strip along one bay. Its ends die into the columns."""
    lo, hi = face-depth, face
    m.quad(w.pt(a, z, hi), w.pt(b, z, hi), w.pt(b, z+h, hi), w.pt(a, z+h, hi), tint)
    if over:
        m.quad(w.pt(a, z+h, hi), w.pt(b, z+h, hi), w.pt(b, z+h, lo), w.pt(a, z+h, lo), tint)
    if under:
        m.quad(w.pt(a, z, lo), w.pt(b, z, lo), w.pt(b, z, hi), w.pt(a, z, hi), SOFFIT)


def build(m):
    # Glass envelope behind the frame, with a closed lid below the parapet.
    shell = square(PANE)
    m.sides(shell, BASE-2.7, shell, 92.7, DARK)
    walls = m.walls(square(0.001+COL))   # s runs along each face from corner to corner
    mid = COL+.001
    edge = COL+.001                      # distance from centre to the reference plane

    for side, w in enumerate(walls):     # south, east, north, west
        bays = [(mid-COL+R*.8, mid-INNER-R*.8, 2), (mid-INNER+R*.8, mid+INNER-R*.8, 6),
                (mid+INNER+R*.8, mid+COL-R*.8, 2)]
        for k, (a, b, panes) in enumerate(bays):
            if side == 1 and k == 1:
                continue                 # the service core covers this bay
            face = WALL-edge
            for f in range(17):
                z = SILL0+f*STOREY
                band(m, w, a, b, z, BELT, STONE, face, WALL-PANE, m.detail, m.detail)
                if m.detail:             # pale sill line above each spandrel
                    w.panel((a+b)/2, z+BELT-.24, b-a, .24, PALE, face+.05)
            # Beam, louvre strip and transfer beam.
            band(m, w, a, b, 90.2, 1.5, STONE, face+.35, .65)
            w.panel((a+b)/2, 91.7, b-a, .95, VENT, PANE-edge+.12)
            band(m, w, a, b, 13.5, BASE-13.5, STONE, face+.5, .8)
            if m.detail:
                step = (b-a)/panes
                for f in range(18):
                    z = BASE if f == 0 else SILL0+(f-1)*STOREY+BELT
                    h = SILL0-BASE if f == 0 else STOREY-BELT
                    for i in range(1, panes):
                        w.panel(a+i*step, z, .1, h, "71797d", PANE-edge+.05)
                n = round((b-a)/.9)
                for i in range(n):
                    w.panel(a+(i+.5)*(b-a)/n, 91.75, .22, .85, STONE, PANE-edge+.2)

            # Scattered occupied rooms, identical at both levels of detail.
            step = (b-a)/panes
            for f in range(18):
                z = BASE if f == 0 else SILL0+(f-1)*STOREY+BELT
                h = SILL0-BASE if f == 0 else STOREY-BELT
                for i in range(panes):
                    key = crc32(f"{side}/{k}/{f}/{i}".encode()) % 100
                    if key < 13:
                        w.panel(a+(i+.5)*step, z+.16, step-.24, h-.32,
                                ROOMS[key % 3], PANE-edge+.07)

            # Tall banking hall between the piers. Solid studded corners.
            if k == 1:
                w.panel((a+b)/2, -1, b-a, 14.5, LOBBY, 16.7-edge)
                if m.detail:
                    for i in range(1, 9):
                        w.panel(a+i*(b-a)/9, .2, .12, 13.3, metal("6d7a78"), 16.78-edge)
                    w.panel((a+b)/2, 4.7, b-a, .22, metal("6d7a78"), 16.8-edge)
                    for i in (2, 6):
                        w.panel(a+(i+.5)*(b-a)/9, .3, 1.7, 3.6, window("506461"), 16.77-edge)
            else:
                w.panel((a+b)/2, -1, b-a, 12.1, "bcb8ae", 17.2-edge)
                band(m, w, a, b, 11.1, 1.7, STONE, face+.3, .82)
                w.panel((a+b)/2, 12.8, b-a, .7, VENT, 17.2-edge)
                if m.detail:
                    for i in range(8):
                        w.panel(a+(i+.5)*(b-a)/8, 12.8, .26, .7, STONE, 17.3-edge)
                    # A coarse relief grid stands in for the small round studs.
                    for i in range(7):
                        for j in range(9):
                            s, z, d = a+(i+.5)*(b-a)/7, 1.3+j*1.08, .27
                            tip = w.pt(s, z, 17.38-edge)
                            ring = [w.pt(s+d*x, z+d*y, 17.215-edge)
                                    for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
                            for p, q in zip(ring, ring[1:]+ring[:1]):
                                m.tri(p, q, tip, "d3cfc5")

    # Round columns stand proud of the walls, from pavement to parapet.
    spots = {(x, y) for x in (-COL, COL) for y in (-COL, -INNER, INNER, COL)}
    spots |= {(x, y) for y in (-COL, COL) for x in (-INNER, INNER)}
    for x, y in sorted(spots):
        m.column(x, y, -1.5, R, 94.15, PALE, 12 if m.detail else 8, cap=False,
                 phase=pi/12 if m.detail else pi/8)
        if m.detail:                     # panel joints on the street side only
            corner = abs(x) == abs(y)
            out = atan2(y, x) if corner else (0 if x > 0 else pi) if abs(x) == COL else (pi/2 if y > 0 else -pi/2)
            n, half = (8, 2*pi/3) if corner else (5, 5*pi/12)   # shares the column's facets
            for f in range(18):
                z = SILL0+f*STOREY+BELT/2-STOREY
                arc = [(x+(R+.035)*cos(out-half+2*half*i/n), y+(R+.035)*sin(out-half+2*half*i/n))
                       for i in range(n+1)]
                for p, q in zip(arc, arc[1:]):
                    m.quad((*p, z), (*q, z), (*q, z+.13), (*p, z+.13), JOINT)

    # Deep blank parapet with rounded corners.
    def rounded(r, c, n):
        return [(sx*(r-c)+c*cos(t+i*pi/2/n), sy*(r-c)+c*sin(t+i*pi/2/n))
                for sx, sy, t in ((-1, -1, pi), (1, -1, 3*pi/2), (1, 1, 0), (-1, 1, pi/2))
                for i in range(n+1)]
    n = 4 if m.detail else 2
    outer, inner = rounded(FACE, .97, n), rounded(FACE-2, .3, n)
    m.sides(outer, 92.65, outer, TOP, PALE)
    m.cap(outer, TOP, "d2cec4", [inner])
    m.cap(outer[::-1], 92.65, SOFFIT)
    m.sides(inner[::-1], ROOF, inner[::-1], TOP, "c9c6be")
    m.cap(inner, ROOF, "c4c9ca")
    if m.detail:
        for side, w in enumerate(m.walls(square(FACE))):
            for s in (FACE-COL+1.6, FACE-INNER, FACE+INNER, FACE+COL-1.6):
                if side == 1 and abs(s-FACE) < 11:
                    continue
                pts = [w.pt(s+.62*cos(pi+pi*i/6), TOP-.75+.62*sin(pi+pi*i/6), .04) for i in range(7)]
                for p, q in zip(pts[1:], pts[2:]):
                    m.tri(pts[0], p, q, "77756f")
            for i in range(1, 10):
                w.panel(FACE*2*i/10, 92.75, .07, 6.1, JOINT, .03)

    # Shallow standing-seam cone on a tan disc.
    sides = 32 if m.detail else 16
    m.column(0, 0, ROOF, 12.4, .06, "b9a386", sides)
    m.column(0, 0, ROOF+.06, 7.25, .9, "3f403c", sides, cap=False)
    m.cap(circle(0, 0, 7.7, sides)[::-1], ROOF+.96, "3f403c")
    copper = metal("8e9a86")
    m.column(0, 0, ROOF+.96, 7.7, .3, copper, sides, cap=False)
    m.column(0, 0, ROOF+1.26, 7.7, 1.75, copper, sides, upper=2.9, cap=False)
    m.column(0, 0, ROOF+3.01, 2.9, .25, metal("7b8475"), sides//2, cap=metal("a9aea6"))
    if m.detail:
        for i in range(32):
            t = tau*(i+.5)/32
            c, s = cos(t), sin(t)
            u, v = -s*.045, c*.045
            lo, hi = (7.6, ROOF+1.33), (2.95, ROOF+3.06)
            m.quad((lo[0]*c-u, lo[0]*s-v, lo[1]), (lo[0]*c+u, lo[0]*s+v, lo[1]),
                   (hi[0]*c+u, hi[0]*s+v, hi[1]), (hi[0]*c-u, hi[0]*s-v, hi[1]), "75806f")

    # Blank service core on the east side, rising into the rooftop plant room.
    core = [(17.0, -8.8), (19.9, -8.8), (19.9, -10.2), (26.5, -10.2), (26.5, 10.4),
            (19.9, 10.4), (19.9, 9.0), (17.0, 9.0)]
    m.sides(core, -1.5, core, ROOF, STONE)
    house = [(9.4, -8.8), (19.9, -8.8), (19.9, -10.2), (26.5, -10.2), (26.5, 10.4),
             (19.9, 10.4), (19.9, 9.0), (9.4, 9.0)]
    m.sides(house, ROOF, house, 103.05, PALE)
    m.cap(house, 103.05, "cfd0cb")
    m.box(14.5, -.2, 103.05, 6.2, 5.9, 1.35, PALE, top="bfc1bd", bottom=False)
    if m.detail:
        for x, y in ((21.6, -8.6), (21.6, 8.8)):
            m.box(x, y, 103.05, 2.4, 1.9, .45, VENT, bottom=False)
        for x, y in ((6.0, -13.2), (5.2, 12.6)):
            m.column(x, y, ROOF, .5, .9, metal("aeb2b0"), 8)
        for w in m.walls(core):
            if w.length < 3:
                continue
            for f in range(5):
                w.panel(w.length/2, BASE+f*4*STOREY, w.length, .1, JOINT, .03)
