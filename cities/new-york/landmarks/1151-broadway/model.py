"""1151-1153 Broadway: a brick loft front and an 1850s row house sharing one lot.

Local +X faces Broadway, +Y runs north along it. Number 1151 is the south half.
"""
from math import cos, pi, sin
from art import ashlar, brick, glass, metal, window, warm

W, E, S, N = -12.85, 12.88, -7.87, 7.87
PARTY = .07      # vertex on the survey outline where the two fronts meet
BACK = -.9       # rear wall of the tall front blocks
# The adjoining roof survey sits .91 m south and .28 m east of the footprint
# layer. Placement follows it, so the shared walls meet on both sides.
PLACE = dict(name="1151–1153 Broadway", at=[-73.9892041, 40.7443137],
             angle=-7.98, group="building", view=[11.5, 0, 6.5, 20.9, 42, -62],
             detail=80, replace=[[(W, S), (E, S), (E, N), (W, N)]])

LOFT = brick("a35540")
HOUSE = brick("98503c")
REAR = brick("8d6352")
TRIM = metal("292c30")
STEEL = metal("9da3a4")
IRON = ashlar("b9b3a6")
BROWN = ashlar("7a5a4b")
GRANITE = ashlar("b39a88")
COPING = ashlar("8f7466")
ROOF = "bdb6a8"
DECK = "80574b"
PANE = glass("5d7079")
DARK = glass("39444b")
ROOM = window("8b8a7c")
SHOP = warm("8d8270")


def pierced(m, wall, left, right, z0, z1, holes, paint, depth=.24):
    """Front surface with true openings. A hole is s, z, width, height."""
    levels = sorted({z0, z1, *(z for _, z, _, _ in holes), *(z+h for _, z, _, h in holes)})
    for low, high in zip(levels, levels[1:]):
        at = left
        for s, z, w, h in sorted(holes):
            if z < high-1e-6 and z+h > low+1e-6:
                wall.panel((at+s-w/2)/2, low, s-w/2-at, high-low, paint, 0)
                at = s+w/2
        wall.panel((at+right)/2, low, right-at, high-low, paint, 0)
    p = wall.pt
    for s, z, w, h in holes:
        a, b, t = s-w/2, s+w/2, z+h
        m.quad(p(a, z), p(a, z, -depth), p(a, t, -depth), p(a, t), paint)
        m.quad(p(b, z, -depth), p(b, z), p(b, t), p(b, t, -depth), paint)
        m.quad(p(a, t, -depth), p(b, t, -depth), p(b, t), p(a, t), paint)
        m.quad(p(a, z), p(b, z), p(b, z, -depth), p(a, z, -depth), paint)


def block(m, y0, y1, low, high, wall):
    """Tall front block. Its roof rises gently from the rear to Broadway."""
    m.quad((BACK, y0, 0), (E, y0, 0), (E, y0, high), (BACK, y0, low), wall)
    m.quad((E, y1, 0), (BACK, y1, 0), (BACK, y1, low), (E, y1, high), wall)
    m.quad((BACK, y1, 0), (BACK, y0, 0), (BACK, y0, low), (BACK, y1, low), REAR)
    m.quad((BACK, y0, low), (E, y0, high), (E, y1, high), (BACK, y1, low), ROOF)


def curb(m, y, x0, z0, x1, z1, rise, paint, width=.3):
    """A sloping party-wall coping that follows the roof."""
    a, b = y-width/2, y+width/2
    m.quad((x0, a, z0), (x1, a, z1), (x1, a, z1+rise), (x0, a, z0+rise), paint)
    m.quad((x1, b, z1), (x0, b, z0), (x0, b, z0+rise), (x1, b, z1+rise), paint)
    m.quad((x0, a, z0+rise), (x1, a, z1+rise), (x1, b, z1+rise), (x0, b, z0+rise), COPING)
    m.quad((x0, b, z0), (x0, a, z0), (x0, a, z0+rise), (x0, b, z0+rise), paint)


def loft(m, f):
    """Number 1151, with three wide grouped windows and a stepped parapet."""
    width = PARTY-S
    mid = width/2
    bands = [(5.35, 2.55, True), (8.95, 2.25, True), (12.2, 1.95, False)]
    span = 5.7
    # The dark shopfront occupies everything below 4.7 m.
    pierced(m, f, 0, width, 4.7, 15.38, [(mid, z, span, h) for z, h, _ in bands], LOFT)
    lights = {(0, 2), (1, 0), (1, 1), (2, 3)}
    for floor, (z, h, transom) in enumerate(bands):
        for i in range(4):
            s = mid+(i-1.5)*span/4
            f.panel(s, z, span/4, h, ROOM if (floor, i) in lights else PANE, -.2)
        for i in range(5):
            f.box(mid+(i-2)*(span-.12)/4, z, .15, .16, h, TRIM, out=-.12)
        f.box(mid, z+h-.12, span, .17, .12, TRIM, out=-.11)
        f.box(mid, z, span, .17, .12, TRIM, out=-.11)
        if transom:
            f.box(mid, z+h*.73, span, .15, .12, TRIM, out=-.12)
        f.box(mid, z-.16, span+.35, .28, .16, BROWN, out=.03)
        if m.detail:
            f.box(mid, z+h, span+.25, .09, .2, brick("874634"), out=.03)
    # Parapet steps up to the centre.
    for s, w, top in [(.6, 1.2, 15.72), (1.8, 1.2, 15.98), (mid, 3.14, 16.35),
                      (width-1.8, 1.2, 15.98), (width-.6, 1.2, 15.72)]:
        f.box(s, 15.38, w, .32, top-15.38, LOFT, out=-.16)
        f.box(s, top, w+.06, .44, .1, COPING, out=-.16)
    # Shopfront: speckled base, tall display panes, recessed door, office door.
    f.panel(mid, 0, width, 4.7, DARK, -.9)
    f.box(mid, 4.08, width, .5, .5, TRIM, out=.05)
    f.box(mid, 4.58, width+.02, .72, .13, TRIM, out=.1)
    f.box(mid, 2.92, width, .3, .14, TRIM, out=0)
    f.panel(mid, 3.06, width-.5, 1.02, metal("33373b"), .02)
    for s, w in [(.2, .4), (6.0, .3), (width-.17, .34)]:
        f.box(s, 0, w, .34, 4.08, TRIM, out=0)
    for s, w, room in [(1.58, 2.3, SHOP), (4.98, 1.65, PANE)]:
        f.box(s, 0, w, .5, .82, GRANITE, out=-.08)
        f.panel(s, .82, w, 2.1, room, -.05)
        for e in (-1, 1):
            f.box(s+e*(w/2-.04), .82, .09, .18, 2.1, TRIM, out=-.02)
        f.box(s, .82, w, .2, .09, TRIM, out=0)
    f.panel(3.44, 0, 1.4, 2.92, TRIM, -.72)
    f.panel(3.44, .2, .92, 2.15, PANE, -.68)
    f.panel(6.87, 0, 1.4, 2.92, TRIM, -.3)
    f.panel(6.87, .22, .9, 2.1, ROOM, -.26)
    if m.detail:
        f.box(1.6, .82, .07, .16, 2.1, TRIM, out=-.02)
        for i in range(1, 6):
            f.box(i*width/6, 3.06, .07, .1, 1.02, TRIM, out=.03)
        # Gooseneck lamps over the sign band.
        for s in (2.1, mid, width-2.1):
            path = [f.pt(s, 4.72, .02), f.pt(s, 5.12, .12), f.pt(s, 5.22, .36), f.pt(s, 5.04, .56)]
            m.rail(path, .028, TRIM, 4)
            m.column(*f.xy(s, .56), 4.9, .2, .16, TRIM, 8, upper=.05)
            m.column(*f.xy(s, .56), 4.88, .12, .02, warm("ffd49a"), 8)


def house(m, f):
    """Number 1153, a three-bay brick house over an arcaded shopfront."""
    a = PARTY-S
    b = f.length
    width, mid = b-a, (a+b)/2
    bays = [mid+(i-1)*2.45 for i in range(3)]
    rows = [(8.05, 2.35), (11.75, 1.95)]
    pierced(m, f, a, b, 6.15, 14.8, [(s, z, 1.12, h) for z, h in rows for s in bays], HOUSE, .2)
    for floor, (z, h) in enumerate(rows):
        for i, s in enumerate(bays):
            f.panel(s, z, 1.12, h, ROOM if (floor, i) in {(0, 0), (1, 1)} else PANE, -.17)
            f.box(s, z+h/2-.05, 1.12, .12, .1, TRIM, out=-.12)
            f.box(s, z-.16, 1.42, .32, .16, BROWN, out=.07)
            f.box(s, z+h, 1.46, .3, .24, BROWN, out=.06)
            if m.detail:
                for e in (-1, 1):
                    f.box(s+e*.52, z, .08, .12, h, TRIM, out=-.12)
                f.box(s, z, .045, .08, h, TRIM, out=-.13)
                f.box(s, z+h+.24, 1.58, .4, .07, BROWN, out=.08)
    # Wooden bracketless cornice with a deep crown and dentils.
    f.box(mid, 14.18, width, .2, .42, BROWN, out=.09)
    f.box(mid, 14.72, width, .68, .2, BROWN, out=.2)
    f.box(mid, 14.92, width+.02, .98, .2, BROWN, out=.26)
    if m.detail:
        for i in range(26):
            f.box(a+(i+.5)*width/26, 14.6, .15, .3, .12, BROWN, out=.14)
    # Blank mesh sign panel sits on the lower brickwork.
    f.box(mid, 6.3, width-.3, .12, .82, metal("8d6a5b"), out=.08)
    # Pale cast-iron front. One wide arch gathers three smaller arches.
    f.panel(mid, 0, width, 6.15, IRON, -.32)
    f.box(mid, 5.15, width, .56, .68, IRON, out=-.02)
    f.box(mid, 5.83, width+.02, .86, .32, IRON, out=.06)
    for s in (a+.28, b-.28):
        f.box(s, 0, .56, .5, 5.15, IRON, out=-.05)
    f.box(mid, 0, width-1.12, .34, .5, metal("77787a"), out=-.12)
    inner = width-1.12
    side = (inner-1.75)/2
    # Glass behind the great arch, then piers and ribs in front of it.
    f.panel(mid, 2.95, inner, 2.2, PANE, -.27)
    for e in (-1, 1):
        s = mid+e*(.875+side/2)
        f.panel(s, .5, side, 2.45, SHOP if e < 0 else PANE, -.24)
        f.box(mid+e*.95, .1, .22, .36, 3.0, IRON, out=-.12)
        f.box(s, 2.86, side, .28, .16, IRON, out=-.14)
    f.panel(mid, .1, 1.6, 2.86, IRON, -.24)
    for e in (-1, 1):
        f.panel(mid+e*.38, .5, .56, 2.1, DARK, -.2)
    f.box(mid, 2.86, 1.7, .28, .16, IRON, out=-.14)

    def rib(centre, base, rx, rz, thick, n):
        for i in range(n):
            t, u = pi*i/n, pi*(i+1)/n
            q = [f.pt(centre+(rx+d)*cos(v), base+(rz+d)*sin(v), -.1)
                 for v, d in ((t, 0), (t, thick), (u, thick), (u, 0))]
            m.quad(*q, IRON)
    n = 14 if m.detail else 8
    rib(mid, 3.0, inner/2-.16, 1.95, .15, n)
    rib(mid, 3.0, .86, 1.05, .16, n)
    if m.detail:
        for e in (-1, 1):
            rib(mid+e*(.875+side/2), 3.0, side/2-.3, .82, .1, 10)
        for i in range(30):
            f.box(a+.9+(i+.5)*(width-1.8)/30, 5.34, .06, .06, .3, metal("99958b"), out=.27)
        for s in (a+.28, b-.28):
            for d in (-.14, 0, .14):
                f.box(s+d, .6, .04, .05, 4.2, metal("99958b"), out=.21)


def rear(m):
    """Low rear wings, with red-brown roof decks."""
    m.box((W-9.9)/2, (S+PARTY)/2, 0, -9.9-W, PARTY-S, 5.05, REAR, top="8b8379", bottom=False)
    m.box((BACK-9.9)/2, (S+PARTY)/2, 0, BACK+9.9, PARTY-S, 8.35, REAR, top=DECK, bottom=False)
    m.box((W+BACK)/2, (PARTY+N)/2, 0, BACK-W, N-PARTY, 7.0, REAR, top=DECK, bottom=False)
    # Low walls around the decks.
    m.box((BACK-9.9)/2, S+.12, 8.35, BACK+9.9, .24, .45, REAR, top=COPING, bottom=False)
    m.box((BACK-9.9)/2, PARTY-.12, 8.35, BACK+9.9, .24, .45, REAR, top=COPING, bottom=False)
    m.box(-9.78, (S+PARTY)/2, 8.35, .24, PARTY-S-.48, .45, REAR, top=COPING, bottom=False)
    m.box(W+.12, (PARTY+N)/2, 7, .24, N-PARTY, .45, REAR, top=COPING, bottom=False)
    # Dark skylight on the northern deck.
    m.box(-5.5, 4.5, 7, 4.1, 2.4, .42, STEEL, top=DARK, bottom=False)
    back = m.wall((BACK, N), (BACK, S))
    for centre, zs in [((N-PARTY)/2, (7.55, 11.2)), (N+(-S-PARTY)/2, (8.8, 12.05))]:
        for j, z in enumerate(zs):
            for i in range(3):
                s = centre+(i-1)*2.35
                lit = (i+j+(centre > N)) % 4 == 0
                back.panel(s, z, 1.2, 1.85, ROOM if lit else PANE, .05)
                if m.detail:
                    back.box(s, z-.13, 1.45, .2, .13, BROWN, out=.07)
                    back.box(s, z+.88, 1.2, .07, .08, TRIM, out=.07)
    west = m.wall((W, N), (W, S))
    for s in (1.9, 5.8):
        west.panel(s, 3.9, 1.5, 1.9, PANE, .05)
    if m.detail:
        for x in (-7.4, -6.45, -5.5, -4.55, -3.6):
            m.box(x, 4.5, 7.42, .07, 2.4, .05, STEEL, bottom=False)
        ledge = [(-9.78, S+.12, 9.35), (-9.78, PARTY-.12, 9.35)]
        m.rail(ledge, .025, TRIM, 4)
        for i in range(6):
            y = S+.12+i*(PARTY-S-.24)/5
            m.beam((-9.78, y, 8.8), (-9.78, y, 9.35), .02, TRIM, 4)


def rooftop(m):
    def deck(x, north):   # roof height at x on either front block
        t = (x-BACK)/(E-BACK)
        return 13.7+1.05*t if north else 14.45+.93*t
    # Stair head and long dark duct beside the party wall.
    m.box(2.9, -.95, deck(2.9, 0)-.1, 2.3, 1.5, 2.05, metal("697073"), top="858987", bottom=False)
    m.box(2.95, .95, deck(2.95, 1)-.1, .75, 1.7, 1.5, metal("697073"), bottom=False)
    # Condensers over steel dunnage on 1151, and a hatch near the rear.
    for y in (-5.3, -3.75):
        m.box(2.1, y, deck(2.1, 0)+.35, 1.15, 1.15, 1.1, STEEL, top="737b7d")
        if m.detail:
            m.column(2.1, y, deck(2.1, 0)+1.45, .42, .07, metal("4c5457"), 10)
    m.box(1, -1.5, deck(1, 0)-.05, 1.1, .8, .4, STEEL, top=DARK, bottom=False)
    if m.detail:
        # White ladder-like service racks cross both roofs.
        for x, y0, y1, north in [(3.75, -7.3, -2.0, 0), (.4, -7.0, -3.4, 0), (2.0, 1.7, 7.3, 1)]:
            z = deck(x, north)+.38
            for e in (-.28, .28):
                m.box(x+e, (y0+y1)/2, z, .1, y1-y0, .1, "d5d4cd")
            for i in range(9):
                y = y0+.15+i*(y1-y0-.3)/8
                m.box(x, y, z+.02, .46, .08, .06, "d5d4cd")
                if i % 4 == 0:
                    m.box(x, y, z-.42, .1, .1, .42, STEEL)
        for x, y, north in [(1.1, -5.9, 0), (.8, 4.7, 1), (0, 5.2, 1)]:
            z = deck(x, north)-.05
            m.column(x, y, z, .16, .55, STEEL, 8)
            m.column(x, y, z+.5, .34, .24, "dbdad3", 10, upper=.12)
        # Thin conduits running across the pale membrane.
        m.box(10.4, -4, deck(10.4, 0)+.02, .09, 6.7, .09, "6e6a64")
        m.box(10.4, 4, deck(10.4, 1)+.02, .09, 6.7, .09, "6e6a64")


def build(m):
    block(m, S, PARTY, 14.45, 15.38, LOFT)
    block(m, PARTY, N, 13.7, 14.75, HOUSE)
    curb(m, S+.15, BACK, 14.45, E-.32, 15.36, .3, LOFT)
    curb(m, PARTY-.15, BACK, 14.45, E-.32, 15.36, .3, LOFT)
    curb(m, N-.15, BACK, 13.7, E-.32, 14.73, .3, HOUSE)
    m.box(BACK+.12, (S+PARTY)/2, 14.45, .24, PARTY-S-.6, .22, STEEL, bottom=False)
    front = m.wall((E, S), (E, N))
    loft(m, front)
    house(m, front)
    rear(m)
    rooftop(m)
