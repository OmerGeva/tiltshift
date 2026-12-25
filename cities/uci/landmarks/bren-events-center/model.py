"""Bren Events Center, University of California Irvine.

Local axes follow the arena: +X to the plaza, +Y to the entry front. Height 0
is survey ground at the arena centre (16.14 m). Site grade is about +5 along
the entry front and -1 beside the parking court and the service yard.
"""
from math import cos, sin, tan, atan2, pi, hypot
from art import brick, glass, metal, pavers, warm, standing_seam, rectangle

PLACE = dict(name="Bren Events Center", at=[-117.84709632, 33.64929078], angle=-29.5,
             group="attraction", view=[3, 9, 8, 18.35, 56, 212], detail=60,
             anchor=[-2, 6, 24], replace=[])

BASE = -2.4
SPRING, DECK = 14.86, 20.16
CONCOURSE, STRIP, WING, LOBBY, ANNEX = 11.46, 11.65, 14.7, 14.75, 7.52
SOUTH, EAST, NORTH, WEST = -25.6, 29.6, 38., -34.8

CREAM = "dfd0b0"
RIM = "eadfc6"
JOINT = "c4b392"
ROSE = brick("c48c7e")
RED = "a95f49"
WHITE = standing_seam("d6d7d2")
DARK = glass("22333a")
TEAL = metal("2f7776")
PANEL = glass("26313f")

# Lidar medians through each curved band: distance across, height.
E_BAND = [(18.5, 20.16), (21, 19.8), (23, 19.17), (25, 18.05), (27, 16.45), (EAST, SPRING)]
W_BAND = [(-24, 20.16), (-27, 19.8), (-29, 19.3), (-31, 18.15), (-33, 16.45), (WEST, SPRING)]
N_BAND = [(27, 20.16), (30, 19.87), (32, 19.3), (34, 18.5), (36, 16.75), (NORTH, SPRING)]


def rounded(points, n):
    """Counterclockwise (x, y, radius) corners to a polygon."""
    out = []
    for i, (x, y, r) in enumerate(points):
        if not r:
            out.append((x, y))
            continue
        a, b = points[i-1], points[(i+1) % len(points)]
        u = ((a[0]-x)/hypot(a[0]-x, a[1]-y), (a[1]-y)/hypot(a[0]-x, a[1]-y))
        v = ((b[0]-x)/hypot(b[0]-x, b[1]-y), (b[1]-y)/hypot(b[0]-x, b[1]-y))
        # Every rounded corner here is a right angle.
        cx, cy = x+(u[0]+v[0])*r, y+(u[1]+v[1])*r
        for k in range(n+1):
            t = k/n*pi/2
            out.append((cx-v[0]*r*cos(t)-u[0]*r*sin(t), cy-v[1]*r*cos(t)-u[1]*r*sin(t)))
    return out


def inset(ring, d):
    out = []
    for i, (x, y) in enumerate(ring):
        a, b = ring[i-1], ring[(i+1) % len(ring)]
        p, q = atan2(y-a[1], x-a[0]), atan2(b[1]-y, b[0]-x)
        turn = (q-p+pi) % (2*pi)-pi
        k = d/cos(turn/2)
        mid = p+turn/2+pi/2
        out.append((x+k*cos(mid), y+k*sin(mid)))
    return out


def block(m, ring, z, roof, wall, rim=.45, lip=.45, top=RED):
    """Walls, a pale parapet and the red membrane at survey height."""
    inner = inset(ring, rim)
    m.sides(ring, z, ring, roof+lip, wall)
    m.cap(ring, roof+lip, RIM, holes=[inner])
    m.sides(inner[::-1], roof, inner[::-1], roof+lip, RIM)
    m.cap(inner, roof, top)


def glazing(m, wall, s, z, w, h, n, rows, lamps=(), frame=TEAL, out=.06):
    """Dark panes, a few occupied ones at both scales, and a painted grid."""
    wall.panel(s, z, w, h, DARK, out)
    for i, j in lamps:
        wall.panel(s-w/2+(i+.5)*w/n, z+(j+.08)*h/rows, w/n*.86, h/rows*.84, warm("e9b56f"), out+.05)
    if m.detail:
        for i in range(n+1):
            wall.box(s-w/2+i*w/n, z, .13, .14, h, frame, out+.1)
        for j in range(rows+1):
            wall.box(s, z+j*h/rows-.06, w+.13, .14, .12, frame, out+.1)


def joints(m, wall, z, top, pitch, skip=()):
    if not m.detail:
        return
    n = max(1, round(wall.length/pitch))
    for i in range(1, n):
        s = wall.length*i/n
        if not any(a < s < b for a, b in skip):
            wall.panel(s, z, .09, top-z, JOINT, .03)


def arena(m):
    # Rose masonry box below the curved roof. The south end is one tall plane.
    m.quad((WEST, SOUTH, BASE), (EAST, SOUTH, BASE), (EAST, SOUTH, SPRING), (WEST, SOUTH, SPRING), ROSE)
    m.quad((EAST, SOUTH, 8), (EAST, NORTH, 8), (EAST, NORTH, SPRING), (EAST, SOUTH, SPRING), ROSE)
    m.quad((EAST, NORTH, 8), (WEST, NORTH, 8), (WEST, NORTH, SPRING), (EAST, NORTH, SPRING), ROSE)
    m.quad((WEST, NORTH, 8), (WEST, SOUTH, 8), (WEST, SOUTH, SPRING), (WEST, NORTH, SPRING), ROSE)
    end = W_BAND[::-1]+E_BAND
    for (a, p), (b, q) in zip(end, end[1:]):
        m.tri((a, SOUTH, SPRING), (b, SOUTH, SPRING), (b, SOUTH, q), ROSE)
        m.tri((a, SOUTH, SPRING), (b, SOUTH, q), (a, SOUTH, p), ROSE)
    m.cap([(-24, SOUTH), (18.5, SOUTH), (18.5, 27), (-24, 27)], DECK, RED)
    for (a, p), (b, q) in zip(E_BAND, E_BAND[1:]):
        m.quad((a, SOUTH, p), (b, SOUTH, q), (b, 27, q), (a, 27, p), WHITE)
    for (a, p), (b, q) in zip(W_BAND, W_BAND[1:]):
        m.quad((b, SOUTH, q), (a, SOUTH, p), (a, 27, p), (b, 27, q), WHITE)
    for (a, p), (b, q) in zip(N_BAND, N_BAND[1:]):
        m.quad((-22.5, a, p), (19.5, a, p), (19.5, b, q), (-22.5, b, q), WHITE)
    # Eaves and the pale coping over the south end.
    m.box(EAST, .2, SPRING-.32, .5, 51.6, .34, RIM)
    m.box(WEST, .4, SPRING-.32, .5, 52, .34, RIM)
    m.box(-1.5, NORTH, SPRING-.32, 41, .5, .34, RIM)
    for (a, p), (b, q) in zip(end, end[1:]):
        m.quad((a, SOUTH-.18, p+.16), (b, SOUTH-.18, q+.16), (b, SOUTH+.4, q+.16), (a, SOUTH+.4, p+.16), RIM)
        m.quad((a, SOUTH-.18, p-.24), (b, SOUTH-.18, q-.24), (b, SOUTH-.18, q+.16), (a, SOUTH-.18, p+.16), RIM)
    # Square masonry towers close the two entry corners.
    block(m, rectangle(24.75, 32.35, 11.5, 12.7), 8, 20.48, ROSE, .4, .4)
    block(m, rectangle(-28.7, 32.9, 13.2, 12.8), 8, 20.25, ROSE, .4, .4)
    # Six rooftop solar fields, laid out by eye. They postdate the lidar.
    for x in (-12.8, 6.3):
        for y in (17.4, 1.6, -14.2):
            for i in range(7):
                v = y+(i-3)*1.95
                parts = [(x, 16)]
                if i in (3, 4):
                    parts = [(x-3.4, 9.2), (x+5.8, 4.4)]
                for c, w in parts:
                    m.quad((c-w/2, v-.62, DECK+.28), (c+w/2, v-.62, DECK+.28),
                           (c+w/2, v+.62, DECK+.52), (c-w/2, v+.62, DECK+.52), PANEL)


def low_wings(m, n):
    # Narrow side aisles at the foot of the curved roof.
    block(m, [(EAST, SOUTH), (33, SOUTH), (33, 17.5), (EAST, 17.5)], BASE, STRIP, CREAM)
    block(m, [(-39.2, -24), (WEST, -24), (WEST, 27.5), (-39.2, 27.5)], BASE, STRIP, CREAM)
    joints(m, m.wall((33, SOUTH), (33, 17)), BASE, STRIP+.4, 5.3)
    joints(m, m.wall((-39.2, 27), (-39.2, -24)), 4, STRIP+.4, 5.1)
    # Wing on the tennis side and the lobby on the plaza side.
    block(m, rounded([(-46.5, 27.5, 3), (-33.4, 27.5, 0), (-33.4, 58, 3), (-46.5, 58, 3)], n), BASE, WING, CREAM)
    joints(m, m.wall((-46.5, 54.5), (-46.5, 31)), 4, WING+.4, 4.7)
    block(m, rounded([(29.8, 17, 0), (49, 17, 3), (49, 34.7, 0), (29.8, 34.7, 0)], n), BASE, LOBBY, CREAM)
    east = m.wall((49, 20), (49, 34.7))
    glazing(m, east, 7.6, 4.1, 9.6, 3.6, 8, 2, ((1, 0), (2, 0), (5, 0), (6, 0)))
    joints(m, east, 8.2, LOBBY+.4, 3.7)
    joints(m, m.wall((33, 17), (46, 17)), BASE, LOBBY+.4, 4.4)
    # Locker and service wing stepping down to the yard.
    block(m, [(-20.9, -44.6), (4.6, -44.6), (4.6, -34.5), (13, -34.5), (13, SOUTH), (-20.9, SOUTH)],
          BASE, ANNEX, CREAM)
    joints(m, m.wall((-20.9, -44.6), (4.6, -44.6)), BASE, ANNEX+.4, 5.1)
    joints(m, m.wall((-20.9, SOUTH), (-20.9, -44.6)), BASE, ANNEX+.4, 4.8)
    # Square loading door, 20 ft each way.
    yard = m.wall((13, SOUTH), (EAST, SOUTH))
    yard.box(5.2, -.9, 6.9, .3, 6.5, RIM, .1)
    yard.panel(5.2, -.9, 6.1, 6.1, metal("77817f"), .3)
    if m.detail:
        for i in range(1, 7):
            yard.box(5.2, -.9+i*.87, 6.1, .06, .07, metal("596462"), .33)
        for z in (3.5, 8.5, 13.5):
            m.wall((-34.5, SOUTH), (29.4, SOUTH)).panel(31.95, z, 63.4, .1, "ac786b", .03)


def concourse(m, n):
    ring = rounded([
        (-33.4, 38, 0), (EAST, 38, 0), (EAST, 34.7, 0), (47.8, 34.7, 0), (47.8, 44.2, 0),
        (52, 44.2, 2.4), (52, 58.5, 3.4), (30.2, 58.5, 2.6), (30.2, 55.4, 0),
        (20.2, 55.4, 0), (20.2, 58.5, 2.6), (10.5, 58.5, 2.6), (10.5, 47, 0),
        (-11.5, 47, 0), (-11.5, 58.5, 2.6), (-23.8, 58.5, 2.6), (-23.8, 53.6, 0), (-33.4, 53.6, 0)], n)
    block(m, ring, BASE, CONCOURSE, CREAM)
    # Entry between two rounded bays, with doors deep below a plain lintel.
    entry = m.wall((30.2, 55.4), (20.2, 55.4))
    glazing(m, entry, 5, 5.15, 7.2, 3.35, 6, 2, ((0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (5, 0), (2, 1), (3, 1)))
    entry.box(5, 8.62, 9.8, 1.5, .5, RIM, .75)
    m.box(25.2, 57.6, 4.6, 9.6, 4.4, .5, pavers("d6c8ae"))
    for s in (1.5, 5, 8.5):
        m.light(*entry.pt(s, 8.2, 1.4), 5, "ffd19a")
    # Large square-paned window on the plaza bay.
    bay = m.wall((48.4, 58.5), (33, 58.5))
    glazing(m, bay, 7.9, 5.9, 8.4, 3.4, 6, 3, ((1, 1), (4, 0)))
    joints(m, bay, 4, CONCOURSE+.4, 3.1, [(3.5, 12.3)])
    side = m.wall((52, 46.8), (52, 55))
    joints(m, side, 4, CONCOURSE+.4, 2.8)
    for a, b in ((17.4, 13.3), (-14.3, -21), (-24, -33.4)):
        joints(m, m.wall((a, 58.5 if a > -24 else 53.6), (b, 58.5 if a > -24 else 53.6)), 4, CONCOURSE+.4, 2.2)
    # Sunken-front terrace and its four roof-high light boxes.
    m.box(-.5, 52.7, 3.6, 21.9, 11.4, 2.25, pavers("cfc1a4"))
    m.box(-.5, 58.3, 3.6, 21.8, .4, 3.35, CREAM, top=RIM)
    patio = m.wall((10.5, 47), (-11.5, 47))
    glazing(m, patio, 11, 5.95, 20, 3, 10, 1, ((2, 0), (3, 0), (7, 0)))
    for x in (-8.4, -4.2, 0, 4.2):
        block(m, rectangle(x, 48.75, 3.1, 3.1), 9.2, 10.9, CREAM, .5, .35, top=DARK)
        for s in (-1, 1):
            m.box(x+s*1.3, 50.05, 5.85, .4, .4, 3.4, CREAM, top=False, bottom=False)


def build(m):
    n = 5 if m.detail else 2
    arena(m)
    low_wings(m, n)
    concourse(m, n)
    if m.detail:
        # Small rooftop vents, seen from above. Positions are approximate.
        for x, y in ((38, 50), (41, 41), (45, 53), (15, 53), (-18, 55), (24, 46)):
            m.box(x, y, CONCOURSE, 1.1, .9, .7, metal("c9c8bf"))
