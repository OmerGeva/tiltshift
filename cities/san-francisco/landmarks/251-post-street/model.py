"""251 Post Street, the 1908 Mercedes Building. Local metres. See source.json.

+Y faces Post Street, -Y faces Maiden Lane. Zero is 19.5 m NAVD88.
"""
from art import ashlar, brick, glass, metal, warm, window

# Survey outline, reduced to right angles. Counterclockwise.
PLAN = [(-9.2, -21.5), (4.85, -21.5), (4.85, -.5), (11.7, -.5), (11.7, 15.05),
        (-9.2, 15.05), (-9.2, -.55), (-1.1, -.55), (-1.1, -4.9), (-9.2, -4.9)]
INNER = [(-8.85, -21.15), (4.5, -21.15), (4.5, -.15), (11.35, -.15), (11.35, 14.7),
         (-8.85, 14.7), (-8.85, -.2), (-.75, -.2), (-.75, -5.25), (-8.85, -5.25)]
PLACE = dict(name='251 Post Street', at=[-122.4060467, 37.7883624], angle=8.812,
             group='building', order=98, view=[1.2, 8, 12.5, 19.15, 57, 158], detail=54,
             replace=[[(-9.18, -21.1), (4.86, -20.9), (4.71, -.46), (11.8, -.1),
                       (11.8, 16.85), (-9.3, 16.85), (-9.2, -.55), (-1.08, -.56),
                       (-1.12, -4.95), (-9.16, -4.9)]])

ROOF, PARAPET = 25.95, 26.95
CREAM = ashlar('d3cab7')
TRIM = 'ded6c5'
PLAIN = 'c9c1b0'
SLATE = '555753'
FRAME = metal('34383c')
IRON = metal('c3bba9')
UNIT = metal('b4b8b7')
STONE = ashlar('ded6c8')
DARK, MID, BLIND = glass('3d4d59'), glass('53636c'), glass('8f9a99')
LIT = window('6d5f50')
LEVELS = [7.05, 11.05, 15.1, 18.45, 22.0]  # Balcony and floor lines, storeys 2 to 6.
# Occupied bays by storey, counted from the left as seen from the street.
POST = {(0, 1), (0, 3), (1, 4), (3, 0), (4, 3)}
LANE = {(0, 2), (2, 0), (4, 1)}


def pane(floor, bay, occupied):
    if (floor, bay) in occupied:
        return LIT
    return (DARK, MID, DARK, BLIND, MID)[(floor*3+bay*2) % 5]


def sash(m, w, s, z, width, height, tint, frame, lower):
    """A recessed bay: transom lights below, three-part sash above."""
    w.panel(s, z, width, height, tint, .04)
    if not m.detail:
        return
    if lower:
        w.panel(s, z+height*.72, width, .13, frame, .1)
        for k in (-1/6, 1/6):
            w.panel(s+width*k, z+height*.72+.13, .09, height*.28-.13, frame, .1)
        for k in (-1, 1):
            w.panel(s+k*(width/2-.06), z, .12, height, frame, .09)
    else:
        for k in (-.27, .27):
            w.panel(s+width*k, z, .17, height, frame, .1)
        w.panel(s, z+height*.5, width, .08, frame, .075)


def balcony(m, w, a, b, z, depth=1.0, face=.45):
    """Iron fire-escape landing. The floor survives at a distance, rails up close."""
    w.box((a+b)/2, z-.1, b-a, depth, .12, IRON, face+depth/2)
    if not m.detail:
        return
    for h in (.45, .95):
        path = [w.pt(a, z+h, face), w.pt(a, z+h, face+depth),
                w.pt(b, z+h, face+depth), w.pt(b, z+h, face)]
        for p, q in zip(path, path[1:]):
            m.wire(p, q, .025, 'c3bba9')
    n = round((b-a)/.85)
    for i in range(n+1):
        s = a+(b-a)*i/n
        m.wire(w.pt(s, z, face+depth), w.pt(s, z+.95, face+depth), .02, 'c3bba9')


def stair(m, w, a, z, b, top, out):
    for k in (-.27, .27):
        m.beam(w.pt(a, z, out+k), w.pt(b, top, out+k), .045, IRON, 4)
    for i in range(1, 10):
        t = i/10
        m.wire(w.pt(a+(b-a)*t, z+(top-z)*t, out-.27),
               w.pt(a+(b-a)*t, z+(top-z)*t, out+.27), .03, 'c3bba9')


def cornice(m, w, z, depth, blocks):
    n = w.length/2
    w.box(n, z-.95, w.length, .55, .35, TRIM, .27)
    w.box(n, z-.36, w.length, depth, .2, TRIM, depth/2)
    w.box(n, z-.16, w.length, depth+.16, .2, metal('d8d3c6'), depth/2+.08)
    if m.detail:
        for i in range(blocks):
            s = .45+(w.length-.9)*i/(blocks-1)
            w.box(s, z-.62, .3, depth-.35, .27, TRIM, (depth-.35)/2)


def post(m):
    w = m.wall((11.7, 15.05), (-9.2, 15.05))
    full = w.length
    step = full/5
    # Shopfront storey. Each opening keeps its own stone surround and night light.
    w.box(3.85, -2, 7.7, .4, 8.35, STONE, .2)
    w.box(10.3, -2, 5.2, .32, 8.35, brick('a99a84'), .16)
    w.box((12.9+full)/2, -2, full-12.9, .4, 8.35, STONE, .2)
    w.box(full/2, 6.35, full, .62, .28, TRIM, .31)
    # Rounded shop opening, drawn as an eight-sided dark frame.
    frame = [(.75, -.2), (7.1, -.2), (7.1, 4.8), (6.95, 5.2), (6.6, 5.4),
             (1.25, 5.4), (.9, 5.2), (.75, 4.8)]
    c = w.pt(3.9, 2.5, .43)
    ring = [w.pt(s, z, .43) for s, z in frame]
    for p, q in zip(ring, ring[1:]+ring[:1]):
        m.tri(c, p, q, FRAME)
    w.panel(2.75, .7, 3.1, 2.95, warm('8c6c4c'), .47)
    w.panel(2.75, 3.85, 3.1, 1.15, MID, .47)
    w.panel(5.75, .3, 1.75, 3.35, DARK, .47)
    w.panel(5.75, 3.85, 1.75, 1.15, DARK, .47)
    for s, z, h in ((1.98, .7, 2.95), (2.75, .7, 2.95), (3.52, .7, 2.95)):
        w.panel(s, z, .12, h, FRAME, .51)
    # Office entrance.
    w.panel(10.3, .3, 3.7, 3.25, FRAME, .36)
    w.panel(10.3, .5, 1.75, 2.85, warm('8f6a42'), .4)
    w.panel(10.3, .5, .1, 2.85, FRAME, .44)
    for s in (8.95, 11.65):
        w.panel(s, .7, .6, 2.6, DARK, .4)
    # East-to-west, the second shop has a door and a broad display window.
    w.panel(14.55, .5, 1.9, 4.55, FRAME, .43)
    w.panel(14.55, .6, 1.55, 2.7, DARK, .47)
    w.panel(14.55, 3.55, 1.55, 1.3, BLIND, .47)
    w.panel(18.05, .8, 3.35, 4.25, FRAME, .43)
    w.panel(18.05, 1.15, 3.05, 3.65, warm('8a684a'), .47)
    w.panel(18.05, 1.15, .12, 3.65, FRAME, .51)
    w.panel(18.05, 3.7, 3.05, .12, FRAME, .5)

    # Storeys two and three have broad dark-framed windows and banded piers.
    for f in (0, 1):
        z = LEVELS[f]
        for j in range(5):
            sash(m, w, (j+.5)*step, z-.1, 3.15, 2.95, pane(f, j, POST), FRAME, True)
        head = z+2.85
        w.box(full/2, head, full, .32, LEVELS[f+1]-.1-head, CREAM, .16)
        w.box(full/2, LEVELS[f+1]-.42, full, .62, .27, SLATE if f == 0 else '77756d', .31)
        for j in range(6):
            s = min(max(j*step, .52), full-.52)
            w.box(s, z-.42, 1.04, .42, 3.6, CREAM, .21)
            if f == 0:
                if m.detail:
                    for k in range(4):
                        w.panel(s, z+.1+k*.78, 1.04, .32, '716f69', .455)
                w.box(s, z+2.75, .44, .6, .78, SLATE, .3)
    # Three upper storeys sit between continuous pilasters.
    for f in (2, 3, 4):
        z = LEVELS[f]
        top = LEVELS[f+1] if f < 4 else 25.55
        for j in range(5):
            s = (j+.5)*step
            sash(m, w, s, z+.25, 2.65, 2.05, pane(f, j, POST), TRIM, False)
            for k in (-1, 1):
                w.box(s+k*1.55, z+.25, .46, .22, 2.05, CREAM, .11)
            w.box(s, z-.1, 3.55, .26, .35, TRIM, .13)
            w.box(s, z+2.3, 3.55, .22, top-z-2.4, CREAM, .11)
            if m.detail:
                w.box(s, z+2.38, 3.3, .32, .15, TRIM, .16)
    for j in range(6):
        s = min(max(j*step, .42), full-.42)
        w.box(s, 14.95, .84, .42, 10.7, CREAM, .21)
        # Plain stepped blocks stand in for the pilaster-head ornament.
        w.box(s, 24.6, .5, .78, .75, '66645e', .39)
        if m.detail:
            for k, size in enumerate((.62, .5, .38)):
                w.box(s, 24.0-k*.58, size, .62-k*.05, .42, '9d9789', .3)
    w.box(full/2, 25.35, full, .3, 1.0, CREAM, .15)
    cornice(m, w, PARAPET, 1.35, 26)
    # The central fire escape.
    balcony(m, w, 7.9, 12.9, LEVELS[0]-.05, 1.0)
    balcony(m, w, 7.9, 12.9, LEVELS[1]-.05, 1.0)
    for z in LEVELS[2:]:
        balcony(m, w, 6.9, 14.0, z-.05, 1.0)
    if m.detail:
        for z, top in zip(LEVELS, LEVELS[1:]):
            stair(m, w, 11.45, z, 9.75, top, 1.08)
        for k in (-.2, .2):
            m.wire(w.pt(13.45+k, 22, 1.4), w.pt(13.45+k, 27.4, 1.62), .03, 'c3bba9')
        for i in range(13):
            z = 22.4+i*.4
            out = 1.4+.22*(z-22)/5.4
            m.wire(w.pt(13.25, z, out), w.pt(13.65, z, out), .02, 'c3bba9')


def lane(m):
    """Restrained rear elevation. Bay spacing and window sizes are estimates."""
    w = m.wall((-9.2, -21.5), (4.85, -21.5))
    full, step = w.length, w.length/4
    w.box(full/2, -4, full, .25, 8.4, STONE, .125)
    for j, tint in enumerate((warm('86674a'), DARK, DARK, warm('86674a'))):
        s = (j+.5)*step
        w.panel(s, -.75, 2.85, 4.1, FRAME, .28)
        w.panel(s, -.45, 2.55, 2.75, tint, .32)
        w.panel(s, 2.5, 2.55, .65, MID, .32)
    w.box(full/2, 4.4, full, .42, .28, TRIM, .21)
    for f, z in enumerate((6.0, 10.5, 14.6, 18.0, 22.0)):
        for j in range(4):
            s = (j+.5)*step
            tint = pane(f+1, j, {(a+1, b) for a, b in LANE})
            w.panel(s, z+.65, 2.3, 2.05, tint, .04)
            if m.detail:
                for k in (-.25, .25):
                    w.panel(s+2.3*k, z+.65, .12, 2.05, TRIM, .08)
                w.panel(s, z+1.65, 2.3, .08, TRIM, .065)
                w.box(s, z+.43, 2.65, .24, .2, TRIM, .12)
        # Surveyed ledges are centred on this frontage.
        balcony(m, w, 4.6, 8.4, z, .95, .04)
        if m.detail and f:
            stair(m, w, 7.3, (6.0, 10.5, 14.6, 18.0)[f-1], 5.6, z, .55)
    w.box(full/2, PARAPET-.45, full, .4, .4, TRIM, .2)


def courts(m):
    """Estimated plain windows in the open light well and rear notch."""
    m.cap([(-9.2, -4.9), (-1.1, -4.9), (-1.1, -.55), (-9.2, -.55)], 11.0, 'a6a8a6')
    walls = [m.wall((-9.2, -.55), (-1.1, -.55)), m.wall((-1.1, -4.9), (-9.2, -4.9)),
             m.wall((4.85, -.5), (11.7, -.5))]
    for i, w in enumerate(walls):
        for f, z in enumerate((12.0, 15.8, 19.2, 22.8)):
            for j in range(2):
                tint = LIT if (i, f, j) in ((0, 1, 1), (2, 2, 0)) else DARK
                w.panel(w.length*(j+.5)/2, z, 1.25, 1.75, tint, .04)


def rooftop(m):
    z = ROOF
    m.box(-3, 10.85, z, 4, 4.1, 2.5, metal('a2a7a7'), bottom=False)
    if m.detail:
        for i in range(5):
            m.box(-4.6+i*.8, 12.35, z+2.5, .18, 1.0, .06, '4d5558', bottom=False)
    m.box(1.9, 8.95, z, 3.4, 5.5, 2.2, 'dfe0dc', top='eceeea', bottom=False)
    # The small skylight stays dark at night. The rear wing carries a long duct.
    m.box(.95, 3.2, z, 1.9, 3.2, .55, metal('aab4b4'), top=glass('748b91'), bottom=False)
    m.box(.95, -13.65, z, .75, 6.7, .9, UNIT, bottom=False)
    units = [(7.05, 10.65, 1.5, 1.5, 1.0), (6.65, 8.6, 1.5, 1.4, 1.0),
             (8.2, 3.6, 1.6, 1.4, .95), (-1, 4, 1.6, 1.4, 1.0),
             (-7.8, -10.7, 1.1, 1.4, 1.75), (-7.75, -13.6, 1.3, 2.4, 1.8),
             (-.5, -8.55, 1.4, 1.3, 1.0), (-1.8, -16.7, 1.4, 1.4, .95)]
    for x, y, a, b, h in units:
        m.box(x, y, z, a, b, h, UNIT, bottom=False)
        if m.detail:
            m.column(x, y, z+h, min(a, b)*.32, .05, '5c6466', 10)
    if m.detail:
        for x, y, a, b, h in ((8.4, 9, .8, 4, .85), (-3.2, 2.2, 4.4, .55, .7),
                              (-4.4, -12.4, .22, 8.8, .3), (-7.9, 2.7, 1, 1, .75),
                              (-7.9, 1.4, 1, 1, .75), (8.3, 5.5, .4, 2.8, .6)):
            m.box(x, y, z, a, b, h, UNIT, bottom=False)


def build(m):
    m.sides(PLAN, -4, PLAN, PARAPET, PLAIN)
    m.cap(INNER, ROOF, 'a6a8a6')
    m.sides(INNER[::-1], ROOF, INNER[::-1], PARAPET, PLAIN)
    m.cap(PLAN, PARAPET, 'cbc7bb', [INNER])
    post(m)
    lane(m)
    courts(m)
    rooftop(m)
