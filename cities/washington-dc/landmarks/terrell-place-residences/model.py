"""An iron-fronted corner office block carrying five newer floors and a glass stair.

+X runs east along E Street, +Y north along 7th Street. The outline follows
the District's roof survey. Bay widths and storey heights are estimates.
"""
from art import brick, circle, glass, metal, rectangle, silvered, warm, window

PLACE = dict(
    name="Terrell Place Residences",
    at=[-77.0216328, 38.8963596],
    angle=0,
    group="building",
    detail=62,
    replace=[[0, 0, 4, 4]],
    view=[-1, 0, 16, 19.2, 56, 38],
)

W, S, E, N = -12.1, -11.15, 6.9, 11.7   # tower walls, inside the cornice
LINK, FRONT = 12.86, -9.5               # east party line, entrance front
ROOF = 33.3

IRON = "d8cfba"      # painted iron and stone of the old front
CAST = "ddd2c1"      # the paler floors above
SHADE = "b3a893"
BUFF = brick("c9b594")
SASH = "3b3431"
BRONZE = "4d3f39"
GREEN = "71836f"
PANE = glass("43535c")
STEEL = metal("b4b8b8")
MEMBRANE = "cdc5b4"

PIER = .78
MULLION = .32
# (sill, head) of the recessed windows on the two street fronts
OLD = [(5.95, 8.75), (9.45, 12.1)]
ATTIC = (13.75, 15.15)
NEW = [(16.75, 18.95), (19.9, 22.05), (23.0, 25.15), (26.1, 28.25)]
TOP = (29.65, 31.4)


def occupied(a, b, c, share=17):
    """The same scattered rooms are lit at both scales."""
    n = (a*7919 + b*10473 + c*12997 + 5) * 2654435761 & 0xffffffff
    return ((n >> 15) ^ n) % 100 < share


def layout(length, groups):
    """Pier centres and window centres for a front of single and triple bays."""
    lights = sum(groups)
    w = (length - PIER*(len(groups)+1) - MULLION*sum(g-1 for g in groups))/lights
    s, piers, panes, bars = PIER/2, [PIER/2], [], []
    for g in groups:
        x = s + PIER/2
        for i in range(g):
            panes.append(x + w/2)
            x += w
            if i < g-1:
                bars.append(x + MULLION/2)
                x += MULLION
        s = x + PIER/2
        piers.append(s)
    return w, piers, panes, bars


def moulding(m, profile, tint, back=None):
    """Sweep (projection, height) round both streets and return on the east.

    `back` is the north end of the east return. The survey leaves half a
    metre for the overhang on that side.
    """
    back = S+1.1 if back is None else back

    def path(o):
        e = min(o, .48)
        return [(W-o, N), (W-o, S-o), (E+e, S-o), (E+e, back)]

    for (o, z), (p, t) in zip(profile, profile[1:]):
        a, b = path(o), path(p)
        for i in range(3):
            m.quad((*a[i], z), (*a[i+1], z), (*b[i+1], t), (*b[i], t), tint)
    # Close the two cut ends, visible above the lower neighbours.
    for i, flip in ((0, False), (3, True)):
        pts = [(*path(o)[i], z) for o, z in profile]
        if flip:
            pts.reverse()
        for j in range(1, len(pts)-1):
            m.tri(pts[0], pts[j+1], pts[j], tint)


def street(m, wall, groups, side):
    w, piers, panes, bars = layout(wall.length, groups)
    mid = wall.length/2

    def band(z, top, tint, out=-.1):
        wall.box(mid, z, wall.length-.1, .4, top-z, tint, out-.2)

    # Lintels and sills, set back between the full-height piers.
    for z, top, tint in ((4.55, 5.95, IRON), (8.75, 9.45, IRON), (12.1, 13.75, IRON),
                         (15.15, 16.75, IRON), (18.95, 19.9, CAST), (22.05, 23.0, CAST),
                         (25.15, 26.1, CAST), (28.25, 29.65, CAST), (31.4, 33.1, CAST)):
        band(z, top, tint)
    ends = (0, len(piers)-1)
    for i, s in enumerate(piers):
        corner = i == (ends[1] if side else ends[0])
        if corner:
            continue        # one square corner pier serves both streets
        wall.box(s, 4.55, PIER, .46, 11.2, IRON, -.23)
        wall.box(s, 15.75, PIER, .46, 17.35, CAST, -.23)
    for s in bars:
        wall.box(s, ATTIC[0], MULLION, .3, ATTIC[1]-ATTIC[0], IRON, -.27)
        wall.box(s, NEW[0][0], MULLION, .3, TOP[1]-NEW[0][0], CAST, -.27)
        for z, top in OLD:
            if m.detail:
                m.column(*wall.xy(s, -.2), z, .13, top-z, GREEN, 6, cap=False)
                wall.box(s, top-.5, .34, .34, .2, GREEN, -.2)
            else:
                wall.box(s, z, .24, .28, top-z, GREEN, -.22)

    # Rooms. Dark glass is one sheet behind the frame, set in build().
    for f, (z, top) in enumerate(OLD+[ATTIC]+NEW+[TOP]):
        for j, s in enumerate(panes):
            if occupied(f+3*side, j, side+2):
                wall.panel(s, z, w, top-z, window("66696a" if f < 3 else "5c676d"), -.385)
            if not m.detail:
                continue
            h = top-z
            wall.panel(s, z+h*.5, w, .09, SASH, -.36)
            for t in (-1, 1):
                wall.panel(s+t*(w/2-.045), z, .09, h, SASH, -.365)
            if f < 2:
                # Curved iron brackets soften the heads of the old windows.
                for t in (-1, 1):
                    a, b = s+t*w/2, s+t*(w/2-.36)
                    tri = [wall.pt(a, top-.45, -.2), wall.pt(a, top, -.2), wall.pt(b, top, -.2)]
                    m.tri(*(tri if t < 0 else tri[::-1]), GREEN)
                wall.panel(s, top-.13, w, .13, GREEN, -.33)

    # Dark metal shopfronts with patterned transoms under a pale fascia.
    for i, s in enumerate(piers):
        wall.box(s, -1.2, PIER, .34, 5.75, BRONZE, -.19)
    for s in bars:
        wall.box(s, .3, .2, .24, 4.1, BRONZE, -.25)
    wall.box(mid, -1.2, wall.length-.1, .28, 1.75, BRONZE, -.24)
    wall.box(mid, 3.12, wall.length-.1, .24, .2, BRONZE, -.24)
    for j, s in enumerate(panes):
        if occupied(j, side+5, 4, 40):
            wall.panel(s, .55, w, 2.57, warm("67594c"), -.385)
        wall.panel(s, 3.32, w, 1.23, "a6aaa0", -.385)
        if m.detail:
            for t in (-.25, 0, .25):
                wall.panel(s+t*w, 3.36, .05, 1.1, "6d716b", -.37)
            for t in (.3, .65):
                wall.panel(s, 3.32+t*1.23, w, .05, "6d716b", -.365)

    if not m.detail:
        return
    for i, s in enumerate(piers):
        # Capitals below the main cornice, then carved blocks at the attic.
        wall.box(s, 11.75, PIER+.16, .16, .3, IRON, .06)
        wall.box(s, 5.95, PIER+.12, .12, .3, IRON, .04)
        wall.box(s, 12.32, .36, .14, .42, SHADE, .05)
        wall.panel(s, 14.0, .4, .8, SHADE, .02)
        wall.box(s, 15.98, PIER+.05, .5, .86, IRON, .1)
        wall.box(s, 33.55, .5, .5, .36, CAST, .3)
    # Pierced panels over the shops and a balustrade over the attic.
    for a, b in zip(piers, piers[1:]):
        n = max(2, round((b-a-PIER)/.95))
        for i in range(n):
            x = a+PIER/2+(b-a-PIER)*(i+.5)/n
            wall.panel(x, 5.3, (b-a-PIER)/n-.2, .34, SHADE, .02)
        n = max(3, round((b-a-PIER)/.42))
        for i in range(n):
            x = a+PIER/2+(b-a-PIER)*(i+.5)/n
            wall.box(x, 16.12, .17, .16, .44, IRON, .12, top=False)


def punched(m, wall, columns, floors, w, seed, h=1.9):
    """Plain windows in the buff brick, with stone lintels and sills."""
    for f in floors:
        z = 6.2 + (f-2)*3.32
        for j, s in enumerate(columns):
            on = occupied(f, j, seed)
            wall.panel(s, z, w, h, window("66696a") if on else PANE, .03)
            if m.detail:
                wall.panel(s, z+h, w+.3, .22, "d8cfba", .04)
                wall.box(s, z-.16, w+.3, .16, .16, "d8cfba", .06)
                wall.panel(s, z+h*.48, w, .09, SASH, .05)
                for t in (-1, 1):
                    wall.panel(s+t*(w/2-.04), z, .08, h, SASH, .05)


def tower(m):
    # One dark glass sheet behind each street frame.
    gw, gs = W+.4, S+.4
    west, south = m.wall((gw, N), (gw, gs)), m.wall((gw, gs), (E, gs))
    for w in (west, south):
        w.panel(w.length/2, 0, w.length, 32.6, PANE, 0)
    street(m, m.wall((W, N), (W, S)), (3, 3, 1, 3, 3), 1)
    street(m, m.wall((W, S), (E, S)), (1, 3, 1, 3, 1), 0)
    c = PIER/2
    m.box(W+c-.02, S+c-.02, -1.2, PIER+.04, PIER+.04, 5.75, BRONZE)
    m.box(W+c-.02, S+c-.02, 4.55, PIER+.04, PIER+.04, 11.2, IRON)
    m.box(W+c-.02, S+c-.02, 15.75, PIER+.04, PIER+.04, 17.35, CAST)

    # The stone corner turns onto the east side, then buff brick takes over.
    turn = S+1.05
    m.wall((E, S), (E, turn)).panel(.525, -1.2, 1.05, 34.82, CAST, 0)
    east = m.wall((E, turn), (E, N))
    east.panel(east.length/2, -1.2, east.length, 34.82, BUFF, 0)
    north = m.wall((E, N), (W, N))
    north.panel(north.length/2, -1.2, north.length, 34.82, BUFF, 0)
    punched(m, east, (1.5, 4.1, 6.7, 9.3), range(3, 10), 1.25, 5)
    punched(m, east, (19.4,), range(3, 10), 1.25, 6)
    punched(m, north, (2.6, 6.2, 9.8, 13.4, 17.0), range(6, 10), 1.3, 8)

    # Shop fascia, dentilled main cornice, attic cornice, upper band, crown.
    moulding(m, [(0, 4.5), (.22, 4.62), (.22, 4.8), (.46, 5.02), (.46, 5.16), (.05, 5.2)], IRON)
    moulding(m, [(0, 12.75), (.18, 12.85), (.3, 13.05), (.78, 13.22), (.84, 13.5), (0, 13.68)], IRON)
    moulding(m, [(0, 15.3), (.15, 15.45), (.42, 15.62), (.42, 15.84), (0, 15.94)], IRON)
    moulding(m, [(0, 28.8), (.13, 28.9), (.3, 29.1), (.3, 29.26), (0, 29.34)], CAST, N)
    moulding(m, [(0, 32.35), (.12, 32.5), (.2, 32.78), (.62, 33.05), (.68, 33.38), (0, 33.6)], CAST, N)
    # Balustrade rails between the pedestals.
    for a, b in (((W, N), (W, S)), ((W, S), (E, S))):
        w = m.wall(a, b)
        w.box(w.length/2, 16.56, w.length, .3, .16, IRON, .12)
        if not m.detail:
            w.box(w.length/2, 15.94, w.length, .1, .62, SHADE, .1)
    if m.detail:
        for a, b in (((W, N), (W, S)), ((W, S), (E, S))):
            w = m.wall(a, b)
            n = round(w.length/.62)
            for i in range(n):
                w.box(w.length*(i+.5)/n, 12.93, .2, .3, .17, IRON, .3)

    # Parapet and the membrane roof behind it.
    outer = [(W, S), (E, S), (E, N), (W, N)]
    inner = [(W+.42, S+.42), (E-.36, S+.42), (E-.36, N-.36), (W+.42, N-.36)]
    m.cap(outer, 33.62, CAST, holes=[inner])
    m.sides(inner[::-1], ROOF, inner[::-1], 33.62, SHADE)
    m.cap(inner, ROOF, MEMBRANE)


def well(m, x, y, w, d, top, floor, tint="cfc9bb"):
    """An open plant enclosure: solid screens round a sunken equipment deck."""
    a, b = rectangle(x, y, w, d), rectangle(x, y, w-.44, d-.44)
    m.sides(a, ROOF, a, top, tint)
    m.cap(a, top, "dedad0", holes=[b])
    m.sides(b[::-1], floor, b[::-1], top, "9c988e")
    m.cap(b, floor, "a7a69e")


def fan(m, x, y, z, w=.72, h=.7):
    m.box(x, y, z, w, w, h, "a9adab", bottom=False)
    m.cap(circle(x, y, w*.38, 8), z+h+.02, "4b5051")


def roof(m):
    well(m, -2.6, 3.65, 6.9, 7.1, 36.3, 35.1)
    well(m, -2.6, -3.1, 6.9, 6.0, 36.3, 34.4)
    well(m, 3.45, 3.65, 5.0, 6.2, 36.0, 34.2)
    m.box(-4.1, -3.1, 34.4, 1.5, 3.7, 1.5, "e8dfc4", bottom=False)
    m.box(3.5, 3.9, 34.2, 2.4, 2.4, 1.3, "8f9592", bottom=False)
    m.box(2.0, 9.2, ROOF, 2.6, 1.1, 1.1, "aeb2af", bottom=False)
    if not m.detail:
        return
    for x in (2.95, 4.05):
        for y in (3.35, 4.45):
            m.cap(circle(x, y, .43, 8), 35.52, "3f4546")
    for i in range(4):
        for j in range(4):
            fan(m, -5.0+1.6*i, 1.2+1.45*j, 35.1)
    for x, y in ((-1.9, -4.7), (-.5, -4.7), (-.5, -2.9), (-1.9, -1.6)):
        fan(m, x, y, 34.4)
    m.box(4.6, 9.3, ROOF, 1.4, .8, .8, "bcbfba", bottom=False)
    for x, y in ((-8.3, -1.2), (-7.2, -.2), (-7.4, -2.3), (-2.8, -8.2), (3.3, -1.7),
                 (4.6, -.5), (-3.6, 8.7), (-1.6, 8.5)):
        m.column(x, y, ROOF, .22, .75, "e2dfd5", 6)


def stair(m):
    """The recessed glass stair, its low entrance and the light wells."""
    y0, y1, split, crown = .4, 7.1, 8.35, 36.5
    # Metal-clad link, two storeys of entrance in front, a low court behind.
    link = [(E, y0), (LINK, y0), (LINK, y1), (E, y1)]
    m.prism(link, 0, 33.5, STEEL, MEMBRANE)
    m.box((E+LINK)/2, (y1+N)/2, 0, LINK-E, N-y1, 5, "8d8272", bottom=False)
    front = [(E, FRONT), (LINK, FRONT), (LINK, y0), (E, y0)]
    m.prism(front, -1.2, 7.6, STEEL, "75604c")

    # Clear floors rise past the roof into a translucent green screen.
    glassy = [(split, y0-.35), (LINK, y0-.35), (LINK, 4.1), (split, 4.1)]
    m.prism(glassy, 7.6, 32.9, silvered("7e9aa3"), cap=False)
    m.prism(glassy, 32.9, crown, "a9c4b8", "e6e8e4")
    a = m.wall(*glassy[:2])
    b = m.wall(*glassy[1:3])
    for f in range(8):
        z = 7.6+f*3.16
        for w, near in ((a, True), (b, False)):
            w.panel(w.length/2, z, w.length, .34, "d2d7d5", .03)
            if near and f in (1, 4, 6):
                w.panel(.8 if f != 4 else 2.35, z+.34, 1.4, 1.9, window("71868c"), .025)
            if m.detail:
                w.panel(w.length/2, z+2.3, w.length, .1, "c4cac8", .04)
    a.panel(3.2, 7.6, .16, crown-7.6, "cfd5d3", .05)
    if m.detail:
        for x in (.8, 1.6, 2.4, 3.9):
            a.panel(x, 32.9, .06, crown-32.9, "8fae9f", .03)
        for z in range(9, 33, 3):
            m.wall((E, y0), (split, y0)).panel(.72, z, 1.45, .05, "8f9494", .02)
        for x in (9.4, 10.6, 11.8):
            m.box(x, 2.6, crown, .5, .5, .12, "b9cdd2", bottom=False)

    # Entrance: travertine pylon, green doors, pale stone screen, steel canopy.
    f = m.wall((E, FRONT), (LINK, FRONT))
    f.box(1.0, -1.2, 1.9, .5, 6.9, "d9cdb6", .18)
    f.panel(3.75, 4.9, 3.3, 2.1, PANE, .04)
    f.panel(3.15, 0, 2.3, 3.7, warm("6e6a58"), .04)
    f.panel(5.15, 0, 1.3, 3.0, "2f6355", .05)
    if m.detail:
        for z in (.1, .69, 1.28, 1.87, 2.46):
            f.panel(5.15, z, 1.12, .47, "e3c5ae", .08)
        for x in (2.05, 3.15, 4.25):
            f.panel(x, 0, .11, 3.7, "2f6355", .07)
        f.panel(3.15, 2.65, 2.3, .11, "2f6355", .08)
        f.panel(3.75, 5.9, 3.3, .1, STEEL, .06)
    m.box(10.58, (FRONT-13.02)/2, 3.85, 3.28, FRONT+13.02, .62, metal("aaa9a4"))
    # The surveyed pavement stops at the canopy line, so carry it to the door.
    m.box(10.58, (FRONT-13.05)/2, -.6, 3.34, FRONT+13.05, .74, "d3cdc6", bottom=False)
    m.light(10.58, -11.3, .9, 2.3, "ffc48a")


def build(m):
    tower(m)
    roof(m)
    stair(m)
