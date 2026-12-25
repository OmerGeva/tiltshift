"""West Sixth Row, 706 to 720 West 6th Street, Austin, Texas."""
from art import brick, glass, lit, metal, standing_seam, warm, window
from details import cafe
from architecture import mechanical

PLACE = {'name': 'West Sixth Row',
 'at': [-97.7500712, 30.2704013],
 'angle': -17.83,
 'group': 'building',
 'view': [-1, -5, 4.5, 19.35, 58, -2],
 'detail': 67,
 'replace': [[-1.5, 0.5, 5, 5]],
 'anchor': [-2, -4, 13.4],
 'clear': [[-2, 1.2, 56, 39]]}

BASE = -3.2          # skirts run below the sloping sidewalk and alley
FRONT = -18.3
WHITE = "c8c5bb"
INK = metal("2b2e33")
CEDAR = "9b6a43"
DARK = glass("2c3842")
SILVER = standing_seam("98a3aa")
BROWN = standing_seam("6f5a50")


def grade(x):
    """Sixth Street sidewalk, rising to the east."""
    return -.3+.032*x


def slab(m, a, b, c, d, t, top, edge):
    """A thin roof plane from four counterclockwise corners."""
    low = [(x, y, z-t) for x, y, z in (a, b, c, d)]
    up = [a, b, c, d]
    m.quad(*up, top)
    m.quad(*low[::-1], edge)
    for i in range(4):
        j = (i+1) % 4
        m.quad(low[i], low[j], up[j], up[i], edge)


def block(m, x0, x1, y0, y1, top, side, roof, z=BASE, rim=True):
    """Flat-roofed volume with a slight parapet for close views."""
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, side, top=roof, bottom=False)
    if rim and m.detail:
        xm, ym = (x0+x1)/2, (y0+y1)/2
        for x, y, w, d in ((xm, y0+.12, x1-x0, .24), (xm, y1-.12, x1-x0, .24),
                           (x0+.12, ym, .24, y1-y0-.48), (x1-.12, ym, .24, y1-y0-.48)):
            m.box(x, y, top, w, d, .24, side, bottom=False)


def gable(m, x0, xr, x1, y0, y1, z0, zr, z1, front, side, roof, over=.55):
    """Street-facing gable. Its two eaves sit at different heights."""
    for y, sign in ((y0, 1), (y1, -1)):
        p = [(x0, y, BASE), (x1, y, BASE), (x1, y, z1-.2), (xr, y, zr-.2), (x0, y, z0-.2)]
        if sign < 0:
            p = p[::-1]
        for i in (1, 2, 3):
            m.tri(p[0], p[i], p[i+1], front if sign > 0 else side)
    m.quad((x1, y0, BASE), (x1, y1, BASE), (x1, y1, z1-.2), (x1, y0, z1-.2), side)
    m.quad((x0, y1, BASE), (x0, y0, BASE), (x0, y0, z0-.2), (x0, y1, z0-.2), side)
    f = y0-over
    slab(m, (x0, f, z0), (xr, f, zr), (xr, y1, zr), (x0, y1, z0), .2, roof, INK)
    slab(m, (xr, f, zr), (x1, f, z1), (x1, y1, z1), (xr, y1, zr), .2, roof, INK)


def rail(m, x0, x1, y, z, h=1.05):
    """Metal guard with a readable top bar at both scales."""
    m.box((x0+x1)/2, y, z+h-.07, x1-x0, .07, .08, INK)
    if m.detail:
        n = max(2, round((x1-x0)/1.6))
        for i in range(n+1):
            m.box(x0+(x1-x0)*i/n, y, z, .06, .06, h-.07, INK, top=False, bottom=False)
        for k in (.3, .6):
            m.box((x0+x1)/2, y, z+k, x1-x0, .03, .03, INK)


def panes(m, wall, s0, s1, z, h, n, lights, trim, *, out=.06, glow="6b513c"):
    """Separate panes, with the same few occupied bays at both scales."""
    step = (s1-s0)/n
    wall.panel((s0+s1)/2, z, s1-s0, h, DARK, out)
    for i in lights:
        wall.panel(s0+step*(i+.5), z+.08, step-.22, h-.16, warm(glow), out+.05)
    if m.detail:
        for i in range(n+1):
            wall.box(s0+step*i, z, .12, .12, h, trim, out+.05)
        for q in (z-.05, z+h-.07):
            wall.box((s0+s1)/2, q, s1-s0+.12, .14, .12, trim, out+.05)


def bulbs(m, a, b, n):
    """String lights are small separate lamps along a dark cord."""
    if not m.detail:
        return
    m.wire(a, b, .018, "242529")
    for i in range(n):
        x, y, z = (p+(q-p)*(i+.5)/n for p, q in zip(a, b))
        m.box(x, y, z-.12, .11, .11, .11, lit("ffc981"))


def corner_block(m):
    """716 to 720: buff brick shops below a roofed upper terrace."""
    buff = brick("b69a7b")
    grey = "8f9594"
    # Upper enclosure and its strip to the east, at their two roof levels.
    block(m, -19.6, -6.6, -15.4, 0, 10.1, buff, WHITE)
    block(m, -6.6, -1.4, -15.4, 0, 9.4, buff, WHITE, rim=False)
    block(m, -8.8, -1.4, 0, 10.6, 9.35, buff, WHITE)
    block(m, -8.2, -5, 10.6, 13.7, 8, buff, WHITE, rim=False)
    # Shopfront storey carries the terrace out to the property line.
    m.box(-10.5, -16.85, BASE, 18.2, 2.9, 3.95-BASE, buff, top="8b7a68", bottom=False)
    slab(m, (-19.6, FRONT, 8.4), (-6.3, FRONT, 8.4), (-6.3, -15.4, 8.5),
         (-19.6, -15.4, 8.5), .24, WHITE, metal("53504b"))
    for x in (-19.4, -15.05, -10.75, -6.5):
        m.box(x, FRONT+.17, 3.95, .24, .24, 4.22, INK, top=False, bottom=False)
    rail(m, -19.6, -1.4, FRONT+.08, 3.95)
    up = m.wall((-19.6, -15.4), (-1.4, -15.4))
    panes(m, up, .8, 12.4, 4.2, 3.05, 7, (1, 4), INK)
    panes(m, up, 13.6, 17.5, 4.2, 2.5, 2, (1,), INK)
    bulbs(m, (-19.4, FRONT+.12, 7.8), (-6.4, FRONT+.12, 7.8), 14)
    front = m.wall((-19.6, FRONT), (-1.4, FRONT))
    front.panel(9.1, 3.05, 18.2, .85, grey, .04)
    # Shop windows climb with the sidewalk. Awning has no lettering.
    for s0, s1, n, lights in ((.7, 5.7, 3, (1,)), (7, 12.5, 3, (0, 2)), (14.6, 17.7, 2, (1,))):
        g = grade(-19.6+(s0+s1)/2)
        panes(m, front, s0, s1, g+.9, 2.15, n, lights, CEDAR)
    for s in (6.35, 13.5):
        g = grade(-19.6+s)
        front.panel(s, g, 1.02, 2.85, CEDAR, .07)
        if m.detail:
            front.panel(s, g+.25, .62, 2.1, DARK, .11)
    x0, x1 = -12.9, -5.3
    slab(m, (x0, FRONT-1.25, 2.7), (x1, FRONT-1.25, 2.7), (x1, FRONT-.05, 3.5),
         (x0, FRONT-.05, 3.5), .3, "2f7747", "28683d")
    for x in (-11, -7.3):
        m.light(x, FRONT-1, 2.25, 3.6, "ffd19a", m.detail)
    # Blank side wall over the corner patio.
    west = m.wall((-19.6, 0), (-19.6, -15.4))
    for s, on in ((3.2, 0), (7.6, 1), (12, 0)):
        west.panel(s, 5.9, 1.7, 1.7, warm("6b513c") if on else DARK, .06)
        if m.detail:
            west.box(s, 5.75, 1.95, .16, .15, WHITE, .06)
    # Bent equipment screen and separate condensers on the white roof.
    path = [(-17.1, -9.8), (-17.1, -5.2), (-10.6, -5.2), (-8, -7.8), (-8, -10.2)]
    for a, b in zip(path, path[1:]):
        w = m.wall(a, b)
        w.box(w.length/2, 10.1, w.length, .22, .75, "8d949a")
    for x, y, w, d, h in ((-14.9, -5.8, 2.4, 1.8, 1.65), (-15, -10.7, 1.9, 1.9, 1.35),
                          (-8.4, -2.1, 2, 1.7, 1.45)):
        mechanical(m, x, y, 10.1, w, d, h, "a3aaac", vents=1)
    mechanical(m, -5.2, 2.2, 9.35, 3, 2.7, 1.65, "a3aaac")
    if m.detail:
        for x, y in ((-6.6, 8.7), (-4.3, 8.9), (-6.4, 6.4), (-3.7, 6.2)):
            m.box(x, y, 9.35, .95, .95, .8, "9ea5a6", bottom=False)
        m.box(-3.7, -7, 9.4, .22, 8.5, .17, "9ea5a6", bottom=False)


def patio(m):
    """Fenced corner garden, small bar roofs and the West Avenue rooms."""
    stucco = "c5b9a5"
    block(m, -30.2, -24.4, -5.1, 6.4, 3.55, stucco, WHITE)
    block(m, -24.4, -19.6, -5.1, 6.4, 3.8, stucco, "b8b6ae")
    block(m, -19.6, -8.8, 0, 6.4, 4.2, stucco, "c8c5bb", rim=False)
    m.box(-23.3, 0, 3.8, .75, 7.6, 1.15, "a8adae", bottom=False)
    west = m.wall((-30.2, 6.4), (-30.2, -5.1))
    for s, on in ((2, 0), (5.7, 1), (9.4, 0)):
        west.panel(s, -.15, 1.8, 1.9, warm("6b513c") if on else DARK, .06)
        if m.detail:
            west.box(s, -.3, 2.05, .18, .15, CEDAR, .06)
    # Raised timber floor hides the dip in the terrain.
    m.box(-24.9, -11.7, BASE, 10.6, 13.2, 2.45, "78695b", top="99846c", bottom=False)
    block(m, -24.3, -19.6, -9.6, -5.1, 5.05, CEDAR, "babbb6", rim=False)
    slab(m, (-24.3, -13.5, 8.2), (-20.4, -13.5, 8.2), (-20.4, -9.6, 8.3), (-24.3, -9.6, 8.3),
         .2, WHITE, INK)
    # Square fabric canopy with a central peak.
    q = [(-24.2, -18.1), (-19.8, -18.1), (-19.8, -13.6), (-24.2, -13.6)]
    m.prism(q, 7.1, 7.35, "e6e4dc", cap=False, bottom=True)
    for (a, b) in zip(q, q[1:]+q[:1]):
        m.tri((*a, 7.35), (*b, 7.35), (-22, -15.85, 8.3), "eeece4")
    for x in (-24.15, -19.95):
        for y in (-18, -13.55, -9.7):
            m.box(x, y, -.75, .17, .17, 7.85 if y < -11 else 8.85, INK, top=False, bottom=False)
    # Upper landing below the canopies.
    m.box(-22.05, -13.8, 3.6, 4.4, 8.4, .25, "8b7a68")
    rail(m, -24.25, -19.85, -18, 3.85)
    # Cedar street fence with the patio gate toward the shopfront.
    for x0, x1 in ((-30.3, -26.7), (-25.3, -19.7)):
        m.box((x0+x1)/2, -18.2, BASE, x1-x0, .14, 1.05-BASE, CEDAR, bottom=False)
    m.box(-30.3, -11.7, BASE, .14, 13, 1.05-BASE, CEDAR, bottom=False)
    for y in (-8.1, -12.3):
        m.tree(-27.4, y, -.75, 8.2, "Quercus")
    bulbs(m, (-30.2, -18, 3.2), (-24.2, -13.5, 3.7), 8)
    bulbs(m, (-30.2, -7.2, 3.2), (-24.2, -13.5, 3.7), 8)
    m.light(-26.4, -15.7, 2.4, 4.2, "ffc981", m.detail)
    if m.detail:
        cafe(m, -28.4, -15.5, -.72, "d8c9a5")
        cafe(m, -26.2, -10.2, -.72, "7f9b82")


def rear_court(m):
    """Low alley building and elevated court between the taller roofs."""
    block(m, -16.5, -8.8, 6.4, 20.4, 3.95, "b5aa9b", WHITE, rim=False)
    m.box(-5.15, 15.5, BASE, 7.3, 9.8, 3.95-BASE, "b5aa9b", top=WHITE, bottom=False)
    m.box(3, 15.1, BASE, 9, 10.6, 4.1-BASE, "86796b", top="8d7a65", bottom=False)
    mechanical(m, -5.8, 16.4, 3.95, 2.7, 2.5, 1.45, "a3aaac")
    m.box(-5.3, 14, 3.95, 3.2, 1.8, 1.2, "b8bcba", bottom=False)
    slab(m, (-.4, 12.3, 7.3), (2.7, 12.3, 7.3), (2.7, 17, 7.35), (-.4, 17, 7.35), .16, SILVER, INK)
    slab(m, (4, 13.7, 7.2), (6.7, 13.7, 7.7), (6.7, 20, 7.7), (5.4, 20, 7.45), .16, SILVER, INK)
    for x, y in ((-.2, 12.5), (2.5, 12.5), (-.2, 16.8), (2.5, 16.8), (4.3, 13.9), (5.6, 19.7)):
        m.box(x, y, 4.1, .13, .13, 3.1, INK, top=False, bottom=False)
    rail(m, -1.4, 7.4, 20.3, 4.1)
    alley = m.wall((7.4, 20.4), (-16.5, 20.4))
    for s, on in ((4.8, 0), (10.6, 0), (18.6, 1)):
        alley.panel(s, .55, 1.25, 2.3, metal("60676a"), .06)
        if on:
            alley.panel(s+2, 1.7, 1.2, .9, warm("6b513c"), .06)
    m.light(.9, 14.6, 6.8, 3.7, "ffc981", m.detail)


def brown_gable(m):
    """710: brown gable to Sixth Street with a shallow roof behind it."""
    side = "687e8c"
    front = "754d3b"
    gable(m, -1.35, 5.55, 13.15, FRONT, -10, 10.15, 12.65, 9.95, front, side, BROWN)
    # Rear roof has a long, very shallow crown and a lower east gutter strip.
    for y0, y1, z0, z1 in ((-10, 0, 9, 9.35), (0, 10, 9.35, 9)):
        m.quad((-1.4, y0, z0), (9.1, y0, z0), (9.1, y1, z1), (-1.4, y1, z1), standing_seam("9fa4a4"))
        m.quad((9.1, y0, BASE), (9.1, y1, BASE), (9.1, y1, z1), (9.1, y0, z0), side)
    m.quad((9.1, 10, BASE), (-1.4, 10, BASE), (-1.4, 10, 9), (9.1, 10, 9), side)
    block(m, 9.1, 13.1, -10, 10, 8.15, side, "b9bcb8", rim=False)
    block(m, 7.5, 13.1, 10, 20.4, 7.95, "9b9f9d", "c6c6bf")
    for x, y, h in ((2.4, -.3, 1.15), (6.1, 1, 1.2)):
        mechanical(m, x, y-.7, 9.3, 1.5, 2.6, h, "9da5a8", vents=1)
    mechanical(m, 10.8, -7.3, 8.15, 2.5, 2.2, 1.45, "9da5a8", vents=1)
    for x, y in ((9.8, 17.7), (9.6, 14.5), (10.1, 11.5)):
        mechanical(m, x, y, 7.95, 1.9, 1.5, .85, "9da5a8", vents=1)
    w = m.wall((-1.35, FRONT), (13.15, FRONT))
    # Upper doors open to a projecting balcony, above a broad shopfront.
    panes(m, w, 2.2, 12.2, 4.65, 2.75, 6, (1, 4), CEDAR)
    m.box(5.9, FRONT-.72, 4.15, 13.4, 1.45, .27, INK)
    rail(m, -.8, 12.6, FRONT-1.38, 4.42)
    for x in (-.6, 5.9, 12.4):
        m.box(x, FRONT-1.33, BASE, .2, .2, 4.15-BASE, INK, top=False, bottom=False)
    panes(m, w, 1, 5.5, .55, 2.9, 3, (0, 2), INK)
    panes(m, w, 8.8, 13.4, .7, 2.75, 3, (1,), INK)
    w.panel(7.15, -.1, 2.2, 3.55, CEDAR, .06)
    if m.detail:
        for s in (6.62, 7.68):
            w.panel(s, .25, .8, 2.65, DARK, .1)
        w.panel(6.9, 9.1, 1.5, 1.2, DARK, .06)
        w.box(6.9, 8.95, 1.8, .18, .14, CEDAR, .08)
        for z in (8.35,):
            w.box(7.25, z, 14.3, .16, .2, CEDAR, .08)
    else:
        w.panel(6.9, 9.1, 1.5, 1.2, DARK, .06)
    y = FRONT-.66
    bulbs(m, (-1.3, y, 9.92), (5.55, y, 12.42), 11)
    bulbs(m, (5.55, y, 12.42), (13.1, y, 9.72), 12)
    for x in (1.7, 10):
        m.light(x, FRONT-.8, 3.4, 3.7, "ffc47e", m.detail)


def silver_gable(m):
    """706: ribbed metal gable, connector and tall hall toward the alley."""
    wall = "7c888f"
    face = "a9afae"
    gable(m, 13.2, 19.75, 22.95, FRONT, -4, 10.1, 12.35, 11.55, face, wall, SILVER)
    # Connector lifts gently to the east, then the hall falls to the alley.
    slab(m, (13.15, -4, 11.45), (23.5, -4, 12.15), (23.5, 2.5, 12.15), (13.15, 2.5, 11.45), .18,
         standing_seam("adb3b3"), wall)
    m.box(18.32, -.75, BASE, 10.3, 6.5, 11.25-BASE, wall, top=False, bottom=False)
    m.tri((13.2, -4, 11.25), (23.45, -4, 11.25), (23.45, -4, 11.97), wall)
    m.quad((23.47, -4, 11.25), (23.47, 2.5, 11.25), (23.47, 2.5, 11.97), (23.47, -4, 11.97), wall)
    x0, x1, y0, y1, hi, lo = 13.1, 26.15, 2.5, 20.45, 12.45, 8.05
    m.quad((x0, y0, BASE), (x1, y0, BASE), (x1, y0, hi), (x0, y0, hi), wall)
    m.quad((x1, y0, BASE), (x1, y1, BASE), (x1, y1, lo), (x1, y0, hi), wall)
    m.quad((x1, y1, BASE), (x0, y1, BASE), (x0, y1, lo), (x1, y1, lo), wall)
    m.quad((x0, y1, BASE), (x0, y0, BASE), (x0, y0, hi), (x0, y1, lo), wall)
    m.quad((x0, y0, hi), (x1, y0, hi), (x1, y1, lo), (x0, y1, lo), standing_seam("8f999f"))
    # Open-topped service strip and low entrance beside the next property.
    block(m, 22.95, 26.1, -12.7, 2.5, 9.05, wall, "bfc1bb", rim=False)
    block(m, 22.95, 26.1, FRONT+.5, -12.7, 5.7, CEDAR, "a9aaa5", rim=False)
    for y in (-10.3, -7.4, -4.5, -1.4):
        if m.detail:
            m.rail([(23.2, y, 9.35), (24.6, y, 9.35), (25.3, y-.35, 9.35), (25.5, y-1.1, 9.35)],
                   .13, "d0d3d2", 5)
        else:
            m.box(24.3, y, 9.2, 2.2, .28, .28, "d0d3d2")
    w = m.wall((13.2, FRONT), (22.95, FRONT))
    panes(m, w, 1.1, 8.7, 4.95, 2.6, 5, (0, 3), INK)
    panes(m, w, .8, 5.1, 1, 2.75, 3, (1,), INK)
    w.panel(7.2, .3, 2.1, 3.3, CEDAR, .06)
    m.box(18.1, FRONT-.6, 4.1, 9.2, 1.25, .22, INK)
    if m.detail:
        for s in (6.68, 7.72):
            w.panel(s, .6, .78, 2.45, DARK, .1)
        for z in (8.15, 9.05):
            w.box(4.87, z, 9.5, .1, .1, wall, .05)
    w.panel(6.25, 9.35, 1.1, 1.1, DARK, .06)
    s = m.wall((22.95, FRONT+.5), (26.1, FRONT+.5))
    s.panel(1.6, .5, 1.3, 2.5, DARK, .06)
    s.panel(1.6, 3.65, 1.8, .9, warm("6b513c"), .06)
    m.light(18.8, FRONT-.8, 3.4, 3.6, "ffc47e", m.detail)
    alley = m.wall((26.15, 20.45), (13.1, 20.45))
    for q in (2.4, 9.6):
        alley.panel(q, 1.15, 2.2, 2.6, metal("596166"), .06)
        if m.detail:
            alley.box(q, 3.8, 2.6, .8, .14, INK, .4)
    alley.panel(6, 5.25, 1.5, 1, warm("6b513c"), .06)


def build(m):
    corner_block(m)
    patio(m)
    rear_court(m)
    brown_gable(m)
    silver_gable(m)
