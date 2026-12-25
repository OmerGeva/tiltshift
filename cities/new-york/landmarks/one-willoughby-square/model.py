"""Stacked blue-brick office slab, open terraces and a pale aluminum service core."""
from art import brick, clear_glass, curtain, glass, metal, pavers, rectangle, warm, window

PLACE = dict(name="One Willoughby Square", at=[-73.98391997, 40.69114512], angle=-2.384,
             group="tower", order=137, detail=84, view=[5, 0, 88, 17.12, 54.0, 165],
             anchor=[14, 0, 168.2], replace=[[8.29, -1.07, 9, 9]])

# Survey footprint: the T's wide bar is x 0..31 and its stem reaches Duffield Street.
WEST, EAST, SOUTH, NORTH = 5.7, 24.7, -21.8, 21.7
CORE_S, CORE_N = -11.0, 2.2
PODIUM, FLOOR, OPEN = 29.2, 4.775, 5.2      # podium roof, office storey, terrace storey
CROWN, TOP = 164.6, 168.25
STACKS = (7, 9, 8)                          # glazed office floors above each terrace

BRICK = brick("2e3f72")
PIER = "a4abb0"
SHADE = metal("333d49")
PANES = glass("55809a")
ROOMS = (window("55809a"), warm("55809a"))
DARK = glass("344b5c")
ALUMINUM = "c3c9cc"
PATTERN = "a5adb3"
DECK = pavers("c9c8c1")
TIMBER = "a87850"
ROOF = "d9dbd8"


def ring(x0, x1, y0, y1):
    return rectangle((x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0)


def block(m, x0, x1, y0, y1, z, h, tint, **kw):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, h, tint, **kw)


def belt(m, x0, x1, y0, y1, z, h=1.45, out=.28, deck=None):
    """A projecting glazed-brick spandrel. A deck paves its exposed top."""
    block(m, x0-out, x1+out, y0-out, y1+out, z, h, BRICK, top=deck)


def sunshades(m, plan, z, height, sides=(0, 1, 2, 3)):
    if not m.detail:
        return
    for i, w in enumerate(m.walls(plan)):
        if i in sides:
            for k in (1, 2):
                w.panel(w.length/2, z+height*k/3, w.length, .15, SHADE, .22)


def rooms(m, plan, z, height, floor, sides=(0, 1, 2, 3)):
    """The same scattered occupied half-bays in both detail levels."""
    for i, w in enumerate(m.walls(plan)):
        if i not in sides:
            continue
        n = max(2, round(w.length/4.4))
        step = w.length/n
        for k in range(n):
            seed = (floor*37+k*53+i*71+floor*k*11) % 101
            if seed < 21:
                w.panel(step*(k+.5), z, step-.7, height, ROOMS[seed % 3 == 0], .06)


def mullions(m, plan, z, top, sides=(0, 1, 2, 3)):
    if not m.detail:
        return
    for i, w in enumerate(m.walls(plan)):
        if i in sides:
            n = max(2, round(w.length/2.2))
            for k in range(1, n):
                w.panel(w.length*k/n, z, .12, top-z, SHADE, .1)


def offices(m, z, floors):
    """One stack. Its lowest spandrel also hides the terrace ceiling edge."""
    plan = ring(WEST, EAST, SOUTH, NORTH)
    top = z+floors*FLOOR
    m.prism(plan, z, top, PANES, ROOF)
    for j in range(floors):
        belt(m, WEST, EAST, SOUTH, NORTH, z+j*FLOOR-.45)
        sunshades(m, plan, z+j*FLOOR+1, FLOOR-1.45)
        rooms(m, plan, z+j*FLOOR+1, FLOOR-1.45, round(z)+j)
    mullions(m, plan, z, top)
    return top


def terrace(m, z):
    """The floor under each stack is set in, and fully open along the north end."""
    belt(m, WEST, EAST, SOUTH, NORTH, z-1.1, 1.2, deck=DECK)
    body = ring(WEST+.9, EAST-.9, SOUTH+.9, NORTH-6)
    m.prism(body, z+.1, z+OPEN, DARK, cap=False)
    # Warm timber ceiling, visible from the park, just below the stack's belt.
    block(m, WEST+.1, EAST-.1, NORTH-6, NORTH-.1, z+OPEN-.62, .1, TIMBER)
    for x in (WEST+1.1, EAST-1.1):
        m.box(x, NORTH-1.4, z+.1, 1.3, 1.5, OPEN-.6, PIER)
    if m.detail:
        w = m.wall((EAST, NORTH), (WEST, NORTH))
        w.panel(w.length/2, z+.1, w.length, 1.15, clear_glass("a9cbd6"), .12)
        for wall in m.walls(body):
            n = max(2, round(wall.length/2.9))
            for j in range(1, n):
                wall.panel(wall.length*j/n, z+.1, .16, OPEN-.6, SHADE, .06)


def piers(m):
    """Two continuous piers on the short ends, five on the long sides."""
    for i, w in enumerate(m.walls(ring(WEST, EAST, SOUTH, NORTH))):
        spots = (.25, .75) if i % 2 == 0 else [(j+.5)/5 for j in range(5)]
        for f in spots:
            s = w.length*f
            x, y = w.xy(s)
            if i == 3 and CORE_S-.5 < y < CORE_N+.5:
                continue
            low = PODIUM if i == 1 else (8.6 if i == 3 else -3)
            w.box(s, low, .95, .95, CROWN+.12-low, PIER, .17)


def podium(m):
    plan = ring(WEST, 31, SOUTH, NORTH)
    m.prism(plan, -3.4, PODIUM, PANES, pavers("bfc1bd"))
    block(m, WEST-.1, 31.1, SOUTH-.1, NORTH+.1, -3.4, 3.9, BRICK)
    for j in range(5):
        belt(m, WEST, 31, SOUTH, NORTH, 9.2+4*j-.9)
        sunshades(m, plan, 9.75+4*j, 2.55, (1, 2))
        rooms(m, plan, 9.75+4*j, 2.55, j, (1, 2))
    mullions(m, plan, 9.2, PODIUM, (1, 2))
    # Shopfronts face Albee Square West and the park. A few are occupied at night.
    walls = m.walls(plan)
    for i, n in ((1, 9), (2, 5)):
        w = walls[i]
        step = w.length/n
        for j in range(n):
            lit = (3*j+i) % 4 == 0
            w.panel(step*(j+.5), .5, step-.8, 5.6, warm("75756a") if lit else DARK, .1)
            if m.detail:
                w.box(step*(j+.5), 6.1, step-.8, .8, .22, PIER, .4)
                w.panel(step*(j+.5), .5, .14, 5.6, SHADE, .16)
        w.panel(w.length/2, 6.4, w.length, 1.9, BRICK, .13)
    # Paved setback on the east with a continuous glass guard.
    belt(m, WEST, 31, SOUTH, NORTH, PODIUM-1.3, 1.32, deck=DECK)
    if m.detail:
        for a, b in (((31, SOUTH), (31, NORTH)), ((31, NORTH), (EAST, NORTH))):
            w = m.wall(a, b)
            w.panel(w.length/2, PODIUM, w.length, 1.15, clear_glass("a9cbd6"), .1)
    # One-storey link completing the surveyed footprint beside the core.
    for y0, y1 in ((SOUTH, CORE_S), (CORE_N, NORTH)):
        block(m, .1, WEST, y0, y1, -3.4, 12, SHADE, top=ROOF)


def duffield(m):
    """Low entrance wing at the stem's street end, tight to its neighbors."""
    plan = ring(-31, -21.8, CORE_S, CORE_N)
    m.prism(plan, -3.4, PODIUM, PANES, ROOF)
    mullions(m, plan, 9.2, PODIUM, (3,))
    w = m.walls(plan)[3]
    w.panel(w.length/2, 0, w.length, 9, SHADE, .06)
    for j in range(4):
        w.panel(w.length*(j+.5)/4, .3, w.length/4-.5, 7.4,
                warm("8b7759") if j in (1, 2) else DARK, .13)
    for j in range(6):
        belt(m, -31, -21.8, CORE_S, CORE_N, 9.2+4*j-.9 if j < 5 else PODIUM-1.2, 1.3, .2,
             deck=ROOF if j == 5 else None)
        if j < 5:
            rooms(m, plan, 9.7+4*j, 2.6, j+2, (3,))


def core(m):
    west, east, deck, glazed = -17.5, .8, 158.6, 148.2
    m.prism(ring(west, east, CORE_S, CORE_N), -3.4, deck, ALUMINUM, "777f83")
    m.prism(ring(-21.8, west, CORE_S+.8, CORE_N-.8), -3.4, 152, ALUMINUM, ROOF)
    # Glazed joint between core and offices, with a balcony every second floor.
    joint = ring(east, WEST, CORE_S+1.7, CORE_N-1.7)
    m.prism(joint, 0, glazed, curtain("4e7488"), cap=False)
    block(m, east, WEST-.02, CORE_S, CORE_N, glazed, deck-glazed, ALUMINUM, top="777f83")
    for j in range(13):
        z = PODIUM+j*2*FLOOR
        if z > glazed-3:
            break
        for y0, y1, y in ((CORE_N-1.7, CORE_N+.1, CORE_N+.12), (CORE_S-.1, CORE_S+1.7, CORE_S-.12)):
            block(m, east, WEST-.3, y0, y1, z, .55, PIER)
            if m.detail:
                a, b = (east, y), (WEST-.3, y)
                w = m.wall(b, a) if y > 0 else m.wall(a, b)
                w.panel(w.length/2, z+.55, w.length, 1.1, clear_glass("a9cbd6"), 0)
    # Staggered matte panels give the aluminum its woven pattern at both scales.
    faces = (((east, CORE_N), (west, CORE_N), 11), ((west, CORE_S), (east, CORE_S), 11),
             ((-21.8, CORE_N-.8), (-21.8, CORE_S+.8), 7))
    for f, (a, b, n) in enumerate(faces):
        w = m.wall(a, b)
        step = w.length/n
        for j in range(27):
            z = PODIUM+j*FLOOR
            if z+4.2 > (152 if f == 2 else deck):
                break
            for k in range(n):
                if (k+j) % 2 == 0:
                    w.panel(step*(k+.5), z+(.3, 1, .6)[k % 3], step*.66, 3.2, PATTERN, .05)
    screen(m, west, WEST-.05, deck)


def screen(m, west, east, deck):
    """Open aluminum frame around the cooling plant, the building's highest point."""
    height = TOP-deck
    for w, n in zip(m.walls(ring(west, east, CORE_S, CORE_N)), (5, 3, 5, 3)):
        for j in range(n):
            w.box(.4+(w.length-.8)*j/n, deck, .8, .8, height-.8, ALUMINUM, -.4)
        for z, h in ((deck, 1.2), (deck+4.5, .7), (TOP-.8, .8)):
            w.box(w.length/2, z, w.length, .7, h, ALUMINUM, -.4)
    for x in (-9.8, -5.2):
        block(m, x-.35, x+.35, CORE_S+.75, CORE_N-.75, TOP-.9, .7, ALUMINUM)
    block(m, -4.2, 3.6, -7.8, -.8, deck, 5.4, "aab0b0")
    for x in (-2.2, 1.7):
        m.column(x, -4.3, deck+5.4, 1.6, .7, PIER, 14 if m.detail else 8, cap="414a50")
    block(m, -15.4, -11.4, -8.5, -.8, deck, 3.2, "979f9f")


def crown(m, z):
    """Top floor: glazed to the south, open frame and loggia at the north."""
    body = ring(WEST, EAST, SOUTH, NORTH-6)
    belt(m, WEST, EAST, SOUTH, NORTH, z-1.1, deck=DECK)
    m.prism(body, z, CROWN-.75, PANES, ROOF)
    sunshades(m, body, z+.4, OPEN-1.9, (0, 1, 3))
    mullions(m, body, z+.35, CROWN-.75)
    # Four fascia beams keep the north bay open to the sky.
    for w in m.walls(ring(WEST-.28, EAST+.28, SOUTH-.28, NORTH+.28)):
        w.box(w.length/2, CROWN-1.55, w.length, .8, 1.55, BRICK, -.4)
    for x in (WEST+.6, EAST-.6):
        m.box(x, NORTH-.7, z, .8, .9, OPEN-1.5, PIER)
    # White rooftop bulkhead, held back from every parapet.
    m.prism([(9.2, -17.6), (20.8, -17.6), (20.8, 7.6), (19.2, 9.2), (10.8, 9.2), (9.2, 7.6)],
            CROWN-.75, 166.9, "cfd2cf", "e5e6e2")
    if m.detail:
        for x, y in ((13, -9), (17.2, 5), (12, 5)):
            m.box(x, y, 166.9, 1.4, 1.8, .7, PIER)


def build(m):
    podium(m)
    duffield(m)
    core(m)
    z = PODIUM
    for floors in STACKS:
        terrace(m, z)
        z = offices(m, z+OPEN, floors)
    crown(m, z)
    piers(m)
