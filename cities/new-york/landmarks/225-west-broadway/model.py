"""Two joined Federal houses behind one stucco front, 225-227 West Broadway.

Local -Y faces West Broadway, so distance along the front runs north to south.
"""
from art import glass, metal, window

PLACE = dict(name="225 West Broadway", at=[-74.0060215, 40.7192211], angle=-121.19,
             group="building", view=[0, -3, 5, 20.2, 41, 137], detail=60,
             anchor=[0, 0, 12], replace=[[0, 0, 5, 7]])

PLAN = [(-5.83, -7.59), (5.81, -7.59), (5.83, 7.58), (-5.81, 7.58)]
ROOF, TOP = 10.07, 10.55
SPLIT = 4.99  # fifteen and twenty foot houses

WHITE, GREY, BLOCK = "dedbd2", "a19b97", "aaa297"
MEMBRANE, COPING = "565a5e", metal("a9acab")
FRAME, STEEL = metal("34383a"), metal("b4b9ba")
DARK = [glass(c) for c in ("40525c", "4b5f69", "394a54")]
CANVAS, STEP = "5e6266", "55585a"

# s0, s1, z0, z1, columns, rows, occupied panes
NORTH = [(.72, 2.3, .95, 2.7, 2, 1, (0, 1)),
         (2.95, 3.98, .1, 2.55, 1, 1, ()),
         (2.4, 3.6, 4.3, 5.55, 2, 1, ()),
         (1.95, 3.95, 6.95, 8.45, 2, 1, (1,))]
SOUTH = [(6.2, 7.14, .85, 3.1, 1, 1, ()),
         (7.5, 9, .85, 3.1, 2, 1, (0, 1)),
         (9.4, 10.42, 1.15, 3.1, 2, 1, (1,)),
         (7, 10, 5.15, 8.35, 3, 2, (1,))]


def opening(m, wall, hole, tone):
    s0, s1, z0, z1, cols, rows, occupied = hole
    back = -.2 if m.detail else .03
    if m.detail:
        # Stucco returns, then a slim dark frame against the glass.
        p = wall.pt
        m.quad(p(s0, z0), p(s1, z0), p(s1, z0, back), p(s0, z0, back), tone)
        m.quad(p(s0, z1, back), p(s1, z1, back), p(s1, z1), p(s0, z1), tone)
        m.quad(p(s0, z0), p(s0, z0, back), p(s0, z1, back), p(s0, z1), tone)
        m.quad(p(s1, z0, back), p(s1, z0), p(s1, z1), p(s1, z1, back), tone)
    w, h = (s1-s0)/cols, (z1-z0)/rows
    for j in range(rows):
        for i in range(cols):
            k = i+j*cols
            paint = window("5f6460") if k in occupied else DARK[(k+int(s0*3))%3]
            wall.panel(s0+(i+.5)*w, z0+j*h, w, h, paint, back)
    if m.detail:
        for i in range(cols+1):
            s = min(max(s0+i*w, s0+.04), s1-.04)
            wall.box(s, z0, .08, .08, z1-z0, FRAME, back+.05)
        for j in range(rows+1):
            z = min(max(z0+j*h-.04, z0), z1-.08)
            wall.box((s0+s1)/2, z, s1-s0, .07, .08, FRAME, back+.05)


def house(m, wall, s0, s1, holes, tone):
    """A stucco sheet with its openings cut out as nonoverlapping panels."""
    if not m.detail:
        wall.panel((s0+s1)/2, -.3, s1-s0, TOP+.3, tone, 0)
    else:
        cuts = sorted({-.3, TOP, *(z for h in holes for z in h[2:4])})
        for a, b in zip(cuts, cuts[1:]):
            s = s0
            for h in sorted(h for h in holes if h[2] <= a and h[3] >= b):
                wall.panel((s+h[0])/2, a, h[0]-s, b-a, tone, 0)
                s = h[1]
            wall.panel((s+s1)/2, a, s1-s, b-a, tone, 0)
    for h in holes:
        opening(m, wall, h, tone)


def stoop(m, wall):
    s0, s1, rise = 5.65, 9.25, .17
    wall.box((s0+s1)/2, -.3, s1-s0, .95, .3+5*rise, STEP, .475)
    for i in range(4):
        wall.box((s0+s1)/2, -.3, s1-s0, .29, .3+(4-i)*rise, STEP, 1.095+.29*i)
    if not m.detail:
        return
    for s in (s0+.06, 7.32, s1-.06):
        top = [wall.pt(s, 1.75, .3), wall.pt(s, 1.75, .95), wall.pt(s, .95, 2.05)]
        m.rail(top, .03, STEEL)
        m.beam(wall.pt(s, 1.3, .95), wall.pt(s, .5, 2.05), .022, STEEL, 4)
        for out, foot, head in ((.3, .85, 1.75), (.95, .85, 1.75), (2.05, 0, .95)):
            m.beam(wall.pt(s, foot, out), wall.pt(s, head, out), .03, STEEL)


def awning(m, wall):
    s0, s1 = 6.05, 10.55
    p = wall.pt
    a, b = p(s0, 4.15, .06), p(s1, 4.15, .06)
    c, d = p(s1, 3.5, 1.3), p(s0, 3.5, 1.3)
    e, f = p(s1, 3.24, 1.3), p(s0, 3.24, 1.3)
    m.quad(d, c, b, a, CANVAS)
    m.quad(f, e, c, d, CANVAS)
    # The lining sits clear of the canvas so the two never share a plane.
    a, b = p(s0, 4.07, .06), p(s1, 4.07, .06)
    c, d = p(s1, 3.42, 1.25), p(s0, 3.42, 1.25)
    e, f = p(s1, 3.24, 1.25), p(s0, 3.24, 1.25)
    m.quad(a, b, c, d, "45494c")
    m.quad(d, c, e, f, "45494c")
    if m.detail:
        wall.box((s0+s1)/2, 4.13, s1-s0+.1, .16, .15, STEEL, .08)
        for s in (s0+.05, s1-.05):
            m.beam(p(s, 3.2, .04), p(s, 3.46, 1.26), .02, STEEL, 4)


def roof(m):
    inner = [(-5.59, -7.33), (5.57, -7.33), (5.59, 7.34), (-5.57, 7.34)]
    m.cap(inner, ROOF, MEMBRANE)
    m.cap(PLAN, TOP, COPING, [inner[::-1]])
    m.sides(inner[::-1], ROOF, inner[::-1], TOP, BLOCK)
    # The old party wall still divides the two roofs.
    m.box(-.84, 0, ROOF, .24, 14.6, .26, "777a7b", bottom=False)
    # Rooftop items are laid out from simple fractions of the surveyed plan.
    # Low pale screen, half the front wide and centred, behind the front parapet, returning at its south end.
    m.box(0, -6, ROOF+.26, 5.8, .32, .5, "c4c8c8")
    m.box(2.74, -5.465, ROOF+.26, .32, .75, .5, "c4c8c8")
    # Condensers line up toward the rear, beside a narrow raised skylight.
    for i in range(4):
        y = 1+1.5*i
        m.box(-3.3, y, ROOF, .85, 1.02, .95, "b5babb", bottom=False)
        if m.detail:
            m.column(-3.3, y, ROOF+.95, .33, .05, "3e4447", 10)
            m.box(-3.3, y, ROOF+.35, .89, .8, .07, "7d8385")
    m.box(2.5, 0, ROOF, 2.5, .8, .3, "c0c4c3", bottom=False)
    m.box(2.5, 0, ROOF+.3, 2.26, .56, .08, glass("7893a0"), bottom=False)
    m.column(1, 6, ROOF, .27, .75, STEEL, 10)
    if m.detail:
        m.column(1, 6, ROOF+.75, .4, .14, STEEL, 10, .1)
        for x, y in ((4.3, 5.2), (2.4, 4.3), (-4.5, -2.4)):
            m.column(x, y, ROOF, .075, .55, "8c9193", 7)
        m.beam((-2.6, .5, ROOF+.14), (-2.6, 6.5, ROOF+.14), .06, "9ba0a1", 5)


def build(m):
    walls = m.walls(PLAN)
    for wall in walls[1:]:
        wall.panel(wall.length/2, -.3, wall.length, TOP+.3, BLOCK, 0)
    front = walls[0]
    house(m, front, 0, SPLIT, NORTH, WHITE)
    house(m, front, SPLIT, front.length, SOUTH, GREY)
    roof(m)
    stoop(m, front)
    awning(m, front)
    if m.detail:
        front.box(SPLIT, 0, .07, .07, TOP-.1, "8fa3b0", .035)
        # Two up-and-down sconces, a planter, the alarm and sprinkler siamese.
        for s in (5.65, 10.9):
            front.box(s, 3.22, .13, .16, .36, STEEL, .1)
        front.box(9.91, .72, 1.2, .24, .33, "8a8782", .13)
        for i in range(4):
            front.box(9.5+.27*i, 1.05, .2, .16, .14, ("66804f", "a04b43")[i%2], .13)
        front.box(11.15, 4.35, .24, .12, .24, "b5342c", .07)
        front.box(11.02, .8, .42, .14, .18, metal("7f8a80"), .08)
    front_x = .5*(6.05+10.55)
    m.light(*front.pt(front_x, 3.1, .9), 3.2, "ffbf84")
