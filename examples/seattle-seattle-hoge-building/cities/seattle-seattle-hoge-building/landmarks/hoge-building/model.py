"""Hoge Building, 705 Second Avenue, Seattle. Bebb & Mendel, 1911.

-Y faces Cherry Street and +X faces Second Avenue. Z = 0 is the pavement at
that corner. Wall planes, roof levels and projections come from USGS lidar.
"""
from art import brick, ceramic, glass, metal, warm

PLACE = dict(
    name="Hoge Building", at=[-122.3336457, 47.60302493], angle=31.61,
    group="attraction", view=[0, 0, 32, 18.6, 57, -58], detail=60,
    replace=[[-16.4, -9.2, 16.4, 9.2]],
    lot=dict(ground=[-16.6, -10.25, 17.5, 9.3], surface="plaza"),
)

E, N = 16.425, 9.2                 # half the plan, to the wall planes
COURT_W, COURT_E, COURT_S = -7.625, 2.375, 4.0
COURT_FLOOR = 10.9
FLOOR, RISE = 15.7, 3.14           # fourth floor level and storey height
CORNICE, BRICK_TOP, BELT, ROOF, TOP = 16.1, 47.1, 50.6, 60.0, 60.7

TERRA = ceramic("cfb492")
PALE = ceramic("dec6a4")
SHADE = ceramic("b0926f")
BRICK = brick("a08a70")
LIGHT_BRICK = brick("c4a985")
SILL = "d3bb9b"
FRAME = "e3d6c0"
GLASS = glass("45535c")
DARK = glass("2c353b")
LAMP = warm("99917f")
BRONZE = metal("4b4238")
ESCAPE = metal("d3cabd")
WHITE = "e4e2dc"
GREY = metal("8d9599")

SHAFT = [(FLOOR + RISE*i + .95, 1.8) for i in range(10)]
CROWN = [(47.85, 1.75), (51.2, 1.8), (54.3, 1.8)]
ATTIC = (57.45, 1.3)


def occupied(face, bay, floor):
    return (face*41 + bay*bay*17 + floor*29 + bay*floor*13 + floor*floor*7) % 53 < 8


def band(m, z, h, out, tint, top=None, back=.1, end=1.65):
    """A moulding round the two street fronts, returned on the alley corner."""
    x, y, i = E+out, N+out, .4 if back > .1 else back
    m.prism([(-x, -y), (x, -y), (x, N), (E-i, N), (E-i, i-N), (i-E, i-N),
             (i-E, end-N), (-x, end-N)], z, z+h, tint, cap=top or tint, bottom=True)


def pair(m, wall, s, z, w, h, on, sill=True):
    """Two sashes in one opening. Both levels keep the same lit rooms."""
    pane = LAMP if on else GLASS
    if not m.detail:
        wall.panel(s, z, w-.16, h-.1, pane, .06)
        return
    wall.panel(s, z-.05, w+.16, h+.16, FRAME, .045)
    for t in (-1, 1):
        wall.panel(s+t*w*.25, z+.06, w*.5-.17, h-.13, pane, .09)
    wall.panel(s, z+h*.5, w-.12, .07, FRAME, .125)
    if sill:
        wall.box(s, z-.24, w+.42, .3, .18, SILL, .1)


def shell(m):
    ring = [(-E, -N), (E, -N), (E, N), (COURT_E, N), (COURT_E, COURT_S),
            (COURT_W, COURT_S), (COURT_W, N), (-E, N)]
    walls = m.walls(ring)
    for i, wall in enumerate(walls):
        low = COURT_FLOOR if i in (3, 4, 5) else 0
        if i < 2:
            steps = [(0, CORNICE, TERRA), (CORNICE, BRICK_TOP, BRICK), (BRICK_TOP, 60.6, TERRA)]
        elif i == 7:
            steps = [(0, BELT, BRICK), (BELT, 60.6, LIGHT_BRICK)]
        else:
            steps = [(low, 60.6, BRICK)]
        for a, b, tint in steps:
            wall.panel(wall.length/2, a, wall.length, b-a, tint, 0)
    # The base fills the light court up to a low roof.
    m.quad((COURT_E, N, 0), (COURT_W, N, 0), (COURT_W, N, COURT_FLOOR), (COURT_E, N, COURT_FLOOR), BRICK)
    m.quad((COURT_W, COURT_S, COURT_FLOOR), (COURT_E, COURT_S, COURT_FLOOR),
           (COURT_E, N, COURT_FLOOR), (COURT_W, N, COURT_FLOOR), "a9a49a")
    m.cap(ring, ROOF, WHITE)
    # Low parapet on the alley, north and court sides.
    t = .34
    for x, y, w, d in [(-E+t/2, 1.05, t, 2*N-2.1), ((COURT_E+E)/2, N-t/2, E-COURT_E, t),
                       ((COURT_W-E)/2, N-t/2, E+COURT_W, t),
                       (COURT_W-t/2, (N+COURT_S)/2, t, N-COURT_S),
                       (COURT_E+t/2, (N+COURT_S)/2, t, N-COURT_S),
                       ((COURT_W+COURT_E)/2, COURT_S-t/2, COURT_E-COURT_W+2*t, t)]:
        m.box(x, y, ROOF, w, d, .62, PALE, bottom=False)
    return walls


def shield(m, wall, s, z, w, h, out=.1):
    """Blank cartouche: a raised oval in a plain frame."""
    if m.detail:
        wall.panel(s, z, w, h, SHADE, out)
        x, y = wall.xy(s, out+.05)
        m.ellipsoid(x, y, z+h/2, w*.36, .16, h*.42, PALE, 8, 4, wall.angle)


def street_front(m, wall, face, bays, pitch):
    mid = wall.length/2
    centres = [mid+(i-(bays-1)/2)*pitch for i in range(bays)]
    piers = [mid+(i-bays/2)*pitch for i in range(bays+1)]
    piers[0], piers[-1] = .66, wall.length-.66
    w = pitch*.665
    entrance = 3 if face else None
    side_door = 1 if face else 2

    for s in piers:                               # giant fluted order
        wall.box(s, 1.1, 1.26, .74, 9.6, TERRA, 0, False)
        wall.box(s, 10.65, 1.5, 1.0, 1.25, PALE, 0)
        if m.detail:
            wall.box(s, 1.1, 1.46, .98, .42, PALE, 0)
            for t in (-.42, -.21, 0, .21, .42):
                wall.panel(s+t, 1.7, .085, 8.8, SHADE, .385)
            for t in (-.6, 0, .6):
                m.ellipsoid(*wall.xy(s+t, .5), 11.5, .2, .19, .3, TERRA, 6, 4, wall.angle)
            for t in (-.34, .34):
                m.ellipsoid(*wall.xy(s+t, .5), 10.98, .2, .12, .26, SHADE, 6, 4, wall.angle)

    for i, s in enumerate(centres):
        on = occupied(face+5, i, 1)
        if i == entrance:
            portal(m, wall, s)
        else:
            low = 3.95 if i == side_door else 1.65
            if i == side_door:
                wall.panel(s, .02, w*.78, 3.15, DARK, .27)
                wall.box(s, 3.25, w+.1, .9, .42, PALE, .1)
                if m.detail:
                    for t in (-.42, .42):
                        wall.box(s+t*w, .02, .28, .8, 3.23, PALE, .05)
                    for t in (-.22, .22):
                        wall.panel(s+t*w, .1, .07, 2.9, BRONZE, .3)
            wall.panel(s, low, w, 6.1-low, LAMP if on else DARK, .1)
            if m.detail:
                wall.panel(s, low-.12, w+.3, 6.34-low, FRAME, .06)
                wall.box(s, 4.75, w, .16, .17, PALE, .1)
                wall.panel(s, 6.3, w+.1, .56, PALE, .09)
                for t in (-2.6, -1.3, 0, 1.3, 2.6):
                    m.ellipsoid(*wall.xy(s+t*w*.14, .12), 6.58, .15, .07, .17, SHADE, 6, 4, wall.angle)
                wall.panel(s, 7.2, w+.15, 1.35, PALE, .08)
                wall.panel(s, 7.34, w-.12, 1.07, TERRA, .12)
                m.ellipsoid(*wall.xy(s, .12), 7.87, .4, .09, .4, PALE, 10, 4, wall.angle)
        on = occupied(face, i, 40)
        if m.detail:
            wall.box(s, 8.72, w+.35, .3, .18, PALE, .08)
            wall.panel(s, 8.98, w+.2, 2.4, FRAME, .05)
        wall.panel(s, 9.08, w, 2.2, LAMP if on else GLASS, .1)
        pair(m, wall, s, 12.95, w, 1.6, occupied(face, i, 41), False)

        for f, (z, h) in enumerate(SHAFT):
            pair(m, wall, s, z, w, h, occupied(face, i, f))
        for f, (z, h) in enumerate(CROWN):
            pair(m, wall, s, z, w, h, occupied(face, i, f+10), f > 0)
        pair(m, wall, s, ATTIC[0], w, ATTIC[1], occupied(face, i, 14), False)
        if m.detail:
            wall.panel(s, 53.25, w+.1, .62, PALE, .07)

    for i, s in enumerate(piers):
        shield(m, wall, s, 13.02, .86, 1.5)
        shield(m, wall, s, 47.75, .72, 1.85)
        wall.box(s, BELT, 1.12, .5, 6.1, TERRA, 0, False)
        # Paired scrolled consoles carry the main cornice.
        wall.box(s, 58.0, 1.06, 1.75, 1.35, PALE, 0)
        wall.box(s, 56.65, .92, 1.25, 1.35, TERRA, 0)
        if m.detail:
            wall.box(s, 56.2, .7, .9, .45, PALE, 0)
            for z, out, r in ((58.75, .92, .4), (57.4, .66, .36), (56.35, .46, .24)):
                m.ellipsoid(*wall.xy(s, out), z, r, r*.7, r*1.25, TERRA, 8, 4, wall.angle)

    if m.detail:                                  # small brackets and dentils
        n = round(wall.length/1.0)
        for i in range(n):
            s = (i+.5)*wall.length/n
            wall.box(s, 14.95, .34, 1.3, .42, PALE, .1)
            wall.box(s, 59.4, .42, 1.8, .4, PALE, .1)
        n = round(wall.length/.46)
        for i in range(n):
            s = (i+.5)*wall.length/n
            wall.panel(s, 14.67, .22, .22, SHADE, .34)
            wall.panel(s, 49.96, .22, .2, SHADE, .3)


def portal(m, wall, s):
    """Main entrance, with a broken pediment and an uninscribed panel."""
    wall.panel(s, .02, 3.1, 5.45, DARK, .28)
    for t in (-1.8, 1.8):
        wall.box(s+t, 0, .56, 1.1, 6.9, PALE, .1)
    wall.box(s, 5.5, 3.1, .9, 1.4, TERRA, .1)
    wall.box(s, 6.9, 4.5, 1.7, .55, PALE, .1)
    m.light(*wall.xy(s, 1.4), 3.4, 6.5, "ffd08a")
    m.box(*wall.xy(s, .42), 4.25, .12, 1.25, .2, warm("e8c98a"), 0)
    for side in (-1, 1):
        a, b = wall.pt(s+side*2.35, 7.55, .72), wall.pt(s+side*.8, 8.4, .72)
        m.beam(a, b, .24, PALE, 6 if m.detail else 4)
    m.ellipsoid(*wall.xy(s, .55), 8.05, .42, .3, .75, PALE, 8, 5, wall.angle)
    if m.detail:
        wall.panel(s, 5.72, 2.75, .95, PALE, .57)
        for t in (-.52, .52):
            wall.panel(s+t, .05, .1, 5.4, BRONZE, .33)
        wall.panel(s, 2.75, 3.1, .3, BRONZE, .34)
        for t in (-1.8, 1.8):
            m.ellipsoid(*wall.xy(s+t, .72), 6.45, .24, .24, .48, SHADE, 8, 4, wall.angle)
            for z in range(7):
                m.ellipsoid(*wall.xy(s+t, .65), 1.4+z*.62, .19, .06, .23, SHADE, 6, 4, wall.angle)
        for i in range(12):
            wall.panel(s+(i-5.5)*.36, 6.7, .18, .19, SHADE, .67)


def mouldings(m):
    band(m, 0, 1.1, .24, TERRA, PALE)
    band(m, 11.9, .62, .4, TERRA)
    band(m, 12.52, .22, .58, PALE)
    band(m, 14.55, .4, .3, TERRA)
    band(m, 15.37, .73, 1.03, PALE)
    band(m, BRICK_TOP, .45, .3, PALE)
    band(m, 49.88, .3, .26, TERRA)
    band(m, 50.18, .42, .46, PALE)
    band(m, 56.62, .36, .3, PALE)
    band(m, 59.2, .3, .5, TERRA)
    band(m, 59.8, TOP-59.8, 1.22, PALE, "e4dccb", .4, 2.1)


def plain_sides(m, walls):
    alley = walls[7]                              # runs north to south
    rows = [(FLOOR+RISE*k+.95, 1.75) for k in range(-3, 13)]
    for i, (s, w) in enumerate([(2.8, 2.5), (7.0, .95), (11.0, 2.4), (15.35, 2.5)]):
        for f, (z, h) in enumerate([*rows, ATTIC]):
            on = occupied(2, i, f)
            if i == 1:
                alley.panel(s-.95, z, w, h, LAMP if on else GLASS, .06)
            else:
                pair(m, alley, s, z, w, h, on)
    # Court windows are inferred from the plan. No clear photo shows them.
    for j, stations in ((3, (2.6,)), (4, (1.7, 5.0, 8.3)), (5, (2.6,))):
        for i, s in enumerate(stations):
            for f, (z, h) in enumerate(rows[2:]):
                on = occupied(j, i, f)
                walls[j].panel(s, z, 1.7, h, LAMP if on else GLASS, .06)
                if m.detail:
                    walls[j].box(s, z-.2, 1.95, .24, .16, SILL, .06)


def fire_escape(m):
    y, d, w = 1.85, 1.45, 3.7
    x = -E-d/2-.05
    for k in range(-1, 14):
        z = 15.55+RISE*k
        m.box(x, y, z, d, w, .12, ESCAPE)
        if k < 13:
            side = 1 if k % 2 else -1
            m.beam((x-.3, y-side*1.3, z+.1), (x-.3, y+side*1.1, z+RISE), .13, ESCAPE, 4 if m.detail else 3)
        if m.detail:
            for h in (.5, 1.0):
                p = [(-E, y-w/2), (x-d/2, y-w/2), (x-d/2, y+w/2), (-E, y+w/2)]
                for a, b in zip(p, p[1:]):
                    m.wire((*a, z+h), (*b, z+h), .028, ESCAPE)
            for t in (-1, -.5, 0, .5, 1):
                m.wire((x-d/2, y+t*w/2, z), (x-d/2, y+t*w/2, z+1), .028, ESCAPE)
    for t in (0, .42):                            # roof ladder
        m.wire((-E-.35, y+2.2+t, 13), (-E-.35, y+2.2+t, 61.4), .045, ESCAPE)


def rooftop(m):
    m.box(7.85, 3.95, ROOF, 9.9, 9.7, 3.2, "d6d2c8", top=WHITE, bottom=False)
    m.box(5.3, 5.65, ROOF, 5.8, 6.3, 6.3, "cbc3b5", top=WHITE, bottom=False)
    m.box(1.0, 1.65, ROOF, 3.7, 3.4, 1.3, "bdb8ad", top=WHITE, bottom=False)
    for y in (1.05, 2.5):                         # cooling units on a frame
        m.box(-12.4, y, ROOF+.7, 3.5, 1.25, 3.7, GREY)
        if m.detail:
            for dx in (-.85, .85):
                m.column(-12.4+dx, y, ROOF+4.4, .48, .06, "4d565b", 12)
            for dx in (-1.6, 1.6):
                m.box(-12.4+dx, y, ROOF, .15, 1.1, .7, "6c7377")
    m.box(-8.6, -3.6, ROOF, 2.1, 2.7, .25, "c9ccca", bottom=False)
    for x, y in ((-11.9, -4.9), (-4.9, -4.6), (3.2, -4.6), (12.3, -4.8)):
        m.column(x, y, ROOF, .24, .7, GREY, 8 if m.detail else 5)
        m.column(x, y, ROOF+.7, .44, .5, GREY, 8 if m.detail else 5, .3)
    for x, y in ((16.05, -8.75), (-16.0, -8.65)):  # bare flagpoles
        m.column(x, y, ROOF, .15, 13.6, "e6e3da", 6 if m.detail else 4, .08)
        if m.detail:
            m.ellipsoid(x, y, 73.72, .18, .18, .18, metal("d8bd73"), 8, 4)
        else:
            m.box(x, y, 73.55, .26, .26, .35, metal("d8bd73"))
    if m.detail:
        path = [(-15.8, -8.45), (15.85, -8.45), (15.85, 8.7)]
        for h in (.75, 1.4):
            for a, b in zip(path, path[1:]):
                m.wire((*a, ROOF+h), (*b, ROOF+h), .025, GREY)
        for i in range(12):
            x = -15.8+31.65*i/11
            m.wire((x, -8.45, ROOF), (x, -8.45, ROOF+1.4), .025, GREY)
        for i in range(1, 7):
            y = -8.45+17.15*i/6
            m.wire((15.85, y, ROOF), (15.85, y, ROOF+1.4), .025, GREY)


def build(m):
    walls = shell(m)
    street_front(m, walls[0], 0, 8, 3.95)
    street_front(m, walls[1], 1, 4, 4.3)
    mouldings(m)
    plain_sides(m, walls)
    fire_escape(m)
    rooftop(m)
