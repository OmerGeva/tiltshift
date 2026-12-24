"""Boston University's Center for Computing & Data Sciences.

Six square volumes slide past one another above a long podium. Faces that
push out carry slanted rust fins, and faces that sit back carry upright
mirrored panels. Local +X runs east along Commonwealth Avenue. Plan positions
and most levels come from the Boston survey. Fin spacing, the split between
the third and fourth volumes and roof equipment are drawn by eye.
"""
from art import glass, metal, warm, leaf, pavers

PLACE = dict(name="Center for Computing & Data Sciences", at=[-71.1031, 42.35],
             angle=-9.17, group="tower", order=60,
             view=[8, 2, 43, 17.75, 62, 42], detail=60,
             replace=[[(-25.4, -17.6), (62, -18), (62, 3.4), (13.6, 3.9), (13.6, 18.6), (-25, 18.6)]],
             clear=[[(-26.4, -18.8), (63, -18.8), (63, 4.6), (19.2, 4.8), (19.2, 26.2), (-26.4, 26.2)]])

PANE = glass("7892a0")
DEEP = glass("3f535f")
LOBBY = glass("76817c")
ROOM = warm("9b927f")
SILVER = "d3dce1"
FRONT = "94604f"
RUST = "b35838"
TRIM = "3d4447"
SOFFIT = metal("86796c")
WOOD = "b08258"
SEDUM = leaf("7d8350")
DECK = pavers("bcb4a6")
WHITE = "e4e6e3"

# x0, x1, y0, y1, bottom, top, storeys, fins on S E N W
STACK = [(-25.6, 11.4, -11.1, 25.7, 19.3, 31.5, 2, "NW"),
         (-18.6, 18.6, -11.1, 25.7, 31.5, 43.7, 3, "EN"),
         (-18.6, 18.6, -18.1, 19.0, 43.7, 53.5, 2, "SE"),
         (-25.6, 11.4, -18.1, 19.0, 53.5, 68.3, 3, "SW"),
         (-25.6, 11.4, -11.1, 25.7, 68.3, 80.5, 2, "NW"),
         (-18.6, 18.6, -11.1, 25.7, 80.5, 93.0, 3, "EN")]
PODIUM = [(-25.8, -18.2), (62.5, -18.5), (62.6, 3.8), (13.9, 4.3), (14.1, 19.0), (-25.4, 19.0)]
LOW, TOP = 7.1, 19.3


def rect(x0, x1, y0, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def fin(m, w, s, z, h, lean, width, out):
    """One tilted blade. Its left edge stands proud, showing a rust return."""
    def p(t, height, d):
        return w.pt(min(w.length, max(0, t)), height, d)
    a, b = s, s+lean
    if max(a, b)+width < .05 or min(a, b) > w.length-.05:
        return
    m.quad(p(a, z, out), p(a+width, z, .1), p(b+width, z+h, .1), p(b, z+h, out), FRONT)
    m.quad(p(a, z, .06), p(a, z, out), p(b, z+h, out), p(b, z+h, .06), RUST)


def lean_of(side):
    return .95 if side in "SE" else -.95


def rooms(w, z, h, bays, key):
    """The same occupied rooms at both levels of detail."""
    step = w.length/bays
    for i in range(bays):
        if (i*37+key*53+i*i*11) % 17 < 3:
            w.panel((i+.5)*step, z+.55, step*.86, h-1.25, ROOM, .05)


def slanted(m, w, z, h, storeys, side, key):
    row = h/storeys
    n = round(w.length/(1.42 if m.detail else 3.7))
    pitch = w.length/n
    for k in range(storeys):
        rooms(w, z+k*row, row, 12, key*7+k)
        for i in range(-1, n+1):
            fin(m, w, (i+.18)*pitch, z+k*row+.12, row-.16,
                lean_of(side)*row/4.6, pitch*.5, .62)
        if m.detail:
            w.panel(w.length/2, z+k*row, w.length, .16, TRIM, .08)


def upright(m, w, z, h, storeys, key):
    row = h/storeys
    n = round(w.length/(1.86 if m.detail else 3.7))
    pitch = w.length/n
    for k in range(storeys):
        rooms(w, z+k*row, row, 12, key*7+k)
        if m.detail:
            w.panel(w.length/2, z+k*row, w.length, .13, TRIM, .07)
    levels = storeys if m.detail else 1
    for k in range(levels):
        a, b = z+h*k/levels+.08, z+h*(k+1)/levels-.05
        for i in range(n):
            s = (i+.12)*pitch
            m.quad(w.pt(s, a, .5), w.pt(s+pitch*.62, a, .12),
                   w.pt(s+pitch*.62, b, .12), w.pt(s, b, .5), SILVER)
            if m.detail:
                m.quad(w.pt(s, a, .06), w.pt(s, a, .5), w.pt(s, b, .5), w.pt(s, b, .06), RUST)


def volume(m, spec, index):
    x0, x1, y0, y1, z, top, storeys, fins = spec
    ring = rect(x0, x1, y0, y1)
    last = index == len(STACK)-1
    m.sides(ring, z, ring, top, PANE)
    m.cap(ring[::-1], z, SOFFIT)
    if not last:
        m.cap(ring, top, "777a73")
    for j, (side, w) in enumerate(zip("SENW", m.walls(ring))):
        key = index*4+j
        if side in fins:
            slanted(m, w, z, top-z, storeys, side, key)
        else:
            upright(m, w, z, top-z, storeys, key)
        w.box(w.length/2, top-.3, w.length+.3, .5, .42, TRIM, .02)


def podium(m):
    base = [(-21.4, -13.4), (-3.2, -13.4), (-3.2, -17.4), (59.4, -17.4), (59.4, 1.8),
            (13.8, 3.6), (13.8, 18.4), (-13.1, 18.4), (-13.1, 14), (-21.4, 14)]
    m.sides(base, -1.5, base, LOW, LOBBY)
    m.cap(PODIUM[::-1], LOW, WOOD)
    m.sides(PODIUM, LOW, PODIUM, TOP, PANE)
    m.cap(PODIUM, TOP, "75776f")
    for j, w in enumerate(m.walls(base)):
        n = max(1, round(w.length/4.2))
        for i in range(n):
            if (i*5+j*3) % 7 < 3:
                w.panel((i+.5)*w.length/n, .5, w.length/n*.84, 4.9, ROOM, .05)
        if m.detail:
            for i in range(n+1):
                w.panel(min(w.length-.1, max(.1, i*w.length/n)), 0, .16, LOW, TRIM, .08)
            w.panel(w.length/2, 3.6, w.length, .15, TRIM, .07)
    for x in (-24.6, -14.4):
        m.column(x, -16.9, -1.5, .42, LOW+1.5, "c5c3b8", 10 if m.detail else 5, cap=False)
    m.column(-24.4, 17.6, -1.5, .42, LOW+1.5, "c5c3b8", 10 if m.detail else 5, cap=False)

    south, east, north, back, tower, west = m.walls(PODIUM)
    row = (TOP-LOW)/3
    for k in range(3):
        for i, w in enumerate((south, west)):
            rooms(w, LOW+k*row, row, 24 if i == 0 else 12, 40+k+i*5)
    # The south screen opens up toward the east while its hem sweeps down.
    s = -1.05
    stride = 1.3 if m.detail else 3.4
    while s < south.length-.5:
        f = s/south.length
        t = min(1, max(0, (f-.18)/.42))
        hem = LOW+3.5*(1-t*t*(3-2*t))+.1
        high = TOP-.3
        parts = 2 if m.detail else 1
        for k in range(parts):
            a, b = hem+(high-hem)*k/parts, hem+(high-hem)*(k+1)/parts
            lean = (b-a)*.21
            fin(m, south, s+lean*k, a, b-a, lean, .62 if m.detail else 1.5*(1-.4*f), .68)
        s += stride*(1+.95*t)
    n = 28 if m.detail else 10
    for k in range(3):
        hem = 2.5 if k == 0 else .1
        for i in range(-1, n+1):
            pitch = west.length/n
            fin(m, west, (i+.18)*pitch, LOW+k*row+hem, row-hem-.05,
                -.8*(row-hem)/row, pitch*.5, .62)
    upright(m, tower, LOW, TOP-LOW, 3, 50)
    upright(m, east, LOW, TOP-LOW, 3, 51)
    upright(m, north, LOW, TOP-LOW, 3, 52)
    upright(m, back, LOW, TOP-LOW, 3, 53)
    if m.detail:
        for w in (south, west):
            for k in range(3):
                w.panel(w.length/2, LOW+k*row, w.length, .18, TRIM, .08)
            for i in range(1, round(w.length/3.7)):
                w.panel(i*w.length/round(w.length/3.7), LOW, .08, TOP-LOW, TRIM, .07)
    for w in (south, east, north, west):
        w.box(w.length/2, TOP-.3, w.length+.3, .6, .75, TRIM, -.05)


def terraces(m):
    # Survey podium roof with the planted setbacks seen from overhead.
    m.box(18.2, -14.7, TOP+.04, 86, 5.9, .3, SEDUM, bottom=False)
    m.box(60, -4, TOP+.04, 3.6, 13.8, .3, SEDUM, bottom=False)
    for x, w in ((-17.5, 5.5), (-1.5, 12.5), (31, 17)):
        m.box(x, -14.4, TOP+.36, w, 3.2, .1, DECK, bottom=False)
    link = [(11.4, -7), (24, -7), (24, 4.0), (11.4, 4.2)]
    m.prism(link, TOP, 25.2, DEEP, cap="83867e")
    pavilion = [(24, -11.2), (56.5, -11.3), (57.8, -10), (57.9, 1.6), (56.4, 2.9), (24, 3)]
    m.prism(pavilion, TOP, 25.0, PANE, cap="83867e")
    m.prism([(23.6, -11.8), (56.7, -11.9), (58.4, -10.2), (58.5, 1.8), (56.7, 3.4), (23.6, 3.5)],
            25.0, 25.5, "8a9091", bottom=True)
    m.box(41.4, -4.2, 25.5, 30, 11.4, .22, SEDUM, bottom=False)
    m.box(50, -.7, 25.72, 9, 4.2, .5, "8b7458", bottom=False)
    m.box(19.6, -1.4, 25.2, 7, 6.6, .55, glass("8ea0a5"), bottom=False)
    for i, w in enumerate(m.walls(pavilion)):
        if w.length < 5:
            continue
        n = round(w.length/3)
        for j in range(n):
            if (j*5+i*3) % 8 < 2:
                w.panel((j+.5)*w.length/n, TOP+.6, w.length/n*.85, 4.3, ROOM, .05)
            if m.detail:
                w.panel(j*w.length/n+.05, TOP, .1, 5.7, TRIM, .07)
    # Exposed tops of the lower volumes.
    m.box(-22.1, 7.3, 31.54, 5.6, 35, .25, SEDUM, bottom=False)
    m.box(0, -14.6, 53.54, 35.8, 5.6, .06, "898b84", bottom=False)
    m.box(15, 4, 53.62, 5.8, 28, .22, SEDUM, bottom=False)
    m.box(-7.1, -14.6, 68.34, 35.4, 5.6, .25, SEDUM, bottom=False)
    for x in (-17, -5):
        m.box(x, -14.5, 68.6, 7, 3.2, .1, DECK, bottom=False)
    m.box(-22.1, 7.3, 80.54, 5.6, 35, .25, "656b69", bottom=False)
    if m.detail:
        for i in range(9):
            m.box(26+i*1.8, -14.4+(i % 2)*1.1, TOP+.46, .8, .8, .7, "ddd9cc", bottom=False)
        for ring, z in ((rect(-25.3, 11.1, -17.8, -11.1), 68.7), (PODIUM[:2], 19.7)):
            a, b = ring[0], ring[1]
            m.beam((*a, z+1.1), (*b, z+1.1), .05, "aab4b7", 4)
            for i in range(13):
                x, y = (a[k]+(b[k]-a[k])*i/12 for k in (0, 1))
                m.beam((x, y, z), (x, y, z+1.1), .035, "aab4b7", 4)


def crown(m):
    # The outer wall is a screen around a sunken white roof and plant wells.
    x0, x1, y0, y1, _, top, _, _ = STACK[-1]
    outer, inner = rect(x0, x1, y0, y1), rect(x0+.5, x1-.5, y0+.5, y1-.5)
    m.cap(outer, top+.12, TRIM, [inner[::-1]])
    m.sides(inner[::-1], 88.3, inner[::-1], top+.12, "6d7575")
    m.cap(inner, 88.3, "757b79")
    m.prism([(-17.7, -5.6), (6.6, -5.6), (6.6, 7.2), (9.2, 7.2), (9.2, 24.8), (-17.7, 24.8)],
            88.3, 91.7, "c5cac8", cap=WHITE)
    m.box(1.2, 3.4, 91.7, 10.6, 16, 1.9, "cdd1cf", top="f0f1ed", bottom=False)
    m.box(13.7, 2, 88.3, 4.2, 13, 2.8, metal("8f9a9c"), bottom=False)
    m.box(13.6, 12.6, 88.3, 5.5, 4, 2.2, WHITE, bottom=False)
    for x in (-9.2, -2.2):
        m.box(x, -8.2, 88.3, 5.7, 3.8, 3, "b4bbba", bottom=False)
        if m.detail:
            for d in (-1.4, 1.4):
                m.column(x+d, -8.2, 91.3, 1.1, .22, "4b5353", 12)
    if m.detail:
        for y in (-8, -3, 2, 7, 12, 17, 22):
            m.beam((9.4, y, 92.5), (18, y, 92.5), .1, "a7afaf", 4)
        for i in range(8):
            m.box(13.7, -3.7+i*1.65, 91.1, 4.3, .5, .16, "67716f", bottom=False)
        m.box(-3, 15.3, 91.7, 4.6, 1.6, 1.5, "8e9796", bottom=False)
        m.box(-13.4, -1.8, 91.7, 2.4, 2.6, 1.3, "8e9796", bottom=False)
        m.box(6.6, 21.8, 91.7, 2.2, 2.8, 1.1, "8e9796", bottom=False)


def build(m):
    podium(m)
    for i, spec in enumerate(STACK):
        volume(m, spec, i)
    terraces(m)
    crown(m)
