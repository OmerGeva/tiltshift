"""1775 Eye Street: a pale office block with close vertical piers and fins."""
from art import glass, metal, warm, window, lit

PLACE = dict(
    name="1775 Eye Street",
    at=[-77.0412069, 38.9016073],
    angle=0,
    group="building",
    detail=62,
    replace=[[0, 0, 5, 5]],
    view=[0, -3, 15, 18.75, 60, 38],
)

SPANDREL = "cfc9c3"
GRANITE = "c3c0bb"
BUFF = "d3c2ab"
GROOVE = "5b4640"
FIN = "b5bfc5"
FRAME = "dfe2e2"
PLINTH = "343b3c"
GRAVEL = "c9bba4"
COPING = "dcd9d2"
PANE = [glass("70899a"), glass("647d8f"), glass("7d95a3")]
LOW = glass("41565c")
ROOM = [window("6c7a80"), warm("736f68")]
SOLAR = glass("333b4b")

DECK, SECOND, THIRD, ROOF, RIM = 3.75, 4.5, 7.9, 33.77, 34.9
STOREY = (ROOF-THIRD)/9
# Survey frontages are 59.4 m and 33.2 m. I Street has nine more regular bays
# and one fewer corner window, taken by eye as .36 of a bay wide.
BAY = (59.4-33.2)/(9-.36)
# Street walls stand just inside the survey edge. The piers reach that edge.
PLAN = [(-28.5, -14.5), (30.45, -14.5), (30.4, 9.25), (-2.55, 9.25), (-2.5, 18.35), (-28.5, 18.35)]


def rib(w, s, z, width, top, out, paint, crown=True):
    """A vertical projection. Its hidden back and foot have no faces."""
    a, b = s-width/2, s+width/2
    m = w.model
    m.quad(w.pt(a, z, out), w.pt(b, z, out), w.pt(b, top, out), w.pt(a, top, out), paint)
    m.quad(w.pt(a, z), w.pt(a, z, out), w.pt(a, top, out), w.pt(a, top), paint)
    m.quad(w.pt(b, z, out), w.pt(b, z), w.pt(b, top), w.pt(b, top, out), paint)
    if crown:
        m.quad(w.pt(a, top, out), w.pt(b, top, out), w.pt(b, top), w.pt(a, top), paint)


def pane(seed, i, floor):
    """Occupied rooms stay in place at both scales."""
    room = (i//2*37+floor*53+seed*29+(i//2)*floor*11) % 101
    if room < 17 and (i+floor) % 5:
        return ROOM[room % 2]
    return PANE[(i*5+floor*3+seed) % 3]


def street(m, w, piers, bays, seed):
    """Nine office floors over a taller second floor. bays: start, end, windows."""
    index = 0
    for a, b, n in bays:
        pitch = (b-a)/n
        for k in range(n):
            s = a+pitch*(k+.5)
            for j in range(9):
                w.panel(s, THIRD+.45+j*STOREY, pitch-.2, 1.7, pane(seed, index, j), .09)
            if k:
                rib(w, a+pitch*k, THIRD-.3, .15, RIM+.3, .34, FIN)
            index += 1
        # One broad second-floor opening under every group of offices.
        c, width = (a+b)/2, b-a-.12
        w.panel(c, 5.15, width, 2.15, LOW, .07)
        if m.detail:
            w.panel(c, 6.62, width, .08, FRAME, .11)
            for k in range(n+1):
                w.panel(a+.1+(width-.08)*k/n, 5.15, .09, 2.15, FRAME, .12)
            w.panel(c, 5.02, width+.16, .13, FRAME, .07)
    for s in piers:
        rib(w, s, THIRD, .62, RIM+.24, .27, BUFF)
        w.panel(s, THIRD+.35, .15, RIM-THIRD-.3, GROOVE, .29)
        rib(w, s, DECK, .8, THIRD, .27, GRANITE)


def shopfront(m, w, supports, seed):
    """Recessed glazing. The granite piers carry the street wall above."""
    for i, (a, b) in enumerate(zip(supports, supports[1:])):
        c, width = (a+b)/2, b-a-.35
        paint = warm("827663") if (i+seed) % 4 == 1 else glass("50666a")
        w.panel(c, .25, width, 3.2, paint, .03)
        if m.detail:
            w.panel(c, 2.62, width, .09, FRAME, .06)
            n = max(2, round(width/1.45))
            for k in range(n+1):
                w.panel(a+.18+width*k/n, .25, .08, 3.2, FRAME, .07)


def solar(m, x0, x1, y, z):
    """One low tilted row on ballasted rails."""
    m.quad((x0, y-.52, z+.2), (x1, y-.52, z+.2), (x1, y+.52, z+.42), (x0, y+.52, z+.42), SOLAR)
    if m.detail:
        n = max(1, round((x1-x0)/2))
        for i in range(n+1):
            x = x0+(x1-x0)*i/n
            m.quad((x-.05, y-.6, z+.22), (x+.05, y-.6, z+.22),
                   (x+.05, y+.6, z+.47), (x-.05, y+.6, z+.47), "b9bdbc")


def rooftop(m):
    # An L-shaped plant floor. The cooling plant stands in an open corner.
    top = 38.9
    house = [(-22.8, -9.2), (12.3, -9.2), (12.3, -1.7), (.7, -1.7), (.7, 2.9),
             (-8.3, 2.9), (-8.3, 7.9), (-22.8, 7.9)]
    m.prism(house, ROOF, top, "cbc7bf", GRAVEL)
    inner = [(-22.5, -8.9), (12, -8.9), (12, -2), (.4, -2), (.4, 2.6),
             (-8.6, 2.6), (-8.6, 7.6), (-22.5, 7.6)]
    m.sides(inner[::-1], top, inner[::-1], top+.22, COPING)
    m.sides(house, top, house, top+.22, COPING)
    m.cap(house, top+.22, COPING, [inner])
    for x, y, a, b in ((6.5, 2.8, 11.6, .2), (12.2, .6, .2, 4.6)):
        m.box(x, y, ROOF, a, b, top+.22-ROOF, "cbc7bf", top=COPING, bottom=False)
    m.quad((.7, -1.7, ROOF+.05), (12.1, -1.7, ROOF+.05), (12.1, 2.7, ROOF+.05), (.7, 2.7, ROOF+.05), "3b4245")
    m.box(7.8, .55, ROOF+.6, 7.6, 3.7, 3.7, "bdc3c4", bottom=False)
    for i in range(4):
        x = 5+1.86*i
        m.column(x, -.3, ROOF+4.3, .84, .16, "59636a", 14 if m.detail else 7, cap="343c42")
        if m.detail:
            m.column(x, -.3, ROOF+4.46, .2, .06, "aab1b3", 7)
            for dx, dy in ((.72, .05), (.05, .72)):
                m.box(x, -.3, ROOF+4.47, dx*2, dy*2, .03, "8b9598", bottom=False)
    # Pale stair and shaft enclosure along the plant room's east wall.
    m.box(15.5, -3.2, ROOF, 1.7, 11.4, 2.3, "dedbd4", bottom=False)
    m.box(13.55, -8.15, ROOF, 2.2, 1.5, 2.3, "dedbd4", bottom=False)
    m.box(13.7, 1.7, ROOF, 1.9, 1.6, 2.3, "dedbd4", bottom=False)
    m.quad((12.35, -7.4, ROOF+.05), (14.65, -7.4, ROOF+.05), (14.65, .9, ROOF+.05), (12.35, .9, ROOF+.05), "695e55")
    for i in range(10):
        solar(m, -21.7, -15.6 if i < 6 else -13.6, 5.9-1.47*i, top)
    for i, (a, b) in enumerate(((-12.3, -.4), (-8.2, 11.5), (-8.2, 11.5), (-10.2, 11.5), (-10.2, 11.5))):
        solar(m, a, b, -2.0-1.47*i-(.4 if i else 0), top)
    solar(m, -14.9, -11, 1.1, top)
    solar(m, -4.3, -.4, -.55, top)
    for a, y in ((19.2, 5.6), (19.2, 4.13), (17.3, 2.66), (17.3, 1.19), (17.3, -.28), (17.3, -1.75),
                 (17.3, -3.22), (21.2, -5.3), (17.3, -6.77), (17.3, -8.24)):
        solar(m, a, 29.1, y, ROOF)
    solar(m, -25, 29.1, -11.1, ROOF)
    for x, y, a, h in ((-13.3, 5.8, 1.6, 1.3), (-14.7, 3.5, 1.5, 1.2), (14.2, 3.6, 1.7, 1.6)):
        m.box(x, y, top if x < 0 else ROOF, a, a, h, "d6d8d5", bottom=False)
    if m.detail:
        for x, y in ((-11.9, -5), (-10.8, -5), (-12, -7.5)):
            m.column(x, y, top, .24, 1.4, "bcc3c4", 8, cap="59636a")
        for x in (-9.2, -8):
            m.box(x, .2, top, .7, 1.1, .8, "d6d8d5", bottom=False)
        for x in (-5, -3.8, -2.6, -1.4):
            m.beam((x, 2, top), (x, 2, top+1.1), .06, "8c9698", 4)
            m.column(x, 2, top+1.1, .12, .08, "d6d8d5", 9, .46)
        for x, y in ((19, -4.6), (20.4, -5)):
            m.box(x, y, ROOF, .6, .6, .9, "d6d8d5", bottom=False)


def entrance(m, front):
    # Survey bump: a deep twin canopy, hung on rods from the second floor.
    m.box(.3, -17.1, 3.72, 11.2, 5.2, .82, "b5aaa0", top="bdb9b2", bottom=False)
    m.quad((-5.3, -14.5, 3.72), (5.9, -14.5, 3.72), (5.9, -19.7, 3.72), (-5.3, -19.7, 3.72), warm("a3968a"))
    m.light(-2.5, -16.9, .8, 2.7, "ffd18e")
    m.light(3.1, -16.9, .8, 2.7, "ffd18e")
    if m.detail:
        m.box(.3, -17.1, 4.55, .12, 5.1, .05, "817a74", bottom=False)
        for x in (-4.7, -1.6, 2.2, 5.3):
            m.wire((x, -14.2, 6.9), (x, -18.3, 4.56), .045, "d5dadb")
        for i in range(8):
            m.box(-4.6+1.4*i, -18.6, 3.66, .22, .22, .05, lit("fff0cf"))


def build(m):
    # Leave the street arcade open beneath a continuous upper volume.
    m.sides(PLAN, DECK, PLAN, RIM, SPANDREL)
    m.cap(PLAN, ROOF, GRAVEL)
    inner = [(-28.1, -14.1), (30.05, -14.1), (30, 8.85), (-2.95, 8.85), (-2.9, 17.95), (-28.1, 17.95)]
    m.sides(inner[::-1], ROOF, inner[::-1], RIM, COPING)
    m.cap(PLAN, RIM, COPING, [inner])
    # Pale walkway pavers just inside the parapet.
    walk = [(-27.2, -13.4), (29.2, -13.4), (29.2, 8), (-3.8, 8), (-3.8, 17.1), (-27.2, 17.1)]
    m.cap(inner, ROOF+.04, "d3c9b8", [walk])

    ground = [(-27, -12.9), (30.45, -12.9), (30.4, 9.25), (-2.55, 9.25), (-2.5, 18.35), (-27, 18.35)]
    m.sides(ground, -1.5, ground, DECK, GRANITE)
    m.quad((-28.5, -12.9, DECK), (30.45, -12.9, DECK), (30.45, -14.5, DECK), (-28.5, -14.5, DECK), "a9a59f")
    m.quad((-28.5, 18.35, DECK), (-27, 18.35, DECK), (-27, -12.9, DECK), (-28.5, -12.9, DECK), "a9a59f")

    # The survey sidewalk stops at the old outline. Continue it into the arcade.
    with m.drape():
        m.quad((-28.9, -15, .16), (30.45, -15, .16), (30.45, -12.9, .16), (-28.9, -12.9, .16), "b9b5ad")
        m.quad((-28.9, -12.9, .16), (-27, -12.9, .16), (-27, 18.35, .16), (-28.9, 18.35, .16), "b9b5ad")
        m.quad((-5.3, -19.8, .16), (5.9, -19.8, .16), (5.9, -15, .16), (-5.3, -15, .16), "b9b5ad")

    south = m.wall((-28.5, -14.5), (30.45, -14.5))
    west = m.wall((-28.5, 18.35), (-28.5, -14.5))
    sp = [south.length-.35-BAY*k for k in range(18, -1, -1)]
    wp = [.35+BAY*k for k in range(10)]
    street(m, south, sp, [(.75, sp[0]-.38, 3)]+[(a+.38, b-.38, 2) for a, b in zip(sp, sp[1:])], 1)
    street(m, west, wp, [(a+.38, b-.38, 2) for a, b in zip(wp, wp[1:])]+[(wp[-1]+.38, west.length-.75, 4)], 2)
    # The corner turns with paired buff strips over a square granite pier.
    m.box(-28.2, -14.2, THIRD, 1.14, 1.14, RIM+.45-THIRD, BUFF, bottom=False)
    m.box(-28.2, -14.2, -1.5, 1.3, 1.3, THIRD+1.5, GRANITE, bottom=False)
    m.box(-28.2, -14.2, -1.5, 1.38, 1.38, 1.95, PLINTH, bottom=False)
    for w, s in ((south, .3), (west, west.length-.3)):
        w.panel(s, THIRD+.35, .15, RIM-THIRD-.1, GROOVE, .3)

    for w, line in ((south, sp[::2]), (west, wp[:1]+wp[1::2])):
        for s in line:
            wide = 1.25 if .7 < s < w.length-.7 else .7
            w.box(s, -1.5, wide, 1.3, DECK+1.5, metal("b9a88c") if w is south and s == sp[8] else GRANITE, -.38)
            w.box(s, -1.5, wide+.08, 1.38, 1.95, PLINTH, -.38)

    # Offset from the upper wall to the recessed glass changes each origin.
    shop = m.wall((-27, -12.9), (30.45, -12.9))
    side = m.wall((-27, 18.35), (-27, -12.9))
    ss = [s-1.5 for s in sp[::2]]
    shopfront(m, shop, [.1]+ss[:4], 1)
    shopfront(m, shop, ss[5:8], 2)
    shopfront(m, side, wp[:1]+wp[1::2]+[side.length-.1], 0)
    # Two broad lobby bays, then the two dark garage openings at the east end.
    for a, b in zip(ss[3:5], ss[4:6]):
        c, width = (a+b)/2, b-a-.35
        shop.panel(c, .1, width, 3.45, warm("a78958"), .03)
        if m.detail:
            for k in range(5):
                shop.panel(a+.2+(width-.08)*k/4, .1, .07, 3.45, metal("c8b68e"), .07)
            shop.panel(c, 2.5, width, .08, metal("c8b68e"), .07)
    for a, b in zip(ss[7:], ss[8:]):
        c, width = (a+b)/2, b-a-.3
        shop.panel(c, 0, width, 3.3, "252a2c", .04)
        south.panel(c+1.5, DECK+.05, width-.8, .65, "4a4038", .06)
        if m.detail:
            for s in (a+1.5+.85, b+1.5-.85):
                south.box(s, 0, .3, .5, .55, "d9b93b", .2)

    # Low rear annex: the survey joins it to the tower, the aerials do not.
    m.prism([(6.25, 9.25), (30.4, 9.25), (30.3, 14.95), (6.2, 14.9)], -1.5, 4.4, "a59d93", "5a5d5f")

    # Alley faces are plain masonry with regular openings.
    for w, seed in ((m.wall((30.4, 9.25), (-2.55, 9.25)), 4), (m.wall((-2.55, 9.25), (-2.5, 18.35)), 5)):
        n = round(w.length/BAY)
        for j in range(9):
            for i in range(n):
                w.panel((i+.5)*w.length/n, THIRD+.45+j*STOREY, 1.75, 1.6, pane(seed, i*2, j), .09)
    entrance(m, south)
    rooftop(m)
