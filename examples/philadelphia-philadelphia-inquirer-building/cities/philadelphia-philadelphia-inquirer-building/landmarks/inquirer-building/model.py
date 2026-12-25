"""The former Philadelphia Inquirer headquarters, 400 North Broad Street.

Local frame: +X toward Broad Street, -Y toward Callowhill Street. Plan numbers
in (u, v) are survey metres. `at()` moves them to the middle of the block.
"""
from math import cos, pi, sin, tau
from zlib import crc32
from art import (ashlar, brass, brick, circle, edges, glass, metal, rectangle,
                 standing_seam, warm, washed)


PLACE = dict(name="Philadelphia Inquirer Building", at=[-75.162852713, 39.960083507],
             group="attraction", angle=-9.6, view=[12, -2, 34, 17.9, 57, -40], anchor=[44.8, -4.35, 103],
             detail=130, replace=[[-60.5, -28, 5, 28.2], [5, -28, 60.5, 23.6]],
             lot=dict(ground=[[-61.6, -29.1], [61.6, -29.1], [61.6, 24.2], [5.3, 24.2],
                              [5.3, 28.7], [-61.6, 28.7]], surface="plaza"))

IVORY = ashlar("eee7d8")
TRIM = "f6f0e3"
SHADE = "d8cfbd"
GRANITE = ashlar("a3a4a2")
BUFF = brick("b9a284")
STONE = "d9cfbd"
BELT = "8f857c"
ROOF = "e6e6e1"
RIBBED = standing_seam("c3c7c6")
PLANT = "a9afb0"
PANE = glass("3b4854")
DARK = metal("33363a")
DOME = "b0906a"
BRONZE = brass("6d5a40")
DIAL = washed("f7efd8")
ROOMS = (warm("6e675b"), warm("5f6063"), warm("776a57"))


def at(u, v):
    return u-5, v-5.5


def rect(u0, v0, u1, v1):
    return [at(u0, v0), at(u1, v0), at(u1, v1), at(u0, v1)]


def inset(ring, d):
    """Move every edge of a right-angled, counterclockwise outline inward."""
    out = []
    for i, (x, y) in enumerate(ring):
        for (ax, ay), (bx, by) in ((ring[i-1], (x, y)), ((x, y), ring[(i+1) % len(ring)])):
            if abs(ax-bx) < 1e-6:
                nx = -1 if by > ay else 1
            else:
                ny = 1 if bx > ax else -1
        out.append((x+d*nx, y+d*ny))
    return out


def tier(m, ring, z, roof, top, tint, thick=.45, rim=TRIM, deck=ROOF):
    """Walls, a parapet with thickness and a roof set down behind it."""
    inner = inset(ring, thick)
    m.sides(ring, z, ring, top, tint)
    m.cap(ring, top, rim, [inner])
    m.sides(inner[::-1], roof, inner[::-1], top, tint)
    m.cap(inner, roof, deck)


def block(m, u0, v0, u1, v1, z, top, tint, cap=None):
    m.prism(rect(u0, v0, u1, v1), z, top, tint, cap)


def pane(seed, i, row):
    """The same few rooms are occupied at both levels of detail."""
    n = crc32(f"{seed}/{i}/{row}".encode())
    return ROOMS[n % 3] if (n >> 8) % 100 < 14 else PANE


def windows(m, face, spots, rows, w, seed, sill=TRIM, first=0):
    """Every sash is its own panel, so day and night match when zooming out."""
    for r, (z, h) in enumerate(rows):
        for i, s in enumerate(spots):
            face.panel(s, z, w, h, pane(seed, i+first, r), .09)
            if m.detail:
                face.panel(s, z-.24, w+.16, .24, sill, .15)
                face.panel(s, z+h*.5-.05, w, .1, DARK, .13)


def group(centre, n, pitch):
    return [centre+(i-(n-1)/2)*pitch for i in range(n)]


def ribs(m, face, centre, n, pitch, z, top, tint, out=.12):
    """Slim piers between the sashes of one bay."""
    if m.detail:
        for s in group(centre, n+1, pitch):
            face.box(s, z, pitch*.24, .3, top-z, tint, out)


def band(m, face, z, h, tint, d=.22):
    if m.detail:
        face.box(face.length/2, z, face.length, d, h, tint, d/2-.02)


BASE_ROWS = [(8.05, 2.55), (12.0, 2.6), (15.9, 2.6), (19.7, 2.5)]
TOWER_ROWS = [(27.3+3.9*i, 2.45) for i in range(5)]
CROWN_ROWS = TOWER_ROWS+[(47.0, 2.35), (50.5, 2.3)]
WING_ROWS = [(1.35, 2.2), (4.75, 2.2), (9.1, 2.6), (13.05, 2.6), (16.75, 2.4)]


def wing(m):
    """The printing works toward 15th Street, in buff brick."""
    outline = [at(*p) for p in [(-55.6, -22.6), (33.8, -22.6), (33.8, 29.3), (10, 29.3),
                                (10, 33.9), (-55.6, 33.9)]]
    tier(m, outline, -.5, 20.5, 21.9, BUFF, rim=STONE)
    south, west = m.wall(outline[0], outline[1]), m.wall(outline[5], outline[0])
    for j, (face, bays) in enumerate(((south, 15), (west, 9))):
        step = face.length/bays
        for b in range(bays):
            s = step*(b+.5)
            windows(m, face, group(s, 3, 1.78), WING_ROWS, 1.27, 11+j, STONE, b*3)
            if m.detail:
                face.box(step*b+.01 if b else .5, 8.4, .78, .34, 13, BUFF, .1)
                for q in group(s, 2, 1.78):
                    face.box(q, 8.95, .36, .24, 11.3, BUFF, .06)
                    face.box(q, 20.1, .42, .3, .5, STONE, .09)
        face.box(face.length/2, 7.75, face.length, .34, .62, BELT, .12)
        face.box(face.length/2, 20.62, face.length, .24, .3, STONE, .08)
    # Cream return beside the tower, above the neighbour's yard.
    north = m.wall(outline[2], outline[3])
    north.panel(north.length/2, -.5, north.length, 21.05, IVORY, .06)
    windows(m, north, group(5.2, 2, 2.02), BASE_ROWS[1:3], 1.34, 17)
    # Loading doors on 15th Street.
    for s in (12.5, 18.8):
        west.panel(s, 0, 4.1, 4.2, metal("77797a"), .2)

    # Ribbed storey added behind the parapet, continuing beside the tower.
    upper = [at(*p) for p in [(-49, -21.9), (16.5, -21.9), (16.5, -13.6), (33.8, -13.6),
                              (33.8, 28.7), (15, 28.7), (15, -3.3), (-40, -3.3), (-40, -6.3),
                              (-46.4, -6.3), (-46.4, -12.4), (-49, -12.4)]]
    m.prism(upper, 20.5, 25.05, RIBBED, ROOF)

    # Three saw-tooth rooflights facing north.
    for crest, trough in ((21.8, 14.6), (12.9, 5.4), (3.9, -3.2)):
        a, b = at(-46.4, trough), at(15, crest)
        m.quad((a[0], a[1], 20.52), (b[0], a[1], 20.52), (b[0], b[1], 22.9), (a[0], b[1], 22.9), ROOF)
        m.quad((b[0], b[1], 20.52), (a[0], b[1], 20.52), (a[0], b[1], 22.9), (b[0], b[1], 22.9), glass("71838a"))
        m.tri((a[0], b[1], 20.52), (a[0], a[1], 20.52), (a[0], b[1], 22.9), ROOF)
        if m.detail:
            for i in range(1, 14):
                x = a[0]+(b[0]-a[0])*i/14
                m.box(x, b[1]+.12, 20.52, .16, .14, 2.3, PLANT, bottom=False)

    tier(m, rect(-33.8, -4.9, -20.1, 6.3), 20.5, 38, 38.7, ashlar("d6cbb6"), .35)
    block(m, -33.4, 22.5, -26.6, 28, 20.5, 23.6, RIBBED, ROOF)
    block(m, -23.8, 25, -13.8, 31.5, 21.4, 27, PLANT, DARK)
    for u in (-22.1, -18.8, -15.5):
        x, y = at(u, 28.2)
        m.column(x, y, 27, 1.4, .45, metal("d2d5d4"), 14 if m.detail else 6, cap=DARK)
        if m.detail:
            m.column(x, y, 27.45, .3, .1, PLANT, 8)
    if m.detail:
        for a, b in edges(rect(-24.6, 24.2, -13, 32.3)):
            m.beam((*a, 22.7), (*b, 22.7), .07, "d2ac3a", 4)
            m.beam((*a, 20.5), (*a, 22.7), .07, "d2ac3a", 4)
    for u0, v0, u1, v1, top in ((-7.4, 8, -4.7, 23, 24.5), (-10.9, -3.3, -8.4, 8, 24.6),
                                (-17.6, -3.3, -15.2, 10.4, 24.6)):
        block(m, u0, v0, u1, v1, 23.2, top, PLANT)
        if m.detail:
            for v in (v0+1, (v0+v1)/2, v1-1):
                m.box(*at((u0+u1)/2, v), 20.5, .3, .3, 2.7, DARK, top=False, bottom=False)
    block(m, 19.5, -18.6, 31.4, -13.7, 20.5, 23.75, RIBBED, ROOF)
    for u, v in ((22, 24.2), (20.2, 0), (-7.2, -11), (-19.4, -9.4), (-28.6, -17)):
        m.box(*at(u, v), 25.05, 2.2, 2.2, 1.7, PLANT, top=ROOF, bottom=False)


def headhouse(m):
    """Five-storey Broad Street front, then the ten-storey cross-shaped tower."""
    base = rect(33.8, -22.5, 65.6, 29.3)
    m.sides(base, -.5, base, 6.9, GRANITE)
    tier(m, base, 6.9, 24.7, 26, IVORY)
    for j, face in enumerate(m.walls(base)):
        if j == 3:
            continue  # Joined to the printing works.
        n = face.length
        if j == 1:   # Broad Street
            bays = [(4.6, 3), (12.9, 3), (23.8, 4), (34.6, 3), (45.4, 5)]
            doors = [(4.6, 5.8), (13.3, 6.4), (23.8, 7), (34.2, 6.4), (45.2, 6.8)]
        else:
            bays = [(5.4, 4), (n/2, 4), (n-5.4, 4)]
            doors = [(5.4, 7), (n/2, 7), (n-5.4, 7)]
        count = 0
        for s, k in bays:
            windows(m, face, group(s, k, 2.02), BASE_ROWS, 1.34, 23+j, first=count)
            ribs(m, face, s, k, 2.02, 7.7, 23.1, IVORY)
            count += k
        for i, (s, w) in enumerate(doors):
            face.panel(s, .55, w, 5.2, DARK, .08)
            for q in range(4):
                x = s+(q-1.5)*w/4
                face.panel(x, .9, w/4-.24, 3.05, ROOMS[(i+q) % 3] if (i*3+q+j) % 4 == 1 else PANE, .14)
                if m.detail:
                    face.panel(x, 4.15, w/4-.24, 1.4, PANE, .14)
            if m.detail:
                face.box(s, .15, w+.3, .3, .4, SHADE, .1)
        face.box(n/2, 6.62, n, .5, .42, TRIM, .18)
        band(m, face, 18.95, .3, SHADE)
        band(m, face, 23.05, .28, TRIM)
        face.box(n/2, 25.62, n, .5, .38, TRIM, .06)
        if j == 1:
            # Entrance on the axis of the clock tower. The panel stays blank.
            face.box(23.8, 5.35, 8.2, 1.2, .5, BRONZE, .5)
            face.panel(23.8, 5.95, 8, .55, SHADE, .3)
            m.light(*face.xy(23.8, 1.6), 4.7, 8, "ffd9a0")
        elif j == 0:
            m.light(*face.xy(n/2, 1.6), 4.7, 7, "ffd9a0")

    shoulder = rect(33.9, -13.8, 65.5, 15.8)
    tier(m, shoulder, 24.7, 46.5, 47.9, IVORY)
    for j, face in enumerate(m.walls(shoulder)):
        n, k = face.length, (4, 3)[j % 2]
        side = (n-(13.05, 12.15)[j % 2])/2
        for b, s in enumerate((side/2+.25, n-side/2-.25)):
            windows(m, face, group(s, k, 1.98), TOWER_ROWS, 1.3, 41+j, first=b*8)
            ribs(m, face, s, k, 1.98, 26.7, 45.4, IVORY)
        band(m, face, 38.1, .3, SHADE)
        band(m, face, 45.35, .26, TRIM)
        face.box(n/2, 47.55, n, .46, .35, TRIM, .05)

    u0, u1, v0, v1 = 43.25, 56.3, -4.9, 7.25
    cross = [at(*p) for p in [(u0, -14.05), (u1, -14.05), (u1, v0), (65.75, v0), (65.75, v1),
                              (u1, v1), (u1, 16.05), (u0, 16.05), (u0, v1), (33.65, v1),
                              (33.65, v0), (u0, v0)]]
    tier(m, cross, 24.7, 53.8, 55.3, IVORY)
    for j, k in enumerate((0, 3, 6, 9)):
        face = m.wall(cross[k], cross[k+1])
        s = face.length/2
        windows(m, face, group(s, 4, 2.05), CROWN_ROWS, 1.34, 61+j)
        ribs(m, face, s, 4, 2.05, 26.7, 53, IVORY)
        band(m, face, 38.1, .3, SHADE)
        face.box(s, 54.93, face.length, .48, .37, TRIM, .06)
        if m.detail:
            face.box(s, 53, face.length, .26, .28, TRIM, .1)
            for q in (.9, s, face.length-.9):
                face.box(q, 53.2, .55, .5, 1.7, SHADE, .14)
            for q in group(s, 4, 2.05):
                face.panel(q, 45.95, .8, .8, SHADE, .14)
    # Return walls of the two wider arms carry two small windows each.
    for k in (1, 2, 4, 5, 7, 8, 10, 11):
        face = m.wall(cross[k], cross[(k+1) % 12])
        windows(m, face, group(face.length/2, 3, 2.05), [(50.5, 2.3)], 1.25, 70+k)
    block(m, 56.4, -12.1, 59.1, -5, 46.5, 50.05, metal("51665b"), metal("5f7469"))


def clock(m, face, z, r):
    """A pale dial and plain marks, with no numerals or name."""
    def p(a, q, d):
        return face.pt(face.length/2+q*sin(a), z+q*cos(a), d)

    n = 32 if m.detail else 16
    for radius, tint, d in ((r+.36, DARK, .22), (r, DIAL, .3)):
        for i in range(n):
            m.tri(p(0, 0, d), p(tau*(i+1)/n, radius, d), p(tau*i/n, radius, d), tint)

    def hand(a, q0, q1, w, d):
        """Flat bar pointing from the centre."""
        sx, sz = w/2*cos(a), -w/2*sin(a)
        c = face.length/2
        pts = [(c+q0*sin(a)+sx, z+q0*cos(a)+sz), (c+q1*sin(a)+sx, z+q1*cos(a)+sz),
               (c+q1*sin(a)-sx, z+q1*cos(a)-sz), (c+q0*sin(a)-sx, z+q0*cos(a)-sz)]
        m.quad(*[face.pt(s, h, d) for s, h in pts], DARK)

    for i in range(12):
        hand(tau*i/12, r*.68, r*.94, .26, .36)
    hand(tau*(10+9/60)/12, -.4, r*.52, .32, .42)
    hand(tau*9/60, -.5, r*.82, .24, .46)


def tower(m):
    cx, cy = at(49.8, 1.15)
    plinth = rect(41.5, -7.1, 58.1, 9.4)
    tier(m, plinth, 53.8, 57.4, 58.5, IVORY)
    for j, face in enumerate(m.walls(plinth)):
        face.box(face.length/2, 58.18, face.length, .4, .32, TRIM, .05)
    n = 12 if m.detail else 6
    for dx in (-7.2, 7.2):
        for dy in (-7.15, 7.15):
            x, y = cx+dx, cy+dy
            m.box(x, y, 57.4, 2.3, 2.3, 1.5, IVORY, bottom=False)
            m.lathe(x, y, [(.72, 58.9), (.98, 61.4), (.8, 61.7), (1.02, 61.9), (1.45, 62.9),
                           (1.45, 63.2), (0, 63.05)] if m.detail else
                    [(.72, 58.9), (.95, 61.8), (1.45, 62.9), (0, 63.2)], TRIM, n)

    shaft = rect(43.8, -4.9, 55.8, 7.2)
    m.prism(shaft, 57.4, 83.1, IVORY, ROOF)
    for j, face in enumerate(m.walls(shaft)):
        s = face.length/2
        spots = group(s, 4, 1.95)
        windows(m, face, spots, [(58.75, 1.5), (61.9, 2.4), (65.75, 2.4)], 1.22, 83+j)
        for i, q in enumerate(spots):
            tint = pane(90+j, i, 2)
            if m.detail:
                face.arch(q, 69.75, 1.22, 3.3, tint, .09, 6)
            else:
                face.panel(q, 69.75, 1.22, 3.15, tint, .09)
        ribs(m, face, s, 4, 1.95, 58.6, 72.6, IVORY)
        clock(m, face, 77.9, 2.75)
        m.light(*face.xy(s, 1.2), 77.9, 7, "ffe2b0")
        if m.detail:
            for q in (1.05, face.length-1.05):
                face.box(q, 58.5, 2.1, .3, 24, IVORY, .04)
            face.box(s, 73.75, face.length-4.2, .24, .28, SHADE, .1)
            face.box(s, 81.3, face.length-4.2, .24, .3, SHADE, .1)
        face.box(s, 82.6, face.length+.3, .5, .5, TRIM, .02)
    for dx in (-4.8, 4.8):
        for dy in (-4.85, 4.85):
            m.box(cx+dx, cy+dy, 83.1, 2.4, 2.4, 1.15, IVORY, bottom=False)
            m.dome(cx+dx, cy+dy, 84.25, 1.05, 1.1, TRIM, 12 if m.detail else 6, 3 if m.detail else 2)

    # Open octagon, drum and dome.
    phase = pi/8
    def eight(r):
        return circle(cx, cy, r, 8, phase)
    m.prism(eight(5.35), 83.1, 85.1, IVORY, TRIM)
    m.prism(eight(3.75), 85.1, 89.2, SHADE, False)
    outer = eight(5.0)
    for i, face in enumerate(m.walls(outer)):
        x, y = outer[i]
        m.box(x, y, 85.1, 1.05, 1.05, 4.1, IVORY, tau*i/8+phase, top=False, bottom=False)
        for q in (face.length*.36, face.length*.64):
            m.column(*face.xy(q, -.1), 85.1, .26, 4.1, TRIM, 8 if m.detail else 4, cap=False)
        a, b = m.walls(eight(3.75))[i].a, m.walls(eight(3.75))[i].b
        m.wall(a, b).panel(face.length*.375, 85.4, 1.6, 3.4, glass("2f3a43"), .06)
        if m.detail:
            px, py = eight(5.35)[i]
            m.box(px, py, 90.6, .6, .6, .75, TRIM, tau*i/8+phase, bottom=False)
    m.prism(eight(5.6), 89.2, 90.6, IVORY, TRIM, bottom=True)
    if m.detail:
        m.prism(eight(5.85), 90.15, 90.5, TRIM, bottom=True)
    k = 28 if m.detail else 12
    m.column(cx, cy, 90.6, 4.35, 1.75, IVORY, k, cap=TRIM)
    m.column(cx, cy, 92.35, 4.05, .6, TRIM, k, cap=False)
    if m.detail:
        for x, y in circle(cx, cy, 4.15, 24):
            m.box(x, y, 92.35, .45, .45, .95, TRIM, bottom=False)
    m.dome(cx, cy, 92.95, 3.95, 4.1, DOME, k, 7 if m.detail else 4)
    m.light(cx, cy, 87.2, 9, "ffe0ae")
    # Lantern and finial.
    q = 10 if m.detail else 6
    m.column(cx, cy, 96.75, 1.35, .45, BRONZE, q)
    if m.detail:
        m.column(cx, cy, 97.2, .55, 1.7, DARK, 8, cap=False)
        for x, y in circle(cx, cy, .92, 8):
            m.column(x, y, 97.2, .11, 1.7, BRONZE, 5, cap=False)
    else:
        m.column(cx, cy, 97.2, .95, 1.7, DARK, q, cap=False)
    m.column(cx, cy, 98.9, 1.15, .25, BRONZE, q)
    m.lathe(cx, cy, [(.95, 99.15), (.5, 99.8), (.18, 100.4), (.1, 102.7)], BRONZE, q)
    if m.detail:
        m.ellipsoid(cx, cy, 100.9, .32, .32, .32, BRONZE, 8, 5)

    fx, fy = at(64.5, 1.2)
    m.column(fx, fy, 53.8, .13, 13.7, metal("d5d8d8"), 6, .07)


def build(m):
    wing(m)
    headhouse(m)
    tower(m)
