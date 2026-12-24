"""The Travis · Austin, Texas. A skewed slab beside a long creekside podium."""
from zlib import crc32
from art import (
    ashlar, glass, lit_stone, metal, pavers, rectangle, scale, turf, warm, water, window,
)

PLACE = {'name': 'The Travis',
 'at': [-97.74026967, 30.26008598],
 'angle': -16.93,
 'group': 'building',
 'order': 62,
 'view': [-2, 4, 79, 17.5, 58, 66],
 'detail': 67,
 'replace': [[0.52, -1.5, 3, 3]],
 'anchor': [0, 24, 173.9],
 'clear': [[-1.5, 0, 56, 84]]}

DECK, SHAFT, ROOF, TOP = 27.2, 146.14, 165.4, 171.3
LOW = [8+3.2*j for j in range(6)]
MID = [DECK+3.13*j for j in range(38)]
HIGH = [SHAFT+3.852*j for j in range(5)]
FLOORS = LOW+MID+HIGH+[ROOF]

BONE, SHADE = "efeade", "cbc9c1"
SLAB, LINE = "d5d7d3", "bccacd"
WOOD, STEEL = "8d5a43", metal("4b4f54")


def edge(x, base):
    """A long face follows the survey's skew and bows gently inward."""
    return base+.213*x+(1.5 if base < 20 else -1.5)*(1-(x/24)**2)


STEPS = (-23, -13.6, -4.6, 4.6, 13.6, 24.5)
SOUTH = [(x, edge(x, 12.4)) for x in STEPS]
NORTH = [(x, edge(x, 36.1)) for x in STEPS[::-1]]
PLAN = SOUTH+[(24.5, 27.2), (22.2, 27.2), (22.2, 31), (24.5, 31)]+NORTH


def rooms(m, wall, floors, key, share=13, bay=3.1):
    """The same few occupied rooms glow at both levels of detail."""
    n = max(1, round(wall.length/bay))
    step = wall.length/n
    for j, (z, top) in enumerate(zip(floors, floors[1:])):
        for i in range(n):
            seed = crc32(f"{key}/{j}/{i}".encode()) % 100
            if seed < share:
                tint = warm("839da3") if seed % 3 else window("7f9fab")
                wall.panel(step*(i+.5), z+.42, step*.8, (top-z)*.7, tint, .05)


def balconies(m, wall, s, width, floors, deep=1.75):
    """Separate cantilevered slabs with pale glazed rails."""
    rail = glass("a4bec6")
    for z in floors:
        if m.detail:
            wall.box(s, z-.13, width, deep, .26, SLAB, deep/2)
            wall.panel(s, z+.13, width-.1, 1.02, rail, deep-.05)
            for side in (-1, 1):
                a, b = wall.xy(s+side*width/2, 0), wall.xy(s+side*width/2, deep-.05)
                if side < 0:
                    a, b = b, a
                m.quad((*b, z+.13), (*a, z+.13), (*a, z+1.15), (*b, z+1.15), rail)
        else:
            wall.panel(s, z-.13, width, .9, "c5cfcf", deep)


def pier(wall, s, width, z, top, tint=BONE, deep=.5):
    if wall.model.detail or deep > .6:
        wall.box(s, z, width, deep+.2, top-z, tint, deep/2-.1)
    else:
        wall.panel(s, z, width, top-z, tint, deep)


def tower(m):
    pane = glass("7199a9")
    m.prism(PLAN, -3.5, ROOF, pane, cap="c3c3bd")
    walls = m.walls(PLAN)
    for k, w in enumerate(walls):
        if 6 <= k <= 8:
            continue
        for z in FLOORS[:-1]:
            w.panel(w.length/2, z-.15, w.length, .3, LINE, .09)
        w.panel(w.length/2, ROOF-.6, w.length, .6, BONE, .12)
        rooms(m, w, FLOORS, k)
        if m.detail:
            n = max(1, round(w.length/3.1))
            for i in range(1, n):
                w.panel(w.length*i/n, 8, .1, ROOF-8, metal("8da0a8"), .075)
    # South: piers frame two balcony stacks above the garden.
    stop = MID[1:]
    for k, kind in enumerate("gbgbg"):
        w = walls[k]
        if kind == "b":
            balconies(m, w, w.length/2, 5.9, stop)
            pier(w, .75, 1.3, DECK, SHAFT)
            pier(w, w.length-.75, 1.3, DECK, SHAFT)
        elif k != 2:
            pier(w, w.length*.55, 1.35, DECK, ROOF)
    # East: two pale-framed halves on either side of a deep dark recess.
    for k in (5, 9):
        w = walls[k]
        for q in (.09, .52, .91):
            pier(w, w.length*q, 1.2, -3.5, ROOF, deep=.36)
    slot = walls[7]
    slot.panel(slot.length/2, -3.5, slot.length, ROOF+3.5, glass("2f4551"), .05)
    # North, running west from the street: glass corner, paired stacks, blade.
    for k, kind in zip(range(10, 15), "ggbbe"):
        w = walls[k]
        if kind == "b":
            balconies(m, w, w.length/2, 6.1, LOW[1:]+MID)
            pier(w, .7, 1.15, -3.5, SHAFT)
        elif kind == "g":
            pier(w, w.length*.5, 1.25, -3.5, ROOF)
        else:
            pier(w, .7, 1.15, -3.5, SHAFT)
            pier(w, w.length-2.7, 2.3, -4, TOP, deep=1.7)
    # Long curved terraces cap both broad faces below the parapet.
    for group in (walls[1:5], walls[10:14]):
        for z in HIGH[1:4]:
            for w in group:
                w.box(w.length/2, z-.24, w.length+.35, 2.35, .46, SLAB, 1.17)
                if m.detail:
                    w.panel(w.length/2, z+.22, w.length+.2, 1, glass("a4bec6"), 2.26)
    # Creek end: one balcony stack and a split pier rising through the crown.
    w = walls[15]
    n = w.length
    pier(w, n*.145, 1.2, -4, SHAFT)
    balconies(m, w, n*.245, 3.9, LOW[1:]+MID)
    pier(w, n*.36, 1.35, -4, SHAFT)
    pier(w, n*.49, 1.55, DECK, SHAFT)
    pier(w, n*.655, 1.75, DECK, TOP, deep=.8)
    pier(w, n*.775, 1.75, DECK, TOP, deep=.8)
    w.panel(n*.715, DECK, 1.2, ROOF-DECK, glass("354c59"), .13)


def crown(m):
    # A smooth lantern hides the last floors at the northwest corner.
    y = 31.45-14.5
    plan = [(-23.5, y), (-14.5, y), (-14.5, edge(-14.5, 36.1)+.2), (-23.5, 31.4)]
    m.prism(plan, SHAFT, TOP, glass("86adb9"), cap="c5c9c5", bottom=True)
    for k, w in enumerate(m.walls(plan)):
        for j in range(1, 6):
            w.panel(w.length/2, SHAFT+j*4.19-.12, w.length, .24, "9db0b8", .06)
        w.panel(w.length/2, TOP-.35, w.length, .35, BONE, .08)
        if k == 3:
            w.panel(w.length/2, SHAFT, w.length, .3, BONE, .08)
            rooms(m, w, [SHAFT+j*4.19 for j in range(6)], "crown", 9)
        if m.detail:
            for i in range(1, round(w.length/1.6)):
                w.panel(w.length*i/round(w.length/1.6), SHAFT, .08, TOP-SHAFT-.35,
                        "8ca1aa", .05)
    # The set-back screen traces both curves around an open plant court.
    outer = [(x, edge(x, 12.4)+1.9) for x in (-14.5, -4.6, 4.6, 13.6, 22.6)]
    outer += [(x, edge(x, 36.1)-1.9) for x in (22.6, 13.6, 4.6, -4.6, -14.5)]
    inner = [(x*.98+.1, y+(.45 if i < 5 else -.45)) for i, (x, y) in enumerate(outer)]
    m.sides(outer, ROOF, outer, TOP, SHADE)
    m.sides(inner[::-1], ROOF, inner[::-1], TOP, SHADE)
    n = len(outer)
    for i in range(n):
        j = (i+1) % n
        m.quad((*outer[i], TOP), (*outer[j], TOP), (*inner[j], TOP), (*inner[i], TOP), BONE)
    # Plant rooms remain below the screen. Their arrangement is an estimate.
    a = .21
    m.box(-4.5, 23.3, ROOF, 10.5, 8.6, 4.4, "d6d8d5", a, top="eceae3", bottom=False)
    m.box(5.2, 25.6, ROOF, 7.4, 7.2, 3.2, "cccfcc", a, top="e4e3dd", bottom=False)
    if m.detail:
        for i in range(4):
            x, y = 12+2.7*(i % 2), 25.2+4.2*(i//2)
            m.box(x, y, ROOF, 2.1, 3, 1.7, metal("9aa5a8"), a, bottom=False)
            m.column(x, y, ROOF+1.7, .78, .16, "4d5b62", 10)
        for i in range(3):
            m.column(-7.6+2.8*i, 22.7+.6*i, ROOF+4.4, .8, .3, "7f8b90", 10)
    for x, y in ((-22.4, 29.8), (-19.3, 30.6)):
        m.box(x, y, TOP, .22, .22, 2.4, STEEL)
        m.light(x, y, TOP+2.5, .7, "ff866e", True)


def podium(m):
    pane, dark = glass("789fa9"), glass("34505d")
    plan = [(-24.4, -41.5), (23.7, -39), (24.1, 16), (24.1, 24), (-24.4, 24)]
    core = [(-20.5, -37.5), (22.6, -36.7), (23, 22), (-20.5, 22)]
    m.prism(core, -4, 4.8, dark, cap=False)
    m.prism(plan, 4.8, DECK, BONE, cap=pavers("d8cfbf"), bottom=True)
    south, east, _, _, west = m.walls(plan)
    # Creek front: balcony bays alternate with broad glass between tall piers.
    n, kinds = west.length, "bbgbgbgb"
    step = n/len(kinds)
    levels = [4.8+3.2*j for j in range(7)]
    west.panel(n/2, 4.8, n, 19.2, pane, .05)
    west.panel(n/2, 24, n, 2.5, dark, .05)
    for z in levels[1:]:
        west.panel(n/2, z-.2, n, .4, SLAB, .12)
    for i, kind in enumerate(kinds):
        s = step*(i+.5)
        for j, z in enumerate(levels[:-1]):
            for q in (-.25, .25):
                seed = crc32(f"creek/{i}/{j}/{q}".encode()) % 100
                if seed < 16:
                    west.panel(s+q*step*.8, z+.4, step*.36, 2.3, warm("7a8d8e"), .09)
        if kind == "b":
            balconies(m, west, s, step-1.7, levels[1:-1], 1.7)
        elif m.detail:
            for q in (-.25, 0, .25):
                west.panel(s+q*step, 4.8, .11, 19.2, STEEL, .1)
    for i in range(len(kinds)+1):
        s = min(n-.6, max(.6, i*step))
        west.box(s, -4.5, 1.2, 1.5, 28.5, BONE, .3)
        if 0 < i < len(kinds):
            west.box(s, 24, .5, .5, 2.6, BONE, .7)
    west.box(n/2, 23.85, n, 1.3, .3, SLAB, .6)
    west.box(n/2, 26.5, n+.3, 2.1, .7, BONE, .75)
    west.panel(n/2, 24.15, n, 1, glass("a4bec6"), 1.2)
    west.panel(n/2, DECK, n, 1.05, glass("a4bec6"), 1.6)
    # Smooth concrete garage walls carry only broad casting joints.
    for w in (south, east):
        w.panel(w.length/2, DECK-.5, w.length, .5, "eeeae1", .1)
        if m.detail:
            for z in (11.2, 17.6, 24):
                w.panel(w.length/2, z, w.length, .1, SHADE, .04)
            for i in range(1, round(w.length/8)):
                w.panel(w.length*i/round(w.length/8), 4.8, .1, 21.8, SHADE, .04)
    for w in (south, east):
        count = round(w.length/8)
        for i in range(count+1):
            w.box(min(w.length-.6, max(.6, w.length*i/count)), -4.5, 1.2, 1.2, 9.3, BONE, -.6)


def pergola(m, x, y, w, d, posts=True):
    z = DECK+3
    m.box(x, y, z, w, d, .22, STEEL, top=WOOD)
    if not m.detail:
        return
    for i in range(1, round(d/2.4)):
        m.box(x, y-d/2+d*i/round(d/2.4), z+.22, w, .12, .1, STEEL, bottom=False)
    for i in range(1, round(w/2.4)):
        m.box(x-w/2+w*i/round(w/2.4), y, z+.22, .12, d, .1, STEEL, bottom=False)
    if posts:
        for a in (-1, 1):
            for b in (-1, 1):
                m.box(x+a*(w/2-.25), y+b*(d/2-.25), DECK, .24, .24, 3, STEEL)


def pool(m, x, y, w, d):
    m.box(x, y, DECK, w+.9, d+.9, .16, "eee9dc", bottom=False)
    m.box(x, y, DECK+.16, w, d, .04, water("3f9fb8"), bottom=False)


def garden(m):
    # Two-level clubhouse with a concave glass front and deep pale brim.
    hall = [(9.6, -38), (22.8, -37.6), (23.2, 17), (8.2, 14.6), (11, 2), (12, -11), (11.2, -25)]
    brim = [(7.4, -39.4), (23.6, -38.9), (24, 17.2), (6.4, 14.6), (9.2, 2), (10.2, -11), (9.4, -25)]
    m.prism(hall, DECK, 30.7, glass("405c66"), cap=False)
    m.prism(brim, 30.7, 31.4, BONE, bottom=True)
    m.prism(hall, 31.4, 34.5, glass("5a8491"), cap=False)
    m.prism(brim, 34.5, 35.3, BONE, cap="efede6", bottom=True)
    faces = m.walls(hall)
    for k in (0, 3, 4, 5, 6):
        w = faces[k]
        count = max(1, round(w.length/3.2))
        for i in range(count):
            if crc32(f"club/{k}/{i}".encode()) % 100 < 45:
                w.panel(w.length*(i+.5)/count, 31.5, w.length/count*.86, 2.9,
                        warm("8b9a94"), .04)
            if m.detail:
                w.panel(w.length*i/count, 31.4, .12, 3.1, STEEL, .07)
    w = faces[1]
    w.panel(w.length/2, DECK, w.length, 7.3, BONE, .06)
    if m.detail:
        for x, y in ((17, -26), (18, -8), (16.5, 5)):
            m.box(x, y, 35.3, 1.5, 1.5, .7, metal("aab1b1"), bottom=False)
    # Long pool, spa and shade structures beside the hall.
    pool(m, 2, -14.5, 4.2, 25)
    pool(m, 2, -32, 4, 3.6)
    for i in range(5):
        pergola(m, 7.7, -26+6.1*i, 3.2, 4.7)
    # Lawn between the large dining canopy and the timber fire terrace.
    m.box(-13.4, -12.5, DECK, 11.4, 14.4, .18, "e8e2d5", top="789d56", bottom=False)
    for i in range(3):
        m.box(-7-.65*i, -12.5, DECK, .65, 14.4, .75-.2*i, "e8e2d5", bottom=False)
    m.box(-13.5, .4, DECK, 11.6, 9.4, .22, "b98b66", bottom=False)
    pergola(m, -13.5, .4, 11, 8.8)
    m.box(-15.2, -31.5, DECK, 14.6, 13.6, .2, "b98b66", bottom=False)
    pergola(m, -11, -31.5, 4.4, 13)
    beds = [(-4.4, -13, 1.2, 17), (-13.4, -22, 9.5, 1.3), (-3.8, -35.8, 1.6, 6),
            (2, -37.4, 7, 1.3), (-21.6, .4, 1.3, 7)]
    for x, y, w, d in beds:
        m.box(x, y, DECK, w, d, .55, "b9b2a4", top=turf("708b50"), bottom=False)
    for x, y, h, kind in ((-3.8, -34, 5.2, "oak"), (-3.8, -37.4, 4.6, "oak"),
                          (-1, -37.4, 5, "palm"), (2, -37.4, 5.6, "palm"),
                          (5, -37.4, 5, "palm"), (-4.4, -20, 4, "oak")):
        m.tree(x, y, DECK+.5, h, kind)
    if m.detail:
        for i in range(12):
            y = -25.8+2.05*i
            for x, side in ((-1.6, -1), (5.35, 1)):
                m.box(x, y, DECK+.3, 1.9, .72, .14, "f3eee1")
                m.box(x+side*.75, y, DECK+.44, .5, .72, .36, "f8f3e6", bottom=False)
        for y in (-35, -28.5):
            m.box(-18.4, y, DECK+.2, 1.3, 1.3, .45, "574a43", bottom=False)
    for x, y in ((-13.5, .4), (-15.2, -31.5), (2, -14.5)):
        m.light(x, y, DECK+.7, 7, "ffcb8f")


def entrance(m):
    # A glass lobby projects north. Broad steps descend to the creek trail.
    y = 38.1
    plan = [(-15, 31), (1, 34), (1, y+2.2), (-15, y-.6)]
    m.prism(plan, .5, 7, glass("567f8c"), cap=False)
    m.prism(plan, -4, .5, ashlar("b9b0a2"), cap=False)
    m.prism(scale(plan, 1.09, -7, 35.8), 7, 7.7, BONE, cap="d3cdc1", bottom=True)
    face = m.walls(plan)[2]
    count = 6
    for i in range(count):
        if i in (1, 2, 4):
            face.panel(face.length*(i+.5)/count, .8, 2.3, 5.8, warm("8d9b95"), .04)
        if m.detail:
            face.panel(face.length*i/count, .5, .14, 6.5, STEEL, .08)
    for i in range(12 if m.detail else 4):
        k = 1 if m.detail else 3
        m.box(-15.25-.5*k*(i+.5), 34.6, -4, .5*k, 5.4, 4.5-.3*k*i, "cfc8bb", bottom=False)


def build(m):
    with m.drape():
        m.cap([(-27, -43.5), (26, -41.5), (27, 45), (-6, 42.5), (-24, 38.5), (-27, 30)],
              .14, pavers("c9c3b9"))
    podium(m)
    tower(m)
    crown(m)
    garden(m)
    entrance(m)
    for x, y in ((-26, -30), (-26, -12), (-26, 6), (-20, 39), (6, 42), (25.5, -10)):
        m.light(x, y, 3.4, 8, "ffd9a6")
