"""Waterline · Austin, Texas."""
from math import cos, hypot, radians, sin
from zlib import crc32
from art import (
    along, curtain, edges, glass, metal, pavers, turf, washed, water,
)
from architecture import arcade, mechanical, ribbon, section

PLACE = {'name': 'Waterline',
 'at': [-97.73952904, 30.26119071],
 'angle': -17.7,
 'group': 'building',
 'order': 22,
 'view': [-3, -4, 132, 16.68, 60, 92],
 'detail': 67,
 'replace': [[2.95, 25.17, 3, 3]],
 'anchor': [-2, 14, 310],
 'clear': [[[36, -73], [36, 34], [-10, 54], [-36, 0], [-47, -14], [-28, -40], [-24, -73]]],
 'roadCut': [[-1, -25, 66, 13]]}

WHITE = "ece8df"
RUST = "ad5b3c"
TIMBER = "b98357"
# The tower turns from the street grid. U follows its long face, V points southeast.
AXIS = radians(25)
CORE = (-2, 12.5)


def spot(u, v):
    return (CORE[0]+u*sin(AXIS)+v*cos(AXIS), CORE[1]+u*cos(AXIS)-v*sin(AXIS))


def plate(u0, u1, v0, v1):
    """Counterclockwise. The walls face southwest, southeast, northeast, northwest."""
    return [spot(u0, v0), spot(u0, v1), spot(u1, v1), spot(u1, v0)]


def bond(m, base, roof, z, top, rows, bay, width, paint, out=.13, phase=0, fill=None):
    """Upright joints that shift by half a bay from one course to the next.

    With 'fill', paint selected open bays instead of the joints. The selection
    only depends on the position, so both detail levels agree.
    """
    h = (top-z)/rows
    for j in range(rows):
        low, high = section(base, roof, j/rows), section(base, roof, (j+1)/rows)
        for i, (p, q) in enumerate(zip(edges(low), edges(high))):
            a, b = m.wall(*p), m.wall(*q)
            n = max(1, round(m.wall(*list(edges(base))[i]).length/bay))
            for k in range(n):
                t = (k+(.25 if (j+phase) % 2 else .75))/n
                if fill and not fill(i, j, k):
                    continue
                r = width/a.length/2
                m.quad(a.pt((t-r)*a.length, z+j*h, out), a.pt((t+r)*a.length, z+j*h, out),
                       b.pt((t+r)*b.length, z+(j+1)*h, out), b.pt((t-r)*b.length, z+(j+1)*h, out),
                       paint)


def props(m, ring, z, top, counts, r, inset=1.6, lean=2.6):
    """Alternating upright and raking concrete columns under a raised volume."""
    for i, w in enumerate(m.walls(ring)):
        n = counts[i]
        for k in range(n):
            s = (k+.5)*w.length/n
            foot, head = w.pt(s, z, -inset), w.pt(s, top, -inset)
            m.beam(foot, head, r, WHITE, 4, r*1.12)
            if k % 2 == 0:
                m.beam(foot, w.pt(min(w.length-r, s+lean), top, -inset), r*.8, WHITE, 4)


def roof_pool(m, x, y, z, w, d, deck, chairs=True):
    """Sun terrace around a contrasting tile coping and a recessed pool."""
    m.box(x, y, z, w+2.24, d+2.24, .24, deck, bottom=False)
    m.box(x, y, z+.24, w+.36, d+.36, .26, "eee9d6", top=water("57baca"), bottom=False)
    if not (m.detail and chairs):
        return
    n = max(2, round(w/3))
    for i in range(n):
        a, b = x+((i+.5)/n-.5)*w, y-d/2-2.1
        m.box(a, b, z+.1, 1.13, 2.1, .4, "f1ebd6", .18)


def garden(m, a, b, z, count, depth=2.6, height=3.2):
    """A planter parallel to a terrace edge."""
    x, y = along(a, b, .5)
    m.box(x, y, z, hypot(b[0]-a[0], b[1]-a[1]), depth, .71, "b8b1a3",
          m.wall(a, b).angle, top=turf("729754"), bottom=False)
    for i in range(count):
        m.tree(*along(a, b, (i+.5)/count), z+.7, height+(i*7) % 4*.45, "oak")


def hotel(m, z, top):
    """The rust and white guest wing, bent inward along Waller Creek."""
    tip, bend, foot = (-43, -15), (-20, -32), (-20, -70)
    n = 10
    creek = [tuple((1-t)**2*a+2*t*(1-t)*b+t*t*c for a, b, c in zip(tip, bend, foot))
             for t in [i/n for i in range(n+1)]]
    ring = creek+[(31.5, -70), (31.5, 29), spot(-14, -20), spot(-14, -25.5)]
    street, south, end = n+1, n, len(ring)-1
    m.prism(ring, z, top, curtain("3b4d57"), "c9bda8")
    m.cap(ring[::-1], z, TIMBER)
    levels = 5
    h = (top-z)/levels
    for i, w in enumerate(m.walls(ring)):
        if i not in (street, south, end) and i >= n:
            continue
        deep = .95 if i < n or i == end else .4
        c = w.length/2
        for j in range(levels+1):
            y, size = (z-.5, 1.35) if j == 0 else (z+j*h-.42, .84)
            if m.detail:
                w.box(c, y, w.length+(.5 if i < n else 0), deep, size, WHITE, deep/2)
            else:
                w.panel(c, y, w.length, size, WHITE, deep*.8)
        bays = max(1, round(w.length/(4.1 if i != street else 6.2)))
        for k in range(bays):
            s = (k+.5)*w.length/bays
            if i == street:
                for j in range(levels):
                    u = s+(.8 if j % 2 else -.8)
                    w.panel(u, z+j*h+.4, .95, h-.8, RUST, .16)
            elif m.detail:
                w.box(s, z, .6, deep*.76, top-z, RUST, deep*.38)
            else:
                w.panel(s, z, .55, top-z, RUST, deep*.6)
        if m.detail and i != street:
            for j in range(levels):
                # Balcony rails above each white slab and at the intermediate floor.
                w.panel(c, z+j*h+.45, w.length, 1.0, glass("8fb3bd"), deep*.86)
                w.panel(c, z+(j+.5)*h-.1, w.length, .3, "2c3438", .3)
    return ring, creek


def build(m):
    ground = [(35, -72.5), (35, 33), (-10, 53), (-36, 1), (-46, -14), (-27, -38), (-23, -72.5)]
    with m.drape():
        m.cap(ground, .13, pavers("c8bdb1"))
    base = plate(-30, 30, -23, 23)

    # Two shaded ground floor pavilions leave the public Paseo open between them.
    arcade(m, plate(-17, 24, -16, 16), 12.3, "c4ad87", glass("375863"), bay=7.6, base=-9)
    arcade(m, [(-13, -64), (25, -64), (25, -33), (4, -39), (-13, -39)], 12.3,
           "c4ad87", glass("375863"), bay=7.6, base=-9)
    ring, creek = hotel(m, 12.64, 47.5)
    for i, p in enumerate(creek):
        q = creek[min(i+1, len(creek)-1)]
        a = creek[max(i-1, 0)]
        w = m.wall(a, q)
        x, y = w.xy(hypot(p[0]-a[0], p[1]-a[1]), -2.2)
        m.beam((x, y, -9), (x, y, 12.3), 1.0, WHITE, 4, 1.25)
        if i < 5:
            u, v = w.xy(min(w.length, hypot(p[0]-a[0], p[1]-a[1])+4), -2.2)
            m.beam((x, y, -5), (u, v, 12.3), .85, WHITE, 4)
    for x, y in [(29.4, -67+11.5*k) for k in range(9)]+[(-7, -67.8), (6, -67.8), (18, -67.8)]:
        m.beam((x, y, -4), (x, y, 12.3), 1.05, WHITE, 4, 1.2)

    # Banded lower floors below the tower.
    m.prism(base, 12.64, 47.66, curtain("48626e"), "c9bda8")
    m.cap(base[::-1], 12.64, TIMBER)
    ribbon(m, base, base, 12.64, 47.66, 10, WHITE, 1.05, .2, far=1)
    if m.detail:
        bond(m, base, base, 12.64, 47.66, 10, 9.4, .5, WHITE, .18)
    for i in (2, 3):
        m.walls(base)[i].panel(m.walls(base)[i].length/2, 12.2, m.walls(base)[i].length, 1.3, WHITE, .3)
    props(m, base, -9, 12.64, (0, 0, 4, 5), 1.15)

    # Roof pavilion and the plant room behind the hotel pool.
    upper = [(-10, -52), (26, -52), (26, -29), (17, -33), (-9, -36)]
    m.prism(upper, 47.5, 55.6, glass("3a4c55"), "bfb39e")
    for w in m.walls(upper):
        n = max(2, round(w.length/6))
        for k in range(n):
            w.panel((k+.5)*w.length/n, 47.5, .7, 8.1, RUST, .12)
        w.panel(w.length/2, 54.7, w.length, .9, WHITE, .2)
        w.panel(w.length/2, 51.1, w.length, .5, WHITE, .16)
    mechanical(m, 8, -42, 55.6, 21, 12, 5, "d2c2a3", "ded2b9")
    roof_pool(m, 6, -60.4, 47.5, 26, 6.2, "e1d6bd")
    garden(m, (-18.5, -66), (-18.5, -42), 47.5, 4)
    garden(m, creek[2], creek[4], 47.55, 2)
    garden(m, spot(-27, -21), spot(8, -21), 47.66, 6, 2.2)

    # Offices. Only the southeast face slopes, so the northwest edge stays plumb.
    z, top = 60.8, 172.4
    office = plate(-30, 30, -23, 23)
    office_top = plate(-29, 30, -23, 13)
    m.prism(plate(-21, 24, -15, 13), 47.66, z, glass("2f454f"), cap=False)
    props(m, base, 47.66, z, (3, 4, 3, 4), .95)
    m.cap(office[::-1], z, TIMBER)
    m.prism(office, z, top, curtain("5b8299"), "c4bcae", roof=office_top)
    ribbon(m, office, office_top, z, top, 27, WHITE, .95, .17, far=1)
    if m.detail:
        ribbon(m, office, office_top, z-.62, top-.62, 27, RUST, .2, .15)
    bond(m, office, office_top, z, top, 27, 12, .55 if m.detail else .8, WHITE, .16)
    for w in m.walls(office):
        w.panel(w.length/2, z-.5, w.length, 1.3, WHITE, .24)

    # A planted break separates the apartments from the offices.
    homes = plate(-20, 29, -22, 10.5)
    low, high = 181, 288
    m.prism(plate(-14, 24, -16, 5), top, low, glass("354c55"), cap=False)
    props(m, homes, top, low, (2, 4, 2, 4), .85, 1.3, 3.4)
    garden(m, spot(-26.5, -20), spot(-26.5, 9), top, 6, 2.6)
    garden(m, spot(-14, 11.6), spot(12, 11.6), top, 4, 1.8, 2.8)
    m.cap(homes[::-1], low, WHITE)
    m.prism(homes, low, high, curtain("6590a6"), False)
    # Two-storey courses alternate glazed rooms with deep, shaded balconies.
    def shaded(i, j, k):
        # The narrow ends are fully chequered. The long faces have scattered recesses.
        return i in (0, 2) or crc32(f"{i}/{j}/{k}".encode()) % 100 < 38
    bond(m, homes, homes, low, high, 16, 4.6, 2.3, glass("22323b"), .08, fill=shaded)
    ribbon(m, homes, homes, low, high, 16, WHITE, .72, .2, far=1)
    if m.detail:
        ribbon(m, homes, homes, low, high, 32, WHITE, .3, .16)
        bond(m, homes, homes, low, high, 16, 4.6, .85, WHITE, .19, 1)
    for w in m.walls(homes):
        w.panel(w.length/2, low-.4, w.length, 1.1, WHITE, .24)

    # Tall glazed amenity level, raking white columns and a broad timber eave.
    lid = 308.7
    m.prism(homes, high, lid, glass("47697c"), False)
    for i, w in enumerate(m.walls(homes)):
        n = 3 if i % 2 else 2
        step = w.length/n
        for k in range(n):
            a = (k+.5)*step
            m.beam(w.pt(a, high, .35), w.pt(a-step*.17, lid, .35), .62, WHITE, 4)
            m.beam(w.pt(a, high, .35), w.pt(a+step*.17, lid, .35), .62, WHITE, 4)
        w.panel(w.length/2, high-.6, w.length, 1.2, WHITE, .25)
        if m.detail:
            for k in range(1, round(w.length/3.1)):
                w.panel(k*w.length/round(w.length/3.1), high, .16, lid-high, "91a9b3", .08)
            for y in (294.5, 301.5):
                w.panel(w.length/2, y, w.length, .28, "91a9b3", .1)
    eave = plate(-21.7, 30.7, -23.7, 12.2)
    well = plate(-15.5, 24.5, -17.5, 6)
    m.sides(eave, lid, eave, 310.4, washed("d9b98d"))
    m.cap(eave, 310.4, "d8c6a8", (well[::-1],))
    m.cap(eave[::-1], lid, TIMBER)
    # The open roof well holds the plant and the crown terrace's water feature.
    m.sides(well[::-1], 308.75, well[::-1], 310.4, "b9b3a6")
    m.cap(well, 308.75, "b3aa9b")
    x, y = spot(9, -5.5)
    m.box(x, y, 308.75, 15, 20, 1.45, metal("8fa0ac"), -AXIS, top="bfc4c4", bottom=False)
    for t in (4, 14):
        a, b = spot(t, -5.5)
        m.column(a, b, 310.2, 3, .12, "53636e", 12)
    a, b = spot(-9.5, -5.5)
    m.box(a, b, 308.75, 17, 6, .5, "eee9d6", -AXIS, top=water("57baca"), bottom=False)
    for x, y in eave:
        m.light(x, y, 310.42, 2.8, "ff7e59", True)
    for x, y in [(-36, -16), (-24, -33), (-17, -58), (27, -28), (27, 4), (-20, 24)]:
        m.light(x, y, 9.62, 13, "ffd89d")
