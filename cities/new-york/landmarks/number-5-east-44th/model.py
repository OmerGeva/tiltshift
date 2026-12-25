"""Number 5, a sliver tower at 5 East 44th Street. Local -Y faces the street."""
from art import metal, glass, warm

PLACE = dict(name="Number 5", at=[-73.9790754, 40.7546785], angle=-28.8,
             group="tower", replace=[[0, 0, 7, 24]], detail=50,
             view=[0, -6, 40, 19.2, 46, 8], anchor=[0, 0, 71.3])

WHITE = "e6e8e2"
TRIM = "dcdfd9"
STUCCO = "c9b48e"     # plain, so the party walls stay blank
YELLOW = "f2bd18"
RED = "d42a20"
FRAME = metal("b9c0bf")
ROOF = "b5b4ad"
DECK = "8f8a80"
UNIT = metal("d3d7d5")
DARK = "4b5052"
PANE = glass("4d6872")
LAMP = warm("63696a")

W, E = -4.5, 4.53           # lot-line walls
STREET, TOWER, REAR = -15.1, -12.7, 6.4
FLOOR = 3.1                 # pitch above the ground storey
TERRACE = 20.4              # roof of the six-storey base
SHOULDER = TERRACE+7*FLOOR  # west bay steps back here
TOP = TERRACE+13*FLOOR+.6   # front roof
COL = -1.25                 # accent column


def occupied(floor, bay):
    return (floor*37+bay*23+floor*bay*11) % 17 < 4


def panes(m, wall, cuts, z, h, floor, bay):
    """A glazed bay with a transom. An occupied bay lights one of its panes."""
    a, b = cuts[0], cuts[-1]
    wall.panel((a+b)/2, z, b-a, h, PANE, .03)
    if occupied(floor, bay):
        k = (floor*5+bay) % (len(cuts)-1)
        c, d = cuts[k], cuts[k+1]
        wall.panel((c+d)/2, z, d-c, h, LAMP, .06)
    if m.detail:
        for s in cuts:
            wall.panel(s, z, .11, h, FRAME, .09)
        wall.panel((a+b)/2, z+h*.72, b-a, .1, FRAME, .08)


def front(m, face, z, floor, band, column, west=True):
    """One storey of the recessed front: glazing, column, then its white band."""
    w = m.wall((W, face+.65), (E, face+.65))
    sill, h = z+.75, FLOOR-1
    if west:
        panes(m, w, [.95, 1.85, 2.75], sill, h, floor, 0)
    panes(m, w, [3.75, 4.75, 7.05, 8.08], sill, h, floor, 1)
    m.column(COL, face+.51, sill, .5, h, column, 16 if m.detail else 8, cap=False)
    left = W+.95 if west else COL-.55
    m.box((left+3.55)/2, face+.325, z+FLOOR-.25, 3.55-left, .65, band, WHITE)


def base(m):
    m.prism([(W, STREET+.65), (E, STREET+.65), (E, 15.28), (W, 15.28)],
            0, 4.9, STUCCO, ROOF)
    m.prism([(W, STREET+.65), (E, STREET+.65), (E, TOWER+.6), (W, TOWER+.6)],
            4.9, TERRACE, STUCCO, DECK)
    # Frame piers.
    m.box(W+.475, STREET+.325, 0, .95, .65, 21.35, WHITE)
    m.box(E-.49, STREET+.325, 0, .98, .65, 21.35, WHITE)
    # Ground storey, estimated from the bays above.
    w = m.wall((W, STREET+.65), (E, STREET+.65))
    panes(m, w, [.95, 2.75], .15, 3.75, 1, 0)
    panes(m, w, [3.75, 5.9, 8.08], .15, 3.75, 2, 1)
    m.column(COL, STREET+.51, 0, .5, 4.1, RED, 16 if m.detail else 8, cap=False)
    m.box(0, STREET+.325, 4.0, 7.1, .65, 1.65, WHITE)
    if m.detail:
        w.panel(1.85, .15, .1, 2.6, FRAME, .1)
        w.panel(1.85, 2.75, 1.8, .12, FRAME, .11)
    for i in range(5):
        z = 4.9+FLOOR*i
        front(m, STREET, z, i+2, 1.0 if i < 4 else 1.2, RED)
    # Terrace parapet returns and glass guard.
    for x in (W+.1, E-.1):
        m.box(x, -13.35, TERRACE, .2, 2.2, .95, WHITE, bottom=False)
    if m.detail:
        m.box(0, STREET+.3, 21.35, 8.9, .06, .3, FRAME, bottom=False)
        for x, y in ((-3.4, -14.0), (-.2, -14.05), (1.4, -14.05), (3.5, -13.9)):
            m.box(x, y, TERRACE, 1.0, .5, .6, DARK, bottom=False)
            m.ellipsoid(x, y, TERRACE+1.05, .55, .4, .6, "70834b", 6, 4)


def tower(m):
    m.prism([(W, TOWER+.65), (E, TOWER+.65), (E, REAR), (W, REAR)],
            4.9, SHOULDER+.25, STUCCO, DECK)
    m.prism([(W, -10.2), (COL+.05, -10.2), (COL+.05, TOWER+.65), (E, TOWER+.65),
             (E, REAR), (W, REAR)], SHOULDER+.25, TOP, STUCCO, DECK)

    # East pier rises unbroken. The west pier stops at the shoulder.
    m.box(E-.49, TOWER+.325, TERRACE, .98, .65, TOP+1.2-TERRACE, WHITE)
    m.box(W+.475, TOWER+.325, TERRACE, .95, .65, SHOULDER+1-TERRACE, WHITE)
    for i in range(13):
        z = TERRACE+FLOOR*i
        last = i == 12
        front(m, TOWER, z, i+7, 2.05 if last else 1.25 if i == 6 else 1.0,
              YELLOW, west=i < 7)
    # Shoulder side parapet and the white return below it.
    m.box(W+.1, (TOWER+.65-10.2)/2, SHOULDER+.25, .2, 1.85, .75, WHITE, bottom=False)

    # Six stacked corner balconies in the upper west notch.
    back = m.wall((W, -10.2), (COL+.05, -10.2))
    side = m.wall((COL+.05, -10.2), (COL+.05, TOWER+.65))
    back.panel(.3, SHOULDER+.25, .6, TOP-SHOULDER-.25, WHITE, .04)
    for i in range(6):
        z = SHOULDER+FLOOR*i
        panes(m, back, [.6, 1.9, 3.15], z+.45, 2.35, i+14, 2)
        side.panel(side.length/2, z+.75, side.length, 2.1,
                   LAMP if occupied(i+14, 1) else PANE, .03)
        top = z+FLOOR-.25
        tall = 2.05 if i == 5 else 1.0
        # Band return around the open corner.
        m.box(COL-.25, (TOWER+.65-10.2)/2, top, .6, 1.85, tall, WHITE)
        if i:
            m.box(-3.0, -11.12, z-.25, 2.4, 1.6, .2, TRIM)
            m.box(-3.0, -11.82, z-.05, 2.4, .2, .85, WHITE)
            m.box(-4.1, -10.96, z-.05, .2, 1.52, .85, WHITE)
    m.box(-3.0, -11.05, TOP-.25, 2.4, 1.7, .85, WHITE)

    # White edges framing the tan party walls.
    west = m.wall((W, REAR), (W, -10.2))
    south = m.wall((W, -10.2), (W, TOWER+.65))
    south.panel(south.length/2, 20.4, south.length, SHOULDER-20.15, WHITE, .04)
    west.panel(west.length-.7, 20.4, 1.4, TOP-20.4, WHITE, .04)
    west.panel(.45, 4.9, .9, TOP-4.9, WHITE, .04)
    east = m.wall((E, TOWER+.65), (E, REAR))
    east.panel(.7, 20.4, 1.4, TOP-20.4, WHITE, .04)
    east.panel(east.length-.45, 4.9, .9, TOP-4.9, WHITE, .04)

    # Quieter rear elevation above the one-storey yard extension.
    rear = m.wall((E, REAR), (W, REAR))
    rear.panel(rear.length/2, 4.9, rear.length, 67.9-4.9, WHITE, .04)
    for i in range(20):
        z = 4.9+FLOOR*i
        for b, cuts in enumerate(([.9, 2.4, 3.9], [5.1, 6.6, 8.1])):
            rear.panel((cuts[0]+cuts[2])/2, z+.8, 3, 1.9, PANE, .09)
            if occupied(i+2, b+3):
                rear.panel((cuts[i % 2]+cuts[i % 2+1])/2, z+.8, 1.5, 1.9, LAMP, .12)
            if m.detail:
                rear.panel(cuts[1], z+.8, .1, 1.9, FRAME, .15)


def crown(m):
    # Terrace on the front roof, with its parapet returns.
    for x in (W+.12, E-.12):
        y0 = -10.2 if x < 0 else TOWER+.65
        m.box(x, (y0-8.3)/2, TOP, .24, -8.3-y0, 1.2, WHITE, bottom=False)
    m.box(-3.0, -10.1, TOP, 2.9, .2, .6, WHITE, bottom=False)
    # Upper duplex storeys wrap a sunken mechanical court.
    m.prism([(W, -8.3), (E, -8.3), (E, REAR), (W, REAR)], TOP, 64.3, WHITE, ROOF)
    m.box(2.1, -6.4, 64.3, 4.86, 3.8, 3.1, WHITE, top=ROOF, bottom=False)
    m.box(.015, 3.95, 64.3, 9.03, 4.9, 2.9, WHITE, top=ROOF, bottom=False)
    m.box(E-.16, -1.5, 64.3, .32, 6, 3.6, WHITE, bottom=False)
    # Tall west bulkhead, the highest roof.
    m.prism([(W, -8.3), (-.33, -8.3), (-.33, 3.2), (W, 3.2)], 64.3, 70.4, WHITE, ROOF)
    for x, y, w, d in ((W+.12, -2.55, .24, 11.5), (-.45, -2.55, .24, 11.5),
                       (-2.415, -8.18, 3.69, .24), (-2.415, 3.08, 3.69, .24)):
        m.box(x, y, 70.4, w, d, .35, WHITE, bottom=False)
    # Low rims on the two lower roofs.
    for x, y, w, d in ((.015, 6.27, 9.03, .26), (W+.13, 4.67, .26, 2.94),
                       (E-.13, 3.82, .26, 4.64)):
        m.box(x, y, 67.2, w, d, .7, WHITE, bottom=False)
    for x, y, w, d in ((2.1, -8.18, 4.86, .24), (E-.12, -6.28, .24, 3.56)):
        m.box(x, y, 67.4, w, d, .5, WHITE, bottom=False)

    w = m.wall((W, -8.3), (E, -8.3))
    panes(m, w, [4.4, 6.2, 8.1], TOP+.35, 2.3, 20, 1)
    panes(m, w, [4.4, 6.2, 8.1], TOP+3.4, 2.0, 21, 1)
    panes(m, w, [.8, 2.0, 3.2], TOP+.35, 2.3, 20, 0)

    # Equipment seen in the overhead photograph.
    m.box(1.8, -10.4, TOP, 2.0, 1.2, 1.15, UNIT, bottom=False)
    m.box(1.0, .2, 64.3, 1.7, 1.9, 2.0, UNIT, bottom=False)
    m.box(2.9, -1.4, 64.3, 1.3, 4.2, 1.4, UNIT, bottom=False)
    m.box(-2.5, -3.2, 70.4, .7, .7, .8, UNIT, bottom=False)
    if m.detail:
        m.column(2.9, -2.6, 65.7, .48, .22, DARK, 10)
        m.column(2.9, -.5, 65.7, .48, .22, DARK, 10)
        m.column(1.0, .2, 66.3, .55, .2, DARK, 10)
        m.column(1.8, -10.4, TOP+1.15, .42, .12, DARK, 10)
        m.beam((.5, -3.8, 65.2), (.5, -.9, 65.2), .2, FRAME, 6)
        m.box(2.4, -6.3, 67.4, 1.2, 1.1, .5, UNIT, bottom=False)
        m.box(-2.415, -5.3, 70.42, 3.6, .1, .12, TRIM, bottom=False)
        for x in (-2.6, 0, 2.6):    # rear terrace posts
            m.box(x, 5.6, 67.2, .16, .9, .65, FRAME, bottom=False)


def build(m):
    base(m)
    tower(m)
    crown(m)
