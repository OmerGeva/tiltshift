"""The Substation, a conserved 1926 power substation at 45 Armenian Street."""
from art import brick, glass, metal, pavers, washed, window

PLACE = dict(name="The Substation", at=[103.8493254, 1.29442349], angle=62.49,
             group="attraction", view=[-1, 7, 5, 19.7, 54, -38], detail=48,
             replace=[[(-7.17, -5.48), (7.17, -5.48), (7.17, 5.48), (2.37, 5.48),
                       (2.37, 34.63), (-7.17, 34.63)]],
             lot=dict(ground=[(-7.95, -6.45), (7.95, -6.45), (7.95, 6.25), (3.15, 6.25),
                              (3.15, 35.4), (-7.95, 35.4)], surface="plaza"))

# The street is on -Y, the museum lane on -X and the shophouse row on +X.
W, D = 14.34, 10.96
FRONT, REAR, PORCH = -D/2, D/2, -D/2+1.9
CORNICE, TOP = 9.28, 12.08
# Two-storey rear block. The first 8.5 m, up to y = 14, is an inferred link.
WEST, EAST, END, WING = -W/2, 2.37, 34.63, 7.8
PIERS = [(-6.27, 1.8), (-2.275, 1.05), (2.275, 1.05), (6.27, 1.8)]
BAYS = [(-4.085, 2.57), (0, 3.5), (4.085, 2.57)]

BRICK = brick("50565d")
PLASTER = washed("ece8dd")
TRIM = washed("f7f3e9")
SHADE = washed("cbc7bc")
SIDE = washed("ded9cd")
CREAM = washed("d9cfb6")
DARK = metal("30353b")
PANE = glass("35714c")
DIM = glass("29352f")
ROOF = washed("a9a79f")
STEEL = metal("c9cccb")


def shell(m):
    """The body behind the porch, and the slabs that close it above."""
    m.box(0, (PORCH+REAR)/2, -.4, W, REAR-PORCH, 11.72, SIDE, top=ROOF, bottom=False)
    m.box(0, (FRONT+PORCH)/2, -.4, W, 1.9, .52, pavers("777c7e"), bottom=False)
    # First floor and attic floor, each set just behind the piers.
    m.box(0, (FRONT+PORCH)/2+.12, 4.02, W-.2, 1.66, .8, PLASTER)
    m.box(0, (FRONT+PORCH)/2, 7.98, W, 1.9, 1.02, PLASTER)
    if m.detail:
        m.box(0, FRONT-.03, 8.02, W+.06, .12, .16, TRIM)
        m.box(0, FRONT-.12, 8.84, W+.24, .34, .2, SHADE)
    # The deep cornice wraps the front corners.
    m.box(0, FRONT+.55, 9.0, W+.76, 2.0, .28, TRIM)


def ground_floor(m):
    wall = m.wall((-W/2, PORCH), (W/2, PORCH))
    for i, (x, w) in enumerate(BAYS):
        s = x+W/2
        wall.panel(s, .12, w+.5, 3.9, [CREAM, DARK, metal("272a2e")][i], .03)
        for side in (-1, 1):                      # pale inner posts
            m.box(x+side*(w/2-.1), FRONT+.2, .12, .2, .32, 3.9, TRIM, bottom=False)
    s = W/2
    for side in (-1, 1):                          # tall timber double doors
        wall.panel(s+side*.72, .16, 1.4, 3.0, TRIM, .1)
        wall.panel(s+side*.72, 2.56, 1.12, .42, DIM, .14)
        if m.detail:
            for k in range(-2, 3):
                wall.panel(s+side*.72+k*.23, .28, .025, 2.1, SHADE, .13)
            for k in (-.24, .24):
                wall.panel(s+side*.72+k, 2.56, .04, .42, TRIM, .17)
    m.box(0, PORCH-.24, 3.3, 3.0, .16, .46, DARK)  # blank fascia
    wall.panel(s-4.9, .14, .74, 2.2, DARK, .08)
    wall.panel(s-3.75, 1.05, 1.24, .92, DARK, .08)
    wall.panel(s+4.0, 1.0, 1.7, .95, CREAM, .08)
    wall.panel(s+4.0, 1.22, 1.3, .48, DIM, .12)
    if m.detail:
        wall.panel(s-3.75, 1.12, 1.1, .78, SHADE, .12)
        wall.panel(s-4.9, 1.55, .5, .6, DIM, .12)
    m.light(-3.9, FRONT+.8, 3.2, 3.1, "ffd6a0")
    m.light(0, FRONT+.8, 3.2, 3.2, "ffd6a0")


def first_floor(m):
    for i, (x, w) in enumerate(BAYS):
        y = FRONT+.34
        front = m.wall((x-w/2, y), (x+w/2, y))
        # White balustrade with a row of louvred openings.
        m.box(x, FRONT+.34, 4.82, w, .4, .94, PLASTER)
        n = 5 if i == 1 else 4
        step = (w-.16)/n
        for k in range(n):
            s = .08+step*(k+.5)
            front.panel(s, 4.98, step-.17, .54, washed("77756f"), .22)
            if m.detail:
                for z in (5.08, 5.21, 5.34):
                    front.panel(s, z, step-.17, .055, TRIM, .25)
        if m.detail:
            m.box(x, FRONT+.13, 5.68, w, .14, .1, TRIM)
            m.box(x, FRONT+.18, 4.62, w, .16, .13, TRIM)
        # Dark timber frame, green panes, pale louvres above.
        m.box(x, FRONT+.62, 5.76, w, .2, 2.22, DARK, top=False, bottom=False)
        sashes = 3
        pane = (w-.2)/(2*sashes)
        for k in range(2*sashes):
            s = .1+pane*(k+.5)
            on = (i, k) in ((0, 1), (0, 2), (2, 4))
            front.panel(s, 5.86, pane-.08, 1.34, window("4d9a62") if on else PANE, -.14)
            front.panel(s, 7.42, pane-.14, .4, SHADE, -.14)
        if m.detail:
            for z in (6.13, 6.4, 6.67, 6.94):
                front.panel(w/2, z, w-.16, .035, DARK, -.115)
            for z in (7.5, 7.6, 7.7):
                front.panel(w/2, z, w-.3, .025, DARK, -.115)
            for k in range(1, sashes):
                front.panel(.1+pane*2*k, 5.8, .1, 2.1, DARK, -.1)


def piers(m):
    for i, (x, w) in enumerate(PIERS):
        depth = 1.9 if i in (0, 3) else .95
        m.box(x, FRONT+depth/2-.05, .82, w, depth, 6.52, BRICK, top=False, bottom=False)
        m.box(x, FRONT+depth/2-.1, -.4, w+.14, depth+.06, 1.22, TRIM, bottom=False)
        m.box(x, FRONT+depth/2-.1, 7.34, w+.06, depth+.06, .36, TRIM)
        m.box(x, FRONT+depth/2-.15, 7.7, w+.18, depth+.08, .3, TRIM)


def attic(m):
    """The open top gallery and its plain parapet, slightly inside the cornice."""
    front, back, w = FRONT+.22, PORCH, W-.5
    middle, depth = (front+back)/2, back-front
    m.box(0, front+.13, CORNICE, w, .26, .2, TRIM, bottom=False)
    m.box(0, middle, 11.02, w, depth, .72, PLASTER, top=ROOF)
    # A thin parapet encloses the flat roof, estimated to one height all round.
    for x, y, a, b in [(0, front+.12, w, .24), (0, REAR-.12, W, .24),
                       (-W/2+.12, (back+REAR)/2, .24, REAR-back-.48),
                       (W/2-.12, (back+REAR)/2, .24, REAR-back-.48)]:
        z = 11.74 if y < 0 and b == .24 and a == w else 11.32
        m.box(x, y, z, a, b, TOP-z, TRIM, bottom=False)
    for side in (-1, 1):
        m.box(side*(w/2-.12), middle+.12, 11.74, .24, depth-.24, TOP-11.74, TRIM, bottom=False)
        m.box(side*(w/2-.12), front+.12, TOP, .34, .34, .16, TRIM, bottom=False)
        m.box(side*(w/2-.1), middle, CORNICE, .2, depth, 1.74, PLASTER, top=False, bottom=False)
    if m.detail:
        m.box(0, front-.05, 11.02, w+.08, .14, .12, TRIM)
        m.box(0, front-.09, 11.6, w+.16, .24, .13, SHADE)
    for x, width in [(-6.1, 1.34), (-2.275, .9), (2.275, .9), (6.1, 1.34)]:
        m.box(x, front+.28, CORNICE+.2, width, .5, 1.36, BRICK, top=False, bottom=False)
        m.box(x, front+.28, 10.84, width+.12, .6, .18, TRIM, top=False)
        m.box(x, front+.03, CORNICE+.2, .11, .06, 1.36, TRIM, top=False, bottom=False)
    wall = m.wall((-W/2, back), (W/2, back))
    wall.panel(W/2, CORNICE, w-.4, 1.74, CREAM, .03)
    m.box(-4.95, front+.66, CORNICE, .96, .1, 1.74, PLASTER, top=False, bottom=False)
    for i, x in enumerate((-3.2, -.95, .95, 3.35, 4.75)):
        wall.panel(x+W/2, CORNICE+.05, .92, 1.3, window("a58b5e") if i == 3 else DIM, .07)
    if m.detail:
        m.wire((-w/2+.4, front+.2, 9.95), (w/2-.4, front+.2, 9.95), .025, DARK)


def sides(m):
    """Unphotographed elevations stay plain. Bay spacing here is an estimate."""
    lane = m.wall((-W/2, REAR), (-W/2, PORCH))
    back = m.wall((W/2, REAR), (-W/2, REAR))
    for j, (face, bays) in enumerate([(lane, (1.7, 4.5, 7.3)), (back, (2.2, 5.5, 8.8, 12.1))]):
        for f, z in enumerate((1.35, 5.75, 9.55)):
            for k, s in enumerate(bays):
                if j and k and f < 2:             # covered by the rear block
                    continue
                on = (j, f, k) in ((0, 1, 2), (1, 2, 3))
                face.panel(s, z, 1.16, 1.42, TRIM, .04)
                face.panel(s, z+.08, .96, 1.26, window("a58b5e") if on else DIM, .08)
                if m.detail:
                    face.panel(s, z+.08, .06, 1.26, TRIM, .11)
                    face.panel(s, z+.66, .96, .05, TRIM, .11)
                    face.box(s, z-.12, 1.3, .16, .12, TRIM, .08)
    if m.detail:
        for z in (4.5, 9.05):
            lane.panel(lane.length/2, z, lane.length, .16, TRIM, .05)


def rear_block(m):
    """Plain two-storey block over the old transformer hall, later the theatre."""
    x, w = (WEST+EAST)/2, EAST-WEST
    depth = END-REAR
    y = REAR+depth/2
    m.prism([(WEST, REAR), (EAST, REAR), (EAST, END), (WEST, END)], -.4, WING, SIDE, cap=ROOF)
    for px, py, a, b in [(WEST+.12, y, .24, depth), (EAST-.12, y, .24, depth),
                         (x, END-.12, w-.48, .24)]:
        m.box(px, py, WING, a, b, .62, TRIM, bottom=False)
    lane = m.wall((WEST, END), (WEST, REAR))
    court = m.wall((EAST, REAR), (EAST, END))
    end = m.wall((EAST, END), (WEST, END))
    for j, (face, n) in enumerate([(lane, 7), (court, 7), (end, 2)]):
        step = face.length/n
        for k in range(n):
            s = step*(k+.5)
            on = (j, k) in ((0, 2), (0, 5), (1, 1), (1, 4))
            face.panel(s, 4.95, 1.7, 1.3, TRIM, .04)
            face.panel(s, 5.05, 1.5, 1.1, window("a58b5e") if on else DIM, .08)
            if m.detail:
                for t in (-.38, 0, .38):
                    face.panel(s+t, 5.05, .05, 1.1, TRIM, .11)
                face.box(s, 6.45, 1.95, .4, .1, SHADE, .16)
                if k:
                    face.panel(step*k, 0, .3, WING, TRIM, .05)
        if m.detail:
            face.panel(face.length/2, 4.2, face.length, .16, TRIM, .07)
    for s in (5.2, 13.5):                         # garden doors
        court.panel(s, .1, 1.9, 2.5, DARK, .09)
    end.panel(end.length/2, .1, 1.8, 2.5, DARK, .09)
    for k, cy in enumerate((17.5, 19.2, 26.4)):   # estimated plant
        m.box(-1.2, cy, WING, 1.1, .9, .85, STEEL, bottom=False)
        if m.detail:
            m.column(-1.2, cy, WING+.86, .33, .03, DARK, 10)
    m.box(-4.2, 22.5, WING, 1.6, 2.4, .55, SHADE, bottom=False)
    if m.detail:
        for k in range(1, 7):
            m.box(x, REAR+depth*k/7, WING, w-.5, .05, .025, SHADE, bottom=False)


def fittings(m):
    # Twin flagpoles stand on the cornice and pass in front of the parapet.
    for x in (-.62, .62):
        m.beam((x, FRONT-.2, CORNICE), (x, FRONT-.2, 14.35), .05, STEEL, 5)
    m.beam((4.9, 1.2, 11.32), (4.9, 1.2, 14.1), .035, STEEL, 4)
    # Blank projecting sign panel.
    m.box(-6.5, FRONT-.5, 3.55, .16, .62, 2.75, DARK)
    # Downpipes at both ends of the street front.
    for side in (-1, 1):
        x = side*(W/2+.1)
        m.beam((x, FRONT+.1, .1), (x, FRONT+.1, 8.98), .07, DARK, 5)
    # Roof seams, hatch and small condensers are estimates.
    m.box(-3.6, 2.6, 11.32, 1.5, 1.3, .5, SHADE, bottom=False)
    for x in (2.1, 3.4):
        m.box(x, 3.3, 11.32, .9, .7, .62, STEEL, bottom=False)
        if m.detail:
            m.column(x, 3.3, 11.95, .27, .03, DARK, 10)
    if m.detail:
        for x in (-4.7, -2.35, 0, 2.35, 4.7):
            m.box(x, .9, 11.32, .05, 8.4, .025, SHADE, bottom=False)


def build(m):
    for part in (shell, ground_floor, first_floor, piers, attic, sides, rear_block, fittings):
        part(m)
