"""A narrow painted-brick corner store with a cut corner and long side street wall."""
from math import hypot
from art import brick, glass, lit, metal, window

# City footprint in metres east and north of the site point, counterclockwise.
# Walls run Fulton Street, cut corner, Duffield Street, then the party walls.
PLAN = [(-6.98, -9.64), (-.42, -13.03), (2.75, -11.64), (3.47, 17.27),
        (-.46, 17.42), (-.83, 2.29)]

PLACE = dict(name="519 Fulton Street", at=[-73.9845606, 40.6905902], angle=0,
             group="building", view=[0, 0, 5, 20.1, 57, -46], detail=54,
             anchor=[0, -3, 12], replace=[PLAN])

TOP = 10.68      # surveyed roof height
DECK = 10.12
SHOP = 4.35      # top of the storefront fascia
BRICK = brick("c9beae")
FRAME = "eeeae0"
SLATE = metal("4b555f")
COPING = "e9e7e1"
IRON = metal("2f373d")
DARK = [glass("41535f"), glass("4a5d69"), glass("394a56")]
ROOM = window("7b7f7c")
SALES = window("8d9da1")


def inset(ring, d):
    """Move each edge of a counterclockwise ring inward and rejoin the corners."""
    lines = []
    for (x, y), (u, v) in zip(ring, ring[1:]+ring[:1]):
        n = hypot(u-x, v-y)
        dx, dy = (u-x)/n, (v-y)/n
        lines.append((x-dy*d, y+dx*d, dx, dy))
    out = []
    for (x, y, a, b), (u, v, c, e) in zip(lines[-1:]+lines[:-1], lines):
        t = ((u-x)*e-(v-y)*c)/(a*e-b*c)
        out.append((x+a*t, y+b*t))
    return out


def shopfront(m, wall, start, stop, count, lights, door=None):
    """White piers and glazing under one continuous blank fascia."""
    step = (stop-start)/count
    wall.box((start+stop)/2, 3.52, stop-start, .34, SHOP-3.52, FRAME, .1)
    for i in range(count+1):
        s = min(max(start+i*step, start+.2), stop-.2)
        wall.box(s, -.5, .4, .3, 4.02, FRAME, .08)
    for i in range(count):
        s = start+(i+.5)*step
        w = step-.4
        wall.panel(s, .62, w, 2.9, SALES if i in lights else DARK[i % 3], .05)
        if i != door:
            wall.panel(s, -.5, w, 1.12, SLATE, .06)
        else:
            wall.panel(s, -.5, w, 1.12, DARK[0], .05)
        if m.detail:
            wall.panel(s, 2.78, w, .07, SLATE, .09)
            for k in ((-.25, .25) if i != door else (-.27, 0, .27)):
                wall.panel(s+k*w, .62 if i != door else 0, .06,
                           2.9 if i != door else 2.78, SLATE, .09)


def upper_window(m, wall, s, z, h, paint):
    wall.panel(s, z, 1.08, h, paint, .05)
    wall.box(s, z-.15, 1.36, .2, .15, FRAME, .08)
    if m.detail:
        wall.box(s, z+h, 1.36, .14, .2, FRAME, .05)
        wall.panel(s, z+h*.5-.03, 1.08, .07, FRAME, .08)
        for k in (-.52, .52):
            wall.panel(s+k, z, .07, h, FRAME, .08)


def fire_escape(m, wall, s):
    """Two iron landings joined by a sloping stair, with a drop ladder."""
    for z in (4.95, 7.65):
        wall.box(s, z, 3.5, .95, .09, IRON, .55)
        if not m.detail:
            continue
        for h in (.5, .95):
            m.beam(wall.pt(s-1.72, z+h, 1), wall.pt(s+1.72, z+h, 1), .025, IRON, 4)
            for k in (-1.72, 1.72):
                m.beam(wall.pt(s+k, z+h, .06), wall.pt(s+k, z+h, 1), .025, IRON, 4)
        for i in range(9):
            m.beam(wall.pt(s-1.72+i*.43, z, 1), wall.pt(s-1.72+i*.43, z+.95, 1), .018, IRON, 3)
        for k in (-1.5, 1.5):
            m.beam(wall.pt(s+k, z-.75, .05), wall.pt(s+k, z, .95), .03, IRON, 4)
    if m.detail:
        for out in (.4, .82):
            m.beam(wall.pt(s-1.3, 5.02, out), wall.pt(s+1.2, 7.68, out), .035, IRON, 4)
        for i in range(1, 9):
            t = i/9
            wall.box(s-1.3+2.5*t, 5.02+2.66*t, .24, .42, .035, IRON, .61)
        for k in (-.2, .2):
            m.beam(wall.pt(s+1.3+k, 2.75, .88), wall.pt(s+1.3+k, 5, .88), .025, IRON, 4)
        for i in range(6):
            m.beam(wall.pt(s+1.1, 2.95+i*.36, .88), wall.pt(s+1.5, 2.95+i*.36, .88), .018, IRON, 3)


def roof(m):
    inner = inset(PLAN, .3)
    m.cap(PLAN, TOP, COPING, [inner[::-1]])
    m.sides(inner[::-1], DECK, inner[::-1], TOP, COPING)
    m.cap(inner, DECK, "d8d8d3")
    # The narrow back end has a warmer deck beyond a low curb.
    m.cap([(-.42, 12.15), (3.02, 12.07), (3.14, 16.95), (-.17, 17.08)], DECK+.05, "b99c88")
    m.box(1.3, 12.1, DECK, 3.35, .2, .27, COPING, bottom=False)
    m.box(1.15, 14.9, DECK+.05, 1.35, 1.1, .85, metal("aeb5b6"), bottom=False)
    m.column(.35, 12.95, DECK+.05, .3, 1.25, metal("c5c9c8"), 10)
    if not m.detail:
        return
    m.column(.35, 12.95, DECK+1.3, .43, .16, metal("989f9f"), 10)
    m.column(1.15, 14.9, DECK+.9, .4, .06, "58636a", 12)
    m.column(2.4, 16.1, DECK+.05, .13, .65, metal("9ca4a5"), 8)
    m.column(2.35, 8.6, DECK, .14, .5, metal("9ca4a5"), 8)
    # Crosswise membrane laps, clipped to the tapering plan by eye.
    for i in range(15):
        y = -8.9+i*1.36
        west = -.42 if y > 2.3 else -.48-(2.3-y)*.515
        east = 3.02+(y-12)*.025
        m.box((west+east)/2, y, DECK, east-west-.25, .07, .035, "bfc1bd", bottom=False)
    # Bracing behind the cut corner, seen as a small dark frame from above.
    for a, b in [((.05, -11.95), (-.35, -10.75)), ((1.05, -11.55), (.65, -10.35)),
                 ((2.05, -11.1), (1.65, -9.9))]:
        m.beam((*a, TOP-.08), (*b, DECK+.03), .045, IRON, 4)
    m.beam((.05, -11.95, TOP-.1), (2.05, -11.1, TOP-.1), .045, IRON, 4)


def build(m):
    m.sides(PLAN, -1, PLAN, TOP, BRICK)
    roof(m)
    fulton, corner, duffield = m.walls(PLAN)[:3]

    shopfront(m, fulton, 0, fulton.length, 2, {0, 1}, door=1)
    shopfront(m, corner, 0, corner.length, 1, {0})
    shopfront(m, duffield, 0, 17.35, 5, {0, 3})

    # Blank sign panels, deliberately without lettering or artwork.
    for wall, width, tint in ((fulton, 6.5, "dcdcd5"), (corner, 2.75, "bdb9ae")):
        wall.box(wall.length/2, 4.95, width, .16, 4.35, tint, .09)
        if m.detail:
            for z in (4.95, 9.22):
                wall.panel(wall.length/2, z, width, .08, SLATE, .19)
            for k in (-.5, .5):
                wall.panel(wall.length/2+k*(width-.08), 4.95, .08, 4.35, SLATE, .19)

    # Two rows of punched windows on Duffield Street. A few rooms stay lit.
    for floor, (z, h) in enumerate(((5.2, 1.8), (7.9, 1.5))):
        for bay in range(8):
            occupied = (floor, bay) in {(0, 1), (0, 5), (1, 3)}
            upper_window(m, duffield, 1.9+bay*3.55, z, h,
                         ROOM if occupied else DARK[(bay+floor*2) % 3])
    fire_escape(m, duffield, 21.45)

    # Office entrance and service bay in the narrow back end.
    duffield.panel(19, -.3, 1.25, 2.75, SLATE, .05)
    duffield.box(19, 2.55, 1.7, .5, .18, SLATE, .25)
    duffield.panel(23.1, -.3, 3.3, 3.15, metal("8f989a"), .05)
    duffield.box(23.1, 2.85, 3.7, .24, .35, SLATE, .12)
    duffield.panel(27, -.3, 1.05, 2.45, SLATE, .05)
    if m.detail:
        duffield.panel(19, .75, .75, 1.35, DARK[1], .08)
        duffield.panel(19, 2.5, .7, .05, lit("ffd9a0"), .51)
        for i in range(8):
            duffield.panel(23.1, .02+i*.36, 3.3, .04, "6f797c", .07)

    # The dark band turns the corner without a break.
    for wall in (fulton, corner, duffield):
        wall.box(wall.length/2, 9.78, wall.length+.12, .3, .72, SLATE, .12)
        if m.detail:
            wall.box(wall.length/2, 9.62, wall.length, .16, .16, FRAME, .06)
            wall.box(wall.length/2, SHOP, wall.length, .16, .12, FRAME, .06)
