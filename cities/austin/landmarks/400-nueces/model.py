"""400 Nueces, a 1950s warehouse with a coffee dock · Austin, Texas."""
from math import cos, pi, sin
from art import brick, edges, glass, metal, warm, window

PLACE = dict(name="400 Nueces", at=[-97.749271, 30.268109], angle=-18,
             group="building", view=[4, -7, 2.4, 20.15, 53, -50],
             detail=60, replace=[[0, 0, 3, 3]], anchor=[0, 0, 9])

# Lidar levels less the map's local grade of 141.86 m.
W, E, S, N = -9.95, 11.25, -19.35, 19.85
ROOF, TOP = 5.75, 6.49
EAST_CANOPY, WEST_CANOPY, SOUTH_CANOPY = 4.74, 4.79, 3.69
DOCK = .75
BASE = -1.6
LINTEL = 4.42                      # Head of the curved entry.
ENTRY, CURVE = (-.9, 3.9), 1.45    # Opening along Nueces and jamb radius.

BUFF, RED = brick("e4cb95"), brick("a5654a")
CONCRETE, STEEL, INK = "bab5a8", metal("8d9392"), metal("41454a")
OXIDE, GREEN = "7b3434", "6f8a78"
DARK, WARM, DIM = glass("34434c"), warm("5d5850"), window("424b51")


def jambs(n):
    """The two convex quarter rounds, from south to north."""
    a, b = ENTRY
    x = E-CURVE
    south = [(x+CURVE*cos(pi/2*i/n), a+CURVE*sin(pi/2*i/n)) for i in range(n+1)]
    north = [(x+CURVE*cos(pi/2*i/n), b-CURVE*sin(pi/2*i/n)) for i in range(n, -1, -1)]
    return south, north


def glazing(m, w, s, z, width, h, cols, rows, panes, frame, bar=.07):
    """Individual rooms stay lit at a distance. Bars are close-up work."""
    w.panel(s, z, width, h, DARK, .05)
    for (i, j), paint in panes.items():
        a, b = width/cols, h/rows
        w.panel(s-width/2+a*(i+.5), z+b*j+.03, a-.05, b-.06, paint, .075)
    if not m.detail:
        return
    for i in range(cols+1):
        w.panel(s-width/2+width*i/cols, z, bar, h, frame, .11)
    for j in range(rows+1):
        w.panel(s, z+h*j/rows-bar/2, width+bar, bar, frame, .115)


def steel_window(m, w, s, z=1.76, width=1.9, h=2.6, lit=None):
    glazing(m, w, s, z, width, h, 4, 6, {}, OXIDE, .05)
    if lit:
        w.panel(s-width/4, z+.03, width/2-.05, h-.06, lit, .075)
    if m.detail:
        w.box(s, z-.12, width+.2, .2, .1, CONCRETE, .07)


def canopy(m, w, s, top, width, depth):
    w.box(s, top-.24, width, depth, .24, INK, depth/2, top=metal("737a7a"))


def rail(m, a, b, za, zb, posts):
    for h in (.5, 1.02):
        m.beam((*a, za+h), (*b, zb+h), .03, INK, 4)
    for i in range(posts):
        t = i/(posts-1)
        x, y, z = (p+(q-p)*t for p, q in zip((*a, za), (*b, zb)))
        m.beam((x, y, z), (x, y, z+1.02), .03, INK, 4)


def shell(m):
    n = 8 if m.detail else 4
    south, north = jambs(n)
    corner = [(W, S), (E-1.1, S), (E, S+1.1)]
    full = corner + [(E, N), (W, N)]
    # Buff brick below the entry head leaves a gap for the red rounds.
    for a, b in [((W, S), (E-1.1, S)), ((E-1.1, S), (E, S+1.1)),
                 ((E, S+1.1), (E, ENTRY[0])), ((E, ENTRY[1]), (E, N)),
                 ((E, N), (W, N)), ((W, N), (W, S))]:
        m.quad((*a, BASE), (*b, BASE), (*b, LINTEL), (*a, LINTEL), BUFF)
    for path in (south, north):
        for a, b in zip(path, path[1:]):
            m.quad((*a, BASE), (*b, BASE), (*b, LINTEL), (*a, LINTEL), RED)
    m.sides(full, LINTEL, full, TOP-.15, BUFF)
    m.cap((south+north)[::-1], LINTEL, "d8ceb4")
    # Parapet, dark coping and the lower deck.
    outer = [(W-.05, S-.05), (E-1.08, S-.05), (E+.05, S+1.08), (E+.05, N+.05), (W-.05, N+.05)]
    inner = [(W+.32, S+.32), (E-1.24, S+.32), (E-.32, S+1.24), (E-.32, N-.32), (W+.32, N-.32)]
    m.sides(outer, TOP-.15, outer, TOP, INK)
    m.cap(outer, TOP, metal("6b6f70"), holes=[inner])
    back = inner[::-1]
    m.sides(back, ROOF, back, TOP, "c9c5b8")
    m.cap(inner, ROOF, "b9bbb7")
    # Painted courses run around the two street fronts, above the canopies.
    for a, b in [((W, S), (E-1.1, S)), ((E-1.1, S), (E, S+1.1)), ((E, S+1.1), (E, N))]:
        w = m.wall(a, b)
        w.panel(w.length/2, 4.78, w.length, .11, OXIDE, .035)
        if m.detail:
            w.panel(w.length/2, 4.97, w.length, .07, GREEN, .035)


def nueces(m):
    w = m.wall((E, S+1.1), (E, N))
    at = lambda y: y-S-1.1
    # A concrete stoop joins the two shop windows.
    w.box(at(-10.8), -.3, 13.4, 1.05, .88, CONCRETE, .525)
    for y in (-17.28, -12.18):
        w.box(at(y), .58, .74, .1, 3.9, RED, .05)
    glazing(m, w, at(-14.73), .6, 4.25, 3.85, 4, 1, {}, STEEL, .1)
    for i, paint in ((0, DIM), (2, WARM)):
        w.panel(at(-14.73)-2.125+1.0625*(i+.5), .72, .9, 2.35, paint, .08)
    w.panel(at(-14.73), 3.12, 4.25, .13, STEEL, .125)
    glazing(m, w, at(-8.05), .72, 3.9, 3.7, 3, 2, {(0, 0): WARM, (1, 0): DIM, (2, 1): DIM}, STEEL)
    glazing(m, w, at(-4.95), .72, 1.6, 3.7, 2, 2, {(1, 1): WARM}, STEEL)
    canopy(m, w, at(-14.75), EAST_CANOPY, 5.5, 1.35)
    canopy(m, w, at(-7.05), EAST_CANOPY, 6.5, 1.3)
    # Red wainscot carries the northern run of steel windows.
    for a, b in ((-3.6, ENTRY[0]), (ENTRY[1], N)):
        w.box(at((a+b)/2), -.6, b-a, .06, 2.32, RED, .03)
        if m.detail:
            w.box(at((a+b)/2), -.55, b-a, .1, 1.18, CONCRETE, .05)
    for i, y in enumerate((6.35, 10.25, 14.15, 17.95)):
        steel_window(m, w, at(y), lit=DIM if i == 1 else None)
    # Recessed door below striped terracotta.
    a, b = ENTRY[0]+CURVE, ENTRY[1]-CURVE
    d = m.wall((E-CURVE, a), (E-CURVE, b))
    d.panel(d.length/2, .66, d.length, 2.25, DARK, .03)
    d.panel(d.length*.34, .8, .84, 1.95, WARM, .05)
    d.panel(d.length/2, 2.91, d.length, LINTEL-2.91, RED, .02)
    m.box(E-CURVE/2, 1.5, -.4, CURVE+.3, 2.7, 1.06, CONCRETE)
    if m.detail:
        for i in range(6):
            d.panel(d.length*(i+.5)/6, 2.95, .11, LINTEL-2.99, BUFF, .05)
        for s, wide in ((.04, .08), (d.length*.66, .09), (d.length-.04, .08)):
            d.panel(s, .66, wide, 2.25, STEEL, .07)
        d.panel(d.length/2, 2.86, d.length, .1, STEEL, .075)
        for i in range(8):
            w.panel(at(-16.7+i*2.5), 5.42, .26, .26, "4b4943", .03)
        for y in (-.1, 1.5, 3.1):          # Gooseneck lamps, no sign.
            x, yy = w.xy(at(y), 0)
            m.rail([(x, yy, 5.95), (x+.45, yy, 6.3), (x+.85, yy, 6.05)], .03, INK, 4)
            m.column(x+.85, yy, 5.84, .19, .22, INK, 8, upper=.06)
    m.light(E+.9, -14.75, 2.7, 2.1, "ffbf84")
    m.light(E-.4, 1.5, 3.9, 3, "ffbf84")


def coffee_dock(m):
    w = m.wall((W, S), (E-1.1, S))
    at = lambda x: x-W
    edge = S-2.0
    # Raised loading platform, ramp down to the corner and steps to the west.
    m.box((W+5.9)/2, (S+edge)/2, BASE, 5.9-W, 2.0, DOCK-BASE, CONCRETE)
    low = .38
    a, b, c, d = (5.9, edge), (9.7, edge), (9.7, S), (5.9, S)
    m.quad((*a, DOCK), (*b, low), (*c, low), (*d, DOCK), CONCRETE)
    m.quad((*a, BASE), (*b, BASE), (*b, low), (*a, DOCK), CONCRETE)
    for i in range(4):
        m.box(W-.17-.34*i, (S+edge)/2, BASE, .34, 1.7, DOCK-.17*(i+1)-BASE, CONCRETE)
    canopy(m, w, at(-1.95), SOUTH_CANOPY, 15.5, 2.45)
    # Three glazed roll-up doors and the café door between them.
    for x, wide, lit in ((-7.1, 2.3, {(0, 1): DIM}),
                         (.2, 3.0, {(0, 1): WARM, (2, 2): DIM, (1, 0): WARM}),
                         (4.1, 2.8, {(1, 2): DIM, (2, 1): WARM})):
        glazing(m, w, at(x), DOCK, wide, 2.45, 3, 4, lit, STEEL)
    w.panel(at(-3.2), DOCK, 1.02, 2.35, STEEL, .05)
    w.panel(at(-3.2), DOCK+.25, .72, 1.9, WARM, .08)
    for x in (-9.35, 7.7):
        w.box(at(x), .2, .17, .17, 5.35, "77776f", .1)
        w.box(at(x), 5.5, .42, .3, .38, "77776f", .16)
    if m.detail:
        for i in range(5):                 # Tie rods hold the canopy.
            x = -8.6+3.3*i
            m.wire((x, S, 4.9), (x, S-2.3, SOUTH_CANOPY), .025, OXIDE)
        rail(m, (-6.4, edge+.1), (5.9, edge+.1), DOCK, DOCK, 8)
        rail(m, (5.9, edge+.1), (9.6, edge+.1), DOCK, low, 3)
        m.box(-8, edge+.32, DOCK, 2.8, .55, 1.05, "a87345", top="668a50")
        for x in (-4.6, -1.9, .8, 3.5):    # Counter tables along the rail.
            m.box(x, edge+.55, DOCK+.96, 1.6, .5, .07, "b87643")
            m.box(x, edge+.55, DOCK, .09, .09, .96, INK, top=False, bottom=False)
            for u in (-.45, .45):
                m.box(x+u, edge+1.08, DOCK+.58, .34, .34, .07, INK)
                m.box(x+u, edge+1.08, DOCK, .06, .06, .58, INK, top=False, bottom=False)
    for x in (-6.8, -.2, 4.2):
        m.light(x, S-1.2, 2, 1.7, "ffbf84")


def service_sides(m):
    """No clear photo covers these walls. The openings are estimates."""
    w = m.wall((W, N), (W, S))
    at = lambda y: N-y
    w.box(at(-4), BASE, 6.6, 1.2, .55-BASE, CONCRETE, .6)
    canopy(m, w, at(-4), WEST_CANOPY, 6.4, 1.25)
    for y in (-5.6, -2.4):
        w.panel(at(y), .55, 2.5, 3.1, "7d8581", .04)
        if m.detail:
            for j in range(1, 5):
                w.panel(at(y), .55+.62*j, 2.5, .05, "656d6a", .06)
    for i, y in enumerate((-15.6, -11.4, 3.4, 7.6, 11.8, 16)):
        steel_window(m, w, at(y), lit=DIM if i == 3 else None)
    w = m.wall((E, N), (W, N))
    for x in (3.2, 8.4, 13.6, 18.2):
        steel_window(m, w, x)


def roof(m):
    # Nine condensers in three rows stand west of the skylight.
    for x, y in ((-8.1, -2), (-6, -2), (-4, -2), (-8.1, -.1), (-6.2, -.35),
                 (-4.7, 0), (-8, 1.8), (-6.1, 1.4), (-4.3, 1.5)):
        m.box(x, y, ROOF+.12, .86, .86, .9, "aeb2ae", bottom=False)
        if m.detail:
            m.column(x, y, ROOF+1.02, .33, .05, "4c5356", 10)
            for v in (-.48, .48):
                m.box(x, y+v*.7, ROOF, 1, .1, .12, "8b8e8a", bottom=False)
    # Low ridge skylight on a pale curb.
    x, y, w, d = -.45, 0, 1.5, 4.2
    m.box(x, y, ROOF, w, d, .24, "eeeeea", bottom=False)
    z, r = ROOF+.24, ROOF+.56
    a, b = w/2-.1, d/2-.1
    pane = glass("9fb4bb")
    m.quad((x-a, y-b, z), (x, y-b, r), (x, y+b, r), (x-a, y+b, z), pane)
    m.quad((x+a, y-b, z), (x+a, y+b, z), (x, y+b, r), (x, y-b, r), pane)
    m.tri((x-a, y-b, z), (x+a, y-b, z), (x, y-b, r), "eeeeea")
    m.tri((x+a, y+b, z), (x-a, y+b, z), (x, y+b, r), "eeeeea")
    if m.detail:
        # Columns were extended through the deck for a possible upper floor.
        for y in (-14.6, -10.1, -6, 2.9, 6.3, 10.5, 14.3):
            m.box(1, y, ROOF, .17, .17, 1.2, STEEL, bottom=False)
            m.box(1, y, ROOF, .5, .5, .1, "eeeeea", bottom=False)
        for x in (-9, -3.3, 2.6, 8.2):
            m.box(x, S+.55, ROOF, .17, .17, 1.7, STEEL, bottom=False)
    for x, y, h in ((.6, 18.7, 2.2), (-5.5, 18.6, 1.9), (-.8, 13.9, 1.8), (-3.2, 3.7, 1.4)):
        m.column(x, y, ROOF, .08, h, "b9bcb9", 6)


def build(m):
    shell(m)
    nueces(m)
    coffee_dock(m)
    service_sides(m)
    roof(m)
    # Street trees at the surveyed openings in the Nueces sidewalk.
    with m.drape():
        for y, h in ((13.8, 6.1), (7, 6.6), (.3, 4), (-6.3, 5.4), (-13.1, 6.9)):
            m.tree(14.55, y, .1, h, "Shumard Oak")
