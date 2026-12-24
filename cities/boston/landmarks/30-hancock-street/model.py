"""30 Hancock Street. A bowfront brick rowhouse on Beacon Hill, with a
sunken roof deck and a lower wing back to Ridgeway Lane.

+X runs from Hancock Street to the lane, +Y north along the row. Zero is
15.7 m on the survey datum. Party walls, bow and wing follow the city model.
Roof levels follow the 2021 lidar. Openings and trim are drawn by eye.
"""
from math import asin, cos, sin
from art import brick, ashlar, glass, window, metal, lit, shingle, standing_seam

SOUTH, NORTH = -4.08, 4.08
FRONT, REAR = -7.05, 7.05
EAVE, TOP = 16.8, 22.7
WING = 19.05          # lane end of the rear wing
WING_SOUTH = -.7

PLACE = dict(
    name="30 Hancock Street", at=[-71.06427246, 42.36009446], angle=4.5,
    group="building", order=70, detail=58,
    view=[-1, 0, 11, 19.95, 41, 100],
    # The wing is its own survey record. The house is one slice of a longer
    # record, so clip that slice and leave its neighbours standing.
    replace=[[(6.4, -1.2), (19.5, -1.2), (19.5, 4.6), (6.4, 4.6)]],
    buildingCut=[[(-9.2, -3.98), (7.6, -4.14), (7.6, 3.985), (-9.2, 4.165)]],
)

RED = brick("a65a47")
OLD = brick("95503f")
GRANITE = ashlar("aaa8a2")
SAND = "c39c7f"
SLATE = shingle("5f656b")
FLAT = "7c8186"
COPPER = standing_seam("80503b")
PATINA = metal("86ab98")
IRON = "26292d"
SHUTTER = "2b2f34"
SASH = "ddd8cc"
DARK = glass("37434e")
ROOM = window("56585a")


def slope(x):
    """Front roof plane, 36 degrees from the eave."""
    return EAVE+(x-FRONT)*.735


def fin(m, y0, y1, line, foot, paint, coping):
    """A wall along X whose top follows a list of (x, z) points."""
    for (a, p), (b, q) in zip(line, line[1:]):
        if b-a < .001:
            continue
        m.quad((a, y0, foot), (b, y0, foot), (b, y0, q), (a, y0, p), paint)
        m.quad((b, y1, foot), (a, y1, foot), (a, y1, p), (b, y1, q), paint)
        m.quad((a, y0, p), (b, y0, q), (b, y1, q), (a, y1, p), coping)
    for i, (x, z) in enumerate(line):
        low = foot if i in (0, len(line)-1) else None
        if low is None:
            if i and abs(line[i-1][0]-x) < .001:
                a, b = line[i-1][1], z
                if b > a:
                    m.quad((x, y1, a), (x, y0, a), (x, y0, b), (x, y1, b), paint)
                else:
                    m.quad((x, y0, b), (x, y1, b), (x, y1, a), (x, y0, a), paint)
        elif i == 0:
            m.quad((x, y1, low), (x, y0, low), (x, y0, z), (x, y1, z), paint)
        else:
            m.quad((x, y0, low), (x, y1, low), (x, y1, z), (x, y0, z), paint)


def opening(w, s, z, width, h, on, *, head=SAND, shutters=0, out=.04):
    """One sash window. The far mesh keeps the pane and the shutters."""
    pane = ROOM if on else DARK
    w.panel(s, z, width, h, pane, out+.03)
    if shutters:
        for side in (-1, 1):
            w.panel(s+side*(width/2+shutters/2+.05), z, shutters, h, SHUTTER, out+.03)
    if not w.model.detail:
        return
    w.panel(s, z-.05, width+.12, h+.1, SASH if not shutters else "3a3d40", out)
    w.panel(s, z+h*.49, width, .07, SASH, out+.05)
    w.panel(s, z+.03, .045, h-.06, SASH, out+.05)
    w.box(s, z+h+.03, width+.34, .12, .26, head, out)
    w.box(s, z-.17, width+.26, .2, .13, head, out)


# Three-point bow: 4.5 m wide and .85 m deep, from the survey outline.
BOW_Y, HALF, DEEP = -1.78, 2.25, .85
R = (HALF**2+DEEP**2)/(2*DEEP)
CX = FRONT-DEEP+R


def bow(t):
    """Point on the bow. t is an arc distance from its centre, north positive."""
    return (CX-R*cos(t/R), BOW_Y+R*sin(t/R))


SPAN = R*asin(HALF/R)


def front(m):
    n = 10 if m.detail else 6
    curve = [bow(SPAN*(1-2*i/n)) for i in range(n+1)]
    face = [(FRONT, NORTH), *curve, (FRONT, SOUTH)]
    for a, b in zip(face, face[1:]):
        low = 1.75 if a[1] < .6 else -.6
        m.quad((*a, low), (*b, low), (*b, EAVE), (*a, EAVE), RED)
        # Shift trim west by one amount so segments meet round the bow
        def out(p, z, d):
            return (p[0]-d, p[1], z)
        if low > 0:
            m.quad(out(a, -1.2, .09), out(b, -1.2, .09), out(b, low, .09), out(a, low, .09), GRANITE)
            m.quad(out(a, low, .09), out(b, low, .09), (*b, low), (*a, low), GRANITE)
        # Brick cornice and gutter
        m.quad((*a, EAVE-.42), (*b, EAVE-.42), out(b, EAVE-.1, .24), out(a, EAVE-.1, .24), OLD)
        m.quad(out(a, EAVE-.1, .24), out(b, EAVE-.1, .24), out(b, EAVE+.1, .24), out(a, EAVE+.1, .24), IRON)
    lip = [(FRONT-.24, NORTH)]+[(x-.24, y) for x, y in curve]+[(FRONT-.24, SOUTH), (FRONT+.2, SOUTH), (FRONT+.2, NORTH)]
    m.cap(lip, EAVE+.1, SLATE)

    floors = [(2.45, 2.3), (6.05, 2.25), (9.7, 2.05), (13.2, 1.85)]
    on = {(0, -1), (1, 1), (3, -1)}
    for k, (z, h) in enumerate(floors):
        for side in (-1, 1):
            t = side*1.12
            a, b = bow(t+.5), bow(t-.5)
            w = m.wall(a, b)
            opening(w, w.length/2, z, 1.02, h, (k, side) in on)
            for u in (-.8, .8):       # Shutters turn with the wall
                p, q = bow(t+u+.21), bow(t+u-.21)
                v = m.wall(p, q)
                v.panel(v.length/2, z, v.length, h, SHUTTER, .08)
    flat = m.wall((FRONT, NORTH), (FRONT, .47))
    s = NORTH-2.45
    for k in (2, 3):
        opening(flat, s, floors[k][0], 1.02, floors[k][1], k == 2, shutters=.42)
    entry(m, flat, s)
    if m.detail:
        flat.box(flat.length-.12, .1, .11, .11, EAVE-.4, "4b4036", .08)
        for t in (-1.12, 1.12):
            w = m.wall(bow(t+.42), bow(t-.42))
            w.panel(w.length/2, .55, .84, .72, "30353a", .1)


def entry(m, w, s):
    # Granite steps, sandstone surround, red double door
    n = 8 if m.detail else 4
    for j in range(n):
        w.box(s, -.5, 1.9, 1.85/n, .5+1.6*(1-j/n), GRANITE, 1.85*(j+.5)/n)
    for side in (-1, 1):
        w.box(s+side*1.02, 1.55, .42, .36, 3.3, SAND, .1)
        if m.detail:
            w.box(s+side*1.12, -.5, .34, 1.9, 1.15, GRANITE, .95)
            m.rail([w.pt(s+side*1.12, 2.45, .25), w.pt(s+side*1.12, 1.55, 1.75),
                    w.pt(s+side*1.12, .65, 1.85)], .035, IRON, 4)
    w.box(s, 4.35, 2.46, .36, .5, SAND, .1)
    w.panel(s, 1.6, 1.62, 2.75, "b03f2d", .05)
    if m.detail:
        w.panel(s, 1.6, .05, 2.35, "6f2820", .08)
        w.panel(s, 3.95, 1.62, .4, SASH, .08)
        for side in (-1, 1):
            for z in (1.85, 3.05):
                w.panel(s+side*.4, z, .52, .75, "963424", .08)
        m.light(*w.xy(s, .6), 4.05, 3.2, "ffc27c", True)
    # The dark timber oriel reaches 1.25 m from the wall in the lidar.
    lo, hi, d = 4.9, 8.35, 1.2
    ring = [w.xy(s-1.25, 0), w.xy(s-.8, d), w.xy(s+.8, d), w.xy(s+1.25, 0)]
    foot = [w.xy(s-1, 0), w.xy(s-.62, .75), w.xy(s+.62, .75), w.xy(s+1, 0)]
    m.prism(foot, lo-.1, lo+.42, IRON, roof=ring, cap=False)
    m.cap(foot[::-1], lo-.1, IRON)
    m.prism(ring, lo+.42, hi, "30343a", cap=False)
    roof = [w.xy(s-1.4, 0), w.xy(s-.9, d+.12), w.xy(s+.9, d+.12), w.xy(s+1.4, 0)]
    m.prism(roof, hi, hi+.25, IRON, cap="4a4f54")
    for i, (a, b) in enumerate(zip(ring, ring[1:])):
        v = m.wall(a, b)
        count = 2 if i == 1 else 1
        for j in range(count):
            c = v.length*(j+.5)/count
            v.panel(c, 6.15, v.length/count-.24, 1.9, ROOM if i == 1 and j == 0 else DARK, .04)
            if m.detail:
                v.panel(c, 5.42, v.length/count-.3, .5, "42474d", .04)
                v.panel(c, 7.4, v.length/count-.24, .06, "4b5056", .07)


def roof(m):
    deck, wall = 19.7, 1.55          # Deck floor, and the glass doors behind it
    lip = -.95                       # Front parapet of the deck
    turn = .95                       # North side of the deck
    ridge = FRONT+(TOP-EAVE)/.735
    # Slate front. The southern part stops at the deck, the rest reaches the ridge.
    m.quad((FRONT, SOUTH, EAVE), (lip, SOUTH, slope(lip)), (lip, turn, slope(lip)), (FRONT, turn, EAVE), SLATE)
    m.quad((FRONT, turn, EAVE), (ridge, turn, TOP), (ridge, NORTH, TOP), (FRONT, NORTH, EAVE), SLATE)
    # High rear roof around the opening
    m.cap([(wall, SOUTH), (6.2, SOUTH), (6.2, NORTH), (ridge, NORTH), (ridge, turn), (wall, turn)], TOP, FLAT)
    m.quad((lip, SOUTH, deck), (wall, SOUTH, deck), (wall, turn, deck), (lip, turn, deck), "a3988a")
    m.quad((lip, turn, deck), (wall, turn, deck), (wall, turn, TOP), (ridge, turn, TOP), COPPER)
    m.tri((lip, turn, deck), (ridge, turn, TOP), (lip, turn, slope(lip)), COPPER)
    m.box(lip, (SOUTH+turn)/2, deck-.02, .22, turn-SOUTH, slope(lip)-deck+.17, COPPER, top=PATINA)
    doors = m.wall((wall, turn), (wall, SOUTH))
    doors.panel(doors.length/2, deck, doors.length, TOP-deck, COPPER, 0)
    for i, on in enumerate((True, False, False)):
        c = 1.35+1.12*i
        doors.panel(c, deck+.12, 1.02, 2.1, ROOM if on else DARK, .06)
        if m.detail:
            doors.panel(c, deck+.05, 1.13, 2.25, SASH, .03)
    if m.detail:
        # Awning over the doors, deck boards and two chairs' worth of planters
        doors.box(2.5, deck+2.42, 3.6, .5, .1, "2f8e70", .27)
        for i in range(5):
            x = lip+.45+i*.43
            m.quad((x, SOUTH+.4, deck+.02), (x+.035, SOUTH+.4, deck+.02),
                   (x+.035, turn, deck+.02), (x, turn, deck+.02), "82776a")
        for y in (-3.35, -2.8):
            m.column(-.45, y, deck, .2, .42, "6f8c45", 7)
    # Skylights along the head of the lower slope
    for i in range(4):
        y = -3.0+1.1*i
        a, b = -2.35, -1.25
        for grow, lift, paint in ((.1, .1, "d5d8d7"), (0, .15, ROOM if i == 2 else glass("6f8593"))):
            if grow and not m.detail:
                continue
            m.quad((a-grow, y-.4-grow, slope(a-grow)+lift), (b+grow, y-.4-grow, slope(b+grow)+lift),
                   (b+grow, y+.4+grow, slope(b+grow)+lift), (a-grow, y+.4+grow, slope(a-grow)+lift), paint)
    # Flat-topped dormers
    for y, half, on in ((1.88, .95, True), (-1.85, 1.05, False)):
        x, z = -6.35, 19.25
        back = FRONT+(z-EAVE)/.735
        foot = slope(x)
        for side in (-1, 1):
            p = [(x, y+side*half, foot), (back, y+side*half, z), (x, y+side*half, z)]
            m.tri(*(p if side < 0 else p[::-1]), SLATE)
        w = m.wall((x, y+half), (x, y-half))
        w.panel(half, foot-.05, 2*half, z-foot+.05, "c9c5ba", 0)
        for side in (-1, 1):
            w.panel(half+side*.42, foot+.42, .72, 1.45, ROOM if on and side > 0 else DARK, .05)
            if m.detail:
                w.panel(half+side*.42, foot+1.12, .72, .06, SASH, .08)
        m.box((x-.12+back)/2, y, z, back-x+.12, 2*half+.24, .13, "6d7277")


def party(m):
    # Masonry between the houses, with the raised lengths that carry the flues
    south = [(FRONT, EAVE+.15), (-4.7, slope(-4.7)+.25), (-4.7, 21.95), (.6, 21.95),
             (.6, 23), (6.2, 23), (REAR, EAVE)]
    north = [(FRONT, EAVE+.15), (-6.4, 19.3), (-5.1, 19.3), (-5.1, 21.6), (-3, 21.6), (-3, slope(-3)+.3),
             (ridge_x(), TOP+.25), (6.2, TOP+.25), (REAR, EAVE)]
    fin(m, SOUTH-.02, SOUTH+.4, south, -1.2, OLD, "aaa297")
    fin(m, NORTH-.32, NORTH+.02, north, -1.2, OLD, "aaa297")
    m.box(3.85, SOUTH+.38, TOP-.1, 2, .74, 1.0, OLD, top="8d8983")
    if m.detail:
        for x in (3.3, 3.85, 4.4):
            m.column(x, SOUTH+.38, 23.55, .13, .3, "a9694f", 7)
        for x in (-4.5, -3.6):
            m.column(x, NORTH-.15, 21.6, .13, .3, "a9694f", 7)


def ridge_x():
    return FRONT+(TOP-EAVE)/.735


def equipment(m):
    # Two condensers on the high roof, near the north edge and the south flues
    for x, y, w, d, h in ((1.95, 2.4, 1.35, .85, 1.1), (3.9, -2.75, 1.15, .75, .8)):
        m.box(x, y, TOP, w, d, h, "c3c6c5", top="9da2a3")
        if m.detail:
            m.column(x, y, TOP+h, .3, .05, "4d5357", 10)
            for z in (.25, .5):
                m.box(x, y, TOP+z, w+.04, d+.04, .07, "8f9596", top=False, bottom=False)
    if m.detail:
        m.box(6.12, 0, TOP, .18, 7.4, .16, "b9b9b2")
        for x, y in ((3.1, .6), (5.1, 1.7), (2.35, -1.6)):
            m.column(x, y, TOP, .08, .55, "a0a4a4", 6)


def back(m):
    w = m.wall((REAR, SOUTH), (REAR, NORTH))
    m.quad((REAR, SOUTH, -1.2), (REAR, NORTH, -1.2), (REAR, NORTH, EAVE), (REAR, SOUTH, EAVE), OLD)
    m.quad((REAR, SOUTH, EAVE), (REAR, NORTH, EAVE), (6.2, NORTH, TOP), (6.2, SOUTH, TOP), SLATE)
    w.box(w.length/2, EAVE-.2, w.length, .26, .28, "b5aa98", .1)
    for k, z in enumerate((2.4, 6.05, 9.7, 13.2)):
        for i, y in enumerate((-2.55, .15, 2.55)):
            if k < 2 and i:
                continue             # The wing covers these bays
            opening(w, y-SOUTH, z, 1, 1.9, (k, i) in {(1, 0), (2, 2), (3, 1)}, head=GRANITE)
    # Upright dormer windows in the steep rear roof
    for i, y in enumerate((-1.95, 1.75)):
        m.box(6.65, y, 18.05, .8, 1.75, 2.25, SLATE, top="6d7277", bottom=False)
        d = m.wall((7.05, y-.87), (7.05, y+.87))
        for j in (0, 1):
            d.panel(.87+(j-.5)*.78, 18.3, .7, 1.7, ROOM if i == 0 and j else DARK, .06)
        if m.detail:
            d.panel(.87, 18.2, 1.6, 1.9, SASH, .03)


def wing(m):
    lo, hi = 8.1, 8.62
    a, b, c, d = (REAR, WING_SOUTH), (WING, WING_SOUTH), (WING, NORTH), (REAR, NORTH)
    m.quad((*a, -1.2), (*b, -1.2), (*b, lo), (*a, lo), RED)
    m.quad((*b, -1.2), (*c, -1.2), (*c, hi), (*b, lo), RED)
    m.quad((*c, -1.2), (*d, -1.2), (*d, hi), (*c, hi), OLD)
    m.quad((*a, lo), (*b, lo), (*c, hi), (*d, hi), FLAT)
    m.box(18.7, 2, 8.2, .65, .8, 2.45, OLD, top="8d8983")
    lane, yard = m.wall(b, c), m.wall(a, b)
    yard.box(yard.length/2, lo-.12, yard.length, .16, .2, "6a665f", .06)
    lane.box(lane.length/2, lo-.3, lane.length, .14, .16, GRANITE, .05)
    lane.panel(1.25, .1, .98, 2.2, "4c5148", .05)
    lane.box(1.25, 2.35, 1.4, .1, .28, GRANITE, .04)
    opening(lane, 3.4, .85, 1.35, 1.5, True, head=GRANITE)
    for k, z in enumerate((3.55, 6.05)):
        for i, s in enumerate((1.25, 3.4)):
            opening(lane, s, z, .95, 1.5, (k, i) == (0, 0), head=GRANITE)
    for k, z in enumerate((.9, 3.55, 6.05)):
        for i in range(4):
            opening(yard, 1.6+2.9*i, z, .95, 1.4, (k, i) in {(0, 2), (1, 0), (2, 3)}, head=GRANITE)
    if m.detail:
        for x in (8.7, 12.5):
            m.column(x, 2.25, 8.35, .16, 1.15, "8e9292", 8)
        m.box(14.8, 1.3, 8.2, 1, .8, .4, "c5cac9", top=glass("6f8593"))
        for j in range(6):
            lane.panel(2.85+j*.22, .85, .035, 1.5, IRON, .12)
        lane.box(3.4, .5, 1.5, .3, .26, IRON, .16)
        for j in range(5):
            m.ellipsoid(*lane.xy(2.85+j*.28, .17), .82, .15, .15, .16, "5c8449", 5, 3)
        m.light(*lane.xy(1.25, .3), 2.7, 2.4, "ffc27c", True)


def area(m):
    # Iron railing round the front area, short of the pavement line
    if not m.detail:
        return
    path = [(-8.9, 1.1), (-8.9, -4.0)]
    m.box(-8.9, -1.45, -.4, .24, 5.1, .75, GRANITE)
    for z in (.62, 1.2):
        m.beam((*path[0], z), (*path[1], z), .028, IRON, 4)
    for i in range(18):
        y = 1.05-.295*i
        m.box(-8.9, y, .35, .035, .035, .98, IRON, bottom=False)


def build(m):
    front(m)
    party(m)
    roof(m)
    back(m)
    wing(m)
    equipment(m)
    area(m)
