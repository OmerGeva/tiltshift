"""A limestone-gridded condo tower on West 23rd, its upper floors sliding east
over the neighbour, with a garden and a separate loft wing on West 24th."""
from art import glass, metal, warm, window

# Local axes follow the street grid: +x east along 23rd, +y north to 24th.
PLACE = dict(name="Flatiron House", at=[-73.9909218, 40.7425763], angle=-28.9,
             group="tower", detail=72, view=[2, -14, 45, 18.25, 60, -28],
             anchor=[2, -14, 87], replace=[[0, 0, 7, 9]])

LIME, CLAY, SEAM = "d5cec1", "7d7065", "685c53"
BRONZE, RECESS, LEAF = "4a413b", "38332f", "5e7446"
PANES = ("4f6675", "586f7d", "465b69")
F = 60.1/18                    # a storey of the 18-storey street wall
W, E = -6.26, 6.93             # tower lot lines
S, N = -29.1, -4.5             # street line and rear wall
UW, UE, US = -4.2, 10.8, -23.8 # upper volume: west, cantilevered east, south
CANT, DECK, CROWN = 11*F, 24*F, 84.7
LW, LE, LS, LN = -7.38, 4.69, 12.0, 30.3
LOFT = 10*F


def rect(a, b, c, d):
    return [(a, c), (b, c), (b, d), (a, d)]


def occupied(i, floor, seed):
    n = (i*7349+floor*3911+seed*1571+17)*(i*13+floor*29+seed*7+3)
    return (n >> 3) % 17 in (1, 6, 9, 14)


def grid(m, wall, bays, first, last, depth, seed, end=.62, pier=.46, top=None):
    """Two-storey limestone cells holding recessed glass and planted rails."""
    z0, z1 = first*F, last*F
    top = z1 if top is None else top
    span = (wall.length-2*end-(bays-1)*pier)/bays
    mid = depth/2
    for i in range(bays+1):
        w = end if i in (0, bays) else pier
        s = end/2 if i == 0 else wall.length-end/2 if i == bays else end+i*(span+pier)-pier/2
        wall.box(s, z0, w, depth, top-z0, LIME, out=mid)
    centers = [end+span/2+i*(span+pier) for i in range(bays)]
    levels = list(range(first, last+1, 2))
    if levels[-1] != last:
        levels.append(last)
    for s in centers:
        for k in levels:
            z = min(max(k*F-.28, z0), z1-.56)
            wall.box(s, z, span, depth-.04, .56, LIME, out=mid-.02)
        if top > z1:
            wall.box(s, top-.56, span, depth-.04, .56, LIME, out=mid-.02)
    for i, s in enumerate(centers):
        for f in range(first, last):
            z = f*F
            if f == 0:
                continue
            on = occupied(i, f, seed)
            paint = window("a08a6d") if on else glass(PANES[(i+f*2+seed) % 3])
            wall.panel(s, z+.34, span*.86, F-.8, paint, .04)
            if m.detail:
                wall.panel(s+span*.08, z+.34, .1, F-.8, metal(BRONZE), .08)
                rail = depth-.14
                wall.panel(s, z+.46, span, .74, metal("5a5049"), rail)
                wall.panel(s, z+1.24, span, .07, metal(BRONZE), rail)
                wall.panel(s+span*.1*((i+f) % 3-1), z+.3, span*.68, .32, LEAF, rail+.04)
                if (f-first) % 2:
                    wall.box(s, z-.12, span, depth*.62, .34, metal(BRONZE), out=depth*.31)


def punched(m, wall, spots, floors, seed, h=1.85):
    """Single windows in the ribbed terracotta side and rear walls."""
    for f in floors:
        for i, (s, w) in enumerate(spots):
            on = occupied(i, f, seed)
            wall.panel(s, f*F+.75, w, h,
                       window("a08a6d") if on else glass(PANES[(i+f+seed) % 3]), .05)
            if m.detail:
                wall.panel(s, f*F+.75+h, w+.16, .14, metal(RECESS), .07)
                wall.panel(s-w/2-.05, f*F+.75, .1, h, metal(RECESS), .07)
                if w > 2:
                    wall.panel(s, f*F+.75, .08, h, metal(RECESS), .08)


def courses(m, wall, z0, z1):
    if m.detail:
        k = int(z0/F)+1
        while k*F < z1-.3:
            wall.panel(wall.length/2, k*F, wall.length, .1, SEAM, .02)
            k += 1


def storefront(m, wall, bays, end, pier, depth, entry):
    span = (wall.length-2*end-(bays-1)*pier)/bays
    for i in range(bays):
        s = end+span/2+i*(span+pier)
        wall.panel(s, .3, span*.9, 2.5, warm("967d61") if i in entry
                   else glass("50626c"), .05)
        if m.detail:
            wall.panel(s, .3, .1, 2.5, metal(BRONZE), .09)
            wall.panel(s, 0, span, .3, "77716a", .07)
    for i in entry:
        s = end+span/2+i*(span+pier)
        wall.box(s, 2.95, span+.3, 1.5, .22, metal(BRONZE), out=depth+.75)
        x, y = wall.xy(s, depth+.7)
        m.light(x, y, 2.8, 2.2, "ffc487", True)


def tower(m):
    # Street shaft. The limestone frame stands about a metre proud of it.
    face = S+.95
    shaft = rect(W, E, face, N)
    m.prism(shaft, 0, 18*F-.45, CLAY, cap="8d8981")
    south = m.wall((W, face), (E, face))
    south.panel(south.length/2, 0, south.length, 18*F-.45, RECESS, .015)
    grid(m, south, 4, 0, 18, .95, 1)
    storefront(m, south, 4, .62, .46, .95, (0, 3))
    east = m.wall((E, face), (E, US))
    west = m.wall((W, N), (W, face))
    rear = m.wall((E, face), (E, N))
    courses(m, rear, 7*F, CANT)
    punched(m, rear, [(7.2, 1.1), (12.5, 1.1), (18.6, 1.6)], range(7, 10), 2)
    courses(m, west, 34.5, 18*F-.45)
    punched(m, west, [(15.3, .9), (20.7, .9)], range(11, 17), 3)
    # Slim metal-and-glass bay slotted between street wall and cantilever.
    east.box(2.35, CANT+.4, 1.7, 1.15, 5.6*F, metal("49413c"), out=.575)
    for f in range(11, 16):
        east.panel(2.35, f*F+.8, 1.35, 2.5,
                   window("a08a6d") if f == 13 else glass(PANES[f % 3]), 1.19)
    if m.detail:
        east.box(1.4, CANT+.4, .16, 1.4, 5.6*F, metal("c7c8c5"), out=.7)

    # Upper volume, set back from 23rd and carried east over the next lot.
    inner = UE-.85
    m.prism(rect(UW, inner, US, N), 18*F-.45, DECK, CLAY, cap="98958d")
    m.prism(rect(W, UW, US+2.6, N), 18*F-.45, DECK, "72665c", cap="98958d")
    m.prism(rect(E, inner, US, N), CANT, 18*F-.45, CLAY, cap=False, bottom=True)
    front = m.wall((UW, US), (inner, US))
    courses(m, front, 18*F, DECK)
    punched(m, front, [(2.2, 2.3), (6.0, 1.2), (8.5, 1.2), (11.0, 1.2)], range(18, 24), 4)
    slip = m.wall((E, US), (inner, US))
    courses(m, slip, CANT, 18*F-.45)
    punched(m, slip, [(1.6, 1.2)], range(12, 18), 5)
    back = m.wall((inner, N), (W, N))
    courses(m, back, 18*F, DECK)
    punched(m, back, [(2.1, 1.7), (5.7, 1.7), (9.3, 1.7), (13.2, 1.7)], range(18, 24), 6)
    low = m.wall((E, N), (W, N))
    courses(m, low, F, 18*F-.45)
    punched(m, low, [(2.4, 1.7), (6.2, 1.7), (10.2, 1.7)], range(2, 18), 7)
    side = m.wall((W, N), (W, US+2.6))
    courses(m, side, 18*F, DECK)
    punched(m, side, [(13.0, .9)], range(18, 24), 8)

    # The same limestone grid turned toward Madison Square Park. Its top row
    # is an open frame above the roof.
    park = m.wall((inner, US), (inner, N))
    park.panel(park.length/2, CANT, park.length, DECK-CANT, RECESS, .015)
    grid(m, park, 8, 11, 24, .85, 9, end=.5, pier=.36, top=CROWN)

    # Eighteenth-floor terrace, behind the raised end of the street frame.
    m.box((W+E)/2, S+.85, 18*F-.45, E-W-.2, .5, .7, LEAF)
    if m.detail:
        z = 18*F-.45
        for x, end in ((E-.12, US), (W+.12, US+2.6)):
            m.beam((x, face, z+1.1), (x, end, z+1.1), .05, metal(BRONZE), 4)
            for k in range(5):
                y = face+(end-face)*k/4
                m.beam((x, y, z), (x, y, z+1.1), .04, metal(BRONZE), 4)
    roof(m, inner)


def roof(m, inner):
    # Bronze lattice on 23rd, and lower solid parapets on the other sides.
    n = 12 if m.detail else 4
    for i in range(n+1):
        x = UW+.12+(inner-UW-.24)*i/n
        m.box(x, US+.12, DECK, .11, .11, CROWN-DECK, metal("716259"), bottom=False)
    for z in ((DECK+1.1, DECK+2.2, DECK+3.3, CROWN-.12) if m.detail else (DECK+2.2, CROWN-.12)):
        m.box((UW+inner)/2, US+.12, z, inner-UW, .09, .12, metal("716259"))
    m.box((W+inner)/2, N+.12, DECK, inner-W, .24, 1.3, CLAY)
    m.box(W+.12, (US+2.6+N+.24)/2+.12, DECK, .24, N-US-2.9, 1.3, CLAY)
    # Planters behind the park-side frame.
    m.box(inner-.65, (US+N)/2, DECK, .8, N-US-2, .75, LEAF)
    # Equipment kept as the simple groups visible from directly above.
    m.box(5.8, -18.7, DECK, 4.6, 5.2, 3.1, "c9c5bb", top="dedbd3")
    m.box(6.0, -13.3, DECK, 4.4, 3.0, 2.6, metal("b9bdbb"))
    m.box(-1.6, -9.0, DECK, 2.7, 3.4, 2.9, metal("c5c8c5"))
    m.box(5.6, -7.4, DECK, 5.4, 2.9, 2.2, metal("8f9695"))
    for x in (4.3, 6.9):
        m.column(x, -7.4, DECK+2.2, 1.02, .4, metal("5e6667"), 12)
    m.box(-2.4, -16.2, DECK, 2.5, 4.0, 1.7, metal("a7adab"))
    if m.detail:
        m.box(1.5, -13.0, DECK+.5, 1.0, 9.6, .7, metal("b6bab6"))
        m.box(3.0, -10.6, DECK+.5, 4.0, .8, .7, metal("b6bab6"))
        for x, y in ((-2.6, -20.6), (-.4, -20.4), (1.6, -21.0), (-4.8, -13.0), (-4.8, -8.0)):
            m.box(x, y, DECK, 1.2, 1.1, 1.1, metal("9ba19f"))
        for y in (-21.5, -20.0):
            m.box(1.8, y+2.4, DECK, .9, .9, .9, metal("7f8786"))


def garden(m):
    # One-storey link with planted court, reaching the small eastern jog.
    court = [(W, N+.02), (E, N+.02), (E, 1.2), (10.6, 1.2), (10.6, 6.95),
             (LE, 6.95), (LE, LS-.02), (LW, LS-.02), (LW, 6.1), (W, 6.1)]
    m.prism(court, 0, 4.1, "77706a", cap="b9b3a6")
    m.box(-4.4, 3.8, 4.1, 2.6, 15.0, 2.8, metal("5b6d72"), top="7e8580")
    for x, y, w, d in ((3.4, -1.6, 5.6, 3.0), (7.6, 4.2, 4.6, 4.2), (1.8, 9.0, 4.8, 3.2)):
        m.box(x, y, 4.1, w, d, .55, "8f8879", top=LEAF)
    if m.detail:
        for x, y, h in ((2.0, -1.5, 3.8), (4.8, -1.8, 3.2), (7.8, 4.3, 4.3), (2.0, 9.2, 3.6)):
            m.tree(x, y, 4.6, h)


def loft(m):
    # Ten storeys. The top one steps back from 24th behind a planted terrace.
    face, step = LN-.8, LN-3.6
    m.prism(rect(LW, LE, LS, face), 0, 9*F, "a79c8e", cap="8f8c84")
    m.prism(rect(LW, LE, LS, step), 9*F, LOFT, CLAY, cap="8f8c84")
    north = m.wall((LE, face), (LW, face))
    north.panel(north.length/2, 0, north.length, 9*F, RECESS, .015)
    grid(m, north, 4, 0, 9, .8, 12)
    storefront(m, north, 4, .62, .46, .8, (1,))
    top = m.wall((LE, step), (LW, step))
    punched(m, top, [(2.2, 2.4), (6.0, 2.4), (9.8, 2.4)], (9,), 13, 2.1)
    m.box((LW+LE)/2, LN-1.1, 9*F, LE-LW-1, .5, .6, LEAF)
    south = m.wall((LW, LS), (LE, LS))
    south.panel(south.length/2, 4.2, south.length, LOFT-4.2, CLAY, .02)
    punched(m, south, [(2.0, 1.9), (4.8, 1.9), (7.6, 1.9), (10.3, 1.9)], range(2, 10), 14)
    for x, y, w, d in ((LW+.12, (LS+step)/2, .24, step-LS), (LE-.12, (LS+step)/2, .24, step-LS),
                       ((LW+LE)/2, LS+.12, LE-LW-.5, .24)):
        m.box(x, y, LOFT, w, d, 1.0, "a79c8e")
    m.box(1.9, 21.7, LOFT, 2.3, 4.6, 2.3, metal("c3c5bf"))
    m.box(1.8, 15.7, LOFT, 2.4, 3.8, 2.0, metal("cbccc6"))
    m.box(-4.7, 16.2, LOFT, 3.4, 4.2, 2.8, "938a7e")
    if m.detail:
        m.box(-1.0, 19.4, LOFT, 1.0, 8.6, .8, metal("a4aaa7"))
        for x, y in ((-1.3, 24.9), (1.4, 25.3), (-4.9, 22.8)):
            m.box(x, y, LOFT, 1.4, 1.2, 1.1, metal("8d9593"))


def build(m):
    tower(m)
    garden(m)
    loft(m)
