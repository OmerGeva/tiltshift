"""A pale metal grid folded around a long slab beside Flatbush Avenue."""
from art import clear_glass, glass, metal, pavers, turf, warm, washed, water, window
from architecture import arcade

PLACE = dict(name="The Brook", at=[-73.98166253, 40.68958284], angle=-27.214,
             group="tower", order=135, detail=84, view=[-3, -2, 90, 17.09, 58, -48],
             anchor=[-3, -2, 175.3], replace=[[-7.59, -5.98, 9, 9]])

# The survey block. Its second edge is the party wall with 1920s neighbours.
SITE = [(-35.2, 16.6), (-35.6, -26.2), (32.7, -26.2), (35.6, -19.5), (-14.5, 26.2)]
PALE, RIM = metal("cbc5ba"), metal("ddd8ce")
BRONZE, PANE = metal("8d7759"), glass("405f74")
DECK, FLOOR = 17.6, 3.258
TERRACE = DECK+42*FLOOR


def at(u, n):
    """Metres southeast along Flatbush Avenue, then out toward its curb."""
    return (.7388*u+.6739*n, -.6739*u+.7388*n)


def north(n, inset):
    return at(-29.1+inset+.25*(n-7.6), n)


def lamp(bay, floor, face):
    """A few occupied homes, the same ones in both levels of detail."""
    k = (bay*73856093 ^ floor*19349663 ^ face*83492791) & 0xffffffff
    k = ((k ^ k >> 13)*1274126177) & 0xffffffff
    k = (k ^ k >> 16) % 100
    return None if k >= 14 else window("566f7f") if k < 4 else warm("5d6a70")


def rib(w, s, z, width, depth, height, tint, *, level=False):
    """The visible front and long returns of a pier or a floor band."""
    a, b, t = s-width/2, s+width/2, z+height
    w.panel(s, z, width, height, tint, depth)
    if not w.model.detail:
        return
    if level:
        w.model.quad(w.pt(a, t, depth), w.pt(b, t, depth), w.pt(b, t), w.pt(a, t), tint)
        w.model.quad(w.pt(a, z), w.pt(b, z), w.pt(b, z, depth), w.pt(a, z, depth), tint)
    else:
        w.model.quad(w.pt(a, z), w.pt(a, z, depth), w.pt(a, t, depth), w.pt(a, t), tint)
        w.model.quad(w.pt(b, z, depth), w.pt(b, z), w.pt(b, t), w.pt(b, t, depth), tint)


def grid(m, plan, z, floors, *, first=0, cap="b8b4aa"):
    """Glazed bays behind projecting piers and floor bands."""
    top = z+floors*FLOOR
    m.prism(plan, z, top, BRONZE, cap)
    for i, w in enumerate(m.walls(plan)):
        if w.length < 1:
            continue
        n = max(1, round((w.length-.7)/(2.36 if m.detail else 4.72)))
        edge = .52 if n > 1 else .4
        step = (w.length-2*edge)/n
        for j in range(n):
            s = edge+(j+.5)*step
            w.panel(s, z, step*.56, top-z, PANE, .05)
            for k in range(floors):
                tint = lamp(j, k+first, i)
                if tint:
                    w.panel(s, z+k*FLOOR+.42, step*.56, FLOOR-1.0, tint, .1)
        for j in range(n+1):
            size = edge+.36 if j in (0, n) else .72
            s = size/2 if j == 0 else w.length-size/2 if j == n else edge+j*step
            rib(w, s, z, size, .34, top-z, PALE)
        for k in range(0, floors+1, 1 if m.detail else 3):
            low = max(z, z+k*FLOOR-.36)
            high = min(top, z+k*FLOOR+.42)
            rib(w, w.length/2, low, w.length, .27, high-low, PALE, level=True)


def parapet(m, plan, z, height, paint, skip=()):
    for i, w in enumerate(m.walls(plan)):
        if i not in skip:
            w.box(w.length/2, z, w.length, .4, height, paint, -.2)


def crown(m, plan, z, top):
    """Folded bronze screens in a pale frame, uplit from the lower rail."""
    roof = top-1.3
    m.prism(plan, z, roof, washed("7b6955"), "aaa79f")
    for w in m.walls(plan):
        n = max(1, round((w.length-.7)/(2.36 if m.detail else 4.72)))
        step = (w.length-1.04)/n
        if m.detail:
            for j in range(n):
                a, b = .52+j*step+.3, .52+(j+1)*step-.3
                for p, q, tint in ((a, (a+b)/2, "6f5e4b"), ((a+b)/2, b, "8b785f")):
                    d, e = (.03, .26) if p == a else (.26, .03)
                    m.quad(w.pt(p, z, d), w.pt(q, z, e), w.pt(q, top-.7, e),
                           w.pt(p, top-.7, d), washed(tint))
        for j in range(n+1):
            size = .88 if j in (0, n) else .5
            s = size/2 if j == 0 else w.length-size/2 if j == n else .52+j*step
            rib(w, s, z, size, .4, top-z-.7, PALE)
        for low, h in ((z, .42), (z+3.2, .34)):
            rib(w, w.length/2, low, w.length, .33, h, PALE, level=True)
        w.box(w.length/2, top-.75, w.length+.3, .75, .75, RIM, .07)
        w.panel(w.length/2, roof, w.length, .56, PALE, .01)
    # Low plant stays below the screen, so it never changes the roofline.
    for u in (-13, -6, 1, 8):
        m.column(*at(u, .8), roof, 1.7, .55, "59656b", 12 if m.detail else 6)


def podium(m, plan, z, top, face):
    """Tall shop and amenity windows between white fins."""
    m.prism(plan, z, top, BRONZE, pavers("c8c0b0"))
    if not m.detail:
        return
    for i, w in enumerate(m.walls(plan)):
        if i == 0:
            continue
        n = max(1, round(w.length/4.75))
        step = w.length/n
        for j in range(n):
            tint = warm("5c6466") if (3*j+2*i+face) % 5 < 2 else PANE
            w.panel(step*(j+.5), z+.75, step*.66, top-z-1.75, tint, .06)
        for j in range(n+1):
            s = min(w.length-.55, max(.55, step*j))
            w.box(s, z, 1.1 if j in (0, n) else .7, .5, top-z-.4, RIM, .25)
        w.box(w.length/2, top-.65, w.length, .62, .65, RIM, .31)


def build(m):
    if m.detail:
        arcade(m, SITE, 7.2, PALE, warm("52493d"), bay=4.75, sides=(1, 2, 3, 4),
               cap=pavers("c5bdad"))
    else:
        m.prism(SITE, 0, 7.2, warm("52493d"), PALE)
    # The upper floors stop short of the sharp street corner, in two steps.
    podium(m, SITE[:2]+[(17.2, -26.2), (24.5, -9.4), SITE[4]], 7.2, 12.5, 0)
    podium(m, SITE[:2]+[(15.1, -26.2), (23.0, -8.0), SITE[4]], 12.5, DECK, 1)

    south, east = at(24.3, -9.9), at(18.3, 7.6)
    notch = [at(14.4, -13.5), at(14.4, -9.9)]
    low, middle = DECK+17*FLOOR, DECK+29*FLOOR
    grid(m, [south, east, north(7.6, 3), north(-13.5, 3), *notch], DECK, 17,
         cap=pavers("c8c0b0"))
    grid(m, [south, east, north(7.6, 8), north(-13.5, 8), *notch], low, 12,
         first=17, cap=pavers("c8c0b0"))
    upper = [south, east, north(7.6, 8), north(-5.5, 8), north(-5.5, 10.7),
             north(-13.5, 10.7), *notch]
    grid(m, upper, middle, 13, first=29, cap=pavers("c8c0b0"))
    head = [south, east, north(7.6, 8), north(-5.5, 8), at(14.4, -5.5), at(14.4, -9.9)]
    grid(m, head, TERRACE, 3, first=42)
    crown(m, head, TERRACE+3*FLOOR, 175.26)
    parapet(m, [north(-5.5, 10.7), north(-13.5, 10.7), *notch], TERRACE, 1.15, PALE, (2, 3))

    # Pool deck above Fulton Street, tucked behind the tower.
    m.box(-21.5, -14.5, DECK, 15.5, 6.6, .28, "ded6c6", bottom=False)
    m.box(-21.5, -14.5, DECK+.28, 13.5, 4.6, .06, water("5fb4c5"), bottom=False)
    for x, y, w, d in ((-17, -23.9, 31, 1.7), (-33.6, -8, 1.7, 26)):
        m.box(x, y, DECK, w, d, .6, "a99c86", top=turf("7f9c62"), bottom=False)
    if not m.detail:
        return
    for j in range(7):
        m.tree(-30+j*4.6, -23.9, DECK+.6, 2.7+j % 3*.45, "oak")
    for j in range(4):
        m.tree(-33.6, -17+j*6, DECK+.6, 2.9+j % 2*.5, "oak")
    for j in range(8):
        m.box(-28+j*1.9, -9.7, DECK, .75, 1.9, .42, "eee9dc", bottom=False)
    for i, w in enumerate(m.walls([(-35.6, -26.2), (15.1, -26.2), (23, -8), SITE[4]])):
        if i < 3:
            w.panel(w.length/2, DECK, w.length, 1.05, clear_glass("a9c4c8"), -.2)
