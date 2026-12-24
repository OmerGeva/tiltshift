"""149-155 Newbury Street, a brick and dark metal corner block in Back Bay.

Local +X faces Dartmouth Street and local -Y faces Newbury Street. The plan,
floor levels, setbacks and roof volumes follow the city's 3D survey model.
"""
from art import brick, glass, metal, pavement, pavers, rectangle, warm, window
from details import planter, shrub

PLACE = dict(name="149 Newbury Street", at=[-71.0782872, 42.3509899], angle=19.72,
             group="building", view=[1, -2, 9, 18.75, 57, -42], detail=62,
             replace=[[-.3, .1, 38, 20.6]])

W, E, S, N = -19.5, 18.91, -10.38, 10.6
F2, F3, F4, TERRACE, ROOF = 4.59, 8.56, 12.52, 16.48, 20.44
WALL = brick("bf9788")
PIER = brick("cba292")
REAR = brick("b48b7c")
SOLDIER = "ad8575"
DARK = metal("55524f")
TRIM = metal("454240")
FRAME = "2f3134"
PLINTH = "4b4d52"
DECK = "69727a"
PANE = [glass("5c7688"), glass("526b7c"), glass("66808f")]
LAMP = [window("8d8069"), warm("7f7768")]
SHOP = glass("4c5a61")

# Newbury bays, west to east, with x limits from the survey. "WN" puts the
# wide window first. A raised bay has a two-storey shopfront box.
SOUTH = [(-18.08, -13.28, "WN", True), (-11.95, -7.0, "NW", False),
         (-5.61, -.73, "WN", True), (.6, 5.33, "NW", True),
         (6.65, 11.6, "WN", False), (12.9, 17.67, "NW", True)]
EAST = [(-8.98, -4.13, "WN", True), (-2.54, 2.29, "NW", True),
        (3.95, 8.95, "WN", False)]

# The forecourt replaces the old parking lot surface and its driveway. The
# edges follow the lot and sidewalk lines in the city's ground plan.
FORECOURT = [(-17.96, -10.1), (-17.96, -17.05), (-17.9, -19.62), (-18.27, -20.81), (-8.61, -20.7),
             (-8.94, -20.16), (-9.2, -17.19), (4.14, -16.86), (15.69, -16.91), (15.66, -16.18),
             (20.47, -16.15), (20.42, -9.0), (20.24, 10.6), (18.7, 10.6), (18.7, -10.1)]


def pane(i, floor, side):
    """The same scattered rooms are occupied at both levels of detail."""
    k = (i*7 + floor*11 + side*5 + i*floor*3) % 17
    return LAMP[k % 2] if k in (2, 9, 13) else PANE[k % 3]


def sash(m, w, s, z, width, h, tint, out, split=.64):
    """One pane with a slim frame, an offset mullion and two transoms."""
    w.panel(s, z, width, h, tint, out)
    if not m.detail:
        return
    f = out + .045
    w.panel(s+width*(split-.5), z, .085, h, FRAME, f)
    w.panel(s, z+h*.2, width, .08, FRAME, f+.015)
    w.panel(s, z+h*.86, width, .08, FRAME, f+.015)


def pair(a, b, order):
    """Centres and widths of the wide and narrow openings in one bay."""
    span = b-a
    wide, thin = span*.51, span*.29
    if order == "WN":
        return [(a+.1+wide/2, wide, .64), (b-.28-thin/2, thin, .5)]
    return [(a+.28+thin/2, thin, .5), (b-.1-wide/2, wide, .36)]


def street(m, w, bays, side):
    for i, (a, b, order, raised) in enumerate(bays):
        mid, span = (a+b)/2, b-a
        windows = pair(a, b, order)
        # Dark metal lines the full bay. Raised bays keep a brick mullion.
        w.panel(mid, .3 if not raised else F3-.1, span, 15.72-(.3 if not raised else F3-.1), DARK, .03)
        if raised:
            (c, u, _), (d, v, _) = windows
            left, right = (c+u/2, d-v/2)
            brick_at = left+.18 if order == "WN" else right-.18
            w.panel(brick_at, F3+.1, .36, 7.06, PIER, .07)
        for floor, z in ((3, F3+.42), (4, F4+.28)):
            for j, (s, width, split) in enumerate(windows):
                sash(m, w, s, z, width, 2.72, pane(i*2+j, floor, side), .09, split)
        if raised:
            # Shopfront box: fascia, glazed upper sales floor and deep canopy.
            w.box(mid, F2-.45, span, 1.14, .9, TRIM)
            w.box(mid, F2+.45, span-.16, .98, 2.82, DARK, top=False)
            w.box(mid, F2+3.27, span+.12, 1.3, .74, TRIM)
            for j in range(3):
                s = a+span*(j+.5)/3
                w.panel(s, F2+.55, span/3-.2, 2.6, pane(i*3+j, 2, side), .53)
                if m.detail:
                    w.panel(s, F2+2.5, span/3-.2, .07, FRAME, .575)
            w.panel(mid, .3, span, F2-.75, DARK, .03)
        else:
            for j, (s, width, split) in enumerate(windows):
                sash(m, w, s, F2+.7, width, 2.75, pane(i*2+j, 2, side), .09, split)
            w.box(mid, F2-.45, span, .34, .72, TRIM)
        # Street level is a run of tall shop panes. One pane per bay stays lit.
        for j in range(4):
            s = a+span*(j+.5)/4
            on = j == (i*3+side) % 4
            w.panel(s, .34, span/4-.13, 3.5, warm("a08f74") if on else SHOP, .1)
        if m.detail:
            w.panel(mid, 2.86, span, .09, FRAME, .15)
            # Projecting soldier course over the opening.
            w.box(mid, 15.72, span+.3, .26, .22, SOLDIER)
            for z in (F4-.42, F3+3.14):
                w.panel(mid, z, span, .035, FRAME, .062)
            if not raised:
                # A pair of glazed entrance doors.
                s = windows[0][0]
                for d in (-.52, .52):
                    w.panel(s+d, .34, .08, 2.55, "777975", .17)
                w.panel(s, .34, .07, 2.55, FRAME, .17)


def piers(m, w, bays, length):
    edges = [0] + [p for a, b, *_ in bays for p in (a, b)] + [length]
    for a, b in zip(edges[::2], edges[1::2]):
        w.box((a+b)/2, .5, b-a, .36, 15.2, PIER, top=False)
        w.box((a+b)/2, -.4, b-a+.02, .46, .95, PLINTH)
        if m.detail:
            w.box((a+b)/2, F2-.2, b-a, .42, .16, SOLDIER)
    w.box(length/2, 15.7, length, .36, .62, PIER, top=False)


def penthouse_windows(m, w, spots, side, z=TERRACE+.75, h=2.25):
    for i, (s, width) in enumerate(spots):
        w.panel(s, z-.2, width+.42, h+.4, TRIM, .04)
        # The corner room wraps from Newbury to Dartmouth Street.
        corner = (side, i) in ((2, 3), (3, 0))
        w.panel(s, z, width, h, LAMP[1] if corner else pane(i, 5, side), .09)
        if m.detail:
            w.panel(s, z, .075, h, FRAME, .135)
            w.panel(s, z+h*.74, width, .07, FRAME, .15)


def crown(m, ring, z, inset=.32):
    """A dark coping around a lower roof deck, so the parapet has depth."""
    xs, ys = [p[0] for p in ring], [p[1] for p in ring]
    cx, cy = (min(xs)+max(xs))/2, (min(ys)+max(ys))/2
    inner = [(x+(inset if x < cx else -inset), y+(inset if y < cy else -inset)) for x, y in ring]
    for i in range(len(ring)):
        j = (i+1) % len(ring)
        m.quad((*ring[i], z), (*ring[j], z), (*inner[j], z), (*inner[i], z), TRIM)
        m.quad((*inner[j], z-.4), (*inner[i], z-.4), (*inner[i], z), (*inner[j], z), DARK)
    m.cap(inner, z-.4, DECK)


def build(m):
    with m.drape():
        m.prism(FORECOURT, .07, .245, "b9b5ad", pavement("d2cec5"))
        if m.detail:
            # Darker paving panels in front of alternate bays.
            for x in (-9.5, 3.0, 15.0):
                m.cap(rectangle(x, -13.0, 4.7, 2.4), .262, "b4b1aa")

    # Four brick storeys. The core sits behind the projecting street piers.
    core = [(W, S+.18), (E-.18, S+.18), (E-.18, N), (W, N)]
    m.prism(core, -.5, TERRACE, WALL, cap=False)
    south = m.wall((W, S+.18), (E, S+.18))
    east = m.wall((E-.18, S), (E-.18, N))
    sb = [(a-W, b-W, *r) for a, b, *r in SOUTH]
    eb = [(a-S, b-S, *r) for a, b, *r in EAST]
    street(m, south, sb, 0)
    street(m, east, eb, 1)
    piers(m, south, sb, south.length)
    piers(m, east, eb, east.length)

    # Office entrance canopy on Dartmouth Street, from the survey.
    m.box(19.55, 5.6, 8.0, 1.5, 3.0, .56, TRIM)

    # Metal cornice above the brick, then the terrace behind it.
    m.box((W+E+.45)/2, S-.02, TERRACE-.2, E-W+.45, .9, .55, TRIM)
    m.box(E-.02, (S+N+.43)/2, TERRACE-.2, .9, N-S-.43, .55, TRIM)
    m.cap(rectangle((W+5.5)/2, (S+.43-6.8)/2, 5.5-W, -6.8-S-.43), TERRACE, pavers("c9c5bb"))
    m.cap([(5.5, S+.43), (E-.47, S+.43), (E-.47, N), (11.34, N), (11.34, 10.08), (17.5, 10.08),
           (17.5, -9.0), (5.5, -9.0)], TERRACE, DECK)

    # Fifth floor. The east end comes forward and the rest sits back.
    ring = [(W, -6.83), (5.5, -6.83), (5.5, -9.0), (17.5, -9.0), (17.5, 10.08),
            (11.34, 10.08), (11.34, N), (W, N)]
    m.prism(ring, TERRACE, ROOF, DARK, cap=False)
    crown(m, ring, ROOF)
    front = m.wall((5.5, -9.0), (17.5, -9.0))
    side = m.wall((17.5, -9.0), (17.5, 10.08))
    back = m.wall((W, -6.83), (5.5, -6.83))
    penthouse_windows(m, front, [(1.75, 2.1), (4.75, 1.3), (7.75, 1.3), (10.72, 2.5)], 2)
    penthouse_windows(m, side, [(1.3, 2.5), (4.25, 1.3), (7.55, 1.3), (10.05, 2.1),
                                (13.6, 2.1), (16.4, 1.3)], 3)
    penthouse_windows(m, back, [(a-W+d, u) for a, b, order, _ in SOUTH[:4]
                                for d, u in ([(1.3, 2.1), (3.75, 1.3)] if order == "WN"
                                             else [(1.05, 1.3), (3.45, 2.1)])], 4)
    for w in (front, side, back):
        w.box(w.length/2, ROOF-.62, w.length+.1, .2, .16, TRIM)

    # Alley elevation. No permitted photo shows it, so it is plain.
    rear = m.wall((E-.18, N), (W, N))
    for i in range(8):
        s = 2.45+i*4.77
        for floor, z in ((2, F2+.8), (3, F3+.8), (4, F4+.8)):
            rear.panel(s, z, 2.1, 2.35, pane(i, floor, 5), .06)
            if m.detail:
                rear.panel(s, z, .08, 2.35, FRAME, .1)
                rear.box(s, z-.18, 2.3, .2, .16, SOLDIER)
        if i in (2, 5):
            rear.panel(s, .1, 2.7, 3.1, DARK, .06)

    # Roof enclosure, stair and lift volumes, with surveyed plans and tops.
    a, b, c, d, t = -18.68, -1.55, -3.98, 7.74, .3
    floor, top = ROOF-.4, 22.88
    m.box((a+b)/2, c+t/2, floor, b-a, t, top-floor, DARK, bottom=False)
    m.box((a+b)/2, d-t/2, floor, b-a, t, top-floor, DARK, bottom=False)
    for x in (a+t/2, b-t/2):
        m.box(x, (c+d)/2, floor, t, d-c-2*t, top-floor, DARK, bottom=False)
    m.prism([(-19.17, 2.17), (-16.48, 2.17), (-16.1, 3.56), (-16.1, 10.26), (-19.17, 10.26)],
            floor, 23.8, metal("515357"), cap=DECK)
    m.box(13.61, 5.52, floor, 2.4, 3.42, 21.66-floor, DARK, top=DECK, bottom=False)

    # Rooftop plant: one long air handler and three rows of condensers.
    m.box(-10.6, -1.35, floor+.25, 10.4, 2.5, 1.75, "d5d8d6")
    for i in range(3):
        for j in range(3):
            m.box(-11.7+i*2.55, 2.0+j*1.7, floor+.2, 1.95, 1.15, 1.25, "ccd0cf")
    if m.detail:
        for i in range(3):
            m.column(-13.9+i*3.3, -1.35, floor+2.0, .8, .16, "8a9091", 10)
            for j in range(3):
                m.column(-11.7+i*2.55, 2.0+j*1.7, floor+1.45, .42, .1, "777d7f", 8)
        m.column(8.4, 5.6, floor, .24, .7, "c6cac9", 8)
        # Terrace planting and flower pots beside the street piers.
        for i in range(8):
            shrub(m, -18.3+i*1.15, -8.95+(i % 2)*.45, TERRACE, .42, "5f7f4d", 7)
        for x in (-8.8, -5.7, -2.6):
            planter(m, x, -8.4, TERRACE, .55, "5a5c5d")
        for x in (3.0, 4.1):
            shrub(m, x, -8.7, TERRACE, .42, "5f7f4d", 7)
        for x in (-12.6, -6.3, 6.0, 12.25):
            planter(m, x, S-.85, .24, .5, "4a4744", "6b8a4e")
