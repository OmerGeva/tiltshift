"""125 Park Avenue, the former Pershing Square Building.

A U of patterned brick around a Park Avenue light court, with giant arches
over a granite base, a two-storey arcade at the top and hipped attic roofs.
Local +y is uptown to 42nd Street, +x is east to the old savings bank.
"""
from math import cos, pi, sin

from art import ashlar, brick, ceramic, glass, metal, rectangle, shingle, window
from details import flag

PLACE = dict(name="125 Park Avenue", at=[-73.9775046, 40.7515956], angle=-29.1,
             group="tower", detail=84, replace=[[0, 0, 12, 12]],
             view=[-3, 4, 48, 18.05, 56, 176], anchor=[0, 0, 97])

BRICK = brick("cbb9a5")
INSET = brick("b8a48f")
STRIP = "dac9b5"
TERRA = ashlar("d8bda3")
DEEP = "8c7464"
SHADE = "5b4d45"
CREAM = ceramic("dfcfb8")
BLUE = ceramic("7d93a0")
GRANITE = ashlar("b39a8d")
ROLL = "9c8378"
ROOF = shingle("7d827f")
RIDGE = metal("93b3a4")
DECK = "a19d95"
STEEL = metal("8d979b")
LOUVRE = metal("6e787d")
FRAME = "393c3e"
DARK = glass("46535c")
SHOP = glass("394349")
LIT = window("77695a")

E, N = 19.25, 29.85               # half the surveyed frontage and depth
CX, CS, CN = -1.1, -9.7, 8.2      # light court: back wall, south and north walls
COURT, TERRACE = 29.1, 88.0
SIX, RISE = 21.9, 3.65            # sixth floor level and typical storey
U = [(-E, -N), (E, -N), (E, N), (-E, N), (-E, CN), (CX, CN), (CX, CS), (-E, CS)]
ATTIC = [(-17.4, -28.5), (17.4, -28.5), (17.4, 27.7), (-17.4, 27.7),
         (-17.4, 10.4), (1, 10.4), (1, -11.6), (-17.4, -11.6)]


def occupied(side, bay, floor):
    value = side*197 + bay*137 + floor*311
    return (value*value//37 + value*13) % 19 < 3


def pane(w, side, bay, floor, s, z, width, h, out=.12):
    """One sash. The same rooms are lit near and far."""
    w.panel(s, z, width, h, LIT if occupied(side, bay, floor) else DARK, out)
    if w.model.detail:
        w.panel(s, z+h-.22, width, .22, SHADE, out+.02)
        w.panel(s, z+h*.6, width, .08, FRAME, out+.03)
        w.panel(s, z-.17, width+.3, .17, STRIP, out+.05)


def course(w, z, h, depth, tint, dentils=0):
    """A projecting terra cotta course, limited to about 30 cm by the variance."""
    if not w.model.detail:
        w.panel(w.length/2, z, w.length+2*depth, h, tint, depth)
        return
    w.box(w.length/2, z, w.length+2*depth, depth+.2, h, tint, (depth-.2)/2)
    if dentils:
        n = round(w.length/dentils)
        for i in range(n):
            w.panel(w.length*(i+.5)/n, z-.36, w.length/n*.52, .36, SHADE, .1)


def voussoirs(w, s, z, r, thick, tint, out, n, reveal=0):
    """Front ring of an arch, with an optional soffit back to the glass."""
    def at(i, d, o):
        return w.pt(s+d*cos(pi*i/n), z+d*sin(pi*i/n), o)
    for i in range(n):
        w.model.quad(at(i, r, out), at(i, r+thick, out),
                     at(i+1, r+thick, out), at(i+1, r, out), tint)
        if reveal:
            w.model.quad(at(i, r, out-reveal), at(i, r, out),
                         at(i+1, r, out), at(i+1, r, out-reveal), STRIP)


def shaft(w, side, groups, first=6, last=19, court=False):
    """Paired windows in sunk panels between broad striped piers."""
    m = w.model
    low, high = SIX+(first-6)*RISE, SIX+(last-5)*RISE
    for g, (s, width, gap) in enumerate(groups):
        span = 2*width+gap
        w.panel(s, low+.1, span+.5, high-low-.3, INSET, .05)
        if m.detail:
            for k in (-1, 1):
                w.panel(s+k*(span/2+.62), low+.1, .26, high-low-.3, STRIP, .09)
        for floor in range(first, last+1):
            z = SIX+(floor-6)*RISE
            for k in (0, 1):
                pane(w, side, 2*g+k, floor, s+(k-.5)*(width+gap), z+.95, width, 2.05)
            if m.detail and floor in (14, 17, 19) and width > 1.4:
                # Corbel tables tie the wide centre bays together.
                w.panel(s, z+3.1, span+.5, .42, TERRA, .16)
                for k in range(6):
                    w.panel(s+(k-2.5)*span/6, z+3.1, span/6*.55, .26, DEEP, .18)
    if m.detail and (first == 6 or court):
        for floor in (14, 17):
            w.panel(w.length/2, SIX+(floor-5)*RISE-.12, w.length, .18, TERRA, .19)


def crown(w, side, ends, centres, arch=2.15):
    """Floors 20 to 23, with a double-height arcade across the centre."""
    m = w.model
    z = SIX+14*RISE
    course(w, z-.25, .5, .3, TERRA, 1.1)
    course(w, z+3.15, .3, .2, TERRA)
    for k, s in enumerate(ends+centres):
        width = 1.85 if k < len(ends) else 1.7
        pane(w, side, k, 20, s, z+.95, width, 1.75)
        pane(w, side, k, 23, s, z+12.05, width, 1.85)
    for k, s in enumerate(ends):
        for j in (0, 1):
            pane(w, side, k, 21+j, s, z+4.4+j*3.6, 1.85, 2.2)
    if centres:
        base, h = z+3.6, 7.3
        for k, s in enumerate(centres):
            w.arch(s, base, arch, h, DARK, .1, 10 if m.detail else 4)
            for j in (0, 1):
                if occupied(side, k+20, 21+j):
                    w.panel(s, base+.5+j*3.3, arch-.3, 2.3, LIT, .13)
            if m.detail:
                w.panel(s, base+3.1, arch, .5, FRAME, .16)
                w.panel(s, base, .1, h-.1, FRAME, .17)
                voussoirs(w, s, base+h-arch/2, arch/2, .3, TERRA, .34, 8, .24)
        pitch = centres[1]-centres[0]
        for k in range(len(centres)+1):
            s = centres[0]+(k-.5)*pitch
            if m.detail:
                w.box(s, base, .62, .42, h-arch/2, TERRA, .14)
                w.box(s, base+h-arch/2-.4, .95, .56, .4, STRIP, .2)
    course(w, z+11.35, .28, .2, TERRA)
    course(w, TERRACE-.5, .5, .3, TERRA, 1.1)
    w.box(w.length/2, TERRACE, w.length+.5, .55, .6, STRIP, 0)


def giant(w, side, bay, s, z=7.05, width=4.7, h=7.7):
    """Banking-hall window: steel lights inside a deep, patterned arch."""
    m = w.model
    r = width/2
    w.arch(s, z, width, h, DARK, .1, 14 if m.detail else 6)
    for i in range(4):
        for j in range(3):
            if occupied(side, bay*4+i, j+2):
                w.panel(s+(i-1.5)*width/4, z+.2+j*1.7, width/4-.12, 1.5, LIT, .14)
    if m.detail:
        for i in (-1, 0, 1):
            w.panel(s+i*width/4, z, .1, h-(.32 if i else .05), FRAME, .18)
        for j, thick in enumerate((.1, .1, .3, .1)):
            w.panel(s, z+(j+1)*1.62-.3, width*(1 if j < 3 else .94), thick, FRAME, .19)
    voussoirs(w, s, z+h-r, r, .72, TERRA, .45, 14 if m.detail else 6, .35 if m.detail else 0)
    if m.detail:
        voussoirs(w, s, z+h-r, r+.24, .2, DEEP, .52, 14)
    for k in (-1, 1):
        w.box(s+k*(r+.36), z, .7, .5, h-r, TERRA, .2)
        if m.detail:
            w.model.column(*w.xy(s+k*(r+.2), .34), z, .27, h-r-.5, CREAM, 7, cap=False)
            w.box(s+k*(r+.36), z+h-r-.55, .95, .72, .55, STRIP, .24)


def base(w, side, ends, centres, arches, flanks=()):
    """Granite, arches, a plain fourth floor and the ornamented fifth."""
    m = w.model
    course(w, 6.35, .5, .28, ROLL)
    for k, s in enumerate(arches):
        giant(w, side, k, s)
    for k, s in enumerate(flanks):
        for j in (0, 1):
            pane(w, side, k+30, 2+j, s, 7.8+j*3.6, 1.9, 2.3)
    for k, s in enumerate(ends+centres):
        pane(w, side, k, 4, s, 15.75, 1.95, 1.95)
        pane(w, side, k, 5, s, 18.95, 1.95, 2.05)
    course(w, 18.05, .55, .3, TERRA, .9)
    course(w, 21.45, .45, .26, TERRA, .9)
    if not m.detail:
        return
    # Cream and blue relief fields between the fifth-floor windows. The
    # figures at the end bays are reduced to plain upright panels.
    marks = sorted(ends+centres)
    for a, b in zip(marks, marks[1:]):
        c, gap = (a+b)/2, b-a-1.95
        if gap > 2.2:
            w.panel(c, 18.75, 1.5, 2.6, CREAM, .1)
            w.panel(c, 18.95, 1.0, 2.2, DEEP, .13)
            w.box(c, 19, .5, .2, 1.75, CREAM, .16)
            w.box(c, 20.75, .24, .2, .26, CREAM, .16)
        else:
            w.panel(c, 18.75, gap*.72, 2.55, CREAM, .1)
            for j in range(3):
                w.panel(c, 18.92+j*.8, gap*.36, .58, BLUE, .13)


def shop(w, s, grade, width, top=5.35, bright=False):
    m = w.model
    z = grade+.4
    w.panel(s, z, width, top-z, SHOP, .1)
    n = max(1, round(width/1.7))
    for i in range(n):
        x = s+(i+.5-n/2)*width/n
        if bright or i % 3 == 1:
            w.panel(x, z+.25, width/n-.16, top-z-1.3, LIT, .14)
        if m.detail and i:
            w.panel(s+(i-n/2)*width/n, z, .1, top-z, FRAME, .2)
    if m.detail:
        w.panel(s, top-.9, width, .12, FRAME, .2)


def street(m, park, north, south):
    """Shopfronts. Sidewalks fall from 41st Street and Park toward the bank."""
    # 42nd Street runs west from the bank: two granite portals, then glass.
    for s in (3.1, 7.7):
        north.panel(s, -1.2, 3, 6.1, SHOP, .1)
        north.panel(s, -1, 2.3, 3.7, LIT, .14)
        if m.detail:
            for k in (-1, 0, 1):
                north.panel(s+k*.95, -1.2, .1, 6.1, FRAME, .2)
    north.box(5.4, 4.15, 8.4, 1.7, .16, STEEL, .9)
    if m.detail:
        for i in range(7):
            north.box(1.6+i*1.27, 3.85, .14, 1.9, .3, STEEL, 1)
    for k in range(5):
        shop(north, 13.3+5.05*k, -.8+.17*k, 4.75, 5.1, k in (1, 3))
    north.box(23.5, 5.2, 26, .36, .85, STEEL, .14)
    for k in range(6):
        shop(south, 3.9+6.14*k, 1.25-.24*k, 4.2, bright=k in (1, 4))

    # Park Avenue, from 42nd south. Portal and paired subway doors at centre.
    middle = N-(CN+CS)/2
    for k, s in enumerate((3.6, 9.2, 15.6, 21.2, 39.8, 45.3, 50.8, 56.2)):
        shop(park, s, .1+1.2*s/59.7, 4.3, bright=k in (0, 3, 5))
    grade = .75
    park.box(middle, grade-1.5, 4.9, .7, 7.6, GRANITE, .2)
    park.box(middle, 6.05, 5.5, 1, .55, ROLL, .34)
    park.panel(middle, grade, 2.9, 4.1, SHOP, .6)
    for k in (-1, 1):
        park.panel(middle+k*.72, grade+.1, 1.25, 2.9, LIT, .64)
        park.panel(middle+k*4.6, grade, 2.3, 3.1, SHOP, .1)
        park.panel(middle+k*4.6, grade+3.25, 2.5, .55, FRAME, .13)
        if m.detail:
            park.panel(middle+k*4.6, grade+2.2, 1.6, .7, LIT, .14)
            park.box(middle+k*1.75, grade, .42, .5, 4.5, ROLL, .5)
            m.light(*park.xy(middle+k*4.6, 1.3), 3.4, 4.2, "ffd49a")
    if m.detail:
        m.light(*park.xy(middle, 2), 4.3, 6.5, "ffc987")
        for s in (3.6, 21.2, 45.3):
            m.light(*park.xy(s, 1.6), 4, 5.5, "ffcf95")
        for s in (5.4, 18.4, 28.5):
            m.light(*north.xy(s, 1.6), 3.2, 6, "ffcf95")
        for s in (10, 28.5):
            m.light(*south.xy(s, 1.6), 4, 5.5, "ffcf95")


def attic(m):
    m.prism(ATTIC, TERRACE, 91.6, BRICK, cap=False)
    for side, w in enumerate(m.walls(ATTIC)):
        n = max(2, round((w.length-1.5)/2.75))
        for i in range(n):
            s = .75+(i+.5)*(w.length-1.5)/n
            on = occupied(side+40, i, 24)
            if m.detail or on:
                w.panel(s, TERRACE+1.05, 1.5, 1.7, LIT if on else DARK, .07)
        w.box(w.length/2, 91.3, w.length+.5, .5, .3, STRIP, .05)

    def slope(d):
        return 91.6+.4*d

    for low, high in ((10.4, 27.7), (-28.5, -11.6)):
        mid, half = (low+high)/2, (high-low)/2
        top = slope(half)
        a, b, c, d = [(*p, 91.6) for p in rectangle(0, mid, 34.8, 2*half)]
        p, q = (-17.4+half, mid, top), (17.4-half, mid, top)
        m.quad(a, b, q, p, ROOF)
        m.tri(b, c, q, ROOF)
        m.quad(c, d, p, q, ROOF)
        m.tri(d, a, p, ROOF)
        if m.detail:
            for u, v in ((a, p), (d, p), (b, q), (c, q)):
                m.beam(u, v, .1, RIDGE, 4)
        # Low gabled monitor: two long dormers straddling the ridge.
        ring = rectangle(.8, mid, 19.6, 8)
        m.prism(ring, 92.4, top-.02, "8b7b6e", cap=False)
        for y1, y2 in ((mid-4.3, mid), (mid+4.3, mid)):
            u = [(-9.3, y1, top-.02), (10.9, y1, top-.02), (10.9, y2, top+.28), (-9.3, y2, top+.28)]
            m.quad(*(u if y1 < y2 else u[::-1]), ROOF)
        for side, x in ((1, 10.9), (-1, -9.3)):
            e = [(x, mid-4.3, top-.02), (x, mid+4.3, top-.02), (x, mid, top+.28)]
            m.tri(*(e if side > 0 else e[::-1]), DEEP)
        if m.detail:
            m.beam((-9.3, mid, top+.3), (10.9, mid, top+.3), .09, RIDGE, 4)
            for k in (0, 2):
                w = m.walls(ring)[k]
                for i in range(7):
                    w.panel(1.6+i*2.73, top-1.25, 1.9, .95, DARK, .06)
    # The link along the bank wall slopes only toward the court.
    m.quad((1, -11.6, 91.6), (9, -19.6, slope(8)), (9, 18.4, slope(8)), (1, 10.4, 91.6), ROOF)


def penthouse(m):
    """Brick stage with an arcade, then the later cooling plant above it."""
    plan = rectangle(12.9, -.2, 12.7, 25.6)
    m.prism(plan, 87.8, 99.8, BRICK, cap=DECK)
    walls = m.walls(plan)
    for k, w in enumerate(walls):
        w.box(w.length/2, 99.3, w.length+.4, .5, .5, TERRA, .05)
        if k % 2:
            for i in range(5):
                s = w.length/2+(i-2)*3.3
                w.arch(s, 94.9, 1.9, 3.7, DARK, .08, 8 if m.detail else 3)
                if m.detail:
                    w.box(s+1.65, 94.9, .5, .3, 3.8, TERRA, .1)
    m.box(13.4, .1, 99.8, 11, 18, 8.4, STEEL, top=DECK, bottom=False)
    plant = m.walls(rectangle(13.4, .1, 11, 18))
    for w in plant:
        w.panel(w.length/2, 101.2, w.length-.8, 2.6, LOUVRE, .05)
        if m.detail:
            for j in range(4):
                w.panel(w.length/2, 101.5+j*.62, w.length-.8, .16, STEEL, .09)
            w.panel(w.length/2, 105.1, w.length, .16, LOUVRE, .06)
            n = round(w.length/3)
            for i in range(n+1):
                w.panel(.1+i*(w.length-.2)/n, 99.8, .16, 8.4, LOUVRE, .11)
    for x in (10.75, 16.05):
        for y in (-5.7, .1, 5.9):
            m.column(x, y, 108.2, 2.35, .8, "dde0dc", 20 if m.detail else 8, cap="3d4548")
            if m.detail:
                m.column(x, y, 109.02, .5, .12, "dde0dc", 8)
                for a in range(3):
                    m.box(x, y, 109.02, 4.3, .3, .06, "c5cac8", a*1.0472, bottom=False)
    # Open pipe galleries at either end.
    for y in (-11.1, 10.8):
        m.box(13.4, y, 99.8, 8.6, 1.9, 3.1, LOUVRE, bottom=False)
        if m.detail:
            for x in (8.2, 13.4, 18.6):
                m.box(x, y+(1.3 if y > 0 else -1.3), 99.8, .24, .24, 7.4, STEEL, bottom=False)
            m.box(13.4, y+(1.3 if y > 0 else -1.3), 107, 10.6, .24, .24, STEEL)
            for x in (10.6, 15.8):
                m.box(x, y, 102.9, 2.6, 1.5, 1.1, STEEL, bottom=False)
    if m.detail:
        m.box(4.4, -13.9, 93, 1.3, 1.3, 1.5, DECK, bottom=False)


def build(m):
    plinth = rectangle(0, 0, 2*E, 2*N)
    m.prism(plinth, -3.2, 6.6, GRANITE, cap=False)
    m.prism(plinth, 6.6, COURT, BRICK, cap=False)
    m.cap([(-E, CS), (CX, CS), (CX, CN), (-E, CN)], COURT, DECK)
    m.prism(U, COURT, TERRACE, BRICK, cap=DECK)

    south, east, north, park = m.walls(plinth)
    up = m.walls(U)                       # S, E, N, NW, court N, back, court S, SW
    street(m, park, north, south)

    # Side streets: narrow end pairs, four wide pairs and eight upper arches.
    ends = [3.4, 2*E-3.4]
    eight = [E+(i-3.5)*3.05 for i in range(8)]
    wide = [(3.4, 1.3, .5)]+[(E+(i-1.5)*6.1, 2, .5) for i in range(4)]+[(2*E-3.4, 1.3, .5)]
    for side, lower, w in ((0, south, up[0]), (2, north, up[2])):
        base(lower, side, ends, eight, [E+(i-1.5)*6.1 for i in range(4)], ends)
        shaft(w, side, wide)
        crown(w, side, ends, eight)

    # Park Avenue wings, joined for seven floors across the court.
    a, b = N-CN, N-CS
    south_wing = 2*N-b
    marks = [3.4, a-3.4, b+3.4, 2*N-3.4]
    middle = [(a+b)/2+(i-2.5)*2.95 for i in range(6)]
    pairs = [a/2-1.6, a/2+1.6, b+south_wing/2-1.6, b+south_wing/2+1.6]
    base(park, 3, marks, sorted(middle+pairs),
         [a/2, *((a+b)/2+(i-1)*5.95 for i in range(3)), b+south_wing/2], marks)
    for k, s in enumerate(middle):
        for floor in (6, 7):
            pane(park, 3, k+50, floor, s, SIX+(floor-6)*RISE+.9, 1.9, 2.05)
    front = m.wall((-E, CN), (-E, CS))
    front.box(front.length/2, COURT-.35, front.length, .6, .95, TERRA, -.1)
    for side, w in ((4, up[3]), (5, up[7])):
        half = w.length/2
        flank = [3.4, w.length-3.4]
        shaft(w, side, [(3.4, 1.3, .5), (half, 2, .5), (w.length-3.4, 1.3, .5)])
        crown(w, side, flank, [half-1.5, half+1.5])

    # Court. The two long walls mirror each other about the back wall.
    run = up[4].length
    for side, w, flip in ((6, up[4], False), (7, up[6], True)):
        def at(s): return run-s if flip else s
        shaft(w, side, [(at(s), 1.45, .45) for s in (3.1, 7.6, 11.9, 16)], first=8, court=True)
        crown(w, side, [at(3.1)], sorted(at(6.9+i*3) for i in range(4)))
    back = up[5]
    c = back.length/2
    shaft(back, 8, [(c+(i-1)*5.7, 1.6, .5) for i in range(3)], first=8, court=True)
    crown(back, 8, [], [c+(i-2.5)*2.9 for i in range(6)])

    # The bank covers most of the east wall. Dress only what clears it.
    w = up[1]
    crown(w, 9, [3.4, 16.8, 41.4, 56.3], [])
    shaft(w, 9, [(3.7, 1.3, .5)], first=12)

    if m.detail:
        for i in range(3):
            s = front.length/2+(i-1)*4.6
            x, y = front.xy(s, -.6)
            if i == 1:
                flag(m, x, y, COURT, 9.5, 1.1)
            else:
                m.column(x, y, COURT, .1, 9.5, "eee7da", 6, .06)
    attic(m)
    penthouse(m)
