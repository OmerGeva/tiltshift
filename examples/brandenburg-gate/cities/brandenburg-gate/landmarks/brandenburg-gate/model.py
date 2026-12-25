"""Brandenburg Gate, Berlin. Doric gate, copper quadriga and two gatehouse wings.

Overall height, width, depth, column size and passage widths are published. The attic
steps, wings and sculpture are rounded estimates judged by eye. Metres, with the
Pariser Platz front on -Y and north on +X.
"""
from math import cos, pi, sin, tau
from art import lit_stone, standing_seam, washed, window
from details import pediment

# Passages of 5.65 m and 3.80 m between walls 1.9 m thick.
WALL = 1.9
INNER = 5.65/2+WALL/2
BAY = 3.80+WALL
AXES = [s*(INNER+i*BAY) for s in (-1, 1) for i in range(3)]
END = INNER+2*BAY                # outermost column axis
ROW = 4.55                       # column rows, for a depth of 11 m over the bases
SHAFT = 1.73/2
COLUMN = 13.5
HALF = 62.5/2                    # half the overall width

# Wings: a hall beside the gate and a gabled gatehouse reaching toward the square.
HALL = (17.1, 31.9, -5.3, 5.3)   # x from, x to, y from, y to
HOUSE = (20.5, HALF, -22.6)      # x from, x to, front
LOW = 7.4                        # wing columns
EAVES = 9.2


def mirrored(ring, side):
    return ring if side > 0 else [(-x, y) for x, y in ring[::-1]]


def rect(x0, x1, y0, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


# The map leaves out its own copy under the whole roof, eaves included.
EAVE = .5
HALL_PLAN = rect(HALL[0]-1, HALL[1]+EAVE, HALL[2]-EAVE, HALL[3]+EAVE)
HOUSE_PLAN = rect(HOUSE[0]-EAVE, HOUSE[1]+EAVE, HOUSE[2]-EAVE, HALL[2]-EAVE)

PLACE = dict(name="Brandenburg Gate", at=[13.377700, 52.516272], angle=95.8,
             group="attraction", view=[0, -6, 9, 18.1, 60, 303], detail=62,
             replace=[rect(-END-1, END+1, -5.6, 5.6)]
             + [mirrored(p, s) for s in (-1, 1) for p in (HALL_PLAN, HOUSE_PLAN)],
             # The paved forecourt between the wings and the paving on the Tiergarten side.
             lot=dict(ground=[-33.4, -29, 33.4, 18], surface="plaza"))

STONE = washed("e6cd9c")
TRIM = washed("f0dcae")
SHADE = washed("b59c70")
RELIEF = washed("d3bb8b")
PLASTER = washed("f7dfa8")
GRANITE = "a39f97"
ASHLAR = lit_stone("f2dfb4")      # jointed walls of the rebuilt gatehouses
COPPER = standing_seam("86bda6")
LEDGE = "93bba6"
BRONZE = washed("70b59d")
DARK = washed("558f7c")
GLASS = window("3d4a50")


def fluted(x, y, r, n, k=.9):
    return [(x+r*(1 if i % 2 else k)*cos(pi*i/n), y+r*(1 if i % 2 else k)*sin(pi*i/n)) for i in range(2*n)]


def column(m, x, y, h, r, base):
    """Fluted shaft on a round base, with a spreading capital and a square slab."""
    foot, neck = base, h*.945
    n = (16 if r > .7 else 9) if m.detail else 0
    if m.detail:
        m.box(x, y, 0, r*2.45, r*2.45, foot*.45, GRANITE, bottom=False)
        m.column(x, y, foot*.45, r*1.18, foot*.55, TRIM, 14, r*1.08)
        m.sides(fluted(x, y, r, n), foot, fluted(x, y, r*.82, n), neck, STONE)
        m.column(x, y, neck, r*.84, h*.03, TRIM, 14, r*1.12, cap=False)
    else:
        m.column(x, y, 0, r*1.02, neck, STONE, 6, r*.84, cap=False)
    m.box(x, y, h*.975 if m.detail else neck, r*2.35, r*2.35, h*.025 if m.detail else h-neck, TRIM)


def gate(m):
    for x in AXES:
        for y in (-ROW, ROW):
            column(m, x, y, COLUMN, SHAFT, .75)
        m.box(x, 0, 0, WALL, 7.4, COLUMN, PLASTER, top=False, bottom=False)
        if m.detail:
            m.box(x, 0, 0, WALL+.16, 7.56, .7, GRANITE, bottom=False)
    # Reliefs and medallions on both sides of every passage.
    if m.detail:
        for i in range(5):
            a, b = sorted(AXES)[i:i+2]
            for wall in (m.wall((a+WALL/2, -3.7), (a+WALL/2, 3.7)), m.wall((b-WALL/2, 3.7), (b-WALL/2, -3.7))):
                # Each wall faces its passage.
                wall.panel(3.7, 6.7, 3.2, 1.7, SHADE, .05)
                wall.panel(3.7, 6.85, 2.9, 1.4, RELIEF, .08)
                centre = wall.pt(3.7, 10.3, .07)
                rim = [wall.pt(3.7+.75*cos(tau*k/10), 10.3+1.05*sin(tau*k/10), .07) for k in range(10)]
                for k in range(10):
                    m.tri(centre, rim[k], rim[(k+1) % 10], SHADE)

    # Beam, frieze and cornice.
    w = 2*END+1.75
    m.box(0, 0, 13.5, w, 10.7, 1.25, STONE, top=False)
    m.box(0, 0, 14.75, w+.12, 10.82, .16, TRIM, top=False)
    m.box(0, 0, 14.91, w, 10.7, 1.3, SHADE, top=False, bottom=False)
    m.box(0, 0, 16.2, w+1.2, 11.9, .3, TRIM, top=False)
    m.box(0, 0, 16.5, w+2.1, 12.8, .35, TRIM, top=LEDGE)
    if m.detail:
        frieze(m, w)
    attic(m)


def frieze(m, w):
    """Sixteen carved panels on each long face, between grooved blocks."""
    step = 2*END/16
    for wall in (m.wall((-w/2, -5.35), (w/2, -5.35)), m.wall((w/2, 5.35), (-w/2, 5.35))):
        for i in range(17):
            s = w/2-END+i*step
            wall.box(s, 14.91, .78, .22, 1.3, TRIM)
            for d in (-.17, .17):
                wall.panel(s+d, 15, .1, 1.08, SHADE, .125)
            wall.panel(s, 14.55, .78, .16, SHADE, .07)
            if i < 16:
                c = s+step/2
                lean = .16*(-1)**(i*i//3)
                # Two simplified figures to a panel.
                for d in (-.22, .2):
                    a, b = c+d-lean, c+d+lean
                    m.quad(wall.pt(a-.13, 15.03, .05), wall.pt(a+.13, 15.03, .05),
                           wall.pt(b+.12, 15.98, .12), wall.pt(b-.12, 15.98, .12), RELIEF)
    for s in (-1, 1):
        wall = m.wall((s*w/2, -s*5.35), (s*w/2, s*5.35))
        for i in range(6):
            wall.box(.8+i*(10.7-1.6)/5, 14.91, .78, .22, 1.3, TRIM)


def attic(m):
    z = 16.85
    m.box(0, 0, z, 31.2, 7.8, 2.6, STONE, top=False, bottom=False)
    m.box(0, 0, z+2.6, 32, 8.6, .35, TRIM, top="b0ab9d")
    # Broad steps climb toward the middle on both fronts.
    n = 7 if m.detail else 3
    for i in range(n):
        t = i/(n-1)
        m.box(0, 0, z+i*2.5/n, 27.6-15.8*t, 10.5-2.3*t, 2.5/n, TRIM if i % 2 else STONE, top=LEDGE, bottom=False)
    m.box(0, 0, z, 9, 10.9, 3, STONE, top=False, bottom=False)
    m.box(0, 0, z+3, 9.9, 11.7, 20.3-z-3, TRIM, top="b8b3a5")
    front = m.wall((-4.5, -5.45), (4.5, -5.45))
    front.panel(4.5, z+.75, 7.9, 1.75, SHADE, .05)
    if m.detail:
        # The crowded relief faces the square only.
        for i in range(17):
            s, h = .95+i*.443, 1.15+.3*((i*7) % 5)/4
            m.quad(front.pt(s-.15, z+.85, .08), front.pt(s+.15, z+.85, .08),
                   front.pt(s+.1+.12*(i % 3-1), z+.85+h, .16), front.pt(s-.1+.12*(i % 3-1), z+.85+h, .16), RELIEF)


def horse(m, x, y, z, turn, lift):
    """Facing -Y, head turned a little, one foreleg raised."""
    def at(a, b, c):
        return x+a, y-b, z+c
    m.ellipsoid(x, y, z+2, .5, 1.3, .58, BRONZE, 8 if m.detail else 5, 5 if m.detail else 3)
    m.beam(at(0, .85, 2.15), at(turn*.5, 1.5, 3.3), .4, BRONZE, 6 if m.detail else 4, .24)
    m.beam(at(turn*.5, 1.38, 3.42), at(turn, 2.1, 2.95), .26, BRONZE, 6 if m.detail else 4, .13)
    legs = [(-.25, -.95, -1.15), (.25, -.95, -.75), (-.25, .85, .95)]
    for a, b, foot in legs:
        m.beam(at(a, b, 1.75), at(a, foot, 0), .2, BRONZE, 5 if m.detail else 3, .11)
    m.beam(at(.25, .9, 1.8), at(.25, 1.6, 1.45), .2, BRONZE, 5 if m.detail else 3, .13)
    if m.detail:
        m.beam(at(.25, 1.6, 1.45), at(.25, 1.5+lift, .75), .13, BRONZE, 5, .1)
        m.beam(at(0, -1.2, 2.2), at(0, -1.75, .8), .2, DARK, 5, .08)
        m.beam(at(turn*.35, 1.0, 3.0), at(turn*.5, 1.3, 3.6), .13, DARK, 4)


def quadriga(m):
    z = 20.3
    for i, x in enumerate((-3, -1.05, 1.05, 3)):
        horse(m, x, -2.4, z, (-.45, -.15, .15, .45)[i], .15*(i % 2))
    # Chariot, wheels and Victoria with her wings.
    m.box(0, 1.7, z+.75, 1.7, 1.7, .3, DARK)
    m.column(0, 1.6, z+1.05, .95, 1, BRONZE, 10 if m.detail else 5, 1.05)
    m.beam((0, 1, z+.95), (0, -2.2, z+1.7), .09, DARK, 4)
    for s in (-1, 1):
        hub = (s*1.2, 1.8, z+.85)
        if m.detail:
            rim = [(s*1.2, 1.8+.8*cos(tau*k/12), z+.85+.8*sin(tau*k/12)) for k in range(12)]
            m.rail(rim, .09, BRONZE, 4, True)
            for k in range(0, 12, 2):
                m.beam(hub, rim[k], .05, BRONZE, 3)
        # Raised wings.
        for a, b in (((s*.2, 2.15, z+2.5), (s*1.0, 2.75, z+3.9)), ((s*.2, 2.15, z+2.5), (s*.8, 2.6, z+1.9))):
            m.quad((s*.15, 2, z+3.3), a, b, (s*.55, 2.5, z+3.95), BRONZE)
            m.quad((s*.55, 2.5, z+3.95), b, a, (s*.15, 2, z+3.3), BRONZE)
    n = 9 if m.detail else 5
    m.lathe(0, 1.75, [(r, z+h) for r, h in ((.62, 1.6), (.4, 2.6), (.46, 3.1), (.17, 3.35), (.24, 3.6), (.16, 3.85), (0, 3.9))]
            if m.detail else [(.6, z+1.6), (.42, z+3.1), (.2, z+3.4), (0, z+3.9)], BRONZE, n)
    # Staff with the oak wreath, cross and crowned eagle.
    sx, sy = .55, 1.35
    m.beam((.35, 1.65, z+3), (sx, sy, z+2.7), .11, BRONZE, 4)
    m.beam((sx, sy, z+1.8), (sx, sy, z+4), .06, DARK, 4)
    ring = [(sx+.42*cos(tau*k/10), sy, z+4.4+.42*sin(tau*k/10)) for k in range(10)]
    if m.detail:
        m.rail(ring, .08, DARK, 4, True)
        for k in range(4):
            a = tau*k/4
            m.beam((sx, sy, z+4.4), (sx+.3*cos(a), sy, z+4.4+.3*sin(a)), .05, DARK, 4, .11)
    m.beam((sx, sy, z+4.8), (sx, sy, z+5.45), .15, DARK, 5, .09)
    for s in (-1, 1):
        a, b, c = (sx, sy, z+4.95), (sx+s*.72, sy, z+5.7), (sx+s*.3, sy, z+4.95)
        d = (sx, sy, z+5.3)
        for p in ((a, c, b), (a, b, d)):
            m.tri(*p, DARK)
            m.tri(*p[::-1], DARK)


def wing(m, s):
    x0, x1, y0, y1 = HALL
    h0, h1, front = HOUSE
    c = (h0+h1)/2
    r = .5
    # Columns run round the outside and down the court side of the gatehouse.
    spots = {(x, front+.75) for x in (h0+.75, h0+3.6, h1-3.6, h1-.75)}
    n = 6
    for i in range(1, n+1):
        y = front+.75+i*(y1-.75-(front+.75))/9.5
        spots |= {(h0+.75, y), (h1-.75, y)}
    spots |= {(x1-.75, y) for y in (-3.4, .6)}
    spots |= {(x, y1-.75) for x in (17.9, 21.0, 24.2, 28, x1-.75)}
    spots |= {(17.9, y0+.75)}
    for x, y in sorted(spots):
        column(m, s*x, y, LOW, r, .4)
    # Gatehouse rooms behind the colonnade.
    room = (h0+h1)/2
    m.box(s*room, (front+2.9+y0+1)/2, 0, h1-h0-4.4, y0+1-front-2.9, LOW, ASHLAR, top=False, bottom=False)
    for hall in (rect(x0-.9, x1, y0, y1), rect(h0, h1, front, y0+.1)):
        cx, cy = s*(hall[0][0]+hall[1][0])/2, (hall[0][1]+hall[2][1])/2
        w, d = hall[1][0]-hall[0][0], hall[2][1]-hall[0][1]
        m.box(cx, cy, LOW, w, d, .75, STONE, top=False)
        m.box(cx, cy, LOW+.75, w-.06, d-.06, .7, SHADE if m.detail else STONE, top=False, bottom=False)
        m.box(cx, cy, LOW+1.4, w+.9, d+.9, .4, TRIM, top=COPPER)
    # Low roof over the hall, gabled roof over the gatehouse.
    a, b = s*(x0-.9), s*x1
    eave, top = EAVES, EAVES+1.25
    lo, hi = min(a, b), max(a, b)
    m.quad((lo, y0-.4, eave), (hi, y0-.4, eave), (hi, 0, top), (lo, 0, top), COPPER)
    m.quad((hi, y1+.4, eave), (lo, y1+.4, eave), (lo, 0, top), (hi, 0, top), COPPER)
    for x, flip in ((lo, 1), (hi, 0)):
        t = ((x, y0-.4, eave), (x, y1+.4, eave), (x, 0, top))
        m.tri(*(t[::-1] if flip else t), STONE)
    ridge = EAVES+2.1
    lo, hi, mid = s*c-(h1-h0)/2-.45, s*c+(h1-h0)/2+.45, s*c
    m.quad((hi, front-.45, eave), (hi, 0, eave), (mid, 0, ridge), (mid, front-.45, ridge), COPPER)
    m.quad((lo, 0, eave), (lo, front-.45, eave), (mid, front-.45, ridge), (mid, 0, ridge), COPPER)
    m.tri((hi, 0, eave), (lo, 0, eave), (mid, 0, ridge), COPPER)
    face = m.wall((lo, front), (hi, front))
    pediment(face, (hi-lo)/2, eave, hi-lo, ridge-eave+.15, STONE, TRIM, .46)
    inner = m.wall((s*room-(h1-h0-4.4)/2, front+2.9), (s*room+(h1-h0-4.4)/2, front+2.9))
    mid = inner.length/2
    inner.panel(mid, .3, 1.35, 2.9, GLASS, .1)
    inner.panel(mid, 4.7, 1.2, 1.4, GLASS, .1)
    if not m.detail:
        return
    inner.box(mid, 3.25, 2.1, .3, .3, TRIM, .1)
    for k in range(10):
        p, q = tau*k/10, tau*(k+1)/10
        m.tri(face.pt((hi-lo)/2, eave+.95, .5), face.pt((hi-lo)/2+.55*cos(p), eave+.95+.55*sin(p), .5),
              face.pt((hi-lo)/2+.55*cos(q), eave+.95+.55*sin(q), .5), SHADE)
    # Grooved blocks in the wing frieze.
    for wall, count in ((m.wall((s*c-(h1-h0)/2, front), (s*c+(h1-h0)/2, front)), 9),
                        (m.wall((s*h1, front), (s*h1, y1)) if s > 0 else m.wall((-h1, y1), (-h1, front)), 23),
                        (m.wall((s*h0, y0), (s*h0, front)) if s > 0 else m.wall((-h0, front), (-h0, y0)), 14)):
        for i in range(count):
            wall.panel(.4+i*(wall.length-.8)/(count-1), LOW+.78, .48, .6, TRIM, .06)
    for y in (-18, -14.5, -11, -7.5):
        for x, a, b in ((s*(room-(h1-h0-4.4)/2), 1, -1), (s*(room+(h1-h0-4.4)/2), -1, 1)):
            wall = m.wall((x, y+.6*a*s), (x, y+.6*b*s))
            wall.panel(.6, 1.6, 1.1, 2.1, GLASS, .06)


def lights(m):
    for x in AXES:
        for y in (-ROW-1.5, ROW+1.5):
            m.light(x, y, .4, 6, "ffb762")
    for a, b in zip(sorted(AXES), sorted(AXES)[1:]):
        for y in (-3, 0, 3):
            m.light((a+b)/2, y, .4, 5.5, "ffb35c")
    for s in (-1, 1):
        for y in (-23.8, -17, -10):
            m.light(s*20.2, y, .4, 4.5, "ffc67d")
        m.light(s*26.2, -23.6, .4, 5, "ffc67d")
        m.light(s*25, 6.3, .4, 5, "ffc67d")


def build(m):
    gate(m)
    quadriga(m)
    for s in (-1, 1):
        wing(m, s)
    lights(m)
