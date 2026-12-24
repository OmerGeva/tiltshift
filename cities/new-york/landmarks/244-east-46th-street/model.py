"""244 East 46th Street, a narrow old-law tenement with side light courts."""
from math import hypot
from art import brick, edges, glass, metal, warm, window

PLACE = dict(name="244 East 46th Street", at=[-73.9709893, 40.7524199],
             angle=-29, group="building", view=[0, 5, 9.5, 20.2, 50, 197],
             detail=64, replace=[[0, 0, 3, 6]])

# Local +Y faces East 46th Street. The waist is the pair of light courts.
PLAN = [(-3.79, -13.6), (3.83, -13.6), (3.83, -8.52), (3.18, -7.62),
        (3.18, -3.5), (1.96, -3.5), (1.96, .15), (3, .15), (3, 6.47),
        (3.76, 7.68), (3.76, 13.42), (-3.8, 13.42), (-3.8, 7.59),
        (-3.04, 6.45), (-3.04, .13), (-1.8, .13), (-1.8, -3.5),
        (-3.02, -3.5), (-3.02, -7.45), (-3.79, -8.93)]
ROOF = 18.21
RIM = 18.72
GROUND = 4.1
FLOOR = 3.4

BRICK = brick("8f5748")
SIDE = brick("94685a")
STONE = "b9a894"
TRIM = "6f4d43"
CORNICE = metal("85685b")
IRON = metal("2d3033")
FRAME = metal("393c3e")
PANE = glass("3f4c56")
LIT = window("6b5f4d")


def inset(ring, d):
    """Move every edge inward and meet neighbours at their mitre."""
    out = []
    for i, (x, y) in enumerate(ring):
        a, b = ring[i-1], ring[(i+1) % len(ring)]
        ux, uy = x-a[0], y-a[1]
        vx, vy = b[0]-x, b[1]-y
        p, q = hypot(ux, uy), hypot(vx, vy)
        n, k = (-uy/p, ux/p), (-vy/q, vx/q)
        t = d/(1+n[0]*k[0]+n[1]*k[1])
        out.append((x+(n[0]+k[0])*t, y+(n[1]+k[1])*t))
    return out


def sash(m, wall, s, z, w, h, seed, front=False):
    paint = LIT if (seed*37+seed//4*11) % 17 < 4 else PANE
    if m.detail:
        wall.panel(s, z-.07, w+.18, h+.14, FRAME, .035)
        wall.box(s, z-.2, w+.36, .2, .15, STONE, .07)
        if front:
            wall.box(s, z+h+.07, w+.42, .2, .25, STONE, .07)
        else:
            wall.panel(s, z+h+.07, w+.2, .2, TRIM, .04)
    wall.panel(s, z, w, h, paint, .075)
    if m.detail:
        wall.panel(s, z+h*.5-.035, w, .07, FRAME, .11)


def storefront(m, wall):
    """An unlettered, estimated ground floor: house door at the hall side."""
    mid = wall.length/2
    wall.panel(mid, .05, 6.7, 3.25, FRAME, .06)
    wall.panel(1.08, .1, .95, 2.35, warm("80664a"), .12)
    for s, lit in ((2.72, False), (4.18, True)):
        wall.panel(s, .72, 1.32, 2.4, LIT if lit else PANE, .12)
    wall.panel(5.72, .1, 1.02, 2.35, LIT, .12)
    if m.detail:
        for s in (1.08, 5.72):
            wall.panel(s, 2.6, 1, .5, PANE, .12)
            wall.box(s, 0, 1.25, .4, .08, STONE, .2)
            m.light(*wall.xy(s, .6), 2.8, 2.8, "ffd09a")
        for s in (2.72, 4.18):
            wall.panel(s, .72, .055, 2.4, FRAME, .16)
            wall.panel(s, 2.35, 1.32, .055, FRAME, .16)
        wall.panel(mid, .1, 3.0, .5, TRIM, .11)
    wall.box(mid, 3.34, 7.4, .28, .46, TRIM, .13)
    wall.box(mid, 3.8, 7.56, .4, .16, STONE, .19)


def fire_escape(m, wall):
    mid, wide, deep = wall.length/2, 3.75, 1.0
    left, right = mid-wide/2, mid+wide/2
    for i in range(4):
        z = GROUND+FLOOR*i+.36
        wall.box(mid, z, wide, deep, .09, IRON, deep/2+.04)
        for h in ((.5, .92) if m.detail else (.92,)):
            m.rail([wall.pt(left, z+h, .1), wall.pt(left, z+h, deep),
                    wall.pt(right, z+h, deep), wall.pt(right, z+h, .1)],
                   .027, IRON, 4 if m.detail else 3)
        if m.detail:
            for j in range(16):
                s = left+wide*j/15
                m.beam(wall.pt(s, z, deep), wall.pt(s, z+.92, deep), .014, IRON, 3)
            for s in (left+.15, right-.15):
                m.beam(wall.pt(s, z-.55, .05), wall.pt(s, z, deep-.1), .025, IRON, 3)
        if i < 3:
            # Flights lean the same way, between adjacent landings.
            a, b = left+.55, right-.75
            for out in ((.36, .8) if m.detail else (.58,)):
                m.beam(wall.pt(a, z+.08, out), wall.pt(b, z+FLOOR, out),
                       .035, IRON, 4 if m.detail else 3)
            if m.detail:
                for j in range(1, 11):
                    s = a+(b-a)*j/11
                    wall.box(s, z+.08+(FLOOR-.08)*j/11, .2, .44, .025, IRON, .58)
    if m.detail:
        # Raised drop ladder held above the pavement.
        for s in (right-.7, right-.32):
            m.beam(wall.pt(s, 2.65, deep-.05), wall.pt(s, 5.35, deep-.05), .024, IRON, 3)
        for j in range(8):
            wall.box(right-.51, 2.8+j*.32, .38, .03, .03, IRON, deep-.05)


def cornice(m, wall):
    mid = wall.length/2
    wall.box(mid, 17.18, wall.length, .16, .13, STONE, .08)
    wall.box(mid, 17.45, wall.length, .22, 1.04, CORNICE, .11)
    wall.box(mid, 18.49, wall.length+.12, .72, .24, CORNICE, .27)
    wall.box(mid, 18.73, wall.length+.2, .9, .2, CORNICE, .32)
    for i in range(5):
        s = .24+(wall.length-.48)*i/4
        end = i in (0, 4)
        if m.detail or end:
            wall.box(s, 17.35 if end else 17.72, .32 if end else .2, .5,
                     1.14 if end else .77, CORNICE, .25)
    if m.detail:
        for i in range(4):
            s = .24+(wall.length-.48)*(i+.5)/4
            wall.panel(s, 17.72, 1.25, .5, TRIM, .25)


def roof(m):
    # The bulkhead stands in the waist by the east court. Smaller vents
    # collect to its west, leaving the front and rear roof fields open.
    m.box(.72, -2.05, ROOF, 1.95, 2.55, 2.35, SIDE, top="a5a29a", bottom=False)
    m.box(.72, -2.05, ROOF+2.35, 2.15, 2.75, .12, metal("aaa79f"))
    m.box(-1.18, -2.45, ROOF, .65, 1, 1.75, SIDE, top="6b625b", bottom=False)
    m.box(-1.0, .9, ROOF, 1.0, 1.35, .42, metal("9ba09f"), bottom=False)
    if m.detail:
        m.box(-.27, -2.05, ROOF+.08, .04, .85, 1.95, FRAME)
        m.box(-1.0, .9, ROOF+.42, .82, 1.17, .05, PANE)
        for y in (-2.7, -2.2):
            m.column(-1.18, y, ROOF+1.75, .13, .35, "99705a", 8)
        for x, y in ((-1.9, 4.1), (1.9, 2.3), (1.7, -6.8), (-1.8, -5.5)):
            m.column(x, y, ROOF, .09, .65, metal("858985"), 7)


def build(m):
    walls = m.walls(PLAN)
    for i, wall in enumerate(walls):
        wall.panel(wall.length/2, 0, wall.length, RIM, BRICK if i == 10 else SIDE, 0)
    inner = inset(PLAN, .2)
    m.cap(PLAN, RIM, STONE, holes=[inner])
    m.sides(inner[::-1], ROOF, inner[::-1], RIM, "8d7a6e")
    m.cap(inner, ROOF, "b3b0a8")

    front = walls[10]
    storefront(m, front)
    bay = front.length/4
    for f in range(4):
        z = GROUND+FLOOR*f
        for b in range(4):
            sash(m, front, bay*(b+.5), z+.72, 1, 1.95, f*4+b+3, True)
        if m.detail and f:
            front.panel(front.length/2, z+.17, front.length, .12, TRIM, .03)
    fire_escape(m, front)
    cornice(m, front)
    roof(m)

    # The narrow courts and rear get plain openings. The front flank stays blank.
    for index, count in ((0, 4), (1, 1), (3, 2), (5, 1), (7, 3)):
        wall = walls[index]
        for f in range(5):
            z = .95 if f == 0 else GROUND+FLOOR*(f-1)+.72
            for b in range(count):
                s = wall.length*(b+.5)/count
                if index == 5 and f == 0:
                    wall.panel(s, .05, 1, 2.2, FRAME, .07)
                else:
                    sash(m, wall, s, z, .9, 1.7, index*23+f*7+b*3)
