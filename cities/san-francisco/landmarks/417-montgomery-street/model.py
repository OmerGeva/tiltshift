"""417 Montgomery Street, San Francisco. Local metres, see source.json.

+X faces Montgomery Street. Heights H() are above the Montgomery sidewalk.
"""
from art import ashlar, glass, metal, window

STREET = -.8  # Montgomery sidewalk relative to the terrain at PLACE
PLANE = [(-18.12, -10.73), (18.38, -10.65), (18.6, 10.44), (-17.75, 10.44), (-17.91, 7.99)]
STAIR = [(-21.49, 8.01), (-17.91, 7.99), (-17.75, 10.77), (-21.47, 10.8)]

PLACE = dict(name="417 Montgomery Street", at=[-122.4032111, 37.7934077], angle=9.408,
             group="building", order=120, view=[2, 0, 23, 18.95, 50, 204], detail=54,
             replace=[[*PLANE[:4], (-17.74, 10.77), (-21.47, 10.8), (-21.49, 8.01), (-17.91, 7.99)]])

FRONT = ashlar("dbd0ba")
SIDE = "d3c8b3"
TRIM = "e5dcc9"
JOINT = "b3a994"
BRONZE = metal("57544c")
FRAME = metal("77766f")
PANE = glass("41566a")
OCCUPIED = [window("5a6672"), window("65665f")]
ROOF = "cbc7bd"
UNIT = metal("a3a8a8")
DARK = metal("555d60")

DECK = 41.8         # laser roof plane
FRONT_TOP = 43.45   # laser parapet, Montgomery side
SIDE_TOP = 42.75    # laser parapet, other sides
BASE = 7.8          # estimated top of the banded base
PITCH = 3.42        # nine office floors above the base
HEAD = BASE + 9*PITCH
REVEAL = .5
# Along the front from the south corner: start and width of the four bays.
BAYS = [(1.69, 2.9), (6.79, 3.2), (11.39, 3.2), (15.99, 3.2)]


def H(z):
    return z + STREET


def pane(face, column, floor):
    """Same scattered occupied rooms at both levels of detail."""
    n = (face*7919 + column*104729 + floor*1299709 + column*floor*611953) % 1009
    return OCCUPIED[n % 2] if n % 100 < 17 else PANE


def front(m, w):
    """Four recessed bays between flat stone piers."""
    L = w.length
    stops = [0]
    for s, width in BAYS:
        stops += [s, s+width]
    stops.append(L)
    for a, b in zip(stops[::2], stops[1::2]):
        w.box((a+b)/2, H(-3), b-a, REVEAL, HEAD+3, FRONT, -REVEAL/2, False)
    w.box(L/2, H(HEAD), L, REVEAL, DECK-HEAD, FRONT, -REVEAL/2, False)
    w.box(L/2, H(DECK), L, .9, FRONT_TOP-DECK, FRONT, -.45, TRIM)
    w.box(L/2, H(40.35), L, .3, .34, TRIM, .15)
    for i, (s, width) in enumerate(BAYS):
        c = s+width/2
        # Shop window or entrance, then the lintel under the office floors.
        w.box(c, H(6), width, REVEAL, BASE-6, FRONT, -REVEAL/2)
        w.panel(c, H(0), width, 6, BRONZE, -REVEAL+.03)
        for j in (-1, 1):
            w.panel(c+j*width*.24, H(.5), width*.42, 3.5,
                    window("7a705c") if (i, j) in ((1, 1), (3, -1)) else PANE, -REVEAL+.08)
            w.panel(c+j*width*.24, H(4.35), width*.42, 1.4, PANE, -REVEAL+.08)
        # Dark metal spandrels run behind the glass and a slim stone mullion.
        w.panel(c, H(BASE), width, HEAD-BASE, BRONZE, -REVEAL+.03)
        w.box(c, H(BASE), .36, .4, HEAD-BASE, FRONT, -.3, False)
        for j in (-1, 1):
            u = c+j*(width/4+.09)
            wide = width/2-.32
            for f in range(9):
                z = H(BASE+f*PITCH+1.02)
                w.panel(u, z, wide, 2.15, pane(1, 2*i+(j > 0), f), -REVEAL+.08)
                if m.detail:
                    w.panel(u, z+1.36, wide, .08, FRAME, -REVEAL+.12)
                    w.panel(u, z, .06, 2.15, FRAME, -REVEAL+.13)
    if not m.detail:
        return
    for z in (6.4, 7, 7.6):
        w.panel(L/2, H(z), L, .06, JOINT, .025)
    for a, b in zip(stops[::2], stops[1::2]):
        w.box((a+b)/2, H(-.2), b-a, .1, .75, BRONZE, .05)
        for z in (1.4, 2.2, 3, 3.8, 4.6, 5.4):
            w.panel((a+b)/2, H(z), b-a, .05, JOINT, .025)


def windows(m, w, face, columns, rows, width=1.32):
    for i, s in enumerate(columns):
        for f in range(rows(s), 9):
            z = H(BASE+f*PITCH+.95)
            w.panel(s, z, width, 2.05, pane(face, i, f), .05)
            if m.detail:
                w.panel(s, z+1.02, width, .07, FRAME, .08)
                w.box(s, z-.14, width+.16, .16, .14, TRIM, .08)


def roof(m):
    # Penthouse, front head house step and the western stair tower.
    m.box(10.25, -7.8, H(DECK), 9.5, 5.8, 6.5, SIDE, top=ROOF)
    m.box(15.6, -7.8, H(DECK), 1.2, 5.4, 2.5, SIDE, top=ROOF)
    # Three low square skylights along the centre line.
    for x in (-2.95, 3.05, 9.1):
        m.box(x, 2.2, H(DECK), 2.6, 2.6, .38, UNIT, bottom=False)
        m.box(x, 2.2, H(DECK+.38), 2.1, 2.1, .14, PANE, bottom=False)
    # Long mechanical enclosure and rooftop units.
    m.box(-7, -.9, H(DECK), 3, 6, 1.7, UNIT, bottom=False)
    m.box(-7, -4.9, H(DECK), 3, 2, 2.5, UNIT, bottom=False)
    m.box(-6.4, 5.2, H(DECK), 3.8, 2, 1.15, UNIT, bottom=False)
    for x, y in ((-14.6, 6.3), (-13, 5.2), (-11.3, 6.3)):
        m.box(x, y, H(DECK), 1.45, 1.9, 1.35, UNIT, bottom=False)
        if m.detail:
            m.column(x, y, H(DECK+1.35), .55, .16, DARK, 10)
    if m.detail:
        m.box(1.7, -6, H(DECK), 6.4, .7, .4, UNIT, bottom=False)
        m.box(-7, -.9, H(DECK+1.7), 2.2, 4.6, .12, DARK, bottom=False)
        m.box(5.44, -7.2, H(DECK), .08, 1.1, 2.2, DARK)
        for x in (8, 10.25, 12.5):
            m.box(x, -4.87, H(DECK+3.6), 1.4, .08, 1.3, DARK)
    m.beam((17.3, -.5, H(DECK)), (17.3, -.5, H(51.5)), .07, metal("d6d8d5"), 5, .035)


def build(m):
    a, b, c, d, e = PLANE
    core = [a, (b[0]-REVEAL, b[1]), (c[0]-REVEAL, c[1]), d, e]
    # The front face of the core sits behind the bays, so leave it out.
    for i, (p, q) in enumerate(zip(core, core[1:]+core[:1])):
        if i != 1:
            m.quad((*p, H(-3)), (*q, H(-3)), (*q, H(DECK)), (*p, H(DECK)), SIDE)
    m.cap(core, H(DECK), ROOF)
    m.prism(STAIR, H(-3), H(44.5), SIDE, ROOF)
    south, east, north, west = m.wall(a, b), m.wall(b, c), m.wall(c, d), m.wall(e, a)
    front(m, east)
    for w, skip in ((south, (0, .9)), (north, (.9, 0)), (west, (.35, .35))):
        width = w.length-sum(skip)
        w.box(skip[0]+width/2, H(DECK), width, .35, SIDE_TOP-DECK, SIDE, -.175, TRIM)
    # The taller front parapet turns the north corner, then steps down.
    north.box(3.4, H(SIDE_TOP), 5, .35, FRONT_TOP-SIDE_TOP, SIDE, -.175, TRIM)
    # The corner building hides the lower floors over the first 21 m.
    windows(m, north, 2, [1.75+i*2.6+i//3*.45 for i in range(13)],
            lambda s: 2 if s < 21.6 else 0)
    windows(m, south, 3, [1.8+i*2.75 for i in range(8)], lambda s: 2)
    windows(m, west, 4, [1.8+i*2.95 for i in range(6)], lambda s: 1)
    roof(m)
