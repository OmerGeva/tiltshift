"""Three Logan Square, the stepped red granite slab at 1717 Arch Street."""
from art import ashlar, glass, glow, lit, metal, rectangle, warm

# Half widths and half depths of the setbacks, from the federal laser survey.
XS = [2.4, 7.2, 12.0, 16.2, 20.9, 25.4, 30.0, 32.8, 34.5]
YS = [2.5, 7.1, 9.5, 12.6, 15.7, 18.7]
# Roof heights by depth strip (rows, centre outwards) and by XS cell.
TOP, FLOOR = 213.5, 3.81


def level(k):
    return round(TOP-k*FLOOR, 2)


ROOFS = [
    [0, 0, 0, 0, 0, 0, 0, 4, 7],      # core, with a slot in each narrow end
    [0, 0, 0, 0, 0, 0, 0, 4, 4],
    [2, 2, 2, 2, 2, 2, 4, 4, 4],
    [5, 5, 5, 5, 5, 7, 7, None, None],
    [8, 8, 8, 8, 10, 10, None, None, None],
    [11, 11, 11, 13, 13, None, None, None, None],
]
OUTLINE = [(20.9, 18.7), (20.9, 15.7), (25.4, 15.7), (25.4, 12.6), (30, 12.6), (30, 9.5), (34.5, 9.5)]
RING = [(x, -y) for x, y in OUTLINE]+[(x, y) for x, y in OUTLINE[::-1]] + \
       [(-x, y) for x, y in OUTLINE]+[(-x, -y) for x, y in OUTLINE[::-1]]

# One metre of paving around the walls. The garden and sidewalks stay on the live map.
APRON = [(round(x+(1 if x > 0 else -1), 2), round(y+(1 if y > 0 else -1), 2)) for x, y in RING]

PLACE = dict(name="Three Logan Square", at=[-75.169024677, 39.955408022], angle=-9.2,
             group="tower", view=[0, 0, 112, 17.2, 57, 150], anchor=[0, 0, 224], detail=52,
             replace=[[[round(x*1.006, 2), round(y*1.01, 2)] for x, y in RING]],
             lot=dict(ground=APRON, surface="plaza"))

GRANITE = ashlar("c69283")
PIER = ashlar("d6a595")
UPLIT = glow("dcb394")
SPANDREL = ashlar("a06d63")
BLEND = "76595a"      # panes and spandrels of a narrow face, seen from afar
COPING = "d6a99b"
TERRACE = "8d6057"
PANE = glass("33404d")
LOUVRE = metal("453f45")
FIN = lit("cfc6bd")
STEEL = metal("b9bdbd")
PLANT = metal("a9afb0")
BASE = level(53)        # top of the tall entrance storeys
PARAPET = 1.3


def height(i, j):
    if i >= len(XS) or j >= len(YS) or ROOFS[j][i] is None:
        return -1.2
    return level(ROOFS[j][i])


def runs():
    """Every exposed wall as (a, b, bottom, top), outside on its right."""
    nx, ny = len(XS), len(YS)
    found = []
    for j in range(ny):                       # faces across the long axis
        cells = [(height(i, j+1), height(i, j)) for i in range(nx)]
        cells = cells[::-1]+cells
        xs = [-x for x in XS[::-1]]+[0]+XS
        for s, e, lo, hi in merge(cells):
            found.append(((xs[s], -YS[j]), (xs[e], -YS[j]), lo, hi))
            found.append(((xs[e], YS[j]), (xs[s], YS[j]), lo, hi))
    for i in range(nx):                       # faces across the short axis
        cells = [(height(i+1, j), height(i, j)) for j in range(ny)]
        cells = cells[::-1]+cells
        ys = [-y for y in YS[::-1]]+[0]+YS
        for s, e, lo, hi in merge(cells):
            found.append(((XS[i], ys[s]), (XS[i], ys[e]), lo, hi))
            found.append(((-XS[i], ys[e]), (-XS[i], ys[s]), lo, hi))
    return found


def merge(cells):
    s = 0
    while s < len(cells):
        e = s+1
        while e < len(cells) and cells[e] == cells[s]:
            e += 1
        if cells[s][1] > cells[s][0]:
            yield s, e, *cells[s]
        s = e


def pier(m, w, s, width, z, top, tint, out=.24):
    w.panel(s, z, width, top-z, tint, out)
    if m.detail:
        for t, way in ((s-width/2, 1), (s+width/2, -1)):
            a, b = (0, out) if way > 0 else (out, 0)
            m.quad(w.pt(t, z, a), w.pt(t, z, b), w.pt(t, top, b), w.pt(t, top, a), tint)


def dressed(m, n, a, b, lo, hi):
    w = m.wall(a, b)
    ground = lo < 0
    screened = hi == TOP                       # louvred storeys below the crown
    narrow = not m.detail and w.length < 4.7 and not screened
    m.quad((*a, lo), (*b, lo), (*b, hi), (*a, hi), BLEND if narrow else PANE)
    # Bay lines in wall coordinates. Doubled windows sit between major piers.
    along_x = abs(b[0]-a[0]) > .1
    marks = XS if along_x else YS
    start = a[0] if along_x else a[1]
    way = 1 if (b[0]-a[0] if along_x else b[1]-a[1]) > 0 else -1
    major = sorted({round((p-start)*way, 3) for q in marks for p in (q, -q) if q != 32.8 or w.length < 3}
                   | {0, round(w.length, 3)})
    major = [s for s in major if 0 <= s <= w.length+.001]
    # Floors
    z = level(53) if ground else lo
    while z < hi-.5 and not narrow:
        if z > lo+.5 or ground:
            h = 1.48
            if screened and z > level(2)-.2:
                w.panel(w.length/2, z-.25, w.length, .5, LOUVRE, .09)
            else:
                w.panel(w.length/2, z-.86, w.length, h, SPANDREL, .09)
        z = round(z+FLOOR, 2)
    w.panel(w.length/2, hi-.8, w.length, .8+PARAPET, GRANITE, .13)
    if ground and not narrow:
        w.panel(w.length/2, -1.2, w.length, 1.7, GRANITE, .13)
        w.panel(w.length/2, 5.35, w.length, .8, SPANDREL, .11)
    # Coping and the back of the parapet
    c, d = w.xy(0, -.42), w.xy(w.length, -.42)
    e, f = w.xy(0, .24), w.xy(w.length, .24)
    t = hi+PARAPET
    m.quad((*e, t), (*f, t), (*d, t), (*c, t), COPING)
    if not narrow:
        m.quad((*d, hi), (*c, hi), (*c, t), (*d, t), GRANITE)
    # Piers. The first storey above each terrace is washed with light.
    for i, s in enumerate(major):
        width = 1.0 if w.length > 4 else .72
        at = min(max(s, width/2), w.length-width/2)
        end = t+.75
        foot = lo
        if not ground and not screened and w.length > 4:
            pier(m, w, at, width, lo, lo+FLOOR, UPLIT)
            foot = lo+FLOOR
        if foot < end:
            pier(m, w, at, width, foot, end, PIER)
        if i+1 == len(major):
            break
        gap = major[i+1]-s
        if gap > 2.2 and not narrow:
            pier(m, w, s+gap/2, .5, lo, t-.3 if not screened else hi, PIER, .18)
        # Occupied rooms keep the same place at both scales.
        for k in range(52, 1, -1):
            z = level(k)+.64
            if z < max(lo, 11) or z > hi-FLOOR+1:
                continue
            for side in (0, 1):
                key = (n*7919+i*104729+k*1299709+side*15485863) & 0xffffffff
                key = (key ^ key >> 13)*1274126177 & 0xffffffff
                key = (key ^ key >> 16) % 1000
                busy = 135 if (k*5+n//2) % 11 < 2 else 38
                if key < busy and gap > 2.2:
                    p = gap/2-.75
                    x = s+.5+p/2 if side == 0 else s+gap-.5-p/2
                    w.panel(x, z, p-.12, 2.24, warm("66615e"), .05)


def terraces(m):
    """Roofs, one strip at a time."""
    ny = [0]+YS
    nx = [0]+XS
    for j in range(len(YS)):
        i = 0
        while i < len(XS) and height(i, j) > 0:
            e = i+1
            while e < len(XS) and height(e, j) == height(i, j):
                e += 1
            z = height(i, j)
            spans = [(-nx[e], nx[e])] if i == 0 else [(nx[i], nx[e]), (-nx[e], -nx[i])]
            for u, v in spans:
                for p, q in [(ny[j], ny[j+1]), (-ny[j+1], -ny[j])]:
                    m.quad((u, p, z), (v, p, z), (v, q, z), (u, q, z), TERRACE)
            i = e


def crown(m):
    """An open screen of pale fins around the cooling plant."""
    x, y, top = 25.5, 6.05, 221.2
    ring = rectangle(0, 0, 2*x, 2*y)
    inner = rectangle(0, 0, 2*x-1.1, 2*y-1.1)
    for w in m.walls(ring):
        w.panel(w.length/2, TOP, w.length, top-TOP, LOUVRE, 0)
        n = round(w.length/(1.53 if m.detail else 3.06))
        for j in range(n+1):
            tall = j % (3 if m.detail else 2) == 0
            w.panel(.12+(w.length-.24)*j/n, TOP+1.2, .27 if tall else .19, 8 if tall else 6.7, FIN, .16)
        if m.detail:
            for z in (216.4, 218.8):
                w.panel(w.length/2, z, w.length, .16, STEEL, .07)
    for (a, b), (c, d) in zip(zip(ring, ring[1:]+ring[:1]), zip(inner, inner[1:]+inner[:1])):
        m.quad((*a, top), (*b, top), (*d, top), (*c, top), STEEL)
        m.quad((*d, TOP), (*c, TOP), (*c, top), (*d, top), LOUVRE)
    for x in (-24.6, -19.9, -11.3, -4.1, 4.4, 11.4, 19.9, 24.6):
        if m.detail:
            m.box(x, 0, 220.6, .34, 11, .4, STEEL, bottom=False)
        else:
            m.cap(rectangle(x, 0, .34, 11), 221, STEEL)
    for x in (-16, .3, 16.2):
        m.box(x, 0, TOP, 7, 7.4, 6.7, PLANT, bottom=False)
        for y in (-1.8, 1.8):
            m.column(x, y, 220.2, 1.62, .45, STEEL, 12 if m.detail else 6, cap="3c444a")
            if m.detail:
                m.column(x, y, 220.67, .42, .12, STEEL, 6)
                for a in (0, 1.05, 2.1):
                    m.box(x, y, 220.67, 2.9, .24, .05, PLANT, a, bottom=False)
    for y in (-2.6, 2.6):
        m.column(-7.6, y, TOP, 2, 3.6, "9b9d9b", 12 if m.detail else 6)
    m.box(7.8, .4, TOP, 5.2, 6.8, 4, "8f7260", bottom=False)
    for x, y, top in ((-20.2, -3.3, 227.2), (-11.4, .1, 224)):
        m.column(x, y, TOP, .13, top-TOP, STEEL, 5, .07)
        m.column(x, y, top, .2, .3, glow("ff5a48"), 5)


def entrances(m):
    """Tall granite portals to Arch Street and the garden."""
    for y, way in ((-18.7, 1), (18.7, -1)):
        w = m.wall((-5.3*way, y), (5.3*way, y))
        for s in (1.05, 9.55):
            w.box(s, -1.2, 2.1, 1.5, 12.8, GRANITE, .1)
        w.box(5.3, 8.7, 6.4, 1.5, 2.9, GRANITE, .1)
        w.panel(5.3, 0, 6.4, 8.7, glass("2a2f35"), .3)
        w.panel(5.3, .1, 5.2, 3.1, warm("a98f6c"), .36)
        if m.detail:
            for s in (3.7, 5.3, 6.9):
                w.box(s, 0, .16, .2, 8.7, STEEL, .42)
            w.box(5.3, 3.3, 6.4, .3, .3, STEEL, .45)
            w.panel(5.3, 9.5, 8.6, .22, SPANDREL, .87)
        m.light(*w.xy(5.3, 2.6), 3, 8, "ffce96")


def build(m):
    for n, run in enumerate(runs()):
        dressed(m, n, *run)
    terraces(m)
    crown(m)
    entrances(m)
    for x in (-15, 15):
        for y in (-20.4, 20.4):
            m.light(x, y, 3, 7, "ffcb93")
