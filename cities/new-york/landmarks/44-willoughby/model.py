"""A painted brick corner block with a fire escape and wraparound blank signs."""
from art import clear_glass, glass, metal, rectangle, warm, window

PLACE = dict(name="44 Willoughby Street", at=[-73.9870568, 40.6921109], angle=-2.5,
             group="attraction", order=640, detail=58,
             view=[0, 0, 7.4, 20.35, 60, 138], anchor=[0, 0, 16.8],
             replace=[[0, 0, 4, 4]])

W, D, ROOF = 18.05, 9.2, 15.65          # city footprint and roof height
DECK = ROOF-.62
HEADS = (7.35, 10.75, 13.85)            # window heads, floors two to four
WIDE, TALL = 1.02, 1.95
# Bays run from the left of each front, seen from the street.
NORTH = (1.65, 4.15, 6.65, 10.55, 12.45, 14.35, 16.25)
WEST = (1.55, 3.6, 5.65, 7.7)
OCCUPIED = {("n", 0, 4), ("n", 1, 1), ("n", 2, 5), ("w", 0, 2), ("w", 2, 1)}


def opening(m, wall, s, head, lit, trim, sill, w=WIDE, h=TALL):
    pane = window("5b5650") if lit else glass("3d4a54")
    wall.panel(s, head-h, w, h, pane, .05)
    if m.detail:
        for side in (-1, 1):
            wall.panel(s+side*(w/2-.035), head-h, .07, h, trim, .085)
        for z in (head-h, head-h*.52, head-.08):
            wall.panel(s, z, w, .08, trim, .1)
        wall.box(s, head-h-.13, w+.24, .2, .13, sill, .07)


def shopfront(m, wall, start, end, count, doors, bright, frame):
    """Dark glazing under the sign band, with only a few lamps left on."""
    step = (end-start)/count
    for i in range(count):
        s = start+step*(i+.5)
        low = .12 if i in doors else .55
        wall.panel(s, low, step-.2, 3.02-low, warm("6a5a4b") if i in bright else glass("35404a"), .06)
        if m.detail:
            wall.panel(s, 2.34, step-.2, .08, frame, .1)
            if i in doors:
                wall.panel(s, low, .08, 2.22, frame, .1)
    if m.detail:
        for i in range(count+1):
            wall.box(start+step*i, -.1, .15, .14, 3.12, frame, .07)


def fire_escape(m, wall, iron):
    """Three landings over the eastern bays, joined by steep stairs."""
    left, right, out = .75, 7.45, 1.02
    levels = [h-TALL-.3 for h in HEADS]
    for z in levels:
        wall.box((left+right)/2, z, right-left, out, .09, iron, out/2+.06)
        if not m.detail:
            continue
        for rise in (.5, .98):
            m.rail([wall.pt(left, z+rise, .08), wall.pt(left, z+rise, out),
                    wall.pt(right, z+rise, out), wall.pt(right, z+rise, .08)], .025, iron, 4)
        for i in range(15):
            s = left+(right-left)*i/14
            m.beam(wall.pt(s, z, out), wall.pt(s, z+.98, out), .016, iron, 3)
        for s in (left+.2, right-.2):
            m.beam(wall.pt(s, z-.7, .05), wall.pt(s, z, out-.1), .03, iron, 4)
    if m.detail:
        for k, (a, b) in enumerate(zip(levels, levels[1:])):
            s, t = (2.7, 5.6) if k else (5.6, 2.7)
            for off in (.42, .84):
                m.beam(wall.pt(s, a+.09, off), wall.pt(t, b+.05, off), .035, iron, 4)
            for j in range(1, 11):
                f = j/11
                m.beam(wall.pt(s+(t-s)*f, a+.09+(b-a)*f, .42),
                       wall.pt(s+(t-s)*f, a+.09+(b-a)*f, .84), .02, iron, 3)


def dish(m, x, y, z, iron):
    """Small satellite dish on a mast, turned to the southwest sky."""
    m.beam((x, y, z), (x, y, z+.75), .035, iron, 5)
    m.beam((x+.08, y+.08, z+.72), (x-.1, y-.1, z+.86), .06, "c9c8c2", 10, .36)


def rooftop(m, coping, iron):
    # Positions judged from the 2024 overhead view, sizes estimated.
    m.box(2.15, .55, DECK, 2.2, 1.45, .95, metal("8d9291"))
    m.box(.55, -3.55, DECK, 1.6, 1.15, .42, metal("a3aaa8"),
          top=clear_glass("8fa6ad") if m.detail else "8fa6ad")
    m.box(-1.0, -3.6, DECK, 1.1, 1.1, .5, "a9b5b2")
    for x in (1.1, 4.1, 6.1):            # flues along the south party wall
        m.box(x, -D/2+.3, DECK, .6, .5, 1.15, coping)
    if not m.detail:
        return
    m.box(-4.7, 3.55, DECK, 2.6, 1.4, .05, "c3c1b4", bottom=False)
    for x in (1.62, 2.68):
        m.column(x, .55, DECK+.95, .4, .1, "4c5355", 12)
    for i in range(1, 4):
        m.box(.55-.8+.4*i, -3.55, DECK+.42, .05, 1.15, .05, iron)
    for x, y in ((-4.2, -1.1), (5.7, -1.5), (3.9, -1.9), (7.9, -3.3)):
        m.column(x, y, DECK, .1, .7, "6b6864", 7)
    for y in (2.9, 1.4, .1):
        dish(m, -W/2+.75, y, DECK, iron)


def build(m):
    paint, band = "6c5046", "76594d"
    coping, iron = "5d443b", metal("2f3234")
    white, yellow, green = "dedad0", "c99a3e", "304c40"
    plan = rectangle(0, 0, W, D)
    inner = rectangle(0, 0, W-.56, D-.56)
    m.prism(plan, -.9, ROOF, paint, cap=False)
    m.cap(plan, ROOF, coping, holes=[inner[::-1]])
    m.sides(inner[::-1], DECK, inner[::-1], ROOF, coping)
    m.cap(inner, DECK, "575453")
    north = m.wall((W/2, D/2), (-W/2, D/2))
    west = m.wall((-W/2, D/2), (-W/2, -D/2))
    for key, wall, bays in (("n", north, NORTH), ("w", west, WEST)):
        for floor, head in enumerate(HEADS):
            # Paired commercial windows light the second floor near the corner.
            if floor == 0:
                wide = [(11.55, 2.5), (14.7, 2.2)] if key == "n" else [(5.0, 3.0)]
                slim = NORTH[:3] if key == "n" else (1.55, 7.75)
                items = [(s, WIDE) for s in slim]+wide
            else:
                items = [(s, WIDE) for s in bays]
            for i, (s, w) in enumerate(items):
                opening(m, wall, s, head, (key, floor, i) in OCCUPIED, iron, coping, w)
                if m.detail and w > 2:
                    wall.panel(s, head-TALL, .1, TALL, iron, .11)
            if floor:
                # The painted wall steps out slightly above each row of heads.
                wall.box(wall.length/2, head+.02, wall.length, .12, .14, band, .05)
        wall.box(wall.length/2, ROOF-.16, wall.length+.1, .2, .19, coping, .04)
    # Unlettered sign panels. The lower one wraps the corner.
    north.box(13.55, 3.25, 9.1, .24, 1.3, white, .14)
    west.box(3.55, 3.25, 7.2, .24, 1.3, white, .14)
    north.box(12.9, 7.62, 8.9, .16, .92, yellow, .1)
    west.box(4.65, 7.62, 7.7, .16, .92, yellow, .1)
    north.box(4.3, 3.25, 7.6, .2, .75, green, .12)
    west.box(8.15, 3.25, 1.75, .2, 1.0, "8e3435", .12)
    shopfront(m, north, 9.2, 17.7, 4, {3}, {2}, iron)
    shopfront(m, north, .8, 8.1, 3, {1}, set(), iron)
    shopfront(m, west, .4, 7.1, 3, {1}, {0}, iron)
    shopfront(m, west, 7.35, 8.95, 1, {0}, set(), iron)
    fire_escape(m, north, iron)
    rooftop(m, coping, iron)
    m.light(*north.pt(14.4, 2.6, 1.1), 3.6, "ffc587")
    m.light(*west.pt(1.6, 2.6, 1.1), 3.4, "ffc587")
    if m.detail:
        for s, d in ((13.45, 1.1),):
            a, b = s-4.25, s+4.25
            m.quad(north.pt(a, 2.8, d), north.pt(b, 2.8, d),
                   north.pt(b, 3.2, .1), north.pt(a, 3.2, .1), green)
            m.quad(north.pt(b, 2.77, d), north.pt(a, 2.77, d),
                   north.pt(a, 3.17, .1), north.pt(b, 3.17, .1), green)
        for i in range(2):
            west.box(4.45+i*1.2, HEADS[0]-.62, .62, .4, .42, "b9b8b0", .22)
