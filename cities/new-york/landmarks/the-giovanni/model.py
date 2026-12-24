"""Warm brick wings around a raised garden, with a glass corner on Myrtle Avenue."""
from math import hypot
from zlib import crc32
from art import brick, curtain, glass, leaf, metal, pavers, warm, window

PLACE = dict(name="The Giovanni", at=[-73.9813344, 40.6932636], angle=-2.86,
             group="building", order=120, detail=84, view=[0, -2, 25, 18.2, 54, 142],
             anchor=[-8, 0, 59.5], replace=[[0, 0, 9, 9]])

# City footprint, turned square to Myrtle Avenue.
PODIUM = [(-25.95,-11.6), (-21.95,-11.6), (-21.8,-29.8), (-3.0,-29.8), (-3.0,-26.1),
          (-1.65,-26.1), (-1.65,-18.4), (28.8,-18.4), (28.4,1.3), (27.97,5.8),
          (25.85,20.85), (24.4,21.1), (24.4,23.2), (-25.95,23.2)]
WEST = [(-21.8,-21.4), (-3.1,-21.4), (-3.1,9), (-1.4,9), (-1.4,20), (-21.8,20)]
EAST = [(-3.1,.2), (27.6,.2), (25.4,20), (-1.4,20), (-1.4,9), (-3.1,9)]
SOUTH = [(-21.8,-29.8), (-3.1,-29.8), (-3.1,-21.4), (-21.8,-21.4)]
BASE, STOREY = 8.1, 3.08

BRICK = brick("c6936c")
DARK = "514641"
STRING = "e0c5a5"
COPING = "d9d5ca"
ALLOY = metal("c4d0d1")
TEAL = metal("9fc6c5")
ROOF = "c6bfb0"


def level(k):
    return BASE+STOREY*k


def inset(ring, t):
    """Move each edge inwards by one parapet thickness."""
    out = []
    for i, (x, y) in enumerate(ring):
        (a, b), (c, d) = ring[i-1], ring[(i+1) % len(ring)]
        ux, uy = (x-a)/hypot(x-a, y-b), (y-b)/hypot(x-a, y-b)
        vx, vy = (c-x)/hypot(c-x, d-y), (d-y)/hypot(c-x, d-y)
        k = t/(1+ux*vx+uy*vy)
        out.append((x-(uy+vy)*k, y+(ux+vx)*k))
    return out


def tray(m, ring, deck, top, paint, floor=ROOF, t=.32):
    """A roof deck behind a parapet. Outer faces are drawn separately."""
    inner = inset(ring, t)
    m.cap(inner, deck, floor)
    m.sides(inner[::-1], deck, inner[::-1], top, paint)
    m.cap(ring, top, COPING, [inner])


def skin(w, a, b, z, top, paint):
    w.panel((a+b)/2, z, b-a, top-z, paint, 0)


def punched(m, w, a, b, low, high, seed, module=4.4):
    """Wide and narrow windows alternate. The same rooms glow at both scales."""
    n = max(1, round((b-a)/module))
    step = (b-a)/n
    for k in range(low, high):
        z = level(k)
        w.panel((a+b)/2, z-.1, b-a, .17, STRING, .05)
        for j in range(n):
            for part, (at, size) in enumerate(((.34,.53), (.81,.21))):
                s, width = a+step*(j+at), step*size
                key = crc32(f"{seed}/{k}/{j}/{part}".encode()) % 19
                pane = window("708592") if key in (2,9) else warm("667a86") if key == 13 else (
                    glass("4e6878") if key % 3 else glass("617d8b"))
                w.panel(s, z+.78, width, 1.82, pane, .06)
                if not m.detail:
                    continue
                w.panel(s, z+.66, width+.12, .12, COPING, .1)
                for q in ((-1/6,1/6) if part == 0 else ()):
                    w.panel(s+q*width, z+.78, .07, 1.82, ALLOY, .1)
                if part:
                    w.panel(s, z+.2, width, .34, "554d48", .08)


def glazed(m, w, a, b, low, high, tint="668b9e"):
    skin(w, a, b, level(low), level(high), curtain(tint))
    for k in range(low, high+1):
        w.panel((a+b)/2, level(k)-.3, b-a, .62, TEAL, .07)
    n = max(2, round((b-a)/1.55))
    for j in range(n+1):
        if m.detail or j in (0, n):
            w.panel(a+.05+(b-a-.1)*j/n, level(low), .1, level(high)-level(low), ALLOY, .11)


def balcony(m, w, s, width, z, depth):
    """A thin slab with a pale glazed guard."""
    if not m.detail:
        a, b = s-width/2, s+width/2
        m.quad(w.pt(a,z+.1,depth), w.pt(b,z+.1,depth), w.pt(b,z+.1), w.pt(a,z+.1), COPING)
        w.panel(s, z-.12, width, .22, COPING, depth)
        w.panel(s, z+.1, width, 1.02, glass("9fb9bd"), depth)
        return
    w.box(s, z-.12, width, depth, .22, COPING, depth/2)
    w.panel(s, z+.1, width, 1.02, glass("9fb9bd"), depth)
    w.box(s, z+1.08, width, .07, .06, ALLOY, depth)
    for sign in (-1, 1):
        u, v = w.xy(s+sign*width/2, 0), w.xy(s+sign*width/2, depth)
        m.quad((*u,z+.1), (*v,z+.1), (*v,z+1.12), (*u,z+1.12), glass("9fb9bd"))
        m.quad((*v,z+.1), (*u,z+.1), (*u,z+1.12), (*v,z+1.12), glass("9fb9bd"))


def shopfront(m, w, a, b, n, seed):
    step = (b-a)/n
    for j in range(n):
        s, width = a+step*(j+.5), step*.76
        w.panel(s, .45, width, 4.9, warm("73858a") if (j+seed) % 3 else glass("506670"), .07)
        w.panel(s, 5.35, width, .8, "85a3a7", .13)
        if m.detail:
            for q in (-.25, 0, .25):
                w.panel(s+q*width, .45, .09, 4.9, ALLOY, .12)
            w.panel(s, 3.6, width, .1, ALLOY, .14)
            w.panel(s, .3, width+.1, .16, COPING, .14)


def podium(m):
    walls = m.walls(PODIUM)
    m.sides(PODIUM, -3.4, PODIUM, BASE+.85, DARK)
    tray(m, PODIUM, BASE, BASE+.85, DARK, "b9b1a3")
    north, west = walls[12], walls[13]
    for w in (north, west):
        w.panel(w.length/2, BASE+.42, w.length, .43, COPING, .08)
    shopfront(m, north, 1.2, north.length-1, 7, 0)
    shopfront(m, west, 1, west.length-1, 5, 1)
    # A modest blank canopy beside the recessed Fleet Place frontage.
    entry = walls[1]
    entry.box(4, 4.0, 6, 2.4, .32, metal("aab4b4"), 1.2)
    entry.panel(4, 1.1, 4.8, 2.8, warm("8b8d85"), .07)
    m.light(*entry.xy(4, 1.4), 3.8, 4, "ffcf98")


def garden(m):
    """Residents' deck, glazed pavilion and planting above the garage."""
    m.box(13.1, -9.0, BASE, 28.6, 17.8, .45, pavers("b8aa98"), bottom=False)
    m.prism([(14,-18), (28.35,-18), (28.2,-10.9), (14,-10.9)], BASE, 10.8, "9a8d80", "cdbda2")
    m.box(7.6, -9.2, 8.55, 7.6, 4.2, 2.35, glass("6e8b93"), top=metal("a6b2b3"))
    for x, y, w, d in ((14,-2.6,26,1.2), (21,-6.0,13,1.0), (1.2,-13.5,1.1,7)):
        m.box(x, y, 8.55, w, d, .55, "81766b", top=False, bottom=False)
        m.box(x, y, 9.1, w-.15, d-.15, .5, leaf("66794d"), bottom=False)
    if m.detail:
        for j in range(5):
            m.box(3.5+j*1.9, -5.0, 8.56, .7, 1.8, .4, "e4e0d6", bottom=False)
        for x in (3.5, 6.5, 10):
            m.column(x, -15.6, 8.56, .65, .7, "d8d2c5", 8)


def roof(m):
    # Stair rooms for the private roof terraces.
    for x, y, w, d in ((1.4,15.1,3.2,3.7), (15.1,15.1,3.6,3.7), (21.1,14.6,3.5,3.4),
                       (4.6,6.0,3.1,3.6), (14.0,6.0,3.2,3.6), (23.7,5.4,3.3,3.6)):
        m.box(x, y, 42, w, d, 2.95, "dcd9d0", top="edebe4", bottom=False)
    for x, y, w, d in ((-13.4,15.4,3.4,3.7), (-5.2,11.2,2.8,3.6), (-16.1,5.4,3.6,3.5),
                       (-16.1,-6.5,3.6,3.6), (-16.1,-15.9,3.6,3.7)):
        m.box(x, y, 48.2, w, d, 2.8, "dcd9d0", top="edebe4", bottom=False)
    # Terrace dividers visible in the roof survey.
    for x, y, w, d in ((-17.6,9.7,7,.18), (-17.6,-.4,7,.18), (-17.6,-10.4,7,.18),
                       (-13.9,-1.8,.18,23)):
        m.box(x, y, 48.2, w, d, 1.75, "aaa69c", bottom=False)
    if m.detail:
        for x, y, w, d in ((9.9,14.4,.12,9), (18.3,14.4,.12,9), (11.2,4.6,.12,7.4),
                           (20.3,4.6,.12,7.4), (12,10.1,25,.12), (3.4,16,.12,6)):
            m.box(x, y, 42, w, d, 1.45, "8d8a83", bottom=False)
    # Open screen around the plant, with a round cooling tower rising above it.
    screen = [(-12.6,-13.2), (-3.35,-13.2), (-3.35,8.9), (-12.6,8.9)]
    m.sides(screen, 48.2, screen, 55.3, metal("a9b5b8"))
    tray(m, screen, 52.4, 55.3, metal("929fa3"), "aaa99f", .22)
    for w in m.walls(screen):
        for k in range(1, 7):
            if m.detail or k in (3, 6):
                w.panel(w.length/2, 48.2+k, w.length, .12, metal("d2d9d8"), .06)
    m.column(-8, -9.4, 52.4, 2.75, 5.2, metal("8c979a"), 20, cap="7a8588")
    m.column(-8, -9.4, 57.6, 2.4, .7, metal("a6b0b1"), 20, 1.2, cap="555f63")
    m.box(-5.7, 4.4, 52.4, 2.0, 5.3, 2.1, metal("5fa196"), bottom=False)
    m.box(-9.9, 5.5, 52.4, 2.4, 2.6, 1.7, "a88573", bottom=False)
    m.box(-7.7, -1.6, 52.4, 3.6, 2.8, 2.5, metal("b6bcba"), bottom=False)
    if m.detail:
        m.box(-9.9, 1.6, 52.4, 2.4, 2.4, 1.7, "a88573", bottom=False)
        for y in (-5.4, 2.2):
            m.box(-7.97, y, 54.9, 8.8, .2, .25, COPING)


def build(m):
    podium(m)
    garden(m)
    roof(m)

    w = m.walls(WEST)
    guard = glass("93b2bc")
    top = level(13)
    # South penthouse, courtyard, link and the two streets.
    glazed(m, w[0], 0, w[0].length, 9, 13)
    skin(w[0], 0, w[0].length, top, 50.2, guard)
    skin(w[1], 0, w[1].length, BASE, 50.2, BRICK)
    punched(m, w[1], .5, 21.2, 0, 13, 2)
    punched(m, w[1], 21.8, 30.2, 11, 13, 6)
    skin(w[2], 0, w[2].length, 42, 50.2, BRICK)
    glazed(m, w[3], 0, w[3].length, 11, 13)
    skin(w[3], 0, w[3].length, top, 50.2, guard)
    skin(w[4], 0, 11.6, BASE, level(11), BRICK)
    punched(m, w[4], .1, 11.4, 0, 11, 1)
    glazed(m, w[4], 0, 11.6, 11, 13)
    glazed(m, w[4], 11.6, w[4].length, 0, 13)
    skin(w[4], 0, w[4].length, top, 50.2, guard)
    glazed(m, w[5], 0, 4.4, 0, 13)
    skin(w[5], 0, 4.4, top, 50.2, guard)
    skin(w[5], 4.4, 36.4, BASE, 50.2, BRICK)
    punched(m, w[5], 4.7, 36.2, 0, 13, 3)
    skin(w[5], 36.4, w[5].length, BASE, level(9), BRICK)
    punched(m, w[5], 36.6, 41.2, 0, 9, 8)
    glazed(m, w[5], 36.4, w[5].length, 9, 13)
    skin(w[5], 36.4, w[5].length, top, 50.2, guard)
    tray(m, WEST, 48.2, 50.2, "b9a78f")

    e = m.walls(EAST)
    skin(e[0], 0, e[0].length, BASE, 43, BRICK)
    punched(m, e[0], .6, e[0].length-.4, 0, 11, 4)
    skin(e[1], 0, e[1].length, BASE, 43, BRICK)
    punched(m, e[1], 5, 14.5, 0, 11, 7)
    n = e[2].length
    glazed(m, e[2], 0, 3.2, 0, 11)
    skin(e[2], 0, 3.2, level(11), 43, guard)
    skin(e[2], 3.2, n, BASE, 43, BRICK)
    punched(m, e[2], 3.4, n-.1, 0, 11, 5)
    tray(m, EAST, 42, 43, "b9a78f")

    s = m.walls(SOUTH)
    for i, seed in ((0,9), (1,10), (3,11)):
        skin(s[i], 0, s[i].length, BASE, 36.7, BRICK)
        punched(m, s[i], .3, s[i].length-.3, 0, 9, seed)
    tray(m, SOUTH, 35.85, 36.7, "b9a78f")

    # A shallow course lines up the two lower brick floors on Myrtle Avenue.
    for wall, a, b in ((w[4],0,11.6), (e[2],3.2,n)):
        wall.box((a+b)/2, level(2)-.12, b-a, .5, .3, COPING, .25)
    # Balconies face the garden.
    for k in range(1, 11):
        for x in (6.6, 10.6, 18.9, 23.9):
            balcony(m, e[0], x, 3.7, level(k), 1.45)
    for k in range(1, 13):
        balcony(m, w[1], 15.4, 3.9, level(k), 1.35)
        if k < 9:
            balcony(m, w[1], 3.6, 5.2, level(k), 1.35)
            balcony(m, s[1], 5.2, 4.8, level(k), 1.35)
