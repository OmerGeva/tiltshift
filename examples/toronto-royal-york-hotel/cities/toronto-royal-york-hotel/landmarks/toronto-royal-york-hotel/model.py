"""Royal York Hotel. Front Street is on the negative Y side.

Plan coordinates come from the City of Toronto massing survey. Levels are
estimates from public storey counts and the published 124 m height.
"""
from zlib import crc32
from art import ashlar, glass, lit, metal, standing_seam, warm

PLACE = dict(
    name="Fairmont Royal York",
    at=[-79.38154126, 43.64589845],
    angle=16.36,
    group="attraction",
    view=[-4, -4, 46, 17.48, 60, 38],
    replace=[[-72.3, -29.6, 72.3, 29.6]],
    lot=dict(ground=[-73.4, -30.8, 73.4, 30.7], surface="plaza"),
)

STONE = ashlar("d3c6ab")
BASE = ashlar("cbbda2")
TRIM = "ddd2ba"
SHADE = "a59a84"
STRIP = "918a7b"  # stone and dark glass averaged, for the distant version
GRAVEL = "a69c8f"
COPPER = "79b09d"
SEAM = standing_seam("70ab98")
PANE = glass("34404a")
# Dark by day. The shader supplies the same warm glow after sunset.
LAMPS = [warm("5f5a52"), warm("6d6354"), warm("4f5358")]

PODIUM = 20.5
FLOOR = 3.3
FIRST = 21.9
WING, WING_MID = 62.8, 65.8
EAST, EAST_MID = 66.2, 69.4
SHOULDER = 86.0
TOWER = 95.4
EAVES = 102.0
RIDGE = 115.8
TOP = 124.0


def chance(*key):
    return crc32(repr(key).encode()) % 1000 / 1000


def room(*key):
    """The same rooms are lit at both detail levels."""
    if chance(*key) < 0.23:
        return LAMPS[crc32(repr(key).encode()) // 1000 % 3]


def mass(m, x0, y0, x1, y1, top, base=0, tint=STONE, roof=GRAVEL, rim=TRIM, wall=0.95):
    """A block with a real parapet up close and a flat lid in the distance."""
    x, y, w, d = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
    if not m.detail or not wall:
        m.box(x, y, base, w, d, top-base, tint, top=roof, bottom=False)
        return
    m.box(x, y, base, w, d, top-base, tint, top=False, bottom=False)
    m.cap([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], top-wall, roof)
    t = 0.5
    outer = [(x0-.15, y0-.15), (x1+.15, y0-.15), (x1+.15, y1+.15), (x0-.15, y1+.15)]
    inner = [(x0+t, y0+t), (x1-t, y0+t), (x1-t, y1-t), (x0+t, y1-t)]
    m.sides(outer, top-.45, outer, top, rim)
    if wall < 1:  # small corbels below the coping
        for side in m.walls([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]):
            n = round(side.length/1.5)
            for i in range(n):
                side.panel((i+.5)*side.length/n, top-.95, .6, .5, SHADE, .07)
    for i in range(4):
        j = (i+1) % 4
        m.quad((*outer[i], top), (*outer[j], top), (*inner[j], top), (*inner[i], top), rim)
        m.quad((*inner[j], top-wall), (*inner[i], top-wall), (*inner[i], top), (*inner[j], top), tint)


def rows(m, name, a, b, z, count, bays, skip=(), width=1.45, height=1.95, pitch=FLOOR):
    """Punched hotel windows. `skip` lists (bay, first row, last row)."""
    w = m.wall(a, b)
    step = w.length/bays
    for i in range(bays):
        s = (i+.5)*step
        gone = {r for bay, lo, hi in skip if bay == i for r in range(lo, hi+1)}
        if not m.detail:
            run = None
            for r in range(count+1):
                here = r < count and r not in gone
                if here and run is None:
                    run = r
                if not here and run is not None:
                    w.panel(s, z+run*pitch, width, (r-1-run)*pitch+height, STRIP, .06)
                    run = None
        for r in range(count):
            if r in gone:
                continue
            light = room(name, i, r)
            if m.detail or light:
                w.panel(s, z+r*pitch, width, height, light or PANE, .06 if m.detail else .16)
            if m.detail:
                w.panel(s, z+r*pitch-.24, width+.36, .24, TRIM, .12)
    return w


def tall(m, w, s, z, height, width=2.7, key=0, floors=4):
    """A stone arch around paired lights, several storeys high."""
    n = 8 if m.detail else 3
    w.arch(s, z-.35, width+.9, height+.8, TRIM, .10, n)
    w.arch(s, z, width, height, PANE if m.detail else "5d6063", .18, n)
    if m.detail:
        w.panel(s, z, .26, height-.5, TRIM, .27)
        for r in range(1, floors):
            w.panel(s, z+r*(height-1)/floors, width, .55, SHADE, .24)
    for r in range(floors):
        light = room("tall", key, r)
        if light:
            w.panel(s-width*.25+(r % 2)*width*.5, z+r*(height-1)/floors+.7, width*.32, 1.5, light, .30)


def belt(m, a, b, z, h=.5, out=.45, tint=TRIM):
    w = m.wall(a, b)
    w.box(w.length/2, z, w.length+out, out, h, tint, out/2)


def pavilion(m, name, a, b, z, count):
    """Three-bay wing end with one high arch under the top storey."""
    top = count-2
    w = rows(m, name, a, b, z, count, 3, [(1, top-3, top)])
    tall(m, w, w.length/2, z+(top-3)*FLOOR, 4*FLOOR-1.0, key=name)
    belt(m, a, b, z+(top-3)*FLOOR-.95, .4, .35)
    return w


def long_side(m, name, a, b, c, d, z, count):
    """A 59 m side in three parts: end, nine-bay centre, end."""
    pavilion(m, name+"0", a, b, z, count)
    pavilion(m, name+"2", c, d, z, count)
    top = count-2
    w = rows(m, name+"1", b, c, z, count, 9, [(i, top-3, top) for i in (2, 4, 6)])
    for i in (2, 4, 6):
        tall(m, w, (i+.5)*w.length/9, z+(top-3)*FLOOR, 4*FLOOR-1.0, key=name+str(i))
    belt(m, b, c, z+(top-3)*FLOOR-.95, .4, .35)
    if m.detail:  # blind attic panels
        for i in range(9):
            w.panel((i+.5)*w.length/9, z+count*FLOOR+.7, 2.3, 1.25, SHADE, .06)


def cornice(m, x0, y0, x1, y1, z, h=.75, out=.5, tint=TRIM):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0+2*out, y1-y0+2*out, h, tint)


def wings(m):
    # York Street wing. Its base steps out 1.9 m.
    mass(m, -72.2, -29.2, -70.3, 29.2, PODIUM, tint=BASE, wall=0)
    for x0, x1, low, high, count, rim in (
        (-70.3, -50.8, WING, WING_MID, 12, TRIM),
        (9.0, 28.4, WING, WING_MID, 12, TRIM),
        (52.4, 72.3, EAST, EAST_MID, 13, COPPER),
    ):
        mass(m, x0, -29.6, x1, -17.8, low, rim=rim)
        mass(m, x0, 17.8, x1, 29.6, low, rim=rim)
        mass(m, x0, -17.8, x1, 17.8, high, rim=rim)
        key = f"w{x0}"
        pavilion(m, key+"s", (x0, -29.6), (x1, -29.6), FIRST, count)
        pavilion(m, key+"n", (x1, 29.6), (x0, 29.6), FIRST, count)
        if x0 != 52.4:
            rows(m, key+"e", (x1, -29.0), (x1, -11.1), FIRST, count, 5)
            rows(m, key+"f", (x1, 5.6), (x1, 29.6), FIRST, count, 6)
        if x0 != -70.3:
            rows(m, key+"a", (x0, -11.1), (x0, -29.0), FIRST, count, 5)
            rows(m, key+"b", (x0, 29.6), (x0, 5.6), FIRST, count, 6)
    long_side(m, "york", (-70.3, 29.6), (-70.3, 17.8), (-70.3, -17.8), (-70.3, -29.6), FIRST, 12)
    long_side(m, "bay", (72.3, -29.6), (72.3, -17.8), (72.3, 17.8), (72.3, 29.6), FIRST, 13)
    # The 1950s link carries the roof garden.
    mass(m, 28.4, -11.1, 52.4, 5.6, EAST_MID, rim=COPPER)
    rows(m, "link-s", (28.4, -11.1), (52.4, -11.1), FIRST, 14, 6)
    rows(m, "link-n", (52.4, 5.6), (28.4, 5.6), FIRST, 14, 6)


def tower(m):
    for name, x0, x1 in (("west", -50.8, -35.7), ("east", -4.9, 9.0)):
        mass(m, x0, -11.1, x1, 5.6, SHOULDER)
        w = rows(m, name+"s", (x0, -11.1), (x1, -11.1), FIRST, 19, 3, [(1, 15, 17)])
        tall(m, w, w.length/2, FIRST+15*FLOOR, 3*FLOOR-.8, 2.3, name, 3)
        belt(m, (x0, -11.1), (x1, -11.1), FIRST+15*FLOOR-.95, .4, .35)
        rows(m, name+"n", (x1, 5.6), (x0, 5.6), FIRST, 19, 3)
        side = ((x0, 5.6), (x0, -11.1)) if name == "west" else ((x1, -11.1), (x1, 5.6))
        # Only the storeys above the wing roofs are exposed.
        w = rows(m, name+"o", *side, FIRST+14*FLOOR, 5, 3, [(1, 1, 3)])
        tall(m, w, w.length/2, FIRST+15*FLOOR, 3*FLOOR-.8, 2.3, name+"o", 3)

    # North wing behind the tower.
    mass(m, -29.4, 7.3, -11.1, 29.6, SHOULDER)
    rows(m, "rear-n", (-11.1, 29.6), (-29.4, 29.6), FIRST, 19, 5)
    rows(m, "rear-w", (-29.4, 29.6), (-29.4, 7.3), FIRST, 19, 6)
    rows(m, "rear-e", (-11.1, 7.3), (-11.1, 29.6), FIRST, 19, 6)

    # Main shaft and its crown.
    x0, x1, y0, y1 = -35.7, -4.9, -12.8, 7.3
    mass(m, x0, y0, x1, y1, TOWER, roof="8c968c", rim=TRIM)
    w = rows(m, "main", (x0, y0), (x1, y0), FIRST, 17, 8)
    step = w.length/8
    belt(m, (x0, y0), (x1, y0), FIRST+17*FLOOR-.7, .5, .5)
    belt(m, (x0, y0), (x1, y0), FIRST+4*FLOOR-.85, .35, .35)
    for i in range(1, 7):
        tall(m, w, (i+.5)*step, 79.0, 8.0, 2.5, f"crown{i}", 2)
        w.arch((i+.5)*step, 88.5, 1.1, 2.1, room("attic", i) or PANE, .08, 6 if m.detail else 3)
    for i in (0, 7):
        for r in range(2):
            w.panel((i+.5)*step, 79.4+r*FLOOR, 1.4, 1.95, room("edge", i, r) or PANE, .08)
    # Copper balcony on the fifth bedroom floor.
    if m.detail:
        w.box(w.length/2, FIRST+5*FLOOR-.5, step*6, .8, .22, TRIM, .4)
    w.box(w.length/2, FIRST+5*FLOOR-.28, step*6, .1, .75, COPPER, .75)
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    cornice(m, x0, y0, x1, y1, 91.3, .45, .4)
    for wall in m.walls(ring):
        n = round(wall.length/1.75)
        if m.detail:
            for i in range(n):
                wall.arch((i+.5)*wall.length/n, 92.2, .95, 1.75, "837a69", .07, 4)
        else:
            wall.panel(wall.length/2, 92.2, wall.length-1.4, 1.65, "b0a58f", .07)
    for x, y in ring:
        m.box(x, y, 90.0, 1.5, 1.5, 6.9, TRIM, bottom=False)
        m.column(x, y, 96.9, .95, 1.9, TRIM, 4, upper=0, phase=.7854)

    # Lantern stage, set back on every side.
    x0, x1, y0, y1 = -32.6, -7.9, -9.8, 4.3
    m.box(-20.25, -2.75, TOWER-1, 24.7, 14.1, EAVES-TOWER+1, STONE, top=False, bottom=False)
    for k, wall in enumerate(m.walls([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])):
        n = 7 if k % 2 == 0 else 4
        for i in range(n):
            wall.arch((i+.5)*wall.length/n, 96.4, 1.5, 4.3,
                      room("lantern", k, i) or PANE, .07, 6 if m.detail else 3)
    cornice(m, x0, y0, x1, y1, EAVES-.45, .5, .45, COPPER)
    # A steep hip, slightly flared at the eaves.
    def hip(e, z):
        return [(x0-.4+e, y0-.4+e*.86), (x1+.4-e, y0-.4+e*.86),
                (x1+.4-e, y1+.4-e*.86), (x0-.4+e, y1+.4-e*.86)], z
    levels = [hip(0, EAVES+.05), hip(2.1, EAVES+3), hip(7.1, RIDGE)]
    for (a, za), (b, zb) in zip(levels, levels[1:]):
        m.sides(a, za, b, zb, SEAM)
    m.cap(levels[-1][0], RIDGE, COPPER)
    if m.detail:
        m.edge(levels[-1][0], RIDGE+.55, .07, COPPER, 3)
    # Corner turrets and dormers.
    for x in (x0, x1):
        for y in (y0, y1):
            sides = 8 if m.detail else 4
            m.column(x, y, 97, 1.15, 6.2, STONE, sides, cap=False)
            m.column(x, y, 103.2, 1.35, 3.6, COPPER, sides, upper=0)
    def dormer(x, y, dx, dy, z=EAVES+2.6):
        # dx, dy point out of the roof.
        u, v = -dy, dx
        def at(s, out, h):
            return (x+u*s+dx*out, y+v*s+dy*out, z+h)
        half, back = .95, -2.8
        m.quad(at(-half, 0, 0), at(half, 0, 0), at(half, 0, 1.7), at(-half, 0, 1.7), "5e6f69")
        m.tri(at(-half, 0, 1.7), at(half, 0, 1.7), at(0, 0, 3.3), COPPER)
        for s in (-half, half):
            p = [at(s, 0, 0), at(s, back, 0), at(s, back, 1.7), at(s, 0, 1.7)]
            m.quad(*(p[::-1] if s < 0 else p), COPPER)
        m.quad(at(half, 0, 1.7), at(half, back, 1.7), at(0, back, 3.3), at(0, 0, 3.3), COPPER)
        m.quad(at(-half, back, 1.7), at(-half, 0, 1.7), at(0, 0, 3.3), at(0, back, 3.3), COPPER)
    for x in (-26.4, -14.1):
        dormer(x, y0+1.1, 0, -1)
        dormer(x, y1-1.1, 0, 1)
    dormer(x0+1.3, -2.75, -1, 0)
    dormer(x1-1.3, -2.75, 1, 0)

    # Lift house with a copper gable, north of the lantern.
    m.box(-20.3, 7.9, SHOULDER-1, 12.2, 6.2, 13.2, STONE, top=False, bottom=False)
    a, b, c, d, mid = -26.6, -14.0, 4.7, 11.2, 7.95
    m.quad((a, c, 98.1), (b, c, 98.1), (b, mid, 101.6), (a, mid, 101.6), COPPER)
    m.quad((a, mid, 101.6), (b, mid, 101.6), (b, d, 98.1), (a, d, 98.1), COPPER)
    m.tri((a, d, 98.1), (a, c, 98.1), (a, mid, 101.6), STONE)
    m.tri((b, c, 98.1), (b, d, 98.1), (b, mid, 101.6), STONE)

    # Stone chimney, the highest point.
    m.box(-20.25, -2.75, RIDGE-4, 3.1, 3.1, TOP-RIDGE+3.2, STONE, bottom=False, top=False)
    m.box(-20.25, -2.75, TOP-3.1, 3.5, 3.5, .35, TRIM)
    m.box(-20.25, -2.75, TOP-.8, 3.6, 3.6, .8, TRIM)
    if m.detail:
        for wall in m.walls([(-21.8, -4.3), (-18.7, -4.3), (-18.7, -1.2), (-21.8, -1.2)]):
            for s in (.8, 1.55, 2.3):
                wall.panel(s, RIDGE+.4, .32, 4.3, SHADE, .05)
        for x in (-20.95, -19.55):
            m.column(x, -2.75, TOP-.02, .5, .02, "4a4540", 8)

    # The rooftop sign keeps its steel frame and a blank panel, no lettering.
    y = -12.0
    m.box(-20.3, y, 97.2, 22.6, .16, 2.7, "e5e3dc")
    posts = 9 if m.detail else 4
    r = .11 if m.detail else .16
    for i in range(posts):
        x = -31.6+22.6*i/(posts-1)
        m.beam((x, y+.2, TOWER-.9), (x, y+.2, 106.2), r, "d9d7cf", 3)
        if m.detail:
            m.beam((x, y+.2, 103), (x, y0+.1, 98.5), .07, "b9b8b1", 3)
    for z in (100.9, 103.5, 106.2) if m.detail else (103.5, 106.2):
        m.beam((-31.6, y+.2, z), (-9.0, y+.2, z), r, "d9d7cf", 3)


def podium(m):
    # Front ranges and rear courts.
    mass(m, -50.8, -29.0, -40.3, -11.1, PODIUM, tint=BASE)
    mass(m, -1.5, -29.0, 9.0, -11.1, PODIUM, tint=BASE)
    mass(m, -40.3, -29.4, -1.5, -11.1, 23.0, tint=BASE, wall=2.5)
    mass(m, 28.4, -28.8, 52.4, -11.1, PODIUM, tint=BASE, rim=COPPER)
    mass(m, -50.8, 5.6, -29.4, 29.5, 17.5, tint=BASE)
    mass(m, -11.1, 5.6, 9.0, 29.5, 17.5, tint=BASE)
    mass(m, 28.4, 5.6, 52.4, 29.5, 17.5, tint=BASE, rim=COPPER)
    # One cornice line ties the street fronts together.
    for a, b in (((-72.2, -29.6), (-50.8, -29.6)), ((-50.8, -29.0), (-40.3, -29.0)),
                 ((-1.5, -29.0), (9, -29.0)), ((9, -29.6), (28.4, -29.6)),
                 ((28.4, -28.8), (52.4, -28.8)), ((52.4, -29.6), (72.3, -29.6)),
                 ((-72.2, 29.2), (-72.2, -29.2)), ((72.3, -29.6), (72.3, 29.6))):
        belt(m, a, b, PODIUM-1.0, .75, .7)
    # Ballroom loggia. Eight broad arches with paired lights.
    w = m.wall((-40.3, -29.4), (-1.5, -29.4))
    step = w.length/8
    w.box(w.length/2, 10.2, w.length, .9, .9, TRIM, .45)
    w.box(w.length/2, 19.6, w.length+.3, .7, .55, TRIM, .35)
    for i in range(8):
        s = (i+.5)*step
        w.arch(s, 11.1, 4.35, 7.7, TRIM, .07, 10 if m.detail else 5)
        for k in (-1, 1):
            light = warm("6a5f50") if chance("ball", i) < .5 else PANE
            w.arch(s+k*.98, 11.2, 1.45, 5.7, light, .14, 6 if m.detail else 3)
            if m.detail:
                for z in (12.7, 14.2):
                    w.panel(s+k*.98, z, 1.45, .11, "4b4a45", .19)
        if m.detail:
            w.panel(s, 21.0, 3.3, 1.2, SHADE, .06)
    if m.detail:
        for i in range(9):
            m.column(*w.xy(max(.3, min(w.length-.3, i*step)), .28), 11.1, .25, 5.6, TRIM, 6, cap=False)
    for r, z in enumerate((4.6, 7.6)):
        for i in range(8):
            if r or i in (0, 6, 7):
                w.panel((i+.5)*step, z, 1.75, 2.2, room("entry", r, i) or PANE, .07)

    def base(name, a, b, bays, floors=((1.0, 2.9), (5.4, 3.0), (10.6, 2.3), (14.5, 2.0)), arch=None):
        w = m.wall(a, b)
        for i in range(bays):
            s = (i+.5)*w.length/bays
            for r, (z, h) in enumerate(floors):
                if arch is not None and i in arch and r > 1:
                    if r == 2:
                        w.arch(s, 10.3, 3.0, 6.9, TRIM, .07, 8 if m.detail else 4)
                        w.arch(s, 10.7, 2.2, 6.0, room(name, i, "a") or PANE, .14, 8 if m.detail else 4)
                        w.box(s, 9.6, 3.4, .9, .7, TRIM, .45)
                        if m.detail:
                            w.panel(s, 10.7, .2, 5.6, TRIM, .19)
                    continue
                w.panel(s, z, 1.6 if r else 2.1, h, room(name, i, r) or PANE, .07)
        return w
    base("p1", (-72.2, -29.6), (-50.8, -29.6), 3, arch=(1,))
    base("p2", (-50.8, -29.0), (-40.3, -29.0), 3)
    base("p3", (-1.5, -29.0), (9.0, -29.0), 3)
    base("p4", (9.0, -29.6), (28.4, -29.6), 3, arch=(1,))
    base("p5", (28.4, -28.8), (52.4, -28.8), 6)
    base("p6", (52.4, -29.6), (72.3, -29.6), 3, arch=(1,))
    base("york", (-72.2, 29.2), (-72.2, -29.2), 15, arch=(1, 4, 5, 6, 7, 8, 9, 10, 13))
    base("east", (72.3, -29.6), (72.3, 29.6), 15, arch=(1, 5, 7, 9, 13))
    for k, (x0, x1, n) in enumerate(((-70.3, -50.8, 4), (-50.8, -29.4, 5), (-29.4, -11.1, 4),
                                     (-11.1, 9, 5), (9, 28.4, 4), (28.4, 52.4, 6), (52.4, 72.3, 4))):
        y = 29.6 if k % 2 == 0 else 29.5
        base(f"lane{k}", (x1, y), (x0, y), n, ((5.4, 2.4), (9.6, 2.0), (13.6, 2.0)))

    # Entrance canopy with its rows of small bulbs.
    x, y, width = -20.9, -31.2, 19.0
    m.box(x, y, 4.15, width, 3.6, .55, "6d6556")
    m.box(x, y, 4.09, width-.6, 3.0, .05, lit("ffc779"))
    m.box(x, -29.46, 0, width-1, .12, 4.0, "a98a5c")
    for i, dx in enumerate((-6.2, 0, 6.2)):
        m.box(x+dx, -29.56, .15, 3.4 if i != 1 else 5.6, .1, 3.0, warm("86714f"))
        if m.detail:
            for k in range(1, 4):
                m.box(x+dx-(1.7 if i != 1 else 2.8)+k*(.85 if i != 1 else 1.4), -29.64, .15, .1, .06, 3.0, "4b4336")
    for dx in (-6, 0, 6):
        m.light(x+dx, y-.4, 3.9, 6, "ffc67c")
    # Five flags lean over the canopy. No emblems.
    for i, tint in enumerate(("b5202c", "3d4c7f", "c8242f", "34477d", "eeeeea")):
        fx = x-8.4+i*4.2
        if m.detail:
            m.beam((fx, -29.5, 5.2), (fx, -32.4, 10.4), .06, "d8d4c8", 3)
        a, b = (fx, -31.0, 7.9), (fx, -32.4, 10.4)
        m.quad(a, (fx+.5, -31.1, 5.5), (fx+.7, -32.5, 7.6), b, tint)
        m.quad(b, (fx+.7, -32.5, 7.6), (fx+.5, -31.1, 5.5), a, tint)


def rooftops(m):
    # Terrace flagstaff on the front range.
    m.beam((-20.9, -25.2, PODIUM), (-20.9, -25.2, 38.5), .13, "eeece4", 5)
    for i, tint in enumerate(("c5232e", "f1efe8", "c5232e")):
        x = -20.8+(0, 1.05, 3.05)[i]
        wide = (1.05, 2.0, 1.05)[i]
        m.box(x+wide/2, -25.2, 35.9, wide, .06, 2.1, tint)
    # Lift overruns on the two older wings.
    for x in (-60.6, 18.7):
        m.box(x, 25.4, WING-1, 4.0, 2.7, 3.2, COPPER, bottom=False)
    # Air handling on the shoulders and the north wing.
    for x, y, w, d in ((-38.2, -4.5, 2.4, 9.2), (3.2, -2.6, 2.6, 8.6), (-19.2, 19.0, 8.6, 2.6)):
        m.box(x, y, SHOULDER-1, w, d, 2.7, metal("c9cdcb"), bottom=False)
        if m.detail:
            for i in range(1, 5):
                f = i/5-.5
                along = (x, y+f*d) if d > w else (x+f*w, y)
                m.box(*along, SHOULDER+1.7, w+.1 if d > w else .12, .12 if d > w else d+.1, .1, "9fa5a4")
    for x, y in ((-42.5, -9), (-2.5, 2.9)):
        m.box(x, y, SHOULDER-1, 3.2, 1.2, 1.5, "d4d2ca", bottom=False)
    for x, y in ((-52.8, -5), (11.4, 0)):
        m.box(x, y, WING_MID-1, 2.4, 2.4, 1.8, SHADE, bottom=False)
    # Plant room on the 1950s wing.
    m.box(58.6, -.5, EAST_MID-1, 15.2, 12.2, 4.7, STONE, top=GRAVEL, bottom=False)
    m.box(57.4, -8.0, EAST_MID-1, 3.6, 2.9, 3.4, STONE, top=GRAVEL, bottom=False)
    # Six fans in the cooling tower.
    m.box(62.4, 11.8, EAST_MID-1, 14.8, 9.2, 4.1, "b7b6ae", bottom=False)
    for i in range(3):
        for j in (-1, 1):
            x, y = 57.8+4.6*i, 11.8+2.15*j
            m.column(x, y, EAST_MID+3.12, 1.85, .35, "8d918f", 12 if m.detail else 4, cap="444a4b")
            if m.detail:
                for a in (0, 1.0472, 2.0944):
                    m.box(x, y, EAST_MID+3.5, 3.4, .32, .05, "aab0ae", a)
    # Kitchen garden and paved terrace on the link roof.
    z = EAST_MID-.95 if m.detail else EAST_MID
    for i in range(3):
        for j in range(4):
            x, y = 31.6+3.0*i, -7.6+3.3*j
            if m.detail:
                m.box(x, y, z, 2.2, 2.4, .5, "76583e", top="64804a", bottom=False)
            elif j == 0:
                m.box(x, -2.65, z, 2.2, 12.3, .3, "6d7d4e", bottom=False)
    if m.detail:
        for i in range(5):
            for j in range(8):
                if (i+j) % 2:
                    m.box(41.6+1.3*i, -6.4+1.3*j, z, 1.3, 1.3, .05, "d9d4c8", bottom=False)
    for x, y in ((69.3, -14.4), (55.2, -14.6), (69.6, 1.5)):
        m.box(x, y, EAST_MID-1, 1.6, 1.6, 2.2, COPPER, bottom=False)


def build(m):
    podium(m)
    wings(m)
    tower(m)
    rooftops(m)
