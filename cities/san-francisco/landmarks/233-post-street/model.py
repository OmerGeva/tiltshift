"""233 Post Street, a 1908 through-block loft from Post Street to Maiden Lane.

Local metres. +Y faces Post Street, -Y faces Maiden Lane. See source.json.
"""
from art import ashlar, glass, metal, window

PLACE = dict(
    name="233 Post Street", at=[-122.4057303, 37.7884006], angle=9,
    group="building", order=72, view=[-1, 4, 13, 19.4, 48, 156], detail=60,
    replace=[[[-1.9, -20.4], [4.3, -20.4], [4.1, 16.4], [-5.8, 16.4],
              [-5.7, -.4], [-2.3, -.4]]])

# DataSF outline, held 6 cm inside the shared party lines.
PLAN = [(-2.06, -20.76), (4.60, -20.70), (4.36, 16.78),
        (-6.07, 16.78), (-5.98, -.78), (-2.51, -.80)]
INNER = [(-1.76, -20.46), (4.30, -20.40), (4.06, 16.48),
         (-5.77, 16.48), (-5.68, -.48), (-2.21, -.50)]
ROOF, PARAPET, PEAK = 26.0, 26.7, 29.7
BASE, STOREY, FLOORS = 8.4, 3.36, 5

STONE = ashlar("e3d9c4")
TRIM = "eee6d4"
SHADE = "c9bfaa"
SIDE = "d3cdc0"
REAR = "ddd8cc"
DARK = metal("3b4045")
IRON = metal("e4dece")
STEEL = metal("a9adab")
PANE = glass("46545c")
ROOM = window("c8a873")
SHOP = window("a98f69")


def bar(w, s, z, width, h, depth, tint):
    """A projecting course or post, sunk slightly into its wall."""
    w.box(s, z, width, depth+.06, h, tint, out=depth/2-.03)


def landing(m, w, s, z, width, depth, ornate=False):
    """Fire escape balcony. Its deck and top rail stay in the overview."""
    w.box(s, z, width, depth, .14, IRON, out=depth/2)
    ends = [w.pt(s-width/2+.04, z+1, .02), w.pt(s-width/2+.04, z+1, depth-.04),
            w.pt(s+width/2-.04, z+1, depth-.04), w.pt(s+width/2-.04, z+1, .02)]
    if not m.detail:
        return
    m.rail(ends, .035, IRON, 4)
    n = round(width/(.42 if ornate else .55))
    for i in range(n+1):
        q = s-width/2+.04+(width-.08)*i/n
        m.beam(w.pt(q, z+.1, depth-.04), w.pt(q, z+1, depth-.04), .022, IRON, 3)
    if ornate:
        # Plain cast panels stand in for the scrolled ironwork.
        for q in (s-width*.32, s, s+width*.32):
            w.box(q, z+.18, .62, .06, .74, IRON, out=depth-.01)


def ladder(m, w, s, z, h, out):
    if m.detail:
        for d in (-.2, .2):
            m.beam(w.pt(s+d-.45, z, out), w.pt(s+d+.45, z+h, out), .03, IRON, 3)
        for i in range(1, 8):
            t = i/8
            c = s-.45+.9*t
            m.beam(w.pt(c-.2, z+h*t, out), w.pt(c+.2, z+h*t, out), .02, IRON, 3)


def post_street(m, w):
    mid, L = w.length/2, w.length
    # Dark two-level shopfront frame. The numbered office door is at the west end.
    w.panel(mid, 0, L-.5, 7, DARK, .06)
    for s, width, lit in ((2.0, 2.55, True), (4.85, 2.55, True), (7.55, 2.25, False)):
        w.panel(s, .55, width, 2.95, PANE, .13)
        w.panel(s, 4.25, width, 2.2, PANE, .13)
        # Small lit displays, with dark glass left around them.
        if lit:
            w.panel(s-.55, .8, 1.0, 1.9, SHOP, .17)
        else:
            w.panel(s+.45, 4.45, 1.0, 1.75, SHOP, .17)
        if m.detail:
            bar(w, s, .55, .09, 2.95, .22, DARK)
            bar(w, s, 4.25, .09, 2.2, .22, DARK)
    w.panel(9.32, .15, .85, 3.35, PANE, .13)
    for s in (.27, L-.27):
        bar(w, s, -1, .5, 8, .2, TRIM)
    bar(w, mid, 3.6, L-1.1, .48, .24, DARK)
    # Stone fascia and Greek key cornice below the first upper floor.
    bar(w, mid, 7.0, L, .65, .16, TRIM)
    bar(w, mid, 7.65, L, .3, .42, SHADE)
    bar(w, mid, 7.95, L, .4, .62, TRIM)
    if m.detail:
        for i in range(23):
            s = .35+i*(L-.7)/22
            w.panel(s, 8.03, .25, .06, SHADE, .67)
            w.panel(s-.095, 8.09, .06, .2, SHADE, .67)
            w.panel(s+.06, 8.23, .19, .06, SHADE, .67)

    # Three window groups on each floor between the rusticated end piers.
    occupied = {(0, 1, 0), (1, 2, 1), (2, 0, 1), (2, 0, 0), (4, 1, 1)}
    bays, group = (2.42, mid, L-2.42), 2.3
    for f in range(FLOORS):
        z = BASE+f*STOREY
        if not m.detail:
            w.panel(mid, z+.62, 7.9, 2.1, PANE, .05)
        for b, s in enumerate(bays):
            if m.detail:
                w.panel(s, z+.62, group, 2.1, PANE, .05)
                bar(w, s, z+1.72, group, .07, .1, TRIM)
                bar(w, s, z+.62, .11, 2.1, .13, TRIM)
            for side in (0, 1):
                if (f, b, side) in occupied:
                    w.panel(s+(side-.5)*1.13, z+.66, .92, 2.02, ROOM, .09)
        for s in ((bays[0]+mid)/2, (mid+bays[2])/2):
            bar(w, s, z+.55, .5, 2.25, .2, TRIM)
        bar(w, mid, z+2.8, L-2.3, .26, .22, TRIM)
        if m.detail:
            bar(w, mid, z+.46, L-2.3, .16, .26, TRIM)
            for s in (.55, L-.55):
                for k in range(4):
                    w.panel(s, z+.5+k*.84, 1.1, .055, SHADE, .3)
    for s in (.55, L-.55):
        bar(w, s, BASE-.05, 1.1, 16.75, .24, STONE)
    landing(m, w, mid, BASE+.12, 7.7, 1.15, ornate=True)
    for f in range(1, FLOORS):
        z = BASE+f*STOREY+.12
        landing(m, w, mid, z, 3.2, 1.0)
        ladder(m, w, mid, z-STOREY+.1, STOREY, .72)
    # Restrained crown. Its profile is an estimate.
    bar(w, mid, 25.1, L, .5, .3, SHADE)
    bar(w, mid, 25.6, L, .45, .55, TRIM)
    bar(w, mid, 26.05, L, .65, .8, TRIM)
    if m.detail:
        for i in range(15):
            bar(w, .4+i*(L-.8)/14, 25.3, .24, .3, .5, TRIM)


def maiden_lane(m, w):
    L = w.length
    # Rusticated portal, small lunette and the gated arch beside it.
    bar(w, 2.05, -1, 3.5, 5.0, .16, STONE)
    bar(w, 2.05, 4.0, 3.6, .22, .42, TRIM)
    bar(w, 2.05, 4.22, 1.9, .5, .24, STONE)
    bar(w, 2.05, 4.72, 2.0, .2, .46, TRIM)
    w.panel(2.05, 0, 1.15, 2.7, DARK, .22)
    w.arch(5.05, 0, .9, 3.05, DARK, .08, 8)
    if m.detail:
        w.arch(2.05, 2.95, 1.0, .8, SHADE, .22, 8)
        bar(w, 2.05, 2.7, 1.5, .14, .32, TRIM)
        for k in range(6):
            for s in (.85, 3.25):
                w.panel(s, .55+k*.58, 1.05, .05, SHADE, .22)
        for s in (4.8, 5.05, 5.3):
            m.beam(w.pt(s, .1, .12), w.pt(s, 2.75, .12), .02, IRON, 3)
    levels = [4.95]+[BASE+f*STOREY for f in range(FLOORS)]
    for f, z in enumerate(levels):
        w.panel(4.15, z+.62, 2.5, 2.05, PANE, .05)
        if f in (1, 4):
            w.panel(3.55 if f == 1 else 4.75, z+.66, 1.0, 1.95, ROOM, .09)
        bar(w, 4.15, z+.48, 2.75, .14, .16, TRIM)
        if m.detail:
            bar(w, 4.15, z+.62, .13, 2.05, .13, TRIM)
            bar(w, 4.15, z+1.68, 2.5, .07, .1, TRIM)
            w.panel(1.0, z+1.7, .4, .5, SHADE, .05)
        landing(m, w, 3.0, z+.1, 4.0, 1.05)
        if f:
            ladder(m, w, 1.75, levels[f-1]+.2, z-levels[f-1], .72)
    m.beam(w.pt(L-.3, 0, .16), w.pt(L-.3, 26.4, .16), .1, REAR, 6 if m.detail else 4)
    bar(w, L/2, 26.2, L, .5, .3, TRIM)


def court(m, w, columns, occupied):
    """Plain light-court windows above the low neighbours."""
    for f in range(1, FLOORS):
        z = BASE+f*STOREY
        for i, s in enumerate(columns):
            w.panel(s, z+.8, 1.15, 1.7, ROOM if (f, i) in occupied else PANE, .05)
            if m.detail:
                bar(w, s, z+.68, 1.4, .12, .12, TRIM)
                bar(w, s, z+1.6, 1.15, .07, .09, TRIM)


def roof(m):
    m.cap(INNER, ROOF, "aaa9a5")
    m.sides(INNER[::-1], ROOF, INNER[::-1], PARAPET, SIDE)
    m.cap(PLAN, PARAPET, TRIM, [INNER[::-1]])
    # Stair and lift head by the west wall, just north of the light court.
    m.box(-3.3, 3.6, ROOF, 3.8, 5.0, PEAK-ROOF-.16, "c5c2ba", bottom=False)
    m.box(-3.3, 3.6, PEAK-.16, 4.0, 5.2, .16, STEEL)
    m.box(1.0, 5.4, ROOF, 1.3, 2.4, .5, metal("818a88"), bottom=False)
    m.box(2.1, -6.0, ROOF, 2.1, 2.9, .35, "b9a997", bottom=False)
    m.box(2.0, -17.2, ROOF, 2.6, 2.3, 1.5, STEEL, bottom=False)
    m.box(1.9, .3, ROOF, 2.2, 1.5, 1.0, STEEL, bottom=False)
    if m.detail:
        m.box(-3.3, 1.08, ROOF+.05, .95, .06, 2.1, DARK)
        for y in (-17.75, -16.65):
            m.column(2.0, y, ROOF+1.5, .42, .16, DARK, 10)
        for x, y in ((-3.8, 12.2), (-2.5, 12.6), (.2, -11.4), (3.0, 9.4)):
            m.column(x, y, ROOF, .16, .85, STEEL, 7)
        m.box(.3, -1.2, ROOF+.15, .45, 7.5, .4, STEEL)


def build(m):
    walls = m.walls(PLAN)
    for w, tint in zip(walls, (REAR, SIDE, STONE, SIDE, REAR, REAR)):
        m.quad((*w.a, -2), (*w.b, -2), (*w.b, PARAPET), (*w.a, PARAPET), tint)
    maiden_lane(m, walls[0])
    post_street(m, walls[2])
    court(m, walls[4], (1.75,), {(3, 0)})
    court(m, walls[5], (3.2, 7.2, 11.2, 15.2), {(1, 2), (2, 0), (4, 3)})
    roof(m)
