"""One Seaport during the construction stoppage. Positive X faces the river."""
from art import glass, metal, lit

PLAN = [(-16.28, -7.76), (15.56, -7.20), (16.36, 7.21), (-15.64, 7.75)]
PLACE = dict(name="One Seaport", at=[-74.00476522, 40.70550912], angle=-46.75,
             group="tower", view=[0, 0, 99, 17.05, 60, -78],
             detail=95, replace=[PLAN], anchor=[0, 0, 197])

STONE = "c4bfb3"
EDGE = "ded9ca"
FRAME = metal("525f66")
BLUE = glass("467f9e")
RUST = metal("ac5232")


def build(m):
    m.prism(PLAN, 0, 5, "435e59")
    for wall in m.walls(PLAN):
        if m.detail:
            for i in range(int(wall.length / 2)):
                wall.panel(1 + i*2, .1, .085, 4.8, FRAME)
        wall.box(wall.length/2, 4.7, wall.length, .48, .28, EDGE)

    # The inland end steps back above the lower mechanical band.
    for west, base, count, pitch in [(-15.6, 5, 20, 3.35), (-10, 72, 30, 3.4)]:
        width = 15.6-west
        mid = west+width/2
        height = pitch*count
        m.box(mid, 0, base, width-1.4, 12.6, height, glass("283e49"), top=False)
        # Glazed river end and Maiden Lane elevation, interrupted at the belt.
        for wall in [m.wall((west+.48, -6.76), (15.15, -6.76)),
                     m.wall((15.15, -6.76), (15.15, 6.76)),
                     m.wall((west+.48, 6.76), (west+.48, -6.76))]:
            w = wall.length
            wall.panel(w/2, base, w, height, BLUE)
            for j in range(count):
                z = base+j*pitch
                wall.panel(w/2, z, w, .42, glass("345a71"), .1)
                if m.detail:
                    wall.panel(w/2, z+.45, w, .09, metal("b4cbd0"), .13)
            bays = round(w/1.52)
            for k in range(1, bays):
                if m.detail or k % 3 == 0:
                    wall.panel(k*w/bays, base, .105, height, FRAME, .16)
        for j in range(count):
            z = base+(j+1)*pitch
            if j < count-1:
                m.box(mid, 6.78, z-.28, width, .95, .28, STONE)
            if base == 72 and j < count-1:
                balconies(m, west, z, .46)
        for x in (west+.27, -5.8, 9.4, 15.32):
            m.box(x, 6.82, base, .55, .7, height, EDGE)
        m.box(mid, 0, base+height-.36, width, 14.5, .36, EDGE)

    # Four open stories below the concrete headhouse.
    for x in (-9.6, -4, 3, 9.7, 15.2):
        for y in (-6.7, 6.7):
            m.box(x, y, 174, .64, .64, 14, STONE)
    for j in range(4):
        z = 177.5+j*3.5
        m.box(2.8, 0, z-.32, 25.6, 14.5, .32, STONE)
        if j < 3:
            balconies(m, -10, z)
        if m.detail:
            m.box(2.8, -6.55, z-3.5, 24, .13, 1.05, "ae664a")

    # Exposed shear wall and the two temporary elevator tracks.
    m.box(2.4, 4.05, 5, 9.8, 6.72, 183, STONE)
    m.box(0, 0, 68, 31.35, 14.68, 3.62, STONE)
    for x in (-12, -9, 10, 13):
        m.box(x, 7.36, 69, 1.65, .1, .65, FRAME)
    for x in (-8.6, 11):
        for dx in (-.55, .55):
            m.box(x+dx, 7.54, 5, .17, .32, 193, FRAME)
        m.box(x, 7.48, 5, .28, .22, 193, RUST)
        if m.detail:
            for j in range(56):
                m.box(x, 7.75, 5+j*3.4, 1.27, .13, .16, RUST)
    if m.detail:
        wall = m.wall((7.3, 7.41), (-2.5, 7.41))
        for j in range(54):
            wall.panel(4.9, 5+j*3.38, 9.8, .08, "a19e95")
        for x in (1.4, 3.4):
            m.box(x, 7.5, 5, .11, .18, 183, FRAME)

    m.box(2.8, 0, 188, 25.8, 14.8, 5.2, STONE)
    m.box(2.8, 0, 193.2, 22, 11, 3.4, "454849")
    for y in (-7, 7):
        for x in (-9.6, -5, 0, 5, 10, 15.2):
            m.box(x, y, 193.2, .85, .68, 3.4, EDGE)
    m.box(2.8, 0, 196.6, 26, 14.95, .3, STONE)
    for x in (-8.6, 11):
        m.box(x, 4, 196.9, .36, .36, 2.65, FRAME)
        m.box(x, 4, 199.3, .32, 9, .29, metal("d6ad65"))
        m.box(x, 4, 199.59, .42, .42, .36, lit("ff5736"))


def balconies(m, west, z, inset=0):
    for x in (west-1.42+inset/2, 17.02-inset/2):
        m.box(x, -3.35, z-.24, 2.84+inset, 7.8, .24, EDGE)
