"""Old Federal Reserve Bank Building, 400 Sansome Street. Metres. See source.json.

Local +X runs from Sansome toward Battery Street, +Y toward Commercial Street.
Zero is 4.6 m in the laser survey's vertical datum.
"""
from art import ashlar, brick, glass, lit, metal, rectangle, standing_seam, warm

PLACE = dict(name="Old Federal Reserve Bank Building", at=[-122.4007622, 37.7943138],
             angle=9.194, group="building", detail=70,
             view=[-8, -1, 19, 18.45, 52, 78],
             replace=[[0, -1, 73, 33]])

STONE = ashlar("dcd7ca")
TRIM = "e9e4d8"
SHADE = "bfbbb0"
BRICK = brick("c1bbb0")
PANE = glass("3b4a54")
ROOM = warm("6b6357")
SPANDREL = metal("5f6a64")
BRONZE = metal("76603f")
COPPER = standing_seam("94aa98")
SEAM = metal("80988a")
DECK = "aeaca5"

W, E, S, N = -36.4, 27.5, -19.5, 16.9      # street walls
CW, CE, CN = -19.4, 9.8, 4.5               # light court
MID = -1.35                                # axis of both short fronts
D = .55                                    # depth of the giant orders
FLOOR, ORDER, CORNICE = 2.2, 15.3, 18.8
UPPER, FRIEZE, COURT, ATTIC = 22.2, 35.6, 38.2, 43.4
EAVE, ROOF = 43.9, 47.5


def occupied(face, bay, floor):
    return (bay*7+floor*5+face*3+bay*floor) % 11 < 3


def pane(m, w, s, z, width, h, on, out=.05, split=2):
    """Each room has its own pane, the same at both levels of detail."""
    w.panel(s, z, width, h, ROOM if on else PANE, out)
    if m.detail:
        for k in range(1, split):
            w.panel(s-width/2+width*k/split, z, .09, h, SPANDREL, out+.03)
        if h > 2.8:
            w.panel(s, z+h*.68, width, .09, SPANDREL, out+.03)


def pier(w, a, b, z, top, paint=STONE):
    """Front and two reveals, standing D in front of the recessed wall."""
    m = w.model
    s, n = (a+b)/2, b-a
    w.panel(s, z, n, top-z, paint, D)
    for t, u, v in ((a, 0, D), (b, D, 0)):
        m.quad(w.pt(t, z, u), w.pt(t, z, v), w.pt(t, top, v), w.pt(t, top, u), paint)


def colonnade(m, w, openings, width, z, top, cap):
    """Leave the openings between flat pilasters. w is the recessed wall."""
    edges = [0]
    for s in openings:
        edges += [s-width/2, s+width/2]
    edges.append(w.length)
    for a, b in zip(edges[::2], edges[1::2]):
        pier(w, a, b, z, top)
        if m.detail and cap:
            for s in ([(a+b)/2] if b-a < 2.4 else [a+.8, b-.8]):
                w.box(s, top-1.05, 1.62, .2, .85, TRIM, D+.1)
                w.box(s, top-.2, 1.85, .34, .2, TRIM, D+.17)
                w.box(s, z, 1.75, .16, .3, TRIM, D+.08)


def band(m, walls, z, h, out, paint=TRIM):
    """Projecting course. Long walls own the corners."""
    for w, own in walls:
        w.box(w.length/2, z, w.length+(2*out if own else 0), out, h, paint, out/2)


def eagle(m, x, y, z):
    if not m.detail:
        m.column(x, y, z, .62, 1.6, SHADE, 5, .3)
        return
    m.box(x, y, z, 1.1, 1.3, .22, TRIM)
    m.beam((x+.1, y, z+.2), (x-.1, y, z+1.25), .36, TRIM, 6, .33)
    m.beam((x-.1, y, z+1.2), (x-.25, y, z+1.62), .25, TRIM, 6, .15)
    m.beam((x-.25, y, z+1.5), (x-.55, y, z+1.4), .1, SHADE, 4, .02)
    for k in (-1, 1):
        m.beam((x+.12, y+.28*k, z+1.3), (x+.3, y+.72*k, z+.35), .24, TRIM, 4, .08)


def column(m, x, y, z, h, ionic):
    n = 14 if m.detail else 7
    m.column(x, y, z, .92, h, TRIM, n, .76, cap=False)
    if not m.detail:
        return
    m.column(x, y, z, 1.12, .35, TRIM, n)
    m.box(x, y, z+h-.22, 1.95, 2.05, .22, TRIM)
    if ionic:
        for k in (-1, 1):       # volutes read as short rolls beside the neck
            m.beam((x-.92, y+.86*k, z+h-.58), (x+.92, y+.86*k, z+h-.58), .4, TRIM, 8)
            for q in (-1, 1):
                m.column(x, y, z+h-.95, .8, .3, TRIM, n)
                m.beam((x+.9*q, y+.86*k, z+h-.58), (x+.95*q, y+.86*k, z+h-.58), .4, SHADE, 8, .02)
    else:
        m.column(x, y, z+h-.6, .8, .38, TRIM, n, 1)


def fronts(m, d):
    """Street walls at depth d: south, east, two north wings, west."""
    w, e, s, n = W+d, E-d, S+d, N-d
    return [m.wall((w, s), (e, s)), m.wall((e, s), (e, n)), m.wall((e, n), (CE, n)),
            m.wall((CW, n), (w, n)), m.wall((w, n), (w, s))]


def layout(face, w, d):
    """Bay centres and opening width along a front, measured from its start."""
    if face == 0:                          # 11 open bays between end pavilions
        return [-28.2+47.5*(k+.5)/11-W-d for k in range(11)], 2.5
    if face in (1, 4):
        ys = [MID+3.97*(k-3) for k in range(7)]
        return ([y-S-d for y in ys] if face == 1 else [N-d-y for y in ys[::-1]]), 2.35
    c = (E+CE)/2 if face == 2 else (CW+W)/2
    start = E-d if face == 2 else CW
    return [start-c+4.05*(k-1) for k in range(3)], 2.3


def lower_temple(m):
    m.prism(rectangle((W+E)/2, (S+N)/2, E-W+.5, N-S+.5), -3, FLOOR, STONE, TRIM)
    core = [(W+D, S+D), (E-D, S+D), (E-D, N-D), (W+D, N-D)]
    m.sides(core, FLOOR, core, ORDER, STONE)
    for face, w in enumerate(fronts(m, D)):
        bays, width = layout(face, w, D)
        colonnade(m, w, bays, width, FLOOR, ORDER, True)
        for k, s in enumerate(bays):
            if face == 4 and 0 < k < 6:    # tall lobby glazing above bronze doors
                pane(m, w, s, FLOOR+3.1, width, 5.6, True, split=3)
                w.panel(s, FLOOR, width, 3.1, BRONZE, .05)
                if m.detail:
                    w.panel(s, FLOOR+.1, width*.6, 2.4, ROOM, .08)
            else:
                pane(m, w, s, FLOOR+.9, width, 3.5, occupied(face, k, 0))
                pane(m, w, s, FLOOR+5.1, width, 3.4, occupied(face, k, 1))
                w.panel(s, FLOOR+4.4, width, .7, SPANDREL, .07)
            pane(m, w, s, 12, width, 2.4, occupied(face, k, 2))
            if m.detail:
                w.box(s, 11.05, width, .3, .28, TRIM, .15)
        if face == 0:
            for q, s in enumerate((4, w.length-4)):
                for k, z in enumerate((3.1, 7.4, 12)):
                    pane(m, w, s, z, 1.9, 2.5, occupied(5, q, k), D+.05)
    m.sides(rect(), ORDER, rect(), UPPER, STONE)
    m.cap([(W, S), (E, S), (E, N), (W, N)], UPPER, STONE)
    ring = [(w, i in (0, 2)) for i, w in enumerate(m.walls(rect()))]
    band(m, ring, CORNICE-.75, .75, .85)
    if m.detail:
        band(m, ring, CORNICE-1.15, .4, .4, SHADE)
        band(m, ring, ORDER+.95, .2, .16)
        band(m, ring, UPPER-.62, .42, .1, SHADE)
        band(m, ring, UPPER-.2, .2, .2)


def rect():
    return [(W, S), (E, S), (E, N), (W, N)]


def low_attic(m):
    for face, w in enumerate(fronts(m, 0)):
        bays, _ = layout(face, w, 0)
        more = [4.55, w.length-4.55] if face == 0 else []
        for k, s in enumerate(bays+more):
            pane(m, w, s, 19.25, 1.7, 1.9, occupied(face+1, k, 3))


def upper_temple(m):
    core = [(W+D, S+D), (E-D, S+D), (E-D, N-D), (CE, N-D), (CE, CN), (CW, CN),
            (CW, N-D), (W+D, N-D)]
    m.sides(core, UPPER, core, FRIEZE, STONE)
    full = [(W, S), (E, S), (E, N), (CE, N), (CE, CN), (CW, CN), (CW, N), (W, N)]
    m.prism(full, FRIEZE, COURT, STONE, DECK)
    for face, w in enumerate(fronts(m, D)):
        bays, width = layout(face, w, D)
        colonnade(m, w, bays, width, UPPER, FRIEZE, True)
        for k, s in enumerate(bays):
            for j in range(3):
                z = UPPER+.15+4.4*j
                pane(m, w, s, z, width, 3.05, occupied(face, k, j+4))
                if j < 2:
                    w.panel(s, z+3.05, width, 1.35, SPANDREL, .07)
                    if m.detail:
                        w.box(s, z+3.55, width, .12, .1, TRIM, .12)
        if face == 0:
            for q, s in enumerate((4, w.length-4)):
                for j in range(3):
                    pane(m, w, s, UPPER+.6+4.4*j, 1.9, 2.5, occupied(6, q, j), D+.05)
    street = [(w, i in (0, 2, 3)) for i, w in enumerate(fronts(m, 0))]
    band(m, street, COURT-.4, .8, .8)
    if m.detail:
        band(m, street, COURT-.8, .4, .38, SHADE)
        band(m, street, FRIEZE+.8, .18, .14)


def attic(m):
    ring = [(W, S), (E, S), (E, N), (CE, N), (CE, -6.1), (CW, -6.1), (CW, N), (W, N)]
    m.prism(ring, COURT, ATTIC, STONE, DECK)
    for face, w in enumerate(fronts(m, 0)):
        bays, _ = layout(face, w, 0)
        for k, s in enumerate(bays+([4.55, w.length-4.55] if face == 0 else [])):
            pane(m, w, s, 39.45, 1.55, 2.3, occupied(face+2, k, 7))
        w.box(w.length/2, ATTIC, w.length-(.6 if face in (1, 4) else 0), .3, .22, TRIM, -.15)
        if m.detail:                       # upright anthemia screen the eaves
            n = round(w.length/1.3)
            for k in range(n):
                s = w.length*(k+.5)/n
                a, b = w.pt(s-.42, ATTIC+.22, -.14), w.pt(s+.42, ATTIC+.22, -.14)
                c, d = w.pt(s+.3, ATTIC+.72, -.14), w.pt(s-.3, ATTIC+.72, -.14)
                m.quad(a, b, c, d, TRIM)
                m.quad(b, a, d, c, SHADE)


def light_court(m):
    m.prism([(CW, CN), (CE, CN), (CE, N), (CW, N)], UPPER, 22.8, BRICK, "bdb29e")
    infill = m.wall((CE, N-D), (CW, N-D))  # later grey brick front on Commercial Street
    infill.panel(infill.length/2, FLOOR, infill.length, ORDER-FLOOR, BRICK, D)
    skin = m.wall((CE, N), (CW, N))
    skin.panel(skin.length/2, CORNICE, skin.length, UPPER-.7-CORNICE, BRICK, .03)
    for k in range(7):
        s = skin.length*(k+.5)/7
        for j, (z, h) in enumerate(((3.1, 3.5), (7.3, 3.4), (12, 2.4), (19.25, 2))):
            pane(m, skin, s, z, 2, h, occupied(3, k, j), .07)
    for face, (a, b) in enumerate((((CW, CN), (CW, N-D)), ((CE, N-D), (CE, CN)))):
        w = m.wall(a, b)
        for k in range(3):
            for j, z in enumerate((23.3, 27.7, 32.1, 39.45)):
                pane(m, w, w.length*(k+.5)/3, z, 1.8, 2.3, occupied(face+4, k, j))
    w = m.wall((CE, CN), (CW, CN))
    for k in range(7):
        for j in range(3):
            pane(m, w, w.length*(k+.5)/7, 23.3+4.4*j, 2, 2.4, occupied(1, k, j+2))
    w.box(w.length/2, COURT, w.length, .35, .45, TRIM, -.18)
    back = m.wall((CE, -6.1), (CW, -6.1))
    for k in range(7):
        pane(m, back, back.length*(k+.5)/7, 39.45, 1.6, 2.1, occupied(2, k, 5))
    if m.detail:
        m.box(-2, 10.2, 22.8, 15, 1.5, .55, "8b8980")
        for x in (-12.5, -4, 4.5):
            m.box(x, -.8, COURT, 6, 3, .12, "9a8579")


def copper_roof(m):
    a, b, c, d = -35.8, -31.2, -24.6, CW
    e, f, g, h = CE, 14.7, 21.6, 26.9
    s, t, q, r, n = -18.9, -14, -6.1, 11.2, 16.3
    # Dark gap below the eaves, then truncated hips around the U.
    for x, x2, y2 in ((a, d, n), (e, h, n)):
        m.quad((x2, y2, ATTIC), (x, y2, ATTIC), (x, y2, EAVE), (x2, y2, EAVE), SHADE)
    for p, u in (((a, s), (h, s)), ((h, s), (h, n)), ((a, n), (a, s)),
                 ((d, q), (d, n)), ((e, n), (e, q))):
        m.quad((*p, ATTIC), (*u, ATTIC), (*u, EAVE), (*p, EAVE), SHADE)
    slopes = [((a, s), (h, s), (g, t), (b, t)), ((h, s), (h, n), (g, r), (g, t)),
              ((h, n), (e, n), (f, r), (g, r)), ((e, n), (e, q), (f, q), (f, r)),
              ((d, n), (a, n), (b, r), (c, r)), ((a, n), (a, s), (b, t), (b, r)),
              ((d, q), (d, n), (c, r), (c, q))]
    for i, j, k, l in slopes:
        m.quad((*i, EAVE), (*j, EAVE), (*k, ROOF), (*l, ROOF), COPPER)
        if m.detail:
            m.beam((*l, ROOF), (*k, ROOF), .12, SEAM, 4)
            m.beam((*j, EAVE), (*k, ROOF), .1, SEAM, 4)
    m.cap([(b, t), (g, t), (g, r), (f, r), (f, q), (c, q), (c, r), (b, r)], ROOF, DECK)
    m.quad((e, q, ATTIC), (d, q, ATTIC), (d, q, ROOF), (e, q, ROOF), BRICK)
    m.tri((d, q, EAVE), (c, q, ROOF), (d, q, ROOF), BRICK)
    m.tri((f, q, ROOF), (e, q, EAVE), (e, q, ROOF), BRICK)
    # The brick penthouse interrupts the copper above Sacramento Street.
    m.box(15.4, -13.2, ATTIC, 10.2, 11, 4.7, BRICK, top=DECK, bottom=False)
    m.box(-28, -8.8, ROOF, 3.6, 3, 1.7, metal("9ba19d"), bottom=False)
    if m.detail:
        for x, y, u, v, z in ((-11, -10, 5, 2.4, 1), (-2.5, -10.2, 4, 2.4, 1.3),
                              (18.1, 5, 2, 3, 1), (-28, 5.5, 2.4, 3, 1)):
            m.box(x, y, ROOF, u, v, z, metal("a3a7a2"), bottom=False)
        for x in (-16.5, 5.5):
            m.column(x, -10, ROOF, .7, 1.2, metal("8c928e"), 10)
        path = [(20.6, t), (g, t), (g, r), (f, r), (f, q), (c, q), (c, r), (b, r), (b, t), (10.2, t)]
        for p, u in zip(path, path[1:]):     # railing stops at the penthouse
            m.wire((*p, ROOF+1.05), (*u, ROOF+1.05), .025, metal("a9b3ab"))
    m.beam((a+.1, MID, EAVE), (a+.1, MID, 57.6), .1, metal("d7d9d5"), 5, .05)


def sansome_portico(m):
    x, y0, y1 = -38.4, MID-15.2, MID+15.2
    m.box((-39.7+W)/2, MID, -3, 39.7+W, 30.4, FLOOR+3, STONE, top=TRIM, bottom=False)
    n = 13 if m.detail else 4
    for k in range(n):                     # broad granite stair to Sansome Street
        step = 4.4/n
        m.box(-39.7-step*(k+.5), MID, -3, step, 27.4, 5.05-1.75*(k+1)/n, TRIM, bottom=False)
    for k in range(8):
        y = MID+3.97*(k-3.5)
        column(m, x, y, FLOOR, ORDER-FLOOR, True)
        eagle(m, x-.1, y, CORNICE+.25)
    m.box((W-39.35)/2, MID, ORDER, 39.35+W, 30, CORNICE-ORDER-.6, STONE, bottom=True)
    m.box((W-39.9)/2, MID, CORNICE-.6, 39.9+W, 31.1, .85, TRIM)
    if m.detail:
        w = m.wall((-39.35, MID+15), (-39.35, MID-15))
        w.box(15, ORDER+.95, 30, .16, .2, TRIM, .08)
        w.box(15, CORNICE-1, 30.4, .34, .4, SHADE, .17)
    for y in (y0-.1, y1+.1):               # lamp standards beside the end columns
        m.box(-41.4, y, -3, 3.4, 1.9, FLOOR+3, STONE, top=TRIM, bottom=False)
        if m.detail:
            m.box(-41.4, y, FLOOR, 1.2, 1.2, .8, metal("465c52"))
            m.column(-41.4, y, FLOOR+.8, .32, 2.3, metal("465c52"), 8, .22)
            m.column(-41.4, y, FLOOR+3.1, .3, .25, metal("465c52"), 8, .75)
            for u, v in ((-.5, 0), (.5, 0), (0, -.5), (0, .5)):
                m.ellipsoid(-41.4+u, y+v, FLOOR+3.65, .27, .27, .3, lit("ffe0ae"), 6, 4)
        m.light(-41.4, y, FLOOR+3.8, 8, "ffd39a")
    for k in (-2, 0, 2):
        m.light(-37.4, MID+3.97*k, FLOOR+3, 7, "ffc987")


def battery_portico(m):
    """Later concrete porch. Plan and terrace are measured, supports estimated."""
    x = (E+37)/2
    d = 37-E
    m.box(x, MID, -3, d, 32, 3.9, "cbc7bd", bottom=False)
    for k in range(8):
        y = MID+3.97*(k-3.5)
        column(m, 35.6, y, .9, 14.2, False)
    m.box(x, MID, 15.1, d, 32, 2.5, STONE, top=DECK)
    for a, b, u, v in ((36.8, MID, .4, 32), (x-.2, MID+15.8, d-.4, .4), (x-.2, MID-15.8, d-.4, .4)):
        m.box(a, b, 17.6, u, v, 1.1, TRIM, bottom=False)
    if m.detail:
        w = m.wall((37, MID-16), (37, MID+16))
        w.box(16, 17.2, 32, .3, .35, TRIM, .15)
        for k in range(3):
            m.box(37.2+.35*k, MID, -3, .5, 24, 3.7-.25*k, TRIM, bottom=False)
    for k in (-2, 0, 2):
        m.light(33, MID+3.97*k, 4, 8, "ffc987")


def build(m):
    lower_temple(m)
    low_attic(m)
    upper_temple(m)
    attic(m)
    light_court(m)
    copper_roof(m)
    sansome_portico(m)
    battery_portico(m)
