"""Two limestone pavilions and a seven-bay glass centre along E Street."""
from art import rectangle, ashlar, glass, warm, lit, glow, pavers
from details import flag, shrub

PLACE = dict(
    name='Elliott School of International Affairs',
    at=[-77.04421375, 38.89628059],
    angle=0,
    group='civic',
    order=96,
    detail=62,
    # One survey polygon also holds the hotel and Mitchell Hall to the north.
    # Clip only the E Street range out of it and leave both neighbors standing.
    buildingCut=[[(-50.4, -18.0), (50.4, -18.0), (50.4, 15.25), (-50.4, 15.25)]],
    view=[0, -3, 12.5, 18.3, 56, -27],
)

stone = ashlar("e2d9c7")
plinth = ashlar("d2cabb")
trim = "eee7d8"
frame = "61707a"
steel = "a4adb1"
gravel = "cbbb9c"
deck = pavers("c4b79f")
paving = pavers("83868a")
screen = "c3c5c0"
dark = "39464c"
PANE = "4b767d"

WEST, EAST, SOUTH, NORTH = -48.5, 48.6, -14.2, 15.25
INNER_W, INNER_E = -20.6, 20.8          # ends of the recessed centre
FRONT_W, FRONT_E = -14.8, -15.3         # pavilion fronts
BASE, EAVE, ROOF, TOP = 8.4, 28.0, 32.0, 34.7
COURT = (-32.1, -22.1, .7)
BAY = (INNER_E-INNER_W)/7


def pane(*key):
    """The same scattered rooms are occupied at both levels of detail."""
    n = 17
    for k in key:
        n = (n*131+k*37+11) % 9973
    return warm(PANE) if n % 100 < 21 else glass(PANE)


def opening(w, s, z, width, h, key, lights=2, bars=0, out=.05):
    """A framed group of lights. Rooms stay whole, so far views match."""
    m = w.model
    if not m.detail:
        w.panel(s, z, width, h, pane(*key), out+.03)
        return
    w.panel(s, z-.1, width+.24, h+.2, frame, out)
    gap = .13
    each = (width-gap*(lights-1))/lights
    for i in range(lights):
        w.panel(s-width/2+each/2+i*(each+gap), z, each, h, pane(*key), out+.03)
    for i in range(bars):
        w.panel(s, z+h*(i+1)/(bars+1)-.05, width, .1, frame, out+.05)


def pair(w, s, z, h, key, bars=0):
    """Two punched windows divided by a slim stone pier, over one sill."""
    m = w.model
    if not m.detail:
        w.panel(s, z, 2.5, h, pane(*key), .06)
        return
    for side in (-1, 1):
        w.panel(s+side*.72, z, 1.12, h, pane(*key), .06)
        w.panel(s+side*.72, z+h*.7, 1.12, .07, frame, .09)
        for i in range(bars):
            w.panel(s+side*.72, z+h*(i+1)/(bars+1)-.16, 1.12, .32, frame, .1)
    w.box(s, z-.2, 2.95, .26, .2, trim, .06)


def strip(m, path, out, inside, z, top, paint):
    """A mitred cornice following an axis-aligned wall, open at both ends."""
    def offset(d):
        dirs = []
        for a, b in zip(path, path[1:]):
            q = abs(b[0]-a[0])+abs(b[1]-a[1])
            dirs.append(((b[1]-a[1])/q, -(b[0]-a[0])/q))
        points = []
        for i, (x, y) in enumerate(path):
            near = {dirs[max(0, i-1)], dirs[min(i, len(dirs)-1)]}
            points.append((x+d*sum(n[0] for n in near), y+d*sum(n[1] for n in near)))
        return points
    ring = offset(out)+offset(-inside)[::-1]
    m.prism(ring, z, top, paint)
    first = len(m.faces)
    m.cap(ring, z, paint)
    m.faces[first:] = [(a, c, b, t) for a, b, c, t in m.faces[first:]]


def corner(m, x, y, sx, floors, tag, side):
    """Stacked corner windows in a shallow stone oriel."""
    r = rectangle(x-sx*1.45, y+1.45, 3.5, 3.5)
    m.prism(r, BASE, EAVE-.2, stone, cap=False)
    step = (EAVE-BASE)/floors
    faces = m.walls(r)
    for i in ([0, 1] if sx > 0 else [0, 3]) if side else [0]:
        w = faces[i]
        # Shift each light toward the shared corner of the two frontages.
        shift = .22 if (i == 0) == (sx > 0) else -.22
        for j in range(floors):
            z = BASE+j*step+.62
            opening(w, w.length/2+shift, z, 2.7, step-1.12, (tag, j), 2, 0)
            if m.detail:
                w.box(w.length/2, z-.4, w.length+.2, .3, .24, trim, .03)


def pavilion(m, w, floors, tag):
    """A pavilion front: paired rooms either side of one tall glazed bay."""
    c = w.length/2
    step = (EAVE-BASE)/floors
    for side in (-1, 1):
        s = c+side*6.7
        for j in range(floors-1):
            z = BASE+j*step+.55
            if floors == 6 and j < 2:
                if j == 0:
                    pair(w, s, z, step*2-1, (tag, side+2, 0), 1)
                continue
            pair(w, s, z, step-1.05, (tag, side+2, j))
        for k, z, h in ((0, .7, 2.9), (1, 4.95, 2.55)):
            pair(w, s, z, h, (tag, side+7, k))
    for i in (-1, 0, 1):
        pair(w, c+i*6.4, EAVE-step+.75, step-1.45, (tag, i+12, 9))
    # The central bay changes from open floors on the east to flats on the west.
    top = EAVE-step-.25
    w.panel(c, BASE+.2, 5.2, top-BASE-.2, frame, .06)
    for j in range(floors-1):
        z = BASE+j*step+.35
        for i in range(2):
            u = c+(i-.5)*2.5
            w.panel(u, z, 2.36, step-.62, pane(tag, i, j, 5), .1)
        if m.detail:
            for i in (-1, 1):
                w.panel(c+i*1.25, z, .09, step-.62, frame, .14)
            w.panel(c, z+(step-.62)*.62, 4.86, .08, frame, .14)
            if floors == 7:
                for q in range(3):
                    w.panel(c, z-.42+q*.17, 4.9, .09, screen, .13)
    for side in (-1, 1):
        w.box(c+side*2.78, BASE, .36, .42, top-BASE+.25, trim, .08)
    w.box(c, top, 6, .5, .32, trim, .1)
    # Recessed door, metal lattice and canopy.
    w.panel(c, 0, 4.6, 7.7, dark, .05)
    for i in range(3):
        w.panel(c+(i-1)*1.42, .08, 1.28, 2.75, pane(tag, 30, 1), .09)
    w.panel(c, 4.3, 4.2, 3.05, pane(tag, 31, 2), .09)
    if m.detail:
        for i in range(5):
            w.panel(c, 4.7+i*.56, 4.3, .09, steel, .14)
    w.box(c, 3.28, 5.7, 2.5, .3, steel, 1.25)


def centre(m, w):
    """Seven projecting metal and glass bays between continuous stone piers."""
    step = (EAVE-BASE)/6
    for i in range(8):
        s = min(max(i*BAY, .5), w.length-.5)
        w.box(s, -2.6, 1.42 if 0 < i < 7 else 1, .56, EAVE+2.5, trim, .1, top=False)
        if m.detail and 0 < i < 7:
            w.box(s, BASE, .5, .2, EAVE-BASE-.4, stone, .46)
    for i in range(7):
        s = (i+.5)*BAY
        door = i in (2, 3, 4)
        if door:
            w.panel(s, 0, 3.8, 7.75, frame, .05)
            for k in range(4):
                w.panel(s+(k-1.5)*.9, .08, .78, 2.8, pane(i, 40), .1)
            for k in range(2):
                w.panel(s+(k-.5)*1.8, 4.55, 1.66, 3, pane(i, k, 41), .1)
            w.box(s, 3.35, 4.1, 2.3, .27, steel, 1.25)
        else:
            pair(w, s, .75, 2.8, (i, 42))
            pair(w, s, 4.95, 2.6, (i, 43))
        w.panel(s, BASE-.35, 4.4, .35, trim, .07)
        # A flush lower room, then four storeys carried forward on the frame.
        opening(w, s, BASE+.3, 4.1, step-.6, (i, 44), 3, 1)
        low, high = BASE+step, EAVE-step-.1
        w.box(s, low, 3.9, .95, high-low, frame, .47, top=steel)
        for j in range(4):
            z = low+j*(high-low)/4+.24
            h = (high-low)/4-.42
            for k in range(2):
                w.panel(s+(k-.5)*1.84, z, 1.66, h, pane(i, j, k, 45), .985)
            if m.detail:
                w.panel(s, z+h*.66, 3.5, .07, frame, 1.02)
                for k in (-1, 1):
                    w.panel(s+k*.92, z, .07, h, frame, 1.02)
        if m.detail:
            for side in (-1, 1):
                w.box(s+side*1.99, low-.5, .15, .2, high-low+1.1, steel, .92)
                w.panel(s+side*2.08, low, .22, high-low, glass(PANE), .055)
        opening(w, s, EAVE-step+.35, 4.1, step-.95, (i, 46), 3)


def lanterns(m, w):
    """Tall white fixtures mark the four piers around the school entrance."""
    for i in (2, 3, 4, 5):
        s = i*BAY
        w.box(s, 4, .4, .3, 4.5, steel, .5)
        w.panel(s, 4.25, .27, 4, lit("fff0d3"), .68)
        m.light(*w.xy(s, 1.5), 4.1, 6, "ffdca8")


def sidewalls(m, east, west):
    step = (EAVE-BASE)/6
    for i in range(4):
        s = 7.1+i*6.15
        pair(east, s, BASE+.55, step*2-1, (60, i), 1)
        for j in (2, 3, 4):
            pair(east, s, BASE+j*step+.55, step-1.05, (61, i, j))
        pair(east, s, EAVE-step+.75, step-1.45, (62, i))
    for s in (8.3, 14.6):
        pair(east, s, .4, 2.5, (63, round(s)))
    east.panel(27, -1.3, 4.7, 4.5, dark, .06)
    if m.detail:
        for j in range(7):
            east.panel(27, 1+j*.3, 4.5, .1, frame, .09)

    step = (EAVE-BASE)/7
    length = west.length
    for i, s in enumerate((3.2, 6.1, 9, 16.6, 19.5)):
        for j in range(7):
            opening(west, length-26.5+s-.6, BASE+j*step+.6, 1.5,
                    step-(1.35 if j == 6 else 1.05), (70, i, j), 1)
        for k, z in enumerate((.9, 5)):
            opening(west, length-26.5+s-.6, z, 1.4, 2.4, (71, i, k), 1)
    # Two narrow metal bays rise from above the base to the attic.
    for i, s in enumerate((length-14.9, length-5.5)):
        low, high = BASE, EAVE-step+.2
        west.box(s, low, 3.3, .9, high-low, frame, .45, top=steel)
        for j in range(6):
            h = (high-low)/6
            for k in range(2):
                west.panel(s+(k-.5)*1.5, low+j*h+.28, 1.36, h-.5, pane(72, i, j, k), .94)
            if m.detail:
                west.panel(s, low+j*h+1.55, 2.9, .07, frame, .97)
        pair(west, s, EAVE-step+.75, step-1.45, (73, i))
        pair(west, s, 4.9, 2.4, (74, i))


def rear(m):
    """Plain windows toward the alley, Mitchell's court and the light well."""
    x0, x1, y0 = COURT
    runs = [((6.6, NORTH), (-5.6, NORTH), 3), ((36.4, NORTH), (18, NORTH), 4),
            ((x0, y0), (x0, 14.9), 3), ((x1, 14.9), (x1, y0), 3), ((x1, y0), (x0, y0), 2)]
    for r, (a, b, n) in enumerate(runs):
        # Reversed runs look into the open well, away from occupied rooms.
        w = m.wall(a, b) if r < 2 else m.wall(b, a)
        for i in range(n):
            for j in range(6):
                w.panel(w.length*(i+.5)/n, 9+j*3.27, 1.9, 1.85, pane(80, r, i, j), .06)


def body(m):
    x0, x1, y0 = COURT
    plan = [(WEST, FRONT_W), (INNER_W, FRONT_W), (INNER_W, SOUTH), (INNER_E, SOUTH),
            (INNER_E, FRONT_E), (EAST, FRONT_E), (EAST, NORTH), (x1, NORTH),
            (x1, y0), (x0, y0), (x0, NORTH), (WEST, NORTH)]
    m.prism(plan, -3, BASE, plinth, cap=False)
    m.prism(plan, BASE, EAVE, stone, cap=deck)
    w = m.walls(plan)
    for k in (0, 2, 4, 5, 11):
        if k != 2:
            w[k].box(w[k].length/2, BASE-.3, w[k].length+.2, .3, .34, trim, .07)
        if m.detail and k != 2:
            for z in (2.1, 4.25, 6.4):
                w[k].panel(w[k].length/2, z, w[k].length, .07, "b3ada1", .03)
    pavilion(m, w[0], 7, 1)
    centre(m, w[2])
    lanterns(m, w[2])
    pavilion(m, w[4], 6, 2)
    sidewalls(m, w[5], w[11])
    rear(m)
    for x, y, sx, floors, side in ((WEST, FRONT_W, -1, 7, True), (INNER_W, FRONT_W, 1, 7, False),
                                 (INNER_E, FRONT_E, -1, 6, False), (EAST, FRONT_E, 1, 6, True)):
        corner(m, x, y, sx, floors, int(x), side)
    # The far side of the well meets the hotel's blind wall.
    m.box((x0+x1)/2, 15.1, -1, x1-x0, .3, EAVE+1.8, stone)
    m.cap([(x0, y0), (x1, y0), (x1, 14.95), (x0, 14.95)], 4.4, gravel)


def crown(m):
    """Deep pavilion eaves, with a tighter parapet over the glass centre."""
    ends = ([(WEST, NORTH), (WEST, FRONT_W), (INNER_W, FRONT_W), (INNER_W, SOUTH)],
            [(INNER_E, SOUTH), (INNER_E, FRONT_E), (EAST, FRONT_E), (EAST, NORTH)])
    for path in ends:
        strip(m, path, .55, 0, EAVE-.5, EAVE+.15, stone)
        strip(m, path, 1.45, .65, EAVE+.15, EAVE+.75, trim)
        if not m.detail:
            continue
        for a, b in zip(path, path[1:]):
            w = m.wall(a, b)
            n = round(w.length/3.1)
            for i in range(n if w.length > 3 else 0):
                s = w.length*(i+.5)/n
                w.box(s, EAVE-.35, .32, .8, .5, trim, .85)
                w.box(s+.7, EAVE+.07, .2, .2, .08, glow("ffe2ae"), 1.05)
    strip(m, [(INNER_W+1.45, SOUTH), (INNER_E-1.45, SOUTH)], .5, .65, EAVE-.1, EAVE+.7, trim)
    for a, b in ((WEST+.65, -41.5), (41.2, EAST-.65)):
        m.box((a+b)/2, NORTH-.2, EAVE, b-a, .4, .95, trim)
    if m.detail:
        # The dark guard stands inside the white parapet.
        rail = [(WEST+1, 14.6), (WEST+1, FRONT_W+1.1), (INNER_W-.6, FRONT_W+1.1),
                (INNER_W-.6, SOUTH+1.3), (INNER_E+.7, SOUTH+1.3), (INNER_E+.7, FRONT_E+1.1),
                (EAST-1, FRONT_E+1.1), (EAST-1, 14.6)]
        for a, b in zip(rail, rail[1:]):
            for z in (.95, 1.25):
                m.wire((*a, EAVE+z), (*b, EAVE+z), .035, dark)
            n = max(1, round((abs(a[0]-b[0])+abs(a[1]-b[1]))/2.6))
            for i in range(n):
                x, y = a[0]+(b[0]-a[0])*i/n, a[1]+(b[1]-a[1])*i/n
                m.wire((x, y, EAVE), (x, y, EAVE+1.25), .035, dark)


def penthouse(m):
    x0, x1, y0 = COURT
    west, east, south = -41.5, 41.2, -7.3
    plan = [(west, south), (east, south), (east, NORTH), (x1, NORTH), (x1, y0),
            (x0, y0), (x0, NORTH), (west, NORTH)]
    m.prism(plan, EAVE, ROOF, stone, cap=gravel)
    w = m.walls(plan)
    for k in (0, 1, 7):
        n = round(w[k].length/4.1)
        for i in range(n):
            opening(w[k], w[k].length*(i+.5)/n, EAVE+.35, 3, 2.65, (90, k, i), 2)
    edge = [(west, NORTH), (west, south), (east, south), (east, NORTH)]
    strip(m, edge, .3, .4, ROOF-.1, ROOF+.4, trim)
    # Planting on the middle of the south terrace and a strip to the west.
    m.box(.4, -10.35, EAVE, 41.4, 4.5, .22, "747a52", bottom=False)
    m.box(-45.6, 5, EAVE, 1.4, 17, .22, "686e4c", bottom=False)
    # The upper plant enclosure is a pair of roofs around open wells.
    m.prism([(3, -1.6), (21.8, -1.6), (21.8, 8.9), (14.6, 8.9), (14.6, 14.9), (3, 14.9)],
            ROOF, TOP, screen, gravel)
    m.box(-15.2, 11.6, ROOF, 12.6, 6.6, TOP-ROOF, screen, top=gravel)
    for x, y, a, b in ((-9.3, -1.45, 24.6, .3), (-21.4, 3.4, .3, 9.6), (-12.6, 3.4, .3, 9.4),
                       (-3, 8.45, 12, .3), (-3, 14.75, 12, .3), (18.2, 14.75, 7.2, .3),
                       (21.65, 11.8, .3, 5.8)):
        m.box(x, y, ROOF, a, b, TOP-ROOF, screen, top=trim)
    m.box(-17, 3.4, ROOF, 6.4, 7, 1.8, steel, top=dark)
    m.box(-4.4, 11.6, ROOF, 6, 4, 1.5, steel, top=dark)
    m.box(18, 11.9, ROOF, 5, 3.2, 1.7, "e3e5e2")
    # Stair and lift houses at the ends.
    m.box(34.8, 2, ROOF, 9.4, 6.2, 2.7, screen, top=gravel)
    m.box(-34.6, 1.4, ROOF, 9.8, 6.2, 2.3, "e6e7e3")
    m.box(-33.9, 1.4, ROOF+2.3, 2.7, 5.8, .35, "707a80")
    for x, y in ((29, 1.8), (38.3, 12.6), (-16, 13)):
        m.box(x, y, TOP if x < 0 else ROOF, 1.5, 1.5, 1, "d5d7d3")
    # A long, low row of dark sloping panels.
    for a, b in ((-37.4, -23.4), (-21, 32.6)):
        m.quad((a, -4.9, ROOF+.25), (b, -4.9, ROOF+.25), (b, -2.9, ROOF+1), (a, -2.9, ROOF+1),
               "2c3745")
        m.quad((b, -2.85, ROOF+.1), (a, -2.85, ROOF+.1), (a, -2.9, ROOF+1), (b, -2.9, ROOF+1),
               "8b9196")
        if m.detail:
            n = round((b-a)/2.8)
            for i in range(1, n):
                x = a+(b-a)*i/n
                m.quad((x-.05, -4.9, ROOF+.28), (x+.05, -4.9, ROOF+.28),
                       (x+.05, -2.9, ROOF+1.03), (x-.05, -2.9, ROOF+1.03), "98a2a8")
    if not m.detail:
        return
    for y in (1.8, 5):
        m.column(-17, y, ROOF+1.8, 1.35, .3, steel, 12, cap="50595e")
        m.column(-17, y, ROOF+2.1, .35, .1, trim, 8)
    for i in range(3):
        for y in (10.6, 12.6):
            m.column(-6.4+2*i, y, ROOF+1.5, .82, .4, "8e979b", 10, cap="444c50")
    # Loose terrace tables, grouped as they are used.
    spots = [(44.9, 9.3-3.35*i) for i in range(5)]
    spots += [(x, -11.4+(i % 2)*.8) for i, x in enumerate((31.5, 35, 38.5, -45, -42, -38, -34, -30.6, -27, -24))]
    for x, y in spots:
        m.column(x, y, EAVE, .08, .72, dark, 4, cap=False)
        m.column(x, y, EAVE+.72, .62, .07, "a7afb3", 8)
        for sign in (-1, 1):
            m.box(x+sign*1, y+.25*sign, EAVE, .45, .45, .5, "5d676c", .5, bottom=False)


def grade(x):
    """Sidewalk height beside the front, read from the city terrain grid."""
    keys = [(-48, -.52), (-24, -.57), (0, -.75), (24, -1), (48, -1.27)]
    for (a, u), (b, v) in zip(keys, keys[1:]):
        if x <= b:
            return u+(v-u)*(x-a)/(b-a)
    return keys[-1][1]


def forecourt(m):
    """Entry landings, short stairs and beds against the E Street sidewalk."""
    for a, b, rails in ((-8.9, 9.1, (-5.8, .1, 6)), (30.5, 38.9, (34.7,))):
        c, width, low = (a+b)/2, b-a, grade((a+b)/2)
        m.box(c, -16, -3, width, 3.9, 3, paving, bottom=False)
        n = 5 if m.detail else 2
        for i in range(n):
            m.box(c, -17.95-1.5*(i+.5)/n, -3, width, 1.5/n, 3+low*(i+1)/(n+1), "777b7f",
                  top="969a9c", bottom=False)
        if m.detail:
            for x in rails:
                for side in (-1, 1):
                    u = x+side*.95
                    path = [(u, -17.2, .92), (u, -17.95, .92), (u, -19.4, low+.95), (u, -19.9, low+.95)]
                    m.rail(path, .055, steel, 4)
                    m.beam((u, -17.4, 0), (u, -17.4, .92), .045, steel, 4)
                    m.beam((u, -19.5, low-.1), (u, -19.5, low+.95), .045, steel, 4)
    m.box(-34.6, -16.4, -3, 14.6, 3, 2.68, paving, bottom=False)
    beds = ((-26.8, -9.4, "71533f"), (9.7, 30, "9a8562"), (39.4, 48.6, "9a8562"), (-48.4, -42.4, "a39d90"))
    for a, b, soil in beds:
        z = grade((a+b)/2)+.36
        m.box((a+b)/2, -16.75, -3, b-a, 2.9, z+3, "a8a59d", top=soil, bottom=False)
        if m.detail:
            n = round((b-a)/2.1)
            for i in range(n):
                shrub(m, a+(b-a)*(i+.5)/n, -16.8+.45*(-1)**i, z-.15, .72+.16*(i % 3),
                      ("5b7a4c", "6d8450", "4f6d48")[i % 3], 6)
    for x in (-18.6, 18.9):
        flag(m, x, -17.2, grade(x), 11.5, 1)
    for x, z in ((-34.55, 3.1), (34.7, 3.1)):
        m.light(x, -16.6, z, 7, "ffd6a0")


def build(m):
    body(m)
    crown(m)
    penthouse(m)
    forecourt(m)
