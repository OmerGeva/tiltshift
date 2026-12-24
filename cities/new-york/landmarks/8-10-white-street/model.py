"""8-10 White Street, a cast-iron store and loft in Tribeca."""
from math import pi, sin, cos
from art import brick, glass, metal, warm

# Local +X runs east along White Street and -Y faces the street.
WEST, EAST, FRONT, REAR = -6.43, 5.87, -11.45, 9.59
WING, BACK = -.52, 13.5
PLACE = dict(name="8-10 White Street", at=[-74.00562237, 40.71942266], angle=-31.45,
             group="building", view=[-.3, -5, 12, 19.85, 54, 76], anchor=[0, -3, 27],
             detail=60, replace=[[(-6.2, -11.5), (5.6, -11.5), (5.6, 13.2),
                                  (-.3, 13.2), (-.3, 9.3), (-6.2, 9.3)]])

IRON = "dfded7"
SHADE = "cfcfca"
LINE = "b9bab6"
SASH = metal("3d4246")
DOOR = "676d70"
STEEL = metal("7d8284")
BLACK = "2b2d30"
BRICK = brick("a5826f")
ROOF = "b9b3a4"
COPING = "d2cdc0"
DARK = "5b5a5a"

PIER = .92                       # rusticated end pier
PITCH = (EAST-WEST-2*PIER)/5
FACE = .42                       # cast-iron plane in front of the glass
SPRUNG = .33                     # rise of each segmental head
# Finished floor, top of the entablature, for each upper story.
FLOORS = [(6.25, 11.3), (11.3, 15.85), (15.85, 20.0), (20.0, 23.55)]
SHADES = {(0, 1): .5, (0, 2): .72, (0, 3): .55, (0, 4): .55, (1, 1): .6,
          (2, 0): .35, (2, 3): .5, (3, 2): .55}
LAMPS = {(0, 3), (1, 1), (2, 4), (3, 2)}


def bay(i):
    return PIER+(i+.5)*PITCH


def opening(m, w, floor, i, sill, spring, top):
    """Deep segmental opening, two-over-two sash and alternating voussoirs."""
    s, half = bay(i), PITCH/2-.27
    n = 8 if m.detail else 4

    def head(t, extra=0):
        return spring+extra+SPRUNG*(1-t*t)
    ts = [j*2/n-1 for j in range(n+1)]
    pane = (warm("a08a69") if (floor, i) in LAMPS
            else glass(("475763", "3f4f5c", "52636d")[(floor*7+i*5) % 3]))
    w.panel(s, sill, 2*half, spring-sill, pane, .05)
    for a, b in zip(ts, ts[1:]):
        p, q = s+a*half, s+b*half
        m.quad(w.pt(p, spring, .05), w.pt(q, spring, .05),
               w.pt(q, head(b), .05), w.pt(p, head(a), .05), pane)
        # The iron spandrel and its soffit form one continuous arcade.
        m.quad(w.pt(p, head(a), FACE), w.pt(q, head(b), FACE),
               w.pt(q, top, FACE), w.pt(p, top, FACE), IRON)
        m.quad(w.pt(p, head(a), 0), w.pt(q, head(b), 0),
               w.pt(q, head(b), FACE), w.pt(p, head(a), FACE), SHADE)
    drop = SHADES.get((floor, i))
    if drop and (floor, i) not in LAMPS:
        h = (spring-sill)*drop
        w.panel(s, spring-h, 2*half-.16, h, "d9d5c6", .075)
    if not m.detail:
        w.panel(s, sill+(spring+SPRUNG-sill)*.5, 2*half, .09, SASH, .1)
        return
    middle = sill+(spring+SPRUNG-sill)*.5
    w.panel(s, sill, .07, head(0)-sill, SASH, .11)
    w.panel(s, middle, 2*half, .1, SASH, .13)
    for side in (-1, 1):
        w.panel(s+side*(half-.05), sill, .1, spring-sill, SASH, .12)
    w.panel(s, sill, 2*half, .11, SASH, .125)
    for a, b in zip(ts, ts[1:]):
        m.quad(w.pt(s+a*half, head(a)-.1, .12), w.pt(s+b*half, head(b)-.1, .12),
               w.pt(s+b*half, head(b), .12), w.pt(s+a*half, head(a), .12), SASH)

    # A raised arch with projecting blocks, separated by shadowed joints.
    def ring(t, height, out):
        wide = half+.02+height*.42
        return w.pt(s+t*wide, spring+height+SPRUNG*(1-t*t), out)
    for a, b in zip(ts, ts[1:]):
        m.quad(ring(a, .08, .455), ring(b, .08, .455), ring(b, .3, .455), ring(a, .3, .455), LINE)
        m.quad(ring(a, .3, .56), ring(b, .3, .56), ring(b, .42, .56), ring(a, .42, .56), IRON)
        m.quad(ring(a, .42, FACE), ring(a, .42, .56), ring(b, .42, .56), ring(b, .42, FACE), IRON)
        m.quad(ring(a, .3, FACE), ring(b, .3, FACE), ring(b, .3, .56), ring(a, .3, .56), SHADE)
    for j in range(11):
        t = (j-5)/5.35
        if j == 5:
            continue
        a, b = t-.052, t+.052
        m.quad(ring(a, .07, .53), ring(b, .07, .53), ring(b, .29, .53), ring(a, .29, .53), IRON)
        m.quad(ring(a, .07, .43), ring(b, .07, .43), ring(b, .07, .53), ring(a, .07, .53), SHADE)
    w.box(s, spring+SPRUNG-.03, .26, .3, .5, IRON, .53)
    w.panel(s, spring+SPRUNG+.05, .15, .3, LINE, .7)


def column(m, w, s, z, top, r, out, sides=10):
    """Engaged Tuscan shaft with its square plinth and stepped capital."""
    if not m.detail:
        w.box(s, z, r*1.8, r*1.8, top-z, IRON, out)
        return
    x, y = w.xy(s, out)
    w.box(s, z, r*2.7, r*2.7, .12, IRON, out)
    m.lathe(x, y, [(r*1.25, z+.12), (r*1.2, z+.22), (r, z+.27), (r*.86, top-.3),
                   (r*1.12, top-.26), (r*.9, top-.21), (r*1.25, top-.1)], IRON, sides)
    w.box(s, top-.1, r*2.65, r*2.65, .1, IRON, out)


def quoins(m, w, s, z, top, count):
    w.box(s, z, PIER, FACE, top-z, SHADE, FACE/2)
    if m.detail:
        step = (top-z)/count
        for j in range(count):
            w.box(s, z+j*step+.045, PIER-.02, .14, step-.09, IRON, FACE+.03)


def cornice(m, w, z, h, out, extra=0):
    """Projecting course with a shadowed lower molding."""
    w.box(w.length/2, z+h*.55, w.length+2*extra, out, h*.45, IRON, out/2)
    w.box(w.length/2, z, w.length, out-.16, h*.55, SHADE, (out-.16)/2)


def upper(m, w):
    for f, (z, top) in enumerate(FLOORS):
        base, entab = z+.02, top-.4
        sill = z+(.6 if f == 0 else .16)
        spring = entab-SPRUNG-.62
        for i in range(5):
            opening(m, w, f, i, sill, spring, entab)
            if f == 0:
                w.box(bay(i), base, PITCH, FACE-.08, sill-base, IRON, (FACE-.08)/2)
        for i in range(6):
            s = PIER+i*PITCH
            if 0 < i < 5:
                w.box(s, sill, .54, FACE, entab-sill, IRON, FACE/2)
                if f == 0:
                    w.box(s, base, .58, .62, sill-base, IRON, .31)
                    if m.detail:
                        w.panel(s, base+.14, .3, .3, LINE, .64)
                column(m, w, s, sill, spring+.02, .165, FACE+.02)
                if m.detail:
                    w.box(s, spring+.02, .32, .2, .26, IRON, FACE+.04)
                    centre = w.pt(s, entab-.2, FACE+.05)
                    rim = [w.pt(s+.13*cos(pi*j/4), entab-.2+.13*sin(pi*j/4), FACE+.05)
                           for j in range(8)]
                    for j in range(8):
                        m.tri(centre, rim[j], rim[(j+1) % 8], LINE)
            else:
                side = .135 if i == 0 else -.135
                w.box(s+side, sill, .27, FACE, entab-sill, IRON, FACE/2)
        for s in (PIER/2, w.length-PIER/2):
            quoins(m, w, s, base, entab, 9-f)
        if f < 3:
            cornice(m, w, entab, .42, .78, .04)
            w.box(w.length/2, entab-.1, w.length, .5, .1, LINE, .25)


def crown(m, w):
    """Bracketed cornice. The lidar puts its lip at 25.05 m."""
    bottom = FLOORS[-1][1]-.4
    w.box(w.length/2, bottom, w.length, .5, 1.5, IRON, .25)
    w.box(w.length/2, bottom+.08, w.length, .62, .13, SHADE, .31)
    w.box(w.length/2, 24.4, w.length+.1, 1.36, .22, SHADE, .68)
    w.box(w.length/2, 24.62, w.length+.2, 1.52, .43, IRON, .76, top="b5b4ae")
    n = 21 if m.detail else 11
    for i in range(n):
        s = .74+(w.length-1.48)*i/(n-1)
        w.box(s, 23.86, .24, .62, .54, IRON, .79)
        if m.detail:
            w.box(s, 23.72, .2, .28, .16, SHADE, .62)
    for s in (.28, w.length-.28):
        w.box(s, 23.2, .5, .8, 1.22, IRON, .72)


def shop(m, w):
    floor, head = 1.35, 5.2
    # Continuous dark back plane avoids gaps behind the recessed joinery.
    w.panel(w.length/2, -.5, w.length, 6.4, DOOR, .03)
    w.box(w.length/2, head, w.length, .62, .62, IRON, .31)
    cornice(m, w, 5.82, .43, .98, .08)
    if m.detail:
        for i in range(27):
            w.box(.4+(w.length-.8)*i/26, 5.7, .17, .22, .14, SHADE, .73)
    for s in (PIER/2, w.length-PIER/2):
        w.box(s, -.5, PIER+.12, .72, 2.35, IRON, .36)
        w.box(s, 1.85, PIER, .5, head-1.85, SHADE, .25)
        if m.detail:
            w.panel(s, .75, .62, .75, LINE, .735)
            w.box(s, 1.8, PIER+.2, .82, .13, IRON, .4)
            for j in range(7):
                w.box(s, 1.99+j*.43, PIER-.02, .14, .35, IRON, .53)
            w.box(s, 5.02, PIER+.1, .68, .18, IRON, .34)
    for i in range(1, 5):
        s = PIER+i*PITCH
        w.box(s, .3, .62, .62, 1.5, IRON, .36)
        if m.detail:
            w.panel(s, .78, .38, .72, LINE, .685)
            w.box(s, 1.8, .72, .72, .1, IRON, .36)
        column(m, w, s, 1.9 if m.detail else 1.8, head, .2, .36, 12)
    width = PITCH-.42
    for i in range(5):
        s = bay(i)
        if i == 0:                         # rolling shutter
            w.panel(s, .9, width, head-.9, metal("55595b"), .08)
            w.box(s, 3.45, width, .16, .2, DOOR, .1)
            if m.detail:
                for j in range(21):
                    z = 1.02+j*.195
                    if not 3.35 < z < 3.7:
                        w.panel(s, z, width-.08, .055, "42474a", .1)
            continue
        w.panel(s, 4.35, width, .72, glass("394750"), .07)
        if i == 4:                         # residential entrance
            w.panel(s+.22, floor, 1.02, 2.12, "7d8386", .11)
            w.panel(s+.22, 3.58, 1.02, .52, warm("b39464"), .09)
            w.panel(s-.55, floor+.55, .3, 2.3, glass("425059"), .09)
            if m.detail:
                w.panel(s+.62, 2.32, .07, .24, "c7c9c8", .14)
                for j in range(5):
                    w.panel(s-.15+j*.185, 3.58, .035, .52, DOOR, .12)
            continue
        if i == 1 and m.detail:            # louvered transom over the doors
            for j in range(6):
                w.panel(s, 4.4+j*.105, width-.1, .055, "50585c", .09)
        for side in (-1, 1):
            w.panel(s+side*width*.245, 2.1, width*.35, 2.0, glass("4a5358"), .09)
            if m.detail:
                w.box(s+side*width*.245, 1.45, width*.36, .05, .5, "777d80", .07)
        if m.detail:
            w.panel(s, floor, .035, 2.85, "42474a", .1)
            w.box(s, 4.2, width, .16, .12, DOOR, .1)

    # Raised iron vault and the two flights that meet the sidewalk.
    w.box(w.length/2, -.5, w.length-2*PIER-.12, 1.35, 1.72, BLACK, .675)
    for s, span in ((bay(0)+PITCH/2, 2*PITCH-.2), (bay(4), PITCH-.2)):
        for j in range(3):
            w.box(s, -.5, span, .32, 1.44-j*.27, metal("393c3f"), 1.51+j*.32)
        if m.detail:
            for end in (-1, 1):
                x = s+end*(span/2-.05)
                m.rail([w.pt(x, .55, 2.25), w.pt(x, 1.4, 2.25),
                        w.pt(x, 2.12, 1.25), w.pt(x, 1.22, 1.25)], .028, BLACK, 4)


def shell(m):
    """Party walls follow the shallow roof fall measured by lidar."""
    slope = 1.2/(REAR-FRONT)

    def roof(y):
        return 24.5-slope*(min(y, REAR)-FRONT)
    ring = [(WEST, FRONT), (EAST, FRONT), (EAST, REAR), (EAST, BACK),
            (WING, BACK), (WING, REAR), (WEST, REAR)]
    for i, (a, b) in enumerate(zip(ring, ring[1:]+ring[:1])):
        rise = 0 if i == 0 else .42
        za, zb = roof(a[1])+rise, roof(b[1])+rise
        m.quad((*a, -.6), (*b, -.6), (*b, zb), (*a, za), BRICK if i else IRON)
        if i == 0:
            continue
        w = m.wall(a, b)
        # Reentrant corners need the coping carried past the wall junction.
        p, q = w.pt(0, za, -.24), w.pt(w.length, zb, -.24)
        m.quad((*a, za), (*b, zb), q, p, COPING)
        m.quad(q, (q[0], q[1], zb-rise), (p[0], p[1], za-rise), p, "9b9488")
    h = roof(REAR)
    m.quad((WEST, FRONT, 24.5), (EAST, FRONT, 24.5), (EAST, REAR, h), (WEST, REAR, h), ROOF)
    m.quad((WING, REAR, h), (EAST, REAR, h), (EAST, BACK, h), (WING, BACK, h), "c4b294")
    # Courtyard windows. Their number and spacing are estimates.
    for wall, spots in ((m.wall((EAST, BACK), (WING, BACK)), (1.6, 4.7)),
                        (m.wall((WING, REAR), (WEST, REAR)), (1.5, 4.3)),
                        (m.wall((WEST, 8.4), (WEST, 1.4)), (1.8, 5.1))):
        for f, (z, top) in enumerate(FLOORS):
            for j, s in enumerate(spots):
                on = (f*5+j*3+len(spots)*int(wall.length)) % 9 == 1
                wall.panel(s, z+.9, 1.15, top-z-1.65, warm("937e60") if on else glass("475660"), .05)
                if m.detail:
                    wall.panel(s, z+.9+(top-z-1.65)*.5, 1.15, .07, SASH, .08)
                    wall.box(s, z+.76, 1.35, .2, .13, COPING, .08)
    return roof


def unit(m, x, y, z, h=1.35, size=.85, angle=0):
    # Lidar gives the top. A low stand carries each compact fan unit.
    case = min(h, .95)
    if h > case:
        m.box(x, y, z, size*.8, size*.8, h-case, "8e908d", angle, top=False, bottom=False)
    m.box(x, y, z+h-case, size, size, case, "bfc1bd", angle)
    if m.detail:
        m.column(x, y, z+h+.015, size*.36, .05, DARK, 10)


def rooftop(m, roof):
    # Front stair bulkhead with one chamfered corner.
    bulk = [(-6.15, -11.25), (-2.8, -11.25), (-2.8, -9.5), (-3.55, -8.7), (-6.15, -8.7)]
    m.prism(bulk, 24, 26.05, BRICK, cap=False)
    peak = (-4.5, -10.1, 26.65)
    for a, b in zip(bulk, bulk[1:]+bulk[:1]):
        m.tri((*a, 26.05), (*b, 26.05), peak, "77716a")
    if m.detail:
        m.wall(bulk[2], bulk[3]).panel(.55, 24.25, .75, 1.65, DOOR, .04)

    # Rear terrace enclosure, stair cabin and sloping glass roof.
    wall = "8f8779"
    m.box(2.15, 4.35, 23.2, 3.7, 6.2, .78, "a89b84", bottom=False)
    m.box(2.3, 1.25, 23.2, 4.0, .2, 1.87, wall, bottom=False)
    m.box(.4, 4.35, 23.2, .2, 6.0, 1.85, wall, bottom=False)
    m.box(2.95, 7.4, 23.2, 5.3, .2, 2.32, wall, bottom=False)
    m.box(4.2, 4.75, 23.2, 2.8, 1.25, 2.55, "a59c8d", bottom=False, top="8d877c")
    m.prism([(4.1, 1.35), (5.55, 1.35), (5.55, 4.1), (4.1, 4.1)], 23.2, 24.1, wall, cap=False)
    a, b, c, d = (4.1, 1.35, 24.1), (5.55, 1.35, 24.1), (5.55, 4.1, 25.5), (4.1, 4.1, 25.5)
    m.quad(a, b, c, d, glass("70868e"))
    m.tri((5.55, 1.35, 24.1), (5.55, 4.1, 24.1), c, wall)
    m.tri((4.1, 4.1, 24.1), a, d, wall)
    m.column(2.85, 7.85, 23.2, .17, 3.65, STEEL, 8)
    if m.detail:
        for i in range(4):
            x = 4.13+i*.463
            m.beam((x, 1.35, 24.15), (x, 4.1, 25.55), .035, STEEL, 4)
        for t in (.33, .67):
            m.beam((4.1, 1.35+2.75*t, 24.14+1.4*t), (5.55, 1.35+2.75*t, 24.14+1.4*t), .03, STEEL, 4)
        m.box(1.75, 3.4, 23.98, .95, .95, .55, "ddd8cb", bottom=False)

    # Low skylights and the condenser row seen in the overhead photographs.
    for x, y, w, d in ((-3.5, -2.35, 1.25, 1.65), (1.25, -2.5, 1.2, 1.1), (1.25, .35, 1.2, 1.1)):
        z = roof(y)
        m.box(x, y, z-.1, w, d, .4, DARK, bottom=False)
        m.quad((x-w*.4, y-d*.4, z+.33), (x+w*.4, y-d*.4, z+.33),
               (x+w*.4, y+d*.4, z+.33), (x-w*.4, y+d*.4, z+.33), glass("8b9da2"))
    for x, y in ((-5.45, 7.0), (-4.95, 8.1), (-3.6, 7.75), (-2.95, 8.7)):
        unit(m, x, y, roof(y)-.02, 1.85, .8, .7)
    for x, y in ((-5.45, 1.9), (-5.45, .2)):
        unit(m, x, y, roof(y)-.02, 1.15, .7)
    m.box(2.6, 11.0, 23.28, 4.6, .55, .35, "dad9d2", bottom=False)

    if m.detail:
        # The guardrail steps back around three small bays behind the cornice.
        path = [(-2.6, -8.9), (-2.6, -10.15)]
        for x in (-.1, 2.8):
            path += [(x-.55, -10.15), (x-.55, -9.25), (x+.55, -9.25), (x+.55, -10.15)]
        path += [(4.95, -10.15), (4.95, -9.25), (5.55, -9.25)]
        for h in (.55, 1.02):
            m.rail([(x, y, roof(y)+h) for x, y in path], .025, BLACK, 4)
        for x, y in path:
            m.box(x, y, roof(y)-.02, .05, .05, 1.05, BLACK, bottom=False)


def build(m):
    roof = shell(m)
    w = m.wall((WEST, FRONT), (EAST, FRONT))
    shop(m, w)
    upper(m, w)
    crown(m, w)
    rooftop(m, roof)
