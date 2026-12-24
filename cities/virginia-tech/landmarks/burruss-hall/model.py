"""Burruss Hall · Virginia Tech, Blacksburg.

Local -Y is the Drillfield front. Heights are lidar elevations less 630.04 m,
the pack's ground elevation at the model origin. Window and carving layout is
designed by eye around those measured roofs, walls and parapets.
"""
from math import hypot
from art import ashlar, glass, lit, metal, rectangle, shingle, window

PLACE = dict(name="Burruss Hall", at=[-80.4236955, 37.2290111], angle=43,
             group="attraction", order=1, view=[0, -14, 7, 18.45, 58, -22],
             detail=62, replace=[], anchor=[0, -41.3, 31])

STONE = ashlar("bdb5a3")
DARKER = ashlar("aaa394")
TRIM = "ddcfae"
LIME = ashlar("dccdaa")
SLATE = shingle("59616a")
DECK = "66696c"
AUDI = "5b5f63"
DARK = glass("43525d")
ROOM = window("7b776b")
LEAD = "8f9791"
DOOR = "6b3428"
IRON = metal("3a3d3c")
COPPER = metal("7fa394")
BASE = -3.4

# Outside of the connected building, counterclockwise from the southwest gable.
PLAN = [(-35.1,-41.5),(-27.3,-41.5),(-27.3,-40.65),(27.3,-40.65),(27.3,-41.5),
        (35.1,-41.5),(35.1,-5),(31.1,-5),(31.1,30),(33.2,30),(33.2,35),(31.1,35),
        (31.1,51.5),(5.1,51.5),(5.1,52),(-4.4,52),(-4.4,51.5),(-30.2,51.5),
        (-30.2,35),(-32.2,35),(-32.2,30),(-30.8,30),(-30.8,-5),(-35.1,-5)]


def inset(ring, d):
    """Move each side of a right-angled counterclockwise ring inward."""
    out = []
    for i, (x, y) in enumerate(ring):
        dx = dy = 0
        for (a, b), (c, e) in ((ring[i-1], ring[i]), (ring[i], ring[(i+1) % len(ring)])):
            n = hypot(c-a, e-b)
            dx -= d*(e-b)/n
            dy += d*(c-a)/n
        out.append((x+dx, y+dy))
    return out


def parapet(m, ring, z, top, deck, wall, coping, roof, thick=.45, holes=()):
    """Outer wall, coping ring, inner face and a recessed roof deck."""
    inner = inset(ring, thick)
    m.sides(ring, z, ring, top, wall)
    m.cap(ring, top, coping, [inner[::-1]])
    m.sides(inner[::-1], deck, inner[::-1], top, wall)
    m.cap(inner, deck, roof, [h[::-1] for h in holes])


def occupied(face, floor, bay):
    n = (face*73856093) ^ (floor*19349663) ^ (bay*83492791)
    n = (n ^ (n >> 13))*1274126177 & 0xffffffff
    return (n ^ (n >> 16)) % 100 < 22


def casement(w, s, z, width, h, lights, on, arched=False, out=.06):
    """Limestone surround, leaded panes, stone mullions and one transom."""
    m = w.model
    w.panel(s, z-.2, width+.44, h+.42, TRIM, out)
    pane = ROOM if on else DARK
    if arched:
        w.arch(s, z, width, h, pane, out+.05, 8 if m.detail else 4)
    else:
        w.panel(s, z, width, h, pane, out+.05)
    if m.detail:
        for i in range(1, lights):
            w.panel(s+width*(i/lights-.5), z, .13, h-(.3 if arched else 0), TRIM, out+.1)
        w.panel(s, z+h*.64, width, .12, TRIM, out+.11)


def floors(m, w, k, start, stop, n, lights=3, width=2.15, arched=True, levels=(0, 1, 2)):
    for f in levels:
        z, h = ((.75, 2.5), (4.85, 2.55), (9.0, 2.25))[f]
        for i in range(n):
            s = start+(stop-start)*(i+.5)/n
            if f == 0 and arched:
                # Flat-pointed ground floor heads, drawn with a low arch.
                w.panel(s, z-.2, width+.44, h+.1, TRIM, .06)
                pane = ROOM if occupied(k, f, i) else DARK
                w.panel(s, z, width, h-.45, pane, .11)
                a, b = width/2, z+h-.45
                if m.detail:
                    m.quad(w.pt(s-a-.22, b+.15, .06), w.pt(s+a+.22, b+.15, .06),
                           w.pt(s+a*.5, b+.76, .06), w.pt(s-a*.5, b+.76, .06), TRIM)
                m.quad(w.pt(s-a, b, .11), w.pt(s+a, b, .11),
                       w.pt(s+a*.5, b+.48, .11), w.pt(s-a*.5, b+.48, .11), pane)
                if m.detail:
                    for j in range(1, lights):
                        w.panel(s+width*(j/lights-.5), z, .13, h-.06, TRIM, .16)
                    w.panel(s, z+1.45, width, .12, TRIM, .17)
            else:
                casement(w, s, z, width, h, lights, occupied(k, f, i))


def merlons(m, w, top, n, width=.95):
    """Raised blocks along the shallow battlements, with blank stone shields."""
    for i in range(n):
        s = w.length*(i+.5)/n
        m.box(*w.xy(s, -.2), top-.8, width, .5, 1.0, TRIM, w.angle, bottom=False)


def slope_box(m, y0, y1, top_x, top_z, foot_x, foot_z, crown):
    """The auditorium: a very low crowned deck between two steep slate aprons."""
    pts = [(-foot_x, foot_z), (-top_x, top_z), (0, crown), (top_x, top_z), (foot_x, foot_z)]
    paints = [SLATE, AUDI, AUDI, SLATE]
    for (a, b), c in zip(zip(pts, pts[1:]), paints):
        m.quad((a[0], y0, a[1]), (b[0], y0, b[1]), (b[0], y1, b[1]), (a[0], y1, a[1]), c)
    for y, flip in ((y0, False), (y1, True)):
        poly = [(x, y, z) for x, z in pts]
        for i in range(1, 4):
            a, b, c = poly[0], poly[i], poly[i+1]
            m.tri(*((a, b, c) if flip else (a, c, b)), STONE)


def tower(m):
    # Battered lower shaft, string course, then a recessed centre between piers.
    m.box(0, -41.4, BASE, 13.3, 13.0, 16.1-BASE, STONE)
    m.box(0, -41.4, 16.1, 13.5, 13.2, .35, TRIM)
    m.box(0, -41.3, 16.45, 11.5, 11.5, 24.9-16.45, STONE, top=DECK)
    # Low parapets linking the turrets.
    for x, y, a, b in ((0,-46.85,3.9,.45),(0,-35.75,3.9,.45),(-5.5,-41.3,.45,4.2),(5.5,-41.3,.45,4.2)):
        m.box(x, y, 24.6, a, b, 1.4, STONE, top=TRIM)
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = sx*4.05, -41.3+sy*4.1
            m.box(x, y, 16.45, 4.25, 4.0, 24.6+1.1-16.45, STONE)
            m.box(x, y, 25.7, 4.35, 4.1, .24, TRIM)
            ring = rectangle(x, y, 3.95, 3.75)
            # The rear left turret has a higher deck than the other three.
            parapet(m, ring, 25.94, 29.2, 27.2 if (sx, sy) == (-1, 1) else 25.98,
                    STONE, TRIM, DECK, .42)
            if m.detail:
                for w in m.walls(ring):
                    for j in (-1, 0, 1):
                        w.panel(w.length/2+j*1.0, 28.1, .15, 1.09, "4c4e50", .03)
                    w.box(w.length/2, 28.0, w.length+.08, .1, .1, TRIM, .02)
            # Blind tracery in the two outward faces of each corner pier.
            for w, outward in zip(m.walls(rectangle(x, y, 4.25, 4.0)), (sy<0, sx>0, sy>0, sx<0)):
                if not outward:
                    continue
                c = w.length/2
                if m.detail:
                    w.box(c, 22.0, 3.0, .3, .18, TRIM, .1)
                    for j in (-1, 0, 1):
                        w.arch(c+j*.92, 22.2, .56, 3.3, TRIM, .05, 6)
                        w.panel(c+j*.92, 22.5, .13, 2.5, "b9a986", .09)
                    w.box(c, 16.4, 1.9, .5, 4.1, STONE, .12)
                    w.box(c, 20.5, 2.1, .6, .22, TRIM, .14)
                    w.arch(c, 17.5, .42, 2.3, TRIM, .42, 6)
                else:
                    for j in (-1, 0, 1):
                        w.panel(c+j*.92, 22.2, .56, 3.3, TRIM, .05)
                    w.box(c, 16.4, 1.9, .5, 4.1, STONE, .12)
    # Recessed centre bays on all four sides.
    core = rectangle(0, -41.3, 11.5, 11.5)
    for k, w in enumerate(m.walls(core)):
        c = w.length/2
        if k != 2:
            casement(w, c, 17.2, .95, 2.1, 2, k == 1)
        w.panel(c, 20.1, 3.0, 3.1, TRIM, .06)
        w.panel(c, 23.55, 3.4, 2.1, TRIM, .06)
        if m.detail:
            w.panel(c, 20.5, 2.2, 2.3, "c9b991", .1)
            for j in range(-2, 3):
                w.arch(c+j*.62, 23.65, .4, 1.75, "b9a986", .1, 5)
            w.box(c, 23.3, 3.5, .24, .16, DARKER, .12)
    # Front of the lower shaft, with paired full-height buttresses.
    f = m.wall((-6.65, -47.9), (6.65, -47.9))
    c = f.length/2
    for s in (-1, 1):
        f.box(c+s*4.0, 11.4, 2.7, .7, 4.7, STONE, .1)
        f.box(c+s*4.0, 16.1, 2.9, .85, .34, TRIM, .1)
    casement(f, c, 13.0, 2.4, 2.5, 3, True, out=.08)
    if m.detail:
        f.box(c, 15.65, 2.9, .2, .5, TRIM, .1)
    portal(m, f, c)


def portal(m, f, c):
    """Pale carved frontispiece, great arched window and recessed doors."""
    f.box(c, BASE, 12.6, .5, 11.5-BASE, LIME, .25)
    for s in (-1, 1):
        for u, w in ((5.55, 1.1), (2.65, .9)):
            f.box(c+s*u, BASE, w, .5, 11.9-BASE, LIME, .72)
        f.box(c+s*4.1, 6.3, 3.9, .75, .3, TRIM, .85)
        if m.detail:
            # Blank canopied niches and slender blind panels.
            f.arch(c+s*4.1, 7.2, 1.05, 3.9, "c5b58f", .56, 6)
            f.panel(c+s*4.1, 7.3, .14, 3.2, TRIM, .6)
            f.box(c+s*4.1, 5.0, .8, .6, 1.1, TRIM, .75)
            f.box(c+s*4.1, 2.3, .34, .34, .85, IRON, .85)
            f.panel(c+s*4.1, 2.45, .2, .55, lit("ffc779"), 1.03)
            f.box(c+s*5.55, 11.9, .5, .4, .45, TRIM, .72)
            f.box(c+s*2.65, 11.9, .45, .4, .45, TRIM, .72)
    f.box(c, 10.6, 4.4, .3, .8, TRIM, .6)
    f.box(c, 6.4, 4.4, .55, .35, TRIM, .75)
    # Window over the entrance.
    f.panel(c, 6.9, 4.1, 3.6, TRIM, .56)
    a = 1.72
    def head(half, z, rise, tint, out):
        pts = [(-1, 0), (-.72, .62), (-.3, .95), (.3, .95), (.72, .62), (1, 0)]
        for i in range(1, 5):
            m.tri(*[f.pt(c+half*u, z+rise*v, out) for u, v in (pts[0], pts[i+1], pts[i])], tint)
    f.panel(c, 7.1, 2*a, 2.1, ROOM, .62)
    head(a, 9.2, 1.1, ROOM, .62)
    if m.detail:
        for j in range(-2, 3):
            f.panel(c+j*.6, 7.1, .11, 2.95 if j else 3.1, TRIM, .67)
        f.panel(c, 8.85, 2*a, .13, TRIM, .68)
    # Doorway. A broad moulded arch over dark red-brown timber.
    f.panel(c, 0, 4.4, 4.2, TRIM, .56)
    head(2.2, 4.2, 1.1, TRIM, .56)
    f.panel(c, 0, 3.5, 3.9, DOOR, .62)
    head(1.75, 3.9, .85, DOOR, .62)
    f.panel(c, 3.15, 3.2, .85, ROOM, .66)
    if m.detail:
        for j in range(-3, 4):
            f.panel(c+j*.46, 3.1, .09, .95, DOOR, .7)
        for j in (-1.5, -.5, .5, 1.5):
            f.panel(c+j*.8, .85, .4, 1.6, DARK, .67)
        f.panel(c, 0, .07, 3.0, "3d211c", .69)
    for s in (-1, 1):
        m.light(*f.pt(c+s*4.1, 2.7, 1.3), 6.5, "ffc27a")


def shoulders(m):
    for s in (-1, 1):
        ring = rectangle(s*9.0, -40.8, 5.0, 5.0)
        parapet(m, ring, BASE, 16.4, 15.8, STONE, TRIM, DECK, .4)
        w = m.wall((s*9.0-2.5, -43.3), (s*9.0+2.5, -43.3))
        for f, (z, h, width) in enumerate(((.9, 2.4, 1.35), (5.0, 2.2, 1.35), (9.5, 2.1, .85))):
            casement(w, 2.5+s*.25, z, width, h, 2, f == (1 if s < 0 else 0))
        w.box(2.5+s*2.25, BASE, .7, .7, 12.4-BASE, STONE, .2, top=TRIM)
        if m.detail:
            w.box(2.5, 15.0, 5.1, .16, .16, TRIM, .04)
            w.box(2.5, 3.95, 5.1, .16, .2, TRIM, .04)


def gable(m, s):
    """End pavilion: steep cross gable, coping, finial and a two-storey oriel."""
    x, half, eave, ridge = s*31.2, 3.9, 13.25, 17.2
    y0, y1 = -41.5, -27.0
    for t in (-1, 1):
        a, b = (x+t*half, 13.3), (x, ridge)
        q = [(a[0],y0+.4,a[1]),(a[0],y1,a[1]),(b[0],y1,b[1]),(b[0],y0+.4,b[1])]
        m.quad(*(q if t > 0 else q[::-1]), SLATE)
    m.tri((x+half,y1,eave),(x-half,y1,eave),(x,y1,ridge), STONE)
    # Thick front gable standing a little above the slate.
    top = 17.75
    for y, flip in ((y0, 0), (y0+.45, 1)):
        p = [(x-half,y,eave-.1),(x+half,y,eave-.1),(x,y,top)]
        m.tri(*(p[::-1] if flip else p), STONE)
    for t in (-1, 1):
        p = [(x+t*half,y0,eave),(x+t*half,y0+.45,eave),(x,y0+.45,top),(x,y0,top)]
        m.quad(*(p if t > 0 else p[::-1]), TRIM)
        m.box(x+t*(half-.2), y0+.22, eave-.8, .6, .7, 1.1, TRIM)
    m.column(x, y0+.22, top-.1, .24, .95, TRIM, 6, .08)
    w = m.wall((x-half, y0), (x+half, y0))
    w.box(half, 12.45, 2*half, .45, .71, STONE, -.225)
    casement(w, half, 9.0, 2.2, 2.2, 3, s > 0)
    w.box(half, BASE, 3.7, .9, 8.2-BASE, STONE, .45, top=DECK)
    w.box(half, 7.75, 3.9, 1.05, .5, TRIM, .5)
    for f, z in enumerate((.9, 4.9)):
        casement(w, half, z, 2.7, 2.35, 4, occupied(3+s, f, 1), out=.96)
    w.panel(half, 13.2, .55, 2.0, TRIM, .05)
    if m.detail:
        w.box(half, 3.95, 3.85, 1.0, .2, TRIM, .47)
        w.panel(half, 13.4, .28, 1.5, DARK, .09)


def roofs(m):
    # Slate ranges on either side meet behind the tower.
    y0, yr, y1 = -40.25, -34.5, -28.6
    m.quad((-31.2,y0,12.6),(31.2,y0,12.6),(31.2,yr,17.2),(-31.2,yr,17.2), SLATE)
    m.quad((31.2,y1,12.3),(-31.2,y1,12.3),(-31.2,yr,17.2),(31.2,yr,17.2), SLATE)
    m.wire((-31.2,yr,17.22),(-6.6,yr,17.22), .1, LEAD)
    m.wire((6.6,yr,17.22),(31.2,yr,17.22), .1, LEAD)
    for s in (-1, 1):
        gable(m, s)
    # Flat link and auditorium, with the parapets measured at either end.
    m.box(0, -30.3, 12.0, 28.6, 5.0, 4.36, STONE, top=AUDI)
    slope_box(m, -27.6, 20.6, 15.1, 16.35, 22.2, 12.0, 16.7)
    m.box(0, -27.6, 12.0, 28.6, .5, 5.55, STONE, top=TRIM)
    m.box(0, 20.85, 12.0, 30.4, .5, 5.45, STONE, top=TRIM)
    if m.detail:
        # Low ribs on the auditorium roof covering.
        for x in (-10, -5, 5, 10):
            m.wire((x,-27.2,16.72-.35*abs(x)/15.1),(x,20.5,16.72-.35*abs(x)/15.1), .05, "777b7e")
    # Lower stage house and penthouses on the 1968 rear addition.
    parapet(m, rectangle(.5, 26.8, 33.4, 11.4), 11.0, 13.1, 12.75, STONE, TRIM, AUDI, .4)
    for x, y, w, d, top in ((-1.75, 37.8, 9.0, 11.4, 15.1), (27.25, -14.5, 6.0, 11.0, 15.15),
                            (-24.25, -23.5, 6.0, 9.0, 15.25), (-19.5, 31.8, 4.4, 2.4, 14.6)):
        m.box(x, y, 11.9, w, d, top-11.9, DARKER, top=DECK)
        m.box(x, y, top-.02, w+.2, d+.2, .16, TRIM, top=DECK)
        if m.detail:
            for i in (-1, 1):
                m.box(x+i*w*.24, y-d/2, 12.5, w*.28, .1, 1.3, IRON)
    # Air handlers beside the rear penthouse and round copper roof vents.
    m.box(-12.9, 37.6, 12.0, 3.9, 6.0, 1.7, "b4babb", top="9ea5a7")
    if m.detail:
        for i in range(3):
            m.column(-12.9, 35.6+2*i, 13.7, .72, .16, IRON, 10)
        for x, y in ((8, 40), (14, 44), (22, 39), (-22, 43), (-26, 12), (27, 14), (26, 2)):
            m.box(x, y, 12.0, 1.1, 1.1, .75, "a9afb0")
    for x, y, z in VENTS:
        m.column(x, y, z-2.6, 1.05, 1.9, COPPER, 10 if m.detail else 6, cap=False)
        m.column(x, y, z-.7, 1.3, .7, COPPER, 10 if m.detail else 6, .3)


# Measured tops of the round vents rising through the front slopes.
VENTS = [(-19.5, -31.0, 17.2), (19.4, -31.0, 17.25), (13.9, -26.4, 17.7)]


def shell(m):
    courts = [rectangle(-18.6, 25.6, 4.0, 9.0), rectangle(19.4, 25.6, 4.0, 9.0)]
    parapet(m, PLAN, BASE, 12.45, 12.0, STONE, TRIM, DECK, .45, courts)
    for ring in courts:
        m.sides(ring[::-1], 11.05, ring[::-1], 12.0, DARKER)
        m.cap(ring, 11.05, DECK)
    for k, w in enumerate(m.walls(PLAN)):
        # The front and rear blocks have taller parapets than the middle.
        top = 12.45 if k in (7, 8, 22) else 13.3 if k in (2, 5, 6, 23) else 12.95
        if k == 2:
            for s in (7.9, w.length-7.9):
                w.box(s, 12.45, 15.8, .45, .85, STONE, -.225, top=TRIM)
        elif top > 12.45 and k not in (0, 1, 3, 4):
            w.box(w.length/2, 12.45, w.length, .45, top-12.45, STONE, -.225, top=TRIM)
        n = round(w.length/4.6)
        if m.detail and w.length > 1:
            for z, h, d in ((-.35, .3, .2), (3.95, .2, .14), (11.85, .22, .2)):
                if k in (2,):   # split by the tower and shoulders
                    for a, b in ((0, 15.8), (w.length-15.8, w.length)):
                        w.box((a+b)/2, z, b-a, d, h, TRIM, .05)
                else:
                    w.box(w.length/2, z, w.length, d, h, TRIM, .05)
        if k == 2:
            for a, b, q in ((0, 15.8, 0), (w.length-15.8, w.length, 9)):
                floors(m, w, k+q, a+.2, b-.2, 4)
                for j in range(5):
                    s = a+.2+(b-a-.4)*j/4
                    if 0 < j < 4:
                        w.box(s, 12.0, .95, .5, 1.6, TRIM, -.16)
                        w.box(s, BASE, .55, .6, 9.4-BASE, STONE, .2, top=TRIM)
        elif k == 14:
            rear_entry(m, w)
        elif w.length > 8 and k not in (0, 4):
            floors(m, w, k, .8, w.length-.8, n)
            merlons(m, w, top, n)
            if m.detail:
                for j in range(1, n):
                    w.box(.8+(w.length-1.6)*j/n, BASE, .55, .5, 11.0-BASE, STONE, .16, top=TRIM)
        elif k in (9, 19):
            floors(m, w, k, 0, w.length, 1, 2, 1.5, False)


def rear_entry(m, w):
    """Central doorway toward the upper plaza, under a two-storey stone bay."""
    c = w.length/2
    w.panel(c, 3.6, 3.0, 8.2, TRIM, .06)
    casement(w, c, 4.9, 2.3, 2.4, 3, False, out=.08)
    casement(w, c, 9.0, 2.1, 2.1, 3, True, out=.08)
    w.panel(c, .3, 3.4, 3.5, TRIM, .08)
    w.arch(c, .3, 2.5, 3.1, DOOR, .13, 8 if m.detail else 4)
    if m.detail:
        w.panel(c, .3, .08, 3.0, "3d211c", .17)
    for s in (-1, 1):
        for f, z in enumerate((.8, 4.9)):
            casement(w, c+s*3.35, z, 1.35, 2.3, 2, (f, s) == (1, -1))
        w.box(c+s*1.9, 12.95, 1.4, .5, .75, STONE, -.25, top=TRIM)
    m.light(*w.pt(c, 3.4, 1.2), 5, "ffc27a")


def approach(m):
    """Stone landing, terrace and two short flights down to the drive."""
    path = "c9c2b3"
    m.box(0, -49.4, BASE, 11.6, 3.4, 0-BASE, STONE, top=path)
    f = m.wall((-8, -51.1), (8, -51.1))
    n = 3 if m.detail else 1
    for j in range(n):
        f.box(8, BASE, 9.0, .9/n, -.15-.35*j/n-BASE, path, .9*(j+.5)/n)
    m.box(0, -54.5, BASE, 15.6, 5.2, -.5-BASE, STONE, top=path)
    n = 7 if m.detail else 3
    for j in range(n):
        f.box(8, BASE, 9.0, 2.9/n, -.5-1.12*(j+.4)/n-BASE, path, 6+2.9*(j+.5)/n)
    m.box(0, -63.0, -4.4, 10.5, 6.0, 4.4-1.64, STONE, top=path)
    n = 6 if m.detail else 2
    for j in range(n):
        f.box(8, -4.4, 9.0, 2.2/n, 4.4-1.64-1.05*(j+.4)/n, path, 14.9+2.2*(j+.5)/n)
    for s in (-1, 1):
        for x, y, a, b, top in ((7.9,-53.0,.6,8.4,.2), (6.2,-57.0,3.0,.6,.2), (4.85,-58.5,.6,3.0,-.55),
                                (5.4,-63.0,.6,6.0,-.95), (4.85,-67.1,.6,2.2,-1.7)):
            m.box(s*x, y, -4.4, a, b, top+4.4-.14, STONE, top=False, bottom=False)
            m.box(s*x, y, top-.14, a+.12, b+.12, .14, TRIM, bottom=False)
        flagpole(m, s*13.5, -61.0, s < 0)


def flagpole(m, x, y, national):
    m.column(x, y, -3.6, .5, 1.6, TRIM, 8 if m.detail else 4)
    m.column(x, y, -2.0, .12, 13.2, "ece9e0", 6 if m.detail else 4, .07)
    if m.detail:
        m.dome(x, y, 11.2, .2, .2, metal("e0b860"), 6, 2)
    # Hanging in light wind. Plain cloth without a seal or star field.
    n = 7 if national and m.detail else 1
    for j in range(n):
        z, h = 10.9-1.5*j/n, 1.5/n
        c = ("bd4a45" if j % 2 == 0 else "f2ece0") if n > 1 else ("c96f68" if national else "34507f")
        for a, b, da, db in ((0, 1.3, 0, .35), (1.3, 2.4, .35, .45)):
            q = [(x+.1+a,y-da,z-h-a*.3),(x+.1+b,y-db,z-h-b*.3),(x+.1+b,y-db,z-b*.3),(x+.1+a,y-da,z-a*.3)]
            m.quad(*q, c)
            m.quad(*q[::-1], c)
    if national:
        for q in ([(x+.1,y-.04,10.1),(x+1.1,y-.33,9.8),(x+1.1,y-.33,10.57),(x+.1,y-.04,10.9)],):
            m.quad(*q, "35466f")


def build(m):
    shell(m)
    roofs(m)
    shoulders(m)
    tower(m)
    approach(m)
