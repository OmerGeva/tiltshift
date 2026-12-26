"""Miami-Dade's stone county hall, a stretched octagon on NW 1st Street."""
from art import glass, metal, window

# The tower's own axes. +X runs along the broad window walls, 2 degrees north
# of east. NW 1st Street lies on the negative Y side.
FACE, SIDE = 22.2, 18.6          # half length of a window wall, half depth
TIP, SLOT, NOTCH = 32.8, 2.88, 1.9
SOFFIT, DECK, TOP = 21.3, 148.7, 152.5
SILL, STEP, ROWS, PANE = 42.3, 4.122, 24, 1.8
BAYS, JAMB = 28, .5

OUTLINE = [(-FACE, -SIDE), (FACE, -SIDE), (TIP, -SLOT), (TIP-NOTCH, -SLOT),
           (TIP-NOTCH, SLOT), (TIP, SLOT), (FACE, SIDE), (-FACE, SIDE),
           (-TIP, SLOT), (-TIP+NOTCH, SLOT), (-TIP+NOTCH, -SLOT), (-TIP, -SLOT)]
HULL = [p for p in OUTLINE if abs(abs(p[0])-TIP+NOTCH) > .01]


def around(k):
    """The plain octagon moved out by about k metres."""
    return [(x+(k if x > 0 else -k)*(1 if abs(x) > 30 else .55),
             y+(k if y > 0 else -k)*(.55 if abs(x) > 30 else 1)) for x, y in HULL]


PLACE = dict(name="Stephen P. Clark Government Center", at=[-80.19668513, 25.77558899],
             group="attraction", angle=2.05, view=[0, 0, 73, 17.85, 58, -32],
             detail=95, replace=[HULL],
             lot=dict(ground=around(1.1), surface="plaza"))

STONE = "dfd4c0"
JOINT = "cec3b0"
SHADE = "bcb2a1"
GLASS = glass("28323b")
MULLION = metal("4b4f52")
ROOF = "77787a"
PLANT = metal("a3a29d")
DARK = "45484b"
STEEL = metal("d5d7d6")
PAVING = "b9aa9a"


def occupied(side, row, bay):
    """Scattered late offices in short runs. A few floors have more cleaners."""
    room = bay//2
    n = (side*67 + row*41 + room*37 + (row*room*row) % 17*11 + room*room*5) % 101
    return n < (19 if row in (4, 11, 17) else 11)


def joints(m, wall, bottom, top, margin=0):
    """Broad, quiet joints between the large cut stone panels."""
    if not m.detail:
        return
    z = SILL+PANE/2+STEP/2-20*STEP
    while z < top-1:
        if z > bottom+1:
            wall.panel(wall.length/2, z, wall.length-2*margin, .07, JOINT, .02)
        z += STEP/2 if bottom else STEP
    n = round(wall.length/3.17)
    for i in range(1, n):
        wall.panel(wall.length*i/n, bottom, .06, top-bottom, JOINT, .02)


def window_wall(m, wall, side):
    """24 continuous dark ribbons set back between bands of pale stone."""
    s, wide = wall.length/2, wall.length-2*JAMB
    back = -.34
    wall.panel(s, SOFFIT, wall.length, SILL-SOFFIT, STONE, 0)
    head = SILL+(ROWS-1)*STEP+PANE
    wall.panel(s, head, wall.length, TOP-head, STONE, 0)
    joints(m, wall, SOFFIT, SILL)
    joints(m, wall, head, TOP)
    if m.detail:
        # One pane surface behind all the floors, seen only through the slots.
        wall.panel(s, SILL-.3, wide+.2, head-SILL+.6, GLASS, back)
        for e in (JAMB/2, wall.length-JAMB/2):
            wall.panel(e, SILL, JAMB, head-SILL, STONE, 0)
        for t in (JAMB, wall.length-JAMB):
            ends = (back, 0) if t < s else (0, back)
            m.quad(wall.pt(t, SILL, ends[0]), wall.pt(t, SILL, ends[1]),
                   wall.pt(t, head, ends[1]), wall.pt(t, head, ends[0]), SHADE)
    for row in range(ROWS):
        z = SILL+row*STEP
        if m.detail:
            if row < ROWS-1:
                wall.panel(s, z+PANE, wide, STEP-PANE, STONE, 0)
            a, b = JAMB, wall.length-JAMB
            m.quad(wall.pt(a, z, 0), wall.pt(b, z, 0), wall.pt(b, z, back), wall.pt(a, z, back), STONE)
            m.quad(wall.pt(a, z+PANE, back), wall.pt(b, z+PANE, back),
                   wall.pt(b, z+PANE, 0), wall.pt(a, z+PANE, 0), SHADE)
            for i in range(1, BAYS):
                wall.panel(JAMB+wide*i/BAYS, z, .09, PANE, MULLION, back+.06)
        else:
            if row < ROWS-1:
                wall.panel(s, z+PANE, wall.length, STEP-PANE, STONE, 0)
            wall.panel(s, z, wall.length, PANE, GLASS, 0)
        for i in range(BAYS):
            if occupied(side, row, i):
                wall.panel(JAMB+wide*(i+.5)/BAYS, z+.08, wide/BAYS-.16, PANE-.16,
                           window(("6e675b", "756c5c", "62625e")[(row+i//2) % 3]),
                           back+.03 if m.detail else .05)


def shell(m):
    for i, wall in enumerate(m.walls(OUTLINE)):
        if i in (0, 6):
            window_wall(m, wall, i//6)
        else:
            wall.panel(wall.length/2, 0, wall.length, TOP-(3.8 if i in (3, 9) else 0), STONE, 0)
            if wall.length > 10:
                joints(m, wall, 0, TOP)
        if i in (3, 9):
            # Small landing windows line the notch at each narrow end.
            for row in range(-3, ROWS):
                z = SILL+row*STEP
                on = (row*7+i) % 11 == 0
                if m.detail or on:
                    wall.panel(wall.length/2, z, 2.5, 1.75, window("6e675b") if on else GLASS, .06)
            if not m.detail:
                wall.panel(wall.length/2, SILL-3*STEP, 2.5, (ROWS+2)*STEP+1.75, "8c8982", .03)


def loggia(m):
    """Four tall openings on each broad side, under a flat stone soffit."""
    depth = 5.2
    pier = 2.45
    opening = (2*FACE-2*.45-3*pier)/4
    for side in (-1, 1):
        y, inner = side*SIDE, side*(SIDE-depth)
        ring = [(-FACE, y), (FACE, y), (FACE, inner), (-FACE, inner)]
        if side < 0:
            ring.reverse()
            wall = m.wall((-FACE, inner), (FACE, inner))
        else:
            wall = m.wall((FACE, inner), (-FACE, inner))
        m.quad(*[(*p, SOFFIT) for p in ring], SHADE)
        wall.panel(FACE, 0, 2*FACE, SOFFIT, GLASS, 0)
        for x in (-FACE, FACE):
            jamb = m.wall((x, y), (x, inner)) if (x < 0) == (side > 0) else m.wall((x, inner), (x, y))
            jamb.panel(depth/2, 0, depth, SOFFIT, STONE, 0)
            m.box(x-(.225 if x > 0 else -.225), y-side*.8, 0, .45, 1.6, SOFFIT, STONE, top=False, bottom=False)
        for i in range(3):
            x = -FACE+.45+opening+pier/2+i*(opening+pier)
            m.box(x, y-side*.8, 0, pier, 1.6, SOFFIT, STONE, top=False, bottom=False)
        cells = 20
        for i in range(cells):
            s = 2*FACE*(i+.5)/cells
            if i % 5 in (1, 3):
                wall.panel(s, .3, 1.9, 3.5, window("7a7060"), .05)
            if m.detail and i:
                wall.panel(2*FACE*i/cells, 0, .13, SOFFIT, MULLION, .07)
        if m.detail:
            for z in (4.1, 8.4, 12.7, 17):
                wall.panel(FACE, z, 2*FACE, .16, MULLION, .09)
        for x in (-FACE*.55, FACE*.55):
            m.light(x, y-side*2.3, 3, 8.5, "ffd6a0")


def antenna(m, x, y, top):
    """An open tripod. The survey has six, with frames near 158.7 m."""
    feet = [(x-1.7, y-1.1), (x+1.7, y-1.1), (x, y+1.8)]
    r = .12 if m.detail else .15
    for a, b in zip(feet, feet[1:]+feet[:1]):
        m.beam((*a, 151.9), (x+(a[0]-x)*.75, y+(a[1]-y)*.75, 158.7), r, STEEL, 4 if m.detail else 3)
        ends = [(x+(p[0]-x)*.75, y+(p[1]-y)*.75, 158.7) for p in (a, b)]
        m.beam(*ends, r, STEEL, 4 if m.detail else 3)
        if m.detail:
            m.beam((*a, 152.1), (x+(b[0]-x)*.75, y+(b[1]-y)*.75, 158.6), .07, STEEL, 3)
    m.beam((x, y, 158.6), (x, y, top), .1 if m.detail else .13, STEEL, 4)


def roof(m):
    inner = around(-.65)
    for (a, b), (c, d) in zip(zip(HULL, HULL[1:]+HULL[:1]), zip(inner, inner[1:]+inner[:1])):
        end = abs(a[0]) > 30 and abs(b[0]) > 30
        rim = TOP-3.8 if end else TOP
        if not end:
            m.quad((*a, rim), (*b, rim), (*d, rim), (*c, rim), STONE)
            m.quad((*d, DECK), (*c, DECK), (*c, TOP), (*d, TOP), SHADE)
    m.cap(OUTLINE, DECK, ROOF)
    # Open cooling plant: four long banks, separated by dark service trenches.
    m.box(0, 0, DECK, 32.5, 18.4, .5, DARK, bottom=False)
    for y in (-7.2, -2.4, 2.4, 7.2):
        m.box(0, y, DECK+.5, 31, 2.7, 2.8, PLANT, bottom=False)
        if m.detail:
            for x in range(-14, 15, 4):
                m.column(x, y, 152, .95, .3, DARK, 10)
    for x in (-15.4, -5.2, 5.2, 15.4) if m.detail else ():
        m.box(x, 0, 151.95, .35, 19, .35, STEEL)
    m.box(-18.7, .6, DECK, 3.6, 7.6, 2.4, "c3c0b7", bottom=False)
    # The raised room on the northeast has a pale membrane roof.
    ring = [(19.2, .8), (29.3, .8), (29.3, 6), (23.6, 14.4), (19.2, 14.4)]
    m.prism(ring, DECK, 152.2, SHADE, cap="dcdcd7")
    for x, y, top in ((.1, -6.2, 165.4), (11.1, 5.5, 163.8), (10.6, -6.3, 162.7),
                      (-11.2, 6.1, 161.7), (-11.6, -6.3, 161.5), (-1.8, 7.6, 160.3)):
        antenna(m, x, y, top)


def build(m):
    m.cap(around(1), .05, PAVING)
    shell(m)
    loggia(m)
    roof(m)
