"""Academic Center Auditorium (FAC 21) · University of Texas at Austin."""
from art import ashlar, edges, glass, metal, scale, warm

# Municipal outline 504223 in local metres, counterclockwise. Two survey
# vertices that fall along straight walls are left out.
PLAN = [(12.8, 4.2), (6.3, 12.0), (-4.1, 12.9), (-11.85, 6.45),
        (-12.8, -4.0), (-6.2, -11.9), (4.1, -12.9), (11.9, -6.2)]
# Lidar heights above the median ground return, 181.11 m.
ROOF, RIM = 8.54, 8.76
EAST, WEST = 7, 3
# Five low roof units, x, y, side, height above the deck.
UNITS = [(-3.3, -6.1, 1.5, 1.1), (-2.9, 6.1, 1.5, 1.05), (2.9, -6.6, 1.5, 1.2),
         (3.9, 5.4, 1.6, .85), (1.9, -.3, 1.2, 1.15)]

PLACE = dict(name="Academic Center Auditorium", at=[-97.740778, 30.2864812], angle=0,
             group="attraction", view=[0, 0, 4, 19.4, 48, 18], detail=52,
             replace=[[0, 0, 3, 3]], anchor=[0, 0, 11])


def entrance(m, f, z):
    """Glazed lobby doors in a dark reveal below a thin lintel."""
    s = f.length/2
    frame = metal("4b4a45")
    f.panel(s, z-1.2, 5.0, 4.15, "5b554c", .05)
    for i in range(4):
        lamp = i in (1, 2)
        f.panel(s+(i-1.5)*1.16, z+.08, 1.04, 2.3, warm("56666a") if lamp else glass("3f5159"), .1)
    f.box(s, z+2.95, 5.5, .62, .24, "d8cfbd", .3)
    f.box(s, z-1.2, 5.5, 1.3, 1.2, "c6baa5", .62)
    if m.detail:
        for i in range(5):
            f.box(s+(i-2)*1.16, z, .1, .12, 2.42, frame, .12)
        f.box(s, z+2.4, 4.74, .12, .1, frame, .12)
        m.light(*f.pt(s, z+2.6, 1.1), 3.6, "ffd9a0")


def build(m):
    stone = ashlar("e2dac9")
    trim = "eee8db"
    joint = "c5bcaa"
    m.prism(PLAN, -3.6, RIM, stone, cap=False)
    # A pale coping around a gravel deck set just below it.
    inner = scale(PLAN, .955)
    for (a, b), (c, d) in zip(edges(PLAN), edges(inner)):
        m.quad((*a, RIM), (*b, RIM), (*d, RIM), (*c, RIM), trim)
        m.quad((*d, ROOF), (*c, ROOF), (*c, RIM), (*d, RIM), trim)
    m.cap(inner, ROOF, "a99a88")
    for k, f in enumerate(m.walls(PLAN)):
        f.box(f.length/2, RIM-.5, f.length+.05, .16, .34, trim, .08)
        if m.detail:
            n = 4
            for i in range(1, n):
                s = i*f.length/n
                low = 4.2 if k in (EAST, WEST) else -3.4
                f.panel(s, low, .08, RIM-.55-low, joint, .03)
    walls = m.walls(PLAN)
    entrance(m, walls[EAST], 1.2)
    entrance(m, walls[WEST], .2)
    for x, y, w, h in UNITS:
        m.box(x, y, ROOF, w, w, h, metal("d3d3cc"), -.085, top="e4e3dc", bottom=False)
        if m.detail:
            m.box(x, y, ROOF, w+.3, w+.3, .16, metal("8d8b84"), -.085, bottom=False)
