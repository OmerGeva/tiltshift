"""52 White Street. Marble arcades over an iron storefront, 1866-68."""
from math import cos, pi, sin

from art import brick, glass, metal, warm

PLACE = dict(name="52 White Street", at=[-74.0038417, 40.7186095], angle=-31.03,
             group="building", view=[0, -10, 13.5, 20.2, 46, 50],
             anchor=[0, -8, 28], detail=46, replace=[[-.6, .7, 4, 8]])

# Footprint size, moved .94 m onto the surveyed row. The marble skin stands on FRONT and the sashes sit behind it.
WEST, EAST, FRONT, REAR = -4.67, 4.71, -12.95, 12.97
DEEP = .42
MARBLE, TRIM, SHADE = "e6d8b8", "f2e7cf", "cdbc98"
IRON, IRON_HI, IRON_LO = "636a6f", "7b8287", "484e53"
SASH = "5d656b"
STEEL = "8b9296"
PANES = [glass(c) for c in ("4d6070", "576b79", "43566a")]
LIT = warm("8e8a7c")
BRICK, ROOF, COPING = brick("a98c78"), "bfbbb0", "d8d1c2"

LEVELS = [5.3, 10.15, 14.65, 18.95, 23.05]
PIER, COLUMN = .74, .40
PITCH = (EAST - WEST - 2*PIER) / 4
OPEN = PITCH - COLUMN
RISE = .43
FRONT_LIT = {(1, 0), (1, 1), (2, 3), (3, 1)}
REAR_LIT = {(0, 2), (2, 0), (2, 1), (3, 3)}


def slope(y):
    """Roof surface falls from the street to the yard."""
    return 24.55 - (y + 12.5) * 1.55 / 25.4


def curve(s, width, spring, rise, n):
    """Points on a shallow arch, left to right."""
    return [(s - width/2*cos(pi*i/n), spring + rise*sin(pi*i/n)**.82)
            for i in range(n+1)]


def pane(m, wall, s, width, sill, spring, rise, paint, out, n):
    wall.panel(s, sill, width, spring-sill, paint, out)
    pts = curve(s, width, spring, rise, n)
    for (a, za), (b, zb) in zip(pts, pts[1:]):
        m.tri(wall.pt(s, spring, out), wall.pt(b, zb, out), wall.pt(a, za, out), paint)


def diamond(m, wall, s, z, r, h, tint, out):
    m.quad(wall.pt(s, z-h, out), wall.pt(s+r, z, out),
           wall.pt(s, z+h, out), wall.pt(s-r, z, out), tint)


def disc(m, wall, s, z, r, tint, out, n=10):
    for i in range(n):
        a, b = 2*pi*i/n, 2*pi*(i+1)/n
        m.tri(wall.pt(s, z, out), wall.pt(s+r*cos(a), z+r*sin(a), out),
              wall.pt(s+r*cos(b), z+r*sin(b), out), tint)


def ornament(m, wall, s, z, round_, out, tint, field, k=1.):
    if round_:
        disc(m, wall, s, z, .17*k, tint, out)
        disc(m, wall, s, z, .1*k, field, out+.02)
    else:
        diamond(m, wall, s, z, .2*k, .25*k, tint, out)
        diamond(m, wall, s, z, .11*k, .14*k, field, out+.02)


def column(m, wall, s, bottom, top, r, tint, hi):
    x, y = wall.xy(s, .02)
    n = 10 if m.detail else 5
    m.column(x, y, bottom, r, top-bottom, tint, n, upper=r*.9, cap=False, phase=pi/n)
    if m.detail:
        m.column(x, y, bottom, r*1.42, .2, hi, 8, upper=r*1.12, phase=pi/8)
        m.column(x, y, top-.3, r*1.12, .07, hi, 8, phase=pi/8)
        m.column(x, y, top-.17, r*1.05, .17, hi, 8, upper=r*1.45, phase=pi/8)


def storey(m, wall, k):
    base, top = LEVELS[k], LEVELS[k+1]
    n = 10 if m.detail else 4
    plinth = base + (.62 if k < 2 else .42)
    spring = top - .5 - RISE - .16
    # Continuous sill course below the arcade.
    wall.box(wall.length/2, base, wall.length-2*PIER, DEEP, plinth-base, MARBLE, -DEEP/2)
    edge = [PIER + i*PITCH for i in range(5)]
    for i, s in enumerate(edge):
        end = i in (0, 4)
        half = COLUMN/2
        at = s + (half/2 if i == 0 else -half/2 if i == 4 else 0)
        width = half if end else COLUMN
        wall.box(at, plinth, width, DEEP, spring-plinth, SHADE, -DEEP/2-.02, top=False)
        wall.panel(at, spring, width, top-spring, MARBLE, 0)
        c = s + (.13 if i == 0 else -.13 if i == 4 else 0)
        column(m, wall, c, plinth, spring, .165, TRIM, TRIM)
        if m.detail:
            wall.box(c, base, .3 if end else .46, .2, plinth-base, TRIM, .06)
    for i in range(4):
        s = (edge[i]+edge[i+1])/2
        arch = curve(s, OPEN, spring, RISE, n)
        for (a, za), (b, zb) in zip(arch, arch[1:]):
            m.quad(wall.pt(a, za), wall.pt(b, zb), wall.pt(b, top), wall.pt(a, top), MARBLE)
            m.quad(wall.pt(a, za, -DEEP), wall.pt(b, zb, -DEEP),
                   wall.pt(b, zb), wall.pt(a, za), SHADE)
        if m.detail:
            outer = curve(s, OPEN+.28, spring, RISE+.15, n)
            for j in range(n):
                (a, za), (b, zb), (c, zc), (d, zd) = arch[j], arch[j+1], outer[j+1], outer[j]
                m.quad(wall.pt(a, za, .08), wall.pt(b, zb, .08),
                       wall.pt(c, zc, .08), wall.pt(d, zd, .08), TRIM)
                m.quad(wall.pt(d, zd, .08), wall.pt(c, zc, .08),
                       wall.pt(c, zc), wall.pt(d, zd), TRIM)
                m.quad(wall.pt(a, za), wall.pt(b, zb),
                       wall.pt(b, zb, .08), wall.pt(a, za, .08), SHADE)
        # Dark timber surround, then a two-over-two sash.
        pane(m, wall, s, OPEN, plinth, spring, RISE, SASH, .012-DEEP, n)
        light = LIT if (k, i) in FRONT_LIT else PANES[(i*2+k*3+i*k) % 3]
        sill, crown = plinth+.1, spring-.06
        pane(m, wall, s, OPEN-.24, sill, crown, RISE-.05, light, .05-DEEP, n)
        if m.detail:
            wall.panel(s, sill, .06, crown+RISE-.07-sill, SASH, .09-DEEP)
            middle = sill + (crown+RISE-sill)*.49
            wall.panel(s, middle, OPEN-.2, .09, IRON_LO, .1-DEEP)
            if k == 0 and i == 0:
                # Paired doors give onto the fire balcony.
                wall.panel(s, middle+.12, OPEN-.2, .12, SASH, .11-DEEP)
                wall.panel(s, sill, .2, middle-sill+.1, SASH, .105-DEEP)
                wall.panel(s, sill, OPEN-.2, .3, SASH, .11-DEEP)
            if k < 2:
                z = (base+plinth)/2+.04
                wall.panel(s, base+.12, OPEN-.3, plinth-base-.18, SHADE, .02)
                ornament(m, wall, s, z, k == 1, .05, TRIM, SHADE, .85)


def pier(m, wall, s, base, top, round_, stone, hi, low):
    """A paneled end pilaster, with a small bracket under each course."""
    wall.box(s, base, PIER, DEEP+.08, top-base, stone, -(DEEP-.08)/2, top=False)
    if not m.detail:
        return
    z = base + (top-base)*.47
    for a, b in ((base+.32, z-.42), (z+.42, top-.86)):
        wall.panel(s, a, .42, b-a, low, .1)
        wall.panel(s, a+.07, .28, b-a-.14, stone, .12)
    ornament(m, wall, s, z, round_, .125, hi, low, 1.15)
    if not round_:
        for j in (-1, 1):
            a = .3*j
            m.quad(*(wall.pt(s+x, z+j*.4+dz, .13) for x, dz in
                     ((0, a), (-.21*j, 0), (-.21*j, .09*j), (0, a+.09*j))), hi)
            m.quad(*(wall.pt(s+x, z+j*.4+dz, .13) for x, dz in
                     ((0, a+.09*j), (.21*j, .09*j), (.21*j, 0), (0, a))), hi)
    wall.box(s, top-.66, .4, .2, .5, low, .16)
    for j in (-1, 1):
        wall.box(s+j*.14, top-.62, .09, .1, .44, hi, .28)


def storefront(m, wall):
    L, top = wall.length, LEVELS[0]
    # The iron entablature carries the marble front.
    wall.box(L/2, 4.28, L, DEEP+.12, .72, IRON, -(DEEP-.12)/2)
    wall.box(L/2, 5.0, L+.02, DEEP+.42, .14, IRON_HI, -(DEEP-.42)/2)
    wall.box(L/2, 5.14, L+.02, DEEP+.56, .16, IRON, -(DEEP-.56)/2, top=IRON_HI)
    for s in (PIER/2, L-PIER/2):
        pier(m, wall, s, .02, 4.95, False, IRON, IRON_HI, IRON_LO)
    for i in range(5):
        s = PIER + i*PITCH + (.17 if i == 0 else -.17 if i == 4 else 0)
        column(m, wall, s, .72, 4.28, .19, IRON, IRON_HI)
        wall.box(s, .02, .46, .5, .7, IRON, -.02)
    # Setback timber and glass. The two middle bays are doors.
    for i in range(4):
        s = PIER + (i+.5)*PITCH
        width = PITCH - .24
        wall.panel(s, .02, width+.24, 4.28, IRON_LO, .015-DEEP)
        door = i in (1, 2)
        wall.panel(s, 3.3, width-.12, .78, PANES[2], .06-DEEP)
        paint = "b8c9c4" if i == 0 else LIT if i == 2 else PANES[i % 3]
        if door:
            for j in (-1, 1):
                wall.panel(s+j*width*.235, .62, width*.27, 2.42, paint, .06-DEEP)
        else:
            wall.panel(s, .95, width-.2, 2.2, paint, .06-DEEP)
        if m.detail:
            wall.panel(s, 3.14, width+.1, .13, IRON, .1-DEEP)
            if door:
                wall.panel(s, .36, .05, 2.75, IRON_HI, .1-DEEP)
                wall.panel(s+.1, 1.5, .05, .36, metal("b6aea0"), .13-DEEP)
            else:
                wall.box(s, .36, width, .2, .5, IRON, .1-DEEP)
    # Stepped platform over the original sidewalk vault.
    wall.box(L/2, 0, L-.1, .5, .16, "4b4e50", 1.13)
    wall.box(L/2, 0, L-.1, .75, .32, "55585a", .52)
    if m.detail:
        for i in range(9):
            wall.box(.8+i*(L-1.6)/8, .32, .62, .3, .025, "7d8784", .62)
        for s in (6.75, 8.65):
            for out in (.3, 1.05):
                x, y = wall.xy(s, out)
                m.box(x, y, .16, .05, .05, 1.08, IRON_LO)
            m.beam(wall.pt(s, 1.22, .3), wall.pt(s, 1.22, 1.05), .025, IRON_LO, 4)


def fire_escape(m, wall):
    # A second-floor balcony drops to a long counterbalanced walkway.
    z, low = 5.86, 4.3
    wall.box(2.55, z, 4.4, .95, .12, STEEL, .62)
    wall.box(5.05, low, 7.7, .62, .12, STEEL, 1.18)
    wall.box(1.75, low-.12, 1.15, .5, .28, STEEL, 1.18)
    a, b = (2.2, z), (4.0, low+.1)
    for out in (.92, 1.45):
        m.beam(wall.pt(*a, out), wall.pt(*b, out), .055, STEEL, 4)
    if not m.detail:
        return
    for i in range(1, 8):
        t = i/8
        wall.box(a[0]+(b[0]-a[0])*t, z+(b[1]-z)*t, .2, .5, .035, STEEL, 1.18)
    for s in (3.6, 4.7):
        m.beam(wall.pt(s, z, 1.02), wall.pt(4.0, low+.1, 1.02), .05, STEEL, 4)
    m.beam(wall.pt(4.65, z+1.15, .06), wall.pt(4.7, z+.1, 1.05), .035, STEEL, 4)
    m.beam(wall.pt(.42, z+1.15, .06), wall.pt(.4, z+.1, 1.05), .035, STEEL, 4)
    m.beam(wall.pt(1.75, low+.1, 1.08), wall.pt(1.75, z+1.4, 1.08), .025, STEEL, 4)

    def rail(points, height, base, gap):
        for (s, o), (u, p) in zip(points, points[1:]):
            for q in (.5, 1):
                m.beam(wall.pt(s, base+height*q, o), wall.pt(u, base+height*q, p),
                       .022, STEEL, 4)
            n = max(1, round((abs(u-s)+abs(p-o))/gap))
            for i in range(n+1):
                t = i/n
                m.wire(wall.pt(s+(u-s)*t, base, o+(p-o)*t),
                       wall.pt(s+(u-s)*t, base+height, o+(p-o)*t), .014, STEEL)
    rail([(.38, .16), (.38, 1.07), (2.15, 1.07)], 1.0, z+.12, .2)
    rail([(4.1, 1.47), (8.0, 1.47), (8.85, 1.47)], .75, low+.12, .75)
    rail([(4.1, .9), (8.85, .9)], .75, low+.12, .95)


def crown(m, wall):
    L, base = wall.length, LEVELS[-1]
    x = (WEST+EAST)/2
    w = EAST-WEST
    # Marble frieze, then the bracketed sheet-metal cornice.
    m.box(x, FRONT+.36, base, w, .72, .66, MARBLE, top=False, bottom=False)
    m.box(x, FRONT+.32, base+.66, w, .8, 1.09, IRON, top=False)
    m.box(x, FRONT+.0, 24.8, w, 1.5, .16, IRON_HI)
    m.box(x, FRONT-.06, 24.96, w, 1.68, .26, IRON, top=IRON_HI, bottom=False)
    marks = [.3, PIER+PITCH, PIER+3*PITCH, L-.3]
    for s in marks:
        wall.box(s, 23.7, .36, .72, 1.12, IRON_HI, .4)
        wall.box(s, 23.18, .34, .42, .52, IRON, .24)
        wall.box(s, 24.82, .46, 1.0, .46, IRON_HI, .48)
        if m.detail:
            wall.box(s, 23.06, .24, .26, .14, IRON_LO, .2)
            for j in (-1, 0, 1):
                wall.box(s+j*.11, 23.8, .05, .06, .9, IRON_LO, .79)
    if m.detail:
        for a, b, n in zip(marks, marks[1:], (4, 8, 4)):
            for i in range(n):
                s = a + (b-a)*(i+.75)/(n+.5)
                wall.box(s, 24.38, .2, .5, .42, IRON_HI, .33)
            count = round((b-a)/.24)
            for i in range(1, count):
                wall.box(a+(b-a)*i/count, 23.9, .12, .1, .17, IRON_HI, .13)
            wall.panel((a+b)/2, base+.18, b-a-.5, .3, SHADE, .03)
            wall.panel((a+b)/2, base+.22, b-a-.6, .22, TRIM, .045)
            disc(m, wall, (a+b)/2, base+.33, .15, SHADE, .065, 8)
        wall.box(L/2, base, L, .1, .1, TRIM, .05)
    # Open triangular pediment over the central two bays. Its cartouche is blank.
    a, b = marks[1]-.32, marks[2]+.32
    mid, eave, peak = (a+b)/2, 25.22, 26.28
    m.tri(wall.pt(a, eave, .62), wall.pt(b, eave, .62), wall.pt(mid, peak-.08, .62), IRON_LO)
    m.tri(wall.pt(b, eave, -.5), wall.pt(a, eave, -.5), wall.pt(mid, peak, -.5), IRON)
    for s, end in ((a, 1), (b, -1)):
        p, q = (s, eave), (mid, peak)
        under = [(s+end*.75, eave), (mid, peak-.27)]
        face = [wall.pt(*p, 1.0), wall.pt(*under[0], 1.0),
                wall.pt(*under[1], 1.0), wall.pt(*q, 1.0)]
        m.quad(*(face if end == 1 else face[::-1]), IRON_HI)
        slab = [wall.pt(*p, 1.0), wall.pt(*q, 1.0), wall.pt(*q, -.5), wall.pt(*p, -.5)]
        m.quad(*(slab if end == 1 else slab[::-1]), IRON)
        soffit = [wall.pt(*under[0], .62), wall.pt(*under[1], .62),
                  wall.pt(*under[1], 1.0), wall.pt(*under[0], 1.0)]
        m.quad(*(soffit if end == 1 else soffit[::-1]), IRON_LO)
    if m.detail:
        wall.panel(mid, eave+.04, 1.15, .36, IRON_HI, .66)
        wall.panel(mid, eave+.4, .5, .18, IRON_HI, .66)
        for j in (-1, 1):
            disc(m, wall, mid+j*.78, eave+.2, .17, IRON_HI, .68, 8)
            wall.panel(mid+j*1.25, eave+.04, .5, .12, IRON_HI, .66)


def rear(m):
    wall = m.wall((EAST, REAR), (WEST, REAR))
    for k in range(4):
        base = LEVELS[k] + (.75 if k else .9)
        for i in range(4):
            s = wall.length*(i+.5)/4
            height = 2.5 if k < 3 else 2.2
            wall.panel(s, base, 1.32, height, SASH, .03)
            light = LIT if (k, i) in REAR_LIT else PANES[(i+k*2) % 3]
            wall.panel(s, base+.08, 1.14, height-.16, light, .06)
            if m.detail:
                wall.panel(s, base+height*.49, 1.2, .08, IRON_LO, .09)
                wall.panel(s, base+.08, .05, height-.16, SASH, .085)
                wall.box(s, base-.16, 1.55, .16, .16, SHADE, .08)
                wall.box(s, base+height, 1.55, .08, .24, SHADE, .04)
    # Low yard addition behind the store.
    m.box((WEST+EAST)/2, 14.18, 0, EAST-WEST-.04, 2.42, 4.45, BRICK, top="9d9a92", bottom=False)
    if m.detail:
        back = m.wall((EAST-.02, 15.39), (WEST+.02, 15.39))
        for i in range(3):
            back.panel(back.length*(i+.5)/3, 1.3, 1.5, 1.8, PANES[i], .04)


def roof(m):
    y0, y1 = FRONT+.6, REAR
    corners = [(WEST, y0), (EAST, y0), (EAST, y1), (WEST, y1)]
    m.quad(*[(x, y, slope(y)) for x, y in corners], ROOF)
    for i, (a, b) in enumerate(zip(corners, corners[1:]+corners[:1])):
        if i:
            m.quad((*a, 0), (*b, 0), (*b, slope(b[1])), (*a, slope(a[1])), BRICK)

    def curb(x0, x1, a, b, height, tint=COPING):
        ring = [(x0, a), (x1, a), (x1, b), (x0, b)]
        for p, q in zip(ring, ring[1:]+ring[:1]):
            m.quad((*p, slope(p[1])-.02), (*q, slope(q[1])-.02),
                   (*q, slope(q[1])+height), (*p, slope(p[1])+height), BRICK)
        m.quad(*[(*p, slope(p[1])+height) for p in ring], tint)
    curb(EAST-.32, EAST, y0, y1, .78)
    curb(WEST, WEST+.28, y0, y1, .3)
    curb(WEST+.28, EAST-.32, y1-.25, y1, .3)
    # Street bulkhead with paired flues, and the stucco stack above the yard.
    m.box(3.2, -9.65, 24.2, 2.05, 3.1, 2.4, BRICK, top="8d8b86", bottom=False)
    m.box(3.72, 11.3, 23, 1.33, 2.9, 2.75, "d3cabb", top=COPING, bottom=False)
    m.box(3.72, 9.2, 23.1, 1.33, 1.3, 1.45, "d3cabb", top=COPING, bottom=False)
    # The central skylight is nearly opaque from above.
    m.box(1.4, -1.75, 23.7, 1.55, 2.35, .85, metal("8c8c88"), top=glass("5a5250"), bottom=False)
    if m.detail:
        for j in range(1, 3):
            m.box(1.4, -2.93+j*.78, 24.55, 1.5, .06, .04, IRON_HI, bottom=False)
        for x, y in ((2.85, -10.35), (3.45, -9.85), (2.95, -9.05)):
            m.column(x, y, 26.6, .13, .45, metal("a7aaa8"), 8)
            m.column(x, y, 27.05, .27, .3, metal("d9dbd8"), 10, upper=.14)
        m.box(3.72, 11.3, 25.75, .7, 1.5, .05, IRON_LO, bottom=False)
        for x, y in ((3.0, 1.6), (2.9, -6.1)):
            m.box(x, y, slope(y)-.05, .95, .95, .33, "8a8177", top="6d645d", bottom=False)
        for x, y, h in ((3.95, .4, .7), (4.05, 3.9, 1.1), (3.9, -5.6, .8), (-2.6, 4.7, .5)):
            m.column(x, y, slope(y)-.05, .09, h, metal("a7aaa8"), 6)
        # Change of roofing sheet near the yard.
        m.box(-.7, 9.3, slope(9.3), 7.3, .14, .08, "aaa69c", bottom=False)


def build(m):
    roof(m)
    rear(m)
    wall = m.wall((WEST, FRONT), (EAST, FRONT))
    storefront(m, wall)
    for k in range(4):
        storey(m, wall, k)
        for s in (PIER/2, wall.length-PIER/2):
            pier(m, wall, s, LEVELS[k], LEVELS[k+1], k % 2 == 1, MARBLE, TRIM, SHADE)
        if k:
            z = LEVELS[k]
            wall.box(wall.length/2, z-.22, wall.length, .2, .12, SHADE, .1)
            wall.box(wall.length/2, z-.1, wall.length, .34, .16, TRIM, .17)
    crown(m, wall)
    fire_escape(m, wall)
    # Window air conditioners recorded in the third bay.
    s = PIER + 2.5*PITCH
    for k, z in ((1, LEVELS[1]+.66), (2, LEVELS[2]+.46), (3, LEVELS[4]-1.45)):
        wall.box(s+(.2 if k < 3 else 0), z, .66, .72, .44, "c9cbc6", .02)
        if m.detail:
            wall.panel(s+(.2 if k < 3 else 0), z+.05, .56, .34, IRON_LO, .4)
    m.light(*wall.pt(PIER+2.5*PITCH, 3.0, .7), 4.5, "ffc98a")
