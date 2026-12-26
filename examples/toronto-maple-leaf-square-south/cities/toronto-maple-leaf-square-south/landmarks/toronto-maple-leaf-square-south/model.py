"""South tower of Maple Leaf Square, 55 Bremner Boulevard, Toronto.

Four glazed bays turn around the plan. Balconies fill the notches beside them.
"""
from art import ashlar, glass, metal, rectangle, warm

BODY = [(-14.35, -2.59), (-14.35, -13.75), (.78, -13.75), (.78, -15.25),
        (12.36, -15.25), (12.36, 1.78), (13.86, 1.78), (13.86, 13.75),
        (-3.16, 13.75), (-3.16, 15.18), (-12.85, 15.18), (-12.85, -2.59)]

PLACE = dict(name="Maple Leaf Square South Tower", at=[-79.38076369, 43.6422423],
             group="tower", angle=16.72, view=[0, 0, 88, 17.55, 60, 28], detail=62,
             replace=[BODY],
             lot=dict(ground=[-15.4, -16.3, 14.9, 16.2], surface="plaza"))

PODIUM, DECK, STOREY, FLOORS = 36, 40, 3.1, 40
ROOF = DECK + STOREY*FLOORS
TOP = 174

PANE = glass("65838a")
SHADE = glass("53666c")
BLIND = glass("8fa7a8")
SPANDREL = metal("8d9fa1")
MULLION = metal("a9b5b5")
SLAB = ashlar("cdd1cd")
GUARD = glass("a6babb")
RAIL = metal("d3dad8")
BAND = glass("b0c1c1")  # Slab edge and guard seen together from afar.
DARK = metal("4a5053")
SLATE = metal("61696b")
LOUVRE = metal("33393c")
FROST = glass("b5d2cf")
JOINT = metal("dbe8e5")
WHITE = ashlar("e8e9e4")
STONE = ashlar("6c6a66")
ROOMS = [warm(c) for c in ("7f8780", "8f8f82", "757f7c")]

# Index of each glazed bay and each recessed wall in BODY, with the balcony's
# start and end measured along that wall.
BAYS = (0, 3, 6, 9)
RECESSES = {1: (1.98, 15.13), 4: (3.25, 17.03), 7: (2.03, 17.02), 10: (2.24, 17.77)}


def occupied(face, floor, room):
    """A stable, scattered choice of rooms, shared by both levels of detail."""
    return ((floor*47 + face*131 + room*29 + 17)**3 % 10007) % 100


def podium(m):
    """The lower storeys inside the tower's own plan. The podium itself is not modeled."""
    core = rectangle(0, 0, 24.72, 27.5)
    m.prism(core, 0, PODIUM-1.1, PANE, cap=False)
    m.prism(rectangle(0, 0, 25.5, 28.2), PODIUM-1.1, PODIUM, WHITE, bottom=True)
    m.prism(rectangle(0, 0, 23.2, 26), PODIUM, DECK, SLATE, cap=False)
    for face, wall in enumerate(m.walls(core)):
        mid = wall.length/2
        wall.panel(mid, 0, wall.length, .9, STONE)
        wall.panel(mid, 5.4, wall.length, 1.1, WHITE)
        for i in range(1, 7):
            wall.panel(mid, 6.5+i*4.05, wall.length, .85, SPANDREL)
        count = 8
        step = wall.length/count
        for i in range(count):
            for floor in range(7):
                if occupied(face+20, floor, i) < 16:
                    wall.panel((i+.5)*step, 7.5+floor*4.05, step-.3, 2.8,
                               ROOMS[(i+floor) % 3], .05)
        if m.detail:
            for i in range(count+1):
                wall.panel(min(max(i*step, .1), wall.length-.1), .9, .16, PODIUM-2, MULLION, .09)


def glazing(m, face, wall, bay):
    count = max(1, round(wall.length/1.45))
    step = wall.length/count
    mid = wall.length/2
    for floor in range(FLOORS):
        z = DECK+floor*STOREY
        if bay or m.detail:
            wall.panel(mid, z, wall.length, .62 if bay else .4, SPANDREL, .03)
        for room in range(count//2):
            choice = occupied(face, floor, room)
            if choice < 10:
                wall.panel((2*room+1)*step, z+.7, 2*step-.2, 2.25, ROOMS[choice % 3], .045)
            elif m.detail and bay and choice > 72:
                wall.panel((2*room+.5+choice % 2)*step, z+.66, step-.1, 2.4, BLIND, .04)
    if m.detail:
        for i in range(count+1):
            s = min(max(i*step, .05), wall.length-.05)
            wall.panel(s, DECK, .09 if i % 2 else .14, ROOF-DECK, MULLION, .07)


def balconies(m, wall, start, end):
    mid, width = (start+end)/2, end-start
    for floor in range(FLOORS):
        z = DECK+floor*STOREY
        a, b = wall.pt(start, z+.2), wall.pt(end, z+.2)
        c, d = wall.pt(end, z+.2, 1.45), wall.pt(start, z+.2, 1.45)
        if not m.detail:
            wall.panel(mid, z, width, 1.2, BAND, 1.45)
            m.quad(d, c, b, a, SLAB)
            continue
        m.quad(d, c, b, a, SLAB)
        m.quad(*[(x, y, z) for x, y, _ in (a, b, c, d)], SLAB)
        wall.panel(mid, z, width, .24, SLAB, 1.45)
        wall.panel(mid, z+.24, width, .92, GUARD, 1.43)
        wall.panel(mid, z+1.16, width, .07, RAIL, 1.45)
        # Only the end away from the glazed bay is open.
        m.quad(wall.pt(start, z), wall.pt(start, z, 1.45), wall.pt(start, z+1.2, 1.45),
               wall.pt(start, z+1.2), GUARD)
        m.quad(wall.pt(start, z+1.2), wall.pt(start, z+1.2, 1.45), wall.pt(start, z, 1.45),
               wall.pt(start, z), GUARD)
    if m.detail:
        for t in (1/3, 2/3):
            wall.box(start+width*t, DECK, .12, 1.3, ROOF-DECK, SLATE, .68)


def tower(m):
    m.cap(BODY[::-1], DECK, SLATE)
    m.prism(BODY, DECK, ROOF, PANE, cap=False)
    for face, wall in enumerate(m.walls(BODY)):
        if face in BAYS:
            glazing(m, face, wall, True)
        elif face in RECESSES:
            wall.panel(wall.length/2, DECK, wall.length, ROOF-DECK, SHADE, .015)
            glazing(m, face, wall, False)
            balconies(m, wall, *RECESSES[face])
    # Low parapet around a pale roof.
    rim = ROOF+1.3
    m.sides(BODY, ROOF, BODY, rim, SPANDREL)
    inner = [(x*.975, y*.975) for x, y in BODY]
    m.cap(BODY, rim, RAIL, holes=[inner])
    m.sides(inner[::-1], ROOF+.3, inner[::-1], rim, WHITE)
    m.cap(inner, ROOF+.3, WHITE)


def crown(m):
    base = ROOF+.3
    # Frosted glass wedge above the southwest corner.
    wedge = [(-14.35, -.58), (-14.35, -13.75), (-5.62, -13.75), (-8.13, -.58)]
    m.prism(wedge, ROOF, TOP, FROST, WHITE)
    # Dark plant screen across the northeast corner.
    screen = [(-3.52, 1.78), (13.86, 1.78), (13.86, 13.75), (-3.52, 13.75)]
    m.prism(screen, ROOF, 172.4, SLATE, WHITE)
    for face, wall in enumerate(m.walls(screen)):
        if face in (1, 2):
            wall.panel(wall.length/2, ROOF+2.3, wall.length-2.4, 4.4, LOUVRE, .05)
            if m.detail:
                for i in range(6):
                    wall.panel(wall.length/2, ROOF+2.65+i*.7, wall.length-2.4, .14, DARK, .1)
    # Middle plant room, stepped below both.
    plant = [(-6.02, -6.34), (4.75, -6.34), (4.75, 1.78), (-3.52, 1.78), (-3.52, 6.84), (-6.02, 6.84)]
    m.prism(plant, base, 168.6, SPANDREL, WHITE)
    # Window-washing arm.
    m.box(-4.8, 4.9, 168.6, 1.3, 1.3, 2, SLATE)
    m.beam((-4.8, 4.9, 170.4), (-13.6, 7.6, 171.6), .2, RAIL, 4)
    if m.detail:
        for face, wall in enumerate(m.walls(wedge)):
            count = round(wall.length/1.5)
            for i in range(count+1):
                s = min(max(i*wall.length/count, .05), wall.length-.05)
                wall.panel(s, ROOF, .08, TOP-ROOF, JOINT, .05)
            for z in (ROOF+3.3, ROOF+6.6, TOP-.12):
                wall.panel(wall.length/2, z, wall.length, .1, JOINT, .04)
        for x, y, w, d in ((2.2, -3.6, 2.6, 1.8), (-1.6, -2.4, 1.6, 1.6)):
            m.box(x, y, 168.6, w, d, .9, SLATE)
        for x, y in ((1.5, 8.2), (8.6, 6.2)):
            m.box(x, y, 172.4, 2, 1.6, .7, SPANDREL)


def build(m):
    podium(m)
    tower(m)
    crown(m)
