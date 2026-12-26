"""Senate House, University of London, Malet Street, Bloomsbury.

+X runs from Malet Street towards Russell Square and +Y north along the spine.
The plan follows one generalized Ordnance Survey outline. Heights are estimates
scaled to the published 64 m tower.
"""
from art import ashlar, glass, metal, warm

OUTLINE = [(-38.8, -68.5), (90, -67.8), (88, -11.6), (73.6, -12.2), (73.7, -20.5),
           (8.4, -19.7), (8.5, 18.4), (37.4, 18.3), (37.4, 29.3), (7, 29.4),
           (7.4, 77), (-4.9, 77.2), (-5.2, 69.4), (-37.1, 69.7), (-37.8, 19.1),
           (-8.4, 19.1), (-8.5, -17.8), (-38.6, -17.8)]
# The entrance courts stay outside the lot, so the map keeps its own drives there.
LOT = [(-40, -69.7), (91.2, -69), (89.2, -10.4), (72.4, -10.9), (72.5, -19.2),
       (39.9, -18.5), (11.8, -18.5), (11.8, 17.2), (38.6, 17.1), (38.6, 30.5),
       (8.6, 30.5), (8.6, 78.3), (-6.1, 78.4), (-6.3, 70.7), (-38.4, 70.9),
       (-39, 17.9), (-12.4, 17.9), (-12.4, -16.6), (-39.8, -16.6)]

PLACE = dict(name="Senate House", at=[-0.1287393, 51.5210555], angle=35.2,
             group="attraction", view=[6, 0, 22, 17.45, 58, 22], detail=90,
             replace=[OUTLINE], lot=dict(ground=LOT, surface="plaza"))

STONE = ashlar("e3dccb")
TRIM = ashlar("d0c8b6")
SHADE = ashlar("b9b2a3")
GRANITE = ashlar("979a98")
ROOF = "57595a"
PANE = glass("46545f")
BRONZE = metal("5d5444")
IRON = metal("30373b")
PLANT = metal("9da3a3")
LAMPLIT = warm("8f8878")


def ring(x0, y0, x1, y1, d=0):
    return [(x0-d, y0-d), (x1+d, y0-d), (x1+d, y1+d), (x0-d, y1+d)]


def block(m, r, top, base=0, parapet=1.0, foot=False, band=None):
    """Flat roofed stone mass, its roof sunk behind the parapet."""
    x0, y0, x1, y1 = r
    out, inn = ring(*r), ring(*r, -.55)
    if foot:
        m.prism(out, base, 4.6, GRANITE, cap=False)
        base = 4.6
    m.prism(out, base, top, STONE, cap=False)
    m.cap(out, top, TRIM, holes=[inn[::-1]])
    m.cap(inn, top-parapet, ROOF)
    if m.detail:
        for a, b in zip(inn, inn[1:]+inn[:1]):
            m.quad((*a, top), (*a, top-parapet), (*b, top-parapet), (*b, top), SHADE)
        for z in band or ():
            m.prism(ring(*r, .16), z, z+.34, TRIM)


def occupied(*key):
    n = 17
    for k in key:
        n = (n*131 + int(round(k*10)) + 977) % 100003
    return n % 100 < 13


def pane(m, face, s, z, w, h, out=.05):
    x, y = face.xy(s)
    on = occupied(x, y, z)
    if m.detail:
        face.panel(s, z-.16, w+.3, h+.3, SHADE, out)
    face.panel(s, z, w, h, LAMPLIT if on else PANE, out+.05)
    if m.detail and w > 1.1:
        face.panel(s, z, .09, h, TRIM, out+.09)
        face.panel(s, z+h*.58, w, .09, TRIM, out+.09)


def bays(m, a, b, rows, pitch=3.35, margin=1.4):
    """Regular windows on a wall that has the building on its left."""
    face = m.wall(a, b)
    n = max(1, int((face.length-2*margin)/pitch))
    step = (face.length-2*margin)/n
    for z, w, h in rows:
        for i in range(n):
            pane(m, face, margin+step*(i+.5), z, w, h)


LOW = [(1.5, 1.35, 2), (6.1, 1.45, 2.5), (10.1, 1.45, 2.4), (14, 1.35, 1.9)]
TALL = LOW[:3] + [(13.7, 1.35, 2), (18.3, 1.25, 5.3)]
HIGH = [(20, 1.25, 4)]


def balconies(m, face, s, levels):
    """Wide corner windows opening on shallow iron balconies."""
    for z in levels:
        pane(m, face, s, z, 2.3, 2.9)
        if m.detail:
            face.box(s, z-.32, 3.1, .95, .2, TRIM, .47)
            for h in (.3, .62, .95):
                m.wire(face.pt(s-1.5, z-.12+h, .9), face.pt(s+1.5, z-.12+h, .9), .04, IRON)
            for t in (-1.5, -.75, 0, .75, 1.5):
                m.wire(face.pt(s+t, z-.12, .9), face.pt(s+t, z+.86, .9), .04, IRON)


def wings(m):
    # South block around two courts. The library floor stands above the perimeter.
    low = dict(foot=True, band=(4.6, 17.1))
    high = dict(foot=True, band=(4.6, 17.1, 25))
    block(m, (-38.7, -68.2, -27, -30.5), 19, **low)
    block(m, (-27, -68.2, 54, -56.5), 19, **low)
    block(m, (27, -56.5, 54, -30.5), 19, **low)
    block(m, (38.7, -30.5, 54, -20.3), 19, **low)
    block(m, (-38.7, -30.5, -8.45, -17.8), 27, **high)
    block(m, (8.45, -30.5, 38.7, -19.7), 27, **high)
    block(m, (-7.4, -60, 7.4, -24), 26, band=(24.2,))
    for x in (-16, 16):
        block(m, (x-5, -57, x+5, -51.6), 22.5)
    # The ceremonial hall at the Russell Square end is lower and stepped.
    hall = [(54, -68.2), (90, -67.8), (88, -11.6), (73.7, -12.2), (73.7, -20.4), (54, -20.3)]
    m.prism(hall, 0, 4.6, GRANITE, cap=False)
    m.prism(hall, 4.6, 13, STONE, cap=ROOF)
    if m.detail:
        for a, b in zip(hall, hall[1:]+hall[:1]):
            f = m.wall(a, b)
            f.box(f.length/2, 12.6, f.length, .5, 1.1, TRIM, -.12)
    block(m, (58, -62.5, 84, -27), 17.5, 13, band=(15.8,))

    # North block. SOAS uses the west range around a glazed court.
    block(m, (-37.7, 19.1, -8.45, 31), 27, **high)
    block(m, (8.45, 18.4, 37.4, 29.3), 27, **high)
    block(m, (-37.4, 31, -26, 69.5), 19, **low)
    block(m, (-26, 58, -5, 69.4), 19, **low)
    block(m, (-7.4, 24, 7.1, 70), 26, foot=True, band=(17.1, 24.2))
    block(m, (-4.9, 69.2, 7.2, 77), 26, foot=True, band=(17.1, 24.2))
    block(m, (-3.2, 60, 5.6, 75), 30, 25)
    m.prism(ring(-26, 31, -7.4, 58), 12, 12.6, glass("667a80"), cap=glass("667a80"))
    if m.detail:
        for y in range(34, 58, 4):
            m.box(-16.7, y, 12.6, 18.6, .16, .16, TRIM, bottom=False)

    w, e = -38.7, 54
    bays(m, (w, -30.5), (w, -68.2), LOW)
    bays(m, (w, -68.2), (e, -68.2), LOW)
    bays(m, (54, -68.2), (90, -67.8), [(6.4, 1.6, 4.6)], 4.4, 3)
    bays(m, (90, -67.8), (88, -11.6), [(1.5, 1.35, 2), (6.4, 1.6, 4.6)], 4.6, 3)
    bays(m, (73.7, -20.4), (38.7, -20.3), LOW[:2])
    bays(m, (53.9, -20.3), (38.7, -20.3), LOW[2:])
    bays(m, (-8.45, -17.8), (-34.5, -17.8), TALL)
    bays(m, (34.5, -19.7), (8.45, -19.7), TALL)
    bays(m, (-33.5, 19.1), (-8.45, 19.1), TALL)
    bays(m, (8.45, 18.4), (33.5, 18.4), TALL)
    bays(m, (37.4, 29.3), (7.1, 29.3), TALL)
    bays(m, (-37.4, 69.5), (-37.4, 31), LOW)
    bays(m, (-5, 69.4), (-37.4, 69.5), LOW)
    bays(m, (7.1, 29.4), (7.1, 69), TALL)
    bays(m, (7.2, 77), (-4.9, 77), LOW[1:]+HIGH, 3.6, 2.4)
    # Ends of the four library ranges, with stacked balcony windows.
    for a, b in (((w, -17.8), (w, -30.5)), ((-37.7, 31), (-37.7, 19.1)),
                 ((37.4, 18.4), (37.4, 29.3))):
        f = m.wall(a, b)
        balconies(m, f, f.length/2, (6.1, 10.1, 14.1, 19.2))
        for t in (-4, 4):
            for z, ww, h in LOW:
                pane(m, f, f.length/2+t, z, ww, h)
    for a, b in (((-34.5, -17.8), (w, -17.8)), ((-37.7, 19.1), (-33.5, 19.1)),
                 ((38.7, -19.7), (34.5, -19.7)), ((33.5, 18.4), (37.4, 18.4))):
        f = m.wall(a, b)
        balconies(m, f, f.length/2, (10.1, 14.1, 19.2))
    # Courts and library clerestories seen from above.
    inside = TALL[1:] if m.detail else HIGH
    for x in (-1, 1):
        a, b = (x*7.4, -51.5), (x*7.4, -31)
        bays(m, *((a, b) if x > 0 else (b, a)), inside, 3.35, .5)
        if m.detail:
            a, b = (x*27, -56.5), (x*27, -30.5)
            bays(m, *((a, b) if x < 0 else (b, a)), LOW[1:])
            bays(m, (27, -56.5) if x > 0 else (-21, -56.5), (21, -56.5) if x > 0 else (-27, -56.5), LOW[1:], 3, .3)
    bays(m, (-7.4, 57), (-7.4, 32), HIGH, 3.35, .5)
    bays(m, (-27, -30.5), (-7.4, -30.5), inside)
    bays(m, (7.4, -30.5), (27, -30.5), inside)
    bays(m, (27, -30.5), (38.7, -30.5), HIGH)
    bays(m, (-9, 31), (-37.7, 31), HIGH)
    if m.detail:
        bays(m, (-26, 31.5), (-26, 57.5), LOW[3:])
    # Air handling beside the south stair head.
    for x, y in ((-17, -61.5), (-12, -61.5), (21, -61.5)):
        m.box(x, y, 18, 3.6, 2.2, 1.9, PLANT, bottom=False)


def tower(m):
    # Two low shoulders, then four diminishing stages.
    block(m, (-8.45, -24, 8.45, 24), 34.5, foot=True, band=(20, 28.4))
    block(m, (-8.45, -16.6, 8.45, 16.6), 38.5, 33.5, band=(36.8,))
    stages = [(8.45, 12, 37.5, 49.8), (7.95, 11.2, 49, 52.6),
              (7.35, 9.6, 51.8, 60.2), (6.6, 7.6, 59.4, 64)]
    for i, (x, y, z, top) in enumerate(stages):
        block(m, (-x, -y, x, y), top, z, 1.1 if i == 3 else .75,
              band=(top-.62,) if i else (34.5, top-.62))
    # Broad buttresses climb both long faces, narrowing with the stages.
    steps = [(11.2, 2.9, 0, 4.6, GRANITE), (10.95, 2.75, 4.6, 33, STONE),
             (10.4, 2.55, 33, 41.5, STONE), (10, 2.45, 41.5, 53.6, STONE),
             (8.9, 2.3, 53.6, 57, STONE), (8.3, 2.2, 57, 64.35, STONE)]
    for side in (-1, 1):
        for out, half, z, top, tint in steps:
            inn = 6 if z > 50 else 7
            x0, x1 = sorted((side*inn, side*out))
            m.prism(ring(x0, -half, x1, half), z, top, tint, cap=TRIM)
        face = m.wall((side*8.45, -side*18), (side*8.45, side*18))
        mid = 18
        for t in (-1, 1):
            # Pairs of ceremonial windows above the entrance canopies.
            for s in (5.6, 10.3):
                pane(m, face, mid+t*s, 8, 2.05, 7.4)
                face.panel(mid+t*s, 12.7, 2.05, .95, BRONZE, .16)
                face.panel(mid+t*s, .15, 2.3, 3.2, LAMPLIT if s < 6 else BRONZE, .08)
            face.box(mid+t*7.9, 3.75, 9.2, 2.5, .5, BRONZE, 1.25)
            m.light(*face.xy(mid+t*7.9, 1.8), 3.2, 8, "ffcb87")
            columns = [4.05, 5.45, 6.85, 8.5, 9.9, 11.3]
            for z, h in ((17.6, 1.2), (21.6, 1.8), (24.9, 1.8), (29.6, 1.5), (32, 1.4),
                         (35.6, 1.2), (38.1, 1.2), (40.8, 1.4), (43.1, 1.4), (45.4, 1.4), (47.6, 1)):
                for s in columns:
                    pane(m, face, mid+t*s, z, .74, h)
            # The arched light and small office row in each corner bay.
            face.arch(mid+t*14.9, 29.5, 2.7, 1.7, PANE, .08, 8 if m.detail else 4)
            for s in (13.4, 14.6, 15.8):
                pane(m, face, mid+t*s, 35, .7, 1.1)
            for z in (6.1, 10.1, 14.1, 19.2):
                pane(m, face, mid+t*15.2, z, 2.1, 2.7)
                if m.detail:
                    face.box(mid+t*15.2, z-.32, 2.8, .95, .2, TRIM, .47)
                    m.wire(face.pt(mid+t*15.2-1.35, z+.8, .9), face.pt(mid+t*15.2+1.35, z+.8, .9), .05, IRON)
            m.light(*face.xy(mid+t*7.9, 2), 9, 12, "ffd9a3")
        for x, y, rows, columns in (
                (7.95, 11.2, ((50.5, 1),), (3.9, 5.2, 6.5, 8, 9.3)),
                (7.35, 9.6, ((53.2, 1.2), (54.9, 1.2), (56.6, 1.2), (58.2, 1)), (3.5, 4.7, 5.9, 7.1, 8.3))):
            f = m.wall((side*x, -side*y), (side*x, side*y))
            for z, h in rows:
                for t in (-1, 1):
                    for s in columns:
                        pane(m, f, y+t*s, z, .7, h)
        # Narrow faces look along the spine.
        for x, y, zs in ((8.45, 12, (39.6, 42, 44.4, 46.8)), (7.35, 9.6, (53.2, 54.9, 56.6, 58.2))):
            f = m.wall((side*x, side*y), (-side*x, side*y))
            for z in zs:
                for s in (-3.6, -1.2, 1.2, 3.6):
                    pane(m, f, x+s, z, .72, 1.35)
        # Bare statue plinth above the granite.
        if m.detail:
            m.box(side*11.4, 0, 6.2, 1.1, 1.2, 1.6, GRANITE)
    # Lift head, mast and a plain flag.
    m.box(0, 0, 62.9, 5, 5, .9, SHADE, bottom=False)
    m.beam((0, 0, 63.4), (0, 0, 81), .16, metal("d9ddda"), 5 if m.detail else 3, .08)
    for y0, y1, z in ((.1, 1.5, 0), (1.5, 2.9, -.18)):
        for flip in (0, 1):
            p = [(.04, y0, 78.7+z/2), (.04, y1, 78.5+z), (.04, y1, 80.2+z), (.04, y0, 80.4+z/2)]
            m.quad(*(p[::-1] if flip else p), "e9e6dc")


def build(m):
    wings(m)
    tower(m)
