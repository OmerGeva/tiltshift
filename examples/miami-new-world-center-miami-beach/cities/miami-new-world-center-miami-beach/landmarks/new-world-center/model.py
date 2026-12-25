"""New World Center, the concert hall beside SoundScape Park, Miami Beach.

A plain white box holds a tall glazed atrium on its park side. A steel canopy
and a folded metal block mark the door. Curved studios break through the roof
beside a garden. Extents and heights follow the 2019 federal lidar.

+X faces the park, +Y faces 17th Street. Z is height above 1.5 m NAVD88.
"""
from math import cos, pi, sin, tau

from art import (clear_glass, glass, metal, pavers,
                 rectangle, standing_seam, warm, washed, window)

PLACE = dict(
    name="New World Center",
    at=[-80.13339, 25.79168],
    angle=2,
    group="attraction",
    view=[-2, -1, 12, 18.7, 61, 246],
    anchor=[0, 0, 36],
    detail=90,
    replace=[[-27.3, -46.6, 17.3, 44]],
    lot=dict(
        ground=[[-28.3, -47.6], [18.6, -47.6], [18.6, -14], [25.4, -14],
                [25.4, 8], [18.6, 8], [18.6, 45.2], [-28.3, 45.2]],
        surface="plaza",
    ),
)

WHITE = "f0efea"
SHADE = "dcdcd7"
JOINT = "d3d4d0"
ROOF = "e6e6e1"
DECK = pavers("d6d1c5")
INSIDE = washed("d2b17c")
SAIL = washed("e9d3aa")
FRAME = metal("a9b3b6")
STEEL = "ccd2d3"
DARK = "394348"
PANE = glass("4f7078")
SHEET = clear_glass("c3dcdc")
TEAL = standing_seam("9dc3bd")
SOIL = "6f8a50"

W, E, S, N = -27, 17, -46.6, 44      # walls
GLASS_S, GLASS_N = -40, 14           # both curtain walls
ROOM_S, ROOM_N = -36, 10.5           # the atrium behind the park glass
BACK = 7.5
LEVELS = (4.1, 6.8, 9.5, 12.2, 14.9, 17.6, 20.3, 22.9, 25)


def rect(m, x0, y0, x1, y1, z, top, tint, cap=None, bottom=False):
    m.prism([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], z, top, tint, cap, bottom=bottom)


def tray(m, ring, z, rim, floor, tint, thick=.5, cap=ROOF):
    """Walls that stand above a recessed roof. The ring must be convex."""
    cx, cy = (sum(p[i] for p in ring)/len(ring) for i in (0, 1))
    r = sum(((x-cx)**2+(y-cy)**2)**.5 for x, y in ring)/len(ring)
    k = 1-thick/r
    inner = [(cx+(x-cx)*k, cy+(y-cy)*k) for x, y in ring]
    n = len(ring)
    m.sides(ring, z, ring, rim, tint)
    for i in range(n):
        j = (i+1) % n
        m.quad((*ring[i], rim), (*ring[j], rim), (*inner[j], rim), (*inner[i], rim), tint)
        m.quad((*inner[j], floor), (*inner[i], floor), (*inner[i], rim), (*inner[j], rim), SHADE)
    m.cap(inner, floor, cap)


def body(m):
    # Hall on the north, offices on the west and a service end on the south.
    rect(m, W, GLASS_N-3.5, E, N, 0, 22.9, WHITE, ROOF)
    rect(m, W, S, E, ROOM_S, 0, 23.5, WHITE, ROOF)
    rect(m, W, ROOM_S, BACK, ROOM_N, 0, 23.4, WHITE, ROOF)
    # The roof carries on over the atrium, with a deep white header.
    rect(m, BACK, ROOM_S, E-.9, ROOM_N, 19.9, 23.4, WHITE, ROOF, bottom=True)
    # Raised copings from the survey.
    rect(m, E-1.6, GLASS_N, E, N, 22.9, 23.6, WHITE)
    rect(m, W, N-1.2, E-1.6, N, 22.9, 23.7, WHITE)
    rect(m, W, GLASS_N, W+1.2, N-1.2, 22.9, 23.6, WHITE)
    # Two slim walls around the northeast roof stair.
    rect(m, 11.4, 20, 11.8, 36, 22.9, 23.6, WHITE)
    rect(m, 13.4, 29, 13.8, 36, 22.9, 23.5, WHITE)
    rect(m, 11.8, 29, 13.4, 36, 22.9, 23, DARK)
    if m.detail:
        # Plaster joints on the blank walls.
        for z in (7.6, 15.2):
            for a, b in (((E, GLASS_N), (E, N)), ((E, N), (W, N)), ((W, S), (E, S)), ((W, N), (W, GLASS_N))):
                w = m.wall(a, b)
                w.panel(w.length/2, z, w.length, .09, JOINT)
        for a, b, n in (((W, S), (E, S), 6), ((W, N), (W, GLASS_N), 4)):
            w = m.wall(a, b)
            for i in range(1, n):
                w.panel(w.length*i/n, .1, .09, 22.6, JOINT, .04)


def screen(m):
    """The projection wall, kept blank, above three plain cabinets."""
    w = m.wall((E, GLASS_N), (E, N))
    z0, z1 = 4.4, 21.6
    w.panel(16, z0, 25, z1-z0, "f6f5f1", .05)
    if m.detail:
        for s, z, a, h in ((16, z0-.12, 25.2, .12), (16, z1, 25.2, .12)):
            w.panel(s, z, a, h, "c2c6c5", .06)
    for s in (6.5, 14.5, 23.5):
        w.box(s, 0, 2, 1, 2.3, "bdbdb4", .5)
    for s in (10.5, 19, 27):
        w.box(s, 0, 4.5, 1, 1.1, SOIL, .5)


def atrium(m):
    """Stacked studios seen through the park glass. They glow at night."""
    m.quad((BACK, ROOM_S, .05), (E, ROOM_S, .05), (E, ROOM_N, .05), (BACK, ROOM_N, .05), pavers("cbc8bf"))
    # Rear and side walls, and the lit underside of the roof.
    m.quad((BACK+.05, ROOM_S, 0), (BACK+.05, ROOM_N, 0), (BACK+.05, ROOM_N, 19.9), (BACK+.05, ROOM_S, 19.9), INSIDE)
    m.quad((E-1, ROOM_S+.05, 0), (BACK, ROOM_S+.05, 0), (BACK, ROOM_S+.05, 19.9), (E-1, ROOM_S+.05, 19.9), INSIDE)
    m.quad((BACK, ROOM_N-.05, 0), (E-1, ROOM_N-.05, 0), (E-1, ROOM_N-.05, 19.9), (BACK, ROOM_N-.05, 19.9), INSIDE)
    # Darker openings into rehearsal rooms.
    w = m.wall((BACK+.05, ROOM_S), (BACK+.05, ROOM_N))
    for s, z, a, h, tint in ((4, .1, 5, 3.2, PANE), (12, .1, 6, 3.4, PANE), (25, .1, 7, 3.4, PANE),
                             (40, .1, 7, 3.4, PANE), (3.5, 6.2, 4.4, 2.4, window("68868a")),
                             (3.5, 11.4, 4.4, 2.4, PANE), (42.5, 13, 5, 2.6, PANE)):
        w.panel(s, z, a, h, tint, .06)
    # Tilting blocks and flared drums, on staggered levels.
    blocks = ((-29.5, 4.2, 10.6, 3.6, 3.1, .12), (-13, 4.6, 12.4, 4.4, 3.4, -.16),
              (-2.6, 9.2, 17.6, 3.6, 3.1, .2), (5.6, 4.4, 11.6, 3.4, 3, -.1),
              (-19.6, 13.2, 19.4, 3.2, 2.7, .22))
    for y, z, top, half, deep, turn in blocks:
        low = rectangle(11.2, y, deep*1.8, half*1.7, turn)
        high = rectangle(11.5, y+turn*3, deep*2, half*2.1, -turn)
        m.prism(low, z, top, SAIL, roof=high, bottom=True)
    n = 14 if m.detail else 8
    for y, z, top, r, upper in ((-24, 5.4, 12.8, 3, 4), (-7.4, 11.6, 19, 2.3, 3.2)):
        m.column(11.6, y, z, r, top-z, SAIL, n, upper=upper)
        m.cap([(11.6+r*cos(-tau*i/n), y+r*sin(-tau*i/n)) for i in range(n)], z, INSIDE)
    # Stair flight across the room.
    m.quad((9, -33, 4.4), (12, -33, 4.4), (12, -18, .2), (9, -18, .2), INSIDE)
    m.quad((12, -33, 3.4), (12, -18, 0), (12, -18, 1.2), (12, -33, 5.4), SAIL)


def curtain_wall(m, x, side, bays):
    """Steel grid. side is +1 for the park and -1 for the west yard."""
    a, b = (GLASS_S, GLASS_N) if side > 0 else (GLASS_N, GLASS_S)
    w = m.wall((x, a), (x, b))
    step = w.length/bays
    skip = 1 if m.detail else 5
    for i in range(0, bays+1, skip):
        strong = i % 5 == 0
        wide = .24 if strong else .11
        z = 0 if strong and side > 0 else LEVELS[0]
        s = min(max(i*step, wide/2), w.length-wide/2)
        w.box(s, z, wide, .34 if strong else .22, 25.1-z, FRAME, .05)
    for z in (LEVELS if m.detail else LEVELS[::2]):
        w.box(w.length/2, z-.07, w.length, .2, .15, FRAME, .02)
    # Close the narrow gap between the screen and the wall at each end.
    for s in (0, w.length):
        p, q = w.pt(s, LEVELS[0], 0), w.pt(s, LEVELS[0], -.75)
        r, t = w.pt(s, LEVELS[-1], -.75), w.pt(s, LEVELS[-1], 0)
        if s: m.quad(p, q, r, t, SHEET)
        else: m.quad(q, p, t, r, SHEET)
    return w, step


def park_front(m):
    w, step = curtain_wall(m, 17.55, 1, 35)
    w.panel(w.length/2, LEVELS[0], w.length, LEVELS[-1]-LEVELS[0], SHEET, -.02)
    # Ground floor glass sits back at the wall line.
    d = m.wall((E, ROOM_S), (E, ROOM_N))
    d.panel(d.length/2, .1, d.length, 4, SHEET, 0)
    d.box(d.length/2, 3.9, d.length, .3, .25, FRAME)
    n = 30 if m.detail else 6
    for i in range(n+1):
        d.box(d.length*i/n, 0, .12, .18, 3.9, FRAME)
    if m.detail:
        # Pale door pairs on the south half.
        for s in (8.5, 11.6, 14.7, 17.8, 20.9):
            for t in (-.75, .75):
                d.box(s+t, .05, .1, .22, 2.7, WHITE, .05)
            d.box(s, 2.65, 1.6, .22, .12, WHITE, .05)
        # Tie rods, with slim columns just inside the glass.
        for i in range(0, 36, 5):
            y = GLASS_S+i*step
            if ROOM_S < y < ROOM_N:
                m.column(16.1, y, 0, .22, 19.9, STEEL, 8, cap=False)
    # Balcony rail behind the raised top edge.
    m.quad((16.1, GLASS_S, 23.4), (16.1, GLASS_N, 23.4), (16.1, GLASS_N, 24.4), (16.1, GLASS_S, 24.4), SHEET)
    m.light(12, -26, 8, 16, "ffdca8")
    m.light(12, 0, 8, 16, "ffdca8")


def west_front(m):
    """Offices and studios behind the matching grid on the service yard."""
    w, step = curtain_wall(m, W-.35, -1, 35)
    back = m.wall((W, GLASS_N), (W, GLASS_S))
    back.panel(back.length/2, .3, back.length, 22.6, PANE, .04)
    for f, (z, top) in enumerate(zip(LEVELS[:7], LEVELS[1:8])):
        if f in (1, 3, 5):
            back.panel(back.length/2, z-.35, back.length, .7, SHADE, .07)
        for i in range(17):
            if (i*7+f*5+i*f*3) % 11 in (0, 4):
                tint = (warm("a99670"), window("8ea3a0"))[(i+f) % 2]
                back.panel((2*i+1.5)*step, z+.5, step*1.75, top-z-1, tint, .09)
    w.panel(w.length/2, 23.2, w.length, 1.8, SHEET, -.02)


def yard(m):
    # Low service wings and the enclosed bridge toward the garage.
    rect(m, -33.8, 30.2, W, 41.6, 0, 6, WHITE, ROOF)
    rect(m, -30.4, 14, W, 30.2, 0, 6, WHITE, ROOF)
    rect(m, -33.8, -9, -27.5, -.6, 0, 6, WHITE, ROOF)
    rect(m, -34.8, 23, -30.4, 30.2, 0, 3.5, SHADE, ROOF)
    rect(m, -40.6, -.6, -27.5, 5.6, 6.3, 9.6, WHITE, ROOF, bottom=True)
    for x in (-39, -33):
        rect(m, x-.4, 1.9, x+.4, 3.1, 0, 6.3, SHADE, cap=False)
    s = m.wall((-40.6, -.6), (-27.5, -.6))
    n = m.wall((-27.5, 5.6), (-40.6, 5.6))
    for wall, start in ((s, 0), (n, 3)):
        for i in range(5):
            wall.panel(1.6+i*2.4, 7.1, 2, 1.7, warm("a99670") if i == start else PANE)
    dock = m.wall((-33.8, 41.6), (-33.8, 30.2))
    dock.row(2, .1, 4.2, 4, metal("9ea6a7"), .6)
    # Lane side: plain service doors and a few small windows, set by eye.
    lane = m.wall((W, S), (E, S))
    for s, a, h in ((5, 4.2, 4), (11, 1.2, 2.4), (27, 2.6, 3), (36, 1.2, 2.4)):
        lane.panel(s, .1, a, h, metal("8d9698"), .06)


def street_canopy(m):
    """The 17th Street canopy, a metal sheet high at both ends and low between."""
    x0, x1 = -15.2, 6.2
    n = 18 if m.detail else 10
    def u(i): return 2*i/n-1
    def at(i, t, d=0):
        c = u(i)**2
        y = N + t*(2.5+2.8*c)
        back, front = 6.6+4.9*c, 5+2.3*c
        return (x0+(x1-x0)*i/n, y, back+(front-back)*(1-(1-t)**1.35)-d)
    # The hall window follows the same curve.
    for i in range(n):
        a, b = at(i, 0), at(i+1, 0)
        lo = 2.6
        lit = i % 5 in (1, 2)
        m.quad((b[0], N+.05, lo), (a[0], N+.05, lo), (a[0], N+.05, a[2]-.3), (b[0], N+.05, b[2]-.3),
               window("8fa3a1") if lit else PANE)
        if m.detail:
            m.box(a[0], N+.08, lo, .1, .16, a[2]-.3-lo, FRAME)
        for t0, t1 in ((0, .33), (.33, .67), (.67, 1)):
            p, q, r, s = at(i, t0), at(i+1, t0), at(i+1, t1), at(i, t1)
            m.quad(q, p, s, r, STEEL)
            p, q, r, s = at(i, t0, .22), at(i+1, t0, .22), at(i+1, t1, .22), at(i, t1, .22)
            m.quad(p, q, r, s, "c9cdcc")
        m.quad(at(i+1, 1, .22), at(i, 1, .22), at(i, 1), at(i+1, 1), STEEL)
    for i, flip in ((0, 0), (n, 1)):
        for t0, t1 in ((0, .5), (.5, 1)):
            q = [at(i, t0, .22), at(i, t0), at(i, t1), at(i, t1, .22)]
            m.quad(*(q[::-1] if flip else q), STEEL)
    # Doors to the stage and box lobby.
    w = m.wall((x1, N), (x0, N))
    w.row(5, .1, 2.4, 1.8, PANE, 2)


def park_canopy(m):
    """A waving steel roof over the lobby door, and the folded block beside it."""
    y0, y1, x0, x1 = -13.2, -1.6, 17.8, 22.4
    n = 16 if m.detail else 8
    def at(i, t, d=0):
        k = i/n
        z = 5.35+.95*sin(pi*min(1, k*1.45))+.65*max(0, k-.62)/.38
        reach = x0+(x1-x0)*t*(.55+.45*min(1, k*3.2))
        return (reach, y0+(y1-y0)*k, z+.35*sin(pi*t)-.85*t*t-d)
    for i in range(n):
        for t0, t1 in ((0, .5), (.5, 1)):
            m.quad(at(i, t0), at(i, t1), at(i+1, t1), at(i+1, t0), STEEL)
            m.quad(at(i+1, t0, .18), at(i+1, t1, .18), at(i, t1, .18), at(i, t0, .18), "c9cdcc")
        m.quad(at(i, 1, .18), at(i+1, 1, .18), at(i+1, 1), at(i, 1), STEEL)
    m.quad(at(0, 0, .18), at(0, 1, .18), at(0, 1), at(0, 0), STEEL)
    # Glazed vestibule below the wave.
    rect(m, 17.7, -12, 21, -2.4, .05, 3.7, PANE, "aeb6b6")
    door = m.wall((21, -12), (21, -2.4))
    door.panel(6.6, .15, 4.2, 3.2, warm("b39a70"), .04)
    if m.detail:
        for i in range(9):
            door.box(i*1.2, .05, .1, .14, 3.7, FRAME, .04)
        door.box(4.8, 2.6, 9.6, .14, .1, FRAME, .04)
        for i in (3, 8, 13):
            p = at(i, .7, .18)
            m.beam((19.4, p[1], 3.7), p, .08, FRAME, 4)
    # Folded white metal block on one broad pier.
    m.box(21, 2.2, 0, 1.3, 1, 4.6, SHADE, .1)
    crates = (
        (((17.9, -1, 5.2), (22, -1.2, 4.7), (22.6, 1.6, 4.4), (17.9, 1.8, 5)),
         ((17.9, -2, 10.1), (23.4, -1.9, 9), (24.4, 1.4, 8.3), (17.9, 1.5, 8.8))),
        (((17.9, 1.2, 4.3), (23, 1, 3.6), (21.8, 4.4, 4), (17.9, 4.8, 4.6)),
         ((17.9, 1.6, 9.5), (24.6, 2, 8), (23.4, 4.7, 7.6), (17.9, 6.6, 8.2))),
    )
    for low, top in crates:
        for i, tint in enumerate((WHITE, "e6e8e6", SHADE)):
            m.quad(low[i], low[i+1], top[i+1], top[i], tint)
        m.quad(*top, "f7f6f1")
        m.quad(*low[::-1], SHADE)
    m.light(21, -7, 3.4, 9, "ffd9a0")


def roof(m):
    # Studios and offices stand on the south half.
    rect(m, -24, S, 13.6, -25, 23.4, 29.2, WHITE, ROOF)
    rect(m, -20, -25, 10, -21, 23.4, 29, WHITE, ROOF)
    rect(m, -24, -36.5, -23.4, -25, 29.2, 29.7, WHITE)
    # Raised plant enclosure: west well, solid middle and east well.
    tray(m, [(-23.6, -45), (-10.5, -45), (-10.5, -36.4), (-23.6, -36.4)], 29.2, 34.8, 30.2, WHITE, .75, "a8adae")
    rect(m, -10.5, S, -2.5, -36.4, 29.2, 33.6, WHITE, ROOF)
    tray(m, [(-2.5, -43.7), (12.1, -43.7), (12.1, -36.4), (-2.5, -36.4)], 29.2, 34, 30.2, WHITE, .75, "a8adae")
    # Cooling fans on the west rise just above the wall.
    for x in (-18.8, -15.4):
        m.box(x, -40.6, 30.2, 3.1, 4.2, 4.6, "b8bebe", bottom=False)
        m.column(x, -40.6, 34.8, 1.25, .9, "8c9496", 12 if m.detail else 8, cap=DARK)
    m.box(3.6, -40.2, 30.2, 9.4, 3.8, 2.8, "b8bebe", bottom=False)
    if m.detail:
        for i in range(5):
            m.box(-.2+i*1.9, -40.2, 33, 1.1, 2.8, .15, DARK, bottom=False)
    # The tilted square studio and its smaller neighbor.
    tray(m, [(-18.3, -26.6), (-6.4, -25), (-8.2, -10.6), (-20, -12.8)], 23.4, 32.2, 31.2, WHITE, .8)
    tray(m, [(-19.2, -6.6), (-9.3, -6.6), (-9.3, 1.9), (-19.2, 1.9)], 23.4, 34, 33.4, WHITE, .7)
    rect(m, -21.4, -5.6, -19.2, 1.4, 23.4, 29.8, SHADE, ROOF)
    # The long atrium skylight rises toward the south.
    a, b, c, d = (-9, -20.8), (7.2, -20.8), (7.2, -1.6), (-9, -1.6)
    m.quad((*a, 29), (*b, 29), (*c, 27.9), (*d, 27.9), TEAL)
    m.quad((*b, 23.4), (*c, 23.4), (*c, 27.9), (*b, 29), glass("7f9d9c"))
    m.quad((*c, 23.4), (*d, 23.4), (*d, 27.9), (*c, 27.9), glass("7f9d9c"))
    if m.detail:
        for i in range(1, 9):
            x = -9+16.2*i/9
            m.beam((x, -20.8, 29.05), (x, -1.6, 27.95), .06, FRAME, 4)
        for i in range(9):
            m.box(7.25, -20.2+i*2.3, 23.4, .12, .14, 4.7+.057*(8-i)*2, FRAME, bottom=False)


def flare(m, low, high, z, rim, floor, tint=WHITE):
    """A curved plaster wall leaning outward around a sunk roof."""
    n = len(low)
    cx, cy = (sum(p[i] for p in high)/n for i in (0, 1))
    inner = [(cx+(x-cx)*.9, cy+(y-cy)*.9) for x, y in high]
    for i in range(n):
        j = (i+1) % n
        m.quad((*low[i], z), (*low[j], z), (*high[j], rim(*high[j])), (*high[i], rim(*high[i])), tint)
        m.quad((*high[i], rim(*high[i])), (*high[j], rim(*high[j])), (*inner[j], rim(*inner[j])), (*inner[i], rim(*inner[i])), tint)
        m.quad((*inner[j], floor), (*inner[i], floor), (*inner[i], rim(*inner[i])), (*inner[j], rim(*inner[j])), SHADE)
    m.cap(low[::-1], z, SHADE)
    m.cap(inner, floor, ROOF)


def studios(m):
    """Two sail-shaped studios which lean over the southeast roof edge."""
    n = 24 if m.detail else 14
    def lens(cx, cy, a, b, turn, k, power):
        out = []
        for i in range(n):
            t = tau*i/n
            u, v = a*k*cos(t), b*k*sin(t)*abs(sin(t))**power
            out.append((cx+u*cos(turn)-v*sin(turn), cy+u*sin(turn)+v*cos(turn)))
        return out
    flare(m, lens(6.6, -26.2, 6.5, 5, .18, .86, .15), lens(6.9, -26.2, 6.6, 5.1, .18, 1, .15), 23.4,
          lambda x, y: 31.9-.06*(y+26), 30.6)
    flare(m, lens(12.4, -31.4, 5.2, 3.2, .42, .74, .8), lens(13, -31.3, 5.2, 3.6, .42, 1, .8), 25.4,
          lambda x, y: 32.1-.05*(x-13), 31)


def garden(m):
    # Raised terrace, planters and the shaded pavilion.
    rect(m, -8.6, -1.6, 13.4, 20.6, 22.9, 24.6, SHADE, DECK)
    rect(m, -20, 1.9, -8.6, 25, 22.9, 24.7, SHADE, SOIL)
    rect(m, -8.6, 20.6, 6.4, 25, 22.9, 24.7, SHADE, SOIL)
    rect(m, -11.4, 7, 4.4, 17, 24.7, 26, SHADE, SOIL)
    rect(m, 8.6, -20.4, 13.8, -1.6, 23.4, 24.7, SHADE, SOIL)
    rect(m, 6.4, 3, 11.4, 13.6, 24.6, 25.1, SHADE, SOIL)
    rect(m, -7.4, 9.4, 1.6, 14.6, 28.2, 28.45, TEAL, bottom=True)
    for x in (-7, 1.2):
        for y in (9.8, 14.2):
            m.box(x, y, 26, .16, .16, 2.2, FRAME, bottom=False, top=False)
    trees = [(-9.5, 23, 8.6), (-4.6, 22.2, 6.8), (.4, 21.6, 8.2), (-16.6, 18.6, 9.6),
             (-15, 14.4, 9.6), (-14.6, 8.4, 7.6), (-17, 4.6, 7), (9.8, 12.2, 5.6),
             (8.8, 7.4, 5.4), (9.2, .4, 4.2), (9.2, -8, 6.4), (10.4, -15.4, 6.8)]
    for x, y, h in trees:
        m.tree(x, y, 24.7, h)
    if m.detail:
        for x, y, r in ((-18, 22, 1.2), (4, 15.5, 1), (-10, 8.2, .9), (12, -4.5, 1.1), (12.4, -12, 1.1), (-12, 4, 1.1)):
            m.ellipsoid(x, y, 26 if -11.4 < x < 4.4 and 7 < y < 17 else 24.8, r, r, .8, "5f7f48", 7, 4)
        for i in range(2, 5):
            m.box(-4+i*4.6-8, 3.6, 24.6, .18, 6.4, 1, SHADE, bottom=False)


def build(m):
    body(m)
    screen(m)
    atrium(m)
    park_front(m)
    west_front(m)
    yard(m)
    street_canopy(m)
    park_canopy(m)
    roof(m)
    studios(m)
    garden(m)
