"""100 Congress · Austin, Texas."""
from art import (
    ashlar, brass, clear_glass, glass, lit, metal, pavers, turf, warm,
)

PLACE = {'name': '100 Congress',
 'at': [-97.74478642, 30.26399283],
 'angle': -17.58,
 'group': 'building',
 'order': 94,
 'view': [-6, -1.8, 39.9, 18.139, 45, -30],
 'detail': 67,
 'replace': [[-4.67, 0.87, 3, 3]],
 'anchor': [-9.1, -2, 98.91]}

# Centre of the tower, then half widths and half lengths of its nested bays.
# Each roof tier drops the widest pair of strips and the outermost end bay.
CX, CY = -9.1, -1.5
ACROSS = (6.1, 9.15, 12.2, 15.25)
ALONG = (35.75, 32.7, 29.65, 26.6)
LEVELS = (13.87, 63.97, 75.68, 87.09)
RIDGES = (75.68, 87.09, 98.7)
FLOORS = (13, 3, 3)

GRANITE = ashlar("dfbfac")
PODIUM = ashlar("dbc7b7")
TRIM = "e8d8c9"
DARK = glass("4b4350")
ROOM = warm("5d4c4a")
ROOFGLASS = glass("3d4552")
FRAME = metal("77696a")
DECK = "a58c82"


def sawtooth(tier):
    """Counterclockwise plan with square steps at all four corners."""
    n = 4-tier
    q = []                       # south-east quarter, from the end to the side
    for i in range(n):
        q.append((ACROSS[i], -ALONG[tier+i]))
        if i < n-1:
            q.append((ACROSS[i], -ALONG[tier+i+1]))
    south_east = q
    north_east = [(x, -y) for x, y in reversed(q)]
    north_west = [(-x, -y) for x, y in q]
    south_west = [(-x, y) for x, y in reversed(q)]
    return [(CX+x, CY+y) for x, y in south_east+north_east+north_west+south_west]


def room(floor, bay, side):
    """Occupied rooms, identical at both levels of detail."""
    h = (floor*73856093 ^ bay*19349663 ^ side*83492791) & 0xffffff
    h = ((h ^ h >> 9)*2654435761 >> 7) & 0xffff
    return ROOM if h % 100 < 17 else DARK


def shaft(m, tier):
    z, top, n = LEVELS[tier], LEVELS[tier+1], FLOORS[tier]
    plan = sawtooth(tier)
    m.prism(plan, z, top, GRANITE, cap="d3c8bc")
    pitch = (top-z)/n
    for side, f in enumerate(m.walls(plan)):
        long = f.length > 20
        for t in range(n):
            level = z+t*pitch
            floor = t+tier*13
            if long:
                # Broad corner panes bracket sixteen punched windows.
                corner, step = 3.72, (f.length-7.94)/16
                for e, s in enumerate((corner/2-.06, f.length-corner/2+.06)):
                    f.panel(s, level+.92, corner, 2.24, room(floor, 17+e, side), .06)
                for i in range(16):
                    f.panel(3.97+step*(i+.5), level+.92, 1.84, 2.24, room(floor, i, side), .06)
            else:
                # End bays and the small returns are continuous glass.
                count = 4 if f.length > 8 else 1
                width = (f.length+.12)/count
                for i in range(count):
                    f.panel(-.06+width*(i+.5), level+.92, width, 2.24, room(floor, i, side), .06)
                if m.detail and count > 1:
                    for i in range(1, 2*count):
                        f.panel(f.length*i/(2*count), level+.92, .09, 2.24, FRAME, .1)
            if m.detail and t:
                f.panel(f.length/2, level+.02, f.length, .11, TRIM, .045)
        if m.detail and long:
            step = (f.length-7.94)/16
            for i in range(17):
                f.panel(3.97+step*i, z, .1, top-z, TRIM, .04)


def gable(m, tier):
    """Glass tent over the central bay, one complete tier high."""
    z, top = LEVELS[tier+1], RIDGES[tier]
    w, end = ACROSS[0], ALONG[tier]
    # The lower pairs die into the next end bay. The highest runs through.
    runs = [(-end, end)] if tier == 2 else [(-end, -ALONG[tier+1]), (ALONG[tier+1], end)]
    rise = top-z
    for a, b in runs:
        for s in (-1, 1):
            def at(y, t, out=0):
                return (CX+s*(w*(1-t)+out*.88), CY+y, z+rise*t+out*.46)
            ends = (a, b) if s > 0 else (b, a)
            m.quad(at(ends[0], 0), at(ends[1], 0), at(ends[1], 1), at(ends[0], 1), ROOFGLASS)
            if m.detail:
                for t in (.25, .5, .75):
                    m.quad(at(ends[0], t-.005, .05), at(ends[1], t-.005, .05),
                           at(ends[1], t+.005, .05), at(ends[0], t+.005, .05), FRAME)
                n = round((b-a)/2.96)
                for i in range(1, n):
                    y = a+(b-a)*i/n
                    d = .06*s
                    m.quad(at(y-d, 0, .05), at(y+d, 0, .05), at(y+d, 1, .05), at(y-d, 1, .05), FRAME)
        m.box(CX, CY+(a+b)/2, top-.17, .5, b-a, .34, FRAME)
    for s in (-1, 1):
        y = CY+s*end
        f = m.wall((CX+s*w, y), (CX-s*w, y))
        m.tri(f.pt(0, z), f.pt(2*w, z), f.pt(w, top), DARK)
        f.panel(w, z-.1, 2*w, .42, GRANITE, .09)
        # The south gables carry thin red edge lights after dark.
        edge = lit("b8463e") if s < 0 else FRAME
        for u in (0, 2*w):
            m.beam(f.pt(u, z+.2, .1), f.pt(w, top, .1), .12, edge, 4)
        if m.detail:
            for t in (.25, .5, .75):
                f.panel(w, z+rise*t, 2*w*(1-t)-.3, .11, FRAME, .06)
        if tier == 2 and s < 0:
            f.panel(w, z+5.9, 1.15, 1.35, "29262b", .08)


def frontage(m, f, side, *, arches=True, upper=True, low=.3, top=13.87):
    """Double-height arches below one rectangular window in every bay."""
    n = max(1, round(f.length/4.55))
    bay = f.length/n
    for i in range(n):
        s = bay*(i+.5)
        if arches:
            w = min(3.3, bay*.73)
            if m.detail:
                f.arch(s, low, w+.62, 8.86-low, TRIM, .05, 10)
            f.arch(s, low, w, 8.5-low, room(i, 2*side+1, side), .1, 10 if m.detail else 5)
            if m.detail:
                f.panel(s, low, .12, 8.5-low, FRAME, .15)
                f.panel(s, 4.75, w, .3, brass("9b7a49"), .16)
        if upper:
            f.panel(s, 10.08, bay*.62, 2.42, room(i+3, side, side+2), .09)
            if m.detail:
                f.panel(s, 10.08, .1, 2.42, FRAME, .13)
    if upper and m.detail:
        f.panel(f.length/2, 9.3, f.length, .2, TRIM, .07)
    if m.detail:
        f.box(f.length/2, top-.5, f.length+.2, .3, .5, TRIM, .05)
    else:
        f.panel(f.length/2, top-.5, f.length, .5, TRIM, .1)


def lobby(m, f):
    """Three clear bays between granite piers, with vertical glass fins."""
    span = f.length/3
    for i in range(3):
        s = span*(i+.5)
        w = span-1.5
        f.panel(s, .1, w, 9.1, warm("65707a") if i == 1 else glass("4f6470"), .08)
        if m.detail:
            for j in range(5):
                f.box(s+w*(j/4-.5)*.96, .2, .1, .62, 8.9, clear_glass("8fbcc0"), .42)
            f.panel(s, 3.55, w, .16, FRAME, .13)
        for j in (-1, 1):
            f.panel(s+j*span*.25, 10.08, span*.31, 2.42, room(i, j+4, 5), .09)
    c = f.length/2
    f.box(c, 3.5, span-1.3, 2.3, .28, FRAME, 1.15)
    m.column(*f.xy(c, .8), .05, 1.35, 3.3, glass("5e727b"), 12 if m.detail else 6)
    f.box(c, 13.37, f.length+.2, .3, .5, TRIM, .05)
    for u in (-3.1, 3.1):
        m.light(*f.xy(c+u, 1.5), 3.3, 5.4, "ffc98a", m.detail)


def podium(m):
    # The plaza is cut out of the block in square 4.5 metre steps.
    south = [(6.5, -14.2), (10.8, -14.2), (10.8, -18.95), (15.3, -18.95), (15.3, -23.4),
             (19.8, -23.4), (19.8, -27.95), (24.35, -27.95), (24.35, -37.4)]
    north = [(24.35, 35.1), (24.35, 26.1), (19.8, 26.1), (19.8, 21.4), (15.3, 21.4),
             (15.3, 17), (10.8, 17), (10.8, 12.35), (6.5, 12.35)]
    plan = [(-24.55, -37.4)]+south[::-1]+north[::-1]+[(-24.55, 35.1)]
    m.prism(plan, -3.01, 13.87, PODIUM, cap=DECK)
    for i, f in enumerate(m.walls(plan)):
        if f.a == (6.5, -14.2):
            lobby(m, f)
        else:
            west = i == len(plan)-1
            frontage(m, f, i, arches=not west)
    # Lower north range, then the shallow one-storey terraces at both ends.
    ring = [(-24.4, 35.1), (20.05, 35.1), (20.05, 39.5), (-24.4, 39.5)]
    m.prism(ring, -3.01, 10.05, PODIUM, cap=DECK)
    for i, f in enumerate(m.walls(ring)):
        if i in (1, 2):
            frontage(m, f, 30+i, upper=False, top=10.05)
    for y0, y1 in ((-41.3, -37.4), (39.5, 41.4)):
        ring = [(-24.4, y0), (6.1, y0), (6.1, y1), (-24.4, y1)]
        m.prism(ring, -3.01, 5.38, PODIUM, cap=DECK)
        f = m.walls(ring)[0 if y0 < 0 else 2]
        f.row(7, .5, 3.3, 2.9, lambda i: room(i, 3, 1), out=.07)
        f.box(f.length/2, 5.02, f.length+.1, .24, .36, TRIM, .05)
    return south, north


def plaza(m, south, north):
    with m.drape():
        ring = south[:4]+[(15.3, -23.1), (21.2, -23.1), (21.2, 21.1), (15.3, 21.1)]+north[5:]
        m.cap(ring, .34, pavers("d6c7b6"))
        for y in (-10.1, 10.1):
            m.box(15.51, y, .17, 8.23, 2.46, .62, "a98474", top=turf("6b8654"))
            m.tree(16.37, y, .79, 7, "oak")


def build(m):
    south, north = podium(m)
    plaza(m, south, north)
    for tier in range(3):
        shaft(m, tier)
        gable(m, tier)
