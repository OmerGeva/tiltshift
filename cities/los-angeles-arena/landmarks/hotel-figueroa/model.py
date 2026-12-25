"""Hotel Figueroa: three tall prongs, a carved street front and a pool terrace."""
from math import cos, pi, sin, hypot
import mapbox_earcut as earcut
import numpy as np
from art import (ashlar, clay, clear_glass, edges, glass, metal, pavers,
                 rectangle, warm, washed, water)

# The slanted street wall and the two light courts follow the laser survey.
TOWER = [(-10.55, -23.9), (10.6, -26.9), (10.6, 26.9), (-10.55, 26.9),
         (-10.55, 12.6), (4.1, 12.6), (4.1, 6.9), (-10.55, 6.9),
         (-10.55, -5.6), (4.1, -5.6), (4.1, -11.3), (-10.55, -11.3)]
SITE = [(-10.55, -23.9), (10.6, -26.9), (10.6, 38.9), (-10.55, 38.9)]

PLACE = dict(name="Hotel Figueroa", at=[-118.264007475, 34.045513648], angle=61.44,
             group="attraction", view=[0, 3, 25, 18.75, 60, -20], detail=60,
             replace=[SITE, [-7.7, 62.9, 8.1, 75.8]])

STONE = ashlar("dfcfb4")
TRIM = "e9dcc4"
CARVED = "bba486"
CREAM = "e4d7c0"
PEACH = "d9a383"
REAR = "ebe3d5"
BLANK = "eee7da"
COPING = "c8a78c"
ROOF = "c9c4ba"
PLANT = metal("a9adae")
IRON = metal("33363a")
FRAME = "35383b"
PANE = glass("4a5962")
WARM = (warm("f1c37d"), warm("e5b57a"), warm("f5d59c"))
RED = washed("a8483f")
TILE = clay("ad5a40")

ROOF_Z, TOP = 46.6, 47.7
COURT_Z = 8.3
SILL, STOREY = 12.2, 3.18


def inset(ring, d):
    out = []
    for i, (x, y) in enumerate(ring):
        (px, py), (nx, ny) = ring[i-1], ring[(i+1) % len(ring)]
        a, b = hypot(x-px, y-py), hypot(nx-x, ny-y)
        u, v = (-(y-py)/a, (x-px)/a), (-(ny-y)/b, (nx-x)/b)
        k = d/(1+u[0]*v[0]+u[1]*v[1])
        out.append((x+(u[0]+v[0])*k, y+(u[1]+v[1])*k))
    return out


def sheet(wall, outline, holes, tint, out=0):
    """A flat wall with true openings."""
    points = outline+[p for h in holes for p in h]
    ends = np.cumsum([len(outline)]+[len(h) for h in holes], dtype=np.uint32)
    cells = earcut.triangulate_float64(np.array(points, dtype=np.float64), ends)
    for i, j, k in cells.reshape(-1, 3):
        wall.model.tri(*[wall.pt(*points[n], out) for n in (i, j, k)], tint)


def opening(s, z, w, top, arched=False, n=8):
    if not arched:
        return [(s-w/2, z), (s+w/2, z), (s+w/2, top), (s-w/2, top)]
    r = w/2
    return [(s-r, z), (s+r, z)]+[(s+r*cos(pi*i/n), top-r+r*sin(pi*i/n)) for i in range(n+1)]


def reveal(wall, ring, depth, tint):
    for (a, z), (b, y) in edges(ring):
        wall.model.quad(wall.pt(a, z), wall.pt(b, y), wall.pt(b, y, -depth),
                        wall.pt(a, z, -depth), tint)


def sash(wall, s, z, w, h, key, trim=None):
    """One guest room. The same few rooms are lit at both scales."""
    on = (key*37+key//7*11+key//13*5) % 19 < 3
    if wall.model.detail:
        wall.panel(s, z-.07, w+.16, h+.14, FRAME, .035)
        wall.panel(s, z, w, h, WARM[key % 3] if on else PANE, .06)
        wall.panel(s, z+h*.49, w, .08, FRAME, .085)
        if trim:
            wall.panel(s, z-.24, w+.34, .17, trim, .09)
    else:
        wall.panel(s, z, w+.08, h+.06, WARM[key % 3] if on else PANE, .06)


def rooms(wall, bays, seed, low=0, w=1.05, h=1.8, trim=None):
    for f in range(low, 11):
        for i, s in enumerate(bays):
            sash(wall, s, SILL+f*STOREY, w, h, seed+f*17+i*5, trim)


def escape(m, wall, s, width, first=0):
    """Iron landings and zigzag flights, with a ladder to the roof."""
    for f in range(first, 11):
        z = SILL-.45+f*STOREY
        wall.box(s, z, width, 1.15, .1, IRON, .62)
        side = 1 if f % 2 else -1
        if f < 10:
            a, b = s-side*width*.31, s+side*width*.31
            if m.detail:
                for out in (.42, .98):
                    m.wire(wall.pt(a, z+.1, out), wall.pt(b, z+STOREY, out), .055, IRON)
            else:
                m.wire(wall.pt(a, z+.1, .7), wall.pt(b, z+STOREY, .7), .09, IRON)
        if m.detail:
            ends = [wall.pt(s-width/2, z, .05), wall.pt(s-width/2, z, 1.18),
                    wall.pt(s+width/2, z, 1.18), wall.pt(s+width/2, z, .05)]
            for dz in (.55, 1.05):
                p = [(x, y, q+dz) for x, y, q in ends]
                for a, b in zip(p, p[1:]):
                    m.wire(a, b, .03, IRON)
            for t in (-.5, -.25, 0, .25, .5):
                m.wire(wall.pt(s+t*width, z, 1.18), wall.pt(s+t*width, z+1.05, 1.18), .025, IRON)
    if m.detail:
        for t in (-.22, .22):
            m.wire(wall.pt(s+t, 43.8, .2), wall.pt(s+t, 48.6, .2), .035, IRON)


def front(m):
    f = m.wall(*TOWER[:2])
    n = 8 if m.detail else 5
    bays, ends = (6.75, 10.55, 14.35), (2.45, 18.9)
    shops = [opening(s, .35, 3.05, 6.05) for s in bays]
    doors = [opening(s, .02, 2.75, 3.7) for s in ends]
    loggia = [opening(s, 7.0, 3.05, 10.35, True, n) for s in bays]
    pairs = [opening(s+t, 7.05, .88, 10.1, True, n) for s in ends for t in (-.57, .57)]
    holes = shops+doors+loggia+pairs
    sheet(f, [(0, 0), (f.length, 0), (f.length, 11.2), (0, 11.2)], holes, STONE)
    for ring, depth in [(r, .45) for r in shops]+[(r, .8) for r in doors]+\
                       [(r, 1.7) for r in loggia]+[(r, .3) for r in pairs]:
        reveal(f, ring, depth, TRIM)
    # Restaurant windows below, three open balconies above.
    for i, s in enumerate(bays):
        f.panel(s, .35, 3.05, 5.7, IRON, -.44)
        for z, h, tint in ((.6, 2.6, warm("e9b571")), (4.25, 1.5, PANE)):
            f.panel(s, z, 2.8, h, tint, -.4)
            if m.detail:
                for t in (-.93, -.47, 0, .47, .93):
                    f.panel(s+t, z, .06, h, IRON, -.36)
                f.panel(s, z+h*.5, 2.8, .06, IRON, -.35)
        a, b = s-1.55, s+1.55
        m.quad(f.pt(a, 3.25, 1.05), f.pt(b, 3.25, 1.05), f.pt(b, 4.35, .04), f.pt(a, 4.35, .04), "343a42")
        m.quad(f.pt(a, 3.02, 1.05), f.pt(b, 3.02, 1.05), f.pt(b, 3.25, 1.05), f.pt(a, 3.25, 1.05), "2b3037")
        for e in (a, b):
            m.tri(f.pt(e, 3.25, 1.05), f.pt(e, 4.35, .04), f.pt(e, 3.25, .04), "343a42")
        f.box(s, 6.08, 3.3, .34, .5, IRON, .15)
        f.panel(s, 7.0, 3.05, 3.35, "ddcbb0", -1.69)
        f.arch(s, 7.0, 1.25, 2.75, FRAME, -1.64, n)
        f.arch(s, 7.1, .98, 2.5, warm("e8bd80") if i != 1 else PANE, -1.6, n)
        m.light(*f.xy(s, -.7), 9.0, 3.3, "ffcf8c")
        for dz in (.45, 1.0):
            m.wire(f.pt(a, 7.0+dz, .04), f.pt(b, 7.0+dz, .04), .035, IRON)
        if m.detail:
            for k in range(11):
                t = a+.05+k*.3
                m.wire(f.pt(t, 7, .04), f.pt(t, 8, .04), .02, IRON)
            f.panel(s, 7.1, .07, 2.45, FRAME, -1.56)
            for z in (7.85, 8.65):
                f.panel(s, z, .98, .06, FRAME, -1.55)
            # Beaded ring around each arch.
            for k in range(12):
                p, q = pi*k/12, pi*(k+1)/12
                m.quad(*[f.pt(s+r*cos(t), 8.825+r*sin(t), .05) for r, t in
                         ((1.72, p), (1.87, p), (1.87, q), (1.72, q))], CARVED)
    for s in (4.85, 8.65, 12.45, 16.25):
        f.box(s, .02, .62, .3, 6.6, TRIM, .12)
        f.box(s, 6.62, .74, .4, 1.55, CARVED, .14)
        if m.detail:
            for t in (-.18, 0, .18):
                f.panel(s+t, .7, .08, 5.6, CARVED, .285)
            f.box(s, 8.17, .84, .5, .14, TRIM, .16)
    for s in ends:
        f.panel(s, .02, 2.75, 3.68, IRON, -.79)
        f.panel(s, .3, 1.1, 2.3, warm("f0bd78"), -.75)
        f.panel(s, 2.8, 2.45, .7, warm("e2ad68"), -.75)
        f.box(s, 3.8, 3.75, 1.55, .28, IRON, .78)
        for t in (-1.6, 1.6):
            m.wire(f.pt(s+t, 4.08, 1.4), f.pt(s+t*.9, 5.5, .05), .035, IRON)
        # Shallow gabled panel, with plain moulding in place of its relief.
        for w, h, tint, out in ((3.0, 1.12, TRIM, .1), (2.45, .8, CARVED, .14)):
            sheet(f, [(s-w/2, 4.2), (s+w/2, 4.2), (s+w/2, 4.2+h*.42), (s, 4.2+h),
                      (s-w/2, 4.2+h*.42)], [], tint, out)
        m.light(*f.xy(s, .5), 1.9, 2.6, "ffc987")
        for t in (-.57, .57):
            f.panel(s+t, 7.05, .88, 3.05, PANE if t < 0 else warm("dba968"), -.29)
            if m.detail:
                f.panel(s+t, 7.05, .06, 3.0, FRAME, -.26)
                f.panel(s+t, 8.5, .88, .07, FRAME, -.25)
        f.box(s, 6.85, 3.3, .9, .1, IRON, .47)
        for dz in (.45, 1.0):
            m.wire(f.pt(s-1.65, 6.95+dz, .9), f.pt(s+1.65, 6.95+dz, .9), .035, IRON)
        if m.detail:
            for k in range(12):
                m.wire(f.pt(s-1.65+k*.3, 6.95, .9), f.pt(s-1.65+k*.3, 7.95, .9), .02, IRON)
    # Horizontal bands divide the carved base from the plain hotel floors.
    f.box(f.length/2, 11.2, f.length+.12, .3, .62, CARVED, .07)
    f.box(f.length/2, 14.35, f.length+.2, .42, .58, CARVED, .1)
    f.box(f.length/2, 14.93, f.length+.34, .62, .2, TRIM, .14)
    f.box(f.length/2, 45.95, f.length+.14, .34, 1.35, CARVED, .08)
    f.box(f.length/2, 47.3, f.length+.34, .72, .44, TRIM, .2)
    if m.detail:
        for z, h, step in ((11.31, .4, .66), (14.45, .38, .5), (46.12, .95, .72)):
            for k in range(int(f.length/step)):
                s = (k+.5)*f.length/int(f.length/step)
                sheet(f, [(s-step*.36, z+h/2), (s, z), (s+step*.36, z+h/2), (s, z+h)], [], TRIM, .275)
    windows = [1.9, 3.8, 5.75, 7.65, 9.55, 11.4, 13.3, 15.2, 17.0, 19.4]
    rooms(f, windows, 3, w=.95, trim=CARVED)
    escape(m, f, 2.85, 3.7)


def tower(m):
    faces = [STONE, PEACH, REAR, PEACH, CREAM, CREAM, CREAM, PEACH, CREAM, CREAM, CREAM, PEACH]
    for i, ((a, b), tint) in enumerate(zip(edges(TOWER), faces)):
        z = 11.2 if i == 0 else COURT_Z if i in (4, 5, 6, 8, 9, 10) else 0
        m.quad((*a, z), (*b, z), (*b, TOP), (*a, TOP), tint)
    inner = inset(TOWER, .32)
    for (a, b), (c, d) in zip(edges(TOWER), edges(inner)):
        m.quad((*a, TOP), (*b, TOP), (*d, TOP), (*c, TOP), COPING)
        m.quad((*d, ROOF_Z), (*c, ROOF_Z), (*c, TOP), (*d, TOP), CREAM)
    m.cap(inner, ROOF_Z, ROOF)
    front(m)

    # Long north wall: two slim window columns between blank painted fields.
    side = m.wall(TOWER[1], TOWER[2])
    for s, w, z, h in ((14.3, 18.5, 15.0, 29.5), (35.7, 13.2, 15.0, 29.5)):
        side.panel(s, z, w, h, BLANK, .04)
    rooms(side, (25.8, 27.6, 45.0), 41)

    # The three broad court ends are blank, with a masonry border.
    for i in (3, 7, 11):
        end = m.wall(TOWER[i], TOWER[(i+1) % 12])
        end.panel(end.length/2, 9.5, end.length-2.0, 36.6, BLANK, .04)

    for i in (4, 6, 8, 10):
        rooms(m.wall(TOWER[i], TOWER[i+1]), (1.55, 3.85, 6.3, 8.9, 11.2, 13.3), 60+i*13, w=.95)
    for i in (5, 9):
        rooms(m.wall(TOWER[i], TOWER[i+1]), (1.75, 3.95), 170+i*7, w=1.1)
    # A low roof fills each court. The one near the street has a long skylight.
    for lo, hi in ((6.9, 12.6), (-11.3, -5.6)):
        m.quad((-10.55, lo, COURT_Z), (4.1, lo, COURT_Z), (4.1, hi, COURT_Z), (-10.55, hi, COURT_Z), ROOF)
        m.quad((-10.55, hi, 0), (-10.55, lo, 0), (-10.55, lo, COURT_Z), (-10.55, hi, COURT_Z), PEACH)
    m.box(-3.2, -8.45, COURT_Z, 8.4, 2.6, .45, IRON, top=glass("748b91"), bottom=False)
    if m.detail:
        for x in range(-6, 1, 2):
            m.box(x+.0, -8.45, COURT_Z+.46, .1, 2.6, .06, IRON, bottom=False)


def rear(m):
    wall = m.wall(TOWER[2], TOWER[3])
    bays = (2.2, 6.95, 9.05, 12.2, 15.25, 19.15)
    rooms(wall, bays, 91, trim="d8cfbf")
    for i, s in enumerate((2.2, 5.6, 7.1, 9.2, 15.25, 17.7, 19.3)):
        sash(wall, s, 8.45, 1.1, 1.8, 95+i*4)
    wall.box(10.55, 7.0, .85, .7, 42.0, REAR, .3)
    escape(m, wall, 13.7, 2.3)
    # Rear wing and roof terrace, then the tiled veranda facing the pool.
    m.prism([(-10.55, 26.9), (10.6, 26.9), (10.6, 35.7), (-10.55, 35.7)], 0, 7.0, REAR, "c6b7a2")
    for a, b in (((10.6, 27), (10.6, 35.7)), ((10.6, 35.7), (-10.55, 35.7)), ((-10.55, 35.7), (-10.55, 27))):
        for dz in (.5, 1.0):
            m.wire((*a, 7+dz), (*b, 7+dz), .035, IRON)
        if m.detail:
            k = int(hypot(a[0]-b[0], a[1]-b[1])/1.5)
            for j in range(k+1):
                x, y = (p+(q-p)*j/k for p, q in zip(a, b))
                m.wire((x, y, 7), (x, y, 8), .03, IRON)
    back, lip = 5.55, 4.25
    m.quad((10.6, 38.95, lip), (-10.55, 38.95, lip), (-10.55, 35.7, back), (10.6, 35.7, back), TILE)
    m.box(.02, 38.86, lip-.3, 21.15, .22, .28, "5a4638")
    for x in (-10.3, 10.35):
        m.box(x, 37.3, 0, .5, 3.2, lip-.2, REAR)
    face = m.wall((10.6, 35.7), (-10.55, 35.7))
    for i in range(6):
        s = 2.0+i*3.43
        face.arch(s, .1, 2.35, 3.55, FRAME, .05, 8 if m.detail else 4)
        face.arch(s, .1, 2.1, 3.4, warm("f1bd74") if i in (1, 2, 4) else PANE, .09, 8 if m.detail else 4)
        if m.detail:
            face.panel(s, .1, .09, 3.3, FRAME, .13)
    for x in (-6.4, -2.1, 2.1, 6.4):
        m.box(x, 38.75, 0, .3, .3, lip-.2, "5a4638")
    m.box(6.5, 36.4, 4.9, 1.05, .95, 2.35, REAR)
    m.box(6.5, 36.4, 7.25, 1.25, 1.15, .18, TILE)
    for x in (-5.5, 0, 5.5):
        m.light(x, 39.0, 3.0, 5.5, "ffc27a")


def crown(m):
    # Lift bulkhead and two staggered runs of blank sign panels.
    m.prism([(4.1, -14.6), (10.6, -14.6), (10.6, 6.5), (4.1, 6.5)], ROOF_Z, 51.45, PEACH, ROOF)
    for x, y, w, d in ((4.25, -4.05, .3, 21.1), (10.45, -4.05, .3, 21.1),
                       (7.35, -14.45, 6.5, .3), (7.35, 6.35, 6.5, .3)):
        m.box(x, y, 51.45, w, d, .55, PEACH, top=COPING, bottom=False)
    for count, start, end, z, h in ((8, -14.5, 5.6, 53.35, 2.6), (5, -9.65, -.7, 56.65, 2.1)):
        pitch = (end-start)/count
        for i in range(count):
            y = start+pitch*(i+.5)
            for x in (6.0, 7.5):
                m.box(x, y, z, .28, pitch-.38, h, RED, bottom=False)
                if m.detail:
                    out = -.17 if x < 7 else .17
                    for q in (z+.12, z+h-.2):
                        m.box(x+out, y, q, .06, pitch-.5, .09, "e8dccb")
            m.wire((6.0, y, 51.5), (6.0, y, z+h), .07, IRON)
            m.wire((7.5, y, 51.5), (7.5, y, z+h), .07, IRON)
            if m.detail:
                m.wire((6.0, y, 51.5), (7.5, y, z), .045, IRON)
                m.wire((6.0, y, z), (7.5, y, z), .045, IRON)
        for x in (6.0, 7.5):
            m.wire((x, start, z-.1), (x, end, z-.1), .07, IRON)
    for x in (4.65, 9.35):
        m.wire((x, -14, 53.1), (x, 5.5, 53.1), .05, IRON)
        for y in (-14, -7.5, -1, 5.5):
            m.wire((x, y, 51.5), (x, y, 53.1), .05, IRON)
    m.light(6.75, -4.5, 55.5, 8, "ff8a6e")

    # Cooling plant sits in one low group on each prong.
    m.box(8.55, 20.6, ROOF_Z, 4.0, 5.1, 3.75, CREAM, top=ROOF, bottom=False)
    for x, y, w, d, h in ((-1.0, 20.7, 9.0, 4.2, 1.5), (0, 21.6, 3.2, 1.8, 2.7),
                          (-1.6, 2.2, 10.0, 5.0, 1.4), (-.4, .8, 2.6, 3.6, 2.8),
                          (-1.3, -19.2, 8.4, 2.6, .9), (-1.4, -16.9, 5.6, 1.9, 2.45)):
        m.box(x, y, ROOF_Z, w, d, h, PLANT, bottom=False)
    if m.detail:
        for y, z in ((3.9, 48.0), (-19.2, 47.5), (19.6, 48.1)):
            for x in (-4.6, -2.8, 2.0):
                m.column(x, y, z, .55, .28, IRON, 8, cap="6b7073")
        for y in (15.4, -1.8, -13.2):
            m.box(-8.5, y, ROOF_Z, 1.0, 1.0, .8, PLANT, bottom=False)
    # Flagpole over the street front.
    m.column(8.6, -25.3, ROOF_Z, .085, 9.0, metal("d8d8d2"), 6, .045)
    m.column(8.6, -25.3, 55.6, .13, .16, metal("cdb478"), 6)


def terrace(m):
    m.quad((-10.55, 38.95, .04), (10.6, 38.95, .04), (10.6, 62.8, .04), (-10.55, 62.8, .04), pavers("c6a88d"))
    rim = [(-2.2, 42.5), (1.7, 42.5), (3.3, 51.2), (2.4, 55.4), (-2.3, 55.4), (-2.9, 51.2)]
    m.cap(rim, .08, "d9c8ae")
    m.cap(inset(rim, .35), .12, water("3fa9c4"))
    m.light(.2, 48.5, .5, 7, "72d4e8")
    m.box(10.4, 50.9, 0, .4, 23.9, 2.75, REAR, top=TILE, bottom=False)
    m.box(-10.35, 50.9, 0, .4, 23.9, 2.3, REAR, top=TILE, bottom=False)
    for x, y, h, kind in ((-7.2, 52.0, 8.2, ""), (-8.6, 59.0, 4.4, ""), (8.0, 58.6, 4.9, ""),
                          (8.6, 43.2, 3.6, "palm"), (-8.4, 43.6, 3.8, "palm")):
        m.tree(x, y, 0, h, kind)
    for x in (-5.9, 6.4):
        for y in (45.5, 49.0, 52.5):
            m.box(x, y, .05, 1.9, .65, .42, "eee6d8")
            if m.detail:
                m.column(x, y+1.5, .05, .04, 2.35, IRON, 5)
                m.column(x, y+1.5, 2.1, 1.3, .5, "eadfca", 8, .04)
    # Pool house: a low flat room, open beams above it and a tiled shed roof.
    m.box(.2, 66.95, 0, 15.6, 8.1, 2.85, REAR, top=ROOF, bottom=False)
    m.box(.2, 73.3, 0, 15.6, 5.0, 6.65, REAR, top=False, bottom=False)
    e = [(-7.75, 70.9), (8.15, 70.9), (8.15, 75.8), (-7.75, 75.8)]
    m.quad((*e[0], 6.65), (*e[1], 6.65), (*e[2], 7.85), (*e[3], 7.85), TILE)
    m.quad((*e[2], 6.65), (*e[3], 6.65), (*e[3], 7.85), (*e[2], 7.85), REAR)
    for i, j in ((1, 2), (3, 0)):
        a, b = e[i], e[j]
        high = b if i == 1 else a
        m.tri((*a, 6.65), (*b, 6.65), (*high, 7.85), REAR)
    for i in range(9):
        x = -7.4+i*1.9
        m.box(x, 66.9, 5.45, .13, 8.0, .2, IRON, bottom=m.detail)
    for x in (-7.4, 7.8):
        m.box(x, 63.1, 2.85, .16, .16, 2.6, IRON)
    m.box(.2, 63.1, 5.3, 15.4, .16, .16, IRON)
    house = m.wall((-7.6, 62.9), (8.0, 62.9))
    for i in range(5):
        house.panel(1.8+i*3, .1, 2.2, 2.3, warm("efbb73") if i in (1, 3) else PANE, .05)
        if m.detail:
            house.panel(1.8+i*3, .1, .08, 2.3, FRAME, .09)


def build(m):
    tower(m)
    rear(m)
    crown(m)
    terrace(m)
