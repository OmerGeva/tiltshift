"""A slim pale limestone hotel slab behind a low granite entrance on West 24th."""
from art import glass, metal, warm, washed, window

# Local axes: +u east-southeast along the street, +v north toward West 24th.
PLACE = dict(name="Hyatt Place Chelsea", at=[-73.994323, 40.744154], angle=-28.91,
             group="tower", detail=72, view=[0, 0, 62, 17.75, 62, 226],
             anchor=[0, 0, 131], replace=[[0, 0, 10, 10]])

STONE, JOINT, GRANITE = "dcd8cc", "c3beb1", "76736e"
W, BACK, FRONT, STREET, REAR = 11.42, -7.75, 7.82, 16.3, -13.8
# 45 storeys share the city's 127.7 m height. Two form the entrance, two the top.
TOP, PITCH = 127.7, 127.7/45
BASE, ROOF = 2*PITCH, TOP-2*PITCH
FIRST, FLOORS = BASE+.5, 40
BAYS = tuple(-W+2*W*(i+.5)/6 for i in range(6))


def rect(a, b, c, d):
    return [(a, c), (b, c), (b, d), (a, d)]


def s_of(u):
    """Distance along the street wall, which runs from east to west."""
    return W-u


def build(m):
    tower = rect(-W, W, BACK, FRONT)
    m.prism(tower, 0, ROOF, STONE, cap="a9a7a0")
    # Windows on the street and rear faces. The lot-line sides stay blank.
    for a, b in ((tower[2], tower[3]), (tower[0], tower[1])):
        wall = m.wall(a, b)
        for floor in range(FLOORS):
            z = FIRST+floor*PITCH
            for bay, u in enumerate(BAYS):
                night = (floor*floor*3+floor*7+bay*5+int(a[1] > 0)*4) % 13
                pane = window("66819c") if night in (0, 4, 9) else glass("5b7896")
                wall.panel(u+W, z, 1.8, 1.8, pane, .05)
                if m.detail:
                    wall.panel(u+W, z, .08, 1.8, metal("56606a"), .08)
                    wall.panel(u+W, z+.42, 1.8, .06, metal("56606a"), .08)
    if m.detail:
        # Panel courses, and a few warmer and cooler slabs on the blank sides.
        for side, wall in enumerate(m.walls(tower)):
            for floor in range(FLOORS):
                z = FIRST+floor*PITCH
                wall.panel(wall.length/2, z-.45, wall.length, .07, JOINT, .025)
                if side in (1, 3):
                    for k in range(3):
                        s = wall.length*((floor*.37+k*.31+side*.13) % .86+.07)
                        wall.panel(s, z-.38, 1.9, 2.6, "d3cec0" if k % 2 else "e3dfd4", .02)

    # One-storey granite entrance out to the street, and a low rear wing.
    m.prism(rect(-W, W, FRONT+.1, STREET), 0, BASE, GRANITE, cap="8d8b85")
    m.prism(rect(-W, W, REAR, BACK-.1), 0, 4.6, "b9b5aa", cap="85837d")
    street = m.wall((W, STREET), (-W, STREET))
    # s runs from the east end of the frontage toward the west.
    # Four equal entrance bays with a canopy over the western one.
    bays = [-W+2*W*(i+.5)/4 for i in range(4)]
    for u in bays:
        s = s_of(u)
        street.panel(s, .15, 4.2, 3.6, "30343a", .06)
        street.panel(s, .35, 3.8, 2.9, warm("8a735c"), .09)
        if m.detail:
            for t in (-1, 0, 1):
                street.panel(s+t, .35, .08, 2.9, metal("3b3f44"), .12)
        m.light(u, STREET+.35, 2.6, 2.2, "ffc27d", True)
    street.box(s_of(bays[0]), 3.9, 4.6, 1.5, .3, metal("9b9d9c"), out=.75)
    # Plain pale strip where a sign would hang; no lettering or logo.
    street.panel(s_of(W/2), 4.4, 7, .6, washed("eeeae0"), .08)

    # Parapet, mechanical bulkhead toward the west, and two roof tanks.
    for wall in m.walls(tower):
        wall.box(wall.length/2, ROOF, wall.length, .28, .9, STONE, out=-.14)
    m.prism(rect(-W+.05, -W/3, -4, 4), ROOF, TOP, STONE, cap="9d9b95")
    for v in (-2.5, 2.5):
        for du in (-1.2, 1.2):
            for dv in (-1.2, 1.2):
                m.beam((-2.2+du, v+dv, ROOF), (-2.2+du, v+dv, 126), .13, metal("4f555b"), 4)
        m.column(-2.2, v, 126, 1.6, 3, metal("c9cbc8"), 14)
        m.column(-2.2, v, 129, 1.7, .7, metal("8f9496"), 14, upper=.2)
        if m.detail:
            for z in (126.5, 127.6, 128.7):
                m.column(-2.2, v, z, 1.63, .09, metal("5d6367"), 14, cap=False)
    if m.detail:
        ring = rect(-W+.4, W-.4, BACK+.4, FRONT-.4)
        m.edge(ring, ROOF+1.7, .05, metal("5f7a70"), 4)
        for wall in m.walls(ring):
            for i in range(9):
                m.beam(wall.pt(wall.length*i/8, ROOF), wall.pt(wall.length*i/8, ROOF+1.7),
                       .04, metal("5f7a70"), 4)
        for u, v in ((2.5, -2.0), (6.5, 2.0), (8.0, -3.5)):
            m.box(u, v, ROOF, 2.6, 2.0, 1.3, metal("aeb3b4"))
