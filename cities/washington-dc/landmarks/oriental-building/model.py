"""Oriental Building Association No. 6, a buff brick bank with a canted corner."""
from math import sqrt
from art import brick, glass, metal, washed, window, warm, edges
from architecture import pillar

PLACE = dict(
    name='Oriental Building',
    at=[-77.0201215, 38.897083],
    angle=0,
    group='historic',
    detail=62,
    replace=[[0, 0, 3, 3]],
    view=[0.6, 1.5, 9.2, 19.35, 54, 222],
)

BUFF = brick("d2c09f")
STONE = "d9ccb3"
RUSTIC = "cfc1a8"
JOINT = "a99a82"
GRANITE = "a39d94"
FRAME = "85705f"
CORNICE = "94766a"
IRON = "3b3835"
PANE = glass("43525b")
ROOM = window("4d565a")
SHOP = warm("5a544b")

# Outside face of the masonry, counterclockwise from the southwest party corner.
# Edges: 0 south party, 1 south bay, 2 return, 3 main 6th Street wall,
# 4 return, 5 north bay, 6 canted corner, 7 F Street, 8 west party.
PLAN = [(-4.32, -15.94), (3.43, -15.94), (3.43, -11.7), (3.17, -11.7),
        (3.17, 3.35), (4.72, 3.35), (4.72, 11.9), (1.84, 14.84), (-4.32, 14.84)]
STREET = (1, 2, 3, 4, 5, 6, 7)

BELT, ATTIC, FRIEZE, DECK, TOP = 5.25, 15.3, 17.6, 18.86, 19.35
# Sill and head of the four upper storeys.
STOREYS = ((6.05, 8.15), (9.3, 11.4), (12.5, 14.75), (15.62, 17.3))

# (edge, distance, width, kind). Kind is 'three' lights, 'pair' or 'one'.
BAYS = ((1, 2.12, 1.8, 'three'),
        (3, 2.45, 2.7, 'pair'), (3, 7.45, 2.7, 'pair'), (3, 12.45, 2.7, 'pair'),
        (5, 2.3, 2.15, 'three'), (5, 6.3, 2.15, 'three'),
        (6, 2.06, 1.55, 'one'),
        (7, 2.0, 2.15, 'three'), (7, 4.95, 1.05, 'one'))
# Occupied rooms by storey and bay, the same at both scales.
LIT = {(0, 2), (0, 7), (1, 4), (2, 1), (2, 6), (3, 3)}


def offset(ring, d, party=0.0):
    """Move each street edge outward by d, and the party walls by 'party'."""
    lines = []
    for i, ((ax, ay), (bx, by)) in enumerate(edges(ring)):
        dx, dy = bx-ax, by-ay
        n = sqrt(dx*dx+dy*dy)
        out = d if i in STREET else party
        lines.append((dy/n, -dx/n, (ax*dy-ay*dx)/n+out))
    points = []
    for i, (a, b, c) in enumerate(lines):
        p, q, r = lines[i-1]
        k = p*b-q*a
        points.append(((r*b-q*c)/k, (p*c-r*a)/k))
    return points


def course(m, low, high, z, top, paint):
    """A projecting band. Only its overhang needs an underside."""
    outer, inner = offset(PLAN, high), offset(PLAN, low)
    m.prism(outer, z, top, paint, cap=False)
    for i, ((a, b), (c, d)) in enumerate(zip(edges(outer), edges(inner))):
        if i in STREET:
            m.quad((*b, z), (*a, z), (*c, z), (*d, z), paint)


def segment(w, s, z, width, height, rise, paint, out, n=6):
    """Opening with a shallow curved head. Height includes the rise."""
    spring = z+height-rise
    w.panel(s, z, width, height-rise, paint, out)
    def at(j):
        t = 2*j/n-1
        return w.pt(s+t*width/2, spring+rise*(1-t*t), out)
    middle = w.pt(s, spring, out)
    for j in range(n):
        w.model.tri(middle, at(j+1), at(j), paint)


def upper(m, w, s, width, kind, floor, lit):
    """One bay on one of the four upper storeys."""
    z, head = STOREYS[floor]
    h = head-z
    pane = ROOM if lit else PANE
    framed = kind == 'three' or (kind == 'one' and width > 1.2)
    attic = floor == 3
    if kind == 'pair' or (attic and kind == 'three'):
        # The attic changes the wide windows to pairs of sashes.
        one = 1.04 if kind == 'pair' else .8
        gap = 1.62 if kind == 'pair' else 1.16
        parts = [(s-gap/2, one), (s+gap/2, one)]
    else:
        parts = [(s, width)]
    curved = framed and floor == 2
    n = 6 if m.detail else 4
    for j, (x, size) in enumerate(parts):
        paint = pane if j == 0 or not lit else PANE
        if curved:
            if m.detail:
                segment(w, x, z, size+.5, h+.28, .58, STONE, .045, n)
            segment(w, x, z, size, h, .46, paint, .085, n)
        else:
            w.panel(x, z, size, h, paint, .085)
        if not m.detail:
            continue
        if kind == 'three' and not attic:
            for t in (-.25, .25):
                w.panel(x+t*size, z, .13, h-(.12 if curved else 0), FRAME, .125)
        for t in (-1, 1):
            w.panel(x+t*(size/2-.035), z, .07, h-(.46 if curved else 0), FRAME, .115)
        w.panel(x, z+h*.5, size, .08, FRAME, .118)
        w.box(x, z-.15, size+.2, .16, .15, STONE, .08)
        if not framed and not attic:
            w.panel(x, head, size+.28, .3, STONE, .05)
            w.box(x, head, .2, .12, .34, STONE, .06)
    if not framed or attic:
        return
    if curved:
        # Scrolled key under the attic course.
        w.box(s, head-.02, .38, .3, .52, STONE, .15)
    if m.detail:
        # Raised spandrel below the sill, framed by toothed limestone.
        low = BELT+.4 if floor == 0 else STOREYS[floor-1][1]
        if floor:
            w.panel(s, low+.2, width-.1, z-low-.5, STONE, .05)
            w.panel(s, low+.29, width-.28, z-low-.68, BUFF, .08)
        top = head-(.46 if curved else 0)
        count = round((top-low)/.42)
        step = (top-low)/count
        for i in range(count):
            size = .36 if i % 2 else .2
            for t in (-1, 1):
                w.panel(s+t*(width/2+size/2), low+i*step, size, step, STONE, .05)


def shopfront(m, w, s, width, lit, door=False):
    """Segmental opening, splayed stones and an iron grille above the sashes."""
    z, h, rise = (.05 if door else .98), (4.3 if door else 3.37), .5
    paint = SHOP if lit else PANE
    n = 8 if m.detail else 4
    segment(w, s, z, width, h, rise, paint, .08, n)
    w.box(s, 4.3, .42, .4, .88, STONE, .16)
    if not m.detail:
        return
    # Pale splayed surround with dark joints between the stones.
    segment(w, s, .98, width+.62, 3.37+.36, .62, STONE, .045, n)
    for t in (-1, -.62, -.28, .28, .62, 1):
        x, foot = s+t*width/2, z+h-rise+rise*(1-t*t)
        a = w.pt(x-.025, foot, .062)
        b = w.pt(x+.025, foot, .062)
        c = w.pt(x+t*.2+.025, foot+.33, .062)
        d = w.pt(x+t*.2-.025, foot+.33, .062)
        m.quad(a, b, c, d, JOINT)
    segment(w, s, 3.42, width, z+h-3.42, rise, "6d5d50", .105, n)
    w.panel(s, 3.36, width, .14, FRAME, .145)
    for t in (-.36, -.18, 0, .18, .36):
        w.panel(s+t*width, 3.5, .05, .46+.3*(1-4*t*t), IRON, .14)
    for t in (-1, 1):
        w.panel(s+t*(width/2-.05), z, .1, 3.36-z, FRAME, .12)
    if door:
        w.panel(s, z, .1, 3.36-z, FRAME, .12)
        w.panel(s, 2.42, width, .1, FRAME, .125)
    else:
        for t in (-.25, .25):
            w.panel(s+t*width, z, .12, 3.36-z, FRAME, .12)
        w.panel(s, 2.12, width, .07, FRAME, .115)
        w.box(s, .84, width+.12, .2, .14, GRANITE, .1)


def entrance(m, w):
    """Ionic porch on the canted corner. The name panel stays blank."""
    s = w.length/2
    w.box(s, -3, 3.7, .85, 3.08, GRANITE, .42)
    w.arch(s, .1, 2.02, 3.98, STONE, .06, 10 if m.detail else 5)
    w.arch(s, .1, 1.7, 3.74, SHOP, .1, 10 if m.detail else 5)
    for t in (-1, 1):
        x = s+t*1.42
        w.box(x, .08, .6, .6, 1.02, STONE, .46)
        pillar(m, *w.xy(x, .46), 1.1, 3.2, .23, STONE, STONE, n=10)
    w.box(s, 4.3, 3.5, .78, .8, STONE, .39)
    w.box(s, 5.1, 3.8, .98, .16, CORNICE, .49)
    w.box(s, 5.26, 4.02, 1.1, .16, CORNICE, .55)
    if m.detail:
        w.panel(s, 4.42, 2.5, .54, "c3b498", .82)
        w.panel(s, 2.72, 1.7, .16, "e4ddcf", .15)
        for x in (-.8, 0, .8):
            w.panel(s+x, .1, .1, 2.62, "e4ddcf", .15)
        for i in range(12):
            w.box(s+(i-5.5)*.29, 4.98, .14, .1, .12, STONE, .83)
        for t in (-.3, .3):
            w.panel(s+t, 2.88, .05, .66, FRAME, .14)
    m.light(*w.xy(s, 1.2), 3.1, 4.5, "ffc384")


def roof(m):
    """Pale membrane, small condensers and two low enclosures."""
    inner = offset(PLAN, -.12, -.24)
    m.cap(inner, DECK, "dedcd4")
    m.sides(inner[::-1], DECK, inner[::-1], TOP, "b9ab98")
    m.cap(offset(PLAN, .5), TOP, CORNICE, holes=[inner])
    # Enclosure beside the north bay, then a hatch further back.
    m.box(2.2, 5.7, DECK, 3, 3.2, 1.25, "e3ddcb", top="ece9df", bottom=False)
    m.box(.2, -6.6, DECK, 2.9, 2.3, 1.1, metal("a4a9a9"), top="c9cac5", bottom=False)
    m.box(-3.55, 11.9, DECK, .95, 1.9, 1.35, brick("a7705c"), top="cbbfae", bottom=False)
    unit, dark = metal("a9b0b0"), "4d5558"
    spots = [(-1.1, 4.7-1.25*i) for i in range(8)]+[(1, -1.8), (1, -3.05), (1, -4.3)]
    if not m.detail:
        m.box(-1.1, .33, DECK, .85, 9.6, .95, unit, top=dark, bottom=False)
        m.box(1, -3.05, DECK, .85, 3.4, .95, unit, top=dark, bottom=False)
        return
    for x, y in spots:
        m.box(x, y, DECK+.16, .86, .86, .82, unit, bottom=False)
        m.column(x, y, DECK+.98, .33, .05, dark, 8)
    for x, a, b in ((-1.1, 5.4, -4.7), (1, -1.1, -4.9)):
        for side in (-.3, .3):
            m.box(x+side, (a+b)/2, DECK, .12, a-b, .16, "8f9291", bottom=False)
    m.box(-2.6, -.4, DECK, .3, 12, .18, "c7c7c1", bottom=False)


def railings(m):
    """Iron guards around the sidewalk basement wells on 6th Street."""
    for low, high in ((-15, -10.7), (-7.7, 2.2)):
        east, wall = 5.05, 3.5
        m.box((wall+east)/2, (low+high)/2, -.2, east-wall, high-low, .5,
              GRANITE, top="4b4a47", bottom=False)
        path = [(wall, low), (east-.08, low), (east-.08, high), (wall, high)]
        for z in (.52, 1.2):
            m.rail([(*p, z) for p in path], .028, IRON, 4)
        n = round((high-low)/.65)
        for i in range(n+1):
            y = low+(high-low)*i/n
            m.box(east-.08, y, .3, .045, .045, .9, IRON, bottom=False, top=False)


def build(m):
    plinth, ground = offset(PLAN, .12), offset(PLAN, .05)
    m.prism(plinth, -3, .86, GRANITE)
    m.prism(ground, .86, BELT, RUSTIC, cap=False)
    m.prism(offset(PLAN, .2), BELT, BELT+.36, STONE, bottom=True)
    m.prism(PLAN, BELT+.36, FRIEZE, BUFF, cap=False)
    m.prism(offset(PLAN, .14), ATTIC, ATTIC+.2, STONE, bottom=True)

    lower, walls = m.walls(ground), m.walls(PLAN)
    if m.detail:
        for i in STREET:
            w = lower[i]
            for j in range(1, 11):
                w.panel(w.length/2, .86+j*.4, w.length, .055, JOINT, .025)
    for k, (i, s, width, kind) in enumerate(BAYS):
        for floor in range(4):
            upper(m, walls[i], s, width, kind, floor, (floor, k) in LIT)
        if i == 6:
            continue
        # The second opening from the south and the west F Street arch are doors.
        size = {2.7: 2.05, 1.05: 1.25}.get(width, width)
        shopfront(m, lower[i], s, size, k in (2, 4, 5, 7), door=k in (1, 8))
    entrance(m, lower[6])

    # Painted frieze, bracket course and overhanging cornice.
    course(m, 0, .07, FRIEZE, 18.32, "b39a8b")
    course(m, .07, .17, 18.32, 18.68, CORNICE)
    course(m, .17, .42, 18.68, 18.98, CORNICE)
    course(m, .42, .5, 18.98, TOP, "a5877a")
    if m.detail:
        for i in STREET:
            w = walls[i]
            if w.length < 1:
                continue
            n = round(w.length/.62)
            for j in range(n):
                w.box(w.length*(j+.5)/n, 18.42, .2, .2, .26, "a5877a", .27)
        with m.drape():
            railings(m)
    roof(m)
