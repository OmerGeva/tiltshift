"""Ford’s Theatre on 10th Street, with the Star Saloon and north annexes."""
from math import cos, hypot, pi, sin
from art import rectangle, brick, warm, glass, metal, shingle, standing_seam

PLACE = dict(
    name='Ford’s Theatre',
    at=[-77.02565866, 38.8966852],
    angle=0,
    group='theater',
    order=39,
    detail=62,
    replace=[[-0.89, 0.83, 4, 4]],
    view=[-9.5, -0.6, 8.6, 19.72, 53, 70],
)

RED = brick("a9543c")
DEEP = brick("8d4634")
SALOON = brick("9c5a42")
ROSE = "b4574b"
WHITE = "eee8db"
PAINTED = "e3dfd5"
SHADE = "bdb8ac"
SLATE = shingle("565e66")
SLATE_LIGHT = shingle("646c74")
COPPER = standing_seam("8fbda3")
PANE = glass("5a6d74")
LAMP = warm("5a6d74")
DOOR = "f3efe5"
INK = "343a3b"

# Theatre walls, eaves and ridge. Metres from local ground.
W, E, S, N = -16.3, 17., -9.9, 11.2
MID, EAVE, RIDGE = (S+N)/2, 15., 21.1
BELT, CORNICE = 5.35, 15.75
# Positions along 10th Street from the north corner.
PIERS = (.5, 4.85, 8.65, 12.45, 16.25, 20.6)
BAYS = (2.68, 6.75, 10.55, 14.35, 18.42)
FLOOR = .42


def gable(m, x0, x1, y0, y1, z, rise, paint, ends, along_x=True, west=None):
    """Two roof planes with closed gable ends."""
    if along_x:
        y = (y0+y1)/2
        a, b = (x0, y, z+rise), (x1, y, z+rise)
        m.quad((x0, y0, z), (x1, y0, z), b, a, paint)
        m.quad((x1, y1, z), (x0, y1, z), a, b, paint)
        m.tri((x1, y0, z), (x1, y1, z), b, ends)
        m.tri((x0, y1, z), (x0, y0, z), a, west or ends)
    else:
        x = (x0+x1)/2
        a, b = (x, y0, z+rise), (x, y1, z+rise)
        m.quad((x1, y0, z), (x1, y1, z), b, a, paint)
        m.quad((x0, y1, z), (x0, y0, z), a, b, paint)
        m.tri((x0, y0, z), (x1, y0, z), a, ends)
        m.tri((x1, y1, z), (x0, y1, z), b, ends)


def arcade(m, w):
    """The painted ground storey, with five real openings through its face."""
    r, spring, deep = .98, 3.25, .62
    n = 8 if m.detail else 4
    left = 0
    for s in BAYS:
        w.panel((left+s-r)/2, -3, s-r-left, BELT+3, PAINTED, 0)
        w.panel(s, -3, 2*r, FLOOR+3, PAINTED, 0)
        arc = [(s-r*cos(pi*i/n), spring+r*sin(pi*i/n)) for i in range(n+1)]
        for (a, p), (b, q) in zip(arc, arc[1:]):
            m.quad(w.pt(a, p), w.pt(b, q), w.pt(b, BELT), w.pt(a, BELT), PAINTED)
        path = [(s-r, FLOOR)] + arc + [(s+r, FLOOR)]
        for (a, p), (b, q) in zip(path, path[1:]):
            m.quad(w.pt(a, p, -deep), w.pt(b, q, -deep), w.pt(b, q), w.pt(a, p), SHADE)
        m.quad(w.pt(s-r, FLOOR), w.pt(s+r, FLOOR),
               w.pt(s+r, FLOOR, -deep), w.pt(s-r, FLOOR, -deep), "b9b2a5")
        # Double doors below a lamplit fanlight.
        w.panel(s, FLOOR, 2*r, spring-FLOOR, DOOR, -deep+.04)
        fan = 6 if m.detail else 4
        for i in range(fan):
            a, b = pi*i/fan, pi*(i+1)/fan
            m.tri(w.pt(s, spring+.1, -deep+.05),
                  w.pt(s+r*.86*cos(a), spring+.1+r*.8*sin(a), -deep+.05),
                  w.pt(s+r*.86*cos(b), spring+.1+r*.8*sin(b), -deep+.05), LAMP)
        if m.detail:
            w.panel(s, FLOOR, .06, spring-FLOOR, "8d8c84", -deep+.07)
            for k in (-1, 1):
                for z, h in ((.75, .75), (1.7, 1.25)):
                    w.panel(s+k*.47, z, .56, h, "d9d4c8", -deep+.07)
            for a in (pi/3, pi/2, 2*pi/3):
                m.beam(w.pt(s, spring+.1, -deep+.08),
                       w.pt(s+r*.84*cos(a), spring+.1+r*.78*sin(a), -deep+.08), .025, WHITE, 3)
        m.light(*w.xy(s, .8), 2.9, 2.5, "ffd08a")
        left = s+r
    w.panel((left+w.length)/2, -3, w.length-left, BELT+3, PAINTED, 0)


def stoops(m, w):
    """One stair at each door. The sidewalk falls toward the south."""
    for i, s in enumerate(BAYS):
        count = (1, 2, 3, 4, 6)[i]
        for j in range(count):
            w.box(s, -2.2, 2.5, .31, 2.2+FLOOR-.18*(j+(i > 0)), "b7afa2", .155+.31*j)
        if m.detail:
            run, drop = .31*count, .18*count
            for k in (-1, 1):
                a, b = w.pt(s+k*1.2, FLOOR+.75, .12), w.pt(s+k*1.2, FLOOR+.85-drop, run)
                m.beam(a, b, .035, INK, 4)
                m.beam((*b[:2], -1.2), b, .035, INK, 4)


def hooded(m, w, s, z, height, lit, out):
    """A narrow casement below an arched iron hood with small consoles."""
    width = 1.04
    w.arch(s, z-.05, width+.26, height+.16, WHITE, out+.05, 6 if m.detail else 4)
    w.arch(s, z+.06, width, height-.06, LAMP if lit else PANE, out+.09, 6 if m.detail else 4)
    w.box(s, z-.26, 1.62, .3, .22, WHITE, out+.12)
    # Shallow three-sided head, legible from the street and from above.
    top = z+height
    a = [(-.92, top-.32), (-.55, top+.1), (.55, top+.1), (.92, top-.32)]
    b = [(-.92, top-.02), (-.55, top+.42), (.55, top+.42), (.92, top-.02)]
    for j in range(3):
        p, q, u, v = a[j], a[j+1], b[j+1], b[j]
        m.quad(*[w.pt(s+x, y, out+.27) for x, y in (p, q, u, v)], WHITE)
        m.quad(w.pt(s+v[0], v[1], out+.27), w.pt(s+u[0], u[1], out+.27),
               w.pt(s+u[0], u[1], out), w.pt(s+v[0], v[1], out), WHITE)
        m.quad(w.pt(s+q[0], q[1], out+.27), w.pt(s+p[0], p[1], out+.27),
               w.pt(s+p[0], p[1], out), w.pt(s+q[0], q[1], out), SHADE)
    if m.detail:
        w.box(s, top+.4, .5, .22, .2, WHITE, out+.13)
        for k in (-1, 1):
            w.box(s+k*.83, top-.68, .2, .24, .45, WHITE, out+.12)
        w.panel(s, z+.06, .09, height-.12, WHITE, out+.12)
        for j in (1, 2):
            w.panel(s, z+height*j/3.2, width, .05, WHITE, out+.115)


def front(m, w):
    """Five brick bays, six piers and the full modillioned pediment."""
    c, half, step = w.length/2, 7.15, .16
    # The middle three bays stand slightly forward.
    w.box(c, BELT, 2*(half-1.05), .3, CORNICE-BELT, RED, step-.15, False)
    for i, s in enumerate(PIERS):
        o = step if 0 < i < 5 else 0
        w.box(s, BELT, .88, .3, 8.95, RED, o+.1, False)
        w.box(s, BELT, 1.12, .42, .3, WHITE, o+.13)
        w.box(s, 13.92, 1.12, .5, .5, WHITE, o+.15)
    w.box(c, BELT-.32, w.length+.24, .36, .34, WHITE, .1)
    for i, s in enumerate(BAYS):
        o = step if 0 < i < 4 else 0
        hooded(m, w, s, 5.98, 2.98, i in (1, 4), o)
        hooded(m, w, s, 10.72, 2.38, i == 2, o)

    # Brick architrave, white string and the deep two-level cornice.
    length = w.length
    w.box(c, 14.88, length+.3, .4, .22, WHITE, .12)
    w.box(c, 14.88, 2*half-1.7, .4, .22, WHITE, step+.13)
    for out, wide in ((0, length), (step+.03, 2*half-1.6)):
        w.box(c, CORNICE-.05, wide+.4, .5, .4, WHITE, out+.2)
        w.box(c, CORNICE+.62, wide+1.7, 1.6, .42, WHITE, out+.25, COPPER)
    # Cornice returns wrap both street corners.
    for side in (-1, 1):
        s = c+side*(length/2+.3)
        w.box(s, CORNICE-.05, .55, 2.2, .4, WHITE, -.9)
        w.box(s+side*.1, CORNICE+.62, 1.1, 2.5, .42, WHITE, -.95, COPPER)
    base = CORNICE+1.04
    rise = 4.72
    apex = base+rise
    o = step+.12
    m.tri(w.pt(c-half, base, o), w.pt(c+half, base, o), w.pt(c, apex, o), DEEP)
    slope = hypot(half, rise)
    for side in (-1, 1):
        # Broad sloping cornice, its soffit and the verdigris cap.
        for low, high, reach, paint in ((-1.12, -.36, .32, SHADE), (-.42, .06, 1.06, WHITE)):
            p, q = (c+side*half, base), (c, apex)
            dz_low, dz_high = low*slope/half, high*slope/half
            # Trim the lower band where it meets the horizontal cornice.
            trim = max(0, -dz_low)/rise
            foot = (p[0]-side*half*trim, base)
            if dz_high < 0:
                trim_top = -dz_high/rise
                crown = (p[0]-side*half*trim_top, base)
            else:
                crown = (p[0], base+dz_high)
            tip, top = (q[0], apex+dz_low), (q[0], apex+dz_high)
            face = [w.pt(*v, o+reach) for v in (foot, tip, top, crown)]
            back = [w.pt(*v, o) for v in (foot, tip, top, crown)]
            if side > 0:
                face, back = face[::-1], back[::-1]
            m.quad(*face, paint)
            for i, j in ((0, 1), (2, 3)):
                m.quad(face[j], face[i], back[i], back[j], WHITE)
        count = 9
        if m.detail:
            for j in range(count):
                k = (j+1.15)/(count+.75)
                s = c+side*half*(1-k)
                w.box(s, base+rise*k-.82, .24, .66, .28, WHITE, o+.45)
    # Copper gable behind the open face.
    a, b = o+1.06, -1.4
    lift = .06*slope/half
    for side in (-1, 1):
        lo, hi = c+side*half, c
        v = [w.pt(lo, base+lift+.02, a), w.pt(hi, apex+lift+.02, a),
             w.pt(hi, apex+lift+.02, b), w.pt(lo, base+lift+.02, b)]
        m.quad(*(v[::-1] if side > 0 else v), COPPER)
    m.tri(w.pt(c+half, base, b), w.pt(c-half, base, b), w.pt(c, apex, b), DEEP)
    if m.detail:
        count = 34
        for j in range(count):
            s = -.35+(length+.7)*(j+.5)/count
            o = step+.03 if abs(s-c) < half else 0
            w.box(s, CORNICE+.36, .26, .72, .27, WHITE, o+.45)


def ventilator(m, x):
    """Louvred ridge ventilator below an overhanging slate pyramid."""
    base, eave = RIDGE-1.55, 22.42
    m.box(x, MID, base, 2.9, 2.9, eave-base, "69716e", top=False, bottom=False)
    m.box(x, MID, eave-.16, 4.25, 4.25, .2, "4c5655", top=False)
    plan = rectangle(x, MID, 4.25, 4.25)
    for i, (a, b) in enumerate(zip(plan, plan[1:]+plan[:1])):
        m.tri((*a, eave+.04), (*b, eave+.04), (x, MID, 23.7), SLATE_LIGHT if i % 2 else SLATE)
    if m.detail:
        for w in m.walls(rectangle(x, MID, 2.9, 2.9)):
            for z in (21.25, 21.55, 21.85, 22.05):
                w.panel(w.length/2, z, 2.4, .11, "343d3d", .04)


def main_roof(m):
    gable(m, W+.9, E, S-.22, N+.22, EAVE, RIDGE-EAVE, SLATE, RED, west="737d79")
    pitch = (RIDGE-EAVE)/((N-S)/2+.22)

    def patch(x, y, w, d, paint, lift):
        """A low hatch or skylight parallel to its roof plane."""
        k = 1 if y > MID else -1
        ring = rectangle(x, y, w, d)
        top = [(u, v, RIDGE-pitch*abs(v-MID)+lift) for u, v in ring]
        m.quad(*top, paint)
        for a, b in zip(top, top[1:]+top[:1]):
            m.quad((*a[:2], a[2]-lift-.05), (*b[:2], b[2]-lift-.05), b, a, "596062")

    for x in (-13.6, -.4, 12.4):
        ventilator(m, x)
    # Pale panels are gathered over the stage, short of the east gable.
    for x, y in ((11., 6.8), (11., 4.75), (14.4, 4.75), (14.9, 2.95),
                 (14.9, -1.65), (11., -3.45), (14.4, -3.45)):
        patch(x, y, 3.1, 1.15, "a9adab", .14)
    if m.detail:
        for x in (-13.8, -7.2, -.6, 5.8):
            for side in (-1, 1):
                patch(x, MID+side*4.1, .9, 1.7, metal("5f625f"), .2)
        # Eaves and small masonry chimneys at the long walls.
        for y in (S-.24, N+.24):
            m.box((W+E)/2+.7, y, EAVE-.14, E-W-1.5, .2, .2, metal("9a9f9d"))
    for x, y in ((-9.8, S+.1), (.2, S+.1), (10., S+.1), (-9.6, N-.1), (.4, N-.1)):
        m.box(x, y, EAVE-.4, .75, .75, 1.65, SALOON, top="5b5049", bottom=False)


def rear(m, w):
    """Blind brick arches around a broad scene door and Booth's alley door."""
    c = w.length/2
    w.panel(c, -1.2, 4.3, 5.1, "55392f", .05)
    w.panel(19.0, -.9, 1.15, 2.6, "472f2b", .05)
    if m.detail:
        w.box(c, 3.9, 4.8, .2, .3, DEEP, .08)
        for s in (3.2, 6.4, 14.7, 18.):
            for z in ((5.8, 10.3) if s != 18. else (5.8,)):
                w.arch(s, z, 1.45, 3.1, DEEP, .05, 6)
        w.panel(c, -1.2, .08, 5.1, INK, .08)


def sash(m, w, s, z, width, height, lit=False):
    w.panel(s, z-.08, width+.24, height+.18, WHITE, .05)
    w.panel(s, z+.04, width, height-.04, LAMP if lit else PANE, .085)
    if m.detail:
        w.box(s, z-.2, width+.42, .22, .14, WHITE, .08)
        w.panel(s, z+height/2, width, .09, WHITE, .12)
        for k in (-1, 1):
            w.panel(s+k*width/6, z+.04, .045, height-.04, WHITE, .11)


def saloon(m):
    """Rebuilt south addition: iron shopfront, two plain floors, slate gable."""
    x0, x1, y0, y1, top = -16.15, -.1, -18.45, S, 12.35
    m.prism([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], -3, top, SALOON, False)
    gable(m, x0-.2, x1+.12, y0-.1, y1, top, 1.85, SLATE_LIGHT, SALOON, False)
    w = m.wall((x0, y1), (x0, y0))
    c = w.length/2
    w.panel(c, -3, w.length-.1, 7.2, "a9adb0", .05)
    w.box(c, 3.7, w.length, .35, .5, WHITE, .1)
    w.box(c, 4.2, w.length+.1, .85, .24, WHITE, .3)
    w.box(c, top-.22, w.length, .42, .24, "4d4540", .12)
    for i, s in enumerate((1.05, 3.05, 5.15, 7.35)):
        if i:
            w.panel(s, -.42, 1.42, 3.85, DOOR, .09)
            w.panel(s, .3, 1.08, 1.98, LAMP if i == 2 else PANE, .13)
            w.panel(s, 2.62, 1.2, .62, LAMP, .13)
            if m.detail:
                w.panel(s, -.42, .12, 2.8, DOOR, .16)
        else:
            w.panel(s, -.42, 1.15, 3.85, "8d9396", .09)
    if m.detail:
        for s in (.2, 2.05, 4.1, 6.25, 8.35):
            w.box(s, -2, .26, .26, 5.7, "c5c8c8", .12)
        w.box(c+.9, -2, 6.1, .42, 1.3, "aaa397", .3)
    m.light(*w.xy(5.15, .8), 2.6, 2.4, "ffd08a")
    for floor, z in enumerate((5.15, 9.15)):
        for i, s in enumerate((1.55, 4.3, 7.0)):
            sash(m, w, s, z, 1.12, 2.45-.35*floor, (floor, i) == (1, 0))
            if m.detail:
                w.panel(s, z+2.57-.35*floor, 1.55, .24, DEEP, .05)
    m.box(x1-.6, y0+.55, top-.2, .8, .7, 2.2, SALOON, top="5b5049")
    if m.detail:
        m.box(-2.1, -12.6, top+.55, .55, .55, .75, metal("d2d3ce"))


def north_house(m):
    """Narrow painted front and its pale stepped roof."""
    x0, x1, y0, y1, top = -15.4, 3.4, N, 15.45, 11.55
    roof = "d5d2cc"
    m.prism([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], -3, top, ROSE, roof)
    w = m.wall((x0, y1), (x0, y0))
    c = w.length/2
    w.panel(c, -3, w.length, BELT+2.75, PAINTED, .05)
    w.box(c, BELT-.32, w.length, .3, .3, WHITE, .1)
    w.panel(c, .3, 1.85, 3.25, DOOR, .09)
    w.panel(c, .5, 1.45, 2.1, PANE, .13)
    w.panel(c, 2.85, 1.45, .5, LAMP, .13)
    for floor, z in enumerate((5.55, 8.45)):
        w.panel(c, z, 2.3, 2.15, WHITE, .06)
        for k in (-1, 1):
            w.panel(c+k*.52, z+.12, .84, 1.78, LAMP if (floor, k) == (0, 1) else PANE, .1)
        if m.detail:
            w.box(c, z+2.05, 2.6, .3, .24, WHITE, .12)
            w.box(c, z-.14, 2.6, .26, .16, WHITE, .1)
            w.panel(c, z+.98, 1.95, .08, WHITE, .13)
    w.box(c, top-.4, w.length, .75, .36, "a74d42", .25)
    w.box(c, top-.05, w.length, .4, .75, ROSE, -.05)
    w.box(c, top+.7, 2.2, .5, .5, ROSE, 0)
    if m.detail:
        for j in range(9):
            w.box(.35+j*(w.length-.7)/8, top-.72, .16, .42, .34, "a74d42", .2)
    # Red party parapets and a small raised deck.
    m.box((x0+x1)/2, y1-.12, top, x1-x0-.4, .24, .5, ROSE)
    m.box(x1-.14, (y0+y1)/2, top, .28, y1-y0-.3, .5, ROSE)
    if m.detail:
        m.box(-11., (y0+y1)/2, top, .24, y1-y0-.4, .42, ROSE)
    m.box(-2.1, 13.7, top, 4.1, 2.9, .85, ROSE, top=roof)
    if m.detail:
        m.box(2.0, 12.3, top, .8, .8, .7, metal("c9c9c4"))


def dressing_rooms(m):
    """L-shaped rear annex with a copper shed roof, falling north."""
    ring = [(3.4, N), (E-.1, N), (E-.1, 18.2), (9.9, 18.2), (9.9, 15.6), (3.4, 15.6)]

    def z(y): return 13.1-.13*(y-N)
    for a, b in zip(ring, ring[1:]+ring[:1]):
        m.quad((*a, -3), (*b, -3), (*b, z(b[1])), (*a, z(a[1])), RED)
    for p in ([(3.4, N), (9.9, N), (9.9, 15.6), (3.4, 15.6)],
              [(9.9, N), (E-.1, N), (E-.1, 18.2), (9.9, 18.2)]):
        m.quad(*[(x, y, z(y)) for x, y in p], COPPER)
    w = m.wall((E-.1, N), (E-.1, 18.2))
    for floor in range(4):
        for i, s in enumerate((2.1, 4.9)):
            sash(m, w, s, .75+3.*floor, .95, 1.65, (floor, i) == (2, 1))
    if m.detail:
        w.box(w.length/2, 11.85, w.length, .24, .2, COPPER, .12)
        m.box(13.9, 12.3, z(12.3)-.1, .9, .7, .45, metal("7d9989"))


def build(m):
    # Leave a pocket behind the painted ground storey for its deep doors.
    inner = W+.62
    m.prism([(inner, S), (E, S), (E, N), (inner, N)], -3, EAVE, RED, False)
    m.prism([(W, S), (inner, S), (inner, N), (W, N)], BELT, CORNICE+.7, RED, "7d8c83")
    for y, ends in ((S, ((W, S), (inner, S))), (N, ((inner, N), (W, N)))):
        m.wall(*ends).panel(.31, -3, .62, BELT+3, PAINTED, 0)
    west = m.wall((W, N), (W, S))
    arcade(m, west)
    stoops(m, west)
    front(m, west)
    main_roof(m)
    rear(m, m.wall((E, S), (E, N)))
    saloon(m)
    north_house(m)
    dressing_rooms(m)
