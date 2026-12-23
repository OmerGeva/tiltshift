"""520 Madison's flared granite skirt and stepped mechanical crown."""
from art import glass, metal, warm, window, edges

PLACE = dict(name="520 Madison Avenue", at=[-73.9744757, 40.7602573],
             angle=-28.58, group="tower", detail=110, anchor=[-8, 0, 177],
             view=[0, 0, 90, 17.33, 47, -117], replace=[[-.4, 2.1, 8, 8]])

STONE = metal("975f54")
ROOF = metal("817e7c")
SHADE = metal("453637")
BLUE = glass("526579")
LIGHT = window("637282")
GOLD = warm("786b62")


def outline(z):
    # The three street elevations straighten at the air intake floor.
    f = min(1, max(0, (53.6-z)/45.6))
    x, s, n = 26.1+6*f, -19-9*f, 18.1+8*f
    return [(-21.1, s), (x, s), (x, n), (-21.1, n)]


def panels(m, lower, upper, z, top, level, counts):
    for side, ((a, b), (c, d), count) in enumerate(zip(edges(lower), edges(upper), counts)):
        if not count:
            continue
        dx, dy = b[0]-a[0], b[1]-a[1]
        length = (dx*dx+dy*dy)**.5

        def point(u, v):
            t = u/count
            return (a[0]+dx*t+v*(c[0]-a[0]+t*(d[0]-c[0]-dx))+.1*dy/length,
                    a[1]+dy*t+v*(c[1]-a[1]+t*(d[1]-c[1]-dy))-.1*dx/length,
                    z+(top-z)*v)

        def panel(l, r, lo, hi, color):
            m.quad(point(l, lo), point(r, lo), point(r, hi), point(l, hi), color)

        for bay in range(count):
            key = (level*37+side*61+bay*17+level*bay*7+bay*bay*9+side*level*3) % 103
            if level == 13 and 0 < bay < count-1:
                slots = 5 if m.detail else 1
                for j in range(slots):
                    panel(bay+(j+.14)/slots, bay+(j+.86)/slots, .08, .92, SHADE)
                continue
            occupied = key < 21
            paint = (GOLD if key < 8 else LIGHT) if occupied else BLUE
            panes = 4 if m.detail else 1
            for j in range(panes):
                panel(bay+.07+.86*j/panes, bay+.93-.86*(panes-1-j)/panes,
                      .18, .81, paint)


def build(m):
    # Glazed double-height lobby behind a deep stone sill.
    m.box(5, -1, -.5, 51, 51, 8, glass("324252"), top=False)
    for i in range(9):
        m.box(-20+i*6.3, -26.6, 0, .82, 1, 7.5, STONE)
        m.box(30.6, -26+i*6.25, 0, 1, .82, 7.5, STONE)
    m.box(4, -27, 6.3, 15, 4.5, .48, SHADE)
    for x in (-1, 4, 9):
        m.box(x, -26.6, 0, 3.8, .32, 5.9, GOLD)
    m.prism(outline(8), 7.5, 8, STONE, cap=False, bottom=True)

    for i in range(40):
        z = 8+i*3.8 if i < 12 else 53.6+(i-12)*108.3/28
        top = z+(3.8 if i < 12 else 108.3/28)
        lower, upper = outline(z), outline(top)
        m.sides(lower, z, upper, top, STONE)
        panels(m, lower, upper, z, top, i+1, (8, 6, 8, 6 if i >= 12 else 0))
        if i < 12:
            # Only the portion south of the wing is exposed.
            seam = (-21.1, -2.7)
            panels(m, [seam, lower[0]], [seam, upper[0]], z, top, i+70, (4, 0))
    m.cap(outline(162), 161.9, ROOF)

    wing = [(-39.6, -.2), (-29.8, -.2), (-29.8, -2.7), (-21.1, -2.7),
            (-21.1, 25.4), (-39.6, 25.4)]
    m.prism(wing, -.4, 53.6, STONE, cap=ROOF)
    for i in range(12):
        panels(m, wing, wing, 8+i*3.8, 11.8+i*3.8, i+51, (2, 0, 1, 0, 3, 4))

    m.box(-5.5, -.45, 161.9, 31.2, 37.1, 7.7, STONE, top=ROOF, bottom=False)
    for i in range(2):
        ring = [(-21.1, -19), (10.1, -19), (10.1, 18.1), (-21.1, 18.1)]
        panels(m, ring, ring, 161.9+i*3.85, 165.75+i*3.85, 41+i, (5, 6, 5, 6))
    # Tall west screen surrounding two chamfered cooling tower wells.
    m.box(-1.1, -.7, 169.6, 8, 3.5, 2.9, STONE, bottom=False)
    m.box(-13.1, -.45, 169.6, 16, 37.1, 2.9, STONE, top=ROOF, bottom=False)
    for x, y, w, d in [(-20, -.45, 2.2, 37.1), (-12, -17.2, 13.8, 3.6),
                       (-12, 16.4, 13.8, 3.4), (-8, -.7, 21.8, 3.5)]:
        m.box(x, y, 172.5, w, d, 4.2, STONE, bottom=False)
    for y in (-8.8, 7.8):
        ring = [(-17.5, y-3.8), (-15, y-6.3), (-5.6, y-6.3),
                (-5.6, y+6.3), (-15, y+6.3), (-17.5, y+3.8)]
        m.prism(ring, 172.5, 172.9, SHADE)
        if m.detail:
            for x in (-14, -9):
                for dy in (-2.7, 2.7):
                    m.column(x, y+dy, 172.9, 2.2, .5, ROOF, 12, cap=SHADE)
