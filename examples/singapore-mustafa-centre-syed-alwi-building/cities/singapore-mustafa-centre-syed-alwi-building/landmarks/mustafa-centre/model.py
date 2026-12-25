"""The original Mustafa Centre wing at 145 Syed Alwi Road, Singapore."""
from math import cos, pi, sin
from art import ashlar, brick, glass, metal, pavers, rectangle, warm

W, FRONT, BACK = 49.8, -13.99, 13.99
PLAN = [(-W, FRONT), (W, FRONT), (W, 11.9), (44.3, 11.9), (44.3, BACK),
        (-46.16, BACK), (-46.16, 11.9), (-W, 11.9)]

# The adjoining shophouse at 137 is a separate building. Hold the mask .8 m
# inside the machine-inferred party wall so that neighbor stays on the map.
MASK = [(max(x, -W+.8), y) for x, y in PLAN]

PLACE = dict(name="Mustafa Centre", at=[103.8552875161, 1.3101619936],
             group="attraction", angle=-42.007, view=[6, -4, 7, 18.95, 58, 24],
             detail=60, replace=[MASK],
             lot=dict(ground=[-50.1, -14.5, 50.1, 14.3], surface="plaza"))

PLASTER = "e5cbb0"
GROOVE = "bd9f86"
TRIM = "efdcc5"
GRANITE = ashlar("665d58")
GRANITE_LIGHT = ashlar("8b8078")
SHADOW = "39373a"
GREEN = metal("28705f")
TEAL = glass("4d9a90")
BLUE = glass("26405a")
SHOP = glass("353c40")
STEEL = metal("b9bbb8")
AWNING = "3d4043"
SIGN = metal("2f8a68")
ROOF = "a7a39b"
PLANT = metal("b4b8b7")

BAYS, BAY = 12, 8.1
LEFT = -BAYS*BAY/2
SOFFIT, BAND, WALL, TOP = 4.3, 8.25, 9.55, 17.4
DECK = 16.55
SHOPLINE, GLASSLINE, WALLLINE = -10.6, -12.72, -13.2


def plan(front):
    return [(x, front if y == FRONT else y) for x, y in PLAN]


def shell(m):
    m.prism(plan(SHOPLINE), -.3, SOFFIT, PLASTER, cap=False)
    m.prism(plan(GLASSLINE), SOFFIT, BAND, PLASTER, cap=False, bottom=True)
    m.prism(plan(WALLLINE), BAND, DECK, PLASTER, cap=ROOF, bottom=True)
    # Covered walk behind the columns.
    m.box(0, (FRONT+SHOPLINE)/2, 0, 2*W, SHOPLINE-FRONT, .1, pavers("9b5d4c"), bottom=False)


def cornices(m):
    """Dark stone over the columns, then the pale cove that ends the wall."""
    for z, h, out, tint in ((BAND, .42, -13.5, GRANITE), (BAND+.42, .4, -13.72, GRANITE),
                            (BAND+.82, .48, FRONT, GRANITE_LIGHT)):
        m.box(0, (out-13)/2, z, 2*W, -13-out, h, tint)
    for z, h, out in ((15.72, .42, -13.42), (16.14, .5, -13.68), (16.64, .76, FRONT)):
        m.box(0, (out-13)/2, z, 2*W, -13-out, h, TRIM)
    # The other three parapets.
    m.box(0, BACK-.17, DECK, 90.46, .34, TOP-DECK, PLASTER, bottom=False)
    for x, w in ((-W+1.82, 3.64), (W-2.75, 5.5)):
        m.box(x, 11.73, DECK, w, .34, TOP-DECK, PLASTER, bottom=False)
    for x in (-45.99, 44.13):
        m.box(x, 12.77, DECK, .34, 2.1, TOP-DECK, PLASTER, bottom=False)
    for x in (-W+.17, W-.17):
        m.box(x, -.72, DECK, .34, 24.56, TOP-DECK, PLASTER, bottom=False)


def columns(m):
    for i in range(BAYS+1):
        x = LEFT+i*BAY
        m.box(x, -13.3, 0, .86, .86, 6.95, GRANITE, top=False, bottom=False)
        # Flared, leaf-like capital under the stone band.
        m.prism(rectangle(x, -13.32, .84, .84), 7.05, BAND, GRANITE_LIGHT, cap=False,
                roof=rectangle(x, -13.36, 1.24, 1.2))
        if m.detail:
            m.box(x, -13.3, 0, 1.12, 1.12, .55, GRANITE_LIGHT, bottom=False)
            for z in (6.72, 6.95):
                m.box(x, -13.3, z, 1.04, 1.04, .13, GRANITE_LIGHT)
            for u in (-.28, 0, .28):
                m.quad((x+u-.07, -13.78, 7.1), (x+u+.07, -13.78, 7.1),
                       (x+u*1.4+.1, -14.0, BAND-.02), (x+u*1.4-.1, -14.0, BAND-.02), GRANITE)


def shopfront(m):
    front = m.wall((-W, SHOPLINE), (W, SHOPLINE))
    upper = m.wall((-W, GLASSLINE), (W, GLASSLINE))
    for i in range(BAYS):
        s = LEFT+W+(i+.5)*BAY
        x = s-W
        garage = i == BAYS-1
        if garage:
            # Car park entry beside the corner block.
            front.panel(s, .1, 6.7, 3.0, "1f2124", .06)
            m.box(x, -12.4, 3.15, 7.1, .3, .7, GRANITE_LIGHT)
        else:
            front.panel(s, .1, 7.1, 3.8, SHOP, .06)
            for k in range(4):
                if (i*5+k*3+i//3) % 7 < 3:
                    front.panel(s-2.61+k*1.74, .45, 1.5, 2.45, warm("d9b98a"), .1)
            if m.detail:
                for k in range(5):
                    front.panel(s-3.48+k*1.74, .1, .09, 3.8, STEEL, .14)
                front.panel(s, 2.98, 7.0, .1, STEEL, .15)
        upper.panel(s, SOFFIT+.1, 7.15, BAND-SOFFIT-.1, BLUE, .05)
        for k in range(6):
            for r in range(3):
                if (i*17+k*7+r*11+i*k) % 29 < 2:
                    upper.panel(s-2.95+k*1.18, SOFFIT+.2+r*1.3, 1.04, 1.14, warm("8b8b7c"), .09)
        if m.detail:
            for k in range(1, 6):
                upper.panel(s-3.54+k*1.18, SOFFIT+.1, .07, BAND-SOFFIT-.1, SHADOW, .12)
            for r in (1, 2):
                upper.panel(s, SOFFIT+.12+r*1.3, 7.1, .07, SHADOW, .13)
        if not garage:
            awning(m, x)
    entrance(m, LEFT+(BAYS-1.5)*BAY)
    sign = m.wall((LEFT+(BAYS-3)*BAY, -13.05), (LEFT+(BAYS-2)*BAY, -13.05))
    sign.box(BAY/2, 4.42, 7.0, .3, 1.5, SIGN)
    # Small pools under the canopy, spaced between dark bays.
    for i in (1, 4, 7, 10):
        m.light(LEFT+(i+.5)*BAY, -13.2, 2.9, 5.2, "ffd09a")


def awning(m, x):
    a, b = x-3.55, x+3.55
    y0, y1, z0, z1 = -12.95, -14.45, 4.28, 3.4
    m.quad((a, y1, z1), (b, y1, z1), (b, y0, z0), (a, y0, z0), AWNING)
    m.quad((a, y0, z0-.05), (b, y0, z0-.05), (b, y1, z1-.05), (a, y1, z1-.05), AWNING)
    m.quad((a, y1, z1-.42), (b, y1, z1-.42), (b, y1, z1), (a, y1, z1), AWNING)
    if m.detail:
        m.quad((a, y1-.02, z1-.03), (b, y1-.02, z1-.03), (b, y1-.02, z1+.05), (a, y1-.02, z1+.05), STEEL)
        for e, f in ((a, -1), (b, 1)):
            p = [(e, y0, z0), (e, y1, z1), (e, y0, z1)]
            m.tri(*(p if f < 0 else p[::-1]), AWNING)


def entrance(m, x):
    """Steel half-round frame over the main doors. Its panel stays blank."""
    n = 16 if m.detail else 10
    y, z, r = -13.62, 4.42, 2.45
    ring = [(x+r*cos(pi*i/n), z+r*sin(pi*i/n)) for i in range(n+1)]
    for (a, b), (c, d) in zip(ring, ring[1:]):
        m.tri((x, y, z), (a, y, b), (c, y, d), SHADOW)
        if m.detail:
            m.beam((a, y-.08, b), (c, y-.08, d), .16, STEEL, 6)
        else:
            k = .9
            m.quad((x+(a-x)*k, y-.08, z+(b-z)*k), (a, y-.08, b), (c, y-.08, d),
                   (x+(c-x)*k, y-.08, z+(d-z)*k), STEEL)
    m.box(x, y, z-.14, 5.2, .34, .16, STEEL)
    for u in (-2.3, 2.3):
        m.column(x+u, -13.75, 0, .17, 3.72, STEEL, 10 if m.detail else 5)


def windows(m):
    """Paired round-headed openings with a small diamond between each pair."""
    face = m.wall((-W, WALLLINE), (W, WALLLINE))
    for i in range(BAYS):
        s = LEFT+W+(i+.5)*BAY
        spots = (-2.55, 0, 2.55) if i == BAYS-1 else (-1.75, 1.75)
        for row, z in enumerate((9.98, 13.02)):
            for k, u in enumerate(spots):
                on = (i*11+k*5+row*7) % 13 < 2
                pane = warm("93a48f") if on else TEAL
                if m.detail:
                    face.arch(s+u, z-.08, 1.76, 2.56, GREEN, .05, 10)
                    face.arch(s+u, z, 1.56, 2.38, pane, .09, 10)
                    face.panel(s+u, z, .09, 2.36, GREEN, .13)
                    for v in (-.4, .4):
                        face.panel(s+u+v, z, .045, 2.0, GREEN, .125)
                    for h in (.5, 1.02, 1.56):
                        face.panel(s+u, z+h, 1.52, .055, GREEN, .135)
                    face.box(s+u, z-.2, 1.94, .2, .12, TRIM, .08)
                else:
                    face.arch(s+u, z, 1.62, 2.42, pane, .09, 4)
            if m.detail:
                for a, b in zip(spots, spots[1:]):
                    c, h, r = s+(a+b)/2, z+1.3, .27
                    tip = face.pt(c, h, .2)
                    rim = [face.pt(c+r*cos(pi*q/2), h+r*sin(pi*q/2), .03) for q in range(4)]
                    for q in range(4):
                        m.tri(tip, rim[q], rim[(q+1) % 4], GRANITE_LIGHT)
    if m.detail:
        for z in (10.55, 11.45, 12.62, 13.6, 14.5, 15.45):
            face.panel(W, z, 2*W, .075, GROOVE, .028)


def rear(m):
    """Plain service elevation. Its opening layout is an estimate."""
    back = m.wall((44.3, BACK), (-46.16, BACK))
    for i in range(11):
        s = 4.2+i*8.2
        for row, z in enumerate((5.6, 9.9, 13.3)):
            back.panel(s, z, 4.8, 1.35, TEAL, .05)
            if (i*7+row*5) % 11 < 2:
                back.panel(s-1.2, z+.06, 1.45, 1.22, warm("93a48f"), .09)
            if m.detail:
                for u in (-2.4, -.8, .8, 2.4):
                    back.panel(s+u, z, .08, 1.35, GREEN, .13)
                back.box(s, z-.14, 5.0, .2, .14, TRIM, .08)
        if i in (3, 5, 9):
            back.panel(s, 1.9, 4.8, 1.0, SHOP, .05)
        if i % 3 == 1:
            back.panel(s, 0, 3.6, 3.2, metal("77797a"), .05)
        if m.detail:
            back.box(s+4.1, 0, .5, .3, DECK, PLASTER, .12)
    for a, b in (((W, FRONT+.8), (W, 11.9)), ((-W, 11.9), (-W, FRONT+.8))):
        side = m.wall(a, b)
        side.panel(side.length/2+1.2, 0, side.length-2.4, .9, GRANITE_LIGHT, .04)
        if m.detail:
            for z in (9.4, 13):
                side.panel(side.length/2, z, side.length, .09, GROOVE, .03)
    back.panel(back.length/2, 0, back.length, .9, GRANITE_LIGHT, .03)
    if m.detail:
        for z in (4.45, 8.75, 12.35):
            back.panel(back.length/2, z, back.length, .12, GROOVE, .03)


def roof(m):
    """Low, set-back plant. No permitted overhead view fixes its layout."""
    m.box(33, 6.6, DECK, 7.2, 5.2, 2.9, PLASTER, top=ROOF, bottom=False)
    m.box(-31, 7.2, DECK, 5.6, 4.4, 2.5, PLASTER, top=ROOF, bottom=False)
    for x in (-15.5, -10.5, 5.5, 10.5):
        m.box(x, 6.4, DECK+.25, 3.6, 2.3, 1.45, PLANT, bottom=False)
        if m.detail:
            for u in (-.85, .85):
                m.column(x+u, 6.4, DECK+1.7, .66, .16, metal("6d7374"), 12)
            for v in (-.9, .9):
                m.box(x, 6.4+v, DECK, 3.7, .18, .25, SHADOW, bottom=False)
    m.box(33, 6.6, DECK+2.9, 7.6, 5.6, .16, TRIM)
    m.box(-31, 7.2, DECK+2.5, 6.0, 4.8, .16, TRIM)
    m.box(-2.5, 6.4, DECK+.3, 20, .45, .3, PLANT)
    if m.detail:
        m.wall((29.4, 4.0), (36.6, 4.0)).panel(2, 0+DECK, 1.1, 2.1, GREEN, .05)
        for x in (-40, -20, 0, 20, 40):
            m.box(x, -3, DECK, .12, 17, .05, "8b8882", bottom=False)


def build(m):
    shell(m)
    cornices(m)
    columns(m)
    shopfront(m)
    windows(m)
    rear(m)
    roof(m)
