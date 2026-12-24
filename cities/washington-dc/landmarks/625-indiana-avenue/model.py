"""Granite and pale precast office block with a skewed Indiana Avenue front."""
from math import hypot
from art import ashlar, glass, metal, pavers, window

PLACE = dict(
    name='625 Indiana Avenue',
    at=[-77.0207396, 38.8945743],
    angle=0,
    group='landmark',
    detail=62,
    replace=[[0, 0, 4, 4]],
    view=[2, -3, 20, 18.7, 56, -30],
)

# Survey outline, counterclockwise from the southwest corner.
PLAN = [(-16.48, -21.31), (28.21, -5.58), (24.81, 3.84),
        (24.80, 14.66), (-22.73, 14.65), (-22.81, -3.76)]
GROUND = 4.9                     # estimated tall ground storey
ROOF = 39.5                      # survey median
FLOOR = (ROOF-GROUND)/10         # eleven storeys altogether
HOUSE = 44.4                     # just below the survey maximum
BAYS = 10
SETBACK = 1.35

precast = "ddd3c0"
trim = "ebe4d5"
granite = ashlar("a5938a")
spandrel = "b9a99c"
pane = glass("48606c")
shop = glass("3c5058")
frame = metal("4a4f50")
rail = metal("5b6262")
membrane = "e6e6e1"
house = "d3cfc5"
plant = metal("9aa3a5")
awning = "2f6f5c"
rooms = [window("77746a"), window("6e7275")]


def level(k):
    """Floor line of storey k, counting the street as zero."""
    return 0 if k == 0 else GROUND+(k-1)*FLOOR


def stepped(d):
    """Move only the avenue front inward, along its square side walls."""
    a, b, c, e, f, g = PLAN
    def slide(p, q):
        t = d/hypot(q[0]-p[0], q[1]-p[1])
        return p[0]+(q[0]-p[0])*t, p[1]+(q[1]-p[1])*t
    return [slide(a, g), slide(b, c), c, e, f, g]


def storey(m, w, k, side):
    """Glass between piers. The same half-bay rooms are lit at every scale."""
    z, step = level(k), w.length/BAYS
    stone = granite if k == 1 else spandrel
    w.panel(w.length/2, z+.95, w.length-.5, 2.05, pane, .05)
    w.panel(w.length/2, z+.05, w.length-.5, .8, stone, .05)
    for j in range(BAYS*2):
        if (j*j*5+j*3+k*k*7+k*11+side*13) % 17 < 3:
            w.panel(step*(j+.5)/2, z+1.03, 1.42, 1.86, rooms[(j+k)%2], .09)
    if m.detail:
        for j in range(BAYS):
            w.panel(step*(j+.5), z+.95, .16, 2.05, trim, .13)
            w.box(step*(j+.5), z+.8, step-.85, .22, .15, trim, .11)


def piers(m, w, z, top, tint, width, depth):
    for j in range(BAYS+1):
        s = min(max(w.length*j/BAYS, width/2), w.length-width/2)
        w.box(s, z, width, depth, top-z, tint, depth/2)


def railing(m, w, z):
    """Terrace guard with posts near and one dark line far away."""
    w.box(w.length/2, z+1.0, w.length-.3, .09, .09, rail, -.2)
    if m.detail:
        w.box(w.length/2, z+.52, w.length-.3, .05, .05, rail, -.2)
        for j in range(21):
            w.box(.15+(w.length-.3)*j/20, z, .07, .07, 1.0, rail, -.2)


def avenue(m, front, tenth, top):
    a = front
    for k in range(1, 9):
        storey(m, a, k, 0)
    storey(m, tenth, 9, 0)
    storey(m, top, 10, 0)
    piers(m, a, level(2), level(9), precast, .85, .34)
    piers(m, a, -3, level(2), granite, 1.05, .46)
    piers(m, tenth, level(9), level(10), precast, .85, .2)
    piers(m, top, level(10), ROOF, precast, .85, .2)
    a.box(a.length/2, level(2)-.3, a.length, .56, .36, trim, .28)
    a.box(a.length/2, level(9)-.3, a.length, .5, .45, trim, .25)
    tenth.box(a.length/2, level(10)-.25, a.length, .3, .35, trim, .15)
    railing(m, a, level(9)+.15)
    railing(m, tenth, level(10)+.1)

    # Glazed street storey, blank awnings and an estimated central entrance.
    step = a.length/BAYS
    a.panel(a.length/2, .45, a.length-.6, 3.5, shop, .05)
    for j in (1, 2, 5, 6, 7, 8):
        s = step*(j+.5)
        p = [a.pt(s-1.8, 2.95, 1.5), a.pt(s+1.8, 2.95, 1.5),
             a.pt(s+1.8, 3.75, .1), a.pt(s-1.8, 3.75, .1)]
        m.quad(*p, awning)
        m.quad(*p[::-1], awning)
        if m.detail:
            a.panel(s, 2.7, 3.6, .26, awning, 1.5)
            for u in (-.9, 0, .9):
                a.panel(s+u, .45, .09, 3.5, frame, .1)
    s = step*4
    a.box(s, 3.7, 6.2, 2.2, .42, trim, 1.1)
    for u in (-2.15, 2.15):
        a.panel(s+u, .15, 2.1, 3.3, rooms[0], .1)
        m.light(*a.xy(s+u, 1.5), 3.4, 5, "ffcd98")


def d_street(m, w):
    for k in range(1, 11):
        storey(m, w, k, 1)
    piers(m, w, level(2), ROOF, precast, .85, .34)
    piers(m, w, -3, level(2), granite, 1.05, .46)
    w.box(w.length/2, level(2)-.3, w.length, .56, .36, trim, .28)
    w.panel(w.length/2, .45, w.length-.6, 3.5, shop, .05)
    step = w.length/BAYS
    for j in (7, 8):             # estimated service and garage doors
        w.panel(step*(j+.5), .1, 3.5, 3.7, metal("747a79"), .1)
        if m.detail:
            for i in range(1, 6):
                w.panel(step*(j+.5), .1+.6*i, 3.5, .07, frame, .14)
    m.light(*w.xy(step*3.5, 1.4), 3.3, 4, "ffcd98")


def rooftop(m):
    # Notched plant house. Its southern face follows Indiana Avenue.
    body = [(-13.0, -13.5), (19.2, -2.2), (17.8, 1.6), (4.7, 1.6),
            (4.7, 7.5), (-15.8, 7.5), (-15.8, -6.2)]
    m.prism(body, ROOF, HOUSE, house, membrane)
    m.box(11.25, 7.35, ROOF, 13.1, .3, HOUSE-ROOF, house)
    m.box(17.65, 4.4, ROOF, .3, 5.6, HOUSE-ROOF, house)
    # Open equipment well with a two-fan cooling tower.
    m.box(13.1, 4.55, ROOF, 7.2, 2.8, 4.35, plant)
    for x in (11.25, 14.95):
        m.column(x, 4.55, ROOF+4.35, 1.28, .95, "c0c6c5", 14 if m.detail else 8, cap="3d474b")
        if m.detail:
            for a in (0, 1.0472, 2.0944):
                m.box(x, 4.55, ROOF+5.31, 2.3, .2, .05, "d9dcda", a, bottom=False)
            m.column(x, 4.55, ROOF+5.31, .26, .09, plant, 8)
    # Low condensers between the plant house and the D Street edge.
    m.box(9.2, 10.0, ROOF+.25, 9.4, 1.35, 1.15, plant)
    m.box(-4.0, 10.3, ROOF, 3.0, 1.2, .9, plant)
    m.box(23.0, 5.7, ROOF, 1.9, 2.1, 1.5, plant)
    if m.detail:
        for i in range(7):
            m.column(5.3+1.3*i, 10.0, ROOF+1.4, .45, .12, "465156", 8)
        for y in (-4.4, -1.2, 2.0, 5.2):
            m.box(-15.85, y, ROOF+1.0, .14, 2.5, 2.3, "899193")
        m.box(1.4, -2.4, HOUSE, 1.0, 1.4, .35, "c2c5c2", .35)
        for x, y in ((-10, -9), (12, -2), (3, 4.8)):
            m.column(x, y, HOUSE, .16, .42, plant, 6)
        path = [(3.5, 6.4), (-4.7, 6.2), (-6.3, 4.2), (-7.2, -6.5), (-8.8, -10.0), (-12.0, -11.4)]
        for a, b in zip(path, path[1:]):
            q = m.wall(a, b)
            q.box(q.length/2, HOUSE, q.length+.2, .42, .09, "a9b0b0")


def build(m):
    tenth, top = stepped(SETBACK), stepped(2*SETBACK)
    deck = pavers("bcb3a1")
    m.prism(PLAN, -3, level(9), precast, deck)
    m.prism(tenth, level(9), level(10), precast, deck)
    m.prism(top, level(10), ROOF, precast, membrane)
    walls = m.walls(PLAN)
    upper = m.walls(top)
    avenue(m, walls[0], m.walls(tenth)[0], upper[0])
    d_street(m, walls[3])
    for i, w in enumerate(upper):
        out = .12 if i in (0, 3) else -.2
        w.box(w.length/2, ROOF-.25 if i in (0, 3) else ROOF, w.length, .4,
              .85 if i in (0, 3) else .6, trim, out)
    if m.detail:                 # shallow joints on the visible party walls
        for i in (1, 2):
            for k in (8, 9, 10):
                upper[i].panel(upper[i].length/2, level(k), upper[i].length, .1, "c4baa8", .03)
    rooftop(m)
