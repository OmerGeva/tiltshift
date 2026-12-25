"""Berghain, Berlin. A bare 1950s heating plant with tall slit windows, now a nightclub.

Plan and the 22.4, 15.8 and 6.4 m heights come from Berlin's open building height data. The photos
show one level cornice all round, so the lower official figure for the front roof is not used.
Window rows, pilasters and the steel ring are judged by eye from photos. Metres, with the origin
at the middle of the main block. The entrance front faces -Y and looks south-west.
"""
from math import cos, sin, tau
from art import glow, leaf, metal, standing_seam, window

W, L, TOP, BASE = 18.4, 38.2, 22.4, 5.4

PLACE = dict(name="Berghain", at=[13.443296, 52.511335], angle=-34.4,
             group="attraction", view=[-4, -14, 7, 18.1, 58, 30], detail=90, anchor=[0, 0, 26],
             replace=[[(-35.6, -38.8), (19.6, -38.8), (19.6, -25.7), (30.8, -25.7), (30.8, -19.9), (19.6, -19.9), (19.6, 39), (-35.6, 39)]],
             lot=dict(ground=[(-36.4, -47.5), (-13, -47.5), (-15.4, -86.5), (-3.2, -86.5), (1.6, -58), (4.6, -47.5), (20.1, -47.5), (20.1, -26.1), (31.2, -26.1), (31.2, -19.5), (20.1, -19.5), (20.1, 39.8), (-36.4, 39.8)], surface="plaza"))

WALL = "c0b193"
PALE = "cdbfa2"
EDGE = "a89a80"
STONE = "a39b8c"
CORNICE = "8f8778"
GLASS = window("4b5560")
DIM = "434a50"
PANE = "56616b"
BLIND = "c9c8c2"
VENT = "7f8385"
SLOT = "3a3833"
FRAME = "6d7174"
ROOF = "80868a"
SEAM = standing_seam("5b6164")
COPING = "d3d1ca"
PATCH = "474a4e"
DOOR = "4a3b33"
STEEL = metal("9aa0a3")
RUST = "8a4a30"
GRAVEL = "c3b19f"
HEDGE = leaf("6f8a4c")
WIRE = "5f686b"
CONCRETE = "a29d94"
# Club light behind the tall windows: dull by day, bright at night.
RED, WINE, GREEN, AMBER, BLUE = (glow(c) for c in ("86383e", "743646", "44694a", "806a38", "3f4f80"))
CLUB = [AMBER, RED, RED, WINE, RED, RED, RED, GREEN, GREEN, WINE, RED, BLUE]
SPRAY = ["b0523f", "4f79a8", "d8d5cc", "6f9a57", "7a5a94", "35353a", "c99a45", "c77f93"]

FRONT = [-15.6]+[-11.7+2.6*i for i in range(10)]+[15.6]


def pick(*key):
    n = 7
    for k in key:
        n = (n*31+int(k*10)+17) % 9973
    return n


def bay(m, w, s, key, i=0, full=True, low=0):
    """One column of windows: small, square, tall and attic."""
    rows = [(5.6, .65, 0), (7.1, 1.8, 1), (10.5, 4.2, 2), (15.8, 1.7, 1)]
    for z, h, kind in rows:
        if z < low or (not full and kind != 1):
            continue
        n = pick(s+40, z, key)
        if kind == 2:
            t = CLUB[i % 12] if key in (0, 1) else PANE
        else:
            # Most small windows stay dark. Two attic ones glow red on the front.
            t = RED if key == 0 and z > 15 and i in (6, 7) else (GLASS if n % 7 == 0 else (PANE if n % 3 else DIM))
        w.panel(s, z, 1.3, h, t, .06)
        if m.detail:
            w.box(s, z-.22, 1.6, .28, .2, EDGE, .1)
            if kind:
                w.panel(s, z, .07, h, FRAME, .1)
            if kind == 2:
                for f in (.33, .66):
                    w.panel(s, z+h*f, 1.3, .08, FRAME, .1)
                if key == 2 and n % 3 == 0:
                    w.panel(s, z+1.4, 1.3, h-1.4, BLIND, .12)


def shell(m):
    """Main block: rusticated base, plain walls, string courses and a wide flat cornice."""
    m.box(0, 0, 0, 2*W+.5, 2*L+.5, BASE, STONE, top=False)
    m.box(0, 0, BASE-.25, 2*W+.9, 2*L+.9, .35, EDGE)
    m.box(0, 0, BASE, 2*W, 2*L, 16.1, WALL, top=False, bottom=False)
    for z, d in ((17.9, .5), (19.8, .4)):
        m.box(0, 0, z, 2*W+d, 2*L+d, .24, EDGE)
    m.box(0, 0, 21.3, 2*W+1, 2*L+1, .35, CORNICE)
    m.box(0, 0, 21.65, 2*W+2.2, 2*L+2.2, .75, PALE, top=False)
    if m.detail:
        for z in (1.1, 1.9, 2.7, 3.5, 4.3):
            m.box(0, 0, z, 2*W+.56, 2*L+.56, .06, "7c7569", top=False, bottom=False)


def fronts(m):
    sides = [((-W, -L), (W, -L), 0), ((W, -L), (W, L), 1), ((W, L), (-W, L), 2), ((-W, L), (-W, -L), 3)]
    for a, b, key in sides:
        w = m.wall(a, b)
        n = w.length
        hall = [4.6+2.6*i for i in range(12)]
        back = [40.2+3.9*i for i in range(9)]
        if key in (0, 2):
            bays, posts = [s+W for s in FRONT], [W-13+2.6*i for i in range(11)]
        else:
            bays, posts = hall, [3.3+2.6*i for i in range(13)]+[38.2+3.9*i for i in range(10)]
        flip = key == 3
        covered = [(5.6, 33)] if key == 3 else []
        for i, s in enumerate(bays):
            bay(m, w, n-s if flip else s, key, i)
        if key in (1, 3):
            for s in back:
                hidden = any(p < s-L < q for p, q in covered)
                bay(m, w, n-s if flip else s, key, 0, False, 15.8 if hidden else 0)
        for s in posts:
            low = 15.8 if any(p-.5 < s-L < q+.5 for p, q in covered) and key == 3 else BASE+.1
            # Shallow double pilasters give the walls their upright rhythm.
            w.box(n-s if flip else s, low, 1.02, .3, 17.9-low, PALE, 0, False)
        count = 9 if key in (0, 2) else 17
        step = (n-5.6)/(count-1)
        for i in range(count):
            if key == 0 and i == 2:
                continue
            w.panel(2.8+step*i, 18.4, .75, 1.2, VENT, .06)
        if m.detail:
            count = 2*count-1
            step = (n-4.4)/(count-1)
            for i in range(count):
                w.panel(2.2+step*i, 20.6, .8, .22, SLOT, .06)


def ground_floor(m):
    """Entrance, shuttered openings and layers of spray paint."""
    w = m.wall((-W, -L), (W, -L))
    out = .3
    for s in FRONT:
        if abs(s) > 2.7:
            w.panel(s+W, 1.3, 1.5, 3, DOOR, out)
    w.panel(W, .1, 5.2, 4.3, EDGE, out)
    w.panel(W, .1, 4, 3.5, "35302c", out+.06)
    w.panel(W-1, .1, 1.3, 2.6, glow("8a7a52"), out+.12)
    w.box(W, 4.3, 5.8, .7, .22, EDGE, out)
    side = m.wall((W, -L), (W, L))
    for i in range(12):
        side.panel(4.6+2.6*i, 1.5, 1.3, 2.6, DOOR, out)
    if not m.detail:
        w.panel(W+9, .3, 14, 2, "7c7784", out+.02)
        w.panel(W-10, .3, 12, 2, "7c7784", out+.02)
        return
    for wall, n, span in ((w, 30, 2*W), (side, 12, 17)):
        for i in range(n):
            s = (i+.5)*span/n
            if wall is w and abs(s-W) < 3.2:
                continue
            k = pick(i, span)
            t, u = SPRAY[k % 8], SPRAY[(k//8) % 8]
            z, h = .3+(k % 4)*.35, 1+(k % 5)*.2
            # Four fat leaning strokes make one abstract tag.
            for j in range(4):
                x, lean, up = s-.42+.28*j, .22*((k >> j) % 3-1), h*(.75+.12*((k >> (j+2)) % 3))
                for g, o, c in ((.24, .08, u), (.14, .11, t)):
                    p = [wall.pt(x+dx, z+dz, out+o) for dx, dz in ((-g, .12-g/2), (g, .12-g/2), (g+lean, up+g/2), (lean-g, up+g/2))]
                    m.quad(*p, c)


def roofs(m):
    # Ribbed front roof and flat rear roof sit just inside the cornice.
    m.box(0, -19.9, 21.7, 2*W+1, 37.7, .4, SEAM, bottom=False)
    m.box(0, 18.8, 21.7, 2*W+1, 39.7, .5, ROOF, bottom=False)
    for x in (-1, 1):
        m.box(x*(W+.8), 0, 22.4, .6, 2*L+2.2, .1, COPING, bottom=False)
        m.box(x*(W+.45), 19, 22.4, .5, 40, .35, COPING, bottom=False)
    m.box(0, -L-.8, 22.4, 2*W+2, .6, .1, COPING, bottom=False)
    for y in (-1.1, L+.6):
        m.box(0, y, 22.1, 2*W+1.4, .7, .65, COPING, bottom=False)
    # Roof housing seen above the south-east cornice.
    m.box(13.6, 4.6, 22, 8.6, 8.4, 3.3, WALL, top=PATCH, bottom=False)
    m.box(13.6, 4.6, 25.3, 9.4, 9.2, .3, PALE, top=PATCH)
    m.box(-2.5, -19, 22.1, 5, 3.6, 1.2, "a9a69e", bottom=False)
    if m.detail:
        for x, y, a, b in ((8, 28, 2.2, 1.6), (-10, 6, 1.8, 1.6), (3.5, 3, 1.8, 1.6), (6.5, -21, 1.4, 1.2)):
            m.box(x, y, 22.1, a, b, .6, "dcdcd6", bottom=False)
        for i in range(5):
            m.column(-4+1.7*i, -23, 22.1, .22, .8, "b5b7b6", 6)
        m.box(1, -11.5, 22.1, 27, 7, .03, "6c7276", bottom=False)
        for i in range(8):
            k = pick(i, 3)
            m.box(-13+3.6*i, -34+(k % 7)*2.7, 22.1, .45, 5, .04, "4f5558", bottom=False)


def annexes(m):
    # Lower plant block with its own cornice.
    m.box(-27.3, 19.3, 0, 15.8, 27, 15.2, WALL, top=False)
    m.box(-27.5, 19.3, 15.2, 16.6, 27.8, .65, PALE, top="62686b")
    m.box(-28, 16, 15.85, 3, 2.4, 1.3, "8b8f90", bottom=False)
    walls = [m.wall((-35.2, 5.8), (-19.4, 5.8)), m.wall((-19.4, 32.8), (-35.2, 32.8)), m.wall((-35.2, 32.8), (-35.2, 5.8))]
    for w in walls:
        n = int(w.length/3.1)
        for i in range(n):
            s = w.length*(i+.5)/n
            for z, h in ((1.6, 2.2), (6, 4.6), (12, 1.6)):
                w.panel(s, z, 1.4, h, GLASS if pick(i, z) % 6 == 0 else (PANE if i % 2 else DIM), .06)
                if m.detail:
                    w.box(s, z-.2, 1.7, .25, .2, EDGE, .05)
    # Low lean-to on the north-west side.
    m.box(-22, -15.7, 0, 6.8, 15.2, 6.1, EDGE, top=False)
    m.box(-22, -15.7, 6.1, 7.1, 15.5, .27, COPING, top="5f6568")
    w = m.wall((-25.4, -8.1), (-25.4, -23.3))
    for i in range(4):
        w.panel(2+3.7*i, 1.2, 2, 3.2, DIM, .06)
    # Metal bridge from the south-east side to a stair box.
    m.box(24.6, -22.8, 5.7, 11.8, 5.2, 5, STEEL, top="4a3f41")
    m.box(28.8, -22.8, 0, 3.2, 4.8, 5.7, CONCRETE, top=False)
    if m.detail:
        for x in (20.7, 23.1, 25.5, 27.9):
            for y in (-25.42, -20.18):
                m.box(x, y, 5.7, .08, .04, 5, FRAME, top=False)
        for z in (7.3, 9):
            m.box(24.6, -22.8, z, 11.86, 5.26, .07, FRAME, top=False, bottom=False)


def ring(m):
    """Rusted steel ring with crossed bars, beside the door."""
    y, x0, z0, n = -L-4.6, 9.2, 3.5, 22 if m.detail else 10
    pts = [(x0+2.3*cos(tau*i/n), y, z0+3.3*sin(tau*i/n)) for i in range(n)]
    for i in range(n):
        m.beam(pts[i], pts[(i+1) % n], .2, RUST, 4)
    m.beam((x0-2.3, y, .1), (x0-2.3, y, 5.9), .2, RUST, 4)
    m.beam((x0, y, .4), (x0-1.8, y, 5.3), .16, RUST, 4)
    m.beam((x0, y, .4), (x0+1.8, y, 5.3), .16, RUST, 4)
    m.beam((x0-2.2, y, 4.2), (x0+2.2, y, 4.6), .16, RUST, 4)
    m.box(x0+6, -L-4, .05, 6.5, 2.4, .55, CONCRETE, bottom=False)
    if m.detail:
        k = [(x0+1.75*cos(tau*i/16), y, 4.7+1.9*sin(tau*i/16)) for i in range(16)]
        for i in range(16):
            m.beam(k[i], k[(i+1) % 16], .13, RUST, 4)


def rail(m, a, b):
    """Run of steel crowd barriers with thin bars."""
    n = max(1, round(((b[0]-a[0])**2+(b[1]-a[1])**2)**.5/2.4))
    pts = [(a[0]+(b[0]-a[0])*i/n, a[1]+(b[1]-a[1])*i/n) for i in range(n+1)]
    for p, q in zip(pts, pts[1:]) if m.detail else [(a, b)]:
        for z in (.3, 1.15):
            m.beam((*p, z), (*q, z), .06, STEEL, 3)
        if m.detail:
            for k in range(6):
                x, y = p[0]+(q[0]-p[0])*k/6, p[1]+(q[1]-p[1])*k/6
                m.beam((x, y, .1 if k == 0 else .3), (x, y, 1.15), .06 if k == 0 else .03, STEEL, 3)
    if not m.detail:
        return
    m.beam((*b, .1), (*b, 1.15), .06, STEEL, 3)


def fence(m, pts):
    """Wire mesh fence on pale posts."""
    for a, b in zip(pts, pts[1:]):
        n = max(1, round(((b[0]-a[0])**2+(b[1]-a[1])**2)**.5/(2.6 if m.detail else 9)))
        for z in (.35, .85, 1.35, 1.85) if m.detail else (1.85,):
            m.beam((*a, z), (*b, z), .035, WIRE, 3)
        for i in range(n+1):
            x, y = a[0]+(b[0]-a[0])*i/n, a[1]+(b[1]-a[1])*i/n
            m.beam((x, y, .1), (x, y, 2.05), .07, "b9bcb8", 4)


# Edges of the gravel path from the forecourt out to its far end.
LEFT = [(-10.6, -51.2), (-12.3, -71), (-13.6, -86)]
RIGHT = [(.6, -50.5), (-1.3, -59.2), (-3.4, -76.2), (-4.8, -86)]


def queue(m):
    """Gravel path with the long line of rails, and the folded pen before the door."""
    m.prism([(-14, -38.6), (-12.2, -49), *LEFT, *RIGHT[::-1], (4, -46), (19.6, -46), (19.6, -38.6)], .04, .12, GRAVEL)
    fence(m, LEFT)
    fence(m, RIGHT)
    # The waiting line keeps to the left, between the fence and one long rail.
    line = [(-8.3, -53.6), (-10, -71.2), (-11.3, -85.5)]
    for a, b in zip(line, line[1:]):
        rail(m, a, b)
    # Folded lanes on the concrete apron.
    for i in range(4):
        x, gap = -8.6+1.5*i, .9 if i % 2 else 0
        rail(m, (x, -52.4+gap*1.6), (x, -45.6-(0 if i % 2 else 1.4)))
    # Last stretch across the front to the door.
    rail(m, (-8.7, -45.2), (-8.7, -41.4))
    rail(m, (-8.7, -41.4), (-2.7, -41.4))
    rail(m, (-3.6, -45.6), (2.7, -43.8))
    rail(m, (2.7, -43.8), (2.7, -39.4))
    # One broad tree beside the pen, and scrub along both fences.
    m.tree(1.4, -53, 0, 9.5, "maple")
    for x, y, h in ((-13.4, -57, 6), (-15, -68, 5), (1.2, -64, 6), (-.6, -74.5, 5)):
        m.tree(x, y, 0, h, "maple")
    if m.detail:
        for a, b, side in ((LEFT[0], LEFT[1], -1), (LEFT[1], LEFT[2], -1), (RIGHT[1], RIGHT[2], 1)):
            for i in range(6):
                # Uneven clumps, so the scrub does not read as a clipped hedge.
                k = pick(i, a[1])
                f, h = (i+.2+(k % 6)*.12)/6, .5+(k % 5)*.13
                m.ellipsoid(a[0]+(b[0]-a[0])*f+side*(.7+(k % 3)*.25), a[1]+(b[1]-a[1])*f, h*.8, .7+(k % 4)*.12, 1.1+(k % 7)*.2, h, HEDGE, 6, 3)


def lights(m):
    reds = ["ffa030", "ff2a28", "ff2a38", "ff2a28", "ff3020", "60ff50", "ff2a38", "5070ff"]
    for i, c in enumerate(reds):
        m.light(-14.5+4.1*i, -L-1.4, 12.6, 4, c)
    for i in range(5):
        m.light(W+1.4, -L+5+6.4*i, 12.6, 4, reds[i])
    m.light(0, -L-2, 4.2, 7, "fff0cf")
    for x, y in ((-7, -56), (-8.4, -68), (-9.6, -80)):
        m.light(x, y, 3.2, 6, "fff0cf")
    m.light(-9, -L-1.5, 4.6, 5, "ffe2b0")
    m.light(9, -L-3, 4.6, 5, "ffe2b0")


def build(m):
    shell(m)
    fronts(m)
    ground_floor(m)
    roofs(m)
    annexes(m)
    ring(m)
    queue(m)
    lights(m)
