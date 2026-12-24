"""Villas on Nueces · seven-story student housing at 2207 Nueces St, Austin.

An L of pale stucco over a limestone-colored block base. X runs away from
Nueces St and Y runs north, away from W 22nd St.
"""
from art import ashlar, clear_glass, glass, warm

PLACE = dict(name="Villas on Nueces", at=[-97.7435657, 30.2856073], angle=-5.35,
             group="building", view=[-5, -9, 15, 19.15, 44, 40], detail=60,
             replace=[[0, 0, 3, 3]], anchor=[0, 0, 30])

BASE, THIRD, TERRACE, SEVENTH, ROOF, PARAPET, TOWER = 4.8, 8.4, 18.75, 22.2, 25.75, 26.45, 29.0
STOREY = 3.45
WEST, EAST, NORTH, COURT = -20.6, 17.1, 33.3, -18.7
ARM, SOUTH = -1.1, -44.1
# Three garden bays come before the block pavilion. Terraces are one narrow room deep.
SPLIT = COURT-3*3.9
SETBACK = 3.6
BACK_W, BACK_S = WEST+SETBACK, SOUTH+SETBACK

STUCCO, TRIM, BRONZE, FRAME = "dccfb9", "f3eee2", "51463f", "aeb4b0"
BLOCK = ashlar("cfc4ae")
MEMBRANE, STEEL = "d2d0c8", "7d8683"
DARK, ROOM = glass("394c57"), warm("596468")


def inset(ring, d):
    """Offset an axis-aligned counterclockwise ring toward its inside."""
    out = []
    for i, (x, y) in enumerate(ring):
        dx = dy = 0
        for (ax, ay), (bx, by) in ((ring[i-1], (x, y)), ((x, y), ring[(i+1) % len(ring)])):
            if abs(ay-by) < 1e-6:
                dy = d if bx > ax else -d
            else:
                dx = -d if by > ay else d
        out.append((x+dx, y+dy))
    return out


def rim(m, ring, top, low, width=.36, lip=.24):
    """Coping and the inner face of a parapet around a sunken roof."""
    inner = inset(ring, width)
    m.sides(ring, top, ring, top+lip, TRIM)
    m.cap(ring, top+lip, TRIM, holes=[inner])
    m.sides(inner[::-1], low, inner[::-1], top+lip, STUCCO)


def lived_in(seed):
    return (seed*37 + seed*seed*11) % 23 < 5


def opening(m, w, u, z, width, h, seed, panes=2, out=.06):
    """The occupied rooms stay the same at both levels of detail."""
    paint = ROOM if lived_in(seed) else DARK
    if not m.detail:
        w.panel(u, z, width, h, paint, out+.04)
        return
    w.panel(u, z-.08, width+.2, h+.16, FRAME, out)
    pitch = width/panes
    for i in range(panes):
        w.panel(u-width/2+(i+.5)*pitch, z, pitch-.1, h, paint, out+.05)


def bay(m, w, u, z, floors, seed, width=2.5, panes=2):
    """One dark recessed-looking strip of windows between pale piers."""
    w.panel(u, z+.25, width, floors*STOREY-.5, BRONZE, .05)
    for i in range(floors):
        opening(m, w, u, z+.85+i*STOREY, width-.65, 1.85, seed+i*7, panes, .1)


def band(m, w, z, a=0, b=None, h=.3, depth=.36):
    b = w.length if b is None else b
    w.box((a+b)/2, z, b-a, depth, h, TRIM)


def storefront(m, w, a, b, n, seed):
    step = (b-a)/n
    for i in range(n):
        u = a+(i+.5)*step
        paint = ROOM if (i+seed) % 4 == 1 else DARK
        w.panel(u, .25, step-.75, 3.5, paint, .07)
        if m.detail:
            w.panel(u, 2.95, step-.75, .11, FRAME, .12)
            w.panel(u, .25, .1, 2.7, FRAME, .12)


def terrace_edge(m, w, n):
    """Square piers with glass guards between them."""
    step = w.length/n
    for i in range(n+1):
        u = min(max(i*step, .32), w.length-.32)
        w.box(u, TERRACE, .6, .55, 1.3, STUCCO, -.3, top=TRIM)
        if m.detail and i < n:
            w.panel((i+.5)*step, TERRACE+.15, step-.62, .9, clear_glass("a9c5c8"), -.3)
            w.box((i+.5)*step, TERRACE+1.06, step-.6, .07, .07, STEEL, -.3)


def condensers(m, a, b, n):
    """A straight run of small rooftop units, one low strip from far away."""
    (x0, y0), (x1, y1) = a, b
    if not m.detail:
        m.box((x0+x1)/2, (y0+y1)/2, ROOF, abs(x1-x0)+.6, abs(y1-y0)+.6, .6, "b4b7b3", bottom=False)
        return
    for i in range(n):
        t = i/(n-1)
        m.box(x0+(x1-x0)*t, y0+(y1-y0)*t, ROOF+.12, .78, .78, .85, "9ba19f",
              top="5d6464", bottom=False)


def build(m):
    lower = [(WEST, COURT), (ARM, COURT), (ARM, SPLIT), (EAST, SPLIT), (EAST, NORTH), (WEST, NORTH)]
    upper = [(BACK_W, COURT), (ARM, COURT), (ARM, BACK_S), (EAST, BACK_S), (EAST, NORTH), (BACK_W, NORTH)]
    # Proportions judged by eye: a slot a third of the way in, with a half-length notch.
    cx, cy = BACK_W+(EAST-BACK_W)/3, (COURT+NORTH)/2
    well = [(cx-4, cy-3), (cx, cy-3), (cx, cy-6), (cx+4, cy-6), (cx+4, cy+6), (cx, cy+6), (cx, cy+3), (cx-4, cy+3)]

    # Massing. The block-faced end pavilion on W 22nd carries the arm's front.
    m.sides(lower, -1.5, lower, THIRD, BLOCK)
    m.sides(lower, THIRD, lower, TERRACE, STUCCO)
    m.cap([(WEST, COURT), (BACK_W, COURT), (BACK_W, NORTH), (WEST, NORTH)], TERRACE, "b9ab95")
    x, w = (ARM-.2+EAST)/2, EAST-ARM+.2
    m.box(x, (SOUTH+SPLIT)/2, -1.5, w, SPLIT-SOUTH, TERRACE+1.5, BLOCK, top="b9ab95", bottom=False)
    m.sides(upper, TERRACE, upper, PARAPET, STUCCO)
    m.cap(upper, ROOF, MEMBRANE, holes=[well])
    rim(m, upper, PARAPET, ROOF)

    # The notched light well drops to a shared court over the parking levels.
    m.sides(well[::-1], THIRD, well[::-1], ROOF+.3, "cfc3af")
    m.cap(well, THIRD, "a99d8a")
    curb = inset(well, -.35)
    m.sides(curb, ROOF, curb, ROOF+.3, TRIM)
    m.cap(curb, ROOF+.3, TRIM, holes=[well])
    m.light(cx, cy, THIRD+1.5, 4, "ffc98c")
    if m.detail:
        m.column(cx+2, cy-3.5, THIRD, 1.2, .75, "d9d5ca", 12, cap="6fb2bd")
        for f in range(5):
            for j, y in enumerate((2, 6, 10)):
                m.wall((cx+4, cy+6), (cx+4, cy-6)).panel(y, THIRD+.85+f*STOREY, 1.3, 1.8,
                    ROOM if lived_in(f*3+j+80) else DARK, .06)

    # Stair towers rise through the setbacks and stop above the roof.
    # The northwest one fills the outline's own corner jogs.
    m.box(-17.2, 30.1, -1.5, 7.3, 6.2, TOWER+1.5, BLOCK, top=MEMBRANE, bottom=False)
    m.box(-17.2, 30.1, TOWER, 7.6, 6.4, .25, TRIM)
    ty, tl = (SPLIT+BACK_S)/2-.1, SPLIT-BACK_S+.2
    m.box(.8, ty, TERRACE-.1, 4.4, tl, TOWER-TERRACE+.1, BLOCK, top=MEMBRANE, bottom=False)
    m.box(.8, ty, TOWER, 4.7, tl+.3, .25, TRIM)
    tower_w = m.wall((-20.85, 33.2), (-20.85, 27))
    tower_s = m.wall((ARM-.3, -30.45), (ARM-.3, SOUTH))
    for i in range(6):
        opening(m, tower_w, 3.1, 5.6+i*STOREY, .95, 1.7, 21+i, 1)
    arm_low = m.wall((ARM-.2, SPLIT), (ARM-.2, SOUTH))
    for i in range(5):
        w = arm_low if i < 3 else tower_s
        opening(m, w, 5.3, 10.1+i*STOREY, 1.5, .62, 41+i*3, 1)

    # Nueces St: eleven paired-window bays between piers over the shop level.
    west = m.wall((WEST, 27), (WEST, COURT))
    n, step = 11, west.length/11
    for i in range(n):
        u = (i+.5)*step
        bay(m, west, u, THIRD, 3, 3+i*5)
        opening(m, west, u, 5.6, 2, 1.75, 50+i*3)
        if m.detail:
            west.box(i*step+(.25 if i == 0 else 0), THIRD+.3, .5, .4, 3*STOREY-.5, STUCCO, .06)
    storefront(m, west, .4, 34.4, 8, 0)
    # Garage door by the old house, then the canopied entrance mid-block.
    west.panel(39.8, 0, 6, 3.7, "5c5a55", .07)
    if m.detail:
        for i in range(6):
            west.panel(39.8, .45+i*.58, 5.8, .07, "85827a", .11)
    m.box(-21.35, 6.9, 4.1, 1.8, 7, .3, STEEL)
    band(m, west, BASE-.28)
    band(m, west, THIRD-.05)
    band(m, west, TERRACE-.3)
    terrace_edge(m, west, n)

    # W 22nd St: three narrow bays in the block pavilion.
    south = m.wall((ARM-.2, SOUTH), (EAST, SOUTH))
    for i in range(3):
        u = 4.6+i*5.35
        bay(m, south, u, THIRD, 3, 31+i*6, 2.1)
        opening(m, south, u, 5.5, 3, 1.85, 90+i*4, 3)
    storefront(m, south, .6, south.length-.4, 4, 2)
    for z in (BASE-.28, THIRD-.05, TERRACE-.3):
        band(m, south, z)
    terrace_edge(m, south, 4)
    side = m.wall((EAST, SOUTH), (EAST, BACK_S))
    terrace_edge(m, side, 1)

    # Set-back sixth and seventh floors with a slim metal eyebrow.
    back = m.wall((BACK_W, 27), (BACK_W, COURT))
    for i in range(n):
        u = (i+.5)*step
        opening(m, back, u, TERRACE+.15, 1.9, 2.3, 60+i*5)
        opening(m, back, u, SEVENTH+.75, 1.25, 1.75, 71+i*3, 1)
    back.box(back.length/2, SEVENTH-.1, back.length, 1.1, .22, STEEL, .55)
    front = m.wall((3, BACK_S), (EAST, BACK_S))
    for i in range(3):
        u = 2.5+i*4.5
        opening(m, front, u, TERRACE+.15, 1.9, 2.3, 12+i*5)
        opening(m, front, u, SEVENTH+.75, 1.25, 1.75, 17+i*4, 1)
    front.box(front.length/2, SEVENTH-.1, front.length, 1.1, .22, STEEL, .55)

    # Five full floors of bays wrap the garden of the older corner house.
    court = m.wall((WEST, COURT), (ARM, COURT))
    inner = m.wall((ARM, COURT), (ARM, SPLIT))
    for i in range(4):
        bay(m, court, 6+i*3.75, THIRD, 5, 101+i*9, 2.35)
    for i in range(3):
        bay(m, inner, 2.05+i*3.85, THIRD, 5, 141+i*9, 2.35)
    for i in range(1, 5):
        if m.detail or i in (1, 3):
            z = THIRD-.05 if i == 1 else THIRD+(i-1)*STOREY-.12
            band(m, court, z, h=.24, depth=.3)
            band(m, inner, z, h=.24, depth=.3)
    court.panel(3.2, 5.6, 1.8, 1.7, DARK, .08)

    # The rear faces a narrow gap. Its regular openings are illustrative.
    east = m.wall((EAST, BACK_S), (EAST, NORTH))
    for i in range(16):
        for f in range(5):
            if i < 2 and f < 3:
                continue
            opening(m, east, 2.8+i*4.5, THIRD+.85+f*STOREY, 1.8, 1.75, 160+i*7+f*3)
    pavilion = m.wall((EAST, SOUTH), (EAST, SPLIT))
    for f in range(3):
        for u in (4, 9.4):
            opening(m, pavilion, u, THIRD+.85+f*STOREY, 1.8, 1.75, 200+f*5+round(u))
    band(m, east, THIRD-.05, SPLIT-BACK_S)

    # Roof: long condenser runs, vents and loungers seen from overhead.
    # Double runs follow the rear corridor, with single runs across each end.
    aisle = BACK_W+(EAST-BACK_W)*.75
    for x in (aisle-.75, aisle+.75):
        condensers(m, (x, NORTH-10), (x, COURT+5), 26)
        condensers(m, (x, COURT-2), (x, SOUTH+10), 11)
    condensers(m, (BACK_W+6, NORTH-8), (aisle-2, NORTH-8), 13)
    condensers(m, (BACK_W+4, COURT+10), (aisle-5, COURT+10), 13)
    if m.detail:
        for i in range(5):
            m.box(11.8+i*.8, -20.8, ROOF, .22, 1.2, .5, "aeb2ae", bottom=False)
        for i, y in enumerate((24, 19.5, 17, 11.5, 5, -3, -9.5, -14.5)):
            m.column(BACK_W-1.75, y, TERRACE, .55, .55, "eeeae0", 9, .68)
        for x in (5, 9, 13):
            m.column(x, BACK_S-1.8, TERRACE, .55, .55, "eeeae0", 9, .68)

    for y in (20, 7, -5):
        m.light(-22.2, y, 3.2, 4.5, "ffc588")
    m.light(8, -45.4, 3.2, 4.5, "ffc588")
