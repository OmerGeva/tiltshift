"""415 Sansome Street, the former Yokohama Specie Bank. Local metres.

+X faces Sansome Street, +Y faces Commercial Street. See source.json.
"""
from art import brick, edges, glass, metal, warm, window

W, D = 25.4, 18.25              # survey outline, closed up to both party walls
E, N = W/2, D/2
ROOF, WING = 6.9, 7.22          # roof deck and wing parapet
AXIS = -.6                      # the entrance axis sits just south of centre
PORTAL, HEAD, RECESS = 5.2, 5.2, 1.15

PLACE = dict(name="415 Sansome Street", at=[-122.40164924, 37.79427585], angle=9.574,
             group="building", view=[2.5, .5, 3.5, 20.35, 40, 222], detail=52,
             replace=[[[12.2, 7.4], [-12.2, 7.4], [-12.2, -7.0], [12.2, -7.0]]],
             # A survey street lamp falls inside the walls and would light the roof.
             clear=[[0, 0, 25, 17.8]])

STONE, TRIM, SHADE = "e7e0d0", "f3eee1", "cbc3b2"
BUFF = brick("cdbda3")
MEMBRANE, GREY = "dcdcd7", "bfc2c1"
DARK, FRAME = glass("33454f"), "4b4a44"
UNIT = metal("a9afb0")


def loft(m, x0, x1, profile, paint, top):
    """Extrude a counterclockwise Y/Z profile along X, without a base."""
    for i in range(1, len(profile)-1):
        m.tri(*[(x1, *profile[k]) for k in (0, i, i+1)], paint)
        m.tri(*[(x0, *profile[k]) for k in (0, i+1, i)], paint)
    for (a, b), (c, d) in list(edges(profile))[1:]:
        m.quad((x1, a, b), (x0, a, b), (x0, c, d), (x1, c, d), top)


def monitor(m, x, y, w, d, eave, ridge, side, roof):
    """Low gabled skylight housing with its ridge along X."""
    loft(m, x-w/2, x+w/2, [(y-d/2, ROOF), (y+d/2, ROOF), (y+d/2, eave),
                           (y, ridge), (y-d/2, eave)], side, roof)


def opening(m, w, s, sill, width, height, pane, door=False):
    """A deep window with a flat stone architrave and an upper transom."""
    w.panel(s, sill, width, height, pane, .05)
    b = .24
    w.box(s, sill+height, width+2*b+.12, .16, .42, TRIM, .08)
    if not door:
        w.box(s, sill-.2, width+2*b+.12, .22, .2, TRIM, .11)
    for q in (-1, 1):
        w.box(s+q*(width+b)/2, sill, b, .16, height, TRIM, .08, top=False)
    if m.detail:
        w.panel(s, sill+height*.68, width, .15, FRAME, .09)
        w.panel(s, sill, .09, height*.68, FRAME, .09)
        for q in (-1, 1):
            w.panel(s+q*width/6, sill+height*.68, .06, height*.32, FRAME, .085)


def build(m):
    a, b = AXIS-PORTAL/2, AXIS+PORTAL/2
    back = E-RECESS

    # Walls. Each visible plane has one owner, with a real recess at the entry.
    front = m.wall((E, -N), (E, N))
    side = m.wall((E, N), (-E, N))
    for lo, hi in ((-N, a), (b, N)):
        m.quad((E, lo, -1), (E, hi, -1), (E, hi, HEAD), (E, lo, HEAD), STONE)
    m.quad((E, -N, HEAD), (E, N, HEAD), (E, N, WING), (E, -N, WING), STONE)
    m.quad((back, a, -1), (back, b, -1), (back, b, HEAD), (back, a, HEAD), STONE)
    m.quad((E, a, -1), (back, a, -1), (back, a, HEAD), (E, a, HEAD), SHADE)
    m.quad((back, b, -1), (E, b, -1), (E, b, HEAD), (back, b, HEAD), SHADE)
    m.quad((back, a, HEAD), (back, b, HEAD), (E, b, HEAD), (E, a, HEAD), SHADE)
    m.quad((back, a, .16), (E, a, .16), (E, b, .16), (back, b, .16), SHADE)
    m.quad((E, a, -1), (E, b, -1), (E, b, .16), (E, a, .16), SHADE)

    # Stone returns around the corner, then the long elevation is buff brick.
    turn = 1.0
    side.panel(turn/2, -1, turn, WING+1, STONE, 0)
    side.panel((W+turn)/2, -1, W-turn, 1.75, STONE, 0)
    side.panel((W+turn)/2, .75, W-turn, 5.1, BUFF, 0)
    side.panel((W+turn)/2, 5.85, W-turn, WING-5.85, STONE, 0)
    m.quad((-E, N, -1), (-E, -N, -1), (-E, -N, ROOF), (-E, N, ROOF), SHADE)
    m.quad((-E, -N, -1), (E, -N, -1), (E, -N, WING), (-E, -N, WING), SHADE)

    # Roof deck in two membranes, with shallow parapets on the street sides.
    t, seam = .32, -.9
    m.quad((seam, -N, ROOF), (E-t, -N, ROOF), (E-t, N-t, ROOF), (seam, N-t, ROOF), MEMBRANE)
    m.quad((-E, -N, ROOF), (seam, -N, ROOF), (seam, N-t, ROOF), (-E, N-t, ROOF), GREY)
    m.quad((E-t, N-t, ROOF), (E-t, -N, ROOF), (E-t, -N, WING), (E-t, N-t, WING), STONE)
    m.quad((-E, N-t, ROOF), (E-t, N-t, ROOF), (E-t, N-t, WING), (-E, N-t, WING), STONE)
    m.quad((E-t, -N, WING), (E, -N, WING), (E, N, WING), (E-t, N, WING), TRIM)
    m.quad((-E, N-t, WING), (E-t, N-t, WING), (E-t, N, WING), (-E, N, WING), TRIM)

    # Projecting cornice and the narrow string line below the blank frieze.
    front.box(D/2+.13, WING-.36, D+.26, .26, .3, TRIM, .13)
    side.box(W/2, WING-.36, W, .26, .3, TRIM, .13)
    front.box(D/2+.04, 5.98, D+.08, .08, .13, TRIM, .04)
    side.box(W/2, 5.98, W, .08, .13, TRIM, .04)
    if m.detail:
        side.box(W/2, .62, W, .1, .16, TRIM, .05)

    # The raised Sansome parapet, stepped at the shoulders with a low peak.
    lo, hi = AXIS-4.2, AXIS+4.2
    loft(m, E-1.15, E+.04, [(lo, WING), (hi, WING), (hi, 7.76), (AXIS+2.5, 7.79),
                            (AXIS, 8.05), (AXIS-2.5, 7.79), (lo, 7.76)], STONE, TRIM)

    # Two columns stand within the recessed portal.
    n = 14 if m.detail else 8
    for q in (-1, 1):
        x, y = E-.5, AXIS+q*(PORTAL/2-.52)
        m.column(x, y, .16, .43, HEAD-.5, TRIM, n, .36, cap=False)
        m.box(x, y, HEAD-.36, .96, .96, .36, TRIM)
        if m.detail:
            m.box(x, y, .16, .98, .98, .22, TRIM)
            m.column(x, y, HEAD-.53, .37, .17, TRIM, n, .47, cap=False)
    entry = m.wall((back, a), (back, b))
    c = PORTAL/2
    entry.box(c, .16, 2.5, .14, 4.45, TRIM, .07)
    entry.panel(c, .16, 1.94, 2.5, DARK, .17)
    entry.panel(c, 3.05, 1.94, 1.25, warm("d9a667"), .17)
    if m.detail:
        entry.panel(c, .16, .1, 2.5, FRAME, .2)
        for q in (-1, 1):
            entry.panel(c+q*.92, .16, .1, 2.5, FRAME, .2)
            entry.panel(c+q*.33, 3.05, .07, 1.25, FRAME, .2)

    # One broad window on each wing and four openings on Commercial Street.
    opening(m, front, N-6.35, 1.45, 1.75, 3.2, DARK)
    opening(m, front, N+5.55, 1.45, 1.75, 3.2, window("b98f5c"))
    for i, s in enumerate((3.7, 9.6, 15.5, 21.4)):
        if i == 1:
            opening(m, side, s, .12, 1.55, 4.55, DARK, True)
        else:
            opening(m, side, s, 1.5, 1.6, 3.2, window("a9834f") if i == 2 else DARK)

    # Rooftop housings measured from the laser survey.
    monitor(m, 0, -2.2, 12.4, 5.1, 7.62, 8.18, MEMBRANE, "e6e6e1")
    monitor(m, -2.9, 4.0, 4.6, 4.2, 7.5, 8.1, GREY, "cdd0ce")
    monitor(m, -2.9, -6.7, 4.6, 3.8, 7.45, 8.0, GREY, "cdd0ce")
    monitor(m, -9.05, -2.1, 3.3, 3.0, 7.7, 8.2, FRAME, glass("52656d"))
    monitor(m, -9.15, -6.4, 3.4, 3.2, 7.35, 8.05, GREY, "cdd0ce")
    m.box(-7.35, 3.15, ROOF, 1.6, 2.9, 1.7, UNIT)
    m.beam((-.7, -8.2, 7.85), (4.2, -4.95, 7.85), .3, UNIT, 6 if m.detail else 4)
    m.box(-.8, -8.2, ROOF, 1.15, 1.1, 1.35, UNIT)
    m.box(1.3, -6.1, ROOF, .95, .95, 1.1, UNIT)
    m.box(7.6, -6.4, ROOF, .95, .95, 1.1, UNIT)
    if m.detail:
        m.column(-7.35, 3.8, ROOF+1.7, .55, .06, "4d5555", 12)
        m.column(-7.35, 2.5, ROOF+1.7, .55, .06, "4d5555", 12)
        for y in (-3.6, -2.85, -1.35, -.6):     # glazing bars over the skylight
            z = 8.2-abs(y+2.1)/1.5*.5+.03
            m.box(-9.05, y, z, 3.3, .07, .05, UNIT, bottom=False)
        for x in (-3.5, -2.3):                  # two dark lights in the rear housing
            for y0, y1 in ((-8.3, -7.1), (-6.3, -5.1)):
                def z(y): return 8.0-abs(y+6.7)/1.9*.55+.04
                m.quad((x-.45, y0, z(y0)), (x+.45, y0, z(y0)),
                       (x+.45, y1, z(y1)), (x-.45, y1, z(y1)), glass("52656d"))
