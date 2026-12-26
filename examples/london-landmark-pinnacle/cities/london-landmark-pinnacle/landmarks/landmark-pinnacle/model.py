"""Landmark Pinnacle, 10 Marsh Wall. A sheer glass slab at the head of the dock."""
from art import clear_glass, glass, metal, rectangle, warm, washed

W, D = 27.4, 49.3
TOP = 233.2             # published height above ground
BASE = 8.2              # two-storey entrance level
DECK = 226.4            # open roof terrace behind the glass screen
FLOORS = 73
STEP = (DECK - BASE) / FLOORS
SLOT, INSET, BAY = 1.5, 1.7, 3.8   # recessed joints in the two narrow ends

PLACE = dict(name="Landmark Pinnacle", at=[-0.025486, 51.502708], angle=-5,
             group="attraction", view=[0, 0, 112, 16.6, 60, 48], detail=60,
             replace=[[-W/2, -D/2, W/2, D/2]],
             lot=dict(ground=[-W/2-.4, -D/2-.4, W/2+.4, D/2+.4], surface="plaza"))

SKIN = glass("456279")
CORE = glass("1d2a36")
AMENITY = glass("7796a8")
BAND = metal("8f9294")
FIN = metal("56626c")
BRONZE = metal("6f6156")
RIB = metal("8b7a6b")
DARK = metal("2d3236")
VENT = metal("14202a")
DRAPE = glass("5f7c92")
STONE = washed("a8a49c")
ROOF = metal("6d7479")
LOUVRE = metal("dfe4e5")
SCREEN = clear_glass("a9cbdc")


def outline(grow=0.):
    """Counterclockwise slab with two slots in the south and north ends."""
    x, y = W/2+grow, D/2+grow
    a, b, i = BAY, BAY+SLOT, D/2-INSET
    south = [(-x, -y), (-b-grow*.3, -y), (-b-grow*.3, -i), (-a, -i), (-a, -y),
             (a, -y), (a, -i), (b+grow*.3, -i), (b+grow*.3, -y), (x, -y)]
    return south + [(-u, -v) for u, v in south]


def noise(*v):
    n = 17
    for k in v:
        n = (n*1103 + int(k)*7919 + 12289) % 1000003
        n = (n*n + 37) % 1000003
    return n / 1000003


def bays(m):
    """(face number, wall, bay width, number of bays) for every glazed plane."""
    ring = outline()
    walls = m.walls(ring)
    for j, w in enumerate(walls):
        if w.length < 3 or abs(w.length - SLOT) < .1:
            continue
        n = round(w.length / 1.5)
        yield j, w, w.length/n, n


def facade(m):
    planes = list(bays(m))
    for f in range(FLOORS):
        z = BASE + f*STEP
        for _, w, _, _ in planes:
            half = w.length/2 + .16
            w.panel(w.length/2, z-.2, 2*half, .44, BAND, .16)
            if m.detail:
                m.quad(w.pt(w.length/2-half, z+.24, .16), w.pt(w.length/2+half, z+.24, .16),
                       w.pt(w.length/2+half, z+.24), w.pt(w.length/2-half, z+.24), BAND)
        lounge = f in (25, 54)
        for j, w, bw, n in planes:
            if lounge:
                w.panel(w.length/2, z+.24, w.length-.1, STEP-.44, AMENITY, .05)
            i = 0
            while i < n:
                r = noise(j, f, i)
                run = 1 + int(noise(f, i, j, 5)*3)
                run = min(run, n-i)
                s, width = (i+run/2)*bw, run*bw-.16
                if r < (.10 if lounge else .052):
                    w.panel(s, z+.34, width, STEP-.66, warm("58748a"), .1)
                    i += run
                    continue
                if m.detail and not lounge:
                    if r > .972:
                        w.panel((i+.5)*bw, z+.3, .62, STEP-.56, VENT, .1)
                    elif r > .90:
                        w.panel(s, z+.3, width, STEP-.56, DRAPE, .07)
                        i += run
                        continue
                i += 1
    if m.detail:
        for _, w, bw, n in planes:
            for i in range(n+1):
                s = min(max(i*bw, .06), w.length-.06)
                w.panel(s, BASE, .1, DECK-BASE, FIN, .13)


def base(m):
    """Recessed lobby glass, ribbed bronze above, plain canopies without signs."""
    m.box(0, 0, 0, W-1.6, D-1.6, 4.6, CORE, top=False, bottom=False)
    m.prism(outline(), 4.6, BASE, BRONZE, cap=False, bottom=True)
    for j, w in enumerate(m.walls(rectangle(0, 0, W, D))):
        n = 8 if j % 2 else 4
        for i in range(0, n+1, 1 if m.detail else n):
            s = .45 + (w.length-.9)*i/n
            w.box(s, 0, .7, .7, 4.6, BRONZE, -.4, False)
        for i in range(n):
            if noise(j, i, 91) < .42:
                s = .45 + (w.length-.9)*(i+.5)/n
                w.panel(s, .5, (w.length-.9)/n*.55, 3.2, warm("9b8c74"), -.72)
    if m.detail:
        for _, w, _, _ in bays(m):
            n = round(w.length/.75)
            for i in range(n):
                w.panel((i+.5)*w.length/n, 4.7, .2, BASE-4.95, RIB, .06)
    # The canopy faces Marsh Wall on the east.
    m.box(W/2+.35, -5, 4.0, 1.1, 17, .5, DARK)


def crown(m):
    """Roof terrace, sheltered by a full-height glass screen and louvred frame."""
    m.cap(outline(), DECK, ROOF)
    m.prism(outline(.16) if m.detail else rectangle(0, 0, W+.32, D+.32), DECK-.2, DECK+.3, BAND, cap=False)
    m.box(0, 0, DECK, 9.2, 25, 4.3, DARK, top=False, bottom=False)
    m.box(0, 0, DECK+4.3, 9.6, 25.4, .3, ROOF)
    if m.detail:
        for y in (-8, 0, 8):
            m.box(0, y, DECK+4.6, 5.2, 4.6, .9, metal("98a1a5"))
    glazed = m.walls(outline())
    for w in glazed:
        w.panel(w.length/2, DECK+.3, w.length, TOP-DECK-.7, SCREEN, 0)
    rim = outline(.1) if m.detail else rectangle(0, 0, W+.2, D+.2)
    for w in m.walls(rim):
        w.box(w.length/2, TOP-.42, w.length, .36, .42, DARK, -.18)
    for j, w in enumerate(m.walls(rectangle(0, 0, W-.5, D-.5))):
        n = 8 if j % 2 else 4
        for i in range(0, n+1, 1 if m.detail else 4):
            s = .2+(w.length-.4)*i/n
            w.box(s, DECK, .26, .3, TOP-DECK-.42, DARK, -.1, False)
        # Pale horizontal louvres run just inside the parapet.
        if j % 2:
            for k in range(4 if m.detail else 1):
                wide = .42 if m.detail else 2.4
                off = -1 - k*.62 if m.detail else -1.9
                parts = n if m.detail else 1
                for i in range(parts):
                    s = .2+(w.length-.4)*(i+.5)/parts
                    w.box(s, TOP-1.5, (w.length-.4)/parts-.5, wide, .12, LOUVRE, off)


def build(m):
    m.cap(rectangle(0, 0, W+.7, D+.7), .06, STONE)
    base(m)
    # Smoky glass on the faces, near-black in the two joints at each end.
    glazed = {j for j, *_ in bays(m)}
    for j, w in enumerate(m.walls(outline())):
        w.panel(w.length/2, BASE, w.length, DECK-BASE, SKIN if j in glazed else CORE, 0)
    facade(m)
    crown(m)
