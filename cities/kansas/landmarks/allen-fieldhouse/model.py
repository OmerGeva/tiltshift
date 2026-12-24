"""Allen Fieldhouse, University of Kansas, Lawrence.

Local origin is survey east -330.5, north -410. Plan edges and roof heights
come from the USGS survey pack. Window, pier width and door sizes are estimates.
"""
from art import ashlar, glass, metal, pavers, standing_seam, warm, window

PLACE = {
    "name": "Allen Fieldhouse",
    "at": [-95.25281298, 38.95430679],
    "angle": 0,
    "group": "attraction",
    "view": [6, 0, 9, 18.05, 57, -52],
    "detail": 65,
    "anchor": [0, 0, 28],
    "replace": [],
}

# Measured shell, in metres from the local origin.
WEST, EAST = -39.5, 40.2
SOUTH, NORTH = -54, 54
RIDGE, PEAK = -.5, 26.1
WEST_EAVE, EAST_EAVE = (-37, 17.0), (36, 17.1)
PARAPET, CORNER, GABLE = 17.9, 19.2, 1.2
PIERS = [-34.4+9.85*i for i in range(8)]
BASE = -1.3

ROUGH = ashlar("cdbf9f")
SMOOTH = "e3d6b7"
COPING = "e6decb"
ROOF = standing_seam("8f3a40")
MONITOR = metal("7d3238")
PANE = glass("33424d")
FRAME = "b9b39b"
BLUE = "2454a4"


def roof_z(x):
    ex, ez = WEST_EAVE if x < RIDGE else EAST_EAVE
    return PEAK+(ez-PEAK)*(x-RIDGE)/(ex-RIDGE)


def band(m, w, s0, s1, z, h, seed, out=.06, cells=4, tiers=2):
    """A dark strip of steel sash with an occasional occupied bay."""
    m.quad(w.pt(s0, z, out), w.pt(s1, z, out), w.pt(s1, z+h, out), w.pt(s0, z+h, out), PANE)
    step = (s1-s0)/cells
    for i in range(cells):
        k = (seed*7+i*5+seed*i*3) % 11
        if k in (1, 6):
            w.panel(s0+(i+.5)*step, z+.12, step-.22, h-.24,
                    warm("8f7a55") if k == 1 else window("5f625a"), out+.05)
    if m.detail:
        for i in range(cells+1):
            w.panel(s0+i*step, z, .16, h, FRAME, out+.1)
        for i in range(cells*3):
            if i % 3:
                w.panel(s0+i*step/3, z, .07, h, FRAME, out+.08)
        for i in range(1, tiers):
            w.panel((s0+s1)/2, z+h*i/tiers-.04, s1-s0, .08, FRAME, out+.09)
        w.box((s0+s1)/2, z-.2, s1-s0+.3, .3, .2, COPING, out=.1)


def doors(m, w, s, z, width, h, count):
    w.panel(s, z, width, h, PANE, .07)
    step = width/count
    for i in range(count):
        c = s-width/2+(i+.5)*step
        w.panel(c, z+.02, step*.8, h*.8, BLUE, .12)
        if m.detail:
            for side in (-1, 1):
                w.panel(c+side*step*.2, z+h*.3, step*.24, h*.42, PANE, .16)
            w.panel(c, z+h*.84, step*.8, h*.12, warm("e8bd82") if i % 2 else PANE, .14)


def long_side(m, east):
    """Eight buttress piers divide nine bays between the solid corner blocks."""
    face = 38.9 if east else -38.3
    outer = EAST if east else WEST
    y0, y1 = -43.6, 43.6
    w = m.wall((face, y0), (face, y1)) if east else m.wall((face, y1), (face, y0))
    for lo, hi, paint in ((BASE, 15.6, SMOOTH), (15.6, PARAPET, ROUGH)):
        m.quad(w.pt(0, lo), w.pt(w.length, lo), w.pt(w.length, hi), w.pt(0, hi), paint)
    inner = 37 if east else -37
    # Parapet top and the hidden gutter behind it.
    m.box((face+inner)/2, 0, PARAPET, abs(face-inner)+.24, y1-y0, .16, COPING, bottom=False)
    a, b = ((inner, y1), (inner, y0)) if east else ((inner, y0), (inner, y1))
    m.quad((*a, 16.7), (*b, 16.7), (*b, PARAPET), (*a, PARAPET), SMOOTH)
    for y in PIERS:
        m.box((face+outer)/2, y, BASE, abs(outer-face), 1.9, PARAPET+.1-BASE, ROUGH,
              top=COPING, bottom=False)
    stops = [y0]+PIERS+[y1]
    for i, (a, b) in enumerate(zip(stops, stops[1:])):
        lo = a+(.95 if i else 0)+.45
        hi = b-(.95 if i < 8 else 0)-.45
        s0, s1 = (lo-y0, hi-y0) if east else (y1-hi, y1-lo)
        band(m, w, s0, s1, 13.4, 1.55, i+(0 if east else 13))
        if east:
            band(m, w, s0, s1, 9.45, .95, i+29, tiers=1)
            if abs((a+b)/2) > 31:
                band(m, w, s0, s1, 4.6, 1.5, i+41)


def gable_end(m, north):
    """Gable parapet in rough stone over a smoother, window-lined wall."""
    y = NORTH if north else SOUTH
    back = y-1.5 if north else y+1.5
    x0, x1 = -34.4, 34.4
    w = m.wall((x1, y), (x0, y)) if north else m.wall((x0, y), (x1, y))
    where = (lambda x: x1-x) if north else (lambda x: x-x0)
    for a, b in ((x0, RIDGE), (RIDGE, x1)):
        if north:
            a, b = b, a
        za, zb = roof_z(a)+GABLE, roof_z(b)+GABLE
        sa, sb = where(a), where(b)
        m.quad(w.pt(sa, BASE), w.pt(sb, BASE), w.pt(sb, zb-4), w.pt(sa, za-4), SMOOTH)
        m.quad(w.pt(sa, za-4), w.pt(sb, zb-4), w.pt(sb, zb), w.pt(sa, za), ROUGH)
        m.quad((a, y, za), (b, y, zb), (b, back, zb), (a, back, za), COPING)
        m.quad((b, back, zb-2), (a, back, za-2), (a, back, za), (b, back, zb), ROUGH)
    # Stepped upper sash lines. The lower north rows are an estimate.
    rows = [(17.7, 1.7, 2), (14.3, 1.7, 3)]
    if north:
        rows += [(9.9, 1.7, 3), (6.1, 1.7, 3)]
    for j, (z, h, count) in enumerate(rows):
        for i in range(-count, count):
            s0, s1 = sorted((where(RIDGE+i*10.2+.55), where(RIDGE+(i+1)*10.2-.55)))
            band(m, w, s0, s1, z, h, 53+i+j*17+(7 if north else 0), cells=5)
    if north:
        s = where(-4.5)
        w.box(s, 3.5, 9.4, 1.6, .35, COPING, out=.8)
        doors(m, w, s, 0, 8, 2.9, 4)


def roof(m):
    for (x, z), left in ((WEST_EAVE, True), (EAST_EAVE, False)):
        a, b = (x, z), (RIDGE, PEAK)
        if not left:
            a, b = b, a
        m.quad((a[0], -52.5, a[1]), (b[0], -52.5, b[1]),
               (b[0], 52.5, b[1]), (a[0], 52.5, a[1]), ROOF)
    m.box(RIDGE, 0, PEAK-.1, .7, 105, .22, MONITOR, bottom=False)
    # Four flat-topped monitors on each slope. Their tops measure 21.5 to 21.6 m.
    for y in (-30, -10, 10, 30):
        for x, top in ((-26.3, 21.5), (25.5, 21.6)):
            down = x+(2.5 if x > 0 else -2.5)
            low = roof_z(down)-.2
            m.box(x, y, low, 5, 3.9, top-low, MONITOR, top=ROOF, bottom=False)
            ends = (down, y-1.95), (down, y+1.95)
            w = m.wall(*(ends if x > 0 else ends[::-1]))
            w.panel(1.95, low+.75, 3, 1.05, PANE, .06)
            if m.detail:
                m.box(x, y, top, 5.4, 4.3, .14, ROOF)
                w.panel(1.95, low+.75, .1, 1.05, FRAME, .1)


def booth_hall(m):
    """Two-storey entry hall and its pair of raised links to the old wall."""
    x0, x1, half, top = 38.9, 58, 28, 8.75
    # The centre bay steps back behind three columns.
    ring = [(x0, -half), (x1, -half), (x1, -9), (x1-2, -9), (x1-2, 9), (x1, 9),
            (x1, half), (x0, half)]
    m.prism(ring, BASE, 7.3, ROUGH, cap=False)
    whole = [(x0, -half), (x1, -half), (x1, half), (x0, half)]
    m.prism(whole, 7.3, top+.35, COPING, cap=False)
    m.quad((x1-2, 9, 7.3), (x1, 9, 7.3), (x1, -9, 7.3), (x1-2, -9, 7.3), SMOOTH)
    m.cap(whole, top, "d5d5cf")
    if m.detail:
        for cx, cy, wx, wy in ((x1-.2, 0, .4, 2*half), (48.3, half-.2, 18.6, .4),
                               (48.3, .2-half, 18.6, .4)):
            m.box(cx, cy, top, wx, wy, .4, COPING, bottom=False)
    w = m.wall((x1, -half), (x1, half))
    for i, y in enumerate((-24.4, -18.8, -13.2, 13.2, 18.8, 24.4)):
        for j, (z, h) in enumerate(((.15, 2.6), (3.0, 2.5), (5.75, 2.2))):
            band(m, w, y+half-1.75, y+half+1.75, z, h, 71+i*3+j*5, cells=2, tiers=3)
    back = m.wall((x1-2, -9), (x1-2, 9))
    for i in range(4):
        band(m, back, i*4.5+.35, i*4.5+4.15, 3.75, 2.5, 90+i*2, cells=2, tiers=3)
    doors(m, back, 9, -.15, 17, 3.2, 8)
    back.box(9, 3.15, 18, .5, .45, COPING, out=.25)
    for y in (-4.5, 0, 4.5):
        m.column(x1-.55, y, BASE, .42, 7.3-BASE, COPING, 12 if m.detail else 6, cap=False)
    m.box(x1-1, 0, BASE, 2, 18, -.2-BASE, pavers("c2b2a0"), bottom=False)
    # Raised blocks at both rear corners, measured at 11.1 m.
    for a, b in ((-28, -20), (21, 28)):
        m.box((x0+44.5)/2, (a+b)/2, top, 44.5-x0, b-a, 11.1-top, ROUGH, top="d5d5cf", bottom=False)
    if m.detail:
        for x, y, a, b, h in ((52, 23, 2.2, 2.8, .7), (48, -14, 1.5, 1.5, .5)):
            m.box(x, y, top, a, b, h, metal("a5a9a7"), bottom=False)


def south_annex(m):
    """The 13 m service range against the south wall, with its shallow recess."""
    ring = [(WEST, -60), (-9.5, -60), (-9.5, -58), (7, -58), (7, -60), (20.5, -60),
            (20.5, SOUTH), (WEST, SOUTH)]
    m.prism(ring, BASE, 13, SMOOTH, cap="c9c7bd")
    for a, b, seed in ((WEST, -9.5, 101), (7, 20.5, 113)):
        w = m.wall((a, -60), (b, -60))
        n = round(w.length/7)
        s = w.length/n
        for z in (5.1, 9.2):
            for i in range(n):
                band(m, w, i*s+.6, (i+1)*s-.6, z, 1.6, seed+i+round(z), cells=3)
    w = m.wall((-9.5, -58), (7, -58))
    doors(m, w, 8.25, 0, 7, 3, 4)
    if m.detail:
        w.box(8.25, 3.4, 9, 1.4, .3, COPING, out=.7)
        for x in (-30, -21, 13):
            m.box(x, -57, 13, 3.2, 2, 1.0, metal("a5a9a7"), bottom=False)


def build(m):
    roof(m)
    for side in (True, False):
        long_side(m, side)
        gable_end(m, side)
    # Corner masses stand above the side parapets, as measured at all four corners.
    for x0, x1 in ((WEST, -34.4), (34.4, EAST)):
        for y0, y1 in ((SOUTH, -43.6), (43.6, NORTH)):
            m.box((x0+x1)/2, (y0+y1)/2, BASE, x1-x0, y1-y0, CORNER-BASE, ROUGH,
                  top=COPING, bottom=False)
    booth_hall(m)
    south_annex(m)
