"""314 Beacon Street, the western half of an 1870s pair in the Back Bay.

Local -Y faces Beacon Street and +Y the alley. The party walls stand at
x=-3.65 (316 Beacon) and x=2.0 (its twin, 312). The row survey joins all of
these houses in one mesh, so only this bay is cut from it.
"""
from art import brick, ashlar, shingle, metal, glass, warm, edges, rectangle
from architecture import steps
from details import hip, pediment, shrub

W, E = -3.65, 2.0
PLACE = dict(name="314 Beacon Street", group="building", order=99,
             at=[-71.0827682, 42.3529913], angle=20.1,
             view=[-.8, -14, 10.4, 19.8, 60, 24], detail=70,
             anchor=[-.8, -9, 24.6],
             replace=[[0, 0, 1.2, 1.2], [-.41, 14.31, 1.2, 1.2]],
             buildingCut=[[-.83, -10.1, 5.66, 18.2], [2.12, -8.73, .24, 3.96]],
             clear=[[-.8, -21.9, 5.4, 4.6], [-.5, 10.4, 5.3, 21]])

BRICK = brick("b0705f")
REAR = brick("a26b5c")
STONE = ashlar("b3a493")
TRIM = "cbbb9d"
SILL = "a59580"
CORNICE = "c3b08c"
SLATE = shingle("4c5057")
WOOD = "35363a"
ROOF = "626970"
COPING = "8e8a84"
IRON = "26282b"
SASH = "34322f"
DARK = glass("46535f")
LIGHT = warm("5d6166")
DOOR = "2b2521"
DECK = "9a6a51"
TIMBER = "a5795a"

# Front, then rear, with octagonal bays. Both rows run counterclockwise.
FRONT = [(W, -18.45), (-2.63, -18.45), (-1.82, -19.5), (.22, -19.5),
         (1.29, -18.45), (E, -18.45)]
CROWN = [(W, -17.9), (-2.42, -17.9), (-1.62, -18.9), (.02, -18.9),
         (1.08, -17.9), (E, -17.9)]
BACK = [(E, -.8), (1.25, -.8), (.25, .7), (-2.05, .7), (-3.2, -.8), (W, -.8)]
EAVE = 17.2
# Window sill and height, basement to third floor.
FLOORS = [(.4, 1.15), (3.0, 2.3), (7.15, 2.3), (11.0, 2.05), (14.35, 1.85)]
# Occupied rooms, as (bay face, floor). The attic is floor 5.
LIT_FRONT = {(2, 1), (3, 2), (1, 4), (2, 5)}
LIT_BACK = {(2, 2), (1, 1), (2, 4)}


def opening(w, s, z, width, h, on, trim, head=.24):
    """Two-over-two sash with a stone lintel and sill."""
    if w.model.detail:
        w.panel(s, z-.05, width+.14, h+.1, SASH, .03)
        w.box(s, z+h, width+.42, .2, head, trim, .03)
        w.box(s, z-.17, width+.3, .26, .14, trim, .05)
    w.panel(s, z, width, h, LIGHT if on else DARK, .06)
    if w.model.detail:
        w.panel(s, z+h*.5, width, .07, SASH, .085)


def dormer(w, s, width, on):
    """Pedimented wood dormer standing in the slate."""
    m = w.model
    w.box(s, EAVE+.32, width+.42, .95, 1.98, WOOD, -.5)
    w.panel(s, EAVE+.5, width, 1.55, LIGHT if on else DARK, .02)
    if m.detail:
        w.panel(s, EAVE+1.25, width, .06, SASH, .045)
        for d in (-1, 1):
            w.box(s+d*(width/2+.12), EAVE+.4, .15, .12, 1.78, "484a4e", .02)
        pediment(w, s, EAVE+2.3, width+.62, .34, WOOD, "505358", .16)


def railing(m, path, z, h=1.0, gap=.42):
    """Iron guard. Its posts and rails are screen-filtered strands."""
    for a, b in zip(path, path[1:]):
        w = m.wall(a, b)
        m.wire(w.pt(0, z+h), w.pt(w.length, z+h), .028, IRON)
        m.wire(w.pt(0, z+.12), w.pt(w.length, z+.12), .02, IRON)
        n = max(1, round(w.length/gap))
        for i in range(n+1):
            s = w.length*i/n
            m.wire(w.pt(s, z), w.pt(s, z+h), .016, IRON)


def shell(m):
    for i, (a, b) in enumerate(zip(FRONT, FRONT[1:])):
        w = m.wall(a, b)
        s = w.length/2
        w.panel(s, -.5, w.length, 6.4, STONE, 0)
        w.panel(s, 5.9, w.length, EAVE-5.9, BRICK, 0)
        # A stone belt course over the parlour floor and a bracketed eave.
        w.box(s, 5.78, w.length+.1, .24, .26, TRIM, .04)
        w.box(s, 16.72, w.length+.16, .4, .22, CORNICE, .1)
        w.box(s, 16.94, w.length+.38, .74, .27, CORNICE, .14)
        if m.detail:
            n = max(1, round(w.length/.42))
            for j in range(n):
                w.box((j+.5)*w.length/n, 16.62, .13, .3, .3, TRIM, .27)
            w.box(s, 1.72, w.length+.06, .16, .2, TRIM, .04)
            w.box(s, 10.42, w.length+.04, .12, .16, SILL, .02)
        if i not in (1, 2, 3):
            continue
        width = 1.0 if i == 2 else .74
        for f, (z, h) in enumerate(FLOORS):
            # The entrance porch covers the east side of the lower bay.
            if i == 3 and f < 2:
                continue
            c = s-.34 if i == 2 and f < 2 else s
            opening(w, c, z, width, h, (i, f) in LIT_FRONT, TRIM)
        if i == 2 and m.detail:
            # Light quoins mark both corners of the bay.
            for side in (0, w.length):
                for j in range(26):
                    long = .34 if j % 2 else .22
                    w.panel(abs(side-long/2), 6.1+j*.405, long, .3, TRIM, .022)
    for i, (a, b) in enumerate(zip(BACK, BACK[1:])):
        w = m.wall(a, b)
        s = w.length/2
        w.panel(s, -.5, w.length, EAVE+.5, REAR, 0)
        w.box(s, 16.9, w.length+.16, .36, .3, COPING, .06)
        if i in (1, 2, 3):
            for f, (z, h) in enumerate(FLOORS):
                opening(w, s, z, 1.05 if i == 2 else .8, h*.92, (i, f) in LIT_BACK, SILL)
    m.cap(BACK[1:5], EAVE, ROOF)
    # Party walls. Most of each is hidden by the neighbouring house.
    side = [(-18.45, -.5), (-.8, -.5), (-.8, EAVE), (-1.8, 20.1), (-11, 20.8),
            (-17.9, 20.2), (-18.45, EAVE)]
    for x, order in ((E, 1), (W, -1)):
        p = [(x, y, z) for y, z in side][::order]
        for i in range(1, len(p)-1):
            m.tri(p[0], p[i], p[i+1], REAR)


def roof(m):
    for i in range(5):
        m.quad((*FRONT[i], EAVE), (*FRONT[i+1], EAVE), (*CROWN[i+1], 20.2), (*CROWN[i], 20.2), SLATE)
        w = m.wall(CROWN[i], CROWN[i+1])
        w.box(w.length/2, 20.1, w.length+.14, .3, .2, "55595c", .06)
    m.cap(CROWN[1:5], 20.2, ROOF)
    m.quad((W, -17.9, 20.2), (E, -17.9, 20.2), (E, -11, 20.8), (W, -11, 20.8), ROOF)
    m.quad((W, -11, 20.8), (E, -11, 20.8), (E, -1.8, 20.1), (W, -1.8, 20.1), ROOF)
    m.quad((E, -.8, EAVE), (W, -.8, EAVE), (W, -1.8, 20.1), (E, -1.8, 20.1), SLATE)
    for i in (1, 2, 3):
        w = m.wall(FRONT[i], FRONT[i+1])
        dormer(w, w.length/2, .92 if i == 2 else .64, (i, 5) in LIT_FRONT)
    w = m.wall((E, -.8), (W, -.8))
    dormer(w, 2.9, 1.7, False)
    # The twin's survey roof stands slightly higher. This wall closes the joint.
    m.box(E-.14, -9.6, 17.6, .28, 16.8, 4, REAR, top=COPING, bottom=False)
    m.box(W+.15, -9.6, 20, .3, 15.6, 1.15, REAR, top=COPING, bottom=False)
    # Chimney at the 316 party wall.
    m.box(-3.2, -15.3, 20.1, .8, 1.5, 2.25, REAR, bottom=False)
    m.box(-3.2, -15.3, 22.35, .98, 1.68, .16, COPING)
    for y, tint in ((-15.7, "b4583c"), (-14.95, "3d4043")):
        m.column(-3.2, y, 22.5, .15, .58, tint, 8, .12)
    # Roof terrace around the glazed lantern.
    m.box(-.79, -9.3, 20, 5, 9.6, 1.1, WOOD, top=DECK, bottom=False)
    x, y = .77, -8.73
    m.box(x, y, 21.1, 2.9, 3.86, 1.95, "b9bcb9", bottom=False, top=False)
    m.box(x, y, 23.02, 3.06, 4.02, .14, "d5d5cd")
    hip(m, x, y, 23.16, 2.86, 3.82, .84, glass("8fa3a6"), 1.3)
    m.box(1, -5.3, 21.1, 1.2, 1, 1.05, "81868a", bottom=False)
    for i, w in enumerate(m.walls(rectangle(x, y, 2.9, 3.86))):
        if i == 1:
            continue
        n = 3 if i == 3 else 2
        for j in range(n):
            s = (j+.5)*w.length/n
            w.panel(s, 21.3, w.length/n-.24, 1.55, LIGHT if (i, j) == (3, 1) else DARK, .03)
    if m.detail:
        for j in range(5):
            v = -10.45+j*.86
            for u in (-.62, 2.16):
                m.beam((u, v, 23.18), (x, min(max(v, -9.36), -8.1), 24), .03, "d5d5cd", 4)
        railing(m, [(1.6, -14.05), (-3.24, -14.05), (-3.24, -4.55), (1.6, -4.55)], 21.1)
        for j in range(1, 24):
            v = -14.1+j*.4
            m.box(-2, v, 21.1, 2.5, .025, .012, "7d5543", bottom=False)
        # Terrace table and planters, clear of the lantern.
        m.box(-1.2, -12.4, 21.1, 1.5, .8, .72, "c0b7a4", bottom=False)
        for v in (-13.4, -5.2):
            m.box(-2.7, v, 21.1, .7, .7, .5, "6d6a63", bottom=False)
            shrub(m, -2.7, v, 21.85, .42)


def entrance(m):
    """Paired porch shared with 312. This half stops at the party line."""
    x = .95
    m.box(x, -18.95, -.4, 2.1, 1.2, 5.9, STONE, bottom=False)
    m.box(x, -19.85, -.4, 2.1, .7, 2.4, STONE, bottom=False)
    w = m.wall((-.1, -19.55), (E, -19.55))
    w.panel(1.02, 2, 1.52, 3.35, DOOR, .03)
    w.panel(1.02, 4.55, 1.2, .62, LIGHT, .055)
    if m.detail:
        w.panel(1.02, 2.05, 1.02, 2.35, "4a3629", .055)
        w.panel(1.02, 3.05, .62, 1.12, DARK, .08)
        w.box(1.02, 4.42, 1.3, .1, .1, TRIM, .04)
    m.box(x, -19.72, 5.42, 2.16, .98, .52, TRIM)
    m.box(x, -19.72, 5.94, 2.3, 1.18, .24, CORNICE)
    for a in (.06, 1.85):
        m.box(a, -20.02, 2, .28, .28, 3.42, TRIM, bottom=False)
        if m.detail:
            m.box(a, -20.02, 2, .37, .37, .2, SILL, bottom=False)
            m.box(a, -20.02, 5.2, .37, .37, .22, SILL)
            for d in (-.07, .07):
                m.box(a+d, -20.17, 2.3, .035, .03, 2.8, "9d8c74", bottom=False)
    front = m.wall((W, -20.2), (E, -20.2))
    # The pavement is about 0.7 m above the alley, so the flight stops there.
    steps(front, 4.6, 2, 1.62, 3, 1.35, STONE, count=8, base=-.4, rails=.2)
    if not m.detail:
        return
    for a in (.14, 1.76):
        m.beam((a, -20.2, 3.0), (a, -23.1, 1.68), .035, IRON, 5)
        for j in range(6):
            t = j/5
            m.wire((a, -20.2-2.9*t, 2.05-1.3*t), (a, -20.2-2.9*t, 3-1.32*t), .02, IRON)
    railing(m, [(-.12, -19.55), (-.12, -20.2), (E, -20.2)], 6.18, .85, .2)
    # Iron balconies across the recess between the two bays.
    for z in (10.55, 13.95):
        m.box(1.62, -18.98, z, .76, 1.0, .09, IRON)
        railing(m, [(1.26, -18.6), (1.26, -19.46), (E, -19.46)], z+.09, .92, .2)
    m.light(x, -19.95, 4.9, 4.6, "ffc07a", True)


def garden(m):
    """Raised planting bed behind a stone kerb and iron fence."""
    with m.drape():
        m.box(-1.98, -22, 0, 3.3, 4.6, .16, "68764f", bottom=False)
        m.box(-1.98, -24.3, 0, 3.34, .26, .3, "7d6a60", bottom=False)
        for x, y, r in ((-3, -20.8, .7), (-2.7, -22.7, .5), (-1.2, -23, .42)):
            if m.detail or r > .6:
                shrub(m, x, y, .16+.7*r, r)
    if m.detail:
        railing(m, [(W+.06, -20), (W+.06, -24.3), (-.36, -24.3), (-.36, -23.2)], .85, .9, .22)


def alley(m):
    """Four-car garage with a roof deck, linked to the house by a walkway."""
    x, y, w, d = -.43, 14.32, 5.36, 12.92
    m.box(x, y, -.4, w, d, 3.36, REAR, top=False, bottom=False)
    m.box(x, y, 2.96, w+.14, d+.14, .15, COPING, top=TIMBER)
    m.box(1.25, 3.95, 2.83, 1.95, 7.7, .2, TIMBER)
    north = m.wall((x+w/2, y+d/2), (x-w/2, y+d/2))
    for s in (1.42, 3.94):
        north.panel(s, 0, 2.22, 2.35, "d2cec2", .04)
        if m.detail:
            for z in (.58, 1.17, 1.76):
                north.panel(s, z, 2.22, .035, "a5a198", .06)
            north.box(s, 2.35, 2.42, .2, .2, SILL, .04)
    for v in (1.6, 4.7):
        for u in (.36, 2.1):
            m.box(u, v, -.4, .16, .16, 3.23, "73543f", top=False, bottom=False)
    m.box(-2.75, 14.2, 3.11, .5, 8.4, .42, "76583f", bottom=False)
    for i in range(6 if m.detail else 3):
        shrub(m, -2.75, 10.6+i*(1.45 if m.detail else 3.4), 3.75, .46+.07*(i % 3))
    if m.detail:
        for j in range(1, 22):
            m.box(x+.35, 7.95+j*.58, 3.11, w-1.1, .03, .012, "7f5a43", bottom=False)
        railing(m, [(.32, .85), (.32, 7.85), (-3.05, 7.9), (-3.05, 20.72), (2.2, 20.72), (2.2, .1)], 3.08)


def build(m):
    shell(m)
    roof(m)
    entrance(m)
    garden(m)
    alley(m)
