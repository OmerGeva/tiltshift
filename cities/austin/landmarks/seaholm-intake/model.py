"""Seaholm Intake · Austin, Texas."""
from art import glass, leaf, metal, pavers, warm, window

PLACE = {'name': 'Seaholm Intake',
 'at': [-97.7530323, 30.2653019],
 'angle': -17.9,
 'group': 'building',
 'order': 64,
 'view': [0, 1, 3.5, 19.15, 60, 32],
 'detail': 60,
 'replace': [[-.15, 0, 5, 5]],
 'anchor': [-.15, 0, 13]}

# Local axes: x follows the shore, y points to Cesar Chavez Street.
# Heights are USGS elevations less 134.17 m, the map grade at the origin.
WEST, EAST, LAKE, LAWN = -22.72, 22.42, -6.2, 6.2
TOP, EAVE, RIDGE = 11.61, 10.80, 11.07
SILL, HEAD, SPRING = 5.83, 8.72, 4.57
FLOOR = 4.27
LEDGE = -.55          # lifted above the smoothed bank of the map
BASE = -5
BAYS = 10
END = .6
PITCH = (EAST-WEST-2*END)/BAYS


def build(m):
    concrete = "d5cdbd"
    pale = "e2dccd"
    shade = "b9b2a3"
    joint = "bfb7a7"
    pane = glass("3f545b")
    room = window("4d6166")
    frame = metal("56615f")
    steel = metal("8d9797")
    lawn = leaf("a2c47d")
    walk = pavers("e6dccb")

    # Shell. The lower lake wall sits behind a row of concrete fins.
    x0, y0 = WEST+.25, LAKE+.8
    upper = [(x0, LAKE), (EAST, LAKE), (EAST, LAWN), (x0, LAWN)]
    lower = [(x0, y0), (EAST, y0), (EAST, LAWN), (x0, LAWN)]
    m.sides(upper, SPRING, upper, TOP-.24, concrete)
    m.sides(lower, BASE, lower, SPRING, concrete)
    m.quad((x0, y0, SPRING), (EAST, y0, SPRING), (EAST, LAKE, SPRING), (x0, LAKE, SPRING), shade)

    # Shallow white gable held behind a continuous parapet.
    rim = [(WEST-.06, LAKE-.06), (EAST+.06, LAKE-.06), (EAST+.06, LAWN+.06), (WEST-.06, LAWN+.06)]
    a, b, c, d = WEST+.42, LAKE+.42, EAST-.42, LAWN-.42
    well = [(a, b), (c, b), (c, d), (a, d)]
    m.sides(rim, TOP-.24, rim, TOP, pale)
    m.cap(rim, TOP, pale, holes=[well[::-1]])
    m.sides(well[::-1], EAVE-.05, well[::-1], TOP, shade)
    m.quad((a, b, EAVE), (c, b, EAVE), (c, 0, RIDGE), (a, 0, RIDGE), "e9e8e2")
    m.quad((a, 0, RIDGE), (c, 0, RIDGE), (c, d, EAVE), (a, d, EAVE), "e3e3de")
    for x, y in ((17.4, 2.7), (19.1, -2.9)):
        m.box(x, y, EAVE, .95, .95, .72, steel, top="c4cbca", bottom=False)
    if m.detail:
        for x in (-16, -5, 6):
            m.column(x, 3.4, EAVE, .17, .72, steel, 8)

    def sash(w, s, width, lights, on=False, z=SILL, top=HEAD, out=.03):
        """Steel window. Keep the same occupied rooms at both scales."""
        w.panel(s, z, width, top-z, room if on else pane, out)
        if m.detail:
            for i in range(1, lights):
                w.panel(s-width/2+width*i/lights, z, .07, top-z, frame, out+.03)
            for i in range(1, 4):
                w.panel(s, z+(top-z)*i/4-.035, width, .07, frame, out+.035)
            w.box(s, z-.16, width+.24, .22, .16, pale, out+.06)
            # Ribbed concrete panel over each opening.
            w.panel(s, top+.02, width, .62, shade, out)

    def joints(w, heights, inset=0):
        if m.detail:
            for z in heights:
                w.panel(w.length/2, z, w.length-2*inset, .045, joint, .014)

    # Lake front: ten high windows above ten recessed intake bays.
    w = m.wall((WEST, LAKE), (EAST, LAKE))
    joints(w, (5.25, 9.55, 10.5), .27)
    for i in range(BAYS+1):
        s = END+PITCH*i
        if i == 0: s = END/2+.02
        if i == BAYS: s = w.length-END/2
        # The central joint divides the two construction phases.
        wide = .92 if i == 6 else .6 if i in (0, BAYS) else .46
        x = WEST+s
        m.box(x, (LAKE+y0)/2, LEDGE-.1, wide, y0-LAKE, SPRING-LEDGE+.1, concrete,
              top=False, bottom=False)
    for i in range(BAYS):
        s = END+PITCH*(i+.5)
        sash(w, s, 1.2, 2, i in (1, 6, 7))
        if m.detail:
            x = WEST+s
            m.box(x, y0-.13, LEDGE, .1, .14, 3.35, steel, bottom=False)
            m.box(x, y0-.2, 1.35, .3, .26, .36, steel)

    # Service ledge, screened openings below and an open pipe rail.
    m.box((WEST+EAST+1.12)/2, -6.62, LEDGE-.38, EAST-WEST+1.12, 2.46, .38, pale)
    m.box(23, -4.28, LEDGE-.38, 1.16, 3.86, .38, pale)
    m.box(-.15, -6.5, BASE, EAST-WEST, 1.8, LEDGE-.38-BASE, shade, top=False, bottom=False)
    q = m.wall((WEST, -7.4), (EAST, -7.4))
    for i in range(BAYS):
        q.panel(END+PITCH*(i+.5), LEDGE-2.0, 3.1, 1.35, "3d4a4c", .025)
    if m.detail:
        left, right = WEST+.1, 23.44
        for z in (.52, 1.05):
            m.beam((left, -7.72, LEDGE+z), (right, -7.72, LEDGE+z), .035, steel, 4)
        for i in range(17):
            x = left+(right-left)*i/16
            m.beam((x, -7.72, LEDGE), (x, -7.72, LEDGE+1.05), .035, steel, 4)

    # West end: three tall recesses between flat piers.
    for y, width in ((-4.97, 2.46), (-1.45, 1.2), (1.45, 1.2), (4.97, 2.46)):
        m.box((WEST+x0)/2, y, BASE, x0-WEST, width, TOP-.24-BASE, concrete, top=False, bottom=False)
    w = m.wall((x0, LAWN), (x0, LAKE))
    for i, y in enumerate((2.9, 0, -2.9)):
        sash(w, LAWN-y, 1.35, 3, i == 1)
    w = m.wall((EAST, LAKE), (EAST, LAWN))
    joints(w, (5.25, 9.55, 10.5))
    for i, y in enumerate((-2.9, 0, 2.9)):
        sash(w, y-LAKE, 1.35, 3)

    # Lawn front. Distances run west from the east corner.
    w = m.wall((EAST, LAWN), (WEST, LAWN))
    joints(w, (5.45, 9.55, 10.5))
    door = END+PITCH*1.5
    for i in range(BAYS):
        s = END+PITCH*(i+.5)
        if i != 1:
            sash(w, s, 1.7, 4, i in (3, 8))
    # Stepped surround, glazed transom and paired entrance doors.
    for side in (-1, 1):
        w.box(door+side*1.68, FLOOR-.3, .52, .5, 5.15, pale, .2)
        w.box(door+side*1.29, FLOOR-.3, .28, .3, 4.65, concrete, .1)
    w.box(door, FLOOR+4.35, 2.84, .5, .5, pale, .2)
    w.panel(door, FLOOR+3.72, 2.3, .63, shade, .06)
    w.panel(door, FLOOR, 2.3, 2.45, pane, .06)
    w.panel(door, FLOOR+2.52, 2.3, 1.2, room, .06)
    if m.detail:
        for u in (-1.15, -.57, 0, .57, 1.15):
            w.panel(door+u, FLOOR, .08, 3.72, "dfe1dc", .09)
        for z in (.02, 2.42, 3.05, 3.66):
            w.panel(door, FLOOR+z, 2.38, .09, "dfe1dc", .095)
        for u in (-2.2, 2.2):
            w.box(door+u, FLOOR+2.55, .2, .24, .42, warm("ffd89c"), .14)
        # Roof ladder between the third and fourth windows.
        s = END+PITCH*3.02
        for u in (-.24, .24):
            m.beam(w.pt(s+u, FLOOR+2.3, .22), w.pt(s+u, TOP+.95, .22), .035, steel, 4)
        for i in range(14):
            z = FLOOR+2.5+i*.42
            m.beam(w.pt(s-.24, z, .22), w.pt(s+.24, z, .22), .022, steel, 4)
    m.light(EAST-door, LAWN+1.3, FLOOR+2.7, 6.5, "ffc680")

    # Surveyed lawn grade. The map terrain is smoothed across this steep bank,
    # so a level strip and short slopes reconnect the entrance to its lawn.
    g = FLOOR-.05
    level = [(-20.4, LAWN), (22.9, LAWN), (22.1, 12.7), (-19.2, 12.7)]
    m.cap(level, g, lawn)
    foot = [(-20, 17.6, 1.1), (-14, 17.9, 1.45), (-7, 18, 1.8), (0, 18, 2.15),
            (7, 18, 2.25), (15, 18, 2.3), (21.6, 18, 2.25), (23.7, 14, 1.9)]
    crest = [(-19.2, 12.7), (-13.5, 12.7), (-7, 12.7), (0, 12.7),
             (7, 12.7), (15, 12.7), (21.4, 12.7), (22.1, 12.7)]
    for p, r, u, v in zip(crest, crest[1:], foot, foot[1:]):
        m.quad((*r, g), (*p, g), u, v, lawn)
    m.quad((22.9, LAWN, g), (27.5, LAWN, 1.0), (27.5, 14, 1.85), (22.1, 12.7, g), lawn)
    m.tri((22.1, 12.7, g), (27.5, 14, 1.85), (23.7, 14, 1.9), lawn)
    m.quad((-20.4, LAWN, g), (-19.2, 12.7, g), (-25.4, 12.7, .05), (-26.2, LAWN, -.9), lawn)
    m.tri((-19.2, 12.7, g), (-20, 17.6, 1.1), (-25.4, 12.7, .05), lawn)
    # Low wing walls retain the cut ends beside the shell.
    m.quad((EAST, LAWN, -.5), (27.5, LAWN, -.5), (27.5, LAWN, 1.0), (EAST, LAWN, g+.02), shade)
    m.quad((-26.2, LAWN, -2.5), (WEST, LAWN, -2.5), (WEST, LAWN, 1.65), (-26.2, LAWN, -.9), shade)
    # Municipal walk and entrance pad on the raised grade.
    h = g+.035
    for x1, y1, x2, y2 in ((-16.7, 11.1, 21.9, 12.4), (13, 8.5, 14.9, 11.1), (7.1, LAWN, 18.8, 8.5)):
        m.quad((x1, y1, h), (x2, y1, h), (x2, y2, h), (x1, y2, h), walk)
