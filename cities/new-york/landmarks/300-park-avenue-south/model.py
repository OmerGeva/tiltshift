"""The Mills & Gibb Building: tan brick over a limestone arcade, below a
deep copper cornice. The roof terrace wraps a sunken court of skylights."""
from math import cos, sin, pi
import numpy as np
import mapbox_earcut as earcut
from art import (ashlar, brick, glass, window, metal, lit, leaf, turf, pavers,
                 standing_seam, rectangle)

PLACE = dict(name="300 Park Avenue South", at=[-73.9870098, 40.7398596],
             angle=-29.15, group="building", detail=60,
             view=[0, 0, 31, 18.3, 56, -22], anchor=[0, 0, 69],
             replace=[[-.6, .7, 10, 10]])

# Surveyed outline, counterclockwise from the west end of 22nd Street.
SW, SE, NE = (-15.92, -16.04), (14.7, -15.95), (14.6, 18.2)
RING = [SW, SE, NE, (-3.3, 18.15), (-3.3, 12.35), (-15.95, 12.3)]
ROOF = 63.2

LIME = ashlar("dccdb0")
TERRA = "e6dac0"
RELIEF = "c8b796"
BRICK = brick("b59b74")
BAND = "c6ad8b"
REAR = brick("94806f")
GRANITE = "8f6f64"
IRON = metal("3b3330")
COPPER = standing_seam("769c8b")
DEEP = metal("39564e")
DARK = ("33424f", "3b4b58", "2d3b48", "44545f")
BULKHEAD = brick("7c7977")


def outline(s, z, w, h, arched=False, n=8):
    if not arched:
        return [(s-w/2, z), (s+w/2, z), (s+w/2, z+h), (s-w/2, z+h)]
    r = w/2
    return [(s-r, z), (s+r, z)] + [
        (s+r*cos(pi*i/n), z+h-r+r*sin(pi*i/n)) for i in range(n+1)]


def face(wall, ring, tint, out=0., holes=()):
    """An elevation with real openings, triangulated in the wall plane."""
    pts = ring + [p for h in holes for p in h]
    ends = np.cumsum([len(ring)]+[len(h) for h in holes], dtype=np.uint32)
    cells = earcut.triangulate_float64(np.array(pts, dtype=np.float64), ends)
    for cell in cells.reshape(-1, 3):
        wall.model.tri(*(wall.pt(*pts[i], out) for i in cell), tint)


def reveal(wall, ring, front, back, tint):
    for a, b in zip(ring, ring[1:]+ring[:1]):
        wall.model.quad(wall.pt(*b, back), wall.pt(*a, back),
                        wall.pt(*a, front), wall.pt(*b, front), tint)


def pane(side, floor, i):
    """Same scattered tenants at both detail levels."""
    key = (floor*61 + i*37 + side*89 + floor*i*7 + i*i*5) % 97
    if key < 14:
        return window(("8b8172", "7d7c78", "94846b")[key % 3])
    return glass(DARK[key % 4])


def sash(m, wall, ring, tint, front, trim, back=-.32):
    if not m.detail:
        face(wall, ring, tint, .07)
        return
    reveal(wall, ring, front, back, trim)
    face(wall, ring, tint, back)
    lo, hi = ring[0], ring[1]
    top = max(z for _, z in ring)
    wall.panel((lo[0]+hi[0])/2, lo[1]+(top-lo[1])*.48, hi[0]-lo[0], .09,
               IRON, back+.04)


def arcade_bay(m, wall, s, side, i, entrance):
    """Two-storey arch with shopfront, relief panel and upper window."""
    w, top, back = 3.5, 10.2, -.55 if m.detail else .05
    ring = outline(s, 0, w, top, True, 10 if m.detail else 7)
    if m.detail:
        reveal(wall, ring, 0, back, LIME)
    face(wall, ring, IRON, back)
    busy = (side*3+i) % 4 != 2
    shop = window("8f8168") if busy else glass("35434d")
    if entrance:
        shop = window("a38b67")
    p = back+.04
    wall.panel(s, .45, w-.3, 2.6, shop, p)
    if m.detail:
        for j in (-1, 0, 1):
            wall.panel(s+j*1.09, 3.95, (.72, 1.2, .72)[j+1], 1.65,
                       glass("8fa39c"), p)
            wall.panel(s+j*1.09, 5.95, (.72, 1.2, .72)[j+1], .72, TERRA, p)
        for z in (4.5, 5.05):
            wall.panel(s, z, w-.3, .05, IRON, p+.03)
        for x in (-.55, .55):
            wall.box(s+x, .1, .13, .16, 9.3, IRON, back+.06)
        wall.box(s, 3.15, w-.04, .3, .7, IRON, back+.12)
        wall.box(s, 6.8, w-.04, .3, .2, IRON, back+.12)
    else:
        wall.panel(s, 3.95, w-.3, 1.65, glass("8fa39c"), p)
        wall.panel(s, 5.95, w-.3, .72, TERRA, p)
    up = window("8a7c66") if (i*5+side*3) % 7 in (1, 4) else glass("394a57")
    face(wall, outline(s, 7.05, w-.3, top-7.2, True, 10 if m.detail else 7), up, p)
    if m.detail:
        wall.panel(s, 8.45, w-.3, .1, IRON, p+.03)
        # Plain cartouche in place of the carved shield above each arch.
        shield = [(s-.3, 10.35), (s, 10.1), (s+.3, 10.35), (s+.42, 11),
                  (s+.33, 11.55), (s-.33, 11.55), (s-.42, 11)]
        face(wall, shield, TERRA, .22)
        reveal(wall, shield[::-1], .22, 0, TERRA)
        r = w/2
        for j in range(10):
            a, b = pi*j/10, pi*(j+1)/10
            q = [(s+k*cos(t), top-r+k*sin(t)) for k, t in
                 ((r, a), (r+.27, a), (r+.27, b), (r, b))]
            face(wall, q, TERRA, .06)
    if entrance:
        wall.box(s, 3.2, 4.5, 1.9, .38, metal("23272c"), .95)
        wall.panel(s, 3.22, 4.2, .1, lit("ffdca6"), 1.93)
        if m.detail:
            for x in (-1.95, 1.95):
                m.beam(wall.pt(s+x, 3.55, 1.75), wall.pt(s+x*.95, 5.9, .05),
                       .035, IRON, 4)


def street(m, wall, bays, side):
    L = wall.length
    edge = .75
    pitch = (L-2*edge)/bays
    centres = [edge+pitch*(i+.5) for i in range(bays)]
    piers = [edge+pitch*i for i in range(1, bays)]
    pair = (-.98, .98)

    # Limestone arcade and the plain third floor.
    holes = [outline(s, 0, 3.5, 10.2, True, 10) for s in centres]
    third = [outline(s+x, 12.15, 1.4, 2.5) for s in centres for x in pair]
    if m.detail:
        # The arches meet the pavement, so they belong to the outer contour.
        contour = [(0, 0)]
        for h in holes:
            contour += [h[0], *h[:1:-1], h[1]]
        face(wall, contour+[(L, 0), (L, 15.2), (0, 15.2)], LIME, 0, third)
    else:
        face(wall, outline(L/2, 0, L, 15.2), LIME)
    for i, s in enumerate(centres):
        arcade_bay(m, wall, s, side, i, side == 0 and i == 0)
    for i, h in enumerate(third):
        sash(m, wall, h, pane(side, 3, i), 0, LIME)
    if m.detail:
        ends = [0]+[x for s in centres for x in (s-2.05, s+2.05)]+[L]
        for a, b in zip(ends[::2], ends[1::2]):
            wall.box((a+b)/2, 0, b-a, .22, .85, GRANITE, .05)
        for s in centres:
            wall.box(s, 11.93, 3.8, .3, .22, TERRA, .1)
    # Strong base cornice.
    wall.box(L/2, 15.2, L+.5, .9, .26, TERRA, 0)
    wall.box(L/2, 15.46, L+.8, 1.25, .2, BAND, 0)

    # Brick field, one continuous wall with recessed windows.
    rows = [(20.35+j*3.79, 2.35, 5+j) for j in range(7)] + [(47.3, 1.85, 12)]
    # Stone surrounds lap over these slightly smaller brick openings.
    fourth = [outline(s, 16.05, 3.45, 3) for s in centres]
    crown = [outline(s, 51, 3.6, 7.3, True, 8) for s in centres]
    field = [outline(s+x, z, 1.33, h) for z, h, _ in rows
             for s in centres for x in pair]
    whole = outline(L/2, 15.66, L, ROOF-15.66)
    face(wall, whole, BRICK, 0, fourth+crown+field if m.detail else ())
    for k, h in enumerate(field):
        floor, i = divmod(k, bays*2)
        sash(m, wall, h, pane(side, floor+5, i), 0, BRICK)
    for z, h, floor in rows:
        wall.panel(L/2, z-.24, L, .2, BAND, .05 if m.detail else .09)
        if m.detail:
            for s in centres:
                for x, w in ((-1.88, .46), (0, .63), (1.88, .46)):
                    wall.panel(s+x, z+h-.38, w, .5, TERRA, .045)

    # Paired round windows and pale tablets on the fourth floor.
    for i, s in enumerate(centres):
        heads = [outline(s+x, 16.25, 1.3, 2.5, True, 6 if m.detail else 5)
                 for x in pair]
        face(wall, outline(s, 15.9, 3.75, 3.3), TERRA, .05, heads if m.detail else ())
        for j, h in enumerate(heads):
            if m.detail:
                sash(m, wall, h, pane(side, 4, i*2+j), .05, TERRA)
            else:
                face(wall, h, pane(side, 4, i*2+j), .11)
    for s in piers:
        wall.panel(s, 16.5, .85, 2, TERRA, .06)
    wall.box(L/2, 19.3, L+.3, .55, .3, TERRA, 0)

    # Lozenge frieze between two moulded belts.
    wall.box(L/2, 46.35, L+.2, .4, .22, TERRA, 0)
    wall.box(L/2, 49.85, L+.35, .6, .3, TERRA, 0)
    wall.box(L/2, 50.25, L+.6, .9, .25, TERRA, 0)
    for s in piers:
        face(wall, [(s, 47.3), (s+.52, 48.2), (s, 49.1), (s-.52, 48.2)], TERRA, .07)
    for s in (.55, L-.55):
        face(wall, [(s, 47), (s+.42, 47.7), (s+.42, 49.3), (s-.42, 49.3),
                    (s-.42, 47.7)], TERRA, .07)
    if m.detail:
        for i in range(round(L/.62)):
            wall.panel((i+.5)*L/round(L/.62), 49.45, .3, .4, TERRA, .12)

    # Tall top-floor arches, each holding a square pair below a round pair.
    for i, s in enumerate(centres):
        low = [outline(s+x*.86, 51.3, 1.25, 1.75) for x in pair]
        high = [outline(s+x*.86, 54.4, 1.25, 2.6, True, 6 if m.detail else 5)
                for x in pair]
        shape = outline(s, 51, 3.6, 7.3, True, 8 if m.detail else 7)
        out = -.18 if m.detail else .05
        if m.detail:
            reveal(wall, shape, 0, out, TERRA)
        face(wall, shape, TERRA, out, low+high if m.detail else ())
        for j, h in enumerate(low+high):
            tint = pane(side, 13+j//2, i*2+j % 2)
            if m.detail:
                sash(m, wall, h, tint, out, TERRA, -.5)
            else:
                face(wall, h, tint, .11)
        wall.panel(s, 53.35, 3.2, .75, RELIEF, out+.05)
        if m.detail:
            wall.box(s, 54.15, 3.3, .3, .16, TERRA, out+.08)
            for j in range(8):
                a, b = pi*j/8, pi*(j+1)/8
                q = [(s+k*cos(t), 56.5+k*sin(t)) for k, t in
                     ((1.8, a), (2.15, a), (2.15, b), (1.8, b))]
                face(wall, q, TERRA, .07)
    marks = [0]+[x for s in centres for x in (s-1.8, s+1.8)]+[L]
    for a, b in zip(marks[::2], marks[1::2]):
        wall.panel((a+b)/2, 56.2, b-a, .34, TERRA, .08)
    wall.box(L/2, 60.55, L+.3, .5, .22, TERRA, 0)
    if m.detail:
        n = round(L/.7)
        for i in range(n):
            wall.panel((i+.5)*L/n, 60.15, .36, .4, BAND, .1)


def eave(out, inside):
    """L-shaped strip above the two street walls."""
    x, y = SE
    return [(SW[0], y-out), (x+out, y-out), (x+out, NE[1]), (x-inside, NE[1]),
            (x-inside, y+inside), (SW[0], y+inside)]


def cornice(m, walls):
    m.prism(eave(.55, -.02), 61.05, 61.75, DEEP, cap=False, bottom=True)
    m.prism(eave(1.85, -.02), 62.35, 62.8, COPPER, cap=False, bottom=True)
    m.prism(eave(.55, -.02), 61.75, 62.35, DEEP, cap=False)
    m.prism(eave(2.15, -.02), 62.8, 63.5, COPPER, bottom=True)
    for wall in walls:
        n = round(wall.length/1.12)
        for i in range(n):
            s = (i+.5)*wall.length/n
            if m.detail:
                # Brackets tuck under the soffit, so their hidden caps are omitted.
                m.box(*wall.xy(s, 1.12), 61.8, .36, 1.2, .55, DEEP, wall.angle, top=False)
                if i % 2 == 0:
                    m.box(*wall.xy(s, 1.98), 63.5, .36, .3, .34, COPPER, wall.angle, bottom=False)


def shrub(m, x, y, z, r, h, tint):
    if m.detail:
        m.ellipsoid(x, y, z+h/2, r, r, h/2, leaf(tint), 5, 3, x)


def roof(m):
    # Illustrative court: two facade bays square, set on the surveyed footprint's
    # bay lines and one storey deep. The bulkheads follow the survey.
    bx, by = (SE[0]-SW[0]-1.5)/5, (NE[1]-SE[1]-1.5)/6
    west, south = SW[0]+.75+2*bx, SE[1]+.75+2*by
    east, north = west+2*bx, south+2*by
    cx, cy = (west+east)/2, (south+north)/2
    court = rectangle(cx, cy, 2*bx, 2*by)
    curb = rectangle(cx, cy, 2*bx+.4, 2*by+.4)
    m.cap(RING, ROOF, "77787c", [court])
    m.sides(court[::-1], 59.1, court[::-1], ROOF+.9, "6d6c6e")
    m.sides(curb, ROOF, curb, ROOF+.9, metal("56575a"))
    m.cap(curb, ROOF+.9, metal("7b7c7d"), [court])
    m.cap(court, 59.1, "4b4f55")
    for y in (cy-by/2, cy+by/2):
        ends = [(west+.8, y), (east-.8, y)]
        (a, _), (b, _) = ends
        for sign, tint in ((-1, glass("6b7f8a")), (1, metal("868b8c"))):
            q = [(a, y+sign*2.1, 59.7), (b, y+sign*2.1, 59.7), (b, y, 61.3), (a, y, 61.3)]
            m.quad(*(q if sign < 0 else q[::-1]), tint)
        m.box((a+b)/2, y, 59.1, b-a, 4.2, .6, "8a8d8c", top=False, bottom=False)
        m.tri((b, y-2.1, 59.7), (b, y+2.1, 59.7), (b, y, 61.3), "85898a")
        m.tri((a, y+2.1, 59.7), (a, y-2.1, 59.7), (a, y, 61.3), "85898a")
        if m.detail:
            for i in range(1, 9):
                x = a+(b-a)*i/9
                m.beam((x, y-2.1, 59.74), (x, y, 61.34), .05, IRON, 4)

    # Low rear parapets.
    for a, b in ((NE, RING[3]), (RING[3], RING[4]), (RING[4], RING[5]), (RING[5], SW)):
        w = m.wall(a, b)
        w.box(w.length/2, ROOF, w.length, .35, .8, REAR, -.18, top="b9ad99")

    # Two joined grey brick bulkheads, 68.2 m above the ground.
    house = [(-15.55, -11.4), (-7.7, -11.4), (-7.7, 9.9), (-1.4, 9.9),
             (-1.4, 11.2), (10.3, 11.2), (10.3, 17.8), (-2.95, 17.8),
             (-2.95, 11.95), (-15.55, 11.95)]
    m.prism(house, ROOF, 68.2, BULKHEAD, cap="aaa69c")
    m.box(3.7, 14.5, 68.2, 12.4, 5.8, .22, "dedcd3", bottom=False)
    m.box(-13.7, 2.4, 68.2, 2.8, 6, 1.5, "d8d6ce", bottom=False)
    m.box(-11, 8.8, 68.2, 6, 4.6, .8, "c3beb1", bottom=False)
    for y in (-8.6, -3.7):
        m.box(-11.6, y, 68.2, 5.4, 3.7, 2, metal("8d9596"), top="747d80", bottom=False)
        if m.detail:
            for x in (-13, -10.2):
                m.column(x, y, 70.2, 1.08, .3, metal("545d61"), 10)
            m.box(-11.6, y, 69.1, 5.5, 3.8, .12, metal("616a6d"), top=False, bottom=False)
    if m.detail:
        for x in (-14.9, -8.4):
            m.beam((x, -10.8, 68.75), (x, .6, 68.75), .2, metal("b9bfbe"), 6)
        m.beam((-14.9, -10.8, 68.75), (-8.4, -10.8, 68.75), .2, metal("b9bfbe"), 6)
        for x in (-2, 2, 6, 9):
            m.wall(house[4], house[5]).panel(x+2.4, ROOF+.2, 1.1, 2.3, glass("46525a"), .04)

    # Red-brown terrace around the court, lawn strip and planters.
    z = ROOF+.12
    deck = pavers("a87f6d")
    m.box(1.7, -8.35, ROOF, 18.4, 6.5, .12, deck, bottom=False)
    m.box(9.63, 1.4, ROOF, 2.54, 15.6, .12, deck, bottom=False)
    m.box(1.9, 9.35, ROOF, 11, 3.5, .12, deck, bottom=False)
    m.box(11.7, -.5, ROOF, 1.5, 12, .28, turf("6f8d4b"), bottom=False)
    for x, y, w, d in ((cx, south-.75, 11.6, .8), (1.7, -11.6, 18.2, .9),
                       (east+.75, cy, .8, 10.6), (11.7, 8.3, 1.5, 4.6)):
        m.box(x, y, z, w, d, .5, "6d4f40", top=leaf("5c7a45"), bottom=False)
    for i in range(12):
        shrub(m, west+.4+i*.98, south-.75, z+.4, .5+.12*(i % 3), .8+.45*(i*2 % 3),
              ("5f8148", "7a3f44", "76934f")[i % 3])
    for i in range(15):
        shrub(m, -6.6+i*1.18, -11.6, z+.4, .5+.1*(i % 2), .9+.5*(i*2 % 3),
              ("64874c", "587844", "7a3f44", "7f9a55")[i % 4])
    for i in range(9):
        shrub(m, east+.75, south+.5+i*1.22, z+.4, .52, .8+.4*(i % 3), ("6a8a4c", "7a3f44")[i % 4 == 2])
    for i in range(4):
        shrub(m, 11.7, 6.6+i*1.12, z+.4, .62, 1+.4*(i % 2), "658749")
    if m.detail:
        for x, y in ((-3, -9), (.2, -8.6), (3.4, -9.3), (6.5, -8.8), (1, 9.6), (4.5, 9.5)):
            m.column(x, y, z, .07, .7, "e8e6df", 5, cap=False)
            m.column(x, y, z+.7, .6, .06, "f0eee6", 8)


def build(m):
    walls = m.walls(RING)
    street(m, walls[0], 5, 0)
    street(m, walls[1], 6, 1)
    for wall in walls[2:]:
        wall.panel(wall.length/2, 0, wall.length, ROOF, REAR, 0)
    # Lot-line windows occur only where the neighbours leave a gap.
    for k, (wall, places, floors) in enumerate((
            (walls[4], (2.4, 5.2, 8, 10.8), range(9, 11)),
            (walls[5], (2.3, 5.4), range(2, 11)))):
        for j in floors:
            for i, s in enumerate(places):
                z = 20.35+j*3.79
                wall.panel(s, z, 1.4, 2.2, pane(k+4, j, i), .06)
                if m.detail:
                    wall.box(s, z-.18, 1.7, .22, .16, BAND, .05)
    roof(m)
    cornice(m, walls[:2])
