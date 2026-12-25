"""136 Lawrence Street, a three-storey patterned brick corner at Willoughby.

+X faces Lawrence Street and +Y faces Willoughby Street. Plan and roof height
follow the municipal footprint survey. Facade spacing is judged by eye.
"""
from art import brick, glass, lit, metal, window

PLACE = dict(name="136 Lawrence Street", at=[-73.9864851, 40.6920614], angle=-2.1,
             group="building", view=[1, 1, 5.5, 20.15, 50, -120], detail=46,
             replace=[[0, 0, 5, 5]])

E, W, N, S = 8.14, -9.08, 7.16, -7.72   # party faces sit 4 cm inside the lot
NOTCH = (-6.37, -1.60)
DECK, LEDGE, SHOP = 10.59, 10.94, 3.45  # surveyed roof, parapet, upper wall base
CUT = 1.7                               # corner doorway, ground floor only

TAN = brick("a88768")
DARK = brick("80604c")
RED = brick("8a4a3b")
GREY = "a7a298"                         # painted south bay
STONE = "cbbfa9"
FRAME = metal("3a3d40")
IRON = metal("33302f")
ROOF = "cfccc3"
PANES = ("46545e", "3d4a54", "505e67")


def pane(key, occupied):
    return window("8b8878") if occupied else glass(PANES[key % 3])


def sash(m, wall, s, z, key, occupied, w=1.02, h=1.86):
    """A double-hung sash with a cast sill and a soldier-course head."""
    if m.detail:
        wall.panel(s, z-.07, w+.16, h+.14, FRAME, .03)
        wall.panel(s, z, w, h, pane(key, occupied), .06)
        wall.panel(s, z+h*.5-.03, w, .07, FRAME, .085)
        wall.box(s, z-.19, w+.3, .2, .12, STONE, .06)
        wall.panel(s, z+h+.07, w+.3, .24, DARK, .025)
    else:
        wall.panel(s, z, w, h, pane(key, occupied), .06)


def studio(m, wall, s, z, key, occupied):
    """Wide grouped window: two broad lights between narrow side lights."""
    wall.panel(s, z-.07, 3.9, 2.0, FRAME, .03)
    for i, (at, w) in enumerate(((-1.62, .5), (-.66, 1.24), (.66, 1.24), (1.62, .5))):
        lamp = occupied and i == 1
        if m.detail:
            wall.panel(s+at, z, w, 1.3, pane(key+i, lamp), .06)
            wall.panel(s+at, z+1.38, w, .48, pane(key+i+1, False), .06)
        elif lamp:
            wall.panel(s+at, z, w, 1.3, pane(key, True), .09)
    if not m.detail:
        wall.panel(s, z, 3.74, 1.86, glass(PANES[1]), .06)
    wall.box(s, z-.19, 4.1, .2, .12, STONE, .06)


def frieze(m, wall, a, b, z, h, tint=DARK):
    """A framed panel of alternating basket-weave blocks."""
    mid, w = (a+b)/2, b-a
    wall.panel(mid, z, w, h, tint, .025)
    if m.detail:
        n = max(2, round(w/.46))
        for i in range(0, n, 2):
            wall.panel(a+w*(i+.5)/n, z+.07, w/n-.05, h-.14, TAN, .045)


def shopfront(m, wall, a, b, n, lamps, base=RED, sill=.72, top=2.95):
    step = (b-a)/n
    wall.panel((a+b)/2, 0, b-a, sill, base, .05)
    wall.panel((a+b)/2, sill, b-a, top-sill, FRAME, .03)
    for i in range(n):
        wall.panel(a+(i+.5)*step, sill+.07, step-.12, top-sill-.14,
                   pane(i, i in lamps), .07)


def awning(m, a, b, c, d, paints, n):
    """Cloth from the wall edge A-B to the front edge C-D, with a valance."""
    def mix(p, q, t):
        return tuple(u+(v-u)*t for u, v in zip(p, q))
    if not m.detail:
        n, paints = 1, paints[-1:]
    for i in range(n):
        t, u = i/n, (i+1)/n
        p, q, r, s = mix(a, b, t), mix(a, b, u), mix(c, d, u), mix(c, d, t)
        tint = paints[i % len(paints)]
        m.quad(s, r, q, p, tint)
        m.quad(p, q, r, s, tint)
        low = [(x, y, z-.2) for x, y, z in (s, r)]
        m.quad(low[0], low[1], r, s, tint)


def box_awning(m, wall, a, b, tint):
    awning(m, wall.pt(a, 3.4, .06), wall.pt(b, 3.4, .06),
           wall.pt(a, 2.75, 1.0), wall.pt(b, 2.75, 1.0), (tint,), 1)
    for s, flip in ((a, False), (b, True)):
        tri = [wall.pt(s, 3.4, .06), wall.pt(s, 2.55, 1.0), wall.pt(s, 2.75, 1.0)]
        tri = [wall.pt(s, 3.4, .06), wall.pt(s, 2.55, .06), tri[1], tri[2]]
        m.quad(*(tri[::-1] if flip else tri), tint)


def lawrence(m, wall):
    top = wall.length
    # Painted south bay with grouped windows, then the entry to the flats.
    wall.panel(2.45, SHOP, 4.6, 5.95, GREY, .012)
    for floor, z in enumerate((4.86, 7.74)):
        studio(m, wall, 2.45, z, floor, floor == 1)
        for i, s in enumerate((6.35, 8.05, 11.35, 13.25)):
            sash(m, wall, s, z, floor*5+i*3, (floor, i) in ((0, 3), (1, 1)))
    for a, b in ((.5, 4.4), (5.7, 8.7), (10.7, 13.9)):
        frieze(m, wall, a, b, 9.86, .4)
    frieze(m, wall, 5.2, top-.12, 3.72, .56)
    wall.box(top/2, 4.4, top, .12, .13, STONE, .05)
    wall.box(4.95, 0, .36, .16, 9.75, TAN, .06)

    for i, s in enumerate((1.45, 3.45)):       # one shuttered shop, one glazed
        if i:
            shopfront(m, wall, 2.55, 4.6, 2, (), base=GREY, sill=.4)
        else:
            wall.panel(s, 0, 2.0, 2.9, metal("8d9190"), .05)
            if m.detail:
                for j in range(1, 9):
                    wall.panel(s, j*.32, 2.0, .05, metal("70757a"), .07)
    wall.panel(5.85, 0, 1.0, 2.35, metal("29282b"), .06)
    box_awning(m, wall, .3, 4.72, "2f6651")
    box_awning(m, wall, 5.22, 6.42, "813249")


def willoughby(m, wall):
    for floor, z in enumerate((4.86, 7.74)):
        for i, s in enumerate((1.95, 3.7, 5.4, 7.35, 10.25, 12.1, 13.8, 15.5)):
            sash(m, wall, s, z, floor*7+i*2, (floor, i) in ((0, 5), (1, 2)))
        # The fire-escape door sits between the two middle windows.
        wall.panel(8.8, z-.3, .92, 2.3, glass("39434b"), .06)
        if m.detail:
            wall.panel(8.8, z+.85, .92, .08, FRAME, .085)
    for a, b in ((1.2, 6.1), (6.65, 10.95), (11.4, 16.25)):
        frieze(m, wall, a, b, 9.86, .4)
    frieze(m, wall, .12, wall.length-.25, 3.72, .56)
    wall.box(wall.length/2, 4.4, wall.length, .12, .13, STONE, .05)

    shopfront(m, wall, 6.4, 10.8, 3, (1,))
    shopfront(m, wall, 11.25, 16.7, 4, (2,), base=DARK, sill=.5)
    wall.box(11.55, 3.02, 10.7, .24, .5, metal("4a5357"), .12)

    # Two-level iron fire escape and drop ladder.
    a, b, out = 7.0, 10.7, 1.05
    for z in (4.52, 7.40):
        wall.box((a+b)/2, z, b-a, out, .07, IRON, out/2+.02)
        if m.detail:
            for h in (.48, .94):
                m.rail([wall.pt(a, z+h, .04), wall.pt(a, z+h, out),
                        wall.pt(b, z+h, out), wall.pt(b, z+h, .04)], .026, IRON, 4)
            for i in range(10):
                s = a+(b-a)*i/9
                m.beam(wall.pt(s, z+.05, out), wall.pt(s, z+.94, out), .016, IRON, 3)
            for s in (a+.2, b-.2):
                m.beam(wall.pt(s, z-.65, .04), wall.pt(s, z, out-.1), .03, IRON, 3)
    for lane in (.52, .92):
        m.beam(wall.pt(7.5, 4.6, lane), wall.pt(9.9, 7.42, lane), .035, IRON, 4)
    if m.detail:
        for i in range(1, 11):
            t = i/11
            wall.box(7.5+2.4*t, 4.6+2.82*t, .2, .42, .03, IRON, .72)
        for lane in (.55, .9):
            m.beam(wall.pt(10.3, 3.65, lane), wall.pt(10.3, 5.4, lane), .025, IRON, 3)


def corner(m, east, north):
    """Cafe front: brick piers, broad panes and a diagonal glazed door."""
    shopfront(m, east, 6.75, east.length-CUT-.42, 3, (0, 2))
    shopfront(m, north, CUT+.42, 5.95, 2, (1,))
    door = m.wall((E, N-CUT), (E-CUT, N))
    door.panel(door.length/2, .08, 1.72, 2.85, "d8dad6", .04)
    for i in (-1, 1):
        door.panel(door.length/2+i*.42, .2, .7, 2.1, pane(0, i == 1), .07)
    door.panel(door.length/2, 2.42, 1.54, .4, glass(PANES[1]), .07)
    for w, s in ((east, east.length-CUT-.22), (north, CUT+.22), (east, 6.6), (north, 6.15)):
        w.box(s, 0, .42 if w is east else .4, .14, 3.35, RED, .05)

    out, front, rise = .07, 1.2, 3.62
    cloth = ("e6cb7c", "efe8d0")
    pale = ("e6cb7c", "ebdaa6")
    paints = cloth if m.detail else pale
    p = [(E+out, -1.05), (E+out, N-.35), (E-.35, N+out), (E-6.2, N+out)]
    q = [(E+front, -1.05), (E+front, N+.2), (E+.2, N+front), (E-6.2, N+front)]
    for i, n in enumerate((25, 3, 19)):
        awning(m, (*p[i], rise), (*p[i+1], rise), (*q[i], 2.78), (*q[i+1], 2.78), paints, n)
    for i, flip in ((0, False), (3, True)):
        end = [(*p[i], rise), (*p[i], 2.6), (*q[i], 2.58), (*q[i], 2.78)]
        m.quad(*(end[::-1] if flip else end), "e8dcae")
    if m.detail:
        for x, y in ((E+.62, N-CUT+.55), (E-CUT+.55, N+.62)):
            m.column(x, y, 2.5, .13, .22, lit("ffe0a0"), 8)


def roof(m):
    # Street parapets only. The two taller neighbours close the other sides.
    m.box(E-.15, (N+S)/2, DECK, .3, N-S, LEDGE-DECK, TAN, top=False, bottom=False)
    m.box((E-.3+W)/2, N-.15, DECK, E-.3-W, .3, LEDGE-DECK, TAN, top=False, bottom=False)
    # Stepped nameplate, left blank.
    y = 1.95
    m.box(E-.15, y, LEDGE+.09, .3, 4.3, .62, TAN, top=False, bottom=False)
    m.box(E-.14, y, LEDGE+.71, .44, 4.46, .1, STONE)
    m.box(E-.14, (N+S)/2, LEDGE, .44, N-S+.12, .09, STONE)
    m.box((E-.36+W)/2, N-.14, LEDGE, E-.36-W, .44, .09, STONE)
    m.box(E+.05, y, LEDGE-.3, .14, 3.3, .82, "d6cab3")

    # Low seam between the 30 and 20 ft units, then the stair bulkhead.
    m.box(.72, -1.72, DECK, 14.1, .26, .22, "aaa79f", bottom=False)
    m.box(.1, -.72, DECK, 2.1, 1.7, 2.25, "696b6b", top="7b7d7c", bottom=False)
    m.prism([(1.15, -1.55), (2.95, -1.55), (2.95, .1), (1.15, .1)], DECK, DECK+.72,
            "606364", cap="727574")
    for x, y, w, d, h, a in ((-7.85, .85, .95, .7, .8, .55), (-7.25, -.35, .95, .7, .8, .55),
                             (-4.9, -.95, 1.05, .6, .7, 0), (-3.4, -1.15, 1.1, .55, .65, -.08)):
        m.box(x, y, DECK+.12, w, d, h, "d7d9d6", a, bottom=False)
        if m.detail:
            m.box(x, y, DECK+.13+h, w*.62, d*.68, .04, metal("6f7678"), a, bottom=False)
    m.column(-4.9, .55, DECK, .3, 1.15, metal("8d9494"), 10)
    if m.detail:
        m.column(-4.9, .55, DECK+1.15, .44, .2, metal("70787a"), 10, .3)
        m.column(.1, -.72, DECK+2.25, .24, .22, "e5e4dc", 10)
        for x, y, h in ((3.9, -1.25, .7), (4.8, -1.2, .5), (6.4, -1.3, .6),
                        (-5.2, -3.6, .55), (-4.8, -5.4, .5), (2.6, -4.4, .5)):
            m.column(x, y, DECK, .09, h, "5d5c59", 7)


def build(m):
    nx, ny = NOTCH
    rear = [(W, N), (W, ny), (nx, ny), (nx, S)]
    m.prism([(E, S), (E, N-CUT), (E-CUT, N), *rear], -.6, SHOP, TAN, cap=False)
    m.prism([(E, S), (E, N), *rear], SHOP, DECK, TAN, cap=ROOF)
    m.tri((E, N, SHOP), (E, N-CUT, SHOP), (E-CUT, N, SHOP), "d9d2bd")

    east, north = m.wall((E, S), (E, N)), m.wall((E, N), (W, N))
    lawrence(m, east)
    willoughby(m, north)
    corner(m, east, north)
    # Plain openings on the small rear light court.
    back = m.wall((nx, ny), (nx, S))
    for floor, z in enumerate((4.86, 7.74)):
        for i, s in enumerate((1.7, 4.3)):
            sash(m, back, s, z, floor+i, (floor, i) == (1, 0), .9, 1.6)
    roof(m)
