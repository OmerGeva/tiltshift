"""Palace of Westminster. X runs toward the Thames, Y runs north along the river front."""
from math import cos, sin, pi, tau
from art import ashlar, circle, glass, lit, lit_stone, metal, pavers, shingle, standing_seam, warm, washed, window

GROUND = [(-103.8, 69.8), (-84, 69.8), (-84, -10.6), (-53, -10.6), (-53, -140.6), (53, -140.6),
          (53, 133.2), (-6, 133.2), (-6, 152.6), (-19.4, 152.6), (-19.4, 157.4), (-27.8, 157.4),
          (-27.8, 89.8), (-103.8, 89.8)]
OUTLINE = [(-103, 70.6), (-83.2, 70.6), (-83.2, -10), (-52.3, -10), (-52.3, -139.8), (52.4, -139.8),
           (52.4, -103.8), (41.4, -103.8), (41.4, 99.8), (52.4, 99.8), (52.4, 132.6), (-6.8, 132.6), (-6.8, 151.8),
           (-20, 151.8), (-20, 156.8), (-27.2, 156.8), (-27.2, 89), (-103, 89)]

PLACE = dict(name="Palace of Westminster", at=[-0.1246, 51.4994], angle=-6.94,
             group="attraction", view=[-14, 6, 30, 16.55, 60, 228], detail=150,
             replace=[OUTLINE], lot=dict(ground=GROUND, surface="plaza"))

STONE = ashlar("cdb78c")
GLOW = lit_stone("d3ba8a")
TRIM = washed("dccaa2")
SHADE = washed("a8946d")
IRON = standing_seam("63696d")
SLATE = shingle("5d5f60")
LEAD = washed("9b9e9b")
SPIRE = metal("5c6468")
GOLD = metal("d2a548")
BLUE = metal("263a63")
PANE = glass("3d4a55")
DARK = washed("3a3a38")
ROOM = window("ffd08a")


def occupied(i, floor, seed):
    return (i*37 + floor*53 + seed*29 + i*floor*11) % 13 < 2


def pyramid(m, x, y, z, r, h, paint, n=4, phase=pi/4):
    ring = circle(x, y, r, n, phase)
    for i in range(n):
        m.tri((*ring[i], z), (*ring[(i+1) % n], z), (x, y, z+h), paint)


def turret(m, x, y, z, r, shoulder, top, paint=GLOW, cap=None):
    """Octagonal stair turret with a panelled lantern and stone or iron spirelet."""
    n = 8 if m.detail else 5
    m.column(x, y, z, r, shoulder-z, paint, n, cap=TRIM if m.detail else False)
    pyramid(m, x, y, shoulder, r*1.04, top-shoulder, cap or paint, n, 0)
    if m.detail:
        for k in (.32, .66, 1):
            m.column(x, y, z+(shoulder-z)*k-.35, r*1.14, .35, TRIM, 8)
        lantern = min(4.2, (shoulder-z)*.28)
        for i in range(0, 8):
            a = tau*(i+.5)/8
            d = r*.94
            w = r*.17
            p, q = (x+d*cos(a)+w*sin(a), y+d*sin(a)-w*cos(a)), (x+d*cos(a)-w*sin(a), y+d*sin(a)+w*cos(a))
            m.quad((*p, shoulder-lantern), (*q, shoulder-lantern), (*q, shoulder-.7), (*p, shoulder-.7), DARK)
        m.box(x, y, top-.9, .16, .16, .9, GOLD, bottom=False)


def lancet(m, wall, s, z, w, h, paint, out=.07):
    """Pointed opening. The overview keeps the same height with a straight-sided head."""
    rise = w*.8
    n = 3 if m.detail else 1
    half = [(w/2*cos(pi/2*i/n)**.8 if i < n else 0, z+h-rise+rise*sin(pi/2*i/n)) for i in range(n+1)]
    ring = [(s-w/2, z), (s+w/2, z)] + [(s+u, v) for u, v in half] + [(s-u, v) for u, v in half[-2::-1]]
    points = [wall.pt(u, v, out) for u, v in ring]
    for b, c in zip(points[1:], points[2:]):
        m.tri(points[0], b, c, paint)


def tracery(m, wall, s, z, w, h, lights, out=.13):
    if not m.detail:
        return
    for i in range(1, lights):
        t = i/lights-.5
        wall.panel(s+w*t, z, .17, h-w*.8*abs(t)*1.5-.1, TRIM, out)
    wall.panel(s, z+h*.47, w, .2, TRIM, out+.02)


def facade(m, a, b, z, eave, bay=5.6, floors=3, seed=0, paint=GLOW, plain=False, ends=(1, 1), tip=5.4):
    """Perpendicular bay: slim buttress, pinnacle, stacked mullioned windows, battlement."""
    wall = m.wall(a, b)
    n = max(1, round(wall.length/bay))
    step = wall.length/n
    storey = (eave-z-1.2)/floors
    width = step*(.36 if plain else .5)
    for i in range(n):
        s = (i+.5)*step
        if not m.detail and not plain:
            wall.panel(s, z+1.3, width*.7, eave-z-3, PANE, .06)
        for f in range(floors):
            low = z+.95+storey*f
            h = storey*(.6 if f else .52)
            on = occupied(i, f, seed)
            if m.detail or on:
                wall.panel(s, low, width, h, ROOM if on else PANE, .07 if m.detail else .13)
            if m.detail and plain:
                wall.panel(s, low, .17, h, TRIM, .12)
                wall.panel(s, low+h*.6, width, .15, TRIM, .14)
            if m.detail and not plain:
                for k in (-1, 1):
                    wall.panel(s+k*width/6, low, .15, h, TRIM, .12)
                wall.panel(s, low+h*.58, width, .15, TRIM, .14)
        if m.detail and not plain:
            wall.box(s, eave+1, step*.24, .4, 1.15, paint, -.25)
    if plain:
        return
    if m.detail:
        for f in range(1, floors+1):
            z1 = z+.4+storey*f
            wall.panel(wall.length/2, z1, wall.length, .3, TRIM, .16)
            if f < floors:
                wall.panel(wall.length/2, z1-.75, wall.length, .4, SHADE, .05)
    for i in range(0 if ends[0] else 1, n+(1 if ends[1] else 0)):
        s = i*step
        x, y = wall.xy(s, .2)
        if m.detail:
            wall.box(s, z, .95, .9, eave-z+2.6, paint, .2, top=False)
            pyramid(m, x, y, eave+2.6, .78, tip-2.6, TRIM, 4, wall.angle+pi/4)
        else:
            pyramid(m, x, y, eave+.4, 1.0, tip-.4, paint, 4, wall.angle+pi/4)


def pitched(m, x0, y0, x1, y1, z, h, axis, paint=IRON, hip=True, gable=STONE):
    if axis == "y":
        c, r = (x0+x1)/2, min((x1-x0)/2, (y1-y0)/3) if hip else 0
        a, b = (c, y0+r, z+h), (c, y1-r, z+h)
        m.quad((x1, y0, z), (x1, y1, z), b, a, paint)
        m.quad((x0, y1, z), (x0, y0, z), a, b, paint)
        m.tri((x0, y0, z), (x1, y0, z), a, paint if hip else gable)
        m.tri((x1, y1, z), (x0, y1, z), b, paint if hip else gable)
    else:
        c, r = (y0+y1)/2, min((y1-y0)/2, (x1-x0)/3) if hip else 0
        a, b = (x0+r, c, z+h), (x1-r, c, z+h)
        m.quad((x0, y0, z), (x1, y0, z), b, a, paint)
        m.quad((x1, y1, z), (x0, y1, z), a, b, paint)
        m.tri((x0, y1, z), (x0, y0, z), a, paint if hip else gable)
        m.tri((x1, y0, z), (x1, y1, z), b, paint if hip else gable)


def wing(m, x0, y0, x1, y1, eave, rise=0, axis="y", paint=STONE, roof=IRON, hip=True, z=0):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, eave+1-z, paint, top=LEAD, bottom=False)
    if rise:
        pitched(m, x0+1.1, y0+1.1, x1-1.1, y1-1.1, eave+1, rise-1, axis, roof, hip)
        if m.detail and hip:
            c = (x0+x1)/2 if axis == "y" else (y0+y1)/2
            r = min((x1-x0)/2, (y1-y0)/3) if axis == "y" else min((y1-y0)/2, (x1-x0)/3)
            if axis == "y":
                m.box(c, (y0+y1)/2, eave+rise-.1, .16, y1-y0-2*r, .5, DARK, bottom=False)
            else:
                m.box((x0+x1)/2, c, eave+rise-.1, x1-x0-2*r, .16, .5, DARK, bottom=False)


def small_tower(m, x0, y0, x1, y1, eave, tip, seed, paint=GLOW, sides=(0, 1, 2, 3), r=1.35, floors=5):
    """Square river-front tower with four crocketed corner turrets and an iron roof."""
    wing(m, x0, y0, x1, y1, eave, 4.2, "y", paint)
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    for i in sides:
        a, b = ring[i], ring[(i+1) % 4]
        t = 1.7/((b[0]-a[0])**2+(b[1]-a[1])**2)**.5
        p = tuple(u+(v-u)*t for u, v in zip(a, b))
        q = tuple(v+(u-v)*t for u, v in zip(a, b))
        facade(m, p, q, 0, eave, 4, floors, seed+i, paint, ends=(0, 0), tip=3.4)
    for x, y in ring:
        turret(m, x, y, 0, r, eave+4.6, tip, paint)


def river_front(m):
    wing(m, 25, -105, 39, -33, 20, 5.6, "y", GLOW)
    wing(m, 25, -33, 39, 29, 23.6, 5.4, "y", GLOW)
    wing(m, 25, 29, 39, 101, 20, 5.6, "y", GLOW)
    facade(m, (39, -104), (39, -38.6), 0, 20, 5.45, 3, 1)
    facade(m, (39, -27.4), (39, 23.4), 0, 23.6, 5.45, 4, 2)
    facade(m, (39, 34.6), (39, 100), 0, 20, 5.45, 3, 3)
    for a, b, h, s in ((-37, -104, 20, 4), (24, -28, 23.6, 5), (100, 34, 20, 6)):
        facade(m, (25, a), (25, b), 0, h, 7.5, 3, s, plain=True)
    for y, s in ((-33, 7), (29, 9)):
        small_tower(m, 27.5, y-5.2, 40, y+5.2, 31, 41.5, s, sides=(0, 1, 2))
    # The two pairs of terminal towers, with a recessed bay between each pair.
    for y0, y1, s in ((101.4, 130, 11), (-134.6, -105.4, 15)):
        c = (y0+y1)/2
        wing(m, 25.5, y0+1, 42, y1-.4, 21, 5, "x", STONE)
        wing(m, 40, y0+9, 49.4, y1-9, 22.5, 4.5, "y", STONE)
        facade(m, (49.4, y0+11), (49.4, y1-11), 0, 22.5, 4, 4, s, STONE, ends=(0, 0))
        small_tower(m, 39.8, y0+.6, 49.8, y0+10.6, 28, 40, s+1, STONE, (0, 1, 2))
        small_tower(m, 39.8, y1-10.6, 49.8, y1-.6, 28, 40, s+2, STONE, (0, 1, 2))
        out = ((26, y0+1), (38, y0+1)) if y0 < 0 else ((38, y1-.4), (26, y1-.4))
        facade(m, *out, 0, 21, 5.5, 4, s, STONE)
    # Members' and peers' riverside terrace, with its long summer canopies.
    m.box(44.7, -1.8, 0, 11, 205, .12, pavers("b9ae98"), bottom=False)
    m.box(50.05, -1.8, .12, .35, 205, 1.05, STONE, bottom=False)
    for y, length, color in ((-62, 34, "b98d87"), (-22, 40, "a9b8a4")):
        m.box(44.6, y, 2.7, 5, length, .2, washed(color))
        pitched(m, 42.1, y-length/2, 47.1, y+length/2, 2.9, 1.1, "y", washed(color), gable=washed(color))
        if m.detail:
            for i in range(9):
                for x in (42.4, 46.8):
                    m.box(x, y+(i/8-.5)*(length-1), .12, .12, .12, 2.6, TRIM, top=False, bottom=False)
    for y in (-90, -60, -30, 0, 30, 60, 90):
        m.light(41, y, 1.5, 11, "ffae5c")


def elizabeth_tower(m):
    x, y, r = -14.5, 140, 6.1

    def square(q, inset=0):
        return [(x-q, y-q), (x+q, y-q), (x+q, y+q), (x-q, y+q)]

    m.box(x, y, 0, 2*r, 2*r, 47, GLOW, top=False, bottom=False)
    for wall in m.walls(square(r)):
        for z, h in ((1.5, 7.5), (12, 8.4), (23, 8.4), (34, 9)) if m.detail else ((1.5, 41.5),):
            for s in (-2.2, -1.1, 1.1, 2.2):
                wall.panel(r+s, z, .38 if m.detail else .3, h, PANE, .08)
        if m.detail:
            for s in (-5.45, -3.3, -1.65, 0, 1.65, 3.3, 5.45):
                w = 1.3 if abs(s) > 5 else .32
                wall.box(r+s, 0, w, .34, 46, GLOW, .1, top=False)
            for z in (9.8, 11, 20.8, 22, 31.8, 33, 44.2):
                wall.box(r, z, 2*r+.5, .5, .35, TRIM, .12)
            for s in (-2.75, -1.65, -.55, .55, 1.65, 2.75):
                lancet(m, wall, r+s, 43.2, .7, 2, SHADE, .3)
    # Clock stage corbels out over the shaft.
    q = 6.75
    m.prism(square(r), 46, 47.2, TRIM, cap=False, roof=square(q))
    m.box(x, y, 47.2, 2*q, 2*q, 13.6, GLOW, top=LEAD, bottom=False)
    n = 24 if m.detail else 14
    for wall in m.walls(square(q)):
        c, z, d = q, 54.9, 3.45
        wall.panel(c, z-4.05, 8.1, 8.1, BLUE, .1)
        if m.detail:
            wall.panel(c, z-3.85, 7.7, 7.7, GOLD, .14)
            wall.panel(c, z-3.7, 7.4, 7.4, BLUE, .18)

        def at(a, radius, out):
            return wall.pt(c+radius*sin(a), z+radius*cos(a), out)
        for i in range(n):
            a, b = tau*i/n, tau*(i+1)/n
            m.tri(at(0, 0, .26), at(b, d, .26), at(a, d, .26), lit("f6ecd2"))
            if m.detail:
                for lo, hi, paint in ((d-.02, d+.2, GOLD), (d*.6, d*.63, BLUE), (d*.93, d*.96, BLUE)):
                    m.quad(at(a, lo, .31), at(b, lo, .31), at(b, hi, .31), at(a, hi, .31), paint)
        if m.detail:
            for i in range(12):
                a = tau*i/12
                m.quad(at(a-.035, d*.67, .32), at(a+.035, d*.67, .32),
                       at(a+.03, d*.9, .32), at(a-.03, d*.9, .32), BLUE)
        for a, length, w in ((tau*(10+9/60)/12, 2.35, .24), (tau*9/60, 3.15, .16)):
            for u, v, t in ((-.6, length, w),):
                p = [(u*sin(a)-t*cos(a), u*cos(a)+t*sin(a)), (v*sin(a)-t*.35*cos(a), v*cos(a)+t*.35*sin(a)),
                     (v*sin(a)+t*.35*cos(a), v*cos(a)-t*.35*sin(a)), (u*sin(a)+t*cos(a), u*cos(a)-t*sin(a))]
                pts = [wall.pt(c+e, z+f, .37) for e, f in p]
                m.quad(pts[3], pts[2], pts[1], pts[0], BLUE)
        if m.detail:
            for s in (-4.35, 4.35):
                wall.box(c+s, 47.4, .34, .42, 13.8, GOLD, .15)
            for s in (-3.2, -1.92, -.64, .64, 1.92, 3.2):
                lancet(m, wall, c+s, 48, .75, 2, PANE, .1)
            for z0 in (47.3, 50.4, 59.3, 60.6):
                wall.box(c, z0, 2*q+.3, .4, .3, TRIM, .1)
            wall.panel(c, 59.65, 8.2, .8, BLUE, .12)
        # The open belfry has a faint green glow behind seven arches.
        belfry = m.wall(tuple(o+(p-o)*5.75/q for o, p in zip((x, y), wall.a)),
                        tuple(o+(p-o)*5.75/q for o, p in zip((x, y), wall.b)))
        for i in range(7):
            lancet(m, belfry, 5.75+(i-3)*1.35, 61.4, .95, 3.4, lit("49604a"), .08)
    m.box(x, y, 60.8, 11.5, 11.5, 5, GLOW, top=False, bottom=False)
    for sx in (-1, 1):
        for sy in (-1, 1):
            pyramid(m, x+sx*6.4, y+sy*6.4, 60.8, .7, 5.2, TRIM)
            if m.detail:
                m.box(x+sx*5.7, y+sy*5.7, 66, .16, .16, 5.5, GOLD, bottom=False)
                m.box(x+sx*3.35, y+sy*3.35, 78.6, .13, .13, 4.4, GOLD, bottom=False)
    m.box(x, y, 65.8, 12.3, 12.3, .75, GOLD, top=SPIRE)
    m.prism(square(5.85), 66.5, 73, SPIRE, cap=GOLD, roof=square(3.7))
    for wall in m.walls(square(5.85)):
        if m.detail:
            for z, count, depth in ((67.6, 4, -.2), (70, 3, -1)):
                for i in range(count):
                    wall.box(5.85+(i-(count-1)/2)*2.05, z, .65, .8, 1.35, GOLD, depth)
                    wall.panel(5.85+(i-(count-1)/2)*2.05, z+.2, .4, .9, DARK, depth+.45)
            wall.box(5.85, 66.55, 11.9, .1, .75, GOLD, .15)
    # Ayrton Light lantern and upper cast-iron spire.
    m.box(x, y, 73, 6.2, 6.2, 4.7, lit("8d7440"), top=False, bottom=False)
    for wall in m.walls(square(3.1)):
        for i in range(5):
            wall.panel(3.1+(i-2)*1.12, 73.5, .66, 3, DARK, .06)
        if m.detail:
            for i in range(6):
                wall.box(3.1+(i-2.5)*1.12, 73, .18, .3, 4.7, GOLD, .15)
    m.box(x, y, 77.7, 7.1, 7.1, .7, GOLD, top=SPIRE)
    m.prism(square(3.15), 78.4, 83.4, SPIRE, cap=False, roof=square(1.6))
    m.prism(square(1.6), 83.4, 91.6, SPIRE, cap=GOLD, roof=square(.32))
    m.box(x, y, 91.6, 1.05, 1.05, .55, GOLD)
    m.box(x, y, 92.1, .22, .22, 4.2, GOLD, bottom=False)
    m.box(x, y, 94.1, 1.7, .2, .22, GOLD)
    m.box(x, y, 94.1, .2, 1.7, .22, GOLD)
    if m.detail:
        m.ellipsoid(x, y, 93.1, .42, .42, .42, GOLD, 8, 4)
        for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            m.beam((x+3.15*sx, y+3.15*sy, 78.4), (x+1.6*sx, y+1.6*sy, 83.4), .13, GOLD, 4)
            m.beam((x+1.6*sx, y+1.6*sy, 83.4), (x+.32*sx, y+.32*sy, 91.6), .11, GOLD, 4)
            m.beam((x+5.85*sx, y+5.85*sy, 66.5), (x+3.7*sx, y+3.7*sy, 73), .14, GOLD, 4)


def victoria_tower(m):
    x, y, r = -36, -126.3, 10.6
    ring = [(x-r, y-r), (x+r, y-r), (x+r, y+r), (x-r, y+r)]
    m.box(x, y, 0, 2*r, 2*r, 86, GLOW, top=LEAD, bottom=False)
    for i, wall in enumerate(m.walls(ring)):
        if i in (0, 3):
            if m.detail:
                lancet(m, wall, r, 0, 10.6, 16.6, TRIM, .12)
            lancet(m, wall, r, 0, 8.6, 15, DARK, .2)
        for z, h, floors in ((40, 12, 1), (60, 15.5, 1)):
            for j in (-1, 0, 1):
                if m.detail:
                    lancet(m, wall, r+j*4.5, z-.4, 3.6, h+.9, TRIM, .08)
                lancet(m, wall, r+j*4.5, z, 2.8, h, PANE, .15)
                tracery(m, wall, r+j*4.5, z, 2.8, h, 3, .22)
        for z in (24, 31.5, 54.3, 79):
            for j in range(6):
                on = occupied(j, int(z), i)
                if m.detail or on:
                    wall.panel(r+(j-2.5)*2.4, z, 1.15, 2.8, ROOM if on else PANE, .12)
        if m.detail:
            for z in (18, 22.6, 29.3, 37.5, 53.2, 58.2, 77.3, 83, 85.2):
                wall.box(r, z, 2*r, .6, .45, TRIM, .2)
            for s in (-6.8, -2.25, 2.25, 6.8):
                wall.box(r+s, 22.6, .55, .55, 63, GLOW, .25)
            for j in range(9):
                wall.box(r+(j-4)*1.75, 86, .85, .4, 1.7, TRIM, -.25)
        for s in (-4.5, 0, 4.5):
            pyramid(m, *wall.xy(r+s, -.2), 86, .75, 5, TRIM)
    for px, py in ring:
        turret(m, px, py, 0, 2.5, 87, 91, GLOW)
        turret(m, px, py, 87, 1.95, 95, 101.3, GLOW)
    # Iron roof and crown carry the flagstaff. The gilt tip is at 120.8 m.
    def square(q):
        return [(x-q, y-q), (x+q, y-q), (x+q, y+q), (x-q, y+q)]
    m.prism(square(7.8), 86.05, 91.5, SPIRE, cap=LEAD, roof=square(3.6))
    for sx in (-1, 1):
        for sy in (-1, 1):
            m.beam((x+3.4*sx, y+3.4*sy, 91), (x+.4*sx, y+.4*sy, 98.5), .32, SPIRE, 4)
            pyramid(m, x+3.4*sx, y+3.4*sy, 91.4, .7, 5.4, SPIRE)
    m.beam((x, y, 91), (x, y, 120.2), .3, SPIRE, 6 if m.detail else 4, r2=.17)
    pyramid(m, x, y, 119.6, .5, 1.2, GOLD)
    # Plain-coloured rendering of the flag that flies from the staff.
    for side in (0, 1):
        for x0, x1, z0, z1, color, out in ((.3, 8.3, 114.6, 118.6, "2c3f6e", .04),
                                          (.3, 8.3, 116, 117.2, "e4e0d6", .08), (3.6, 5, 114.6, 118.6, "e4e0d6", .08),
                                          (.3, 8.3, 116.25, 116.95, "b03a3c", .12), (3.92, 4.68, 114.6, 118.6, "b03a3c", .12)):
            o = out if side else -out
            p = [(x+x0, y+o, z0), (x+x1, y+o, z0), (x+x1, y+o, z1), (x+x0, y+o, z1)]
            m.quad(*(p[::-1] if side else p), washed(color))


def central_tower(m):
    x, y = -11, 0
    phase = pi/8

    def stage(r, z, top, w, h, paint=GLOW, sill=1.2):
        ring = circle(x, y, r, 8, phase)
        m.column(x, y, z, r, top-z, paint, 8, cap=LEAD, phase=phase)
        for wall in m.walls(ring):
            c = wall.length/2
            if not m.detail:
                lancet(m, wall, c, z+sill, w*1.9, h, PANE, .08)
                continue
            for s in (-w*.62, w*.62):
                lancet(m, wall, c+s, z+sill, w, h, PANE, .08)
                tracery(m, wall, c+s, z+sill, w, h, 2, .14)
        return ring
    base = stage(12, 0, 24, 2.2, 8, sill=13.5)
    mid = stage(8.6, 24, 32, 1.6, 4.6)
    tall = stage(6.6, 32, 58.5, 1.5, 21, sill=2)
    high = stage(4.3, 58.5, 68.5, 1, 7)
    for ring, z, w, h in ((base, 24, 1.1, 7), (mid, 32, .9, 6.5), (tall, 58.5, .75, 6.5), (high, 68.5, .5, 4.5)):
        for px, py in ring:
            pyramid(m, px, py, z, w, h, TRIM)
            if m.detail:
                m.box(px, py, max(0, z-26 if z > 50 else z-9), w, w, 26.2 if z > 50 and z < 60 else 9.2, GLOW,
                      top=False, bottom=False)
    pyramid(m, x, y, 68.5, 3.9, 21.7, GLOW, 8, phase)
    m.box(x, y, 88.4, .2, .2, 3, GOLD, bottom=False)
    if m.detail:
        for z, r in ((57.7, 6.95), (45, 6.8), (31.3, 8.9), (67.8, 4.6), (74, 3.1), (80, 2)):
            m.column(x, y, z, r, .5, TRIM, 8, phase=phase)
    # Flying buttresses step the lantern down to the lobby roof.
    for i in range(8):
        a = phase+tau*i/8
        m.beam((x+11.5*cos(a), y+11.5*sin(a), 25), (x+6.4*cos(a), y+6.4*sin(a), 37), .34, GLOW, 4 if m.detail else 3)


def westminster_hall(m):
    x0, x1, y0, y1 = -74.5, -49.5, 8, 85
    c = (x0+x1)/2
    m.box(c, (y0+y1)/2, 0, x1-x0, y1-y0, 14, STONE, top=LEAD, bottom=False)
    pitched(m, x0+.7, y0, x1-.7, y1, 14, 14, "y", SLATE, hip=False)
    west, east = m.wall((x0, y1), (x0, y0)), m.wall((x1, y0), (x1, y1))
    for i in range(6):
        s = 8+i*12.2
        for wall, side in ((west, 0), (east, 1)):
            lancet(m, wall, s+6.1, 6.8, 4, 6.2, PANE)
            tracery(m, wall, s+6.1, 6.8, 4, 6.2, 4)
        wx, wy = west.xy(s, 5.2)
        m.box(wx, wy, 0, 3, 1.8, 10.5, STONE, top=TRIM, bottom=False)
        pyramid(m, wx, wy, 10.5, 1.35, 3.6, TRIM)
        m.beam((wx+1, wy, 9.6), (x0, wy, 13), .55, STONE, 4 if m.detail else 3)
        if m.detail:
            m.box(wx-.6, wy, 0, 3.4, 2.3, 4.8, STONE, top=TRIM, bottom=False)
            for z in (17.5, 21.5):
                k = (z-14)/14*11.8
                m.box(x0+1+k, y1-s-3, z, 1.5, 1.3, 1.5, SLATE)
                m.box(x1-1-k, y1-s-3, z, 1.5, 1.3, 1.5, SLATE)
    north = m.wall((x1, y1), (x0, y1))
    if m.detail:
        lancet(m, north, 12.5, 6.8, 10.8, 16.3, TRIM, .1)
    lancet(m, north, 12.5, 7.3, 9.8, 15.2, PANE, .18)
    tracery(m, north, 12.5, 7.3, 9.8, 15.2, 8, .26)
    lancet(m, north, 12.5, 0, 5.4, 6, DARK, .2)
    m.beam((c, y1-.2, 28), (c, y1-.2, 31), .32, TRIM, 4, r2=.06)
    for x in (x0+1.8, x1-1.8):
        m.box(x, 84.6, 0, 6.8, 6.8, 22, STONE, top=LEAD, bottom=False)
        front = m.wall((x+3.4, 88), (x-3.4, 88))
        for z in (3, 9.5, 16):
            for s in (-1.35, 1.35):
                lancet(m, front, 3.4+s, z, 1.2, 3.6, PANE, .08)
        for sx in (-1, 1):
            for sy in (-1, 1):
                m.box(x+3*sx, 84.6+3*sy, 22, 1.4, 1.4, 1.6, TRIM, bottom=False)
        if m.detail:
            for z in (7.8, 14.6, 21.2):
                m.box(x, 84.6, z, 7.1, 7.1, .4, TRIM)
            for t in (-1, 1):
                m.box(x+t, 87.8, 22, .9, .4, 1.4, TRIM, bottom=False)
                m.box(x+t, 81.4, 22, .9, .4, 1.4, TRIM, bottom=False)
    # Slim timber louvre on the ridge.
    m.column(c, 46, 26.5, 1.5, 6.2, SPIRE, 8 if m.detail else 6)
    pyramid(m, c, 46, 32.7, 1.75, 8.5, SPIRE, 8 if m.detail else 6, 0)
    # Low west annexe beside New Palace Yard.
    wing(m, -102.4, 73, -78, 88, 10, 3.6, "x")
    facade(m, (-79, 88), (-102, 88), 0, 10, 5.5, 2, 21, STONE, tip=3)
    facade(m, (-102.4, 88), (-102.4, 73), 0, 10, 5, 2, 22, STONE, ends=(0, 0), tip=3)


def st_stephens(m):
    wing(m, -75, -7.6, -20, 7.6, 21, 5.5, "x", STONE, hip=False)
    for a, b in (((-72.5, -7.6), (-23, -7.6)), ((-23, 7.6), (-49, 7.6))):
        wall = m.wall(a, b)
        n = round(wall.length/8.2)
        for i in range(n):
            s = (i+.5)*wall.length/n
            lancet(m, wall, s, 8, 4.4, 11, PANE)
            tracery(m, wall, s, 8, 4.4, 11, 4)
        for i in range(n+1):
            s = i*wall.length/n
            if m.detail:
                wall.box(s, 0, 1.1, 1.4, 22.5, STONE, .5)
            pyramid(m, *wall.xy(s, .5), 22, .95, 5, TRIM)
    # Public entrance with octagonal corner turrets facing Old Palace Yard.
    wing(m, -81.6, -8, -72.5, 8, 26, 4, "y", STONE)
    front = m.wall((-81.6, 8), (-81.6, -8))
    lancet(m, front, 8, 9.5, 7.6, 14.5, PANE, .1)
    tracery(m, front, 8, 9.5, 7.6, 14.5, 6, .18)
    lancet(m, front, 8, 0, 4.6, 7.4, DARK, .12)
    south = m.wall((-81.6, -8), (-72.5, -8))
    lancet(m, south, 4.55, 9.5, 4.6, 13, PANE, .1)
    tracery(m, south, 4.55, 9.5, 4.6, 13, 4, .18)
    for x in (-81.2, -72.8):
        for y in (-7.8, 7.8):
            turret(m, x, y, 0, 1.6, 32, 40.5, STONE)


def lantern(m, x, y, z, r, shoulder, top):
    """Ventilation tower with an octagonal metal spire."""
    n = 8 if m.detail else 6
    m.column(x, y, z, r, shoulder-z, STONE, n, cap=TRIM if m.detail else False)
    pyramid(m, x, y, shoulder, r*1.08, top-shoulder, SPIRE, n, 0)
    if m.detail:
        for i in range(8):
            a = tau*i/8
            pyramid(m, x+r*cos(a), y+r*sin(a), shoulder, .4, 2.6, TRIM)
        for wall in m.walls(circle(x, y, r, 8)):
            lancet(m, wall, wall.length/2, shoulder-6.5, wall.length*.5, 5.5, DARK, .06)
        m.column(x, y, shoulder-.5, r*1.1, .5, TRIM, 8)


def inner_ranges(m):
    # Long roofs over the Lords and Commons halves, then lower court buildings.
    wing(m, -20.5, -121, -3.5, -42, 20, 6.4, "y")
    for a, b, seed in (((-3.5, -119), (-3.5, -44), 0), ((-20.5, -44), (-20.5, -119), 1)):
        wall = m.wall(a, b)
        n = 12
        for i in range(n):
            s = (i+.5)*wall.length/n
            on = 3 <= i+seed*2 < 5
            lancet(m, wall, s, 12.4, 2.8, 6.8, ROOM if on else PANE)
            tracery(m, wall, s, 12.4, 2.8, 6.8, 3)
            if m.detail:
                wall.box(s+wall.length/n/2, 0, .8, .9, 21.6, STONE, .3)
    for box in ((-19.5, -42, -2.5, -28, 23, 0, "y"), (-16.5, -29, -5.5, -9, 18, 3.6, "y"),
                (-36.5, -43, -19, -33, 16, 3, "x"), (-3, -42, 26, -35.5, 17, 3.4, "x"),
                (-4, -86, 26, -79, 14, 3, "x"), (10, -80, 16, -41, 12, 2.6, "y"),
                (-36.5, -82, -28, -60, 13, 0, "y"), (-36.5, -101, -20, -94, 14, 2.6, "x"),
                (-1, -4.8, 26, 4.8, 18, 4.4, "x"), (-16.5, 9, -5.5, 31, 18, 3.6, "y"),
                (-22.5, 30, -4.5, 77, 16.6, 0, "y"), (-19.8, 34, -7.2, 68, 21.4, 2.2, "y"),
                (-5, 24, 26, 32, 17, 3.4, "x"), (4, 31, 12, 78, 13.6, 2.8, "y"),
                (-49.6, 9, -38, 77, 12.6, 0, "y"), (-33, 36, -26, 77, 14.5, 2, "y"),
                (-40, 12, -20, 20, 13.5, 0, "x"),
                (-5, 77, 26, 88, 18, 4.4, "x"), (19, 87, 26, 114, 15.5, 0, "y"), (-10, 86, -5.5, 122, 11, 0, "y")):
        wing(m, *box, roof=washed("b6b8b2") if box[:2] == (-19.8, 34) else IRON)
    if m.detail:
        # Roof plant, skylights and hatches in the working courts.
        for x, y, w, d, h, z in ((-13, 73, 9, 4, 1.8, 17.6), (-44, 30, 5, 9, 2.2, 13.6), (-44, 58, 4, 12, 1.6, 13.6),
                                 (-32, -71, 5, 10, 2, 14), (-30, 16, 8, 4, 1.8, 14.5), (22.4, 100, 4, 9, 1.4, 16.5),
                                 (-11, -30.5, 7, 3, 1.2, 24)):
            m.box(x, y, z, w, d, h, metal("aab0ae"), bottom=False)
        for i in range(7):
            m.box(-13.5, 37.5+i*4.6, 23.2, 2.6, 1.6, 1, glass("8297a0"), bottom=False)
    for a, b, h, seed in (((26, 88), (-5, 88), 18, 31), ((19, 114), (19, 88), 15.5, 32), ((-5.5, 90), (-5.5, 121), 11, 33),
                          ((-4.5, 34), (-4.5, 76), 16.6, 34), ((-3, -35.5), (25, -35.5), 17, 36),
                          ((25, -4.8), (0, -4.8), 18, 37), ((-36, -58), (-36, -34), 17, 38),
                          ((-36, -112), (-36, -84), 17, 39)):
        facade(m, a, b, 0, h, 6.6, 3, seed, STONE, plain=True)
    # Ranges on Old Palace Yard, New Palace Yard and the southern garden.
    wing(m, -48.3, -115, -36, -7, 17, 5, "y")
    facade(m, (-48.3, -9.5), (-48.3, -47), 0, 17, 5.4, 3, 41, STONE)
    facade(m, (-48.3, -58), (-48.3, -113), 0, 17, 5.4, 3, 42, STONE)
    wing(m, -48.7, -57.4, -35.6, -47.6, 22, 4, "y")
    facade(m, (-48.7, -49.2), (-48.7, -55.8), 0, 22, 3.3, 4, 43, STONE, ends=(0, 0))
    for y in (-57.2, -47.8):
        turret(m, -48.4, y, 0, 1.15, 25.5, 31, STONE)
    wing(m, -25.5, -134.4, 27, -121, 19, 5.4, "x")
    facade(m, (-23, -134.4), (25, -134.4), 0, 19, 5.4, 3, 44, STONE)
    wing(m, -25.5, 84, -9.4, 131, 19, 5.6, "y")
    facade(m, (-25.5, 130), (-25.5, 88.5), 0, 19, 5.4, 3, 45, GLOW)
    wing(m, -50, 76, -20, 87.4, 18, 4.6, "x")
    facade(m, (-27, 87.4), (-47.5, 87.4), 0, 18, 5.2, 3, 46, GLOW)
    wing(m, -10, 121.6, 27, 130, 19, 4.8, "x")
    facade(m, (25, 130), (-7.5, 130), 0, 19, 5.4, 3, 47, GLOW)
    facade(m, (-5, 121.6), (24, 121.6), 0, 19, 5.8, 3, 48, STONE, plain=True)
    m.box(-14.5, 132.4, 0, 10, 3.4, 14, GLOW, top=LEAD, bottom=False)
    # Low entrance arcade beside the clock tower.
    wing(m, -26.2, 130.5, -20.8, 156, 4.8, 2, "y", GLOW)
    arcade = m.wall((-26.2, 155.5), (-26.2, 131.5))
    for i in range(6 if m.detail else 0):
        lancet(m, arcade, 2+i*4, .3, 2.3, 4, DARK)
    for v in ((-11, -35, 23, 3.7, 36, 48), (-14, 73, 17, 3, 32, 43.5), (20.5, 15, 0, 3.8, 29, 45),
              (21, 94, 15, 2.7, 29, 40), (20.5, -96, 0, 2.7, 29, 39)):
        lantern(m, *v)
    turret(m, -2, -118.5, 0, 1.8, 31, 33.5, STONE)
    turret(m, -26, 87.2, 0, 1.5, 25, 31.5, GLOW)


def build(m):
    river_front(m)
    inner_ranges(m)
    westminster_hall(m)
    st_stephens(m)
    central_tower(m)
    victoria_tower(m)
    elizabeth_tower(m)
