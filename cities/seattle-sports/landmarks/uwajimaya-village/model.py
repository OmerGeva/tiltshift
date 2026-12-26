"""Uwajimaya Village, 2000: apartments around a roof garden, above a market.

The origin is the middle of the block. The market entrance and plaza are on the
negative Y side, Weller Street is north. Plan and heights follow the 2021
federal lidar. The storefront rhythm, window sizes and finishes are estimates.
"""
from math import atan2, cos, pi, sin

from art import (ashlar, circle, clay, glass, metal, pavers,
                 rectangle, shingle, standing_seam, warm, water)

PLACE = dict(
    name="Uwajimaya Village", at=[-122.32702078, 47.59708602], angle=0,
    group="attraction", view=[0, -4, 9, 18.15, 56, 28], detail=60,
    replace=[[(-39.3, -41.2), (-7, -44), (7, -44), (39.2, -41.2), (39.2, 38.4), (-39.3, 38.4)]],
)

SIDING = "7f8a96"
SIDING_DARK = "68737f"
WOOD = "996249"
SKIRT = "343a45"
TRIM = "eceff0"
STONE = ashlar("b8a298")
STRIPE = "8d7c78"
SLATE = shingle("5f6572")
TILE = clay("33689c")
NAVY = metal("2f5684")
GRAVEL = "bcb8ac"
MEMBRANE = "d3d0ca"
DECKING = "8b7263"
AWNING = standing_seam("41434b")
STEEL = metal("b9bfc2")
PANE = glass("869ca8")
LAMP = warm("98948c")
DARK = metal("33363d")
FAN = glass("9fb4bb")

DECK = 6.35
N_TOP, HIGH, LOW = 20.98, 15.68, 12.65

# Each range: outline, bottom, roof, storeys, roof finish.
RANGES = [
    ([(-39.1, 15.6), (-28.6, 15.6), (-28.6, 18.8), (29, 18.8), (29, 15.7),
      (36, 15.7), (36, 18.8), (39.2, 18.8), (39.2, 38), (-39.1, 38)], N_TOP, 5, GRAVEL),
    ([(-36, -11), (-29.2, -11), (-29.2, 9.6), (-36, 9.6)], HIGH, 3, MEMBRANE),
    ([(29.1, -11), (35.9, -11), (35.9, 9.6), (29.1, 9.6)], HIGH, 3, MEMBRANE),
    ([(-27.5, -28.7), (-18, -28.7), (-18, -30), (-3, -30), (-3, -19),
      (-18, -19), (-18, -17.8), (-27.5, -17.8)], HIGH, 3, MEMBRANE),
    ([(2.8, -30), (17.2, -30), (17.2, -28.7), (27.2, -28.7), (27.2, -17.8),
      (17.2, -17.8), (17.2, -19), (2.8, -19)], HIGH, 3, MEMBRANE),
    ([(-39.1, -38.7), (-28, -38.7), (-28, -11), (-30.7, -11), (-30.7, -23), (-39.1, -23)], LOW, 2, MEMBRANE),
    ([(27.2, -38.7), (38.9, -38.7), (38.9, -11), (27.2, -11)], LOW, 2, MEMBRANE),
    ([(-20.4, -38.8), (-7.6, -38.8), (-5.4, -35), (-5.4, -30), (-18, -30),
      (-18, -28.7), (-27.5, -28.7), (-27.5, -31), (-20.4, -31)], LOW, 2, DECKING),
    ([(5.3, -35), (7.6, -38.8), (27.2, -38.8), (27.2, -28.7), (17.2, -28.7),
      (17.2, -30), (5.3, -30)], LOW, 2, DECKING),
]
GABLES = [(-29.2, -9.2, (-26.9, -21.9, -16.7, -11.7)), (9.3, 29.1, (11.9, 16.9, 21.75, 26.75))]
PAVILIONS = [(-36.7, 35.5, 22.95, 5), (36.7, 35.4, 22.95, 5), (-36.8, -35.8, 14.75, 2), (36.6, -35.9, 14.75, 2)]
# Gabled bays on Weller Street: centre, half width, ridge height.
BAYS = [(-23.3, 3.1, 22.75), (-9, 3.1, 22.75), (10.5, 4.9, 24.9), (23.1, 3.1, 22.75)]


def inside(ring, x, y):
    hit = False
    for (a, b), (c, d) in zip(ring, ring[1:]+ring[:1]):
        if (b > y) != (d > y) and x < (c-a)*(y-b)/(d-b)+a:
            hit = not hit
    return hit


def solids():
    for ring, top, _, _ in RANGES:
        yield ring, top
    for a, b, _ in GABLES:
        yield rectangle((a+b)/2, -.7, b-a, 21.4), 12.7
    for x, y, eave, _ in PAVILIONS:
        yield rectangle(x, y, 6.7, 6.7), eave
    for x, half, top in BAYS:
        yield rectangle(x, 38.3, 2*half, 2.2), top-2
    for x in (-37.4, 37.4):
        for y in (7.2, -8.7):
            yield rectangle(x, y, 5, 4.6), 15.6


SOLIDS = list(solids())


def occupied(x, y, floor):
    """The same scattered rooms are lit at both levels of detail."""
    n = int(abs(x)*13)*73856093 ^ int(abs(y)*13+7)*19349663 ^ (floor+3+(x > 0)*7)*83492791
    return (n ^ n >> 11) % 100 < 17


def opening(m, face, s, z, w, h, floor, out=0, mullion=True):
    x, y = face.xy(s, out)
    pane = LAMP if occupied(x, y, floor) else PANE
    if m.detail:
        face.panel(s, z-.09, w+.2, h+.18, TRIM, out+.05)
        if mullion:
            split = (w-.07)/2
            for t in (-1, 1):
                face.panel(s+t*(split+.07)/2, z, split, h, pane, out+.1)
            return
    face.panel(s, z, w, h, pane, out+.1)


def windows(m, ring, z, top, floors, step=3.35, own=None):
    height = (top-z)/floors
    for face in m.walls(ring):
        n = int((face.length-.5)/step)
        if face.length > 1.9 and not n:
            n = 1
        for i in range(n):
            s = face.length*(i+.5)/n
            x, y = face.xy(s, .55)
            for f in range(floors):
                base = z+f*height+.85
                if any(r is not own and t > base+.6 and inside(r, x, y) for r, t in SOLIDS):
                    continue
                opening(m, face, s, base, min(1.6, face.length-.7), 1.62, f)


def gable(m, x, y, along_x, half, start, end, eave, ridge, roof, wall, over=.35):
    """A ridge roof running from start to end. The ridge is over (x, y)."""
    def p(across, run, z):
        return (x+run, y+across, z) if along_x else (x-across, y+run, z)
    drop = over*(ridge-eave)/half
    a, b = start-over, end+over
    wide, low = half+over, eave-drop
    thick = .16
    m.quad(p(-wide, a, low+thick), p(-wide, b, low+thick), p(0, b, ridge), p(0, a, ridge), roof)
    m.quad(p(0, a, ridge), p(0, b, ridge), p(wide, b, low+thick), p(wide, a, low+thick), roof)
    m.tri(p(half, start, eave), p(-half, start, eave), p(0, start, ridge-.08), wall)
    m.tri(p(-half, end, eave), p(half, end, eave), p(0, end, ridge-.08), wall)
    if m.detail:
        # Dark barge boards give the gables their crisp edge.
        for run in (a, b):
            for t in (-wide, wide):
                m.beam(p(t, run, low+.06), p(0, run, ridge-.08), .13, SKIRT, 4)
        for t in (-wide, wide):
            m.beam(p(t, a, low+.06), p(t, b, low+.06), .11, SKIRT, 4)


def pavilion(m, cx, cy, eave, floors):
    """A timber-clad cross plan under two blue tiled gables."""
    r, a = 3.3, 1.8
    ring = [(cx+x, cy+y) for x, y in
            [(-a, -r), (a, -r), (a, -a), (r, -a), (r, a), (a, a), (a, r), (-a, r), (-a, a), (-r, a), (-r, -a), (-a, -a)]]
    m.prism(ring, DECK-.1, eave, WOOD, cap=False)
    m.prism([(cx+(x-cx)*1.03, cy+(y-cy)*1.03) for x, y in ring], DECK-.45, DECK+.25, SKIRT)
    height = (eave-DECK-(1.7 if floors == 5 else 1.75))/floors
    sx, sy = 1 if cx > 0 else -1, 1 if cy > 0 else -1
    for face in m.walls(ring):
        x, y = face.xy(face.length/2, .3)
        if face.length < 3 or (x-cx)*sx < -1 or (y-cy)*sy < -1:
            continue
        for f in range(floors):
            opening(m, face, face.length/2, DECK+f*height+.95, 2.9, 1.65, f, mullion=False)
    # The narrow faceted bay in the street corner of the cross.
    bx, by = cx+sx*a, cy+sy*a
    bay = circle(bx, by, 1.13, 8, pi/8)
    top = DECK+floors*height+.25
    m.prism(bay, DECK+.1, top, WOOD, cap=False)
    m.column(bx, by, top, 1.42, .5, SKIRT, 8, .9, phase=pi/8)
    for face in m.walls(bay):
        x, y = face.xy(face.length/2, .1)
        if (x-bx)*sx < .1 and (y-by)*sy < .1 or not m.detail:
            continue
        if (x-bx)*sx < -.2 or (y-by)*sy < -.2:
            continue
        for f in range(floors):
            opening(m, face, face.length/2, DECK+f*height+.8, .52, 1.85, f, mullion=False)
    ridge = eave+1
    gable(m, cx, cy, True, a, -r, r, eave, ridge, TILE, WOOD)
    gable(m, cx, cy, False, a, -r, r, eave, ridge, TILE, WOOD)


def ranges(m):
    for ring, top, floors, finish in RANGES:
        m.prism(ring, DECK-.2, top, SIDING, cap=False)
        m.cap(ring, top-.02, finish)
        if m.detail:
            # Low coping and the panel joints between storeys.
            for face in m.walls(ring):
                face.box(face.length/2, top-.05, face.length, .24, .24, SIDING_DARK, -.06)
                for f in range(1, floors):
                    face.panel(face.length/2, DECK+f*(top-DECK)/floors, face.length, .07, SIDING_DARK, .03)
        windows(m, ring, DECK, top, floors, own=ring)


def weller_bays(m):
    """Paired faceted bays with balconies between, each under one gable."""
    for cx, half, ridge in BAYS:
        eave = ridge-half*.42-.1
        bays = (-half+1.35, half-1.35)
        for t in bays:
            x = cx+t
            ring = [(x+1.35, 37.9), (x+.85, 39), (x-.85, 39), (x-1.35, 37.9)]
            m.prism(ring, DECK, eave if half > 4 else N_TOP, SIDING, cap=SIDING)
            for i, face in enumerate(m.walls(ring)[:3]):
                for f in range(5):
                    if i == 1 or m.detail:
                        opening(m, face, face.length/2, DECK+f*2.926+.8, 1.35 if i == 1 else .72, 1.7, f, mullion=False)
        if m.detail:
            width = 2*half-5.4
            for f in range(5):
                z = DECK+f*2.926
                m.box(cx, 38.4, z, width+.5, .95, .17, SKIRT)
                m.box(cx, 38.82, z+.17, width+.4, .06, .92, STEEL)
        m.box(cx, 35.1, N_TOP, 2*half, 5.6, eave-N_TOP, SIDING, top=False, bottom=False)
        gable(m, cx, 35.5, False, half, -3.3, 3.3, eave, ridge, SLATE, "a9b3bd")
        wall = m.wall((cx+half, 38), (cx-half, 38))
        if m.detail:
            wall.arch(half, eave-.55, 1.7, 1.6, TRIM, .85, 8)
            wall.arch(half, eave-.4, 1.4, 1.35, PANE, .9, 8)


def garden_houses(m):
    """Two slate roofs with four sunken terraces in each long southern slope."""
    def z(y):
        return 19.05-(y-2.5)*.455 if y > 2.5 else 19.05-(2.5-y)*.46
    north, south = 10, -11.35
    for a, b, cuts in GABLES:
        def slope(x0, x1, y0, y1):
            m.quad((x0, y0, z(y0)), (x1, y0, z(y0)), (x1, y1, z(y1)), (x0, y1, z(y1)), SLATE)
        slope(a, b, 2.5, north+.35)
        slope(a, b, -4.8, 2.5)
        slope(a, b, south-.35, -9.2)
        edge = a
        for c in cuts:
            l, r = c-1.4, c+1.4
            slope(edge, l, -9.2, -4.8)
            edge = r
            floor = 12.6
            m.quad((l, -9.2, floor), (r, -9.2, floor), (r, -4.8, floor), (l, -4.8, floor), DECKING)
            m.quad((l, -4.8, floor), (r, -4.8, floor), (r, -4.8, z(-4.8)), (l, -4.8, z(-4.8)), SIDING)
            m.quad((r, -9.2, floor), (l, -9.2, floor), (l, -9.2, z(-9.2)), (r, -9.2, z(-9.2)), SIDING)
            m.quad((l, -9.2, floor), (l, -4.8, floor), (l, -4.8, z(-4.8)), (l, -9.2, z(-9.2)), SIDING)
            m.quad((r, -4.8, floor), (r, -9.2, floor), (r, -9.2, z(-9.2)), (r, -4.8, z(-4.8)), SIDING)
            opening(m, m.wall((l, -4.8), (r, -4.8)), 1.4, floor+.15, 2.1, 2.1, 2)
        slope(edge, b, -9.2, -4.8)
        base = DECK-.2
        m.quad((a, south, base), (b, south, base), (b, south, z(south)), (a, south, z(south)), SIDING)
        m.quad((b, north, base), (a, north, base), (a, north, z(north)), (b, north, z(north)), SIDING)
        profile = [(south, base), (north, base), (north, z(north)), (2.5, z(2.5)), (south, z(south))]
        for x, order in ((a, profile[::-1]), (b, profile)):
            for i in range(1, 4):
                m.tri(*[(x, *order[k]) for k in (0, i, i+1)], SIDING)
        ring = [(a, south), (b, south), (b, north), (a, north)]
        south_wall, east, north_wall, west = m.walls(ring)
        for wall, floors in ((south_wall, 2), (north_wall, 3), (east if a < 0 else west, 3)):
            n = 6
            for i in range(n):
                for f in range(floors):
                    s = wall.length*(i+.5)/n
                    x, y = wall.xy(s, .3)
                    if wall not in (south_wall, north_wall) and abs(y) < 2.7:
                        continue
                    opening(m, wall, s, DECK+f*3.1+.85, 1.6, 1.62, f)
        # Blue canted stair bays facing the garden.
        x, side = (b, 1) if a < 0 else (a, -1)
        m.box(x+side*.95, 0, base, 1.9, 4.6, 12-base, SIDING, top=False, bottom=False)
        ends = [(x, -2.6, 12.9), (x+side*2.15, -2.6, 11.95), (x+side*2.15, 2.6, 11.95), (x, 2.6, 12.9)]
        m.quad(*(ends if side > 0 else ends[::-1]), TILE)
        if m.detail:
            m.wire((x, .4, 19.1), (x-side*19, .4, 18.13), .03, SKIRT)


def avenue_towers(m):
    """Small gabled bays on Fifth and Sixth, with recessed terraces between."""
    for side in (-1, 1):
        for y in (7.2, -8.7):
            m.box(side*37.45, y, DECK-.2, 4.9, 4.5, 15.7-DECK+.2, SIDING, top=False, bottom=False)
            gable(m, side*37.45, y, True, 2.25, -2.45, 2.45, 15.7, 17.35, SLATE, "a9b3bd", .3)
            face = m.wall((side*39.9, y-side*2.25), (side*39.9, y+side*2.25))
            for f in range(3):
                for s in (1.2, 3.3):
                    opening(m, face, s, DECK+f*3.1+.85, 1.35, 1.65, f)
        m.box(side*37.45, -.75, DECK-.2, 3.1, 11.4, 12.65-DECK+.2, SIDING, top=DECKING, bottom=False)
        face = m.wall((side*39, -.75-side*5.7), (side*39, -.75+side*5.7))
        for s in (2.2, 5.7, 9.2):
            for f in range(2):
                opening(m, face, s, DECK+f*3.1+.85, 1.6, 1.62, f)
        if m.detail:
            face.box(face.length/2, 12.65, face.length, .07, 1, STEEL, -.05)
        # Shoulder rooms where the long north wing steps down to the deck.
    m.box(-33.85, 14.9, DECK-.2, 10.5, 1.4, 9.5-DECK+.2, SIDING, top=GRAVEL, bottom=False)
    m.box(34.7, 13.2, DECK-.2, 8.6, 5, 9.5-DECK+.2, SIDING, top=GRAVEL, bottom=False)


def south_gables(m):
    for x, side in ((-13.3, -1), (12.8, 1)):
        gable(m, x, -37, False, 4, -2.3, 2.3, 12.65, 14.55, SLATE, "a9b3bd", .4)
        wall = m.wall((x-4, -38.8), (x+4, -38.8))
        if m.detail:
            wall.box(4, DECK+3.1, 3.4, 1.1, .16, SKIRT, .5)
            wall.box(4, DECK+3.26, 3.4, .06, .95, STEEL, 1)
            wall.arch(4, 12.65, 1.9, 1.35, TRIM, .56, 8)
            wall.arch(4, 12.75, 1.6, 1.1, PANE, .62, 8)
    if m.detail:
        # Party walls and railings between the roof terraces above the plaza.
        for x in (-23.5, -17.6, -12.8, -7.8, 7.7, 12.3, 17.4, 22.2):
            m.box(x, -32.3, LOW, .14, 4, 1.25, SIDING_DARK)
        for a, b in ((-20.4, -5.4), (5.3, 27.2)):
            m.box((a+b)/2, -34.4, LOW, b-a, .07, .95, STEEL)


def podium_ring():
    c = 2.2
    return [(-39.3+c, -41.2), (-28, -41.2), (-28, -32), (-20.4, -32), (-20.4, -41.2), (-7, -44),
            (7, -44), (20, -41.2), (39.2-c, -41.2), (39.2, -41.2+c),
            (39.2, 38.3-c), (39.2-c, 38.3), (-39.3+c, 38.3), (-39.3, 38.3-c), (-39.3, -41.2+c)]


def podium(m):
    ring = podium_ring()
    m.prism(ring, 0, DECK, STONE, cap=False)
    m.cap(ring, DECK, pavers("b9b4a8"))
    for face in m.walls(ring):
        x, y = face.xy(face.length/2, 1)
        if -31 < y < -20 or (-28.1 < x < -20.3 and -42 < y < -31) or -7 < x < 7 and y < -40:
            continue
        face.box(face.length/2, DECK, face.length, .3, .55, STONE, -.15)
        if m.detail:
            for z in (.45, 4.55, 5.15, 5.75):
                face.panel(face.length/2, z, face.length, .16, STRIPE, .04)
        if face.length < 4:
            # Glazed corner doors under a fan of glass.
            face.panel(face.length/2, .05, 2.3, 3.05, LAMP, .1)
            if m.detail:
                for t in (-1.15, -.4, .4, 1.15):
                    face.panel(face.length/2+t, .05, .1, 3.05, DARK, .16)
                face.panel(face.length/2, 2.3, 2.3, .1, DARK, .17)
            n = 6 if m.detail else 3
            mid = atan2(-face.cs, face.sn)
            hub = face.pt(face.length/2, 4.35, -.4)
            fan = [(hub[0]+3.7*cos(mid+(i/n-.5)*2.5), hub[1]+3.7*sin(mid+(i/n-.5)*2.5), 3.35) for i in range(n+1)]
            for p, q in zip(fan, fan[1:]):
                m.tri(hub, p, q, FAN)
                if m.detail:
                    m.beam(hub, p, .05, DARK, 4)
                    m.beam(p, q, .06, DARK, 4)
            continue
        n = max(1, round(face.length/4.35))
        step = face.length/n
        west_service = abs(face.sn-(-1)) < .01 and x < 0
        for i in range(n):
            s = step*(i+.5)
            x, y = face.xy(s)
            if west_service and -24 < y < -9:
                # Plant and loading behind plain doors, with no shopfront.
                face.panel(s, .1, 2.9, 3.4, metal("62666b"), .08)
                continue
            lit = (i*7+int(abs(face.a[0]))*3+int(abs(face.a[1])))%10 < 4
            pane = LAMP if lit else glass("40535c")
            face.panel(s, .65, step-1.05, 2.75, DARK, .06)
            if m.detail:
                w = (step-1.35)/3
                for t in (-1, 0, 1):
                    face.panel(s+t*(w+.07), .74, w, 1.85, pane, .1)
                    face.panel(s+t*(w+.07), 2.67, w, .64, pane, .1)
            else:
                face.panel(s, .74, step-1.25, 2.55, pane, .1)
        # Dark metal awnings on the three street sides and beside the plaza.
        if y > -40 or abs(face.a[0]) > 27 or abs(face.b[0]) > 33:
            a, b = (.6, face.length-.6)
            if y < -40:
                a, b = (.4, face.length-.3) if x < 0 else (12.6, face.length-.3)
            runs = [(a, b)]
            if west_service:
                runs = [(a, 28), (45, b)]
            for a, b in runs:
                pieces = [(a, b)]
                for p, q in pieces:
                    m.quad(face.pt(p, 3.3, 1.55), face.pt(q, 3.3, 1.55), face.pt(q, 4.3, .06), face.pt(p, 4.3, .06), AWNING)
                    m.quad(face.pt(q, 3.22, 1.55), face.pt(p, 3.22, 1.55), face.pt(p, 4.2, .06), face.pt(q, 4.2, .06), DARK)
                    if m.detail:
                        face.box((p+q)/2, 3.2, q-p, .08, .13, DARK, 1.55)
    # The broad open stair from the plaza to the garden.
    steps = 12 if m.detail else 6
    for i in range(steps):
        y0, y1 = -41.2+9.2*i/steps, -32
        z = DECK*(i+1)/(steps+1)
        m.box(-24.2, (y0+y1)/2, z-DECK/(steps+1), 7.6, y1-y0, DECK/(steps+1), pavers("aaa49a"), bottom=False)
    if m.detail:
        for x in (-28, -24.2, -20.4):
            m.beam((x, -41.2, 1.4), (x, -32, DECK+1), .06, NAVY, 4)


def market(m):
    """Blue tiled arcades either side of the blank entrance portal."""
    for run in ([(-19.8, -41.3), (-7.2, -43.9), (-5.5, -43.9)], [(5.4, -43.9), (7.2, -43.9), (20, -41.3), (32.2, -41.3)]):
        x0, x1 = run[0][0], run[-1][0]
        for (a, b), (c, d) in zip(run, run[1:]):
            hi_a, hi_b = 3.55+(b+46.5)*.42, 3.55+(d+46.5)*.42
            m.quad((a, -46.5, 3.55), (c, -46.5, 3.55), (c, d, hi_b), (a, b, hi_a), TILE)
            m.quad((c, -46.5, 3.4), (a, -46.5, 3.4), (a, b, hi_a-.15), (c, d, hi_b-.15), "8c6b52")
            if m.detail:
                m.beam((a, b, hi_a), (c, d, hi_b), .13, NAVY, 4)
        m.box((x0+x1)/2, -46.45, 3.32, x1-x0, .16, .26, NAVY)
        for x, y in (run[0], run[-1]):
            top = 3.55+(y+46.5)*.42
            tri = [(x, -46.5, 3.4), (x, y, 3.4), (x, y, top)]
            m.tri(*(tri if x > (x0+x1)/2 else tri[::-1]), NAVY)
        n = round((x1-x0)/4.4)
        for i in range(n+1):
            x = x0+.5+(x1-x0-1)*i/n
            m.box(x, -45.7, 0, .75, .75, .85, "a9a59c", bottom=False)
            m.box(x, -45.7, .85, .34, .34, 2.65, "80604a", top=False, bottom=False)
            if m.detail:
                m.box(x, -44.6, 3.05, .22, 2.6, .28, "80604a")
                m.light(x, -45, 2.7, 2.6, "ffc27a", i % 2 == 0)
    # Entrance portal. The wide fascia is deliberately blank.
    m.box(0, -42.35, -.4, 10.6, 4.5, 6.05, metal("373b43"), top="c9c6bd", bottom=False)
    m.prism([(5*cos(pi*i/12), -40.15+3.4*sin(pi*i/12)) for i in range(13)], DECK, DECK+.12, "d0cdc4")
    face = m.wall((-5.3, -44.6), (5.3, -44.6))
    face.panel(4.3, .05, 7.2, 3.95, DARK, .05)
    for i, (s, w) in enumerate(((1.25, .95), (2.68, 1.5), (4.3, 1.5), (5.92, 1.5), (7.3, .95))):
        face.panel(s, .1, w, 2.4, warm("c4ad8c"), .1)
        face.panel(s, 2.65, w, 1.25, warm("a99a86"), .1)
    face.panel(5.3, 4.25, 9.4, 1.1, metal("4a4f58"), .06)
    m.light(-1, -46, 2.4, 6.5, "ffd096")
    m.column(0, -45, .01, 2.35, .04, "d8d4ca", 20)


def garden(m):
    # Pyramid shelter on the axis of the court.
    x, y = 0, 13.2
    roof = [(x-3.6, y), (x, y-3.6), (x+3.6, y), (x, y+3.6)]
    m.prism(roof, 9.55, 10.7, TILE, roof=[(x+(a-x)*.03, y+(b-y)*.03) for a, b in roof], cap=TILE)
    m.cap(roof[::-1], 9.5, "735c4c")
    for a, b in roof:
        m.column(x+(a-x)*.8, y+(b-y)*.8, DECK, .14, 3.2, NAVY, 6, cap=False)
    # Planted beds, the rill and maples visible in the overhead view.
    m.box(0, -2.7, DECK, 1.5, 11, .3, "8d8a82", top=water("3f585c"), bottom=False)
    for a, b, w, d in ((-19.5, 15.8, 14, 4), (17.8, 15.8, 14, 4), (-19.2, -12.6, 17, 1.6), (19.2, -12.6, 17, 1.6),
                       (-5.9, 5.5, 2.4, 6), (5.8, 5, 2.4, 6), (-5.6, -9.3, 3, 3), (5.6, -8.8, 3, 3),
                       (-1.7, -25, 1.6, 9), (1.6, -25, 1.6, 9)):
        m.box(a, b, DECK, w, d, .38, "9b958a", top="6f8a55", bottom=False)
    for a, b, h in ((-22.3, 15.3, 4.9), (-14, 15, 4.2), (14.6, 15.3, 5), (22.6, 15.3, 5.3), (-6.6, 6.4, 5.2),
                    (6.3, 5.5, 4.8), (-6, -8.2, 5.1), (6.2, -7.6, 5), (-5.2, -12.8, 4.4)):
        m.tree(a, b, DECK+.3, h, "maple")
    for y in ((-21.5, -24.5, -27.5) if m.detail else (-24.5,)):
        m.tree(-1.7, y, DECK+.3, 3, "maple")
        m.tree(1.7, y-.7, DECK+.3, 3, "maple")
    for x, y in ((-3.5, -3), (3.5, -3), (0, 8), (-12, 13.4), (12, 13.4), (0, -34)):
        m.light(x, y, DECK+.9, 3, "ffc98a", m.detail)


def equipment(m):
    # Lift overrun, vents and the long exhaust ducts on the north roof.
    m.box(-3.3, 25, N_TOP, 3.2, 5.9, 2.85, "c7c5bd", bottom=False)
    m.box(4, 32.8, N_TOP, 2.9, 4.2, 1.75, "c7c5bd", bottom=False)
    m.box(8.5, 30, N_TOP, 2.4, 2.4, 2.3, "aeb1b1", bottom=False)
    m.box(-6.8, 30.5, N_TOP, 2, 1.1, 1.6, STEEL, bottom=False)
    for x, y, w, d in ((-.6, 29.2, 13, .75), (6, 24.9, .75, 8), (11.4, 20.5, 11.2, .75), (-1.2, 20.6, 6.6, 1), (2.6, 22.6, 1, 3.4)):
        m.box(x, y, N_TOP+.55, w, d, .8, STEEL, bottom=False)
    for x in (-27, -24.7, -21.4, -11, -9.6, -8.1):
        m.box(x, 28.4, N_TOP, 1, 2.9, 1.25, STEEL, bottom=False)
    # Sunken plant yard above Fifth Avenue.
    m.box(-34.95, -17, DECK-.2, 8.4, 12, 9.4-DECK+.2, SIDING, top="8f8e89", bottom=False)
    for x, y, w, d in ((-33.8, -13.2, 3.8, 2.4), (-34.7, -17, 5.6, 2.5), (-35.8, -20.6, 3.6, 2.5)):
        m.box(x, y, 9.4, w, d, 1.65, STEEL, bottom=False)
        if m.detail:
            for i in range(2):
                m.column(x+(i-.5)*w*.5, y, 11.05, .72, .16, DARK, 8)
    m.box(-38.95, -17, 9.4, .25, 12, 2.95, SIDING)
    for y in (-15, -19.2):
        m.box(-34.9, y, 9.4, 8.1, .16, 2.7, SIDING)
    # Slate lean-tos linking the garden houses to the south ranges.
    for x in (-29.3, 28.7):
        m.box(x, -14.4, LOW, 2.4, 6.6, .4, SLATE, bottom=False)
    if m.detail:
        for x, y in ((-31, 34), (-15, 34), (17, 34), (30, 34), (-32, 22), (-15, 22), (22, 23), (33, 27)):
            m.box(x, y, N_TOP, .75, .75, .4, "e0ded7", bottom=False)
        for x, y in ((-23, -21), (-9, -23), (9, -24), (22, -22)):
            m.box(x, y, HIGH, .7, .7, .4, "e8e6e0", bottom=False)


def build(m):
    podium(m)
    ranges(m)
    garden_houses(m)
    avenue_towers(m)
    south_gables(m)
    weller_bays(m)
    for place in PAVILIONS:
        pavilion(m, *place)
    market(m)
    garden(m)
    equipment(m)
