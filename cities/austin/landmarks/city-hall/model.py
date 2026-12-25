"""Austin City Hall · Austin, Texas.

Heights below count from the lowest survey grade, 141.5 m NAVD88. The local
ground at the anchor is GRADE higher, so Site lowers everything by that much.
"""
from art import along, ashlar, curtain, edges, glass, metal, standing_seam, turf, washed

PLACE = {'name': 'Austin City Hall',
 'at': [-97.74722964, 30.26476918],
 'angle': -16.36,
 'group': 'building',
 'order': 19,
 'view': [0, -1, 9, 18.72, 52, 42],
 'detail': 67,
 'replace': [[-2.9, 6.88, 3, 3]],
 'anchor': [0, 4, 23]}

GRADE = .7
FOOT = -2.4
STONE = ashlar("d9bf90")
CONCRETE = "d3cec0"
PAVING = "ddd4bf"
COPPER = metal("8b6655")
BRIGHT = metal("b8714a")
SOFFIT = washed("a86643")
SEAM = metal("754a3a")
ROOF = standing_seam("747a84")
ROOMS = curtain("3d5160")
DARK = glass("34444f")
STEEL = metal("a9b0b2")
SOLAR = glass("40567a")


# Planes fitted to the 2017 returns.
def west_low(x, y): return .0489*x+.0118*y+22.22
def west_high(x, y): return -.0540*x-.0126*y+21.03
def west(x, y): return min(west_low(x, y), west_high(x, y))
def east(x, y): return -.0699*x+.0018*y+20.83
def corner(x, y): return -.1637*x+21.26
def tail(x, y): return -.6366*x-.0945*y+20.16


def sheet(m, ring, height, tint, holes=()):
    """Triangulate a plan, then raise every corner to a plane."""
    first = len(m.faces)
    m.cap(ring, 0, tint, holes)
    m.faces[first:] = [(*[(x, y, height(x, y)) for x, y, _ in f[:3]], f[3])
                       for f in m.faces[first:]]


def under(m, ring, height, tint):
    sheet(m, ring, height, tint)
    n = len(ring)-2
    m.faces[-n:] = [(a, c, b, t) for a, b, c, t in m.faces[-n:]]


def skirt(m, ring, z, height, tint, skip=()):
    """Walls from a level, or a lower plane, up to a sloping roof."""
    low = z if callable(z) else lambda x, y: z
    for i, (a, b) in enumerate(edges(ring)):
        if i not in skip:
            m.quad((*a, low(*a)), (*b, low(*b)), (*b, height(*b)), (*a, height(*a)), tint)


def seams(m, wall, z, top, step=2.9):
    """Joints between copper sheets. 'top' may follow the roof."""
    if not m.detail:
        return
    n = max(1, round(wall.length/step))
    for i in range(1, n):
        s = wall.length*i/n
        high = top(*wall.xy(s)) if callable(top) else top
        wall.panel(s, z, .09, high-z, SEAM, .05)


def strip(m, wall, z, h, a=0., b=1., bay=2.4, tint=ROOMS):
    """A ribbon window. The glass and its extent match at both scales."""
    s, w = wall.length*(a+b)/2, wall.length*(b-a)
    wall.panel(s, z, w, h, tint, .09)
    if m.detail:
        n = max(1, round(w/bay))
        for i in range(1, n):
            wall.panel(s-w/2+w*i/n, z, .1, h, SEAM, .13)
        wall.box(s, z-.12, w, .22, .14, BRIGHT, .08)


def parapet(m, a, b, z, h, tint, t=.45):
    w = m.wall(a, b)
    w.box(w.length/2, z, w.length, t, h, tint, -t/2)


def louvers(m, a, b, c, d, step=.95):
    """Open steel slats from edge a-b to edge d-c, inside a frame."""
    rim = [a, b, c, d]
    for p, q in edges(rim):
        if p != q:
            m.beam(p, q, .2, STEEL, 4)
    span = max(sum((q-p)**2 for p, q in zip(u, v))**.5 for u, v in ((a, d), (b, c)))
    n = max(3, round(span/(step if m.detail else step*2)))
    half = .27/span if m.detail else .54/span
    for i in range(1, n):
        t = i/n
        m.quad(along(a, d, t-half), along(b, c, t-half),
               along(b, c, t+half), along(a, d, t+half), STEEL)


def west_block(m):
    base = [(-37, -6.5), (-9.2, -6.6), (-.6, 30.3), (-41.9, 31.1)]
    m.prism(base, FOOT, 8.2, STONE, cap=False)
    plan = [(-37.2, -6.5), (-9.1, -6.7), (-.2, 30.9), (-43.5, 31.9)]
    under(m, plan, lambda x, y: 8.2, SOFFIT)
    # The fold runs between the south and north edges.
    s, n = (-10.02, -6.69), (-19.0, 31.33)
    left, right = [plan[0], s, n, plan[3]], [s, plan[1], plan[2], n]
    well = [(-23.2, 8.1), (-23.2, 16.9), (-16.2, 16.9), (-16.2, 8.1)]
    sheet(m, left, west, ROOF, [well])
    sheet(m, right, west, ROOF)
    for a, b in edges(well):
        m.quad((*a, 20.35), (*b, 20.35), (*b, west(*b)), (*a, west(*a)), CONCRETE)
    m.cap(well[::-1], 20.35, "ddd3ba")
    for x, y in ((-21.2, 14.3), (-18.2, 10.7)):
        m.box(x, y, 20.35, 2.5, 2.7, .95, STEEL, bottom=False)
        if m.detail:
            m.column(x, y, 21.3, .85, .16, "59646a", 10)
    ring = [plan[0], s, plan[1], plan[2], n, plan[3]]
    skirt(m, ring, 8.2, west, COPPER)
    if m.detail:
        for a, b in edges(ring):
            m.beam((*a, west(*a)), (*b, west(*b)), .17, BRIGHT, 4)
    south, _, north, street = m.walls(plan)
    strip(m, south, 13.0, 1.35, .04, .72)
    strip(m, south, 17.0, 1.35, .30, .95)
    strip(m, north, 17.1, 1.35, .05, .62)
    strip(m, north, 10.5, 1.8, .06, .40)
    strip(m, street, 17.0, 1.45, .10, .93)
    seams(m, south, 12, west)
    seams(m, north, 8.2, west)
    seams(m, street, 15.4, west)
    # A copper wedge leans over each street.
    for shape, faces in (([(-3.7, 30.9), (-3.7, 33), (-18.7, 35.6), (-18.9, 31.2)], (1, 2)),
                         ([(-42.4, -4.3), (-37.4, -4.3), (-43.3, 28), (-44, 24)], (0, 3))):
        m.prism(shape, 7.6, 15.3, COPPER, cap=ROOF)
        under(m, shape, lambda x, y: 7.6, SOFFIT)
        for i in faces:
            w = m.wall(shape[i], shape[(i+1) % 4])
            strip(m, w, 12.9, .95, .04, .90)
            strip(m, w, 9.9, 1.6, .04, .96)
            seams(m, w, 7.6, 15.3)
    # Deep square openings in the limestone, a shopfront near each corner.
    _, _, north, street = m.walls(base)
    for w, bays, doors in ((north, (.44, .55, .66, .77, .88), (.20,)),
                           (street, (.40, .53, .66, .79), (.16,))):
        for k, t in enumerate(bays):
            s = w.length*t
            w.panel(s, 4.9+.22*k, 1.9, 1.55, ROOMS, .07)
            w.panel(s, 1.3, 2.1, 2.5, DARK, .07)
            if m.detail:
                w.box(s, 4.72+.22*k, 2.2, .3, .18, CONCRETE, .1)
                w.box(s, 3.8, 2.4, .3, .2, CONCRETE, .1)
        for t in doors:
            w.panel(w.length*t, .9, 9.5, 3.2, ROOMS, .07)
            w.box(w.length*t, 4.15, 10.6, 2.2, .26, STEEL, 1.1)
            if m.detail:
                for k in range(1, 5):
                    w.panel(w.length*t-4.75+1.9*k, .9, .12, 3.2, SEAM, .11)


def atrium(m):
    """Glass gable, tilted valley and the tail over Second Street."""
    a, b = (-9.1, -6.7), (3.6, -5.4)
    f, g, h = (3.85, 7.5), (3.85, 20), (-2.87, 20)
    top = {a: west(*a), b: 14.2}
    # South glass follows the falling edge of the valley roof.
    m.quad((*a, 5.2), (*b, 5.2), (*b, top[b]), (*a, top[a]), DARK)
    w = m.wall(a, b)
    slope = (top[b]-top[a])/w.length
    if m.detail:
        for i in range(1, 7):
            s = w.length*i/7
            w.panel(s, 5.2, .11, top[a]+slope*s-5.2, SEAM, .06)
    for z in (8.1, 11.2, 14.3, 17.4):
        length = min(w.length, (z+.1-top[a])/slope)
        w.panel(length/2, z, length, .16, SEAM, .07)
    for s, z in ((1.0, 11.5), (2.7, 14.6), (4.4, 8.4), (7.8, 5.5), (6.1, 11.5), (9.4, 8.4)):
        w.panel(s, z, 1.4, 1.7, ROOMS, .04)
    m.beam((*a, top[a]), (*b, top[b]), .26, BRIGHT, 4)
    # Low triangle, then a raised plate beside the east block.
    m.tri((*a, top[a]), (*b, top[b]), (*f, 16.4), ROOF)
    m.tri((*a, top[a]), (*f, 16.4), (*f, 18.9), COPPER)
    m.tri((*a, top[a]), (*f, 18.9), (*g, 19.6), ROOF)
    m.tri((*a, top[a]), (*g, 19.6), (*h, west(*h)), ROOF)
    m.quad((*g, tail(*g)), (*h, tail(*h)), (*h, west(*h)), (*g, 19.6), COPPER)
    ring = [h, g, (4.35, 45.6), (-.2, 30.9)]
    tip = .14
    def belly(x, y):
        return tail(x, y)-tip-2.15*max(0, 45.6-y)/25.6
    sheet(m, ring, tail, ROOF)
    under(m, ring, belly, SOFFIT)
    skirt(m, ring, belly, tail, BRIGHT, skip=(0,))
    # Glazed entrance under the tail.
    p, q = (3.6, 29.2), (-.6, 29.8)
    m.quad((*p, FOOT), (*q, FOOT), (*q, belly(*q)), (*p, belly(*p)), DARK)
    door = m.wall(p, q)
    door.panel(door.length/2, 1.2, 3.1, 2.8, ROOMS, .06)
    if m.detail:
        for z in (4.4, 8, 11.6):
            door.panel(door.length/2, z, door.length, .16, SEAM, .07)
        door.panel(door.length/2, 1.2, .13, 13, SEAM, .08)


def east_block(m):
    # Recessed street floor: limestone to the south, a shopfront at the corner.
    low = [(3.5, -4.4), (35, -3.4), (36, 26.4), (3.6, 28)]
    m.prism(low, FOOT, 5.1, STONE, cap=False)
    _, side, north, _ = m.walls(low)
    for w, a, b in ((side, .45, 1), (north, 0, .97)):
        s, width = w.length*(a+b)/2, w.length*(b-a)
        w.panel(s, .9, width, 4.0, DARK, .07)
        n = round(width/3.1)
        for i in range(n):
            u = s-width/2+width*(i+.5)/n
            if i % 4 in (0, 1):
                w.panel(u, 1.0, 1.5, 2.6, ROOMS, .1)
            if m.detail:
                w.panel(u-width/n/2+.08, .9, .16, 4.0, SEAM, .13)
    for t in (.12, .27):
        side.panel(side.length*t, 1.2, 1.9, 2.4, DARK, .07)

    # First projecting tray, swinging out past the corner.
    tray = [(3.5, -5), (37, -4), (38.6, 16), (41.3, 27.8), (3.7, 29.2)]
    under(m, tray, lambda x, y: 5.1, SOFFIT)
    m.sides(tray, 5.1, tray, 8.5, COPPER)
    ledge = [(36.8, 16), (38.6, 16), (41.3, 27.8), (36.8, 28.05)]
    m.sides(ledge, 8.5, ledge, 11.05, COPPER)
    m.cap(ledge, 11.05, ROOF)
    m.cap([(36.4, -4), (37, -4), (38.6, 16), (36.6, 16)], 8.5, ROOF)
    for i in (0, 1, 2, 3):
        w = m.wall(tray[i], tray[i+1])
        strip(m, w, 6.95, 1.35, .22 if i == 0 else .02, .98)
        seams(m, w, 5.1, 6.8)

    # Second box. It rises to a sloping triangular roof at the street corner.
    box = [(3.5, -4.8), (36.5, -2.8), (36.8, 31.8), (3.7, 30.3)]
    under(m, box, lambda x, y: 8.5, SOFFIT)
    m.sides(box, 8.5, box, 12.5, COPPER)
    m.cap(box, 12.5, "9d9a90")
    prow = [(36.72, 22), (36.8, 31.8), (3.7, 30.3)]
    skirt(m, prow, 12.5, corner, COPPER, skip=(2,))
    sheet(m, prow, corner, ROOF)
    south, side, north, _ = m.walls(box)
    strip(m, south, 9.7, 1.25, .22, .98)
    strip(m, side, 9.5, 1.55, .02, .53)
    strip(m, side, 11.65, 1.2, .72, .98)
    strip(m, north, 9.6, 1.9, .03, .80)
    strip(m, north, 12.6, 1.3, .03, .60)
    strip(m, north, 15.4, 1.3, .52, .80)
    seams(m, south, 10.95, 12.5)
    seams(m, side, 11.05, 12.5)
    seams(m, north, 8.5, corner)

    # Set-back glass storey and the broad roof that shades it.
    hall = [(3.8, -1.6), (32.6, .6), (33.1, 22.75), (3.8, 30.1)]
    skirt(m, hall, 12.5, east, ROOMS)
    if m.detail:
        for w in m.walls(hall)[:2]:
            for i in range(1, round(w.length/2.6)):
                w.panel(2.6*i, 12.5, .13, 6, SEAM, .05)
    roof = [(2.5, -5.3), (36, -2.2), (36.3, 21.95), (3.7, 30.2)]
    sheet(m, roof, east, ROOF)
    under(m, roof, lambda x, y: east(x, y)-.55, SOFFIT)
    skirt(m, roof, lambda x, y: east(x, y)-.55, east, BRIGHT)
    # Glass fills the step between the broad roof and the lower prow.
    a, b = prow[0], prow[2]
    m.quad((*a, corner(*a)), (*b, corner(*b)), (*b, east(*b)-.4), (*a, east(*a)-.5), DARK)
    louvers(m, (36, -2.2, 18.2), (39, -2, 17.55), (38.8, 21, 17.55), (36.3, 21.95, 18.2), 1.3)
    if m.detail:
        for i in range(8):
            t = (i+.5)/8
            x, y = along((32.8, .6), (33.1, 22.2), t)
            m.beam((x, y, east(x, y)-1.05), (38.7, y, 17.4), .17, STEEL, 4)
        for i in range(9):
            t = (i+.5)/9
            p, q = along((3.9, -1.6), (32.6, .6), t), along((2.9, -4.7), (35.8, -1.8), t)
            m.beam((*p, east(*p)-.8), (*q, east(*q)-.8), .16, SEAM, 4)


def terraces(m):
    # Two stone tiers on the west, broken by long shaded openings.
    upper = [(-35, -18.5), (-14, -18.5), (-10.4, -6.6), (-37, -6.6)]
    lower = [(-33.2, -29), (-17.7, -29.4), (-14, -18.5), (-35, -18.5)]
    for ring, top, sides in ((upper, 10.9, (0, 1, 3)), (lower, 6.6, (0, 1, 3))):
        m.prism(ring, FOOT, top, STONE, cap=PAVING)
        for i in sides:
            parapet(m, ring[i], ring[(i+1) % 4], top, 1.05, CONCRETE if i == 0 else STONE)
    w = m.wall(upper[0], upper[1])
    strip(m, w, 7.5, 1.9, .06, .90)
    w = m.wall(lower[0], lower[1])
    strip(m, w, 3.2, 1.9, .08, .66)
    for i in range(4):
        m.wall(lower[1], lower[2]).panel(1.9+2.3*i, 1.4, .75, 2.5, DARK, .07)
    for x, y, z, w, d in ((-31.6, -14.0, 10.9, 5.2, 6.2), (-29.6, -22.0, 6.6, 4.4, 3.2),
                          (-27.0, -26.9, 6.6, 9.4, 3.0)):
        m.box(x, y, z, w, d, .62, STONE, top=turf("7c8f52"), bottom=False)
    for x, y, z, h in ((-32.7, -12.3, 11.5, 3.5), (-30.2, -15.5, 11.5, 3.9),
                       (-29.6, -22, 7.2, 3.6), (-29.8, -26.8, 7.2, 2.7), (-24.5, -26.9, 7.2, 3)):
        m.tree(x, y, z, h, "oak")

    # Entrance court, with a deck over the doors.
    deck = [(-12.2, -12.5), (2.4, -12.5), (2.5, -5.6), (-10.4, -6.6)]
    m.prism(deck, FOOT, 5.7, STONE, cap=PAVING)
    w = m.wall(deck[0], deck[1])
    w.panel(w.length/2, .6, 12.6, 3.7, DARK, .07)
    for i in range(6):
        s = 2.05+2.1*i
        if i in (1, 2, 4):
            w.panel(s, .7, 1.7, 2.7, ROOMS, .1)
        if m.detail:
            w.panel(s+1.02, .6, .14, 3.7, STEEL, .13)
    parapet(m, deck[0], deck[1], 5.7, .95, CONCRETE, .3)
    louvers(m, (-13.8, -19.6, 9.2), (2.3, -19.6, 9.2), (2.3, -12.6, 9.2), (-12, -12.6, 9.2))
    louvers(m, (-17.3, -28.8, 4.9), (-17.1, -28.9, 4.9), (1.9, -20.2, 5.6), (-14.3, -20.0, 5.6))
    w = m.wall((-17.3, -29.0), (1.9, -20.4))
    w.box(w.length/2, 4.75, w.length, .22, .85, STEEL)
    m.light(-5, -17, 4.6, 7, "ffd09a")

    # Planted limestone shelf below the east block.
    shelf = [(13.6, -13.4), (36.3, -13.4), (37, -4), (13.6, -5)]
    m.prism(shelf, FOOT, 7.35, STONE, cap=PAVING)
    for i in (0, 1):
        parapet(m, shelf[i], shelf[i+1], 7.35, .75, STONE)
    m.box(29.8, -9.8, 7.35, 10.5, 4.4, .6, STONE, top=turf("7c8f52"), bottom=False)
    for x, y, h in ((26.5, -9.7, 2.1), (33.2, -9.8, 2.7)):
        m.tree(x, y, 7.9, h, "oak")
    w = m.walls(shelf)[0]
    for t in (.16, .72, .86):
        w.panel(w.length*t, 1.0, 2.3, 2.7, DARK, .07)


def amphitheater(m):
    # Broad seats descend toward the lake below the solar roof.
    m.prism([(2.4, -17), (13.4, -17), (13.6, -5), (2.5, -5.5)], FOOT, 6.75, STONE, cap=PAVING)
    n = 13 if m.detail else 7
    run = 19.5/n
    for i in range(n):
        y = -17-run*(i+.5)
        m.box(7.9, y, FOOT, 11, run, 6.75-6.0*(i+1)/n-FOOT, "d9d2c2", bottom=False)
    for x in (2.2, 13.6):
        a, b = x-.3, x+.3
        p = [(a, -36.8, 1.4), (b, -36.8, 1.4), (b, -17, 7.5), (a, -17, 7.5)]
        m.quad(*p, CONCRETE)
        for (u, v, w), (k, l, o) in zip(p, p[1:]+p[:1]):
            m.quad((u, v, FOOT), (k, l, FOOT), (k, l, o), (u, v, w), STONE)
    if m.detail:
        for x in (4.2, 11.4):
            m.rail([(x, -36, 1.8), (x, -17.4, 7.6)], .06, STEEL, 4)
    # Three connected planes: steep glass, a short level link, then the canopy.
    m.box(4.8, -16.7, 6.75, 4.5, 6.4, 5.05, CONCRETE, bottom=False)
    m.box(8.9, -17, 9.25, 3.7, 6.2, .3, STEEL, top=SOLAR)
    for a, b, c, d, z0, z1, rows, cols in ((2.5, 10.7, -13.9, -5.35, 9.75, 19.95, 7, 6),
                                           (2.1, 10.6, -36, -20, 4.45, 9.4, 8, 5)):
        k = .24
        m.quad((a, c, z0), (b, c, z0), (b, d, z1), (a, d, z1), SOLAR)
        m.quad((a, d, z1-k), (b, d, z1-k), (b, c, z0-k), (a, c, z0-k), STEEL)
        ring = [(a, c, z0), (b, c, z0), (b, d, z1), (a, d, z1)]
        for p, q in edges(ring):
            m.beam(p, q, .17, STEEL, 4)
        rise = (z1-z0)/(d-c)
        t = .05/(1+rise*rise)**.5
        def at(x, y):
            return (x, y-rise*t, z0+rise*(y-c)+t)
        for i in range(1, cols):
            x = a+(b-a)*i/cols
            if m.detail or i % 2:
                m.quad(at(x-.06, c), at(x+.06, c), at(x+.06, d), at(x-.06, d), STEEL)
        for i in range(1, rows if m.detail else 1):
            y = c+(d-c)*i/rows
            m.quad(at(a, y-.06), at(b, y-.06), at(b, y+.06), at(a, y+.06), STEEL)
    for y in (-32, -23.5):
        z = 4.45+(y+36)*4.95/16
        for x in (3.1, 9.7):
            m.box(x, y, FOOT, .55, .55, z-.55-FOOT, CONCRETE, bottom=False)
        m.box(6.35, y, z-.72, 8.2, .42, .42, STEEL)
    m.light(6.4, -29, 2.6, 4.6, "ffce95")


def build(m):
    west_block(m)
    atrium(m)
    east_block(m)
    terraces(m)
    amphitheater(m)
    m.faces[:] = [(*[(x, y, z-GRADE) for x, y, z in f[:3]], f[3]) for f in m.faces]
    m.lights[:] = [(x, y, z-GRADE, *rest) for x, y, z, *rest in m.lights]
    m.trees[:] = [(x, y, z-GRADE, *rest) for x, y, z, *rest in m.trees]
