"""Riverfront ballpark: two seating stands split by a gap, a thin white canopy,
twelve lattice light towers, a riverboat deck and a pair of steamboat stacks.

Z = 0 is the playing field. Every outline runs clockwise around the field, so
the seats rise to the left of the direction of travel. Plans and heights are
from the USGS lidar survey described in source.json.
"""
from math import atan2, ceil, cos, hypot, pi, radians, sin

from art import (along, circle, clay, display, edges, glass, lit, metal,
                 rectangle, seats, turf, window)
from architecture import section

PLACE = dict(
    name='Great American Ball Park',
    at=[-84.50664797, 39.09744122],
    angle=0,
    group='stadium',
    order=41,
    detail=62,
    replace=[],
    view=[-4, -8, 12, 17.3, 52, 20],
)

red = "a3303a"
deep = "8d2730"
white = "e9ebe7"
steel = metal("dfe4e4")
stone = "d3c8b2"
concrete = "c4c1b8"
roof = "c9cac5"
pane = glass("3d5560")
dark = glass("2b3a42")

# Playing surface. The map's 32 m terrain mesh rises 1.6 m above the surveyed
# field in the foul corners, so the turf is drawn just clear of it.
turf_z = 1.7
wall = [(-49, 3.3), (-48.3, -7.3), (-43, -22), (-33, -43.3), (-22, -61.3), (-19, -70),
        (-16.3, -87.3), (-10.3, -93.7), (9.7, -92), (28.3, -88), (48.3, -80),
        (60.3, -72.7), (70.3, -65.3), (75, -48.7), (78.7, -32.7), (72.3, -6),
        (68.1, 19.3), (61.7, 25.7), (25, 18.3), (15, 20), (4.3, 23.1),
        (-10.3, 22.7), (-29, 21.7), (-36.3, 20.4), (-41.7, 17.3), (-46.3, 12.7),
        (-48.7, 8)]
grass = [(-45.4, .7), (-43, -14), (-34.3, -32.7), (-18, -59.3), (-13.3, -82.7),
         (-6.3, -88), (15, -85.3), (28.3, -81.3), (49.7, -72), (65, -61.3),
         (72.6, -32.7), (68.3, -18), (63.7, 14), (55.7, 19.7), (25, 13.7),
         (4.3, 18.7), (-31.7, 17.6), (-39.7, 14.7), (-44.3, 8.7)]

# Main stand, from right field around home plate to the gap
main_wall = [(-16.5, -87.5), (-19.2, -70), (-26, -55.5), (-36, -37), (-44.7, -18.5),
             (-49.1, 0), (-47.7, 10.5), (-41.9, 17.4), (-36.4, 20.6), (-29, 21.9)]
main_deck = [(-28.8, -93), (-41, -80), (-51.5, -66.5), (-65, -43.8), (-75, -19),
             (-78.5, 1), (-74.5, 17), (-63, 33.5), (-55, 41.5), (-46, 47)]
main_lip = [(-42.5, -107.5), (-57.5, -91.3), (-70, -72.5), (-82.5, -47.5), (-92, -20),
            (-95.5, 2.5), (-93, 21.3), (-83.8, 38.8), (-68.8, 53.8), (-52, 62.5)]
main_eave = [(-50.5, -117), (-67.5, -98.8), (-82.5, -77.5), (-95, -51.3), (-105, -22.5),
             (-107.5, 2.5), (-105, 25), (-95, 45), (-78.8, 61.3), (-55.8, 73.8)]
main_back = [(-42.5, -126.8), (-71, -101.5), (-86, -79.5), (-98.5, -52.5), (-108.5, -23),
             (-111, 2.5), (-108.5, 26), (-98, 47.5), (-81, 64.5), (-57, 77.5)]

# Third-base stand, from the gap to left field
north_wall = [(-29, 21.9), (-12, 22.8), (5, 23.2), (25, 18.5), (61.7, 25.9), (68.2, 19.4)]
north_deck = [(-45, 48.3), (-25, 49.8), (6.3, 49.8), (40, 43.3), (70, 35), (75.5, 30)]
north_upper = [(-42, 60), (-23.8, 61.4), (8, 61.4), (42.8, 54.6), (74.4, 46), (82, 39)]
north_lip = [(-40.8, 65.8), (-22.5, 68), (10, 68.5), (45, 60.8), (77.5, 52.5), (85.5, 45.8)]
north_eave = [(-43.8, 78), (-26.3, 80.8), (10, 81.3), (47.5, 74.3), (83.3, 63.8), (92, 54.5)]


def toward(a, b, d):
    return [along(p, q, d/hypot(q[0]-p[0], q[1]-p[1])) for p, q in zip(a, b)]


def split(step, *lines):
    """Add matching aisles to several lines without changing their shape."""
    out = [[line[0]] for line in lines]
    for i in range(len(lines[0])-1):
        a, b = lines[-1][i:i+2]
        n = max(1, ceil(hypot(b[0]-a[0], b[1]-a[1])/step-.3))
        for k in range(1, n+1):
            for line, points in zip(lines, out):
                points.append(along(line[i], line[i+1], k/n))
    return out


def deck(m, front, back, z, top, rows, paint=red, thick=1.3, base=None, step=11.5, trim=concrete):
    """Seats on a raking slab. Give a base to carry the walls to the ground."""
    if m.detail:
        front, back = split(step, front, back)
    lo = z-thick if base is None else base
    hi = top-thick if base is None else base
    for a, b, p, q in zip(front, front[1:], back, back[1:]):
        m.quad((*a, lo), (*b, lo), (*b, z), (*a, z), trim)
        m.quad((*q, hi), (*p, hi), (*p, top), (*q, top), trim)
        if base is None:
            m.quad((*p, hi), (*q, hi), (*b, lo), (*a, lo), trim)
        if not m.detail:
            m.quad((*a, z), (*b, z), (*q, top), (*p, top), seats(paint))
            continue
        # One aisle at the leading edge of each block
        k = min(.24, 1.25/max(.1, hypot(b[0]-a[0], b[1]-a[1])))
        a1, p1 = along(a, b, k), along(p, q, k)
        m.quad((*a, z+.06), (*a1, z+.06), (*p1, top+.06), (*p, top+.06), concrete)
        for j in range(rows):
            h, t = (z+(top-z)*(j+i)/rows for i in (0, 1))
            u, v = along(a1, p1, j/rows), along(b, q, j/rows)
            c, d = along(a1, p1, (j+1)/rows), along(b, q, (j+1)/rows)
            m.quad((*u, h), (*v, h), (*v, t), (*u, t), seats(paint))
            m.quad((*u, t), (*v, t), (*d, t), (*c, t), seats(paint))
    a, p, b, q = front[0], back[0], front[-1], back[-1]
    m.quad((*p, hi), (*a, lo), (*a, z), (*p, top), trim)
    m.quad((*b, lo), (*q, hi), (*q, top), (*b, z), trim)


def strip(m, right, left, z, paint):
    for a, b, p, q in zip(right, right[1:], left, left[1:]):
        m.quad((*a, z), (*b, z), (*q, z), (*p, z), paint)


def band(m, line, z, top, paint, out=0.):
    """A wall facing the field. Reverse the line to face the street."""
    for a, b in zip(line, line[1:]):
        w = m.wall(a, b)
        w.panel(w.length/2, z, w.length, top-z, paint, out)


def rooms(m, line, z, top, bay, seed, out=.06, every=7):
    """Dark glazing with a few separate occupied rooms, the same at both scales."""
    for i, (a, b) in enumerate(zip(line, line[1:])):
        w = m.wall(a, b)
        n = max(1, round(w.length/bay))
        s = w.length/n
        w.panel(w.length/2, z, w.length, top-z, dark, out)
        for j in range(n):
            if (5*j+3*i+seed) % every == 0:
                w.panel((j+.5)*s, z+.25, s*.62, (top-z)*.66, window("d3b98a"), out+.05)
            if m.detail:
                w.panel(j*s+.13, z, .26, top-z, white, out+.09)


def canopy(m, lip, eave, front, back):
    """Thin folded roof with outrigger ribs standing over the sheet."""
    t = .55
    for a, b, p, q in zip(lip, lip[1:], eave, eave[1:]):
        m.quad((*a, front), (*b, front), (*q, back), (*p, back), white)
        m.quad((*p, back-t), (*q, back-t), (*b, front-t), (*a, front-t), "c9cfce")
        m.quad((*a, front-t), (*b, front-t), (*b, front), (*a, front), steel)
        m.quad((*q, back-t), (*p, back-t), (*p, back), (*q, back), steel)
    for k, s in ((0, 1), (-1, -1)):
        ring = [(*eave[k], back-t), (*lip[k], front-t), (*lip[k], front), (*eave[k], back)]
        m.quad(*ring[::s], steel)
    ribs = split(12.4, lip, eave) if m.detail else (lip, eave)
    for a, p in zip(*ribs):
        mid = along(p, a, .62)
        m.beam((*p, back+1.35), (*mid, back+(front-back)*.62+.12), .24, steel, 3)


def frame(m, foot, eave, seat, low, ledge, top):
    """Street-side masts, braced back to the underside of the upper deck."""
    lines = split(12.4, foot, eave, seat) if m.detail else (foot, eave, seat)
    for a, p, s in zip(*lines):
        m.beam((*a, low), (*a, ledge), .5, white, 4)
        m.beam((*a, ledge), (*p, top+1.35), .52, white, 4, .3)
        if m.detail:
            m.beam((*a, ledge+.4), (*along(s, p, .52), ledge+5.1), .33, white, 4)
            m.beam((*along(a, p, .55), ledge+9), (*along(s, p, .86), top-5.2), .2, white, 3)


def tower(m, x, y, base, axis, foot):
    """A lattice mast and its bank of lamps. The bank is 13 m tall and 6 m wide."""
    c, s = cos(axis), sin(axis)
    if cos(axis)*(0-y)-sin(axis)*(0-x) < 0:
        c, s = -c, -s

    def at(u, v, z):
        return x+u*c-v*s, y+u*s+v*c, z

    # +v faces the field. The mast leans slightly toward it.
    def leg(i, z):
        t = (z-base)/(56-base)
        r = 1.3-.45*t
        u, v = ((-1, -1), (1, -1), (1, 1), (-1, 1))[i]
        return at(u*r, v*r-foot*(1-t)-.7, z)

    if m.detail:
        for i in range(4):
            m.beam(leg(i, base), leg(i, 56), .19, steel, 4, .15)
        n = max(3, round((56-base)/4.6))
        for k in range(n):
            z, z1 = (base+(56-base)*(k+j)/n for j in (0, 1))
            for i in range(4):
                j = (i+1) % 4
                m.wire(leg(i, z), leg(j, z1), .1, steel)
                m.wire(leg(j, z), leg(i, z1), .1, steel)
                m.wire(leg(i, z1), leg(j, z1), .09, steel)
    else:
        for i in range(4):
            j = (i+1) % 4
            m.wire(leg(i, base), leg(i, 56), .22, steel)
        m.beam(at(0, -foot-.7, base), at(0, -.7, 56), .5, steel, 3, .34)
    w = m.wall(at(3, .55, 0)[:2], at(-3, .55, 0)[:2])
    # Five open racks of lamps between two uprights
    for k in range(5):
        z = 56+2.55*k
        if not m.detail:
            w.panel(3, z, 6, 2.5, "b9c1c1", 0)
            w.panel(3, z+.42, 5.4, 1.2, lit("f1ead3"), .06)
            continue
        w.box(3, z, 6, .8, .3, steel, -.4)
        for j in range(4):
            w.panel(.95+1.37*j, z+.42, 1, 1.55, lit("fff7de"), .06)
        if m.detail:
            w.panel(3, z+.42, 5.6, 1.55, "8d9799", -.35)
    for u in (0, 6) if m.detail else ():
        w.box(u, 55.8, .26, 1.3, 12.8, steel, -.5)
    if m.detail:
        for z in (56, 61.1, 66.2):
            m.beam(at(-2.9, .3, z), at(0, -1.9, z), .11, steel, 3)
            m.beam(at(2.9, .3, z), at(0, -1.9, z), .11, steel, 3)
        m.beam(at(0, -1.9, 55.8), at(0, -1.9, 68.6), .16, steel, 3)
        m.light(*at(0, 2, 62), 15, "fff0cd")
    m.beam(at(0, -.8, 68.2), at(0, -.8, 70.4), .12, steel, 3)


def diamond(m):
    g = turf_z
    m.prism(wall, -1.2, g, "7f7a72", clay("a8623f"))
    m.cap(grass, g+.08, turf("5c9a50"))
    a = radians(-78.4)
    hx, hy = -33.1, 3.2

    def at(u, v):
        return hx+u*cos(a)-v*sin(a), hy+u*sin(a)+v*cos(a)

    if m.detail:
        # Mown lanes run away from home plate.
        for k in range(-8, 16, 2):
            ring = grass
            for s, lim in ((1, k*7.4), (-1, (k+1)*7.4)):
                kept = []
                for p, q in edges(ring):
                    u, v = (s*((r[0]-hx)*.55+(r[1]-hy)*.835-lim+50) for r in (p, q))
                    if u >= 0:
                        kept.append(p)
                    if u*v < 0:
                        kept.append(along(p, q, u/(u-v)))
                ring = kept
                if len(ring) < 3:
                    break
            if len(ring) > 2:
                m.cap(ring, g+.12, turf("68a758"))
    mound = at(13.04, 13.04)
    arc = [(mound[0]+28.7*cos(t), mound[1]+28.7*sin(t)) for t in
           (a-.41+2.39*i/24 for i in range(25))]
    dirt = clay("b06a45")
    m.cap(arc+[at(-1.1, 28), at(-1.1, -1.1), at(28, -1.1)], g+.17, dirt)
    m.cap([at(1.2, 1.2), at(23.4, 1.2), at(26.2, 4), at(26.2, 26.2), at(4, 26.2), at(1.2, 23.4)],
          g+.21, turf("5c9a50"))
    m.cap(circle(hx, hy, 4.3, 18), g+.25, dirt)
    m.column(*mound, g+.21, 2.75, .27, dirt, 14, 1.4)
    for i, j in ((0, 0), (1, 0), (1, 1), (0, 1)):
        m.box(*at(i*27.43, j*27.43), g+.25, .8, .8, .12, "fff9e8", a)
    for u, v in ((99.7, 0), (0, 100.4)):
        p, q = at(u, v), at(0 if u == 0 else 3, 0 if v == 0 else 3)
        m.wire((*q, g+.3), (*p, g+.3), .09, "fff9e8")
        m.column(*p, g, .22, 27-g, lit("e3b83d"), 5)
    for w in m.walls(wall[::-1]):
        # Padded outfield fence, and a low red rail in front of the stands
        far = w.a[0]*.8-w.a[1] > 30 and w.b[0]*.8-w.b[1] > 30
        h, tint = (3.4-g, "2f4a40") if far else (.65, deep)
        if not m.detail:
            w.panel(w.length/2, g, w.length, h, tint, .02)
            continue
        w.box(w.length/2, g, w.length, .45, h, tint, -.2)
        if far:
            w.box(w.length/2, 3.4, w.length, .55, .2, "d6b23f", -.2)


def main_stand(m):
    front = toward(main_deck, main_wall, 3.3)
    deck(m, main_wall, front, 2.2, 5.3, 13, base=-1.5)
    # Club boxes sit behind a narrow terrace, below the overhang.
    band(m, front, 5.3, 8.2, "4b4d4e")
    band(m, front, 8.2, 11.4, stone)
    strip(m, front, main_deck, 11.4, concrete)
    band(m, main_deck, 11.4, 20.3, stone)
    rooms(m, main_deck, 12, 15.3, 4.6, 1)
    rooms(m, main_deck, 16.4, 19.5, 4.6, 4)
    band(m, front, 9.6, 10.9, display("70343a"), .08)
    seat = section(main_lip, main_eave, .72)
    deck(m, main_deck, seat, 21.4, 36.4, 15, thick=1.2)
    if m.detail:
        mid = section(main_deck, seat, .33)
        for a, b in zip(mid, mid[1:]):
            m.beam((*a, 27.3), (*b, 27.3), .1, steel, 3)
    band(m, main_deck, 20.35, 21.25, display("70343a"), .12)
    # Closed concourses under the seats, a glazed club floor and an open ledge
    street = main_back[::-1]
    m.quad((*main_back[0], -1), (*main_deck[0], -1), (*main_deck[0], 21.4), (*main_back[0], 24), white)
    m.quad((*main_deck[-1], 0), (*main_back[-1], 0), (*main_back[-1], 24), (*main_deck[-1], 21.4), stone)
    ledge = section(main_deck, main_back, .3)
    m.tri((*main_back[0], 24), (*main_deck[0], 21.4), (*ledge[0], 24), white)
    m.tri((*main_deck[-1], 21.4), (*main_back[-1], 24), (*ledge[-1], 24), stone)
    band(m, street, -1, 24, stone)
    strip(m, ledge, main_back, 24, roof)
    for i, (a, b) in enumerate(zip(street, street[1:])):
        w = m.wall(a, b)
        c, n = w.length/2, max(2, round(w.length/4.1))
        w.panel(c, 7.7, w.length-1.2, 3.5, dark, .08)
        w.panel(c, 16.1, w.length-1, 6.9, pane, .1)
        w.box(c, 23.4, w.length, 1.2, .75, white, .3)
        w.box(c, 12.1, w.length, .9, .6, white, .25)
        for j in range(n):
            s = (j+.5)*w.length/n
            if (3*j+2*i) % 5 == 0:
                w.panel(s, 16.5, w.length/n*.66, 2.6, window("cdb589"), .16)
            if m.detail:
                w.panel(j*w.length/n+.1, 16.1, .2, 6.9, white, .2)
                w.panel(s, 7.7, .16, 3.5, white, .18)
                m.beam(w.pt(j*w.length/n, 12.7, .3), w.pt(s, 15.8, .3), .19, white, 3)
                m.beam(w.pt(s, 15.8, .3), w.pt((j+1)*w.length/n, 12.7, .3), .19, white, 3)
        if m.detail:
            for z in (18.4, 20.7):
                w.panel(c, z, w.length, .14, white, .19)
            m.wire(w.pt(0, 25.2, .5), w.pt(w.length, 25.2, .5), .07, steel)
            m.wire(w.pt(0, 24.7, .5), w.pt(w.length, 24.7, .5), .05, steel)
    canopy(m, main_lip, main_eave, 42.4, 40.4)
    # Red panels close the gap between the last row and the roof.
    band(m, section(main_lip, main_eave, .9)[::-1], 36.2, 39.6, deep)
    frame(m, main_back, main_eave, main_deck, 5, 24, 40.4)
    # Glass prow and sloping truss at the river end
    w = m.wall(main_back[0], main_deck[0])
    w.panel(13, 13, 22, 9.4, pane, .12)
    for s in (2, 12.9, 23.8) if not m.detail else (2, 7.5, 12.9, 18.4, 23.8):
        w.panel(s, 0, .4, 22.4, white, .2)
    if m.detail:
        for z in (13, 17.7, 22.2):
            w.panel(13, z, 22, .3, white, .24)
        for j in range(5):
            m.beam(w.pt(2+4.4*j, 5, .3), w.pt(6.4+4.4*j, 12.6, .3), .24, white, 4)
    a, b = main_lip[0], main_deck[0]
    m.beam((*a, 41.6), (*b, 22.6), .42, white, 4)
    m.beam((*main_eave[0], 35.5), (*b, 21.2), .38, white, 4)
    if m.detail:
        for j in range(1, 7):
            u, v = along(a, b, j/7), along(main_eave[0], b, j/7)
            m.beam((*u, 41.6-19*j/7), (*v, 35.5-14.3*j/7), .17, white, 3)


def gate(m):
    """Curved entry canopy on the home-plate plaza, with rows of plain doors."""
    outer = [(-92.5, 60), (-107.5, 42), (-114.5, 22), (-117, 13)]
    inner = [(-85, 60.5), (-98, 47.5), (-108.5, 26), (-110.2, 13)]
    ring = outer+inner[::-1]
    m.prism(ring, 11.8, 12.8, white, "bfc3c0", bottom=True)
    for i, (a, b) in enumerate(zip(outer, outer[1:])):
        w = m.wall(a, b)
        w.panel(w.length/2, 12, w.length*.86, .62, deep, .08)
        n = max(2, round(w.length/6))
        for j in range(n+1 if i == 2 else n):
            m.box(*w.xy(j*w.length/n, -.5), 5, .55, .55, 6.8, white, w.angle, top=False)
            if m.detail and j < n:
                m.beam(w.pt(j*w.length/n, 9.8, -.5), w.pt((j+.5)*w.length/n, 11.8, -.5), .14, white, 3)
                m.beam(w.pt((j+.5)*w.length/n, 11.8, -.5), w.pt((j+1)*w.length/n, 9.8, -.5), .14, white, 3)
        if i == 1:
            w.box(w.length/2, 12.8, 15, .5, 3, "31466a", .1)
            m.light(*w.xy(w.length/2, -3), 11, 12, "ffd59a")


def shafts(m):
    """Limestone stair and lift blocks standing outside the main stand."""
    blocks = [
        (-85, 66.7, 12, 8.6, 28.2, 0), (-75.6, 68.3, 11.8, 11.4, 30, 0), (-75.5, 68, 6, 6, 34, 0),
        (-113, -9.9, 12, 11.6, 34, 0), (-114.6, -21.8, 9, 12, 28.2, 0),
        (-76.8, -92.8, 12, 7.4, 34, radians(37)), (-74.5, -102.8, 7.4, 12, 28.2, radians(32))]
    for i, (x, y, w, d, top, a) in enumerate(blocks):
        m.box(x, y, 2, w, d, top-2, stone, a, top=roof, bottom=False)
        if i == 2:
            continue
        for k, side in enumerate(m.walls(rectangle(x, y, w, d, a))):
            if m.detail:
                side.box(side.length/2, top-.1, side.length, .4, .55, white, 0)
                for z in range(11, int(top)-2, 4):
                    side.panel(side.length/2, z, side.length, .12, "ab9f8a", .05)
                if (i+k) % 3 == 0:
                    side.panel(side.length*.5, 9, side.length*.42, top-13, "a9b0ae", .08)
    # Open stair landings
    for x, y, w, d, a in ((-115, -21.8, 11, 13.6, 0), (-74.8, -103.4, 9, 13.6, radians(32))):
        for z in (13, 18, 23):
            m.box(x, y, z, w, d, .4, white, a)


def gap(m):
    """Three open walkways cross the break between the stands."""
    ring = [(-46, 47.4), (-45.2, 48.6), (-41.2, 65.8), (-44, 78), (-56.6, 76.6), (-52.2, 62.5)]
    for z in (12, 18, 24):
        m.prism(ring, z-.6, z, white, concrete, bottom=True)
        if m.detail:
            for i in (3, 5):
                a, b = ring[i], ring[(i+1) % 6]
                m.wire((*a, z+1.1), (*b, z+1.1), .06, steel)
    for p in ((-55, 75), (-45.6, 76.5), (-46.4, 55)):
        m.column(*p, 0, .6, 24, white, 6, cap=False)


def north_stand(m):
    back = toward(north_deck, north_wall, -5)
    deck(m, north_wall, north_deck, 2.2, 5.5, 13, base=-1.5)
    strip(m, north_deck, back, 5.5, concrete)
    band(m, back, 5.5, 15, dark)
    deck(m, north_deck, north_upper, 16.3, 22.2, 9, thick=1.6)
    band(m, north_deck, 14.8, 16, display("70343a"), .08)
    band(m, north_upper, 22.2, 26.4, stone)
    rooms(m, north_upper, 22.9, 25.8, 4.8, 2)
    seat = section(north_lip, north_eave, .72)
    deck(m, north_upper, seat, 27.3, 36.4, 11, thick=1.2)
    # Close the space below the raking end of the top deck
    b, q = north_upper[-1], seat[-1]
    m.quad((*b, 20), (*q, 20), (*q, 35.2), (*b, 26.1), stone)
    canopy(m, north_lip, north_eave, 41.4, 39.3)
    band(m, section(north_lip, north_eave, .9)[::-1], 36, 38.6, deep)
    # Side wall along the gap, and the ledge behind the last row
    a, b = north_deck[0], (-46.5, 86)
    m.quad((*b, 0), (*a, 0), (*a, 14.8), (*b, 24), stone)
    rear = [(-46.5, 86), (-26, 90.6), (10, 90), (49, 84), (84, 66), (93, 55.5)]
    m.quad((*north_upper[0], 22), (*north_deck[0], 14.7), (*north_deck[0], 16.2), (*north_upper[0], 27), stone)
    strip(m, section(north_upper, north_eave, .5), rear, 24, roof)
    frame(m, toward(north_eave, north_lip, -3.2), north_eave, north_upper, 23.5, 24, 39.3)


def offices(m):
    """Mehring Way frontage behind the third-base stand."""
    ring = [(-51.5, 98), (-48.5, 79.5), (-41, 79.5), (-40, 90.5), (51, 88.5), (52.5, 102.5), (-37, 99.5)]
    m.prism(ring, -2, 28.3, stone, roof)
    m.box(-43.8, 95.2, 28.3, 9.6, 6.6, 4.7, white, .03, top=roof, bottom=False)
    m.box(29.5, 84.8, 20, 40, 7.4, 8.4, white, -.03, top=roof, bottom=False)
    for i, w in enumerate(m.walls(ring)):
        if i in (1, 2, 3):
            continue
        w.box(w.length/2, 28.2, w.length, .5, .8, white, 0)
        n = max(2, round(w.length/6.1))
        s = w.length/n
        for f, z in enumerate((13.4, 18.6, 23.6)):
            w.panel(w.length/2, z, w.length-2, 3, pane, .08)
            for j in range(n):
                if (2*j+5*f+i) % 9 == 0:
                    w.panel((j+.5)*s, z+.2, s*.62, 2.2, window("d6bc8c"), .14)
        for j in range(n+1):
            if m.detail:
                w.box(min(max(j*s, .5), w.length-.5), -2, .9, .4, 30.2, "bfae92", .1)
                if j < n:
                    w.panel((j+.5)*s, 7, s*.7, 3.6, dark, .08)
        if m.detail:
            for z in (12.4, 17.6, 22.6):
                w.panel(w.length/2, z, w.length, .45, white, .2)
    if m.detail:
        for x in (-22, -4, 14, 33):
            m.box(x, 95.5, 28.3, 5.4, 3, 1.5, "aeb4b3", top="8f9797", bottom=False)
    # Masonry corner beside left field
    ring = [(48, 86), (48, 75.5), (84.3, 65), (91.2, 53.6), (81.7, 38.7), (86, 37.5),
            (96.5, 49), (90, 81), (76, 85.5)]
    m.prism(ring, -2, 30, "a98a6c", roof)
    m.box(68.5, 70.8, 30, 9.4, 8.8, 4, "a98a6c", -.25, top=roof, bottom=False)
    for i, w in enumerate(m.walls(ring)):
        if i in (1, 2, 3, 0):
            continue
        w.panel(w.length/2, 28.9, w.length, 1.1, white, .1)
        n = max(1, round(w.length/5.4))
        for f, z in enumerate((14, 19.4, 24.6)):
            if w.length < 6:
                continue
            for j in range(n):
                on = (3*j+f+i) % 8 == 0
                if on or m.detail:
                    w.panel((j+.5)*w.length/n, z, w.length/n*.6, 2.9,
                            window("d6bc8c") if on else pane, .09)


def left_field(m):
    lower = [(68.4, 19.3), (72.6, -6), (79, -32.7)]
    face = [(76.2, 27), (81.8, -4), (88, -34)]
    deck(m, lower, toward(face, lower, -4), 3, 6.2, 7, base=-1.5)
    face = [(76.2, 28.5), (81.8, -4), (88, -34), (90.8, -47.3)]
    rear = [(94.5, 33), (100, -4), (105.4, -34), (103.6, -47.5)]
    deck(m, face, rear, 10.2, 18.6, 14, thick=1.4)
    band(m, face, 8.9, 10, display("70343a"), .08)
    band(m, toward(face, rear, 5), 3, 11, dark)
    band(m, rear[::-1], 12, 17.4, stone)
    m.quad((*face[-1], -3), (*rear[-1], -3), (*rear[-1], 17.4), (*face[-1], 9), concrete)
    # Raised concourse shared with the scoreboard feet
    ring = [(82, 38.5), (90, -4), (96, -47.5), (109.5, -49), (112.6, -35), (108, 0), (99, 44)]
    m.prism(ring, -5, 12, concrete, "c9c5ba")
    for w in m.walls(ring)[3:6]:
        n = max(1, round(w.length/7.5))
        for j in range(n):
            w.panel((j+.5)*w.length/n, 3.4, w.length/n*.74, 5, dark, .08)
        w.panel(w.length/2, 10.9, w.length, 1.1, white, .1)
    # Bullpen floor tucked under the end of the upper seats
    m.prism([(79, -32.9), (75.2, -48.4), (91, -48), (89, -33.6)], -2, 1.8, concrete, "8b9079")
    if m.detail:
        for w in m.walls(ring)[3:6]:
            for j in range(round(w.length/3.2)):
                m.wire(w.pt(3.2*j, 12, -.3), w.pt(3.2*j, 13.4, -.3), .05, steel)
            for z in (12.7, 13.4):
                m.wire(w.pt(0, z, -.3), w.pt(w.length, z, -.3), .05, steel)


def scoreboard(m):
    # Faces west across the field. All panels stay blank.
    w = m.wall((94.1, 30.6), (105.8, -34.6))
    n = w.length
    w.box(n/2, 21.8, n, 4.4, 14.5, "39434a", -2.3, top="a9b0b0")
    for s, z, wide, high, tint in ((10.5, 24, 17, 10.6, "284a63"), (28.5, 24, 17, 10.6, "315a70"),
                                   (43, 24, 9.6, 10.6, "284a63"), (56.8, 24, 14.5, 10.6, "5c3138")):
        w.panel(s, z, wide, high, display(tint), .1)
    w.panel(n/2, 22.1, n-1, 1.4, display("35505a"), .1)
    if m.detail:
        for s in (.3, 19.5, 37.6, 48.7, 64.7, n-.3):
            w.panel(s, 21.8, .36, 14.5, white, .18)
    # Blank header signs under an arched truss
    w.box(16.5, 37, 27, .7, 3.5, "e4e6e2", -.6)
    w.box(41, 36.6, 8, .8, 4.4, "b5643c", -.6)
    w.box(57.5, 36.6, 15, .8, 4.2, "7a2c34", -.6)
    arch = [(0, 41.4), (4, 43.6), (12, 44.8), (22, 44.4), (32, 42.6), (39, 40.6)]
    m.rail([w.pt(s, z, -.6) for s, z in arch], .3, white, 4)
    for s, z in arch:
        m.beam(w.pt(s, 36.3, -.6), w.pt(s, z, -.6), .22, white, 3)
    if m.detail:
        for (s, z), (t, y) in zip(arch, arch[1:]):
            m.wire(w.pt(s, 40.6, -.6), w.pt(t, y, -.6), .11, white)
            m.wire(w.pt(t, 40.6, -.6), w.pt(s, z, -.6), .11, white)
    # Open frame on the river and plaza side
    count = 20 if m.detail else 7
    for j in range(count+1):
        s = .4+(n-.8)*j/count
        m.beam(w.pt(s, 12, -4.8), w.pt(s, 36, -4.8), .25, white, 4)
        if m.detail:
            m.beam(w.pt(s, 12, -7.2), w.pt(s, 34.8, -5), .16, white, 3)
            m.wire(w.pt(s, 23, -6.2), w.pt(s, 23, -4.7), .1, white)
            m.wire(w.pt(s, 29, -5.8), w.pt(s, 29, -4.7), .1, white)
        if j % 5 == 0 or not m.detail:
            m.beam(w.pt(s, 12, -.6), w.pt(s, 21.8, -.6), .35, white, 4)
    back = m.wall(w.xy(n, -4.55), w.xy(0, -4.55))
    for s, wide in ((7, 11), (21, 13), (47, 34)):
        back.panel(s, 23.2, wide, 11.6, deep, .06)


def riverboat(m):
    """Center-field deck over the dark batter's eye, with stepped cabins."""
    hull = [(65, -87), (76.2, -46.8), (96.5, -52), (90, -72), (75.5, -90.5)][::-1]
    m.prism(hull, -5, 12.6, stone, "cbc7bb")
    eye = m.wall((76.2, -46.8), (65, -87))
    w = eye if (eye.xy(20, 1)[0] < eye.xy(20, 0)[0]) else m.wall((65, -87), (76.2, -46.8))
    w.panel(w.length/2, .4, w.length, 11.8, "232a2b", .12)
    w.panel(w.length/2, 10.5, w.length, 1.5, display("70343a"), .2)
    lawn = [(75, -48.7), (70.3, -65.3), (62.5, -71.3), (65.2, -86.2), (75.8, -48.2)]
    m.cap(lawn, 2.6, turf("4d8447"))
    for e in m.walls(hull):
        e.box(e.length/2, 12.2, e.length, .5, .7, white, .1)
        if m.detail:
            for z in (13.4, 14):
                m.wire(e.pt(0, z, -.2), e.pt(e.length, z, -.2), .06, white)
            for j in range(round(e.length/3)):
                m.wire(e.pt(3*j, 12.6, -.2), e.pt(3*j, 14, -.2), .05, white)
    street = [e for e in m.walls(hull) if e.xy(5, 1)[0] > e.xy(5, 0)[0]]
    for e in street:
        e.panel(e.length/2, 5.6, e.length*.86, 4.6, dark, .08)
        if m.detail:
            for j in range(round(e.length/5)):
                m.beam(e.pt(5*j, 5.2, .5), e.pt(5*j+4.6, 11.8, 1.1), .2, white, 3)
    cabin = [(71.5, -79.5), (80, -51), (92.5, -53.5), (85, -72), (77.5, -81)][::-1]
    cx, cy = (sum(v)/5 for v in zip(*cabin))
    inner = [along(p, (cx, cy), .16) for p in cabin]
    m.prism(inner, 12.6, 17.7, "e6ddc4", cap=False)
    for i, e in enumerate(m.walls(inner)):
        e.panel(e.length/2, 13.4, e.length*.88, 3, dark, .07)
        n = max(2, round(e.length/3.2))
        for j in range(n):
            if (j+2*i) % 4 == 0:
                e.panel((j+.5)*e.length/n, 13.6, e.length/n*.55, 2.4, window("e0bd80"), .13)
    m.prism(cabin, 17.7, 18.5, red, "d8d3c6", bottom=True)
    top = [(75.5, -72), (80.5, -53), (88.2, -55), (82.5, -74)][::-1]
    m.prism([along(p, (81.7, -63.5), .1) for p in top], 18.5, 20.7, "efe3c0", cap=False)
    for i, e in enumerate(m.walls([along(p, (81.7, -63.5), .1) for p in top])):
        e.panel(e.length/2, 19, e.length*.84, 1.2, dark, .06)
    m.prism(top, 20.7, 21.4, "d9b24a", white, bottom=True)
    m.column(80.8, -68.2, 21.4, .7, 4.8, "3a3535", 8)
    m.column(80.8, -68.2, 23.6, .78, 1.3, red, 8, cap=False)
    if m.detail:
        for p in cabin:
            m.beam((*p, 12.6), (*p, 17.7), .16, white, 4)
        m.box(83.6, -59, 21.4, 3.6, 5, 1, "9fa7a6", -.25, bottom=False)


def stacks(m):
    """Two steamboat chimneys with flared crowns, joined by a blank sign truss."""
    pair = [(55, -88.9), (62, -84.7)]
    n = 14 if m.detail else 8
    for x, y in pair:
        m.column(x, y, 0, 1.75, 21.3, "cdbfa5", n, 1.6, cap="55504a")
        for z, h in ((8.6, .8), (13.2, 1.8), (18.9, 2.4)):
            m.column(x, y, z, 1.95, h, red, n, cap=deep)
        for i in range(10 if m.detail else 5):
            t = 2*pi*i/(10 if m.detail else 5)
            m.beam((x+1.7*cos(t), y+1.7*sin(t), 21.1), (x+2.5*cos(t), y+2.5*sin(t), 23.8),
                   .17, "fbf4df", 3)
        m.column(x, y, 21.3, 1.1, .35, lit("ffb35c"), n)
        if m.detail:
            for z in (10.6, 11.8, 15.9, 17, 18.1):
                m.column(x, y, z, 1.8, .16, "a99b83", n, cap=False)
            m.light(x, y, 23, 9, "ffb35c")
    w = m.wall(pair[1], pair[0])
    span = w.length
    w.box(span/2, 7.6, span+4, 1.2, .6, red, 1)
    w.box(span/2, 10, span-3.6, .5, 2.2, "31466a", 1.4)
    m.rail([w.pt(span/2-3.4*cos(pi*i/6), 13.4+1.7*sin(pi*i/6), 1.3) for i in range(7)], .17, red, 3)
    # Gear rims with plain faces
    for s in (0, span):
        k = 16 if m.detail else 8
        rim = [w.pt(s+1.75*cos(2*pi*i/k), 10.2+1.75*sin(2*pi*i/k), 2.15) for i in range(k)]
        disc = [w.pt(s+1.35*cos(2*pi*i/k), 10.2+1.35*sin(2*pi*i/k), 2.3) for i in range(k)]
        for i in range(k):
            j = (i+1) % k
            m.tri(w.pt(s, 10.2, 2.15), rim[i], rim[j], "2f3942")
            m.tri(w.pt(s, 10.2, 2.3), disc[i], disc[j], display("5fb6c9"))
    m.prism([(51.5, -91), (61.2, -97), (66, -88.5), (64.5, -86.5), (57.6, -90.8)], -3, 9.2, concrete, "c9c5ba")


def right_field(m):
    lower = [(60, -73.8), (48.6, -81)]
    deck(m, lower, [(63.6, -81.4), (53, -87.6)], 3, 5.8, 5, base=-3)
    front = [(48.4, -81), (28.3, -88.7), (9.7, -92.7), (1, -93.8)]
    back = [(57, -98), (34.5, -108), (15, -114.5), (2, -116.5)]
    deck(m, front, back, 3, 11.8, 15, base=-6)
    for w in m.walls(back[::-1])[:3]:
        n = max(1, round(w.length/6))
        for j in range(n):
            w.panel((j+.5)*w.length/n, 4.2, w.length/n*.7, 4.4, dark, .08)
        w.box(w.length/2, 11.4, w.length, .5, .9, white, .1)
    # Bullpen floor and concourse beyond the foul pole
    m.prism([(-10, -94.2), (0.4, -93.8), (1.2, -108), (-9.6, -108.6)], -2, .5, "6d7566", turf("5c9a50"))
    ring = [(-32.6, -103.4), (-40, -121), (-21, -128.8), (2.5, -126), (1.6, -108.4), (-10.4, -109), (-10.8, -95.4), (-17, -89), (-29, -94.3)]
    m.prism(ring, -4, 12.2, concrete, "c9c5ba")
    m.box(-10.6, -123, 12.2, 13.8, 7.6, 4.4, white, .08, top=roof, bottom=False)
    for i in (1, 2):
        w = m.walls(ring)[i]
        w.panel(w.length/2, 7.4, w.length*.9, 3.6, dark, .08)
    # Large plain board behind the bleachers, with raking legs to the river side
    w = m.wall((53.6, -100.2), (28, -112.9))
    n = w.length
    w.box(n/2, 14, n, 1.8, 13.6, white, 0, top=white)
    w.panel(n/2, 14.7, n-1.4, 12.2, deep, 1)
    outer = m.wall(w.xy(n, -.9), w.xy(0, -.9))
    outer.panel(n/2, 14.7, n-1.4, 12.2, deep, .1)
    for j in range(5):
        s = .6+(n-1.2)*j/4
        m.beam(w.pt(s, -5, -.7), w.pt(s, 14, -.7), .32, white, 4)
        m.beam(w.pt(s, -5, -7.4), w.pt(s, 24, -1), .26, white, 4)
        if m.detail:
            m.wire(w.pt(s, 11, -4), w.pt(s, 11, -.8), .14, white)
            m.wire(w.pt(s, 4, -.8), w.pt(s, 11, -4), .14, white)


def flags(m):
    for i, tint in enumerate(("355079", red, "ece9df")):
        x, y = 99+3.2*i, -45.2+.4*i
        m.column(x, y, 12, .16, 18, "f1efe6", 5, .09)
        a, b = (x, y), (x+3.2, y+1.1)
        m.quad((*a, 27.6), (*b, 27.3), (*b, 29.3), (*a, 29.7), tint)


def build(m):
    diamond(m)
    main_stand(m)
    gate(m)
    shafts(m)
    gap(m)
    north_stand(m)
    offices(m)
    left_field(m)
    scoreboard(m)
    riverboat(m)
    stacks(m)
    right_field(m)
    flags(m)
    # Surveyed lamp-bank centres, orientation, foot level and backward offset
    for x, y, axis, base, foot in (
            (-82.4, -76.1, 120, 7, 1.6), (-88.2, -65.2, 117, 7, 1.6),
            (-98.6, -42.6, 112, 7, 1.6), (-102.8, -31, 108, 7, 1.6),
            (-30, 80.4, -176, 24, .8), (-16.9, 80.9, -177, 24, .8),
            (33.5, 75.9, 169, 24, .8), (46.1, 73, 166, 24, .8),
            (102.5, -7.8, 102, 12, 2), (105, -20.5, 104, 12, 2),
            (16.4, -122, -171, -2, 1.3), (29.3, -116.6, -165, -2, 1.3)):
        tower(m, x, y, base, radians(axis), foot)
