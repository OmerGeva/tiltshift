"""Sri Thendayuthapani Temple, 15 Tank Road, Singapore.

+X runs along the front toward the annex, -Y faces Tank Road.
"""
from math import cos, pi, sin
from art import glass, metal, rectangle, warm

PLACE = dict(name="Sri Thendayuthapani Temple", at=[103.84306389, 1.29439444],
             group="attraction", angle=70, view=[-7, -4, 8, 19.25, 59, -48],
             detail=60,
             replace=[[(-23.3, -21.8), (-13.6, -21.8), (-13.6, -25.5), (-.4, -25.5),
                       (-.4, -21.8), (9.2, -21.8), (9.2, 23.3), (-17.4, 23.3),
                       (-17.4, -10.8), (-23.3, -10.8)]],
             lot=dict(ground=[(-24.6, -23), (-16.2, -23), (-16.2, -27.8), (2.2, -27.8),
                              (2.2, -23), (10.4, -23), (10.4, 24.5), (-20.4, 24.5),
                              (-20.4, -9.6), (-24.6, -9.6)], surface="plaza"))

CX = -7                      # gopuram and nave axis
CREAM, TRIM, CORAL = "f1e6d0", "e2cfa6", "c9574c"
GRANITE, GRANITE_LIT, GRANITE_DARK = "56636d", "6e7b84", "414c55"
GOLD_STONE, STEP, ROOF = "d9b065", "c8b490", "b9b2a5"
GOLD = metal("d9a441")
DARK = glass("38434c")
ROOM = warm("f3c886")
HUES = ["e07f90", "5db59a", "6fa3d8", "f0cc69", "ab94cb", "e8926a", "86c48a", "f0b3b2"]


def tone(i):
    return HUES[i % len(HUES)]


def slab(m, x0, y0, x1, y1, z0, z1, tint, top=None, bottom=False):
    m.box((x0+x1)/2, (y0+y1)/2, z0, x1-x0, y1-y0, z1-z0, tint, top=top, bottom=bottom)


def parapet(m, x0, y0, x1, y1, z, h, tint, t=.3):
    slab(m, x0, y0, x1, y0+t, z, z+h, tint)
    slab(m, x0, y1-t, x1, y1, z, z+h, tint)
    slab(m, x0, y0+t, x0+t, y1-t, z, z+h, tint)
    slab(m, x1-t, y0+t, x1, y1-t, z, z+h, tint)


def finial(m, x, y, z, h, tint=GOLD):
    r = h*.28
    if m.detail:
        m.lathe(x, y, [(r*.5, z), (r, z+h*.32), (r*.4, z+h*.6), (0, z+h)], tint, 6)
    else:
        m.column(x, y, z, r, h, tint, 4, upper=0)


def crest(m, wall, s, z, w, h, tint, inner=None, out=.1):
    """Plain horseshoe gable, a simplified nasi arch without a mask or figure."""
    wall.arch(s, z, w, h, tint, out, 6 if m.detail else 3)
    if inner and m.detail:
        wall.arch(s, z, w*.52, h*.58, inner, out+.05, 5)


# ---- gopuram -------------------------------------------------------------

def portal(m):
    """Two dark granite pylons with an open passage between them."""
    for side in (-1, 1):
        def block(near, far, y0, y1, z0, z1, tint, top=None):
            a, b = sorted((CX+side*near, CX+side*far))
            slab(m, a, y0, b, y1, z0, z1, tint, top)
        block(2.1, 6.6, -25.2, -16.8, 1.3, 1.95, GRANITE_DARK, GRANITE)
        block(2.1, 6.25, -24.85, -17, 1.95, 4.05, GRANITE)
        block(2.1, 6.55, -25.15, -16.9, 4.05, 4.5, GRANITE_LIT)
        block(2.1, 5.95, -24.5, -17, 4.5, 8.75, GRANITE)
        # Cream jambs carry the passage up to the lintel.
        block(1.75, 2.45, -25.3, -16.9, 1.3, 8.5, CREAM)
        if not m.detail:
            continue
        block(2.1, 6.2, -24.75, -17, 5, 5.25, GRANITE_LIT)
        block(2.1, 6.1, -24.65, -17, 5.65, 5.85, GRANITE_LIT)
        block(2.1, 6.2, -24.75, -17, 8.2, 8.5, GRANITE_LIT)
        for t in (2.85, 3.75, 4.7, 5.6):
            x = CX+side*t
            m.box(x, -24.6, 5.85, .36, .3, 2.35, GRANITE_LIT, top=False, bottom=False)
            m.box(x, -24.66, 7.75, .56, .42, .2, GRANITE_LIT)
            m.box(x, -24.95, 1.95, .28, .22, 2.1, GRANITE_DARK, top=False, bottom=False)
        for y in (-23.4, -22, -20.9):
            m.box(CX+side*6.05, y, 5.85, .3, .36, 2.35, GRANITE_LIT, top=False, bottom=False)
        # Tall leaves folded back into the opening.
        for z in range(8):
            m.box(CX+side*1.7, -23.2, 1.5+z*.82, .1, 2.2, .7, "8f2f2b", bottom=False)
    slab(m, CX-1.75, -24.9, CX+1.75, -16.9, 7.9, 8.75, CREAM, bottom=True)
    slab(m, CX-6.35, -25, CX+6.35, -16.6, 8.75, 9.1, GRANITE_DARK, bottom=True)
    slab(m, CX-6.6, -25.25, CX+6.6, -16.35, 9.1, 9.65, "e8b9a2",
         "5fa184", bottom=True)
    if m.detail:
        front, back = m.wall((CX-6.6, -25.25), (CX+6.6, -25.25)), m.wall((CX+6.6, -16.35), (CX-6.6, -16.35))
        for wall in (front, back):
            for i in range(10):
                crest(m, wall, .7+i*1.311, 9.02, .72, .98, tone(i*3+2), "e8d9a8", .09)


def pavilion(m, x, y, z, w, d, h, i, dome):
    """One miniature shrine on a tier. Its bright roof sits over dark niches."""
    if not m.detail:
        m.box(x, y, z, w, d, h*.62, tone(i), bottom=False, top=False)
        m.prism(rectangle(x, y, w*1.1, d*1.1), z+h*.62, z+h, tone(i+3),
                roof=rectangle(x, y, w*.5, d*.5))
        return
    m.box(x, y, z, w, d, h*.12, tone(i+1), bottom=False)
    m.box(x, y, z+h*.12, w*.72, d*.72, h*.44, "c0564f" if i % 2 else "4f8aa3",
          top=False, bottom=False)
    for u in (-1, 1):
        for v in (-1, 1):
            m.box(x+u*w*.38, y+v*d*.38, z+h*.12, w*.16, d*.16, h*.44, tone(i), top=False, bottom=False)
    m.box(x, y, z+h*.56, w*1.14, d*1.14, h*.1, tone(i+2))
    if dome:
        m.lathe(x, y, [(w*.42, z+h*.66), (w*.5, z+h*.78), (w*.32, z+h*.92), (0, z+h*1.04)], tone(i), 6)
    else:
        m.prism(rectangle(x, y, w*.96, d*.96), z+h*.66, z+h*.84, tone(i), cap=False,
                roof=rectangle(x, y, w*.86, d*.7))
        m.prism(rectangle(x, y, w*.86, d*.7), z+h*.84, z+h, tone(i),
                roof=rectangle(x, y, w*.7, d*.2))


def tower(m):
    cy, z = -20.8, 9.65
    heights = (2.4, 2.2, 2.05, 1.9, 1.75)
    for k, h in enumerate(heights):
        w, d = 11.9-1.27*k, 7.7-.82*k
        nw, nd = w-1.27, d-.82
        # Stepped core and projecting cornice keep the silhouette at both scales.
        m.box(CX, cy, z, nw-.5, nd-.5, h, "b5706a", top=False, bottom=False)
        m.box(CX, cy, z+h-.32, nw+.42, nd+.42, .32, tone(k*2+1), top="c9a78c")
        uh = h*.88
        for face in (-1, 1):
            y = cy+face*(nd/2+.02)
            for n, t in enumerate((-.44, -.265, -.135, .135, .265, .44)):
                corner = n in (0, 5)
                pavilion(m, CX+t*w, y, z, w*(.125 if corner else .1), .95 if corner else .8,
                         uh*(1 if corner else .93), n if n < 3 else 5-n+k*3, corner)
                if n < 3:
                    continue
            # Central opening on every storey, framed in gold and coral.
            m.box(CX, y+face*.1, z, w*.115, .8, uh*.86, tone(k+3), bottom=False)
            wall = m.wall((CX-1, y+face*.5), (CX+1, y+face*.5)) if face < 0 else \
                m.wall((CX+1, y+face*.5), (CX-1, y+face*.5))
            wall.panel(1, z+.12, w*.062, uh*.6, warm("f1c06b") if k % 2 else DARK, .06)
            if m.detail:
                crest(m, wall, 1, z+uh*.72, w*.125, uh*.42, tone(k+1), "f0dba0", .1)
                for u in (-1, 1):
                    m.lathe(CX+u*w*.082, y+face*.42, [(.17, z), (.2, z+uh*.35), (.13, z+uh*.58), (0, z+uh*.74)],
                            "dcae58", 5)
                ledge = m.wall((CX-nw/2-.21, cy-nd/2-.21), (CX+nw/2+.21, cy-nd/2-.21)) if face < 0 else \
                    m.wall((CX+nw/2+.21, cy+nd/2+.21), (CX-nw/2-.21, cy+nd/2+.21))
                count = 9-k
                for i in range(count):
                    crest(m, ledge, ledge.length*(i+.5)/count, z+h-.38, .5, .6, tone(i+k*2), None, .07)
        for face in (-1, 1):
            x = CX+face*(nw/2+.02)
            for n, t in enumerate((-.2, .2) if k < 4 else (0,)):
                pavilion(m, x, cy+t*d, z, .85, d*.2, uh*.93, n*3+k+2, False)
        z += h
    # Barrel-vaulted shala roof with raised horn gables at both ends.
    m.box(CX, cy, z, 5.3, 2.9, .55, "a04d52", top=False, bottom=False)
    m.box(CX, cy, z+.4, 6, 3.6, .2, tone(3), bottom=True)
    n = 8 if m.detail else 5
    base, rise = z+.6, 1.55
    arc = [(cy-1.65*cos(pi*i/n)*(1+.08*sin(pi*i/n)), base+rise*sin(pi*i/n)) for i in range(n+1)]
    vault = "cf7a5c"
    for (y0, z0), (y1, z1) in zip(arc, arc[1:]):
        m.quad((CX+2.95, y0, z0), (CX+2.95, y1, z1), (CX-2.95, y1, z1), (CX-2.95, y0, z0), vault)
    for side in (-1, 1):
        x = CX+side*3.05
        outer = [(cy+(y-cy)*1.12, base+(q-base)*1.17) for y, q in arc]
        for xx, flip in ((x-.16, False), (x+.16, True)):
            for (y0, z0), (y1, z1) in zip(outer, outer[1:]):
                p = [(xx, cy, base), (xx, y0, z0), (xx, y1, z1)]
                m.tri(*(p[::-1] if flip else p), tone(1))
        for (y0, z0), (y1, z1) in zip(outer, outer[1:]):
            m.quad((x+.16, y0, z0), (x+.16, y1, z1), (x-.16, y1, z1), (x-.16, y0, z0), tone(2))
        m.beam((x, cy, base+rise*1.05), (x+side*.12, cy, 22.85), .2, tone(6), 5, .05)
        if m.detail:
            wall = m.wall((x+.16, cy-1), (x+.16, cy+1)) if side > 0 else m.wall((x-.16, cy+1), (x-.16, cy-1))
            crest(m, wall, 1, base+.1, 1.9, 1.4, tone(3), tone(2), .06)
    for face in (-1, 1):
        wall = m.wall((CX-3, cy-1.8), (CX+3, cy-1.8)) if face < 0 else m.wall((CX+3, cy+1.8), (CX-3, cy+1.8))
        crest(m, wall, 3, base-.1, 1.7, 1.75, tone(2), "ecd79a", .1)
        if m.detail:
            for t in (1.25, 4.75):
                crest(m, wall, t, base-.1, .95, 1.15, tone(1), "ecd79a", .1)
    for i in range(5):
        finial(m, CX-2+i, cy, base+rise-.05, .78)
    # Slim maintenance light mast behind the ridge finials.
    m.beam((CX, cy+.45, base+rise-.2), (CX, cy+.45, 24.4), .055, "c7ccce", 4)
    m.box(CX, cy+.45, 24.2, .95, .12, .12, "c7ccce")
    if m.detail:
        for u in (-1, 1):
            m.box(CX+u*.45, cy+.4, 24.05, .28, .24, .14, warm("fff0cd"))


# ---- halls ---------------------------------------------------------------

def front_range(m):
    x0, y0, x1, y1 = -23, -21.5, 9, -11
    # The passage continues through the range, so its solid is in two parts.
    slab(m, x0, y0, CX-2.45, y1, 0, 8.45, CREAM, ROOF)
    slab(m, CX+2.45, y0, x1, y1, 0, 8.45, CREAM, ROOF)
    parapet(m, x0-.12, y0-.12, x1+.12, y1+.12, 8.45, .6, TRIM)
    slab(m, x0-.2, y0-.18, CX-6, y1+.14, 6.2, 6.42, CORAL)
    slab(m, CX+6, y0-.18, x1+.2, y1+.14, 6.2, 6.42, CORAL)
    street = m.wall((x0, y0), (x1, y0))
    for i, x in enumerate((-20.7, -15.1, 1.1, 6.7)):
        s = x-x0
        if m.detail:
            street.box(s, 1.9, 1.95, .36, .28, CORAL, .16)
            street.box(s, 4, 2.05, .5, .3, CORAL, .22)
            for u in (-.78, .78):
                street.box(s+u, 2.18, .26, .26, 1.82, CORAL, .12)
            street.box(s, 3.45, 1.35, .6, .42, "9d2c31", .3)
        else:
            street.panel(s, 1.9, 1.95, 2.4, CORAL, .06)
        street.panel(s, 2.18, 1.3, 1.6, ROOM if i == 2 else DARK, .1)
        crest(m, street, s, 4.3, 1.45, 1.6, "2f9277", "d7b451", .13)
    if m.detail:
        # The figure groups are deliberately reduced to abstract color bays.
        for a, b in ((x0, CX-6.4), (CX+6.4, x1)):
            for i in range(6):
                street.box(a-x0+(b-a)*(i+.5)/6, 6.42, .2, .22, 1.35, CORAL, .1)
            for i in range(9):
                street.box(a-x0+(b-a)*(.21+.58*i/8), 6.45, .34, .24, .95+.12*(i % 2), HUES[(i*3) % 8], .12)
            street.box((a+b)/2-x0, 7.8, b-a, .34, .16, TRIM, .12)
    # Arched upper windows on the courtyard side and short return.
    side = m.wall((x0, y1), (x0, y0))
    back = m.wall((-17, y1), (x0, y1))
    for wall, count in ((side, 5), (back, 3)):
        for i in range(count):
            s = wall.length*(i+.5)/count
            if m.detail:
                wall.arch(s, 6.5, 1.26, 1.82, GOLD_STONE, .06, 6)
            wall.arch(s, 6.55, .86, 1.5, ROOM if i in (1, 4) else DARK, .11, 6 if m.detail else 3)
    if m.detail:
        side.box(3.2, 2.4, 2, .16, 1.1, "6c5f55", .05)
        side.box(7.4, 2.4, 2, .16, 1.1, "6c5f55", .05)
    for i in range(6 if m.detail else 4):
        n = 5 if m.detail else 3
        finial(m, x0+.1, y0+.5+(y1-y0-1)*i/n, 9.05, .55, GOLD_STONE)


def pillar(m, x, y):
    if m.detail:
        m.box(x, y, .9, .95, .95, .7, GOLD_STONE, bottom=False)
        m.box(x, y, 1.6, .58, .58, 2.55, GOLD_STONE, top=False, bottom=False)
        m.box(x, y, 2.75, .7, .7, .22, "c79a4d")
        m.box(x, y, 4.15, .92, .92, .28, "c79a4d", bottom=True)
        m.box(x, y, 4.43, 1.35, .7, .4, GOLD_STONE, bottom=True)
        m.box(x, y, 4.83, 1.9, .6, .37, GOLD_STONE, bottom=True)
    else:
        m.box(x, y, .9, .7, .7, 4.3, GOLD_STONE, top=False, bottom=False)


def hall(m):
    x0, y0, x1, y1 = -17, -11, 9, 23
    slab(m, x0, y0, x1, y1, 0, .9, STEP, "d4c5a7")
    # Solid boundary walls to the annex and rear. The courtyard side stays open.
    slab(m, x1-.3, y0, x1, y1, .9, 5.2, CREAM)
    slab(m, x0+6, y1-.3, x1-.3, y1, .9, 5.2, CREAM)
    slab(m, x0-.4, y0, x1+.15, y1+.3, 5.2, 6.1, TRIM, ROOF, bottom=True)
    slab(m, x0-.85, y0+.05, x0-.4, y1+.55, 5.45, 5.75, "8a6e5a", bottom=True)
    parapet(m, x0-.4, y0, x1+.15, y1+.3, 6.1, .45, CREAM)
    for i in range(6):
        pillar(m, x0+.55, -8.2+i*5.9)
    for i in range(5):
        if m.detail:
            pillar(m, -12.6, -6.4+i*5.9)
        if i < 4:
            m.light(-18.1, -5.2+i*5.9, 1.5, 3, "ffd08a")
            m.box(-14.8, -5.2+i*5.9, 5.02, .28, 2.2, .1, warm("ffe3b0"), bottom=True)
    for i in range(12 if m.detail else 6):
        n = 11 if m.detail else 5
        finial(m, x0-.25, y0+1+(y1-y0-1.4)*i/n, 6.55, .55, GOLD_STONE)
    # Courtyard steps, two broad flights in one continuous plinth.
    for i in range(3):
        slab(m, x0-.35*(i+1), y0+1.2, x0-.35*i, y1-.2, 0, .68-.23*i, STEP)
    # Granite sanctum below the main vimana, visible through the pillars.
    slab(m, CX-3.6, 9.6, CX+3.6, 19.6, .9, 5.2, GRANITE_LIT, top=False)
    slab(m, CX-3.85, 9.3, CX+3.85, 19.9, 4.3, 4.65, "8b949a")
    if m.detail:
        slab(m, CX-3.85, 9.35, CX+3.85, 19.85, .9, 1.6, GRANITE)
        for i in range(6):
            m.box(CX-3.65, 10.3+i*1.7, 1.6, .24, .4, 2.7, "8b949a", top=False, bottom=False)
        m.wall((CX-3.6, 9.6), (CX+3.6, 9.6)).panel(3.6, 1.3, 1.5, 2.7, warm("eeb060"), .3)


def nave(m):
    x0, y0, x1, y1 = CX-6.2, -17.2, CX+6.2, 9.2
    slab(m, x0, y0, x1, y1, 6.1, 9.7, CREAM, top=False)
    slab(m, x0-.45, y0-.3, x1+.45, y1+.45, 9.7, 10, TRIM, ROOF, bottom=True)
    parapet(m, x0-.2, y0-.05, x1+.2, y1+.2, 10, .4, CREAM)
    for wall, start, count in ((m.wall((x0, y1), (x0, y0)), 0, 10),
                               (m.wall((x1, y0), (x1, y1)), 6.4, 10),
                               (m.wall((x1, y1), (x0, y1)), 0, 6)):
        # Only the part behind the front range stands clear of its roof.
        run = 20 if count == 10 else wall.length
        for i in range(count):
            s = start+run*(i+.5)/count
            if m.detail:
                wall.arch(s, 6.85, 1.32, 2.35, GOLD_STONE, .06, 6)
                wall.box(s+run/count/2, 6.6, .22, .2, 3.1, TRIM, .08)
            wall.arch(s, 6.95, .9, 1.98, ROOM if (i*5+count) % 7 in (1, 3, 4) else DARK, .11,
                      6 if m.detail else 3)
    for y in [y0+.4+(y1-y0-.8)*i/(8 if m.detail else 4) for i in range(9 if m.detail else 5)]:
        for x in (x0, x1):
            finial(m, x, y, 10.4, .5, GOLD_STONE)


def vimana(m, x, y, z, w, h, shift):
    """Stepped sanctum tower under an eight-sided bell-shaped crown."""
    m.box(x, y, z, w, w, h*.12, "d9a48c", bottom=False)
    m.box(x, y, z+h*.12, w*.82, w*.82, h*.24, "b8655f", top=False, bottom=False)
    m.box(x, y, z+h*.36, w*.96, w*.96, h*.07, tone(shift+1), bottom=True)
    m.box(x, y, z+h*.43, w*.55, w*.55, h*.15, tone(shift), top=False, bottom=False)
    for i, (u, v) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))):
        pavilion(m, x+u*w*.36, y+v*w*.36, z+h*.12, w*.2, w*.2, h*.28, i+shift, True)
        if m.detail:
            pavilion(m, x+u*w*.34, y+v*w*.34, z+h*.43, w*.16, w*.16, h*.19, i+shift+3, True)
    m.column(x, y, z+h*.58, w*.39, h*.04, tone(3), 8, phase=pi/8)
    m.lathe(x, y, [(w*.31, z+h*.62), (w*.37, z+h*.72), (w*.29, z+h*.83), (w*.1, z+h*.9)],
            "cf7a5c", 12 if m.detail else 8)
    finial(m, x, y, z+h*.88, h*.12)
    if m.detail:
        half = w*.36
        for i, wall in enumerate(m.walls(rectangle(x, y, half*2, half*2))):
            crest(m, wall, half, z+h*.6, w*.3, h*.26, tone(i+shift+1), "ecd79a", .05)
            crest(m, wall, half, z+h*.14, w*.28, h*.24, tone(i+shift+4), DARK, w*.09)


def steps(m):
    n = 8 if m.detail else 4
    for i in range(n):
        reach = (n-i)*2.4/n
        slab(m, CX-7.2-reach*.75, -25.2-reach, CX+7.2+reach*.75, -20.4, 1.3*i/n, 1.3*(i+1)/n, STEP)
    slab(m, CX-2.45, -20.5, CX+2.45, -11, .9, 1.3, STEP)
    if m.detail:
        for x in (CX-4.7, CX+4.7):
            m.rail([(x, -27.4, 1.0), (x, -25.5, 2.15)], .045, metal("b9bdbd"), 4)
            for y, z in ((-27.4, .1), (-25.5, 1.2)):
                m.beam((x, y, z), (x, y, z+.92), .04, metal("b9bdbd"), 4)


def build(m):
    steps(m)
    front_range(m)
    hall(m)
    nave(m)
    portal(m)
    tower(m)
    vimana(m, CX, 14.8, 6.1, 5.4, 7.5, 0)
    vimana(m, 4.7, 16.4, 6.1, 3.4, 4.7, 2)
    vimana(m, 4.7, 5.6, 6.1, 3.4, 4.7, 5)
    m.light(CX, -23, 6.8, 6, "ffd49a")
        # Mast and ledge lamps wash the painted tiers without glowing surfaces.
    for z, r, d in ((12, 6.5, 5.2), (17, 5.5, 4), (21, 4.5, 3)):
        m.light(CX, -20.8-d, z, r, "ffe2b8")
    for x in (-17.9, 3.9):
        m.light(x, -23.2, 5.5, 5, "ffe0b4")
