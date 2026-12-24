"""346 D Street. A two-storey 1955 brick and concrete daylight factory.

Ten structural bays by three. +x runs along the building to the D Street
front, +y faces Cypher Street and -y the yard. Roof, parapet and equipment
heights come from USGS lidar. See source.json for estimates.
"""
from art import brick, glass, warm, lit, metal, rectangle

L, W = 52.3, 21.0
PLACE = dict(name="346 D Street", at=[-71.04841381, 42.34134073], angle=-41,
             group="building", view=[2, 0, 4.5, 18.95, 60, -20], detail=60,
             # The survey joins this building to since-removed metal sheds.
             # Its representative point lies just outside the yard wall.
             replace=[[-21.92, -12.62, 5, 5]])

ROOF, TOP = 9.4, 10.0
SILL, HEAD = 5.75, 8.3
RED = brick("a4503f")
WHITE = "d3cec2"
COPING = "ddd9ce"
MEMBRANE = "d1d4d1"
SASH = "2b3035"
PANE = glass("4d6470")
SMALL = glass("6f8892")
ROOM = warm("6b757a")
BLACK = metal("2a2c30")
DOOR = "747b7e"
UNIT = metal("aab1b2")
CURB = "c9cbc6"


def sash(w, s, z, width, h, cols, rows, on=None):
    """Steel sash. 'on' names the one light-width section with a lamp on."""
    w.panel(s, z, width, h, SASH, .06)
    n = max(1, round(cols/3))
    if on is None or n == 1:
        w.panel(s, z+.09, width-.18, h-.18, ROOM if on is not None else PANE, .10)
    else:
        step = (width-.18)/n
        left = s-width/2+.09
        for a, b, paint in ((0, on, PANE), (on, on+1, ROOM), (on+1, n, PANE)):
            if b > a:
                w.panel(left+(a+b)*step/2, z+.09, (b-a)*step, h-.18, paint, .10)
    if w.model.detail:
        for i in range(1, cols):
            wide = cols > 3 and i % 3 == 0
            w.panel(s+width*(i/cols-.5), z+.05, .13 if wide else .05, h-.1, SASH, .14)
        for i in range(1, rows):
            w.panel(s, z+h*i/rows-.025, width-.1, .05, SASH, .13)
        w.box(s, z-.13, width+.14, .2, .13, COPING, .1)


def frame(w, n):
    """White plinth, floor band and piers common to every elevation."""
    c = w.length/2
    w.panel(c, -1, w.length, 2.2, WHITE, .05)
    w.panel(c, 4.35, w.length, .62, WHITE, .05)
    if w.model.detail:
        w.panel(c, 1.92, w.length, .14, WHITE, .05)
    for j in range(n+1):
        end = j in (0, n)
        width = .95 if end else .62
        s = min(max(j*w.length/n, width/2), w.length-width/2)
        w.box(s, -1, width, .3, 1+HEAD+.06, WHITE, .05)


def canopy(w, s, width, depth, z):
    w.box(s, z, width, depth, .58, BLACK, depth/2+.06)
    if w.model.detail:
        for k in (-.3, 0, .3):
            w.box(s+k*width, z-.03, .5, .16, .04, lit("ffe0a8"), depth*.6)
        w.model.light(*w.pt(s, z-.2, depth*.6), 5, "ffd193")


def yard(w):
    # Loading side, NW to SE. Wide sash at both ends, triple windows above
    # the canopy. One lamp-lit section in a few occupied rooms.
    n = 10
    step = w.length/n
    lamps = {3: 1, 6: 0, 9: 2}
    frame(w, n)
    for j in range(n):
        s = (j+.5)*step
        if 3 <= j <= 5:
            for k in (-1, 0, 1):
                on = 0 if j == 3 and k == 1 else None
                sash(w, s+k*1.42, SILL, 1.1, HEAD-SILL, 2, 5, on)
        else:
            sash(w, s, SILL, step-.75, HEAD-SILL, 9, 5, lamps.get(j))
        if j in (3, 4, 5):
            continue
        for k in (-1, 1):
            sash(w, s+k*1.12, 2.75, 1.05, 1.15, 2, 2)
    # Vehicle door and two staff entrances under a replacement canopy.
    w.panel(4.5*step, -.05, 3.7, 3.95, SASH, .09)
    w.panel(4.5*step, -.05, 3.4, 3.8, DOOR, .13)
    if w.model.detail:
        for k in range(1, 6):
            w.panel(4.5*step, k*.63, 3.4, .05, "5f676b", .16)
    for j in (3, 5):
        w.panel((j+.5)*step, .1, 2.1, 2.6, SASH, .09)
        w.panel((j+.5)*step, .2, 1.8, 2.35, warm("78716a") if j == 5 else PANE, .13)
    canopy(w, 4.5*step, 3*step, 2.3, 4.3)


def front(w):
    # D Street. The entrance bay keeps brick between three narrow windows.
    step = w.length/3
    frame(w, 3)
    sash(w, step*.5, SILL, step-1.0, HEAD-SILL, 12, 5, 1)
    sash(w, step*2.5, SILL, step-1.0, HEAD-SILL, 12, 5)
    for k, x in enumerate((-2.1, .45, 2.35)):
        sash(w, step*1.5+x, SILL-.25, 1.05, HEAD-SILL, 2, 5, 0 if k == 1 else None)
    w.panel(step*1.5-2.05, 0, 1.95, 3.55, WHITE, .09)
    w.panel(step*1.5-2.05, .06, 1.5, 2.6, SASH, .13)
    w.panel(step*1.5-2.05, .16, 1.22, 2.35, warm("6f6e69"), .17)
    sash(w, step*1.5+1.6, 3.05, .95, 1.0, 2, 2)
    for x in (-1.1, 1.1):
        sash(w, step*2.5+x, 2.75, 1.05, 1.15, 2, 2)
    canopy(w, step*1.5+.1, step+.35, 1.55, 4.3)


def cypher(w):
    # From the D Street corner. The two stair bays at the far end stay blind.
    n = 10
    step = w.length/n
    lamps = {2: 0, 5: 2}
    frame(w, n)
    for j in range(n):
        s = (j+.5)*step
        if j < 8:
            sash(w, s, SILL, step-.75, HEAD-SILL, 9, 5, lamps.get(j))
        if j < 5:
            sash(w, s, 2.05, 1.2, 2.2, 2, 5, 0 if j == 3 else None)
        elif j < 9:
            sash(w, s-.6, 3.1, .95, .95, 2, 2)


def rear(w):
    # Northwest end, seen only in part. Its sash and doors are estimates.
    step = w.length/3
    frame(w, 3)
    for j in (1, 2):
        sash(w, step*(j+.5), SILL, step-1.0, HEAD-SILL, 12, 5, 2 if j == 2 else None)
    w.panel(step*2.5, -.05, 4.0, 4.05, SASH, .09)
    w.panel(step*2.5, -.05, 3.7, 3.9, DOOR, .13)
    if w.model.detail:
        for k in range(1, 6):
            w.panel(step*2.5, k*.64, 3.7, .05, "5f676b", .16)
    w.panel(step*.72, .05, 1.25, 2.3, BLACK, .09)
    sash(w, step*1.5, 2.75, 1.05, 1.15, 2, 2)


def roof(m):
    outer = rectangle(0, 0, L+.12, W+.12)
    inner = rectangle(0, 0, L-.7, W-.7)
    m.cap(inner, ROOF, MEMBRANE)
    for a, b in zip(inner, inner[1:]+inner[:1]):
        m.quad((*b, ROOF), (*a, ROOF), (*a, TOP), (*b, TOP), COPING)
    m.sides(outer, TOP-.2, outer, TOP, COPING)
    m.cap(outer, TOP, COPING, holes=[inner[::-1]])
    # Stair head and mechanical plant, at both scales.
    m.box(-6.76, -4.92, ROOF, 3.97, 3.54, 2.35, "cdcec9", top=MEMBRANE, bottom=False)
    units = [(-3.55, 2.15, 2.9, 1.9, 1.6), (-2.7, 5.5, 1.35, 2.45, 1.1),
             (-3.65, -2.2, 1.35, 2.5, 1.1), (20.4, 2.4, 2.2, 1.0, .85),
             (21.4, -.9, 1.7, 1.2, .6)]
    for x, y, w, d, h in units:
        m.box(x, y, ROOF, w, d, h, UNIT, top=CURB, bottom=False)
        if m.detail:
            r = min(w, d)*.32
            m.column(x, y, ROOF+h, r, .1, "535c61", 10)
            m.box(x, y, ROOF+h*.3, w+.06, d+.06, h*.38, "7c8588", top=False, bottom=False)
    m.column(15.1, -6, ROOF, .13, 1.4, UNIT, 6)
    if m.detail:
        w = m.wall((-8.745, -6.69), (-4.775, -6.69))
        w.panel(1.2, ROOF+.1, .95, 1.95, "667076", .05)
        m.box(-6.76, -4.92, ROOF+2.35, 4.15, 3.72, .1, COPING)
        for x, y in ((-17, 6.5), (-16, -1), (-10.6, 1.4), (8, 3), (11, -2.4), (5, -7.2), (15.5, -1)):
            m.column(x, y, ROOF, .16, .5, UNIT, 6)


def build(m):
    plan = rectangle(0, 0, L, W)
    m.prism(plan, -1, HEAD, RED, cap=False)
    m.prism(rectangle(0, 0, L+.1, W+.1), HEAD, TOP-.2, WHITE, cap=False)
    for w, dress in zip(m.walls(plan), (yard, front, cypher, rear)):
        dress(w)
    roof(m)
