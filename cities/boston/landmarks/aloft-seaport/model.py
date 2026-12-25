"""Aloft Boston Seaport, 401-403 D Street. Original simplified model.

Outlines, roof steps and heights are fitted to Boston's June 2026 3D survey.
Heights are above local ground (survey datum less 3.11 m). The facade rhythm,
materials, lighting and the elevations away from D Street are estimates.
"""
from math import hypot
from art import ashlar, glass, lit, masonry, metal, warm, washed, window

# Roof outlines, counterclockwise.
TOWER = [(7.38,39.82), (-7.40,19.72), (-21.53,4.59), (-38.75,-13.37),
         (-27.67,-24.12), (-11.18,-6.38), (4.38,10.43), (19.60,30.92)]
WING = [(-20.51,-16.40), (1.56,-35.40), (6.26,-30.58), (4.58,-29.14),
        (9.86,-23.55), (-10.69,-5.85)]
PODIUM = [(-10.69,-5.85), (9.86,-23.55), (25.48,-5.06), (19.98,-0.03),
          (35.00,17.03), (19.05,30.18), (4.38,10.43)]
PORCH = [(-24.12,-20.30), (-9.17,-33.17), (-5.55,-29.29), (-20.51,-16.40)]
CANOPY = [(-26.78,-23.16), (-23.48,-25.99), (-20.82,-23.14), (-24.12,-20.30)]
# Sunken mechanical wells at the two ends of the tower roof.
WELL_N = [(7.57,37.90), (-6.28,18.83), (3.22,11.34), (7.24,16.74),
          (4.61,18.70), (8.40,23.83), (11.04,21.87), (17.54,30.62)]
WELL_S = [(-35.87,-12.49), (-27.11,-20.98), (-19.97,-13.60), (-24.49,-9.50),
          (-16.21,-1.05), (-20.49,3.48)]
SCREEN_P = [(23.13,7.82), (32.56,18.55), (21.86,27.70), (12.74,16.92)]
SCREEN_W = [(-1.92,-27.32), (3.56,-21.17), (-5.62,-12.98), (-11.40,-19.47)]
# Survey roof units: outline, base, top.
UNITS = [([(-32.23,-13.29), (-28.46,-16.76), (-26.40,-14.52), (-30.17,-11.05)], 44.3, 50.9),
         ([(-26.85,-6.78), (-25.54,-7.98), (-21.90,-4.01), (-23.20,-2.81)], 44.3, 47.7),
         ([(16.80,17.41), (23.53,11.52), (25.00,13.19), (18.27,19.09)], 10.7, 12.9),
         ([(21.60,20.78), (26.12,16.98), (27.95,19.17), (23.42,22.96)], 10.7, 12.9),
         ([(-6.82,-18.68), (-3.78,-21.43), (-2.10,-19.60), (-5.14,-16.83)], 28.3, 32.8)]

BASE, FLOOR, EAVE = 10.2, 3.1, 44.3
STONE = masonry("b7a28f")
BAND = "a99a8d"
BLUE = "2d4b6c"
SLATE = "3a4654"
PANE = glass("7ba0b8")
BAY = glass("9cc3dc")
SHOP = glass("55727f")
ROOF = "d0d1cc"
UNIT = metal("aeb4b6")
YELLOW = lit("ffe11f")

PLACE = dict(name="Aloft Boston Seaport", at=[-71.0446926, 42.343573], angle=0,
             group="attraction", view=[-4, 4, 23, 18.2, 60, 158], detail=60,
             replace=[TOWER, WING, PODIUM, PORCH, CANOPY])


def inset(ring, gaps):
    """Move each edge inward by its own distance and rejoin the corners."""
    lines = []
    for (x, y), (u, v), d in zip(ring, ring[1:]+ring[:1], gaps):
        n = hypot(u-x, v-y)
        lines.append((x-(v-y)/n*d, y+(u-x)/n*d, (u-x)/n, (v-y)/n))
    out = []
    for (x, y, a, b), (u, v, c, d) in zip(lines[-1:]+lines[:-1], lines):
        t = ((u-x)*d-(v-y)*c)/(a*d-b*c)
        out.append((x+a*t, y+b*t))
    return out


def crown(p):
    """The survey crown is level at the north end and climbs to the south end."""
    t = -.69*p[0]-.72*p[1]
    return 48.2+max(0, min(46.4, t+10))*.0452


def tilted(m, ring, tint):
    """A roof surface following crown()."""
    first = len(m.faces)
    m.cap(ring, 0, tint)
    m.faces[first:] = [(*[(x, y, crown((x, y))) for x, y, _ in face[:3]], face[3])
                       for face in m.faces[first:]]


def occupied(i, floor, side):
    """The same scattered rooms at every distance."""
    return (i*37+floor*53+side*29+i*floor*11) % 100 < 17


def band(m, a, b, z, height, out=.12):
    w = m.wall(a, b)
    w.panel(w.length/2, z, w.length+.12, height, BAND, out)
    if m.detail:
        m.quad(w.pt(0, z+height, out), w.pt(w.length, z+height, out),
               w.pt(w.length, z+height, 0), w.pt(0, z+height, 0), BAND)


def rooms(m, a, b, side, count, floors, start=0, skip=None, first=0, width=1.8):
    """Window bays between continuous floor bands."""
    w = m.wall(a, b)
    step = w.length/count
    for floor in range(floors):
        z = BASE+FLOOR*floor
        for i in range(count):
            s = (i+.5)*step
            if floor < first and s > start:
                continue
            if skip and (i, floor) in skip:
                continue
            on = occupied(i, floor, side)
            w.panel(s, z+.95, width, 2.1, window("c8bda2") if on else PANE, .05)
            if m.detail:
                w.panel(s-width*.18, z+.95, .08, 2.1, SLATE, .08)
                w.panel(s, z+.95, width, .42, SLATE, .07)
                w.panel(s+width/2+.36, z+.95, .5, 2.1, "20384f", .045)
        if m.detail and floor >= first:
            for h in (1.62, 2.34):
                w.panel(w.length/2, z+h, w.length, .055, "476782", .03)


def shopfront(m, w, bays, side, z=.45, top=9.7, tint=SHOP):
    step = w.length/bays
    for i in range(bays):
        s = (i+.5)*step
        glow = (i*5+side*3) % 7
        w.panel(s, z, step-.55, 4.25, warm("e7b982") if glow in (1, 4) else tint, .05)
        w.panel(s, 5.55, step-.55, top-5.55, window("c9c3a4") if glow in (2, 4) else tint, .05)
        if m.detail:
            for k in (-1, 1):
                w.panel(s+k*step*.16, z, .09, 4.25, SLATE, .09)
                w.panel(s+k*step*.16, 5.55, .09, top-5.55, SLATE, .09)
            w.panel(s, 3.3, step-.55, .1, SLATE, .085)


def well(m, ring, floor):
    """Inward faces and floor of a sunken roof."""
    for a, b in zip(ring, ring[1:]+ring[:1]):
        m.quad((*b, EAVE), (*a, EAVE), (*a, crown(a)), (*b, crown(b)), "c3c7c8")
    m.cap(ring, EAVE, floor)


def screen(m, ring, base, top):
    """A thin louvred enclosure, open to the sky."""
    inner = inset(ring, [.28]*4)
    m.prism(ring, base, top, metal("b9bebf"), cap=False)
    m.sides(inner[::-1], base, inner[::-1], top, "8f9699")
    m.cap(ring, top, "d7d9d7", [inner])
    if m.detail:
        for a, b in zip(ring, ring[1:]+ring[:1]):
            w = m.wall(a, b)
            for k in range(1, 5):
                w.panel(w.length/2, base+(top-base)*k/5, w.length, .07, "858d90", .03)


def parapet(m, ring, z, top, tint):
    inner = inset(ring, [.35]*len(ring))
    m.sides(inner[::-1], z, inner[::-1], top, tint)
    m.cap(ring, top, tint, [inner])
    m.cap(inner, z, ROOF)


def tower(m):
    body = inset(TOWER, [.75, .75, .75, .75, 0, 0, 0, .75])
    street = inset(TOWER, [1.7, 1.7, 1.7, 1.2, 0, 0, 0, 1.2])
    m.prism(street, 0, BASE, SLATE, cap=False)
    m.prism(body, BASE, EAVE, BLUE, cap=False, bottom=True)

    # Ten two-storey glass boxes step across the southern part of D Street.
    # Bay numbers count from the north end of each of the three facade planes.
    boxes = [(1, 4, 9), (2, 1, 9), (2, 4, 9), (1, 3, 6), (2, 0, 6), (2, 3, 6),
             (1, 2, 3), (1, 5, 3), (2, 2, 3), (1, 1, 0)]
    counts = [7, 6, 7]
    for k in range(3):
        a, b = body[k], body[k+1]
        hidden = {(i, f+j) for side, i, f in boxes if side == k for j in (0, 1)}
        rooms(m, a, b, k, counts[k], 11, skip=hidden)
        w = m.wall(a, b)
        step = w.length/counts[k]
        for side, i, f in boxes:
            if side != k:
                continue
            s, z = (i+.5)*step, BASE+FLOOR*f+.55
            m.box(*w.xy(s, .4), z, 3.0, .8, 5.7, SLATE, w.angle, bottom=m.detail)
            for j in (0, 1):
                on = (i+f+j*2+k) % 5 == 0
                w.panel(s, z+.14+j*2.76, 2.74, 2.62, window("d8c39d") if on else BAY, .84)
                if m.detail:
                    w.panel(s, z+.14+j*2.76, .1, 2.62, SLATE, .87)
    rooms(m, body[3], body[4], 3, 4, 11)
    # The low wing and podium hide the lower part of the rear walls.
    w = m.wall(body[4], body[5])
    rooms(m, body[4], body[5], 4, 6, 11, start=w.length*.41, first=6)
    rooms(m, body[5], body[6], 5, 6, 11)
    rooms(m, body[6], body[7], 6, 7, 11)
    # North end: a glazed corridor slot between pairs of rooms.
    w = m.wall(body[7], body[0])
    rooms(m, body[7], w.xy(w.length*.42), 7, 2, 11, width=1.5)
    rooms(m, w.xy(w.length*.58), body[0], 8, 2, 11, width=1.5)
    for f in range(11):
        on = f % 4 == 1
        if on or m.detail:
            w.panel(w.length/2, BASE+FLOOR*f+.95, 1.1, 2.1, window("c8bda2") if on else PANE, .06)

    for f in range(11):
        for k, (a, b) in enumerate(zip(body, body[1:]+body[:1])):
            if f == 0 and k in (5, 6):
                continue  # behind the podium parapet
            band(m, a, b, BASE+FLOOR*f, .85)

    # Two glazed public floors sit behind the columns.
    for k, bays in ((0, 5), (1, 4), (2, 5), (3, 3), (7, 3)):
        w = m.wall(street[k], street[(k+1) % 8])
        shopfront(m, w, bays, k)
        outer = m.wall(body[k], body[(k+1) % 8])
        # Neighbouring planes share the column at each bend.
        for i in range(k in (1, 2), bays+1):
            s = outer.length*i/bays+(.5 if i == 0 else -.5 if i == bays else 0)
            m.box(*outer.xy(s, -.45), 0, .8, .8, BASE, STONE, outer.angle,
                  top=False, bottom=False)

    # Rear lobby glazing beside the entrance canopy.
    w = m.wall(street[4], street[5])
    for z, h, tint in ((.45, 4.2, warm("e7b982")), (5.5, 4.1, SHOP)):
        w.panel(2.7, z, 3.7, h, tint, .05)

    # A pale flared crown with the continuous yellow edge light.
    n = len(TOWER)
    for i in range(n):
        j = (i+1) % n
        a, b, c, d = body[i], body[j], TOWER[j], TOWER[i]
        zc, zd = crown(c), crown(d)
        rear = i in (4, 5, 6)
        lip = 0 if rear else .55
        m.quad((*a, EAVE), (*b, EAVE), (*c, zc-lip), (*d, zd-lip),
               "c9ccca" if rear else washed("d5dada"))
        if not rear:
            m.quad((*d, zd-lip), (*c, zc-lip), (*c, zc), (*d, zd), YELLOW)
        if m.detail and not rear:
            for k in range(1, 8):
                t = k/8
                p = [tuple(q+(r-q)*t for q, r in zip((*u, EAVE), (*v, z-lip)))
                     for u, v, z in ((a, d, zd), (b, c, zc))]
                w = m.wall(a, b)
                e = [(x+w.sn*.03, y-w.cs*.03, z) for x, y, z in p]
                m.quad(e[0], e[1], (*e[1][:2], e[1][2]+.09), (*e[0][:2], e[0][2]+.09), "b1b8bb")
    # Each well meets the middle roof, so its rim is a C rather than a ring.
    tilted(m, TOWER[:2]+[WELL_N[1], WELL_N[0]]+WELL_N[:1:-1]+TOWER[6:], ROOF)
    tilted(m, [TOWER[i] for i in (1, 2, 5, 6)], ROOF)
    tilted(m, TOWER[2:6]+[WELL_S[i] for i in (4, 3, 2, 1, 0, 5)], ROOF)
    well(m, WELL_N, "cfd1cd")
    well(m, WELL_S, "777d7d")


def low_blocks(m):
    # Six room floors stand over the public base in the southeast wing.
    m.sides(WING, 0, WING, BASE, STONE)
    m.sides(WING, BASE, WING, 28.9, BLUE)
    parapet(m, WING, 28.3, 28.9, BAND)
    for k, count in ((0, 7), (1, 2), (3, 2), (4, 6)):
        a, b = WING[k], WING[k+1]
        rooms(m, a, b, 10+k, count, 6)
    for f in range(7):
        for k, (a, b) in enumerate(zip(WING, WING[1:])):
            if (f == 0 and k == 4) or (k == 2 and not m.detail):
                continue
            band(m, a, b, BASE+FLOOR*f-(.75 if f == 6 else 0), .85)

    m.sides(PODIUM, 0, PODIUM, 11.3, STONE)
    parapet(m, PODIUM, 10.7, 11.3, "cdbfae")
    m.sides(PORCH, 0, PORCH, 11.3, STONE)
    parapet(m, PORCH, 10.7, 11.3, "cdbfae")
    for ring, k, bays, side in ((PODIUM, 1, 5, 4), (PODIUM, 3, 4, 2), (PODIUM, 4, 4, 5),
                                (PORCH, 0, 4, 1), (WING, 3, 2, 6)):
        w = m.wall(ring[k], ring[k+1])
        shopfront(m, w, bays, side, top=9.0)
        # Tan piers break the glass into bays.
        if m.detail:
            for i in range(bays+1):
                w.panel(max(.3, min(w.length-.3, w.length*i/bays)), 0, .6, 10.2, "a8937f", .1)
            for z in (4.7, 5.35, 10.2):
                w.panel(w.length/2, z, w.length, .06, "927f6e", .11)
    # Blue glazed brick feature facing the rear terrace.
    if m.detail:
        w = m.wall(WING[1], WING[2])
        w.panel(w.length/2, .3, 3.4, 6.2, "315a80", .06)

    m.prism(CANOPY, 4.75, 5.2, metal("dfe2e1"), bottom=True)
    for x, y in inset(CANOPY, [.45]*4)[:2]:
        m.box(x, y, 0, .32, .32, 4.75, metal("5d676d"), top=False, bottom=False)


def roof(m):
    screen(m, SCREEN_P, 10.7, 13.5)
    screen(m, SCREEN_W, 28.3, 32.7)
    for ring, z, top in UNITS:
        m.prism(ring, z, top, UNIT, cap="c5c9c8")
    # Twin cooling fans form the high point, 51.2 m above the street.
    (x, y), (u, v) = UNITS[0][0][0], UNITS[0][0][2]
    dx, dy = (1.05,-0.97)
    for k in (-1, 1):
        cx, cy = (x+u)/2+k*dx, (y+v)/2+k*dy
        m.column(cx, cy, 50.9, 1.05, .3, metal("d1d5d5"), 16 if m.detail else 6, cap="4d5659")
        if m.detail:
            for a in (0, 1.571):
                m.box(cx, cy, 51.13, 1.8, .16, .07, "aeb5b6", a, bottom=False)
    # Ducts and small vents are placed by eye inside the surveyed enclosures.
    for x, y, w, d, h in ((4, 27, 2.6, 7.5, 1.7), (9.2, 32, 4.2, 3, 2.3), (-1, 19.3, 5, 1.5, 1.5),
                          (-27, -7.5, 1.4, 7, 1.6), (-20.2, -.5, 4, 1.8, 1.5)):
        if m.detail or h > 1.5:
            m.box(x, y, EAVE, w, d, h, UNIT, -.64, bottom=False)
    if m.detail:
        for x, y in ((-13.5, 2.5), (-10.8, 5.3), (-5, 12), (-1, 10)):
            z = crown((x, y))
            m.box(x, y, z-.1, .9, .9, .75, "bfc4c3", -.72, bottom=False)
        for x, y, z in ((14, 3, 10.7), (17.5, 5.5, 10.7), (9, 9, 10.7), (18.5, -8.5, 10.7),
                        (5, -23.5, 28.3), (2.7, -26, 28.3), (-15.5, -15.5, 28.3)):
            m.box(x, y, z, 1.2, .9, .8, UNIT, -.72, bottom=False)


def build(m):
    tower(m)
    low_blocks(m)
    roof(m)
