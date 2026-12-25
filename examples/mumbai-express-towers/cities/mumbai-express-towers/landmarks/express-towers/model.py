"""Express Towers, Nariman Point. Joseph Allen Stein, 1972."""
from math import cos, pi, sin
from art import glass, leaf, metal, turf, warm, window


# Structural grid: six 6 m bays on north and south, four 9 m bays on east and west.
HALF = 18
FIRST, STOREY, TYPICAL = 16.91, 3.6, 23
ROOF = FIRST+STOREY*TYPICAL
TOP = 105
WEST, EAST, SOUTH, NORTH = -31, 31, -25, 0      # podium
UNDER, SILL, HEAD, RIM, TERRACE = 5.4, 7.6, 12.2, 14.5, 13.4

PLACE = dict(name="Express Towers", at=[72.822082, 18.928062], angle=3,
             group="attraction", view=[0, -3, 47, 17.75, 60, 120], detail=72,
             replace=[[(WEST, SOUTH), (EAST, SOUTH), (EAST, NORTH), (HALF, NORTH),
                       (HALF, HALF), (-HALF, HALF), (-HALF, NORTH), (WEST, NORTH)]],
             lot=dict(ground=[(-31.5, -25.5), (31.5, -25.5), (31.5, .5), (19.5, .5),
                              (19.5, 19.5), (-19.5, 19.5), (-19.5, .5), (-31.5, .5)],
                      surface="plaza"))

MOSAIC = "6c7072"
FRAME = "a3a7a4"
DARK = "4a4f51"
PIER = "7c8182"
SOFFIT = "d9c89b"
GOLD = "c2a35c"
PAVING = "a9a59a"
GLASS = glass("5f8580")
SMOKE = glass("3c5254")
MULLION = metal("768584")
LIT = (window("6f8780"), warm("8b8973"), window("647e7a"))

DEEP = 1.35          # balcony projection
DROP = .92           # underside of a balcony below the floor above


def square(h):
    return [(-h, -h), (h, -h), (h, h), (-h, h)]


def rounded(w, s, e, n, r, steps):
    ring = []
    for x, y, start in ((e-r, s+r, -.5), (e-r, n-r, 0), (w+r, n-r, .5), (w+r, s+r, 1)):
        for i in range(steps+1):
            a = pi*(start+.5*i/steps)
            ring.append((x+r*cos(a), y+r*sin(a)))
    return ring


def balcony(m, wall, a, b, floor):
    """Shallow sunshade gallery with a long slot between two short ones."""
    lo, hi = floor-DROP, floor+.12
    def flat(z, near, far, tint, up=True):
        p = [wall.pt(a, z, far), wall.pt(b, z, far), wall.pt(b, z, near), wall.pt(a, z, near)]
        m.quad(*(p if up else p[::-1]), tint)
    mid, w = (a+b)/2, b-a
    flat(lo, 0, DEEP, SOFFIT, False)
    if m.detail:
        wall.panel(mid, lo, w, .3, FRAME, DEEP)
        wall.panel(mid, hi-.2, w, .2, FRAME, DEEP)
        for s, t in ((a+.11, .22), (a+w*.22, .26), (b-w*.22, .26), (b-.11, .22)):
            wall.panel(s, lo+.3, t, hi-lo-.5, FRAME, DEEP)
        flat(lo+.3, 0, DEEP, DARK)
        flat(hi, DEEP-.26, DEEP, FRAME)
        for s, flip in ((a, False), (b, True)):
            q = [wall.pt(s, lo, 0), wall.pt(s, lo, DEEP), wall.pt(s, hi, DEEP), wall.pt(s, hi, 0)]
            m.quad(*(q[::-1] if flip else q), PIER)
    else:
        wall.panel(mid, lo, w, hi-lo, FRAME, DEEP)


def tower(m):
    for j, wall in enumerate(m.walls(square(HALF))):      # south, east, north, west
        bays = (6, 4, 6, 4)[j]
        width = wall.length/bays
        for i in range(bays):
            left, right = i*width, (i+1)*width
            # The north half stands clear of the podium and starts lower.
            clear = j == 2 or (j == 1 and i >= 2) or (j == 3 and i < 2)
            low = -1 if clear else 0
            foot = FIRST-STOREY if clear else TERRACE
            wall.panel((left+right)/2, foot, width, ROOF-foot, GLASS, 0)
            panes = 4 if width < 7 else 6
            step = width/panes
            if m.detail:
                for k in range(1, panes):
                    wall.panel(left+k*step, foot, .1, ROOF-foot, MULLION, .05)
            for f in range(low, TYPICAL):
                z = FIRST+f*STOREY
                balcony(m, wall, left+.34, right-.34, z+STOREY)
                n = (f*37+i*23+j*61+f*i*7+(f//3)*11) % 47
                if n < 11:
                    count = 1+n % 3
                    at = (n*5+f) % (panes-count+1)
                    wall.panel(left+(at+count/2)*step, z+.32, count*step-.16, 2.1,
                               LIT[(n+f) % 3], .03)
        for i in range(1, bays):
            foot = 0 if j == 2 or (j == 1 and i >= 2) or (j == 3 and i <= 2) else TERRACE
            wall.box(i*width, foot, .5, .8, ROOF-foot, PIER, .1, False)
        for f in range(TYPICAL):
            if m.detail:
                wall.panel(HALF, FIRST+f*STOREY+2.02, 36, .09, MULLION, .055)
            else:      # one deck per face joins the galleries from afar
                z = FIRST+(f+1)*STOREY+.12
                m.quad(wall.pt(.34, z, DEEP), wall.pt(35.66, z, DEEP),
                       wall.pt(35.66, z, 0), wall.pt(.34, z, 0), DARK)
    for x in (-HALF, HALF):
        for y in (-HALF, HALF):
            m.box(x, y, 0 if y > 0 else TERRACE, .95, .95, ROOF-(0 if y > 0 else TERRACE), PIER, top=False)


def base(m):
    """North half at street level: mosaic walls and shopfronts, without signs."""
    ring = [(-HALF, NORTH), (HALF, NORTH), (HALF, HALF), (-HALF, HALF)]
    m.sides(ring, 0, ring, FIRST-STOREY, MOSAIC)
    for j, wall in enumerate(m.walls(ring)):
        if not j:
            continue
        bays = 6 if j == 2 else 2
        width = wall.length/bays
        for i in range(bays):
            s = (i+.5)*width
            wall.panel(s, .5, width-1.5, 4.1, LIT[1] if (i+j) % 3 == 0 else SMOKE, .06)
            wall.panel(s, 6.3, width-1.5, 4.4, SMOKE, .06)
            if m.detail:
                wall.box(s, 5, width-.9, 1.1, .28, FRAME, .55)
                for k in range(1, 4):
                    wall.panel(s-(width-1.5)/2+k*(width-1.5)/4, 6.3, .1, 4.4, MULLION, .1)


def podium(m):
    steps = 5 if m.detail else 2
    outer = rounded(WEST, SOUTH, EAST, NORTH, 3.2, steps)
    inner = rounded(WEST+.7, SOUTH+.7, EAST-.7, NORTH-.7, 2.5, steps)
    core = rounded(WEST+4.5, SOUTH+4.5, EAST-4.5, NORTH-.7, .8, 1)
    m.sides(core, 0, core, UNDER, SMOKE)
    for a, b, c in ((outer, UNDER, SILL), (outer, HEAD, RIM)):
        m.sides(a, b, a, c, MOSAIC)
    for i, z, up in ((0, UNDER, False), (1, SILL, True), (2, HEAD, False)):
        # Undersides and the ledge that holds the recessed glazing.
        for k in range(len(outer)):
            n = (k+1) % len(outer)
            p = [(*outer[k], z), (*outer[n], z), (*inner[n], z), (*inner[k], z)]
            if i == 0:
                continue
            m.quad(*(p if up else p[::-1]), FRAME if up else DARK)
    # One broad underside, facing down.
    w, e, s, n = WEST+.9, EAST-.9, SOUTH+.9, NORTH-.9
    m.quad((w, n, UNDER+.02), (e, n, UNDER+.02), (e, s, UNDER+.02), (w, s, UNDER+.02), DARK)
    for k in range(len(outer)):
        q = (k+1) % len(outer)
        m.quad((*inner[k], UNDER), (*inner[q], UNDER), (*outer[q], UNDER), (*outer[k], UNDER), DARK)
    m.sides(inner, SILL, inner, HEAD, SMOKE)
    # Parapet coping and the terrace set behind it.
    for k in range(len(outer)):
        q = (k+1) % len(outer)
        m.quad((*outer[k], RIM), (*outer[q], RIM), (*inner[q], RIM), (*inner[k], RIM), FRAME)
        m.quad((*inner[q], TERRACE), (*inner[k], TERRACE), (*inner[k], RIM), (*inner[q], RIM), MOSAIC)
    m.cap(inner, TERRACE, PAVING)

    # Upright fins divide the ribbon; brass-coloured mosaic marks each joint.
    for j, (a, b) in enumerate((((WEST+3.2, SOUTH), (EAST-3.2, SOUTH)),
                                ((EAST, SOUTH+3.2), (EAST, NORTH-3.2)),
                                ((EAST-3.2, NORTH), (HALF+1.4, NORTH)),
                                ((-HALF-1.4, NORTH), (WEST+3.2, NORTH)),
                                ((WEST, NORTH-3.2), (WEST, SOUTH+3.2)))):
        wall = m.wall(a, b)
        n = round(wall.length/(1.55 if m.detail else 3.1))
        step = wall.length/n
        for i in range(n+1):
            s = i*step
            if m.detail:
                wall.box(s, SILL, .24, .62, HEAD-SILL, FRAME, -.35, False)
            else:
                wall.panel(s, SILL, .34, HEAD-SILL, FRAME, -.05)
            wall.panel(s, HEAD+.12, .2, RIM-HEAD-.12, GOLD, .05)
            if m.detail:
                wall.panel(s, UNDER, .2, SILL-UNDER-.1, GOLD, .05)
        n = round(wall.length/1.55)       # the same rooms at both detail levels
        step = wall.length/n
        for i in range(n):
            code = (i*17+j*29+i*i*3) % 23
            if code < 5:
                wall.panel((i+.5)*step, SILL+.35, step-.4, 3.6, LIT[code % 3], -.64)
    if m.detail:
        for x in (WEST+3.2, EAST-3.2):
            for y in (SOUTH+3.2, NORTH-3.2):
                for i in (1, 2, 3):
                    t = i*pi/8+(0 if x > 0 and y > -9 else pi/2 if y > -9 else pi if x < 0 else 1.5*pi)
                    m.box(x+2.9*cos(t), y+2.9*sin(t), SILL, .5, .24, HEAD-SILL, FRAME, t, False, False)

    for x in range(-27, 28, 9):
        m.box(x, SOUTH+2.1, 0, .8, .8, UNDER, PIER, top=False, bottom=False)
    for x in (WEST+2.1, EAST-2.1):
        for y in (-15, -7):
            m.box(x, y, 0, .8, .8, UNDER, PIER, top=False, bottom=False)
    # Planted edge below the overhang, open in the middle for the entrance.
    for x in (-17.5, 17.5):
        m.box(x, SOUTH+.9, 0, 21, 1.2, .8, MOSAIC, bottom=False)
        m.box(x, SOUTH+.9, .8, 20.6, .9, .8, leaf("4f6b3f"), bottom=False)
    m.box(0, SOUTH+4.4, .1, 9, .2, 4.2, LIT[1], top=False, bottom=False)


def terrace(m):
    for x in (-24.6, 24.6):
        m.box(x, -12.5, TERRACE, 8.2, 19, .42, FRAME, top=turf("6f8a4c"), bottom=False)
        if m.detail:
            m.box(x, -12.5, TERRACE+.42, 1.5, 19, .06, PAVING, bottom=False)
        for y in (-19.5, -12.5, -5.5):
            m.tree(x-2.3 if x > 0 else x+2.3, y, TERRACE+.42, 4.6)
        m.light(x, -12.5, TERRACE+1, 6, "ffd29a")
    m.box(0, SOUTH+2.4, TERRACE, 38, 1.7, .5, FRAME, top=leaf("58743f"), bottom=False)
    if m.detail:
        for x in range(-15, 16, 6):
            m.tree(x, SOUTH+2.4, TERRACE+.5, 2.6)
    for x in (-5, 5):
        m.light(x, SOUTH+1.4, 3.4, 7, "ffcf91")
    m.light(0, HALF+1.5, 3.4, 9, "ffd6a0")


def roof(m):
    lip = HALF+DEEP
    m.prism(square(lip), ROOF, ROOF+.65, PIER, cap="a3a49d", bottom=True)
    for wall in m.walls(square(lip)):
        wall.box(lip, ROOF+.65, 2*lip, .3, .4, FRAME, -.15)
    # Lift machinery and tanks behind the open screen of tall looped fins.
    deck = ROOF+.65
    m.box(0, 0, deck, 15.6, 15.6, 3.1, "777b79", top="8f918b", bottom=False)
    for wall in m.walls(square(9)):
        n = 12
        if not m.detail:       # same screen as a solid band with pale gaps
            wall.box(9, deck, 18, .75, TOP-deck, DARK, -.37)
        for i in range(n):
            s = (i+.5)*18/n
            if m.detail:
                for t in (-.42, .42):
                    wall.box(s+t, deck, .2, .75, TOP-deck, DARK, -.37)
                wall.box(s, TOP-.3, .64, .75, .3, DARK, -.37)
                wall.box(s, deck+1.5, .64, .3, .22, DARK, -.37)
            elif i < n-1:
                wall.panel(s+.75, deck+.2, .42, TOP-deck-.7, FRAME, .03)
    m.box(-3.2, 2.4, deck+3.1, 5, 4.2, .9, FRAME, bottom=False)
    m.column(4, -3, deck+3.1, 1.8, .95, FRAME, 12 if m.detail else 8)
    for x, y in ((-13.2, -10), (-13.2, -5.5), (13.4, 7), (13.4, 11.5)):
        m.box(x, y, deck, 2.6, 3.1, 1.7, "9ca19e", bottom=False)
        if m.detail:
            m.column(x, y, deck+1.7, .95, .16, DARK, 10)


def build(m):
    base(m)
    podium(m)
    tower(m)
    terrace(m)
    roof(m)
