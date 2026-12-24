"""Bridges Auditorium, Pomona College, Claremont.

Plan and heights come from the USGS survey named in source.json. The plan is
symmetric about its east-west axis. +X is east and the entrance faces west.
Survey heights are relative to the west plaza, which sits G metres above the
smoothed map terrain at the origin. H() converts between them.
"""
from math import cos, pi, sin
import numpy as np
import mapbox_earcut as earcut
from art import glass, metal, window

G = .52
PLACE = dict(name="Bridges Auditorium", at=[-117.712073, 34.0981217], angle=0,
             group="attraction", view=[-3, -2, 9, 18.55, 55, 52], detail=60,
             anchor=[0, 0, 28.5], replace=[],
             area=[(-37, -30), (37, -30), (37, 30), (-37, 30)])

WALL = "efe5d0"
TRIM = "f7efdd"
SHADE = "dccfb7"
ROOF = "d8d5cc"
MEMBRANE = "e5e4de"
RED = "a8433a"
VAULT = "a45b45"
DOOR = "57402f"
FLOOR = "cfc4b0"
PANE = glass("35424c")
LAMP = window("6f6a5c")
IRON = metal("3d4242")
FOOT = -4

# One counterclockwise outline of the lower building, starting at the
# southwest corner of the entrance front. Lidar edges, rounded to a decimetre.
PLAN = [(-36.5, -20), (-31, -20), (-31, -29.1), (-18.7, -29.1), (-18.7, -25.5),
        (18.9, -25.5), (18.9, -29.1), (31.3, -29.1), (31.3, -25.5), (36.2, -25.5),
        (36.2, 25.5), (31.3, 25.5), (31.3, 29.1), (18.9, 29.1), (18.9, 25.5),
        (-18.7, 25.5), (-18.7, 29.1), (-31, 29.1), (-31, 20), (-36.5, 20)]


def H(z):
    return z+G


def inset(ring, d):
    """Move every edge of an axis-aligned counterclockwise ring inwards."""
    out = []
    for i, (x, y) in enumerate(ring):
        for a, b in ((ring[i-1], (x, y)), ((x, y), ring[(i+1) % len(ring)])):
            if a[0] == b[0]:
                nx = x-d*np.sign(b[1]-a[1])
            else:
                ny = y+d*np.sign(b[0]-a[0])
        out.append((float(nx), float(ny)))
    return out


def tray(m, ring, z, top, deck, width, paint, roof):
    """A block with a parapet around a lower roof deck."""
    inner = inset(ring, width)
    m.prism(ring, z, top, paint, cap=False)
    m.cap(ring, top, TRIM, holes=[inner[::-1]])
    m.sides(inner[::-1], deck, inner[::-1], top, SHADE)
    m.cap(inner, deck, roof)


def arcade(m, a, b, z, spring, top, centres, half, depth):
    """A wall with real round-headed openings, cut in its own plane."""
    w = m.wall(a, b)
    n = 12 if m.detail else 6
    curves = []
    line = [(0, z)]
    for s in centres:
        arc = [(s-half*cos(pi*i/n), spring+half*sin(pi*i/n)) for i in range(n+1)]
        curves.append([(s-half, z)]+arc+[(s+half, z)])
        line += curves[-1]
    line += [(w.length, z), (w.length, top), (0, top)]
    points = np.array(line, dtype=np.float64)
    cells = earcut.triangulate_float64(points, np.array([len(line)], dtype=np.uint32))
    for i, j, k in cells.reshape(-1, 3):
        p, q, r = line[i], line[j], line[k]
        if (q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0]) < 0:
            q, r = r, q
        m.tri(w.pt(*p), w.pt(*q), w.pt(*r), WALL)
        m.tri(w.pt(*p, -depth), w.pt(*r, -depth), w.pt(*q, -depth), SHADE)
    for curve in curves:
        for p, q in zip(curve, curve[1:]):
            m.quad(w.pt(*p, -depth), w.pt(*q, -depth), w.pt(*q), w.pt(*p), TRIM)
    # Capitals follow the piers. The end pair sit on the jambs.
    pier = centres[1]-centres[0]-2*half
    for i in range(len(centres)+1):
        s = centres[0]-half-pier/2+i*(centres[1]-centres[0])
        wide = pier+.24
        if i in (0, len(centres)):
            wide = .75
            s += .28 if i == 0 else -.28
            s += (pier/2-.4)*(1 if i == 0 else -1)
        w.box(s, spring-.55, wide, depth+.3, .5, TRIM, -depth/2)
        if m.detail:
            w.box(s, spring-.72, wide-.1, depth+.16, .12, SHADE, -depth/2)
    if m.detail:
        # A raised archivolt, one closed strip for each opening.
        for s in centres:
            for i in range(n):
                p = [(s-r*cos(pi*t/n), spring+r*sin(pi*t/n))
                     for r, t in ((half, i), (half, i+1), (half+.42, i+1), (half+.42, i))]
                m.quad(*[w.pt(*q, .09) for q in p], TRIM)
                m.quad(w.pt(*p[3], .09), w.pt(*p[2], .09), w.pt(*p[2]), w.pt(*p[3]), SHADE)
    return w


def disc(m, w, s, z, r, paint, out):
    n = 16 if m.detail else 8
    ring = [w.pt(s+r*cos(2*pi*i/n), z+r*sin(2*pi*i/n), out) for i in range(n)]
    for i in range(1, n-1):
        m.tri(ring[0], ring[i], ring[i+1], paint)


def entrance(m, a, b, floor, centres):
    """Three timber doors with round lights above, and blank end bays."""
    w = m.wall(a, b)
    for i, s in enumerate(centres):
        if 0 < i < 4:
            w.panel(s, floor, 3.05, 4.65, TRIM, .06)
            w.panel(s, floor, 2.3, 4.2, DOOR, .1)
            disc(m, w, s, floor+6.9, .82, TRIM, .06)
            disc(m, w, s, floor+6.9, .6, LAMP, .1)
            if m.detail:
                w.box(s, floor+4.65, 3.5, .34, .24, TRIM, .17)
                w.panel(s, floor, .07, 4.2, "2f241d", .13)
                for side in (-.58, .58):
                    for row in range(4):
                        w.panel(s+side, floor+.35+row*.95, .72, .68, "6d5240", .13)
        elif m.detail:
            w.panel(s, floor+1.1, 1.3, 2.1, IRON, .07)
            w.panel(s, floor+1.2, 1.1, 1.9, "d9d3c4", .1)


def opening(m, w, s, z, width, height, paint=PANE):
    w.panel(s, z, width+.36, height+.36, TRIM, .05)
    w.panel(s, z+.18, width, height, paint, .09)
    if m.detail:
        w.box(s, z-.16, width+.6, .24, .16, TRIM, .12)
        for i in (-1, 0, 1):
            w.panel(s+i*width/4, z+.18, .06, height, IRON, .12)
        for i in (1, 2, 3):
            w.panel(s, z+.18+height*i/4, width, .06, IRON, .13)


def west_block(m):
    """Entrance front, loggia and its low hipped roof."""
    top, split, floor = H(14.45), H(11.3), H(.6)
    x, back, side = -36.5, -30.9, 13.4
    m.prism([(x, -20), (-20.4, -20), (-20.4, 20), (x, 20), (x, side), (back, side),
             (back, -side), (x, -side)], FOOT, split, WALL, cap=False)
    ring = [(x, -20), (-20.4, -20), (-20.4, 20), (x, 20)]
    m.prism(ring, split, top, WALL, cap=False)
    m.quad((x, side, split), (back, side, split), (back, -side, split), (x, -side, split), VAULT)
    crest = [(-30.5, -14.5), (-20.4, -14.5), (-20.4, 14.5), (-30.5, 14.5)]
    m.sides(ring, top, crest, H(15.12), ROOF)
    m.cap(crest, H(15.12), ROOF)
    centres = [side+k*5.53 for k in (-2, -1, 0, 1, 2)]
    front = arcade(m, (x, side), (x, -side), floor, H(9), split, centres, 1.95, 1.3)
    entrance(m, (back, side), (back, -side), floor, centres)
    m.box((x+back)/2, 0, FOOT, back-x, side*2, floor-FOOT, FLOOR)
    # Raised attic with five blank panels. The composer names are left off.
    for k in range(-2, 3):
        front.panel(side+k*5.53, H(12.85), 4.35, 1.2, SHADE, .16)
        if m.detail:
            for edge in (-1.75, 1.75):
                front.panel(side+k*5.53+edge, H(12.95), .62, 1, "cdbfa6", .19)
    front.box(side, H(12.6), 28.2, .14, 1.85, WALL, .07, top=TRIM)
    for k in range(6):
        front.box(side+(k-2.5)*5.53, H(12.6), .7, .26, 1.88, TRIM, .13)


def portico(m, sign):
    """South (sign -1) or north (+1) arcade with the adjoining eastern rooms."""
    split, top = H(11.3), H(14)
    floor = H(.45) if sign < 0 else .8
    near, back, side = 25.5, 19.8, 13.3

    def ring(points):
        points = [(x, y*sign) for x, y in points]
        return points if sign > 0 else points[::-1]
    # Counterclockwise when the building lies south of the outside wall.
    outer = [(-18.7, back), (36.2, back), (36.2, near), (31.3, near), (31.3, 29.1),
             (18.9, 29.1), (18.9, near), (-18.7, near)]
    recessed = [(-18.7, back), (36.2, back), (36.2, near), (31.3, near), (31.3, 29.1),
                (18.9, 29.1), (18.9, near), (side, near), (side, back+.12),
                (-side, back+.12), (-side, near), (-18.7, near)]
    m.prism(ring(recessed), FOOT, split, WALL, cap=False)
    tray(m, ring(outer), split, top, H(13.32), .55, WALL, ROOF)
    m.cap(ring([(-side, back), (side, back), (side, near), (-side, near)])[::-1], split, VAULT)
    corner = ring([(-31, back), (-18.7, back), (-18.7, 29.1), (-31, 29.1)])
    m.prism(corner, FOOT, H(13.8), WALL, cap=ROOF)
    a, b = ((-side, -near), (side, -near)) if sign < 0 else ((side, near), (-side, near))
    centres = [side+k*5.42 for k in (-2, -1, 0, 1, 2)]
    arcade(m, a, b, floor, H(8.95), split, centres, 1.85, 1.3)
    y = (back+.12)*sign
    entrance(m, (a[0], y), (b[0], y), floor, centres)
    m.box(0, sign*(back+near)/2, FOOT, 2*side, near-back, floor-FOOT, FLOOR)


def drum(m):
    """The high auditorium walls and the cone behind its broad parapet."""
    ring = [(-20.2, -19.8), (20, -19.8), (20, 19.8), (-20.2, 19.8)]
    tray(m, ring, H(13), H(22.4), H(19.12), 1.9, WALL, MEMBRANE)
    for face, pitch in zip(m.walls(ring), (5.42, 5.5, 5.42, 5.53)):
        mid = face.length/2
        end = mid-2.5*pitch+.85
        base = H(13.3)
        for s in (end/2, face.length-end/2):
            face.box(s, base, end, .3, H(22.4)-base, WALL, .15, top=TRIM)
        for k in range(4):
            face.box(mid+(k-1.5)*pitch, base, 1.7, .3, H(22.4)-base, WALL, .15, top=TRIM)
        if m.detail:
            for k in range(-2, 3):
                for j in range(8):
                    face.panel(mid+k*pitch+(j-3.5)*.45, H(21.2), .17, 1.05, "cbbda4", .05)
    # Conical membrane roof, oxidized copper crown and small ventilator.
    n = 40 if m.detail else 20
    m.column(0, 0, H(19.12), 18.1, .3, MEMBRANE, n, cap=False)
    m.column(0, 0, H(19.42), 18.1, 4.67, MEMBRANE, n, upper=4.1, cap=False)
    m.column(0, 0, H(24.09), 4.2, 1.06, "8fb29c", n, upper=1.05)
    m.box(.05, 0, H(25), 1.5, 1.5, 1.05, metal("6f7f78"))
    m.box(.05, 0, H(26.05), 1.7, 1.7, .33, metal("8a9891"))
    if m.detail:
        for i in range(16):
            a = 2*pi*i/16
            m.beam((4.2*cos(a), 4.2*sin(a), H(24.12)), (1.1*cos(a), 1.1*sin(a), H(25.17)),
                   .05, "7b9f89", 3)
    # Diagonal corner parapets measured at the same crest height.
    for sx in (-1, 1):
        for sy in (-1, 1):
            m.box(sx*16.4, sy*16.4, H(19.12), 5.1, .7, 3.2, TRIM, -sx*sy*pi/4)
    for x, y in ((-13.7, 15), (14.9, -14.6)):
        m.box(x, y, H(19.12), 2.4, 2.4, 1.93, metal("b9bcb6"))


def east_block(m):
    ring = [(20, -19.8), (36.2, -19.8), (36.2, 19.8), (20, 19.8)]
    m.prism(ring, FOOT, H(14), WALL, cap=False)
    tray(m, ring, H(14), H(16.05), H(15.8), .6, WALL, ROOF)
    m.box(22.5, -2.4, H(15.8), 4.9, 7.5, 3.55, WALL, top=ROOF)
    m.box(26, 2, H(15.8), 2.1, 2.1, .95, metal("aeb2ad"))
    for y in (-4.3, 4.6):
        m.box(34.6, y, H(15.8), 2, 1.1, .85, metal("aeb2ad"))
    if m.detail:
        for x, y in ((26, 11), (26.3, -10.5), (32, 10.5), (32, -10.7), (28, 5.8),
                     (28, -5.2), (32, 0), (28, -14.5)):
            m.box(x, y, H(15.8), 1.3, 1.3, .27, metal("bcbfb9"))
        w = m.wall((24.95, -6.15), (24.95, 1.35))
        w.panel(2.2, H(15.95), 1.1, 2.1, IRON, .04)


def cornice(m):
    """Projecting ledge at 12.6 m over a band of red and cream dentils."""
    for i, w in enumerate(m.walls(PLAN)):
        w.box(w.length/2, H(12.3), w.length+.3, .3, .3, TRIM, .15)
        w.panel(w.length/2, H(11.92), w.length, .38, RED, .05)
        if m.detail:
            n = max(2, round(w.length/.85))
            for j in range(n):
                w.panel(w.length*(j+.5)/n, H(11.92), .42, .38, TRIM, .09)
            w.panel(w.length/2, H(11.74), w.length, .14, TRIM, .09)


def windows(m):
    walls = m.walls(PLAN)
    # Corner rooms beside the entrance. The lit rooms match at both scales.
    for i, paint in ((1, PANE), (17, LAMP)):
        opening(m, walls[i], walls[i].length/2, H(4.4), 1.5, 2.7, paint)
    for i, paint in ((2, LAMP), (16, PANE)):
        opening(m, walls[i], walls[i].length/2, H(4.4), 1.5, 2.7, paint)
    for i, paint in ((0, PANE), (18, PANE)):
        s = walls[i].length/2
        disc(m, walls[i], s, H(9.4), .85, TRIM, .05)
        disc(m, walls[i], s, H(9.4), .62, paint, .09)
    # Eastern service rooms. Their spacing is an estimate.
    for i, paint in ((6, PANE), (12, PANE)):
        for f, p in ((.3, paint), (.7, LAMP if i == 6 else paint)):
            opening(m, walls[i], walls[i].length*f, H(7.6), 1, 1.7, p)
    for i in (8, 10):
        opening(m, walls[i], walls[i].length/2, H(7.6), 1, 1.7)


def flight(m, x, z, dx, dz, y, width):
    """Solid steps falling dz over the signed run dx.

    The viewer seats points within 0.1 m of z=0 in the terrain, so treads
    that would land there move to the nearer side of that band.
    """
    n = max(2, round(dz/.15)) if m.detail else 3
    for i in range(n):
        a, b = x+dx*i/n, x+dx*(i+1)/n
        top = z-dz*(i+1)/n
        if abs(top) < .12:
            top = .12 if top > 0 else -.12
        m.box((a+b)/2, y, FOOT, abs(b-a), width, top-FOOT, FLOOR, bottom=False)


def south_terrace(m):
    """Raised terrace and paired flights, with walls that follow each fall."""
    deck = H(.38)
    m.prism([(-18.7, -35.6), (19.9, -35.6), (19.9, -25.5), (-18.7, -25.5)],
            FOOT, deck, WALL, cap=FLOOR)
    m.box(.3, -38, FOOT, 4.9, 4.8, deck-FOOT, WALL, top=FLOOR)
    for x0, x1 in ((-18.7, -2.2), (2.8, 19.9)):
        m.box((x0+x1)/2, -35.35, deck, x1-x0, .5, .78, WALL, top=TRIM)
    m.box(19.65, -30.3, deck, .5, 9.6, .78, WALL, top=TRIM)
    m.box(.3, -40.6, FOOT, 5, .45, H(1.15)-FOOT, WALL, top=TRIM)
    y, width = -38, 4.8
    runs = ((-2.15, .3, -4.3, 1.5), (-9.4, -1.2, -2.6, .3),
            (2.75, .3, 4, 1.5), (9.2, -1.2, 4.6, .9))
    for x, z, dx, dz in runs:
        flight(m, x, H(z), dx, dz, y, width)
        a, b = sorted(((x, H(z)), (x+dx, H(z-dz))))
        wall = m.wall((a[0], -40.82), (b[0], -40.82))
        # Four faces of a sloping wall.
        for out, flip in ((0, False), (-.45, True)):
            face = [wall.pt(0, FOOT, out), wall.pt(wall.length, FOOT, out),
                    wall.pt(wall.length, b[1]+.85, out), wall.pt(0, a[1]+.85, out)]
            m.quad(*(face[::-1] if flip else face), WALL)
        m.quad(wall.pt(0, a[1]+.85), wall.pt(wall.length, b[1]+.85),
               wall.pt(wall.length, b[1]+.85, -.45), wall.pt(0, a[1]+.85, -.45), TRIM)
    for a, b in ((-9.4, -6.45), (6.75, 9.2)):
        m.box((a+b)/2, y, FOOT, b-a, width, H(-1.2)-FOOT, FLOOR)
        m.box((a+b)/2, -40.6, FOOT, b-a, .45, H(-.35)-FOOT, WALL, top=TRIM)
    m.box(-12.15, -40.6, FOOT, .3, .45, H(-.75)-FOOT, WALL, top=TRIM)
    m.box(13.95, -40.6, FOOT, .3, .45, H(-1.35)-FOOT, WALL, top=TRIM)


def west_steps(m):
    top = H(.6)
    m.box(-37.4, 0, FOOT, 1.8, 30, top-FOOT, FLOOR)
    n = 4 if m.detail else 2
    for i in range(n):
        z = top-(i+1)*.6/(n+1)
        m.box(-38.3-(i+.5)*2.2/n, -3.2, FOOT, 2.2/n, 23.6, z-FOOT, FLOOR)
    # The ramp and its guard run along the north half of the platform.
    m.quad((-39.9, 15, .56), (-39.9, 8.6, top), (-38.3, 8.6, top), (-38.3, 15, .56), FLOOR)
    m.quad((-39.9, 15, FOOT), (-39.9, 8.6, FOOT), (-39.9, 8.6, top), (-39.9, 15, .56), WALL)
    m.box(0, 26, FOOT, 26.6, 1, .72-FOOT, FLOOR)
    if m.detail:
        for y in (-15, -8.3, -2.77, 2.77, 8.6):
            m.rail([(-37.6, y, top), (-37.6, y, top+.92), (-40.4, y, top+.4), (-40.4, y, .3)],
                   .035, IRON, 4)
        for x in (-39.85, -38.35):
            m.rail([(x, 8.7, top), (x, 8.7, top+.92), (x, 15, 1.48), (x, 15, .5)], .035, IRON, 4)
            for j in range(1, 6):
                y, f = 8.7+j*1.05, j/6
                m.beam((x, y, .5), (x, y, top+.92+(1.48-top-.92)*f), .02, IRON, 3)


def build(m):
    west_block(m)
    for sign in (-1, 1):
        portico(m, sign)
    drum(m)
    east_block(m)
    cornice(m)
    windows(m)
    south_terrace(m)
    west_steps(m)
    for k in (-2, 0, 2):
        m.light(-33.6, k*5.53, H(8.6), 8, "ffc27a", m.detail)
        for y in (-22.7, 22.7):
            m.light(k*5.42, y, H(8.6), 7, "ffc27a", m.detail)
