"""John A. Paulson Center. A pleated glass podium under three interlocked
student blocks, with a slim faculty tower on the Houston Street corner.

+X faces Mercer Street, +Y Bleecker Street, -X the Greene Street walk.
"""
from art import glass, metal, silvered, warm, rectangle

PLACE = dict(name="John A. Paulson Center", at=[-73.99753788, 40.72659459], angle=-32.74,
             group="tower", detail=80, view=[0, -2, 34, 17.65, 51, -68],
             anchor=[14, -46, 92], replace=[[0, 0, 24, 40]],
             clear=[[0, 0, 65, 115]])

PLUM = "4b3444"
FRAME = "84949c"
PALE = "b4c0c6"
DARK = glass("2e4552")
PANE = glass("4d7485")
SKY = silvered("6f97a8")
SOFFIT = metal("87613c")
PAVE = "b9b7ae"
SEDUM = "8b8368"
ROOF = "d3d2cb"

LOBBY, DECK, ACADEMIC = 5.6, 25., 33.5
FLOORS = [5.6, 10.45, 15.3, 20.15, 25.]
TOP, STUDENT, MIDDLE = 91.1, 68.6, 62.
SOUTH = [(-31.7, -56.9), (-4, -56.9), (-4, -36), (31.7, -36), (31.7, 56.9), (-31.7, 56.9)]


def occupied(*key):
    """The same rooms glow at both scales."""
    h = 2166136261
    for k in key:
        h = ((h ^ (int(k)+91)) * 16777619) & 0xffffffff
    h ^= h >> 15
    h = h*2246822519 & 0xffffffff
    return ((h ^ h >> 13) % 1000) / 1000


def pleat(m, w, s, step, z, top, out, tint, back=.05):
    """One angled pane and the plum metal return that shades it."""
    e = s+step
    m.quad(w.pt(s, z, back), w.pt(e, z, out), w.pt(e, top, out), w.pt(s, top, back), tint)
    m.quad(w.pt(e, z, out), w.pt(e, z, 0), w.pt(e, top, 0), w.pt(e, top, out), PLUM)
    if m.detail:
        m.tri(w.pt(s, top, back), w.pt(e, top, out), w.pt(e, top, 0), PLUM)
        m.tri(w.pt(s, z, back), w.pt(e, z, 0), w.pt(e, z, out), PLUM)


def podium_wall(m, w, side, zones):
    """Flat glass broken by patches of pleats that start and stop by storey."""
    n = round(w.length/2.75)
    step = w.length/n
    for j in range(n):
        t = (j+.5)/n
        low, high = next(((a, b) for start, end, a, b in zones if start <= t < end), (0, 0))
        if high > low:
            pleat(m, w, j*step, step, FLOORS[low], FLOORS[high], .8, PANE)
        for i in range(4):
            covered = low <= i < high
            if not covered and occupied(side, i, j) < .17:
                w.panel((j+.5)*step, FLOORS[i]+.55, step-.4, 3.7, warm("83a0a8"), .06)
            elif covered and occupied(side, i, j) < .13:
                a, b = .05+.15*.75, .05+.85*.75
                l, r = (j+.15)*step, (j+.85)*step
                z, h = FLOORS[i]+.6, FLOORS[i+1]-.6
                m.quad(w.pt(l, z, a+.06), w.pt(r, z, b+.06),
                       w.pt(r, h, b+.06), w.pt(l, h, a+.06), warm("7694a0"))
        if m.detail and high-low < 4:
            for a, b in ((0, low), (high, 4)):
                if b > a:
                    w.panel(j*step+.07, FLOORS[a], .14, FLOORS[b]-FLOORS[a], FRAME, .1)
    for z in FLOORS[1:4]:
        w.panel(w.length/2, z-.17, w.length, .34, FRAME, .035)
    w.panel(w.length/2, DECK-.45, w.length, .45, PLUM, .12)


def lobby(m, plan, side):
    """A set-back street floor with slim posts and dim rooms behind."""
    m.prism(plan, -2, LOBBY, DARK, cap=False)
    for i, w in enumerate(m.walls(plan)):
        if w.length < 5:
            continue
        n = round(w.length/4.1)
        step = w.length/n
        for j in range(n):
            if occupied(side, i, j, 7) < .42:
                w.panel((j+.5)*step, .35, step-.7, 4.1, warm("93a5a4"), .06)
            if m.detail:
                w.panel(j*step+.12, 0, .24, LOBBY, FRAME, .1)
        if m.detail:
            w.panel(w.length/2, 4.55, w.length, .2, FRAME, .12)
            w.panel(w.length/2, -.6, w.length, .85, "777977", .13)


def parapet(m, ring, z, h, tint, inset=.35, floor=PAVE):
    """An upstand with a real inner face around the roof surface."""
    cx = [p[0] for p in ring]; cy = [p[1] for p in ring]
    x, y = (min(cx)+max(cx))/2, (min(cy)+max(cy))/2
    w, d = max(cx)-min(cx), max(cy)-min(cy)
    inner = rectangle(x, y, w-2*inset, d-2*inset)
    outer = rectangle(x, y, w, d)
    m.sides(outer, z, outer, z+h, tint)
    m.sides(inner[::-1], z, inner[::-1], z+h, tint)
    m.cap(outer, z+h, tint, [inner[::-1]])
    m.cap(inner, z+.04, floor)


def block(m, x0, x1, y0, y1, z, top, key, hidden=(), sides=(0, 1, 2, 3), under=False, crown=0):
    """Silver panels with staggered wedge windows, one bay wide."""
    plan = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(plan, z, top, PALE, cap=ROOF if not crown else False)
    if under:
        m.cap(plan[::-1], z, SOFFIT)
    floors = max(1, round((top-crown-z)/3.4))
    height = (top-crown-z)/floors
    for side, w in enumerate(m.walls(plan)):
        if side not in sides:
            continue
        n = max(1, round(w.length/2.8))
        step = w.length/n
        for i in range(floors):
            low = z+i*height
            for j in range(n):
                s = step*(j+.5)
                px, py = w.xy(s, .5)
                if any(a < px < b and c < py < d and low < h and low+height > g
                       for a, b, c, d, g, h in hidden):
                    continue
                shift = (.24 if (i+j+side) % 2 else -.24)*step*.6
                room = occupied(key, side, i, j)
                bright = room < .17
                if room > .84:
                    # A blank reflective bay interrupts the window rhythm.
                    if m.detail:
                        w.panel(s, low+.3, step*.8, height-.45, SKY, .06)
                    continue
                if bright:
                    w.panel(s+shift, low+.65, step*.5, height-1.15, warm("7f99a4"), .13)
                elif m.detail:
                    w.panel(s+shift, low+.65, step*.5, height-1.15, DARK, .13)
                if m.detail:
                    e = s+shift+step*.25
                    m.quad(w.pt(e, low+.5, .55), w.pt(e, low+.5, 0),
                           w.pt(e, low+height-.4, 0), w.pt(e, low+height-.4, .55), PLUM)
                    m.quad(w.pt(e-.14, low+.5, .55), w.pt(e, low+.5, .55),
                           w.pt(e, low+height-.4, .55), w.pt(e-.14, low+height-.4, .55), PLUM)
                    if (i+2*j+side) % 3 == 0:
                        w.panel(s-shift*1.6, low+.3, step*.32, height-.45, SKY, .05)
            if m.detail and i:
                w.panel(w.length/2, low-.1, w.length, .2, FRAME, .1)
        if not m.detail:
            # Merge the dark rooms into short staggered stacks at a distance.
            for j in range(0, n, 2):
                px, py = w.xy(step*(j+.5), .5)
                g = max([h for a, b, c, d, _, h in hidden if a < px < b and c < py < d]+[z])
                if g < top-crown-2:
                    w.panel(step*(j+.5), g+.5, step*.55, top-crown-g-1, DARK, .06)


def student_houses(m):
    # Each long block carries a high overhang and a low projecting room stack.
    s, n = (0, 14), (28, 42)
    mid = (-4, 27, 14, 28, DECK, MIDDLE)
    for key, (y0, y1), lower in ((11, s, (0, 7.5)), (12, n, (34.5, 42))):
        hidden = [mid, (-28.5, -23, y0, y1, 46.2, STUDENT),
                  (-30.8, -23, *lower, 32.6, 43)]
        block(m, -23, 9, y0, y1, 30, STUDENT, key, hidden, crown=1.6)
        block(m, -28.5, -23, y0, y1, 46.2, STUDENT, key+10, sides=(0, 2, 3), under=True, crown=1.6)
        block(m, -30.8, -23, *lower, 32.6, 43, key+20, sides=(0, 2, 3), under=True)
        parapet(m, [(-28.5, y0), (9, y0), (9, y1), (-28.5, y1)], STUDENT-1.6, 1.6, PALE)
        m.prism([(-22, y0+.6), (8.4, y0+.6), (8.4, y1-.6), (-22, y1-.6)], DECK, 30, PANE, cap=False)
        z = STUDENT-1.5
        c = (y0+y1)/2
        m.box(-1.8, c, z, 13, 8, 4.1, "c9ccca", top="e6e5df", bottom=False)
        m.box(-18, c-2, z, 8, 5.4, 2.6, "c3c7c6", top="e6e5df", bottom=False)
        if m.detail:
            m.column(-1.5, c, z+4.1, 1.3, .5, "78848a", 10)
            for x in (-11.6, -9.5):
                m.box(x, c+4, z, 1.6, 3.2, 1.8, "8d989b", bottom=False)
            m.box(-24.6, c, z, 5.6, 9, .3, "aa9c80", bottom=False)
    north, south = (-23, 9, 28, 42, 30, STUDENT), (-23, 9, 0, 14, 30, STUDENT)
    end = [(27, 32.2, 14, 28, 43.5, MIDDLE), (27, 33.2, 14, 21, 31.6, 41)]
    block(m, -4, 27, 14, 28, 30, MIDDLE, 13, [north, south]+end, crown=1.3)
    block(m, 27, 32.2, 14, 28, 43.5, MIDDLE, 23, sides=(0, 1, 2), under=True, crown=1.3)
    block(m, 27, 33.2, 14, 21, 31.6, 41, 33, sides=(0, 1, 2), under=True)
    m.prism([(-3, 14.5), (26.2, 14.5), (26.2, 27.5), (-3, 27.5)], DECK, 30, PANE, cap=False)
    parapet(m, [(-4, 14), (32.2, 14), (32.2, 28), (-4, 28)], MIDDLE-1.3, 1.3, PALE, floor=ROOF)
    m.box(27, 21, MIDDLE-1.2, 4, 9, 3, "c9ccca", top="e6e5df", bottom=False)
    if m.detail:
        for y in (16.1, 25.9):
            m.box(16, y, MIDDLE-1.2, 17, .55, .12, "8f8674", bottom=False)
        m.box(14, 21, MIDDLE-1.2, .55, 9.2, .12, "8f8674", bottom=False)


def faculty_tower(m):
    """Stepped slab with vertical plum returns and a cut-away street corner."""
    e = .06
    low = [(-4, -57), (26.6, -57), (31.8, -51.8), (31.8, -36), (-4, -36)]
    high = [(-4, -57), (31.8-e, -57), (31.8, -57+e), (31.8, -36), (-4, -36)]
    m.prism(low, -2, 20.2, PANE, cap=False, roof=high)
    shaft = [(-4, -57), (31.8, -57), (31.8, -41.5), (28.4, -41.5), (28.4, -36),
             (-1.6, -36), (-1.6, -45), (-4, -45)]
    crown = 3.2
    m.prism(shaft, 20.2, TOP-crown, SKY, cap="a9aca8")
    m.cap([(28.4, -41.5), (31.8, -41.5), (31.8, -36), (28.4, -36)], DECK, PAVE)
    m.prism([(28.4, -41.5), (31.8, -41.5), (31.8, -36), (28.4, -36)], 20.2, DECK, SKY, cap=False)
    m.prism([(-4, -45), (-1.6, -45), (-1.6, -36), (-4, -36)], 20.2, DECK, SKY, cap=PAVE)
    floors = 19
    rise = (TOP-crown-DECK)/floors
    for side, w in enumerate(m.walls(shaft)):
        n = max(1, round(w.length/2.2))
        step = w.length/n
        bottom = 5.6 if side == 0 else DECK if side in (3, 4, 5, 6) else 20.2
        for j in range(n):
            if m.detail or side < 2 or side == 4:
                pleat(m, w, j*step, step, bottom if side else 20.2, TOP, .42, PANE)
            for i in range(floors):
                if occupied(41, side, i, j) < .15:
                    a, b = .05+.12*.37+.06, .05+.8*.37+.06
                    l, r = (j+.12)*step, (j+.8)*step
                    z = DECK+i*rise+.45
                    m.quad(w.pt(l, z, a), w.pt(r, z, b), w.pt(r, z+rise-.9, b),
                           w.pt(l, z+rise-.9, a), warm("7d98a5"))
                elif m.detail and w.length > 8 and occupied(43, side, i, j) < .24:
                    # Small operable vents scatter pale notes over the grid.
                    a, b = .05+.2*.37+.05, .05+.8*.37+.05
                    l, r = (j+.2)*step, (j+.8)*step
                    z = DECK+i*rise+.25
                    m.quad(w.pt(l, z, a), w.pt(r, z, b), w.pt(r, z+.75, b), w.pt(l, z+.75, a),
                           silvered("a5c5cc"))
        if m.detail:
            for i in range(floors+1):
                w.panel(w.length/2, DECK+i*rise-.08, w.length, .16, FRAME, .44)
        back = m.wall(w.b, w.a)
        back.panel(w.length/2, TOP-crown, w.length, crown, FRAME, .02)
    # Street frontages below the shaft.
    for side, a, b in ((0, (-4, -57), (26.6, -57)), (1, (31.8, -51.8), (31.8, -36))):
        w = m.wall(a, b)
        n = round(w.length/2.2)
        step = w.length/n
        for j in range(n):
            w.panel(j*step+.12, LOBBY, .24, 20.2-LOBBY, PLUM, .12)
            for i in range(3):
                if occupied(47, side, i, j) < .15:
                    w.panel((j+.55)*step, FLOORS[i]+.5, step-.55, 3.8, warm("83a0a8"), .08)
            if j % 2 == 0 and occupied(48, side, j) < .6:
                w.panel((j+1)*step, .3, step*1.6, 4.3, warm("9aa9a6"), .08)
        for z in (*FLOORS[:4],):
            w.panel(w.length/2, z-.17, w.length, .34, FRAME, .14)
    a, b, c, d = (26.6, -57, -2), (31.8, -51.8, -2), (31.8, -56.94, 20.2), (31.74, -57, 20.2)
    if m.detail:
        m.beam(a, d, .16, PALE, 4)
        m.beam(b, c, .16, PALE, 4)
    z = TOP-crown
    m.box(13, -47, z, 10.5, 10, 4.6, "c9ccca", top="e6e5df", bottom=False)
    m.box(2.8, -41.2, z, 5.6, 6, 2.6, "9fa9ab", bottom=False)
    if m.detail:
        for x, y, u, v in ((4, -51.5, 7, 4), (23, -51.5, 5, 5), (22.6, -42, 4.5, 6), (28.6, -51, 3, 6)):
            m.box(x, y, z, u, v, 2.1, "8c989c", top="b9bfbd", bottom=False)
            m.column(x, y, z+2.1, min(u, v)*.33, .35, "59666d", 9)


def academic_roof(m):
    """The upper teaching block, its box over the walk, and planted roofs."""
    y0, y1 = -35.4, -9
    plan = [(-23, y0), (26, y0), (26, y1), (-23, y1)]
    m.prism(plan, DECK, ACADEMIC, SKY, cap=False)
    parapet(m, plan, ACADEMIC, .9, PALE, .8)
    box = [(-33, -34), (-23, -34), (-23, -20), (-33, -20)]
    m.prism(box, 24.2, ACADEMIC+.9, SKY, cap=PAVE)
    m.cap(box[::-1], 24.2, SOFFIT)
    m.box(-10, -22.2, ACADEMIC, 20, 21, .35, SEDUM, bottom=False)
    m.box(14, -22.2, ACADEMIC, 19, 21, .35, SEDUM, bottom=False)
    for key, ring in ((51, plan), (52, box)):
        for side, w in enumerate(m.walls(ring)):
            if (key == 52 and side == 1) or (key == 51 and side == 0):
                continue
            n = round(w.length/2.75)
            step = w.length/n
            z = DECK if key == 51 else 24.2
            for j in range(n):
                if m.detail:
                    w.panel(j*step+.07, z, .14, ACADEMIC-z, FRAME, .07)
                for i in range(2):
                    if occupied(key, side, i, j) < .16 and not (key == 51 and side == 3 and j*step < 28 and j*step > 9):
                        w.panel((j+.5)*step, DECK+.5+i*4.2, step-.4, 3.2, warm("83a0a8"), .06)
            w.panel(w.length/2, DECK+4.1, w.length, .22, FRAME, .09)
    # Houston Street terrace, west of the tower.
    m.prism([(-26, -51), (-4.3, -51), (-4.3, -36), (-26, -36)], DECK, 28.8, SKY, cap="c3c4be")
    if m.detail:
        for k in range(5):
            m.box(-15.2, -49.4+k*2.7, 28.8, 20.6, .35, .16, "9ca19e", bottom=False)
    # Sedum beside the Mercer Street edge and the court between the blocks.
    m.box(20, 5.5, DECK, 19, 13, .4, SEDUM, bottom=False)
    m.box(-12, -4.6, DECK, 30, 6, .35, "7b8060", bottom=False)


def garden(m):
    """Sixth-floor terrace facing Bleecker Street."""
    m.box(0, 49.4, DECK, 58, 10.6, .3, "aaa89e", bottom=False)
    for x, y, w, d in ((-19, 52, 17, 4), (3, 52.3, 19, 3.4), (23, 50, 10, 8), (-23, 46.4, 8, 3)):
        m.box(x, y, DECK+.3, w, d, .5, "8f9088", top="72865a", bottom=False)
    m.box(22, 35.5, DECK, 17, 13, .45, "8f9088", top="72865a", bottom=False)
    if m.detail:
        for x, y, h in ((-25, 52, 4.2), (-19.5, 51.6, 3.5), (-13, 52.4, 4.4), (-2, 52.4, 3.7),
                        (4, 52, 4.4), (10, 52.4, 3.5), (21, 52, 4.4), (25, 48.6, 3.8),
                        (17, 37, 3.6), (25, 34, 4.1)):
            m.tree(x, y, DECK+.8, h, "birch")
        for x in range(-16, 17, 8):
            m.box(x, 47, DECK+.3, 3.2, .7, .45, "a78d68", bottom=False)


def build(m):
    lobby(m, [(-30.4, -55.6), (-4, -55.6), (-4, -36), (30.4, -36), (30.4, 55.6), (-30.4, 55.6)], 1)
    m.prism(SOUTH, LOBBY, DECK, SKY, PAVE)
    m.cap(SOUTH[::-1], LOBBY, PLUM)
    zones = {0: ((0, .5, 0, 4), (.5, .82, 2, 4)),
             3: ((0, .16, 1, 4), (.16, .34, 0, 4), (.43, .6, 2, 4), (.6, .8, 0, 3)),
             4: ((0, .1, 0, 4),),
             5: ((.08, .24, 1, 4), (.33, .5, 0, 4), (.5, .6, 2, 4), (.7, .84, 1, 3), (.88, 1, 0, 4))}
    for side, w in enumerate(m.walls(SOUTH)):
        if side in zones:
            podium_wall(m, w, side, zones[side])
            # A thin glass guard above the street wall.
            w.panel(w.length/2, DECK, w.length, 1.1, FRAME, -.1)
            m.wall(w.b, w.a).panel(w.length/2, DECK, w.length, 1.1, FRAME, .16)
    academic_roof(m)
    garden(m)
    student_houses(m)
    faculty_tower(m)
    # Entrances: Mercer Street, Bleecker Street corner and the faculty lobby.
    for x, y, w, d in ((32.2, 10, 3.6, 15), (20, 57.6, 24, 3.2), (32.2, 50, 3.4, 14), (8, -58, 9, 2.4)):
        m.box(x, y, 4.75, w, d, .42, PLUM)
    for x, y in ((31.6, 10), (18, 56.6), (31.4, 50), (8, -57.6), (-30.8, -20)):
        m.light(x, y, 4.2, 8, "ffc58c")
