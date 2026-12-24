"""12 East 44th Street. The street front faces +Y, with No. 14 on +X and No. 10 on -X."""
from math import cos, pi, sin
from art import ashlar, brick, glass, metal, warm, window

PLACE = dict(name="12 East 44th Street", at=[-73.97916665, 40.75422597], angle=-29.05,
             group="tower", replace=[[0, 0, 5, 14]],
             view=[0, 5, 17, 20.5, 40, 209], detail=52)

W, F, B = 4.0, 13.73, -13.73      # half width, front, rear
SET = 9.4                         # face of the set-back eighth floor
PLANE = F-.3                      # window plane behind the stone piers
TERRACE, ROOF, TOP = 26.0, 30.85, 31.8
FLOORS = [10.0+3.2*i for i in range(5)]    # third to seventh
BAYS = [(1.62, 1.5), (4.0, 2.56), (6.38, 1.5)]  # narrow, wide, narrow
PIERS = [(.435, .87), (2.545, .35), (5.455, .35), (7.565, .87)]

STONE = ashlar("d3ccbc")
TRIM = "ddd7c8"
SHADE = "b3aa9a"
SIDE = brick("ab9b89")
COPING = "cbc9c0"
DECK = "8f9494"
PALE = "a8aba7"
FRAME = metal("2c3336")
DARK = glass("425863")
GREY = metal("a4abac")
WOOD = "94704f"


def pane(wall, s, z, w, h, room=None, out=.03):
    wall.panel(s, z, w, h, room or DARK, out)
    if wall.model.detail:
        for t in (s-w/2+.05, s+w/2-.05):
            wall.panel(t, z, .1, h, FRAME, out+.03)
        for y in (z, z+h*.56, z+h-.09):
            wall.panel(s, y, w, .09, FRAME, out+.03)


def shell(m):
    low = [(-W, B), (W, B), (W, PLANE), (-W, PLANE)]
    for i, wall in enumerate(m.walls(low)):
        if i == 2:
            wall.panel(wall.length/2, 0, 2*W, TERRACE, SHADE, 0)
        elif i == 0:
            wall.panel(W, 0, 2*W, ROOF, SIDE, 0)
        else:
            # The full-height flank ends at the setback. The front bay is lower.
            depth = SET-B
            rear = depth/2 if i == 1 else wall.length-depth/2
            front = (PLANE+SET)/2-B
            wall.panel(rear, 0, depth, ROOF, SIDE, 0)
            wall.panel(front if i == 1 else wall.length-front, 0, PLANE-SET, TERRACE, SIDE, 0)
    m.wall((W, SET), (-W, SET)).panel(W, TERRACE, 2*W, ROOF-TERRACE, STONE, 0)
    m.cap([(-W, SET), (W, SET), (W, PLANE), (-W, PLANE)], TERRACE, DECK)
    m.cap([(-W, B), (W, B), (W, SET), (-W, SET)], ROOF, PALE)
    # Parapets
    m.box(0, F-.15, TERRACE, 2*W, .3, .9, COPING)
    for x in (-W+.13, W-.13):
        m.box(x, (F-.3+SET)/2, TERRACE, .26, F-.3-SET, .9, COPING, bottom=False)
        m.box(x, (SET+B)/2, ROOF, .26, SET-B, TOP-ROOF, COPING, bottom=False)
    for y in (B+.13, SET-.13):
        m.box(0, y, ROOF, 2*W-.52, .26, TOP-ROOF, COPING, bottom=False)


def arch(m, wall):
    """Wide gridded lunette in a stone surround, above separate shop panes."""
    mid, r, spring, rise, top = W, 3.05, 3.35, 2.55, 6.35
    n = 14 if m.detail else 8
    curve = [(mid-r*cos(pi*i/n), spring+rise*sin(pi*i/n)) for i in range(n+1)]
    for (s, z), (t, y) in zip(curve, curve[1:]):
        m.quad(wall.pt(s, z), wall.pt(t, y), wall.pt(t, top), wall.pt(s, top), STONE)
        # Glass and reveal
        m.quad(wall.pt(s, spring, -.27), wall.pt(t, spring, -.27),
               wall.pt(t, y, -.27), wall.pt(s, z, -.27), glass("5f7d86"))
        m.quad(wall.pt(s, z, -.27), wall.pt(t, y, -.27), wall.pt(t, y), wall.pt(s, z), SHADE)
    for s in (.475, 2*W-.475):
        wall.box(s, 0, .95, .3, top, STONE, -.15, top=False)
    if m.detail:
        for i in range(1, 12):
            u = -r+2*r*i/12
            wall.panel(mid+u, spring, .13 if i in (4, 8) else .055,
                       rise*(1-(u/r)**2)**.5, metal("b9c0bd"), -.2)
        for h in (.65, 1.3, 1.95):
            wall.panel(mid, spring+h, 2*r*(1-(h/rise)**2)**.5, .06, metal("b9c0bd"), -.19)
        # Plain voussoir edge
        for (s, z), (t, y) in zip(curve, curve[1:]):
            m.beam(wall.pt(s, z, .03), wall.pt(t, y, .03), .07, TRIM, 4)
    wall.box(mid, 2.72, 2*r, .34, .63, metal("39483f"), -.1)   # blank sign band
    # Three shop panes and a separate lobby door
    for s, w, paint in ((1.9, 1.75, warm("e5c08d")), (3.8, 1.75, glass("6d7f80")),
                        (5.45, 1.25, warm("dcb27c")), (6.6, .85, glass("394b50"))):
        wall.panel(s, .35, w, 2.37, paint, -.22)
        if m.detail:
            wall.panel(s, .35, w, .1, FRAME, -.19)
            wall.panel(s-w/2, .1, .12, 2.62, FRAME, -.18)
            wall.panel(s, 2.05, w, .07, FRAME, -.19)
    # Carved band reduced to blocks under a sill cornice
    wall.box(mid, top, 2*W, .32, .75, STONE, -.14)
    wall.box(mid, 7.1, 2*W, .72, .24, TRIM, .02)
    if m.detail:
        for i in range(17):
            wall.box(.48+i*(2*W-.96)/16, 6.62, .24, .1, .36, TRIM, .06)


def front(m):
    wall = m.wall((W, F), (-W, F))
    back = m.wall((W, PLANE), (-W, PLANE))
    arch(m, wall)
    # Second floor is taller and separately framed below its cornice.
    lit = {(0, 0), (0, 1), (2, 2), (3, 0), (5, 1)}
    for s, w in PIERS:
        wall.box(s, 7.34, w, .3, TERRACE-7.34, STONE, -.15, top=False)
    for k, (z, h) in enumerate([(7.34, 2.3)]+[(z+.62, 2.3) for z in FLOORS]):
        for j, (s, w) in enumerate(BAYS):
            room = (warm("a99d88") if (k+j) % 2 else window("9aa09a")) if (k, j) in lit else None
            pane(back, s, z, w, h, room)
    for i, z in enumerate(FLOORS):
        low = z-.36 if i else 9.64
        for s, w in BAYS:
            wall.box(s, low, w+.02, .24, z+.62-low, STONE, -.18)
        if i:
            wall.box(W, z+.48, 6.6, .22, .14, TRIM, .03)
    for s, w in BAYS:
        wall.box(s, FLOORS[-1]+2.92, w+.02, .24, TERRACE-FLOORS[-1]-2.92, STONE, -.18)
    wall.box(W, 10.05, 2*W, .56, .26, TRIM, .03)
    wall.box(W, TERRACE-.2, 2*W, .5, .24, TRIM, .04)
    # Set-back eighth floor behind the terrace
    upper = m.wall((W, SET), (-W, SET))
    for j, (s, w) in enumerate(BAYS):
        pane(upper, s, 26.95, w, 2.45, warm("a99d88") if j == 2 else None)


def flanks(m):
    # Only floors above No. 14 have an exposed east side.
    east = m.wall((W, B), (W, F))
    for k, z in enumerate((20.55, 23.75, 26.95)):
        for j, y in enumerate((-10.4, -5.6, -.8, 4.0, 7.3, 11.6)):
            if k == 2 and y > SET:
                continue
            on = (k*5+j*3) % 11 == 4
            pane(east, y-B, z, 1.25, 2.05, window("9aa09a") if on else None)
    rear = m.wall((-W, B), (W, B))
    for k in range(8):
        z = 1.2 if k == 0 else 7.4 if k == 1 else FLOORS[k-2]+.75 if k < 7 else 26.95
        for j, s in enumerate((1.6, 4.0, 6.4)):
            on = (k*4+j*5) % 13 == 3
            pane(rear, s, z, 1.35, 2.05, warm("a99d88") if on else None)


def tank(m, x, y):
    for dx in (-.85, .85):
        for dy in (-.85, .85):
            m.box(x+dx, y+dy, ROOF, .16, .16, 2.5, FRAME, top=False, bottom=False)
    m.box(x, y, ROOF+2.5, 2.25, 2.25, .18, FRAME)
    n = 16 if m.detail else 10
    m.column(x, y, ROOF+2.68, 1.32, 2.9, WOOD, n, 1.25, cap=False)
    m.column(x, y, ROOF+5.55, 1.45, .85, "b88a5e", n, 0)
    if m.detail:
        for h in (.35, 1.05, 1.8, 2.5):
            m.column(x, y, ROOF+2.68+h, 1.335, .06, "5f4b3a", n, cap=False)
        for s in (-1, 1):
            m.beam((x-.85*s, y+.85, ROOF+.1), (x+.85*s, y+.85, ROOF+2.4), .04, FRAME, 4)
            m.beam((x+.85, y-.85*s, ROOF+.1), (x+.85, y+.85*s, ROOF+2.4), .04, FRAME, 4)


def roof(m):
    # Long front bulkhead, tank and rear bulkhead line the west side.
    m.box(-2.25, 6.1, ROOF, 2.6, 5.2, 2.6, SIDE, top=DECK, bottom=False)
    m.box(-2.2, -3.1, ROOF, 2.5, 3.5, 2.3, SIDE, top="6f7576", bottom=False)
    tank(m, -2.05, .95)
    for i in range(4):
        x = -2.55+i*1.55
        m.box(x, -6.5, ROOF+.25, 1.05, 1.0, .95, GREY)
        if m.detail:
            m.column(x, -6.5, ROOF+1.2, .37, .06, FRAME, 10)
    if m.detail:
        m.box(.2, -6.5, ROOF, 6.2, .14, .25, FRAME)
        m.box(-.93, 5.2, ROOF, .06, 1.0, 2.05, metal("5f696c"))
        m.column(2.8, -10.6, ROOF, .22, 1.0, GREY, 8)
        m.box(2.0, 1.8, ROOF, 1.1, 1.1, .3, GREY, bottom=False)


def flag(m):
    # Plain blue house flag. The real lettering is intentionally omitted.
    a, b = (.7, F, 7.6), (.7, F+3.3, 9.5)
    m.beam(a, b, .05, metal("dfe2e0"), 5 if m.detail else 3)
    p, q = (.7, F+1.55, 8.42), (.7, F+3.15, 9.34)
    low, end = (.7, F+1.55, 6.3), (.7, F+3.15, 6.9)
    m.quad(p, low, end, q, "3158a6")
    m.quad(q, end, low, p, "3158a6")


def build(m):
    shell(m)
    front(m)
    flanks(m)
    roof(m)
    flag(m)
