"""Lafayette Tower. Three clear glass blocks split by recesses that step aside."""
from math import cos, hypot, sin, tau
from zlib import crc32
from art import edges, glass, metal, silvered, warm

PLACE = dict(
    name='Lafayette Tower',
    at=[-77.0390666, 38.9006006],
    angle=0,
    group='building',
    order=95,
    detail=62,
    replace=[[0, 0, 4, 4]],
    view=[1, 0, 17.5, 18.35, 58, 38],
)

FIRST, RISE, ROOF = 4.6, 3.48, 39.4
pane = silvered("84a3b0")
dark = glass("36505e")
mullion = "7e9baa"
bar = metal("2b363d")
soffit = "3c474c"
coping = "cbc6ba"
white = "e3e6e4"
# Rooms are lit one bay at a time. The tints sit close to the glass by day.
rooms = [warm("7898a7"), warm("6b8b9c"), warm("83a0ab")]


def level(i):
    """Elevation of a floor, counted from zero at the pavement."""
    return 0 if i == 0 else FIRST+RISE*(i-1)


def plan(low, high, corner=False):
    """Outline with every recess moved between two offsets from its roof position.

    H Street recesses step east and 17th Street recesses step north. Returns
    the counterclockwise ring and a flag for each edge on an outer face.
    """
    w, s = -16.75, -28.65
    pts = []
    def add(x, y, outer): pts.append((x, y, outer))
    if corner:
        add(w+4, s, True)
    else:
        add(w, s, True)
    a, b = .1+low, 2.75+high
    add(a, s, False); add(a, s+3.05, False); add(b, s+3.05, False); add(b, s, True)
    add(19.75, s, True); add(19.9, -5.72, True); add(7.8, 31.75, True)
    add(-3.02, 31.5, False); add(-3.02, 34.36, True); add(-13.48, 34.25, False)
    add(-13.48, 30.67, False); add(w, 30.67, True)
    for y in (11.2, -11.7):
        add(w, y+2.85+high, False); add(w+2.9, y+2.85+high, False)
        add(w+2.9, y+low, False); add(w, y+low, True)
    if corner:
        add(w, s+4, False); add(w+4, s+4, False)
    return [(x, y) for x, y, _ in pts], [o for *_, o in pts]


def inset(ring, d):
    """Mitred offset toward the inside of a counterclockwise ring."""
    out = []
    for i, (x, y) in enumerate(ring):
        ax, ay = ring[i-1]
        bx, by = ring[(i+1) % len(ring)]
        u, v = (x-ax, y-ay), (bx-x, by-y)
        lu, lv = hypot(*u), hypot(*v)
        p, q = (-u[1]/lu, u[0]/lu), (-v[1]/lv, v[0]/lv)
        k = d/(1+p[0]*q[0]+p[1]*q[1])
        out.append((x+(p[0]+q[0])*k, y+(p[1]+q[1])*k))
    return out


def rim(m, ring, width, z, foot, tint):
    """Flat coping with an inner face down to the roof."""
    inner = inset(ring, width)
    m.cap(ring, z, tint, [inner])
    m.sides(inner[::-1], foot, inner[::-1], z, tint)
    return inner


def tower(m):
    # Floors sharing an outline: the ends keep the roof position, the middle
    # steps aside by one recess, and one wider floor joins the two.
    ranges = [(0, 2, 0, 0, False), (2, 3, 0, 2.85, False), (3, 4, 2.85, 2.85, True),
              (4, 9, 2.85, 2.85, False), (9, 10, 0, 2.85, False), (10, 11, 0, 0, False)]
    for first, last, low, high, corner in ranges:
        ring, outer = plan(low, high, corner)
        z, top = level(first), level(last)
        m.cap(ring, top, "77858a")
        if first:
            m.cap(ring[::-1], z, soffit)
        for i, (wall, face) in enumerate(zip(m.walls(ring), outer)):
            length = wall.length
            foot = z if first else -2.2
            m.quad(wall.pt(0, foot), wall.pt(length, foot), wall.pt(length, top),
                   wall.pt(0, top), pane if face else dark)
            if not face:
                if m.detail:
                    for f in range(max(first, 1), last):
                        wall.panel(length/2, level(f)-.09, length, .18, mullion, .1)
                continue
            n = max(1, round(length/1.52))
            step = length/n
            if m.detail:
                for j in range(n+1):
                    s = min(max(step*j, .05), length-.05)
                    wall.panel(s, max(foot, 0), .12, top-max(foot, 0), mullion, .15)
            for f in range(first, last):
                base, above = level(f), level(f+1)
                if m.detail and f:
                    wall.panel(length/2, base-.05, length, .12, mullion, .2)
                # Occupied rooms run for one to three bays on different floors.
                j = 0
                while j < n:
                    seed = crc32(f"{f}/{i}/{j}/{first}".encode())
                    run = 1+seed//97 % 3
                    if seed % 100 < (26 if f == 0 else 11):
                        for k in range(j, min(n, j+run)):
                            wall.panel(step*(k+.5), base+(.35 if f == 0 else .16),
                                       step-.2, above-base-(1.25 if f == 0 else .88),
                                       rooms[seed % 3], .08)
                        j += run
                    j += 1
                # Dark horizontal blades grip both ends of each glass block.
                if f and length > 8:
                    for s in (1.45, length-1.45):
                        if m.detail:
                            wall.box(s, base-.13, 2.9, .3, .24, bar, .2)
                        else:
                            wall.panel(s, base-.13, 2.9, .24, bar, .2)
            if first == 0:
                wall.panel(length/2, -2.2, length, 2.5, "4d565a", .1)
                wall.panel(length/2, FIRST-.6, length, .42, bar, .1)
    # The open corner on the fourth floor keeps its column and guard rail.
    x, y = -16.75, -28.65
    m.box(x+.17, y+.17, level(3), .3, .3, RISE, mullion)
    if m.detail:
        for z in (.55, 1.05):
            m.box(x+2, y+.12, level(3)+z, 3.7, .06, .06, white)
            m.box(x+.12, y+2, level(3)+z, .06, 3.7, .06, white)


def planting(m, ring, z, count, seed, avoid=()):
    """Low sedum drifts inside a ring, kept off the listed rectangles."""
    xs, ys = zip(*ring)
    def inside(x, y):
        hit = False
        for (a, b), (c, d) in edges(ring):
            if (b > y) != (d > y) and x < a+(y-b)*(c-a)/(d-b):
                hit = not hit
        return hit
    tints = ["7a8455", "858a60", "8c7f64", "707d50"]
    placed = []
    for i in range(count*12):
        h = crc32(f"{seed}/{i}".encode())
        x = min(xs)+(max(xs)-min(xs))*(h % 997)/997
        y = min(ys)+(max(ys)-min(ys))*(h//997 % 991)/991
        r = .35+(h//7919 % 100)/130
        outline = [(x+r*(.8+.3*((h >> j) & 1))*cos(tau*j/7),
                    y+1.35*r*(.8+.3*((h >> j+7) & 1))*sin(tau*j/7)) for j in range(7)]
        if not all(inside(*p) for p in outline):
            continue
        if any(a-r*1.2 < x < b+r*1.2 and c-r*1.6 < y < d+r*1.6 for a, b, c, d in avoid):
            continue
        # Drifts keep clear of each other, so all can lie flat on the soil.
        if any(hypot(x-a, (y-b)/1.35) < 1.12*(r+c) for a, b, c in placed):
            continue
        m.cap(outline, z+.1, tints[h % 4])
        placed.append((x, y, r))
        if len(placed) == count:
            break


def fan(m, x, y, z, r):
    m.column(x, y, z, r, .34, "8d989b", 16, cap="39454b")
    if m.detail:
        for i in range(5):
            a = tau*i/5+.3
            u, v = cos(a), sin(a)
            m.quad((x-.13*v, y+.13*u, z+.4), (x+.13*v, y-.13*u, z+.4),
                   (x+r*.9*u+.2*v, y+r*.9*v-.2*u, z+.4),
                   (x+r*.9*u-.2*v, y+r*.9*v+.2*u, z+.4), "d5dad8")


def roof(m):
    ring, _ = plan(0, 0)
    top = ROOF+.62
    m.prism(ring, ROOF, top, bar, cap=False)
    inner = rim(m, ring, 1.25, top, ROOF, coping)
    m.cap(inner, ROOF+.04, "8b8a68")

    # Screened penthouse, parallel to the angled alley side.
    south = [(-6.2, -18.2), (13.9, -18.2), (14.45, -6), (8.35, 13.4), (-6.2, 13.4)]
    north = [(-6.2, 13.4), (8.35, 13.4), (4.4, 25.6), (-6.2, 25.6)]
    crest = 44.35
    screen = "c3cbcd"
    m.prism(south, ROOF, crest, screen, cap=False)
    m.prism(north, ROOF, crest, screen, cap=False)
    bed = rim(m, south, .75, crest, crest-.45, "d8dad6")
    m.cap(bed, crest-.45, "877c64")
    well = rim(m, north, .45, crest, crest-2.7, "d8dad6")
    m.cap(well, crest-2.7, "6d777a")
    if m.detail:
        for shape in (south, north):
            for i, wall in enumerate(m.walls(shape)):
                if (shape is south and i == 3) or (shape is north and i == 0):
                    continue
                for j in range(1, 7):
                    wall.panel(wall.length/2, ROOF+.68*j, wall.length, .1, "a9b3b6", .1)
    # Cooling tower in the open well.
    m.box(-.6, 18.3, crest-2.7, 5.6, 5.9, 3.0, "bcc5c5", top="aeb8b8")
    for y in (16.85, 19.75):
        fan(m, -.6, y, crest+.3, 1.25)
    # Equipment pit, lift overrun, hatches and vents on the upper roof.
    level_two = crest-.4
    boxes = [(-3.0, 9.0, 3.8, 7.4, "a9afad", "56636a"), (.4, -2.4, 2.7, 4.2, "cfcbbf", "9aa3a4"),
             (6.4, -6.6, 4.7, 5.0, "cfcbbf", "c4beb0"), (3.9, -14.3, 11.4, 4.2, "cfcbbf", "c4beb0"),
             (7.2, -14.3, 5.1, 2.2, "dfe3e1", "4c585e")]
    for j, (x, y, w, d, side, lid) in enumerate(boxes):
        m.box(x, y, level_two, w, d, .5+(j == 4)*.22, side, top=lid, bottom=False)
    m.box(9.8, 0, level_two, 2.3, 3.9, .62, "dfe3e1", .3, top="4c585e", bottom=False)
    if m.detail:
        m.box(-3.0, 8.3, level_two+.5, .9, 3.2, .35, "dbe0de", bottom=False)
        m.column(7.0, -14.3, level_two+.72, .6, .18, "38444a", 10)
        planting(m, bed, crest-.45, 34, "upper",
                 [(x-w/2, x+w/2, y-d/2, y+d/2) for x, y, w, d, *_ in boxes]+[(8, 11.6, -2.5, 2.5)])

    # South pavilion, dark shade roof and timber terrace over H Street.
    m.box(-1.3, -20.4, ROOF, 9.8, 4.4, 3.25, glass("5d7681"), top="eceeea", bottom=False)
    m.box(-1.3, -20.4, ROOF+3.25, 10.1, 4.6, .22, white, top="dfe1dc")
    m.box(9.4, -22.3, ROOF, 11.4, 8.1, .3, "8b7468", bottom=False)
    m.box(8.4, -20.6, ROOF+3.1, 9.0, 4.7, .2, "4b5358", top="565e63")
    for x in (4.3, 12.5):
        m.column(x, -22.6, ROOF+.3, .09, 2.8, white, 6, cap=False)
    if m.detail:
        for j in range(14):
            m.box(4.3+j*.63, -20.6, ROOF+3.3, .1, 4.6, .08, "70797d", bottom=False)
        for z in (.75, 1.3):
            m.box(9.4, -26.3, ROOF+z, 11.4, .05, .06, white)
            m.box(15.07, -22.3, ROOF+z, .05, 8.0, .06, white)
            m.box(3.73, -24.7, ROOF+z, .05, 3.2, .06, white)
        for j in range(8):
            m.box(3.75+j*1.61, -26.3, ROOF+.3, .06, .06, 1.05, white)
        for x, y in ((5.7, -24.7), (8.8, -24.9), (11.9, -24.6), (13.8, -20.4)):
            m.column(x, y, ROOF+.3, .06, .7, white, 5, cap=False)
            m.column(x, y, ROOF+1.0, .52, .06, white, 9)
            for i in range(3):
                a = tau*i/3+x
                m.box(x+.95*cos(a), y+.95*sin(a), ROOF+.3, .42, .42, .48, "474f53", a, bottom=False)
        # Service path of single pavers on the 17th Street side.
        for j in range(44):
            y = -24.6+j*1.23
            if not any(q-.9 < y < q+4.4 for q in (-12.2, 10.7)):
                m.box(-12.9, y, ROOF+.04, .62, .62, .1, "bdb6a4", bottom=False)
        for j in range(9):
            m.box(-11.4+j*1.23, -25.9, ROOF+.04, .62, .62, .1, "bdb6a4", bottom=False)
        planting(m, inner, ROOF+.04, 70, "lower",
                 [(-7.6, 15.6, -26.6, -5), (-7.6, 11, -5, 14), (-7.6, 6, 14, 26.5),
                  (-13.3, -12.5, -25, 30), (-12, -1, -26.3, -25.5)])
    m.light(9, -22, ROOF+2.7, 5, "ffc98a")


def build(m):
    tower(m)
    roof(m)
    # Lobby and shop light spilling onto the pavement by the recesses.
    for x, y in ((1.4, -29.6), (-17.7, -10.3), (-17.7, 12.6), (-10, -29.6), (11, -29.6)):
        m.light(x, y, 3.1, 5.5, "ffd09a")
