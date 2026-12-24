"""Texas Governor’s Mansion · Austin, Texas."""
from math import cos, pi, sin, tau
from art import brick, edges, glass, leaf, pavers, rectangle, standing_seam, washed, window
from details import hip, shrub

PLACE = {'name': 'Texas Governor’s Mansion',
 'at': [-97.7431987, 30.2727991],
 'angle': -18.58,
 'group': 'building',
 'order': 17,
 'view': [6, -1, 4.6, 19.5, 60, -38],
 'detail': 67,
 'replace': [[4.37, 0.61, 3, 3]],
 'anchor': [10, 0, 13.5],
 'clear': [[10, 0, 32, 19]]}

WALL = brick("f6f2e9")
TRIM = washed("f4f0e6")
CROWN = "e9e5db"
MEMBRANE = "dcdad3"
SEAM = standing_seam("c3c6c4")
SHUTTER = "26302f"
DARK = glass("5f7075")
LIT = window("8b8775")
STONE = "d6cdbc"
MID = -.25  # centre line of the front, local y
FLOOR, BALCONY, EAVE = .6, 5.05, 11.


def grow(ring, d):
    """Offset an axis-aligned counterclockwise outline."""
    n = len(ring)
    out = []
    for i, (x, y) in enumerate(ring):
        for (a, b), (c, e) in ((ring[i-1], ring[i]), (ring[i], ring[(i+1) % n])):
            size = abs(c-a)+abs(e-b)
            x += d*(e-b)/size
            y -= d*(c-a)/size
        out.append((x, y))
    return out


def entablature(m, ring, top, depth, reach):
    """Frieze and projecting cornice around a flat roof behind a low rim."""
    low = top-depth
    crown = top-.33
    corona = crown-.3
    m.sides(grow(ring, .07), low, grow(ring, .07), low+depth*.32, TRIM)
    fillet = grow(ring, .15)
    m.prism(fillet, low+depth*.32, low+depth*.32+.1, TRIM, bottom=True)
    m.sides(grow(ring, .04), low+depth*.32+.1, grow(ring, .04), corona, TRIM)
    m.prism(grow(ring, reach-.22), corona, crown, TRIM, cap=False, bottom=True)
    outer = grow(ring, reach)
    inner = grow(ring, reach-.42)
    m.sides(grow(ring, reach-.22), crown, outer, top, CROWN)
    m.cap(outer, top, CROWN, holes=(inner,))
    m.sides(inner[::-1], top-.28, inner[::-1], top, CROWN)
    m.cap(inner, top-.28, MEMBRANE)
    return corona


def opening(m, wall, u, z, w, h, lit=False, shutters=True, columns=3, rows=4):
    """Sash window, with the same occupied rooms at both levels of detail."""
    wall.panel(u, z-.07, w+.2, h+.16, CROWN, .05)
    wall.panel(u, z, w, h, LIT if lit else DARK, .085)
    if shutters:
        for s in (-1, 1):
            wall.panel(u+s*(w/2+.36), z-.04, .5, h+.08, SHUTTER, .11)
    if m.detail:
        for i in range(1, columns):
            wall.panel(u+w*(i/columns-.5), z, .045, h, TRIM, .11)
        for i in range(1, rows):
            wall.panel(u, z+h*i/rows-.03, w, .09 if i*2 == rows else .045, TRIM, .12)
        wall.box(u, z-.18, w+.34, .24, .12, TRIM, .1, top=CROWN)


def lattice(m, a, b, h, cell=.33):
    """Wood balustrade of crossing slats that leave open diamonds."""
    (x, y, z), (u, v, t) = a, b
    def at(f, k):
        return (x+(u-x)*f, y+(v-y)*f, z+(t-z)*f+k)
    m.beam(at(0, h), at(1, h), .062, TRIM, 4)
    m.beam(at(0, .11), at(1, .11), .05, TRIM, 4)
    if not m.detail:
        return
    size = ((u-x)**2+(v-y)**2)**.5
    n = max(1, round(size/cell))
    w = .024/size
    for i in range(n):
        for f, g in ((i/n, (i+1)/n), ((i+1)/n, i/n)):
            p = at(f-w, .11), at(f+w, .11), at(g+w, h), at(g-w, h)
            m.quad(*p, TRIM)
            m.quad(*p[::-1], TRIM)


def ionic(m, x, y, z, h):
    """Fluted tapering shaft, moulded base and paired volutes."""
    m.box(x, y, z, 1.08, 1.08, .16, TRIM, bottom=False)
    m.lathe(x, y, [(.52, z+.16), (.55, z+.25), (.47, z+.36), (.5, z+.44), (.43, z+.52)],
            TRIM, 14 if m.detail else 8)
    top = z+h-.62
    if m.detail:
        def shaft(r):
            return [(x+r*(1 if i % 2 else .9)*cos(tau*i/32), y+r*(1 if i % 2 else .9)*sin(tau*i/32))
                    for i in range(32)]
        m.sides(shaft(.43), z+.52, shaft(.36), top, TRIM)
    else:
        m.column(x, y, z+.52, .42, top-z-.52, TRIM, 8, .35, cap=False)
    m.column(x, y, top, .36, .36, TRIM, 10, .44, cap=False)
    m.box(x, y, z+h-.3, .88, 1.02, .16, TRIM)
    m.box(x, y, z+h-.14, 1, 1, .14, TRIM)
    n = 12 if m.detail else 7
    for s in (-1, 1):
        v, c = y+s*.46, z+h-.4
        m.beam((x-.45, v, c), (x+.45, v, c), .27, TRIM, n)
        # Front and rear faces, with a small shaded eye in each spiral.
        for f in (-1, 1):
            for r, d, tint in ((.27, .45, TRIM), (.165, .456, "bdb8ac"), (.105, .462, TRIM)):
                if r < .2 and not m.detail:
                    continue
                ring = [(x+f*d, v+f*r*cos(tau*i/n), c+r*sin(tau*i/n)) for i in range(n)]
                for i in range(1, n-1):
                    m.tri(ring[0], ring[i], ring[i+1], tint)


def chimney(m, x, y, z, w, d, top):
    m.box(x, y, z, w, d, top-z-.42, WALL, bottom=False, top=False)
    m.box(x, y, top-.42, w+.2, d+.2, .18, TRIM)
    m.box(x, y, top-.24, w-.12, d-.12, .24, "8a5f50", bottom=False, top="4f4540")


def banner(m, y, texas):
    """Angled staff and cloth fixed to a front column."""
    a, b = (23.8, y, 5.5), (25.9, y, 6.9)
    m.beam(a, b, .035, "d9c9a0", 4)
    def at(f, k):
        return (a[0]+(b[0]-a[0])*(.36+.62*f), y+.07*sin(f*6+k*2), a[2]+(b[2]-a[2])*(.36+.62*f)-1.75*k)
    def cloth(f, g, k, j, tint):
        p = at(f, j), at(g, j), at(g, k), at(f, k)
        m.quad(*p, tint)
        m.quad(*p[::-1], tint)
    if texas:
        cloth(.66, 1, 0, 1, "304b7c")
        cloth(0, .66, 0, .5, "f7f2e8")
        cloth(0, .66, .5, 1, "bf3d40")
    else:
        for i in range(7):
            cloth(0, .58 if i < 4 else 1, i/7, (i+1)/7, "f7f2e8" if i % 2 else "bf3d40")
        cloth(.58, 1, 0, 4/7, "304b7c")


def grounds(m):
    lawn = leaf("86b173")  # shares the night tint of the surrounding map lawns
    with m.drape():
        # Lawn to the block walks. The brick court lies west of the house.
        m.cap([(-17.5, -44), (48.5, -44), (48.5, 41.5), (-7.5, 41.5), (-7.5, 17), (-17.5, 17)], .05, lawn)
        m.cap([(-30.5, -13), (-17.5, -13), (-17.5, 15.4), (-30.5, 15.4)], .07, pavers("cda58d"))
        m.cap(rectangle(27.75, MID, 2.3, 3.9), .15, pavers("c79a84"))
        for x, y, h in [(-7, 17.2, 12), (37.2, 11, 12.6), (3, 25.2, 11.8), (-13.5, -31.5, 14.2)]:
            m.tree(x, y, .1, h, "oak")
        for s in (-1, 1):
            m.box(24.95, MID+s*5.35, 0, .75, 5.9, .72, "5d8950", top="6f9c5a", bottom=False)
            if m.detail:
                for i in range(6):
                    shrub(m, 8.1+i*2.05, MID+s*9.75, .05, .5, "5f8b50", 6)


def build(m):
    grounds(m)
    main = [(5.3, MID-8.75), (20.1, MID-8.75), (20.1, MID+8.75), (5.3, MID+8.75)]
    porch = [(5.3, MID-8.75), (23.85, MID-8.75), (23.85, MID+8.75), (5.3, MID+8.75)]
    # Roof edges stop at the main cornice. Walls continue underneath it.
    def linked(x):
        return [(-9.5, .8), (-1.2, .8), (-1.2, -8.75), (x, -8.75), (x, 6.6), (-9.5, 6.6)]
    link = linked(4.02)
    sleeping = [(-10, -1.75), (-3.5, -1.75), (-3.5, -8.45), (-1, -8.45), (-1, 1), (-10, 1)]
    west = [(-17.8, -1.6), (-9.45, -1.6), (-9.45, 8.3), (-17.8, 8.3)]

    # Main house, with the full entablature carried across the portico.
    m.sides(main, -2.6, main, EAVE-2.3, WALL)
    corona = entablature(m, porch, EAVE, 2.3, .78)
    m.quad(*[(*p, EAVE-2.3) for p in rectangle(21.98, MID, 3.88, 17.6)[::-1]], CROWN)
    if m.detail:
        for a, b in edges(grow(porch, .13)):
            wall = m.wall(a, b)
            n = round(wall.length/.46)
            for i in range(n):
                wall.box((i+.5)*wall.length/n, corona-.24, .23, .2, .23, TRIM, top=False)
    # Low metal hip rising from the middle of a flat perimeter.
    m.box(13.45, -.95, EAVE-.28, 11.1, 13.9, .3, CROWN, bottom=False, top=False)
    hip(m, 13.45, -.95, EAVE+.02, 11.3, 14.1, 1.5, SEAM, 3.5)
    chimney(m, 14.4, -5.8, EAVE-.28, .95, 2.1, 13.5)
    chimney(m, 17.2, 7.45, EAVE-.28, 1, .85, 12.7)
    for y in (-5.5, 4.6):
        chimney(m, 6.35, y, EAVE-.28, .8, 1.35, 12.8)

    # Successive rear additions step down around the southwest court.
    for ring, top, depth, reach in [(link, 10.88, 1.85, .5), (west, 9.5, 1.35, .45),
                                    (sleeping, 9.8, 1.1, .3)]:
        shell = linked(5.4) if ring is link else ring
        m.sides(shell, -2.6, shell, top-.36 if ring is link else top-depth, WALL)
        entablature(m, ring, top, depth, reach)
    chimney(m, -2.9, 6.95, -2.4, 2.4, 1.05, 13.1)
    m.box(-13.1, 3.8, 9.2, 3.5, 1.5, .95, "b9bbb6", bottom=False, top="8d9190")

    # Porte-cochere: a flat canopy on four piers over the west drive.
    canopy = [(-23.6, -1.1), (-17.7, -1.1), (-17.7, 3.75), (-23.6, 3.75)]
    entablature(m, canopy, 4.76, .95, .4)
    m.quad(*[(*p, 3.82) for p in canopy[::-1]], CROWN)
    for x in (-23.1, -18.5):
        for y in (-.6, 3.25):
            m.box(x, y, -.9, .72, .72, 4.75, WALL, bottom=False, top=False)
            m.box(x, y, -.9, .92, .92, 1.25, TRIM, bottom=False)

    # Front: long shuttered windows either side of paired central doors.
    front = m.wall(main[1], main[2])
    for i in range(5):
        u = 8.75+(i-2)*3.36
        if i == 2:
            continue
        opening(m, front, u, FLOOR+.12, 1.2, 3.12, lit=i == 3, rows=6)
        opening(m, front, u, BALCONY+.3, 1.2, 2.55, lit=i == 0, rows=5)
    for z, h in ((FLOOR, 3.15), (BALCONY+.25, 2.55)):
        front.panel(8.75, z, 2.1, h, CROWN, .05)
        front.panel(8.75, z+h*.76, 1.8, h*.18, LIT, .09)
        front.panel(8.75, z+.05, .96, h*.7, "fbf8f0", .1)
        for s in (-1, 1):
            front.panel(8.75+s*.75, z+h*.2, .3, h*.5, LIT, .09)
            if z < 2:
                front.box(8.75+s*1.35, z, .42, .36, h, TRIM, .12)
        if z < 2:
            front.box(8.75, z+h, 3.4, .46, .62, TRIM, .16)
            front.box(8.75, z+h+.62, 3.7, .62, .14, TRIM, .2)

    # South has a coupled pair and a side door. North has four single bays.
    south, north = m.wall(main[0], main[1]), m.wall(main[2], main[3])
    for u, lit in ((1.75, 0), (4.35, 1), (10.45, 2), (12.8, 0)):
        opening(m, south, u, 1.45, 1.1, 2.35, lit == 1)
        opening(m, south, u, 5.7, 1.1, 2.2, lit == 2)
    south.panel(7.55, .55, 1.25, 2.95, CROWN, .05)
    south.panel(7.55, .55, .95, 2.15, "fbf8f0", .09)
    south.panel(7.55, 2.85, .95, .5, DARK, .09)
    for i, top in enumerate((.5, .2, -.14)):
        south.box(7.55-i*.38, -1.2, 1.5+i*.76, 1.1, top+1.2, STONE, .5+i*.012)
    for u, lit in ((1.8, 2), (5.4, 0), (9.6, 1), (12.75, 0)):
        opening(m, north, u, 1.45, 1.1, 2.35, lit == 1)
        opening(m, north, u, 5.7, 1.1, 2.2, lit == 2)

    # Rear wings: broad unshuttered casements, then shuttered service rooms.
    side = m.wall((-1.2, -8.75), (5.4, -8.75))
    opening(m, side, 3.1, 1.2, 2.8, 2.6, True, False, 4, 3)
    opening(m, side, 2.2, 5.6, 1.5, 2.2, False, False, 2, 2)
    opening(m, side, 4.9, 6.2, .7, 1.5, False, False, 2, 2)
    back = m.wall((5.4, 6.6), (-9.5, 6.6))
    for z, h, lit in ((1.2, 2.5, False), (5.6, 2.2, True)):
        opening(m, back, 3.2, z, 1.5, h, lit, False, 2, 3)
        opening(m, back, 11.9, z, 1.1, h, False, False, 2, 3)
    for a, b, n in ((sleeping[0], sleeping[1], 2), (sleeping[1], sleeping[2], 3), (sleeping[2], sleeping[3], 1)):
        wall = m.wall(a, b)
        for i in range(n):
            u = (i+.5)*wall.length/n
            opening(m, wall, u, .75, 1.7, 2.75, n == 3 and i == 1, False, 3, 3)
            opening(m, wall, u, 5.1, 1.7, 2.5, n == 2 and i == 0, False, 3, 2)
    for j, wall in enumerate(m.walls(west)):
        if j == 1:
            continue
        n = 3
        for i in range(n):
            u = (i+.5)*wall.length/n
            if j != 3 or i == 0:
                opening(m, wall, u, 1.3, 1.05, 2.1, j == 2 and i == 1)
            opening(m, wall, u, 5.3, 1.05, 1.95, (i+j) % 4 == 3)
    west_door = m.wall(west[3], west[0])
    west_door.panel(6.95, .15, 2.4, 2.9, CROWN, .05)
    west_door.panel(6.95, .15, 1.9, 2.6, DARK, .09)

    # Raised porch, column piers and the suspended upper gallery.
    m.box(21.95, MID, -2.6, 4, 17.7, 3.08, WALL, bottom=False, top=False)
    m.box(21.98, MID, .48, 4.14, 17.86, .12, TRIM, top=STONE)
    m.box(21.6, MID, BALCONY-.3, 3.1, 17.2, .3, TRIM, top="bdb9ae")
    ys = [MID+3.36*(j-2.5) for j in range(6)]
    for j, y in enumerate(ys):
        m.box(23.42, y, -2.6, 1.42, 1.36, 3.22, TRIM, bottom=False)
        ionic(m, 23.35, y, .62, 8.08)
        if j < 5:
            v = ys[j+1]
            lattice(m, (23.08, y+.36, BALCONY), (23.08, v-.36, BALCONY), .98)
            if j != 2:
                lattice(m, (23.35, y+.45, FLOOR), (23.35, v-.45, FLOOR), .92)
    for y in (ys[0], ys[-1]):
        for z, h in ((FLOOR, .92), (BALCONY, .98)):
            lattice(m, (20.15, y, z), (22.95, y, z), h)

    # Stone flight between sloping cheeks and lattice rails.
    # Fixed heights within 10 cm of zero would snap to the terrain.
    for i in range(7):
        m.box(24.22+i*.39, MID, -1.9, .41, 3.3, 2.26-i*.24, STONE, bottom=False)
    for s in (-1, 1):
        y = MID+s*1.78
        ring = [(24, -1.9), (26.95, -1.9), (26.95, -.82), (24, .62)]
        for side, order in ((-.15, 1), (.15, -1)):
            p = [(x, y+side, z) for x, z in ring][::order]
            m.quad(*p, WALL)
        m.quad((26.95, y-.15, -.82), (26.95, y+.15, -.82), (24, y+.15, .62), (24, y-.15, .62), STONE)
        m.quad((26.95, y-.15, -1.9), (26.95, y+.15, -1.9), (26.95, y+.15, -.82), (26.95, y-.15, -.82), WALL)
        lattice(m, (24, y, .6), (26.9, y, -.82), 1.02, .58)
        m.column(27.05, y, -1.6, .13, 1.9, TRIM, 8)
        if m.detail:
            m.dome(27.05, y, .3, .15, .17, TRIM, 8, 2)

    # Square downpipes sit behind the portico and at the rear corners.
    if m.detail:
        for x in (19.75, 5.9):
            for y, s in ((MID-8.75, -1), (MID+8.75, 1)):
                m.box(x, y+s*.13, -1, .13, .13, 9.4, TRIM, bottom=False)
                m.box(x, y+s*.2, 8.3, .42, .34, .42, TRIM)
    banner(m, ys[1], False)
    banner(m, ys[4], True)
    for y in (ys[1]+1.68, ys[3]+1.68):
        m.light(21.8, y, 7.65, 5.2, "ffd893", True)
        if m.detail:
            m.beam((21.8, y, 7.9), (21.8, y, 8.7), .02, "3a3f3c", 4)
            m.column(21.8, y, 7.85, .19, .12, "3a3f3c", 6, .05)
    m.light(21.7, MID, 4.3, 5.4, "ffd893", True)
