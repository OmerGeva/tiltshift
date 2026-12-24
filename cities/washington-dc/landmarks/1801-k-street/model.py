"""The layered blue glass envelope of 1801 K Street, at 18th Street NW."""
from zlib import crc32

from art import glass, metal, window, warm, clear_glass

PLACE = dict(
    name='1801 K Street',
    at=[-77.0421117, 38.9032332],
    angle=0,
    group='attraction',
    order=240,
    detail=60,
    replace=[[0, 0, 4, 4]],
    view=[2, -8, 18, 17.75, 53, -38],
)

FLOOR = 3.416
SHOP = 8.0                  # Two recessed storefront floors.
TOP = SHOP+10*FLOOR         # 42.16 m, the survey's median roof.
LIP = SHOP+8*FLOOR+.95      # Parapet of the projecting glass sheets.
COURT = SHOP+2*FLOOR
PENT = 50.3
BAY = 1.55

vision = glass("5a939f")
upper = glass("4c838f")
spandrel = glass("406f7b")
shop = glass("39535c")
dark = glass("33444d")
silver = metal("c3ced1")
rail = metal("d9dcda")
soffit = metal("8d9799")
panel = "b4b8b6"
gravel = "c3b498"
white = "deddd6"

# The main shell stands behind four glass sheets with open corners.
SHELL = [(-10.5,-52.3),(19.44,-52.3),(19.44,-51.11),(21,-51.11),(21,41.08),
         (19.44,41.08),(19.44,42.25),(-31.59,42.25),(-31.59,41.08),(-32.9,41.08),
         (-32.9,13),(-1.85,13),(-1.85,-24.88),(-14,-24.88),(-14,-38),(-10.5,-38)]
STREET = range(10)
# Plan of each sheet, then the edge that faces the street.
SHEETS = [
    ([(-10.5,-54.2),(19.44,-54.2),(19.44,-52.3),(-10.5,-52.3)], 0),
    ([(21,-51.11),(22.89,-51.11),(22.89,41.08),(21,41.08)], 1),
    ([(-31.59,42.25),(19.44,42.25),(19.44,44.12),(-31.59,44.12)], 2),
    ([(-34.74,13),(-32.9,13),(-32.9,41.08),(-34.74,41.08)], 3),
]


def noise(*key):
    """A repeatable value from zero to one, even for neighboring rooms."""
    return crc32(repr(key).encode())/2**32


def glazing(m, w, seed, z, floors, pane):
    """Tall clear lights over shallow spandrels, with a few occupied rooms."""
    n = max(1, round(w.length/BAY))
    step = w.length/n
    for f in range(floors):
        base = z+f*FLOOR
        if m.detail:
            w.panel(w.length/2, base, w.length, .86, spandrel, .03)
        i = 0
        while n > 3 and i < n:
            run = min(n-i, 1+int(noise(seed,f,i,3)*3))
            if noise(seed,f,i) < .13:
                tint = ("749fa4","82a19e","6d9aa3")[int(noise(seed,f,i,5)*3)]
                w.panel(step*(i+run/2), base+.98, step*run-.1, 2.24, window(tint), .045)
            i += run
        if m.detail:
            for h in (.86, FLOOR-.05):
                w.panel(w.length/2, base+h, w.length, .07, silver, .07)
    if m.detail:
        for i in range(n+1):
            s = min(max(i*step, .05), w.length-.05)
            w.panel(s, z, .085, floors*FLOOR, silver, .085)


def punched(m, w, z, floors):
    """Plain panel walls above the alley and light court."""
    n = max(1, round(w.length/3.3))
    for f in range(floors):
        base = z+f*FLOOR+1
        if m.detail:
            w.row(n, base, 1.7, 2.05, dark, .5)
        else:
            w.panel(w.length/2, base+.3, w.length-1.4, 1.05, dark)


def storefront(m, w, seed):
    n = max(1, round(w.length/3.1))
    step = w.length/n
    for i in range(n):
        if w.length > 3 and noise(seed,i,8) < .3:
            w.panel(step*(i+.5), .75, step-.3, 3.05, warm("7d7466"), .05)
        if m.detail:
            w.panel(step*i+.07, 0, .14, SHOP-.55, silver, .1)
            w.panel(step*(i+.5), 5, .07, 2.4, silver, .08)
    if m.detail:
        w.panel(w.length/2, 0, w.length, .5, "7c8080", .09)
        w.panel(w.length/2, 3.98, w.length, .1, silver, .11)
    w.panel(w.length/2, 4.42, w.length, .56, rail, .12)


def canopy(m, x, y, side):
    """An unlettered glass entrance canopy on slender brackets."""
    out = y+side*3.1
    lo, hi = min(y,out), max(y,out)
    m.box(x, (lo+hi)/2, 4.25, 13, hi-lo, .16, clear_glass("b9d8dc"))
    m.box(x, out, 4.17, 13.2, .16, .32, silver)
    m.box(x, y+side*.12, .1, 6.6, .16, 3.5, warm("a59a80"))
    if m.detail:
        for i in range(6):
            m.box(x-6.4+i*2.56, (lo+hi)/2, 4.05, .12, hi-lo, .2, silver)
        for dx in (-3.3,-1.1,1.1,3.3):
            m.box(x+dx, y+side*.23, .05, .12, .12, 3.6, silver)
    m.light(x, y+side*2.3, 3.5, 7, "ffd3a0")


def shell(m):
    m.cap(SHELL, TOP, gravel)
    walls = m.walls(SHELL)
    for i, w in enumerate(walls):
        c = w.length/2
        if i in STREET and i != 9:
            w.panel(c, -2.5, w.length, SHOP+2.5, shop, 0)
            w.panel(c, SHOP, w.length, TOP-SHOP, upper, 0)
            storefront(m, w, i)
            if w.length > 5:
                # The sheets cover floors three to ten.
                glazing(m, w, 30+i, SHOP+8*FLOOR, 2, upper)
            else:
                for f in range(9):
                    w.panel(c, SHOP+f*FLOOR-.3, w.length, .62, rail, .06)
                    if m.detail:
                        w.panel(c, SHOP+f*FLOOR+.32, .09, FLOOR-.62, silver, .05)
            # Framed white spandrels cap the two set-back floors.
            for z in (SHOP+9*FLOOR-.42, TOP-.55):
                w.box(c, z, w.length, .3, .95 if z > 40 else .7, rail, .04)
                if m.detail and w.length > 5:
                    n = round(w.length/BAY)
                    for j in range(n+1):
                        w.panel(min(max(j*w.length/n,.05),w.length-.05), z,
                                .09, .7, soffit, .215)
        elif i == 9:
            w.panel(c, -2.5, w.length, SHOP+2.5, panel, 0)
            w.panel(c, SHOP, w.length, TOP-SHOP, upper, 0)
            glazing(m, w, 39, SHOP+8*FLOOR, 2, upper)
            w.box(c, TOP-.55, w.length, .3, .95, rail, .04)
        else:
            base = COURT if i in (11,12,14,15) else -2.5
            w.panel(c, base, w.length, TOP-base, panel, 0)
            w.box(c, TOP-.2, w.length, .3, .6, white, -.16)
            first = SHOP if base < 0 else COURT
            if w.length > 5:
                punched(m, w, first, round((TOP-first)/FLOOR))


def sheets(m):
    for k, (ring, face) in enumerate(SHEETS):
        m.prism(ring, SHOP, LIP, vision, "aebfc2", bottom=False)
        for a, b, c in ((0,2,1),(0,3,2)):
            m.tri(*[(*ring[j], SHOP) for j in (a,b,c)], soffit)
        for i, w in enumerate(m.walls(ring)):
            if i == (face+2) % 4:
                continue
            glazing(m, w, k*4+i, SHOP, 8, vision)
            w.panel(w.length/2, SHOP-.02, w.length, .42, silver, .11)
            w.panel(w.length/2, LIP-.13, w.length, .13, silver, .1)


def roof(m):
    # Two-level mechanical penthouse, with an open cooling yard.
    m.box(3.7, 14.4, TOP, 11.1, 34.8, PENT-TOP, white, top=gravel)
    m.box(-11.85, 26.2, TOP, 20, 11.2, PENT-TOP, white, top=gravel)
    m.box(-11.85, 16.9, TOP, 20, 7.4, 4.3, white, top="b7b8b2")
    m.box(3.7, -32.5, TOP, 11.1, 19, PENT-TOP-1.2, white, top="737573")
    m.box(3.7, -13, TOP, 11.1, 20, 3.2, white, top="777f80")
    for x in (-1.72, 9.12):
        m.box(x, -13, TOP+3.2, .26, 20, PENT-TOP-3.2, white)
    for y in (-18.4,-13.1,-7.8):
        m.box(4.2, y, TOP+3.2, 7, 4.7, 3.7, "a8afaf", top="8b9496")
        m.column(4.2, y, TOP+6.9, 1.9, .45, "c9cecc", 14, cap="3f484b")
        if m.detail:
            for a in (0, 1.0472, 2.0944):
                m.box(4.2, y, TOP+7.37, 3.4, .36, .07, "a9b1b0", a)
            m.column(4.2, y, TOP+7.44, .42, .1, silver, 8)
    # Raised curbs around the penthouse roofs.
    if m.detail:
        for x,y,w,d in ((9.13,14.4,.25,34.8),(-6.3,31.68,31.1,.25),
                        (-21.73,26.2,.25,11.2),(-11.85,20.72,20,.25)):
            m.box(x, y, PENT, w, d, .35, white)
        for x,y,w,d in ((9.13,-32.5,.25,19),(-1.73,-32.5,.25,19),
                        (3.7,-41.88,11.1,.25)):
            m.box(x, y, PENT-1.2, w, d, 1.2, white)
    m.box(6.8, 29.2, PENT, 3.3, 2.4, 1, "cbd2d3")
    if m.detail:
        m.box(4.3, -2, TOP+3.2, 4, 2.4, 2.2, "8f999b")
        for y in (-34,-10,14):
            m.box(15.4, y, TOP, 1.1, 1.1, .55, "a9aaa3")


def build(m):
    shell(m)
    sheets(m)
    # Low roof in the rear light court and the narrow alley slot.
    m.box(-7.925, -5.94, -2.5, 12.15, 37.88, COURT+2.5, panel, top="85837c")
    m.box(-12.25, -44.7, -2.5, 3.5, 13.4, COURT+2.5, panel, top="85837c")
    roof(m)
    # A low granite edge carries the sloping 18th Street frontage.
    m.box(21.95, -4, -2.5, 1.5, 84, 3.05, "a5a39c")
    canopy(m, 4, -52.3, -1)
    canopy(m, 4, 42.25, 1)
