"""38 White Street, a painted Neo-Grec store and loft building of 1880.

Local x runs east along White Street, y runs north into the lot. The origin is
the middle of the street front at sidewalk level.
"""
from art import brick, glass, lit, metal, warm

W = 3.6  # half of the street front

# NYC building footprint, rotated onto the street grid. Counterclockwise.
PLAN = [(-W, 0), (W, 0), (W, 23.58), (11.54, 23.58), (11.54, 28.65),
        (9.5, 28.65), (9.5, 37.16), (4.23, 37.16), (4.23, 28.61), (-W, 28.61)]
# The same outline drawn in slightly, so that only this record is replaced.
MASK = [(-3.3, .3), (3.3, .3), (3.3, 23.88), (11.24, 23.88), (11.24, 28.35),
        (9.2, 28.35), (9.2, 36.86), (4.53, 36.86), (4.53, 28.31), (-3.3, 28.31)]

PLACE = dict(name="38 White Street", at=[-74.00447503, 40.71877069], angle=-31.018,
             group="building", view=[0, 3, 13.5, 20.15, 56, 78],
             anchor=[0, 8, 25], detail=40, replace=[MASK])

FRONT = brick("55606c")      # painted brick
IRON = metal("37414c")       # cast iron and fire escape
STONE = "687481"             # painted stone trim
DARK = "2b333c"
SASH = "d9d4c4"
INFILL = brick("87493c")     # storefront brick
REAR = brick("9a7263")
COPING = "8d8a84"
ROOF = "66696d"
DECK = "94846f"
PANES = ("41525f", "4c5f6b", "384854")

# Floor lines above the store and the roof levels seen by the 2017 survey.
LEVEL = [0, 5.35, 9.75, 13.95, 17.95, 21.55]
EAVE, ROOF_FRONT, ROOF_BACK, TERRACE = 23.0, 22.8, 22.2, 22.5

# (floor, window from the west) occupied on the street front
OCCUPIED = {(1, 3), (2, 0), (3, 2), (3, 3)}


def pane(floor, i, on):
    return warm("a8906b") if on else glass(PANES[(floor*5 + i*7) % 3])


def storefront(m, w):
    """Five iron piers with brick infill, two arched windows and two doors."""
    c = w.length/2
    w.panel(c, 0, w.length, 4.75, INFILL, .03)
    for i, s in enumerate((.27, 1.92, c, 5.28, 6.93)):
        end = i in (0, 4)
        width = .5 if end else .24
        w.box(s, 0, width, .3, 4.75, IRON, .15)
        if m.detail:
            w.box(s, 0, width+.1, .42, .42, IRON, .17)
            w.box(s, 3.02, width+.13, .42, .2, IRON, .17)
            if end:
                w.panel(s, .62, .26, 2.2, DARK, .315)
                w.panel(s, 3.4, .26, 1.1, DARK, .315)
                w.box(s, 4.4, width+.04, .56, .95, IRON, .3)
    for s, width in ((1.09, 1.0), (2.76, 1.0)):
        w.arch(s, .55, width+.16, 2.55, IRON, .06, 8 if m.detail else 4)
        w.arch(s, .98, width-.12, 1.98, warm("b48b67"), .09, 8 if m.detail else 4)
        if m.detail:
            w.panel(s, 2.2, width, .14, IRON, .12)
            w.panel(s, 2.34, .05, .56, IRON, .12)
    w.panel(4.44, 0, 1.4, 3.4, DARK, .06)
    for s in (4.12, 4.76):
        w.panel(s, .55, .46, 2.6, warm("a98464") if s > 4.5 else glass(PANES[0]), .09)
    w.arch(6.1, 0, 1.0, 3.0, DARK, .06, 8 if m.detail else 4)
    if m.detail:
        w.arch(6.1, 2.33, .82, .56, warm("8f9a78"), .09, 8)
        w.panel(6.1, .1, .78, 2.12, "303b47", .09)
        w.box(3.65, 0, 2.9, .95, .14, "4a4d50", .48)
    w.box(c, 4.75, w.length, .5, .34, IRON, .25)
    w.box(c, 5.09, w.length, .72, .26, IRON, .36)


def upper_front(m, w):
    """Two bays, each holding a pair of windows between broad brick piers."""
    c = w.length/2
    for f in range(1, 5):
        z, top = LEVEL[f], LEVEL[f+1]
        head = top - (1.0 if f in (1, 3) else .82)
        sill = z + (.55 if f == 1 else .72)
        w.box(c, z+(.3 if f > 1 else .27), w.length, .2, .18, STONE, .1)
        for b, s in enumerate((2.05, 5.15)):
            w.panel(s, sill, 2.5, head-sill, DARK, .02)
            w.box(s, sill-.14, 2.62, .24, .14, STONE, .12)
            for j, side in enumerate((-1, 1)):
                i = b*2 + j
                x = s + side*.63
                frame = DARK if f == 1 else SASH
                w.panel(x, sill, 1.06, head-sill, frame, .04)
                gap = .06 if f == 1 else .1
                h = (head-sill-3*gap)/2
                for row in range(2):
                    w.panel(x, sill+gap+row*(h+gap), 1.06-2*gap, h,
                            pane(f, i+row, (f, i) in OCCUPIED), .07)
            # The mullion reads as a slender pier.
            w.box(s, sill, .2, .18, head-sill, IRON, .09)
            if f == 3:
                # A shallow segmental hood crosses each fourth-floor pair.
                arc = [(s-1.36+2.72*k/6, head+.05+.36*(1-((k-3)/3)**2))
                       for k in range(7)]
                for (a, u), (d, v) in zip(arc, arc[1:]):
                    m.quad(w.pt(a, u, .17), w.pt(d, v, .17),
                           w.pt(d, v+.2, .17), w.pt(a, u+.2, .17), STONE)
                    m.quad(w.pt(a, u+.2, .17), w.pt(d, v+.2, .17),
                           w.pt(d, v+.2, 0), w.pt(a, u+.2, 0), STONE)
            else:
                w.box(s, head, 2.7, .2, .2, STONE, .1)
            if f in (1, 4) and m.detail:
                for k in range(9):
                    w.box(s-1.14+k*.285, head+.24, .15, .2, .2, STONE, .1)
        for s, width in ((.35, .56), (c, .44), (w.length-.35, .56)):
            w.box(s, z+.48, width, .13, head-z-.48, FRONT, .065)
            if m.detail:
                w.box(s, head-.02, width+.12, .26, .3, STONE, .13)


def cornice(m, w):
    c, n = w.length/2, 11
    w.box(c, 21.5, w.length, .24, .2, STONE, .12)
    w.panel(c, 21.7, w.length, .95, IRON, .04)
    for i in range(n if m.detail else 5):
        s = .22 + (w.length-.44)*i/((n if m.detail else 5)-1)
        w.box(s, 21.75, .17, .56, .83, IRON, .28)
    w.box(c, 22.58, w.length, .86, .18, IRON, .43)
    w.box(c, 22.76, w.length, 1.02, .24, IRON, .51)


def fire_escape(m, w):
    """Four landings on the west bay. Every flight drops to the east."""
    a, b, out = .42, 3.95, 1.05
    floors = [LEVEL[i]+.4 for i in range(1, 5)]
    for i, z in enumerate(floors):
        w.box((a+b)/2, z, b-a, out-.12, .07, IRON, (out+.12)/2)
        path = [w.pt(a, z+.95, .15), w.pt(a, z+.95, out),
                w.pt(b, z+.95, out), w.pt(b, z+.95, .15)]
        m.rail(path, .026, IRON, 4 if m.detail else 3)
        if m.detail:
            for k in range(15):
                s = a + (b-a)*k/14
                m.beam(w.pt(s, z, out), w.pt(s, z+.95, out), .014, IRON, 3)
            for s in (a, b):
                m.beam(w.pt(s, z+.5, .15), w.pt(s, z+.5, out), .014, IRON, 3)
                m.beam(w.pt(s, z-.75, .08), w.pt(s, z, out-.1), .025, IRON, 3)
        if i:
            low = floors[i-1]
            top, foot = (a+.5, z+.04), (b-.4, low+.07)
            for d in (.42, .9):
                m.beam(w.pt(*top, d), w.pt(*foot, d), .045, IRON, 4)
            if m.detail:
                m.beam(w.pt(top[0], top[1]+.8, .92),
                       w.pt(foot[0], foot[1]+.8, .92), .02, IRON, 3)
                for k in range(1, 14):
                    t = k/14
                    w.box(top[0]+(foot[0]-top[0])*t, top[1]+(foot[1]-top[1])*t,
                          .21, .46, .03, IRON, .66)
    if m.detail:
        for d in (.5, .9):
            m.rail([w.pt(a+.12, floors[-1], d), w.pt(a+.12, 23.9, d),
                    w.pt(a+.12, 23.9, d-1.2)], .024, IRON, 3)
        for k in range(14):
            z = floors[-1]+.35+k*.36
            m.beam(w.pt(a+.12, z, .5), w.pt(a+.12, z, .9), .014, IRON, 3)


def blade_sign(m, w):
    """Blank double-sided shop sign with a plain light tube along its edge."""
    s = 3.74
    w.box(s, 3.4, .26, 1.75, 1.3, "20262f", 1.28)
    for side in (-1, 1):
        x = s + side*.15
        corners = [w.pt(x, z, d) for d, z in
                   ((.52, 3.5), (2.04, 3.5), (2.04, 4.6), (.52, 4.6))]
        for k, tint in enumerate(("63d2a2", "5fa8ff", "f06bc4", "5fa8ff")):
            m.beam(corners[k], corners[(k+1) % 4], .028, lit(tint), 3)
    if m.detail:
        m.beam(w.pt(s, 4.78, .1), w.pt(s, 4.78, 2.2), .035, IRON, 4)
    m.light(*w.pt(s, 2.6, 1.5), 3.2, "b58cff")


def rear_windows(m, w, n, seed, first=1):
    """Simple double-hung windows where courts and yards leave a wall open."""
    for f in range(first, 5):
        z = LEVEL[f] + .85
        for i in range(n):
            s = w.length*(i+.5)/n
            on = (f*5 + i*3 + seed) % 9 == 0
            w.panel(s, z, 1.16, 2.35, SASH, .03)
            for row in range(2):
                w.panel(s, z+.09+row*1.11, .98, 1.03, pane(f, i+row, on), .06)
            if m.detail:
                w.box(s, z-.14, 1.4, .2, .14, COPING, .1)
                w.box(s, z+2.35, 1.4, .1, .2, COPING, .05)


def skylight(m, x, y, z, w, d, tint):
    m.box(x, y, z, w, d, .3, "a5a9a8", bottom=False)
    m.box(x, y, z+.3, w-.18, d-.18, .06, tint, bottom=False)


def deck(m, x0, y0, x1, y1, z):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, .14, DECK, bottom=False)
    if m.detail:
        n = round((x1-x0)/.6)
        for i in range(1, n):
            x = x0 + (x1-x0)*i/n
            m.quad((x-.035, y0, z+.16), (x+.035, y0, z+.16),
                   (x+.035, y1, z+.16), (x-.035, y1, z+.16), "74675a")


def railing(m, path, z):
    pts = [(*p, z+1.05) for p in path]
    m.rail(pts, .03, IRON, 3)
    if m.detail:
        m.rail([(x, y, z+.55) for x, y, _ in pts], .016, IRON, 3)
        for p, q in zip(path, path[1:]):
            length = ((q[0]-p[0])**2 + (q[1]-p[1])**2)**.5
            n = max(1, round(length/1.5))
            for i in range(n+1):
                x, y = (p[k]+(q[k]-p[k])*i/n for k in (0, 1))
                m.beam((x, y, z), (x, y, z+1.05), .025, IRON, 3)


def roof(m):
    # The front roof falls gently toward the rear, behind low party walls.
    m.quad((-W, 0, ROOF_FRONT), (W, 0, ROOF_FRONT),
           (W, 18, ROOF_BACK), (-W, 18, ROOF_BACK), ROOF)
    m.cap([(-W, 18), (W, 18)] + PLAN[2:], ROOF_BACK, ROOF)
    for x in (-W+.14, W-.14):
        m.box(x, 9.3, ROOF_BACK, .28, 18.6, EAVE-ROOF_BACK, REAR,
              top=COPING, bottom=False)
    for i, w in enumerate(m.walls(PLAN)):
        if i in (0, 1, 9):
            continue
        w.box(w.length/2, ROOF_BACK, w.length, .24, .34, REAR, -.12, top=COPING)
    # Stair bulkhead at the neck between the front and rear lofts.
    m.box(2.88, 20.9, ROOF_BACK, 1.38, 3.9, 2.3, "c9c6bd", top="e4e2da", bottom=False)
    if m.detail:
        w = m.wall((2.19, 22.85), (2.19, 18.95))
        w.panel(2.9, TERRACE+.16, .8, 1.75, DARK, .03)
    glazed = glass("7fa59b")
    for x, y, w, d, z, tint in (
            (-2.0, 11.6, 1.15, 1.35, 22.4, glass("35434e")),
            (1.9, 14.8, 1.15, 1.35, 22.27, glass("35434e")),
            (1.9, 11.2, 1.2, 1.35, 22.4, glazed),
            (-2.0, 16.4, .8, 1.3, 22.22, glazed)):
        skylight(m, x, y, z, w, d, tint)
    # White equipment lines the west parapet.
    for y in (9.6, 12.4, 14.6, 17.0):
        m.box(-2.98, y, 22.2, .42, 1.15, 1.0, "d9dbd8", bottom=False)
    deck(m, -3.3, 19, 2.15, 28.25, TERRACE-.14)
    deck(m, 3.7, 23.95, 11.2, 28.25, ROOF_BACK)
    deck(m, 4.55, 28.3, 9.2, 36.8, ROOF_BACK)
    railing(m, [(-3.48, 18.9), (-3.48, 28.45), (4.36, 28.45), (4.36, 37.0),
                (9.36, 37.0), (9.36, 28.5), (11.4, 28.5), (11.4, 23.72),
                (3.7, 23.72)], ROOF_BACK+.3)
    if m.detail:
        for x, y, w, d in ((-2.9, 21.2, .5, 1.5), (-2.9, 24.6, .5, 1.6),
                           (.6, 27.8, 1.8, .5), (8.75, 33.8, .5, 2.2)):
            m.box(x, y, TERRACE-.2, w, d, .7, "705d4c", top="59704d", bottom=False)
        for x, y in ((-.6, 22.6), (6.8, 32.2)):
            m.box(x, y, TERRACE+.38, 1.7, .85, .07, "b19a78")
            m.box(x, y, TERRACE-.2, .7, .4, .6, "766551", bottom=False)
        for x, y, h in ((-.4, 6.5, .8), (2.6, 4.2, 1.2), (.7, 16.8, .7)):
            m.column(x, y, 22.2, .11, h+.4, metal("a9aca9"), 6)


def build(m):
    walls = m.walls(PLAN)
    for i, w in enumerate(walls):
        # Side walls meet the front roof slope inside the party-wall copings.
        w.panel(w.length/2, -.3, w.length,
                (EAVE if i == 0 else ROOF_BACK)+.3, FRONT if i == 0 else REAR, 0)
    front = walls[0]
    storefront(m, front)
    upper_front(m, front)
    cornice(m, front)
    fire_escape(m, front)
    blade_sign(m, front)
    m.quad((W, .02, EAVE), (-W, .02, EAVE), (-W, .02, 22.5), (W, .02, 22.5), IRON)
    m.quad((-W, .02, EAVE), (W, .02, EAVE), (W, -.02, EAVE), (-W, -.02, EAVE), IRON)

    rear_windows(m, walls[2], 3, 2)      # south court
    rear_windows(m, walls[3], 2, 4)      # east yard
    rear_windows(m, walls[4], 1, 7)
    rear_windows(m, m.wall((9.5, 28.65), (9.5, 33.9)), 2, 1)
    rear_windows(m, walls[6], 2, 5)      # north end
    rear_windows(m, walls[7], 3, 3)
    rear_windows(m, walls[8], 3, 8)
    rear_windows(m, m.wall((-W, 28.61), (-W, 19.1)), 3, 6)  # west yard
    roof(m)
