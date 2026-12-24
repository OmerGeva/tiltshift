"""Silver pleats and dark window strips at 100 East 53rd Street."""
from art import along, glass, metal, rectangle, warm, window

PLACE = dict(name="Selene", at=[-73.97143176, 40.75831196], angle=-28.628,
             group="tower", order=167, detail=84, view=[-3, 0, 112, 17.2, 52.0, -138],
             anchor=[-9, 0, 216.7], replace=[[-0.0, 0.0, 9, 9]])

# Street grid coordinates: Lexington Avenue is +X and 53rd Street is +Y.
WEST, SPLIT, EAST = -16.7, -1.5, 16.7
SOUTH, NORTH = -15.0, 15.0
NOTCH_X, NOTCH_Y = 4.2, 11.4
SILL, WING, TOP, DECK = .95, 36.0, 216.7, 211.9
WING_FLOORS = [SILL, 5.2]+[5.2+3.66*i for i in range(1, 9)]
TOWER_FLOORS = [WING+(TOP-WING)*i/54 for i in range(55)]
FOLDS, DEPTH = 9, .55
SOLID = {0, 3, 6, 9}           # opaque white folds between pairs of windows
PORTAL = {3, 4}                # the two folds at the Lexington Avenue door

SILVER = metal("d5dbd9")
WHITE = glass("dfe5e3")
STONE = "e9e8e3"
RIB = metal("aab3b2")
DARK = glass("3d5964")
DRAPE = glass("86a09f")
PALE = glass("a3bac3")
BRONZE = metal("3b3633")


def pick(floor, side, bay):
    """A repeatable, scattered number from 0 to 996 for one pane."""
    n = (floor+1)*73856093 ^ (side+1)*19349663 ^ (bay+1)*83492791
    n = (n ^ n >> 13)*1274126177 & 0xffffffff
    return (n ^ n >> 16) % 997


def pane(m, w, s, width, low, high, key, share):
    """One occupied room, or a drawn curtain seen only near the building."""
    mix = pick(*key)
    if mix < share:
        w.panel(s, low+.3, width, high-low-.5,
                window("5f7d86") if mix % 3 else warm("6f8a8d"), .07)
    elif m.detail and mix > 740:
        w.panel(s, low+.3, width, high-low-.5, DRAPE, .07)


def pleats(m, a, b, floors, top, side, solid=(), street=False):
    """Facets project at mid-window and fold back to the aluminium rods."""
    line = m.wall(a, b)
    half = line.length/(2*FOLDS)
    ring = [line.xy(i*half, -DEPTH*(i % 2)) for i in range(2*FOLDS+1)]
    low = floors[0]
    walls = [m.wall(p, q) for p, q in zip(ring, ring[1:])]
    for h, w in enumerate(walls):
        fold = (h+1)//2
        start = floors[1] if street and fold in PORTAL else low
        white = fold in solid
        w.panel(w.length/2, start, w.length, top-start, WHITE if white else DARK, 0)
        if m.detail:
            if h % 2:              # a slim mullion on the projecting fold
                w.panel(w.length-.08, start, .16, top-start, SILVER, .17)
            for z in floors[1:]:
                w.panel(w.length/2, z-.1, w.length, .2, SILVER, .14)
        if white:
            continue
        for j, (z, up) in enumerate(zip(floors, floors[1:])):
            if z < start:
                continue
            share = 480 if street and j < 3 else 115
            pane(m, w, w.length/2, w.length-.62, z, up, (j, side, h), share)
    for i in range(1, 2*FOLDS, 2):
        fold = i//2
        if solid and (fold in solid) == (fold+1 in solid):
            continue
        start = floors[1] if street and fold == 3 else low
        p = walls[i-1].xy(walls[i-1].length-.36, .1)
        q = walls[i].xy(.36, .1)
        rods = m.wall(p, q)
        rods.panel(rods.length/2, start, rods.length, top-start, RIB, 0)
        for j in range(2 if m.detail else 1):
            u = (j+.5)/2 if m.detail else .5
            rods.panel(rods.length*u, start, .22 if m.detail else .4, top-start, SILVER, .07)
    return ring


def plane(m, a, b, floors, top, side, paints, share=70):
    """The flat glazed ends, in line with the side street."""
    w = m.wall(a, b)
    n = max(1, round(w.length/1.7))
    step = w.length/n
    if len(paints) == 1:
        w.panel(w.length/2, floors[0], w.length, top-floors[0], paints[0], 0)
    for i in range(n):
        if len(paints) > 1:
            w.panel((i+.5)*step, floors[0], step, top-floors[0], paints[i % len(paints)], 0)
        if m.detail and i:
            w.panel(i*step, floors[0], .2, top-floors[0], SILVER, .17)
        if paints[i % len(paints)] is WHITE:
            continue
        for j, (z, up) in enumerate(zip(floors, floors[1:])):
            mix = pick(j, side, i)
            if mix < share:
                w.panel((i+.5)*step, z+.3, step-.22, up-z-.5,
                        window("a9c0c8") if mix % 3 else warm("a9c0c8"), .07)
    if m.detail:
        for z in floors[1:]:
            w.panel(w.length/2, z-.09, w.length, .18, SILVER, .14)


def crown(m):
    """Plant sunk behind the parapet. Overhead photo layout, estimated heights."""
    x, z = (WEST+SPLIT)/2, DECK
    m.box(x, 10.1, z, 9.2, 4.0, 2.5, "c9cdca", bottom=False)
    for dx in (-2.35, 2.35):
        m.column(x+dx, 10.1, z+2.5, 1.55, .3, "48545a", 14 if m.detail else 8)
        if m.detail:
            m.column(x+dx, 10.1, z+2.8, .4, .12, "c9cdca", 8)
    m.box(x, -11.7, z, 8.8, 3.0, 2.6, "7c8a89", top="62b3a0", bottom=False)
    m.box(x+3.1, -1.6, z, 4.6, 14.2, 1.5, "d9d7cf", bottom=False)
    m.box(x-3.2, 1.4, z, 4.4, 8.4, 2.1, "a5afb0", bottom=False)
    if m.detail:
        for y in (-1.4, 1.4, 4.2):
            m.box(x-3.2, y, z+2.1, 3.5, 1.5, .8, "ccd1cf", bottom=False)
        m.box(x-3.2, -6.2, z, 3.8, 1.9, 1.7, "7f8b8e", bottom=False)
        # Facade access boom, parked below the coping.
        m.box(x+.4, 1.2, z+3.1, .75, 12.5, .6, "eef0ec")
        m.box(x+.4, -1.2, z, 1.5, 1.7, 3.1, "bfc6c5", bottom=False)


def build(m):
    # One low white plinth follows the lot and exposes a ledge at each fold.
    lot = [(WEST-.1, SOUTH), (EAST+.1, SOUTH), (EAST+.1, -5.05), (15.2, -5.05),
           (15.2, 1.6), (EAST+.1, 1.6), (EAST+.1, NORTH+.1), (NOTCH_X, NORTH+.1),
           (NOTCH_X, NOTCH_Y), (SPLIT, NOTCH_Y), (SPLIT, NORTH+.1), (WEST-.1, NORTH+.1)]
    m.prism(lot, -3.2, SILL, STONE)

    # Nine storeys on Lexington, then the unbroken shaft to the west.
    wing = pleats(m, (EAST, SOUTH), (EAST, NORTH), WING_FLOORS, WING, 1, street=True)
    plane(m, (EAST, NORTH), (NOTCH_X, NORTH), WING_FLOORS, WING, 2, (WHITE, DARK, DARK), 190)
    plane(m, (SPLIT, SOUTH), (EAST, SOUTH), WING_FLOORS, WING, 3, (PALE,), 40)
    full = WING_FLOORS[:-1]+TOWER_FLOORS
    east = pleats(m, (SPLIT, SOUTH), (SPLIT, NORTH), TOWER_FLOORS, TOP, 4, SOLID)
    west = pleats(m, (WEST, NORTH), (WEST, SOUTH), full, TOP, 5, SOLID)
    plane(m, (SPLIT, NORTH), (WEST, NORTH), full, TOP, 6, (WHITE, PALE, PALE), 110)
    plane(m, (WEST, SOUTH), (SPLIT, SOUTH), full, TOP, 7, (PALE,), 60)

    # Bronze slot and illuminated canopy at the residents' door on 53rd Street.
    m.wall((SPLIT, NOTCH_Y), (SPLIT, NORTH)).panel((NORTH-NOTCH_Y)/2, SILL, NORTH-NOTCH_Y,
                                                  WING-SILL, WHITE, 0)
    m.wall((NOTCH_X, NORTH), (NOTCH_X, NOTCH_Y)).panel((NORTH-NOTCH_Y)/2, SILL, NORTH-NOTCH_Y,
                                                      WING-SILL, WHITE, 0)
    slot = m.wall((NOTCH_X, NOTCH_Y), (SPLIT, NOTCH_Y))
    slot.panel(slot.length/2, 0, slot.length, WING, DARK, .02)
    slot.panel(slot.length/2, .1, 3.6, 3.7, warm("8a7354"), .06)
    for i in range(5 if m.detail else 0):
        slot.panel(.1+(slot.length-.2)*i/4, 0, .2, WING, BRONZE, .1)
    for z in WING_FLOORS[1:] if m.detail else ():
        slot.panel(slot.length/2, z-.2, slot.length, .4, BRONZE, .08)
    cx = (SPLIT+NOTCH_X)/2
    m.box(cx, 15.6, 4.2, 5.4, 7.4, .75, BRONZE, bottom=False)
    m.quad((cx-2.7, 19.3, 4.2), (cx+2.7, 19.3, 4.2), (cx+2.7, 11.9, 4.2),
           (cx-2.7, 11.9, 4.2), warm("e6dfc6"))
    m.light(cx, 17, 3.9, 6, "ffd9a0")

    # White portal two folds wide on Lexington Avenue.
    door = m.wall((15.3, -5.0), (15.3, 1.6))
    mid = door.length/2
    door.panel(mid, 0, door.length, 5.2, STONE, 0)
    for i in range(4):
        door.panel(mid+(i-1.5)*1.3, .1, 1.14, 3.7, warm("7d7058"), .05)
    for s in (.25, door.length-.25):
        door.box(s, 0, .5, 1.5, 4.3, STONE, .75)
    door.box(mid, 4.3, door.length, 2.9, .9, STONE, 1.35)
    m.light(17.4, -1.7, 4, 5, "ffe0b0")

    # Terrace pavers, low vents and birches along the avenue parapet.
    terrace = [*wing, (NOTCH_X, NORTH), (NOTCH_X, NOTCH_Y), (SPLIT, NOTCH_Y),
               (SPLIT-DEPTH, NOTCH_Y), (SPLIT-DEPTH, SOUTH)]
    m.cap(terrace, WING, "d8d3c6")
    rim = [*wing, (NOTCH_X, NORTH)]
    for p, q in zip(rim, rim[1:]):
        w = m.wall(p, q)
        w.box(w.length/2, WING, w.length+.1, .3, .5, SILVER, -.15)
    for x, y in ((5.6, 5.0), (9.7, 9.2), (9.9, 5.7)):
        m.box(x, y, WING, 1.2, 2.3, 1.0, "eceae3", bottom=False)
    for i in range(5):
        y = -11.2+i*5.7
        if m.detail:
            m.box(15.1, y, WING, 1.2, 1.2, .65, "8d8f88", bottom=False)
        m.tree(15.1, y, WING+.5, 3.2, "birch")

    # A coping follows both rippled long sides around the sunken roof.
    outer = [*east, *west]
    inner = rectangle((WEST+SPLIT)/2, 0, SPLIT-WEST-2*DEPTH-.7, NORTH-SOUTH-1.2)
    m.cap(outer, TOP, "e8e8e2", holes=[inner])
    m.sides(inner[::-1], DECK, inner[::-1], TOP, "c4c8c4")
    m.cap(inner, DECK, "767b7b")
    crown(m)
