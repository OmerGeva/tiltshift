"""160 Pine Street, San Francisco. Original geometry in metres. See source.json.

+X runs along Pine Street and +Y runs along Battery Street, after PLACE.angle.
"""
from zlib import crc32
from art import circle, glass, metal, warm, window

PLACE = dict(name="160 Pine Street", at=[-122.3994541, 37.7925151], angle=9.15,
             group="building", view=[-2, -1, 15, 19.15, 52, 38], detail=50,
             replace=[[(-20.4, -12.4), (20.6, -12.4), (20.6, 12.0), (-13.4, 12.0),
                       (-13.4, 14.6), (-20.4, 14.6)]])

# Surveyed levels. Each ledge is the floor of a shallow balcony.
LEDGES = [5.42 + 3.954 * i for i in range(6)]
SLAB, SOFFIT, EDGE, DECK = .3, 28.87, 29.15, 29.3
PANE = 1.65

GRANITE, POLISHED, PALE = "b39c90", "8d7a72", "cdbcb1"
CREAM, REVEAL = "ddd1c1", "c9bcad"
DARK, TRANSOM = glass("3c4c52"), glass("4b666d")
FRAME, RAIL = "cfc5ae", metal("d9d2c4")
AWNING, CANOPY = "5a5b5d", metal("4d5052")

W, E, S, N = -20.8, 21.0, -13.0, 15.3
FRONT, SIDE = -11.85, -21.35      # glass lines behind the balconies
BOX = -22.25                      # face of the Battery Street frame
# Plan of the office floors, with a paint for the edge leaving each corner.
PLAN = [((W, S), GRANITE), ((-20.15, S), REVEAL), ((-20.15, FRONT), "bay"),
        ((-6.8, FRONT), GRANITE), ((-6.8, S), GRANITE), ((6.85, S), GRANITE),
        ((6.85, FRONT), "bay"), ((20.3, FRONT), GRANITE), ((20.3, S), GRANITE),
        ((E, S), GRANITE), ((E, 15.0), GRANITE), ((20.1, 15.0), GRANITE),
        ((20.1, 12.1), "north"), ((-13.1, 12.1), GRANITE), ((-13.1, N), GRANITE),
        ((W, N), GRANITE), ((W, 11.1), CREAM), ((BOX, 11.1), CREAM),
        ((BOX, 10.75), CREAM), ((SIDE, 10.75), "bay"), ((SIDE, -8.7), CREAM),
        ((BOX, -8.7), CREAM), ((BOX, -9.05), CREAM), ((W, -9.05), GRANITE)]
OUTLINE = [(W, S), (E, S), (E, 15.0), (20.1, 15.0), (20.1, 13.35), (-13.1, 13.35),
           (-13.1, N), (W, N), (W, 11.1), (BOX, 11.1), (BOX, -9.05), (W, -9.05)]
CURB = [(-20.7, -11.6), (20.3, -11.6), (20.3, 11.9), (-14.6, 11.9), (-14.6, 13.9), (-20.7, 13.9)]


def rect(a, b, c, d):
    return [(a, c), (b, c), (b, d), (a, d)]


def room(name, floor, bay):
    """The same scattered rooms are lit in both levels of detail."""
    n = crc32(f"pine/{name}/{floor}/{bay // 2}".encode())
    if n % 100 >= 20 or (n >> 9) % 3 == 0 and bay % 2:
        return None
    return warm("8a8068") if (n >> 14) % 2 else window("6d7b7c")


def balconies(m, a, b, name, reach, street=True):
    """Six recessed window walls, each behind a slab edge and a double rail."""
    w = m.wall(a, b)
    n = round(w.length / PANE)
    step = w.length / n
    tops = [z - SLAB for z in LEDGES[1:]] + [SOFFIT]
    for f, (z, top) in enumerate(zip(LEDGES, tops)):
        head = z + 2.68
        w.panel(w.length / 2, z, w.length, top - z, DARK, 0)
        w.panel(w.length / 2, head, w.length, top - head, TRANSOM, .02)
        for k in range(n):
            tint = room(name, f, k)
            if tint:
                w.panel((k + .5) * step, z + .5, step - .12, 2.1, tint, .03)
        # Slab: walking surface, thin front edge and soffit.
        q = w.pt
        m.quad(q(0, z, reach), q(w.length, z, reach), q(w.length, z), q(0, z), REVEAL)
        m.quad(q(0, z - SLAB, reach), q(w.length, z - SLAB, reach),
               q(w.length, z, reach), q(0, z, reach), CREAM)
        back = -.6 if not f and name == "battery" else 0
        m.quad(q(0, z - SLAB, back), q(w.length, z - SLAB, back),
               q(w.length, z - SLAB, reach), q(0, z - SLAB, reach), CREAM)
        if not m.detail:
            continue
        for k in range(n + 1):
            s = min(max(k * step, .05), w.length - .05)
            w.panel(s, z, .1, top - z, FRAME, .07)
        w.panel(w.length / 2, head - .05, w.length, .1, FRAME, .06)
        w.panel(w.length / 2, z, w.length, .12, FRAME, .06)
        if street:
            for s in (step / 2, w.length - step / 2):
                w.panel(s, z, .07, head - z, FRAME, .065)
            for h in (.6, .78):
                m.beam(q(.15, z + h, reach + .1), q(w.length - .15, z + h, reach + .1), .035, RAIL, 4)
            posts = round(w.length / 2.8)
            for k in range(posts):
                s = (k + .5) * w.length / posts
                m.beam(q(s, z, reach - .05), q(s, z + .6, reach + .08), .03, RAIL, 3)
    # Underside of the roof edge.
    q = w.pt
    m.quad(q(0, SOFFIT), q(w.length, SOFFIT), q(w.length, SOFFIT, reach), q(0, SOFFIT, reach), CREAM)


def shop(m, a, b, lights, reach):
    """Shop windows on a stone sill under a plain sloping awning."""
    w = m.wall(a, b)
    mid, q = w.length / 2, w.pt
    n = round(w.length / 1.9)
    step = w.length / n
    w.panel(mid, .7, w.length, 2.5, glass("47565a"), .03)
    for k in range(n):
        if k % 4 in lights:
            w.panel((k + .5) * step, .8, step - .16, 2.2, warm("a9977a"), .05)
        if m.detail:
            w.panel(k * step + .05, .7, .1, 2.4, metal("a3a5a3"), .07)
    lo, brow, hi = 3.05, 3.8, 4.25
    m.quad(q(0, lo, reach), q(w.length, lo, reach), q(w.length, brow, reach), q(0, brow, reach), AWNING)
    m.quad(q(0, brow, reach), q(w.length, brow, reach), q(w.length, hi, .02), q(0, hi, .02), "6c6d6e")
    m.quad(q(0, lo, .02), q(w.length, lo, .02), q(w.length, lo, reach), q(0, lo, reach), "3f4041")
    for s, flip in ((0, 0), (w.length, 1)):
        ring = [q(s, lo, .02), q(s, lo, reach), q(s, brow, reach), q(s, hi, .02)]
        m.quad(*(ring[::-1] if flip else ring), AWNING)


def street(m):
    # Ground-floor plan keeps the Pine Street recesses and a flush Battery wall.
    ring = [p for p, _ in PLAN[:16]] + [(W, -9.05)]
    paint = [t for _, t in PLAN[:16]] + [GRANITE]
    for i, (p, tint) in enumerate(zip(ring, paint)):
        r = ring[(i + 1) % len(ring)]
        low = 5.12
        color = {"bay": "796c66", "north": GRANITE}.get(tint, tint)
        m.quad((*p, -1), (*r, -1), (*r, low), (*p, low), color)
    shop(m, (W, 10.3), (W, -8.7), (1, 2), .8)
    # Low shop fronts fill part of each Pine Street recess.
    for a, b, lights in ((-20.15, -13.3, (1,)), (8.7, 20.3, (0, 3))):
        m.box((a + b) / 2, (-12.55 + FRONT) / 2, -1, b - a, 12.55 + FRONT, 5.25, GRANITE,
              top="6c6d6e", bottom=False)
        shop(m, (a, -12.55), (b, -12.55), lights, .35)
    m.box(-13.05, (S + FRONT) / 2, -1, .5, FRONT - S, 6.12, GRANITE, top=False, bottom=False)
    # Glazed entrance under a blank rounded canopy.
    door = m.wall((-12.8, FRONT), (-6.8, FRONT))
    door.panel(3, 0, 5.4, 4.2, glass("37454b"), .03)
    door.panel(3, .1, 2.5, 2.7, warm("b59c78"), .06)
    if m.detail:
        for s in (.3, 1.7, 3, 4.3, 5.7):
            door.panel(s, 0, .09, 4.2, metal("8c8e8c"), .09)
    a, b, y = -12.75, -7.05, -17.1
    edge = [(a, -12), (a, y + 1.3), (a + .35, y + .5), (a + 1.2, y), (b - 1.2, y),
            (b - .35, y + .5), (b, y + 1.3), (b, -12)]
    m.prism(edge, 3.3, 3.74, CANOPY, cap="77797a")
    m.cap(edge[::-1], 3.3, "b9b3a8")
    # Polished lower stone between the two bays.
    wall = m.wall((-6.8, S), (6.85, S))
    wall.panel(wall.length / 2, -1, wall.length, 5.9, POLISHED, .03)
    if m.detail:
        for k in range(4):
            wall.panel((k + .5) * wall.length / 4, 1.55, wall.length / 4 - .3, .75, "a3928a", .06)


def stone(m):
    """Clock and pale inlaid lines on the blank Pine Street wall."""
    wall = m.wall((-6.8, S), (6.85, S))
    x, z, r = 6.5, 7.45, .98
    disc = [wall.pt(x + dx, z + dz, .07) for dx, dz in circle(0, 0, r, 24 if m.detail else 10)]
    for p, q in zip(disc, disc[1:] + disc[:1]):
        m.tri(wall.pt(x, z, .07), p, q, "e0d6cb")
    if not m.detail:
        return
    for dx, dz in circle(0, 0, .82, 12):
        wall.panel(x + dx, z + dz - .035, .07, .07, "6d625c", .1)
    for dx, dz, t in ((-.42, .2, .035), (.38, -.5, .028)):
        m.beam(wall.pt(x, z, .11), wall.pt(x + dx, z + dz, .11), t, "4b4643", 4)
    for level in LEDGES:
        wall.panel(wall.length / 2, level - .27, wall.length, .17, PALE, .04)
        for h in (.58, .78):
            wall.panel(wall.length / 2, level + h, wall.length, .05, PALE, .04)
        for s, side in ((1.45, 1), (wall.length - 1.45, -1)):
            wall.panel(s, level + .1, 2.3, .36, PALE, .04)
            wall.panel(s + side * 1.5, level + .1, .28, .36, PALE, .04)
        corner = m.wall((W, -9.05), (W, S))
        corner.panel(corner.length / 2, level - .27, corner.length, .13, PALE, .04)
        corner.panel(corner.length - 1.1, level + .3, .4, .5, PALE, .04)


def flags(m):
    for x, stripes in ((-6.55, ("eee9e0", "eee9e0", "b5473f")), (6.8, ("b5473f", "eee9e0", "b5473f"))):
        y, sides = -13.2, 6 if m.detail else 3
        m.column(x, y, 25.3, .075, 11.65, metal("d5d6d2"), sides, upper=.045)
        m.box(x, y, 36.95, .2, .2, .18, metal("c9b98f"), bottom=False)
        if m.detail:
            for z in (25.7, 28.6):
                m.box(x, y + .1, z, .22, .3, .14, metal("8e908e"))
        # Plain cloth, without an emblem.
        for k, tint in enumerate(stripes):
            top = 36.6 - k * .42
            p, q = (x + .08, y), (x + 1.65, y - .55)
            face = (*p, top - .42), (*q, top - .72), (*q, top - .3), (*p, top)
            m.quad(*face, tint)
            m.quad(*face[::-1], tint)


def dish(m, x, y):
    m.column(x, y, EDGE, .05, .8, metal("9b9e9e"), 5, cap=False)
    a, b = (x, y, EDGE + .95), (x - .12, y - .22, EDGE + 1.05)
    m.beam(a, b, .12, "dcdcd8", 10, .48)
    if m.detail:
        m.beam(b, (x - .4, y - .65, EDGE + 1.2), .03, metal("9b9e9e"), 4)


def roof(m):
    m.sides(OUTLINE, SOFFIT, OUTLINE, EDGE, CREAM)
    inner = [(-20.3, -11.2), (19.9, -11.2), (19.9, 11.5), (-15.0, 11.5), (-15.0, 13.5), (-20.3, 13.5)]
    m.cap(OUTLINE, EDGE, "cbc3b6", [CURB])
    m.sides(CURB, EDGE, CURB, 29.62, "b9b0a3")
    m.cap(CURB, 29.62, "cbc3b6", [inner])
    m.sides(inner[::-1], DECK, inner[::-1], 29.62, "b9b0a3")
    m.cap(inner, DECK, "b8ab9b")
    # Three-level penthouse, with the lift overrun at the top.
    m.prism(rect(-7.1, 7.2, -.85, 11.95), DECK, 31.95, "c3b6a8", cap="b5a897")
    m.prism(rect(-7.0, 7.2, -6.8, -.85), DECK, 35.15, "c3b6a8", cap="bdb1a2")
    m.prism(rect(-2.8, 3.0, -.85, 5.0), 31.95, 33.4, "bfb5a9", cap="a9a196")
    m.prism(rect(-1.8, 2.05, .85, 3.85), 33.4, 37.1, "d5d1c9", cap="c4c1ba")
    # Open walled enclosure against the west side.
    for x, y, w, d in ((-9.95, .15, .22, 8.7), (-8.47, 4.39, 2.74, .22), (-8.47, -4.09, 2.74, .22)):
        m.box(x, y, DECK, w, d, 2.0, "d8d2c8", bottom=False)
    m.box(-8.4, .15, DECK, 1.5, 6.2, .7, metal("8d8780"), bottom=False)
    dish(m, -21.6, -8.6)
    dish(m, -18.2, 14.2)
    if m.detail:
        for x, y, z, w, d, h in ((-4.6, 9.2, 31.95, 1.4, 1.1, .6), (4.9, 8.4, 31.95, 1.1, 1.1, .5),
                                 (4.6, 2.2, 31.95, .8, 2.2, .55), (13.6, 5.6, DECK, 1, 1, .5),
                                 (-15.4, -3.4, DECK, .8, .8, .45)):
            m.box(x, y, z, w, d, h, metal("aaa9a3"), bottom=False)
        south = m.wall((-7.0, -6.8), (7.2, -6.8))
        for s in (3.4, 10.8):
            south.panel(s, 32.1, 2.4, 1.5, metal("88847c"), .04)
            for k in range(4):
                south.panel(s, 32.25 + k * .36, 2.2, .08, "625f5a", .07)
        south.panel(7.1, DECK, 1, 2.1, metal("7b756d"), .04)


def build(m):
    street(m)
    count = len(PLAN)
    for i, (p, tint) in enumerate(PLAN):
        q = PLAN[(i + 1) % count][0]
        if tint == "bay":
            name = "battery" if p[0] == SIDE else "west" if p[0] < 0 else "east"
            balconies(m, p, q, name, .9 if name == "battery" else 1.15)
        elif tint == "north":
            balconies(m, p, q, tint, 1.25, False)
        else:
            m.quad((*p, 5.12), (*q, 5.12), (*q, SOFFIT), (*p, SOFFIT), tint)
    # Undersides of the two narrow frame ends on Battery Street.
    for a, b in ((-9.05, -8.7), (10.75, 11.1)):
        m.cap(rect(BOX, W, a, b)[::-1], 5.12, CREAM)
    stone(m)
    flags(m)
    roof(m)
