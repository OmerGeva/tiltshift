"""360 Madison. Madison Avenue faces +X, East 45th Street faces -Y."""
from art import clear_glass, glass, metal, warm, window

PLACE = dict(name="360 Madison Avenue", at=[-73.9781608, 40.7550922],
             angle=-29, group="tower", detail=50, anchor=[4, 2, 101.5],
             view=[0, -2, 46, 17.85, 36, -27], replace=[[0, 0, 12, 12]])

BLUE = glass("52728a")
DEEP = glass("2c4a57")
TEAL = glass("5b8583")
BAND = glass("73a0b8")
LOWBAND = glass("426671")
ALUMINUM = metal("c3c9c9")
MULLION = metal("26363f")
JOINT = metal("1c282f")
BRONZE = metal("8d8a83")
PANEL = metal("8e979b")
SEAM = metal("727c81")
STONE = "4a4f54"
PAVER = "cdc4b3"
DECK = "8d8c88"
WARM = warm("d9cfb0")
PALE = window("a9bfc4")

# Floor lines. Two shop storeys, nine to the cornice, twelve above it.
FLOORS = [11.2+3.92*i for i in range(9)] + [46.5+3.96*i for i in range(13)]


def facade(m, a, b, low, top, seed, blank=False):
    """One continuous street or yard wall, in 1.7 m panes."""
    w = m.wall(a, b)
    mid, length = w.length/2, w.length
    if blank:
        w.panel(mid, low, length, top-low, PANEL, 0)
        if m.detail:
            for z in FLOORS[::2]:
                if low+1 < z < top-1:
                    w.panel(mid, z, length, .09, SEAM, .04)
        return
    split = min(top, 46.5)
    if low < split:
        w.panel(mid, low, length, split-low, DEEP, 0)
    if top > 46.5:
        z = max(low, 46.5)
        w.panel(mid, z, length, top-z, BLUE, 0)
    count = max(1, round(length/1.7))
    pane = length/count
    for k, z in enumerate(FLOORS):
        if z < low-1.3 or z >= top-.5:
            continue
        upper = z > 46
        end = min(top, z+3.94)
        # Shadow box above each floor's vision glass.
        w.panel(mid, max(low, z), length, .82, BAND if upper else LOWBAND, .025)
        if m.detail:
            w.panel(mid, max(low, z)+.8, length, .06, MULLION, .07)
            w.panel(mid, max(low, z), length, .09, MULLION, .07)
        if end-z < 3.8:
            continue
        for j in range(count):
            # Tenants occupy short runs of adjacent panes.
            room = j//3
            key = (seed*41+k*53+room*37+k*room*19+room*room*7+k*k*5) % 97
            if key < 13 and (j+k) % 5:
                tint = WARM if key < 6 else PALE
            elif m.detail and (seed*7+k*31+j*17+j*k*3) % 23 < 5:
                tint = glass("5d8aa8" if upper else "3a5d6b")
            else:
                continue
            w.panel((j+.5)*pane, z+.9, pane-.12, 2.94, tint, .045)
    if m.detail:
        for j in range(1, count):
            w.panel(j*pane, low, .065, top-low, MULLION, .08)
    w.panel(mid, top-.14, length, .14, ALUMINUM, .09)


def fins(m, a, b, spots, low, change, top):
    w = m.wall(a, b)
    for s in spots:
        if low < change:
            w.box(s, low, .24, .34, change-low, ALUMINUM, .14)
        if top > change:
            w.panel(s, change, .17, top-change, BRONZE, .12)


def podium(m, a, b, bays, seed, start=0, end=None):
    """Greenish shop glass, broad openings and close aluminum rails."""
    w = m.wall(a, b)
    end = w.length if end is None else end
    mid, length = (start+end)/2, end-start
    w.panel(mid, 0, length, 11.2, TEAL, 0)
    w.panel(mid, 0, length, .55, STONE, .1)
    bay = length/bays
    for i in range(bays):
        s = start+(i+.5)*bay
        opening = bay*.52
        w.panel(s, .55, opening, 4.45, WARM if (i+seed) % 3 else DEEP, .06)
        for side in (-1, 1):
            w.panel(s+side*bay*.38, 1.4, bay*.13, 2.7,
                    PALE if (i+side+seed) % 4 == 0 else DEEP, .06)
        for j in range(3):
            w.panel(start+(i+(j+.5)/3)*bay, 7.15, bay*.255, 2.05,
                    WARM if (i*3+j+seed) % 5 < 3 else DEEP, .06)
        if m.detail:
            for t in (-1/6, 1/6, -.5, .5):
                w.panel(s+t*opening, .55, .1, 4.5, ALUMINUM, .13)
            w.panel(s, 4.98, opening+.1, .14, ALUMINUM, .13)
            for z in (1.5, 2.8, 4.1):
                for side in (-1, 1):
                    w.panel(s+side*bay*.38, z, bay*.24, .075, MULLION, .1)
            for j in range(6):
                w.panel(start+(i+j/6)*bay, 6.5, .075, 4.6, MULLION, .09)
    if m.detail:
        for z in (7.05, 8.15, 9.25, 10.15):
            w.panel(mid, z, length, .1, ALUMINUM, .14)
    w.box(mid, 6.1, length, .4, .34, ALUMINUM, .16)
    w.box(mid, 10.98, length, .5, .36, ALUMINUM, .2)


def entrance(m, x0, x1, y, back):
    """The recessed lobby below a glass canopy on East 45th Street."""
    top, mid, width = 6.1, (x0+x1)/2, x1-x0
    m.quad((x0, y, 0), (x0, back, 0), (x0, back, top), (x0, y, top), STONE)
    m.quad((x1, back, 0), (x1, y, 0), (x1, y, top), (x1, back, top), STONE)
    m.quad((x0, y, top), (x0, back, top), (x1, back, top), (x1, y, top), PANEL)
    m.quad((x0, y, .06), (x1, y, .06), (x1, back, .06), (x0, back, .06), DECK)
    w = m.wall((x0, back), (x1, back))
    w.panel(width/2, 0, width, top, DEEP, 0)
    for s in (.17, .83):
        w.panel(width*s, .2, width*.27, 4.3, WARM, .05)
    # Two illuminated revolving-door portals share the centre pier.
    w.box(width/2, .06, 3.9, .7, 2.9, JOINT, .4)
    for s in (-1.72, 0, 1.72):
        w.panel(width/2+s, .2, .36, 2.65, warm("f0e7cd"), .8)
    w.panel(width/2, 2.4, 3.7, .48, warm("f0e7cd"), .79)
    shop = m.wall((x0, y), (x1, y))
    shop.panel(width/2, top, width, 11.2-top, TEAL, 0)
    for j in range(4):
        shop.panel((j+.5)*width/4, 7.15, width/4-.45, 2.05,
                   DEEP if j == 2 else WARM, .06)
    shop.box(width/2, 6.1, width, .4, .34, ALUMINUM, .16)
    shop.box(width/2, 10.98, width, .5, .36, ALUMINUM, .2)
    m.box(mid, y-1.25, 4.7, width-.5, 2.1, .1, clear_glass("8fcac5"))
    for x in (x0+.25, x1-.25):
        m.box(x, y-1.25, 4.62, .12, 2.1, .26, ALUMINUM)
    m.box(mid, y-2.32, 4.62, width-.38, .12, .26, ALUMINUM)
    if m.detail:
        for j in range(1, 5):
            m.box(x0+j*width/5, y-1.25, 4.6, .08, 2.1, .1, BRONZE)
        for z in (7.05, 8.15, 9.25, 10.15):
            shop.panel(width/2, z, width, .1, ALUMINUM, .14)


def terrace(m, ring, z, outer, depth=1.0, paint=PAVER):
    """A sunken roof deck. Outer edges get a coped parapet."""
    m.cap(ring, z-depth, paint)
    n, t = len(ring), .36
    heading = []
    for i in range(n):
        (x, y), (u, v) = ring[i], ring[(i+1) % n]
        length = abs(u-x)+abs(v-y)
        heading.append(((u-x)/length, (v-y)/length))
    for i in outer:
        (x, y), (u, v), (dx, dy) = ring[i], ring[(i+1) % n], heading[i]
        px, py = heading[i-1]
        qx, qy = heading[(i+1) % n]
        s = t*round(px*dy-py*dx) if (i-1) % n in outer else 0
        e = t*round(dx*qy-dy*qx) if (i+1) % n in outer else 0
        a = (x+dx*s-dy*t, y+dy*s+dx*t)
        b = (u-dx*e-dy*t, v-dy*e+dx*t)
        m.quad((*b, z-depth), (*a, z-depth), (*a, z), (*b, z), PANEL)
        # Mitred corners keep every coping face single.
        m.quad((x, y, z), (u, v, z), (*b, z), (*a, z), ALUMINUM)


def cornice(m, a, b, z):
    w = m.wall(a, b)
    mid, length = w.length/2, w.length
    w.box(mid, z-1.25, length+.5, .55, .3, ALUMINUM, .27)
    w.panel(mid, z-.95, length, .55, BRONZE, .1)
    w.box(mid, z-.4, length+1, .85, .36, ALUMINUM, .42)


def fan(m, x, y, z, r, h, cap=JOINT):
    m.column(x, y, z, r, h, PANEL, 16, cap=cap)
    if m.detail:
        m.column(x, y, z+h, r*.22, .18, ALUMINUM, 8)
        for i in range(3):
            m.box(x, y, z+h+.04, 2*r-.2, .13, .06, ALUMINUM, i*1.0472,
                  bottom=False)


def roof(m):
    terrace(m, [(-30.7, -14.56), (-2.3, -14.56), (-2.3, -10.51),
                (-30.7, -10.51)], 35.9, (0, 3))
    terrace(m, [(-2.3, -14.56), (28.57, -14.56), (28.57, 15.9), (19.7, 15.9),
                (19.7, -5.8), (-2.3, -5.8), (-2.3, -10.51)], 46.5, (0, 1, 2, 6))
    terrace(m, [(-30.7, -10.51), (-2.3, -10.51), (-2.3, -5.8), (-12.45, -5.8),
                (-12.45, -4.2), (-30.7, -4.2)], 73.8, (0, 1, 5))
    terrace(m, [(-12.45, -5.8), (19.7, -5.8), (19.7, 15.9), (1.37, 15.9),
                (1.37, 13.1), (-1.45, 13.1), (-1.45, 9.78), (1.58, 9.78),
                (1.58, 1.5), (-2.26, 1.5), (-2.26, -4.2), (-12.45, -4.2)],
            86.1, (0, 1, 2, 3, 4, 5, 11))
    terrace(m, [(-30.7, -4.2), (-2.26, -4.2), (-2.26, 1.5), (-18.7, 1.5),
                (-18.7, 9.78), (-30.7, 9.78)], 94.7, (0, 1, 4, 5))
    # Open mechanical court behind its own tall screen.
    terrace(m, [(-18.7, 1.5), (1.58, 1.5), (1.58, 9.78), (-18.7, 9.78)],
            101.1, (0, 1, 2, 3), 3.2, DECK)
    for x in (-10.7, -5.4):
        fan(m, x, 5.7, 97.9, 1.95, 1.9, SEAM)
    m.box(-14, 3.45, 97.9, 2.5, 3.5, 1.7, PANEL, bottom=False)
    # Twin-cell cooling tower on the high west roof.
    # The planimetric layer sits 0.6 m west and 0.75 m north of the 3-D survey.
    m.box(-23.65, 2.15, 93.7, 6.9, 6.7, 4.5, "bfc3c2", bottom=False)
    for x in (-25.35, -21.95):
        fan(m, x, 2.15, 98.2, 1.55, .5)
    # Stair and elevator bulkhead on the Madison roof.
    m.box(7.5, 9.68, 85.1, 2.4, 4.85, 4.8, "d0d1cd", bottom=False)
    m.box(11.9, 10.05, 85.1, 6.4, 3.05, 4.8, "b9bdbc", bottom=False)
    if m.detail:
        m.box(-.2, 5.6, 97.9, 1.7, 5.4, 1.1, PANEL, bottom=False)
        for i in range(5):
            m.box(9.7+i*1.1, 8.1, 85.1, .8, .8, 1.5, PANEL, bottom=False)
        for i in range(6):
            m.box(-26.55+i*1.16, -1.25, 94.4, .85, .12, 2.6, SEAM, bottom=False)
        # Window-washing rig on the 45th Street terrace.
        for y in (-9.3, -8.2):
            m.beam((-13.5, y, 73.3), (-5.5, y, 73.3), .09, PANEL, 4)
        m.box(-9.5, -8.75, 73.3, 2.4, 1.4, 1, PANEL, bottom=False)


def build(m):
    s, e = -14.56, 28.57
    # Podium, with the lobby cut into East 45th Street.
    podium(m, (-30.7, s), (-13.5, s), 2, 1)
    entrance(m, -13.5, -4.5, s, s+2.4)
    m.wall((-4.5, s), (-2.3, s)).panel(1.1, 0, 2.2, 11.2, TEAL, 0)
    podium(m, (-2.3, s), (e, s), 3, 0)
    podium(m, (e, s), (e, 15.9), 3, 2)
    # Lower street walls and their aluminum cornice.
    facade(m, (-30.7, s), (-2.3, s), 11.2, 35.9, 3)
    facade(m, (-2.3, s), (e, s), 11.2, 46.5, 5)
    facade(m, (e, s), (e, 15.9), 11.2, 46.5, 8)
    facade(m, (-2.3, -10.51), (-2.3, s), 34.9, 46.5, 2)
    cornice(m, (-2.3, s), (e, s), 46.5)
    cornice(m, (e, s), (e, 15.9), 46.5)
    for a, b, spots in (((-2.3, s), (e, s), (.12, 10.3, 20.6)),
                        ((e, s), (e, 15.9), (.12, 10.15, 20.3))):
        fins(m, a, b, spots, 0, 34.72, 45.25)
        w = m.wall(a, b)
        w.panel(w.length/2, 15.02, w.length, .3, ALUMINUM, .13)
        w.panel(w.length/2, 34.56, w.length, .34, JOINT, .13)
        w.panel(w.length/2, 42.4, w.length, .34, JOINT, .13)
    fins(m, (-30.7, s), (-2.3, s), (9.5, 17.2), 11.3, 35.9, 35.9)
    # Upper volumes. The west wing advances toward 45th Street.
    facade(m, (-30.7, -10.51), (-2.3, -10.51), 34.9, 73.8, 7)
    facade(m, (-2.3, -10.51), (-2.3, -5.8), 45.5, 73.8, 4)
    facade(m, (-2.3, -5.8), (19.7, -5.8), 45.5, 86.1, 9)
    facade(m, (-12.45, -5.8), (-2.3, -5.8), 72.8, 86.1, 6)
    facade(m, (19.7, -5.8), (19.7, 15.9), 45.5, 86.1, 12)
    facade(m, (-30.7, -4.2), (-12.45, -4.2), 72.8, 94.7, 10)
    facade(m, (-12.45, -4.2), (-2.26, -4.2), 85.1, 94.7, 11)
    facade(m, (-2.26, -4.2), (-2.26, 1.5), 85.1, 94.7, 13)
    fins(m, (-30.7, -10.51), (-2.3, -10.51), (9.5, 19), 34.9, 34.9, 73.8)
    fins(m, (-2.3, -5.8), (19.7, -5.8), (1.4, 11.7), 45.5, 45.5, 86.1)
    fins(m, (19.7, -5.8), (19.7, 15.9), (10.8,), 45.5, 45.5, 86.1)
    # Lot-line and rear walls, simplified where neighbours hide them.
    facade(m, (-30.7, 9.78), (-30.7, s), 0, 34.9, 0, True)
    facade(m, (-30.7, -10.51), (-30.7, s), 34.9, 35.9, 0, True)
    facade(m, (-30.7, 9.78), (-30.7, -10.51), 34.9, 73.8, 0, True)
    facade(m, (-30.7, 9.78), (-30.7, -4.2), 73.8, 94.7, 0, True)
    facade(m, (-12.45, -4.2), (-12.45, -5.8), 72.8, 86.1, 0, True)
    facade(m, (e, 15.9), (19.7, 15.9), 0, 46.5, 0, True)
    facade(m, (19.7, 15.9), (1.37, 15.9), 0, 46.5, 0, True)
    facade(m, (19.7, 15.9), (1.37, 15.9), 46.5, 86.1, 14)
    facade(m, (1.37, 15.9), (1.37, 13.1), 0, 86.1, 0, True)
    facade(m, (1.37, 13.1), (-1.45, 13.1), 0, 86.1, 0, True)
    facade(m, (-1.45, 13.1), (-1.45, 9.78), 0, 86.1, 0, True)
    facade(m, (-1.45, 9.78), (-30.7, 9.78), 0, 11.2, 0, True)
    facade(m, (-1.45, 9.78), (-30.7, 9.78), 11.2, 94.7, 15)
    # Screen around the highest equipment.
    for a, b, low in (((-18.7, 1.5), (-2.26, 1.5), 93.7),
                      ((-2.26, 1.5), (1.58, 1.5), 85.1),
                      ((1.58, 1.5), (1.58, 9.78), 85.1),
                      ((1.58, 9.78), (-1.45, 9.78), 85.1),
                      ((-1.45, 9.78), (-18.7, 9.78), 94.7),
                      ((-18.7, 9.78), (-18.7, 1.5), 93.7)):
        w = m.wall(a, b)
        w.panel(w.length/2, low, w.length, 101.1-low, PANEL, 0)
        if m.detail:
            for z in (95.8, 96.9, 98, 99.1, 100.2):
                w.panel(w.length/2, z, w.length, .16, SEAM, .05)
    roof(m)
