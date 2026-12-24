"""The Westin at Copley Place: a six-sided room tower on a banded wedge podium.

City survey outlines and heights, with original facade work. Floor, bay and
material observations come from the references in source.json.
"""
from math import hypot
from art import glass, clear_glass, metal, pavers, warm, edges
from details import flag, shrub

# Counterclockwise from the southwest. Stuart St, the southeast cut,
# Dartmouth St, the Copley Square corner, Huntington Ave, the west tip.
PODIUM = [(-35.12, -27.94), (65.63, 5.18), (69.5, 12.43),
          (52.25, 64.68), (40.69, 67.18), (-40.5, -22.94)]
TOWER = [(-21.06, -23.57), (22.38, -9.38), (25.94, -2.19),
         (17.63, 23.93), (4.38, 26.93), (-32.25, -13.75)]
ROOFTOP = [(-11.18, -14.07), (16, -5.13), (18.75, .37),
           (13.19, 17.62), (5.44, 19.31), (-18.56, -7.63)]
STEP = [(25.94, -2.19), (34.5, .56), (26.19, 26.68), (17.63, 23.93)]
PORCH = [(68.32, 16.18), (70.19, 17.12), (70.88, 18.37), (62.4, 44.6),
         (60.63, 50.37), (59.25, 50.68), (57.25, 49.56)]
CANOPY = [(-28.56, -9.69), (6.82, 29.68), (3.88, 32.31), (-31.56, -6.94)]

PLACE = dict(name="The Westin Copley Place", at=[-71.0776447, 42.3482898], angle=0,
             group="tower", order=30, view=[8, 8, 50, 17.5, 60, 186], detail=62,
             anchor=[0, 0, 127],
             # Podium, tower, vestibule and canopy anchors. Neighbors stay out.
             replace=[[(-37, -31), (67.5, 2.6), (73, 12.6), (54.4, 67.6), (39.4, 70.8), (-44.5, -22.6)]],
             # Survey walk edges and lane paint that ran beneath the arcade.
             roadCut=[[(-35.42, -29.2), (66.42, 4.27), (70.72, 12.33), (53.12, 65.63), (40.28, 68.4), (-42.03, -23.02)]],
             # Only the footbridge span. The Copley Place atrium remains.
             buildingCut=[[(44.8, -32), (52.4, -32), (52.4, 1), (44.8, 1)]])

STONE = "c8bbae"
PALE = "d6cabd"
PEBBLE = "857369"
JOINT = "a39488"
ROOF = "b6b0a6"
PANE = glass("86a9ba")
DRAPE = glass("bccdd2")
DARK = glass("405159")
LOUVER = "4d4a48"
FRAME = metal("4a5558")
WHITE = metal("e4e8e5")
ROOM = warm("93adb5")
LOBBY = warm("4c6069")
ATTIC = warm("4a5c65")

SHOP, DECK = 11.6, 30.6          # Underside of the banded floors, podium roof
FIRST, LAST, FLOORS = 37.4, 118.31, 29
STOREY = (LAST-FIRST)/FLOORS
SILL = 1.42
BAYS = (10, 2, 6, 2, 12, 3)      # Room modules on each tower face


def inset(ring, d):
    """Parallel outline of a convex footprint. Positive moves inward."""
    lines = []
    for (x, y), (u, v) in edges(ring):
        n = hypot(u-x, v-y)
        a, b = (v-y)/n, -(u-x)/n
        lines.append((a, b, a*x+b*y-d))
    out = []
    for (a, b, c), (e, f, g) in zip(lines[-1:]+lines[:-1], lines):
        k = a*f-b*e
        out.append(((c*f-b*g)/k, (a*g-c*e)/k))
    return out


def pick(*key):
    n = 2166136261
    for k in key:
        n = ((n ^ (k+37))*16777619) & 0xffffffff
    n ^= n >> 15
    return (n*2246822519 & 0xffffffff)/4294967296


def shaft(m):
    m.prism(TOWER, DECK, FIRST, STONE, cap=False)
    base = m.walls(TOWER)
    # Tall service openings under the first room floor.
    for f, n in ((0, 5), (4, 6), (5, 1)):
        w = base[f]
        step = w.length/n
        for i in range(n):
            wide = step-1.45 if n > 1 else 9.2
            w.panel(step*(i+.5), 32.05, wide, 3.75, LOUVER)
    if m.detail:
        for w in base:
            w.panel(w.length/2, 36.42, w.length, .13, JOINT, .04)

    core = inset(TOWER, .34)
    m.sides(core, FIRST, core, LAST, PANE)
    for i in range(FLOORS):
        z = FIRST+i*STOREY
        m.sides(TOWER, z, TOWER, z+SILL, PALE)
        if m.detail:
            m.cap(TOWER, z+SILL, PALE, [core[::-1]])
            if i:
                # The soffit that shades each window below.
                for (a, b), (c, d) in zip(edges(TOWER), edges(core)):
                    m.quad((*b, z), (*a, z), (*c, z), (*d, z), JOINT)
        for w in base:
            w.panel(w.length/2, z+.36, w.length, .68, PEBBLE, .03)
    for f, (w, n) in enumerate(zip(base, BAYS)):
        g = m.wall(core[f], core[(f+1) % 6])
        step = g.length/n
        for j in range(n):
            if j:
                w.panel(w.length*j/n, FIRST, .46, LAST-FIRST, STONE, .06)
            if m.detail:
                panes = 5 if step > 6 else 4
                for k in range(1, panes):
                    g.panel(step*(j+k/panes), FIRST, .085, LAST-FIRST, FRAME, .05)
            for i in range(FLOORS):
                z = FIRST+i*STOREY+SILL
                r = pick(f, i, j)
                half = step/2-.34
                side = -1 if pick(i, j, f, 7) < .5 else 1
                if r < .17:
                    # Same occupied rooms near and far.
                    g.panel(step*(j+.5)+side*half/2, z, half, STOREY-SILL, ROOM, .025)
                elif m.detail and r > .66:
                    g.panel(step*(j+.5)+side*half/2, z, half, STOREY-SILL, DRAPE, .025)


def crown(m):
    rim = inset(TOWER, .85)
    m.sides(TOWER, LAST, TOWER, 121.3, STONE)
    m.cap(TOWER, 121.3, PALE, [rim[::-1]])
    m.sides(rim[::-1], 120.3, rim[::-1], 121.3, STONE)
    m.cap(rim, 120.3, ROOF)
    for w in m.walls(TOWER):
        w.panel(w.length/2, 119.05, w.length, 1.62, PEBBLE, .03)
    m.prism(ROOFTOP, 120.3, 125.2, STONE, ROOF)
    if m.detail:
        w = m.walls(ROOFTOP)
        m.edge(ROOFTOP, 125.2, .13, PALE, 4)
        w[4].panel(w[4].length*.42, 121.2, 12.5, 3.2, "879087")
        w[5].panel(3.4, 121.1, 3.1, 3.3, "a9b7bc")
        for f in (0, 2, 4):
            for z in (121.9, 123.7):
                w[f].panel(w[f].length/2, z, w[f].length, .1, JOINT, .03 if f != 4 else .02)
        # Housings and vents from the roof survey.
    for x, y, a, b, h in ((2.45, 2.95, 3.1, 1.75, 1.1), (10.44, 8.75, 1.5, 1.6, .7),
                          (-4.87, -3.4, 1.55, 1.3, .4), (-7.25, -4.42, 1.08, 1.15, .4),
                          (-8.98, -6.07, .97, .75, .4), (-8.57, -7.33, 2, .85, .4),
                          (-1.95, 2.78, 1.42, 1.4, .4), (1.19, 3.84, 1.2, 1, .4),
                          (3.08, 8.4, 1.06, .9, .4), (-4.28, .6, .88, .8, .4)):
        if m.detail or h > 1:
            m.box(x, y, 125.2, a, b, h, "d6d6cf", .3, bottom=False)


def shopfront(m):
    """Open piers with the lobby set back behind them."""
    core = inset(PODIUM, 2.5)
    with m.drape():
        m.cap(inset(PODIUM, -1.1), .16, pavers("d3c6b8"), [inset(PODIUM, 2.7)[::-1]])
    m.sides(core, -3, core, SHOP, DARK)
    walls = m.walls(PODIUM)
    glassed = m.walls(core)
    for f, n in ((0, 12), (1, 1), (2, 6), (3, 1), (4, 14)):
        w, g = walls[f], glassed[f]
        step = w.length/n
        for i in range(n):
            s = step*i
            if i or f in (2, 3, 4):
                w.box(max(s, .5), -3, 1.12, 1.05, SHOP+3, STONE, -.54, top=False)
        t = g.length/n
        for i in range(n):
            x = t*(i+.5)
            if m.detail:
                for k in range(1, 4):
                    g.panel(t*(i+k/4), 0, .1, SHOP, FRAME, .06)
            if f == 3 or (f == 2 and i in (1, 4, 5)) or (f == 4 and i in (0, 7, 9, 10)):
                g.panel(x, .75, t*.42, 2.85, LOBBY, .03)
        if m.detail:
            for z in (.35, 3.85, 7.6):
                g.panel(g.length/2, z, g.length, .2, FRAME, .08)
    # Solid Stuart Street service front with recessed openings.
    w = walls[0]
    step = w.length/12
    for i in range(12):
        s = step*(i+.5)
        if i in (3, 4, 8):
            w.panel(s, 5.6, step-1.1, SHOP-5.6, STONE, -.25)
        else:
            w.panel(s, -3, step-1.1, SHOP+3, STONE, -.25)
            if i % 3 != 2:
                w.panel(s, 6.1, step-2.6, 2.6, DARK, -.21)
            if m.detail:
                w.panel(s, 4.1, step-1.1, .85, PEBBLE, -.21)
                w.panel(s, 9.75, step-1.1, .85, PEBBLE, -.21)
    # The narrow west tip comes down to the pavement.
    w = walls[5]
    w.panel(w.length/2, -3, w.length, SHOP+3, STONE, 0)
    w.panel(w.length/2, 6.1, w.length-2.2, 3.1, DARK, .04)
    w.panel(w.length/2, 3.8, w.length, .95, PEBBLE, .04)
    for end, wall in ((1, walls[4]), (0, walls[0])):
        s = wall.length-1.3 if end else 1.3
        wall.panel(s, -3, 2.6, SHOP+3, STONE, 0)


def strips(m, w, f):
    """Exposed-pebble bands, pale piers and the small attic windows."""
    full = w.length
    corner = {2: (0, full-5), 4: (5, full)}.get(f, (0, full))
    if f != 3:
        a, b = corner
        n = max(1, round((b-a)/3.65))
        for z, h in ((14.35, .85), (17.25, .95)):
            if m.detail and f in (0, 2, 4):
                for i in range(n):
                    w.panel(a+(b-a)*(i+.5)/n, z, (b-a)/n-.5, h, PEBBLE)
            else:
                w.panel((a+b)/2, z, b-a, h, PEBBLE)
    n = max(1, round(full/7.3))
    for z in (20.65, 23.65):
        if m.detail and f in (0, 2, 4):
            for i in range(n):
                w.panel(full*(i+.5)/n, z, full/n-.6, 1.18, PEBBLE)
        else:
            w.panel(full/2, z, full, 1.18, PEBBLE)
    w.panel(full/2, 28.75, full, 1.4, PEBBLE)
    count = {0: 28, 1: 2, 2: 14, 3: 3, 4: 32, 5: 2}[f]
    for i in range(count):
        if f in (0, 4) and i % 9 in (3, 4):
            continue
        used = pick(f, i, 91) < .16
        if m.detail or used:
            w.panel(full*(i+.5)/count, 26.35, 2.7 if f == 3 else 1.85, 1.4,
                    ATTIC if used else DARK, .05)
    if m.detail:
        for z in (12.9, 19.35, 22.72, 25.55, 28.2):
            w.panel(full/2, z, full, .11, JOINT, .025)


def podium(m):
    m.prism(PODIUM, SHOP, DECK, STONE, ROOF, bottom=True)
    walls = m.walls(PODIUM)
    for f, w in enumerate(walls):
        strips(m, w, f)
    # Glazed corner room over the Copley Square entrance.
    for f, a, b in ((2, walls[2].length-4.6, walls[2].length), (3, 0, walls[3].length), (4, 0, 4.6)):
        w = walls[f]
        w.panel((a+b)/2, 13.95, b-a, 4.55, PANE, .06)
        if m.detail:
            for z in (13.95, 15.05, 17.35, 18.42):
                w.panel((a+b)/2, z, b-a, .13, FRAME, .1)
            n = 5 if f == 3 else 2
            for i in range(n+1):
                w.panel(min(b-.08, max(a+.08, a+(b-a)*i/n)), 13.95, .14, 4.6, FRAME, .11)
    walls[3].panel(3.6, 15.18, 2.1, 2.17, ROOM, .08)
    m.prism(STEP, DECK, 33.9, STONE, ROOF)
    m.edge(PODIUM, DECK+.05, .16, PALE, 4)
    if m.detail:
        rail = inset(PODIUM, .8)
        for a, b in (rail[1:3], rail[2:4], rail[3:5]):
            m.beam((*a, 31.65), (*b, 31.65), .05, "b9bdb8", 3)
            n = max(1, round(hypot(b[0]-a[0], b[1]-a[1])/4))
            for i in range(n+1):
                x, y = a[0]+(b[0]-a[0])*i/n, a[1]+(b[1]-a[1])*i/n
                m.beam((x, y, DECK), (x, y, 31.65), .045, "b9bdb8", 3)
        m.box(31.3, 3.1, 33.9, 1, 1.4, .35, "d6d6cf", .3, bottom=False)
        for i in range(5):
            shrub(m, -38.1+i*1.25, -22.9-i*1.05, DECK, .62, "688f55", 6)


def entrances(m):
    # Six glass canopy bays above the Huntington Avenue driveway.
    a, b, c, d = CANOPY
    m.quad((*a, 9.9), (*b, 9.9), (*c, 8.9), (*d, 8.9), clear_glass("a9c8cb"))
    for i in range(7):
        t = i/6
        p = [a[k]+(b[k]-a[k])*t for k in (0, 1)]
        q = [d[k]+(c[k]-d[k])*t for k in (0, 1)]
        m.beam((*p, 9.82), (*q, 8.82), .19, FRAME, 4)
        if i < 6:
            u = [a[k]+(b[k]-a[k])*(t+1/12) for k in (0, 1)]
            v = [d[k]+(c[k]-d[k])*(t+1/12) for k in (0, 1)]
            if m.detail:
                m.beam((*u, 9.85), (*v, 8.85), .08, FRAME, 4)
            if i % 2 == 0:
                x, y = (u[0]+v[0])/2, (u[1]+v[1])/2
                m.light(x, y, 8.6, 8.5, "ffc47c", True)
    m.beam((*c, 8.85), (*d, 8.85), .23, FRAME, 4)
    m.beam((*a, 9.85), (*b, 9.85), .16, FRAME, 4)
    # The lower west end of the canopy.
    tail = [(-34.37, -16.13), (-28.56, -9.69), (-31.56, -6.94), (-33.37, -7.75), (-35.06, -12)]
    m.prism(tail, 5.95, 6.3, FRAME, clear_glass("a9c8cb"), bottom=True)
    for x, y in ((-34.3, -12), (-32.8, -8.2)):
        m.column(x, y, -2, .15, 7.95, FRAME, 6, cap=False)

    # Shallow glazed front along Dartmouth Street.
    m.prism(PORCH, -2, 6.9, glass("63818a"), glass("7fa2a6"))
    m.edge(PORCH, 6.9, .12, FRAME, 4)
    long = m.wall((70.88, 18.37), (62.4, 44.6))
    for i in (2, 5):
        long.panel(long.length*(i+.5)/8, .7, 2.6, 2.7, LOBBY)
    if m.detail:
        for i in range(9):
            t = i/8
            p = (70.88-8.48*t, 18.37+26.23*t)
            long.panel(min(long.length-.1, max(.1, long.length*t)), 0, .16, 6.9, FRAME, .06)
            m.beam((*p, 6.95), (p[0]-2.05, p[1]-.66, 6.95), .07, FRAME, 4)
        long.panel(long.length/2, 3.75, long.length, .18, FRAME, .07)
        front = m.wall(PODIUM[4], PODIUM[5])
        flag(m, *front.xy(17, 4.3), 0, 11.2, 1.15)
        for s in (19.1, 21.2):
            x, y = front.xy(s, 4.3)
            m.column(x, y, 0, .11, 11.2, "e6e2d6", 7, .07)
            m.box(x+1.05, y, 9.1, 1.9, .05, 1.9, "e9eceb", .15)
    m.light(*m.wall(PODIUM[3], PODIUM[4]).pt(5.8, 6.4, 1), 9, "ffc47c")


def footbridge(m):
    """Enclosed crossing over Stuart Street, open to the road below."""
    left = [(45.12, -1.6), (45.64, -32)]
    right = [(51.45, .5), (52.03, -32)]
    ridge = [(47, -1.0), (47.5, -32)], [(49.69, -.1), (50.25, -32)]
    base, eave, top = 8.35, 12.1, 14.4
    deck = [left[1], right[1], right[0], left[0]]
    m.prism(deck, base-.55, base, PALE, bottom=True)
    for (a, b), (c, d), out in ((left[::-1], ridge[0][::-1], 1), (right, ridge[1], -1)):
        # Each side is wound outward, from one landing to the other.
        if out == 1:
            a, b, c, d = b, a, d, c
        m.quad((*a, base), (*b, base), (*b, eave), (*a, eave), PANE)
        m.quad((*a, eave), (*b, eave), (*d, top), (*c, top), glass("9db9bd"))
        w = m.wall(a, b)
        for z in (base+.15, eave):
            m.beam(w.pt(0, z, .08), w.pt(w.length, z, .08), .17, WHITE, 4)
        if m.detail:
            n = 8
            for i in range(n+1):
                m.beam(w.pt(w.length*i/n, base, .08), w.pt(w.length*i/n, eave, .08), .1, WHITE, 4)
                t = i/n
                m.beam(w.pt(w.length*t, eave, .05),
                       (c[0]+(d[0]-c[0])*t, c[1]+(d[1]-c[1])*t, top), .07, WHITE, 4)
                if i < n:
                    z = (base+.2, eave-.1) if i % 2 else (eave-.1, base+.2)
                    m.beam(w.pt(w.length*i/n, z[0], .08), w.pt(w.length*(i+1)/n, z[1], .08), .1, WHITE, 4)
    m.quad((*ridge[0][1], top), (*ridge[1][1], top), (*ridge[1][0], top), (*ridge[0][0], top), "dedfd8")
    # Close the atrium nose exposed by removing the survey's solid span.
    end = m.wall(right[1], left[1])
    end.panel(end.length/2, -2, end.length, base+1.45, DARK, 0)
    for t in (.3, .7):
        x = 48.3+.55*t
        m.light(x, -32*t, 11.2, 5.5, "ffe0ae", True)


def build(m):
    shopfront(m)
    podium(m)
    entrances(m)
    footbridge(m)
    shaft(m)
    crown(m)
