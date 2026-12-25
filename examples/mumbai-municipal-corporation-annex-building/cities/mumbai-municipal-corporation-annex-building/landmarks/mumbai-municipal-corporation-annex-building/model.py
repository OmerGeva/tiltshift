"""The arcaded municipal annexe on Mahapalika Marg, Mumbai. Front on negative Y."""
from zlib import crc32

from art import ashlar, circle, glass, metal, warm

# Plan simplified from one machine-inferred footprint. See source.json.
OUTLINE = [(-33.1, -13.4), (31.85, -13.4), (31.85, 13), (8.3, 13),
           (8.3, 4.6), (-3.3, 4.6), (-3.3, 13.3), (-33.1, 13.3)]
INNER = [(-32.7, -13), (31.45, -13), (31.45, 12.6), (8.7, 12.6),
         (8.7, 4.2), (-3.7, 4.2), (-3.7, 12.9), (-32.7, 12.9)]
PORCH = (-19.6, 13.2, 5.4)  # centre, width, projection

PLACE = dict(name="Municipal Corporation Annex Building", at=[72.8336469, 18.9410233],
             group="attraction", angle=-35.02, view=[0, -2, 13, 19.0, 57, 60], detail=88,
             replace=[OUTLINE],
             lot=dict(surface="plaza", ground=[
                 (-34.1, -14.4), (-27.2, -14.4), (-27.2, -19.8), (-12, -19.8), (-12, -14.4),
                 (32.2, -14.4), (32.2, 14.3), (-34.1, 14.3)]))

BUFF, WEATHERED = ashlar("cdb18a"), ashlar("b8a487")
TRIM, SOOT, SHADE = "dcc7a3", "8d7f6b", "94805f"
PANE, LIT = glass("53626a"), warm("6f7474")
ROOF, SLAB, SHED = "9c968a", "bdb6a8", "c9c5b8"
DARK = metal("4a4c4b")

FLOORS = [.5, 4.9, 8.7, 12.5, 16.3, 20.1, 23.9]
DECK, TOP = 28.15, 29.4
CELL, GROUP, FIRST = 1.42, 7.65, 4.6


def lancet(face, s, z, w, h, tint, out, fine):
    """A pointed pane. The arch takes the upper third."""
    spring, a = z+h*.66, w/2
    m = face.model
    face.panel(s, z, w, h*.66, tint, out)
    left, right = face.pt(s-a, spring, out), face.pt(s+a, spring, out)
    tip = face.pt(s, z+h, out)
    if fine:
        l2, r2 = face.pt(s-a*.66, z+h*.87, out), face.pt(s+a*.66, z+h*.87, out)
        m.quad(left, right, r2, l2, tint)
        m.tri(l2, r2, tip, tint)
    else:
        m.tri(left, right, tip, tint)


def spandrel(face, s, z, w, h, cell, top, tint, out, back):
    """Stone around one pointed opening, with the depth of its arch."""
    m, a = face.model, w/2
    spring, shoulder, tip = z+h*.66, z+h*.87, z+h
    p = lambda u, q, d=out: face.pt(s+u, q, d)
    for k in (-1, 1):
        def tri(a0, b0, c0):
            m.tri(*((a0, b0, c0) if k < 0 else (a0, c0, b0)), tint)
        corner = p(k*cell/2, top)
        tri(corner, p(k*cell/2, spring), p(k*a, spring))
        tri(corner, p(k*a, spring), p(k*a*.66, shoulder))
        tri(corner, p(k*a*.66, shoulder), p(0, tip))
        tri(corner, p(0, tip), p(0, top))
        for (u, q), (v, r) in (((k*a, spring), (k*a*.66, shoulder)), ((k*a*.66, shoulder), (0, tip))):
            ring = [p(u, q), p(u, q, back), p(v, r, back), p(v, r)]
            m.quad(*(ring if k < 0 else ring[::-1]), SHADE)


def occupied(wall, i, f):
    """The same sparse rooms at every distance. Two or three panes share a room."""
    room = i//2 if wall == 1 else i
    return crc32(f"{wall}/{room}/{f}".encode()) % 100 < (17 if wall == 1 else 13)


def front(m, face):
    bays = [(FIRST/2, 1)]+[(FIRST+GROUP*(g+.5), 5) for g in range(7)]+[(61.55, 3)]
    for f, z in enumerate(FLOORS):
        ceiling = FLOORS[f+1] if f < 6 else 27.7
        stone = BUFF if f < 4 else WEATHERED
        sill, width, high = z+1, .98, 2.24 if f else 2.6
        n = 0
        for centre, count in bays:
            porch = f == 0 and abs(centre-33.1-PORCH[0]) < PORCH[1]/2
            for j in range(count):
                s = centre+(j-(count-1)/2)*CELL
                tint = LIT if occupied(1, n, f) else PANE
                n += 1
                if porch:
                    continue
                lancet(face, s, sill, width, high, tint, .04, m.detail)
                if not m.detail:
                    continue
                if count == 5 and (f < 4 or f == 6):
                    # The top storey has the deepest hood, carried on small corbels.
                    deep = .46 if f == 6 else .25
                    spandrel(face, s, sill, width, high, CELL, ceiling-.18, stone, deep, .04)
                    for k in (-1, 1) if j == 0 else (1,):
                        u = s+k*CELL/2
                        if f == 6:
                            face.box(u, sill+.95, .24, .42, .55, SOOT, .21)
                        else:
                            face.box(u, sill, .2, .2, high*.66, TRIM, .12)
                else:
                    face.panel(s, sill+high, .16, .2, TRIM, .06)
                    for k in (-1, 1):
                        face.panel(s+k*.57, sill, .13, high*.7, TRIM, .06)
                face.box(s, sill-.18, 1.12, .24, .16, TRIM, .12)
    # Piers mark every group and rise through the string courses.
    for g in range(8):
        s = FIRST+GROUP*g
        face.box(s, 0, .62, .42, 8.7, BUFF, .2)
        face.box(s, 8.7, .46, .3, 7.6, BUFF, .15)
        face.box(s, 16.3, .4, .24, 11.2, WEATHERED, .12)
    for z in FLOORS[1:]:
        face.box(face.length/2, z-.14, face.length, .34, .26, TRIM if z < 17 else SOOT, .16)
    face.box(FIRST+GROUP*3.5, 27.5, GROUP*7+.5, .52, 1.12, WEATHERED, .25)
    face.box(face.length/2, TOP-.3, face.length+.3, .5, .3, SOOT, .1)


def plain(m, wall, face, count):
    """Regular single windows. Only the headquarters end is seen in photographs."""
    for f, z in enumerate(FLOORS):
        for i in range(count):
            s = face.length*(i+.5)/count
            lancet(face, s, z+1, 1.02, 2.2, LIT if occupied(wall, i, f) else PANE, .05, m.detail)
            if m.detail:
                face.panel(s, z+.82, 1.24, .16, TRIM, .08)
        if m.detail and f:
            face.panel(face.length/2, z-.12, face.length, .2, TRIM if f < 5 else SOOT, .07)


def porch(m):
    x, w, d = PORCH
    y = -13.4-d/2
    m.box(x, y, 0, w, d, 4.55, BUFF, bottom=False)
    m.box(x, y-.12, 4.45, w+.45, d+.24, .32, TRIM)
    ring = [(x-w/2, -13.4-d), (x+w/2, -13.4-d), (x+w/2, -13.4), (x-w/2, -13.4)]
    street, east, _, west = m.walls(ring)
    void = glass("2c2925")
    for face, count, wide in ((street, 3, 2.75), (east, 1, 3.3), (west, 1, 3.3)):
        for i in range(count):
            s = face.length*(i+.5)/count
            if m.detail:
                lancet(face, s, .12, wide+.5, 4.05, TRIM, .05, True)
            lancet(face, s, .12, wide, 3.75, void, .09, m.detail)
        # Balustrade
        face.box(face.length/2, 5.6, face.length, .3, .18, TRIM, -.15)
        n = round(face.length/.55)
        for i in range(n+1) if m.detail else (0, n//2, n):
            face.box(face.length*i/n, 4.77, .5 if i in (0, n) else .16, .2, .83, TRIM, -.15)
    m.light(x, -13.8-d, 3, 7, "ffc884")


def rooftop(m):
    m.cap(OUTLINE, TOP, SLAB, holes=[INNER[::-1]])
    m.sides(INNER[::-1], DECK, INNER[::-1], TOP, WEATHERED)
    m.cap(INNER, DECK, ROOF)
    # Pavilion at the northwest end, with a thin oversailing slab.
    m.box(-26.4, -6.6, DECK, 9, 7.2, 3, SHED, bottom=False)
    m.box(-26.4, -6.6, DECK+3, 10.3, 8.3, .32, SLAB)
    pavilion = m.wall((-30.9, -10.2), (-21.9, -10.2))
    for s in (3, 4.5, 6):
        lancet(pavilion, s, DECK+1.35, .85, 1.4, PANE, .05, m.detail)
    # Office shed under a low pitched roof, then a flat extension.
    m.box(9.4, -5.8, DECK, 15, 7, 2.75, SHED, top=False, bottom=False)
    x0, x1, y0, y1, e = 1.5, 17.3, -9.8, -1.8, DECK+2.75
    tin = metal("8b8d88")
    m.quad((x0, y0, e), (x1, y0, e), (x1, -5.8, e+1.05), (x0, -5.8, e+1.05), tin)
    m.quad((x1, y1, e), (x0, y1, e), (x0, -5.8, e+1.05), (x1, -5.8, e+1.05), tin)
    m.tri((x1, y0, e), (x1, y1, e), (x1, -5.8, e+1.05), SHED)
    m.tri((x0, y1, e), (x0, y0, e), (x0, -5.8, e+1.05), SHED)
    shed = m.wall((1.9, -9.3), (16.9, -9.3))
    for i in range(5):
        shed.panel(1.7+i*2.9, DECK+1.45, 1, .7, LIT if i == 3 else PANE, .05)
    m.box(23.6, -5.8, DECK, 12.4, 6.6, 2.15, SHED, bottom=False)
    m.box(23.6, -5.8, DECK+2.15, 13.2, 7.4, .24, SLAB)
    # Water tanks and plant.
    m.column(-4.1, -9.1, DECK, 1.45, 1.95, "ddd6c4", 14 if m.detail else 8)
    m.column(-4.1, -9.1, DECK+1.95, 1.45, .5, "ddd6c4", 14 if m.detail else 8, .4)
    for x, y, r in ((-17.4, -9.4, 1.05), (-14.6, -9.2, 1.05), (-7.4, -9.5, .85), (24.5, 6.8, 1.1), (21.5, 6.8, 1.1)):
        m.column(x, y, DECK, r, 1.75, "343a3c", 12 if m.detail else 6)
    for x, y in ((-12, -10), (-9.8, -10), (-19.2, -4), (-12.4, 1.8), (-9.4, 1.8), (13.6, 8.7)):
        m.box(x, y, DECK, 1.5, 1.1, 1.25, "d5d6d1", bottom=False)
    m.box(-19, 8.4, DECK, 6.6, 5.4, 2.6, SHED, top=SLAB, bottom=False)
    # Slender aerials. The lattice one stands on the pavilion.
    base = DECK+3.3
    legs = [(x, y, base) for x, y in circle(-24.7, -7.6, .75, 3)]
    head = (-24.7, -7.6, base+7.4)
    for i, leg in enumerate(legs):
        m.wire(leg, head, .055, DARK)
        if m.detail:
            nxt = legs[(i+1) % 3]
            for t in (.18, .36, .54, .72):
                a, b = ([p+(q-p)*t for p, q in zip(v, head)] for v in (leg, nxt))
                m.wire(tuple(a), tuple(b), .035, DARK)
    for x, y, z, h in ((-28.8, -7, base, 6.4), (18.2, -3, DECK, 6.1)):
        m.wire((x, y, z), (x, y, z+h), .05, DARK)


def build(m):
    # One continuous wall in two tones, split at the fourth floor course.
    m.prism(OUTLINE, 0, 16.3, BUFF, cap=False)
    m.prism(OUTLINE, 16.3, TOP, WEATHERED, cap=False)
    faces = m.walls(OUTLINE)
    front(m, faces[0])
    for wall, count in ((1, 5), (2, 7), (3, 2), (4, 4), (5, 2), (6, 9), (7, 6)):
        plain(m, wall+1, faces[wall], count)
    porch(m)
    rooftop(m)
