"""Jai Hind College, Bhagwansing Basantsing Advani Building, A Road, Mumbai.

Plan envelope from a machine-inferred footprint. Heights, bays, porch, rear
wing and roof fittings are estimates. All sign faces stay blank.
"""
from art import glass, metal, warm

FRONT, BACK, NORTH = -13.85, -.65, 13.85
PLACE = dict(name="Jai Hind College Main Building", at=[72.8252227, 18.9345545], angle=-7.94,
             group="attraction", view=[-3, -5, 9, 19.0, 58, 32], detail=62,
             replace=[[(-30, FRONT), (30, FRONT), (30, NORTH), (-25.8, NORTH), (-25.8, .75), (-30, .75)]],
             lot=dict(ground=[-31, -18, 31, 14.8], surface="plaza"))

WHITE, SHADE, BLUE = "eceeea", "d5dad9", "3158a0"
ROOF, PAVE, GOLD, GOLD_DARK = "aeb0ab", "b7b0a5", "a68d62", "7b684a"
FRAME, PANE, DARK = "dfe3e1", glass("4b5b66"), glass("2c363d")
BASE, STOREY, ROOF_Z, TOP, TOWER = 4.2, 3.9, 19.8, 20.7, 22.9
BAYS, PITCH = 15, 3.6


def occupied(face, floor, bay):
    return (face*7919+floor*3571+bay*1237+(floor*31+bay*17)**2) % 101 < 20


def parapet(m, ring, inner, z, top, roof):
    m.prism(ring, z, top, WHITE, cap=False)
    m.cap(ring, top, WHITE, holes=[inner])
    m.sides(inner[::-1], roof, inner[::-1], top, SHADE)
    m.cap(inner, roof, ROOF)


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def casement(m, wall, s, z, w, h, on):
    wall.panel(s, z, w, h, warm("ddb878") if on else PANE, .05)
    if not m.detail:
        return
    for t in (-w/2, -w/6, w/6, w/2):
        wall.panel(s+t, z, .11, h, FRAME, .1)
    for t in (0, .34, .68, 1):
        wall.panel(s, z+t*h-.05, w, .1, FRAME, .11)


def canopy(m, wall, s, z, w, depth, h=.2):
    """Thin concrete shade with its painted blue edge."""
    wall.box(s, z, w, depth, h, WHITE, depth/2)
    wall.panel(s, z-.02, w+.04, h+.04, BLUE, depth+.03)


def street(m):
    wall = m.wall((-30, FRONT), (30, FRONT))
    for f in range(5):
        z = .95 if f == 0 else BASE+(f-1)*STOREY+.85
        h = 2.15 if f == 0 else 2.3
        for b in range(BAYS):
            if f == 0 and b < 3:
                continue
            s = 5.75+PITCH*(b+.5)
            casement(m, wall, s, z, 2.25, h, occupied(1, f, b))
            if m.detail:
                wall.box(s+PITCH/2, z-.5, .2, .16, h+.7, WHITE, .08)
                if f and (b*3+f*5) % 7 < 3:
                    wall.box(s+.55, z+h-.68, .74, .62, .5, "c5c8c3", .34)
                    wall.panel(s+.55, z+h-.6, .56, .34, "7d8584", .67)
        mid, width = 32.75, 54.3
        if f:
            wall.panel(mid, z-.2, width, .15, BLUE, .12)
        if f < 4:
            canopy(m, wall, mid, z+h+.22, width, 1.0)
    # Pierced stair vents close to the west corner.
    for f in range(1, 5):
        z = BASE+(f-1)*STOREY+1.15
        canopy(m, wall, 2.9, z+1.5, 2.5, .55, .14)
        if m.detail:
            for i in range(3):
                for j in range(3):
                    wall.panel(2.2+i*.7, z+j*.46, .42, .32, DARK, .04)
        else:
            wall.panel(2.9, z, 1.8, 1.2, "8b9698", .05)
    # Roof slab runs forward of the wall with a blue nosing.
    canopy(m, wall, 32.55, 19.72, 54.9, 1.0, .3)


def rear(m):
    wall = m.wall((30, BACK), (-25.4, BACK))
    for f in range(1, 5):
        z = BASE+(f-1)*STOREY+.85
        for g in range(4):
            c = 6+g*11.35
            for i in range(3):
                casement(m, wall, c+(i-1)*3.3, z, 2.3, 2.15, occupied(2, f, g*3+i))
            # Each group sits under a hood whose side fins taper to the sill.
            half, lo, hi = 5.05, z-.22, z+2.42
            wall.box(c, hi, 2*half, .85, .15, WHITE, .425)
            wall.panel(c, hi-.02, 2*half, .19, BLUE, .88)
            wall.panel(c, lo, 2*half, .16, BLUE, .1)
            for side in (-1, 1):
                a, b, d = (wall.pt(c+side*half, lo, 0), wall.pt(c+side*half, hi, 0),
                           wall.pt(c+side*half, hi, .86))
                m.tri(a, b, d, WHITE)
                m.tri(a, d, b, WHITE)
                if m.detail:
                    m.beam(a, d, .09, BLUE, 4)
        # Narrow triple lights in the recess beside the end tower.
        for i in range(3):
            wall.panel(50.6+i*1.3, z, .75, 1.95, warm("cda66d") if f == 2 and i == 1 else DARK, .05)
        canopy(m, wall, 51.9, z+2.12, 4.1, .4, .13)


def tower(m):
    ring = [(-30, FRONT), (-25.4, FRONT), (-25.4, .75), (-26.2, .75), (-30, -.75)]
    inner = [(-29.7, FRONT+.3), (-25.7, FRONT+.3), (-25.7, .45), (-26.1, .45), (-29.7, -.97)]
    parapet(m, ring, inner, 0, TOWER, TOWER-.7)
    end = m.wall((-30, -.75), (-30, FRONT))
    # Three full-height ribs frame two stair strips. The lettering is omitted.
    for s in (.16, 2.05, 3.95):
        end.box(s, 0, .3, .42, TOWER+.12, BLUE, .15)
    end.box(2.05, TOWER-.12, 4.08, .42, .24, BLUE, .15)
    for f in range(5):
        for s, lift in ((1.1, 0), (3.0, 1.3)):
            z = 2.0+f*STOREY+lift
            end.panel(s, z, .85, 1.25, warm("d9ae70") if (f, lift) in ((1, 0), (3, 1.3)) else DARK, .05)
            canopy(m, end, s, z+1.35, 1.5, .5, .13)
    # Splayed return with small shaded vents, seen from the college yard.
    back = m.wall((-26.2, .75), (-30, -.75))
    for f in range(5):
        z = 2.5+f*STOREY
        back.panel(2, z, .62, .62, DARK, .05)
        canopy(m, back, 2, z+.72, 1.0, .5, .11)


def porch(m):
    # The entrance fascia wraps the southwest corner. Its sign face is blank.
    x, y, w, d = -23.0, FRONT-1.55, 15.4, 4.0
    m.box(x, y, 3.55, w, d, 2.15, GOLD, top="988667")
    m.box(x, y, 5.7, w+.16, d+.16, .13, GOLD_DARK)
    m.box(x, y, 3.43, w+.1, d+.1, .12, GOLD_DARK)
    face = m.wall((x-w/2, y-d/2), (x+w/2, y-d/2))
    face.panel(w/2, 3.85, w-1.3, 1.55, "b89f72", .06)
    wall = m.wall((-30, FRONT), (30, FRONT))
    wall.panel(7.3, .05, 13.6, 3.35, GOLD_DARK, .05)
    for s in (4.3, 7.2, 10.1):
        wall.panel(s, .12, 2.3, 2.65, warm("e2bd82") if s == 7.2 else DARK, .1)
    m.light(-23, FRONT-1.7, 3.1, 6.5, "ffd39a")


def wing(m):
    # Low auditorium range behind the classrooms, over a single-storey link.
    link = rect(-25.8, BACK, 30, 3.2)
    m.prism(link, 0, 4.3, WHITE, cap=ROOF)
    ring = rect(-25.8, 3.2, 30, NORTH)
    parapet(m, ring, rect(-25.5, 3.5, 29.7, NORTH-.3), 0, 8.9, 8.3)
    for i, wall in enumerate(m.walls(ring)):
        wall.panel(wall.length/2, 8.62, wall.length, .3, BLUE, .06)
        if i == 2:
            for b in range(9):
                s = 5+b*5.7
                wall.panel(s, 5.3, 2.1, 1.35, warm("d5aa6b") if b in (2, 7) else DARK, .05)
                canopy(m, wall, s, 6.8, 2.6, .5, .13)
        if i == 3:
            wall.panel(5.3, .1, 5.4, 2.9, "77695a", .05)
            wall.panel(5.3, .1, 2.6, 2.3, warm("d9b174"), .09)
            canopy(m, wall, 5.3, 3.15, 6.4, 1.3, .16)


def roof(m):
    m.box(-21.2, -5.2, ROOF_Z, 6.2, 5.6, 2.55, WHITE, top=ROOF)
    m.box(-21.2, -5.2, ROOF_Z+2.55, 6.6, 6.0, .16, BLUE, top=SHADE)
    for x in (3.5, 8.0):
        m.box(x, -4.4, ROOF_Z+.35, 3.2, 2.5, 1.45, SHADE)
    if m.detail:
        for x in (3.5, 8.0):
            m.box(x, -4.4, ROOF_Z, 2.6, 1.9, .35, "7f8582", top=False)
        pipe = metal("6b7682")
        for i in range(14):
            x = -24+i*4.1
            m.beam((x, FRONT+.12, TOP), (x, FRONT+.12, TOP+.75), .045, pipe, 4)
        m.beam((-24, FRONT+.12, TOP+.42), (29.3, FRONT+.12, TOP+.42), .035, pipe, 4)
        for i in range(6):
            m.box(-10+i*6.4, -9.8, ROOF_Z, .95, .8, .75, "c1c5c1")


def frontage(m):
    m.box(0, -1.6, -.3, 62, 32.8, .36, PAVE)


def build(m):
    frontage(m)
    parapet(m, rect(-25.4, FRONT, 30, BACK), rect(-25.1, FRONT+.3, 29.7, BACK-.3), 0, TOP, ROOF_Z)
    side = m.wall((30, FRONT), (30, BACK))
    side.panel(6.6, 20.45, 13.2, .25, BLUE, .05)
    m.wall((30, BACK), (-25.4, BACK)).panel(27.7, 20.45, 55.4, .25, BLUE, .05)
    m.wall((-30, FRONT), (30, FRONT)).panel(32.3, 20.45, 55.4, .25, BLUE, .05)
    street(m)
    rear(m)
    tower(m)
    porch(m)
    wing(m)
    roof(m)
