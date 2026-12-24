"""Paddock Building, 101 Tremont Street, Boston.

Original massing over the city's roof survey. Local +x runs southeast along
Bromfield Street, +y faces Bosworth Street and -x faces Tremont Street.
"""
from art import brick, metal, glass, warm, edges

# Survey outline of the main roof, taken as the drip line of the cornice.
# Counterclockwise from the Bromfield Street rear corner. Edges 1 to 3 are
# the light court, 5 is Bosworth, 6 is Tremont and 7 is Bromfield.
ROOF = [(19.57, -9.20), (19.61, -1.97), (17.89, -1.96), (17.86, 1.44),
        (19.58, 1.43), (19.57, 9.08), (-18.72, 9.15), (-19.96, -9.17)]
COURT = (1, 2, 3)
PLACE = dict(name="Paddock Building", at=[-71.06088265, 42.35713528], angle=-32.7,
             group="building", view=[-3, -1, 19, 18.75, 60, 92], detail=60,
             anchor=[0, 0, 48], replace=[[tuple(p) for p in ROOF]])

BRICK = brick("99503d")
PIER = brick("a35a46")
STONE = "ded3bf"
IRON = "4b4a4f"
IRON_TRIM = "5e5c61"
COPPER = metal("9dbcab")
COPPER_DARK = metal("7d9f90")
ROOFING = "8b8d8b"
PALE = "c9ccc8"
STEEL = metal("a3a9a9")
DARK = glass("3a4a55")
SHOP = glass("44525a")
ROOMS = (warm("46545c"), warm("4d585c"))

BASE = 8.35      # top of the iron storefront
STOREY = 3.42    # nine brick storeys above it
UPPER = 9
SHAFT = BASE + UPPER*STOREY
DECK = 41.7      # surveyed main roof
LIP = 42.2
FOOT = -3.2      # below the falling Bromfield Street grade


def inset(d, court=0.):
    """Offset the outline inward, with a separate offset in the light court."""
    lines = []
    for i, ((x, y), (u, v)) in enumerate(edges(ROOF)):
        size = ((u-x)**2+(v-y)**2)**.5
        dx, dy = (u-x)/size, (v-y)/size
        t = court if i in COURT else d
        lines.append((x-dy*t, y+dx*t, dx, dy))
    out = []
    for (x, y, dx, dy), (u, v, ex, ey) in zip(lines[-1:]+lines[:-1], lines):
        t = ((u-x)*ey-(v-y)*ex)/(dx*ey-dy*ex)
        out.append((x+t*dx, y+t*dy))
    return out


WALL = inset(.75)


def occupied(side, floor, bay):
    """A fixed, scattered set of rooms. Both detail levels share it."""
    n = side*7919+floor*3571+bay*1237+1
    n = (n ^ (n >> 5))*2654435761 & 0xffffffff
    n = (n ^ (n >> 13))*1274126177 & 0xffffffff
    n = (n >> 16) % 100
    return ROOMS[n % 2] if n < 20 else None


def layout(w, side):
    """Window centres, corner pavilion flags and pier lines for one front."""
    L = w.length
    if side == 6:
        end, step = 4.35, (L-8.7)/3
        spots = [(end*.5, True), (L-end*.5, True)]
        spots += [(end+step*(i+.5), False) for i in range(3)]
        return sorted(spots), [end+step*i for i in range(4)]
    end, rear = 5.1, 6.0
    step = (L-end-rear)/5
    spots = [(end*.5, True), (L-rear*.5-1.02, True), (L-rear*.5+1.02, True)]
    for i in range(5):
        c = end+step*(i+.5)
        spots += [(c-1.14, False), (c+1.14, False)]
    piers = [end+step*i for i in range(6)]
    if side == 5:    # this wall starts at the rear, away from Tremont Street
        return sorted(spots), piers
    return sorted(spots), piers


def front(m, w, side):
    """The nine brick storeys of a street front."""
    L = w.length
    # Bosworth runs from the rear to Tremont, so mirror it.
    at = (lambda s: L-s) if side == 5 else (lambda s: s)
    spots, piers = layout(w, side)
    for s in piers:
        w.box(at(s), BASE, .46, .3, SHAFT-BASE, PIER, .04)
    for f in range(UPPER):
        z = BASE+f*STOREY
        if f:
            w.box(L/2, z-.17, L+.26, .3, .3, STONE, .02)
        for j, (s, corner) in enumerate(spots):
            x = at(s)
            room = occupied(side, f, j)
            if m.detail:
                w.panel(x, z+.44, 1.46, 2.25, "4a3733", .03)
            w.panel(x, z+.5, 1.26, 2.12, room or DARK, .055)
            if not m.detail:
                continue
            w.panel(x, z+1.53, 1.26, .09, "3c3a3b", .085)
            if corner:
                w.panel(x, z+2.62, 1.58, .2, PIER, .085)
                w.panel(x, z+2.55, .3, .52, STONE, .12)
            else:
                w.box(x, z+2.62, 1.68, .2, .34, STONE, .06)


def storefront(m, w, side):
    """Two dark storeys of shop windows below a deep iron moulding."""
    L = w.length
    at = (lambda s: L-s) if side == 5 else (lambda s: s)
    if side == 6:
        stops, upper, lower = [.0, L], [8], [6]
    else:
        end, rear = 5.1, 6.0
        step = (L-end-rear)/5
        stops = [0]+[end+step*i for i in range(6)]+[L]
        upper = [2, 3, 2, 3, 2, 3, 3]
        lower = [2, 3, 3, 2, 3, 2, 2]
    for s in stops:
        s = min(L-.45, max(.45, s))
        w.box(at(s), FOOT, .9, .36, 7.35-FOOT, IRON_TRIM, .1)
    w.box(L/2, 4.02, L, .34, .75, IRON_TRIM, .08)
    for i, (a, b) in enumerate(zip(stops, stops[1:])):
        lo = a+(.95 if a == 0 else .55)
        hi = b-(.95 if b == L else .55)
        n = upper[i]
        for j in range(n):
            c = lo+(hi-lo)*(j+.5)/n
            room = occupied(side+7, i, j)
            w.panel(at(c), 5.05, (hi-lo)/n-.26, 1.95, room or DARK, .05)
            if m.detail:
                w.panel(at(c), 6.42, (hi-lo)/n-.26, .08, IRON, .08)
        n = lower[i]
        # The rear of the Bosworth Street side is mostly closed service bays.
        closed = side == 5 and i >= 4
        for j in range(n):
            c = lo+(hi-lo)*(j+.5)/n
            if closed:
                if m.detail:
                    w.panel(at(c), .1, (hi-lo)/n-.3, 3.4, IRON_TRIM, .06)
                continue
            lit = (i*3+j*2+side) % 5 == 0
            w.panel(at(c), .42, (hi-lo)/n-.16, 3.36, ROOMS[1] if lit else SHOP, .05)
            if m.detail:
                w.panel(at(c), 3.02, (hi-lo)/n-.16, .1, IRON, .08)
    # Stepped moulding between the shops and the brickwork.
    w.box(L/2, 7.35, L+.3, .36, .42, IRON_TRIM, .05)
    w.box(L/2, 7.77, L+.9, .7, .28, IRON, .1)
    if m.detail:
        w.box(L/2, 8.05, L+.45, .42, .3, IRON_TRIM, .06)
    if side == 6:
        w.box(L/2, 3.72, L-2.2, 1.35, .24, "37363a", .7)
        if m.detail:
            for s in (L*.42, L*.58):
                w.panel(s, .18, .14, 3.4, STEEL, .11)
            w.panel(L/2, .18, L*.16, .16, STEEL, .11)
            for s in (L*.25, L*.75):
                m.light(*w.xy(s, 1.6), 3.3, 5, "ffbf84")


def band(m, lower, z, upper, top, paint):
    """A cornice course. The light court has a plain brick parapet instead."""
    for i, ((a, b), (c, d)) in enumerate(zip(edges(lower), edges(upper))):
        m.quad((*a, z), (*b, z), (*d, top), (*c, top), BRICK if i in COURT else paint)


def crown(m):
    """Frieze, stone moulding and the green cornice with its cresting."""
    m.sides(inset(.62), SHAFT-.1, inset(.62), SHAFT+.28, STONE)
    m.cap(inset(.62), SHAFT+.28, STONE)
    m.prism(WALL, SHAFT+.28, 40.55, BRICK, cap=False)
    low, mid, out = inset(.55), inset(.4), inset(.02)
    band(m, low, 40.2, mid, 40.55, STONE)
    band(m, mid, 40.55, out, 41.2, COPPER_DARK)
    band(m, out, 41.2, out, 41.62, COPPER)
    back = inset(.55)
    band(m, out, 41.62, inset(.16), LIP, COPPER)
    band(m, inset(.16), LIP, back, LIP-.02, COPPER)
    m.sides(back[::-1], DECK, back[::-1], LIP-.02, COPPER_DARK)
    m.cap(back, DECK, ROOFING)
    if not m.detail:
        return
    for i, w in enumerate(m.walls(inset(.13))):
        if i in COURT:
            continue
        n = max(3, round(w.length/1.05))
        for j in range(n):    # small upright leaves along the edge
            s = w.length*(j+.5)/n
            a, b = w.pt(s-.27, LIP-.03, .03), w.pt(s+.27, LIP-.03, .03)
            c, d = w.pt(s, LIP-.03, -.2), w.pt(s, LIP+.36, -.04)
            m.tri(a, b, d, COPPER)
            m.tri(b, c, d, COPPER)
            m.tri(c, a, d, COPPER)
        n = max(4, round(w.length/.85))
        if i in (5, 6, 7):
            for j in range(n):    # brackets below the overhang
                w.box(w.length*(j+.5)/n, 40.62, .2, .34, .42, COPPER, -.2)


def rooftop(m):
    # Surveyed tiers: the tall enclosure, chiller, low rear deck and hatch.
    m.box(-9.72, -.06, DECK, 5.31, 6.8, 46.9-DECK, "777a7a", top="595d5f", bottom=False)
    m.box(8.56, 5.27, DECK, 6.8, 2.13, 1.5, "b9b4a9", top="918d84", bottom=False)
    m.prism([(12.2, -4.24), (18.6, -4.22), (18.6, -2.77), (17.3, -2.77), (17.3, 2.24),
             (12.2, 2.24)], DECK, 42.1, "7e8080", ROOFING)
    m.box(17.0, 3.13, DECK, 1.4, 1.85, 44.3-DECK, "8b8781", top=PALE, bottom=False)
    # Placed by eye. The survey leaves these out.
    m.box(-3.7, 2.0, DECK, 3.6, 1.9, .75, PALE, bottom=False)
    m.box(1.8, -6.1, DECK, 4.3, 2.7, 1.5, "a9aaa6", top="6f7475", bottom=False)
    m.box(6.6, -5.9, DECK, 4.0, 3.5, 2.7, "85817b", top="787b7a", bottom=False)
    if not m.detail:
        return
    for x in (-11.0, -8.44):
        for y in (-1.72, 1.6):
            m.box(x, y, 46.9, 2.05, 2.75, .1, "3f4549", bottom=False)
    for w in m.walls([(-12.375, -3.46), (-7.065, -3.46), (-7.065, 3.34), (-12.375, 3.34)]):
        for z in (42.9, 44.2, 45.5):
            w.panel(w.length/2, z, w.length-.5, .1, "5f6364", .04)
        w.panel(w.length/2, 46.66, w.length, .24, STEEL, .05)
    for i in range(5):
        for y in (4.78, 5.76):
            m.column(5.85+i*1.355, y, 43.2, .41, .1, "33383b", 10, cap="282d30")
    for i in range(3):
        for y in (1.55, 2.45):
            m.box(-4.86+i*1.16, y, DECK+.75, .96, .74, .06, glass("8ea3a8"), bottom=False)
    for x, y in ((.7, -6.0), (2.0, -6.0), (3.1, -6.1)):
        m.box(x, y, DECK+1.5, .95, 1.25, .5, "dedfda", bottom=False)
    m.box(6.6, -5.9, 44.4, 1.25, 2.7, .16, PALE, bottom=False)
    m.box(18.05, -4.0, DECK, 1.05, 1.05, 1.3, BRICK, top="343638", bottom=False)
    for x, y in ((14.0, -7.0), (15.6, -7.2)):
        m.box(x, y, DECK, 1.05, 1.5, .85, "b5b5ae", bottom=False)
    for i in range(9):    # walkway pads
        m.box(-3.2+i*1.75, (-.1, -.7)[i % 2], DECK, .95, .62, .05, "686c6c", bottom=False)
    m.beam((10.7, 4.0, 41.95), (10.7, -7.2, 41.95), .07, PALE, 4)


def back(m):
    """The rear is plain brick. Its few openings are illustrative."""
    walls = m.walls(WALL)
    for side, spots in ((0, (3.4,)), (2, (.9, 2.5)), (4, (3.3,))):
        w = walls[side]
        for f in range(UPPER):
            z = BASE+f*STOREY
            for j, s in enumerate(spots):
                if z < 9:
                    continue
                room = occupied(side+20, f, j)
                w.panel(s, z+.7, 1.0, 1.75, room or DARK, .05)
                if m.detail:
                    w.panel(s, z+.56, 1.2, .14, STONE, .07)
                    w.panel(s, z+1.55, 1.0, .08, "3c3a3b", .08)


def build(m):
    m.prism(WALL, FOOT, BASE, IRON, cap=False)
    m.prism(WALL, BASE, SHAFT, BRICK, cap=False)
    walls = m.walls(WALL)
    # The rear walls stay brick down to the ground, beside the low neighbour.
    for i in (0, 1, 2, 3, 4):
        w = walls[i]
        w.panel(w.length/2, FOOT, w.length, BASE-FOOT, BRICK, .02)
    for side in (5, 6, 7):
        storefront(m, walls[side], side)
        front(m, walls[side], side)
    crown(m)
    rooftop(m)
    back(m)
