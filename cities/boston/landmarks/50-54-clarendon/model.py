"""Three attached South End brick houses under one slate-fronted roof.

Local x runs from the yard to Clarendon Street and y runs north to Lawrence
Street. Heights are above the Clarendon Street sidewalk.
"""
from art import brick, glass, metal, shingle, warm, washed

PLACE = dict(
    name="50–54 Clarendon Street",
    at=[-71.0730786, 42.3459586],
    angle=19.1,
    group="building",
    order=90,
    detail=70,
    replace=[[0, 0, 5, 5]],
    view=[1.2, 0, 4.9, 20.15, 54, -118],
)

X, Y = 5.73, 8.42              # half depth and half frontage
EAVE, LIP, RIDGE, REAR = 8.0, 10.08, 10.45, 10.15
LIP_X, RIDGE_X = 4.83, -.3
PARTY = (-2.8, 2.65)           # house lines, 50 | 52 | 54

BRICK = brick("a36a57")
STONE = "a98a74"
SILL = "bda18a"
SLATE = shingle("505a66")
ROOF = "69737b"
COPING = metal("7d868b")
PAINT = "ece4d6"
CORNICE = "5a4a42"
WOOD = "4a2f2b"
DARK = glass("35434d")
ROOM = warm("54606a")
IRON = "2f3536"


def pane(w, s, z, width, h, on, stone=True):
    """One sash. The same rooms are occupied at both scales."""
    m = w.model
    w.panel(s, z, width, h, ROOM if on else DARK, .05)
    if not m.detail:
        return
    for d in (-1, 1):
        w.panel(s+d*(width/2-.035), z, .07, h, PAINT, .075)
    w.panel(s, z+h*.5-.035, width-.14, .07, PAINT, .08)
    w.panel(s, z+h-.07, width-.14, .07, PAINT, .075)
    if stone:
        w.box(s, z+h, width+.34, .16, .24, STONE, .04)
        w.box(s, z-.15, width+.26, .22, .15, SILL, .05)


def shell(m):
    """Walls, slate front slope and the shallow continuous roof."""
    front = m.wall((X, -Y), (X, Y))
    rear = m.wall((-X, Y), (-X, -Y))
    front.panel(Y, 0, 2*Y, EAVE, BRICK, 0)
    rear.panel(Y, 0, 2*Y, REAR, BRICK, 0)
    profile = [(-X, 0), (X, 0), (X, EAVE), (LIP_X, LIP), (RIDGE_X, RIDGE), (-X, REAR)]
    for i in range(1, len(profile)-1):
        a, b, c = profile[0], profile[i], profile[i+1]
        p, q, r = [(x, -Y, z) for x, z in (a, b, c)]
        m.tri(p, q, r, BRICK)
        p, q, r = [(x, Y, z) for x, z in (a, b, c)]
        m.tri(p, r, q, BRICK)
    for (x, z), (u, v), paint in ((profile[2], profile[3], SLATE),
                                 (profile[3], profile[4], ROOF),
                                 (profile[4], profile[5], ROOF)):
        m.quad((x, -Y, z), (x, Y, z), (u, Y, v), (u, -Y, v), paint)
    # Brownstone base, bracketed cornice and the rear gutter.
    front.box(Y, 0, 2*Y+.1, .16, 1.12, STONE, .05)
    front.box(Y, EAVE-.42, 2*Y+.16, .42, .42, CORNICE, .2)
    rear.box(Y, REAR-.2, 2*Y, .16, .17, COPING, .08)
    m.box(LIP_X, 0, LIP-.05, .2, 2*Y+.06, .15, COPING)
    if m.detail:
        n = 33
        for i in range(n):
            front.box(.28+i*(2*Y-.56)/(n-1), EAVE-.66, .13, .28, .24, CORNICE, .14)
        front.box(Y, EAVE-.78, 2*Y, .1, .12, STONE, .05)
        for y in PARTY:
            m.beam((LIP_X-.1, y, LIP+.03), (RIDGE_X, y, RIDGE+.02), .07, COPING, 4)
            m.beam((RIDGE_X, y, RIDGE+.02), (-X+.1, y, REAR+.02), .07, COPING, 4)
            m.beam((X+.02, y, EAVE), (LIP_X+.02, y, LIP), .07, COPING, 4)


def dormers(m):
    front = m.wall((X, -Y), (X, Y))
    for i, y in enumerate((-6.6, -3.95, -1.45, 1.2, 3.75, 6.4)):
        # The cheeks run back into the slate. Tops are 9.75 m above the street.
        m.box(X-.62, y, EAVE+.12, .92, 1.3, 1.5, PAINT, top=False, bottom=False)
        m.box(X-.62, y, 9.61, 1.1, 1.5, .15, COPING)
        front.panel(y+Y, EAVE+.34, .92, 1.16, ROOM if i in (1, 4) else DARK, -.13)
        if m.detail:
            front.panel(y+Y, EAVE+.89, .92, .06, PAINT, -.11)
            front.box(y+Y, EAVE+.2, 1.16, .16, .1, SILL, -.1)


def entrance(m, w, y, hood):
    """A short brownstone stoop with a panelled door."""
    s = y+Y
    if m.detail:
        for j in range(5):
            w.box(s, 0, 1.46, 1.35-.24*j, .19*(j+1), SILL, .13+(1.35-.24*j)/2)
    else:
        w.box(s, 0, 1.46, .8, .95, SILL, .53)
    w.panel(s, 1.0, 1.5, 3.05, STONE, .145)
    w.panel(s, 1.0, 1.08, 2.2, WOOD, .165)
    w.panel(s, 3.27, 1.08, .45, ROOM, .165)
    w.box(s, 3.78, 1.76, .5+hood, .2, STONE, .2+hood/2)
    if m.detail:
        w.panel(s, 1.95, .62, 1.05, DARK, .18)
        w.panel(s, 1.25, .62, .5, "68433b", .18)
        for d in (-1, 1):
            w.box(s+d*.76, 3.36, .16, .4, .42, STONE, .2)
            m.beam(w.pt(s+d*.7, 1.85, .3), w.pt(s+d*.7, 1.02, 1.4), .025, IRON, 4)
            m.beam(w.pt(s+d*.7, 0, 1.4), w.pt(s+d*.7, 1.02, 1.4), .03, IRON, 4)
    m.light(*w.xy(s, .75), 3.3, 2.8, "ffc48a")


def street(m):
    w = m.wall((X, -Y), (X, Y))
    entrance(m, w, -7.45, 0)
    entrance(m, w, 1.75, .25)
    entrance(m, w, 3.65, .25)
    for i, y in enumerate((-5.65, -3.9, -1.75, -.05, 5.5, 7.25)):
        pane(w, y+Y, 1.62, 1.02, 2.15, i in (1, 4))
        w.panel(y+Y, .3, .9, .55, DARK, .15)
    for i, y in enumerate((-7.35, -5.65, -3.9, 1.8, 3.7, 5.5, 7.25)):
        pane(w, y+Y, 5.0, 1.02, 1.85, i in (0, 5))
    # Projecting bay of number 52, with its roof measured near 6.9 m.
    y0, y1, out = -1.45, 1.05, .72
    plan = [(X, y0), (X+out, y0+.5), (X+out, y1-.5), (X, y1)]
    m.prism(plan, 4.55, 6.72, PAINT, cap=False, bottom=True)
    lid = [(X, y0-.12), (X+out+.12, y0+.44), (X+out+.12, y1-.44), (X, y1+.12)]
    m.prism(lid, 6.72, 6.92, CORNICE, COPING, bottom=True)
    for i, (a, b) in enumerate(zip(plan, plan[1:])):
        f = m.wall(a, b)
        f.panel(f.length/2, 5.05, f.length-.24, 1.5, ROOM if i == 1 else DARK, .03)
        if m.detail:
            f.panel(f.length/2, 5.77, f.length-.24, .06, PAINT, .05)
            f.box(f.length/2, 4.93, f.length, .1, .1, CORNICE, .04)
    if m.detail:
        w.panel((y0+y1)/2+Y, 5.05, .07, 1.5, PAINT, out+.055)
        for y in (y0+.5, y1-.5):
            m.beam((X, y, 4.05), (X+.55, y, 4.56), .08, CORNICE, 4)
        for y in PARTY:
            w.panel(y+Y, 1.12, .1, EAVE-1.9, "8f5a49", .02)
            m.beam(w.pt(y+Y, .1, .16), w.pt(y+Y, EAVE-.45, .16), .045, IRON, 5)


def quieter_sides(m):
    rear = m.wall((-X, Y), (-X, -Y))
    ys = (6.85, 4.15, 1.35, -1.45, -4.25, -6.95)
    for k, z in enumerate((1.35, 4.6, 7.65)):
        for i, y in enumerate(ys):
            pane(rear, Y-y, z, .98, 1.72, (i*5+k*7) % 11 in (0, 4))
    north = m.wall((X, Y), (-X, Y))
    south = m.wall((-X, -Y), (X, -Y))
    for k, z in enumerate((1.62, 5.0, 8.05)):
        pane(north, X, z, .9, 1.6, k == 1)
        if k:
            pane(south, X, z, .9, 1.6, k == 2)


def roof(m):
    # x, y, width, depth, top. All six stacks have lidar returns.
    for x, y, w, d, top in ((-3.35, 7.95, 1.15, .68, 11.68), (2.65, 7.95, 1.1, .68, 11.07),
                            (-3.1, 2.35, 1.35, .7, 11.7), (2.6, 2.5, 1.05, .7, 12.0),
                            (-2.95, -8.12, 1.25, .56, 12.15), (2.85, -8.12, 1.25, .56, 12.0)):
        m.box(x, y, 10.0, w, d, top-10.16, BRICK, bottom=False)
        m.box(x, y, top-.16, w+.14, d+.14, .16, STONE)
        if m.detail:
            for a in (-.27, .27):
                m.column(x+a, y, top, .11, .22, "a9674a", 7)
    # Condenser pair, access hatch and the framed deck on number 50.
    m.box(-1.75, -1.2, 10.3, .82, .82, .7, "b9bfbf")
    m.box(-.7, -1.2, 10.3, .82, .82, .75, "b9bfbf")
    m.box(-.8, 3.25, 10.3, 1.05, 1.0, .72, "8b9498")
    x0, x1, y0, y1, deck, top = -5.05, 1.45, -7.72, -3.62, 10.74, 11.64
    x, y, w, d = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
    m.box(x, y, 10.05, w, d, deck-10.05, PAINT, top="b9a58e")
    for a, b, u, v in ((x, y0, w, .09), (x, y1, w, .09), (x0, y, .09, d), (x1, y, .09, d)):
        m.box(a, b, top-.1, u+.09, v+.09 if v > 1 else v, .1, PAINT)
        if not m.detail:
            continue
        m.box(a, b, deck+.1, u, v, .07, PAINT)
        n = round(max(u, v)/.24)
        for i in range(n+1):
            t = i/n-.5
            size = .1 if i % 6 == 0 else .035
            m.box(a+(t*u if u > v else 0), b+(t*v if v > u else 0), deck, size, size,
                  top-.1-deck, PAINT, top=False, bottom=False)
    if not m.detail:
        for a, b in ((x0, y0), (x0, y1), (x1, y0), (x1, y1), (x, y0), (x, y1)):
            m.box(a, b, deck, .11, .11, top-deck-.1, PAINT, top=False, bottom=False)
    if m.detail:
        for a, b in ((-1.75, -1.2), (-.7, -1.2)):
            m.column(a, b, 11.0 if a < -1 else 11.05, .29, .05, "59646a", 12)
        for i in range(1, 27):
            m.box(x0+i*w/27, y, deck+.012, .025, d-.12, .008, "998570", bottom=False)
        m.box(-3.9, -6.6, deck, .6, 1.5, .42, "75563f")
        m.box(-.35, -6.55, deck, 1.1, 1.1, .5, "75563f")
        for a, b in ((-4.55, -4.2), (-4.55, -7.2), (.95, -7.2)):
            m.box(a, b, deck, .5, .5, .4, "7f5b4a")
            m.ellipsoid(a, b, deck+.58, .32, .32, .3, "5e7f4f", 7, 4)


def build(m):
    shell(m)
    dormers(m)
    street(m)
    quieter_sides(m)
    roof(m)
