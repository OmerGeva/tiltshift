"""Madison at East 40th. Local north faces the recessed entrance court."""
from art import brick, metal, glass, warm, ashlar

PLACE = dict(name="273 Madison Avenue", at=[-73.979983285, 40.751203705],
             angle=-28.91, group="tower", replace=[[0, 0, 7, 7]], detail=95,
             view=[0, 0, 87, 17.78, 52, 167], anchor=[0, 0, 157.6])

IVORY = brick("f1eee5")  # masonry() would add its own windows between the bays
PIER = ashlar("fbf8ef")
COPING = "77787b"
TILE = "3d4049"
BLEND = "4b5560"    # tile and dark panes together, for the distant model
GRANITE = metal("26262b")
FRET = ashlar("d8d3c4")
SILVER = metal("bac5bf")
STEEL = metal("8f999b")
ROOF = "8a8880"
PANE = glass("5f7c90")
SHEET = glass("5d9c98")
LAMP = warm("5d6063")

# Floors 4-12, 13-14, 15-17, 18-20 and 21-23: base, top, floors, west face,
# then the north faces of the east and west wings.
TIERS = [(13.8, 45.9, 9, -23.3, 11.7, 11.7), (45.9, 52.7, 2, -21.6, 10.2, 10.4),
         (52.7, 63.3, 3, -19, 6.7, 7.3), (63.3, 74.3, 3, -16.5, 3.5, 3.8),
         (74.3, 84.3, 3, -14, 2.3, 3.8)]


def bay(m, w, s, width, lo, step, floors, seed, blind=False, crest=True):
    """One unbroken dark stripe, its rooms and the pale motif at its head."""
    w.panel(s, lo, width, floors*step-.35, TILE if m.detail or blind else BLEND, .06)
    if blind:
        return
    for j in range(floors):
        lit = ((seed*7919 + j*104729 + seed*j*611) ^ (seed*j*31 + j*17)) % 97 < 19
        if m.detail or lit:
            w.panel(s, lo+(j+.2)*step, width-(.1 if m.detail else 0), step*.6,
                    LAMP if lit else PANE, .12 if m.detail else .25)
    if m.detail:
        if width > 1.4:
            w.panel(s, lo, .1, floors*step-.35, GRANITE, .17)
        if crest:
            w.panel(s, lo+(floors-.17)*step, width*.3, .5, PIER, .2)


def parapet(w, z, h=.65):
    if w.length > .3:
        w.box(w.length/2, z, w.length, .36, h, IVORY, -.16, COPING)


def bays(m, w, lo, hi, floors, count, seed):
    pitch = w.length/count
    for i in range(count):
        bay(m, w, (i+.5)*pitch, min(1.8, pitch*.49), lo, (hi-lo)/floors, floors, seed+i)
    parapet(w, hi)


def lower(m):
    for k, (lo, hi, floors, west, ye, yw) in enumerate(TIERS):
        court = 7.3 if k < 2 else 2
        m.prism([(west,-10.8), (6.8,-10.8), (6.8,-18.2), (18.7,-18.2), (18.7,-10.8),
                 (22.3,-10.8), (22.3,ye), (8.8,ye), (8.8,court), (-9.7,court),
                 (-9.7,yw), (west,yw)], lo, hi, IVORY, ROOF)
        inner = 8.8 if k < 3 else 9.4
        bays(m, m.wall((22.3,ye), (inner,ye)), lo, hi, floors, 4, 11*k+1)
        edge = -9.7 if k < 3 else -10.4
        span = edge-west
        bays(m, m.wall((edge,yw), (west,yw)), lo, hi, floors, max(1, round(span/3.4)), 11*k+5)
        bays(m, m.wall((west,yw), (west,-10.8)), lo, hi, floors, 6 if k < 3 else 5, 11*k+9)
        if k < 2:
            bays(m, m.wall((8.8,ye), (8.8,7.4)), lo, hi, floors, 2, 11*k+15)
            bays(m, m.wall((-9.7,7.4), (-9.7,yw)), lo, hi, floors, 2, 11*k+17)
        if k < 4:
            parapet(m.wall((west,-10.8), (TIERS[k+1][3],-10.8)), hi)
            parapet(m.wall((22.3,TIERS[k+1][4]), (22.3,ye)), hi)
        # The party walls are almost blank. Seven windows overlook the south
        # setbacks and a few small ones face east.
        w = m.wall((west,-10.8), (6.8,-10.8))
        for j in range((0,2,2,2,1)[k]):
            w.panel(1.5, lo+(j+.2)*(hi-lo)/floors, 1.1, 2.05,
                    LAMP if (k+j)%4 == 1 else PANE, .06)
        if k:
            w = m.wall((22.3,-10.8), (22.3,ye))
            for j in range(floors):
                for i, s in enumerate((3.2,7,10.8)):
                    lit = (k*17+j*29+i*41)%9 == 0
                    if m.detail or lit:
                        w.panel(s, lo+(j+.2)*(hi-lo)/floors, 1.15, 2.05,
                                LAMP if lit else PANE, .06)

    # Six bays stand forward in the court and step up to a two-bay peak.
    step = 3.55
    pitch = 18.5/6
    for lo, hi, n in ((13.8,66.7,0), (66.7,74.3,1), (74.3,77.8,2)):
        a, b = 8.8-n*pitch, -9.7+n*pitch
        m.prism([(b,2), (a,2), (a,7.4), (b,7.4)], lo, hi, IVORY, ROOF)
        parapet(m.wall((a,3.8), (a,7.4)), hi)
        parapet(m.wall((b,7.4), (b,3.8)), hi)
        parapet(m.wall((a,7.4), (a-(pitch if n < 2 else a-b),7.4)), hi)
        if n < 2:
            parapet(m.wall((b+pitch,7.4), (b,7.4)), hi)
    w = m.wall((8.8,7.4), (-9.7,7.4))
    for i, n in enumerate((15,17,18,18,17,15)):
        bay(m, w, (i+.5)*pitch, 1.55, 13.8, step-(.03 if n == 15 else 0), n, 71+i)


def upper(m):
    # The shaft shows behind the court peak before it clears the last setback.
    m.prism([(-10.4,0), (9.4,0), (9.4,3.8), (-10.4,3.8)], 63.3, 84.3, IVORY, False)
    shaft = [(-10.4,-10.8), (9.4,-10.8), (9.4,3.8), (-10.4,3.8)]
    m.prism(shaft, 84.3, 141.8, IVORY, ROOF)
    # Three original corner notches. The southwest one has been filled.
    crown = [(-10.4,-10.8), (5.6,-10.8), (5.6,-7.8), (9.4,-7.8), (9.4,1.2), (5.9,1.2),
             (5.9,3.8), (-7.5,3.8), (-7.5,1.4), (-10.4,1.4)]
    m.prism(crown, 141.8, 149.1, IVORY, ROOF)
    for w in m.walls(crown):
        parapet(w, 149.1, .9)
    for a, b in (((5.6,-10.8),(9.4,-10.8)), ((9.4,-10.8),(9.4,-7.8)), ((9.4,1.2),(9.4,3.8)),
                 ((9.4,3.8),(5.9,3.8)), ((-7.5,3.8),(-10.4,3.8)), ((-10.4,3.8),(-10.4,1.4))):
        parapet(m.wall(a,b), 141.8)
    step = 3.15
    for face, (count, blind, short) in enumerate([
            (8, range(5), (6,7)), (5, (), (0,4)), (6, (), (0,5)), (5, (3,4), (0,))]):
        w = m.wall(shaft[face], shaft[(face+1)%4])
        pitch = w.length/count
        for i in range(count):
            s = (i+.5)*pitch
            drop = (5,3,2,2,3,5)[i] if face == 2 else 0
            floors = 18 if i in short else 20
            bay(m, w, s, min(1.55, pitch*.48), 84.3-drop*step, step, floors+drop,
                101+face*13+i, i in blind, i in short)
            if i not in short:
                w.panel(s, 147.75, pitch*.48, .5, TILE, .1)
                if m.detail:
                    for sign in (-1,1):
                        w.panel(s+sign*.3, 147.6, .22, .95, PIER, .16)
            if i and not {i, i-1} & set(short):
                w.box(i*pitch, 145.2, .7, .5, 5.3, PIER, .09)
        if face == 0 and m.detail:
            m.column(*w.xy(1.5*pitch,.32), 84.3, .24, 65.5, STEEL, 6)
            for j in range(10):
                w.box(1.5*pitch, 86+j*6.3, 1.2, .3, .24, GRANITE, .17)


def rail(m, path, z):
    for a, b in zip(path, path[1:]):
        w = m.wall(a, b)
        n = max(1, round(w.length/2.4))
        m.beam((*a,z+.94), (*b,z+.94), .06, SILVER, 4)
        for i in range(n):
            m.column(*w.xy(i*w.length/n), z, .05, .94, SILVER, 4)


def roof(m):
    # Glass addition: a chamfered lower terrace wraps the taller centre.
    low = [(-4.4,-10.5), (5.6,-10.5), (8.8,-7.7), (8.8,1.1), (5.8,3.4), (-4.4,3.4)]
    high = [(-4.4,-10.4), (5.5,-10.4), (5.5,-7.4), (6.8,-7.4), (6.8,.9), (5.7,.9),
            (5.7,3.3), (-4.4,3.3)]
    m.prism(low, 149.1, 153, glass("566e7a"), ROOF, bottom=True)
    m.prism(high, 153, 155.6, glass("566e7a"), "6f7070")
    for ring, z in ((low,152.45), (high,155.05)):
        for w in m.walls(ring):
            w.panel(w.length/2, z, w.length, .55, SILVER, .06)
    m.box(-9,-7.55,149.1, 2.8,6.4,3.9, IVORY, bottom=False, top=ROOF)
    m.box(-7.9,-3.05,149.1, 2.4,2.5,8.5, STEEL, bottom=False)
    m.box(-5.6,-2.2,149.1, 2.2,4.2,4.5, IVORY, bottom=False, top=ROOF)
    # Surveyed twin-cell cooling tower over the rear wing, raised on steel.
    m.box(13.74,-14.09,85.2, 7,6.2,3.3, metal("c3c5bf"), bottom=False, top=metal("aeb2ae"))
    m.box(13.74,-14.09,84.3, 6.4,5.6,.9, GRANITE, top=False, bottom=False)
    for x in (12,15.5):
        m.column(x,-14.09,88.5, 1.45,.55, STEEL, 16 if m.detail else 8, cap="34383b")
    m.box(11.02,-2.11,84.3, 1.3,1.75,2, SILVER, bottom=False)
    for path in ([(6.8,-10.8),(6.8,-18.2),(18.7,-18.2),(18.7,-10.8),(22.3,-10.8),(22.3,2.3)],):
        for a, b in zip(path, path[1:]):
            parapet(m.wall(a,b), 84.3)
    # Schematic roof plant on an even grid. Only its density follows the photo.
    m.box(-2,-3.5,155.6, 1.8,4.4,1.3, metal("d3d3cc"), bottom=False)
    m.box(1,1.6,155.6, 3.4,1.8,1.1, GRANITE, bottom=False)
    m.box(1.8,-3.5,155.6, .8,6,1, SILVER, bottom=False)
    if m.detail:
        m.column(9.05,-4,149.1, .19,6.6, SILVER, 8)
        rail(m, high+[high[0]], 155.6)
        rail(m, [(5.6,-10.5),(8.8,-7.7),(8.8,1.1),(5.8,3.4)], 153)
        for x in (12,15.5):
            for a, b in (((-1.35,0),(1.35,0)), ((0,-1.35),(0,1.35))):
                m.beam((x+a[0],-14.09+a[1],89.12), (x+b[0],-14.09+b[1],89.12), .08, SILVER, 4)
        for y in (-6.5,-4.5,-2.5,-.5):
            m.box(4.6,y,155.6, 1.6,1.1,.9, SILVER, bottom=False)
        for x, y in ((-3,.8),(-3,2.4),(-1.6,.8),(-1.6,2.4)):
            m.column(x,y,155.6, .62,.8, STEEL, 10, cap="34383b")
        m.box(0,-8.6,155.6, 5,1.4,1.2, SILVER, bottom=False)
        for x, y, a, b, h in ((13.5,-5.5,1.4,1,1.1), (16,-5.5,1.4,1,1.1), (18.5,-5.5,1.4,1,1.1)):
            m.box(x,y,84.3, a,b,h, metal("c3c5bf"), bottom=False)


def window(m, w, s, width, lit):
    """Silver shopfront: glazing, ribbed spandrel and mezzanine lights."""
    w.panel(s, .7, width, 4.3, LAMP if lit else PANE, .08)
    w.panel(s, 5, width, 1.4, SILVER, .08)
    w.panel(s, 6.4, width, 2.4, PANE, .08)
    if not m.detail:
        return
    w.panel(s, .2, width+.2, .5, SILVER, .14)
    n = max(3, round(width/.85))
    for j in range(n+1):
        u = s+(j/n-.5)*width
        w.box(u, 5 if 0 < j < n else .2, .12, .2, 4 if 0 < j < n else 7.4, SILVER, .12)
        if j < n:
            w.panel(u+width/n/2, 5.15, width/n*.45, 1.05, GRANITE, .13)
    w.panel(s, 3.6, width, .14, SILVER, .13)


def fret(m, w, s, width):
    """Pale stone between the third-floor windows, cut by plain dark lozenges."""
    w.panel(s, 10.3, width, 2.05, FRET, .1)
    if m.detail:
        n = max(1, round(width/.62))
        for j in range(n):
            u = s+((j+.5)/n-.5)*width
            r = width/n*.3
            m.quad(w.pt(u,10.5,.15), w.pt(u+r,11.55,.15), w.pt(u,12.15,.15),
                   w.pt(u-r,11.55,.15), GRANITE)


def third(m, w, a, b, count, wide=.6):
    """Alternate windows and carved panels between two points on the wall."""
    pitch = (b-a)/count
    for i in range(count):
        w.panel(a+(i+.5)*pitch, 10.35, pitch*wide, 1.95, LAMP if i%5 == 2 else PANE, .08)
        if i:
            fret(m, w, a+i*pitch, pitch*(1-wide)*.78)


def base(m):
    ring = [(-23.3,-10.8), (6.8,-10.8), (6.8,-18.2), (18.7,-18.2), (18.7,-10.8),
            (22.3,-10.8), (22.3,11.7), (-23.3,11.7)]
    m.prism(ring, 0, 13.8, GRANITE, ROOF)
    # East 40th: three shops, the tall entrance, then four banking windows.
    w = m.wall(ring[-2], ring[-1])
    for i in range(8):
        if i != 3:
            window(m, w, (i+.5)*5.7, 3.7 if i < 3 else 3.2, i in (0,2,5))
    s = 19.95
    w.panel(s, .1, 4.3, 9.5, "15161a", .06)
    w.panel(s, .15, 3, 3.6, LAMP, .1)
    w.panel(s, 4.4, 3.9, 5, SHEET, .3)
    if m.detail:
        for u in (-2.2,2.2):
            w.box(s+u, .1, .16, .3, 9.5, SILVER, .12)
        for u in (-1.5,-.5,.5,1.5):
            w.panel(s+u, .15, .1, 4.1, SILVER, .16)
        for u in (-4.2,4.2):
            m.beam(w.pt(s+u,13.7,.1), w.pt(s+u,17.2,2.2), .07, SILVER, 5)
    third(m, w, .7, 16.6, 6)
    fret(m, w, s, 5.4)
    third(m, w, 23.3, 44.9, 12)
    # Madison: bank window, framed entrance, narrow window, wide shopfront.
    w = m.wall(ring[-1], ring[0])
    window(m, w, 3.1, 3, True)
    window(m, w, 13.6, 2.6, False)
    window(m, w, 18.6, 4.8, True)
    w.panel(8.4, .1, 3.7, 8.8, "15161a", .06)
    w.panel(8.4, .2, 2.2, 5, LAMP, .1)
    w.panel(8.4, 6.7, 2.4, 1.9, PANE, .1)
    if m.detail:
        for u in (-1.35,1.35):
            w.box(8.4+u, .1, .3, .3, 6.3, SILVER, .12)
        w.box(8.4, 6.1, 3, .3, .3, SILVER, .12)
    third(m, w, 1.4, 21.1, 8)
    for u in (.75,21.75):
        fret(m, w, u, 1.2)


def build(m):
    base(m)
    lower(m)
    upper(m)
    roof(m)
