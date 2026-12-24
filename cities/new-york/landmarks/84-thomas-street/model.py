"""84 Thomas Street, an 1870 cast-iron front between two taller lofts."""
from math import cos, pi, sin

from art import brick, glass, metal, warm

PLACE = dict(name="84 Thomas Street", at=[-74.0084717, 40.7171613], angle=-31,
             group="building", view=[0, 8, 11, 21.09, 52, 261],
             anchor=[0, 4, 24], detail=60, replace=[[0, 0, 6, 18]])

# Footprint corners in local metres. The street is +Y, and east is +X.
SE, NE, NW, SW = (5.14, -13.24), (4.81, 13.33), (-5.12, 13.21), (-4.79, -13.36)
IRON = "8d594c"
IRON_LIGHT = "9c6859"
IRON_DARK = "744a40"
BLACK = metal("2b2e31")
BLACK_TRIM = metal("3b3f42")
ESCAPE = metal("25282b")
SASH = "3e302b"
REAR = brick("8f6355")
PARTY = "7d574b"
ROOF = "bfbbb0"
CURB = "a9a79e"
SKY = glass("86aaa1")
FLOORS = (5.95, 10.2, 14.0, 17.1, 19.75)
PIER = .62
BACK = -.3     # window plane behind the iron front


def roof(y):
    """Lidar plane, falling to the rear yard."""
    return 20.72 + .048*y


def room(floor, bay, side):
    """The same occupied rooms at both detail levels."""
    lit = {(1, 1, 0), (1, 2, 0), (3, 3, 0), (4, 0, 0),
           (0, 2, 1), (2, 0, 1), (3, 2, 1), (3, 3, 1)}
    if (floor, bay, side) in lit:
        return warm("8c9896")
    return glass(("3d4b55", "495963", "344049")[(floor*5 + bay*7 + side) % 3])


def slab(m, x0, x1, y0, y1, top, paint, cap=None):
    """A low roof fitting whose top and base follow the fall."""
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(ring, roof(y0) - .06, roof((y0+y1)/2) + top, paint, cap=cap or paint)


def body(m):
    a, b = (NE[0], NE[1]+BACK), (NW[0], NW[1]+BACK)
    ring = [SE, a, b, SW]
    paints = (PARTY, IRON_DARK, PARTY, REAR)
    for p, q, paint in zip(ring, ring[1:]+ring[:1], paints):
        m.quad((*p, -1.2), (*q, -1.2), (*q, roof(q[1])), (*p, roof(p[1])), paint)
    m.quad(*((*p, roof(p[1])) for p in ring), ROOF)


def street_floor(m, wall, floor, z, top):
    pitch = (wall.length - 2*PIER) / 4
    head = top - .72
    mid = wall.length / 2
    clear = pitch - .44
    # One belt and one flat spandrel close the storey around the openings.
    wall.box(mid, z-.02, wall.length, .52, .2, IRON_LIGHT, BACK+.26)
    wall.box(mid, head, wall.length-2*PIER, -BACK, top-head-.02, IRON, BACK/2)
    if m.detail:
        wall.box(mid, z-.17, wall.length, .42, .15, IRON, BACK+.21)
        wall.panel(mid, head+.27, wall.length-2*PIER, .07, IRON_LIGHT, .03)
    for i in range(4):
        s = PIER + (i+.5)*pitch
        w, sill = pitch-.3, z+.18
        wall.panel(s, sill, w, head-sill, room(floor, i, 0), BACK+.04)
        # Softened upper corners give the iron openings their flat arches.
        r, n = .46, 4 if m.detail else 1
        for side in (-1, 1):
            corner = wall.pt(s+side*clear/2, head+.01, -.02)
            arc = [wall.pt(s+side*(clear/2-r+r*sin(k*pi/2/n)),
                           head-r+r*cos(k*pi/2/n), -.02) for k in range(n+1)]
            for p, q in zip(arc, arc[1:]):
                if side < 0:
                    m.tri(corner, p, q, IRON)
                    m.tri(q, p, corner, IRON)
                else:
                    m.tri(corner, q, p, IRON)
                    m.tri(p, q, corner, IRON)
        if m.detail:
            h = head-sill
            wall.panel(s, sill, .07, h, SASH, BACK+.075)
            wall.panel(s, sill+h*.5, w, .1, SASH, BACK+.08)
            wall.panel(s, sill, w, .1, SASH, BACK+.08)
            wall.panel(s, head-.12, w, .12, SASH, BACK+.08)
            for side in (-1, 1):
                wall.panel(s+side*(clear/2-.05), sill, .1, h, SASH, BACK+.08)
            if i == 0:
                wall.panel(s, sill+h*.27, clear, .14, "c9bfae", BACK+.13)
    for i in range(5):
        s = PIER + i*pitch
        wide = .44 if 0 < i < 4 else .24
        off = 0 if 0 < i < 4 else (.12 if i == 0 else -.12)
        wall.box(s+off, z+.18, wide, .17, head-z-.18, IRON_DARK, BACK+.085, top=False)
        x, y = wall.xy(s+off, BACK+.17)
        m.column(x, y, z+.18, .145, head-z-.18, IRON_LIGHT, 10 if m.detail else 5, cap=False)
        if m.detail:
            wall.box(s+off, z+.18, .38, .32, .16, IRON, BACK+.17)
            wall.box(s+off, head-.62, .36, .32, .09, IRON, BACK+.17)
    for s in (PIER/2, wall.length-PIER/2):
        wall.box(s, z+.18, PIER, -BACK, top-z-.2, IRON, BACK/2, top=False)
        if m.detail:
            n = round((top-z-.4)/.42)
            step = (top-z-.4)/n
            for j in range(n):
                wall.box(s, z+.22+j*step, PIER-.05, .08, step-.07, IRON_LIGHT, .03)


def cornice(m, wall):
    mid, length = wall.length/2, wall.length
    wall.box(mid, 19.73, length, .42, 1.42, BLACK, BACK+.21, top=False)
    wall.box(mid, 21.12, length+.02, 1.02, .2, BLACK_TRIM, BACK+.51)
    wall.box(mid, 21.32, length+.02, 1.17, .23, BLACK, BACK+.585)
    pitch = (length - 2*PIER)/4
    for i in range(5):
        s = PIER/2 if i == 0 else length-PIER/2 if i == 4 else PIER+i*pitch
        wall.box(s, 20.0, .3, .5, 1.12, BLACK_TRIM, .36, top=False)
        if m.detail:
            wall.box(s, 19.82, .22, .25, .2, BLACK, .23)
    if m.detail:
        wall.box(mid, 19.8, length, .1, .12, BLACK_TRIM, .15)
        for i in range(4):
            for j in range(1, 5):
                s = PIER + (i+j/5)*pitch
                wall.box(s, 20.55, .15, .38, .57, BLACK_TRIM, .3, top=False)
            wall.panel(PIER+(i+.5)*pitch, 20.1, pitch*.72, .3, BLACK_TRIM, .15)


def storefront(m, wall):
    length, base = wall.length, 1.15
    pitch = (length-2*PIER)/4
    wall.box(length/2, 0, length, -BACK, base, BLACK, BACK/2, top=False)
    wall.box(length/2, 4.95, length, .42, .5, BLACK, BACK+.21, top=False)
    wall.box(length/2, 5.45, length, .8, .3, BLACK_TRIM, BACK+.4)
    wall.box(length/2, 5.75, length, .62, .19, BLACK, BACK+.31)
    for s in (PIER/2, length-PIER/2):
        wall.box(s, base, PIER, .36, 3.8, BLACK, BACK+.18, top=False)
        if m.detail:
            for z, h in ((1.4, .7), (2.7, 1.8)):
                wall.panel(s, z, .38, h, BLACK_TRIM, .085)
            x, y = wall.xy(s, .07)
            m.beam((x, y, 2.4), (*wall.xy(s, .12), 2.4), .15, BLACK_TRIM, 10)
    block = glass("a9b9ad")
    centre = [PIER+(i+.5)*pitch for i in range(4)]
    wall.panel(centre[0], base, pitch, 3.8, "33363a", BACK+.03)
    wall.panel(centre[1], base, pitch, 3.8, BLACK, BACK+.03)
    wall.panel(centre[1]+.2, base+.08, 1.0, 2.2, glass("354047"), BACK+.06)
    wall.panel(centre[1], base+2.55, pitch-.4, .95, warm("a99d85"), BACK+.06)
    wall.panel(centre[2], base, pitch, 2.3, BLACK_TRIM, BACK+.03)
    wall.panel(centre[2], base+2.3, pitch, 1.5, block, BACK+.03)
    wall.panel(centre[3], base, pitch, 3.8, block, BACK+.03)
    for i in range(1, 4):
        x, y = wall.xy(PIER+i*pitch, -.08)
        m.column(x, y, base, .19, 3.8, BLACK_TRIM, 12 if m.detail else 6, cap=False)
        if m.detail:
            m.column(x, y, base, .27, .3, BLACK, 12)
            m.column(x, y, 4.62, .2, .33, BLACK, 12, upper=.29)
    if m.detail:
        for j in range(15):
            wall.panel(centre[0], base+.12+j*.245, pitch-.35, .07, "484b4d", BACK+.06)
        wall.panel(centre[1]-.68, base+.08, .22, 2.2, glass("465159"), BACK+.06)
        wall.panel(centre[1], base+2.98, pitch-.4, .07, BLACK, BACK+.09)
        wall.panel(centre[2], base, .05, 2.3, "15181a", BACK+.06)
        for i, low, high in ((2, 3.45, 4.95), (3, base, 4.95)):
            for j in range(1, 6):
                wall.panel(centre[i]-pitch/2+j*pitch/6, low, .045, high-low, "6d776f", BACK+.055)
            n = round((high-low)/.38)
            for j in range(1, n):
                wall.panel(centre[i], low+j*(high-low)/n, pitch-.3, .045, "6d776f", BACK+.06)
        for i in range(17):
            wall.box((i+.5)*length/17, 5.24, .15, .24, .21, BLACK_TRIM, .22, top=False)
    # The raised loading platform keeps its street rail and east steps.
    deck, front = 1.12, 1.45
    wall.box((1.15+length)/2, -.35, length-1.15, front, deck+.35, BLACK, front/2, top="77766f")
    for i in range(4):
        wall.box(.14+i*.29, -.35, .29, front-.15, .35+deck*(i+1)/5, BLACK_TRIM,
                 (front-.15)/2, top="77766f")
    if m.detail:
        for z in (deck+.48, deck+.95):
            m.beam(wall.pt(1.2, z, front-.07), wall.pt(length-.06, z, front-.07), .025, ESCAPE, 4)
        m.beam(wall.pt(.05, .95, front-.2), wall.pt(1.2, deck+.95, front-.07), .025, ESCAPE, 4)
        for i in range(7):
            s = 1.2+i*(length-1.26)/6
            m.beam(wall.pt(s, deck, front-.07), wall.pt(s, deck+.95, front-.07), .025, ESCAPE, 4)
        for s in (3.75, 7.75):
            wall.box(s, deck, .5, .5, .55, BLACK_TRIM, 1.03, top="4b4036")
            m.column(*wall.xy(s, 1.03), deck+.55, .24, 1.25, "4c6647", 7, upper=.03, cap=False)
        wall.box(centre[0], 4.35, .2, .22, .24, "b99b62", BACK+.15)


def guard(m, wall, a, b, z, depth, near):
    """An open iron balcony. Thin bars stay legible from the pavement."""
    out = near+depth
    wall.box((a+b)/2, z-.07, b-a, depth, .08, ESCAPE, near+depth/2)
    for h in ((.5, .95) if m.detail else (.95,)):
        path = [wall.pt(a, z+h, near), wall.pt(a, z+h, out),
                wall.pt(b, z+h, out), wall.pt(b, z+h, near)]
        m.rail(path, .027, ESCAPE, 4 if m.detail else 3)
    n = round((b-a)/.42) if m.detail else 2
    for i in range(n+1):
        s = a+(b-a)*i/n
        m.beam(wall.pt(s, z, out), wall.pt(s, z+.95, out), .016 if m.detail else .025, ESCAPE, 3)
    if m.detail:
        for i in range(3):
            s = a+.15+(b-a-.3)*i/2
            m.beam(wall.pt(s, z-.65, near-.02), wall.pt(s, z-.05, out-.12), .03, ESCAPE, 4)


def flight(m, wall, start, end, out, rise=.85):
    """Two stringers, treads and one outer handrail."""
    (s, z), (t, u) = start, end
    for d in (out-.27, out+.27):
        m.beam(wall.pt(s, z, d), wall.pt(t, u, d), .042, ESCAPE, 4 if m.detail else 3)
    if m.detail:
        n = max(4, round(abs(z-u)/.27))
        for i in range(1, n):
            k = i/n
            wall.box(s+(t-s)*k, z+(u-z)*k, .22, .52, .025, ESCAPE, out)
        m.beam(wall.pt(s, z+rise, out+.27), wall.pt(t, u+rise, out+.27), .022, ESCAPE, 4)
    else:
        m.quad(wall.pt(s, z, out-.2), wall.pt(s, z, out+.2),
               wall.pt(t, u, out+.2), wall.pt(t, u, out-.2), ESCAPE)
        m.quad(wall.pt(t, u, out-.2), wall.pt(t, u, out+.2),
               wall.pt(s, z, out+.2), wall.pt(s, z, out-.2), ESCAPE)


def escapes(m, front, rear):
    # Lidar returns put the four street balconies near 6, 10.3, 14.1 and 17.1 m.
    levels = (6.12, 10.36, 14.16, 17.26)
    for z in levels:
        guard(m, front, 2.85, 9.3, z, .95, .2)
    for low, high in zip(levels, levels[1:]):
        flight(m, front, (4.35, high), (8.35, low), .8)
    # The counterbalanced lower stair rests nearly level over the platform.
    flight(m, front, (3.7, 6.05), (5.1, 5.2), .98)
    flight(m, front, (5.1, 5.2), (9.75, 5.08), .98, .3)
    for z in (4.2, 8.15, 12.1, 16.05):
        guard(m, rear, 5.2, 8.0, z, .95, .05)
    for low, high in ((4.2, 8.15), (8.15, 12.1), (12.1, 16.05)):
        flight(m, rear, (5.6, high), (7.6, low), .62)


def rear_wall(m, wall):
    pitch = wall.length/4
    for floor, z in enumerate((1.3, 5.3, 9.25, 13.2, 17.0)):
        for i in range(4):
            s, h = (i+.5)*pitch, 2.15 if floor < 4 else 1.85
            wall.panel(s, z, 1.18, h, room(floor, i, 1), .035)
            if m.detail:
                wall.box(s, z-.14, 1.45, .16, .14, "b7aa98", .08)
                wall.box(s, z+h, 1.45, .1, .22, "b7aa98", .05)
                wall.panel(s, z+h*.48, 1.18, .08, SASH, .07)
                wall.panel(s, z, .06, h, SASH, .065)
    wall.box(wall.length/2, 19.82, wall.length, .16, .32, CURB, .06)


def skylight(m, x, y, w, d, panes=1):
    slab(m, x-w/2, x+w/2, y-d/2, y+d/2, .22, "66736d")
    z = roof(y)+.245
    for i in range(panes):
        cw = w/panes
        cx = x-w/2+(i+.5)*cw
        a, b, c, e = cx-cw/2+.09, cx+cw/2-.09, y-d/2+.09, y+d/2-.09
        m.quad((a, c, z), (b, c, z), (b, e, z), (a, e, z), SKY)


def pipe(m, x, y, h, r=.06, hood=False):
    z = roof(y)
    m.beam((x, y, z-.04), (x, y, z+h), r, "777a77", 6 if m.detail else 4)
    if hood:
        m.column(x, y, z+h, r*2.4, .16, "8d918e", 7 if m.detail else 4)


def rooftop(m):
    # Positions follow 2017 lidar, checked against the 2024 overhead view.
    # Stair bulkhead against the east wall. Its lid tilts gently west.
    x0, x1, y0, y1 = 2.3, 4.55, 9.3, 12.6
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    tops = [22.75, 23.05, 23.05, 22.75]
    for i in range(4):
        j = (i+1) % 4
        m.quad((*ring[i], roof(y0)-.05), (*ring[j], roof(y0)-.05),
               (*ring[j], tops[j]), (*ring[i], tops[i]), "b0a79a")
    m.quad(*((*p, z) for p, z in zip(ring, tops)), "c3beb2")
    if m.detail:
        door = m.wall((x0, y1), (x0, y0))
        door.panel(1.8, roof(10.8)+.04, .85, 1.35, "596268", .03)
    # Long enclosure and exhaust beside the taller east neighbour.
    ring = [(3.35, -5.6), (4.8, -5.6), (4.8, -2.4), (3.35, -2.4)]
    tops = [22.88, 22.88, 22.25, 22.25]
    for i in range(4):
        j = (i+1) % 4
        m.quad((*ring[i], 20.35), (*ring[j], 20.35),
               (*ring[j], tops[j]), (*ring[i], tops[i]), "8d8b84")
    m.quad(*((*p, z) for p, z in zip(ring, tops)), "a5a299")
    slab(m, 2.45, 3.45, -1.1, .55, 1.15, metal("7f8585"))
    m.column(2.95, -.3, roof(-.3)+1.15, .34, .95, metal("989d9b"), 10 if m.detail else 6)
    m.beam((3.0, -.7, roof(-.7)+.85), (3.75, -2.5, roof(-2.5)+.95), .22,
           metal("8e9492"), 8 if m.detail else 5)
    # Broad framed skylight, then the smaller domestic lights.
    slab(m, -3.4, -.45, 4.55, 5.95, .3, "55534d")
    z = roof(5.25)+.34
    m.quad((-3.18, 4.8, z), (-.67, 4.8, z), (-.67, 5.7, z), (-3.18, 5.7, z), glass("b7c2ba"))
    if m.detail:
        for i in range(1, 7):
            m.box(-3.18+i*2.51/7, 5.25, z, .05, .9, .035, "6e6d66", bottom=False)
        m.box(-1.925, 5.25, z, 2.5, .05, .04, "6e6d66", bottom=False)
    for args in ((2.4, 7.1, 1.7, 1.0, 2), (2.95, 2.55, 1.7, 1.0, 2),
                 (-2.55, 1.35, 1.25, 1.25), (-2.25, -2.95, 1.75, .95, 2),
                 (-.65, -4.6, .9, .95), (2.65, -9.25, 1.3, 1.35),
                 (-2.15, -11.35, 1.75, .95, 2)):
        skylight(m, *args)
    # Condensers in the northwest corner.
    for x, y in ((-4.05, 11.6), (-3.2, 11.65), (-4.0, 10.45)):
        slab(m, x-.38, x+.38, y-.28, y+.28, .95, "c9ccc7")
        if m.detail:
            m.column(x, y, roof(y)+.96, .22, .04, "5a6062", 10)
    pipe(m, 1.05, -1.75, .85, .08, True)
    pipe(m, 1.25, -2.45, .45)
    pipe(m, -1.35, -9.75, .8, hood=True)
    z = roof(3.35)+.45
    m.beam((-4.65, 3.35, z), (-3.05, 3.35, z), .07, "777a77", 6 if m.detail else 4)
    m.beam((-3.05, 3.35, z), (-3.05, 3.35, z-.5), .07, "777a77", 6 if m.detail else 4)
    # Rear guard. Overview keeps its line with fewer sides.
    z = roof(-13.1)
    n = 4 if m.detail else 3
    m.beam((-4.65, -13.15, z+1.05), (4.95, -13.05, z+1.05), .03, ESCAPE, n)
    if m.detail:
        m.beam((-4.65, -13.15, z+.55), (4.95, -13.05, z+.55), .025, ESCAPE, n)
    for i in range(5):
        x = -4.65+i*2.4
        m.beam((x, -13.15+i*.025, z-.05), (x, -13.15+i*.025, z+1.05), .03, ESCAPE, n)
    if m.detail:
        for y in (-8.2, 8.7):
            m.box(.1, y, roof(y)+.012, 9.5, .05, .012, "bdb8ab", bottom=False)


def build(m):
    front, rear = m.wall(NE, NW), m.wall(SW, SE)
    body(m)
    storefront(m, front)
    for floor in range(4):
        street_floor(m, front, floor+1, FLOORS[floor], FLOORS[floor+1])
    cornice(m, front)
    rear_wall(m, rear)
    escapes(m, front, rear)
    rooftop(m)
