"""Princess Margaret Cancer Centre, 610 and 620 University Avenue, Toronto.

+X faces University Avenue, +Y runs along it toward Orde Street and -X backs onto Murray Street.
Plan outlines follow City of Toronto 3D Massing record 2495. Tier heights are storey-based estimates.
"""
from math import cos, pi, sin
from art import (ashlar, curtain, edges, glass, lit, metal,
                 standing_seam, warm)

# Upper outline, held 0.5 m inside the surveyed Murray Street wall because those floors overhang.
FOOTPRINT = [(-40.9, -18.5), (-37.4, -20.7), (-37.4, -23.6), (-32.9, -23.6), (-32.9, -27.2), (47.7, -27.2),
             (47.7, -16), (50.7, -16), (50.7, -8.6), (47.7, -8.6), (47.7, 41.2), (-33, 41.2),
             (-33, 37.7), (-37.5, 37.7), (-37.5, 34.7), (-40.9, 33)]

PLACE = dict(name="Princess Margaret Cancer Centre", at=[-79.3907, 43.6581], angle=17.1,
             group="attraction", view=[8, 4, 40, 17.75, 57, -122], detail=58,
             anchor=[0, 0, 98], replace=[FOOTPRINT],
             lot=dict(ground=[[-41.05, -19.5], [-38.2, -24.6], [-33.9, -28.2], [48.6, -28.2], [48.6, -17], [51.5, -17],
                              [51.5, -7.6], [48.6, -7.6], [48.6, 42.2], [-34, 42.2], [-41.05, 36]],
                      surface="plaza"))

PRECAST = "c9b8a2"          # blank panels, no procedural windows
PALE = "ddd0bd"
JOINT = "b09f8a"
ROOF = "b3a99b"
GRAVEL = "a49a8c"
TEAL = curtain("7fa9b4")
PANE = glass("54727e")
DARK = metal("3b3f45")
LOUVRE = metal("4c5157")
FRAME = metal("a3b1b5")
WHITE = metal("d6d9d6")
LIME = ashlar("cdbd9f")            # 620, the setback tower
LIMELT = ashlar("dfcda9")
SPANDREL = metal("4d5052")
OLD = ashlar("d9cfb9")             # 610, the 1915 street front
OLDLT = ashlar("e8dfca")
BRONZE = metal("38483f")
OFFICE = glass("4b555b")

# Levels, estimated by storey
SOFFIT, PODIUM, MECH, WARD, GARDEN, CROWN, TOP = 5, 26, 45, 55, 64.2, 78, 91.5

WEST = [(-41.4, 32), (-41, 33.4), (-40.2, 34.3), (-38.7, 34.7)]
SOUTHWEST = [(-38.7, -20.7), (-40.3, -20.1), (-41.2, -18.9), (-41.4, -17.6)]
SOUTH = SOUTHWEST[::-1] + [(-37.4, -20.7), (-37.4, -23.6), (-32.9, -23.6), (-32.9, -27.2)]
NORTH = [(-33, 41.2), (-33, 37.7), (-37.5, 37.7), (-37.5, 34.7)] + WEST[::-1]
NOSE = [(-12.7, -27.2), (-12.7, -20.8), (18, -20.8), (18, -27.2), (28.7, -27.2), (28.7, -23),
        (31.7, -23), (31.7, -21.5), (34.7, -21.5), (34.7, -20.7), (37.7, -20.7), (37.7, -4.2),
        (34.7, -4.2), (34.7, -3.4), (31.7, -3.4), (31.7, -1.9), (28, -1.9), (28, 1.15)]

PODIUM_RING = SOUTH + [(42.7, -27.2), (42.7, 1.15), (11.8, 1.15), (11.8, 41.2)] + NORTH
TOWER_RING = SOUTH + NOSE + [(5.5, 1.15), (5.5, 41.2)] + NORTH
WARD_RING = SOUTH + NOSE + [(-5.5, 1.15), (-5.5, -2.3), (-21.7, -2.3), (-21.7, 41.2)] + NORTH
CROWN_RING = [(-37.4, -23.6), (-15.1, -23.6), (-15.1, -18.1), (18, -18.1), (18, -27.2),
              (24.2, -27.2), (24.2, -23), (31.7, -23), (31.7, -1.9), (23.3, -1.9), (23.3, 1.15),
              (17.9, 1.15), (17.9, -2.1), (-3.1, -2.1), (-3.1, -4.7), (-24.1, -4.7),
              (-24.1, 37.8), (-27.8, 37.8), (-27.8, 41.2), (-33, 41.2), (-33, 37.7), (-37.4, 37.7)]


def bow(offset=0., base=37.7, n=8):
    """The curved bay over University Avenue, from south to north."""
    y0, half, deep = -12.45, 4.55, 2.35
    return [(base + (deep + offset)*cos(-pi/2 + pi*i/n), y0 + (half + offset)*sin(-pi/2 + pi*i/n))
            for i in range(n + 1)]


def glazed(m, face, z, top, floors, a=.3, b=None, tint=TEAL, pitch=2.2):
    """Ribbon glazing. The material varies its own occupied rooms after dark."""
    b = face.length - .3 if b is None else b
    if b - a < .5:
        return
    h = (top - z)/floors
    for i in range(floors):
        face.panel((a+b)/2, z + i*h + .75, b - a, h - .95, tint, .07)
    if m.detail and b - a > 3:
        n = max(2, round((b-a)/pitch))
        for i in range(n + 1):
            face.panel(a + (b-a)*i/n, z + .6, .13, top - z - .7, FRAME, .11)


def louvres(m, face, z, top, a=.15, b=None, n=4):
    b = face.length - .15 if b is None else b
    if b - a < .4:
        return
    face.panel((a+b)/2, z, b - a, top - z, LOUVRE, .06)
    for i in range(n + 1 if m.detail else 0):
        face.box((a+b)/2, z + (top-z-.32)*i/n, b - a, .4, .32, FRAME, .15)


def tower(m):
    # Street level is recessed behind the Murray Street columns.
    m.prism([(-30.8, -27.2), (42.7, -27.2), (42.7, 1.15), (11.8, 1.15), (11.8, 41.2), (-30.8, 41.2)],
            0, SOFFIT, PRECAST, cap=False)
    m.cap(PODIUM_RING[::-1], SOFFIT, PRECAST)
    street = m.wall((-30.8, 41.2), (-30.8, -27.2))
    for i in range(9):
        street.panel(5 + i*7.3, .5, 5.2, 3.7, warm("a48f70") if i in (2, 5) else PANE, .08)
    for y in (34, 28.1, 16.1, 7.1, -1.9, -13.9, -19.9):
        m.box(-34.7, y, 0, 1.35, 1.35, SOFFIT, PALE, top=False, bottom=False)
    m.prism(PODIUM_RING, SOFFIT, PODIUM, PRECAST, GRAVEL)
    m.prism(TOWER_RING, PODIUM, WARD, PRECAST, GRAVEL)
    m.prism(WARD_RING, WARD, CROWN, PRECAST, ROOF)
    m.prism(CROWN_RING, CROWN, TOP, PRECAST, ROOF)
    if m.detail:
        for ring, z in ((CROWN_RING, TOP), (WARD_RING, CROWN)):
            for face in m.walls(ring):
                if face.length > 1.5:
                    face.box(face.length/2, z, face.length, .45, .55, PALE, -.23)

        joints(m)
    west(m)
    south(m)
    avenue(m)
    north_and_court(m)


def joints(m):
    """Thin storey joints on the largest blank precast piers."""
    for a, b, z, top in (((-37.4, -23.6), (-32.9, -23.6), 9, TOP), ((37.7, -20.7), (37.7, -17), PODIUM, CROWN),
                         ((37.7, -7.9), (37.7, -4.2), PODIUM, CROWN), ((18, -27.2), (28.7, -27.2), PODIUM, CROWN),
                         ((-29.8, -27.2), (-12.7, -27.2), 9, WARD), ((-12.7, -27.2), (42.7, -27.2), 9, PODIUM),
                         ((34.7, -21.5), (34.7, -20.7), PODIUM, CROWN), ((37.7, -4.2), (34.7, -4.2), PODIUM, CROWN),
                         ((24.2, -27.2), (24.2, -23), CROWN, TOP), ((31.7, -23), (31.7, -17), CROWN, TOP),
                         ((31.7, -7.9), (31.7, -1.9), CROWN, TOP)):
        w = m.wall(a, b)
        while z < top - 1:
            w.panel(w.length/2, z, w.length, .12, JOINT, .03)
            z += 4.6


def west(m):
    """Murray Street: glass bays, a transfer truss and a curved glass upper block."""
    face = m.wall((-41.4, 32), (-41.4, -17.6))
    s = face.length
    louvres(m, face, 6.2, 12.6, 1, s - 1, 4)
    for a, b in ((.4, 8.4), (12.5, 23.6), (26, 37.1), (41.2, s - .4)):
        glazed(m, face, 13, MECH, 7, a, b)
    face.panel(s/2, 13, 2, MECH - 13, DARK, .08)
    for j, q in enumerate((10.45, s - 10.45)):
        for f in range(7):
            for k in (-.8, .8):
                on = (f*5 + j*3 + (k > 0)) % 9 == 2
                if m.detail or on:
                    face.panel(q + k, 14.2 + f*4.57, .85, 1.7, warm("a1907a") if on else PANE, .08)
    louvres(m, face, MECH + .3, WARD - .4, .3, s - .3, 5)
    for a, b in ((8, s/2), (s - 8, s/2)):
        m.beam(face.pt(a, WARD - .8, .55), face.pt(b, MECH + .7, .55), .5, PALE, 4)
    for q in (3, 8, s/2 - 1.6, s/2 + 1.6, s - 8, s - 3):
        face.box(q, MECH + .2, .65, .6, 9.6, PALE, .25)
    glazed(m, face, WARD, CROWN, 5, .1, s - .1)
    for ring in (SOUTHWEST[::-1], WEST[::-1]):
        for a, b in zip(ring, ring[1:]):
            glazed_curve(m, m.wall(a, b))
    # Penthouse louvres and the round stair rising through the glass.
    roof = m.wall((-37.4, 37.7), (-37.4, -23.6))
    louvres(m, roof, CROWN + 4, TOP - 2.2, 4, 24, 5)
    louvres(m, roof, CROWN + 4, TOP - 2.2, 36, 56, 5)
    m.column(-39.6, 7, 59, 3.1, 21, TEAL, 16, cap=False)
    m.column(-39.6, 7, 80, 3.1, 6, LOUVRE, 16, cap=ROOF)
    m.column(-39.6, 7, 58.4, 3.25, .6, FRAME, 16)
    if m.detail:
        for z in (63.4, 67.9, 72.4, 76.9, 80, 81.8, 83.6, 85.5):
            m.column(-39.6, 7, z, 3.25, .35, FRAME, 16)


def glazed_curve(m, w):
    s = w.length
    for z, top, floors in ((13, MECH, 7), (WARD, CROWN, 5)):
        h = (top - z)/floors
        for i in range(floors):
            w.panel(s/2, z + i*h + .75, s, h - .95, TEAL, .06)
    w.panel(s/2, MECH + .3, s, 9.3, LOUVRE, .06)
    w.panel(s/2, 6.2, s, 6.4, LOUVRE, .06)


def south(m):
    pier = m.wall((-37.4, -23.6), (-15.1, -23.6))
    louvres(m, pier, CROWN + 4.5, TOP - 2, 1, 4, 3)
    wing = m.wall((-32.9, -27.2), (-12.7, -27.2))
    glazed(m, wing, WARD, CROWN, 5)
    wing.panel(1.5, 7, 1.5, WARD - 8, TEAL, .08)
    if m.detail:
        for i in range(10):
            wing.box(1.5, 9 + i*4.6, 1.9, .8, .4, FRAME, .3)
    back = m.wall((-12.7, -20.8), (18, -20.8))
    glazed(m, back, PODIUM, MECH, 4, 1, 29.7)
    louvres(m, back, MECH + .4, WARD - .5, 1, 29.7, 4)
    glazed(m, back, WARD, CROWN, 5)
    louvres(m, m.wall((-15.1, -18.1), (18, -18.1)), CROWN + 4, TOP - 2, 13, 31, 5)
    # A narrow sloped rooflight lies on the ledge below the penthouse.
    m.quad((-7, -20.3, CROWN+.4), (1, -20.3, CROWN+.4), (1, -18.2, CROWN+1.4), (-7, -18.2, CROWN+1.4),
           glass("82b3b8"))


def avenue(m):
    # Alternating masonry blades and glass slots flank the curved bay.
    for a, b in (((28.7, -27.2), (28.7, -23)), ((28.7, -23), (31.7, -23)), ((31.7, -21.5), (34.7, -21.5)),
                 ((34.7, -3.4), (31.7, -3.4)), ((31.7, -1.9), (28, -1.9)), ((28, -1.9), (28, 1.15))):
        w = m.wall(a, b)
        glazed(m, w, PODIUM, MECH, 4)
        louvres(m, w, MECH, WARD, n=4)
        glazed(m, w, WARD, CROWN, 5)
    front = bow()
    m.prism(front, PODIUM, CROWN, FRAME, cap=False)
    for a, b in edges(front):
        w = m.wall(a, b)
        if abs(a[0] - b[0]) < .01 and w.length > 5:
            continue
        for z, top, floors in ((PODIUM, 35.5, 2), (35.5, MECH, 2), (WARD, CROWN, 5)):
            h = (top - z)/floors
            for i in range(floors):
                w.panel(w.length/2, z + i*h + .3, w.length - .08, h - .45, TEAL, .05)
        w.panel(w.length/2, MECH, w.length, WARD - MECH, LOUVRE, .05)
    rings = [35.2, MECH, 47.5, 50, 52.5, WARD - .3] if m.detail else [MECH, WARD - .3]
    for z in rings:
        ledge(m, z, .42, .4, FRAME)
    # Rounded crown: a dark open gallery with broad louvres and a pale curved cap.
    gallery = [(28, -17), *bow(-.9), (28, -7.9)]
    m.prism(gallery, CROWN, 83.6, DARK, cap=False)
    m.box(38.6, -12.45, CROWN, 1.7, 2.6, 5.6, PRECAST, top=False, bottom=False)
    cap = [(28, -17), *bow(.1), (28, -7.9)]
    m.prism(cap, 83.6, 88.6, LOUVRE, cap=False, bottom=True)
    for z in ([83.5, 84.9, 86.3, 87.7] if m.detail else [83.5, 86.3]):
        ledge(m, z, .45, .5, WHITE, 28)
    inner = [(28, -15.2), *[(37.7 + (x-37.7)*.25, -12.45 + (y+12.45)*.6) for x, y in bow(.1)], (28, -9.7)]
    m.prism(cap, 88.6, 90.6, standing_seam("d5d1c6"), roof=inner)
    podium_front(m)


def ledge(m, z, out, h, tint, back=37.7):
    ring = bow(out)
    if back < 37:
        ring = [(back, ring[0][1])] + ring + [(back, ring[-1][1])]
    m.prism(ring, z, z + h, tint, bottom=True)


def north_and_court(m):
    # North flank above the narrow light slot between the two buildings.
    slot = m.wall((28, 1.15), (5.5, 1.15))
    glazed(m, slot, PODIUM, MECH, 4)
    louvres(m, slot, MECH + .3, WARD - .4)
    glazed(m, m.wall((28, 1.15), (-5.5, 1.15)), WARD, CROWN, 5)
    louvres(m, m.wall((17.9, -2.1), (-3.1, -2.1)), CROWN + 4, TOP - 2, 2, 19, 5)
    glazed(m, m.wall((5.5, 1.15), (5.5, 41.2)), PODIUM, WARD, 6)
    orde = m.wall((5.5, 41.2), (-33, 41.2))
    glazed(m, orde, PODIUM, MECH, 4)
    louvres(m, orde, MECH + .4, WARD - .5)
    glazed(m, orde, WARD, CROWN, 5, 27.5, 38.2)
    base = m.wall((11.8, 41.2), (-33, 41.2))
    glazed(m, base, 6.5, PODIUM, 4, 1, 43.8)
    # Sixteenth-floor garden wraps a court at the fourteenth floor.
    terrace = [(-21.7, 21), (-5.5, 21), (-5.5, 1.15), (5.5, 1.15), (5.5, 41.2), (-21.7, 41.2)]
    m.prism(terrace, WARD, GARDEN, PRECAST, "b2a08d")
    for a, b in (((5.5, 1.15), (5.5, 41.2)), ((5.5, 41.2), (-21.7, 41.2)),
                 ((-21.7, 21), (-5.5, 21)), ((-5.5, 21), (-5.5, 1.15))):
        w = m.wall(a, b)
        glazed(m, w, WARD, GARDEN, 2)
        w.box(w.length/2, GARDEN, w.length, .4, 1.15, PALE, -.2)
    glazed(m, m.wall((-21.7, 21), (-21.7, 41.2)), GARDEN, CROWN, 3)
    glazed(m, m.wall((-21.7, -2.3), (-21.7, 21)), WARD, CROWN, 5)
    glazed(m, m.wall((-5.5, -2.3), (-21.7, -2.3)), WARD, CROWN, 5)
    # Court rooflight with a raised spine and planted borders.
    m.box(-13.6, 9.2, WARD + .02, 15.6, 22.6, .22, "5f7550", bottom=False)
    m.box(-13.4, 8.6, WARD + .2, 9.4, 17.4, 1.5, glass("6fa3a8"), bottom=False)
    m.box(-13.4, 8.6, WARD + 1.7, 3.3, 15, 1.1, WHITE, top=glass("a7c7c6"), bottom=False)
    if m.detail:
        for y in range(7):
            m.box(-13.4, .6 + y*2.67, WARD + 1.7, 9.5, .16, .14, FRAME, bottom=False)
        for i in range(7):
            for x in (-20.2, -7):
                m.column(x, 0 + i*3.1, WARD + .24, .8, .7, "839257" if i % 2 else "a88f54", 7, .55)
    # White folded canopy, seating beds and planting on the garden deck.
    if m.detail:
        for i in range(5):
            for j in range(7):
                x, y = -19.2 + i*2.15 + (j % 2)*.7, 23.4 + j*2.35
                m.column(x, y, GARDEN + 2.7, 1.25, .75, WHITE, 6, 0)
        for x, y in ((-19.2, 23.4), (-10, 23.4), (-19.2, 37.5), (-10, 37.5)):
            m.column(x, y, GARDEN, .13, 2.8, FRAME, 6, cap=False)
    else:
        m.box(-14.5, 30.4, GARDEN + 2.7, 11.2, 16.2, .7, WHITE)
    for x, y, w, d in ((-5, 35.5, 4, 2.4), (-2.6, 27, 3.6, 3), (2.2, 33, 2, 5), (2.4, 21, 2, 4),
                       (1.8, 11.2, 2.4, 4), (-3, 17, 1.7, 3.2)):
        m.box(x, y, GARDEN, w, d, .65, PALE, top="657b4c", bottom=False)
    if m.detail:
        for x, y in ((-5.6, 35.5), (-3, 27.2), (2.2, 31.7), (2.2, 34.4), (2.4, 21), (1.8, 11)):
            m.tree(x, y, GARDEN + .65, 2.8)


def oval(x0, x1, y0, y1, n=5):
    """Stadium plan from survey bounds, counterclockwise."""
    w, d = x1 - x0, y1 - y0
    r = min(w, d)/2
    ends = ((x1 - r, (y0+y1)/2, -pi/2), (x0 + r, (y0+y1)/2, pi/2)) if w > d else \
           (((x0+x1)/2, y1 - r, 0), ((x0+x1)/2, y0 + r, pi))
    return [(x + r*cos(a + pi*i/n), y + r*sin(a + pi*i/n)) for x, y, a in ends for i in range(n + 1)]


def rooftop(m):
    # Three rounded exhaust enclosures. The survey maximum belongs to the highest outlets.
    for bounds, top, flues in (
            ((21.1, 25.4, -18.7, -6.1), 96.8, [(23.25, y) for y in (-16, -13.7, -11.2, -8.6)]),
            ((-35.8, -24.9, -14, -10.3), 96.2, [(x, -12.2) for x in (-33.4, -31.2, -29, -26.8)]),
            ((-22.1, -18.4, -16.8, -10.4), 96.8, [(-20.25, -15), (-20.25, -12.2)])):
        ring = oval(*bounds)
        m.prism(ring, TOP, top - .5, PALE, GRAVEL)
        for x, y in flues:
            m.column(x, y, top - .5, .85, 97.9 - top + .5, WHITE, 10 if m.detail else 6, cap=DARK)
    m.column(-26, -17.6, TOP, .1, 5.4, WHITE, 5)
    m.column(-26, -17.6, TOP + 5.4, .24, .4, lit("ff4937"), 6)
    # Open cooling yard with fans and a braced steel screen on the Murray Street wing.
    m.box(-30.7, 23.4, TOP, 7.2, 18.5, 2.3, metal("b7bebf"), top=metal("949b9d"), bottom=False)
    fans = [(-30.7, y, 2.7, TOP + 2.3) for y in (17.2, 23.4, 29.6)] + \
           [(-27.6, -20.9, 1.5, TOP + 1.9), (-23.9, -20.9, 1.5, TOP + 1.9)]
    m.box(-25.7, -20.9, TOP, 7.4, 3.8, 1.9, metal("8ba0ac"), bottom=False)
    for x, y, r, z in fans:
        m.column(x, y, z, r, .75, WHITE, 16 if m.detail else 8, cap=DARK)
        if m.detail:
            for a in range(3):
                m.box(x, y, z + .8, 2*r - .4, .42, .1, WHITE, a*pi/3 + .2, bottom=False)
    for x in (-36.4, -25.2):
        for z in (TOP + .7, TOP + 3.6):
            m.beam((x, 11.8, z), (x, 35, z), .22, PALE, 4)
        for i in range(7 if m.detail else 0):
            y = 11.8 + i*23.2/6
            m.beam((x, y, TOP), (x, y, TOP + 3.6), .18, PALE, 4)
            if i < 6:
                a, b = (TOP + .7, TOP + 3.6) if i % 2 else (TOP + 3.6, TOP + .7)
                m.beam((x, y, a), (x, y + 23.2/6, b), .15, PALE, 4)
    m.box(-31, 7.2, TOP, 9, 3, 2, PALE, top=GRAVEL, bottom=False)
    if m.detail:
        for x, y in ((3, -7), (9.5, -6), (3.4, -14.6), (-8, -11)):
            m.box(x, y, TOP, 1.3, 1.3, .9, WHITE, top=PANE, bottom=False)


def podium_front(m):
    """The 1915 street front kept before the hospital, with its rebuilt glass roof."""
    x0, x1, y0, y1 = 42.7, 47.2, -27.2, 1.15
    cy = -12.45
    m.box((x0+x1)/2, (y0+y1)/2, 0, x1-x0, y1-y0, 21, OLD, top=False, bottom=False)
    m.box((x0+x1)/2-.1, (y0+cy-1.7)/2, 21, x1-x0-.6, cy-1.7-y0-.5, 5, OLD, top=GRAVEL, bottom=False)
    m.box((x0+x1)/2-.1, (y1+cy+1.7)/2, 21, x1-x0-.6, y1-cy-1.7-.5, 5, OLD, top=GRAVEL, bottom=False)
    m.box(45, cy, 21, 3.4, 3.4, 4.2, TEAL, bottom=False)
    m.box(45.3, (y0+y1)/2, 20.7, 5.8, y1-y0+.5, .55, BRONZE)
    m.box(45.1, (y0+y1)/2, 19.4, 5, y1-y0+.1, 1.3, OLDLT, top=False)
    m.box(45.1, (y0+y1)/2, 0, 5.1, y1-y0, 1.1, OLDLT)
    m.box(45.1, (y0+y1)/2, 6, 5, y1-y0, .55, OLDLT)
    face = m.wall((x1, y0), (x1, y1))
    s = face.length/2
    # Giant order in the centre and paired pilasters at both pavilions.
    for u in (-7.5, -2.5, 2.5, 7.5):
        x, y = face.xy(s+u, .1)
        m.column(x, y, 6.5, .78, 12, OLDLT, 12 if m.detail else 7, .67, cap=False)
        face.box(s+u, 18.4, 1.95, 1.3, 1, OLDLT, .1)
        if m.detail:
            face.box(s+u, 6.5, 1.8, 1.2, .5, OLDLT, .15)
    for u in (-13.5, -9.1, 9.1, 13.5):
        face.box(s+u, 1.1, 1.25, .7, 18.3, OLDLT, .1, top=False)
    for j, u in enumerate((-11.3, -5, 0, 5, 11.3)):
        for f, z in enumerate((2, 7.7, 11.8, 15.9)):
            if j == 2 and f == 0:
                continue
            on = (j*3 + f*5) % 11 in (2, 7)
            if m.detail:
                face.panel(s+u, z-.25, 2.15, 3.2, OLDLT, .05)
            face.panel(s+u, z, 1.6, 2.7, warm("a78f70") if on else glass("476963"), .09)
    attic = m.wall((x1-.4, y0), (x1-.4, y1))
    for j, u in enumerate((-11.3, -5.3, 5.3, 11.3)):
        attic.panel(s+u, 21.8, 1.4, 2, warm("a78f70") if j == 1 else glass("476963"), .06)
        if m.detail:
            for k in (-1.1, 1.1):
                attic.box(s+u+k, 21.3, .5, .55, 2.8, OLDLT, .2)
            if j in (0, 3):
                a, b, c = (attic.pt(s+u+k, z, .55) for k, z in ((-1.6, 24.1), (1.6, 24.1), (0, 25.1)))
                m.tri(a, b, c, OLDLT)
                for p, q in ((a, c), (c, b)):
                    m.beam(p, q, .17, OLDLT, 4)
            else:
                arch = [attic.pt(s+u-1.6*cos(pi*i/6), 24.1+sin(pi*i/6), .5) for i in range(7)]
                m.rail(arch, .19, OLDLT, 4)
    if m.detail:
        for i in range(24):
            face.box(.7 + i*(face.length-1.4)/23, 20.2, .35, .9, .5, BRONZE, .45)
    # Projecting entrance. Its frieze and pediment remain plain.
    for y in (-15.2, -13.9, -11, -9.7):
        m.column(49.7, y - .15, 1, .42, 4.7, OLDLT, 10 if m.detail else 6, cap=False)
    m.box(49.1, -12.3, 0, 3.2, 7.4, 1, OLDLT, bottom=False)
    m.box(49.1, -12.3, 5.7, 3.2, 7.4, 1.3, OLDLT)
    for a, b in ((-16, -13), (-8.6, -11.6)):
        lo, hi = sorted((a, b))
        zl, zh = (7, 8.6) if a == lo else (8.6, 7)
        m.quad((50.7, lo, 7), (50.7, hi, 7), (50.7, hi, zh), (50.7, lo, zl), OLDLT)
        m.quad((47.7, lo, zl), (50.7, lo, zl), (50.7, hi, zh), (47.7, hi, zh), OLD)
    face.panel(s + .6, 1, 3, 4.4, warm("b99c73"), .1)
    m.light(50.2, -12.3, 4.8, 6, "ffd2a0")
    # Glass barrel between the preserved front and the curved tower bay.
    n = 10 if m.detail else 6
    arc = [(cy + 8.2*cos(pi*i/n), PODIUM + 3.6*sin(pi*i/n)) for i in range(n + 1)]
    for (ya, za), (yb, zb) in zip(arc, arc[1:]):
        m.quad((37.7, ya, za), (44.2, ya, za), (44.2, yb, zb), (37.7, yb, zb), glass("8fbcc0"))
        m.tri((44.2, cy, PODIUM), (44.2, yb, zb), (44.2, ya, za), glass("8fbcc0"))
    if m.detail:
        for x in (39.8, 42, 44.25):
            m.rail([(x, y, z + .06) for y, z in arc], .11, FRAME, 4)
        for y, z in arc[1:-1]:
            m.beam((44.3, cy, PODIUM), (44.3, y, z), .08, FRAME, 4)


def bays(m, face, z, floors, columns, seed, fh=3.75, width=1.35, tall=()):
    """Paired sash windows. The same rooms glow at each distance."""
    for i, u in enumerate(columns):
        strip = i in tall
        if strip or not m.detail:
            face.panel(u, z + .8, width, floors*fh - 1.3, SPANDREL if strip else OFFICE, .06)
        for f in range(floors):
            on = (seed*7 + i*11 + f*5 + i*f*3) % 13 in (1, 6)
            if m.detail or on:
                face.panel(u, z + .85 + f*fh, width, 2.25, warm("a79479") if on else OFFICE, .1)
            if m.detail and not strip:
                face.panel(u, z + .62 + f*fh, width + .25, .2, LIMELT, .1)


def pairs(*centres, gap=.9):
    return [c + k for c in centres for k in (-gap, gap)]


def setback_tower(m):
    """620 University Avenue: stepped limestone ranges with vertical window strips."""
    fh = 3.75
    ranges = [
        # x0, x1, y0, y1, base, top
        (11.8, 47.0, 35.2, 41.2, 0, 26.25), (12.5, 47.1, 1.2, 35.2, 0, 41.25),
        (12.5, 46.8, 7, 29.4, 41.25, 49.5), (18.5, 40.8, 1.6, 35, 41.25, 64),
        (25.2, 37.4, 3, 33.6, 64, 70.5)]
    for x0, x1, y0, y1, z, top in ranges:
        m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, LIME, top="b8ae9c", bottom=False)
        if m.detail:
            for f in m.walls([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]):
                f.box(f.length/2, top - .15, f.length + .3, .5, .75, LIMELT, -.08)
                f.panel(f.length/2, top - 1.5, f.length, .3, LIMELT, .06)
    front = m.wall((47.1, 1.2), (47.1, 35.2))
    mid = 17
    front.box(mid, 0, 34, 1, 1.4, metal("5a5750"), 0)
    for u in (0.8, 5.6, 11.4, 22.6, 28.4, 33.2):
        front.box(u, 1, 1.1, .55, 39.7 if 5 < u < 29 else 37, LIMELT, .05)
    bays(m, front, 9.2, 8, pairs(3.2, 8.5, 25.5, 30.8), 2, tall=(2, 3, 4, 5))
    bays(m, front, 9.2, 8, (14.3, 17, 19.7), 5, tall=(0, 1, 2))
    bays(m, front, 1.4, 2, pairs(3.2, 8.5, 25.5, 30.8), 3)
    front.box(mid, 8.6, 34, .75, .6, LIMELT, .05)
    front.box(mid, 39.8, 23.4, .9, .6, LIMELT, .1)
    # Plain framed entrance, with its name panel left blank.
    front.box(mid, 1, 6.2, 1, 7.7, LIMELT, .1)
    front.panel(mid, 1.2, 4, 5.3, warm("93785a"), .64)
    front.panel(mid, 6.9, 4.8, 1, DARK, .64)
    if m.detail:
        for k in (-1, 0, 1):
            front.panel(mid + k, 1.2, .12, 5.3, DARK, .69)
    m.light(*front.xy(mid, 1.6), 4, 6, "ffcf97")
    wing = m.wall((47, 35.2), (47, 41.2))
    bays(m, wing, 1.2, 6, (3.3,), 4)

    centre = m.wall((46.8, 7), (46.8, 29.4))
    bays(m, centre, 41.4, 2, pairs(2.7, 19.7) + [8.5, 11.2, 13.9], 6, tall=range(7))
    upper = m.wall((40.8, 1.6), (40.8, 35))
    bays(m, upper, 41.4, 5, pairs(2.8, 30.6), 1)
    bays(m, upper, 49.2, 3, pairs(8.6, 24.8) + [14, 16.7, 19.4], 8, tall=range(7))
    top = m.wall((37.4, 3), (37.4, 33.6))
    bays(m, top, 64.1, 1, (3.5, 5.6, 7.7, 13.2, 15.3, 17.4, 22.9, 25, 27.1), 9, 4.2, 1, range(9))
    for u in (12.3, 21.1):
        upper.box(u, 49.5, .9, .6, 15.2, LIMELT, .05)

    # The Orde Street end repeats the setback and its central vertical strip.
    side = m.wall((47, 41.2), (11.8, 41.2))
    bays(m, side, 1.2, 6, (3.5, *pairs(10, 27), 16.5, 18.6, 20.7, 32.4), 7, tall=(1, 2, 5, 6, 7))
    shoulder = m.wall((47.1, 35.2), (12.5, 35.2))
    bays(m, shoulder, 26.4, 4, (3.2, *pairs(9.6, 25), 15.2, 17.3, 19.4, 31.4), 1, tall=(3, 4, 5))
    high = m.wall((40.8, 35), (18.5, 35))
    bays(m, high, 41.4, 6, (*pairs(3.8, 18.5), 9, 11.15, 13.3), 4, tall=(2, 3, 4))
    # Rear and southern returns above the shared slot.
    rear = m.wall((12.5, 35.2), (12.5, 1.2))
    bays(m, rear, 26.4, 4, pairs(4, 10.5, 17, 23.5, 30), 3)
    bays(m, m.wall((18.5, 35), (18.5, 1.6)), 49.4, 4, pairs(4, 10.5, 16.7, 23, 29.5), 5)
    bays(m, m.wall((18.5, 1.6), (40.8, 1.6)), 41.4, 6, pairs(4, 11.2, 18.4), 6)
    # Rooftop plant and duct bank.
    m.box(28.8, 25, 70.5, 4.6, 5, 2.6, LIMELT, top=ROOF, bottom=False)
    m.column(34, 12, 70.5, 1.25, 3.2, WHITE, 12 if m.detail else 7)
    m.box(29.8, 10.6, 70.5, 2.6, 8, 1, metal("bfc4c3"), bottom=False)
    if m.detail:
        for i in range(4):
            m.beam((27.3 + i*.8, 14, 70.9), (27.3 + i*.8, 21, 70.9), .24, WHITE, 5)
        for y in (5, 11, 17, 23, 29.5):
            m.box(44, y, 41.25 if not 7 < y < 29.4 else 49.5, 1.5, 1.5, 1, LIMELT, top=PANE, bottom=False)


def build(m):
    tower(m)
    rooftop(m)
    setback_tower(m)
