"""88 Guy Place, a 1998 live/work building on Rincon Hill. Metres.

+X is east and +Y is north. Guy Place climbs southward along the east side.
Heights are survey elevations less 23.75 m, which sets the garages on the
map's gentler street. Wall planes, roof levels, and rooftop rooms are measured. Window sizes and the rear facade are estimates. The three street
trees come from the map's own inventory. See source.json.
"""
from math import hypot

from art import edges, glass, metal, window

BASE, F1, F2, F3 = -3.0, 5.2, 9.95, 14.7   # tall loft floors above the garages
ROOF_N, RIM_N = 19.5, 20.75                # north of the parapet step
ROOF_S, RIM_S = 20.4, 21.6
PENT, PENT_S = 22.1, 23.1                  # rooftop rooms
STEP = -7.3

# Named corners, counterclockwise from the eastern tip.
TIP, NORTH, NW = (10.7, 4.55), (-1.75, 17.0), (-8.5, 17.0)
NOTCH = [(-8.5, 5.75), (-6.15, 3.35), (-8.0, 1.4)]
WEST = [(-7.3, -2.0), (-6.7, -5.0), (-6.05, STEP)]
SWEST = [(-5.0, -10.6), (-2.9, -14.4), (0, -19.5)]
SOUTH = [(4.8, -19.6), (4.9, -20.5), (6.35, -20.5), (6.4, -17.7), (7.1, -16.9)]
D0, D1, C1, S1 = (7.05, -16.2), (5.75, -12.6), (6.5, -7.2), (5.3, -5.7)
B1, R1, R0, A1 = (7.25, -2.1), (7.4, -.15), (8.6, 0), (8.75, .1)
STREET = [D0, D1, C1, S1, B1, R1, A1]
RING = [TIP, NORTH, NW, *NOTCH, *WEST, *SWEST, *SOUTH, *STREET]

PLACE = dict(
    name="88 Guy Place", at=[-122.3948562, 37.7862372], angle=0,
    group="building", view=[1, -3, 10, 19.35, 50, -14], detail=60,
    # Just inside the survey outline, so attached neighbours stay.
    replace=[[(8.5, 4.2), (-2.6, 15.8), (-7.0, 15.8), (-7.0, 6.2), (-5.0, 3.4), (-6.6, .8),
              (-4.0, -9), (.5, -17), (5.6, -17.6), (5.2, -11), (5.6, -6.4), (4.6, -4.2), (6.4, .4)]])

STUCCO, SIDE, REAR = "8b8d91", "74787e", "85888c"
JOINT, SOFFIT, FRAME, DARK = "5b616c", "5f6570", "dfe3e3", "2f343b"
COPING, FLAT, DECK = "c9cdce", "a7a9a7", "c9bfae"
PANES = [glass("55778e"), glass("4b6b81"), glass("66879a"), glass("5b7888")]
LAMPS = [window("cbb78f"), window("c4b596"), window("d2bf99")]


def street_z(y):
    """The map's street, a little below its surface at the wall."""
    return 1.15 - .045*y


def inset(p, q, d):
    """Move an edge inward by d."""
    n = hypot(q[0]-p[0], q[1]-p[1])
    nx, ny = -(q[1]-p[1])/n*d, (q[0]-p[0])/n*d
    return (p[0]+nx, p[1]+ny), (q[0]+nx, q[1]+ny)


def build(m):
    seen = [0]

    def pane(w, s, z, width, height, cols=1, rows=1, frame=FRAME, out=0):
        """One opening. The same rooms are lit at both levels of detail."""
        seen[0] += 1
        k = (seen[0]*seen[0]*37 + seen[0]*61) % 97
        paint = LAMPS[k % 3] if k < 21 else PANES[k % 4]
        if m.detail:
            w.panel(s, z-.09, width+.2, height+.18, frame, out+.05)
        w.panel(s, z, width, height, paint, out+.1)
        if m.detail:
            for i in range(1, cols):
                w.panel(s-width/2+width*i/cols, z, .08, height, frame, out+.14)
            for i in range(1, rows):
                w.panel(s, z+height*i/rows-.04, width, .08, frame, out+.14)

    # Walls. Both street prows and the south bay overhang the garages.
    a_lo = inset(A1, TIP, .85)
    b_lo = inset(S1, B1, .55)
    d_lo = inset(D0, D1, .4)
    ground = [a_lo[1], *RING[1:-7], *d_lo, C1, *b_lo, R1, a_lo[0]]
    main = [p for p in RING if p not in SWEST + SOUTH + [D0, D1, C1]]
    south = [WEST[-1], *SWEST, *SOUTH, D0, D1, C1, S1]

    def shell(ring, z, top, skip=()):
        for a, b in edges(ring):
            if (a, b) in skip:
                continue
            paint = (SIDE if a == TIP or a == B1 else
                     REAR if a in (NORTH, NW, *NOTCH, *WEST, *SWEST) else STUCCO)
            m.wall(a, b).panel(hypot(b[0]-a[0], b[1]-a[1])/2, z, hypot(b[0]-a[0], b[1]-a[1]), top-z, paint, 0)

    shell(ground, BASE, F1)
    m.cap(RING[::-1], F1, SOFFIT)
    joint = (S1, WEST[-1])
    seam = (WEST[-1], S1)
    shell(main, F1, RIM_N, (joint, seam))
    shell(south, F1, RIM_S, (joint, seam))
    m.cap(main, ROOF_N, FLAT)
    m.cap(south, ROOF_S, FLAT)

    # Parapets, a pale rim all round and the step across the roof.
    def parapet(points, deck, rim):
        for a, b in zip(points, points[1:]):
            w, n = m.wall(a, b), hypot(b[0]-a[0], b[1]-a[1])
            m.quad(w.pt(0, rim), w.pt(n, rim), w.pt(n, rim, -.32), w.pt(0, rim, -.32), COPING)
            m.quad(w.pt(n, deck, -.32), w.pt(0, deck, -.32), w.pt(0, rim, -.32), w.pt(n, rim, -.32), "8d9195")
    parapet([S1, B1, R1, A1, TIP, NORTH, NW, *NOTCH, *WEST], ROOF_N, RIM_N)
    parapet([WEST[-1], *SWEST, *SOUTH, D0, D1], ROOF_S, RIM_S)
    m.wall(WEST[-1], S1).box(1.9, ROOF_N, 3.6, .3, RIM_S-ROOF_N, STUCCO, top=COPING)

    # Rooftop rooms, turned to the old street grid, with sand coloured decks.
    rooms = [([(-2.3, 15.0), (-5.45, 12.0), (-.95, 7.5), (2.25, 10.7)], ROOF_N, PENT),
             ([(3.75, 8.8), (-4.0, 2.5), (.2, -1.7), (7.8, 4.7)], ROOF_N, PENT),
             ([(1.2, -2.4), (-2.9, -6.6), (-1.1, -9.1), (3.2, -9.1), (4.45, -5.8)], ROOF_N, PENT),
             # The southern room meets the street wall as a tall curved prow.
             ([S1, (3.2, -6.9), (3.2, -9.1), (-1.5, -9.1), (-1.5, -13.4), (1.2, -13.4),
               (5.4, -13.75), D1, C1], ROOF_N, PENT_S)]
    for i, (ring, z, top) in enumerate(rooms):
        m.prism(ring, z, top, STUCCO, DECK)
        for a, b in edges(ring):
            n = hypot(b[0]-a[0], b[1]-a[1])
            w = m.wall(a, b)
            if m.detail:
                m.quad(w.pt(0, top+.02), w.pt(n, top+.02), w.pt(n, top+.02, -.2), w.pt(0, top+.02, -.2), COPING)
            if n > 4 and not (i == 3 and a in (S1, D1, C1)) and not (i == 2 and a == (-1.1, -9.1)):
                for s in ((n*.3, n*.7) if n > 5 else (n*.5,)):
                    pane(w, s, (ROOF_S if i == 3 else ROOF_N)+.3, 1.5, 1.7, 2)

    # Street front. Wide loft windows, then slim ones on each return.
    face_a, face_b = m.wall(A1, TIP), m.wall(S1, B1)
    strip, narrow = m.wall(C1, S1), m.wall(B1, R1)
    long_c, bay = m.wall(D1, C1), m.wall(D0, D1)
    for z in (F1, F2, F3):
        pane(face_a, 1.75, z+.75, 2.5, 3.25, 2, 2)
        pane(face_a, 3.85, z+.75, 1.0, 3.25, 1, 2)
        pane(face_b, 2.15, z+.75, 2.7, 3.25, 3, 2)
        pane(narrow, 1.0, z+.75, 1.05, 3.25, 1, 2)
        for lift in (.5, 2.6):             # stacked glass at the inner corner
            pane(strip, strip.length/2, z+lift, 1.6, 1.85)
        low = -.4 if z == F1 else 0        # wide bay at the uphill end
        for lift in (.55, 2.6):
            pane(bay, 1.95, z+lift, 2.0, 1.5)
            pane(bay, 3.35, z+lift, .5, 1.5)
            pane(bay, .5, z+lift, .5, 1.5)
    # Small square windows scattered on the plain prow.
    for s, z in ((1.0, 8.2), (.8, 11.1), (1.6, 13.0), (.9, 15.6), (2.3, 17.3), (3.7, 21.0)):
        pane(long_c, s, z, .55, .55)

    # Garages and the glazed entry on the sloping street.
    def door(w, s, width, height, kind):
        x, y = w.xy(s)
        z = street_z(y)
        if kind == "garage":
            w.panel(s, z, width, height, metal(DARK), .06)
            if m.detail:
                for i in range(1, 5):
                    w.panel(s, z+height*i/5, width, .05, "424850", .1)
        else:
            w.panel(s, z, width, height, window("bfa980"), .08)
            if m.detail:
                for t in (-width/2, -width/6, width/6, width/2):
                    w.box(s+t, z, .09, .1, height, "3a3f46", .1)
                w.box(s, z+height, width+.5, .9, .14, SOFFIT, .4)
    door(m.wall(*b_lo), 2.0, 3.0, 2.8, "garage")
    entry = m.wall(C1, b_lo[0])
    door(entry, entry.length/2, 1.5, 2.6, "entry")
    door(m.wall(*d_lo), 1.95, 2.9, 2.5, "garage")
    door(m.wall(d_lo[1], C1), 2.0, 2.6, 2.5, "garage")

    # Dark panelled side above the lower neighbour.
    side = m.wall(TIP, NORTH)
    for s, z in ((3.0, F3+2.7), (3.0, F3+.7), (9.2, F3+2.7), (9.2, F3+.7), (14.0, F3+2.7)):
        pane(side, s, z, .85, 1.25)
    if m.detail:
        for i in range(1, 8):
            side.panel(side.length*i/8, F2, .06, RIM_N-F2, JOINT, .03)
        for z in (F2, F2+2.4, F3, F3+2.4):
            side.panel(side.length/2, z, side.length, .06, JOINT, .03)

    # Rear and south walls. Dark gridded loft windows with small baths between.
    rear = [(m.wall(NW, NOTCH[0]), (2.0, 5.2, 9.0), (3.7, 7.2)),
            (m.wall(NORTH, NW), (1.9, 4.9), ()),
            (m.wall(NOTCH[2], WEST[1]), (1.7, 4.9), ()),
            (m.wall(WEST[1], SWEST[0]), (3.0,), (.8, 5.1)),
            (m.wall(SWEST[0], SWEST[1]), (2.1,), (4.0,)),
            (m.wall(SWEST[1], SWEST[2]), (1.6, 4.4), (3.0,))]
    for n, (w, wide, small) in enumerate(rear):
        for z in (1.0, F1, F2, F3):
            for s in wide:
                if z == F3 and (n, s) in ((0, 2.0), (0, 5.2), (1, 4.9)):
                    continue               # behind the upper bays below
                if z == 1.0:
                    pane(w, s, 1.7, 1.7, 1.9, 2, 1, DARK, .06)
                else:
                    pane(w, s, z+.8, 2.0, 2.9, 3, 3, DARK, .06)
            for s in small:
                if z > 1 and not (z == F3 and n == 0 and s == 3.7):
                    pane(w, s, z+2.0, .6, .8, frame=DARK, out=.06)
    # Two shallow upper bays read as ledges in the laser returns.
    m.box(-8.8, 13.35, F3+.2, .6, 2.9, 4.1, STUCCO, top=COPING)
    m.box(-6.0, 17.3, F3+.2, 2.6, .6, 4.1, STUCCO, top=COPING)
    m.box(3.0, -20.15, F1, 3.1, 1.1, 14.7, STUCCO, top=FLAT)
    pane(m.wall((-9.1, 14.8), (-9.1, 11.9)), 1.45, F3+.8, 2.1, 2.9, 3, 3, DARK)
    pane(m.wall((-4.7, 17.6), (-7.3, 17.6)), 1.3, F3+.8, 1.9, 2.9, 3, 3, DARK)
    box = m.wall((1.45, -20.7), (4.55, -20.7))
    for z in (F1, F2, F3):
        pane(box, 1.55, z+.8, 1.9, 2.9, 3, 3, DARK)

    # Roof equipment and vents.
    m.box(-.65, -8.05, PENT, 1.2, 1.3, 1.45, metal("9ea3a4"), bottom=False)
    m.box(-5.6, 8.7, ROOF_N, 1.0, 1.0, .75, metal("a3a7a7"), bottom=False)
    for x, y, z, top in ((4.6, -12.1, PENT_S, 23.75), (5.15, -8.2, PENT_S, 23.8)):
        m.column(x, y, z, .14, top-z, metal("8c9192"), 6)
    for x, y in ((3.5, .3), (4.4, 1.2)):
        m.box(x, y, ROOF_N, .7, .7, .5, metal("9da2a3"), bottom=False)

    if m.detail:
        m.light(6.6, -4.9, 4.2, 4, "ffcf91", False)
