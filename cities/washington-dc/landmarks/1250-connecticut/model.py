"""1250 Connecticut Avenue: a rounded corner, granite piers and white bands."""
from math import cos, sin, hypot, radians
from art import brick, glass, metal, rectangle, warm

PLACE = dict(
    name='1250 Connecticut Avenue',
    at=[-77.0423227, 38.9069084],
    angle=0,
    group='building',
    order=92,
    detail=62,
    replace=[[0, 0, 4, 4]],
    view=[1.5, 1.5, 12.5, 18.75, 57, 222],
)

GRANITE = "8d9299"
MARBLE = "3b4144"
WHITE = "dfe0dc"
FRAME = metal("454d55")
SPANDREL = metal("66717d")
PANE = glass("5d7689")
ROOMS = [warm("6b675f"), warm("5d6467"), warm("756b5c")]
REAR = brick("aaa49b")
SILL = "c8c3b9"
ROOF = "b9bbb9"
PENT = "c4c0b8"
PV = metal("33405a")

# Levels: seven office floors stand on the shopfront canopy.
CANOPY, FIRST, FLOORS = 3.7, 4.75, 7
H = 3.17
LOGGIA = FIRST+6*H
SOFFIT, DECK, RIM = 26.65, 27.66, 28.05

# Roof line from the survey, counterclockwise. The street wall runs south to
# north on Connecticut, around a 7.1 m radius, then west along N Street.
SOUTH, TURN = (29.9, -20.2), (10.74, 23.23)
CORNER = [(4.28+7.08*cos(radians(a)), 20.32+7.08*sin(radians(a)))
          for a in (24.2, 32.4, 40.7, 48.9, 57.1, 65.3, 73.5, 81.8, 90)]
WEST = (-23.5, 27.4)
REARS = [(-23.5, -7.45), (-13.4, -7.4), (-1.2, -34.5)]
OUTER = [SOUTH]+CORNER+[WEST]+REARS
STREET = len(CORNER)+1          # Number of edges with the street facade.


def inset(front, rear):
    """Move each roof edge inward and join the shifted lines."""
    n = len(OUTER)
    lines = []
    for i in range(n):
        (x, y), (u, v) = OUTER[i], OUTER[(i+1) % n]
        dx, dy = u-x, v-y
        k = hypot(dx, dy)
        d = front if i < STREET else rear
        lines.append((x-d*dy/k, y+d*dx/k, dx/k, dy/k))
    out = []
    for i in range(n):
        x, y, a, b = lines[i-1]
        p, q, c, d = lines[i]
        t = ((p-x)*d-(q-y)*c)/(a*d-b*c)
        out.append((x+a*t, y+b*t))
    return out


def office(m, w, s, width, floor, seed, z, top, out=.05):
    """One dark or occupied room. Lit rooms keep their place at a distance."""
    if (seed*37+floor*53+seed*floor*11) % 23 < 4:
        w.panel(s, z, width, top-z, ROOMS[(seed+floor) % 3], out)


def street(m, ring, recess):
    """Connecticut Avenue has 14 half bays, the corner 2 and N Street 8."""
    walls, back = m.walls(ring)[:STREET], m.walls(recess)[:STREET]
    outer = m.walls(OUTER)[:STREET]
    # Offset the whole ring so spandrel facets meet cleanly around the bend.
    for w in m.walls(inset(.46, .12))[:STREET]:
        for f in range(6):
            w.panel(w.length/2, FIRST+f*H, w.length, .92, SPANDREL, 0)
            if m.detail:
                w.panel(w.length/2, FIRST+f*H+.92, w.length, .08, FRAME, 0)
    spans = [(0, 14, 0), (STREET-1, 8, 16)]
    for edge, count, first in spans:
        w, b, o = walls[edge], back[edge], outer[edge]
        step, deep = w.length/count, b.length/count
        for j in range(count):
            s, r = (j+.5)*step, (j+.5)*deep
            for f in range(6):
                z = FIRST+f*H
                office(m, w, s+.42, step-1.3, f, first+j, z+1, z+H)
                if m.detail:
                    w.panel(s-step*.24, z+1, .11, H-1, FRAME, .11)
            office(m, b, r, deep-.5, 6, first+j, LOGGIA+.45, SOFFIT)
            if m.detail:
                b.panel(r-deep*.24, LOGGIA+.4, .1, SOFFIT-LOGGIA-.4, FRAME, .08)
        for j in range(count+1):
            s = min(max(j*o.length/count, .3), o.length-.3)
            pier(m, o, s, j % 2 == 0)
    # Four short glass facets make each half bay of the rounded corner.
    for e in (4, 8):
        w = walls[e]
        for f in (1, 4):
            office(m, w, w.length/2, w.length, f, 2 if e == 4 else 1,
                   FIRST+f*H+1, FIRST+(f+1)*H)
    if m.detail:
        for e in (2, 6):
            w = walls[e]
            for f in range(6):
                w.panel(w.length/2, FIRST+f*H+1, .11, H-1, FRAME, .11)
    pier(m, outer[5], 0, False)


def pier(m, w, s, major):
    """Main piers cross the loggia and the white fascia. Others stop below."""
    if major:
        w.box(s, FIRST, .56, .78, LOGGIA-FIRST, GRANITE, -.25)
        w.box(s, LOGGIA, .56, 1.75, SOFFIT-LOGGIA, GRANITE, -.735)
        w.box(s, SOFFIT, .56, .24, RIM-SOFFIT-.06, GRANITE, .02)
    else:
        w.box(s, FIRST, .4, .6, LOGGIA+.35-FIRST, GRANITE, -.28)
        w.box(s, LOGGIA+.35, .34, .34, SOFFIT-LOGGIA-.35, WHITE, -1.2)


def shops(m, ring):
    """Black marble piers, stone plinths and wide panes under the canopy."""
    for edge, bays in ((0, 7), (STREET-1, 4)):
        w = m.walls(ring)[edge]
        step = w.length/bays
        for j in range(bays):
            s = (j+.5)*step
            entry, garage = edge == 0 and j == 3, edge and j == 3
            size = step-.8
            if garage:
                w.panel(s, 0, size, 3.1, "343a3d", .06)
                if m.detail:
                    for k in range(1, 8):
                        w.panel(s, k*.39, size, .05, "596063", .08)
                continue
            if entry:
                for a in (-1, 1):
                    w.box(s+a*(size/2-.35), 0, .7, .35, CANOPY, "d9d6cf", .17)
                w.panel(s, .12, size-1.4, 3.2, ROOMS[2], .06)
                if m.detail:
                    for k in range(-2, 3):
                        w.panel(s+k*1.02, .12, .08, 3.2, FRAME, .09)
                    w.panel(s, 2.45, size-1.4, .1, FRAME, .1)
                continue
            pane = ROOMS[j % 3] if (j+(edge > 0)) % 3 != 1 else PANE
            w.panel(s, .55, size, 2.2, pane, .06)
            w.panel(s, 0, size, .55, "c7c8c4", .08)
            w.panel(s, 2.75, size, .22, metal("c7c4b9"), .13)
            if m.detail:
                w.panel(s, 2.97, size, .6, glass("8e9b9d"), .06)
                for k in (-1, 0, 1):
                    w.panel(s+k*size/3.2, .55, .07, 2.2, FRAME, .09)
    # The curved shop glazing stays continuous around the corner.
    for i, w in enumerate(m.walls(ring)[1:STREET-1]):
        w.panel(w.length/2, .3, w.length, 2.45, ROOMS[1] if i in (2, 3, 5) else PANE, .06)
        w.panel(w.length/2, 2.75, w.length, .22, metal("c7c4b9"), .13)
        if m.detail and i % 2:
            w.panel(0, .3, .08, 2.45, FRAME, .09)


def rear_wall(m, ring):
    """Plain service elevations. Their pane size and brick are estimates."""
    walls = m.walls(ring)
    for e, count, low in ((STREET, 10, 0), (STREET+1, 3, 0),
                          (STREET+2, 8, 0), (STREET+3, 10, 2)):
        w = walls[e]
        step = w.length/count
        for f in range(low, FLOORS):
            z = FIRST+f*H+.95
            if not m.detail:
                w.panel(w.length/2, z, w.length-.8, 1.72, PANE, .06)
            for j in range(count):
                s = (j+.5)*step
                if m.detail:
                    w.panel(s, z, step-.62, 1.72, PANE, .06)
                    w.panel(s-.35, z, .08, 1.72, FRAME, .12)
                office(m, w, s, step-.72, f, 31+e*7+j, z, z+1.72, .09)
            if m.detail:
                w.panel(w.length/2, z-.12, w.length, .12, SILL, .1)


def solar(m, x, y, a, rows):
    """Low rows of panels. Each entry gives a first and last module."""
    cs, sn = cos(a), sin(a)
    def at(u, v, z):
        return (x+u*cs-v*sn, y+u*sn+v*cs, z)
    for k, (first, last, z) in enumerate(rows):
        v = k*1.52
        cells = [(j, j+.95) for j in range(first, last)] if m.detail else [(first, last-.05)]
        for p, q in cells:
            m.quad(at(p*1.72, v, z+.18), at(q*1.72, v, z+.18),
                   at(q*1.72, v+1.06, z+.38), at(p*1.72, v+1.06, z+.38), PV)


def roof(m):
    """Setback plant room, cooling yard and solar rows, placed by eye."""
    slope = radians(24.35)              # South wall direction from the survey.
    top = 32.3
    plan = [(6.4, -15.8), (16.85, -11.1), (4.7, 16.1), (3.5, 17.9),
            (1.4, 18.9), (-10, 18.9), (-10, 6), (-3.4, 6)]
    m.prism(plan, DECK, top, PENT, cap=False)
    inner = [(6.55, -15.35), (16.4, -10.95), (4.35, 15.95), (3.2, 17.6),
             (1.3, 18.55), (-9.65, 18.55), (-9.65, 6.35), (-3.15, 6.35)]
    m.cap(plan, top, WHITE, [inner[::-1]])
    m.cap(inner, top-.02, "a7a197")
    if m.detail:
        for e, n in ((0, 3), (1, 7), (5, 4)):
            w = m.walls(plan)[e]
            for j in range(n+1):
                w.box(min(max(j*w.length/n, .2), w.length-.2), DECK, .4, .3,
                      top-DECK+.12, "d5d2ca", .1)
    # Taller folded metal screen on the avenue side.
    screen = m.wall((8.8, -4), (3.3, 8.2))
    screen.box(screen.length/2, top, screen.length, .8, 2.75, "a3adb2")
    m.box(6.3, -5.1, top, 5.6, .8, 2.75, "a3adb2", slope)
    m.box(1.5, 7.4, top, 4, .8, 2.75, "a3adb2", slope)
    # Open-topped cooling yard with paired fans.
    yard = [(1.85, -17.9), (6.4, -15.8), (1.5, -4.9), (-3.1, -7)]
    for i, w in enumerate(m.walls(yard)):
        if i != 1:
            w.box(w.length/2, DECK, w.length, .28, 3.7, PENT, -.14, WHITE)
    m.cap(yard, DECK+.06, "4c5153")
    for x, y in ((1.05, -9.9), (2.55, -13.2)):
        m.box(x, y, DECK+.06, 3.1, 3.2, 2.45, metal("a9b4b6"), slope)
        m.column(x, y, DECK+2.51, 1.3, .32, "59656a", 14 if m.detail else 8)
        if m.detail:
            for a in (0, 1.05, 2.1):
                m.box(x, y, DECK+2.85, 2.2, .26, .05, "dde1df", slope+a)
    solar(m, .4, -27.2, slope, [(0, 5, DECK), (0, 10, DECK), (0, 12, DECK),
                               (0, 14, DECK), (0, 14, DECK)])
    # Two-module strip above the diagonal rear wall.
    solar(m, -3.2, -25.4, slope, [(0, 2, DECK)]*11)
    solar(m, -13.4, .3, 0, [(0, 1, DECK)]*15)
    solar(m, -8.8, 9.9, 0, [(0, 2, top)]*3)
    solar(m, -8.8, 16.4, 0, [(0, 6, top)])
    solar(m, -8.8, 10.2, 0, [(3, 7, top)]*4)
    solar(m, -.5, 2, slope, [(0, 3, top)]*2)
    solar(m, 7.7, -13.5, slope, [(0, 5, top)]*5)
    m.box(-6, 15.2, top, 1.7, 1.7, .8, "e0ded7")
    # Kitchen exhaust crosses the west parapet, then drops to the yard.
    duct = metal("d2b7a4")
    m.box(-21.85, 20.8, RIM+.03, 4.1, .72, .72, duct)
    m.box(-23.85, 20.8, 1.3, .72, .72, RIM-1.27, duct)
    m.box(-19.5, 20.8, DECK, 1.7, 1.7, 1.35, metal("aeb5b5"))
    if not m.detail:
        return
    for y in (13.7, 8.9):
        m.box(-23.75, y, .8, .5, .5, RIM-.4, duct)
    for x, y in ((-18.4, 18), (-18.4, 3.5)):
        m.box(x, y, DECK, 2.7, 1.9, .28, "dcddd9")
    for x, y in ((-20.3, 12.5), (-15.8, 17.2), (11.7, 14), (17.5, 1.2),
                 (21.7, -9), (21, -17.6), (-7, 23.4), (-16.2, -3.5)):
        m.box(x, y, DECK, .72, .72, .52, "e5e5df")
    for x, y in ((-7.2, 8.2), (-3.9, 8.4), (1.1, -.1), (2.6, -3.4)):
        m.column(x, y, top, .48, .72, metal("cdd2d0"), 9)
        m.column(x, y, top+.72, .62, .2, metal("e1e4e1"), 9, .3)


def build(m):
    glassline, recess, shop = inset(.55, .12), inset(1.48, .12), inset(.85, .12)
    paint = [PANE]*STREET+[REAR]*4
    for ring, low, high in ((shop, 0, CANOPY), (glassline, FIRST, LOGGIA),
                            (recess, LOGGIA, SOFFIT)):
        for i, w in enumerate(m.walls(ring)):
            tint = MARBLE if ring is shop and i < STREET else paint[i]
            base = -3 if ring is shop else low
            w.panel(w.length/2, base, w.length, high-base, tint, 0)
    m.cap(glassline, LOGGIA, "a4a8a8", [recess[::-1]])
    # Broad white bands: shopfront canopy below, roof fascia above.
    m.prism(inset(-1.35, .06), CANOPY, FIRST, WHITE, "d9dad5", bottom=True)
    rim = inset(.42, .32)
    m.prism(OUTER, SOFFIT, RIM, WHITE, cap=False, bottom=True)
    m.cap(OUTER, RIM, WHITE, [rim[::-1]])
    for w in m.walls(rim):
        w.panel(w.length/2, DECK, w.length, RIM-DECK, "d8d9d5", 0)
    m.cap(rim, DECK, ROOF)
    street(m, glassline, recess)
    shops(m, shop)
    rear_wall(m, glassline)
    roof(m)
    # The low N Street canopy continues over the alley-side service yard.
    m.box(-26.15, 26.1, CANOPY-.1, 5.2, 2.5, 1.02, "c9c3b5")
    m.box(-28.5, 26.1, -3, .5, 2.3, CANOPY+2.9, GRANITE)
    m.box(-28.55, 20, -3, .28, 9.8, 4.3, REAR, top=SILL)
    m.box(-26.1, 15.25, -3, 5.1, .28, 4.3, REAR, top=SILL)
    if m.detail:
        m.box(-26.4, 21.5, 0, 1.1, 3.1, 1.5, metal("8c9da0"))
        m.box(-26.6, 17.3, 0, 1.8, 1.4, 1.2, metal("a3aaa8"))
    m.light(23.1, 2.4, 3.3, 6.5, "ffc98c")
    for x, y in ((12.6, 25.1), (-5.5, 28), (28.6, -12.4)):
        m.light(x, y, 3.3, 4.8, "ffc98c")
