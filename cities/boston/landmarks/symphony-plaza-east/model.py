"""A 1978 precast apartment slab, shifted at mid-length, beside Symphony station.

Local X runs southeast along Massachusetts Avenue. Local -Y is the avenue side.
"""
from art import glass, metal, window, edges

PLACE = dict(name="Symphony Plaza East", group="civic",
             at=[-71.0841724, 42.3425962], angle=-42.35,
             view=[0, 0, 22, 18.45, 57, 86], frame=95, detail=70,
             replace=[[0, 0, 14, 8]])

PRECAST = "ddd7c9"
BAND = "e6e1d5"
JOINT = "c3bdaf"
SEAM = "d3cdbf"
FRAME = "f1f0eb"
ROOF = "59636b"
PALE = "cfd3d2"
DARK = glass("4b5966")
SHOP = glass("37434d")
ROOMS = [window("505d69"), window("56606a"), window("4d5c6a")]

# Survey outline, squared to its own axes. The depth of the southeast slot is estimated.
PLAN = [(-4.36, -13.2), (23.75, -13.2), (23.75, -10.16), (25.85, -10.16),
        (25.85, -4.7), (24.0, -4.7), (24.0, -3.34), (26.4, -3.34), (26.4, 5.38),
        (2.13, 5.38), (2.13, 13.43), (-23.71, 13.43), (-23.71, 10.18),
        (-26.43, 10.18), (-26.43, 4.72), (-25.06, 4.72), (-25.06, 3.22),
        (-25.72, 3.22), (-25.72, -5.36), (-4.36, -5.36)]
# The ground floor steps back under the avenue front.
BASE = [(x, {-13.2: -11.3, -5.36: -3.7}.get(y, y)) for x, y in PLAN]
BASE[0], BASE[-1] = (-3.1, -11.3), (-3.1, -3.7)

FIRST, STOREY, FLOORS = 4.35, 3.14, 13
SOFFIT, DECK, TOP = 45.2, 45.75, 46.6


def offset(ring, k):
    """Move each side of a right-angled, counterclockwise ring outward."""
    out = []
    for p, q, r in zip(ring[-1:] + ring[:-1], ring, ring[1:] + ring[:1]):
        x, y = q
        for a, b in ((p, q), (q, r)):
            dx, dy = b[0]-a[0], b[1]-a[1]
            n = abs(dx) + abs(dy)
            x += k*dy/n
            y -= k*dx/n
        out.append((x, y))
    return out


def occupied(side, bay, floor):
    n = (side*7919 + bay*104729 + floor*1299709 + bay*floor*3571) & 0xffffffff
    n = ((n ^ (n >> 13)) * 1274126177) & 0xffffffff
    return (n ^ (n >> 16)) % 100 < 26


def opening(m, w, s, z, width, room):
    """One wide fixed light between two double-hung sashes."""
    w.panel(s, z, width, 1.5, FRAME, .05)
    if not m.detail:
        w.panel(s, z+.12, width-.3, 1.26, room, .13)
        return
    side = width*.22
    w.panel(s, z+.1, width-2*side-.26, 1.3, room, .1)
    for d in (-1, 1):
        a = s + d*(width/2-side/2-.09)
        w.panel(a, z+.1, side-.05, .6, room, .1)
        w.panel(a, z+.79, side-.05, .61, room, .1)


def facade(m, w, side, bays):
    """Bays give a centre, and one or two windows."""
    for floor in range(FLOORS):
        z = FIRST + floor*STOREY + .98
        n = 0
        for s, count in bays:
            for j in range(count):
                wide = 3.35 if count == 1 else 2.55
                a = s + (j-(count-1)/2)*2.93
                room = ROOMS[(floor+n+side) % 3] if occupied(side, n, floor) else DARK
                opening(m, w, a, z, wide, room)
                n += 1


def slot(m, w, s, width, side):
    """The stacked corridor windows."""
    for floor in range(FLOORS):
        z = FIRST + floor*STOREY + .75
        room = ROOMS[floor % 3] if occupied(side, 5, floor) else DARK
        w.panel(s, z, width, 1.9, FRAME, .05)
        w.panel(s, z+.1, width-.2, 1.7, room, .13)
        if m.detail:
            w.panel(s, z+.92, width-.2, .09, FRAME, .18)


def street(m):
    m.prism(BASE, -1, FIRST, PRECAST, cap=False)
    # Shopfront glass under each wing, with a pale post on every bay line.
    for a, b, posts in [((-3.1, -11.3), (23.75, -11.3), [-3.95, 3.0, 9.75, 16.5, 23.33]),
                        ((-25.72, -3.7), (-3.1, -3.7), [-25.3, -17.5, -11.5])]:
        w = m.wall(a, b)
        w.panel(w.length/2, .45, w.length-.6, 3.35, SHOP, .06)
        front = -12.8 if a[1] < -10 else -4.96
        for x in posts:
            m.box(x, front, -1, .8, .8, FIRST+1, BAND, top=False, bottom=False)
        if m.detail:
            n = round(w.length/1.9)
            for i in range(1, n):
                w.panel(i*w.length/n, .45, .1, 3.35, "899198", .1)
            w.panel(w.length/2, 3.02, w.length-.6, .1, "899198", .13)
            for i in range(2, n, 5):
                w.panel((i+.5)*w.length/n, .55, 1.55, 2.4, window("8b7a62"), .09)
                m.light(*w.xy((i+.5)*w.length/n, 1.2), 3, 5, "ffcf98")


def shell(m):
    m.prism(PLAN, FIRST, DECK, PRECAST, cap=False, bottom=True)
    outer, inner = offset(PLAN, .1), offset(PLAN, -.32)
    m.prism(outer, SOFFIT, TOP, BAND, cap=False)
    m.cap(outer[::-1], SOFFIT, JOINT)
    m.cap(outer, TOP, BAND, [inner[::-1]])
    m.prism(inner[::-1], DECK, TOP, JOINT, cap=False)
    m.cap(inner, DECK, ROOF)
    # The blank stair bay at the southeast end rises above the parapet.
    m.box(24.2, -7.43, SOFFIT-.05, 3.55, 5.62, 48.6-SOFFIT+.05, BAND, top=ROOF)

    walls = m.walls(PLAN)
    facade(m, walls[0], 0, [(4.1, 1), (10.75, 2), (17.45, 2), (24.3, 2)])
    facade(m, walls[18], 1, [(4.25, 2), (11.2, 1), (17.1, 2)])
    facade(m, walls[7], 2, [(4.36, 2)])
    facade(m, walls[8], 3, [(4.2, 2), (11.7, 2), (19.2, 2)])
    facade(m, walls[10], 4, [(4.4, 2), (12.9, 2), (21.4, 2)])
    slot(m, walls[5], .68, 1.05, 5)
    slot(m, walls[15], .75, 1.1, 6)
    slot(m, walls[19], 1.15, 1.35, 7)
    if m.detail:
        for i, w in enumerate(walls):
            if w.length < 2:
                continue
            for floor in range(1, FLOORS):
                w.panel(w.length/2, FIRST+floor*STOREY-.09, w.length, .18, SEAM, .06)
            if i in (0, 18, 8, 10):
                marks = {0: (7.35, 14.1, 20.85), 18: (8.2, 14.2),
                         8: (8, 15.5), 10: (8.6, 17.2)}[i]
                for s in marks:
                    w.panel(s, FIRST, .18, SOFFIT-FIRST, SEAM, .075)


def vent(m, x, y, r=.34):
    m.column(x, y, DECK, r*.6, .7, PALE, 6, cap=False)
    m.column(x, y, DECK+.6, r, .4, "eceeec", 8 if m.detail else 6, upper=r*.65)


def antenna(m, x, y, a):
    """A ballasted square frame with slender panel antennas."""
    steel = metal("aeb5b8")
    m.box(x, y, DECK+.05, 1.9, 1.9, .16, steel, a, bottom=False)
    for d in (-.7, 0, .7):
        u, v = x+d*(1 if a > 0 else -1), y+d
        m.box(u, v, DECK+.15, .1, .1, 2.6, steel, bottom=False)
        m.box(u, v, DECK+1.2, .32, .2, 1.65, "e8e9e6", a)


def roof(m):
    # Survey penthouse, the high point of the building.
    m.box(-2.02, .61, DECK, 8, 6.63, 51.13-DECK, BAND, top=ROOF, bottom=False)
    m.box(-2.02, .61, 51.13, 8.12, 6.75, .3, PALE, top=ROOF)
    # Two surveyed plant volumes, linked by exposed pale ducts.
    m.box(-17.95, 4.2, DECK, 2.6, 5.12, 48.6-DECK, "a9b0b0", bottom=False)
    m.box(-12.7, 4.1, DECK, 2.75, 5.2, 48.35-DECK, "b9bfbd", top="7e8687", bottom=False)
    for i in range(2):
        for j in range(3):
            m.column(-13.35+i*1.3, 2.45+j*1.65, 48.35, .56, .25, "6d7373",
                     12 if m.detail else 6, cap="343c40")
    for y in (1.3, 6.95):
        m.box(-15.3, y, DECK+.9, 7.9, .6, .7, PALE)
    metalwork = metal("c2cbcd")
    m.box(-15.7, -2.65, DECK+.4, 5.2, 1.25, 1.0, metalwork)
    m.box(-11.3, -2.65, DECK+.4, 3.6, 1.25, 1.1, "e4e6e2")
    m.quad((-9.5, -3.27, DECK+1.5), (-6.02, -1.1, DECK+1.5),
           (-6.02, .3, DECK+1.5), (-9.5, -2.03, DECK+1.5), "e4e6e2")
    m.quad((-9.5, -3.27, DECK+.4), (-6.02, -1.1, DECK+.4),
           (-6.02, -1.1, DECK+1.5), (-9.5, -3.27, DECK+1.5), "d5d8d4")
    m.quad((-6.02, .3, DECK+.4), (-9.5, -2.03, DECK+.4),
           (-9.5, -2.03, DECK+1.5), (-6.02, .3, DECK+1.5), "d5d8d4")
    for x, y in [(-1.8, -7), (.7, -8), (1.7, -8.3), (6.5, -8.2), (10, -8.2),
                 (2.9, -1.1), (6.5, -1.2), (10, -1.2), (13.3, -2.8), (15, -6), (15.8, -6.8),
                 (17.4, .1), (20.4, -8), (-10, 11), (-6, 9.8), (-1.2, 8.2), (-8.2, 6)]:
        vent(m, x, y)
    vent(m, 12, -4.5, .5)
    antenna(m, 19.7, -10.9, .6)
    antenna(m, 23.6, 2.6, -.6)
    if m.detail:
        # Low cable trays and the edge rail behind the rear parapet.
        m.box(17, -3.9, DECK+.1, .16, 16.6, .14, PALE, bottom=False)
        m.box(12.9, 4.0, DECK+.1, 21, .16, .14, PALE, bottom=False)


def build(m):
    street(m)
    shell(m)
    roof(m)
