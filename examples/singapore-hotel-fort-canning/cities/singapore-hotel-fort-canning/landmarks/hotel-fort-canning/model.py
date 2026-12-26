"""METT Singapore, the 1926 former Hotel Fort Canning on Fort Canning Hill.

The entrance side, facing up the hill, looks along -Y. Sign panels stay blank.
"""
from art import clay, clear_glass, glass, metal, pavers, rectangle, warm


PLACE = dict(name="METT Singapore · Hotel Fort Canning",
             at=[103.84550239, 1.29590555], angle=36.32, group="attraction",
             view=[0, -2, 7, 19.2, 60, -24], detail=110,
             replace=[[-44.2, -9.7, 44.2, 9.7], [-7.65, -16.2, 7.65, -9.7], [-7.65, 9.7, 7.65, 11.9]],
             lot=dict(ground=[[-47.5, -13], [-9, -13], [-9, -17.3], [9, -17.3], [9, -13], [42, -13],
                              [46.2, -10.5], [46.2, 12.8], [-47.5, 12.8]], surface="lawn"))

WALL = "ece7da"
SHADE = "d2ccbe"
TRIM = "f4f0e6"
GROOVE = "8f897d"
RAIL = "a39b8d"
BRONZE = "6d6a5e"
PANE = glass("303c40")
DOOR = "f1eee4"
ROOM = warm("e0b070")
TILE = clay("ad583b")
RIDGE = "914529"
LEAD = "9a978f"

END, FACE, BACK = 44.2, 9.7, 11.9       # outer walls
HALF, SHOULDER = 7.65, 11.7             # central pavilion and its set-back shoulders
FRONT, PORCH = 16.2, 5.9                # porte-cochere and its half width
BASE, EAVE, RIDGE_Z, PARAPET = 3.9, 12.45, 16.6, 16.9
BAY = (END-3-HALF)/9
FLOORS = ((4.45, 5.42, 2.95), (8.92, 9.72, 1.62))   # rail, sill and glass height


def occupied(i, floor, side):
    return (i*7+floor*5+side*3+i*i) % 11 in (1, 4)


def crossed_rail(m, f, s, z, w, h, n=3, out=.05):
    """Pierced concrete balustrade with a cross in each opening."""
    f.panel(s, z, w, h, RAIL, out)
    if not m.detail:
        f.panel(s, z+h-.17, w, .17, TRIM, out+.03)
        return
    f.panel(s, z, w, .13, TRIM, out+.05)
    f.panel(s, z+h-.17, w, .17, TRIM, out+.05)
    step = w/n
    for i in range(n):
        a, b = s-w/2+i*step+.13, s-w/2+(i+1)*step-.13
        lo, hi, t = z+.13, z+h-.17, .075
        for p, q in ((lo, hi), (hi, lo)):
            m.quad(f.pt(a, p-t, out+.04), f.pt(b, q-t, out+.04),
                   f.pt(b, q+t, out+.04), f.pt(a, p+t, out+.04), TRIM)
        if i:
            f.panel(s-w/2+i*step, lo, .17, hi-lo, TRIM, out+.05)


def sash(m, f, s, z, w, h, lit=False, out=.04, across=3, down=3, frame=BRONZE):
    if m.detail:
        f.panel(s, z, w, h, frame, out)
        f.panel(s, z+.07, w-.14, h-.14, ROOM if lit else PANE, out+.03)
        for i in range(1, across):
            f.panel(s+w*(i/across-.5), z+.07, .055, h-.14, frame, out+.05)
        for i in range(1, down):
            f.panel(s, z+h*i/down, w-.14, .055, frame, out+.055)
    else:
        f.panel(s, z, w, h, ROOM if lit else PANE, out)


def courses(m, f, a, b, out=.03):
    """Horizontal joints of the rusticated base."""
    for k in range(6 if m.detail else 3):
        z = .55+.55*k if m.detail else .85+1.05*k
        f.panel((a+b)/2, z, b-a, .085 if m.detail else .12, GROOVE, out)


def base_door(m, f, s, w=2.05, h=2.75, lit=False):
    f.panel(s, 0, w+.34, h+.24, WALL, .05)
    f.panel(s, .02, w, h, DOOR, .075)
    if m.detail:
        for t in (-1, 0, 1):
            f.panel(s+t*w*.315, .85, w*.26, 1.15, ROOM if lit else PANE, .1)
            f.panel(s+t*w*.315, 2.14, w*.26, .5, PANE, .1)
    else:
        f.panel(s, .85, w*.84, 1.75, ROOM if lit else PANE, .1)


def pier(m, f, s, w, out=.0, depth=.62, top=11.45):
    """Flat pier standing in front of the recessed verandah."""
    f.box(s, BASE+.3, w, depth, top-BASE-.3, TRIM, out=out-depth/2, top=False)
    if m.detail:
        f.box(s, BASE+.3, w+.2, depth, .42, TRIM, out=out-depth/2+.09)
        f.box(s, top-.34, w+.2, depth, .2, TRIM, out=out-depth/2+.09)


def bracket(m, f, s, z, reach, w=.42):
    if m.detail:
        f.box(s, z, w, reach, .3, TRIM, out=reach/2, top=False)


def wing(m, sign):
    """Nine open bays and one closed end bay on both long sides."""
    inner, outer = sorted((sign*(HALF-.3), sign*END))
    mid, length = (inner+outer)/2, outer-inner
    ring = rectangle(mid, 0, length, 2*FACE)
    m.prism(ring, 0, BASE, WALL, cap=TRIM)
    m.box(mid, 0, BASE, length+.24, 2*FACE+.24, .3, TRIM, bottom=False)
    core = rectangle(mid, 0, length-1.1, 2*FACE-1.1)
    m.prism(core, BASE+.3, 11.45, SHADE, cap=False)
    m.box(mid, 0, 11.45, length, 2*FACE, EAVE-11.45, TRIM, top=False)
    faces = m.walls(ring)
    deep = m.walls(core)
    for side, (f, g) in enumerate(((faces[0], deep[0]), (faces[2], deep[2]))):
        # Wall distance runs with X on the entrance face and against X behind.
        along = lambda x: x-inner if side == 0 else outer-x
        courses(m, f, 0, f.length)
        for i in range(9):
            x = sign*(HALF+BAY*(i+.5))
            s = along(x)
            w = BAY-1.02
            for k, (rail, sill, h) in enumerate(FLOORS):
                f.box(s, rail-.2, w, .3, .22, TRIM, out=-.18)
                crossed_rail(m, f, s, rail, w, .94-.16*k, out=-.1)
                sash(m, g, s-.55, sill, w, h, occupied(i+(sign > 0)*9, k, side), .04, 2, 1)
            f.box(s, 8.42, w, .5, .5, WALL, out=-.26)
            base_door(m, f, s, lit=occupied(i+(sign > 0)*9, 3, side))
            p = along(sign*(HALF+BAY*(i+1)))
            pier(m, f, p, 1.02)
            bracket(m, f, p, 12.02, 1.06)
        # Closed stair bay beside the corner.
        s = along(sign*(END-1.3))
        f.box(s, BASE+.3, 2.6, .55, 11.45-BASE-.3, WALL, out=-.275, top=False)
        for z, h in ((5.35, 2.6), (9.65, 1.25)):
            f.panel(s, z-.14, 1.5, h+.4, TRIM, .04)
            sash(m, f, s, z, 1.1, h, False, .06, 2, 3)
    # End elevation, with three broad bays between narrow corners.
    j = 1 if sign > 0 else 3
    f, g = faces[j], deep[j]
    courses(m, f, 0, f.length)
    for t in (-1, 1):
        s = f.length/2+t*(f.length/2-1.55)
        f.box(s, BASE+.3, 3.1, .55, 11.45-BASE-.3, WALL, out=-.275, top=False)
        for z, h in ((5.35, 2.6), (9.65, 1.25)):
            f.panel(s, z-.14, 1.6, h+.4, TRIM, .04)
            sash(m, f, s, z, 1.2, h, False, .06, 2, 3)
        f.panel(s, 1.35, 1.25, 1.35, PANE, .07)
    for i in range(3):
        s = f.length/2+(i-1)*4.3
        for k, (rail, sill, h) in enumerate(FLOORS):
            f.box(s, rail-.2, 3, .3, .22, TRIM, out=-.18)
            crossed_rail(m, f, s, rail, 3, .94-.16*k, out=-.1)
            sash(m, g, s-.55, sill, 3, h, occupied(i, k, j), .04, 4, 4-2*k)
        f.box(s, 8.42, 3, .5, .5, WALL, out=-.26)
        f.panel(s, 1.2, 2, 1.5, PANE, .07)
    for i in range(4):
        s = f.length/2+(i-1.5)*4.3
        pier(m, f, s, 1.2)
        bracket(m, f, s, 12.02, 1.06)
    roof(m, sign)


def roof(m, sign):
    """Half of the long hipped tile roof, stopping inside the pavilion wall."""
    inner, end, y = HALF-.25, 45.45, 11
    hip = end-y
    def p(x, y, z):
        return sign*x, y, z
    def face(points, tint):
        points = points if sign > 0 else points[::-1]
        for i in range(1, len(points)-1):
            m.tri(points[0], points[i], points[i+1], tint)
    z = EAVE+.2
    face([p(inner, -y, z), p(end, -y, z), p(hip, 0, RIDGE_Z), p(inner, 0, RIDGE_Z)], TILE)
    face([p(end, y, z), p(inner, y, z), p(inner, 0, RIDGE_Z), p(hip, 0, RIDGE_Z)], TILE)
    face([p(end, -y, z), p(end, y, z), p(hip, 0, RIDGE_Z)], TILE)
    m.box(sign*(inner+end)/2, 0, EAVE, end-inner, 2*y, .2, TRIM, top=False)
    if m.detail:
        # Gutter, tiled ridge and hip caps.
        for t in (-1, 1):
            m.beam(p(inner, t*(y+.03), z), p(end, t*(y+.03), z), .1, LEAD, 4)
            m.beam(p(end, t*y, z+.03), p(hip, 0, RIDGE_Z+.03), .13, RIDGE, 4)
        m.beam(p(end+.03, -y, z), p(end+.03, y, z), .1, LEAD, 4)
        m.beam(p(inner, 0, RIDGE_Z+.03), p(hip, 0, RIDGE_Z+.03), .15, RIDGE, 4)


def outline(grow=0):
    """Pavilion plan, counterclockwise from the entrance corner."""
    a, b, f, s, r = PORCH+grow, HALF+grow, FRONT+grow, SHOULDER+grow, BACK+grow
    return [(-a, -f), (a, -f), (a, -s), (b, -s), (b, r), (-b, r), (-b, -s), (-a, -s)]


def pavilion(m):
    ring = outline()
    m.prism(ring, 0, 12.45, WALL, cap=False)
    m.prism(outline(.14), BASE, BASE+.32, TRIM)
    # Wide cornice, then the stepped attic whose sign panel is left empty.
    m.prism(outline(1.15), 12.45, 12.95, TRIM, cap=LEAD, bottom=True)
    m.prism(outline(.34), 12.95, 13.75, TRIM, cap=LEAD)
    m.prism(outline(.16), 13.75, 14.35, WALL, cap=TRIM)
    inside = outline(-.42)
    m.sides(outline(.02), 14.35, outline(.02), PARAPET, WALL)
    m.cap(outline(.02), PARAPET, TRIM, [inside])
    for (a, b) in zip(inside, inside[1:]+inside[:1]):
        m.quad((*b, 15.75), (*a, 15.75), (*a, PARAPET), (*b, PARAPET), SHADE)
    m.cap(inside, 15.75, LEAD)
    if m.detail:
        for z in (12.95, 13.75):
            m.sides(outline(.36), z-.02, outline(.36), z+.07, GROOVE)
    walls = m.walls(ring)
    entrance(m, walls)
    garden(m, walls[4])


def pair(m, f, s, w, lit=(False, False), across=3):
    """Tall window with a crossed rail, and its shorter companion above."""
    f.panel(s, BASE+.32, w+.18, 7.05, RAIL, .03)
    for k, (rail, sill, h) in enumerate(FLOORS):
        crossed_rail(m, f, s, rail, w, .94-.16*k, 2, .06)
        sash(m, f, s, sill, w, h, lit[k], .07, across, 5-2*k)
    f.box(s, 8.42, w+.18, .22, .34, TRIM, out=.06)


def entrance(m, walls):
    f = walls[0]
    c = f.length/2
    courses(m, f, 0, f.length)
    for i in range(3):
        s = c+(i-1)*2.95
        pair(m, f, s, 1.75, (i == 0, i == 2))
        f.panel(s, 0, 1.65, 3.05, glass("23282a"), .07)
        f.panel(s, .1, 1.2, 2.3, ROOM if i == 1 else PANE, .09)
    for i in range(4):
        s = c+(i-1.5)*2.95
        pier(m, f, s, .95, .24, .3, 11.75)
    for t in (-1, 1):
        pier(m, f, c+t*5.42, .8, .24, .3, 11.75)
    # Frameless glass canopy held by three rods.
    m.box(0, -FRONT-1.5, 3.42, 10.2, 2.9, .1, clear_glass("b9cccb"))
    for t in (-1, 0, 1):
        x = t*2.95+(1.475 if t < 0 else -1.475 if t > 0 else 0)
        if m.detail:
            m.beam((x, -FRONT-.25, 5.9), (x, -FRONT-2.65, 3.5), .045, metal("c9c5b8"), 4)
    m.beam((-5.1, -FRONT-2.92, 3.47), (5.1, -FRONT-2.92, 3.47), .07, metal("b8b4a6"), 4)
    # Side returns of the porch, then the plain shoulders.
    for j in (1, 7):
        f = walls[j]
        courses(m, f, 0, f.length)
        pair(m, f, f.length/2, 1.75, (j == 1, False))
        f.panel(f.length/2, 0, 1.9, 3.05, glass("23282a"), .07)
        for t in (-1, 1):
            pier(m, f, f.length/2+t*1.6, .8, .24, .3, 11.75)
    if m.detail:
        for j in (0, 1, 7):
            f = walls[j]
            n = 6 if not j else 3
            for i in range(n):
                bracket(m, f, f.length*(i+.5)/n, 12.12, .95, .5)
        # Blank sign tablet frame.
        f = walls[0]
        for z in (14.62, 16.45):
            f.panel(c, z, 9.6, .07, SHADE, .06)
    m.light(0, -FRONT-2.4, 2.6, 6, "ffc98d")


def garden(m, f):
    """Shallower centre on the terrace side, three narrow framed bays."""
    c = f.length/2
    courses(m, f, 0, f.length)
    for i in range(3):
        s = c+(i-1)*2.75
        for z, h in ((4.55, 3.5), (9.35, 1.9)):
            f.panel(s, z-.18, 1.75, h+.45, TRIM, .05)
            sash(m, f, s, z, 1.2, h, (i+(z > 9)) % 3 == 1, .08, 3, 4 if z < 9 else 2)
        f.box(s, 8.1, 2, .34, .2, TRIM, out=.17)
        f.panel(s, 11.55, 1.35, .4, RAIL, .05)
        base_door(m, f, s, 1.4)
    for t in (-1, 1):
        pier(m, f, c+t*6.85, 1.3, .26, .32, 11.9)
        pier(m, f, c+t*1.375, .5, .2, .25, 11.4)
    if m.detail:
        for i in range(7):
            bracket(m, f, f.length*(i+.5)/7, 12.12, .95, .5)
        for z in (14.62, 16.45):
            f.panel(c, z, 11.6, .07, SHADE, .06)
    # Tall flagstaff behind the garden parapet. No flag is shown.
    m.column(0, 10.3, 15.75, .3, .7, TRIM, 6)
    m.column(0, 10.3, 16.45, .11, 7.75, metal("e4e2da"), 6, .055)


def grounds(m):
    # Brick apron of the arrival court under the porch and flat planting beds by the wings.
    m.prism([(-8.4, -17.1), (8.4, -17.1), (8.4, -9.9), (-8.4, -9.9)], .01, .07, pavers("8d6259"))
    for sign in (-1, 1):
        for i in range(5):
            x = sign*(14+6.1*i)
            m.ellipsoid(x, -11.2, .5, 1.5, .75, .72, "5b7f45", 7 if m.detail else 5, 4 if m.detail else 3)
        for x, y, h in ((17, -12.1, 6.4), (35.3, -12.1, 7.1), (18, 12.1, 6.2), (32, 12.1, 6.8)):
            m.tree(sign*x, y, 0, h, "palm")


def build(m):
    for sign in (-1, 1):
        wing(m, sign)
    pavilion(m)
    grounds(m)
