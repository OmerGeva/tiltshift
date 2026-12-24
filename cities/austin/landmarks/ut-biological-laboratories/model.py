"""Biological Laboratories · 205 West 24th Street, University of Texas at Austin."""
from art import ashlar, brick, glass, metal, rectangle, shingle, window
from details import hip, roundel, sash

PLACE = dict(name="Biological Laboratories", at=[-97.7397623, 30.2872186], angle=-4.55,
             group="attraction", view=[2, -2, 8, 19.05, 54, -52], detail=62,
             replace=[[2.3, 2.75, 5, 5]], anchor=[0, 0, 25])

# Eaves and roof heights come from lidar, relative to local ground at the centre.
LENGTH, DEPTH, EAVE, RIDGE = 62.0, 24.1, 16.5, 22.4
OVER = 1.9
BELT, FRIEZE = 6.4, 14.2
PITCH = 3.06

LIME, PALE = ashlar("ddd5c2"), "ebe4d3"
BRICK, PIER = brick("c4a985"), brick("cdb28e")
TERRA, CREAM, BLUE = "d9ab7d", "ecd7b0", "5c7fc0"
TIMBER, SOFFIT, GUTTER = "6b4231", "4d352b", metal("34453f")
TILE = shingle("b0664f")
DARK, OCCUPIED = glass("40525f"), window("5b6b70")


def pane(side, bay, floor):
    """The same few occupied rooms at both scales."""
    return OCCUPIED if (side*5+bay*7+floor*11+bay*floor*3) % 9 in (2, 5) else DARK


def grade(u):
    """Approximate finished ground along the long axis."""
    return -.045*u+.1


def ornate(m, f, s, side, bay, lower=True):
    """Terracotta frame, round-headed attic light and a small bracketed sill."""
    f.box(s, BELT+4.05, 2.55, .22, FRIEZE-BELT-4.05, TERRA, .09)
    if lower:
        sash(f, s, BELT+.65, 1.5, 2.45, pane(side, bay, 2), PALE, arched=False)
    sash(f, s, BELT+4.75, 1.4, 2.4, pane(side, bay, 3), PALE, .24, arched=False)
    f.box(s, BELT+3.72, 3.1, .8, .38, TERRA, .3)
    f.panel(s, BELT+4.2, 1.6, .42, BLUE, .23)
    f.panel(s, FRIEZE-.5, 1.7, .36, BLUE, .23)
    f.arch(s, FRIEZE+.12, 2.1, 1.62, CREAM, .1, 10 if m.detail else 6)
    f.arch(s, FRIEZE+.2, 1.54, 1.24, pane(side, bay, 4), .15, 10 if m.detail else 6)
    if m.detail:
        for d in (-1.03, 1.03):
            m.column(*f.pt(s+d, BELT+4.12, .3), .14, 2.95, CREAM, 7)
            f.box(s+d, BELT+7.05, .4, .34, .28, TERRA, .3)
            f.box(s+d*1.15, BELT+3.24, .34, .52, .5, TERRA, .27)


def bay_windows(m, f, s, u, side, bay, door=False):
    """Four storeys share an axis. Lower openings stop where the ground rises."""
    if grade(u) < .25:
        sash(f, s, .05, 1.45, 1.1, pane(side, bay, 0), PALE, arched=False)
    if not door:
        sash(f, s, 2.6, 1.5, 2.35, pane(side, bay, 1), PALE, arched=False)


def upper(m, f, s, side, bay):
    f.panel(s, BELT+.32, 1.72, FRIEZE-BELT-.7, TERRA, .025)
    for floor, z in ((2, BELT+.65), (3, BELT+4.6)):
        sash(f, s, z, 1.5, 2.45, pane(side, bay, floor), PALE, arched=False)
    sash(f, s, FRIEZE+.42, 1.62, 1.05, pane(side, bay, 4), CREAM, arched=False)
    if m.detail:
        f.panel(s, BELT+3.6, .42, .46, BLUE, .07)


def bracket(m, f, s):
    """Paired timber struts under the deep eaves."""
    for d in (-.17, .17):
        f.box(s+d, EAVE-.75, .15, 1.55, .3, TIMBER, .78)
        f.box(s+d, FRIEZE+.55, .15, .34, 1.2, TIMBER, .17)


def ventilator(m, x):
    """Louvred house astride the ridge, with its own low tiled gable."""
    w, d, eave, top = 2.5, 4.5, 23.2, 24.3
    m.box(x, 0, 20.9, w, d, eave-20.9, "765044", top=False, bottom=False)
    a, b, y = w/2+.25, d/2+.5, eave-.02
    for s in (-1, 1):
        lo, hi = (x-a*s, -b*s, y), (x+a*s, -b*s, y)
        m.quad(lo, hi, (x+a*s, 0, top), (x-a*s, 0, top), TILE)
        # Dark soffit closes the overhang from below.
        m.quad((x+a*s, -b*s, y), (x-a*s, -b*s, y), (x-a*s, 0, y), (x+a*s, 0, y), SOFFIT)
        m.tri((x+a*s, -b*s, y), (x+a*s, b*s, y), (x+a*s, 0, top), "a9a99a")
        if m.detail:
            f = m.wall((x+w/2*s, -d/2*s), (x+w/2*s, d/2*s))
            for j in range(4):
                f.box(d/2, 21.65+j*.38, d-.7, .12, .1, "a9a99a", .05)


def build(m):
    w, d = LENGTH-2*OVER, DEPTH-2*OVER
    m.prism(rectangle(0, 0, w+.3, d+.3), -3.4, BELT, LIME, PALE)
    plan = rectangle(0, 0, w, d)
    m.prism(plan, BELT, FRIEZE, BRICK, cap=False)
    m.prism(plan, FRIEZE, EAVE-.3, CREAM, cap=False)
    m.box(0, 0, EAVE-.36, LENGTH-.1, DEPTH-.1, .36, SOFFIT, top=False)
    hip(m, 0, 0, EAVE, LENGTH, DEPTH, RIDGE-EAVE, TILE)
    walls = m.walls(plan)
    base = m.walls(rectangle(0, 0, w+.3, d+.3))
    for f in walls:
        f.box(f.length/2, BELT-.12, f.length+.5, .5, .36, PALE, .1)
        f.box(f.length/2, FRIEZE-.2, f.length+.24, .3, .32, TERRA, .06)
    if m.detail:
        m.edge(rectangle(0, 0, LENGTH, DEPTH), EAVE-.03, .13, GUTTER, 5)
        for f in base:
            for z in (.0, 1.55):
                f.box(f.length/2, z, f.length+.12, .16, .14, PALE)

    # South: ornate bays at the ends and centre. North: over the paired entrance axes.
    south = [(k*PITCH+3.82)*s for s in (-1, 1) for k in range(6)]
    north = [k*PITCH for k in range(-4, 5)]+[s*(19.2+k*PITCH) for s in (-1, 1) for k in range(3)]
    for side, plain, special in ((0, south, (-25, 0, 25)), (2, north, (-15.7, 15.7))):
        f, g = walls[side], base[side]
        flip = 1 if side == 0 else -1
        for bay, u in enumerate(sorted(plain+list(special))):
            s, t = f.length/2+flip*u, g.length/2+flip*u
            entrance = abs(u-15.9) < 1
            if not (entrance and side == 2):
                bay_windows(m, g, t, u, side, bay, entrance)
            if u in special:
                ornate(m, f, s, side, bay)
            else:
                upper(m, f, s, side, bay)
        if m.detail:
            axes = sorted(plain+list(special))
            for a, b in zip(axes, axes[1:]):
                s = f.length/2+flip*(a+b)/2
                bracket(m, f, s)
                if a not in special and b not in special:
                    f.box(s, BELT+.24, 1.0, .16, FRIEZE-BELT-.44, PIER, .03, top=TERRA)
            for u in (-27.9, 27.9):
                bracket(m, f, f.length/2+u)
        # Colored attic panels fill the solid outer bays on the pond front.
        if side == 0:
            for u in (-27.05, -22.95, 22.95, 27.05):
                s = f.length/2+u
                f.panel(s, FRIEZE+.22, 1.3, 1.55, BLUE, .05)
                if m.detail:
                    roundel(f, s, FRIEZE+1.0, .5, "a8794f", CREAM, .1, .1, 10)
            for u in (-8.41, 8.41, -20.95, 20.95):
                f.box(f.length/2+u, BELT+.3, .17, .17, EAVE-BELT-.5, GUTTER, .2)
    for side in (1, 3):
        f, g = walls[side], base[side]
        for bay in range(5):
            u = (bay-2)*3.65
            s, t = f.length/2+u, g.length/2+u
            bay_windows(m, g, t, 29 if side == 1 else -29, side, bay)
            upper(m, f, s, side, bay)
            if m.detail and bay < 4:
                bracket(m, f, s+1.825)
        if m.detail:
            for s in (1.0, f.length-1.0):
                bracket(m, f, s)

    # 24th Street portal, on the east entrance axis.
    g = base[2]
    s = g.length/2-15.7
    g.box(s, -1.2, 4.3, .7, 6.35, PALE, .3)
    g.panel(s, .55, 2.25, 3.35, glass("2f3638"), .68)
    g.box(s, 4.2, 3.5, .3, .5, TERRA, .7)
    n = 7 if m.detail else 3
    for j in range(n):
        g.box(s, -1.8, 2.7, 2.3/n, 2.35-1.3*j/n, "cfc7b5", .65+2.3*(j+.5)/n)
    for a in (-1.7, 1.7):
        g.box(s+a, -1.8, .7, 2.5, 2.9, LIME, 1.9, top=PALE)

    # Pond-side landing. The flight follows the wall to the west.
    g = base[0]
    s = g.length/2+15.92
    g.panel(s, 1.72, 1.9, 2.75, PALE, .05)
    g.panel(s, 1.72, 1.5, 2.45, glass("6f8f98"), .09)
    g.box(s, -2, 2.8, 2.3, 3.7, LIME, 1.15, top="cfc7b5")
    n = 11 if m.detail else 4
    for j in range(n):
        g.box(s-1.4-4.2*(j+.5)/n, -2, 4.2/n, 1.9, 3.7-1.95*(j+1)/n, "cfc7b5", 1.15)
    a, b = s+1.4, s-5.6
    outer = [g.xy(a, 2.3), g.xy(a, 2.6), g.xy(b, 2.6), g.xy(b, 2.3)]
    tops = (2.6, 2.6, .55, .55)
    # A sloping solid cheek wall on the pond edge.
    top = [(*p, z) for p, z in zip(outer, tops)]
    m.quad(top[0], top[3], top[2], top[1], PALE)
    for j in range(4):
        m.quad((*outer[j], -2), (*outer[j-1], -2), top[j-1], top[j], LIME)

    for x in (-12.85, 12.85):
        ventilator(m, x)
    m.box(8.5, -2.1, 20.8, .75, .75, 1.9, "a39789", top="6e655c")
    for x, y, h in ((-3.5, -3, 1.6), (4.2, 3.1, 1.5), (18.2, -1.6, 1.7)):
        m.column(x, y, RIDGE-abs(y)*.49-.2, .13, h, metal("8b9391"), 6)
    for u in (12.9, 18.5):
        m.light(*base[2].pt(base[2].length/2-u, 3.2, .8), 4.5, "ffcf94")
