"""Harold B. Lee Library: two mid-century stack blocks, their link and a glass entrance hall.

Local axes follow the building, 0.75 degrees counterclockwise from true east and north.
Plan limits and roof levels come from the USGS returns listed in source.json.
Window, fin and screen spacing is drawn by eye and marked as an estimate there.
"""
from zlib import crc32

from art import along, brick, clear_glass, glass, glow, lit, metal, rectangle, turf, warm

PLACE = dict(name="Harold B. Lee Library", at=[-111.64924683, 40.24874855], angle=.75,
             group="attraction", view=[0, 4, 4, 17.95, 54, 207], anchor=[0, 9, 17])

BRICK = brick("b18b7a")      # rose brick between the white fins
TAN = brick("c39f7a")        # base, link and top storey
STONE = "e6dfce"             # blank end walls
FIN = "f0ebdf"
ROOF = "bdb9ae"
DARK = glass("34454d")
TEAL = glass("6fa9a8")
FRAME = metal("d3dfdc")
DEEP = -1.7                  # below the falling ground on the south side


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def occupied(face, floor, bay):
    """A fixed scatter of reading rooms in use, the same at both scales."""
    return crc32(f"room {face}/{floor}/{bay}".encode()) % 100 < 27


def strips(m, a, b, z, top, count, face, rows=(5.75, 10.0), skip=()):
    """Brick panels between white fins, with a window in every second panel."""
    w = m.wall(a, b)
    step = w.length/count
    for i in range(count):
        if i in skip:
            continue
        s = (i+.5)*step
        for floor, low in enumerate(rows):
            on = occupied(face, floor, i)
            w.panel(s, low, step*.44, 1.75, warm("6d716a") if on else DARK, .05)
            if m.detail:
                w.panel(s, low-.24, step*.46, .2, FIN, .07)
                w.panel(s, low+1.75, step*.46, .12, FIN, .07)
    half = step/2
    for i in range(2*count+1):
        s = min(max(i*half+half/2, .12), w.length-.12) if i < 2*count else .12
        if m.detail:
            fin(m, w, s, z, top)
        elif i % 2 == 0:
            w.panel(s, z, .22, top-z, FIN, .1)
    w.panel(w.length/2, z, w.length, .3, FIN, .24)
    w.panel(w.length/2, top-.34, w.length, .34, FIN, .24)


def fin(m, w, s, z, top, wide=.17, out=.23):
    """Three visible faces of a slender upright."""
    a, b = s-wide/2, s+wide/2
    m.quad(w.pt(a, z, out), w.pt(b, z, out), w.pt(b, top, out), w.pt(a, top, out), FIN)
    m.quad(w.pt(a, z, 0), w.pt(a, z, out), w.pt(a, top, out), w.pt(a, top, 0), FIN)
    m.quad(w.pt(b, z, out), w.pt(b, z, 0), w.pt(b, top, 0), w.pt(b, top, out), FIN)


def lattice(m, w, s, z, width, height, columns, rows, out):
    """A plain pierced block screen. Its staggered bars are an original pattern."""
    cw, rh = width/columns, height/rows
    if not m.detail:
        for i in range(columns+1):
            w.panel(s-width/2+i*cw, z, cw*.36, height, FIN, out)
        for j in range(0, rows+1, 2):
            w.panel(s, z+j*rh-.08, width, .2, FIN, out+.02)
        return
    for i in range(columns+1):
        w.panel(s-width/2+i*cw, z, .15, height, FIN, out)
    for j in range(rows+1):
        w.panel(s, z+j*rh-.07, width, .15, FIN, out+.01)
    for i in range(columns):
        for j in range(rows):
            x, y = s-width/2+(i+.5)*cw, z+(j+.5)*rh
            if (i+j) % 2:
                w.panel(x, y-rh/2, .13, rh, FIN, out+.02)
            else:
                w.panel(x, y-.065, cw, .13, FIN, out+.02)


def stair_bay(m, w, s, z, top, face):
    """Dark stair glazing behind a pierced screen, over a small white doorway."""
    width = 8.0
    w.panel(s, .1, width, top-.1, DARK, .06)
    w.panel(s, top-1.35, width, 1.35, TAN, .09)
    lattice(m, w, s, 3.5, 4.0, top-3.5, 5, 13, .42)
    for t in (-width/2, width/2):
        w.panel(s+t, .1, .26, top-.1, FIN, .16)
    w.box(s, 2.95, width+.7, 1.7, .34, FIN, .85)
    for t in (-2.1, 2.1):
        w.box(s+t, 0, .32, 1.5, 2.95, FIN, .75)
    w.panel(s, .12, 1.65, 2.35, warm("e9cf9f"), .1)
    if m.detail:
        for j in range(1, 4):
            for t in (-3, 3):
                w.panel(s+t, 3.3+j*2.15, 1.8, .12, FIN, .11)
        w.panel(s, .12, .09, 2.35, metal("5c6668"), .13)
    m.light(*w.xy(s, 2.6), 2.5, 5, "ffdca4")


def end_wall(m, a, b, z, top, face):
    """Blank stone slabs with faint joints and one stair bay."""
    w = m.wall(a, b)
    if m.detail:
        for t in range(1, 12):
            s = w.length*t/12
            if abs(s-w.length/2) > 4.3:
                w.panel(s, z, .05, top-z, "cbc3b1", .03)
        for k in (1, 2):
            for s, l in ((w.length/4-2.05, w.length/2-4.1), (w.length*.75+2.05, w.length/2-4.1)):
                w.panel(s, z+(top-z)*k/3, l, .05, "cbc3b1", .032)
    stair_bay(m, w, w.length/2, z, top, face)


def undercroft(m, plan, top, glazed, bays):
    """The ground storey sits back under the cladding."""
    m.prism(plan, DEEP, top, TAN, cap=False)
    for i, w in enumerate(m.walls(plan)):
        if i not in glazed:
            continue
        step = w.length/bays
        for k in range(bays):
            on = (k*5+i*3) % 7 in (1, 4)
            w.panel((k+.5)*step, .55, step*.86, 2.65, DARK, .05)
            if on:
                w.panel((k+.285)*step, 1.0, step*.18, 1.7, warm("6d716a"), .07)
            if m.detail:
                for t in (-.215, 0, .215):
                    w.panel((k+.5+t)*step, .55, .08, 2.65, FRAME, .08)


def north_block(m):
    x0, y0, x1, y1 = -43.75, -17.2, 44.45, 27.35
    z, top = 3.75, 13.06
    undercroft(m, rect(x0+.7, y0+2.2, x1-.7, y1-2.2), z, (0, 2), 13)
    body = rect(x0, y0, x1, y1)
    m.quad(
        *[(*p, z) for p in body[::-1]], "c9c2b3")
    # Each elevation owns its cladding: brick to north and south, stone to east and west.
    for i, w in enumerate(m.walls(body)):
        w.panel(w.length/2, z, w.length, top-z, STONE if i % 2 else BRICK, 0)
    m.cap(body, top, ROOF)
    strips(m, (x1, y1), (x0, y1), z, top, 32, 0)
    # The link meets the middle of the courtyard elevation.
    link = [i for i in range(32) if -13 < x0+(i+.5)*88.2/32 < 17]
    strips(m, (x0, y0), (x1, y0), z, top, 32, 1, skip=link)
    end_wall(m, (x0, y1), (x0, y0), z, top, 2)
    end_wall(m, (x1, y0), (x1, y1), z, top, 3)
    # Slender columns carry the overhang on both long sides.
    for k in range(14):
        x = x0+.5+(x1-x0-1)*k/13
        for y in (y0+.55, y1-.55):
            if y < 0 and -12 < x < 16 or y > 0 and -14 < x < 15:
                continue
            m.box(x, y, DEEP, .46, .46, z-DEEP, FIN, top=False, bottom=False)
    roof_plant(m, top)


def roof_plant(m, top):
    """An open screened well. The strip beside its south wall is roofed."""
    x0, y0, x1, y1 = -19.8, .9, 18.65, 17.1
    high, deck = 16.15, 5.2
    ring = rect(x0, y0, x1, y1)
    m.sides(ring, top, ring, high, STONE)
    roofed = [(x0, y0), (x1, y0), (x1, 9.75), (9.3, 9.75), (9.3, deck), (x0, deck)]
    m.cap(roofed, high, "d6d1c4")
    t = .35
    inner = [(x0+t, deck), (9.3, deck), (9.3, 9.75), (x1-t, 9.75), (x1-t, y1-t), (x0+t, y1-t)]
    m.sides(inner[::-1], top, inner[::-1], high, "d5cebf")
    for box in (rect(x0, y1-t, x1, y1), rect(x0, deck, x0+t, y1-t), rect(x1-t, 9.75, x1, y1-t)):
        m.cap(box, high, FIN)
    m.cap(inner, top+.04, "d9d7d0")
    walls = m.walls(ring)
    for w, s, width in ((walls[2], walls[2].length*.76, 8), (walls[3], walls[3].length*.77, 5.4)):
        w.panel(s, top+.35, width, 2.4, "5c615e", .04)
        lattice(m, w, s, top+.35, width, 2.4, 9 if width > 6 else 6, 4, .1)
    for x in (-2.3, 3.0):
        m.box(x, 11.35, top+.04, 3.9, 6.6, 4.35, metal("8d9693"), top=metal("697271"), bottom=False)
        for y in (9.7, 13.0):
            m.column(x, y, top+4.39, 1.25, .3, metal("3f4948"), 12 if m.detail else 6)


def link(m):
    """The low waist between the blocks and the two stair towers beside it."""
    x0, x1, y0, y1 = -11.25, 15.2, -36.75, -17.2
    top = 16.8
    m.prism([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], DEEP, top, TAN, cap=False)
    # The upper end is visible above the lower north roof.
    m.cap(rect(x0, y0, x1, y1), top, ROOF)
    for face, a, b in ((4, (x0, y1), (x0, -31.25)), (5, (x1, -31.25), (x1, y1))):
        w = m.wall(a, b)
        w.panel(w.length/2, 3.75, w.length, 9.3, BRICK, .04)
        for k in range(5):
            s = (k+.5)*w.length/5
            for floor, z in enumerate((5.75, 10.0)):
                w.panel(s, z, 1.2, 1.75, warm("6d716a") if occupied(face, floor, k) else DARK, .08)
            w.panel(s, 13.75, 1.25, 1.0, DARK, .06)
            if m.detail:
                fin(m, w, (k+.03)*w.length/5+.1, 3.75, 13.05)
        w.panel(w.length/2, 13.0, w.length, .22, FIN, .1)
        w.panel(w.length/2, 15.35, w.length, 1.46, FIN, .1)
    w = m.wall((x1, y1), (x0, y1))
    w.panel(w.length/2, 15.35, w.length, 1.46, FIN, .08)
    for a, b in ((-11.8, -5.2), (9.1, 15.8)):
        shaft = rect(a, -40.35, b, -31.25)
        m.sides(shaft, DEEP, shaft, 18.95, TAN)
        crown = rect(a-.1, -40.45, b+.1, -31.15)
        m.prism(crown, 18.95, 20.38, FIN, ROOF, bottom=True)


def south_block(m):
    x0, y0, x1, y1 = -36.35, -77.2, 38.1, -36.7
    z, top = 3.75, 12.7
    undercroft(m, rect(x0+.7, y0+3.1, x1-.7, y1-.7), z, (0, 2), 11)
    body = rect(x0, y0, x1, y1)
    m.quad(*[(*p, z) for p in body[::-1]], "c9c2b3")
    for i, w in enumerate(m.walls(body)):
        w.panel(w.length/2, z, w.length, top-z, STONE if i % 2 else BRICK, 0)
    m.cap(body, top, "c9c4b8")
    strips(m, (x0, y0), (x1, y0), z, top, 27, 6)
    skip = [i for i in range(27) if -13.5 < x1-(i+.5)*74.45/27 < 17.5]
    strips(m, (x1, y1), (x0, y1), z, top, 27, 7, skip=skip)
    end_wall(m, (x0, y1), (x0, y0), z, top, 8)
    end_wall(m, (x1, y0), (x1, y1), z, top, 9)
    for k in range(12):
        m.box(x0+.6+(x1-x0-1.2)*k/11, y0+.6, DEEP, .5, .5, z-DEEP, FIN, top=False, bottom=False)
    # The sixth level is set back behind a roof terrace on three sides.
    attic = rect(-31.85, -74.35, 33.55, -36.75)
    m.sides(attic, top, attic, 16.8, TAN)
    m.cap(attic, 16.8, ROOF)
    for i, w in enumerate(m.walls(attic)):
        if i == 2:
            # Leave the fascia open where the link roof joins.
            for a, b in ((0, 33.55-15.2), (33.55+11.25, w.length)):
                w.panel((a+b)/2, 15.4, b-a, 1.4, FIN, .1)
        else:
            w.panel(w.length/2, 15.4, w.length, 1.4, FIN, .1)
        if i == 0:
            for k in range(9):
                s = (k+.5)*w.length/9
                n = 3
                for j in range(n):
                    on = (k*3+j*5) % 11 in (2, 5, 9)
                    w.panel(s+(j-1)*2.05, 13.2, 1.95, 2.0, warm("6d716a") if on else DARK, .05)
        elif i in (1, 3):
            for j in range(5):
                w.panel(w.length*(.2 if i == 1 else .8)+(j-2)*1.75, 13.7, 1.62, 1.35,
                        warm("6d716a") if j == 1 else DARK, .05)


def entrance_hall(m):
    """The glass hall over the 1990s underground levels. Its interior glow is a real feature."""
    x0, y0, x1, y1 = -14.05, 39.9, 14.45, 68.1
    eave, apex = 6.0, 9.85
    cx, cy = (x0+x1)/2, (y0+y1)/2
    ring = rect(x0, y0, x1, y1)
    m.prism(ring, -.3, .18, "cfcabd", glow("9dbf9c"))
    # Clear walls let the pale columns and hanging lamps read from outside.
    for i, w in enumerate(m.walls(ring)):
        w.panel(w.length/2, .18, w.length, eave-.18, clear_glass("2f978b"), 0)
        w.panel(w.length/2, 3.85, w.length, .16, FRAME, .07)
        w.panel(w.length/2, eave-.22, w.length, .3, FRAME, .1)
        n = 20 if m.detail else 10
        for k in range(n+1):
            s = .07+(w.length-.14)*k/n
            w.panel(s, .18, .11 if m.detail else .16, eave-.18, FRAME, .09)
    for a, b in zip(ring, ring[1:]+ring[:1]):
        m.tri((*a, eave), (*b, eave), (cx, cy, apex), TEAL)
        if m.detail:
            # Ribs run up the slope from equal divisions of the eave.
            for k in range(1, 14):
                t = k/14
                p = along(a, b, t)
                r = 1-abs(2*t-1)
                mid = along(a, b, .5)
                q = (p[0]+(cx-mid[0])*r, p[1]+(cy-mid[1])*r)
                m.beam((*p, eave+.04), (*q, eave+(apex-eave)*r+.04), .055, FRAME, 3)
        m.beam((*a, eave+.04), (cx, cy, apex+.04), .1, FRAME, 4)
    for x in (-8.2, 8.6):
        for y in (45.8, 54, 62.2):
            m.column(x, y, .18, .52, 5.9, glow("c3d6bd"), 12 if m.detail else 6, cap=False)
    # Slim suspended lamps, instead of glowing glass.
    for y in ((44, 48, 52, 56, 60, 64) if m.detail else (46, 54, 62)):
        for x in (-4.6, 5):
            m.box(x, y, 4.7, 6.4, .2 if m.detail else .3, .12, lit("e9f3d5"))
    m.box(.3, 46.5, .18, 9, 1.4, 1.1, "b28a5d", bottom=False)
    for x in (-8, .2, 8.4):
        for y in (46, 54, 62):
            m.light(x, y, 1.0, 8, "93bf86")
    # Flat-roofed throat back to the old north front, with a raised clerestory.
    throat = rect(-13.45, 27.35, 14.35, y0)
    m.prism(throat, -.3, 5.04, TAN, "a9aca6")
    for i in (1, 3):
        w = m.walls(throat)[i]
        for k in range(5):
            w.panel((k+.5)*w.length/5, .6, w.length/5-.2, 3.5, warm("dfe5bd") if k == 2 else DARK, .05)
        w.panel(w.length/2, 4.55, w.length, .5, FIN, .08)
    m.box(.3, 34.9, 5.04, 10.9, 4.3, 3.25, TEAL, top="d9dcd6", bottom=False)
    # East and west doors sit in flat white portals.
    for x, side in ((-16.8, 3), (17.1, 1)):
        plan = rect(x-2.72, 49.6, x+2.72, 58.45)
        m.prism(plan, 3.4, 3.92, FIN, bottom=True)
        for y in (49.8, 58.25):
            m.box(x, y, 0, 5.44, .36, 3.4, FIN, top=False, bottom=False)
        inner = m.wall((x+1.2, 50), (x+1.2, 58)) if side == 1 else m.wall((x-1.2, 58), (x-1.2, 50))
        inner.panel(4, .1, 8, 3.3, clear_glass("2f978b"), 0)
        for k in range(7):
            inner.panel(.05+k*7.9/6, .1, .12, 3.3, FRAME, .05)
        inner.panel(4, 2.5, 8, .12, FRAME, .06)
        m.box(x, 54, 3.24, 3.4, .25, .1, lit("f2f2d6"))
        m.light(x+(3 if side == 1 else -3), 54, 1.6, 6, "e0efc6")


def terraces(m):
    """Raised lawns, courtyard shelters and the skylights over the buried reading rooms."""
    for x0, x1 in ((-51.5, -15.8), (15.3, 51.9)):
        ring = rect(x0, 31.0, x1, 39.8)
        m.prism(ring, -.4, .72, "cbc4b5")
        m.cap(rect(x0+.4, 31.4, x1-.4, 39.4), .76, turf("6f9152"))
    # Low courtyard roofs recorded by the survey. Their open sides are simplified.
    for ring, top in ((rect(15.65, -20.4, 44.3, -17.25), 4.6), (rect(15.85, -36.65, 30.4, -31.4), 3.35)):
        m.prism(ring, top-.45, top, FIN, ROOF, bottom=True)
        inner = rect(ring[0][0]+.3, ring[0][1]+.7, ring[1][0]-.3, ring[2][1])
        m.sides(inner, -.3, inner, top-.45, TAN)
        if m.detail:
            w = m.walls(inner)[0 if top > 4 else 2]
            w.row(6, .7, 2.0, 1.6, DARK, .8)
    m.box(46.4, 19, -.3, 3.4, 12.6, 3.1, STONE, top=ROOF, bottom=False)
    for y in (81.5, 100.1, 118.3, 137):
        base = .55 if y < 110 else .95
        curb = rectangle(.3, y, 7.7, 7.7)
        m.prism(curb, -.3, base, "aaa99f", cap=False)
        for a, b in zip(curb, curb[1:]+curb[:1]):
            m.tri((*a, base), (*b, base), (.3, y, base+1.15), glass("8fc1cc"))
            m.beam((*a, base), (.3, y, base+1.15), .1, FRAME, 3)
            if m.detail:
                for t in (.25, .5, .75):
                    p = along(a, b, t)
                    r = 1-abs(2*t-1)
                    mid = along(a, b, .5)
                    m.beam((*p, base+.02), (p[0]+(.3-mid[0])*r, p[1]+(y-mid[1])*r, base+1.15*r+.02),
                           .05, FRAME, 3)
    # Crown positions and heights from the same survey. Species are illustrative.
    for x, y, h, kind in (
            (-51, 22.3, 14.6, "spruce"), (-50.1, 9.7, 15.3, "oak"), (-50.6, -7.5, 14.4, "oak"),
            (-43.6, -63.8, 11.5, "oak"), (-44.6, -46.9, 8.2, "spruce"), (-43.8, -33.8, 6.3, "oak"),
            (51.7, 4.9, 9.6, "oak"), (50.9, -5.9, 8.6, "oak"), (51.8, -17.6, 6.9, "oak"),
            (30.2, 35.2, 9.2, "oak"), (39.2, 35.5, 8.6, "oak"), (48.3, 35.4, 7.1, "oak"),
            (-31, 36.4, 5.7, "oak"), (-38.8, 63, 4.7, "oak"), (19.1, 63.3, 4.5, "oak"),
            (39.9, 62.6, 4.6, "oak"), (-15.8, -86.1, 11.5, "oak"), (8.3, -84.1, 11.8, "oak"),
            (27.7, -84.1, 12.6, "oak")):
        m.tree(x, y, .7 if 31 < y < 40 else 0 if y > -80 else -.6, h, kind)


def build(m):
    north_block(m)
    link(m)
    south_block(m)
    entrance_hall(m)
    terraces(m)
