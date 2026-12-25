"""585 Howard Street, the 1912 Peters Cartridge Co. building. See source.json.

Metres. Local +x runs southwest along Howard, -y faces Howard, +y faces Tehama.
Elevations are survey heights less the 8.65 m map ground at the anchor.
"""
from math import cos, sin, tau
from art import brick, glass, metal, warm

PLACE = dict(
    name="585 Howard Street", at=[-122.3974903, 37.7869118], angle=-135.3,
    group="building", order=95, view=[0, -19, 5.6, 19.95, 46, 126], detail=70,
    anchor=[0, -10, 14],
    replace=[[[-7.2, -23.8], [7.2, -23.8], [7.2, 25.4], [-7.2, 25.4]]])

W, E = 7.7, -7.6            # party walls
FRONT, REAR = -24.5, 26.05  # Howard and Tehama faces
RIDGE = 0.0
STREET, LANE = -.55, .95    # pavement at each door on the map's terrain

BUFF, BUFF_LIGHT, BUFF_DARK = brick("c5a273"), "d3b685", "8c6c48"
RED = brick("98604f")
TERRA = "8f4a3d"
WHITE, GREEN = "e9e6db", "2b3d33"
ROOF, COPING = "bdbfba", "a08f7b"
PANE = glass("4d5f66")
STEEL = metal("a9afb1")


def build(m):
    shell(m)
    howard(m)
    tehama(m)
    rooftop(m)


def shell(m):
    ring = [(E, FRONT), (W, FRONT), (W, REAR), (E, REAR)]
    paint = [BUFF, RED, RED, RED]
    tops = [12.0, 12.6, 12.35, 12.6]
    for (a, b), tint, top in zip(zip(ring, ring[1:]+ring[:1]), paint, tops):
        m.quad((*a, -2), (*b, -2), (*b, top), (*a, top), tint)
    # The roof falls gently from its middle to both streets.
    t = .34
    x0, x1, y0, y1 = E+t, W-t, FRONT+t, REAR-t
    m.quad((x0, y0, 11.2), (x1, y0, 11.2), (x1, RIDGE, 11.95), (x0, RIDGE, 11.95), ROOF)
    m.quad((x0, RIDGE, 11.95), (x1, RIDGE, 11.95), (x1, y1, 11.2), (x0, y1, 11.2), ROOF)
    # Parapet inner faces and copings, open to the roof.
    for x, inner in ((E, x0), (W, x1)):
        lo, hi = sorted((x, inner))
        m.quad((lo, FRONT, 12.6), (hi, FRONT, 12.6), (hi, REAR, 12.6), (lo, REAR, 12.6), COPING)
        a, b = ((inner, y1), (inner, y0)) if x == W else ((inner, y0), (inner, y1))
        # Wind the inner face towards the roof.
        m.quad((*b, 11.1), (*a, 11.1), (*a, 12.6), (*b, 12.6), RED)
    m.quad((x0, y1, 12.35), (x1, y1, 12.35), (x1, REAR, 12.35), (x0, REAR, 12.35), COPING)
    m.quad((x0, y1, 11.1), (x1, y1, 11.1), (x1, y1, 12.35), (x0, y1, 12.35), RED)
    m.quad((x1, y0, 11.1), (x0, y0, 11.1), (x0, y0, 12.0), (x1, y0, 12.0), RED)
    # Slim infill to the surveyed neighbours, with buff brick returns on Howard.
    m.prism([(W, FRONT+.15), (W+1.2, FRONT+.15), (W+.3, 1.0), (W, 1.0)], -2, 12.0, RED, COPING)
    m.prism([(E-.65, FRONT+.15), (E, FRONT+.15), (E, REAR-.3), (E-.4, REAR-.3)], -2, 12.0, RED, COPING)

    for lo, hi in ((E-.65, E), (W, W+1.2)):
        y = FRONT+.12
        m.quad((lo, y, -2), (hi, y, -2), (hi, y, 12.0), (lo, y, 12.0), BUFF)


def sash(m, w, s, z, width, height, on=None, out=.03, rows=3):
    """A pair of white casements below a divided transom."""
    w.panel(s, z, width, height, WHITE, out)
    split = z+height*.72
    leaf = width/2
    for side in (-1, 1):
        c = s+side*leaf/2
        lit = on is not None and side in on
        paint = warm("a39372") if lit else PANE
        if not m.detail:
            w.panel(c, z+.09, leaf-.13, height-.18, paint, out+.05)
            continue
        across = (leaf-.13)/2
        for k in (-.5, .5):
            w.panel(c+k*across, split+.05, across-.04, height*.28-.13, paint, out+.03)
            tall = (split-.05-z-.09)/rows
            for j in range(rows):
                w.panel(c+k*across, z+.09+j*tall, across-.04, tall-.04, paint, out+.03)


def diamond(w, s, z, r, tint, out):
    w.model.quad(w.pt(s-r, z, out), w.pt(s, z-r, out), w.pt(s+r, z, out), w.pt(s, z+r, out), tint)


def howard(m):
    w = m.wall((E, FRONT), (W, FRONT))
    n = w.length
    side = 3.9
    mid = n/2
    bays = [mid-2.46, mid, mid+2.46]
    ends = [side/2, n-side/2]

    # Broad corner pavilions stand forward of the centre as pairs of piers.
    for e in ends:
        for k in (-1, 1):
            w.box(e+k*1.41, -2, 1.08, .3, 14.65, BUFF, .05, BUFF_LIGHT)
        w.box(e, 10.45, 1.76, .24, 2.2, BUFF, .02, BUFF_LIGHT)
        w.box(e, 7.35, 1.76, .2, .9, BUFF, 0)
        w.box(e, 12.62, 1.5, .3, .15, BUFF_LIGHT, .03)
        w.box(e, 12.75, .72, .32, .17, BUFF_LIGHT, .04)
        medallion(m, w, e)
    # Three bays, separated by slim piers through both upper floors.
    for s in (mid-3.66, mid-1.23, mid+1.23, mid+3.66):
        w.box(s, 4.15, .36, .2, 6.35, BUFF, .02, "77705f")
    corbels(m, w, mid, n-2*side)

    occupied = {(0, 1): (-1, 1), (3, 1): (1,), (2, 2): (-1, 1), (4, 2): (-1,)}
    for i, s in enumerate((ends[0], *bays, ends[1])):
        width = 1.62 if i in (0, 4) else 2.0
        for floor, z, h in ((1, 4.72, 2.6), (2, 8.25, 2.12)):
            sash(m, w, s, z, width, h, occupied.get((i, floor)))
            if m.detail:
                w.box(s, z-.13, width+.1, .22, .13, BUFF_DARK, .03, BUFF_LIGHT)
                w.panel(s, z+h, width+.04, .25, BUFF_LIGHT, .025)

    if m.detail:
        for z in (4.16, 7.82):
            for i in range(5):
                diamond(w, mid-2.9+i*1.45, z, .105, TERRA, .03)
            for e in ends:
                for k in (-1.41, 1.41):
                    diamond(w, e+k, z, .105, TERRA, .23)
        for e in ends:
            for k in (-1.41, 1.41):
                diamond(w, e+k, 11.5, .27, BUFF_DARK, .225)
                diamond(w, e+k, 11.5, .19, "dfbc91", .245)
    portal(m, w, ends[0])
    storefront(m, w, mid)
    # Plain office windows close the ground floor at the right.
    for z, h, paint in ((.25, 1.95, glass("89979a")), (2.55, 1.15, PANE)):
        w.panel(ends[1], z, 1.62, h, WHITE, .03)
        w.panel(ends[1], z+.08, 1.46, h-.16, paint, .07)


def medallion(m, w, s):
    """Radiating brick panel, reduced to a disc and alternating wedges."""
    z, out = 11.5, .16
    if m.detail:
        for i in range(16):
            a, half = tau*i/16, .085 if i % 2 else .13
            r = min(.78/max(abs(cos(a)), .01), .88/max(abs(sin(a)), .01), .98)
            p = [(.34, -half), (r, -half), (r, half), (.34, half)]
            m.quad(*[w.pt(s+u*cos(a)-v*sin(a)*u*1.2, z+u*sin(a)+v*cos(a)*u*1.2, out)
                     for u, v in p], BUFF_LIGHT if i % 2 else BUFF_DARK)
    k = 14 if m.detail else 8
    for r, d, tint in ((.36, .025, BUFF_DARK), (.27, .05, "e0b78f")):
        for i in range(k):
            m.tri(w.pt(s, z, out+d),
                  w.pt(s+r*cos(tau*i/k), z+r*sin(tau*i/k), out+d),
                  w.pt(s+r*cos(tau*(i+1)/k), z+r*sin(tau*(i+1)/k), out+d), tint)


def corbels(m, w, mid, width):
    """The arcaded cornice between the pavilions, topped by header teeth."""
    w.box(mid, 11.72, width, .52, .4, BUFF, .1, BUFF_LIGHT)
    w.box(mid, 12.0, width, .6, .16, BUFF_LIGHT, .12)
    w.panel(mid, 11.3, width-.1, .42, BUFF_DARK, .02)
    count = 14
    for i in range(count):
        s = mid-width/2+width*(i+.5)/count
        if not m.detail:
            if i % 2:
                w.box(s, 11.25, .3, .3, .47, BUFF, .1)
            continue
        w.box(s, 11.36, .27, .32, .36, BUFF, .1)
        w.box(s, 11.18, .17, .2, .2, BUFF_DARK, .06)
        w.box(s, 12.16, .3, .34, .1, BUFF_LIGHT, .1)
        diamond(w, s, 10.88, .09, TERRA if i % 2 else "dfbc91", .03)


def portal(m, w, s):
    """White entrance surround with green insets and a bracketed hood."""
    b = STREET
    for k in (-1, 1):
        w.box(s+k*.93, b-.6, .38, .5, 4.5, WHITE, .2)
        if m.detail:
            w.panel(s+k*.93, b+.8, .19, 1.75, GREEN, .47)
            w.panel(s+k*.93, b+.18, .19, .38, GREEN, .47)
            w.box(s+k*.93, b+3.35, .24, .2, .5, WHITE, .52)
    w.box(s, b+3.88, 2.5, .8, .15, WHITE, .3)
    w.box(s, b+4.03, 2.78, .98, .15, WHITE, .36)
    w.panel(s, b-.3, 1.5, 4.2, GREEN, .05)
    w.panel(s, b+2.75, 1.3, 1.0, warm("a08a63"), .1)
    w.panel(s, b, 1.22, 2.3, STEEL, .1)
    w.panel(s, b+.18, .84, 1.96, PANE, .14)
    m.light(*w.xy(s, 1.1), b+2.3, 3.4, "ffd49b")


def storefront(m, w, mid):
    b = STREET
    w.panel(mid, b+.7, 7.0, 3.62, WHITE, .08)
    for i in range(4):
        w.panel(mid-2.58+i*1.72, 2.62, 1.62, 1.05, PANE, .13)
    w.box(mid, 2.34, 7.1, .36, .2, WHITE, .16)
    for k in (-1, 1):
        w.panel(mid+k*2.38, b+.8, 2.05, 1.98, glass("87969a"), .13)
        w.box(mid+k*1.17, b-.5, .3, .36, 3.4, WHITE, .16)
        if m.detail:
            w.panel(mid+k*1.17, b+.5, .15, 1.6, GREEN, .36)
            w.box(mid+k*1.17, b+2.35, .2, .16, .45, WHITE, .4)
    w.panel(mid, b-.4, 2.04, 3.2, STEEL, .11)
    w.panel(mid, b+2.27, 1.8, .4, warm("a08a63"), .15)
    for k in (-.47, .47):
        w.panel(mid+k, b+.9, .62, 1.2, PANE, .15)
    w.box(mid, 2.5, 2.7, .5, .12, WHITE, .24)


def tehama(m):
    """Plain red brick, five bays and an iron fire escape at the left."""
    w = m.wall((W, REAR), (E, REAR))
    n = w.length
    bays = [1.9+i*(n-3.8)/4 for i in range(5)]
    frame = "c9c2b2"
    occupied = {(1, 0), (3, 1), (0, 2)}
    for i, s in enumerate(bays):
        for floor, z, h in ((0, 1.95, 1.9), (1, 5.05, 2.45), (2, 8.6, 2.05)):
            if i == 2 and floor == 0:
                w.panel(s, LANE-.3, 1.35, 3.35, WHITE, .03)
                w.panel(s, LANE-.3, 1.05, 2.5, GREEN, .07)
                w.panel(s, LANE+2.4, 1.05, .5, PANE, .07)
                continue
            w.panel(s, z, 1.42, h, frame, .03)
            paint = warm("957f59") if (i, floor) in occupied else PANE
            if m.detail:
                for a in range(3):
                    for c in range(2):
                        w.panel(s+(a-1)*.42, z+.09+c*(h-.14)/2, .36, (h-.14)/2-.07, paint, .06)
                w.box(s, z-.12, 1.56, .2, .12, "a59a8a", .04)
            else:
                w.panel(s, z+.09, 1.26, h-.18, paint, .08)
    iron = "c8bda6"
    s, half = bays[0]+.1, 1.35
    for z in (4.75, 8.3):
        w.box(s, z, 2*half, .95, .08, iron, .5)
        if m.detail:
            path = [w.pt(s-half, z+.95, .03), w.pt(s-half, z+.95, .96),
                    w.pt(s+half, z+.95, .96), w.pt(s+half, z+.95, .03)]
            m.rail(path, .03, iron, 4)
            for j in range(10):
                q = s-half+2*half*j/9
                m.beam(w.pt(q, z+.08, .96), w.pt(q, z+.95, .96), .018, iron, 3)
            for k in (-1, 1):
                m.beam(w.pt(s+k*1.1, z-.75, .02), w.pt(s+k*1.1, z, .85), .03, iron, 4)
    if m.detail:
        for d in (.42, .8):
            m.beam(w.pt(s+1.0, 4.83, d), w.pt(s-.8, 8.32, d), .04, iron, 4)
        for j in range(1, 11):
            q, z = s+1.0-1.8*j/11, 4.83+3.49*j/11
            m.beam(w.pt(q, z, .42), w.pt(q, z, .8), .025, iron, 3)
        for d in (-.2, .2):  # Ladder to the roof.
            m.beam(w.pt(s-1.1+d, 8.35, .3), w.pt(s-1.1+d, 13.0, .3), .025, iron, 3)


def deck(y):
    return 11.95-.75*(-y/24.2 if y < 0 else y/25.7)


def rooftop(m):
    # Stair and lift house against the northeast parapet, with two raised lids.
    m.box(-4.8, -17.75, 11.2, 5.4, 5.5, 2.36, "c2bcae", top=ROOF, bottom=False)
    m.box(-3.75, -16.5, 13.56, 1.5, 1.9, 1.25, "b2b4b0", bottom=False)
    m.box(-6.0, -17.35, 13.56, 1.9, 1.8, 1.05, "b2b4b0", bottom=False)
    # Mechanical units, x, y, width, depth and height above the roof.
    units = [(-.25, -21.5, 1.5, 1.9, 1.5), (-1.5, -21.5, .9, 1.8, .85),
             (0, -12, 2, 2, 1.3), (2, 1.8, 2, 1.7, 1.75), (-.25, 1.5, 2.4, 1.3, 1.1),
             (2, 11.4, 2, 1.5, 1.7), (-.25, 11.4, 2.4, 1, 1.0),
             (-4, 13.6, 2.8, 1.2, .95), (-4, 17.0, 2.8, 1.2, .95),
             (-6.25, 16, 1.4, 3.6, 1.4), (-.75, 22.8, 1.5, 1.9, 1.4),
             (-5.5, 6.9, .9, .9, 1.0)]
    for x, y, dx, dy, h in units:
        z = deck(y)
        m.box(x, y, z-.12, dx, dy, h+.12, "9da2a1", bottom=False)
        if m.detail and min(dx, dy) > 1.1:
            m.box(x, y, z+h, dx*.62, dy*.62, .07, "687276", bottom=False)
    # Two low hipped skylights on the centreline.
    for y in (-5.6, 6.75):
        z = deck(y)
        a = [(-1.5, y-1.4), (1.5, y-1.4), (1.5, y+1.4), (-1.5, y+1.4)]
        c = [(-.35, y-.3), (.35, y-.3), (.35, y+.3), (-.35, y+.3)]
        m.sides(a, z-.1, a, z+.38, "a7a9a2")
        m.prism(a, z+.38, z+1.1, glass("647b83"), roof=c)
        if m.detail:
            for p, q in zip(a, c):
                m.beam((*p, z+.39), (*q, z+1.11), .05, WHITE, 4)
    if m.detail:  # Illustrative vents.
        for x, y in ((3.6, -8), (-3.5, -1.5), (4.8, 5), (3.9, 18), (4.5, -18)):
            m.column(x, y, deck(y)-.05, .13, .55, STEEL, 6)
