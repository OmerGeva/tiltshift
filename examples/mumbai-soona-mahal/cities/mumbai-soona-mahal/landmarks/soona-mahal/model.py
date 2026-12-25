"""Soona Mahal, 1937, at the corner of Marine Drive and Veer Nariman Road.

Local +Y runs up Marine Drive toward the junction, -X faces the sea. The
round corner sits on the north-west. Plan extent follows one machine-inferred
footprint. Storey heights and facade divisions are estimates by eye.
"""
from math import cos, pi, radians, sin

from art import circle, glass, metal, warm, washed

PLACE = dict(
    name="Soona Mahal",
    at=[72.823878, 18.9332474],
    angle=-16.3,
    group="attraction",
    view=[-2, 1, 11, 19.6, 66, 150],
    detail=60,
    replace=[[[-14.5, -24], [14.5, -24], [14.5, 23.5], [-6.3, 23.5], [-10.7, 22.1],
              [-13.4, 18.8], [-14.5, 14.5]]],
    lot=dict(ground=[[-15.2, -24.8], [15.2, -24.8], [15.2, 24], [-6.4, 24], [-11, 22.6],
                     [-13.9, 19], [-15.2, 14.4]], surface="plaza"),
)

CREAM = "efd98f"
PALE = "f3e2a4"
SOFFIT = "dccb94"
RUST = "bb5637"
PLINTH = "a94a30"
WHITE = "eeeae0"
GREY = "7f8c91"
TERRACE = "a8a294"
PAVING = "aaa59b"
FRAME = "f4efe3"
PANE = glass("3f4d55")
LAMP = warm("3f4d55")            # the same pane by day, occupied at night
METAL = metal("8c9294")

W, E, S, N = -13.2, 13.2, -22.7, 13.9      # main walls
CX, CY, R = -8.8, 9.5, 4.4                 # round corner and turret
GROUND, STOREY, FLOORS = 4.0, 3.3, 5
ROOF = GROUND + STOREY * FLOORS            # 20.5
PARAPET = ROOF + 1.0
BAND = 24.0
CANOPY = 27.0
OUT = 1.3                                  # balcony and eave projection


def ccw(ring):
    area = sum(a[0]*b[1] - b[0]*a[1] for a, b in zip(ring, ring[1:] + ring[:1]))
    return ring if area > 0 else ring[::-1]


def mirror(ring):
    """Swap the sea front and the side street about the corner's diagonal."""
    return [(CX - (y-CY), CY - (x-CX)) for x, y in ring]


def polar(r, degrees):
    return CX + r*cos(radians(degrees)), CY + r*sin(radians(degrees))


def swept(length, n):
    """A strip on the sea front whose north end rounds into the corner."""
    a, b, c = (CX-R-OUT, CY-1.4), (CX-R-OUT, CY+1.5), polar(R, 161)
    curve = [tuple((1-t)**2*p + 2*t*(1-t)*q + t*t*r for p, q, r in zip(a, b, c))
             for t in (i/n for i in range(n+1))]
    return ccw([(W, CY-length), (W-OUT, CY-length)] + curve + [(W+.1, CY)])


def block(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def slab(m, ring, z, top=CREAM):
    """A rust-edged sunshade or balcony floor with a pale underside."""
    m.prism(ring, z-.17, z, RUST, top)
    m.cap(ring[::-1], z-.17, SOFFIT)


def balcony(m, ring, z, inner=None):
    slab(m, ring, z)
    if m.detail:
        cx = sum(p[0] for p in ring)/len(ring)
        cy = sum(p[1] for p in ring)/len(ring)
        inner = inner or [(cx+(x-cx)*.95, cy+(y-cy)*.88) if abs(x-cx) < abs(y-cy)
                 else (cx+(x-cx)*.88, cy+(y-cy)*.95) for x, y in ring]
        m.sides(ring, z, ring, z+1.05, PALE)
        m.cap(ring, z+1.05, PALE, [inner[::-1]])
        m.sides(inner[::-1], z+.02, inner[::-1], z+1.05, CREAM)
    else:
        m.prism(ring, z, z+1.05, PALE, SOFFIT)


def occupied(floor, bay, face):
    return (floor*7 + bay*5 + face*3 + floor*bay) % 11 in (0, 4)


def pane(m, w, s, z, width, h, on, bars=3):
    if m.detail:
        w.panel(s, z-.07, width+.18, h+.14, FRAME, .035)
    w.panel(s, z, width, h, LAMP if on else PANE, .07)
    if m.detail:
        for i in range(1, bars):
            w.panel(s-width/2+width*i/bars, z, .07, h, FRAME, .1)
        if width > 1:
            w.panel(s, z+h*.68, width, .07, FRAME, .104)


def facade(m, wall, bays, face, start=0):
    for f in range(start, FLOORS):
        z = GROUND + STOREY*f
        for i, (s, width) in enumerate(bays):
            tall = 1.55 if width > 1 else 1.45
            pane(m, wall, s, z+1.15, width, tall, occupied(f, i, face),
                 3 if width > 1 else 1)


def main_block(m):
    arc = [polar(R, 90+i*90/(10 if m.detail else 6)) for i in range(11 if m.detail else 7)]
    ring = [(W, S), (E, S), (E, N)] + arc
    m.prism(ring, 0, GROUND, PLINTH, cap=False)
    m.prism(ring, GROUND, ROOF+.4, CREAM, TERRACE)

    # The sea front, its mirror on the side street, and the plainer yard sides.
    sea = m.wall((W, CY), (W, S))
    street = m.wall((E, N), (CX, N))
    yard = m.wall((W, S), (E, S))
    back = m.wall((E, S), (E, N))
    facade(m, sea, [(1.3, .7), (2.7, .7), (4.9, 2.0), (6.8, .6), (9.6, 2.1), (13.9, 2.1),
                    (17.1, .6), (18.4, .6), (22.0, 2.1), (28.8, 2.3)], 1)
    facade(m, street, [(2.0, 2.0), (6.0, 2.1), (10.0, 2.2), (14.7, 2.3),
                       (18.9, .7), (20.5, .7)], 2)
    facade(m, yard, [(2.6, 1.9), (8.0, .7), (12.0, 2.0), (17.2, .7), (21.0, 2.0), (24.4, 1.6)], 3)
    facade(m, back, [(3.5, 1.8), (9.5, 1.8), (15.0, .8), (21.5, 1.8), (27.5, .8), (33.0, 1.8)], 4)

    n = 7 if m.detail else 4
    curved = swept(5.0, n)
    ends = [curved, ccw(mirror(curved))]
    boxes = [block(W-OUT, -2.2, W, 2.5),                       # middle of the sea front
             block(7.6, N, E+OUT, N+OUT),                      # end of the side street
             block(-.2, N, 5.0, N+OUT),
             block(-3.6, S-OUT, 1.6, S), block(8.2, S-OUT, E, S)]
    wrap = ccw([(W, S+6.2), (W-OUT, S+6.2), (W-OUT, S-OUT), (W+5.2, S-OUT), (W+5.2, S), (W, S)])
    hollow = ccw([(W, S+6.06), (W-OUT+.14, S+6.06), (W-OUT+.14, S-OUT+.14),
                  (W+5.06, S-OUT+.14), (W+5.06, S), (W, S)])
    strips = [block(W-.75, S+6.2, W, CY-5), block(CX+5, N, 7.6, N+.75),
              block(W+5.2, S-.75, E, S)]
    for f in range(FLOORS):
        z = GROUND + STOREY*f
        for ring_ in ends + boxes:
            balcony(m, ring_, z)
        balcony(m, wrap, z, hollow)
        for ring_ in strips:
            slab(m, ring_, z-.012)

    # Continuous eave. Each length owns its own piece of roof edge.
    eave = swept(CY-S+OUT, n)
    slab(m, eave, ROOF)
    slab(m, ccw(mirror(swept(E-CX+OUT, n))), ROOF)
    slab(m, block(W, S-OUT, E, S), ROOF)
    slab(m, block(E, S-OUT, E+.5, N), ROOF)
    # Low parapet with a rust coping.
    t = .28
    for r in (block(W, S, W+t, CY), block(W+t, S, E-t, S+t),
              block(E-t, S, E, N), block(CX, N-t, E-t, N)):
        m.prism(r, ROOF, PARAPET, CREAM, RUST)
    return sea, street


def corner(m):
    """Three window bays, two tall blades, then the round viewing gallery."""
    n = 36 if m.detail else 20
    m.sides(circle(CX, CY, R, n), ROOF, circle(CX, CY, R, n), CANOPY-.1, CREAM)
    half = 8
    for f in range(FLOORS+1):
        z = GROUND + STOREY*f + (1.1 if f < FLOORS else 1.35)
        for i, a in enumerate((153.5, 135, 116.5)):
            w = m.wall(polar(R+.02, a-half), polar(R+.02, a+half))
            on = occupied(f, i, 6)
            pane(m, w, w.length/2, z, .82, 1.4, on, 1)
            if f < FLOORS:
                w.box(w.length/2, z+1.55, 1.35, .5, .13, RUST, .1)
                if m.detail:
                    w.box(w.length/2, z+1.78, 1.35, .3, .1, RUST, .08)
    for a in (144.3, 125.7):
        x, y = polar(R+.2, a)
        turn = radians(a)
        m.box(x, y, GROUND, .95, .46, ROOF+.75-GROUND, RUST, turn)
        m.box(x, y, ROOF+.75, .75, .27, .7, RUST, turn, bottom=False)

    m.lathe(CX, CY, [(R, BAND), (R+.14, BAND), (R+.14, BAND+.2), (R, BAND+.2)], RUST, n)
    for i in range(12):
        a = 135 + i*30
        w = m.wall(polar(R+.02, a-9), polar(R+.02, a+9))
        pane(m, w, w.length/2, BAND+.65, 1.15, 1.6, i in (1, 4, 11), 2)

    # The deep saucer: sloping underside, rust rim, shallow roof.
    m.lathe(CX, CY, [(R-.05, CANOPY-.35), (R+1.65, CANOPY)], SOFFIT, n)
    m.lathe(CX, CY, [(R+1.65, CANOPY), (R+1.7, CANOPY+.27)], RUST, n)
    m.lathe(CX, CY, [(R+1.7, CANOPY+.27), (.01, CANOPY+.42)], "e6dcc0", n)


def crests(m, sea, street):
    """Ribbed screens stepping down from the turret on both fronts."""
    for w, near, sign in ((sea, .3, 1), (street, street.length-.3, -1)):
        for k, (a, b, top) in enumerate(((0, 4.4, 2.5), (4.4, 8.8, 2.15), (8.8, 9.9, 1.45))):
            mid, width = near+sign*(a+b)/2, b-a
            w.box(mid, ROOF+.4, width, .3, top, CREAM, .05)
            w.box(mid, ROOF+.4, width, .1, .15, RUST, .25)
            if k < 2:
                count = 11 if m.detail else 5
                for i in range(count):
                    s = mid-width/2+width*(i+.5)/count
                    w.box(s, ROOF+.55, .17 if m.detail else .3, .2, top-.1, RUST, .28)
        if m.detail:
            for j in range(3):
                w.box(near+sign*(10.2+.12*j), ROOF+1.05+.3*j, .8-.2*j, .5, .17, RUST, .05)


def rooftop(m):
    # Stair head behind the gallery, seen above the terrace from the north.
    m.box(-1.6, 5.2, ROOF+.4, 5.2, 5.0, 2.7, CREAM, top=TERRACE, bottom=False)
    m.box(-1.6, 5.2, ROOF+3.1, 5.6, 5.4, .16, RUST, top=TERRACE)
    m.box(7.4, -9, ROOF+.4, 3.2, 2.4, 1.7, "d8d2c2", bottom=False)
    if m.detail:
        w = m.wall((-4.2, 2.7), (1.0, 2.7))
        w.panel(1.4, ROOF+.42, .95, 2.05, "8a5a3f", .04)
        for y in (-13.5, -11.8):
            m.box(8.2, y, ROOF+.4, 1.1, .7, .85, METAL, bottom=False)


def restaurant(m):
    """The glazed single-storey room that wraps the foot of the corner."""
    ring = [(13.6, N), (13.6, 23.4), (-6.2, 23.4), (-10.6, 22.0), (-13.3, 18.8),
            (-14.2, 14.6), (-14.2, 11.4), (-12.6, 11.4), (CX, N)]
    m.prism(ring, 0, .45, GREY, cap=False)
    m.prism(ring, .45, 3.0, WHITE, cap=False)
    m.prism(ring, 3.0, 4.25, WHITE, cap=TERRACE)
    walls = [m.wall(a, b) for a, b in zip(ring[:7], ring[1:7])]
    for j, w in enumerate(walls):
        count = max(1, round(w.length/3.3))
        bay = w.length/count
        for i in range(count):
            s = bay*(i+.5)
            door = j == 1 and i == 1
            if door:
                w.panel(s, .1, 2.2, 2.75, glass("2b3236"), .06)
                continue
            leaves = 4 if bay > 2.8 else 3
            wide = bay-.55
            for k in range(leaves):
                each = wide/leaves
                on = (i*3+k+j*2) % 5 in (0, 2)
                w.panel(s-wide/2+each*(k+.5), .55, each-.09, 2.3,
                        LAMP if on else PANE, .05)
            if m.detail:
                w.panel(s, 1.95, wide, .08, FRAME, .08)
                w.panel(s, 1.15, wide, .06, FRAME, .08)
        if m.detail:
            for i in range(count+1):
                x, y = w.xy(bay*i, .02)
                m.column(x, y, .1, .13, 2.9, WHITE, 8, .25, cap=False)
        for z, h in ((3.12, .07), (3.5, .1), (3.7, .1), (4.02, .07)):
            if m.detail or h == .1:
                w.panel(w.length/2, z, w.length, h, GREY, .04)
    # Raised blank panel above the street door.
    walls[1].box(5.0, 3.3, 7.0, .22, 1.75, WHITE, .1)
    if m.detail:
        walls[1].panel(5.0, 3.45, 6.6, 1.45, "d9d9d2", .23)


def ground_floor(m):
    sea = m.wall((W, CY), (W, S))
    # Shop bays with blank fascia, then rust-painted rooms to the south.
    sea.box(9.3, 3.05, 13.2, .3, .62, "66727a", .16)
    sea.panel(7.95, 0, 15.9, 3.05, "cfc6ae", .03)
    sea.panel(7.95, 3.05, 15.9, .78, CREAM, .03)
    for i in range(4):
        sea.panel(4.4+i*3.25, .25, 2.6, 2.5, LAMP if i == 2 else PANE, .06)
        if m.detail:
            sea.panel(4.4+i*3.25, .25, .08, 2.5, FRAME, .09)
    for i, s in enumerate((19.2, 23.0, 28.8)):
        pane(m, sea, s, 1.0, 2.0, 1.7, i == 1)
    yard = m.wall((W, S), (E, S))
    for i, s in enumerate((2.6, 11.5, 20.5)):
        pane(m, yard, s, 1.0, 1.7, 1.6, i == 2)
    if m.detail:
        yard.panel(6.4, 0, 1.1, 2.4, "ddd6c3", .05)
    back = m.wall((E, S), (E, N))
    for i, s in enumerate((5.0, 13.0, 21.0, 29.0)):
        pane(m, back, s, 1.0, 1.6, 1.5, i == 0)


def build(m):
    m.prism([tuple(p) for p in PLACE["lot"]["ground"]], 0, .06, PAVING)
    sea, street = main_block(m)
    corner(m)
    crests(m, sea, street)
    rooftop(m)
    ground_floor(m)
    restaurant(m)
    for x, y, r in ((-13.6, 18.2, 3), (4, 23.7, 3), (-14.6, 0, 3)):
        m.light(x, y, 2.6, r, "ffc487")
