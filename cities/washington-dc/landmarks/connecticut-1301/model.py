"""1301 Connecticut Avenue, a wedge-shaped brick office block of 1917.

The plan narrows to a one-bay prow above a low limestone pavilion. Tan brick
faces Connecticut Avenue and the south end of 18th Street. The north end of
the 18th Street front is dark red brick with limestone pilasters.
"""
from math import cos, sin, pi, hypot
from art import ashlar, brick, edges, glass, metal, rectangle, warm
from details import roundel

# Surveyed roof outline, metres from the site point, counterclockwise. The
# south wall of the tower is inferred, since the outline includes the pavilion.
PLAN = [(2.73, -28.05), (7.84, -26.6), (7.63, -20.96), (8.81, -20.97), (8.87, -6.91),
        (7.7, -6.91), (7.71, -3.49), (7.01, -3.57), (7.13, -1.29), (7.33, 3.66),
        (8.51, 3.66), (8.6, 19.08), (7.35, 19.08), (7.34, 24.54), (-16.05, 14.1)]
PAVILION = [(2.36, -28.24), (4.44, -32.94), (8.04, -32.06), (7.84, -26.6), (2.73, -28.05)]
PENTHOUSE = [(.6, -14), (4.8, -13.2), (4.8, 21.2), (-12, 13.6)]
WELL = [(-1.4, 11.6), (4.45, 11.6), (4.45, 20.65), (-1.4, 17.95)]

PLACE = dict(
    name="1301 Connecticut Avenue", at=[-77.0419215, 38.9076572], angle=0,
    group="building", detail=58, replace=[PLAN],
    view=[-1, -5, 13, 18.55, 55, 14],
)

BASE, STOREY, ATTIC, DECK, RIM = 5.4, 3.35, 22.15, 25.75, 26.2
ROOF, TOP = 29.0, 32.3

tan, red = brick("ba8358"), brick("8c4a3b")
stone, trim = ashlar("d8cbb0"), "e9dfc8"
shade, frame = "bfb196", "e6dfcf"
gravel, white = "b3a48c", "e2ded4"
coping = "cdd1c8"
awning = "23694f"
dark = [glass("3d4d5b"), glass("475866"), glass("33434f"), glass("536471")]
shop = glass("2f3a3f")
rooms = [warm("50565a"), warm("5a5853")]
till = warm("4c4a43")

# PLAN edges: 0 prow, 1-7 tan part of 18th Street, 8-12 red part, 13 party
# wall, 14 Connecticut Avenue. Edges 2, 4, 6, 9 and 11 are short returns.

def offset(ring, amounts):
    """Move each edge of a counterclockwise ring outward and mitre the corners."""
    lines = []
    for ((x, y), (u, v)), d in zip(edges(ring), amounts):
        n = hypot(u-x, v-y)
        dx, dy = (u-x)/n, (v-y)/n
        lines.append((x+dy*d, y-dx*d, dx, dy))
    out = []
    for i, (x, y, dx, dy) in enumerate(lines):
        p, q, a, b = lines[i-1]
        cross = a*dy-b*dx
        if abs(cross) < .12:
            out.append((x, y))
        else:
            t = ((x-p)*dy-(y-q)*dx)/cross
            out.append((p+a*t, q+b*t))
    return out


def band(m, out, z, top, paint):
    """A string course on the street fronts, flush on the party wall."""
    ring = offset(PLAN, [0 if i == 13 else out for i in range(len(PLAN))])
    m.sides(ring, z, ring, top, paint)
    for i, ((a, b), (c, d)) in enumerate(zip(edges(PLAN), edges(ring))):
        if i != 13:
            m.quad((*c, top), (*d, top), (*b, top), (*a, top), paint)


def windows(length, n, width=1.12, margin=.35):
    step = (length-2*margin)/n
    return [(margin+step*(i+.5), width) for i in range(n)]


def bays_of(i, length):
    """Window positions by facade. Paired and narrow bays follow the frontage."""
    if i == 0:
        return [(length/2, 1.15)]
    if i == 1:
        return windows(length, 3)
    if i == 5:
        return [(length/2, 1.12)]
    if i == 7:
        return windows(length, 2, .82, .12)
    if i == 8:
        return windows(length, 2, 1.2)
    if i == 3:
        return windows(length, 7)
    if i == 10:
        return [(length*t, w) for t, w in ((.09, 1.2), (.235, 1.2), (.37, .72), (.49, 1.2),
                                          (.61, .72), (.755, 1.2), (.905, 1.2))]
    if i == 12:
        return windows(length, 2, 1.15, .5)
    if i == 14:
        return windows(length, 24, 1.05, .3)
    return []


def pane(wall, s, z, w, h, seed, out=.06):
    """One double-hung sash. The same rooms are occupied at both scales."""
    hashed = (seed*7919+seed*seed*31) % 101
    paint = rooms[seed % 2] if hashed < 15 else dark[hashed % 4]
    if wall.model.detail:
        wall.panel(s, z-.09, w+.2, h+.18, frame, out)
        wall.panel(s, z-.2, w+.34, .13, trim, out+.06)
    wall.panel(s, z, w, h, paint, out+.04)
    if wall.model.detail:
        wall.panel(s, z+h*.49, w, .07, frame, out+.08)


def storeys(m, wall, i, tone):
    places = bays_of(i, wall.length)
    is_red = tone is red
    for k, (s, w) in enumerate(places):
        arched = (i == 14 and k % 3 == 0) or i == 0 or (i == 1 and k == 0) \
            or (i == 3 and k in (1, 5)) or (i == 5)
        for j in range(5):
            z = BASE+STOREY*j+(.5 if j == 0 else .85)
            h = 2.25 if j == 0 else 1.8
            if j == 0 and arched and m.detail:
                wall.panel(s, z-.2, w+.62, h+.62, stone, .028)
                wall.box(s, z+h+.36, w+.85, .24, .16, trim, .1)
            pane(wall, s, z, w, h, i*37+k*11+j*5)
        z = ATTIC+.72
        if m.detail:
            if is_red and w > 1:
                wall.panel(s, ATTIC+.4, w+.6, 2.55, red, .06)
            elif arched:
                wall.arch(s, ATTIC+.38, w+.82, 2.95, trim, .05, 8)
                wall.arch(s, ATTIC+.38, w+.6, 2.84, shade, .1, 8)
            elif not is_red:
                wall.panel(s, z+2.0, w*.8, .34, shade, .06)
        pane(wall, s, z, w, 1.8, i*37+k*11+31, .14)
        if is_red and m.detail:
            wall.panel(s, BASE+.12, w+.85, 3.1, shade, .03)


def ground(m, wall, i):
    n = wall.length
    if i == 14:
        # Eight arched shopfronts with a small door and plaque between them.
        step = (n-.6)/24
        for k in range(8):
            s = .3+step*(3*k+2)
            glow = till if k in (1, 4, 5) else shop
            if m.detail:
                wall.arch(s, .1, 3.06, 4.36, trim, .04, 10)
            wall.arch(s, .1, 2.6, 4.13, glow, .075, 10 if m.detail else 5)
            hood(wall, s, 2.83, 1.35, .95)
            d = .3+step*(3*k+.5)
            wall.panel(d, .1, 1.05, 2.45, shop, .06)
            if m.detail:
                wall.panel(d, 3.35, 1.25, .95, white, .05)
                wall.panel(s, .1, .09, 2.7, frame, .1)
    elif i in (1, 3, 5, 7):
        count = {1: 3, 3: 7, 5: 1, 7: 1}[i]
        for k in range(count):
            s = n*(k+.5)/count
            lit = i == 3 and k in (1, 2, 5)
            wall.panel(s, .1, 1.28, 2.7, till if lit else shop, .06)
            if m.detail:
                wall.panel(s, .1, .07, 2.7, frame, .09)
                if i != 3:
                    wall.panel(s, 3.55, 1.1, .7, metal("8d9794"), .05)
        if i == 3:
            # The shallow stone shelf on brackets below the second storey.
            wall.box(n/2, 4.55, n-.5, .95, .55, stone, .48, top=trim)
            if m.detail:
                for k in range(8):
                    wall.box(.7+(n-1.4)*k/7, 4.0, .34, .62, .55, trim, .31)
    elif i in (8, 10, 12):
        count = {8: 2, 10: 5, 12: 2}[i]
        for k in range(count):
            s = n*(k+.5)/count
            if m.detail:
                wall.arch(s, .1, 1.95, 3.62, trim, .04, 8)
            wall.arch(s, .1, 1.65, 3.45, till if (i+k) % 4 == 0 else shop, .075,
                      8 if m.detail else 4)


def hood(wall, s, z, r, out):
    """Blank domed canvas awning, a quarter of an ellipsoid."""
    m = wall.model
    n, rows = (8, 3) if m.detail else (4, 1)
    # Rows climb from the curved front hem to the crown at the wall.
    def rib(j, k):
        a, b = pi*j/n, pi/2*k/rows
        return wall.pt(s+r*cos(a)*cos(b), z+r*sin(b), .09+out*sin(a)*cos(b))
    for k in range(rows):
        for j in range(n):
            a, b, c, d = rib(j+1, k), rib(j, k), rib(j, k+1), rib(j+1, k+1)
            if k == rows-1:
                m.tri(a, b, c, awning)
            else:
                m.quad(a, b, c, d, awning)


def tower(m):
    for i, wall in enumerate(m.walls(PLAN)):
        tone = red if 8 <= i <= 12 else tan
        half, n = wall.length/2, wall.length
        if i == 13:
            wall.panel(half, -2, n, RIM+2, tan, 0)
            continue
        wall.panel(half, -2, n, BASE+2, stone, 0)
        wall.panel(half, BASE, n, ATTIC-BASE, tone, 0)
        wall.panel(half, ATTIC, n, RIM-ATTIC, stone, 0)
        storeys(m, wall, i, tone)
        ground(m, wall, i)
        if tone is red and m.detail and i in (8, 10, 12):
            # Limestone pilasters mark the second storey and the attic.
            places = [s for s, _ in bays_of(i, n)]
            stops = [.24]+[(a+b)/2 for a, b in zip(places, places[1:])]+[n-.24]
            for s in stops:
                wall.panel(s, BASE+.1, .4, 3.15, stone, .1)
                wall.panel(s, ATTIC+.3, .3, 2.85, trim, .1)
            wall.panel(half, BASE+3.25, n, .22, stone, .14)
    for z, top, out, paint in ((BASE-.18, BASE+.12, .14, trim), (ATTIC-.05, ATTIC+.27, .16, trim),
                               (25.3, 25.68, .3, stone), (25.68, 26.02, .58, trim),
                               (26.02, RIM, .66, coping)):
        if m.detail or z > 24 or z == ATTIC-.05:
            band(m, out, z, top, paint)
    # Parapet and gravel terrace round the penthouse.
    inner = offset(PLAN, [-.38]*len(PLAN))
    m.cap(PLAN, RIM, coping, [inner[::-1]])
    m.sides(inner[::-1], DECK, inner[::-1], RIM, white)
    m.cap(inner, DECK, gravel)
    prow = m.walls(PLAN)[0]
    if m.detail:
        for side in (-1, 1):
            s = prow.length/2+side*1.62
            prow.arch(s, ATTIC+.72, .62, 1.75, shade, .06, 6)
            roundel(prow, s, ATTIC+2.72, .3, shade, trim, .05, .08, 12)


def pavilion(m):
    m.prism(PAVILION, -2, 4.55, stone, gravel)
    walls = m.walls(PAVILION)
    for i, count in ((0, 2), (1, 1), (2, 2)):
        wall = walls[i]
        step = wall.length/count
        for k in range(count):
            s = step*(k+.5)
            w = step-.95
            wall.panel(s, .45 if i != 1 else .1, w, 3.1 if i != 1 else 3.45, till if i == 1 or (i == 2 and k == 1) else shop, .06)
            if m.detail:
                for t in range(1, 4):
                    wall.panel(s+w*(t/4-.5), .45, .07, 3.1, "39443f", .09)
                for t in range(1, 4):
                    wall.panel(s, .45+3.1*t/4, w, .07, "39443f", .095)
        for k in range(count+1):
            s = min(max(step*k, .33), wall.length-.33)
            wall.box(s, -2, .66, .3, 7, stone, .08, top=trim)
        wall.box(wall.length/2, 4.15, wall.length+.2, .34, .5, trim, .06)
    if m.detail:
        for x, y in PAVILION[1:3]:
            m.box(x, y, 5, .5, .5, .42, trim)


def rooftop(m):
    # The set-back eighth storey encloses an open mechanical well.
    m.sides(PENTHOUSE, DECK, PENTHOUSE, ROOF+.35, white)
    rim = offset(PENTHOUSE, [-.3]*4)
    m.cap(PENTHOUSE, ROOF+.35, trim, [rim[::-1]])
    m.sides(rim[::-1], ROOF, rim[::-1], ROOF+.35, white)
    m.cap(rim, ROOF, "a99c88", [WELL[::-1]])
    m.sides(WELL[::-1], DECK+.3, WELL[::-1], ROOF, "8c8a83")
    m.cap(WELL, DECK+.3, "77756f")
    if m.detail:
        for wall in m.walls(PENTHOUSE):
            count = max(1, round(wall.length/2.6))
            step = wall.length/count
            for k in range(count):
                wall.panel(step*(k+.5), DECK+.75, step-.4, 1.95, "d3cfc4", .06)
    # Cooling unit and frames in the well.
    m.box(1.7, 15.5, DECK+.3, 2.1, 6.2, 2.7, metal("7e8a8e"), top="59656a")
    if m.detail:
        for y in (13.6, 15.5, 17.4):
            m.column(1.7, y, DECK+3, .78, .18, "3f4a4f", 12)
        for y in (13.0, 18.0):
            m.beam((-1.4, y, ROOF+.12), (4.45, y, ROOF+.12), .1, metal("77878a"), 4)
    # Elevator bulkhead, aligned with Connecticut Avenue.
    turn = .42
    plan = rectangle(-2.6, 5.1, 6.6, 7.3, turn)
    m.sides(plan, ROOF, plan, TOP, white)
    lip = offset(plan, [-.25]*4)
    m.cap(plan, TOP, trim, [lip[::-1]])
    m.sides(lip[::-1], TOP-.3, lip[::-1], TOP, white)
    m.cap(lip, TOP-.3, "afa28d")
    if m.detail:
        for wall in m.walls(plan):
            for z in (30.0, 30.9, 31.6):
                wall.panel(wall.length/2, z, wall.length-.5, .09, "b9b6ad", .06)
        for x, y in ((-3.4, 6.3), (-1.7, 4.2), (-3.1, 3.9)):
            m.column(x, y, TOP-.3, .19, .28, metal("8f9a9b"), 7)
    # Duct, condensers and a hatch on the penthouse roof.
    m.box(-.7, .2, ROOF, 1.0, 1.8, .9, metal("98a2a2"), turn)
    m.box(-4.2, 12.9, ROOF, 3.1, .95, .85, metal("a5adab"), turn)
    if m.detail:
        for k in (-1, 0, 1):
            m.column(-4.2+k*.95*cos(turn), 12.9+k*.95*sin(turn), ROOF+.85, .34, .06, "4a5558", 10)
        m.box(-7.6, 12.1, ROOF, .9, .7, .5, "d5d2c8", turn)
        m.box(2.2, 9.7, ROOF, .7, 1.1, .7, metal("98a2a2"))
        m.column(1.6, -11.7, ROOF, .22, .5, metal("8f9a9b"), 7)
        m.column(2.3, -11.6, ROOF, .22, .5, metal("8f9a9b"), 7)
    # Two flagpoles stand behind the prow parapet.
    for x, y, national in ((3.45, -26.9, True), (6.9, -25.9, False)):
        flagpole(m, x, y, DECK, 6.3, national)


def flagpole(m, x, y, z, h, national):
    """National flag or the District's two red bars, both simplified."""
    m.column(x, y, z, .1, h, "f0ebdf", 6, .06)
    if m.detail:
        m.dome(x, y, z+h, .15, .15, metal("ffd27c"), 7, 3)
    n = 6 if m.detail else 1
    def at(u, v):
        wave = .22*sin(u*2.6) if m.detail else 0
        return (x+.08+u, y+wave, z+h-.25-.07*u-v)
    if national:
        rows = [(k*1.4/7, (k+1)*1.4/7, "c8504a" if k % 2 == 0 else "f7f0e2") for k in range(7)]
    else:
        rows = [(0, .3, "f7f0e2"), (.3, .62, "c8504a"), (.62, .88, "f7f0e2"),
                (.88, 1.2, "c8504a"), (1.2, 1.4, "f7f0e2")]
    for j in range(n):
        u, v = 2.3*j/n, 2.3*(j+1)/n
        for a, b, paint in rows:
            if national and b < .85 and v < 1.2 and m.detail:
                paint = "3c5480"
            quad = [at(u, b), at(v, b), at(v, a), at(u, a)]
            m.quad(*quad, paint)
            m.quad(*quad[::-1], paint)


def build(m):
    tower(m)
    pavilion(m)
    rooftop(m)
    m.light(3.4, -31.5, 3.1, 5, "ffc68a")
    m.light(9.6, -14, 3.4, 5, "ffc68a")
