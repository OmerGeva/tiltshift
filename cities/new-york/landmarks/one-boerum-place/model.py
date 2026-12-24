"""A pale brick wedge: notched tower over a lower prow and a street-hugging base."""
from math import atan2, cos, hypot, pi, sin
from art import along, brick, edges, glass, leaf, metal, pavers, warm, window

PLACE = dict(name="One Boerum Place", at=[-73.9887442, 40.6915802], angle=0,
             group="tower", order=140, detail=84, view=[-1, 0, 36, 17.75, 58, 142],
             anchor=[0, 0, 86], replace=[[0, 0, 5, 5]])

BRICK, BAND, COPING = brick("ded7cb"), brick("d5cdc0"), metal("6c665f")
PANE, FRAME, SOFFIT = glass("4d6b80"), metal("4d565b"), "b9b3a9"
DECK, STUCCO, STEEL = pavers("cdc7ba"), "e6e1d6", metal("a9b0b1")
ROOMS = [window("7d8078"), warm("7a7468"), window("6d7880")]

SECOND, THIRD, RISE = 5.5, 9.7, 3.422
PODIUM = THIRD+4*RISE       # Six storeys to the first terrace.
SHOULDER = PODIUM+6*RISE    # Twelve storeys at the south prow.
CROWN = PODIUM+14*RISE      # A taller last storey ends at the recorded 76.2 m.
ROOF = 76.2

# Counterclockwise rings. The lot line steps around two low corner shops.
N, W0, BEND = (5.24, 32.9), (-7.8, 7.0), (-11.72, -.77)
PROW, TIP, R0, EAST = (-21.13, -33.65), (-17.96, -35.54), (13.56, -5.68), (17.2, -2.2)
LOT = [(11.2, 1.55), (4.42, 5.85), (8.1, 13.02), (15.35, 27.1)]
BASE = [N, W0, BEND, PROW, TIP, R0, EAST, *LOT]
# The wing stops against the tower, just inside its outer brick plane.
WING = [W0, BEND, PROW, TIP, R0, (9.6, -3.2), (-5.0, 6.6)]
TOWER = [(19.2, 23.15), (4.2, 30.9), (-5.35, 7), (-10.8, -18.6), (-7.9, -20.6),
         (14.6, .7), (9.68, 5.03)]
PLANT = [(12.4, 12.4), (4.6, 16.2), (-2.6, 3.4), (-5, -8), (-1.4, -10.7), (12, 1.7), (8.8, 5.2)]


def inset(ring, d):
    """Offset each side inward and intersect the neighbouring lines."""
    out = []
    for i, b in enumerate(ring):
        a, c = ring[i-1], ring[(i+1) % len(ring)]
        u, v = ((q[0]-p[0], q[1]-p[1]) for p, q in ((a, b), (b, c)))
        lu, lv = hypot(*u), hypot(*v)
        n = (-u[1]/lu, u[0]/lu)
        k = (-v[1]/lv, v[0]/lv)
        s = d/(1+n[0]*k[0]+n[1]*k[1])
        out.append((b[0]+s*(n[0]+k[0]), b[1]+s*(n[1]+k[1])))
    return out


def lit_room(floor, j, seed):
    k = (floor*37+j*53+floor*j*11+seed*29) % 41
    return ROOMS[k % 3] if k < 5 else None


def grid(m, a, b, levels, pitch, seed, *, pier=.78, band=.86, lights=True, dark=None):
    """Brick piers and spandrels in front of a recessed sheet of glass.

    The band around level index `dark` becomes a recessed metal spandrel, so
    the storeys above and below it read as one tall window.
    """
    w = m.wall(a, b)
    length = w.length
    n = max(1, round(length/pitch))
    step = (length-pier)/n
    low, high = levels[0], levels[-1]
    for j in range(n+1):
        s = pier/2+j*step
        for x, near, far in ((s-pier/2, -.36, 0), (s+pier/2, 0, -.36)):
            m.quad(w.pt(x, low, near), w.pt(x, low, far),
                   w.pt(x, high, far), w.pt(x, high, near), BRICK)
        w.panel(s, low, pier, high-low, BRICK, 0)
    mid, wide = length/2, length-.1
    for f, z in enumerate(levels[:-1]):
        top = levels[f+1]
        # The bottom half band is a sill. The top half is the next lintel.
        for y, h, k in ((z, band*.45, f), (top-band*.55, band*.55, f+1)):
            w.panel(mid, y, wide, h, *((FRAME, -.24) if k == dark else (BAND, -.05)))
        y = z+band*.45
        if m.detail and f != dark:
            m.quad(w.pt(mid-wide/2, y, -.05), w.pt(mid+wide/2, y, -.05),
                   w.pt(mid+wide/2, y, -.36), w.pt(mid-wide/2, y, -.36), BAND)
        head = top-band*.55
        for j in range(n):
            s = pier+(step-pier)/2+j*step
            tint = lit_room(round(z), j, seed) if lights else None
            if tint:
                w.panel(s, y, step-pier, head-y, tint, -.31)
            if m.detail:
                w.panel(s+(step-pier)*(.2 if j % 2 else -.2), y, .1, head-y, FRAME, -.26)


def coping(m, a, b, z, h=.55):
    w = m.wall(a, b)
    w.box(w.length/2, z, w.length+.12, .5, h, COPING, -.18)


def storeys(low, count):
    return [low+i*RISE for i in range(count+1)]


def open_floors(m, ring, levels):
    """Concrete slabs with visible soffits in the open corner rooms."""
    for z in levels:
        m.prism(ring, z-.4, z+.12, SOFFIT, bottom=True)


def balcony(m, a, b, z, out, back, h=1.05):
    """Rounded brick balcony tray. a-b lies on the facade, counterclockwise."""
    w = m.wall(a, b)
    r = .75
    ring = [w.xy(0, -back)]
    for cx, first in ((r, pi), (w.length-r, 1.5*pi)):
        for i in range(4 if m.detail else 2):
            t = first+i*pi/2/(3 if m.detail else 1)
            ring.append(w.xy(cx+r*cos(t), out-r-r*sin(t)))
    ring.append(w.xy(w.length, -back))
    m.prism(ring, z-.38, z+h, BRICK, cap=False)
    under = [(x, y, z-.38) for x, y in ring]
    for p, q in zip(under[1:], under[2:]):
        m.tri(under[0], q, p, SOFFIT)
    inner = inset(ring, .2)
    m.cap(ring, z+h, BAND, [inner[::-1]])
    m.sides(inner[::-1], z+.1, inner[::-1], z+h, BAND)
    m.cap(inner, z+.1, DECK)


def planter(m, a, b, z, n, off):
    w = m.wall(a, b)
    for j in range(n):
        s = w.length*(j+.5)/n
        w.box(s, z, min(2.2, w.length/n*.6), .75, .55, "8b867c", -off, top=leaf("6f8f55"))
        if j % 2 == 0:
            m.column(*w.xy(s, -off), z+.5, .62, 1.3, leaf("5f8450"), 6, .25)


def build(m):
    # Street level through level six. Glass sits behind the masonry grid.
    m.prism(inset(BASE, .36), -2, PODIUM, PANE, DECK)
    front = [(N, W0), (W0, BEND), (BEND, PROW), (TIP, R0), (R0, EAST), (LOT[3], N)]
    for i, (a, b) in enumerate(front):
        grid(m, a, b, [.5, SECOND, THIRD], 5.0, i+3, pier=.95, band=1.0, lights=i in (0, 2, 5))
        w = m.wall(a, b)
        w.panel(w.length/2, -2, w.length, 2.5, BAND, 0)
        grid(m, a, b, storeys(THIRD, 4), 2.15 if i in (0, 5) else 2.5, i,
             pier=1.1 if i in (0, 5) else .95)
    # Solid party walls, with two rows of windows above the neighbours.
    for i, (a, b) in enumerate(zip([EAST]+LOT, LOT)):
        w = m.wall(a, b)
        w.panel(w.length/2, -2, w.length, THIRD+2*RISE+2, BRICK, 0)
        grid(m, a, b, storeys(THIRD+2*RISE, 2), 2.7, i+9, pier=1.35, band=1.35)
    w = m.wall(PROW, TIP)
    w.panel(w.length/2, -2, w.length, THIRD+2, BRICK, 0)
    w.panel(w.length/2, .4, 2.5, 3.6, PANE, .05)
    for a, b in ((LOT[3], N), (N, W0), (R0, EAST), (EAST, LOT[0])):
        coping(m, a, b, PODIUM)

    # South prow: twelve storeys, ending in a stack of open corner rooms.
    west, east = along(PROW, BEND, .068), along(TIP, R0, .055)
    cut = [W0, BEND, west, east, *WING[4:]]
    core = inset(cut, .36)
    m.prism(core, PODIUM, SHOULDER, PANE, cap=False)
    m.cap(inset(WING, .3), SHOULDER+.14, DECK)
    # Slabs run back into the glass so no gap opens behind the corner rooms.
    prow_rooms = [along(PROW, BEND, .11), PROW, TIP, along(TIP, R0, .09)]
    open_floors(m, inset(prow_rooms, .3), storeys(PODIUM, 6)[1:])
    for i, (a, b) in enumerate(((W0, BEND), (BEND, PROW), (TIP, R0))):
        grid(m, a, b, storeys(PODIUM, 6), 2.5, i+1, pier=.95, band=.95)
        coping(m, a, b, SHOULDER)
    a, b = WING[4], WING[5]
    grid(m, a, b, storeys(PODIUM, 6), 2.4, 19, pier=.95)
    coping(m, a, b, SHOULDER)
    # The short north return where the wing steps out from the tower.
    a, b = WING[-1], W0
    grid(m, a, b, storeys(PODIUM, 6), 3, 23, pier=.95, band=.95, lights=False)
    coping(m, a, b, SHOULDER)
    grid(m, PROW, TIP, storeys(THIRD, 10), 3.2, 0, pier=.5, band=1.05, lights=False)
    coping(m, PROW, TIP, SHOULDER)
    for z in (SECOND, THIRD):
        balcony(m, along(PROW, TIP, -.12), along(PROW, TIP, 1.18), z, 2.4, .0)

    # Main tower. Its east bays float beyond the lot line over the shops.
    nw, sw, se = TOWER[1], TOWER[3], TOWER[4]
    n1, n2 = along(nw, TOWER[0], .25), along(nw, TOWER[2], .1)
    s1, s2 = along(sw, TOWER[2], .13), along(se, TOWER[5], .1)
    core = inset([TOWER[0], n1, n2, TOWER[2], s1, s2, *TOWER[5:]], .36)
    floors = storeys(PODIUM, 14)+[ROOF]
    m.prism(core, PODIUM, ROOF, PANE, cap=False)
    soffit = PODIUM-1.1
    m.sides(TOWER, soffit, TOWER, PODIUM, BRICK)
    # Two convex halves of the notched plan, facing down.
    for part in ([TOWER[6], *TOWER[:3]], [TOWER[6], *TOWER[2:6]]):
        for p, q in zip(part[1:], part[2:]):
            m.tri((*part[0], soffit), (*q, soffit), (*p, soffit), SOFFIT)
    # Broad openings face Boerum Place. The east sides have narrow punched ones.
    faces = ((TOWER[0], n1, 2.3, 1.0), (n2, TOWER[2], 2.45, .9), (TOWER[2], sw, 2.45, .9),
             (se, TOWER[5], 2.45, 1.05), (TOWER[5], TOWER[6], 1.65, .8),
             (TOWER[6], TOWER[0], 2.25, 1.1))
    for i, (a, b, bay, pier) in enumerate(faces):
        grid(m, a, b, floors, bay, i+5, pier=pier, band=1.0, dark=len(floors)-2)
    grid(m, sw, se, floors, 3.5, 0, pier=.5, band=1.05, lights=False)
    tower_rooms = [along(sw, TOWER[2], .18), sw, se, along(se, TOWER[5], .145)]
    open_floors(m, inset(tower_rooms, .3), floors[1:-1])
    # The rounded balconies wrap an open northwest corner below a roof frame.
    for z in floors[:-2]:
        balcony(m, along(n1, nw, .04), along(n1, nw, .99), z+.38, 1.15, 1.7)
    open_floors(m, inset([n1, nw, n2], .1), [CROWN])
    m.prism([n1, nw, n2], ROOF-.95, ROOF, BRICK, cap=False, bottom=True)
    m.cap(TOWER, ROOF, DECK)
    for a, b in edges(TOWER):
        coping(m, a, b, ROOF, .8)

    # Stucco screen around a recessed plant deck, open to the sky.
    top, well = ROOF+8.2, ROOF+4.4
    inner = inset(PLANT, .35)
    m.prism(PLANT, ROOF, top, STUCCO, cap=False)
    m.cap(PLANT, top, COPING, [inner[::-1]])
    m.sides(inner[::-1], well, inner[::-1], top, "c9c4b9")
    m.cap(inner, well, "787b79")
    axis = atan2(.688, .726)+.33
    m.box(-1.6, -5.6, well, 4.2, 4.0, 2.6, STEEL, axis, bottom=False)
    m.box(.3, .4, well, 5.6, 2.3, 2.3, "d8cda9", axis, bottom=False)
    m.box(3.7, -1.4, well, 6.4, 2.5, 2.1, STEEL, axis, bottom=False)
    m.box(5.5, 10.0, well, 4.0, 3.2, 1.9, "d6d8d5", axis, bottom=False)
    w = m.wall(PLANT[-1], PLANT[0])
    w.panel(w.length*.62, top-4.6, 3.4, 3.4, FRAME, .06)

    # Terraces: pergola on Fulton Street, planting at the prow and parapets.
    if m.detail:
        for u, v in ((-1.05, 0), (1.05, 0)):
            x, y = -1.6+u*cos(axis), -5.6+u*sin(axis)
            m.column(x, y, well+2.6, .82, .35, "4b5355", 10)
        for u in (-.9, .9):
            m.column(5.5+u*cos(axis), 10+u*sin(axis), well+1.9, .6, .2, "4b5355", 8)
        slope = atan2(-7.75, 15)
        for i in range(9):
            q = (i-4)*.6
            m.box(9.2-q*sin(slope), 23.2+q*cos(slope), ROOF+2.7, 5.4, .16, .2, FRAME, slope)
        for u in (-2.5, 2.5):
            for v in (-2.3, 2.3):
                m.box(9.2+u*cos(slope)-v*sin(slope), 23.2+u*sin(slope)+v*cos(slope),
                      ROOF, .18, .18, 2.7, FRAME, slope, bottom=False)
        planter(m, TOWER[2], sw, ROOF, 5, 1.1)
        planter(m, se, TOWER[5], ROOF, 5, 1.1)
        planter(m, TIP, R0, SHOULDER, 9, 1.0)
        planter(m, along(N, W0, .2), W0, PODIUM, 5, .85)
        for p in ((-14.8, -27.5), (-12.6, -24.6)):
            m.box(*p, SHOULDER, 1.8, .9, .5, "8f7d66", axis)
    m.light(*m.wall(N, W0).xy(9, 1.4), 4.2, 8, "ffc98a")
    m.light(*m.wall(LOT[3], N).xy(5, 1.4), 4.2, 7, "ffc98a")
