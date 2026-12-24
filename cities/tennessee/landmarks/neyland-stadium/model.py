"""Neyland Stadium · Knoxville, Tennessee.

Local +Y runs along the field toward the north end. Heights are above the
crown of the field, which sits well below the street on the west side.
Lengths outside the deck line (positive) and toward the field (negative)
are measured square to the front edge of the upper deck.
"""
from math import atan2, hypot, pi
from art import (
    along, ashlar, brick, curtain, display, edges, glass, lit, metal, rectangle,
    seats, standing_seam, turf, window,
)
from architecture import mechanical

PLACE = dict(name="Neyland Stadium", at=[-83.92498643, 35.95498220], angle=36.75,
             group="attraction", order=1, view=[0, -6, 10, 17.3, 50, -14], detail=170,
             replace=[], anchor=[0, 0, 44],
             clear=[[0, 0, 206, 250]])

# Front edge of the upper deck: one quarter, from the sideline to the end.
QUARTER = [(72, 46.5), (70.7, 54.6), (68.1, 62.6), (63.4, 70.6), (56.4, 77.7), (48, 83.1),
           (39.2, 87.9), (29.7, 91.4), (20, 94), (10, 95.6), (0, 96)]
CREAM, SAND, STEEL = "e3d6bd", "cbbd9f", "e6e0d0"
CONCRETE, DECK, SHADE = "c3bbad", "aaa398", "57504a"
ORANGE, RAIL = "ef8327", "d9793a"
ALUMINUM, SILVER = metal("c3c8c8"), metal("cfd5d8")
RED = brick("9c5a43")
GLASS = glass("33474d")


def ring():
    """Counterclockwise stations with their outward directions."""
    q = QUARTER
    pts = q[:-1]+[(-x, y) for x, y in q[:0:-1]]+[(-x, y) for x, y in q[:1]]
    pts += [(-x, -y) for x, y in q[:-1]]+[(x, -y) for x, y in q[::-1]]
    out = []
    for i, p in enumerate(pts):
        a, b = pts[i-1], pts[(i+1) % len(pts)]
        d = hypot(b[0]-a[0], b[1]-a[1])
        n = ((b[1]-a[1])/d, (a[0]-b[0])/d)
        if abs(p[1]) == 46.5:           # square to the towers
            n = (1 if p[0] > 0 else -1, 0)
        out.append((p, n))
    return out


STATIONS = ring()
COUNT = len(STATIONS)
NORTH_END = len(QUARTER)*2-2            # last station of the covered end


def at(i, d):
    (x, y), (u, v) = STATIONS[i % COUNT]
    return (x+u*d, y+v*d)


# The pitch is sunk below the smoothed terrain, so open the ground under the bowl.
# The cut stays inside the solid enclosure walls and leaves the setting alone.
PLACE["cut"] = [[at(i, 10) for i in range(COUNT)]]


def ground(x, y):
    """Approximate surveyed grade around the outside, for door heights."""
    marks = [(0, 1), (40, 9), (65, 11), (90, 8.5), (135, 7.5), (180, 11), (230, 10),
             (270, 4), (310, -1), (360, 1)]
    a = atan2(y, x)*180/pi % 360
    for (p, z), (q, t) in zip(marks, marks[1:]):
        if a <= q:
            return z+(t-z)*(a-p)/(q-p)


def part(i):
    """Which stand a bay belongs to: covered north, tower sideline, open south."""
    if i < NORTH_END:
        return "north"
    return "side" if i in (NORTH_END, COUNT-1) else "south"


def strip(m, i, d, z, e, t, tint, j=None):
    """One bay from offset d, height z to offset e, height t. Faces up or in."""
    j = i+1 if j is None else j
    m.quad((*at(i, d), z), (*at(i, e), t), (*at(j, e), t), (*at(j, d), z), tint)


def post(m, i, d, z, top, w, tint):
    """A square frame column. Only its outer face matters from far away."""
    x, y = at(i, d)
    u, v = STATIONS[i][1]
    if m.detail:
        m.box(x, y, z, w, w, top-z, tint, atan2(v, u), top=False, bottom=False)
    else:
        a, b = (x+u*w/2+v*w/2, y+v*w/2-u*w/2), (x+u*w/2-v*w/2, y+v*w/2+u*w/2)
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)


def under(m, i, d, z, e, t, tint):
    """The same bay facing down or out."""
    m.quad((*at(i, d), z), (*at(i+1, d), z), (*at(i+1, e), t), (*at(i, e), t), tint)


def rake(m, i, d, z, e, t, rows, tint, aisles):
    """Stepped benches between two offsets, with orange-edged stairs."""
    rows = rows if m.detail else 1
    for r in range(rows):
        a, b = d+(e-d)*r/rows, d+(e-d)*(r+1)/rows
        lo, hi = z+(t-z)*r/rows, z+(t-z)*(r+1)/rows
        if m.detail:
            strip(m, i, a, lo, a, hi, tint)
            lo = hi
        strip(m, i, a, lo, b, hi, tint)
    if not m.detail:
        return
    p, q = at(i, d), at(i+1, d)
    r, s = at(i, e), at(i+1, e)
    rise = (t-z)/rows
    for k in range(aisles):
        f = (k+(.02 if aisles == 1 else .5))/aisles
        wide, back = .62/hypot(q[0]-p[0], q[1]-p[1]), .62/hypot(s[0]-r[0], s[1]-r[1])
        m.quad((*along(p, q, f-wide), z+rise+.08), (*along(r, s, f-back), t+rise+.08),
               (*along(r, s, f+back), t+rise+.08), (*along(p, q, f+wide), z+rise+.08), "d8b28d")


def portal(m, i, f, d, z, tint="3a3532"):
    """A stair mouth cut into the benches, with a pale curb around it."""
    a, b = along(at(i, d), at(i+1, d), f), along(at(i, d+2.8), at(i+1, d+2.8), f)
    ang = atan2(b[1]-a[1], b[0]-a[0])-pi/2
    m.box(*along(a, b, .5), z-.5, 2.3, 2.8, 1.95, CONCRETE, ang, top=tint, bottom=False)


def field(m):
    z = .40
    lawn = [(38.5, -50), (38.5, 44), (30, 55), (14, 59.5), (-14, 59.5), (-30, 55), (-38.5, 44),
            (-38.5, -50), (-30, -56.5), (-14, -61), (14, -61), (30, -56.5)]
    m.cap([at(i, -33.7) for i in range(COUNT)], z-.2, "a9a49a")
    m.cap(lawn, z-.12, turf("4f8242"))
    white = "f5f0df"
    for j in range(10):
        m.cap(rectangle(0, (j-4.5)*9.144, 48.77, 9.144), z, turf("578c48" if j % 2 else "4d7f40"))
    # Plain two-colour squares fill each end zone.
    for s in (-1, 1):
        m.cap(rectangle(0, s*50.29, 48.77, 9.144), z, white)
        for a in range(26):
            for b in range(5):
                if (a+b) % 2:
                    m.cap(rectangle((a-12.5)*1.8758, s*(46.634+b*1.8288), 1.8758, 1.8288),
                          z+.07, "e8883a")
        m.cap(rectangle(s*25.2, 0, 1.8, 113.4), z+.05, white)
        m.cap(rectangle(0, s*55.8, 48.7, 1.8), z+.05, white)
        gold = "f3cf4c"
        m.wire((0, s*56.6, z), (0, s*56.6, z+2.6), .15, gold)
        m.wire((0, s*56.6, z+2.6), (0, s*54.86, z+3.05), .15, gold)
        m.wire((-2.82, s*54.86, z+3.05), (2.82, s*54.86, z+3.05), .12, gold)
        for t in (-1, 1):
            m.wire((t*2.82, s*54.86, z+3.05), (t*2.82, s*54.86, z+12), .12, gold)
            # Team areas along both touchlines.
        m.cap(rectangle(s*33.2, -1.5, 9.4, 88), z-.05, "b98e76")
    for j in range(-10, 11, 1 if m.detail else 2):
        m.cap(rectangle(0, j*4.572, 48.77, .34 if j % 10 == 0 else .22), z+.07, white)
    if m.detail:
        for j in range(-49, 50):
            if j % 5:
                for x in (-6.1, 6.1):
                    m.cap(rectangle(x, j*.9144, .66, .14), z+.07, white)


def bowl(m):
    """The continuous lower bowl and the upper deck that overhangs it."""
    for i in range(COUNT):
        kind = part(i)
        long = kind == "side"
        lower = seats("9aa09f" if i % 2 or long else "8f9695")
        aisles = 11 if long else 1
        strip(m, i, -33.6, -.6, -33.6, 1.05, RED)
        rake(m, i, -33.6, .3, -19, 5.9, 7, lower, aisles)
        rake(m, i, -19, 6.0, -.6, 14.8, 9, lower, aisles)
        # Recessed back wall under the overhang, then the deck fascia.
        strip(m, i, -.6, 14.8, 2.6, 14.8, DECK)
        strip(m, i, 2.6, 14.8, 2.6, 20.9, SHADE)
        under(m, i, 0, 20.9, 2.6, 20.9, DECK)
        strip(m, i, 0, 20.9, 0, 22.9, CREAM)
        strip(m, i, -.12, 21.75, -.12, 22.75, display("e98336"))
        upper = seats("d2d0c7" if i % 2 or long else "c8c7bf")
        reach, top = (13.8, 30.8) if long else (24, 39.1)
        rake(m, i, 0, 22.4, 7.6, 26.9, 4, upper, aisles)
        rake(m, i, 7.6, 26.9, reach, top, 4 if long else 8, upper, aisles)
        if m.detail:
            n = 6 if long else 1
            for k in range(n):
                f = (k+.5)/n
                if long or i % 2:
                    portal(m, i, f, -17.5, 7.6)
                    portal(m, i, f, 8.2, 28.2)
                if long or not i % 2:
                    portal(m, i, f, -9.2, 11.6)


def structure(m):
    """Exposed steel frame, concourse slabs and raking underside of the ends."""
    levels = (5.4, 11.6, 17.8, 24.6)
    for i in range(COUNT):
        kind = part(i)
        if kind == "side":
            continue
        north = kind == "north"
        # The southwest walkways reach farther out than the rest of the open end.
        edge = 28 if north else 28.4 if i < NORTH_END+5 else 24
        under(m, i, 16, -8, 16, 32.4, "7d6654")                 # inner enclosure
        under(m, i, 16, 32.4, 24, 37.9, "7d766b")                 # raking soffit
        under(m, i, 24, 37.9, 24, 40.5, CREAM)                  # rim parapet
        strip(m, i, 23.9, 39.3, 23.9, 40.5, CREAM)
        for z in levels[:3]+((28,) if edge == 28.4 else levels[3:]):
            if m.detail:
                under(m, i, 16, z-.55, edge, z-.55, DECK)
            under(m, i, edge, z-.55, edge, z+.25, STEEL)
            if m.detail or z > 11:
                strip(m, i, 16, z+.25, edge, z+.25, "a19685")
            if m.detail:
                under(m, i, edge, z+1.18, edge, z+1.38, RAIL)
                under(m, i, edge, z+.72, edge, z+.86, RAIL)
        # Concession and stair rooms glow in only a few scattered bays.
        for k, z in enumerate(levels[:3]):
            if (i*5+k*3) % 11 == 0:
                w = m.wall(at(i, 16.1), at(i+1, 16.1))
                w.panel(w.length*.5, z+.9, w.length*.42, 2.5, window("4b4640"))
        if north:
            canopy(m, i)
    for i in range(COUNT):
        kind = part(i)
        # A frame closes both sides of every tower as well.
        if i in range(1, NORTH_END) or i in range(NORTH_END+2, COUNT-1):
            north = i < NORTH_END
            top, d = (41.4, 28) if north else (40.4, 24)
            post(m, i, d+.1, -9, top, .8, STEEL)
            if NORTH_END+1 < i < NORTH_END+6:
                post(m, i, 28.4, -4, 29.4, .7, STEEL)
            if m.detail:
                m.beam((*at(i, 16), 31.6), (*at(i, 23.8), 36.6), .42, STEEL, 4)
                if north:
                    m.beam((*at(i, 24), 40), (*at(i, 13.4), 42.3), .34, STEEL, 4)
                    m.beam((*at(i, 27.8), 30.2), (*at(i, 24), 38), .3, STEEL, 4)
        if m.detail and kind != "side" and i % 2:
            d = 28.1 if kind == "north" else 24.1
            for lo, hi in zip(levels, levels[1:]):
                if lo < ground(*at(i, d))+1.5:                  # no braces into the bank
                    continue
                if (i//2+round(lo)) % 2:
                    m.beam((*at(i, d), lo+.2), (*at(i+1, d), hi-.5), .19, STEEL, 4)
                else:
                    m.beam((*at(i+1, d), lo+.2), (*at(i, d), hi-.5), .19, STEEL, 4)
    if m.detail:
        # Flagpoles on the open rim.
        for i in range(NORTH_END+3, COUNT-2, 2):
            if abs(at(i, 24)[0]) > 26:
                p = at(i, 24.2)
                m.wire((*p, 39), (*p, 47.5), .09, "dadbd6")


def canopy(m, i):
    """The shallow metal roof, open below its outer rim."""
    a, b, c, d = 13.1, 28.8, 43.05, 41.55
    strip(m, i, a, c, b, d, standing_seam("a7adae"))
    under(m, i, a, c-.65, b, d-.65, "c9c3b4")
    strip(m, i, a, c-.65, a, c, "777d7e")
    under(m, i, b, d-.65, b, d, "8c9293")
    if m.detail:
        under(m, i, 28.1, 33.2, 28.1, 33.8, STEEL)
        lo, hi = (i, i+1) if i % 2 else (i+1, i)
        m.beam((*at(lo, 28.1), 33.5), (*at(hi, 28.1), 41), .2, STEEL, 4)


def bow(face, reach, half, s, inner, n=8):
    """A shallow curved front bulging from a straight tower wall."""
    arc = [(face+reach*(1-(2*j/n-1)**2), -half+2*half*j/n) for j in range(n+1)]
    pts = [(inner, -half)]+arc+[(inner, half)]
    return pts if s > 0 else [(-x, y) for x, y in pts[::-1]]


def tower(m, s):
    """Suites above one sideline. s is -1 for the west side, 1 for the east."""
    west = s < 0
    x0, x1, half = 85.8, 101.4, 46.3
    mid, wide = s*(x0+x1)/2, x1-x0
    base = 5 if west else -9
    m.box(mid, 0, base, wide, 2*half, 21.8-base, RED, top=False, bottom=False)
    m.box(mid, 0, 21.8, wide, 2*half, 31.6, ashlar(CREAM), top="55595a" if west else "bdbcb4", bottom=False)
    # The suites look over the stand in long dark recesses between ledges.
    front = m.wall((s*x0, half*s), (s*x0, -half*s))
    for j in range(5):
        z = 33.1+j*4.0
        front.panel(half, z, 2*half-3.4, 2.15, GLASS, .06)
        front.box(half, z-.62, 2*half-1.2, 1.5, .52, CREAM, .75)
        front.panel(half, z-.75, 2*half-1.2, .13, RAIL, .1)
        rooms = 23
        for k in range(rooms):
            if (k*7+j*11+(3 if west else 0)) % 13 in (0, 5):
                front.panel(1.7+(k+.5)*(2*half-3.4)/rooms, z+.15, 3.3, 1.8, window("43504f"), .11)
        if m.detail:
            for k in range(1, rooms):
                front.panel(1.7+k*(2*half-3.4)/rooms, z, .2, 2.15, SAND, .13)
    # Street wall: orange courses, tall glazed slots and brick bays beside the bow.
    street = m.wall((s*x1, -half*s), (s*x1, half*s))
    ends = [m.wall((s*x0, -half*s), (s*x1, -half*s)), m.wall((s*x1, half*s), (s*x0, half*s))]
    for w in [street]+ends:
        for z in ((22, 31.2, 40.4, 49.6) if not m.detail else (22, 26.6, 31.2, 35.8, 40.4, 45, 49.6)):
            w.panel(w.length/2, z, w.length, .2, RAIL, .07)
        w.panel(w.length/2, 52.6, w.length, .8, SAND, .12)
        w.panel(w.length/2, 20.8, w.length, 1, CREAM, .12)
    for side in (-1, 1):
        c = half+side*37.4
        street.panel(c, 23.4, 8.4, 16, GLASS, .1)
        street.panel(c+side*2, 12.2, 11, 7.6, GLASS, .1)
        for j in range(4 if m.detail else 0):
            street.panel(c, 26.4+j*3.4, 8.4, .5, SILVER, .16)
        for j in range(3 if m.detail else 0):
            street.panel(c-2.8+j*2.8, 23.4, .28, 16, SILVER, .18)
        for z in (24.4, 34.6):
            street.panel(c+side*1.4, z, 2.4, 1.9, window("4a5a5c"), .22)
    for w in ends:
        for j in range(4):
            for k in (.3, .7):
                if m.detail or k > .5:
                    w.panel(w.length*k, 32.7+j*4.6, 1.7, 1.9,
                            window("3f4c4e") if (j*3+round(k*10)) % 7 == 0 else GLASS, .1)
    # Curved club fronts. The west one is deeper, with a projecting terrace below.
    if west:
        half_bow, reach, bottom, floors = 29.5, 5.3, 35.2, 4
        terrace = bow(x1, 9.8, 29.5, s, x1-1)
        m.prism(terrace, 25.6, 35.2, SILVER, cap=DECK, bottom=True)
        for z, h, tint in ((26.9, 3.5, GLASS), (30.6, .24, ORANGE), (34.6, .24, ORANGE)):
            for w in m.walls(terrace)[1:-2]:
                w.panel(w.length/2, z, w.length, h, tint, .1)
        for i, w in enumerate(m.walls(terrace)[1:-2]):
            if i in (2, 6):
                w.panel(w.length*.5, 27.4, w.length*.5, 2.2, window("46565a"), .16)
            w.panel(w.length/2, 35.2, w.length, 1.15, "9bb3b5", .02)
        for j in range(9):
            y = -26+j*6.5
            r = 9.4*(1-(y/29.5)**2)
            m.beam((-x1+.2, y, 17), (-x1-max(r-1, .6), y, 25.7), .62, "a3a19b", 4)
    else:
        half_bow, reach, bottom, floors = 17, 3.7, 41.1, 3
        terrace = bow(x1, 5.8, 19, s, x1-1)
        m.prism(terrace, -9, 41.1, ashlar(CREAM), cap=DECK)
        for i, w in enumerate(m.walls(terrace)[1:-2]):
            for j in range(8):
                z = 4+j*4.6
                w.panel(w.length/2, z, w.length*.96, 2.2, GLASS, .08)
                if (i*5+j*3) % 17 == 0:
                    w.panel(w.length/2, z+.2, w.length*.5, 1.8, window("46565a"), .14)
    plan = bow(x1, reach, half_bow, s, x1-1)
    m.prism(plan, bottom, 53.35, metal("536369") if west else ashlar(CREAM), cap="8f9390")
    step = (53.35-bottom)/floors
    for j in range(floors):
        z = bottom+step*(j+1)-2.1
        for i, w in enumerate(m.walls(plan)[1:-2]):
            w.panel(w.length/2, z, w.length, 2.1, SILVER if west else CREAM, .5 if west else .1)
            if m.detail:
                w.panel(w.length/2, z+.9, w.length, .2, ORANGE, .56 if west else .16)
            if not west:
                w.panel(w.length/2, z-1.9, w.length, 1.9, GLASS, .1)
            if (i*3+j*5) % 11 == 0:
                w.panel(w.length/2, z-1.7, w.length*.6, 1.5, window("46565a"), .14)
    # Rooftop volumes, plant and the gantries carrying the floodlights.
    if west:
        for y, d in ((28, 23), (-29, 24)):
            m.box(-98.6, y, 53.4, 6.6, d, 4.9, SILVER, bottom=False, top="b4b9ba")
        m.box(-89, 0, 53.4, 4, 74, 1.9, "777d7f", bottom=False)
    else:
        for y, d in ((22.5, 24), (-30.5, 20)):
            m.box(95, y, 53.4, 13.4, d, 5, ashlar(CREAM), bottom=False, top="c9c7bd")
        if m.detail:
            mechanical(m, 97.5, -7, 53.4, 7, 18, 2.6, "a8adac")
    banks = ((-38.5, 18), (-1.5, 43), (38, 18)) if west else ((-28, 13), (-2.5, 35), (27.5, 14))
    x, z = s*92.3, 57.6 if west else 59.6
    for y, width in banks:
        n = max(2, round(width/9))
        for j in range(n):
            p = y+width*((j+.5)/n-.5)
            m.box(x, p, 53.4, .42, .42, z-53.4, STEEL, top=False, bottom=False)
            if m.detail:
                m.beam((x, p, z-.4), (x+s*4.4, p, 53.4), .17, STEEL, 4)
        m.box(x+s*.25, y, z, .4, width, 4.1, "8d9596")
        w = m.wall((x, y+s*width/2), (x, y-s*width/2))
        # Separate lamp heads keep the bank from reading as a solid bar.
        cells = round(width/2.6)
        for r in range(2):
            for j in range(cells):
                w.panel(width*(j+.5)/cells, z+.45+r*1.9, width/cells*.62, 1.15, lit("fff3d4"), .12)
        m.light(x-s*1.5, y, z+2, 17, "ffefcf")


def boards(m):
    # South: a freestanding cabinet behind the rim on two great columns.
    y = -124
    m.box(0, y, 43.3, 40, 3.6, 14, "25282a")
    m.box(0, y, 57.3, 27, 2.6, 2.2, "2d2f30")
    for face in (m.wall((20, y+1.8), (-20, y+1.8)), m.wall((-20, y-1.8), (20, y-1.8))):
        for k in range(3):
            face.panel(6.9+k*13.1, 46.4, 12, 9.6, display(("b9703b", "9a5c37", "b9703b")[k]), .12)
        face.panel(20, 43.5, 40, .28, ORANGE, .1)
        face.panel(20, 57.7, 25, 1.3, ORANGE, .5) if m.detail else None
    m.beam((-20.5, y-1, 37), (20.5, y-1, 37), 1.25, "ded9cf", 8 if m.detail else 5)
    for x in (-13, 13):
        m.column(x, y-1, -9, 1.35, 46, "ded9cf", 10 if m.detail else 5, cap=False)
        m.beam((x, y-1, 24), (x*.35, at(NORTH_END+11, 23)[1], 14), .4, STEEL, 4)
    for x in (-17.5, -7.5, -4.5, -1.5, 1.5, 4.5, 7.5, 17.5):
        m.column(x, y-.6, 37.5, .75, 6, "ded9cf", 6 if m.detail else 3, cap=False)
    # North: a wide display under the canopy with a dark social deck below.
    m.box(0, 106.8, 33.1, 45, 1.6, 9.8, "26292a")
    m.wall((-22.5, 106), (22.5, 106)).panel(22.5, 33.8, 43.4, 8.5, display("c4743a"), .1)
    m.box(0, 105.6, 28.2, 46, 6, 4.5, "565d60", top="8b8f8e")
    w = m.wall((-23, 102.6), (23, 102.6))
    w.panel(23, 30, 44, 1.9, GLASS, .06)
    for j in (1, 4, 5, 9):
        w.panel(3+j*4.4, 30.1, 2.6, 1.6, window("4a4f4c"), .1)
    # Eight blank panels stand on the open rim where the letters are.
    for side in (-1, 1):
        for k in range(4):
            i = NORTH_END+3+k if side < 0 else COUNT-3-k
            (px, py), (u, v) = STATIONS[i]
            m.box(px+u*23, py+v*23, 39.6, 4.4, .5, 4.4, "f0ece1" if k % 2 else ORANGE, atan2(v, u)+pi/2)


def gallery(m, outer, inner, base, levels):
    """An open curved concourse block on concrete piers."""
    plan = outer+inner[::-1]
    n = len(outer)
    core = [along(a, b, .45) for a, b in zip(outer, inner)]
    for a, b, c, d in zip(core, core[1:], inner, inner[1:]):
        m.quad((*b, base), (*a, base), (*a, levels[-1]), (*b, levels[-1]), SHADE)
    for z in levels:
        m.cap(plan[::-1], z, CONCRETE)
        for a, b in edges(plan[::-1]):
            m.wall(a, b).panel(hypot(b[0]-a[0], b[1]-a[1])/2, z-.8, hypot(b[0]-a[0], b[1]-a[1]), .8, STEEL, 0)
    for z in levels:
        for a, b in edges(plan[::-1]):
            w = m.wall(a, b)
            if m.detail:
                w.panel(w.length/2, z+.95, w.length, .18, RAIL, 0)
                w.panel(w.length/2, z+.5, w.length, .13, RAIL, 0)
    for row in (outer, inner):
        for p in row:
            m.box(*p, base, .75, .75, levels[-1]+1.3-base, STEEL, top=STEEL if m.detail else False, bottom=False)
            if m.detail:
                m.box(*p, base, 1.35, 1.35, 12.3-base, CONCRETE, bottom=False)


def entries(m):
    # North ramp and concourse block.
    gallery(m, [(25, 136), (36, 134), (47, 130.4), (58, 125), (68, 119.2), (80, 111.5), (91, 102.5)],
            [(23, 123.2), (33, 121.8), (43, 118.8), (53, 114), (62, 108.6), (72, 102), (82, 94.2)],
            3, (14.9, 18.6, 22.3, 26))
    # Northwest gate: two brick towers joined by a curved canopy.
    posts = [(-94, 102.4), (-86, 109.7), (-79, 115.2), (-72, 119.7), (-63.8, 125)]
    for (x, y), a in ((posts[0], .86), (posts[-1], .5)):
        m.box(x, y, 1, 8.6, 8.6, 19.6, RED, a, bottom=False)
        m.box(x, y, 20.6, 9.4, 9.4, .7, CREAM, a)
        m.box(x, y, 21.3, 7.2, 7.2, 2.3, RED, a, top="8a8379", bottom=False)
        m.box(x, y, 9.8, 8.9, 8.9, .7, CREAM, a, top=False, bottom=False)
        m.light(x, y, 9, 7, "ffcf91")
    for a, b in zip(posts, posts[1:]):
        w = m.wall(b, a)
        w.box(w.length/2, 15.4, w.length+.3, 4.2, .7, CREAM)
        w.box(w.length/2, 16.1, w.length+.3, 2.2, 1.9, RED, top=CREAM)
    for p in posts[1:-1]:
        m.box(*p, 2, 1.5, 1.5, 13.4, RED, .7, top=False, bottom=False)
    # Ground gates are low openings on alternate bays of the open frame.
    for i in list(range(1, NORTH_END-1, 3))+list(range(NORTH_END+2, COUNT-2, 3)):
        d = 28.6 if i < NORTH_END else 24.6
        w = m.wall(at(i, d), at(i+1, d))
        z = ground(*w.xy(w.length/2))
        w.box(w.length/2, z+4.3, w.length*.7, 1.5, .35, RAIL)
        m.light(*w.xy(w.length/2, 1.6), z+3, 6, "ffcb8c")
    # South ramp, falling west from the scoreboard terrace to the street.
    line = [(7, -132.4, 20.7), (-9, -132.8, 20.7), (-24, -135.6, 18.4), (-40, -139.6, 15.9),
            (-56, -143.4, 13.4), (-72, -146.3, 11.0)]
    for (x, y, z), (u, v, t) in zip(line, line[1:]):
        d = hypot(u-x, v-y)
        nx, ny = (v-y)/d*4.4, -(u-x)/d*4.4
        a, b, c, e = (x-nx, y-ny), (u-nx, v-ny), (u+nx, v+ny), (x+nx, y+ny)
        m.quad((*a, z), (*b, t), (*c, t), (*e, z), CONCRETE)
        m.quad((*e, z-.9), (*c, t-.9), (*b, t-.9), (*a, z-.9), DECK)
        for p, q, h, k in ((a, b, z, t), (c, e, t, z)):
            for tint, lo, hi in ((STEEL, -.9, .15), (RAIL, .9, 1.15))[:2 if m.detail else 1]:
                m.quad((*q, k+lo), (*p, h+lo), (*p, h+hi), (*q, k+hi), tint)
                m.quad((*p, h+lo), (*q, k+lo), (*q, k+hi), (*p, h+hi), tint)
        m.box(x, y, -6, 1.1, 5.4, z+5, CONCRETE, atan2(v-y, u-x), top=False, bottom=False)
    m.cap([(-9, -128.5), (-9, -119.5), (9, -119.5), (11, -128.5)], 20.7, CONCRETE)


def build(m):
    field(m)
    bowl(m)
    structure(m)
    for s in (-1, 1):
        tower(m, s)
    boards(m)
    entries(m)
    # Broad, soft pools keep the lawn legible at night.
    for x in (-13, 13):
        for y in (-45, -15, 15, 45):
            m.light(x, y, 9, 34, "ffeecb")
