"""Marines' Memorial Club, 609 Sutter Street at Mason (1926-27). Metres.

+X runs east along Sutter and +Y runs north, out of the block. The origin is
the middle of the Sutter frontage at sidewalk height. See source.json.
"""
from art import brick, clay, edges, glass, lit, metal, warm, window

W, E, N, S = -10.75, 10.75, 0, -38.85
FAR = -25.05                       # west end of the rear wing
PLAN = [(E, N), (W, N), (W, -16.75), (-6.9, -16.75), (-6.9, -25.95),
        (FAR, -25.95), (FAR, S), (E, S)]
PLACE = dict(name="Marines' Memorial Club", at=[-122.4104726, 37.7888963], angle=9.1,
             group="building", order=121, anchor=[0, -19, 63],
             view=[1, -12, 27, 18.75, 54, 214], detail=54,
             replace=[[(10.2, -.6), (-10.2, -.6), (-10.2, -25.2), (-24.4, -25.2),
                       (-24.4, -38.1), (10.2, -38.1)]])

BUFF = brick("cbb08a")
SIDE = "bfa786"
STONE = "dccaa5"
TERRA = "a9694c"
TILE = clay("bd6c4c")
SHOP = "d3b9a4"
TRIM = "e6dccb"
BLUE = "71858c"
NAVY = "2b4076"
BRONZE = "594a3b"
PANE = glass("3f5361")
ROOM = window("5c6a70")
EAVE, CREST, DECK = 57.3, 61.4, 60.8

# sill, height of each hotel floor from the fourth to the tenth
FLOORS = [(16.0, 3.05), (20.8, 2.95), (25.6, 2.2), (29.2, 2.2), (32.6, 2.2),
          (36.1, 2.2), (39.6, 2.2)]
EAST = [-35.25, -30.0, -24.65, -19.4, -14.2, -8.9, -3.65]
EAST_ONE = [-27.45, -22.15, -16.85, -11.6]
NORTH = [-7.15, -1.25, 1.2, 7.05]
NORTH_ONE = [-4.4, 4.1]
LIT_EAST = {(0, 2), (1, 5), (2, 0), (2, 4), (3, 6), (4, 1), (4, 3), (5, 5), (6, 2)}
LIT_NORTH = {(0, 3), (1, 0), (2, 1), (3, 3), (4, 0), (5, 2), (6, 3)}
LIT_ONE = {(2, 1), (4, 2), (5, 0), (6, 3)}


def pair(m, w, s, z, h, on, width=1.9, trim=BRONZE):
    """Two sashes with a slender pale colonnette between them."""
    tint = ROOM if on else PANE
    if not m.detail:
        w.panel(s, z, width, h, tint, .06)
        return
    w.panel(s, z-.05, width+.14, h+.1, trim, .035)
    for side in (-1, 1):
        w.panel(s+side*width*.27, z+.06, width*.42, h-.12, tint, .07)
        w.panel(s+side*width*.27, z+h*.52, width*.42, .07, trim, .09)
    w.box(s, z, .15, .12, h, STONE, .08)
    w.box(s, z-.17, width+.3, .2, .15, STONE, .08)
    w.panel(s, z+h+.06, .3, .36, BLUE, .07)


def single(m, w, s, z, h, on):
    tint = ROOM if on else PANE
    if m.detail:
        w.panel(s, z-.05, 1.0, h+.1, BRONZE, .035)
        w.box(s, z-.17, 1.12, .2, .15, STONE, .08)
    w.panel(s, z, .84, h, tint, .07)
    if m.detail:
        w.panel(s, z+h*.52, .84, .07, BRONZE, .09)


def arch(m, w, s, on):
    """Eleventh floor. A tall round-headed opening with a small balustrade."""
    n = 10 if m.detail else 5
    w.arch(s, 43.15, 2.5, 5.0, STONE, .035, n)
    if m.detail:
        w.arch(s, 43.15, 2.2, 4.8, BUFF, .055, n)
    w.arch(s, 43.4, 1.7, 4.2, ROOM if on else PANE, .08, n)
    if m.detail:
        w.panel(s, 45.75, 1.7, .1, BRONZE, .1)
        w.panel(s, 43.4, .08, 4.0, BRONZE, .1)
        w.box(s, 47.65, .4, .22, .7, STONE, .1)
        w.box(s, 44.1, 2.0, .16, .14, STONE, .16)
        for i in range(5):
            w.box(s-.8+i*.4, 43.4, .12, .1, .7, STONE, .16)


def loggia(m, w, s, on, centre=False):
    """Twelfth floor recess. Two columns stand in front of the glass."""
    width = 4.5
    w.panel(s, 51.2, width, 3.6, "84705a", .03)
    if centre:
        for i in (-1, 0, 1):
            w.panel(s+i*1.5, 52.4, .98, 2.2, ROOM if on and i == 0 else PANE, .07)
    else:
        w.panel(s, 52.4, 1.5, 2.2, ROOM if on else PANE, .07)
    for i in (-1, 1):
        t = s+i*(.76 if centre else 1.08)
        if m.detail:
            m.column(*w.xy(t, .16), 51.2, .17, 3.25, STONE, 7, cap=False)
            w.box(t, 54.4, .5, .4, .25, STONE, .16)
        else:
            w.panel(t, 51.2, .34, 3.5, STONE, .09)
    w.panel(s, 55.5, 3.2, .62, TRIM, .05)
    if m.detail:
        if centre:
            w.panel(s, 52.35, .07, 2.3, BRONZE, .1)
        else:
            w.panel(s, 52.4, .1, 2.2, BRONZE, .1)
            w.panel(s, 53.55, 1.5, .08, BRONZE, .1)


def shell(m):
    # The low infill in the west light well has its own surveyed roof.
    tops = [57.1, 57.1, 61.5, 61.5, 61.5, 57.1, 57.1, 57.1]
    for i, (a, b) in enumerate(edges(PLAN)):
        paint = BUFF if i in (0, 7) else SIDE
        m.quad((*a, -6.6), (*b, -6.6), (*b, tops[i]), (*a, tops[i]), paint)
    m.box(-8.83, -21.35, -1, 3.85, 9.2, 26.05, SIDE, top="aaa9a3", bottom=False)
    # Theatre stage projection above the service alley.
    m.box(-2.9, S-.55, 5.0, 23, 1.2, 11.2, SIDE, top="aaa39a")


def street_walls(m):
    n, e = m.wall((E, N), (W, N)), m.wall((E, S), (E, N))
    for w, bays, on in ((n, NORTH, LIT_NORTH), (e, EAST, LIT_EAST)):
        # wall positions run left to right as seen from the street
        at = (lambda x: E-x) if w is n else (lambda y: y-S)
        for f, (z, h) in enumerate(FLOORS):
            for b, x in enumerate(bays):
                pair(m, w, at(x), z, h, (f, b) in on)
            if f > 1:
                for b, x in enumerate(NORTH_ONE if w is n else EAST_ONE):
                    single(m, w, at(x), z, h, w is e and (f, b) in LIT_ONE)
                    if f == 2 and m.detail:
                        # small iron balconettes on the sixth floor
                        w.box(at(x), 25.25, 1.35, .55, .12, BLUE, .27)
                        w.box(at(x), 26.15, 1.35, .06, .07, BLUE, .52)
                        for j in range(5):
                            w.box(at(x)-.62+j*.31, 25.35, .05, .05, .82, BLUE, .52)
        wide = [-7.15, 7.05] if w is n else EAST
        for b, x in enumerate(wide):
            s = at(x)
            shine = b == 0 if w is n else b in (3, 6)
            if m.detail:
                w.panel(s, 7.5, 2.6, 3.85, "b79769", .025)
            pair(m, w, s, 7.6, 3.35, shine, 2.0)
            if m.detail:
                m_disc(m, w, s, 11.95, .42)
            for i in (-1, 1):
                w.panel(s+i*.68, 12.75, .92, 1.5,
                        ROOM if (w is n and b == 1 and i == 1) or (w is e and (b, i) == (4, -1))
                        else PANE, .07)
        for b, x in enumerate([-7.15, 0, 7.05] if w is n else EAST):
            arch(m, w, at(x), b == 1 if w is n else b in (2, 5))
            loggia(m, w, at(x), b == 2 if w is n else b in (1, 4), w is n and b == 1)
    for i in (-1, 0, 1):
        n.panel(E+i*1.62, 12.75, .92, 1.5, ROOM if i == 0 else PANE, .07)
    # Horizontal courses meet cleanly at the Sutter and Mason corner.
    for z, h, out, tint in ((12.45, .2, .1, STONE), (14.95, .28, .22, TERRA),
                            (15.23, .22, .42, STONE), (42.75, .3, .2, STONE)):
        band(m, z, h, out, tint)
    if m.detail:
        for w in (n, e):
            k = round(w.length/.62)
            for j in range(k):
                w.box((j+.5)*w.length/k, 14.72, .26, .2, .24, TERRA, .1)
    # Broad balcony below the centre arch, with a blank cartouche above it.
    n.box(E, 42.35, 6.1, .85, .4, STONE, .42)
    n.box(E, 43.85, 6.1, .16, .16, STONE, .76)
    if m.detail:
        for j in range(17):
            n.box(E-2.9+j*5.8/16, 42.75, .15, .13, 1.1, STONE, .76)
        for j in (-2.7, -.9, .9, 2.7):
            n.box(E+j, 41.75, .35, .6, .6, STONE, .3)
        n.box(E, 48.2, 1.1, .3, 1.3, STONE, .15)
    else:
        n.panel(E, 42.75, 6.1, 1.1, "b7a078", .7)


def m_disc(m, w, s, z, r):
    from math import cos, pi, sin
    for j in range(10):
        a, b = pi*j/5, pi*(j+1)/5
        m.tri(w.pt(s, z, .06), w.pt(s+r*cos(a), z+r*sin(a), .06),
              w.pt(s+r*cos(b), z+r*sin(b), .06), "6e5b4a")


def band(m, z, h, out, tint, west=0, south=0):
    """An L-shaped course along both street walls, with optional returns."""
    m.box((W+E+out)/2, N+out/2, z, E-W+out, out, h, tint)
    m.box(E+out/2, (S+N)/2, z, out, N-S, h, tint)
    if west:
        m.box(W-out/2, N+out/2-west/2, z, out, west+out, h, tint)
    if south:
        m.box(E+out/2-south/2, S-out/2, z, south+out, out, h, tint)


def cornice(m):
    """Red terra-cotta balcony at the twelfth floor, bracketed on both streets."""
    band(m, 49.35, .35, .3, TERRA, 2, 2)
    band(m, 49.95, .3, .86, TERRA, 2, 2)
    n, e = m.wall((E+.7, .7), (W-.7, .7)), m.wall((E+.7, S-.7), (E+.7, .7))
    for w in (n, e):
        w.box(w.length/2, 50.98, w.length, .2, .2, TERRA, 0)
        if m.detail:
            k = round(w.length/.5)
            for j in range(k):
                w.box((j+.5)*w.length/k, 50.25, .2, .14, .73, TERRA, 0)
            k = round(w.length/1.05)
            for j in range(k):
                w.box((j+.5)*w.length/k, 49.5, .3, .62, .45, "bf7b58", -.35)
        else:
            w.panel(w.length/2, 50.25, w.length, .73, "96593f", 0)


def tiles(m):
    """Steep outer tile slopes wrap a flat, hidden service deck."""
    n, e, s, w, f = .45, 11.1, -39.2, -10.95, -25.3
    a, b = -6.85, -31.9
    # Eave boards on the outer walls only. The light well has a plain parapet.
    for x0, x1, y0, y1 in ((w, e, N, n), (E, e, s, N), (f, E, s, S), (w, W, a, N), (f, FAR, s, b)):
        m.box((x0+x1)/2, (y0+y1)/2, 57.0, x1-x0, y1-y0, EAVE-57.0, "8d5740", top=False)
    m.quad((e, n, EAVE), (w, n, EAVE), (-5.3, a, CREST), (3.8, a, CREST), TILE)
    m.tri((w, n, EAVE), (w, a, EAVE), (-5.3, a, CREST), TILE)
    m.tri((e, a, EAVE), (e, n, EAVE), (3.8, a, CREST), TILE)
    m.quad((e, b, EAVE), (e, a, EAVE), (9.1, a, 58.42), (9.1, b, 58.42), TILE)
    m.tri((e, s, EAVE), (e, b, EAVE), (3.8, b, CREST), TILE)
    m.quad((f, s, EAVE), (e, s, EAVE), (3.8, b, CREST), (-18.8, b, CREST), TILE)
    m.tri((f, b, EAVE), (f, s, EAVE), (-18.8, b, CREST), TILE)
    # Plain backs of the two hipped ranges.
    m.quad((w, a, EAVE), (e, a, EAVE), (3.8, a, CREST), (-5.3, a, CREST), SIDE)
    m.quad((e, b, EAVE), (f, b, EAVE), (-18.8, b, CREST), (3.8, b, CREST), SIDE)
    deck = [(9.1, b), (9.1, a), (W, a), (W, -16.75), (-6.9, -16.75), (-6.9, -25.95),
            (FAR, -25.95), (FAR, b)]
    m.cap(deck, DECK, "b7b3a9")
    if m.detail:
        for p, q in (((e, n), (3.8, a)), ((w, n), (-5.3, a)), ((e, s), (3.8, b)),
                     ((f, s), (-18.8, b))):
            m.beam((*p, EAVE+.03), (*q, CREST+.03), .12, "a65a40", 4)
        for p, q in (((-5.3, a), (3.8, a)), ((3.8, b), (-18.8, b))):
            m.beam((*p, CREST), (*q, CREST), .13, "a65a40", 4)


def hip_house(m, x, y, w, d, base, eave, top):
    m.box(x, y, base, w, d, eave-base, SIDE, top=False, bottom=False)
    r = [(x-w/2-.2, y-d/2-.2), (x+w/2+.2, y-d/2-.2), (x+w/2+.2, y+d/2+.2),
         (x-w/2-.2, y+d/2+.2)]
    t = min(w, d)/2-.25
    if d >= w:
        k = [(x-.35, y-d/2+t), (x+.35, y-d/2+t), (x+.35, y+d/2-t), (x-.35, y+d/2-t)]
    else:
        k = [(x-w/2+t, y-.35), (x+w/2-t, y-.35), (x+w/2-t, y+.35), (x-w/2+t, y+.35)]
    m.prism(r, eave-.15, eave, "8d5740", cap=False, bottom=True)
    m.prism(r, eave, top, TILE, roof=k)


def rooftop(m):
    # Glazed top-floor room behind the Mason eave.
    e = m.wall((9.1, -31.9), (9.1, -6.85))
    e.panel(e.length/2, 58.3, e.length, 2.5, "a99c89", 0)
    step = e.length/9
    for j in range(9):
        e.panel((j+.5)*step, 58.65, step-.42, 1.65, ROOM if j in (1, 4, 5, 7) else PANE, .05)
        if m.detail:
            e.panel((j+.5)*step, 58.65, .07, 1.65, BRONZE, .08)
    e.box(e.length/2, 60.62, e.length+.3, .4, .25, "c9c0ae", 0)
    # Long ridge skylight over the same room.
    x0, x1, y0, y1, xm = 4.5, 7.8, -29.2, -9.95, 6.15
    green = glass("7d9b97")
    m.quad((x1, y0, 60.95), (x1, y1, 60.95), (xm, y1, 62.15), (xm, y0, 62.15), green)
    m.quad((x0, y1, 60.95), (x0, y0, 60.95), (xm, y0, 62.15), (xm, y1, 62.15), green)
    m.tri((x0, y0, 60.95), (x1, y0, 60.95), (xm, y0, 62.15), "9b9a92")
    m.tri((x1, y1, 60.95), (x0, y1, 60.95), (xm, y1, 62.15), "9b9a92")
    m.box(xm, (y0+y1)/2, DECK, x1-x0+.2, y1-y0+.2, .16, "9b9a92", bottom=False)
    if m.detail:
        for j in range(13):
            y = y0+(y1-y0)*j/12
            for x in (x0, x1):
                m.beam((x, y, 60.98), (xm, y, 62.18), .045, "c5cbc3", 3)
        m.beam((xm, y0, 62.18), (xm, y1, 62.18), .07, "c5cbc3", 4)
    # Elevator house and rear stair house, both with hipped tile roofs.
    hip_house(m, -7.9, -11.9, 5.7, 9.5, 57, 67.1, 69.45)
    hip_house(m, -21.75, -29.25, 6.5, 6.2, 57, 70.1, 72.35)
    if m.detail:
        w = m.wall((-5.05, -16.65), (-5.05, -7.15))
        w.panel(3.0, 62.0, 1.0, 2.1, "6d7373", .04)
        w.panel(6.6, 64.2, 1.3, 1.1, PANE, .04)
    # Plant, ducts and curbs at surveyed places.
    gray, pale = metal("a7abaa"), "c4c2ba"
    m.box(.1, -20.2, DECK, 3.5, 2.65, 3.0, gray, top="bcbfbd")
    m.box(.75, -17.35, DECK, 3.7, 2.0, 1.15, pale)
    m.box(-15.4, -27.8, DECK, 2.3, 1.7, 5.1, pale)
    m.box(-9.1, -29.8, DECK, 2.3, 1.2, 1.4, gray)
    for x, y, w, d in ((-6.6, -23.6, .3, 9), (-3.1, -23.6, .3, 9), (-4.9, -19.15, 3.8, .3),
                       (-4.9, -28.0, 3.8, .3)):
        m.box(x, y, DECK, w, d, 1.15, pale)
    m.box(2.9, -23.8, DECK, .7, 14, 1.0, gray)
    if m.detail:
        for x, y in ((-1.6, -9.0), (.2, -10.2), (-1.5, -13.4), (-.2, -25), (-6, -30.4),
                     (-12, -30.2), (.4, -29.6)):
            m.box(x, y, DECK, .9, .9, .9, gray)
        m.beam((-3.2, -13.3, 61.0), (-3.2, -26, 61.0), .16, "8f9290", 5)
        m.beam((-3.2, -15.2, 61.0), (-1.7, -13.2, 61.0), .14, "8f9290", 5)
    # Panel antennas on a rail at the light-well edge.
    for y in (-18.4, -19.7, -20.9):
        m.beam((-5.4, y, DECK), (-5.4, y, 67.6), .07, "81878a", 4)
        m.box(-5.4, y, 65.9, .32, .32, 1.9, "d2d3cf")
    # Rear flue.
    m.box(0, S-.65, 14, 3.7, 1.4, 44, SIDE, top="8c857b")
    m.box(-.2, S-.65, 58, .9, .9, 5.0, "8c857b")


def flag(m, x, y, z, length, h, tint, a=(0.8, -0.6), stripes=False):
    """A plain cloth, drawn from both sides."""
    def cloth(s0, s1, z0, z1, paint, off=0):
        p = [(x+a[0]*s+a[1]*off, y+a[1]*s-a[0]*off) for s in (s0, s1)]
        m.quad((*p[0], z0), (*p[1], z0-.12), (*p[1], z1-.12), (*p[0], z1), paint)
        m.quad((*p[1], z0-.12), (*p[0], z0), (*p[0], z1), (*p[1], z1-.12), paint)
    cloth(0, length, z, z+h, tint)
    if stripes:
        for off in (-.03, .03):
            for j in range(3):
                cloth(0, length, z+h*(1+2*j)/7, z+h*(2+2*j)/7, "eee9df", off)
            cloth(0, length*.42, z+h*.46, z+h, "2c416f", off*1.6)


def flags(m):
    pole = metal("d9d9d2")
    for y, top, tint, stars in ((-9.4, 69.95, "a93138", True), (-29.7, 68.75, "a92a32", False)):
        m.beam((6.25, y, 61.5), (6.25, y, top), .075, pole, 5)
        flag(m, 6.3, y, top-2.1, 2.7, 1.6, tint, stripes=stars)


def awning(m, a, b, out, high=6.1, low=3.0):
    """A plain sloping cloth. a and b are wall points in wall order."""
    w = m.wall(a, b)
    L = w.length
    m.quad(w.pt(0, low, out), w.pt(L, low, out), w.pt(L, high, .1), w.pt(0, high, .1), NAVY)
    m.quad(w.pt(L, low, out-.04), w.pt(0, low, out-.04), w.pt(0, high, .06),
           w.pt(L, high, .06), "1f3057")
    m.quad(w.pt(0, low-.25, out), w.pt(L, low-.25, out), w.pt(L, low, out), w.pt(0, low, out),
           "263a6b")
    m.tri(w.pt(0, low, .02), w.pt(0, low, out), w.pt(0, high, .1), "263a6b")
    m.tri(w.pt(L, low, out), w.pt(L, low, .02), w.pt(L, high, .1), "263a6b")


def shops(m):
    n, e = m.wall((E, N), (W, N)), m.wall((E, S), (E, N))
    n.panel(E, -.8, n.length, 7.3, SHOP, .02)
    e.panel(e.length/2, -6.6, e.length, 13.1, SHOP, .02)
    band(m, 6.95, .42, .28, TRIM)
    band(m, 6.15, .12, .1, TRIM)
    # Two awnings each side of the Sutter entrance and seven along Mason.
    for a, b in ((10.65, 6.65), (6.55, 2.6), (-2.55, -6.5), (-6.6, -10.5)):
        awning(m, (a, N), (b, N), 1.5)
    for j in range(7):
        awning(m, (E, -38.2+j*5.42), (E, -38.2+j*5.42+5.3), 1.65)
    # Restaurant and shop fronts, broken into separate panes.
    for x, w, tint in ((9.0, 2.0, warm("8a6a48")), (6.7, 2.0, PANE), (3.7, 1.3, PANE),
                       (-4.1, 1.5, warm("8d7450")), (-5.8, 1.5, PANE), (-7.6, 1.2, glass("2b3238")),
                       (-9.4, 1.6, PANE)):
        n.panel(E-x, .35 if w != 1.3 and w != 1.2 else -.05, w, 2.35, tint, .07)
    for j, y in enumerate(EAST):
        for i in (-1, 1):
            e.panel(y-S+i*1.12, -.75, 2.05, 3.5, warm("80705a") if (j, i) in {(6, 1), (4, -1)}
                    else PANE, .06)
        if m.detail:
            e.panel(y-S, 1.3, 4.3, .12, BRONZE, .09)
    if m.detail:
        n.panel(E-7.8, -.4, 4.6, .7, "9a6b4b", .05)
        # service doors where the sidewalk falls away along Mason
        e.panel(EAST[0]-S, -3.6, 2.4, 2.6, "80766b", .05)
        e.panel(EAST[2]-S, -2.7, 1.3, 1.8, "80766b", .05)


def oriel(m):
    """Sutter entrance: patterned surround, corbelled bay, lead dome and flag."""
    n = m.wall((E, N), (W, N))
    n.box(E, -.8, 5.0, .24, 7.9, "ab8a66", .1)
    for i in (-1, 1):
        n.box(E+i*2.3, -.6, .42, .24, 7.1, BLUE, .24)
        n.panel(E+i*1.88, -.3, .34, 6.2, "6f6459", .24)
        if m.detail:
            for j in range(13):
                n.panel(E+i*1.88, -.1+j*.47, .24, .22, "c0a47c", .26)
    n.panel(E, 5.45, 3.4, .5, "6f6459", .24)
    if m.detail:
        for j in range(9):
            n.panel(E-1.5+j*.375, 5.58, .2, .24, "c0a47c", .26)
    n.panel(E, 3.5, 3.0, 1.8, warm("d8c08e"), .25)
    n.panel(E, -.2, 3.0, 2.75, glass("2a2e31"), .25)
    if m.detail:
        for s in (-.75, 0, .75):
            n.panel(E+s, -.2, .07, 2.75, metal("a98d56"), .28)
    # Rounded cloth canopy on slim brass posts.
    prof = [(-1.55, 2.5), (-1.55, 3.1), (-1.15, 3.6), (0, 3.8), (1.15, 3.6), (1.55, 3.1), (1.55, 2.5)]
    for (a, za), (b, zb) in zip(prof, prof[1:]):
        m.quad((a, .2, za), (a, 3.1, za), (b, 3.1, zb), (b, .2, zb), NAVY)
    m.quad(*[(x, 3.1, z) for x, z in (prof[6], prof[0], prof[1], prof[5])], NAVY)
    m.quad(*[(x, 3.1, z) for x, z in (prof[5], prof[1], prof[2], prof[4])], NAVY)
    m.tri(*[(x, 3.1, z) for x, z in (prof[4], prof[2], prof[3])], NAVY)
    m.quad((-1.55, .2, 2.5), (1.55, .2, 2.5), (1.55, 3.1, 2.5), (-1.55, 3.1, 2.5), lit("e8c48c"))
    for x in (-1.45, 1.45):
        m.beam((x, 3.0, -.3), (x, 3.0, 2.5), .045, metal("b89a5c"), 5)
    m.light(0, 2.0, 2.4, 4.5, "ffc98a")

    # The bay is five sides of an octagon.
    def bay(r, d):
        return [(r, .02), (r, d*.42), (r*.46, d), (-r*.46, d), (-r, d*.42), (-r, .02)]
    m.prism(bay(.35, .4), 5.5, 6.9, BLUE, roof=bay(1.65, 1.5), cap=False)
    m.prism(bay(1.7, 1.6), 6.9, 7.12, STONE, bottom=True)
    for x in (-2.7, 2.7):
        m.box(x, .45, 6.9, 1.9, .9, .22, STONE)
        m.box(x, .84, 7.95, 1.9, .12, .14, BLUE)
        if m.detail:
            for j in range(4):
                m.box(x-.7+j*.47, .84, 7.12, .16, .08, .85, "b99b70")
            for s in (-.7, .7):
                m.box(x+s, .3, 6.0, .3, .5, .9, BLUE)
        else:
            m.box(x, .84, 7.12, 1.9, .06, .83, "96846a")
        m.column(x*1.3, .75, 7.12, .15, 2.4, "8a6d57", 6, upper=.1)
    m.prism(bay(1.72, 1.62), 7.12, 8.0, "a78d69", cap=BLUE)
    m.prism(bay(1.2, 1.3), 8.0, 11.0, "8a6d57", cap=False)
    ring = bay(1.2, 1.3)
    for i in (1, 2, 3):
        w = m.wall(ring[i], ring[i+1])
        for z, h in ((8.25, 1.55), (9.95, .8)):
            w.panel(w.length/2, z, w.length-.24, h, warm("b59a6c") if i == 2 else PANE, .04)
    m.prism(bay(1.36, 1.45), 11.0, 11.45, BLUE, bottom=True)
    prev, z0 = bay(1.28, 1.36), 11.45
    for k, z in ((.9, 12.0), (.62, 12.45), (.12, 12.75)):
        ring = [(x*k, .02+(y-.02)*(k if y > .1 else 1)) for x, y in bay(1.28, 1.36)]
        m.prism(prev, z0, z, metal("7f98a2"), roof=ring)
        prev, z0 = ring, z
    m.beam((0, .5, 12.6), (0, .5, 16.6), .05, metal("5e5a52"), 5)
    flag(m, 0, .55, 14.6, 2.5, 1.5, "a93138", (.8, .6), True)
    # Four small angled house flags, left plain.
    for x, tint in ((9.9, "d9d9d6"), (3.65, NAVY), (-3.65, NAVY), (-9.9, "d9d9d6")):
        m.beam((x, .1, 7.45), (x, 1.5, 9.0), .035, "83715a", 4)
        flag(m, x, 1.35, 7.75, .55, 1.05, tint, (.9, .43))


def quiet_walls(m):
    """Plain rear and light-well openings, judged from the room floors."""
    rear, west = m.wall((FAR, S), (E, S)), m.wall((W, N), (W, -16.75))
    court = m.wall((-6.9, -25.95), (FAR, -25.95))
    for f, (z, h) in enumerate(FLOORS):
        for b in range(9):
            if b in (6, 7):
                continue
            on = (f*5+b*3) % 13 == 0
            if (m.detail or on) and (z > 17 or b < 2):
                rear.panel(2.2+b*3.9, z, 1.2, 1.9, ROOM if on else PANE, .05)
        if z < 21:
            continue
        for b in range(4):
            on = (f*3+b*5) % 11 == 0
            if m.detail or on:
                court.panel(2.3+b*4.3, z, 1.2, 1.9, ROOM if on else PANE, .05)
        for b in range(2):
            on = (f, b) in {(3, 0), (5, 1)}
            if m.detail or on:
                west.panel(5+b*6.5, z, 1.2, 1.9, ROOM if on else PANE, .05)


def build(m):
    shell(m)
    street_walls(m)
    shops(m)
    oriel(m)
    cornice(m)
    tiles(m)
    rooftop(m)
    flags(m)
    quiet_walls(m)
