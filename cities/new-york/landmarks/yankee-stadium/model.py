"""Yankee Stadium, 1 East 161st Street, the Bronx.

Plan and levels follow the city footprint and airborne lidar. The bowl is a
fan of stations around C, one for each scalloped bay of the roof frieze.
Heights are metres above the map's ground at the middle of the field.
"""
from math import sin, cos, pi, radians, degrees, atan2, hypot
from art import (along, circle, rectangle, edges, metal, glass, window, warm, lit, ashlar,
                 turf, clay, display, standing_seam, pavers)
from architecture import stand

OUTER = [(-.9,131.4),(-14.1,126.8),(-15.6,130.3),(-35.2,122.2),(-33.6,117.9),(-41.3,110.4),
         (-52.5,97.1),(-115.2,14.1),(-118.8,8.5),(-125.8,-9.2),(-127.3,-20.3),(-126.4,-26.8),
         (-134.2,-28.8),(-127.8,-53.2),(-123.2,-52.1),(-120.3,-60.2),(-116,-67),(-104.8,-80.5),
         (-94.8,-88.3),(-26.7,-122.5),(-13,-128.2),(3.2,-133),(11.5,-134.5),(11.3,-138.7),
         (32.5,-140.3),(32.8,-136.9),(50.9,-135.9),(61.4,-134.2),(130.2,22.1),(123.7,25.3),
         (116.6,46.7),(120.7,56.1),(96.6,67),(105.2,87),(.5,133.8)]
PLACE = dict(name="Yankee Stadium", at=[-73.92645, 40.82965], angle=0, group="stadium",
             order=43, detail=74, view=[-8, -14, 12, 16.72, 50, 34],
             replace=[OUTER], clear=[OUTER], anchor=[0, 0, 41])

C = (-5, 0)
# Bearing, then radius of the lower rail, main deck, upper deck, roof lip,
# back of the roof and outer edge of the ring behind it.
FAN = [(61.9,72.3,84.6,91.2,101.4,112.1,119.5),(67.9,71.3,82,90,100.5,111.1,118),
       (73.9,69.1,80.5,88.4,99,109.6,116.5),(79.9,66.3,78.4,86.4,96.8,107.6,115),
       (86,56.1,75.3,83.5,94.1,105.1,113),(92.2,46.4,71.8,80.4,90.9,102.1,110),
       (98.6,42.1,67.7,76.7,87.3,98.7,106.5),(105.1,40.3,63.8,72.5,83.5,94.9,103),
       (112,38.8,60.7,69,79.6,90.8,99.5),(119.5,37.3,58.6,66.6,76.9,87.6,97.5),
       (127.4,36.6,57.6,65.4,75.8,85.9,97.8),(135.4,36,57.4,65,75.1,85.5,97),
       (143.4,35.7,57.1,65.1,75.1,85.6,96.2),(151.4,35.1,57.7,65.9,76.1,86.5,97.3),
       (159,36.2,59.3,67.6,78.2,89.2,100),(166.1,37.7,61.8,70.6,81.8,93.2,104.7),
       (172.7,39.9,65.3,74.8,86,97.5,110.7),(179.1,42.8,69.6,79.2,89.9,101,116.2),
       (185.4,46.7,74.1,82.6,93.1,104.1,121.3),(191.5,51.9,76.9,85.2,95.8,106.5,123.8),
       (197.7,55.1,78.8,87.1,97.5,108.1,124),(203.8,56.6,79.9,87.9,98.4,108.9,118),
       (210,56.2,80,87.9,98.4,108.9,116),(216.1,54.7,79.5,87.3,98.1,108.5,115.5),
       (222.2,52.1,77.8,86.1,96.5,107.1,114.4),(228.4,50,74.9,83.8,94,105,112.8),
       (234.7,48.6,72.9,81.3,91.8,102.5,109.8),(241.3,47.9,72.1,80.1,90.2,101,108.4),
       (248,47.7,72,79.9,89.9,100.6,108),(254.6,49.2,72.5,80.8,91,101.7,109.7),
       (261.2,50.3,74,82.1,92.4,103,110.5),(267.6,51.8,75.4,83.3,93.8,104.5,111.8),
       (273.8,53.2,77.2,85.4,95.9,107.1,114.4),(279.6,55.1,79.8,88.4,99.5,110.4,118),
       (285.3,56.9,83.2,91.8,102.6,113.3,122),(291.1,60.1,86,94.2,104.5,115.1,126),
       (296.8,67.5,87.3,95.2,105.4,115.8,128),(302.5,79.2,87.4,95.4,105.5,116,126.5),
       (308.2,81.2,86.4,94.4,104.8,115.3,124.5),(313.9,79.5,84.3,92.3,103,113.7,122.6),
       (319.7,77.7,83.8,90.5,100.9,111.5,118.7)]

# Bearing and radius of the outfield wall in the lidar, pole to pole. City
# footprints put the bullpens inside the field, so they are not used here.
WALL = [(331,76.5),(336,77.5),(342,79),(348,80.5),(354,83),(360,84.5),(366,84),(372,83.5),
        (378,82.7),(384,81.5),(390,79.5),(396,77),(402,74),(408,72.5),(414,71.5),(420,70.5)]

LEVEL = 2.2           # playing surface, just clear of the map's ground
UPPER = 19.2          # front rail of the terrace deck
ROOF = 27.25          # flat roof behind the canopy
LIP = 37.4            # inner edge of the canopy
RACK = 40.3           # top of the light racks

STONE = ashlar("ddd3bf")
PALE = "e9e1d0"
TRIM = "cfc4af"
GRANITE = "98948f"
PANEL = metal("8fa0ae")
CONCRETE = "bdbab2"
DECK = "d4d2cb"
WHITE = "f3f4f0"
NAVY = "2d4468"
SEAT = "38558a"
BENCH = "aab2ba"
DARK = "28323f"
PANE = glass("33424f")
SLOT = "56616b"
LAMP = lit("fffbe9")
STEEL = metal("a9b2b7")
DIRT = clay("bd7f59")
TRACK = clay("a8624f")


def polar(a, r):
    return (C[0]+r*cos(radians(a)), C[1]+r*sin(radians(a)))


def wall_radius(a):
    for p, q in zip(WALL, WALL[1:]):
        if p[0] <= a <= q[0]:
            return p[1]+(q[1]-p[1])*(a-p[0])/(q[0]-p[0])
    raise ValueError("Bearing outside the outfield")


FENCE = [(15.4,66.5),(3.9,64.5),(-7.9,44.5),(-14.7,38.7),(-28.8,27.6),(-35.9,18.4),(-56.7,-12),
         (-57.6,-18),(-56.9,-22.7),(-52.8,-29.2),(-48.6,-32.6),(-18.5,-46.2),(-8.6,-51.5),
         (19.3,-56.7),(38.1,-67.5),(40.7,-66.8),(45.4,-63.7),(48.5,-60)]+[polar(*p) for p in WALL]
GRASS = [(15.6,61.8),(7,60.5),(-4.4,41.3),(-14.6,34),(-25.3,24.4),(-30.3,17.9),(-51.7,-12.6),
         (-52.7,-15.5),(-52.4,-21.2),(-49.2,-26.2),(-46.4,-28.5),(-16.5,-42),(-7.1,-47),
         (21,-52.3),(38.8,-62.4),(42.3,-60.2),(44.7,-57.3)]+[polar(a, r-4.7) for a, r in WALL]


def rings():
    """Six polylines, clockwise, with the field on their right. Both ends of
    the horseshoe are cut square to the outfield, not along the fan."""
    line = [[polar(row[0], row[k]) for row in FAN] for k in range(1, 7)]
    head = [(63.5,-34), (56,-49.5), (64.6,-50.2), (80,-52), (92.5,-52), (99,-47.5)]
    tail = [(38.1,57), (37.5,72.5), (45,77.5), (52.5,85), (62.5,92.5), (68,97.5)]
    return [[h]+p[::-1]+[t] for h, p, t in zip(head, line, tail)]


RINGS = rings()


def bays(m):
    """Every frieze bay up close, every second one from a distance."""
    return RINGS if m.detail else [line[:-1:2]+line[-1:] for line in RINGS]


def ring_radius(a):
    a %= 360
    for p, q in zip(FAN, FAN[1:]):
        if p[0] <= a <= q[0]:
            t = (a-p[0])/(q[0]-p[0])
            return p[6]+(q[6]-p[6])*t
    return FAN[0][6] if a < 180 else FAN[-1][6]


def pick(*n):
    """A stable, uneven choice of occupied rooms."""
    v = 7
    for i in n:
        v = (v*31+i*17+11) % 997
    return v % 100


def block(w, s, z, width, depth, h, tint, out=0, top=None):
    """A ledge or pier. Far away, only its face and upper side matter."""
    if w.model.detail:
        w.model.box(*w.xy(s, out), z, width, depth, h, tint, w.angle, top, bottom=False)
        return
    o = out+depth/2
    w.panel(s, z, width, h, tint, o)
    if h < 2:
        w.model.quad(w.pt(s-width/2, z+h, o), w.pt(s+width/2, z+h, o),
                     w.pt(s+width/2, z+h, o-depth), w.pt(s-width/2, z+h, o-depth), top or tint)


def sector(a, b, r, s, n=6):
    out = [polar(a+(b-a)*i/n, s) for i in range(n+1)]
    return out+[polar(b+(a-b)*i/n, r) for i in range(n+1)]


# ---------------------------------------------------------------- field

def diamond(m):
    m.prism(FENCE, -3, LEVEL, CONCRETE, TRACK)
    m.cap(GRASS, LEVEL+.05, turf("5f9c4c"))
    a = radians(15.5)
    home = (-42.27, -19.43)
    turn = a-pi/4

    def at(u, v):
        return (home[0]+u*cos(turn)-v*sin(turn), home[1]+u*sin(turn)+v*cos(turn))
    if m.detail:
        # Mowing bands run parallel to the line from home to center field.
        for k in range(-9, 9):
            poly = GRASS
            for s, lim in ((1, k*11.), (-1, k*11.+5.5)):
                cut = []
                for p, q in edges(poly):
                    u = s*(-(p[0]-home[0])*sin(a)+(p[1]-home[1])*cos(a)-lim)
                    v = s*(-(q[0]-home[0])*sin(a)+(q[1]-home[1])*cos(a)-lim)
                    if u >= 0:
                        cut.append(p)
                    if u*v < 0:
                        cut.append(along(p, q, u/(u-v)))
                poly = cut
                if len(poly) < 3:
                    break
            if len(poly) > 2:
                m.cap(poly, LEVEL+.09, turf("6cab57"))
    mound = at(13.04, 13.04)
    arc = [(mound[0]+28.96*cos(a+radians(d)), mound[1]+28.96*sin(a+radians(d)))
           for d in range(-66, 67, 6 if m.detail else 22)]
    m.cap(arc+[at(-1.3, 27.6), at(-1.3, -1.3), at(27.6, -1.3)], LEVEL+.13, DIRT)
    m.cap([at(1.4, 1.4), at(26, 1.4), at(26, 26), at(1.4, 26)], LEVEL+.17, turf("65a452"))
    m.cap(circle(*home, 4, 20 if m.detail else 9), LEVEL+.21, DIRT)
    m.column(*mound, LEVEL+.17, 2.74, .25, DIRT, 14 if m.detail else 6, 1.4)
    for i, j in ((1, 0), (1, 1), (0, 1)):
        m.box(*at(27.43*i, 27.43*j), LEVEL+.13, .6, .6, .14, WHITE, turn, bottom=False)
    for u, v in ((96.6, 0), (0, 95.4)):
        end = at(v, 0) if v else at(0, u)
        w = m.wall(home, end)
        m.box(*along(home, end, .5), LEVEL+.21, w.length, .16, .03, WHITE, w.angle, bottom=False)
        m.column(*end, LEVEL, .16, 24, metal("f0c531"), 6)
    if m.detail:
        m.box(*mound, LEVEL+.42, .2, .66, .05, WHITE, a, bottom=False)
        m.box(*home, LEVEL+.21, .5, .5, .04, WHITE, turn, bottom=False)
        for s in (-1, 1):
            m.box(*at(-.5+s*.9 if s > 0 else .5-1.4, -.5-.9*s), LEVEL+.21, 1.2, 1.8, .02, "d9a783", a, bottom=False)
    # Padding is low around the infield and tall between the foul poles.
    for p, q in edges(FENCE):
        if hypot(q[0]-p[0], q[1]-p[1]) < .5:
            continue
        mid = along(p, q, .5)
        deep = hypot(mid[0]-home[0], mid[1]-home[1]) > 86
        h = 2.5 if deep else 1.05
        w = m.wall(q, p)
        block(w, w.length/2, LEVEL, w.length+.3, .4, h, NAVY, .2)
    for x, y, ang in ((-36.5, -40.6, -.424), (-47.2, 5.6, .965)):
        m.box(x, y, LEVEL, 21, 4, 1.25, "3b4756", ang, top="c9cdca", bottom=False)


# ------------------------------------------------------------- seating

def canopy(m, front, back, ring):
    n = len(front)-1
    for k in range(n):
        a, b, c, d, e, f = front[k], front[k+1], back[k], back[k+1], ring[k], ring[k+1]
        top, low = LIP, LIP-.5
        m.quad((*a, top), (*b, top), (*d, low), (*c, low), standing_seam("d5d9d8"))
        m.quad((*b, top-.8), (*a, top-.8), (*c, low-.8), (*d, low-.8), "c8cccb")
        # Louvered back wall and the flat roof below it.
        m.quad((*d, ROOF), (*c, ROOF), (*c, low), (*d, low), metal("b6bfc3"))
        m.quad((*c, ROOF), (*d, ROOF), (*f, ROOF), (*e, ROOF), "c9c8c2")
        m.quad((*f, 8), (*e, 8), (*e, ROOF), (*f, ROOF), PANEL)
        w = m.wall(a, b)
        L = w.length
        # The frieze is an arched white screen between hanging posts.
        steps = 6 if m.detail else 4
        curve = [(i/steps, 34.05-1.15*(2*i/steps-1)**2) for i in range(steps+1)] if m.detail else \
            [(0, 32.9), (.25, 34.05), (.5, 32.9), (.75, 34.05), (1, 32.9)]
        for (u, z), (v, t) in zip(curve, curve[1:]):
            m.quad(w.pt(u*L, z, .1), w.pt(v*L, t, .1), w.pt(v*L, 38, .1), w.pt(u*L, 38, .1), WHITE)
        if m.detail:
            m.quad(w.pt(L, 33.6, -.1), w.pt(0, 33.6, -.1), w.pt(0, 38, -.1), w.pt(L, 38, -.1), "d5dad9")
            m.box(*w.xy(0, .12), 32.6, .7, .7, RACK-32.6, WHITE, w.angle, bottom=False)
        else:
            w.panel(0, 32.6, .7, RACK-32.6, WHITE, .3)
        w.panel(L/2, RACK-.24, L, .24, WHITE, .08)
        if m.detail:
            count = 13
            for i in range(count):
                if i in (3, 9):
                    continue
                s = .75+(L-1.5)*(i+.5)/count
                z = 34.6-1.15*(2*s/L-1)**2
                w.panel(s, z, .36, 37.2-z, SLOT, .13)
            w.panel(L/2, 39.02, L, .14, WHITE, .08)
        lamps = 6 if m.detail else 3
        for row in (38.25, 39.3) if m.detail else (38.7,):
            for i in range(lamps):
                w.panel((i+.6)*L/(lamps+.2), row, L/lamps*.52, .62 if m.detail else .9, LAMP, .16)
        if k % 2 == 0:
            m.wire(w.pt(0, RACK, .1), w.pt(0, RACK+7.5, .1), .09, WHITE)
            if m.detail:
                x, y, z = w.pt(0, RACK+7.3, .1)
                m.quad((x, y, z-1.2), (x+1.9, y+.5, z-1.35), (x+1.9, y+.5, z-.1), (x, y, z), NAVY)
                m.quad((x+1.9, y+.5, z-1.35), (x, y, z-1.2), (x, y, z), (x+1.9, y+.5, z-.1), NAVY)
        if m.detail and k % 3 == 1:
            m.box(*along(along(c, e, .5), along(d, f, .5), .5), ROOF, 2.6, 1.8, 1.5, "a5abac", w.angle, bottom=False)
    # Close both cut ends.
    for a, c, e, s in ((front[0], back[0], ring[0], 1), (front[-1], back[-1], ring[-1], -1)):
        pts = [(*a, LIP), (*c, LIP-.5), (*c, LIP-1.3), (*a, LIP-.8)]
        m.quad(*(pts if s > 0 else pts[::-1]), WHITE)


def bowl(m):
    rail, main, upper, lip, back, ring = bays(m)
    fan = FAN if m.detail else FAN[::-1][1::2][::-1]
    # Field level tucks beneath the main deck, and wraps past both poles.
    lower = [polar(a, r) for a, r in ((346,80.5),(341,79.3),(336,78))]+rail[1:]
    lower += [polar(a, r) for a, r in ((55,71.9),(48,73),(41,75),(33,78.8))]
    # The two ends stay clear of the taller bleachers behind them.
    rear = [polar(a, r) for a, r in ((346,88.6),(341,88.3),(336,88))]
    rear += [polar(row[0], row[2]+2.4) for row in fan[::-1]]+[polar(56,86.5)]
    rear += [polar(a, r) for a, r in ((55,86),(48,85.5),(41,85.5),(33,86.5))]
    for lo, i, j in ((4.45, 0, 3), (3.15, 3, len(lower)-4), (4.45, len(lower)-4, len(lower)-1)):
        stand(m, lower[i:j+1], rear[i:j+1], lo, 5.25, 6, SEAT, base=.4)
    stand(m, main, [along(p, q, 1.44) for p, q in zip(main, upper)], 6.05, 9.0, 5, SEAT, base=4.75)
    # Suites are recessed in the shade under the terrace deck.
    wall = [along(p, q, .32) for p, q in zip(upper, lip)]
    for k, (a, b) in enumerate(zip(wall, wall[1:])):
        w = m.wall(a, b)
        w.panel(w.length/2, 6.4, w.length, 12.4, DARK, 0)
        for j in range(2):
            z = 9.2+4.6*j
            for i in range(3 if m.detail else 0):
                on = pick(k, i, j) < 27
                w.panel((i+.5)*w.length/3, z+.4, w.length/3-.7, 2.7, warm("d6b98c") if on else PANE, .12)
            w.panel(w.length/2, z+3.7, w.length, .5, DECK, .5)
    split = [along(p, q, .43) for p, q in zip(upper, lip)]
    start = [along(p, q, .47) for p, q in zip(upper, lip)]
    high = [along(p, q, .82) for p, q in zip(lip, back)]
    stand(m, upper, split, UPPER, 22.0, 4, SEAT, base=UPPER-1.9)
    stand(m, start, high, 23.4, 34.2, 8, SEAT, base=21.6)
    for k, (a, b) in enumerate(zip(main, main[1:])):
        w = m.wall(a, b)
        w.panel(w.length/2, 5.3, w.length, .7, NAVY, .08)
        w = m.wall(upper[k], upper[k+1])
        w.panel(w.length/2, UPPER-1.4, w.length, 1.05, display("35588c") if k % 4 else display("7fa5c9"), .08)
    # Slanted concrete ends carry the raked decks out to the bleachers.
    for i, s in ((0, 1), (-1, -1)):
        pts = [(*upper[i], 17.3), (*back[i], 26), (*back[i], LIP-1), (*lip[i], 27.4), (*upper[i], UPPER+.4)]
        far = [(*main[i], 4.7), (*ring[i], 4.7), (*ring[i], ROOF), (*back[i], ROOF), (*back[i], 26), (*upper[i], 17.3)]
        for poly, paint in ((pts, "cfd2cf"), (far, CONCRETE)):
            for j in range(1, len(poly)-1):
                t = (poly[0], poly[j], poly[j+1])
                m.tri(*(t if s > 0 else t[::-1]), paint)
    canopy(m, lip, back, ring)


def outfield(m):
    # Bleachers on both sides of the center field block.
    for a, b, near, far, z, top in ((26,58,87.8,102.6,5.4,7.6), (331,351,90.4,103.6,5.4,8)):
        n = 5
        line = [polar(b+(a-b)*i/n, near) for i in range(n+1)]
        rear = [polar(b+(a-b)*i/n, far) for i in range(n+1)]
        stand(m, line, rear, z, top, 9, BENCH, base=1)
    # Walkways fill the gap between the bleachers and the ends of the main bowl.
    m.prism(sector(33, 60, 84, 118, 5), -1, 5.2, CONCRETE, DECK)
    m.prism(sector(326, 346, 87.5, 112, 4), -1, 5.2, CONCRETE, DECK)
    # Bullpens beside the garden and glass-fronted restaurant.
    for a, b, back in ((378.5, 392.6, 88), (346.3, 357.5, 90.6)):
        n = 4
        line = [polar(b+(a-b)*i/n, wall_radius(b+(a-b)*i/n)+.4) for i in range(n+1)][::-1]
        rear = [polar(b+(a-b)*i/n, back) for i in range(n+1)]
        m.prism(line+rear, -1, 2.7, NAVY, turf("6fa95a"))
        if m.detail:
            mid = (a+b)/2
            for d in (-1.2, 1.2):
                m.box(*polar(mid+d, 86.2), 2.7, 1.6, 6.5, .06, DIRT, radians(mid), bottom=False)
            m.box(*polar(b-1.6 if a > 360 else a+1.6, 86.6), 2.7, 6, 2, 1.5, "aab0ae", radians(mid), bottom=False)
    m.prism(sector(378, 386.5, 91.5, 104, 3), -1, 7.2, CONCRETE, DECK)
    m.prism(sector(351, 358, 91.5, 104, 3), -1, 7.2, CONCRETE, DECK)
    m.prism(sector(357.5, 378.5, 91.5, 98, 6), -1, 8.4, DARK, DECK)
    m.prism(sector(357.5, 378.5, 98, 106, 6), -1, 11.9, "39454f", "d9d3c5")
    m.prism(sector(357.5, 378.5, 85, 91.5, 6), -1, 2.5, NAVY, "b9ae98")
    for i in range(6):
        w = m.wall(polar(357.5+21*(i+1)/6, 91.5), polar(357.5+21*i/6, 91.5))
        for j in range(2 if m.detail else 1):
            w.panel((j*2+1)*w.length/(4 if m.detail else 2), 4, w.length/(2 if m.detail else 1)-.5, 3.4,
                    window("536574") if pick(i, j, 4) < 30 else PANE, .1)
        if m.detail:
            m.box(*polar(359+21*i/6, 89.6), 2.5, .5, 1.4, 1.5, "8d8478", radians(21*i/6), bottom=False)
    # Scoreboard wall. The tall middle section holds the main video screen.
    n = 18 if m.detail else 9
    pts = [331+77*i/n for i in range(n+1)]
    for i, (a, b) in enumerate(zip(pts, pts[1:])):
        mid = (a+b)/2-360
        tall = -.5 < mid < 17
        top, low = (31.1, 12.2) if tall else (25.1, 14.6)
        m.prism([polar(a, 105.6), polar(a, 108.4), polar(b, 108.4), polar(b, 105.6)],
                low, top, "4a5663", WHITE, bottom=True)
        w = m.wall(polar(b, 105.6), polar(a, 105.6))
        L = w.length
        if tall:
            w.panel(L/2, 12.9, L, 17.6, display("4d79a8"), .1)
        elif i*18//n in (4, 5, 12, 13):
            w.panel(L/2, 15.4, L, 7.8, display("41618a"), .1)
        else:
            w.panel(L/2, 15.4, L-.4, 7.8, NAVY, .1)
        w.panel(L/2, top-1.3, L, 1.3, WHITE, .2)
        for r in (106, 108) if m.detail else ():
            p = polar(a, r)
            m.column(*p, 7, .3, low-7, STEEL, 5, cap=False)
        if m.detail:
            m.beam((*polar(a, 108.3), 8.3), (*polar(b, 108.3), low), .16, STEEL, 4)
    m.box(*polar(331, 107), 7, 2.8, .5, 18.1, WHITE, radians(331))
    # Concourse roofs behind the board, stopping at the surveyed property edge.
    inner = [polar(331+77*i/12, 103.4) for i in range(13)]
    m.prism([(98.5,-49.8),(130.2,22.1),(123.7,25.3),(116.6,46.7),(120.7,56.1),(96.6,67),
             (105.2,87),(68,103.6)]+inner[::-1], -3, 8.35, STONE, "cfcdc6")
    m.prism([(100.5,-45.2),(130.2,22.1),(123.7,25.3),(119.5,37),(113.5,22),(114.5,8),(108,-22)],
            8.35, 12.4, STONE, "c6c5bf")
    m.prism([(108,40),(116.6,46.7),(120.7,56.1),(100,65.4),(97,58)], 8.35, 10.6, PANEL, "c9cac5")
    m.box(88, 81.5, 8.35, 21, 15, 2.6, "d9d8d2", -.417, top=standing_seam("e2e3df"), bottom=False)
    if m.detail:
        for i in range(4):
            m.box(80+5.3*i, 85-2.35*i, 10.95, 1.1, 13, 1.2, "aeb4b3", -.417, bottom=False)
        for i in range(2):
            m.column(104.5, 73.5-5*i-3, 8.35, 1.7, 2.2, "a4acad", 12)


# ------------------------------------------------------------- outside

def ground(p):
    """Map grade beside each facade, relative to the field's reference."""
    x, y = p
    return max(-1., min(1.7, -.15+.0075*(x+20)+.012*max(0, y)))


def arch(w, s, z, width, h, paint, out, n):
    """A tall round-headed window with a thin pale reveal."""
    m = w.model
    for grow, tint, o in ((.22, PALE, out-.05), (0, paint, out)) if m.detail else ((0, paint, out),):
        r = width/2+grow
        spring = z+h-width/2
        w.panel(s, z, r*2, spring-z, tint, o)
        pts = [w.pt(s+r*cos(pi*i/n), spring+r*sin(pi*i/n), o) for i in range(n+1)]
        for i in range(1, n):
            m.tri(pts[0], pts[i], pts[i+1], tint)


def bay(m, a, b, eave, key, hall=False, attic=True):
    w = m.wall(a, b)
    L = w.length
    z = ground(along(a, b, .5))
    block(w, L/2, z-2, L, .5, 7.1, GRANITE, .1)
    block(w, .9, z-2, 1.9, 1.5, eave-z+1.6, STONE, .35)
    size = min(2.15, L*.19)
    top = eave-(5.5 if attic else 2.4)
    for i in range(3):
        s = 1.8+(L-1.8)*(i+.5)/3
        bright = pick(key, i, 9) < (34 if hall else 16)
        paint = window("5d6c75") if bright else PANE
        arch(w, s, z+7, size, top-z-7, paint, .16, 7 if m.detail else 2)
        if attic and m.detail:
            for d in (-.62, .62):
                w.panel(s+d, eave-3.9, .92, 1.55, PANE, .12)
        if m.detail:
            w.panel(s, z+1.9, 1.9, 2.9, window("8f7a5a") if pick(key, i, 3) < 30 else DARK, .4)
            for t in (.36, .68):
                w.panel(s, z+7+(top-z-7)*t, size, .5, "6d7b80", .19)
    if attic and not m.detail:
        w.panel(L/2+.9, eave-3.9, L-4, 1.5, "7c8385", .12)
    if m.detail:
        block(w, L/2+.9, z+6.3, L-1.9, .6, .4, PALE, .2)
        if attic:
            w.panel(L/2+.9, eave-4.7, L-1.9, .35, PALE, .2)
        if hall:
            for t in (.36, .72):
                block(w, 1.8+(L-1.8)*t, z+4.9, 2.5, 1.7, .22, NAVY, 1.1)
    block(w, L/2, eave-.9, L+.7, 2.4, .9, PALE, .55, "cfcac0")


def path(points, spacing):
    """Resample a facade so each pilaster bay keeps nearly the same width."""
    reach = [0]
    for a, b in zip(points, points[1:]):
        reach.append(reach[-1]+hypot(b[0]-a[0], b[1]-a[1]))
    n = max(1, round(reach[-1]/spacing))
    out = []
    for i in range(n+1):
        d = reach[-1]*i/n
        k = max(j for j in range(len(points)-1) if reach[j] <= d+1e-6)
        out.append(along(points[k], points[k+1], min(1, (d-reach[k])/(reach[k+1]-reach[k]))))
    return out


def gate(m, a, b, depth, top, key):
    """Projecting stone portal with a flared cornice and three arches."""
    w = m.wall(a, b)
    L = w.length
    z = ground(along(a, b, .5))
    ring = [w.xy(0, 0), w.xy(L, 0), w.xy(L, -depth), w.xy(0, -depth)]
    flare = [w.xy(-1.5, 1.5), w.xy(L+1.5, 1.5), w.xy(L+1.5, -depth-.4), w.xy(-1.5, -depth-.4)]
    m.prism(ring, z-2, top-1.7, STONE, cap=False)
    m.prism(ring, top-1.7, top-.45, PALE, roof=flare, cap=False)
    m.prism(flare, top-.45, top, PALE, "c4c2ba")
    side = L*.235
    for s in (side/2, L-side/2):
        w.box(s, z-2, side, 1.1, top-z-5.8, STONE, .5)
        w.box(s, z-2, side+.1, 1.3, 7.3, GRANITE, .5)
        if m.detail:
            w.panel(s, z+6, 1.3, top-z-14, TRIM, 1.09)
            w.panel(s, z, 2, 3.6, DARK, 1.2)
    w.box(L/2, top-7.8, L-2*side, 1.1, 1.5, PALE, .45)
    span = L-2*side
    for i in range(3):
        s = side+span*(i+.5)/3
        arch(w, s, z+7.6, 2.15, top-z-17, window("6b7478") if pick(key, i, 1) < 45 else PANE, .12,
             7 if m.detail else 3)
        w.panel(s, z, 3, 3.9, warm("e2bd84"), .12)
        if m.detail:
            w.panel(s, z, .18, 3.9, STEEL, .16)
            for t in (.3, .62):
                w.panel(s, z+7.6+(top-z-17)*t, 2.15, .6, "6d7b80", .15)
    w.box(L/2, z+4.5, span*1.02, 3.4, .6, "dde0df", 1.6)
    m.light(*w.xy(L/2, 4.5), z+4.2, 13, "ffd9a0")


def shell(m):
    # Great Hall on 161st Street, between the two main gates.
    hall = path([(-127.8,-53.2),(-123.2,-52.1),(-120.3,-60.2),(-116,-67),(-104.8,-80.5),(-94.8,-88.3),
                 (-26.7,-122.5),(-13,-128.2),(3.2,-133),(11.5,-134.5)][1:], 11.6)
    ring = []
    for x, y in hall:
        a = degrees(atan2(y-C[1], x-C[0]))
        ring.append(polar(a, ring_radius(a)))
    for k, (a, b, c, d) in enumerate(zip(hall, hall[1:], ring, ring[1:])):
        m.quad((*a, -3), (*b, -3), (*b, 24.5), (*a, 24.5), STONE)
        m.quad((*a, 24.5), (*b, 24.5), (*d, 22.3), (*c, 22.3), standing_seam("d3dada"))
        m.quad((*c, 22.3), (*d, 22.3), (*d, ROOF+.5), (*c, ROOF+.5), PANEL)
        bay(m, a, b, 25, k, hall=True)
        if m.detail:
            m.beam((*a, 24.7), (*c, 22.5), .2, WHITE, 4)
        if k % 2 == 0:
            m.light(*m.wall(a, b).xy(5.8, 4), ground(a)+4, 10, "ffd49a")

    # Plaza paving, draped on the map's grade. It stops short of the street trees.
    front = [(-127.8,-53.2)]+hall+[(11.3,-138.7),(32.5,-140.3),(50.9,-135.9),(61.4,-134.2)]
    with m.drape():
        for a, b in zip(front, front[1:]):
            out = []
            for x, y in (a, b):
                d = hypot(x-10, y+20)
                out.append((x+(x-10)*9/d, y+(y+20)*9/d))
            m.quad((*out[0], .24), (*out[1], .24), (*b, .24), (*a, .24), pavers("d8cfbd"))
        w = m.wall((-134.2,-28.8), (-127.8,-53.2))
        m.quad(*[(*w.xy(u, v), .25) for u, v in ((-1, 14), (26, 14), (26, -1), (-1, -1))], pavers("cdc4b4"))

    # The west side drops to a lower eave below the metal clad upper ring.
    west = path([(-67,78),(-115.2,14.1),(-118.8,8.5),(-125.8,-9.2),(-127.3,-20.3),(-126.4,-26.8)], 11.8)
    for k, (a, b) in enumerate(zip(west, west[1:])):
        m.quad((*a, -3), (*b, -3), (*b, ROOF+.6), (*a, ROOF+.6), PANEL)
        w = m.wall(a, b)
        w.panel(w.length/2, -3, w.length, 22.5, STONE, .04)
        bay(m, a, b, 20, k+40)
        block(w, w.length/2, ROOF-.1, w.length, .9, .9, "d3d7d6")
        inner = []
        for x, y in (a, b):
            t = degrees(atan2(y-C[1], x-C[0]))
            inner.append(polar(t, ring_radius(t)-1.6))
        m.quad((*a, ROOF+.05), (*b, ROOF+.05), (*inner[1], ROOF+.05), (*inner[0], ROOF+.05), "c9c8c2")

    # Offices at the north corner.
    north = [(-.9,131.4),(-14.1,126.8),(-33.6,117.9),(-41.3,110.4),(-52.5,97.1),(-67,78)]
    arc = [polar(a, ring_radius(a)-.3) for a in (127,119.5,112,105.1,98.6,92.2,87)]
    m.prism(north+arc+[(7,128)], -3, 21, STONE, "c2c3be")
    face = path(north[2:], 11.8)
    for k, (a, b) in enumerate(zip(face, face[1:])):
        bay(m, a, b, 23.6, k+70)
    bay(m, north[0], north[1], 23.6, 77)
    # Low service wing facing the parking garage.
    m.prism([(7,128),(68,103.6),(70,98),polar(61.9,118.5),polar(73.9,115.5),polar(86,112)][::-1],
            -3, 8.4, STONE, "cccac3")
    # Southeast corner beside the elevated railway.
    south = [(32.8,-136.9),(50.9,-135.9),(61.4,-134.2),(98.5,-49.8)]
    arc = [polar(a, ring_radius(a)-4) for a in (319.7,313.9,308.2,302.5,296.8,291.1,285.3,279.6,276)]
    m.prism([(11.5,-134.5)]+south[:3]+[(79,-94)]+arc[2:], -3, 23.6, STONE, "c4c4be")
    for k, (a, b) in enumerate(zip(south[:2], [south[1], south[2]])):
        for i, (p, q) in enumerate(zip(path([a, b], 11.6), path([a, b], 11.6)[1:])):
            bay(m, p, q, 25, 80+3*k+i)
    river = path(south[2:], 11.6)
    for k, (a, b) in enumerate(zip(river, river[1:])):
        if k > 1:
            m.quad((*a, -3), (*b, -3), (*b, ROOF), (*a, ROOF), PANEL)
        w = m.wall(a, b)
        w.panel(w.length/2, -3, w.length, 22.5, STONE, .04)
        bay(m, a, b, 25 if k < 2 else 20, 90+k)
        if k > 1:
            t = [degrees(atan2(p[1]-C[1], p[0]-C[0])) for p in (a, b)]
            c, d = [polar(v, ring_radius(v)-2) for v in t]
            m.quad((*a, ROOF+.04), (*b, ROOF+.04), (*d, ROOF+.04), (*c, ROOF+.04), "c9c8c2")

    # Lower outfield walls along River Avenue and the service road.
    low = [((98.5,-49.8),(130.2,22.1),12.4), ((130.2,22.1),(123.7,25.3),12.4), ((123.7,25.3),(116.6,46.7),8.35),
           ((116.6,46.7),(120.7,56.1),10.6), ((120.7,56.1),(96.6,67),10.6),
           ((96.6,67),(105.2,87),8.35), ((105.2,87),(7,128),8.35)]
    for j, (a, b, top) in enumerate(low):
        w = m.wall(a, b)
        z = ground(along(a, b, .5))
        w.panel(w.length/2, -3, w.length, z+4.2, GRANITE, .2)
        block(w, w.length/2, top-.3, w.length+.2, .9, .8, PALE, .1)
        n = max(1, round(w.length/8.5))
        for i in range(n):
            s = (i+.5)*w.length/n
            if m.detail:
                w.box(i*w.length/n+.5, z-1, 1, .7, top-z+.7, STONE, .2)
            w.panel(s, z+2, w.length/n-3, 3.6, window("66737a") if pick(j, i, 6) < 18 else DARK, .24)

    gate(m, (-134.2,-28.8), (-127.8,-53.2), 8.4, 29.4, 1)
    gate(m, (11.3,-138.7), (32.5,-140.3), 6.2, 29.4, 2)
    gate(m, (-15.6,130.3), (-35.2,122.2), 5.2, 28.6, 3)
    # Portal roofs step back into the ring.
    m.prism([(-126.6,-27),(-122.2,-52),(-109,-49),(-113,-24)], 20, ROOF+2, STONE, "c6c6c0")
    # Stair and equipment houses on the ring, seen in the survey as four blocks.
    for x, y, wide, deep, ang, z in ((-112.5,-25,8,9,-1.4,33.2), (-57,-89.5,15,7,-.47,33.9),
                                   (-32.5,-101.5,14,7,-.42,33.9), (46,105.5,10,7,-.36,32.4),
                                   (-6,111.5,14,7,.1,30.2)):
        m.box(x, y, ROOF, wide, deep, z-ROOF, "bcc3c5", ang, top="d2d4d0", bottom=False)
    if m.detail:
        # Mechanical rows on the two corner roofs.
        for i in range(5):
            m.box(38+5.2*i, -127+.5*i, 23.6, 2.6, 9, 1.7, "adb4b5", .06, bottom=False)
        for i in range(4):
            x, y = along((-46,96), (-26,113), i/3)
            m.box(x, y, 21, 5, 3.2, 1.9, "aab1b2", .82, bottom=False)


def build(m):
    diamond(m)
    bowl(m)
    outfield(m)
    shell(m)
    for a in range(0, 360, 60):
        x, y = polar(a, 34)
        m.light(x+18, y, LEVEL+7, 40, "eef0e2")
