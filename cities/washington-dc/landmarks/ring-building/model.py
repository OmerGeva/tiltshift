"""Ring Building at 18th and M streets: a square masonry block with a deep coved cornice."""
import mapbox_earcut as earcut
import numpy as np
from art import ashlar, glass, warm, metal, brick

PLACE = dict(
    name='Ring Building',
    at=[-77.0420591, 38.9059558],
    angle=0,
    group='building',
    order=45,
    detail=62,
    replace=[[0, 0, 4, 4]],
    view=[1.5, -1.5, 19, 18.6, 49, -40],
)

# Wall faces. The surveyed roof outline includes the cornice overhang.
W, E, S, N = -17.6, 17.7, -17.6, 18.56
FOOT = -1.8                     # below local grade on the sloping corner
BELT, STOREY, FLOORS, BAYS = 5.4, 3.08, 10, 12
CROWN, DECK, COPING = 35.95, 36.4, 38.05
WIN_W, WIN_H, SILL, RECESS = 1.56, 1.92, .72, .28

stone = ashlar("d3c1a5")
trim = "dccdb4"
base = "b3a48e"
joint = "8f826f"
rear = brick("c9baa3")
frame = "35383a"
panes = [glass(c) for c in ("4c5f6a", "566a73", "43545f", "5f7078")]
shade = "a9aba4"
rooms = [warm("5d564b"), warm("665d50")]
gravel = "c4b79d"
house = "b8ad9b"
white = metal("d5d6d1")


def occupied(side, floor, bay):
    """A fixed scatter of rooms, shared by both levels of detail."""
    return (side*37+floor*floor*11+bay*bay*7+floor*bay*5+bay*3) % 19 in (2, 11)


def pane(side, floor, bay):
    k = side*5+floor*3+bay*7
    return rooms[k % 2] if occupied(side, floor, bay) else panes[(k+floor*bay) % 4]


def street_front(m, wall, side):
    """Twelve even bays by ten storeys. Openings are truly recessed up close."""
    top = CROWN+.1
    step = wall.length/BAYS
    if not m.detail:
        wall.panel(wall.length/2, BELT, wall.length, top-BELT, stone, 0)
        for f in range(FLOORS):
            for b in range(BAYS):
                wall.panel((b+.5)*step, BELT+f*STOREY+SILL, WIN_W, WIN_H, pane(side, f, b), .06)
        return
    m_quad, pt, half = m.quad, wall.pt, WIN_W/2
    for b in range(BAYS+1):                      # full-height piers
        s0 = 0 if b == 0 else (b-.5)*step+half
        s1 = wall.length if b == BAYS else (b+.5)*step-half
        wall.panel((s0+s1)/2, BELT, s1-s0, top-BELT, stone, 0)
    for b in range(BAYS):
        c = (b+.5)*step
        a, d = c-half, c+half
        low = BELT
        for f in range(FLOORS):
            z = BELT+f*STOREY+SILL
            h = z+WIN_H
            wall.panel(c, low, WIN_W, z-low, stone, 0)
            low = h
            r = -RECESS
            m_quad(pt(a, z), pt(d, z), pt(d, z, r), pt(a, z, r), trim)
            m_quad(pt(a, h, r), pt(d, h, r), pt(d, h), pt(a, h), stone)
            m_quad(pt(a, z), pt(a, z, r), pt(a, h, r), pt(a, h), stone)
            m_quad(pt(d, z, r), pt(d, z), pt(d, h), pt(d, h, r), stone)
            wall.panel(c, z, WIN_W, WIN_H, frame, r)
            tint = pane(side, f, b)
            wall.panel(c, z+.09, WIN_W-.2, .84, tint, r+.05)
            wall.panel(c, z+1.0, WIN_W-.2, .83, tint, r+.05)
            if (side*3+f*5+b*2) % 7 < 2 and not occupied(side, f, b):
                wall.panel(c, z+1.42, WIN_W-.2, .41, shade, r+.08)
        wall.panel(c, low, WIN_W, top-low, stone, 0)
    # Scrolled supports, simplified to paired tapering blocks between top windows.
    for b in range(1, BAYS):
        for o in (-.33, .33):
            wall.box(b*step+o, CROWN-1.0, .34, .3, .5, trim, .1)
            wall.box(b*step+o, CROWN-.5, .4, .5, .75, trim, .2)


def ground(m, wall, side):
    """Six stone-framed openings, each spanning two upper bays."""
    wall.panel(wall.length/2, FOOT, wall.length, BELT-FOOT, base, 0)
    step = wall.length/6
    for i in range(6):
        c = (i+.5)*step
        door = side == 1 and i == 2
        light = (side, i) in ((0, 1), (0, 5), (1, 0), (1, 2), (1, 4))
        tint = warm("6b5a45") if light else glass("3f4d53")
        wall.panel(c, .35, step-1.5, 3.75, frame, .05)
        for j in (-1, 0, 1):
            w = (step-1.5)/3
            wall.panel(c+j*w, .15 if door else .75, w-.14, 2.6 if door else 2.45, tint, .1)
            if m.detail:
                wall.panel(c+j*w, 3.38, w-.14, .55, glass("52636a"), .1)
    if m.detail:
        for i in range(7):                       # rusticated piers
            c = min(max(i*step, .38), wall.length-.38)
            w = .76 if i in (0, 6) else 1.42
            for z in (.55, 1.25, 1.95, 2.65, 3.35, 4.05):
                wall.panel(c, z, w, .055, joint, .03)
    wall.box(wall.length/2, BELT-.75, wall.length+.24, .24, .3, trim, .12)
    wall.box(wall.length/2, BELT-.1, wall.length+.44, .44, .22, trim, .22)


def rear_front(m, wall, side, bays, first):
    """Unseen in the references. Plain buff wall with a sparse estimated grid."""
    wall.panel(wall.length/2, FOOT, wall.length, DECK+.75-FOOT, rear, 0)
    step = wall.length/bays
    for f in range(first, FLOORS):
        for b in range(bays):
            c, z = (b+.5)*step, BELT+f*STOREY+SILL
            if m.detail:
                wall.panel(c, z-.08, 1.62, 1.96, frame, .04)
                wall.panel(c, z-.24, 1.76, .16, trim, .06)
            wall.panel(c, z, 1.42, 1.8, pane(side, f, b), .08)


def crown(m):
    """Cove, fascia and parapet swept around the two streets and a short west return."""
    profile = [(0, CROWN), (.14, CROWN+.02), (.17, CROWN+.24), (.34, CROWN+.62),
               (.66, CROWN+.95), (.97, CROWN+1.1), (.97, CROWN+1.42),
               (-.25, CROWN+1.5), (-.25, COPING), (-.75, COPING), (-.75, DECK)]
    if not m.detail:
        profile = [profile[i] for i in (0, 2, 5, 6, 7, 8, 9, 10)]

    def path(d, z):
        return [(W-d, S+2.1, z), (W-d, S-d, z), (E+d, S-d, z), (E+d, N, z)]
    for p, q in zip(profile, profile[1:]):
        low, high = path(*p), path(*q)
        for i in range(3):
            m.quad(low[i], low[i+1], high[i+1], high[i], trim)
    ends = [path(*p) for p in profile]
    west = [(-p[0][0], p[0][2]) for p in ends]
    # Close both open ends of the moulding.
    for k, points in ((0, west), (3, [(p[3][0], p[3][2]) for p in ends])):
        cells = earcut.triangulate_float64(np.array(points, dtype=np.float64),
                                           np.array([len(points)], dtype=np.uint32)).reshape(-1, 3)
        for a, b, c in cells:
            tri = [ends[j][k] for j in (a, b, c)]
            u = [tri[1][i]-tri[0][i] for i in range(3)]
            v = [tri[2][i]-tri[0][i] for i in range(3)]
            if u[2]*v[0]-u[0]*v[2] < 0:          # face north
                tri.reverse()
            m.tri(*tri, trim)


def roof(m):
    m.cap([(W, S), (E, S), (E, N), (W, N)], DECK, gravel)
    # Low curbs on the two plain sides.
    m.box(W+.17, (S+2.1+N)/2, DECK, .34, N-S-2.1, .75, rear, top=trim, bottom=False)
    m.box((W+E)/2, N-.17, DECK, E-W-.7, .34, .75, rear, top=trim, bottom=False)
    # Two-tier service house against the north side.
    m.box(-3.2, 5.85, DECK, 18.3, 24.6, 3.5, house, top=gravel, bottom=False)
    m.box(-6.2, .4, DECK+3.5, 12.2, 13.2, 2.7, house, top=gravel, bottom=False)
    top = DECK+6.2
    m.box(-9.7, .3, top, 3.1, 5.6, .22, trim, top="3b444a", bottom=False)
    # Two packaged air units and the long supply duct.
    m.box(8.6, -2.1, DECK+.35, 3.2, 2.3, 1.7, white, top="c5c8c5")
    m.box(-9.3, -9.5, DECK+.35, 3.1, 2.2, 1.7, white, top="c5c8c5")
    m.box(1.0, -11.8, DECK+.4, 10.5, .85, .8, white, top="d3d4cf")
    if not m.detail:
        return
    m.box(7.5, 2.0, DECK+.3, 1.5, 5.6, .9, white, top="a8b0b2")
    m.box(-8.7, -7.6, DECK+.3, 4.0, 1.1, .9, white, top="a8b0b2")
    m.box(-2.7, -9.1, DECK+.4, 1.1, 4.7, .7, white, top="d3d4cf")
    for x, y in ((8.0, -2.1), (9.2, -2.1), (-9.9, -9.5), (-8.7, -9.5)):
        m.column(x, y, DECK+2.05, .46, .1, "50585a", 10)
    for x, y in ((-3.0, 3.6), (-3.0, -1.8)):
        m.box(x, y, top, 1.7, 1.4, .55, trim, top="cfcabc", bottom=False)
    m.box(-9.7, .3, top+.22, .16, 5.6, .06, trim, bottom=False)
    m.box(-5.7, -1.5, top, 1.7, 1.9, .5, "51585a", bottom=False)
    for x, y in ((-9.4, 12.0), (-3.3, 12.0), (2.6, 4.8), (1.7, -.7)):
        m.box(x, y, DECK+3.5, 1.7, 1.4, .6, trim, top="cfcabc", bottom=False)
    # White service rails inside the parapet, tied back at intervals.
    z = DECK+1.0
    a, b = 1.45, 2.9
    for d in (a, b):
        m.rail([(W+d, N-1.2, z), (W+d, S+d, z), (E-d, S+d, z), (E-d, N-1.2, z)], .075, white, 4)
    for i in range(6):
        t = -11.6+i*5.0
        m.beam((t+.2, S+a, z), (t+.2, S+b, z), .07, white, 4)
        m.beam((E-a, t+1, z), (E-b, t+1, z), .07, white, 4)
        m.beam((W+a, t+1, z), (W+b, t+1, z), .07, white, 4)
        for p in ((t+.2, S+b), (E-b, t+1), (W+b, t+1)):
            m.beam((*p, DECK), (*p, z), .06, white, 4)


def build(m):
    south, east, north, west = m.walls([(W, S), (E, S), (E, N), (W, N)])
    for i, wall in enumerate((south, east)):
        ground(m, wall, i)
        street_front(m, wall, i)
    rear_front(m, north, 2, 6, 4)
    rear_front(m, west, 3, 9, 1)
    crown(m)
    roof(m)
    # Flat entrance canopy on 18th Street.
    c = east.length*2.5/6
    east.box(c, 3.35, 5.6, 2.6, .38, metal("5a5650"), 1.35, top="85827a")
    m.light(*east.xy(c, 1.6), 2.9, 4.5, "ffc98d")
