"""Day 1, the office tower beside the Spheres at 2121 7th Avenue, Seattle.

Local -Y faces 7th Avenue, +X faces the Spheres and -X faces Blanchard Street.
"""
from art import clear_glass, glass, metal, rectangle, warm, washed, window


# Slab outlines as west, south, east, north. Heights are above mean grade.
PODIUM = (-24.3, -35.4, 23.2, 35.5)
MAIN = (-14.9, -30.8, 13.35, 35.2)
NORTHWEST = (-22.5, -10.4, -14.9, 30.6)
SOUTHEAST = (13.35, -35.5, 21.15, 31.0)
CORNER = (-4.05, -35.5, 13.35, -30.8)
OUTER = (21.15, -25.5, 24.55, 25.4)
DECK, SOFFIT, FLOOR = 15.4, 21.4, 4.0

PLACE = dict(name="Amazon Day 1", at=[-122.340109, 47.616043], angle=-41.3,
             group="attraction", view=[0, 0, 76, 17.3, 58, 12], detail=90,
             replace=[[-24.4, -35.6, 24.6, 35.6]],
             lot=dict(ground=[-25.5, -36.6, 25.7, 36.6], surface="plaza"))

NAVY = glass("3a5269")
SLATE = glass("486177")
PALE = glass("9db4c0")
BLACK = glass("202b36")
SHOP = glass("33444f")
DASH = washed("c3d3da")
FIN = metal("dce6ea")
BLUE = metal("4c72d6")
JOINT = metal("5b7084")
FRAME = metal("2b333b")
ROOF = "d5d6d2"
DECKING = "b9bbb6"
PLANT = metal("c4c9ca")
WOOD = ("d98f3c", "c47a35", "e3a650", "b56d38")
ROOMS = ("8d8873", "7f8580", "938b75")


def noise(*key):
    """A repeatable value from 0 to 1 for a floor, bay and facade."""
    n = 2166136261
    for k in key:
        n = ((n ^ (int(k)+977)) * 16777619) & 0xffffffff
        n ^= n >> 13
    return (n % 10007)/10007


def ring(r):
    w, s, e, n = r
    return [(w, s), (e, s), (e, n), (w, n)]


def tray(m, r, top, roof, tint, skip=()):
    """Roof set down behind the raised curtain wall."""
    w, s, e, n = r
    t = .4
    inner = (w+t, s+t, e-t, n-t)
    m.cap(ring(r), top, FRAME, holes=[ring(inner)[::-1]])
    m.sides(ring(inner)[::-1], roof, ring(inner)[::-1], top, PLANT)
    m.cap(ring(inner), roof, tint)


def covered(a, b, z):
    """True where the outermost slab stands in front of the one behind."""
    return z < 95 and a > 9.5 and b < 61.5


def rooms(m, wall, seed, z0, z1, chance, start=0, end=None, hidden=None):
    """The same lit bays at both levels of detail."""
    end = wall.length if end is None else end
    n = int((end-start)/3)
    pitch = (end-start)/n
    for f in range(int((z1-z0)/FLOOR)):
        busy = .4+1.3*noise(seed, f, 71)
        for i in range(n):
            s = start+i*pitch
            if noise(seed, f, i, 5) < chance*busy and not (hidden and hidden(s, s+pitch, z0+f*FLOOR)):
                wall.panel(start+(i+.5)*pitch, z0+f*FLOOR+.95, 2.3, 2.3,
                           window(ROOMS[(f+i) % 3]), .06)


def dashes(m, wall, seed, z0, z1, hidden=None):
    """Broken white lines that give the lower slabs their horizontal weave."""
    unit = 1.5
    n = int(wall.length/unit)
    unit = wall.length/n
    rows = (.55, 3.45) if m.detail else (.55,)
    keep = .58 if m.detail else .42
    for f in range(int((z1-z0)/FLOOR)):
        for k, dz in enumerate(rows):
            i = int(3*noise(seed, f, k, 1))
            while i < n-1:
                length = min(n-i, 2+int(5*noise(seed, f, k, i, 2)))
                if noise(seed, f, k, i, 3) < (keep if k == 0 else .4) and not (
                        hidden and hidden(i*unit, (i+length)*unit, z0+f*FLOOR)):
                    h = .2 if m.detail else .3
                    wall.panel((i+length/2)*unit, z0+f*FLOOR+dz, length*unit, h, DASH, .1)
                i += length + (0 if m.detail else 3)


def grid(m, wall, seed, z0, z1, start=0, end=None):
    """Close-up curtain wall: joints, tonal panes and small opening lights."""
    if not m.detail:
        return
    end = wall.length if end is None else end
    n = max(1, round((end-start)/3))
    pitch = (end-start)/n
    for i in range(1, n):
        wall.panel(start+i*pitch, z0, .09, z1-z0-.4, JOINT, .045)
    for f in range(int((z1-z0)/FLOOR)):
        z = z0+f*FLOOR
        wall.panel((start+end)/2, z, end-start, .13, JOINT, .045)
        for i in range(n):
            if noise(seed, f, i, 21) < .2:
                wall.panel(start+(i+.5)*pitch, z+.13, pitch, FLOOR-.13, SLATE, .025)
            if (i+f) % 3 == 0:
                wall.panel(start+(i+.18)*pitch, z+1.1, .5, 1.7, BLACK, .055)


def ticks(m, wall, seed, z0, z1, start, end, tint):
    """Short upright fins on the exposed parts of the tallest slab."""
    step = 1.5 if m.detail else 5.5
    n = int((end-start)/step)
    for f in range(int((z1-z0)/FLOOR)):
        for i in range(n):
            if noise(seed, f, i, 9) < (.42 if m.detail else .2):
                h = 1.6+1.8*int(2*noise(seed, f, i, 4))
                wall.panel(start+(i+.5)*(end-start)/n, z0+f*FLOOR+.3, .2 if m.detail else .34,
                           h, tint, .12)


def slab(m, r, z, top, seed, faces, roof):
    """A dark glass volume. Only its exposed faces carry ornament."""
    m.sides(ring(r), z, ring(r), top, NAVY)
    tray(m, r, top, roof, ROOF)
    for j in faces:
        wall = m.walls(ring(r))[j]
        rooms(m, wall, seed+j, DECK, top-FLOOR, .1)
        dashes(m, wall, seed+j, DECK, top)
        grid(m, wall, seed+j, DECK, top)


def end_wall(m, wall, seed, z, top, start=0, end=None):
    """Full-height light and dark ribs on the narrow ends."""
    end = wall.length if end is None else end
    n = max(2, round((end-start)/3.5))
    pitch = (end-start)/n
    for i in range(n):
        s = start+(i+.5)*pitch
        wall.panel(s, z+.2, pitch*.52, top-z-.6, PALE, .04)
        if m.detail:
            for t in (-.3, .3):
                wall.panel(s+t*pitch, z+.2, .16, top-z-.6, FRAME, .1)
    for f in range(int((DECK+144-z)/FLOOR)):
        for i in range(n):
            if noise(seed, f, i, 6) < .1:
                wall.panel(start+(i+.5)*pitch, z+f*FLOOR+.95, pitch*.5, 2.3,
                           window(ROOMS[(f+i) % 3]), .07)


def tower(m):
    # Recessed storeys leave the tallest slab hanging over the terraces.
    m.box(-.9, 0, DECK-.6, 25, 56, SOFFIT-DECK+.6, BLACK, top=False, bottom=False)
    m.sides(ring(MAIN), SOFFIT, ring(MAIN), 159.9, NAVY)
    m.cap(ring(MAIN)[::-1], SOFFIT, FRAME)
    tray(m, MAIN, 159.9, 150.7, ROOF)
    south, east, north, west = m.walls(ring(MAIN))
    end_wall(m, north, 41, SOFFIT, 159.9)
    end_wall(m, south, 44, SOFFIT, 159.9, 0, 10.7)
    end_wall(m, south, 43, 139.4, 159.9, 10.7)
    # Clear band above the lower slabs, then the open strips beside them.
    ticks(m, east, 51, 139.4, 159.4, 0, east.length, FIN)
    ticks(m, west, 53, 119.4, 159.4, 0, west.length, FIN)
    ticks(m, west, 55, SOFFIT, 119.4, 45.7, west.length, BLUE)
    ticks(m, west, 57, SOFFIT, 119.4, 0, 4.5, BLUE)
    rooms(m, west, 61, 119.4, 147.4, .1)
    rooms(m, west, 63, SOFFIT, 119.4, .11, 45.7)
    rooms(m, east, 65, 139.4, 147.4, .1)
    grid(m, east, 71, 139.4, 159.9)
    grid(m, west, 73, 119.9, 159.9)
    grid(m, west, 75, SOFFIT, 119.9, 45.7)

    slab(m, NORTHWEST, 4.6, 119.9, 10, (0, 2, 3), 118.3)
    slab(m, OUTER, 4.6, 99.8, 30, (0, 1, 2), 98.4)
    # The next slab turns the 7th Avenue corner in one continuous outline.
    w, s, e, n = SOUTHEAST
    bend = [(CORNER[0], s), (e, s), (e, n), (w, n), (w, CORNER[3]), (CORNER[0], CORNER[3])]
    m.sides(bend, 4.6, bend, 139.4, NAVY)
    m.cap(bend, 138.4, ROOF)
    for a, b in ((0, 1), (1, 2), (2, 3), (5, 0)):
        wall = m.wall(bend[a], bend[b])
        m.box(*wall.xy(wall.length/2, -.2), 138.4, wall.length, .4, 1.0, FRAME, wall.angle)
        rooms(m, wall, 20+a, DECK, 135.4, .1, hidden=covered if a == 1 else None)
        dashes(m, wall, 20+a, DECK, 139.4, covered if a == 1 else None)
        # The outermost slab hides the middle of the face toward the Spheres.
        if a == 1:
            grid(m, wall, 20, DECK, 99.4, 0, 9.8)
            grid(m, wall, 22, 99.4, 139.4)
        else:
            grid(m, wall, 20+a, DECK, 139.4)


def rooftop(m):
    z = 150.7
    m.box(-5.3, .2, z, 8.5, 58, 4.5, PLANT, bottom=False)      # long cooling range
    m.box(5.1, 19.7, z, 11.8, 19, 4.1, PLANT, bottom=False)    # north plant room
    m.box(3.1, -24.3, z, 7.5, 9, 6.6, PLANT, bottom=False)     # south plant room
    m.box(4.7, -5.55, z, 13.4, 12.5, 9.2, ROOF, bottom=False)  # lift overrun
    m.box(5.4, 4.95, z, 12, 8.5, 6.6, PLANT, bottom=False)
    m.box(-6.2, 0, z+4.5, 3.3, 19.5, 5.3, PLANT, bottom=False)
    if m.detail:
        for y in (-26, -21.5, -17, -12.5, 12.5, 17, 21.5, 26):
            m.column(-5.3, y, z+4.5, 1.6, .5, FRAME, 10)
        for y in (13, 18, 23):
            m.box(5.1, y, z+4.1, 8, 1.4, .7, FRAME, bottom=False)
    # Low equipment on the Blanchard Street terrace.
    m.box(-19.4, -.8, 118.3, 2.2, 10, .9, PLANT, bottom=False)


def podium(m):
    w, s, e, n = PODIUM
    m.sides(ring(PODIUM), 0, ring(PODIUM), 15.5, SHOP)
    tray(m, PODIUM, 15.5, 14.8, DECKING)
    for j, wall in enumerate(m.walls(ring(PODIUM))):
        wall.panel(wall.length/2, 4.5, wall.length, .55, FRAME, .1)
        if j == 1:
            bays = int(wall.length/6)
            for i in range(bays):
                lit = i % 4 == 1
                if lit or m.detail:
                    wall.panel((i+.5)*wall.length/bays, .5, 4.6, 3.6,
                               warm("e9bd83") if lit else BLACK, .1)
            continue
        # Upright timber-coloured louvres screen the storeys over the shops.
        wall.panel(wall.length/2, 5.05, wall.length, 9.9, BLACK, .05)
        step = 1.25 if m.detail else 4.4
        count = int(wall.length/step)
        for i in range(count):
            t = (i+.5)*wall.length/count
            tint = WOOD[int(4*noise(j, i, 12))]
            if m.detail:
                wall.box(t, 5.4, .55, .42, 9.2, tint, .24)
            else:
                wall.panel(t, 5.4, 1.9, 9.2, tint, .3)
        bays = round(wall.length/5.9)
        for i in range(bays):
            t = (i+.5)*wall.length/bays
            lit = noise(j, i, 33) < .36
            if lit or m.detail:
                wall.panel(t, .55, 4.9, 3.6, warm("f0c78e") if lit else BLACK, .1)
            if m.detail:
                for k in (-1.6, 0, 1.6):
                    wall.panel(t+k, .55, .09, 3.6, FRAME, .16)
                wall.panel(t, 3.1, 4.9, .09, FRAME, .16)
        if j == 0:
            # Blank dark panel by the entrance and a glass canopy above it.
            wall.panel(30.5, .3, 5.2, 4.0, FRAME, .19)
            wall.box(23.5, 4.75, 38, 1.0, .12, clear_glass("a9cbd6"), .55)
            if m.detail:
                for i in range(8):
                    wall.box(5+i*5.3, 4.87, .12, 1.0, .16, FRAME, .55)
            for t in (12, 24, 36):
                m.light(*wall.xy(t, .9), 3.4, 6, "ffcf96")


def build(m):
    podium(m)
    tower(m)
    rooftop(m)
