"""Boston Center for the Arts, Artist Studios Building, 549-551 Tremont Street.

The survey anchors a building at its centroid, which here falls in the open
court, so the replacement mask is a small square at that point.

The local X axis follows the Tremont Street front and Y runs back from it.
Heights start at the sidewalk. The rear court lies about 1.6 m lower.
"""
from math import cos, pi, sin
from art import brick, glass, metal, warm, window
from architecture import mechanical

# Survey outline, squared to the street. Front range, then two wings.
W, E, S = -19.07, 19.51, -12.41
IN_W, IN_E, COURT = -7.42, 8.94, -.34
N_W, N_E = 16.53, 16.29
OUTLINE = [(W, S), (E, S), (E, N_E), (IN_E, N_E), (IN_E, COURT), (IN_W, COURT), (IN_W, N_W), (W, N_W)]

PLACE = dict(name="BCA Artist Studios Building", at=[-71.0717716, 42.3444074], angle=19.98,
             group="building", view=[0, -3, 8, 19.15, 54, 8], anchor=[0, -6, 20],
             detail=64, replace=[[0, 0, 1.6, 1.6]],
             # The Cyclorama record repeats this footprint. Clip only our three ranges
             # and a thin strip at the front, short of the Cyclorama's side wall at 19.33.
             buildingCut=[[.16, -6.58, 38.88, 12.66], [0, -13.03, 38.56, .24],
                          [-13.27, 8.0, 11.96, 16.5], [14.15, 7.95, 10.9, 16.4]])

BRICK = brick("a9705f")
CORBEL = brick("8f5b4c")
YARD = brick("b5947f")
HOOD = "85503f"
STONE = "cfc3b2"
BASE = "a59b90"
FRAME = "c3c6bc"
IRON = metal("3c4348")
ROOF = "555b60"
WING_ROOF = "5d6368"
PAD = "aaa9a2"
SHOPFRAME = "34463f"
DARK = glass("465866")
SHOPGLASS = glass("41515a")
ROOM = [window("536370"), window("5b6468")]
SHOPLIGHT = warm("5b6262")
EAVE, CROWN, WING = 15.85, 16.25, 18.5
SILLS = (4.95, 8.42, 11.86)


def occupied(bay, floor, side):
    """The same rooms are in use at both detail levels."""
    return (bay * bay * 5 + bay * 3 + floor * floor * 7 + floor * 4 + side * 0) % 13 in (0, 4, 9)


def pane(bay, floor, side):
    return ROOM[(bay + floor) % 2] if occupied(bay, floor, side) else DARK


def opening(m, w, s, z, width, h, tint):
    """Double-hung sash under a shallow brick arch."""
    if not m.detail:
        w.panel(s, z, width, h, tint, .05)
        return
    rise, n = .3, 4
    spring = z + h - rise

    def arc(t, grow, out):
        a = pi * t / n
        return w.pt(s + (width / 2 + grow) * cos(a), spring + (rise + grow) * sin(a), out)
    w.panel(s, z, width, h - rise, tint, .05)
    centre = w.pt(s, spring, .05)
    for i in range(n):
        m.tri(centre, arc(i, 0, .05), arc(i + 1, 0, .05), tint)
        m.quad(arc(i, 0, .11), arc(i, .24, .11), arc(i + 1, .24, .11), arc(i + 1, 0, .11), HOOD)
    for side in (-1, 1):
        w.panel(s + side * (width / 2 + .12), spring - .22, .28, .26, HOOD, .11)
        w.panel(s + side * (width / 2 - .04), z, .08, h - rise, FRAME, .085)
    w.panel(s, z + h * .5, width, .1, FRAME, .085)
    w.panel(s, spring - .03, width, .07, FRAME, .08)
    w.box(s, z - .2, width + .3, .22, .18, STONE, .1)


def cornice(m, w):
    """Corbel table, plain brick frieze and the dark metal gutter."""
    mid = w.length / 2
    if m.detail:
        w.panel(mid, 14.42, w.length, .56, CORBEL, .03)
        n = round(w.length / .66)
        for i in range(n):
            s = (i + .5) * w.length / n
            w.box(s, 14.5, .3, .26, .5, BRICK, .12, top=False)
    else:
        w.panel(mid, 14.42, w.length, .56, CORBEL, .04)
    w.box(mid, 14.98, w.length + .3, .3, .52, BRICK, .14)
    w.box(mid, 15.5, w.length + .7, .5, .38, IRON, .2)


def shopfront(m, w, s, width, lighted, door=False):
    tint = SHOPLIGHT if lighted else SHOPGLASS
    if not m.detail:
        w.panel(s, .75, width, 2.75, tint, .06)
        return
    w.panel(s, .3, width + .3, 3.5, SHOPFRAME, .05)
    if door:
        for k in (-1, 1):
            w.panel(s + k * .52, .4, .92, 2.35, tint, .09)
        w.panel(s, 2.92, width - .12, .66, tint, .09)
        w.box(s, .02, width + .5, .8, .24, BASE, .35)
    else:
        n = max(2, round(width / 1.15))
        for k in range(n):
            w.panel(s + (k + .5 - n / 2) * width / n, .95, width / n - .12, 1.9, tint, .09)
            w.panel(s + (k + .5 - n / 2) * width / n, 2.97, width / n - .12, .6, tint, .09)
    w.box(s, 3.8, width + .5, .22, .28, STONE, .1)


def tremont(m):
    """Five single bays, three paired bays, then five single bays."""
    w = m.wall((W, S), (E, S))
    step = 2.36
    places = [1.35 + step * i for i in range(5)]
    middle = w.length / 2
    for i in (-1, 0, 1):
        places += [middle + i * 4.35 - .83, middle + i * 4.35 + .83]
    places += [w.length - 1.35 - step * i for i in range(4, -1, -1)]
    for f, z in enumerate(SILLS):
        for i, s in enumerate(places):
            opening(m, w, s, z, 1.08, 2.18, pane(i, f, 0))
    # Center section between the vertical joints has brick string courses.
    for z in (7.75, 11.2):
        w.box(middle, z, 13.4, .16, .2, CORBEL, .07)
    w.box(middle - 6.82, .2, .2, .2, 15.2, HOOD, .08, top=False)
    w.box(middle + 6.82, .2, .3, .24, 15.25, IRON, .1, top=False)
    w.box(middle, 0, w.length + .12, .14, .55, BASE, .05)
    w.box(middle, 4.2, w.length + .1, .18, .24, STONE, .07)
    for i, (s, width) in enumerate([(2.7, 3.5), (6.85, 2.2), (10.65, 2.8), (15.0, 3.2), (19.3, 2.2),
                                    (23.6, 3.2), (28.1, 2.6), (31.7, 2.6), (35.7, 2.8)]):
        shopfront(m, w, s, width, i in (1, 3, 6), i in (1, 4, 6))
    # Lidar shows this low canopy projecting onto the plaza.
    w.box(6.6, 3.86, 3.8, 1.35, .26, IRON, .68)
    if m.detail:
        for s in (5.0, 8.2):
            m.beam(w.pt(s, 5.05, .08), w.pt(s, 4.1, 1.2), .035, IRON, 4)
        m.light(*w.xy(6.6, 1.0), 3.5, 5.5, "ffc48c")
    # Brick return closes the clipped seam at the lower Cyclorama front.
    m.box(19.43, -12.72, -.6, .42, .66, 9.9, BRICK, bottom=False)
    cornice(m, w)


def clarendon(m):
    w = m.wall((W, N_W), (W, S))
    n = 10
    for f, z in enumerate(SILLS):
        for i in range(n):
            opening(m, w, (i + .5) * w.length / n, z, 1.08, 2.18, pane(i, f, 1))
    for i in range(n):
        s = (i + .5) * w.length / n
        if i in (3, 8):
            shopfront(m, w, s, 2.0, i == 8, True)
        else:
            opening(m, w, s, 1.25, 1.2, 2.3, pane(i, 3, 1))
    mid = w.length / 2
    w.box(mid, 0, w.length + .12, .14, .55, BASE, .05)
    w.box(mid, 4.2, w.length + .1, .18, .24, STONE, .07)
    cornice(m, w)


def studio_windows(m, a, b, count, floors, side, low=-.2, rise=3.55):
    """Wide steel studio sash around the rear court."""
    w = m.wall(a, b)
    width = min(2.5, w.length / count - .75)
    for f in range(floors):
        z = low + f * rise
        for i in range(count):
            s = (i + .5) * w.length / count
            tint = pane(i, f, side)
            w.panel(s, z, width, 2.05, tint, .05)
            if m.detail:
                w.panel(s, z + .58, width, .08, IRON, .08)
                for k in (-1, 1):
                    w.panel(s + k * width / 6, z, .07, 2.05, IRON, .08)
                w.panel(s, z - .17, width + .2, .16, STONE, .08)


def shell(m):
    """One skin per visible wall. The court elevations continue below grade."""
    skins = [BRICK, BRICK, BRICK, YARD, BRICK, BRICK, BRICK, BRICK]
    tops = [EAVE, EAVE, WING, WING, EAVE, EAVE, EAVE, EAVE]
    lows = [-.6, -.6, -1.8, -1.8, -1.8, -1.8, -1.8, -.6]
    for i, (a, b) in enumerate(zip(OUTLINE, OUTLINE[1:] + OUTLINE[:1])):
        if i == 1:   # Party wall steps up from the front range to the wing.
            m.wall(a, (E, COURT)).panel((COURT - S) / 2, -.6, COURT - S, EAVE + .6, BRICK, 0)
            m.wall((E, COURT), b).panel((N_E - COURT) / 2, -1.8, N_E - COURT, 19.0 + 1.8, BRICK, 0)
            continue
        w = m.wall(a, b)
        w.panel(w.length / 2, lows[i], w.length, tops[i] - lows[i], skins[i], 0)

    # Shallow falls measured across the front range and the west wing.
    rx, ry, z, t = -13.1, -6., EAVE, CROWN
    m.quad((W, S, z), (E, S, z), (E, ry, t), (rx, ry, t), ROOF)
    m.quad((W, N_W, z), (W, S, z), (rx, ry, t), (rx, N_W, t), ROOF)
    m.quad((rx, ry, t), (E, ry, t), (E, COURT, z), (IN_W, COURT, z), ROOF)
    m.quad((rx, N_W, t), (rx, ry, t), (IN_W, COURT, z), (IN_W, N_W, z), ROOF)
    m.tri((E, S, z), (E, COURT, z), (E, ry, t), BRICK)
    m.tri((IN_W, N_W, z), (W, N_W, z), (rx, N_W, t), BRICK)

    # The east wing rises an extra storey. Its south end shows above the range.
    a, b, c, d = (IN_E, COURT), (E, COURT), (E, N_E), (IN_E, N_E)
    m.quad((*a, z - .1), (*b, z - .1), (*b, 19.0), (*a, WING), BRICK)
    m.quad((*a, WING), (*b, 19.0), (*c, 19.0), (*d, WING), WING_ROOF)
    m.tri((*c, WING), (*d, WING), (*c, 19.0), BRICK)


def roof(m):
    # Parapet, chimney and square elevator tower along the Cyclorama side.
    m.box(E - .2, 5.7, 18.8, .4, 12.05, .9, BRICK, top=STONE)
    m.box(19.75, 1.95, 8.6, 2.1, 2.5, 12.0, BRICK)
    m.box(19.75, 1.95, 20.6, 2.45, 2.85, .4, CORBEL, top=IRON)
    m.box(17.55, 14.0, 18.4, 4.0, 4.55, 4.65, BRICK, top=False)
    m.box(17.75, 14.0, 23.05, 4.95, 5.0, .35, IRON)
    m.box(14.55, 11.55, 18.4, 2.0, 3.5, 3.4, brick("9b6d5d"), top=WING_ROOF)
    m.box(16.5, 10.65, 18.4, 1.9, 2.1, 3.4, brick("9b6d5d"), top=WING_ROOF)
    # Stair head at the inner corner, and the short chimney beside the court.
    m.box(-7.05, -2.27, 15.8, 4.8, 3.75, 3.18, brick("8c675b"), top=False)
    m.box(-7.05, -2.27, 18.98, 5.05, 4.0, .24, IRON)
    m.box(-8.0, 6.1, 15.8, 1.0, 1.1, 3.6, BRICK, top=IRON)
    # Rooftop units, with roof falls hidden inside their bases.
    if m.detail:
        mechanical(m, -10.1, 2.0, 16.0, 2.9, 1.9, 1.35, "b9bcb8", vents=2)
        mechanical(m, -10.2, 5.3, 16.0, 2.3, .95, 1.1, "aeb2ae", vents=1)
    else:
        m.box(-10.1, 2.0, 16.0, 2.9, 1.9, 1.35, "b9bcb8", bottom=False)
        m.box(-10.2, 5.3, 16.0, 2.3, .95, 1.1, "aeb2ae", bottom=False)
    # Pale walkway pads, placed by eye from the overhead photograph.
    for x, y, width, depth in [(7.2, -1.65, 23.4, .55), (-13.6, -3.9, .55, 8.6), (-8.4, -8.0, 9.85, .55),
                               (-2.4, -6.05, 2.7, .55), (-3.5, -7.0, .55, 1.4), (-1.3, -3.85, .55, 3.85)]:
        m.box(x, y, 15.85, width, depth, .5, PAD, bottom=False)
    if not m.detail:
        return
    # Skylight and small vents in the raised roof.
    m.box(14.0, 4.5, 18.5, 1.3, 3.0, .75, FRAME, top=False)
    m.quad((13.45, 3.1, 19.27), (14.55, 3.1, 19.27), (14.55, 5.9, 19.27), (13.45, 5.9, 19.27), glass("7f969d"))
    m.column(-9.1, 15.0, 15.8, .3, 1.3, metal("a4aaab"), 8)
    m.column(11.9, 12.0, 18.5, .22, .7, metal("a4aaab"), 8)
    # Stair-head door and thin parapet flashing beside the court.
    m.wall((-9.45, -4.145), (-4.65, -4.145)).panel(3.4, 16.2, 1.0, 2.1, SHOPFRAME, .05)
    for a, b, z in [((IN_E, COURT), (IN_W, COURT), EAVE), ((IN_W, COURT), (IN_W, N_W), EAVE),
                    ((IN_E, N_E), (IN_E, COURT), WING)]:
        w = m.wall(a, b)
        w.box(w.length / 2, z - .16, w.length, .3, .26, IRON, .02)


def build(m):
    shell(m)
    tremont(m)
    clarendon(m)
    studio_windows(m, (IN_E, N_E), (IN_E, COURT), 5, 5, 2)
    studio_windows(m, (IN_E, COURT), (IN_W, COURT), 5, 4, 3)
    studio_windows(m, (IN_W, COURT), (IN_W, N_W), 5, 4, 4)
    studio_windows(m, (IN_W, N_W), (W, N_W), 3, 3, 5, low=4.6, rise=3.6)
    roof(m)
