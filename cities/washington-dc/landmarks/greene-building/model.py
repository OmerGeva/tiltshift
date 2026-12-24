"""A Gothic stone schoolhouse front carrying later concrete floors and a set-back top."""
from art import ashlar, glass, metal, warm

PLACE = dict(
    name="Greene Building",
    at=[-77.0226017, 38.8991898],
    angle=0,
    group="civic",
    detail=62,
    replace=[[0, 0, 5, 5]],
    view=[-7, -1, 12, 19.35, 58, 40],
)

# Survey outline, with the party walls held just inside their neighbours.
WEST, EAST, SOUTH, NORTH = -13.95, 14.4, -13.96, 13.96
# By-eye proportions of the survey outline: the top steps back a seventh of the
# depth, the entrance bay takes two sevenths of the front, four equal bays follow.
SETBACK = WEST+(EAST-WEST)/7
SPLIT = NORTH-(NORTH-SOUTH)*2/7
STONE, TERRACE, BAY, ROOF = 13.6, 20.6, 24.1, 27.6
PIERS = [SPLIT+(SOUTH+.8-SPLIT)*i/4 for i in range(5)]

rubble = ashlar("a08f75")
dressed = ashlar("c3b79f")
concrete = "cbc3b3"
panel = "d5cebf"
gravel = "bab5aa"
paving = "aaa69b"
bronze = metal("5d6463")
steel = metal("a9b1b0")
dark = [glass("3d4d58"), glass("475a66"), glass("354650")]
lamp = [warm("5a6265"), warm("66665f")]


def pane(key):
    """The same few rooms are occupied at both levels of detail."""
    h = (key*7919 + key*key*31 + 17) % 101
    return lamp[h % 2] if h < 21 else dark[h % 3]


def lights(m, w, s, z, width, height, n, key, frame, out=.05, rail=.68):
    """A group of n panes, each its own room light, with slim real mullions."""
    step = width/n
    for i in range(n):
        w.panel(s-width/2+step*(i+.5), z, step-.1, height, pane(key*5+i//2), out)
    if m.detail:
        for i in range(1, n):
            w.box(s-width/2+step*i, z, .12, .16, height, frame, out+.04)
        w.box(s, z+height*rail, width, .1, .08, frame, out+.03)


def stone_front(m, w):
    def at(y): return NORTH-y

    # Four matching school bays, square-headed below and arched on top.
    for i in range(4):
        s = at((PIERS[i]+PIERS[i+1])/2)
        for k, (z, h, wide) in enumerate(((1.9, 2.5, 2.7), (5.9, 2.5, 2.9))):
            w.panel(s, z-.2, wide+.5, h+.45, dressed, .03)
            lights(m, w, s, z, wide, h, 4 if not k else 3, 11+i*7+k, dressed, .06)
        w.arch(s, 9.2, 3.5, 3.25, dressed, .03, 10 if m.detail else 6)
        w.arch(s, 9.4, 3.0, 2.85, pane(51+i*3), .06, 10 if m.detail else 6)
        if m.detail:
            for t in (-.5, .5):
                w.box(s+t, 9.4, .13, .16, 2.5, dressed, .1)
            w.box(s, 11.0, 2.9, .1, .1, dressed, .09)
            w.box(s, 5.6, 3.5, .3, .18, dressed, .1)
            w.box(s, 9.02, 3.5, .3, .18, dressed, .1)

    # The entrance bay has a broad triple window beside a narrow pair.
    for k, z in enumerate((5.9, 9.4)):
        for s, wide, n in ((2.75, 3.0, 3), (6.0, 1.35, 2)):
            w.panel(s, z-.2, wide+.45, 2.9, dressed, .03)
            lights(m, w, s, z, wide, 2.5, n, 71+k*9+n, dressed, .06)
            if m.detail:
                w.box(s, z-.3, wide+.6, .3, .18, dressed, .1)
    w.box(6.0, 2.2, .6, .1, 1.5, dark[0], .04)

    # A dressed portal, left blank above the doors.
    w.box(2.75, 0, 3.9, .5, 5.0, dressed, .25)
    w.arch(2.75, .9, 2.7, 3.3, warm("5b5750"), .53, 10 if m.detail else 6)
    if m.detail:
        w.box(2.75, .9, .12, .12, 3.1, bronze, .56)
        w.box(2.75, 3.1, 2.5, .12, .12, bronze, .56)
        w.box(2.75, 5.0, 4.2, .62, .22, dressed, .3)
        m.light(*w.xy(2.75, 1.6), 3.4, 5, "ffc58c")

    # String courses and the unlettered frieze.
    length = w.length
    w.box(length/2, 5.2, length, .24, .2, dressed, .1)
    w.box(length/2, 12.72, length, .3, .22, dressed, .13)
    w.box(length/2, STONE-.3, length, .36, .3, dressed, .14)
    w.box(length/2, 0, length, .24, .8, dressed, .1)

    # Buttresses continue upward as concrete piers above the old wall.
    for y in [NORTH-.42]+PIERS:
        tall = y > SPLIT-.01
        wide = .84 if tall else .74
        s = at(y)
        w.box(s, 0, wide+.12, .5, 9.0, rubble, .22)
        w.box(s, 9.0, wide, .42, STONE-8.9, rubble, .2)
        w.box(s, STONE+.1, wide+.14, .52, .55, dressed, .2)
        top = BAY+1.7 if tall else TERRACE+1.6
        w.box(s, STONE+.65, wide-.1, .42, top-STONE-.65, concrete, .2)
        if m.detail:
            w.box(s, 8.9, wide+.16, .56, .2, dressed, .22)
            w.box(s, 5.2, wide+.2, .62, .2, dressed, .23)


def concrete_front(m, w):
    def at(y): return NORTH-y
    for i in range(4):
        s = at((PIERS[i]+PIERS[i+1])/2)
        for k in range(2):
            z = STONE+.75+3.5*k
            for j in (-1, 1):
                w.panel(s+j*.98, z, 1.72, 2.15, pane(101+i*13+k*5+j), .05)
        for t in ((-1.0, 1.0) if m.detail else ()):
            w.box(s+t*1.0, STONE, .1, .2, TERRACE-STONE+.5, bronze, .13)
        w.box(s, STONE, .2, .3, TERRACE-STONE+.35, concrete, .12)
        if m.detail:
            for z in (STONE+.55, STONE+3.05, STONE+4.05):
                w.box(s, z, 3.95, .14, .1, panel, .07)
    for k in range(3):
        z = STONE+.75+3.5*k
        for s, wide, n in ((2.75, 3.3, 3), (6.0, 1.75, 2)):
            lights(m, w, s, z, wide, 2.15, n, 161+k*11+n, bronze, .05)
    for s in ((1.65, 3.85, 6.0) if m.detail else ()):
        w.box(s, STONE, .12, .22, BAY-STONE+.5, bronze, .12)
    w.box(4.75, STONE, .34, .32, BAY-STONE+.4, concrete, .13)


def recessed_top(m):
    w = m.wall((SETBACK, SPLIT), (SETBACK, SOUTH))
    n = 12
    step = w.length/n
    for i in range(n):
        s = step*(i+.5)
        w.panel(s, TERRACE+.2, step-.12, 2.7, pane(211+i//2), .04)
        w.panel(s, BAY+.05, step-.12, 2.35, pane(241+i//3), .04)
    a = m.wall((SETBACK, NORTH), (SETBACK, SPLIT))
    for i in range(4):
        s = a.length*(i+.5)/4
        a.panel(s, BAY+.05, a.length/4-.12, 2.35, pane(262+i//2), .04)
    # Dark vertical fins give the long recessed wall its beat.
    for i in range(n+1):
        if m.detail or i % 2 == 0:
            w.box(min(w.length-.1, max(.1, step*i)), TERRACE, .13, .34, ROOF+1.0-TERRACE, bronze, .17)
    for i in range(5):
        if m.detail or i % 2 == 0:
            a.box(max(.1, a.length*i/4-.1), BAY, .13, .34, ROOF+1.0-BAY, bronze, .17)


def sides(m):
    # Above the older neighbour, a framed return meets a plainer panel wall.
    w = m.wall((EAST, NORTH), (WEST, NORTH))
    def at(x): return EAST-x
    for k in range(2):
        z = STONE+4.25+3.5*k
        for i, x in enumerate((-12.8, -11.0, -9.1, -7.3)):
            w.panel(at(x), z, 1.5, 2.15, pane(301+k*7+i), .04)
        for i, x in enumerate((-3.4, 1.2, 5.8, 10.4)):
            w.panel(at(x), z, 1.9, 2.15, pane(331+k*7+i), .04)
    for i, x in enumerate((-9.0, -7.1)):
        w.panel(at(x), BAY+.05, 1.75, 2.45, pane(361), .04)
    for i, x in enumerate((-3.4, 1.2, 5.8, 10.4)):
        w.panel(at(x), BAY+.2, 1.9, 2.15, pane(371+i), .04)
    if m.detail:
        for x in (-11.9, -10.05, -8.2, -6.3):
            w.box(at(x), 16.6, .26, .24, (BAY if x < -10 else BAY-.2)-16.6, concrete, .1)
        for x in (-9.9, -8.05, -6.2):
            w.box(at(x), BAY-.1, .12, .24, ROOF+1.0-BAY, bronze, .12)

    # Service lane: ordinary punched windows, estimated from the bay module.
    e = m.wall((EAST, SOUTH), (EAST, NORTH))
    for k in range(7):
        z = 4.3+3.4*k
        for i in range(6):
            e.panel(e.length*(i+.5)/6, z, 2.3, 1.95, pane(401+k*17+i), .04)
        if m.detail:
            e.box(e.length/2, z-.45, e.length, .12, .14, panel, .06)
            for i in range(6):
                e.box(e.length*(i+.5)/6, z, .1, .12, 1.95, bronze, .08)
    for s, wide in ((5, 3.6), (14, 1.2), (21, 3.6)):
        e.box(s, .1, wide, .12, 2.9, metal("747d7c"), .06)


def rooftop(m):
    h, t = .85, .32
    midx, midy = (SETBACK+EAST)/2, (SOUTH+NORTH)/2
    for y in (SOUTH+t/2, NORTH-t/2):
        m.box(midx, y, ROOF, EAST-SETBACK, t, h, panel, bottom=False)
    for x in (SETBACK+t/2, EAST-t/2):
        m.box(x, midy, ROOF, t, NORTH-SOUTH-2*t, h, panel, bottom=False)
    # The shared screen starts at the south edge and continues next door.
    m.box((SETBACK+EAST)/2, SOUTH+.98, ROOF, (EAST-SETBACK)/2, 1.3, 3.5, panel, bottom=False)
    for x, y, a, b, c in ((-1.5, -7.5, 1.8, 1.8, 1.2), (2.2, -7.5, 1.8, 1.8, 1.2), (5.4, -7.5, 1.1, 1.1, .9)):
        m.box(x, y, ROOF+.2, a, b, c, steel, bottom=False)
        if m.detail:
            m.box(x, y, ROOF, a*.7, b*.7, .2, "777a74", top=False, bottom=False)
            m.box(x, y, ROOF+.2+c, a+.14, b+.14, .1, metal("c6cbc8"))
    if m.detail:
        m.rail([(2.2, -8.5, ROOF+.35), (2.2, SOUTH+1.6, ROOF+.35)], .07, steel, 4)
        for x, y in ((-7, 9), (-7, 1), (12, 9), (12, 3), (12, -3), (12, -9)):
            m.column(x, y, ROOF, .13, .5, steel, 6)
        for x, y in ((-6, -5), (-6, -7)):
            m.column(x, y, ROOF, .07, 1.0, steel, 5)
            m.box(x, y, ROOF+.8, .7, .12, .6, "d5d5ce", .6)


def terrace(m):
    # Low solid upstand at both levels, with an open rail up close.
    w = m.wall((WEST, SPLIT), (WEST, SOUTH))
    a = m.wall((WEST, NORTH), (WEST, SPLIT))
    for wall, z in ((w, TERRACE), (a, BAY)):
        wall.box(wall.length/2, z, wall.length, .24, .4, concrete, -.12)
        if m.detail:
            for q in (.65, .85, 1.05):
                m.wire(wall.pt(.3, z+q, -.12), wall.pt(wall.length-.3, z+q, -.12), .035, steel)
            n = round(wall.length/2.4)
            for i in range(n+1):
                s = .3+(wall.length-.6)*i/n
                m.wire(wall.pt(s, z+.4, -.12), wall.pt(s, z+1.05, -.12), .04, steel)
    if m.detail:
        for i, (y, z) in enumerate(((10.2, BAY), (2.8, TERRACE), (-1.0, TERRACE), (-5.0, TERRACE), (-9.2, TERRACE))):
            m.column(-11.8, y, z, .07, .72, bronze, 5)
            m.column(-11.8, y, z+.72, .5, .06, "d9d6cb", 10)
            for d in (-.85, .85):
                m.box(-11.8, y+d, z, .42, .42, .46, "8a4b43" if i % 2 else "5f6766")


def forecourt(m):
    # Illustrative landing and switchback ramp, spanning two facade bays.
    # A low areaway wall carries on along the rest of the front.
    stone = "b3ac9d"
    door, near, far = NORTH-2.75, NORTH-4.5, PIERS[2]
    m.box(-16.3, door, 0, 3.5, 3.4, .85, stone, bottom=False)
    n = 5 if m.detail else 2
    for i in range(n):
        m.box(-18.05-1.6*(i+.5)/n, door, 0, 1.6/n, 3.0, .85*(1-(i+1)/(n+1)), stone, bottom=False)
    turn = far+1.4
    for x0, x1, za in ((-16.3, -15.1, .85), (-17.8, -16.5, .24)):
        m.quad((x0, turn, .45), (x1, turn, .45), (x1, near, za), (x0, near, za), paving)
    m.box(-16.45, (far+turn)/2, 0, 2.7, turn-far, .45, paving, bottom=False)
    for x, y0, y1 in ((-17.9, far, near), (-16.4, turn, near), (-15.0, SOUTH+.8, near)):
        m.box(x, (y0+y1)/2, 0, .2, y1-y0, 1.05, dressed, bottom=False)
    m.box(-16.45, far-.1, 0, 3.1, .2, 1.05, dressed, bottom=False)
    if m.detail:
        for y in (door-1.6, door+1.6):
            m.rail([(-19.5, y, .95), (-18.0, y, 1.75), (-14.7, y, 1.75)], .035, bronze, 4)


def build(m):
    mid = (NORTH+SPLIT)/2
    front = (WEST+SETBACK)/2
    depth = SETBACK-WEST
    m.box((SETBACK+EAST)/2, 0, 0, EAST-SETBACK, NORTH-SOUTH, ROOF, panel, top=gravel, bottom=False)
    m.box(front, 0, 0, depth, NORTH-SOUTH, STONE, rubble, top=False, bottom=False)
    m.box(front, (SPLIT+SOUTH)/2, STONE, depth, SPLIT-SOUTH, TERRACE-STONE, concrete, top=paving, bottom=False)
    m.box(front, mid, STONE, depth, NORTH-SPLIT, BAY-STONE, concrete, top=paving, bottom=False)
    # The south return of the entrance bay stands above the long terrace.
    r = m.wall((WEST, SPLIT), (SETBACK, SPLIT))
    r.panel(2.1, STONE+7.75, 2.0, 2.15, pane(190), .04)
    w = m.wall((WEST, NORTH), (WEST, SOUTH))
    stone_front(m, w)
    concrete_front(m, w)
    recessed_top(m)
    sides(m)
    rooftop(m)
    terrace(m)
    forecourt(m)
