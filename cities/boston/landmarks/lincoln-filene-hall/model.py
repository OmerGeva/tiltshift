"""Lincoln Filene Hall, Tufts University. A 1963 brick pier pavilion.

The roof outline, link and vents are fitted to USGS lidar. The long axis is
local Y and the entrance link leaves the northwest side. Bay spacing, floor
levels, windows and steps are drawn by eye from factual references.
"""
from art import brick, ashlar, glass, metal, warm, pavement

PLACE = dict(name="Lincoln Filene Hall", at=[-71.11783882, 42.40721913],
             angle=-25.1, group="building", view=[-3, -1, 4.2, 19.75, 57, 60],
             detail=70, anchor=[0, 0, 10.6], replace=[],
             # Trunks inside the walls, link and steps only.
             clear=[[0, 0, 15.6, 28.4], [-10.7, 4.2, 6, 5.8], [-10.7, -.6, 4.4, 4.2]])

BRICK = brick("a4614a")
STONE = ashlar("cdc4b3")
BEAM = "d6cebd"
PANEL = "e4decf"
FASCIA = "d9d4c7"
ROOF = "6d6a60"
DARK = glass("3b5058")
ROOM = warm("f0c98c")
FRAME = metal("4a4c4a")
WHITE = "eeeee8"

# Metres above the map ground at the origin. The site falls about 5 m.
BASE, FIRST, SECOND, SOFFIT, TOP = -3.7, 2.3, 5.68, 8.8, 9.35
RX, RY = 7.725, 14.125      # roof half dimensions, lidar
WX, WY = 6.4, 12.8          # recessed wall
LINK = (-13.7, -WX, 1.4, 7.0)
LINK_TOP = TOP - .6         # lidar step between roofs


def occupied(side, floor, bay):
    return (side*7 + floor*5 + bay*3 + bay*bay) % 9 < 2


def facade(m, side, a, b, bays, first, pitch, skip=()):
    """One elevation. Piers alternate with tall panes and pale wall panels."""
    w = m.wall(a, b)
    for i in range(bays+1):
        s = first + i*pitch
        if any(lo < s < hi for lo, hi in skip):
            continue
        w.box(s, FIRST-.02, .36, .9, SOFFIT-FIRST+.02, BRICK, .45, top=False)
        w.box(s, BASE, .5, .5, FIRST-.38-BASE, STONE, .25, top=False)
    for i in range(bays):
        s = first + (i+.5)*pitch
        if any(lo < s < hi for lo, hi in skip):
            continue
        tint = ROOM if occupied(side, 0, i) else DARK
        # Centre pane downstairs, panes beside the piers upstairs.
        w.panel(s, FIRST+.28, 1.32, SECOND-FIRST-.7, tint, .06)
        for j in (-1, 1):
            tint = ROOM if occupied(side, 1, i) else DARK
            w.panel(s+j*.92, SECOND+.1, .78, SOFFIT-SECOND-.1, tint, .06)
        if m.detail:
            w.box(s, FIRST+1.12, 1.32, .09, .08, FRAME, .09)
            for j in (-1, 1):
                w.box(s+j*.69, FIRST+.28, .07, .12, SECOND-FIRST-.7, FRAME, .08, top=False)
                w.box(s+j*.5, SECOND+.1, .07, .12, SOFFIT-SECOND-.1, FRAME, .08, top=False)
                w.box(s+j*.92, SECOND+1.9, .78, .09, .07, FRAME, .09)
            # The upper rail spans from pier to pier.
            w.box(s, SECOND+.88, pitch-.36, .15, .17, BEAM, .68)


def ring(m, z, h, out, tint):
    m.box(0, 0, z, 2*(WX+out), 2*(WY+out), h, tint)


def link(m):
    x0, x1, y0, y1 = LINK
    x, y, w, d = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
    m.box(x, y, -2.4, w, d, FIRST+2.4, STONE, bottom=False)
    m.box(x+.15, y, FIRST, w-.3, d-.7, LINK_TOP-.4-FIRST, DARK, top=False, bottom=False)
    m.box(x, y, LINK_TOP-.4, w, d, .4, FASCIA, top=ROOF)
    m.box(x+.15, y, SECOND-.32, w-.3, d-.3, .32, BEAM)
    # Closed party wall where the link meets Braker Hall.
    m.box(x0+.15, y, FIRST, .3, d-.1, LINK_TOP-.4-FIRST, BRICK, top=False, bottom=False)
    for face, a, b in ((0, (x0, y0+.35), (-RX+.35, y0+.35)),
                       (1, (-RX+.35, y1-.35), (x0, y1-.35))):
        wall = m.wall(a, b)
        n = 4
        step = (wall.length-.3)/n
        for i in range(n):
            s = .3*(1-face) + (i+.5)*step
            if i == 2-face:
                wall.panel(s, SECOND+.12, step-.16, LINK_TOP-.52-SECOND, ROOM, .04)
            if face == 0 and i in (1, 2):
                wall.panel(s, FIRST+.02, step-.14, 2.3, ROOM if i == 1 else glass("26343a"), .05)
        if m.detail:
            for i in range(n+1):
                s = .3*(1-face) + i*step
                wall.box(s, FIRST, .09, .14, LINK_TOP-.4-FIRST, FRAME, .06, top=False)
            wall.box(wall.length/2, FIRST+2.34, wall.length, .12, .1, FRAME, .07)
            if face == 0:
                for i in (1, 2):
                    s = .3 + (i+.5)*step
                    wall.box(s + (.32 if i == 1 else -.32), FIRST+.95, .05, .09, .5, WHITE, .14)
    # Broad steps to the southwest entrance.
    cx, n = -10.7, 7
    if m.detail:
        for i in range(n):
            m.box(cx, y0-.6-i*.17, -.4, 4, 1.2+i*.34, FIRST+.24-i*.19, STONE, bottom=False)
        for s in (-1, 1):
            m.box(cx+s*2.12, y0-1.2, -.4, .24, 2.4, FIRST+.55, STONE, bottom=False)
    else:
        m.box(cx, y0-.6, -.4, 4, 1.2, FIRST+.24, STONE, bottom=False)
        m.box(cx, y0-1.7, -.4, 4, 1, 1.8, STONE, bottom=False)


def build(m):
    # Entrance walk down to Upper Campus Road. Length and width are estimates.
    with m.drape():
        m.cap([(-12.7, -17.9), (-8.7, -19.3), (-8.7, -.9), (-12.7, -.9)], .16, pavement("d9ccb5"))
    m.box(0, 0, BASE, 2*WX, 2*WY, FIRST-.38-BASE, STONE, top=False, bottom=False)
    m.box(0, 0, FIRST, 2*WX, 2*WY, SOFFIT-FIRST, PANEL, top=False, bottom=False)
    ring(m, FIRST-.38, .38, .72, BEAM)
    ring(m, SECOND-.34, .34, .72, BEAM)
    # Thin overhanging roof with a pale metal edge and a dark membrane.
    m.box(0, 0, SOFFIT, 2*RX, 2*RY, TOP-SOFFIT-.1, FASCIA, top=ROOF)
    for x, y, w, d in ((0, -RY+.14, 2*RX, .28), (0, RY-.14, 2*RX, .28),
                       (-RX+.14, 0, .28, 2*RY-.56), (RX-.14, 0, .28, 2*RY-.56)):
        m.box(x, y, TOP-.1, w, d, .1, FASCIA, bottom=False)

    short, long = 2.95, 3.075
    facade(m, 0, (-WX, -WY), (WX, -WY), 4, .5, short)
    facade(m, 1, (WX, -WY), (WX, WY), 8, .5, long)
    facade(m, 2, (WX, WY), (-WX, WY), 4, .5, short)
    # Distance along the northwest wall runs from +Y to -Y.
    facade(m, 3, (-WX, WY), (-WX, -WY), 8, .5, long, skip=((WY-7.2, WY-1.2),))
    link(m)

    # Four roof vents recovered from the lidar returns.
    for x, y, r, h in ((-.07, 1.07, .45, 1.0), (3.73, -3.6, .45, 1.0),
                       (2.45, -3.5, .25, .45), (5.13, -3.5, .25, .45)):
        n = 12 if m.detail else 6
        m.column(x, y, TOP-.1, r*.7, h*.6+.1, WHITE, n, cap=False)
        m.lathe(x, y, [(r*.7, TOP+h*.6), (r, TOP+h*.6), (r*.9, TOP+h*.85), (0, TOP+h)], WHITE, n)
