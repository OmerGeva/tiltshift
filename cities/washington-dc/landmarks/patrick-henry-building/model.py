"""Ten floors of paired precast windows under a flared cornice, with a roof pavilion."""
from zlib import crc32

from art import clear_glass, glass, metal, pavers, rectangle, warm, window

PLACE = dict(
    name='Patrick Henry Building',
    at=[-77.0204305, 38.8952285],
    angle=0,
    group='civic',
    order=128,
    detail=62,
    # Footprint of the generated block, drawn in slightly from every neighbour.
    replace=[[(-38, -36.6), (30.4, -36.7), (30.4, 48.1), (-5.6, 48.1), (-5.6, 8.1),
              (-18.5, 8.1), (-18.5, 20.2), (-38, 20.2)]],
    view=[-2, -4, 16, 17.75, 55, -34],
)

# Metres from the site point. The street walls stand inside the surveyed roof line.
E, W, S, N = 29.82, -38.3, -35.98, 48.6
SLOT_W, SLOT_E, SLOT = -19.02, -6.11, 7.55
WEST_N = 20.78
FOOT = -3.4
ROOF = 33.32
STOREY = 3.35
TOP = ROOF-STOREY           # floor of the glazed tenth storey
SOFFIT = 32.42
BAY = 6.1

stone = "d8ccb8"
pale = "e6dccb"
joint = "b9ad9a"
granite = "a39c93"
brickwork = "a98d76"
bronze = metal("6b4a38")
frame = "4a4541"
panes = [glass("33495c"), glass("2c4153"), glass("3b5264")]
rooms = [window("55636b"), window("5d6260"), warm("5a5c58")]
gravel = "c6c0b5"
screen = "cbc2b2"
white = "efede6"


def pane(side, floor, i):
    """The same few occupied rooms at both scales."""
    k = crc32(f"{side}/{floor}/{i}".encode()) % 60
    return rooms[k % 3] if k < 9 else panes[k % 3]


def openings(w):
    """Two windows to a structural bay, a slim pier between, a broad one outside."""
    n = max(1, round(w.length/BAY))
    step = w.length/n
    size = (step-1.55)/2
    return [(step*(j+.5)+q*(size+.45)/2, size) for j in range(n) for q in (-1, 1)]


def storey(m, w, z, top, sill, head, holes, paint, depth, tint=stone, trim=True):
    """A pierced wall. Its face stays on the outline and the glass sits behind."""
    if not m.detail or not depth:
        w.panel(w.length/2, z, w.length, top-z, tint, 0)
        for i, (s, size) in enumerate(holes):
            w.panel(s, sill, size, head-sill, paint(i), .045)
        return
    w.panel(w.length/2, z, w.length, sill-z, tint, 0)
    w.panel(w.length/2, head, w.length, top-head, tint, 0)
    start = 0
    for i, (s, size) in enumerate(holes):
        a, b = s-size/2, s+size/2
        w.panel((start+a)/2, sill, a-start, head-sill, tint, 0)
        start = b
        w.panel(s, sill, size, head-sill, paint(i), -depth)
        m.quad(w.pt(a, sill), w.pt(a, sill, -depth), w.pt(a, head, -depth), w.pt(a, head), joint)
        m.quad(w.pt(b, sill, -depth), w.pt(b, sill), w.pt(b, head), w.pt(b, head, -depth), joint)
        m.quad(w.pt(a, sill), w.pt(b, sill), w.pt(b, sill, -depth), w.pt(a, sill, -depth), pale)
        if trim:
            w.panel(s, sill, .09, head-sill, pale, .05-depth)
            # A projecting precast sill below each window.
            u, v = a-.07, b+.07
            m.quad(w.pt(u, sill-.27, .19), w.pt(v, sill-.27, .19),
                   w.pt(v, sill-.03, .19), w.pt(u, sill-.03, .19), pale)
            m.quad(w.pt(u, sill-.03, .19), w.pt(v, sill-.03, .19),
                   w.pt(v, sill-.03, 0), w.pt(u, sill-.03, 0), pale)
    w.panel((start+w.length)/2, sill, w.length-start, head-sill, tint, 0)


def upper(m, w, side, street, holes=None):
    holes = openings(w) if holes is None else holes
    for f in range(2, 10):
        z = ROOF-STOREY*(11-f)
        storey(m, w, z, z+STOREY, z+.98, z+2.83, holes,
               lambda i, f=f: pane(side, f, i), .33 if street else 0)
    if not street:
        z = TOP
        storey(m, w, z, ROOF, z+.98, z+2.55, holes, lambda i: pane(side, 10, i), 0)


def crown_floor(m, w, side):
    """Four lights per bay in a ribbon close beneath the soffit."""
    n = max(1, round(w.length/BAY))
    step = w.length/n
    storey(m, w, TOP, SOFFIT, TOP+.72, SOFFIT-.12,
           [(step*(j+.5), step-.92) for j in range(n)],
           lambda i: panes[(i+side) % 3], .33, trim=False)
    for j in range(n):
        for k in range(4):
            size = (step-.92)/4
            s = step*(j+.5)+(k-1.5)*size
            p = pane(side, 10, 4*j+k)
            if p in rooms:
                w.panel(s, TOP+.76, size-.12, SOFFIT-TOP-.94, p, .09 if not m.detail else -.27)
            if m.detail and k:
                w.panel(s-size/2, TOP+.72, .08, SOFFIT-TOP-.84, pale, -.24)
    if m.detail:
        w.box(w.length/2, TOP+.48, w.length, .16, .2, pale, .08)


def base(m, w, side, special, kind):
    """Broad piers at the pavement with windows, or open entrance bays, between."""
    n = max(1, round(w.length/BAY))
    step = w.length/n
    top = ROOF-9*STOREY
    w.panel(w.length/2, FOOT, w.length, top-FOOT, stone, -.42 if m.detail else 0)
    if m.detail:
        w.panel(w.length/2, FOOT, w.length, .55-FOOT, granite, -.36)
    for j in range(n):
        c = step*(j+.5)
        if j in special:
            if kind == 'portal':
                portal(m, w, c, step)
            else:
                # The D Street entrance bays keep a deeper shadow and bronze glazing.
                w.panel(c, FOOT, step-1.25, top-.32-FOOT, bronze, -.3 if m.detail else .05)
                for k in (-1, 0, 1):
                    q = (step-1.6)/3
                    w.panel(c+k*q, -.25, q-.12, 2.95, warm("5c5146") if (j+k) % 3 == 0 else panes[1],
                            -.24 if m.detail else .1)
                if m.detail:
                    w.box(c, 2.02, step-1.25, .14, .16, bronze, -.18)
                    m.light(*w.xy(c, .7), 2.4, 4.2, "ffc98e")
            continue
        for q in (-1, 1):
            size = (step-1.95)/2
            s = c+q*(size+.32)/2
            w.panel(s, .98, size, 1.66, pane(side, 1, 2*j+(q > 0)), -.35 if m.detail else .05)
            if m.detail:
                w.panel(s, .98, .08, 1.66, pale, -.3)
                w.panel(s, -.28, size, .52, "3d4245", -.31)
    if m.detail:
        for j in range(n+1):
            width = 1.24 if 0 < j < n else .78
            s = min(max(step*j, width/2), w.length-width/2)
            w.box(s, FOOT, width, .44, top-FOOT, stone, -.22)
            w.box(s, FOOT, width+.06, .5, .62-FOOT, granite, -.21)
        # Close the ledge above the recessed ground floor and mark the datum.
        w.box(w.length/2, top-.3, w.length, .52, .32, pale, -.2)


def portal(m, w, c, step):
    """A blank bronze surround marks the newer entrance on 6th Street."""
    span, top = step+.5, 3.72
    w.box(c, top-.5, span, 1.25, .5, bronze, .12)
    for q in (-1, 1):
        w.box(c+q*(span/2-.24), FOOT, .48, 1.25, top-.5-FOOT, bronze, .12)
    w.panel(c, FOOT, span-.96, top-.5-FOOT, warm("6a5c4a"), -.3 if m.detail else .09)
    if m.detail:
        for k in (-1.5, -.5, .5, 1.5):
            w.box(c+k*(span-.96)/4, FOOT, .1, .14, top-.5-FOOT, frame, -.22)
        w.box(c, 2.05, span-.96, .14, .12, frame, -.22)
    m.light(*w.xy(c, 1.5), 2.6, 7, "ffc98e")


def cornice(m):
    """The flare turns the southwest corner for one bay, then stops at the alley."""
    inner = [(W, -28.28), (W, S), (E, S), (E, N)]
    outer = [(-39.55, -28.28), (-39.55, -37.17), (30.98, -37.2), (30.98, N)]
    for i in range(3):
        a, b, c, d = inner[i], inner[i+1], outer[i], outer[i+1]
        m.quad((*a, SOFFIT), (*b, SOFFIT), (*d, 32.98), (*c, 32.98), "c2b39d")
        m.quad((*c, 32.98), (*d, 32.98), (*d, ROOF), (*c, ROOF), pale)
    for a, b, q in ((outer[0], inner[0], 1), (inner[3], outer[3], -1)):
        # End caps close the wedge.
        pts = [(*a, 32.98 if q > 0 else SOFFIT), (*b, SOFFIT if q > 0 else 32.98), (*b, ROOF), (*a, ROOF)]
        m.quad(*(pts if q < 0 else pts[1::-1]+pts[:1:-1]), pale)


def roof(m):
    outline = [(W, WEST_N), (W, -28.28), (-39.55, -28.28), (-39.55, -37.17), (30.98, -37.2),
               (30.98, N), (SLOT_E, N), (SLOT_E, SLOT), (SLOT_W, SLOT), (SLOT_W, WEST_N)]
    m.cap(outline, ROOF, gravel)
    if m.detail:
        for w in m.walls(outline):
            w.box(w.length/2, ROOF, w.length, .34, .2, white, -.17)
        # Pale pads at each street bay and joints between roof membranes.
        for j in range(8):
            m.box(29.25, 4.9+6.05*j, ROOF, 1.5, 1.35, .13, white, bottom=False)
        for j in range(9):
            m.box(-36.7+6.19*j, -35.2, ROOF, 1.35, 1.5, .13, white, bottom=False)
        for y in (13, 23.5, 34, 41.5):
            m.box(20.2, y, ROOF, 17.4, .12, .05, "aaa498", bottom=False)
        for y in (-22, -10, 2, 13):
            m.box(-32.7, y, ROOF, 10.4, .12, .05, "aaa498", bottom=False)
        for x, y in ((0, 43), (6, 43), (0, 37), (6, 37), (13, 30), (-31, 9)):
            m.box(x, y, ROOF, .8, .8, .5, white, bottom=False)

    # Older plant rooms wrap two open cooling-tower wells.
    ring = [(-26.4, -23.6), (-2, -23.6), (-2, -18.8), (10, -18.8), (10, 1.2), (-26.4, 1.2)]
    m.prism(ring, ROOF, 38.55, screen, gravel)
    m.prism(rectangle(4, 19.2, 12, 12), ROOF, 38.2, screen, gravel)
    m.box(4, -13.1, 38.55, 12, 9.6, 1.41, "b7ad9d", top="8d8880")
    m.box(9.85, 7.2, ROOF, .3, 12, 4.6, "b9b0a1", top=pale)
    for y, d, fans in ((7.2, 9, 2), (-21.3, 4.4, 1)):
        m.box(4.6, y, ROOF, 8.6, d, 4.1, "7b858b", top="59636a")
        for j in range(fans):
            c = y+(j-(fans-1)/2)*4.3
            m.column(4.6, c, ROOF+4.1, 1.85, .55, "aab2b5", 14 if m.detail else 8, cap="3b454c")
            if m.detail:
                for a in (0, 1.05, 2.09):
                    m.box(4.6, c, ROOF+4.66, 3.3, .3, .07, "cfd5d6", a, bottom=False)
    if m.detail:
        for path in (ring, rectangle(4, 19.2, 12, 12)):
            h = 38.55 if path is ring else 38.2
            for w in m.walls(path):
                w.box(w.length/2, h, w.length, .3, .18, pale, -.15)
        for x, y in ((-20.5, -4.5), (-14.4, -4.5), (-14.4, -10.8)):
            m.box(x, y, 38.55, 1, 1, .45, white, bottom=False)
        m.column(-9.6, -10.8, 38.55, .75, 1.1, "d9dad5", 10)
        m.box(-9.4, -15.2, 38.55, 1.2, 1.8, 1.2, "a5a49d", bottom=False)
        m.box(7.2, -2, 38.55, 4, 2.2, .5, "48535a", bottom=False)
    m.box(13.7, 1.6, ROOF, 2.8, 8, 2.3, "9d9c96", top="77797a")

    # The white-roofed pavilion opens to a terrace on the street corner.
    m.box(20.1, -20.6, ROOF, 19.3, 31.2, .16, pavers("cdc8bd"), bottom=False)
    room = [(10.05, -25.2), (22.4, -25.2), (22.4, -4.7), (10.05, -4.7)]
    m.prism(room, ROOF+.16, 37.05, panes[1], cap=False)
    m.box(16, -14.95, 37.05, 14.2, 22.2, .62, white, top="dedcd5")
    for i, w in enumerate(m.walls(room)):
        if i == 3:
            continue
        n = round(w.length/2.05)
        for j in range(n):
            if (j*5+i*3) % 7 < 2:
                w.panel(w.length*(j+.5)/n, ROOF+.3, w.length/n-.2, 3.3, warm("685f52"), .05)
        if m.detail:
            for j in range(n+1):
                w.box(min(max(w.length*j/n, .07), w.length-.07), ROOF+.16, .13, .16, 3.57, frame, .1)
            w.panel(w.length/2, ROOF+2.85, w.length, .1, frame, .09)
    if m.detail:
        m.edge([(9.4, -25.6), (22.7, -25.6), (22.7, -4.4), (9.4, -4.4)], 37.72, .11, white, 4)
        for a, b in (((10.7, -35.9), (29.5, -35.9)), ((29.5, -35.9), (29.5, -5.3)),
                     ((10.7, -26.5), (10.7, -35.9))):
            w = m.wall(a, b)
            w.panel(w.length/2, ROOF+.2, w.length, 1, clear_glass("a9c4cc"), 0)
            w.box(w.length/2, ROOF+1.2, w.length, .09, .07, white, 0)
        spots = [(25.9+(j % 2)*1.3, -23.6+2.5*j) for j in range(8)]
        spots += [(14.2+3.1*j, -29.4-1.9*(j % 2)) for j in range(4)]
        for x, y in spots:
            m.column(x, y, ROOF+.16, .52, .74, white, 7)
            for q in (-1, 1):
                m.box(x+q*.86, y, ROOF+.16, .42, .42, .5, "b7bcbc", bottom=False)


def build(m):
    ring = [(W, S), (E, S), (E, N), (SLOT_E, N), (SLOT_E, SLOT), (SLOT_W, SLOT),
            (SLOT_W, WEST_N), (W, WEST_N)]
    south, east, north, arm, slot, inner, west_n, west = m.walls(ring)
    for w, side, special, kind in ((south, 0, (3, 4, 5, 6, 7), 'bays'), (east, 1, (6,), 'portal')):
        base(m, w, side, special, kind)
        upper(m, w, side, True)
        crown_floor(m, w, side)

    # The alley sides are plainer, on a two-storey masonry base.
    ledge = ROOF-9*STOREY
    for w, side in ((arm, 2), (slot, 3), (inner, 4), (west_n, 5), (west, 6)):
        w.panel(w.length/2, FOOT, w.length, ledge-FOOT, brickwork, 0)
        upper(m, w, side, False)
        if m.detail:
            w.box(w.length/2, ledge-.2, w.length, .12, .24, pale, .05)
    north.panel(north.length/2, FOOT, north.length, ROOF-FOOT, stone, 0)
    if m.detail:
        for s in (4.5, 11.2, 47.5):
            west.panel(s, -.6, 4.2, 3, "5a5d5e", .06)
        slot.panel(8.6, -.6, 5.6, 3, "4f5354", .06)
    # Brick enclosure over one bay of the loading court.
    m.box(-8.95, 13.2, FOOT, 5.65, 11.03, 5.14-FOOT, "7d6455", top="8b8a85", bottom=False)
    if m.detail:
        m.box(-8.95, 18.76, -.4, 3.2, .1, 3, "8e9393", bottom=False)
    cornice(m)
    roof(m)
