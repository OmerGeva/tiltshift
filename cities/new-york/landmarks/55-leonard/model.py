"""55 Leonard Street, a narrow 1915 loft between 51 and 57 Leonard."""
from art import brick, glass, metal, warm

W, D = 7.58, 26.27                    # surveyed plan, metres
ROOF = 24.35                          # surveyed roof
PLACE = dict(name="55 Leonard Street", at=[-74.006141, 40.718072], angle=-30.8,
             group="building", detail=60, view=[0, -8, 14, 20.0, 37, 42],
             anchor=[0, 0, 27.6], replace=[[0, 0, 3, 8]])

BRICK = brick("b59c80")
SIDE = brick("a0826c")
STONE = "d8cbb5"
TRIM = "8b8e88"
SASH = "70482f"
IRON = "34363b"
FRAME = "33383b"
MEMBRANE = "c9c0b1"
DARK = [glass(c) for c in ("4c5f6b", "546874", "44555f")]
LIT = warm("71757a")

# Floor line and window height. The fifth storey is the tall one.
FLOORS = [(4.55, 2.5), (8.3, 2.5), (12.0, 2.5), (15.7, 2.75), (20.55, 2.4)]
# 51 Leonard's survey mesh laps the west edge, so bays centre on what shows.
MID = W/2+.25
BAYS = [MID-2.1, MID, MID+2.1]


def occupied(i, j, rear):
    return (i, j) in ({(1, 0), (4, 1)} if rear else {(0, 2), (2, 0), (3, 1), (3, 2)})


def window(w, s, z, h, on, i, rear=False):
    m = w.model
    pane = LIT if on else DARK[(i+int(s*2)) % 3]
    if not m.detail:
        w.panel(s, z, 1.12, h, pane, .06)
        return
    w.panel(s, z, 1.2, h, SASH, .05)
    w.panel(s, z+.09, 1.0, h*.5-.12, pane, .075)
    w.panel(s, z+h*.5+.04, 1.0, h*.5-.13, pane, .075)
    w.box(s, z-.17, 1.5, .22, .17, STONE, .11)
    w.box(s, z+h, 1.5, .14, .3, SIDE if rear else STONE, .07)


def fire_escape(w):
    """Landings outside the middle and east bays, with alternating flights."""
    m = w.model
    lo, hi, deep = BAYS[1]-.8, BAYS[2]+.75, 1.08
    levels = [z+.42 for z, _ in FLOORS]
    for k, z in enumerate(levels):
        w.box((lo+hi)/2, z, hi-lo, deep, .08, IRON, .12+deep/2)
        if not m.detail:
            w.panel((lo+hi)/2, z+.86, hi-lo, .07, IRON, .12+deep)
            continue
        edge = .1+deep
        for h in (.12, .5, .92):
            m.wire(w.pt(lo, z+h, edge), w.pt(hi, z+h, edge), .024, IRON)
        for s in (lo, hi):
            m.wire(w.pt(s, z+.92, .05), w.pt(s, z+.92, edge), .024, IRON)
            m.beam(w.pt(s, z-.8, .05), w.pt(s, z, edge), .03, IRON, 4)
        n = 14
        for i in range(n+1):
            s = lo+(hi-lo)*i/n
            m.wire(w.pt(s, z+.08, edge), w.pt(s, z+.92, edge), .015, IRON)
        if k:
            a, b = (lo+.35, hi-.35) if k % 2 else (hi-.35, lo+.35)
            below = levels[k-1]+.08
            for d in (.42, .92):
                m.beam(w.pt(a, below, d), w.pt(b, z, d), .035, IRON, 4)
            m.wire(w.pt(a, below+.8, .95), w.pt(b, z+.8, .95), .02, IRON)
            for i in range(1, 13):
                t = i/13
                w.box(a+(b-a)*t, below+(z-below)*t, .2, .48, .03, IRON, .67)
    if m.detail:
        for s in (lo+.3, lo+.68):
            m.wire(w.pt(s, 2.75, .95), w.pt(s, levels[0]+.8, .95), .022, IRON)
        for i in range(7):
            m.wire(w.pt(lo+.3, 2.9+.32*i, .95), w.pt(lo+.68, 2.9+.32*i, .95), .016, IRON)


def street_front(w):
    m = w.model
    # Trabeated ground floor: door, broad window, service door.
    w.box(W/2, 0, W, .16, .45, "83807a", .08)
    for s, wide, kind in ((BAYS[0]-.05, 1.45, 0), (MID, 1.95, 1), (BAYS[2]+.05, 1.45, 2)):
        w.panel(s, .1, wide, 3.55, FRAME, .1)
        if kind == 1:
            w.panel(s, .65, wide-.2, 2.05, DARK[0], .13)
            w.panel(s, 2.82, wide-.2, .7, LIT, .13)
        else:
            w.panel(s, .18, wide-.26, 2.42, "4a3a30" if kind == 0 else "4b5052", .13)
            w.panel(s, 2.76, wide-.26, .76, LIT if kind == 0 else DARK[1], .13)
            if m.detail:
                w.panel(s, 1.15, wide-.72, 1.2, DARK[2], .15)
    if m.detail:
        for s in (.62, (BAYS[0]+MID)/2-.15, (MID+BAYS[2])/2+.15, W-.2):
            w.box(s, .1, .34, .2, 3.62, STONE, .1)
        w.panel(MID, .65, .07, 2.05, FRAME, .16)
    w.box(W/2, 3.72, W, .3, .42, STONE, .15)
    for i, (z, h) in enumerate(FLOORS):
        for j, s in enumerate(BAYS):
            window(w, s, z+.55, h, occupied(i, j, False), i)
            if m.detail and i == 3:
                w.panel(s, z+h+1.0, 1.2, .62, SIDE, .05)
        if m.detail and i:
            w.box(W/2, z-.02, W-.02, .1, .13, STONE, .05)
    # Projecting metal cornice at the roof edge.
    w.box(W/2, 23.72, W, .34, .34, TRIM, .17)
    w.box(W/2, 24.5, W, .95, .24, TRIM, .475)
    w.box(W/2, 24.06, W, .5, .44, TRIM, .25)
    if m.detail:
        for i in range(9):
            w.box(.65+i*(W-.85)/8, 24.08, .2, .8, .42, TRIM, .4)
    fire_escape(w)


def rear_front(w):
    for i, (z, h) in enumerate(FLOORS):
        for j, s in enumerate((W-b for b in BAYS)):
            window(w, s, z+.55, h, occupied(i, j, True), i, True)
    w.panel(W/2-.25, .2, 2.4, 2.6, DARK[0], .06)


def skylight(m, x, y, w, d, h=.42):
    m.box(x, y, ROOF, w, d, h, metal("a9b0b0"), top=False, bottom=False)
    m.box(x, y, ROOF+h, w-.16, d-.16, .06, glass("68757b"), bottom=False)
    if m.detail:
        for i in range(1, max(2, round(d/.9))):
            m.box(x, y-d/2+i*d/max(2, round(d/.9)), ROOF+h+.06, w-.1, .06, .04,
                  metal("a9b0b0"), bottom=False)


def roof(m):
    z = ROOF
    # Low party-wall parapets and a rear coping. The cornice closes the front.
    m.box(W/2-.13, 0, z, .26, D, .42, SIDE, top=STONE, bottom=False)
    m.box(-W/2+.63, 0, z, .26, D, .42, SIDE, top=STONE, bottom=False)
    m.box(.25, D/2-.13, z, W-1.02, .26, .42, SIDE, top=STONE, bottom=False)
    m.box(.25, -D/2+.14, z, W-1.02, .28, .39, SIDE, top=STONE, bottom=False)
    # Long lift and stair enclosure against 51 Leonard.
    m.box(-1.95, .8, z, 2.0, 5.2, 2.75, "bfc1bd", top="d5d6d1", bottom=False)
    # Lower stair head with a pitched top, just north of the enclosure.
    a = [(-2.85, 3.4), (-1.4, 3.4), (-1.4, 6.0), (-2.85, 6.0)]
    low, high = z+.7, z+2.4
    top = [(*a[0], high), (*a[1], high), (*a[2], low), (*a[3], low)]
    foot = [(*p, z) for p in a]
    m.quad(*top, metal("8f979a"))
    for i in (1, 2, 3):
        k = (i+1) % 4
        m.quad(foot[i], foot[k], top[k], top[i], "aaa9a2")
    # Condensers in two rows on a low frame, south of the enclosure.
    m.box(-1.95, -4.35, z+.12, 2.1, 4.3, .14, IRON)
    for x in (-2.45, -1.45):
        for i in range(4):
            y = -5.88+i*1.02
            m.box(x, y, z+.26, .78, .78, .95, metal("b8bcba"), bottom=False)
            if m.detail:
                m.column(x, y, z+1.21, .3, .05, "3f4448", 10)
    skylight(m, 2.3, 3.6, 2.1, 1.8)
    skylight(m, 2.3, -.6, 2.1, 2.6)
    skylight(m, 2.65, -4.6, 1.3, 5.0, .6)
    m.box(-.6, 9.6, z, 1.2, 2.2, .7, "dedfda", bottom=False)
    if m.detail:
        m.box(-1.2, -1.8, z, .8, .05, 2.05, "555b5e")
        for x in (1.75, 2.75):
            m.column(x, 1.7, z, .24, .55, metal("b9bfbd"), 10, .3)
        m.box(1.5, 10, z, .9, 1.1, .3, "6e7474", bottom=False)


def build(m):
    x, y = W/2, D/2
    plan = [(-x, -y), (x, -y), (x, y), (-x, y)]
    front, _, rear, _ = m.walls(plan)
    m.quad((-x, -y, 0), (x, -y, 0), (x, -y, ROOF), (-x, -y, ROOF), BRICK)
    for (a, b) in ((plan[1], plan[2]), (plan[2], plan[3]), (plan[3], plan[0])):
        m.quad((*a, 0), (*b, 0), (*b, ROOF), (*a, ROOF), SIDE)
    m.cap(plan, ROOF, MEMBRANE)
    street_front(front)
    rear_front(rear)
    roof(m)
