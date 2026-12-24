"""Six-storey brick apartment slab of the Methunion Manor cooperative.

Local X runs north-east along Columbus Avenue. The avenue is on the -Y side
and the parking court on +Y. The outline, roof level and stair bulkhead are
survey measurements. Bays, joinery and planting are original estimates.
"""
from art import brick, ceramic, glass, metal, rectangle, warm, window
from details import shrub

W, D, ROOF = 60.39, 10.68, 17.4
PLACE = dict(name="Methunion Manor, 2A Yarmouth Street",
             at=[-71.07633259, 42.34523930], angle=47.6038, group="building",
             view=[0, 0, 8, 18.75, 58, -18], detail=60,
             replace=[rectangle(0, 0, 58, 8.8)])

RED = brick("b57964")
SHAFT = brick("a86f5d")
SILL = "cfc4b1"
FRAME = metal("d3d5d0")
SLEEVE = metal("6d6c68")
COPING = metal("8b8f8e")
DECK = "5c6263"
IRON = metal("30383a")
DARK = [glass("40535b"), glass("485d64"), glass("3b4c55")]
LAMPLIT = [window("8d7a5c"), window("7f7567"), window("93805f")]

FLOORS, FIRST, STEP = 6, 1.22, 2.74
WIDE, MIDDLE, SMALL = (2.15, 1.42), (1.42, 1.42), (.98, 1.18)
HEAD = 1.42                     # all heads align, small openings have raised sills
SLOT = (-2.86, -1.72, .42)      # narrow full-height reveal beneath the stair shaft

AVENUE = [(-27.75, WIDE), (-24.35, SMALL), (-20.75, WIDE), (-16.9, SMALL),
          (-13.7, SMALL), (-9.75, MIDDLE), (-6.1, WIDE),
          (.95, WIDE), (4.6, MIDDLE), (8.9, SMALL), (12.1, SMALL),
          (16.35, WIDE), (20.25, SMALL), (24.1, WIDE), (27.85, SMALL)]
# The court side is a simpler estimate with a stair window opposite the entry.
COURT = [(-27.4, SMALL), (-23.6, WIDE), (-19.4, MIDDLE), (-15.1, WIDE),
         (-11.3, SMALL), (-7.2, WIDE), (-2.3, SMALL), (2.6, WIDE),
         (6.8, SMALL), (10.7, WIDE), (15.1, MIDDLE), (19.4, WIDE),
         (23.5, SMALL), (27.4, SMALL)]


def opening(m, w, s, floor, size, seed):
    """One room, with the same occupied panes in both levels of detail."""
    width, height = size
    z = FIRST + floor*STEP + HEAD - height
    occupied = (seed*37 + floor*61 + seed*floor*17) % 100 < 23
    pane = (LAMPLIT if occupied else DARK)[(seed + 2*floor) % 3]
    if not m.detail:
        w.panel(s, z, width, height, pane, .05)
        return
    w.panel(s, z, width, height, FRAME, .035)
    leaves = 2 if width > 1.2 else 1
    leaf = (width - .08*(leaves+1))/leaves
    for i in range(leaves):
        x = s - width/2 + .08 + leaf/2 + i*(leaf+.08)
        low = height*.47
        # In a pair only one leaf may be lit, as if a curtain covers the other.
        tint = pane if i == 0 or (seed+floor) % 2 else DARK[(seed+floor) % 3]
        w.panel(x, z+.08, leaf, low-.08, tint, .075)
        w.panel(x, z+low+.07, leaf, height-low-.15, tint, .075)
    w.box(s, z-.13, width+.18, .2, .13, SILL, .07)
    if size is WIDE:
        w.panel(s, z-.52, .74, .36, SLEEVE, .05)


def shell(m):
    x, y = W/2, D/2
    a, b, inset = SLOT
    ring = [(-x, -y), (a, -y), (a, -y+inset), (b, -y+inset), (b, -y),
            (x, -y), (x, y), (-x, y)]
    m.prism(ring, -.45, ROOF-.16, RED, cap=False)
    m.cap(ring, ROOF-.16, DECK)
    # Low metal gravel stop, as thin as it appears from overhead.
    for sx, sy, w, d in [(0, y-.13, W+.08, .26), (x-.13, 0, .26, D-.52),
                         (-x+.13, 0, .26, D-.52),
                         ((-x+a)/2, -y+.13, a+x, .26),
                         ((x+b)/2, -y+.13, x-b, .26)]:
        m.box(sx, sy, ROOF-.3, w, d, .3, COPING, bottom=False)


def bulkhead(m):
    # Survey: a 23.4 m shaft beside a broader 22.2 m stair and lift head.
    a, b, inset = SLOT
    base = ROOF-.16
    low = [(b, -5.05), (.49, -5.05), (.49, -.78), (-2.18, -.78), (-2.18, -2.33), (b, -2.33)]
    m.prism(low, base, 22.2, SHAFT, cap=DECK)
    m.box((-2.82+b)/2, (-D/2+inset-2.33)/2, base, b+2.82, D/2-inset-2.33,
          23.4-base, SHAFT, top=DECK, bottom=False)
    if m.detail:
        m.box((b+.49)/2, -5.0, 22.2, .49-b, .16, .14, COPING, bottom=False)
        m.box(.42, -2.9, 22.2, .16, 4.1, .14, COPING, bottom=False)
        rear = m.wall((.49, -.78), (-2.18, -.78))
        rear.panel(1.35, base+.12, .95, 2.05, metal("717a7a"), .04)


def entrance(m, w):
    s = W/2 - 2.29
    w.panel(s, .12, 2.5, 2.42, metal("4e5353"), .05)
    for i in (-1, 1):
        w.panel(s+i*.59, .24, 1.02, 2.12, warm("8c7657") if i < 0 else DARK[0], .085)
    # Plain red fabric canopy without its lettering.
    cloth = ceramic("a63c40")
    r0, r1 = s-1.75, s+1.75
    m.quad(w.pt(r0, 2.95, 1.75), w.pt(r1, 2.95, 1.75), w.pt(r1, 3.62, .06), w.pt(r0, 3.62, .06), cloth)
    m.quad(w.pt(r0, 2.5, 1.75), w.pt(r1, 2.5, 1.75), w.pt(r1, 2.95, 1.75), w.pt(r0, 2.95, 1.75), cloth)
    m.quad(w.pt(r0, 2.5, .06), w.pt(r0, 2.5, 1.75), w.pt(r0, 2.95, 1.75), w.pt(r0, 3.62, .06), cloth)
    m.quad(w.pt(r1, 2.5, 1.75), w.pt(r1, 2.5, .06), w.pt(r1, 3.62, .06), w.pt(r1, 2.95, 1.75), cloth)
    m.quad(w.pt(r1, 2.5, .06), w.pt(r1, 2.5, 1.75), w.pt(r0, 2.5, 1.75), w.pt(r0, 2.5, .06), "6f3435")
    w.box(s, -.3, 3.3, 1.5, .42, "bcb5a7", .8)
    m.light(*w.pt(s, 2.3, 1.1), 4.2, "ffc489")
    if m.detail:
        for r in (r0+.08, r1-.08):
            m.beam(w.pt(r, .1, 1.66), w.pt(r, 2.55, 1.66), .035, IRON, 4)


def forecourt(m):
    # Narrow planted strip, kept close to the wall and clear of the pavement.
    y = -D/2 - 1.32
    for a, b in ((-29.8, -5.0), (.4, 29.8)):
        m.box((a+b)/2, y, -.3, b-a, .2, .86, RED, top=SILL, bottom=False)
        m.box((a+b)/2, y+.68, -.3, b-a, 1.16, .72, "6b6248", bottom=False)
        if not m.detail:
            m.box((a+b)/2, y+.7, .42, b-a-.8, .62, .5, "5a8350", bottom=False)
            continue
        for z in (.68, 1.3):
            m.beam((a, y, z), (b, y, z), .025, IRON, 4)
        n = round((b-a)/.62)
        for i in range(n+1):
            x = a+(b-a)*i/n
            m.beam((x, y, .55), (x, y, 1.38), .034 if i % 4 == 0 else .015, IRON, 3)
        n = round((b-a)/1.7)
        for i in range(n):
            m_x = a+(b-a)*(i+.5)/n
            shrub(m, m_x, y+.72, .4, .4+.07*(i*5 % 3),
                  ("55814a", "648d52", "4a7446")[i % 3], 7)


def rooftop(m):
    base = ROOF-.16
    # The two pale exhaust units seen near the ends in both survey years.
    for x in (-20.2, 20.4):
        m.box(x, .2, base, .92, .92, .56, metal("c9ccc8"), bottom=False)
        m.box(x, .2, base+.56, 1.1, 1.1, .12, metal("dde0dc"))
    if not m.detail:
        return
    for x in (-20.2, 20.4):
        m.column(x, .2, base+.68, .3, .24, metal("a4aaa8"), 8)
    m.box(2.35, 1.1, base, .55, .55, .42, metal("bcc0bd"), bottom=False)
    for x, y in ((-24, -2.6), (-13.4, -3.4), (-8.1, -3.5), (8.9, -3), (14.8, 2.7), (25, -2.9)):
        m.column(x, y, base, .1, .58, metal("7b8281"), 6)
    # A pale low bowed line at the court edge is visible from above.
    path = [(-4.7, 4.45, base+.17), (-3.4, 3.98, base+.17), (-2, 3.8, base+.17),
            (-.6, 3.98, base+.17), (.6, 4.45, base+.17)]
    m.rail(path, .055, "d8d4c6", 4)
    for x, y, _ in (path[0], path[-1]):
        m.box(x, y, base, .36, .36, .3, "d8d4c6", bottom=False)


def build(m):
    x, y = W/2, D/2
    shell(m)
    avenue = m.wall((-x, -y), (x, -y))
    court = m.wall((x, y), (-x, y))
    for i, (s, size) in enumerate(AVENUE):
        for floor in range(FLOORS):
            opening(m, avenue, x+s, floor, size, i+3)
    for i, (s, size) in enumerate(COURT):
        for floor in range(FLOORS):
            if floor == 0 and s == -2.3:
                continue
            opening(m, court, x-s, floor, size, i+29)
    # Quiet brick ends with one estimated corridor window per floor.
    for j, end in enumerate((m.wall((x, -y), (x, y)), m.wall((-x, y), (-x, -y)))):
        for floor in range(FLOORS):
            opening(m, end, D/2, floor, SMALL, 53+j*6)
    court.panel(x+2.3, .05, 1.1, 2.15, metal("596160"), .05)
    entrance(m, avenue)
    bulkhead(m)
    forecourt(m)
    rooftop(m)
