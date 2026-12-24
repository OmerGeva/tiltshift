"""343 Sansome Street. Local metres, +X towards Sansome, +Y towards Sacramento.

Three joined volumes: the brown Moderne building (1908, raised 1929), the pale
granite tower (1989-90) and its low wing on Leidesdorff. See source.json.
"""
from art import brick, ashlar, glass, leaf, lit, masonry, metal, pavers, warm, window

# Survey footprint, simplified to its corners.
SITE = [(-29.73, -20.42), (-7.0, -20.36), (-7.0, -19.14), (30.12, -19.14),
        (30.12, -1.5), (30.83, -1.5), (30.83, 19.47), (-29.73, 19.2)]
PLACE = dict(name="343 Sansome Street", at=[-122.4017369, 37.7937135], angle=9.108,
             group="building", view=[2, 0, 34, 17.9, 40, 222], detail=54, replace=[SITE])

# Plan lines
W, M, E = -28.55, -8.2, 30.0        # Leidesdorff wall, tower/wing joint, Sansome wall
S, J, N = -19.15, -1.7, 18.45       # Halleck wall, old/new joint, Sacramento wall
# Levels
BASE, PITCH = 10.75, 3.98           # top of the two-storey base, storey height
WING, WINGTOP = 26.5, 28.0
OLD, OLDTOP = 55.0, 55.9
ROOF, TOP = 62.15, 62.55
SHOULDER, LEDGE = 43.6, 51.0

GRANITE = ashlar("d6d2c7")
PALE = masonry("dedbd1")
BROWN = brick("ae9580")
PIER = brick("b9a08a")
TILE = masonry("cfbd9b")
TRIM = masonry("d8c9aa")
COPPER = metal("5f8069")
GREEN = masonry("75877c")
PANES = ("3f5560", "465d68", "394e59")


def occupied(face, floor, bay):
    """The same scattered rooms at both levels of detail."""
    k = (face*7919 + floor*3571 + bay*1297 + floor*bay*613) % 101
    return k < 19


def pane(face, floor, bay):
    if occupied(face, floor, bay):
        return window(PANES[(floor+bay) % 3])
    return glass(PANES[(floor*2+bay+face) % 3])


def oriel(m, w, s, face, bay, z, floors, first):
    """A three-sided bay. One granite shaft carries a band of glass per floor."""
    half, inner, out = 1.42, .82, .72
    top = z + floors*PITCH - .55
    low = [w.xy(s-half), w.xy(s-inner, out), w.xy(s+inner, out), w.xy(s+half)]
    for a, b in zip(low, low[1:]):
        m.quad((*a, z+.12), (*b, z+.12), (*b, top), (*a, top), PALE)
    m.quad(*[(*p, top) for p in low], PALE)
    m.quad(*[(*p, z+.12) for p in low[::-1]], PALE)
    for f in range(floors):
        tint = pane(face, first+f, bay)
        a = z + f*PITCH + .52
        for u, v in zip(low, low[1:]):
            side = m.wall(u, v)
            side.panel(side.length/2, a, side.length-.16, 2.2, tint, .05)


def granite_front(m, w, face, columns, z, floors, first=0, flat_top=False):
    """Alternate flat windows with projecting bays, flat at both corners."""
    step = w.length/columns
    n = floors-flat_top
    for i in range(columns):
        s = step*(i+.5)
        if i % 2:
            oriel(m, w, s, face, i, z, n, first)
        for f in range(n if i % 2 else 0, floors):
            a = z + f*PITCH + .62
            w.panel(s, a, 1.5, 2.0, pane(face, first+f, i), .05)
            if m.detail:
                w.panel(s, a, .09, 2.0, metal("51615c"), .08)
                w.panel(s, a-.14, 1.72, .14, PALE, .12)
    if m.detail:
        for f in range(1, floors):
            w.panel(w.length/2, z+f*PITCH-.05, w.length, .07, "bfbbb0", .02)


def granite_base(m, w, face, columns, shops, entry=None):
    """Green stone portals, a low row of windows and a belt course."""
    m_ = w.length/2
    w.box(m_, -.5, w.length, .16, 1.15, GREEN, .08)
    w.box(m_, BASE-.52, w.length, .34, .42, GREEN, .17)
    step = w.length/shops
    for i in range(shops):
        s = step*(i+.5)
        wide = min(step*.62, 4.4)
        w.box(s, .1, wide+1.1, .24, 5.65, GREEN, .12)
        w.panel(s, .4, wide, 4.6, glass("30414a"), .29)
        if i == entry:
            w.panel(s, .4, 1.9, 2.7, warm("ffd59b"), .33)
        if m.detail:
            for t in (-.25, .25):
                w.panel(s+wide*t, .4, .1, 4.6, metal("59685f"), .36)
            w.panel(s, 3.35, wide, .13, metal("59685f"), .37)
            if i:
                w.box(step*i, 3.0, .28, .26, 1.0, lit("ffc885"), .16)
    for i in range(columns):
        w.panel(w.length*(i+.5)/columns, 7.0, 1.5, 2.05, pane(face, 1, i+3), .05)
        if m.detail:
            w.panel(w.length*(i+.5)/columns, 7.0, .09, 2.05, metal("51615c"), .08)


def attic(m, w, count):
    """The small square openings below the copper eaves."""
    step = (w.length-2.6)/count
    for i in range(count):
        w.panel(1.3+step*(i+.5), 59.35, step*.56, 1.35, glass("3c4c52"), .05)
    w.box(w.length/2, 58.5, w.length, .3, .3, PALE, .15)


def rim(m, outer, inner, z, top, deck, tint, inside):
    """An eaves ring: outer fascia, soffit, upper face and inner parapet."""
    m.sides(outer, z, outer, top, tint)
    m.cap(outer, top, tint, [inner])
    foot = [(x+(.35 if x < 10 else -.35), y+(.35 if y < 8 else -.35)) for x, y in inner]
    m.sides(foot[::-1], deck, inner[::-1], top, inside)    # canted, so it shades cleanly
    m.quad(*[(*p, z) for p in outer[::-1]], tint)


def rect(a, b, c, d):
    return [(a, b), (c, b), (c, d), (a, d)]


def tower(m):
    east, north = m.wall((E, J), (E, N)), m.wall((E, N), (M, N))
    west = m.wall((M, N), (M, J))
    for w, z in ((east, -2), (north, -2), (west, WING)):
        w.panel(w.length/2, z, w.length, 61.6-z, GRANITE, 0)
    # The plain party wall above the older roof and its lower corner.
    south = m.wall((M, J), (E, J))
    south.panel(south.length/2, OLD, south.length, 61.6-OLD, GRANITE, 0)
    south.panel(south.length-1.65, SHOULDER, 3.3, OLD-SHOULDER, GRANITE, 0)
    granite_front(m, east, 1, 5, BASE, 12, 2)
    granite_front(m, north, 2, 11, BASE, 12, 2)
    granite_front(m, west, 3, 5, BASE+4*PITCH, 8, 6)
    granite_base(m, east, 1, 6, 2)
    granite_base(m, north, 2, 13, 5, entry=2)
    for w, n in ((east, 10), (north, 20), (west, 10)):
        attic(m, w, n)
    m.cap(rect(M+.7, J+.3, E-.6, N-.6), ROOF, "8e8579")
    rim(m, rect(-9.3, J-.25, 31.1, 19.5), rect(M+.7, J+.3, E-.6, N-.6),
        61.55, TOP, ROOF, COPPER, PALE)
    if m.detail:
        for w in (east, north, west):
            w.box(w.length/2, 61.12, w.length, .42, .43, COPPER, .21)


def wing(m):
    north, west = m.wall((M, N), (W, N)), m.wall((W, N), (W, S))
    south = m.wall((W, S), (M, S))
    for face, w, columns, shops in ((4, north, 5, 3), (5, west, 11, 5), (6, south, 5, 2)):
        w.panel(w.length/2, -2, w.length, 27.3+2, GRANITE, 0)
        granite_front(m, w, face, columns, BASE, 4, 2, flat_top=True)
        granite_base(m, w, face, columns, shops)
    m.cap(rect(-28.1, S+.45, M, N-.45), WING, "85807a")
    # Copper eaves on three sides, open where the taller parts begin.
    u = [(M, 19.5), (-29.8, 19.5), (-29.8, -20.4), (M, -20.4),
         (M, S+.45), (-28.1, S+.45), (-28.1, N-.45), (M, N-.45)]
    m.prism(u, 27.2, WINGTOP, COPPER, bottom=True)
    inner = m.wall((-28.1, S+.45), (-28.1, N-.45))
    inner.panel(inner.length/2, WING, inner.length, .75, PALE, 0)
    m.box(-16.75, -.4, WING, 8.5, 10.5, 3.05, metal("b9bab4"), top="c6c5bd")
    if m.detail:
        m.box(-23.4, -3.4, WING, 1.8, 3.6, .8, metal("8d9696"))
        m.box(-23.2, 2.3, WING, 1.3, 1.3, .6, metal("9aa3a2"))


def old_building(m):
    full = rect(M, S, E, J)
    notch = [(M, S), (26.5, S), (26.5, -16.05), (E, -16.05), (E, -3.4),
             (26.7, -3.4), (26.7, J), (M, J)]
    upper = [(M, -16.05), (E, -16.05), (E, -3.4), (26.7, -3.4), (26.7, J), (M, J)]
    east, south = m.wall((E, S), (E, J)), m.wall((M, S), (E, S))
    west = m.wall((M, J), (M, S))

    def shell(ring, z, top, skip=()):
        for i, w in enumerate(m.walls(ring)):
            if i not in skip:
                w.panel(w.length/2, z, w.length, top-z, BROWN, 0)
    shell(full, -2, WING, (2, 3))
    shell(full, WING, SHOULDER, (2,))
    m.cap(full, SHOULDER, TRIM)
    shell(notch, SHOULDER, LEDGE, (6,))
    m.cap(notch, LEDGE, TRIM)
    inner = [(M+.5, -15.55), (28.8, -15.55), (28.8, -3.9), (26.2, -3.9), (26.2, J), (M+.5, J)]
    shell(upper, LEDGE, OLDTOP, (4,))
    m.cap(upper, OLDTOP, TRIM, [inner])
    m.sides(inner[::-1], OLD, inner[::-1], OLDTOP, BROWN)
    m.cap(inner, OLD, "8b857b")

    # Sansome: six columns, with four rising between piers through the crown.
    bays = [1.75, 4.85, 7.45, 10.0, 12.6, 15.7]
    for i, s in enumerate(bays):
        for f in range(8 if i in (0, 5) else 11):
            z = 11.25 + f*3.99
            w = 1.42 if f < 8 else 1.2
            east.panel(s, z, w, 2.3, pane(7, f+2, i), .05)
            if f >= 8:
                east.panel(s, z-1.45, 1.35, 1.2, TRIM, .07)
            if m.detail:
                east.panel(s, z-.17, w+.3, .17, TRIM, .13)
                east.panel(s, z+1.12, w, .08, metal("4c4338"), .08)
    for s in (3.35, 6.15, 8.72, 11.3, 14.0):
        east.box(s, 39.2, .72, .34, 17.3, PIER, .17, top=TRIM)
        if m.detail:
            east.box(s, 56.5, .46, .3, .38, TRIM, .1)
            east.box(s, 11.2, .5, .12, 28, PIER, .06)
    for s in (.35, 17.1):
        east.box(s, 11, .66, .22, 33.2, PIER, .11, top=TRIM)

    # Halleck: a deeper run of the same windows and shallow brick piers.
    n = 11
    step = south.length/n
    for i in range(n):
        s = step*(i+.5)
        for f in range(-1, 8 if i == n-1 else 10):
            z = 11.25 + f*3.99
            south.panel(s, z, 1.42, 2.3, pane(8, f+2, i), .05)
            if m.detail:
                south.panel(s, z-.17, 1.7, .17, TRIM, .12)
        south.panel(s, .5, 2.2, 4.6, glass("36454c"), .05)
        if i and i < n-1:
            south.box(step*i, 11, .56, .2, 40.6, PIER, .1, top=TRIM)
    crown = m.wall((M, -16.05), (E, -16.05))
    for i in range(1, n):
        crown.box(step*i, LEDGE, .6, .24, 5.3, PIER, .12, top=TRIM)
    for i in range(5):
        for f in range(4, 10):
            west.panel(west.length*(i+.5)/5, 11.25+f*3.99, 1.4, 2.25, pane(9, f+2, i), .05)

    portal(m, east)


def portal(m, w):
    """Terra-cotta base, with a deep entry and fluted piers. No lettering."""
    mid = w.length/2
    w.panel(mid, 0, w.length, 10.3, TILE, .06)
    w.box(mid, 10.3, w.length, .42, .5, TRIM, .21)
    w.box(mid, 0, w.length, .2, .75, "c5c0b4", .1)
    for s in (mid-5.45, mid+5.45):
        w.panel(s, .75, 3.1, 3.55, glass("30393c"), .14)
        for d in (-.86, .86):
            w.panel(s+d, 6.0, 1.15, 2.05, pane(7, 1, round(s+d)), .1)
            if m.detail:
                w.box(s+d, 5.78, 1.5, .28, .2, TRIM, .14)
        if m.detail:
            for d in (-.6, .6):
                w.panel(s+d, .75, .09, 3.55, metal("4a4034"), .18)
    # The surround stands forward so the doors read as a recess.
    for s in (mid-2.55, mid+2.55):
        w.box(s, 0, .95, .5, 8.3, TRIM, .25)
    w.box(mid, 6.95, 4.2, .4, 1.35, TRIM, .2)
    w.box(mid, 8.3, 6.0, .56, .42, TRIM, .28)
    w.panel(mid, .1, 4.15, 6.85, masonry("80694d"), .09)
    w.panel(mid, .1, 2.6, 4.7, glass("33302a"), .13)
    for d in (-1.02, 1.02):
        w.box(mid+d, 2.7, .3, .2, 1.6, lit("ffb562"), .24)
    if m.detail:
        w.box(mid, 7.9, .75, .7, 1.45, TRIM, .35)
        for s in (.42, mid-2.55, mid+2.55, w.length-.42):
            at = .5 if abs(s-mid) < 3 else .06
            for d in (-.24, 0, .24):
                w.box(s+d, .8, .12, .12, 6.8, TILE if at > .1 else TRIM, at+.06)
            w.box(s, 7.6, .9, .2, .7, TRIM, at+.1)
        for i in range(24):
            w.panel(w.length*(i+.5)/24, 9.55, .42, .5, "b69d72", .1)
        m.light(*w.xy(mid, 1.6), .3, 3.2, "ffbf84")


def rooftop(m):
    m.box(4.25, 2.1, OLD-.1, 21.5, 15.5, 65.1-OLD+.1, metal("aaa79e"), top="bcb9b0", bottom=False)
    m.box(3.5, 3.85, 65.1, 7, 10, 1.35, metal("c4c5c0"), top="c9c9c3")
    m.box(11.1, 2.1, 65.1, 7.2, 14.9, .14, "ecebe5", bottom=False)
    for y in (5.0, 7.7):
        m.box(-3.6, y, 65.1, 2.5, 2.3, 1.0, metal("8f9696"))
        if m.detail:
            m.column(-3.6, y, 66.1, .85, .25, metal("4f5a5d"), 12)
    if m.detail:
        m.box(-3.7, 0, 65.1, 3.4, 4.2, .75, metal("9da3a1"))
        for z in (57.2, 59.0, 60.8):
            for w in m.walls(rect(-6.5, -5.65, 15, 9.85)):
                w.panel(w.length/2, z, w.length, .1, "918f88", .05)
    # Public terrace: pale paving with a simple planted border.
    m.box(21.6, -9.7, OLD, 13.2, 10.6, .12, pavers("c9bfae"), bottom=False)
    for x, y, w, d in ((21.6, -14.4, 12.6, .9), (21.6, -5.1, 9.0, .9),
                       (27.6, -9.8, .9, 6.4), (18.7, -9.8, .9, 4.6), (24.4, -9.8, .9, 4.6)):
        m.box(x, y, OLD+.12, w, d, .5, "a99e8c", bottom=False)
        m.box(x, y, OLD+.62, w-.2, d-.2, .62, leaf("5f7850"), bottom=False)
    if m.detail:
        m.box(6.5, -10.5, OLD, 5.5, 2.2, .8, metal("979d9b"), bottom=False)


def build(m):
    old_building(m)
    wing(m)
    tower(m)
    rooftop(m)
