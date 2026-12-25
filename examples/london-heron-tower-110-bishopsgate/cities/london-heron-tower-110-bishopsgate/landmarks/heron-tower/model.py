"""Heron Tower, 110 Bishopsgate, City of London.

Local +Y faces the braced north front (NNE) and -X faces Bishopsgate.
Eleven three-storey office villages sit north of a stepped service core.
The plan is an OS OpenMap Local outline. Intermediate levels are estimates.
"""
from art import curtain, glass, metal, silvered, warm

PLACE = dict(
    name="Heron Tower",
    at=[-0.0809392, 51.5162422],
    angle=-28.8,
    group="attraction",
    view=[0, 0, 104, 16.85, 60, 172],
    detail=75,
    replace=[[(-25.9, -7.3), (-18.6, -7.3), (-18.6, -19.3), (-13.6, -19.3), (-13.6, -17.5), (25.9, -17.5), (25.9, 17.2), (-25.9, 17.2)]],
    lot=dict(ground=[[-26.4, -18], [-19.1, -18], [-19.1, -19.8], [-13.1, -19.8], [-13.1, -18],
                     [26.4, -18], [26.4, 17.8], [-26.4, 17.8]], surface="plaza"),
)

STEEL = metal("d3d9dc")
BAND = metal("bcc5ca")
RIB = metal("6f7c87")
CORE = metal("98a4ad")
SOLAR = metal("5a6c8c")
SLOT = glass("2c3841")
PANE = curtain("5b7486")
ATRIUM = curtain("3f5566")
CROWN = glass("4c6070")
SHAFT = glass("7fa3a8")
LOBBY = glass("46545d")
GLOW = warm("8a8272")
ROOM = warm("6d7f8a")
ROOF = metal("7d868c")
DARK = metal("343c43")

LOW = 13.2                          # three-storey entrance hall
VILLAGE = 13.8                      # three office storeys
STEP = LOW + 10 * VILLAGE           # 151.2, west shoulder
OFFICE = LOW + 11 * VILLAGE         # 165, top of the offices
SKY = 175                           # restaurant storeys on the east side
TOP, MAST = 202, 230                # published roof and tip

W, E = -25.9, 25.9
S, N = -7.3, 17.2                   # office block, core to the south
INNER, OUTER = 4.7, 21.3            # braced bays each side of the atrium
CW, CE, CS = -18.6, 25.1, -17.5     # core
LIFT = -19.3                        # glazed lift shaft, proud of the other stacks


def block(m, x0, x1, y0, y1, z0, z1, tint, top=ROOF):
    m.box((x0 + x1) / 2, (y0 + y1) / 2, z0, x1 - x0, y1 - y0, z1 - z0, tint, top=top, bottom=False)


def brace(m, w, a, b, z0, z1, t=1.05, out=.42):
    """A flat steel diagonal from (a, z0) up to (b, z1) on a wall."""
    pts = [(a, z0), (a, z0 + t * 1.3), (b, z1), (b, z1 - t * 1.3)]
    if a > b:
        ring = [pts[2], pts[3], pts[0], pts[1]]
    else:
        ring = [pts[0], pts[3], pts[2], pts[1]]
    m.quad(*[w.pt(s, z, out) for s, z in ring], STEEL)


def bay(m, side, top):
    """Braced north bay. Diagonals rise from the atrium to the outer edge."""
    x0, x1 = (INNER, OUTER) if side > 0 else (-OUTER, -INNER)
    block(m, x0, x1, N - 1.4, N - .5, 0, top, PANE, BAND)
    w = m.wall((x1, N - .5), (x0, N - .5))
    inner, outer = (w.length - .8, .8) if side > 0 else (.8, w.length - .8)
    for s in (.55, w.length - .55):
        w.box(s, 0, 1.1, 1.1, top, STEEL, 0, BAND)
    n = round((top - LOW) / VILLAGE)
    for k in range(n + 1):
        z = LOW + k * VILLAGE
        w.panel(w.length / 2, z - 1.1, w.length - 2, 1.1, STEEL, .4)
        if k < n:
            brace(m, w, inner, outer, z, z + VILLAGE - 1.1)
            if m.detail:
                for f in (1, 2):
                    w.panel(w.length / 2, z + f * VILLAGE / 3 - .95, w.length - 2, 1.05, BAND, .14)
    brace(m, w, inner, outer, .2, LOW - 1.1)
    if m.detail:
        for i in range(1, 8):
            w.panel(w.length * i / 8, LOW, .14, top - LOW, RIB, .09)


def flank(m, w, top, solid):
    """East or west office glass, banded at each village floor."""
    c = w.length / 2
    n = round((top - LOW) / VILLAGE)
    for k in range(n + 1):
        w.panel(c, LOW + k * VILLAGE - .95, w.length, .95, STEEL, .16)
        if m.detail and k < n:
            for f in (1, 2):
                w.panel(c, LOW + (k + f / 3) * VILLAGE - .4, w.length, .4, RIB, .1)
    w.box(solid, LOW - .9, 1, .8, top - LOW + 1.3, STEEL, .1)
    if m.detail:
        for i in range(1, 12):
            w.panel(w.length * i / 12, LOW, .16, top - LOW, RIB, .13)


def offices(m):
    # Glazed corners sit back from the braced bays.
    block(m, INNER, E, S, N - 1.4, 0, OFFICE, PANE)
    block(m, W, -INNER, S, N - 1.4, 0, STEP, PANE)
    bay(m, 1, OFFICE)
    bay(m, -1, STEP)
    for x, top in ((E - .35, OFFICE), (W + .35, STEP)):
        m.box(x, N - 1.75, 0, .8, .8, top + .4, STEEL, bottom=False)
    for a, b, top in (((E, N - 1.4), (OUTER, N - 1.4), OFFICE), ((-OUTER, N - 1.4), (W, N - 1.4), STEP)):
        w = m.wall(a, b)
        for k in range(round((top - LOW) / VILLAGE) + 1):
            w.panel(w.length / 2, LOW + k * VILLAGE - .95, w.length, .95, STEEL, .12)
    flank(m, m.wall((E, S), (E, N - 1.4)), OFFICE, 4.4)
    flank(m, m.wall((W, N - 1.4), (W, S)), STEP, 23)

    # Dark stacked atria between the bays, with one long roof light.
    y = N - 2.1
    block(m, -INNER, INNER, S, y, 0, OFFICE - .4, ATRIUM, None)
    w = m.wall((INNER, y), (-INNER, y))
    for k in range(12):
        w.panel(INNER, LOW + k * VILLAGE - .7, 2 * INNER, .7, RIB, .09)
        if m.detail and k < 11:
            for f in range(1, 6):
                w.panel(INNER, LOW + (k + f / 6) * VILLAGE, 2 * INNER, .16, RIB, .07)
    if m.detail:
        for s in (INNER * 2 / 3, INNER * 4 / 3):
            w.panel(s, LOW, .16, OFFICE - LOW - .6, RIB, .08)
    m.quad((-INNER, S, OFFICE - .1), (INNER, S, OFFICE + 3.2), (INNER, y, OFFICE + 3.2),
           (-INNER, y, OFFICE - .1), CROWN)
    m.tri((INNER, y, OFFICE - .4), (-INNER, y, OFFICE - .4), (INNER, y, OFFICE + 3.2), CROWN)
    if m.detail:
        for i in range(1, 8):
            v = S + (y - S) * i / 8
            m.beam((-INNER, v, OFFICE), (INNER, v, OFFICE + 3.3), .12, STEEL, 4)


def glass_room(m, x0, x1, y0, y1, z0, z1, storeys, nx, ny):
    """Set-back rooftop storeys with a light frame."""
    block(m, x0, x1, y0, y1, z0, z1, PANE)
    for a, b, n in (((x1, y0), (x1, y1), ny), ((x1, y1), (x0, y1), nx), ((x0, y1), (x0, y0), ny)):
        w = m.wall(a, b)
        w.panel(w.length / 2, z1 - .7, w.length, .95, STEEL, .12)
        for f in range(1, storeys):
            w.panel(w.length / 2, z0 + (z1 - z0) * f / storeys, w.length, .5, BAND, .1)
        for s in (.3, w.length - .3):
            w.panel(s, z0, .6, z1 - z0, STEEL, .14)
        if m.detail:
            for i in range(1, n):
                w.panel(w.length * i / n, z0, .15, z1 - z0, RIB, .08)


def rooftop(m):
    glass_room(m, -20.6, -INNER, S, N - 1.6, STEP, OFFICE, 3, 7, 10)
    glass_room(m, INNER, 20.6, S, N - 2.2, OFFICE, SKY, 2, 7, 10)
    # Cleaning cranes and plant.
    for x, y, z in ((-12.6, 5, OFFICE), (12.6, 4, SKY)):
        m.box(x, y, z, 4.6, 3, 1.5, DARK, bottom=False)
        m.beam((x - 4.5, y - 2, z + 1.9), (x + 4.5, y + 2.6, z + 2.1), .28, STEEL, 4)
    if m.detail:
        # Balustrades around the outdoor terraces.
        for ring, z in (([(-20.6, N - 1.6), (-20.6, N - .7), (-INNER, N - .7)], STEP),
                        ([(W + .3, S + .5), (W + .3, N - 1.7), (-20.8, N - 1.7)], STEP),
                        ([(E - .3, S + .5), (E - .3, N - 1.7), (20.8, N - 1.7)], OFFICE)):
            m.rail([(*p, z + 1.15) for p in ring], .07, STEEL, 4)


def core(m):
    # A continuous spine, then five lift and stair stacks stepping down eastward.
    block(m, CW, -2, -13, S, 0, TOP - 1.6, CORE)
    block(m, -2, 8.4, -13, S, 0, 190.8, CORE)
    block(m, 8.4, CE, -13, S, 0, 180, CORE)
    stacks = ((CW, -13.6, LIFT, TOP, SHAFT), (-12.5, -2.6, -16.7, TOP - 1.6, CORE),
              (-1.4, 7.8, -15.8, 190.8, SOLAR), (9, 16.6, -15.4, 180, CORE),
              (17.2, CE, CS, 183, CORE))
    for i, (x0, x1, y, top, tint) in enumerate(stacks):
        block(m, x0, x1, y, -13, 0, top, tint)
        w = m.wall((x0, y), (x1, y))
        if m.detail:
            for f in range(2, int(top / 4.6)):
                w.panel(w.length / 2, f * 4.6, w.length, .3, RIB if i != 2 else BAND, .07)
        w.panel(w.length / 2, top - .8, w.length, .8, BAND, .1)
    for a, b, top in (((-13.05, -14.6), 1.1, 200), ((-2, -14), 1.2, 190), ((8.4, -13.8), 1.2, 179.5),
                      ((16.9, -13.8), .6, 179.5)):
        block(m, a[0] - b / 2, a[0] + b / 2, a[1], -13, 0, top, SLOT)

    # Banded east end, clear of the office glass.
    w = m.wall((CE, CS), (CE, S))
    if m.detail:
        for f in range(2, 39):
            w.panel(2.3, f * 4.6, 4.4, .3, RIB, .07)

    # Open lift lattice up the Bishopsgate end of the core.
    w = m.wall((CW, S), (CW, LIFT))
    w.panel(2.9, LOW, 5.2, TOP - LOW - 3, SLOT, .06)
    if m.detail:
        for f in range(3, 43):
            w.panel(2.9, f * 4.6, 5.2, .55, BAND, .1)
            w.panel(8.8, f * 4.6, 5.6, .25, STEEL, .1)
    for s in (.4, 5.7, 11.7):
        w.panel(s, 0, .55, TOP - 1.7, STEEL, .15)

    # Braced steel lantern above the offices, with the mast at its street edge.
    w = m.wall((-2, S), (CW, S))
    mid = (OFFICE + TOP - 1.6) / 2
    w.panel(w.length / 2, OFFICE, w.length - 1, TOP - 2.4 - OFFICE, CROWN, .08)
    for s in (.5, w.length - .5):
        w.box(s, STEP, 1, .8, TOP - 1.6 - STEP, STEEL, .1)
    for z0, z1 in ((OFFICE, mid), (mid, TOP - 1.6)):
        w.panel(w.length / 2, z1 - 1, w.length - 1.6, 1, STEEL, .4)
        brace(m, w, .8, w.length - .8, z0, z1 - 1)
    v = m.wall((8.4, S), (-2, S))
    v.panel(v.length / 2, OFFICE, v.length - .6, 25, CROWN, .08)
    v.panel(v.length / 2, 190, v.length, .8, STEEL, .12)
    if m.detail:
        for wall, n, top in ((w, 8, TOP - 2.6), (v, 6, 190)):
            for i in range(1, n):
                wall.panel(wall.length * i / n, OFFICE, .16, top - OFFICE, BAND, .13)
            for z in range(170, int(top), 5):
                wall.panel(wall.length / 2, z, wall.length - 1, .22, BAND, .14)
    m.box(-7.5, -10, TOP - 1.6, 5, 2.4, 1.2, DARK, bottom=False)
    m.column(-16.6, -9, TOP - 1.6, .62, 1.6, STEEL, 8)
    m.column(-16.6, -9, TOP, .42, MAST - TOP, STEEL, 8, upper=.1)


def rooms(m):
    """A few occupied rooms, identical at both levels of detail."""
    faces = ((m.wall((E, S), (E, N - 1.4)), 33, 12), (m.wall((W, N - 1.4), (W, S)), 30, 12),
             (m.wall((OUTER, N - .5), (INNER, N - .5)), 33, 8),
             (m.wall((-INNER, N - .5), (-OUTER, N - .5)), 30, 8))
    for j, (w, floors, bays) in enumerate(faces):
        pitch = w.length / bays
        for f in range(floors):
            for i in range(1, bays - 1):
                if (f * 17 + i * 29 + f * i * 7 + j * 11) % 41 < 2:
                    w.panel(pitch * (i + .5), LOW + f * 4.6 + .5, pitch - .35, 2.9, ROOM, .06)
    # Lift cars in the glazed shaft.
    w = m.wall((CW, LIFT), (-13.6, LIFT))
    for z in (31, 74, 96, 143, 178):
        w.panel(2.5, z, 2.2, 3, ROOM, .06)


def entrance(m):
    """Steel portal bays, hall glazing and the canopy on Bishopsgate."""
    w = m.wall((W, N - 1.4), (W, S))
    w.panel(w.length / 2, .3, w.length - .6, LOW - 1.4, LOBBY, .08)
    step = w.length / 5
    for i in range(5):
        if i in (1, 2, 4):
            w.panel(step * (i + .5), .6, step - 1.7, 8.2, GLOW, .13)
        if m.detail:
            for z in (3.2, 5.9, 8.8):
                w.panel(step * (i + .5), z, step - 1.2, .16, RIB, .18)
    for i in range(6):
        w.box(min(max(step * i, .5), w.length - .5), 0, 1, .7, LOW - .9, STEEL, .1)
    # Blank panel where the entrance name board hangs.
    w.panel(step * .5, 5.2, step - 1.3, 5.6, DARK, .24)
    # The canopy stays inside the lot.
    w.box(w.length / 2 + 1, LOW - 1.9, w.length - 3, 1, .22, silvered("a9bcc3"), .5)

    for x0, x1 in ((INNER, OUTER), (-OUTER, -INNER)):
        w = m.wall((x1, N - .5), (x0, N - .5))
        w.panel(w.length / 2, .3, w.length - 2.2, LOW - 1.4, LOBBY, .08)
        for i in range(4):
            if (i + (x0 > 0)) % 2:
                w.panel(w.length * (i + .5) / 4, .6, 3, 6.4, GLOW, .13)
    w = m.wall((E, S), (E, N - 1.4))
    w.panel(w.length / 2, .3, w.length - .6, LOW - 1.4, LOBBY, .08)
    w = m.wall((INNER, N - 2.1), (-INNER, N - 2.1))
    w.panel(INNER, .5, 5.6, 5, GLOW, .13)
    m.light(-26.6, 5, 4, 9, "ffcf96")
    m.light(0, 17.6, 3, 8, "ffcf96")


def build(m):
    offices(m)
    rooftop(m)
    core(m)
    rooms(m)
    entrance(m)
